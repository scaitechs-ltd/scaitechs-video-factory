#!/usr/bin/env python3
"""Upload ready-made videos listed in a job file (e.g. academy/<name>/job.json) to the SCAITECHS LTD YouTube channel.

Each item: name, file (MP4 in this repo), title, description, tags, playlist, captions [{lang, name, file}].
Items already in uploads/uploaded.json are skipped, so a re-run never duplicates a video.
Reuses the auth, resumable upload and playlist code of tools/youtube_upload.py.
usage: python3 tools/youtube_upload_direct.py academy/cafm-eam-welcome/job.json
"""
import json, os, sys
import requests
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import youtube_upload as yu

ROOT = yu.ROOT


def captions(tok, vid, path, lang, name):
    meta = json.dumps({"snippet": {"videoId": vid, "language": lang, "name": name}})
    b = "scaitechs-captions-boundary"
    body = (f"--{b}\r\nContent-Type: application/json; charset=UTF-8\r\n\r\n{meta}\r\n"
            f"--{b}\r\nContent-Type: application/octet-stream\r\n\r\n").encode() + open(path, "rb").read() + f"\r\n--{b}--\r\n".encode()
    yu.check(requests.post(f"{yu.YT_UP}/captions", params={"uploadType": "multipart", "part": "snippet"}, data=body, timeout=300,
                           headers={"Authorization": f"Bearer {tok}", "Content-Type": f"multipart/related; boundary={b}"}),
             f"Captions {lang}")


def main(job_path):
    for s in ("YT_CLIENT_ID", "YT_CLIENT_SECRET", "YT_REFRESH_TOKEN"):
        if not os.environ.get(s):
            sys.exit(f"Secret {s} is not set: nothing uploaded.")
    job = json.load(open(os.path.join(ROOT, job_path), encoding="utf-8"))
    state = json.load(open(yu.STATE, encoding="utf-8")) if os.path.exists(yu.STATE) else {}
    state.setdefault("uploaded", {}); state.setdefault("state", {})
    privacy = job.get("privacy", "public")
    tok = yu.access_token()
    failed = False
    for it in job["items"]:
        name = it["name"]
        if name in state["uploaded"]:
            rec = state["uploaded"][name]
            yu.say(f"- {name}: already uploaded ({rec['url']}), not uploaded again")
            if it.get("playlist") and not rec.get("playlist"):  # finish a playlist step that failed last time
                try:
                    yu.add_to_playlist(tok, yu.playlist_id(tok, it["playlist"], state, privacy), rec["video_id"])
                    rec["playlist"] = it["playlist"]; yu.save(state)
                    yu.say(f"  added to playlist '{it['playlist']}'")
                except Exception as e:
                    failed = True; yu.say(f"  playlist FAILED: {e}")
            continue
        try:
            v = yu.upload_video(tok, os.path.join(ROOT, it["file"]), it["title"], it["description"], it.get("tags", []), privacy)
            vid = v["id"]
            rec = {"video_id": vid, "url": f"https://youtu.be/{vid}", "title": it["title"], "uploaded_at": yu.NOW(),
                   "privacy_requested": privacy, "privacy_now": v.get("status", {}).get("privacyStatus", ""),
                   "review": "direct upload, job " + job_path, "captions": False, "playlist": ""}
            state["uploaded"][name] = rec; yu.save(state)
            yu.say(f"- {name}: uploaded {rec['url']} ({rec['privacy_now'] or privacy})")
            for c in it.get("captions", []):
                try:
                    captions(tok, vid, os.path.join(ROOT, c["file"]), c["lang"], c["name"]); rec["captions"] = True
                    yu.say(f"  captions {c['lang']} added")
                except Exception as e:
                    failed = True; yu.say(f"  captions {c['lang']} FAILED: {e}")
            if it.get("playlist"):
                try:
                    pid = yu.playlist_id(tok, it["playlist"], state, privacy)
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
