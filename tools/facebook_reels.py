#!/usr/bin/env python3
"""Post reels from a queue to a Facebook Page (v1.0, 26 Dec 2026).
usage: facebook_reels.py QUEUE POSTED --count N [--publish]
Without --publish it only checks the queue and the video links. Each reel is posted once; the record file is
saved after every reel. A reel whose subject is in status/content_holds.json is left out.
env: FB_PAGE_ID, FB_PAGE_TOKEN (repository secret). Nothing secret is printed.
Provided as internal tooling without warranty. SCAITECHS LTD."""
import argparse, json, os, re, sys, time
import requests

V = "v26.0"
G = f"https://graph.facebook.com/{V}"
R = f"https://rupload.facebook.com/video-upload/{V}"
DAILY = 30  # Facebook's own cap on reels posted this way in 24 hours


def held(name, holds):
    m = re.match(r"NW_(\d+)", name)
    keys = {re.sub(r"_60s.*|_R\d.*", "", name)} | ({f"LIB_Ep{m[1]}"} if m else set())
    return bool(keys & set(holds))


def ok(r, what):
    try:
        d = r.json()
    except ValueError:
        d = {}
    if r.status_code >= 400 or "error" in d:
        e = d.get("error", {})
        raise RuntimeError(f"{what}: HTTP {r.status_code} code {e.get('code')} {e.get('message', '')[:200]}")
    return d


def post(item, page, tok):
    auth = {"Authorization": f"OAuth {tok}"}
    s = ok(requests.post(f"{G}/{page}/video_reels", data={"upload_phase": "start"}, headers=auth, timeout=60), "Start")
    vid = s["video_id"]
    ok(requests.post(f"{R}/{vid}", headers={**auth, "file_url": item["video"]}, timeout=300), "Transfer")
    ok(requests.post(f"{G}/{page}/video_reels", headers=auth, timeout=60, data={
        "upload_phase": "finish", "video_id": vid, "video_state": "PUBLISHED",
        "title": item["title"], "description": item["text"]}), "Publish")
    return vid


def wait(vid, tok):
    phase = "unknown"
    for _ in range(40):
        s = ok(requests.get(f"{G}/{vid}", params={"fields": "status"},
                            headers={"Authorization": f"OAuth {tok}"}, timeout=60), "Status").get("status", {})
        phase = s.get("publishing_phase", {}).get("status", "unknown")
        if phase == "complete":
            return phase
        if "error" in (phase, s.get("video_status"), s.get("processing_phase", {}).get("status")):
            return "error"
        time.sleep(15)
    return phase


def main():
    a = argparse.ArgumentParser()
    a.add_argument("queue"); a.add_argument("posted")
    a.add_argument("--count", type=int, default=1); a.add_argument("--publish", action="store_true")
    a = a.parse_args()
    queue, done = json.load(open(a.queue)), json.load(open(a.posted))
    holds = json.load(open("status/content_holds.json"))["holds"]
    recent = sum(1 for x in done.values() if time.time() - x["at"] < 86400)
    n = max(0, min(a.count, DAILY - recent))
    todo = [i for i in queue if i["id"] not in done and not held(i["id"], holds)][:n]
    print(f"{len(queue)} in the queue, {len(done)} posted, {recent} in the last 24 hours, {len(todo)} now")
    if a.publish and not (os.environ.get("FB_PAGE_ID") and os.environ.get("FB_PAGE_TOKEN")):
        sys.exit("The Facebook approval is not in place: FB_PAGE_ID or FB_PAGE_TOKEN is missing")
    bad = 0
    for i in todo:
        h = requests.head(i["video"], timeout=60)
        if h.status_code != 200:
            print(f"SKIPPED {i['id']}: video link answers {h.status_code}"); bad += 1; continue
        if not a.publish:
            print(f"READY {i['id']} {int(h.headers.get('Content-Length', 0)) // 1024} KB: {i['title']}"); continue
        vid = post(i, os.environ["FB_PAGE_ID"], os.environ["FB_PAGE_TOKEN"])
        done[i["id"]] = {"video_id": vid, "at": int(time.time()), "state": "sent"}
        json.dump(done, open(a.posted, "w"), indent=1)
        done[i["id"]]["state"] = wait(vid, os.environ["FB_PAGE_TOKEN"])
        json.dump(done, open(a.posted, "w"), indent=1)
        print(f"{done[i['id']]['state'].upper()} {i['id']} https://www.facebook.com/reel/{vid}")
        bad += done[i["id"]]["state"] == "error"
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
