#!/usr/bin/env python3
"""One-off, 22 Dec 2026: set the previews listed in an old commit to Private.
This repository is public: prints counts only, never a video id, link or title.
Changes a video only if it is on our channel, titled 'PREVIEW - ...' and still unlisted."""
import base64, collections, json, os, re, sys, time
import requests

YT = "https://www.googleapis.com/youtube/v3"
CHANNEL = "UC5Eg5jmHtVrcqAsgqX5Pr9A"
EXPECTED = 92


def reason(r):
    try:
        return ",".join(sorted({e.get("reason", "?") for e in r.json()["error"]["errors"]}))
    except Exception:
        return "unknown"


def main():
    r = requests.get(f"https://api.github.com/repos/{os.environ['GITHUB_REPOSITORY']}/contents/status/previews.json",
                     params={"ref": os.environ["SOURCE_SHA"]}, timeout=60,
                     headers={"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}"})
    if r.status_code != 200:
        sys.exit(f"Could not read the list ({r.status_code})")
    ids = sorted({v["video_id"] for v in json.loads(base64.b64decode(r.json()["content"])).values()})
    print(f"Listed: {len(ids)}")
    if len(ids) != EXPECTED or not all(re.fullmatch(r"[A-Za-z0-9_-]{11}", i) for i in ids):
        sys.exit("Unexpected list: nothing changed")
    r = requests.post("https://oauth2.googleapis.com/token", timeout=60, data={
        "client_id": os.environ["YT_CLIENT_ID"], "client_secret": os.environ["YT_CLIENT_SECRET"],
        "refresh_token": os.environ["YT_REFRESH_TOKEN"], "grant_type": "refresh_token"})
    if r.status_code != 200:
        sys.exit(f"No YouTube access token ({r.status_code})")
    h = {"Authorization": f"Bearer {r.json()['access_token']}"}

    def read():
        out = {}
        for n in range(0, len(ids), 50):
            r = requests.get(f"{YT}/videos", params={"part": "snippet,status", "id": ",".join(ids[n:n + 50])}, headers=h, timeout=60)
            if r.status_code != 200:
                sys.exit(f"Read failed ({r.status_code}, {reason(r)})")
            out.update({v["id"]: v for v in r.json().get("items", [])})
        return out

    def summary(label, d):
        print(f"{label}: found {len(d)}, by privacy {dict(collections.Counter(v['status']['privacyStatus'] for v in d.values()))}")

    before = read(); summary("Before", before)
    todo, skipped = [], collections.Counter()
    for i, v in before.items():
        if v["snippet"]["channelId"] != CHANNEL: skipped["other channel"] += 1
        elif not v["snippet"]["title"].startswith("PREVIEW"): skipped["no longer a preview"] += 1
        elif v["status"]["privacyStatus"] != "unlisted": skipped["not unlisted"] += 1
        else: todo.append(i)
    print(f"To change: {len(todo)}; skipped: {dict(skipped)}")
    ok, failed = 0, collections.Counter()
    for i in todo:
        s = before[i]["status"]
        st = {k: s[k] for k in ("embeddable", "license", "publicStatsViewable", "selfDeclaredMadeForKids") if k in s}
        st["privacyStatus"] = "private"
        why = ""
        for attempt in range(3):
            try:
                r = requests.put(f"{YT}/videos", params={"part": "status"}, headers=h, json={"id": i, "status": st}, timeout=60)
            except requests.RequestException as e:
                why = type(e).__name__; time.sleep(5); continue
            if r.status_code == 200:
                ok += 1; why = ""; break
            why = reason(r)
            if "quota" in why.lower(): break
            time.sleep(5)
        if why:
            failed[why] += 1
            if "quota" in why.lower():
                print("YouTube daily quota reached: stopping"); break
    print(f"Accepted: {ok}; failed: {dict(failed)}")
    time.sleep(20)
    after = read(); summary("After", after)
    left = sum(1 for i in todo if after.get(i, {}).get("status", {}).get("privacyStatus") != "private")
    print(f"Still not private: {left}")
    sys.exit(1 if left else 0)


main()
