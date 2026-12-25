#!/usr/bin/env python3
"""Tells the search engines of IndexNow (Bing and the others that share it) which pages of www.scaitechs.com are new, changed or gone.

Once a day: reads the live site map, opens every page once, compares its text with the last run and sends only the differences.
Pages marked noindex are never sent. Google does not take part in IndexNow: it reads the site map by itself.
The key below is public by design: the same text file stands on the website, so that the engines can check who sends the list.
usage: index_daily.py STATE.json [--dry]
"""
import concurrent.futures as cf, hashlib, html, json, os, re, sys, time, urllib.error, urllib.request

SITE = "https://www.scaitechs.com"
KEY = "5c72e3a9da8ce24722610214f2286a6d"
AGENT = {"User-Agent": "Mozilla/5.0 (compatible; SCAITECHS daily index check; +https://www.scaitechs.com)"}


def read(url, tries=3):
    for n in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=AGENT), timeout=40) as r:
                return r.status, r.geturl(), r.read().decode("utf-8", "replace")
        except urllib.error.HTTPError as e:
            if e.code in (404, 410): return e.code, url, ""
        except Exception:
            pass
        time.sleep(3 * (n + 1))
    return 0, url, ""


def fingerprint(page):
    """Title, description and visible text: a new build with the same words is not a change."""
    head = " ".join(re.findall(r"<title>.*?</title>|<meta[^>]+name=[\"']description[\"'][^>]*>", page, re.S | re.I))
    body = re.sub(r"<(script|style|noscript|svg)\b.*?</\1>", " ", page, flags=re.S | re.I)
    text = html.unescape(re.sub(r"<[^>]+>", " ", body))
    return hashlib.sha256(re.sub(r"\s+", " ", head + text).encode()).hexdigest()[:20]


def main(state_file, dry):
    code, _, xml = read(SITE + "/sitemap.xml")
    pages = list(dict.fromkeys(html.unescape(u) for u in re.findall(r"<loc>\s*(.*?)\s*</loc>", xml)))
    pages = [u for u in pages if u.startswith(SITE + "/")]
    if code != 200 or len(pages) < 500:
        sys.exit(f"Site map not usable ({code}, {len(pages)} pages): nothing sent.")
    if read(f"{SITE}/{KEY}.txt")[2].strip() != KEY:
        sys.exit("The key file is not on the live site: nothing sent.")
    old = json.load(open(state_file)) if os.path.exists(state_file) else {}
    new, unread, hidden, wrong = {}, [], [], []

    def one(u):
        c, _, t = read(u); return u, c, t
    with cf.ThreadPoolExecutor(6) as ex:
        for u, c, t in ex.map(one, pages):
            if c in (404, 410): wrong.append(u)
            elif c != 200: unread.append(u)
            elif re.search(r"<meta[^>]+name=[\"']robots[\"'][^>]+noindex", t, re.I): hidden.append(u)
            else: new[u] = fingerprint(t)
    if len(unread) > len(pages) // 10:
        sys.exit(f"{len(unread)} of {len(pages)} pages did not answer: nothing sent, the last state is kept.")
    for u in unread:
        if u in old: new[u] = old[u]
    added = [u for u in new if u not in old]
    changed = [u for u in new if u in old and new[u] != old[u]]
    gone = [u for u in old if u not in new and u not in hidden and read(u, 2)[0] in (404, 410)]
    send = added + changed + gone
    print(f"{len(pages)} pages in the site map | new {len(added)} | changed {len(changed)} | gone {len(gone)} | noindex {len(hidden)} | "
          f"in the site map but not found {len(wrong)} | no answer {len(unread)}")
    for name, l in (("NOT FOUND", wrong), ("NOINDEX IN SITE MAP", hidden), ("NO ANSWER", unread)):
        for u in l[:20]: print(name, u)
    if dry:
        print("Test only: nothing sent."); return
    for i in range(0, len(send), 5000):
        part = send[i:i + 5000]
        body = json.dumps({"host": "www.scaitechs.com", "key": KEY, "keyLocation": f"{SITE}/{KEY}.txt", "urlList": part}).encode()
        req = urllib.request.Request("https://api.indexnow.org/indexnow", data=body, method="POST",
                                     headers={"Content-Type": "application/json; charset=utf-8", **AGENT})
        try:
            with urllib.request.urlopen(req, timeout=60) as r: status = r.status
        except urllib.error.HTTPError as e:
            status = e.code
        print(f"IndexNow answered {status} for {len(part)} pages")
        if status not in (200, 202):
            sys.exit("Not accepted: the last state is kept, tomorrow's run sends them again.")
    json.dump(new, open(state_file, "w"), indent=0, sort_keys=True)
    print("Done")


if __name__ == "__main__":
    main(sys.argv[1], "--dry" in sys.argv)
