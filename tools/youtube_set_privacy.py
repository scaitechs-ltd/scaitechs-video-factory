#!/usr/bin/env python3
"""Set the privacy of listed YouTube videos (e.g. take videos offline as private).
usage: python3 tools/youtube_set_privacy.py academy/cafm-eam-welcome/privacy.json
file: {"privacy": "private", "videos": ["<video id>", ...]}"""
import json, os, sys
import requests
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import youtube_upload as yu

job = json.load(open(os.path.join(yu.ROOT, sys.argv[1]), encoding="utf-8"))
tok = yu.access_token(); bad = False
for vid in job["videos"]:
    try:
      # a status update clears what is not sent, so the AI label and the embedding setting are read and sent back
      old = yu.check(requests.get(f"{yu.YT}/videos", params={"part": "status", "id": vid}, timeout=60,
                                  headers={"Authorization": f"Bearer {tok}"}), "Read status").json()["items"][0]["status"]
      keep = {k: old[k] for k in ("embeddable", "license", "publicStatsViewable", "containsSyntheticMedia") if k in old}
      if job.get("ai_label"):
        keep["containsSyntheticMedia"] = True
      for attempt in range(4):
        yu.check(requests.put(f"{yu.YT}/videos", params={"part": "status"}, timeout=60,
                              headers={"Authorization": f"Bearer {tok}"},
                              json={"id": vid, "status": {**keep, "privacyStatus": job["privacy"], "selfDeclaredMadeForKids": False}}),
                 "Set privacy")
        __import__("time").sleep(15)
        r = requests.get(f"{yu.YT}/videos", params={"part": "status", "id": vid}, headers={"Authorization": f"Bearer {tok}"}, timeout=60).json()
        now = r["items"][0]["status"]["privacyStatus"] if r.get("items") else "?"
        yu.say(f"- {vid}: attempt {attempt + 1}, now {now}")
        if now == job["privacy"]: break
      bad |= now != job["privacy"]
    except Exception as e:
        bad = True; yu.say(f"- {vid}: FAILED {e}")
if os.environ.get("GITHUB_STEP_SUMMARY"):
    open(os.environ["GITHUB_STEP_SUMMARY"], "a").write("## YouTube privacy\n\n" + "\n".join(yu.REPORT) + "\n")
sys.exit(1 if bad else 0)
