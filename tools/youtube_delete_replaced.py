#!/usr/bin/env python3
"""Delete YouTube videos that have a corrected version, listed by name in a file with {"replaced": [{"old": NAME, "new": NAME}]}.

An old video is deleted only when all of this is true at that moment:
both names are in uploads/uploaded.json, the new one has its AI label and captions, YouTube says that the new one is public
and processed, and the title of the old one on YouTube is the title in the record. At most 10 videos in one run.
The record of the old video stays, marked "deleted", so it is never uploaded again.
usage: python3 tools/youtube_delete_replaced.py academy/<name>/replaced.json
"""
import json, os, sys
import requests
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import youtube_upload as yu

CHANNEL = "UC5Eg5jmHtVrcqAsgqX5Pr9A"


def why_not(old, new, old_live, new_live):
    """Reason not to delete, or an empty text."""
    if not old or not new: return "a name is missing in the upload record"
    if old["video_id"] == new["video_id"]: return "old and new are the same video"
    if not (new.get("ai_label") and new.get("captions")): return "the new version has no AI label or captions yet"
    if not new_live: return "the new version is not on YouTube"
    if new_live["snippet"]["channelId"] != CHANNEL: return "the new version is on another channel"
    s = new_live["status"]
    if s.get("privacyStatus") != "public" or s.get("uploadStatus") != "processed": return f"the new version is {s.get('privacyStatus')}, {s.get('uploadStatus')}"
    if not old_live: return "the old version is not on YouTube any more"
    if old_live["snippet"]["channelId"] != CHANNEL: return "the old version is on another channel"
    if old_live["snippet"]["title"] != old["title"]: return "the title of the old version is not the one in the record"
    return ""


def main(path):
    pairs = json.load(open(os.path.join(yu.ROOT, path), encoding="utf-8"))["replaced"]
    if not 0 < len(pairs) <= 10: sys.exit("One run deletes 1 to 10 videos: nothing done.")
    state = json.load(open(yu.STATE, encoding="utf-8")); up = state["uploaded"]
    head = {"Authorization": f"Bearer {yu.access_token()}"}; bad = False
    for p in pairs:
        old, new = up.get(p["old"]), up.get(p["new"])
        if old and old.get("privacy_now") == "deleted": yu.say(f"- {p['old']}: already deleted"); continue
        ids = ",".join(r["video_id"] for r in (old, new) if r)
        live = {v["id"]: v for v in yu.check(requests.get(f"{yu.YT}/videos", params={"part": "snippet,status", "id": ids}, headers=head, timeout=60),
                                             "Read videos").json().get("items", [])}
        no = why_not(old, new, live.get(old["video_id"]) if old else None, live.get(new["video_id"]) if new else None)
        if no: bad = True; yu.say(f"- {p['old']}: NOT deleted, {no}"); continue
        try:
            yu.check(requests.delete(f"{yu.YT}/videos", params={"id": old["video_id"]}, headers=head, timeout=60), "Delete")
        except Exception as e:
            bad = True; yu.say(f"- {p['old']}: delete FAILED: {e}"); continue
        old.update(privacy_now="deleted", deleted_at=yu.NOW(), replaced_by=new["video_id"]); yu.save(state)
        yu.say(f"- {p['old']}: deleted, new version {new['url']}")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main(sys.argv[1])
