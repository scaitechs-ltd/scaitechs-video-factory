#!/usr/bin/env python3
"""Daily check that every video on scaitechs.com and YouTube can be played. Reads only, changes nothing."""
import concurrent.futures as cf, glob, json, os, re, sys, time, urllib.error, urllib.parse, urllib.request

SITE = "https://www.scaitechs.com"
UA = {"User-Agent": "Mozilla/5.0 (SCAITECHS video check)"}


def get(url, headers=None, limit=None, tries=3):
    """status, headers, body; network trouble, 429 and 5xx are tried again."""
    for n in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={**UA, **(headers or {})}), timeout=40) as r:
                return r.status, r.headers, r.read(limit) if limit else r.read()
        except urllib.error.HTTPError as e:
            res = (e.code, e.headers, b"")
            if e.code != 429 and e.code < 500:
                return res
        except Exception as e:
            res = (0, {}, type(e).__name__.encode())
        time.sleep(5 * (n + 1))
    return res


def site_videos():
    todo, pages, bad, vids = [SITE + "/sitemap.xml"], set(), [], {}
    while todo:
        code, _, body = get(todo.pop())
        if code != 200:
            bad.append("sitemap does not open")
            continue
        for u in re.findall(r"<loc>\s*(.*?)\s*</loc>", body.decode("utf-8", "replace")):
            (todo.append if u.endswith(".xml") else pages.add)(u.replace("&amp;", "&"))
    for p in ("/", "/it/", "/es/", "/fr/", "/videos"):
        pages.add(SITE + p)

    def read(p):
        return p, get(p)

    with cf.ThreadPoolExecutor(6) as ex:
        for p, (code, _, body) in ex.map(read, sorted(pages)):
            if code != 200:
                bad.append(f"page does not open ({code}): {p}")
                continue
            for u in re.findall(r"""["'(]([^"'()\s<>]+\.mp4)(?:\?[^"'()\s<>]*)?["')]""", body.decode("utf-8", "replace")):
                vids.setdefault(urllib.parse.urljoin(p, u.replace("\\/", "/")), p)
    return len(pages), vids, bad


def check_video(url):
    # what a browser asks when somebody jumps to the middle: an open range must give 206
    code, h, head = get(url, {"Range": "bytes=0-"}, 262144)
    if code not in (200, 206):
        return f"does not open ({code})"
    if code != 206:
        return "cannot resume or jump (no partial answer)"
    size = int(h["Content-Range"].split("/")[1])
    pos, kinds = 0, []
    while pos < size:  # walk the MP4 boxes to the end: a cut file stops short or runs past it
        b = head[pos:pos + 16] if pos + 16 <= len(head) else get(url, {"Range": f"bytes={pos}-{min(pos + 15, size - 1)}"})[2]
        if len(b) < 8:
            return "file is cut"
        n = int.from_bytes(b[:4], "big")
        n = int.from_bytes(b[8:16], "big") if n == 1 else size - pos if n == 0 else n
        if n < 8:
            return "file is damaged"
        kinds.append(b[4:8])
        pos += n
    if pos != size or b"moov" not in kinds or b"mdat" not in kinds:
        return "file is cut"
    if kinds.index(b"moov") > kinds.index(b"mdat"):
        return "starts slowly (index at the end of the file)"
    mid = size // 2
    code, _, part = get(url, {"Range": f"bytes={mid}-"}, 65536)
    if code != 206 or not part:
        return "cannot play from the middle"
    return ""


def speed(url):
    # one at a time, for information only: GitHub's machines are far from the storage
    t = time.time()
    n = len(get(url, {"Range": "bytes=0-7999999"})[2])
    return f"{n * 8 / 1e6 / (time.time() - t):.0f} Mbit/s"


def youtube():
    d = json.load(open("uploads/uploaded.json", encoding="utf-8"))["uploaded"]
    hidden = {i for v in d.values() for i in v.get("replaced") or []}  # hidden on purpose
    for f in glob.glob("academy/*/privacy.json"):
        p = json.load(open(f, encoding="utf-8"))
        if p.get("privacy") != "public":
            hidden.update(p.get("videos", []))
    ids = {v["video_id"]: k for k, v in d.items()
           if v.get("video_id") and v.get("privacy_now") == "public" and v["video_id"] not in hidden}
    bad = []
    for i, name in ids.items():
        q = urllib.parse.quote("https://www.youtube.com/watch?v=" + i)
        code = get(f"https://www.youtube.com/oembed?format=json&url={q}")[0]
        if code != 200:
            bad.append(f"YouTube, not public or not found ({code}): https://youtu.be/{i} {name}")
        time.sleep(0.3)
    return len(ids), bad


def main():
    pages, vids, bad = site_videos()
    if len(vids) < 100:
        bad.append(f"only {len(vids)} videos found on the website, expected over 100")
    with cf.ThreadPoolExecutor(6) as ex:
        for u, r in zip(vids, ex.map(check_video, vids)):
            if r:
                bad.append(f"{r}: {u} (on {vids[u]})")
    n, yt = youtube()
    bad += yt
    out = [f"{pages} pages read, {len(vids)} website videos and {n} YouTube videos checked, {len(bad)} problems; "
           "download speed " + ", ".join(speed(u) for u in list(vids)[:3])]
    out += ["- " + b for b in bad]
    print("\n".join(out))
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        open(os.environ["GITHUB_STEP_SUMMARY"], "a").write("### Video check\n" + "\n".join(out[:200]) + "\n")
    print(("::error::" if bad else "::notice::") + "%0A".join(out[:60]))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
