#!/usr/bin/env python3
"""Upload ready-made videos listed in a job file (e.g. academy/<name>/job.json) to the SCAITECHS LTD YouTube channel.

Each item: name, file, title, description, tags, playlist, captions [{lang, name, file}], ai_label (true/false).
The AI note and the protection line of data/legal_notes.json are added at the upload (youtube_upload.upload_video); no need to write them in
the job. ai_label must be given: true for an AI voice or presenter, false only for a real person's own voice. Optional ai_kind: presenter,
presenter_m (a man) or voice; not given = read from what the description says.
file (video or captions) is a path in this repo, or the https address of a file in the website storage (STORAGE).
ai_label true switches on YouTube's own "altered or synthetic content" label after the upload.
Items already in uploads/uploaded.json are skipped, so a re-run never duplicates a video.
Reuses the auth, resumable upload and playlist code of tools/youtube_upload.py.
A job with "channel": "it", "es" or "fr" goes to that language channel. It signs in with YT_REFRESH_TOKEN_IT, _ES or _FR,
or with the locked sign-in from private storage (tools/channel_key.py),
and stops before any upload when the sign-in does not belong to the expected channel.
{{url:NAME}} in a description becomes the address of the video NAME uploaded earlier.
usage: python3 tools/youtube_upload_direct.py academy/cafm-eam-welcome/job.json
       python3 tools/youtube_upload_direct.py --captions-waiting     only the subtitles that had to wait ("captions_waiting" in uploads/uploaded.json)
"""
import glob, json, os, re, sys, tempfile
import requests
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import youtube_upload as yu

ROOT = yu.ROOT
STORAGE = "https://scaitechsvideos.blob.core.windows.net/videos/"


HANDLES = {"it": "@scaitechsltd-it", "es": "@scaitechsltd-es", "fr": "@scaitechsltd-fr"}


def right_channel(tok, code):
    r = yu.check(requests.get(f"{yu.YT}/channels", params={"part": "snippet", "mine": "true"}, timeout=60,
                              headers={"Authorization": f"Bearer {tok}"}), "Read own channel").json()
    found = [c["snippet"].get("customUrl", "").lower() for c in r.get("items", [])]
    if found != [HANDLES[code]]:
        sys.exit(f"The sign-in belongs to {found or 'no channel'}, not to {HANDLES[code]}: nothing uploaded.")


def fill_links(text, state):
    def one(m):
        rec = state["uploaded"].get(m.group(1))
        if not rec:
            raise RuntimeError(f"the linked video {m.group(1)} is not uploaded yet")
        return rec["url"]
    return re.sub(r"\{\{url:([^}]+)\}\}", one, text)


def local(ref, dest):
    """Path in this repo, or a file of the public website storage downloaded to dest. No other address is accepted."""
    if "://" not in ref:
        return os.path.join(ROOT, ref)
    if not ref.startswith(STORAGE) or "?" in ref or ".." in ref:
        raise RuntimeError("file address is not in the website storage")
    out = os.path.join(dest, os.path.basename(ref))
    with requests.get(ref, stream=True, timeout=1800, allow_redirects=False) as r:
        if r.status_code != 200:
            raise RuntimeError(f"website storage answered {r.status_code} for {os.path.basename(ref)}")
        with open(out, "wb") as f:
            for part in r.iter_content(4 * 1024 * 1024):
                f.write(part)
    if os.path.getsize(out) < (100_000 if ref.endswith(".mp4") else 20):
        raise RuntimeError(f"{os.path.basename(ref)} from the website storage is too small")
    return out


def ai_label(tok, vid, privacy):
    yu.check(requests.put(f"{yu.YT}/videos", params={"part": "status"}, headers={"Authorization": f"Bearer {tok}"}, timeout=60,
                          json={"id": vid, "status": {"privacyStatus": privacy, "selfDeclaredMadeForKids": False,
                                                      "embeddable": True, "containsSyntheticMedia": True}}), "AI label")


def captions(tok, vid, path, lang, name):
    meta = json.dumps({"snippet": {"videoId": vid, "language": lang, "name": name}})
    b = "scaitechs-captions-boundary"
    body = (f"--{b}\r\nContent-Type: application/json; charset=UTF-8\r\n\r\n{meta}\r\n"
            f"--{b}\r\nContent-Type: application/octet-stream\r\n\r\n").encode() + open(path, "rb").read() + f"\r\n--{b}--\r\n".encode()
    yu.check(requests.post(f"{yu.YT_UP}/captions", params={"uploadType": "multipart", "part": "snippet"}, data=body, timeout=300,
                           headers={"Authorization": f"Bearer {tok}", "Content-Type": f"multipart/related; boundary={b}"}),
             f"Captions {lang}")


STOPPED = []      # filled when the daily allowance is used up


def captions_step(tok, rec, state, todo):
    """todo: [(language, name, function that gives the file)]. What is not added stays in captions_waiting. Returns False when one failed."""
    ok = True; rec["captions_waiting"] = [l for l, _, _ in todo]
    for lang, name, path in todo:
        if yu.captions_paused():
            yu.say(f"  captions {lang} wait (status/youtube_captions_pause.json), added later by the daily run"); continue
        try:
            captions(tok, rec["video_id"], path(), lang, name)
        except yu.StopForToday as e:
            STOPPED.append(str(e)); ok = False; yu.say(f"  captions {lang} wait: {e}"); break
        except Exception as e:
            if "captionExists" not in str(e):      # already there = the wanted end state
                ok = False; yu.say(f"  captions {lang} FAILED: {e}"); continue
        rec["captions"] = True; rec["captions_waiting"].remove(lang); yu.save(state); yu.say(f"  captions {lang} added")
    if not rec["captions_waiting"]:
        rec.pop("captions_waiting")
    yu.save(state)
    return ok


def captions_waiting():
    """Every video with captions_waiting, oldest first. Stops when the allowance is used up; the next run goes on."""
    if yu.captions_paused():
        yu.say("Subtitles are paused: nothing done."); return 0
    rec = json.load(open(yu.STATE, encoding="utf-8")).get("uploaded", {}) if os.path.exists(yu.STATE) else {}; rc = 0
    names = [n for n, r in rec.items() if r.get("captions_waiting")]; own = os.environ.get("YT_REFRESH_TOKEN", "")
    yu.say(f"{len(names)} videos wait for subtitles")
    jobs = dict.fromkeys(m.group(1) for n in names for m in [re.match(r"direct upload, job (\S+)", rec[n].get("review", ""))] if m)
    for job in jobs:
        try:
            main(job, True)
        except (SystemExit, OSError, ValueError) as e:
            rc = 1; yu.say(f"- {job}: not finished ({type(e).__name__})")
        finally:
            os.environ["YT_REFRESH_TOKEN"] = own       # a job of a language channel signs in with another one
        if STOPPED:
            return rc
    rest = [n for n in names if not rec[n].get("review", "").startswith("direct upload") and glob.glob(os.path.join(ROOT, "publish", f"{n}_captions_v*.srt"))]
    if rest:
        state = json.load(open(yu.STATE, encoding="utf-8")); tok = yu.access_token()
        for n in rest:
            rc |= not captions_step(tok, state["uploaded"][n], state, [("en-GB", "English (United Kingdom)", lambda: yu.captions_for(n, "", tempfile.gettempdir()))])
            if STOPPED:
                break
    return int(rc)


def main(job_path, only_captions=False):
    job = json.load(open(os.path.join(ROOT, job_path), encoding="utf-8"))
    channel = job.get("channel", "")
    if channel:
        if channel not in HANDLES:
            sys.exit(f"Unknown channel {channel}: nothing uploaded.")
        secret = f"YT_REFRESH_TOKEN_{channel.upper()}"
        if not os.environ.get(secret) and os.environ.get("YT_CLIENT_SECRET"):
            import channel_key
            os.environ[secret] = channel_key.unlock(channel)
            if os.environ[secret]:
                print(f"::add-mask::{os.environ[secret]}")
        if not os.environ.get(secret):
            sys.exit(f"Secret {secret} is not set: nothing uploaded.")
        os.environ["YT_REFRESH_TOKEN"] = os.environ[secret]
    for s in ("YT_CLIENT_ID", "YT_CLIENT_SECRET", "YT_REFRESH_TOKEN"):
        if not os.environ.get(s):
            sys.exit(f"Secret {s} is not set: nothing uploaded.")
    state = json.load(open(yu.STATE, encoding="utf-8")) if os.path.exists(yu.STATE) else {}
    state.setdefault("uploaded", {}); state.setdefault("state", {})
    privacy = job.get("privacy", "public")
    tok = yu.access_token()
    lists = state
    if channel:
        right_channel(tok, channel)
        lists = state.setdefault("channels", {}).setdefault(channel, {})  # each channel has its own playlists
    failed = False
    dest = tempfile.mkdtemp()
    for it in job["items"]:
        labelled = it.get("ai_label") is not False
        name = it["name"]
        if name in state["uploaded"]:
            rec = state["uploaded"][name]
            if only_captions and not rec.get("captions_waiting"):
                continue
            yu.say(f"- {name}: already uploaded ({rec['url']}), not uploaded again")
            if it.get("playlist") and not rec.get("playlist"):  # finish a playlist step that failed last time
                try:
                    yu.add_to_playlist(tok, yu.playlist_id(tok, it["playlist"], lists, privacy), rec["video_id"])
                    rec["playlist"] = it["playlist"]; yu.save(state)
                    yu.say(f"  added to playlist '{it['playlist']}'")
                except Exception as e:
                    failed = True; yu.say(f"  playlist FAILED: {e}")
            # finish an AI label or captions step that failed last time (daily allowance used up)
            if it.get("ai_label") and not rec.get("ai_label"):
                try:
                    ai_label(tok, rec["video_id"], rec["privacy_now"] or privacy); rec["ai_label"] = True; yu.save(state)
                    yu.say("  AI label set")
                except Exception as e:
                    failed = True; yu.say(f"  AI label FAILED: {e}")
            if it.get("captions") and (rec.get("captions") is False or rec.get("captions_waiting")):
                wait = rec.get("captions_waiting") or [c["lang"] for c in it["captions"]]
                failed |= not captions_step(tok, rec, state, [(c["lang"], c["name"], lambda c=c: local(c["file"], dest)) for c in it["captions"] if c["lang"] in wait])
                if STOPPED:
                    break
            continue
        if only_captions:
            continue
        try:
            # 1 Jan 2027: no guess about AI. Without an answer the film is not uploaded, so a real person's film never gets a false AI note
            if not isinstance(it.get("ai_label"), bool):
                raise RuntimeError("say ai_label true (AI voice or presenter) or false (a real person's own voice and face)")
            # fetch everything first, so a missing file never leaves a half-finished video on the channel
            video = local(it["file"], dest)
            subs = [(c, local(c["file"], dest)) for c in it.get("captions", [])]
            v = yu.upload_video(tok, video, it["title"], fill_links(it["description"], state), it.get("tags", []), privacy, it.get("language") or channel or "en-GB", it.get("ai_label"), it.get("ai_kind"))
            vid = v["id"]
            rec = {"video_id": vid, "url": f"https://youtu.be/{vid}", "title": it["title"], "uploaded_at": yu.NOW(),
                   "privacy_requested": privacy, "privacy_now": v.get("status", {}).get("privacyStatus", ""),
                   "review": "direct upload, job " + job_path, "captions": False, "playlist": "", **({"channel": channel} if channel else {})}
            state["uploaded"][name] = rec; yu.save(state)
            yu.say(f"- {name}: uploaded {rec['url']} ({rec['privacy_now'] or privacy})")
            if labelled and v.get("status", {}).get("containsSyntheticMedia") is True:
                rec["ai_label"] = True; yu.save(state)  # YouTube confirmed the label sent with the upload
                yu.say("  AI label set with the upload")
            elif labelled:
                try:
                    ai_label(tok, vid, rec["privacy_now"] or privacy); rec["ai_label"] = True
                    yu.say("  AI label set")
                except Exception as e:
                    failed = True; yu.say(f"  AI label FAILED: {e}")
            if subs:
                failed |= not captions_step(tok, rec, state, [(c["lang"], c["name"], lambda s=s: s) for c, s in subs])
            if it.get("playlist"):
                try:
                    pid = yu.playlist_id(tok, it["playlist"], lists, privacy)
                    try:
                        yu.add_to_playlist(tok, pid, vid)
                    except Exception:
                        __import__("time").sleep(20); yu.add_to_playlist(tok, pid, vid)
                    rec["playlist"] = it["playlist"]
                    yu.say(f"  added to playlist '{it['playlist']}'")
                except Exception as e:
                    failed = True; yu.say(f"  playlist FAILED: {e}")
            yu.save(state)
        except yu.StopForToday as e:
            failed = True; yu.say(f"Stopped: {e}. Re-run after the quota reset (midnight Pacific time)."); break
        except Exception as e:
            failed = True; yu.say(f"- {name}: FAILED: {e}")
    yu.finish(state)
    if failed:
        sys.exit(1)


if __name__ == "__main__":
    sys.exit(captions_waiting() if sys.argv[1] == "--captions-waiting" else main(sys.argv[1]))
