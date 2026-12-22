#!/usr/bin/env python3
"""LinkedIn queue for published videos (v1.0, 22 Dec 2026). Writes status/linkedin_queue.json; NEVER posts anything.

Flavio's decision (22 Dec 2026, 02:43 CET): YouTube does not wait for LinkedIn. A video approved by Flavio goes to
scaitechs.com and, in the same approval run, its Unlisted YouTube preview goes public. LinkedIn is a separate, later
step: this tool only lists what a LinkedIn poster can announce later, with a draft post text for each item.

For every item of status/approvals.json in state "published" (reels excluded), one entry keyed by item:
  episode, item, name, title, website_url (the v4 article, else /videos), youtube_url (only once public, from
  uploads/uploaded.json), post_text (draft), status "waiting" (a poster sets "posted"/"skipped" and posted_at),
  added_at, updated_at.
Post text draft, first found: publish/<CODE>_*LinkedIn*.txt, the v4 card (data/v4_articles.json: title + opening),
the first paragraph of episodes/<folder>/v4/article.md, the episode title.
Idempotent; an entry already posted or skipped is never changed. Safe to re-run after a rebase.

  linkedin_queue_v4.py            update the queue from the current records
"""
import datetime as dt, glob, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
QUEUE = os.path.join(ROOT, "status", "linkedin_queue.json")
APPROVALS = os.path.join(ROOT, "status", "approvals.json")
UPLOADED = os.path.join(ROOT, "uploads", "uploaded.json")
V4 = os.path.join(ROOT, "data", "v4_articles.json")
SITE = "https://www.scaitechs.com"


def load(p, d):
    try:
        return json.load(open(p, encoding="utf-8"))
    except Exception:
        return d


def now():
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def base(name):
    m = re.match(r"^(.*)_v\d+(?:\.\d+)*$", name or "")
    return m.group(1) if m else (name or "")


def first_para(path):
    try:
        txt = open(path, encoding="utf-8").read()
    except Exception:
        return ""
    for block in re.split(r"\n\s*\n", txt):
        b = block.strip()
        if b and not b.startswith(("#", "---", "<!--", "|", "!", "*Written", ">")):
            return re.sub(r"\s+", " ", b)
    return ""


def draft(code, card, folder, title, site_url, yt_url):
    files = sorted(glob.glob(os.path.join(ROOT, "publish", f"{code}_*LinkedIn*.txt")))
    if files:
        body = open(files[-1], encoding="utf-8").read().strip()
    else:
        opening = (card or {}).get("en") or (first_para(os.path.join(ROOT, "episodes", folder, "v4", "article.md")) if folder else "")
        body = "\n\n".join(x for x in [title, opening] if x)
    lines = [body, "", f"Watch the episode and read the article: {site_url}"]
    if yt_url:
        lines.append(f"Also on YouTube: {yt_url}")
    lines += ["", "#MRIEvolution #CAFM #FacilitiesManagement #SCAITECHS" if (card or {}).get("mri")
              else "#Maximo #EAM #AssetManagement #SCAITECHS"]
    return "\n".join(lines).strip()


def main():
    ap = load(APPROVALS, {}).get("items", {})
    up = load(UPLOADED, {}).get("uploaded", {})
    cards = load(V4, {}).get("cards", {})
    q = load(QUEUE, {})
    q["_note"] = ("Videos on scaitechs.com waiting for a LinkedIn post (tools/linkedin_queue_v4.py). Nothing here is "
                  "posted automatically; a LinkedIn poster processes entries with status 'waiting' later and sets "
                  "status 'posted' (with posted_at) or 'skipped'.")
    items = q.setdefault("items", {})
    for it, r in sorted(ap.items()):
        if r.get("state") != "published" or it.endswith("/reel"):
            continue
        name = r.get("name", "")
        code = base(name)
        card = cards.get(code, {})
        e = items.get(it, {})
        if e.get("status") in ("posted", "skipped") and e.get("name") == name:
            continue
        short = it.endswith("/short")
        key = f"{name}_916" if short else name
        u = up.get(key, {})
        yt = u.get("url", "") if u.get("privacy_now") == "public" else ""
        folder = card.get("folder") or it.split("/")[0]
        site_url = SITE + card["article"] if card.get("article") and not short else SITE + "/videos"
        title = card.get("title") or r.get("title") or code
        new = {"episode": code, "item": it, "name": name, "title": title, "website_url": site_url, "youtube_url": yt,
               "post_text": draft(code, card, folder, title, site_url, yt), "status": "waiting",
               "on_website_at": r.get("at", ""), "added_at": e.get("added_at") or now()}
        if any(new.get(k) != e.get(k) for k in ("name", "youtube_url", "post_text", "website_url")) or not e:
            new["updated_at"] = now()
            items[it] = new
    q["items"] = dict(sorted(items.items()))
    os.makedirs(os.path.dirname(QUEUE), exist_ok=True)
    json.dump(q, open(QUEUE, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print(f"LinkedIn queue: {sum(1 for v in items.values() if v.get('status') == 'waiting')} waiting (nothing posted)")


if __name__ == "__main__":
    main()
