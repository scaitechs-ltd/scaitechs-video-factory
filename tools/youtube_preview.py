#!/usr/bin/env python3
"""Put freshly rendered English previews on YouTube as UNLISTED, so Flavio can watch them on any device.

Unlisted = not in search, not on the channel page, not in any playlist, no subscriber notification:
only someone with the link can watch. Nothing here makes a video public. After Flavio's OK the same
YouTube video is switched to public (one privacy change), so each video is uploaded only once.

usage: python3 tools/youtube_preview.py <folder with the run's MP4s> <source run id>
Skips non-English files (_IT/_ES/_FR/_DE) and any file already uploaded with the same size
(status/previews.json), so re-runs never duplicate. Writes status/previews.json and a link list.
env: YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN, optional NTFY_TOPIC.
"""
import glob, json, os, re, sys, datetime
import requests
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import youtube_upload as yu

ROOT = yu.ROOT
STATE = os.path.join(ROOT, "status", "previews.json")
NOT_EN = re.compile(r"_(IT|ES|FR|DE|it|es|fr|de)(_|\.|$)")
NOW = lambda: datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

DESC = ("PREVIEW FOR INTERNAL REVIEW - not published. Unlisted: only people with this link can watch.\n"
        "SCAITECHS LTD. Content is general guidance only; no responsibility is accepted for errors in "
        "calculations, information or advice.")


def main(folder, run_id):
    for s in ("YT_CLIENT_ID", "YT_CLIENT_SECRET", "YT_REFRESH_TOKEN"):
        if not os.environ.get(s):
            sys.exit(f"Secret {s} is not set: nothing uploaded.")
    state = json.load(open(STATE)) if os.path.exists(STATE) else {}
    files = sorted(glob.glob(os.path.join(folder, "**", "*.mp4"), recursive=True))
    todo = []
    for f in files:
        name = os.path.splitext(os.path.basename(f))[0]
        if NOT_EN.search(name):
            print(f"- {name}: not English, skipped"); continue
        if "bsad" in name.lower():
            print(f"- {name}: Building Safety not approved yet, skipped"); continue
        size = os.path.getsize(f)
        if state.get(name, {}).get("bytes") == size:
            print(f"- {name}: already on YouTube {state[name]['url']}"); continue
        todo.append((name, f, size))
    if not todo:
        print("Nothing new to preview."); return
    tok = yu.access_token()
    lines = []
    for name, f, size in todo:
        title = "PREVIEW - " + name.replace("_", " ")
        try:
            v = yu.upload_video(tok, f, title, DESC, [], "unlisted")
        except Exception as e:  # quota or upload error: stop cleanly, next run carries on
            print(f"- {name}: stopped ({e}); the rest goes next run"); break
        vid = v["id"]
        state[name] = {"video_id": vid, "url": f"https://youtu.be/{vid}", "bytes": size,
                       "privacy": v.get("status", {}).get("privacyStatus", "unlisted"),
                       "source_run": run_id, "uploaded": NOW(), "review": "waiting for Flavio"}
        lines.append(f"{name}: https://youtu.be/{vid}")
        print(f"- {name}: https://youtu.be/{vid} ({state[name]['privacy']})")
        os.makedirs(os.path.dirname(STATE), exist_ok=True)
        json.dump(state, open(STATE, "w"), indent=1, sort_keys=True)
    if lines:
        with open(os.path.join(ROOT, "status", "previews_latest.txt"), "w") as fh:
            fh.write("\n".join(lines) + "\n")
        summ = os.environ.get("GITHUB_STEP_SUMMARY")
        if summ:
            open(summ, "a").write("## Previews on YouTube (Unlisted)\n" + "\n".join(f"- {l}" for l in lines) + "\n")
        topic = os.environ.get("NTFY_TOPIC")
        if topic:
            try:
                requests.post(f"https://ntfy.sh/{topic}", data="\n".join(lines).encode(), timeout=30,
                              headers={"Title": f"{len(lines)} preview(s) ready to watch", "Tags": "movie_camera"})
            except requests.RequestException:
                pass


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "")
