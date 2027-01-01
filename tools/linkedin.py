"""LinkedIn on GitHub Actions (replaces the Zapier "LinkedIn Queue" and "New Video Announcer"). v1.0, 14 Dec 2026.

  python tools/linkedin.py queue      hourly: posts approved items from data/linkedin_queue.json whose slot is due
  python tools/linkedin.py announce   daily 17:00 London: posts newly added videos/reels found on scaitechs.com/videos
  add --dry-run to print what would be posted and post nothing.

Catch-up: items missed while Zapier was held are posted oldest first, at most one per target per run and never
within 3 hours of the previous post to that target, so a backlog spreads out instead of flooding the feed.
Items more than 7 days overdue are skipped and listed in status/linkedin_posted.json for Flavio.

Secrets: LINKEDIN_TOKEN (Flavio's member token, scopes openid profile w_member_social) and, for the company page,
LINKEDIN_ORG_TOKEN (scope w_organization_social; falls back to LINKEDIN_TOKEN). Skips cleanly while unset.
LinkedIn member tokens last 60 days: a 401 raises one phone alert asking for a new token.
"""
import datetime as dt
import json
import os
import re
import sys
import urllib.error
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import legal_notes  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
QUEUE = os.path.join(ROOT, "data", "linkedin_queue.json")
STATE = os.path.join(ROOT, "status", "linkedin_posted.json")
COMPANY_URN = "urn:li:organization:147098946"
VERSION = "202511"
SITE = "https://www.scaitechs.com"
NTFY = os.environ.get("NTFY_TOPIC", "").strip()
GAP_HOURS = 3
MAX_OVERDUE_DAYS = 7
PROFILE_QUEUE_UNTIL = "2026-12-20"
ALIAS_BASE = "https://scaitechsvideos.blob.core.windows.net/videos/reels/latest/"
REEL_KEY = {
    "INT-ep2": "Episode02", "INT-ep3": "Episode03", "INT-ep4": "Episode04", "INT-ep5": "Episode05",
    "MAS92-ep1": "MAS92_Ep01", "MAS92-ep2": "MAS92_Ep02", "MAS92-ep3": "MAS92_Ep03", "MAS92-ep4": "MAS92_Ep04",
    "MAS92-ep5": "MAS92_Ep05", "MAS92-ep6": "MAS92_Ep06", "MAS92-ep7": "MAS92_Ep07", "MAS92-ep8": "MAS92_Ep08",
    "MAS92-ep9": "MAS92_Ep09",
}
FULL_LINE = "Watch the episode on our website: "


class TokenExpired(Exception):
    pass


def now():
    return dt.datetime.now(dt.timezone.utc)


def load(path, default):
    try:
        with open(path) as f:
            return json.load(f)
    except FileNotFoundError:
        return default


def save(path, data):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        json.dump(data, f, indent=1, ensure_ascii=False, sort_keys=True)
        f.write("\n")


def ntfy(title, body, priority="high"):
    if NTFY:
        req = urllib.request.Request("https://ntfy.sh/" + NTFY, data=body.encode(), method="POST",
                                     headers={"Title": title, "Priority": priority, "Tags": "link"})
        try:
            urllib.request.urlopen(req, timeout=20).read()
        except Exception:
            pass


def http(url, method="GET", headers=None, body=None):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, method=method, headers=headers or {})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.status, r.headers, r.read()


def little_text(text):
    """LinkedIn Posts API 'little text': escape reserved characters, keep #hashtags as real hashtags."""
    out = re.sub(r"([\\|{}@\[\]()<>#*_~])", r"\\\1", text)
    return re.sub(r"\\#(\w+)", lambda m: "{hashtag|\\#|" + m.group(1) + "}", out)


def noted(text, lang="en", ai=None):
    """1 Jan 2027: the protection line under every post; the AI note only when the post brings the reader to our videos (AI voice).
    ai: presenter, presenter_m, voice, image, or "none"; not given = read from the text. LinkedIn takes 3,000 characters."""
    video = FULL_LINE in text or "Watch the 3-minute version" in text or "/videos" in text or ".mp4" in text
    kind = None if ai == "none" else ai or legal_notes.kind_from(text) or ("voice" if video else None)
    return legal_notes.description_with_notes(text, lang, kind, limit=3000)


def post(token, author, text):
    try:
        status, headers, _ = http("https://api.linkedin.com/rest/posts", "POST", {
            "Authorization": "Bearer " + token, "LinkedIn-Version": VERSION,
            "X-Restli-Protocol-Version": "2.0.0", "Content-Type": "application/json"}, {
            "author": author, "commentary": little_text(text), "visibility": "PUBLIC",
            "distribution": {"feedDistribution": "MAIN_FEED", "targetEntities": [], "thirdPartyDistributionChannels": []},
            "lifecycleState": "PUBLISHED", "isReshareDisabledByAuthor": False})
        return headers.get("x-restli-id", "") or "ok"
    except urllib.error.HTTPError as e:
        if e.code == 401:
            raise TokenExpired() from None
        raise RuntimeError(f"LinkedIn HTTP {e.code}: {e.read()[:200]!r}") from None


def person_urn(token):
    pid = os.environ.get("LINKEDIN_PERSON_ID", "").strip()
    if not pid:
        try:
            _, _, raw = http("https://api.linkedin.com/v2/userinfo", headers={"Authorization": "Bearer " + token})
        except urllib.error.HTTPError as e:
            if e.code == 401:
                raise TokenExpired() from None
            raise
        pid = json.loads(raw)["sub"]
    return "urn:li:person:" + pid


def tokens():
    member = os.environ.get("LINKEDIN_TOKEN", "").strip()
    org = os.environ.get("LINKEDIN_ORG_TOKEN", "").strip() or member
    return member, org


def reel_url(item_id):
    key = REEL_KEY.get(item_id)
    if not key:
        return None
    url = f"{ALIAS_BASE}{key}.mp4"
    try:
        http(url, "HEAD")
        return url
    except urllib.error.HTTPError:
        return None
    except Exception:
        return url  # check could not run: all reels are published, keep the link


def with_reel(text, url):
    if not url or FULL_LINE not in text:
        return text
    return text.replace(FULL_LINE, f"Watch the 3-minute version first: {url}\n\nThe full episode is on our website: ")


def slot_time(s):
    return dt.datetime.strptime(s, "%Y-%m-%dT%H").replace(tzinfo=dt.timezone.utc)


def held_ids():
    """LinkedIn items paused by the post-publish auto-review (status/content_holds.json); they stay pending, not skipped."""
    h = load(os.path.join(ROOT, "status", "content_holds.json"), {}).get("holds", {})
    ids, bases = set(), set()
    for v in h.values():
        ids |= set(v.get("linkedin", []))
        bases.add(v.get("base", ""))
    return ids | {k for k, b in REEL_KEY.items() if b in bases}


def run_queue(dry):
    queue, state = load(QUEUE, []), load(STATE, {"posted": {}, "skipped": {}, "last": {}})
    held = held_ids()
    if held:
        print(f"paused by the auto-review: {sorted(held)}")
        queue = [q for q in queue if q["id"] not in held]
    t = now()
    due = sorted((q for q in queue if q["id"] not in state["posted"] and q["id"] not in state["skipped"]
                  and slot_time(q["due"]) <= t), key=lambda q: q["due"])
    member, org = tokens()
    picked = {}
    for q in due:
        if t - slot_time(q["due"]) > dt.timedelta(days=MAX_OVERDUE_DAYS):
            state["skipped"][q["id"]] = "more than 7 days overdue"
            continue
        last = state["last"].get(q["target"])
        if q["target"] not in picked and (not last or t - dt.datetime.fromisoformat(last) >= dt.timedelta(hours=GAP_HOURS)):
            picked[q["target"]] = q
    print(f"due {len(due)}, posting now: {[q['id'] + ' (' + q['target'] + ')' for q in picked.values()]}")
    if dry or not picked:
        if not dry:
            save(STATE, state)
        return 0
    if not member:
        print("::notice::LINKEDIN_TOKEN not set yet: nothing posted (see the private set-up guide).")
        return 0
    for target, q in picked.items():
        try:
            text = noted(with_reel(q["text"], reel_url(q["id"])), q.get("lang", "en"), q.get("ai"))
            author = COMPANY_URN if target == "company" else person_urn(member)
            pid = post(org if target == "company" else member, author, text)
        except TokenExpired:
            ntfy("LinkedIn token expired", "LinkedIn posting is paused: the token has expired (they last 60 days). "
                 "Create a new one (the private set-up guide, LinkedIn step 3) and update the GitHub secret.")
            print("::error::LinkedIn token expired or not authorised")
            break
        except Exception as e:
            print(f"::warning::{q['id']} not posted: {e}")
            continue
        state["posted"][q["id"]] = {"at": t.isoformat(timespec="minutes"), "target": target, "post": pid}
        state["last"][target] = t.isoformat(timespec="minutes")
        print("posted", q["id"], target)
    save(STATE, state)
    return 0


def page(path):
    _, _, raw = http(SITE + path, headers={"User-Agent": "scaitechs-video-factory"})
    return raw.decode("utf-8", "replace")


def scan():
    index = page("/videos")
    slugs = list(dict.fromkeys(re.findall(r'href="(?:https://www\.scaitechs\.com)?/videos/([a-z0-9-]+)/?"', index)))
    if not slugs:
        raise RuntimeError("no topic pages found on /videos")
    topics = []
    for slug in slugs:
        html = page(f"/videos/{slug}/")
        m = re.search(r"<h1[^>]*>([\s\S]*?)</h1>", html)
        title = re.sub(r"<[^>]+>", "", m.group(1) if m else slug).replace("&amp;", "&").strip()
        ids = set()
        for f in re.findall(r"[A-Za-z0-9_.:/-]+\.mp4", html):
            name = re.sub(r"[_-]v\d+(\.\d+)*", "", f.split("/")[-1][:-4])
            kind = "short" if re.search(r"/reels/|clip|short|reel", f, re.I) else "full"
            ids.add(f"{slug}:{kind}:{name}")
        if not ids:
            raise RuntimeError(f"no videos found on {slug}")
        topics.append({"slug": slug, "title": title, "ids": sorted(ids)})
    return topics


def run_announce(dry):
    state = load(STATE, {"posted": {}, "skipped": {}, "last": {}})
    seen = set(state.get("videos_seen", []))
    known = set(state.get("topics_seen", []))
    topics = scan()
    baseline = not seen
    fresh = [] if baseline else [i for t in topics for i in t["ids"] if i not in seen]
    new_topics = [] if baseline else [t for t in topics if t["slug"] not in known]
    rows = []
    for t in topics:
        n = [i for i in t["ids"] if i in fresh]
        full = sum(":full:" in i for i in n)
        short = len(n) - full
        parts = [p for p in (f"{full} new video{'s' if full > 1 else ''}" if full else "",
                             f"{short} new short{'s' if short > 1 else ''}" if short else "") if p]
        if parts:
            rows.append(f"\u2022 {t['title']}: {' and '.join(parts)}\n{SITE}/videos/{t['slug']}/")
    text = f"New on the SCAITECHS videos page:\n\n" + "\n\n".join(rows) + "\n\nGeneral information only, not professional advice." if rows else ""
    text = noted(text, "en", "voice") if text else ""
    to_profile = now().date().isoformat() > PROFILE_QUEUE_UNTIL
    print(json.dumps({"baseline": baseline, "fresh": len(fresh), "new_topics": [t["slug"] for t in new_topics], "to_profile": to_profile}))
    if dry:
        print(text)
        return 0
    member, org = tokens()
    if text and not member:
        print("::notice::LINKEDIN_TOKEN not set yet: nothing announced; the new videos stay pending.")
        return 0
    # record first, so a failure can never cause a repeat post (same rule as the Zapier version)
    state["videos_seen"] = sorted(seen | {i for t in topics for i in t["ids"]})
    state["topics_seen"] = sorted(known | {t["slug"] for t in topics})
    save(STATE, state)
    if text:
        try:
            post(org, COMPANY_URN, text)
            if to_profile:
                post(member, person_urn(member), text)
        except TokenExpired:
            ntfy("LinkedIn token expired", "The new-video announcement was not posted: the LinkedIn token has expired. "
                 "Renew it (the private set-up guide, LinkedIn step 3).")
            return 1
    if new_topics:
        ntfy("New video topic on scaitechs.com",
             "Add its link to LinkedIn (company About and personal Featured):\n\n" +
             "\n\n".join(f"{t['title']}\n{SITE}/videos/{t['slug']}/" for t in new_topics), "default")
    return 0


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "queue"
    dry = "--dry-run" in sys.argv
    sys.exit(run_announce(dry) if mode == "announce" else run_queue(dry))
