#!/usr/bin/env python3
"""Upload ready-made videos listed in a job file (e.g. academy/<name>/job.json) to the SCAITECHS LTD YouTube channel.

Each item: name, file, title, description, tags, playlist, captions [{lang, name, file}], ai_label (true/false).
file (video or captions) is a path in this repo, or the https address of a file in the website storage (STORAGE).
ai_label true switches on YouTube's own "altered or synthetic content" label after the upload.
Items already in uploads/uploaded.json are skipped, so a re-run never duplicates a video.
Reuses the auth, resumable upload and playlist code of tools/youtube_upload.py.
A job with "channel": "it", "es" or "fr" goes to that language channel. It signs in with YT_REFRESH_TOKEN_IT, _ES or _FR,
or with the locked sign-in in uploads/channel_keys (tools/channel_key.py),
and stops before any upload when the sign-in does not belong to the expected channel.
{{url:NAME}} in a description becomes the address of the video NAME uploaded earlier.
usage: python3 tools/youtube_upload_direct.py academy/cafm-eam-welcome/job.json
"""
import json, os, re, sys, tempfile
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


def main(job_path):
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
        name = it["name"]
        if name in state["uploaded"]:
            rec = state["uploaded"][name]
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
            if it.get("captions") and rec.get("captions") is False:
                for c in it["captions"]:
                    try:
                        captions(tok, rec["video_id"], local(c["file"], dest), c["lang"], c["name"]); rec["captions"] = True; yu.save(state)
                        yu.say(f"  captions {c['lang']} added")
                    except Exception as e:
                        failed = True; yu.say(f"  captions {c['lang']} FAILED: {e}")
            continue
        try:
            # fetch everything first, so a missing file never leaves a half-finished video on the channel
            video = local(it["file"], dest)
            subs = [(c, local(c["file"], dest)) for c in it.get("captions", [])]
            v = yu.upload_video(tok, video, it["title"], fill_links(it["description"], state), it.get("tags", []), privacy, it.get("language") or "en-GB", bool(it.get("ai_label")))
            vid = v["id"]
            rec = {"video_id": vid, "url": f"https://youtu.be/{vid}", "title": it["title"], "uploaded_at": yu.NOW(),
                   "privacy_requested": privacy, "privacy_now": v.get("status", {}).get("privacyStatus", ""),
                   "review": "direct upload, job " + job_path, "captions": False, "playlist": "", **({"channel": channel} if channel else {})}
            state["uploaded"][name] = rec; yu.save(state)
            yu.say(f"- {name}: uploaded {rec['url']} ({rec['privacy_now'] or privacy})")
            if it.get("ai_label") and v.get("status", {}).get("containsSyntheticMedia") is True:
                rec["ai_label"] = True; yu.save(state)  # YouTube confirmed the label sent with the upload
                yu.say("  AI label set with the upload")
            elif it.get("ai_label"):
                try:
                    ai_label(tok, vid, rec["privacy_now"] or privacy); rec["ai_label"] = True
                    yu.say("  AI label set")
                except Exception as e:
                    failed = True; yu.say(f"  AI label FAILED: {e}")
            for c, sub in subs:
                try:
                    captions(tok, vid, sub, c["lang"], c["name"]); rec["captions"] = True
                    yu.say(f"  captions {c['lang']} added")
                except Exception as e:
                    failed = True; yu.say(f"  captions {c['lang']} FAILED: {e}")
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
    main(sys.argv[1])
