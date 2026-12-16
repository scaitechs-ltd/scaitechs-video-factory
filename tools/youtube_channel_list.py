#!/usr/bin/env python3
"""List what is live on the SCAITECHS LTD YouTube channel, for the catch-up count check. v1.1, 15 Dec 2026.

READ-ONLY: only GET calls, about 25 quota units (up to 500 more if the search is needed). Never uploads, edits or changes visibility.
This repository is public, so only PUBLIC videos are written out; private and unlisted ones are only counted.
Writes status/youtube_channel.json. env: YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN.
"""
import collections, json, os, re, sys
import requests
from youtube_upload import ROOT, YT, NOW, access_token, check

CHANNEL = "UC5Eg5jmHtVrcqAsgqX5Pr9A"
OUT = os.path.join(ROOT, "status", "youtube_channel.json")


def seconds(d):
    m = re.fullmatch(r"P(?:(\d+)D)?(?:T(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?)?", d or "")
    return sum(int(x or 0) * f for x, f in zip(m.groups(), (86400, 3600, 60, 1))) if m else 0


def main():
    tok = access_token()

    def get(path, **params):
        return check(requests.get(f"{YT}/{path}", params=params, timeout=60,
                                  headers={"Authorization": f"Bearer {tok}"}), f"GET {path}").json()

    ch = get("channels", part="contentDetails,statistics", mine="true").get("items", [])
    if not ch or ch[0]["id"] != CHANNEL:
        sys.exit("The token does not belong to the SCAITECHS LTD channel: nothing written.")
    uploads = ch[0]["contentDetails"]["relatedPlaylists"]["uploads"]
    ids, total = {}, 0   # a dict keeps order and drops repeats

    def read_playlist(pid, size):
        page, rows, n = None, 0, 0
        while True:
            r = get("playlistItems", part="contentDetails", playlistId=pid, maxResults=size,
                    **({"pageToken": page} if page else {}))
            n = r.get("pageInfo", {}).get("totalResults", 0)
            for i in r.get("items", []):
                ids[i["contentDetails"]["videoId"]] = 1; rows += 1
            page = r.get("nextPageToken")
            if not page:
                return rows, n

    # v1.1: paging the uploads list can repeat some videos and skip others (15 Dec 2026: 119 rows, 17 repeats), so it is
    # read with several page sizes, then the channel's own playlists and a search, until the unique count reaches the total.
    for size in (50, 37, 23):
        rows, total = read_playlist(uploads, size)
        print(f"Uploads list, pages of {size}: {rows} rows, {len(ids)} unique so far, total reported {total}")
        if len(ids) >= total:
            break
    if len(ids) < total:
        page, pls = None, []
        while True:
            r = get("playlists", part="id", mine="true", maxResults=50, **({"pageToken": page} if page else {}))
            pls += [x["id"] for x in r.get("items", [])]
            page = r.get("nextPageToken")
            if not page:
                break
        for pid in pls:
            read_playlist(pid, 50)
        print(f"After {len(pls)} playlists: {len(ids)} unique")
    if len(ids) < total:
        page = None
        for _ in range(5):   # 100 quota units a page
            r = get("search", part="id", forMine="true", type="video", order="date", maxResults=50,
                    **({"pageToken": page} if page else {}))
            for i in r.get("items", []):
                ids[i["id"]["videoId"]] = 1
            page = r.get("nextPageToken")
            if not page:
                break
        print(f"After search: {len(ids)} unique")
    ids = list(ids)
    vids, privacy = [], collections.Counter()
    for n in range(0, len(ids), 50):
        for v in get("videos", part="snippet,status,contentDetails", id=",".join(ids[n:n + 50])).get("items", []):
            if v["snippet"]["channelId"] != CHANNEL:
                continue   # a playlist can hold other channels' videos
            p = v["status"]["privacyStatus"]
            privacy[p] += 1
            if p == "public":
                vids.append({"id": v["id"], "title": v["snippet"]["title"], "published": v["snippet"]["publishedAt"],
                             "seconds": seconds(v["contentDetails"].get("duration")),
                             "upload_status": v["status"].get("uploadStatus", "")})
    vids.sort(key=lambda v: v["published"])
    json.dump({"_note": "Read-only listing of public videos (tools/youtube_channel_list.py)", "read_at": NOW(),
               "channel_video_count": ch[0]["statistics"].get("videoCount"), "counts_by_privacy": dict(privacy),
               "uploads_total_reported": total, "complete": sum(privacy.values()) >= total,
               "public": vids}, open(OUT, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print(f"Counts: {dict(privacy)}; channel statistic: {ch[0]['statistics'].get('videoCount')}")


if __name__ == "__main__":
    main()
