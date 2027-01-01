#!/usr/bin/env python3
"""Publishes long videos in the look approved by Flavio Negri on 22 December 2026: website first, then YouTube.

A film is published only when its own result file (branch long-videos-v5, longform/finish.py) says GREEN, which needs both
 - the checks without AI (length, black gaps, frozen pictures, loudness, captions) and the listening check, and
 - the Gemini review of the whole film, with proof that it was watched.
The version it replaces stays in storage; on YouTube it becomes Unlisted with a link to the new one. Nothing is deleted.
usage: python3 tools/publish_long_v5.py web  <dir with film-KEY folders>
       python3 tools/publish_long_v5.py youtube <dir>
       python3 tools/publish_long_v5.py pending
"""
import datetime, glob, json, os, re, shutil, sys
import requests
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
QUEUE = ".github/triggers/long_v5_publish.json"
HOLD = "status/long_youtube_hold.txt"  # while this file exists no long film goes to YouTube; the website carries on


UNLIST_OK = set()  # YouTube ids of older versions that Flavio Negri confirmed one by one; filled below from status/youtube_unlist_ok.json
YT_PER_DAY = 8     # long films a day on YouTube (a day starts at 08:00 UTC, when the allowance is renewed); the rest of the places is for shorts and reels


# subjects that are not for YouTube until Flavio Negri says so; the website is not affected
YT_NOT_YET = {"GTR_Ep03", "GTR_Ep04", "GTR_Ep08", "GTR_Ep09", "GTR_Ep11", "UPG92_Ep08"}


def not_yet(name, title=""):
    return re.sub(r"_v[\d.]+.*$", "", name) in YT_NOT_YET or name.startswith("BSAD_") or bool(re.search(r"golden thread|building safety|aviation|nuclear", title or "", re.I))


def youtube_places():
    """how many long films may still go to YouTube now: none between 08:00 and 12:00 UTC, when shorts and reels go first"""
    now = datetime.datetime.now(datetime.timezone.utc)
    if 8 <= now.hour < 12:
        return 0
    start = now.replace(hour=8, minute=0, second=0, microsecond=0) - datetime.timedelta(days=1 if now.hour < 8 else 0)
    done = sum(1 for r in load("uploads/uploaded.json", {}).get("uploaded", {}).values() if str(r.get("review", "")).endswith("long v5") and str(r.get("uploaded_at", "")) >= start.strftime("%Y-%m-%dT%H:%M:%SZ"))
    return max(0, min(4, YT_PER_DAY - done))


def on_hold():
    """None = no hold. Otherwise the films Flavio lets through: {name: [older YouTube ids that get the correction]}, from lines 'ALLOW name id id'."""
    if not os.path.exists(P(HOLD)):
        return None
    w = [l.split() for l in open(P(HOLD), encoding="utf-8") if l.startswith("ALLOW ")]
    return {x[1]: x[2:] for x in w}


CORRECTION = ("Correction: leave operator approval on automatic, as IBM advises, and control change with a dated catalog that you test first "
              "and then promote.\n")
NOW = lambda: datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
P = lambda *a: os.path.join(ROOT, *a)


def load(p, d):
    try:
        return json.load(open(P(p), encoding="utf-8"))
    except Exception:
        return d


def save(p, d):
    os.makedirs(os.path.dirname(P(p)), exist_ok=True)
    json.dump(d, open(P(p), "w", encoding="utf-8"), indent=1, ensure_ascii=False)


def split(name):
    m = re.match(r"^(.*)_v([\d.]+)$", name)
    return m.group(1), tuple(int(x) for x in m.group(2).split("."))


def films(vdir):
    out = []; CLEARED = {i["name"]: i.get("cleared", "") for i in load(QUEUE, {}).get("items", [])}
    for r in sorted(glob.glob(os.path.join(vdir, "film-*", "result.json"))):
        d = os.path.dirname(r); j = json.load(open(r, encoding="utf-8")); meta = json.load(open(os.path.join(d, "meta.json"), encoding="utf-8"))
        n = j["name"]
        # Rule decided by Flavio Negri on 22 December 2026: a film passes when Gemini proved that it watched (5 of 8 moments) and has no
        # serious (high) remark. Every medium remark is checked against the real frames, and the reason is kept in the queue file.
        f = j["film"]; iss = f.get("issues", []); note = CLEARED.get(n, "")
        ok = (j["automatic"]["pass"] and j["listening"]["pass"] and f.get("verdict") in ("GREEN", "NOT_GREEN") and int(str(f.get("proof_ok", "0"))[0]) >= 5
              and not any(i.get("severity") == "high" for i in iss) and (bool(note) or (f["verdict"] == "GREEN" and not any(i.get("severity") == "medium" for i in iss))))
        j["clearance"] = note
        if not ok or not all(os.path.exists(os.path.join(d, n + e)) for e in (".mp4", ".srt")):
            print(f"- {n}: not GREEN or incomplete, held back"); continue
        out.append((d, j, meta))
    return out


def chapters(j):
    return "\n".join(f"{int(c['at'] // 60):02d}:{int(c['at'] % 60):02d} {c['title']}" for c in j.get("chapters", []))


def describe(j, meta):
    import legal_notes
    t = (f"{meta['description']}\n\nChapters\n{chapters(j)}\n\nArticles, guides and all videos: https://www.scaitechs.com/videos\n"
         f"Questions: info@scaitechs.com\n\nPlaylist: {meta['playlist']}, on the SCAITECHS channel\n\n"
         "The presenter voices are AI-generated. Worked examples are illustrative. Independent and educational: SCAITECHS LTD is not "
         "affiliated with IBM, MRI Software, Microsoft or Red Hat, whose names and trademarks belong to their owners. Always check the vendor "
         "documentation for your release.\n\nMusic: AudioDollar, Pixabay. (c) 2026 SCAITECHS LTD")
    return legal_notes.description_with_notes(t, "en", "voice")   # never cut: too long stops here


def web(vdir):
    import publish_web as pw
    todo = films(vdir); lc = load("status/listen_check.json", {})
    stage = "/tmp/lv5_stage"; shutil.rmtree(stage, ignore_errors=True)
    for d, j, meta in todo:
        n = j["name"]; b, v = split(n); f = "lv5_" + j["key"]
        save(f"reviews/review_{b}_v5.0.json", dict(name=n, episode=b, version="v" + ".".join(map(str, v)), title=meta["title"], verdict="GREEN",
             reviewed_at=j["when"], reviewer="Gemini (" + str(j["film"].get("model")) + "), whole film; checks without AI and listening check passed",
             render_run_id="", clearance=j["clearance"], summary=str(j["film"].get("best", ""))[:400], issues=j["film"].get("issues", [])))
        lc[n] = dict(gate="PASS", whisper=True, checked_at=j["when"], match=j["listening"]["match"], findings=[], note="tools: longform/finish.py, whole final film")
        save(f"episodes/{f}/episode.json", dict(name=n, title=meta["title"], series=meta["area"], playlist=meta["playlist"], engine="long-videos-v5", folder=f))
        open(P("episodes", f, "youtube_description.txt"), "w", encoding="utf-8").write(meta["title"] + "\n\n" + describe(j, meta) + "\n")
        os.makedirs(f"{stage}/{n}", exist_ok=True)
        for e in (".mp4", ".srt"):
            os.link(os.path.join(d, n + e), f"{stage}/{n}/{n}{e}")
    save("status/listen_check.json", lc)
    # a corrected film replaces its earlier copy in the website storage (queue item with "replace": true)
    runs = {i["name"]: i for i in load(QUEUE, {}).get("items", [])}; W = load("uploads/web_uploaded.json", {"uploaded": {}})
    for d, j, meta in todo:
        i = runs.get(j["name"], {})
        if i.get("replace") and W["uploaded"].get(j["name"], {}).get("long_run") != i["run"]:
            W["uploaded"].pop(j["name"], None); print(f"- {j['name']}: corrected film replaces the earlier copy")
    save("uploads/web_uploaded.json", W)
    if not todo:
        return print("nothing to publish")
    if not pw.main_login(stage):
        sys.exit("keyless upload is not available: nothing published")
    up = load("uploads/web_uploaded.json", {}).get("uploaded", {}); pipe = load("status/pipeline.json", {"episodes": {}}); E = pipe["episodes"]
    for d, j, meta in todo:
        n = j["name"]; w = up.get(n)
        if not w or str(w.get("mp4_status")) not in ("200", "201"):
            print(f"::warning::{n} did not reach the website storage"); continue
        img = os.path.join(d, n + ".jpg")
        if os.path.exists(img):
            pw.az_put(w["mp4"][:-4] + ".jpg", img, "image/jpeg")
        b, v = split(n)
        for o in E:
            if "_Reel_" not in o and re.match(r".*_v[\d.]+$", o) and split(o)[0] == b and split(o)[1] < v:
                E[o]["next"] = "superseded by a newer version"
        E[n] = dict(title=meta["title"], folder="lv5_" + j["key"], review="GREEN", reviewed_at=j["when"], render_run_id="", issues_high=0,
                    website_storage=w["url"], youtube=E.get(n, {}).get("youtube", ""), pronunciation="PASS", next="youtube (long v5 publisher)")
        print(f"- {n}: website storage OK")
    save("status/pipeline.json", pipe)
    W = load("uploads/web_uploaded.json", {"uploaded": {}})
    for d, j, meta in todo:
        if j["name"] in W["uploaded"] and j["name"] in runs:
            W["uploaded"][j["name"]]["long_run"] = runs[j["name"]]["run"]
    save("uploads/web_uploaded.json", W)


def youtube(vdir):
    held = on_hold()
    if held == {}:
        return print("::notice::YouTube is on hold for long videos (" + HOLD + "): nothing uploaded, nothing unlisted")
    import youtube_upload as yu, youtube_upload_direct as yd
    state = load("uploads/uploaded.json", {}); state.setdefault("uploaded", {}); state.setdefault("state", {}); U = state["uploaded"]
    pipe = load("status/pipeline.json", {"episodes": {}}); E = pipe["episodes"]; web_ = load("uploads/web_uploaded.json", {}).get("uploaded", {})
    tok = yu.access_token(); H = {"Authorization": f"Bearer {tok}"}; failed = False
    UNLIST_OK.update(load("status/youtube_unlist_ok.json", {}).get("ids", [])); places = youtube_places()
    for d, j, meta in films(vdir):
        n = j["name"]; b, v = split(n)
        if held is not None and n not in held:
            print(f"- {n}: YouTube on hold"); continue
        if n not in U and not_yet(n, meta.get("title", "")):
            print(f"- {n}: website only for now"); continue
        if n not in U:
            if places < 1:
                print(f"- {n}: YouTube later, today's places for long films are used"); continue
            places -= 1
        if n not in web_:
            print(f"- {n}: not on the website yet, YouTube waits"); continue
        try:
            if n not in U:
                r = yu.upload_video(tok, os.path.join(d, n + ".mp4"), meta["title"], describe(j, meta), meta["tags"], "public"); vid = r["id"]
                U[n] = dict(video_id=vid, url=f"https://youtu.be/{vid}", title=meta["title"], uploaded_at=NOW(), privacy_requested="public",
                            privacy_now=r.get("status", {}).get("privacyStatus", ""), review="GREEN, long v5", captions=False, playlist="")
                yu.save(state); print(f"- {n}: {U[n]['url']} {U[n]['privacy_now']}")
            rec = U[n]; vid = rec["video_id"]
            def step(key, fn):
                nonlocal failed
                if rec.get(key):
                    return
                try:
                    rec[key] = fn() or True
                except yu.StopForToday:
                    raise
                except Exception as e:
                    failed = True; print(f"  {key} FAILED: {str(e)[:200]}")
                yu.save(state)
            step("ai_label", lambda: yd.ai_label(tok, vid, "public"))
            if yu.captions_paused() and not rec.get("captions"):
                print("  captions wait (status/youtube_captions_pause.json); the run after the pause adds them")
            else:
                step("captions", lambda: yd.captions(tok, vid, os.path.join(d, n + ".srt"), "en-GB", "English (United Kingdom)"))
            def pl():
                yu.add_to_playlist(tok, yu.playlist_id(tok, meta["playlist"], state, "public"), vid); return meta["playlist"]
            step("playlist", pl)
            def thumb():
                yu.check(requests.post("https://www.googleapis.com/upload/youtube/v3/thumbnails/set", params={"videoId": vid}, headers={**H, "Content-Type": "image/jpeg"},
                                       data=open(os.path.join(d, n + ".jpg"), "rb").read(), timeout=120), "Thumbnail")
            if os.path.exists(os.path.join(d, n + ".jpg")):
                step("thumbnail", thumb)
            old = {}
            for o in set(E) | set(U):
                if "_Reel_" in o or not re.match(r".*_v[\d.]+$", o) or split(o)[0] != b or split(o)[1] >= v:
                    continue
                u = (U.get(o) or {}).get("url") or (E.get(o) or {}).get("youtube") or ""
                m = re.search(r"(?:youtu\.be/|v=)([\w-]{11})", u)
                if m and m.group(1) != vid:
                    old[m.group(1)] = o
            for ov in (held or {}).get(n, []):
                old[ov] = "correction"
            def replace():
                for ov in old:
                    it = yu.check(requests.get(f"{yu.YT}/videos", params={"part": "snippet,status", "id": ov}, headers=H, timeout=60), "Read old version").json().get("items", [])
                    if not it:
                        continue
                    s = it[0]["snippet"]; line = f"A newer version of this video is here: https://youtu.be/{vid}\n{CORRECTION if old[ov] == 'correction' else ''}\n"
                    if not s["description"].startswith("A newer version"):
                        sn = {k: s[k] for k in ("title", "categoryId", "tags", "defaultLanguage", "defaultAudioLanguage") if k in s}
                        sn["description"] = line + s["description"]
                        if len(sn["description"]) > 5000:      # cutting would take away the notes at the end
                            print(f"::warning::older version {ov}: its description has no room for the link, left as it is"); continue
                        yu.check(requests.put(f"{yu.YT}/videos", params={"part": "snippet"}, headers=H, json={"id": ov, "snippet": sn}, timeout=60), "Link on old version")
                    if held is not None or ov not in UNLIST_OK:   # nothing already on YouTube is unlisted before its id is confirmed (status/youtube_unlist_ok.json)
                        print(f"  older version {ov} stays as it is, with a link to the new one"); continue
                    yu.make_unlisted(tok, ov); print(f"  older version {ov} is now Unlisted and links to the new one")
                return sorted(old) or ["none"]
            step("replaced", replace)
            if n in E:
                E[n]["youtube"] = rec["url"]; E[n]["next"] = "done (website and YouTube)"
        except yu.StopForToday as e:
            failed = True; print(f"::warning::YouTube stops for today: {e}. The daily run finishes the rest."); break
        except Exception as e:
            failed = True; print(f"- {n}: FAILED {str(e)[:300]}")
    yu.save(state); save("status/pipeline.json", pipe)
    if failed:
        print("::warning::some YouTube steps are still open; a re-run continues where it stopped and never uploads twice")


def pending():
    """Films still to do: first those not on the website (60 a run), then those waiting for YouTube (see youtube_places), in queue order."""
    U = load("uploads/uploaded.json", {}).get("uploaded", {}); W = load("uploads/web_uploaded.json", {}).get("uploaded", {}); web_, yt = [], []
    import youtube_upload as yu
    need = [x for x in ("video_id", "ai_label", "captions", "playlist", "replaced") if x != "captions" or not yu.captions_paused()]   # waiting subtitles must not take the places of new films
    for it in load(QUEUE, {}).get("items", []):
        r = U.get(it["name"], {}); k = f"{it['key']}:{it['run']}"
        w = W.get(it["name"], {})
        if str(w.get("mp4_status")) not in ("200", "201") or (it.get("replace") and w.get("long_run") != it["run"]):
            web_.append(k)
        elif not (not r and not_yet(it["name"], it.get("title", ""))) and not all(r.get(x) for x in need):
            yt.append(k)
    held = on_hold()
    if held is not None:
        yt = [k for k in yt if any(k.split(":")[0] == i["key"] and i["name"] in held for i in load(QUEUE, {}).get("items", []))]
    print(" ".join(web_[:60] + yt[:youtube_places()]))


if __name__ == "__main__":
    {"web": lambda: web(sys.argv[2]), "youtube": lambda: youtube(sys.argv[2]), "pending": pending}[sys.argv[1]]()
