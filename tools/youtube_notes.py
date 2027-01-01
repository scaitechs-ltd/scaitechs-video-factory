#!/usr/bin/env python3
"""The AI note and the protection line in the descriptions of videos that are already on YouTube. v1.0, 1 January 2027.

Changes ONLY the description and YouTube's "altered or synthetic content" setting. Never deletes, unlists, uploads or renames.
The sentences come from data/legal_notes.json through tools/legal_notes.py.

  check    read only. All videos of the four channels -> status/youtube_notes_check.json
  backup   read only on YouTube. Old texts of the next videos of the list -> status/youtube_notes_backup.json
  due      reads files only: how many videos the daily run may still do today (0 = nothing to do), for the timetable of the workflow
  apply    needs --confirm APPLY, the list uploads/youtube_notes_ids.json and the backup (the workflow saves that first)

The list: {"videos": [{"id": "...", "channel": "en|it|es|fr", "lang": "en|it|es|fr", "kind": "voice|presenter|presenter_m|none"}]}
"record": "NAME" (a name of uploads/uploaded.json) can stand instead of "id". kind "none" = no AI in it: protection line only, setting untouched.

This repository and its run logs are public: videos that are not public are only counted, never named, and have no backup file.
YouTube never says on reading whether the synthetic content setting is on (videos.list does not return it). It is only repeated in
the answer to a change, so "setting" below is what our own records say, and apply checks the answer to its own change.
Allowance: a change costs 50 units and the two readings 1 each. All four channels share one allowance of 10,000 units a day.
Not touched: translated titles and descriptions (localizations), if a video has any; the check counts them.
env: YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN, and for it/es/fr YT_REFRESH_TOKEN_XX or the locked sign-in (tools/channel_key.py).
"""
import argparse, collections, datetime, hashlib, json, os, re, sys, time
import requests

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import legal_notes as ln  # noqa: E402
import youtube_upload as yu  # noqa: E402
import youtube_upload_direct as yd  # noqa: E402
from youtube_channel_list import CHANNEL  # noqa: E402

CHANNELS = ("en", "it", "es", "fr")
KINDS = ("voice", "presenter", "presenter_m", "none")
LIST, CHECK, BACKUP, STATE = "uploads/youtube_notes_ids.json", "status/youtube_notes_check.json", "status/youtube_notes_backup.json", "status/youtube_notes_state.json"
PAUSE = "status/youtube_captions_pause.json"   # {"until": "...Z", "notes_a_day": 120}: the daily run needs notes_a_day; by hand works without
DAILY_DEFAULT, DAILY_MAX, MAX_ERRORS, UNITS = 8, 180, 3, 52
WAIT = 5          # seconds between readings after a change
SNIPPET = ("title", "categoryId", "tags", "defaultLanguage", "defaultAudioLanguage")
STATUS = ("privacyStatus", "embeddable", "license", "publicStatsViewable", "selfDeclaredMadeForKids")


class Hold(Exception):
    """This video is left as it is; the reason is reported."""


class Mismatch(Exception):
    """YouTube shows something else than what was sent: stop everything."""


def p(rel):
    return os.path.join(yu.ROOT, rel)


def load(rel, default):
    return json.load(open(p(rel), encoding="utf-8")) if os.path.exists(p(rel)) else default


def save(rel, d):
    os.makedirs(os.path.dirname(p(rel)), exist_ok=True)
    tmp = p(rel) + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(d, f, indent=1, ensure_ascii=False)
    os.replace(tmp, p(rel))


def day():
    from zoneinfo import ZoneInfo
    return datetime.datetime.now(ZoneInfo("America/Los_Angeles")).date().isoformat()   # the allowance is renewed at midnight there


# ---------------- text ----------------
WORDS = {"en": "the and of for with is your this from are", "it": "il che di per con della sono una le gli", "es": "el los las del para con una su por es",
         "fr": "le les des pour avec une est du vos et"}


def detect_lang(text):
    w = re.findall(r"[^\W\d_]+", re.sub(r"https?://\S+|[#@]\w+", " ", text.lower()))
    n = sorted(((sum(w.count(x) for x in v.split()), k) for k, v in WORDS.items()), reverse=True)
    return n[0][1] if n[0][0] >= 2 and n[0][0] >= 1.3 * n[1][0] else None


def compose(text, lang, kind):
    """(new text, what changes in plain words). Nothing is cut: too long, or < and >, is a Hold."""
    k = None if kind == "none" else kind
    t = text.replace("\r\n", "\n"); changes = []
    said = ln.kind_from(t)
    if k is None and said:
        raise Hold("the list says no AI, the description says AI")
    if k and ln.drop_older(t) != t:
        changes.append("older AI sentence replaced")
    if k and not ln.has_exact_line1(t, k, lang):
        changes.append("AI note added")
    if not ln.has_line2(t, lang):
        changes.append("protection line added")
    try:
        new = ln.description_with_notes(t, lang, k)
    except ln.NotesError as e:
        raise Hold(str(e))
    if re.search("[<>]", new):
        raise Hold("the description has a < or > character")
    if new == text.replace("\r\n", "\n").strip():
        return text, []
    return new, changes or ["older wording of a note renewed"]


# ---------------- YouTube ----------------
def token(channel):
    """Sign-in of one channel, or None when there is none. Stops when it belongs to another channel."""
    name = "YT_REFRESH_TOKEN" + ("" if channel == "en" else "_" + channel.upper())
    secret = os.environ.get(name)
    if not secret and channel != "en" and os.environ.get("YT_CLIENT_SECRET"):
        import channel_key
        secret = channel_key.unlock(channel)
        if secret:
            print(f"::add-mask::{secret}")
    if not secret:
        return None
    keep = os.environ.get("YT_REFRESH_TOKEN")
    try:
        os.environ["YT_REFRESH_TOKEN"] = secret
        tok = yu.access_token()
    finally:
        os.environ.pop("YT_REFRESH_TOKEN", None)
        if keep is not None:
            os.environ["YT_REFRESH_TOKEN"] = keep
    if channel != "en":
        yd.right_channel(tok, channel)
    return tok


def get(tok, path, **params):
    return yu.check(requests.get(f"{yu.YT}/{path}", params=params, headers={"Authorization": f"Bearer {tok}"}, timeout=60), f"Read {path}").json()


def own_channel(tok, channel):
    c = get(tok, "channels", part="contentDetails", mine="true").get("items", [])
    if not c or (channel == "en" and c[0]["id"] != CHANNEL):
        sys.exit("The sign-in does not belong to the expected channel: nothing done.")
    return c[0]["id"], c[0]["contentDetails"]["relatedPlaylists"]["uploads"]


def read(tok, vid, channel_id):
    r = get(tok, "videos", part="snippet,status", id=vid).get("items", [])
    if not r:
        raise Hold("not found on YouTube with this sign-in")
    if r[0]["snippet"]["channelId"] != channel_id:
        raise Hold("the video is on another channel")
    return r[0]


def body_for(v, description, ai, lang):
    """Everything that YouTube would clear or reset when it is not sent goes back unchanged."""
    sn, st = v["snippet"], v["status"]
    for k in ("title", "categoryId"):
        if not sn.get(k):
            raise Hold(f"YouTube did not return {k}")
    for k in STATUS[:4]:
        if k not in st:
            raise Hold(f"YouTube did not return {k}, an update would reset it")
    if "defaultAudioLanguage" not in sn and (lang != "en" or not (sn.get("defaultLanguage") or "en").startswith("en")):
        raise Hold("no audio language is set, an update would set it to American English")
    s = {k: sn[k] for k in SNIPPET if k in sn}; s["description"] = description
    t = {k: st[k] for k in STATUS if k in st}
    if ai:
        t["containsSyntheticMedia"] = True
    return {"id": v["id"], "snippet": s, "status": t}


def differences(body, now):
    out = []
    for part, keys in (("snippet", SNIPPET + ("description",)), ("status", STATUS)):
        for k in keys:
            a, b = body[part].get(k), now[part].get(k)
            if k == "description":
                a, b = [(x or "").replace("\r\n", "\n").strip() for x in (a, b)]
            if k == "tags":
                a, b = sorted(a or []), sorted(b or [])
            if k == "defaultAudioLanguage" and a is None:      # was empty: YouTube fills in en-US itself
                continue
            if k not in body[part] and k != "tags":
                continue
            if a != b:
                out.append(k)
    return out


def update(tok, v, description, ai, channel_id, lang):
    body = body_for(v, description, ai, lang)
    r = yu.check(requests.put(f"{yu.YT}/videos", params={"part": "snippet,status"}, json=body, timeout=60,
                              headers={"Authorization": f"Bearer {tok}"}), "Update").json()
    if ai and r.get("status", {}).get("containsSyntheticMedia") is not True:
        raise Mismatch("YouTube did not confirm the synthetic content setting")
    for n in range(4):                       # a reading right after a change can still show the old text
        time.sleep(WAIT)
        d = differences(body, read(tok, v["id"], channel_id))
        if not d:
            return
    raise Mismatch("after the change these fields differ: " + ", ".join(d))


# ---------------- the list ----------------
def targets():
    j = load(LIST, None)
    if not j or not j.get("videos"):
        sys.exit(f"{LIST} is missing or empty: nothing done.")
    rec = load("uploads/uploaded.json", {}).get("uploaded", {}); out, seen = [], set()
    for n, i in enumerate(j["videos"], 1):
        r = rec.get(i.get("record", ""), {}); vid = i.get("id") or r.get("video_id")
        ch = i.get("channel") or r.get("channel") or "en"
        if not re.fullmatch(r"[\w-]{11}", vid or "") or ch not in CHANNELS or i.get("lang") not in ln.LANGS or i.get("kind") not in KINDS:
            sys.exit(f"{LIST}, line {n}: id or record, channel, lang and kind must all be valid. Nothing done.")
        if vid in seen:
            sys.exit(f"{LIST}, line {n}: the same video is there twice. Nothing done.")
        seen.add(vid); out.append({"id": vid, "channel": ch, "lang": i["lang"], "kind": i["kind"]})
    return out


def labelled():
    """Videos whose setting was confirmed: by this tool, or recorded at the upload."""
    return {r["video_id"] for r in load("uploads/uploaded.json", {}).get("uploaded", {}).values() if r.get("ai_label")}


def key(vid):
    return hashlib.sha256(("youtube-notes:" + vid).encode()).hexdigest()[:16]    # the state file names no video


def fingerprint(t):
    """Changes when the video, its kind or the wording changes: then the video is looked at again."""
    k = t["kind"]
    return hashlib.sha256("|".join([t["lang"], k, "" if k == "none" else ln.line1(k, t["lang"]), ln.line2(t["lang"])]).encode()).hexdigest()[:12]


def list_mark(todo):
    """Changes when the list or the wording changes: then a finished job starts again."""
    return hashlib.sha256("|".join(sorted(key(t["id"]) + fingerprint(t) for t in todo)).encode()).hexdigest()[:16]


def due():
    """Videos the daily run may still change today. 0 when it is not switched on, finished, or stopped because YouTube showed something unexpected."""
    a_day = load(PAUSE, {}).get("notes_a_day", 0); st = load(STATE, {})
    if not a_day or not os.path.exists(p(LIST)):
        return 0, "the daily run is not switched on"
    if st.get("stopped"):
        return 0, "::warning::stopped on a difference, a person must look and start it by hand: " + st["stopped"]
    if st.get("finished") == list_mark(targets()):
        return 0, "the list is finished"
    return max(0, min(int(a_day), DAILY_MAX) - st.get("units", {}).get(day(), 0) // UNITS), "daily run"


def plan(v, t, known):
    """(new description, changes, setting must be sent) for one video read from YouTube."""
    if v["status"]["privacyStatus"] not in ("public", "unlisted"):
        raise Hold("the video is private")
    d = v["snippet"].get("description", ""); found = detect_lang(d)
    if found and found != t["lang"]:
        raise Hold(f"the list says {t['lang']}, the description reads as {found}")
    new, changes = compose(d, t["lang"], t["kind"])
    ai = t["kind"] != "none"
    if ai and t["id"] not in known:
        changes = changes + ["synthetic content setting on (not in our records)"]
    return new, changes, ai


def run(mode, most):
    """backup or apply. One pass over the list, at most `most` videos; what is finished is skipped next time."""
    todo = targets(); st = load(STATE, {}); st.setdefault("done", {}); st.setdefault("units", {})
    bk = load(BACKUP, {}); bk.setdefault("_note", "Old descriptions before the notes were added (tools/youtube_notes.py). Public videos only."); bk.setdefault("videos", {})
    known = labelled(); toks = {}; n = collections.Counter(); held, errors, stop, hidden = [], 0, "", 0
    if mode == "apply":
        st.pop("stopped", None); st.pop("finished", None)
    used = lambda u: st["units"].__setitem__(day(), st["units"].get(day(), 0) + u)
    most = min(most, DAILY_MAX, max(0, (DAILY_MAX * UNITS - st["units"].get(day(), 0)) // UNITS)); planned = 0
    for line, t in enumerate(todo, 1):
        k = key(t["id"])
        if st["done"].get(k, {}).get("for") == fingerprint(t):
            n["finished before"] += 1; continue
        if planned >= most:
            n["left for the next run"] += 1; continue
        name, public = f"line {line} of the list", False
        try:
            if t["channel"] not in toks:
                tok = token(t["channel"]); toks[t["channel"]] = (tok, own_channel(tok, t["channel"])[0]) if tok else (None, None)
            tok, cid = toks[t["channel"]]
            if not tok:
                n[f"no sign-in for channel {t['channel']}"] += 1; continue
            v = read(tok, t["id"], cid); used(1); public = v["status"]["privacyStatus"] == "public"
            name = t["id"] if public else f"{v['status']['privacyStatus']} video"
            new, changes, ai = plan(v, t, known | ({t["id"]} if st["done"].get(k, {}).get("setting") else set()))
            if not changes:
                n["nothing to change"] += 1
                if mode == "apply":
                    st["done"][k] = {"for": fingerprint(t), "at": yu.NOW(), "setting": ai}
                continue
            planned += 1
            if mode == "backup":
                n["ready"] += 1
                if public:
                    old = bk["videos"].setdefault(t["id"], {"title": v["snippet"]["title"], "channel": t["channel"], "versions": []})["versions"]
                    if not old or old[-1]["description"] != v["snippet"].get("description", ""):
                        old.append({"at": yu.NOW(), "description": v["snippet"].get("description", "")})
                else:
                    hidden += 1
                continue
            if public and (bk["videos"].get(t["id"], {}).get("versions") or [{}])[-1].get("description") != v["snippet"].get("description", ""):
                raise Hold("no backup of the present text yet")
            body_for(v, new, ai, t["lang"]); used(50)
            update(tok, v, new, ai, cid, t["lang"]); used(1)
            st["done"][k] = {"for": fingerprint(t), "at": yu.NOW(), "setting": ai}; n["changed"] += 1
            yu.say(f"- {name}: {', '.join(changes)}")
        except Hold as e:
            n["left as it is"] += 1; held.append(f"- {name}: left as it is, {e}")
        except yu.StopForToday as e:
            stop = f"YouTube's daily allowance is used up ({e}): the next run goes on from here"; break
        except Mismatch as e:
            errors += 1; stop = f"{name}: {e}. Stopped at once, look at this video first"; st["stopped"] = stop; break
        except Exception as e:
            errors += 1; yu.say(f"- {name}: FAILED {type(e).__name__}" + (f" {str(e)[:200]}" if public else ""))
            if errors >= MAX_ERRORS:
                stop = f"{MAX_ERRORS} errors: stopped"; break
        finally:
            if mode == "apply":
                save(STATE, st)
    if mode == "apply":
        if not stop and not errors and not n["left for the next run"] and not any("no backup" in h for h in held) and not any(x.startswith("no sign-in") for x in n):
            st["finished"] = list_mark(todo); yu.say("The list is finished.")
        save(STATE, st)
    if mode == "backup":
        bk["last_run_not_public_without_file"] = hidden; save(BACKUP, bk)
    for h in held:
        yu.say(h)
    yu.say(f"{mode}: " + (", ".join(f"{b} {a}" for a, b in n.items()) or "nothing to do"))
    if stop:
        yu.say(f"::warning::{stop}")
    return 1 if errors else 0


# ---------------- check ----------------
def all_ids(tok, uploads, extra):
    """The uploads list can skip videos while paging, so it is read with several page sizes and joined with the ids in our records."""
    ids, total = {}, 0
    for size in (50, 37, 23):
        page = None
        while True:
            r = get(tok, "playlistItems", part="contentDetails", playlistId=uploads, maxResults=size, **({"pageToken": page} if page else {}))
            total = r.get("pageInfo", {}).get("totalResults", 0)
            ids.update({i["contentDetails"]["videoId"]: 1 for i in r.get("items", [])}); page = r.get("nextPageToken")
            if not page:
                break
        if len(ids) >= total:
            break
    return list({**ids, **dict.fromkeys(extra)}), total


def check():
    rec = load("uploads/uploaded.json", {}).get("uploaded", {}); known = labelled()
    listed = {t["id"]: t for t in targets()} if os.path.exists(p(LIST)) else {}
    done = load(STATE, {}).get("done", {})
    out = {"_note": "Read only (tools/youtube_notes.py check). Public videos only; the others are counted. setting: from our records, YouTube does not tell it on reading.",
           "read_at": yu.NOW(), "channels": {}, "public": []}
    for ch in CHANNELS:
        tok = token(ch)
        if not tok:
            out["channels"][ch] = {"read": False, "reason": "no sign-in"}; yu.say(f"- {ch}: no sign-in, not read"); continue
        cid, uploads = own_channel(tok, ch); c = collections.Counter()
        extra = [r["video_id"] for r in rec.values() if r.get("channel", "en") == ch] + [i for i, t in listed.items() if t["channel"] == ch]
        ids, total = all_ids(tok, uploads, extra); seen = 0
        for a in range(0, len(ids), 50):
            for v in get(tok, "videos", part="snippet,status,localizations", id=",".join(ids[a:a + 50])).get("items", []):
                if v["snippet"]["channelId"] != cid:
                    continue
                seen += 1; pv = v["status"]["privacyStatus"]; c[pv] += 1
                if pv == "private":
                    continue
                d = v["snippet"].get("description", ""); t = listed.get(v["id"])
                lang = t["lang"] if t else detect_lang(d) or (v["snippet"].get("defaultAudioLanguage") or v["snippet"].get("defaultLanguage") or ch)[:2]
                lang = lang if lang in ln.LANGS else ch
                kind = t["kind"] if t else ln.kind_from(d) or "not known"
                l2 = ln.has_line2(d, lang); ks = ("presenter", "presenter_m") if kind.startswith("presenter") else ("voice", "presenter", "presenter_m")
                l1 = "yes" if any(ln._flat(ln.line1(k, lang)) in ln._flat(d) for k in ks) else "older wording" if kind in KINDS[:3] and ln.has_line1(d, kind, lang) else "no"
                on = v["id"] in known or bool(done.get(key(v["id"]), {}).get("setting"))
                try:
                    change = plan(v, t or {"id": v["id"], "lang": lang, "kind": kind}, known | ({v["id"]} if on else set()))[1] if kind != "not known" else ["not known whether AI was used: needs a decision"]
                except Hold as e:
                    change = [f"held: {e}"]
                c[f"{pv}: AI note {l1}"] += 1; c[f"{pv}: protection line {'yes' if l2 else 'no'}"] += 1; c[f"{pv}: would change"] += bool(change)
                c[f"{pv}: has translated descriptions"] += len([x for x in v.get("localizations", {}) if x.split('-')[0] != lang]) > 0
                if pv == "public":
                    out["public"].append({"id": v["id"], "title": v["snippet"]["title"], "channel": ch, "language": lang, "language_on_youtube": v["snippet"].get("defaultAudioLanguage") or v["snippet"].get("defaultLanguage"),
                                          "kind": kind, "line1": l1, "line2": l2, "setting": "on (our records)" if on else "not known", "would_change": change})
        out["channels"][ch] = {"read": True, "total_reported": total, "read_videos": seen, "complete": seen >= total, "counts": {k: n for k, n in sorted(c.items()) if n}}
        yu.say(f"- {ch}: {json.dumps(out['channels'][ch])}")
    save(CHECK, out)
    return 0


def main(argv=None):
    a = argparse.ArgumentParser(); a.add_argument("mode", choices=["check", "due", "backup", "apply"])
    a.add_argument("--confirm", default=""); a.add_argument("--max", type=int, default=DAILY_DEFAULT)
    a = a.parse_args(argv); rc = 1
    if a.mode == "due":
        most, why = due(); print(why, file=sys.stderr); print(most); return 0
    try:
        if a.mode != "check" and a.confirm != "APPLY":
            sys.exit("--confirm APPLY is missing: nothing done.")
        if a.max < 1:
            sys.exit("--max must be 1 or more: nothing done.")
        rc = check() if a.mode == "check" else run(a.mode, a.max)
    except yu.StopForToday as e:
        yu.say(f"::warning::YouTube's daily allowance is used up ({e}): nothing was changed, try after 08:00 UTC"); rc = 0
    except Exception as e:      # the public log must not show an address with the ids of videos that are not public
        yu.say(f"::error::{a.mode} stopped: {type(e).__name__}")
    finally:
        if os.environ.get("GITHUB_STEP_SUMMARY") and yu.REPORT:
            open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8").write(f"## YouTube notes, {a.mode}\n\n" + "\n".join(yu.REPORT) + "\n")
    return rc


if __name__ == "__main__":
    sys.exit(main())
