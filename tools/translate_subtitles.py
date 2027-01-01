#!/usr/bin/env python3
"""Italian, Spanish and French subtitles for every SCAITECHS video and 3-minute Short (v1.0, 18 Dec 2026, Flavio).

Narration stays English. For each current video and Short in website storage:
  layer 1  cue-by-cue translation of the English WebVTT with the SCAITECHS IT glossary (Gemini)
  layer 2  independent validation against the English (Gemini, separate call)
  layer 3  automatic checks: same cue count and timings (kept from the English file), numbers, product names,
           no English left; line wrapping to at most 2 lines of 42 characters is done here, not by the model
  layer 4  up to two correction cycles; still failing -> status "needs_attention", never published
Outputs subtitles_i18n/<lang>/<storage path>.<lang>.vtt plus subtitles_i18n/status.json.

usage:
  translate_subtitles.py inventory                       list every current video and Short -> subtitles_i18n/inventory.json
  translate_subtitles.py translate <lang> [--lane K --lanes N] [--max N]
  translate_subtitles.py upload                          copy passed files to website storage next to the English VTT
  translate_subtitles.py youtube                         add the IT/ES/FR caption tracks on YouTube (quota-aware)
env: GEMINI_API_KEY, GEMINI_MODEL; for upload AZ_LOGIN / AZURE_VIDEOS_SAS_URL (as publish_web.py);
     for youtube YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN.
"""
import argparse, collections, glob, json, os, re, sys, time, textwrap
import requests

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import translate_articles as TA            # glossary, Gemini caller, quota handling

OUT = os.path.join(ROOT, "subtitles_i18n")
BLOB = "https://scaitechsvideos.blob.core.windows.net/videos/"
LANGS = {"it": "Italiano", "es": "Español", "fr": "Français"}
QUOTA_EXIT = 4
base = lambda n: n.split("_v")[0]


def jload(p, default):
    try:
        return json.load(open(p, encoding="utf-8"))
    except Exception:
        return default


# ---------------- inventory ----------------
# v1.1, 22 Dec 2026 (Flavio): only videos and Shorts published from this moment on. The older versions are being
# replaced, so they are neither translated nor given new caption tracks. Building Safety stays out.
NEW_SINCE = "2026-12-22T09:00:00Z"
skip = lambda n: "bsad" in n.lower()


def inventory():
    pipe = jload(f"{ROOT}/status/pipeline.json", {}).get("episodes", {})
    web = jload(f"{ROOT}/uploads/web_uploaded.json", {}).get("uploaded", {})
    reels = jload(f"{ROOT}/uploads/reels_uploaded.json", {}).get("uploaded", {})
    yt = jload(f"{ROOT}/uploads/uploaded.json", {}).get("uploaded", {})
    found = {}
    # 1. videos and Shorts recorded in website storage
    for kind, rec in (("video", web), ("short", reels)):
        latest = {}
        for k, v in sorted(rec.items(), key=lambda kv: kv[1].get("at", "")):
            if v.get("at", "") >= NEW_SINCE and not skip(k) and v.get("mp4"):
                latest[base(k)] = (k, v)
        for k, v in latest.values():
            vtt = v.get("vtt") or v["mp4"][:-4] + ".vtt"
            found[vtt] = {"name": k, "kind": kind, "title": v.get("title") or pipe.get(k, {}).get("title", ""), "vtt": vtt, "mp4": v.get("mp4")}
    # 2. items uploaded to YouTube from a job file whose English captions are in website storage
    for jf in sorted(glob.glob(f"{ROOT}/academy/*/job.json")):
        for it in jload(jf, {}).get("items", []):
            up = yt.get(it.get("name", ""), {})
            en = next((c["file"] for c in it.get("captions", []) if c.get("lang", "").startswith("en") and c.get("file", "").startswith(BLOB)), "")
            if not en or skip(it["name"] + en) or (up.get("uploaded_at") or "") < NEW_SINCE:
                continue
            vtt = en[len(BLOB):]
            found[vtt] = {**found.get(vtt, {"kind": "short" if "#shorts" in it.get("description", "").lower() else "video", "mp4": ""}),
                          "name": it["name"], "title": it.get("title", ""), "vtt": vtt, "video_id": up.get("video_id", "")}
    items = sorted(found.values(), key=lambda i: i["name"])
    os.makedirs(OUT, exist_ok=True)
    if jload(f"{OUT}/inventory.json", {}).get("items") == items:
        print(f"inventory unchanged: {len(items)} items"); return items
    json.dump({"generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "items": items},
              open(f"{OUT}/inventory.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"inventory: {sum(i['kind'] == 'video' for i in items)} videos, {sum(i['kind'] == 'short' for i in items)} Shorts")
    return items


# ---------------- VTT ----------------
TS = re.compile(r"^\s*(\d[\d:.,]+\s*-->\s*\d[\d:.,]+.*)$")


def parse_vtt(text):
    cues, cur = [], None
    for line in text.replace("\r", "").split("\n"):
        if TS.match(line):
            cur = {"time": line.strip(), "lines": []}; cues.append(cur)
        elif cur is not None:
            if line.strip():
                cur["lines"].append(line.strip())
            else:
                cur = None
    return [{"time": c["time"], "text": " ".join(c["lines"])} for c in cues if c["lines"]]


def wrap(t):
    lines = textwrap.wrap(t, 42, break_long_words=False)
    if len(lines) > 2:                       # rebalance into two lines rather than cutting text
        half = len(t) // 2
        cut = t.rfind(" ", 0, half + 10) if " " in t else half
        lines = [t[:cut].strip(), t[cut:].strip()]
    return "\n".join(lines)


def write_vtt(cues, texts):
    out = ["WEBVTT", ""]
    for i, (c, t) in enumerate(zip(cues, texts), 1):
        out += [str(i), c["time"], wrap(t), ""]
    return "\n".join(out)


# ---------------- translation ----------------
LIST = {"type": "OBJECT", "properties": {"cues": {"type": "ARRAY", "items": {"type": "STRING"}}}, "required": ["cues"]}
VLIST = {"type": "OBJECT", "properties": {"verdict": {"type": "STRING", "enum": ["PASS", "FIXED"]},
         "issues": {"type": "ARRAY", "items": {"type": "STRING"}}, "cues": {"type": "ARRAY", "items": {"type": "STRING"}}},
         "required": ["verdict", "issues", "cues"]}


def checks(en, tr):
    fails = []
    if len(en) != len(tr):
        return [f"cue count differs: english {len(en)}, translated {len(tr)}"]
    num = lambda s: collections.Counter(re.findall(r"\d+(?:\.\d+)?", re.sub(r"(?<=\d),(?=\d)", ".", re.sub(r"(?<=\d)[\s\u00a0\u202f.,](?=\d{3}\b)", "", s))))
    miss = num(" ".join(en)) - num(" ".join(tr))
    if miss:
        fails.append(f"numbers missing: {list(miss)[:12]}")
    for name in TA.KEEP:
        if " ".join(en).count(name) and not " ".join(tr).count(name):
            fails.append(f"product name '{name}' lost")
    if re.search(r"\bMAS\b", " ".join(tr)) and not re.search(r"\bMAS\b", " ".join(en)):
        fails.append("'MAS' abbreviation introduced")
    empty = [i + 1 for i, t in enumerate(tr) if not t.strip()]
    if empty:
        fails.append(f"empty cues {empty[:12]}")
    stop = r"\b(the|and|with|which|that|this|from|your|you|when|what|before|after|into|should|would|every)\b"
    words = max(1, len(" ".join(tr).split()))
    if len(re.findall(stop, " ".join(tr), re.I)) / words > 0.03:
        fails.append("English left untranslated")
    return fails


def translate_one(key, models, L, item, en_cues):
    lang = TA.LANG[L]
    en = [c["text"] for c in en_cues]
    rules = (f"These are the subtitles of a narrated SCAITECHS LTD video ('{item['title']}'). Translate each cue into {lang}. "
             f"{TA.REGISTER[L]}\n{TA.GLOSSARY}\nSubtitle rules: exactly one translated string per English cue, same order, same count; "
             "a cue may end mid-sentence where the English does; keep it concise for reading speed; no line breaks.")
    m1, t = TA.gemini(key, models, f"{rules}\n\nReturn JSON {{cues: [...]}}.\n\nENGLISH CUES:\n{json.dumps(en, ensure_ascii=False)}", LIST)
    m2, v = TA.gemini(key, models, f"You are an independent senior {lang} subtitle editor. Compare cue by cue with the English and fix every "
                      f"mistranslation, omission, addition, wrong term, register error and English left. {rules}\nReturn verdict, issues and the full corrected cue list.\n\n"
                      f"ENGLISH CUES:\n{json.dumps(en, ensure_ascii=False)}\n\n{lang.upper()} CUES:\n{json.dumps(t['cues'], ensure_ascii=False)}", VLIST)
    cur, log = v["cues"], [f"translation {m1}", f"validation {m2}: {v['verdict']}, {len(v['issues'])} issues"]
    fails = checks(en, cur)
    for cycle in (1, 2):
        if not fails:
            break
        _, f = TA.gemini(key, models, f"The {lang} subtitles failed these checks: {fails}. Correct them. {rules}\nReturn verdict FIXED, issues and the full cue list.\n\n"
                         f"ENGLISH CUES:\n{json.dumps(en, ensure_ascii=False)}\n\n{lang.upper()} CUES:\n{json.dumps(cur, ensure_ascii=False)}", VLIST)
        cur = f["cues"]; fails = checks(en, cur); log.append(f"correction {cycle}: {'passed' if not fails else fails}")
    return cur, fails, log


def translate(L, lane, lanes, mx):
    key = os.environ.get("GEMINI_API_KEY") or sys.exit("GEMINI_API_KEY secret is not set")
    models = [m for m in [os.environ.get("GEMINI_MODEL", "").strip()] if m] + TA.DEFAULT_MODELS
    # the article translations go first: wait while any is not yet ok
    pending = [f for f in glob.glob(f"{ROOT}/web_i18n/*/*.json") if not f.endswith("_videos.json") and jload(f, {}).get("status") != "ok"]
    if pending:
        print(f"{len(pending)} article translations still pending: subtitles wait for the next hourly run"); return
    items = inventory()
    st_path = f"{OUT}/status_{L}_{lane}.json"
    status = {}
    for p in glob.glob(f"{OUT}/status_{L}_*.json"):
        status.update(jload(p, {}))
    todo = [i for i in items if status.get(i["name"], {}).get("status") != "ok"]
    todo = [i for n, i in enumerate(todo) if n % lanes == lane][:mx]
    print(f"{L} lane {lane}: {len(todo)} to translate")
    mine = jload(st_path, {})
    try:
        for it in todo:
            r = requests.get(BLOB + it["vtt"], timeout=60)
            if r.status_code != 200:
                print(f"  {it['name']}: English subtitles not reachable ({r.status_code})"); continue
            cues = parse_vtt(r.content.decode("utf-8", "ignore"))
            texts, fails, log = translate_one(key, models, L, it, cues)
            ok = not fails
            if ok:
                dest = f"{OUT}/{L}/{it['vtt'][:-4]}.{L}.vtt"
                os.makedirs(os.path.dirname(dest), exist_ok=True)
                open(dest, "w", encoding="utf-8").write(write_vtt(cues, texts))
            mine[it["name"]] = {"status": "ok" if ok else "needs_attention", "checks": fails, "log": log, "vtt": it["vtt"],
                                "at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
            json.dump(mine, open(st_path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
            print(f"  {it['name']}: {mine[it['name']]['status']} {fails if fails else ''}")
    except TA.Quota as e:
        print(f"Gemini free quota used up ({e}); continuing next hour"); sys.exit(QUOTA_EXIT)


# ---------------- video page texts ----------------
def video_strings(L):
    """titles, descriptions and series names of every current video, for the Italian/Spanish/French Videos pages
    (web_i18n/<lang>/_videos.json, read by the website build); same layers as the subtitles"""
    key = os.environ.get("GEMINI_API_KEY") or sys.exit("GEMINI_API_KEY secret is not set")
    models = [m for m in [os.environ.get("GEMINI_MODEL", "").strip()] if m] + TA.DEFAULT_MODELS
    en = set()
    for ej in glob.glob(f"{ROOT}/episodes/*/episode.json"):
        d = os.path.dirname(ej)
        yd = f"{d}/youtube_description.txt"
        if os.path.exists(yd):
            lines = [l.strip() for l in open(yd, encoding="utf-8") if l.strip()]
            m = re.search(r'series "([^"]+)"', lines[0]) if lines else None
            if m: en.add(m.group(1))
            if len(lines) > 1: en.add(lines[1])
    for v in jload(f"{ROOT}/status/pipeline.json", {}).get("episodes", {}).values():
        if v.get("title"): en.add(v["title"])
    path = f"{ROOT}/web_i18n/{L}/_videos.json"
    have = jload(path, {})
    todo = sorted(x for x in en if x not in have)
    print(f"{L}: {len(todo)} video page texts to translate")
    for i in range(0, len(todo), 40):
        chunk = todo[i:i + 40]
        fake = [{"time": "", "text": t} for t in chunk]
        try:
            texts, fails, _ = translate_one(key, models, L, {"title": "SCAITECHS video titles and descriptions"}, fake)
        except TA.Quota:
            print("quota used up: continuing next hour"); break
        if not fails:
            have.update(dict(zip(chunk, texts)))
            os.makedirs(os.path.dirname(path), exist_ok=True)
            json.dump(have, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        else:
            print("  chunk held back:", fails)


# ---------------- website storage ----------------
def upload():
    import publish_web as P
    rec = jload(f"{OUT}/uploaded.json", {})
    n = 0
    current = {i["vtt"][:-4] for i in inventory()}                  # new items only: older files stay as they are
    for f in sorted(glob.glob(f"{OUT}/*/**/*.vtt", recursive=True)):
        rel = os.path.relpath(f, OUT).split(os.sep, 1)[1]            # strip the language folder
        if rel.rsplit(".", 2)[0] not in current:
            continue
        mt = os.path.getmtime(f)
        if rec.get(rel, {}).get("mtime") == mt and rec[rel].get("status") in (200, 201):
            continue
        code = P.az_put(rel, f, "text/vtt")[0]
        rec[rel] = {"status": code, "mtime": mt, "at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}; n += 1
        print(f"  {rel}: {code}")
    json.dump(rec, open(f"{OUT}/uploaded.json", "w"), indent=1)
    print(f"uploaded {n} subtitle files")


# ---------------- YouTube ----------------
def youtube():
    items = inventory()
    if not items:
        print("no new videos yet: nothing to add on YouTube"); return
    # each track costs 400 of 10,000 daily units and new uploads come first: add tracks only in the last hours before
    # the daily reset (08:00 UTC), with whatever the uploads left over
    if time.gmtime().tm_hour not in (5, 6, 7):
        print("caption tracks are added between 05:00 and 08:00 UTC, after the day's uploads"); return
    import youtube_upload as Y
    if Y.captions_paused():
        print("subtitles on YouTube are paused (status/youtube_captions_pause.json): added after the pause"); return
    tok = Y.access_token()
    h = {"Authorization": f"Bearer {tok}"}
    done = jload(f"{OUT}/youtube.json", {})
    # every upload on the channel, by title
    ch = requests.get(f"{Y.YT}/channels", params={"part": "contentDetails", "mine": "true"}, headers=h, timeout=60).json()
    up = ch["items"][0]["contentDetails"]["relatedPlaylists"]["uploads"]
    vids, tokp = [], None
    while True:
        r = requests.get(f"{Y.YT}/playlistItems", params={"part": "snippet,status", "playlistId": up, "maxResults": 50, "pageToken": tokp or ""},
                         headers=h, timeout=60).json()
        vids += [(i["snippet"]["resourceId"]["videoId"], i["snippet"]["title"], i.get("status", {}).get("privacyStatus")) for i in r.get("items", [])]
        tokp = r.get("nextPageToken")
        if not tokp:
            break
    norm = lambda s: re.sub(r"[^a-z0-9]+", " ", s.lower()).strip()
    for it in items:
        want = norm(it["title"] + (" in 3 Minutes" if it["kind"] == "short" else ""))
        match = [v for v in vids if v[2] == "public" and norm(v[1]).startswith(want) and ((" shorts" in norm(v[1])) == (it["kind"] == "short"))]
        vid = it.get("video_id") or (match[0][0] if match and it["title"] else "")
        if not vid:
            done.setdefault(it["name"], {})["youtube"] = "not found on the channel"; continue
        done.setdefault(it["name"], {})["video_id"] = vid
        for L, label in LANGS.items():
            f = f"{OUT}/{L}/{it['vtt'][:-4]}.{L}.vtt"
            if done[it["name"]].get(L) == "ok" or not os.path.exists(f):
                continue
            if time.gmtime().tm_hour not in (5, 6, 7):      # a run that started at 07:5x must not use the allowance of the new day
                print("08:00 UTC: the rest continues tomorrow"); json.dump(done, open(f"{OUT}/youtube.json", "w"), ensure_ascii=False, indent=1); return
            try:
                boundary = "scaitechs-subs"
                meta = json.dumps({"snippet": {"videoId": vid, "language": L, "name": label, "isDraft": False}})
                body = (f"--{boundary}\r\nContent-Type: application/json; charset=UTF-8\r\n\r\n{meta}\r\n--{boundary}\r\n"
                        f"Content-Type: text/vtt\r\n\r\n").encode() + open(f, "rb").read() + f"\r\n--{boundary}--".encode()
                r = requests.post(f"{Y.YT_UP}/captions", params={"uploadType": "multipart", "part": "snippet"}, data=body, timeout=120,
                                  headers={**h, "Content-Type": f"multipart/related; boundary={boundary}"})
                if r.status_code == 403 and "quota" in r.text.lower():
                    print("YouTube daily quota used up: the rest continues tomorrow"); json.dump(done, open(f"{OUT}/youtube.json", "w"), indent=1); return
                done[it["name"]][L] = "ok" if r.status_code in (200, 201) else f"error {r.status_code}: {r.text[:150]}"
            except Exception as e:
                done[it["name"]][L] = f"error {e}"
            print(f"  {it['name']} {L}: {done[it['name']][L]}")
    json.dump(done, open(f"{OUT}/youtube.json", "w"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd"); ap.add_argument("lang", nargs="?")
    ap.add_argument("--lane", type=int, default=0); ap.add_argument("--lanes", type=int, default=1); ap.add_argument("--max", type=int, default=100)
    a = ap.parse_args()
    if a.cmd == "strings":
        video_strings(a.lang)
    else:
        {"inventory": inventory, "upload": upload, "youtube": youtube}.get(a.cmd, lambda: translate(a.lang, a.lane, a.lanes, a.max))()
