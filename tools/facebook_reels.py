#!/usr/bin/env python3
"""Post the English queue to the Facebook Page (v2.0, 2 January 2027).

usage: facebook_reels.py QUEUE POSTED [--links LIST] [--count N] [--gap SECONDS] [--publish] [--check-token]
Without --publish it only checks the queue and the video links. --check-token only asks Facebook whose token it is.

Limits     the first item ever goes alone; after that up to 10 a day (UTC day). Facebook's own cap is 30 reels in any 24 hours.
Once only  the record file is written BEFORE the publishing call and after it. An item in the record is never sent again, whatever its state:
           sending / unknown = Facebook's answer was not seen, look at the Page; failed / error = Facebook did not take the video.
Stops      at the first sign-in, permission, spam or limit error, and after any publishing call without a clear answer. No second try in the run.
Links      off unless FB_LINKS_PER_MONTH is above 0 (Facebook allows this Page only a few links a month). At most one a run.
env        FB_PAGE_ID, FB_PAGE_TOKEN (repository secrets; the token travels only in the Authorization header and is never printed),
           FB_LINKS_PER_MONTH, FB_RECORD_PUSH=1 (the record is pushed before each publishing call; when that fails nothing is posted).
Exit code  0 all well or waiting for the approval, 1 something needs a look.
Provided as internal tooling without warranty. SCAITECHS LTD."""
import argparse, json, os, re, subprocess, sys, time
import requests

V = "v26.0"
G = f"https://graph.facebook.com/{V}"
R = f"https://rupload.facebook.com/video-upload/{V}"
NAME = "scaitechs ltd"             # the only Page this tool may post to
REELS_24H = 30
A_DAY = 10
BAD_ITEMS = 2                      # so many refused videos end the run
SIGN_IN = {10, 102, 190, *range(200, 300)}
LIMITS = {4, 17, 32, 341, 368, 506, 613, 80001, 80002, 80006}
RECORD = ("sending", "unknown", "sent", "complete", "error")     # states that may be on the Page: they count for the daily limits
LINK = re.compile(r"https?:|www|scaitechs\.com", re.I)


class Stop(Exception):
    """End the run now."""


class Refused(Exception):
    """A clear answer: Facebook did not take this item."""


class NoAnswer(Exception):
    """Nobody knows whether Facebook did it."""


def token():
    return os.environ.get("FB_PAGE_TOKEN", "").strip()


def safe(text):
    t = token()
    return (str(text).replace(t, "***") if t else str(text)).replace("\n", " ")[:300]


def call(method, url, what, **kw):
    headers = {"Authorization": f"OAuth {token()}", **kw.pop("headers", {})}
    try:
        r = requests.request(method, url, headers=headers, timeout=kw.pop("timeout", 60), allow_redirects=False, **kw)
    except requests.RequestException as e:
        raise NoAnswer(f"{what}: {type(e).__name__}") from None
    try:
        d = r.json()
    except ValueError:
        d = None
    err = d.get("error") if isinstance(d, dict) else None
    if err or r.status_code >= 400:
        e = err if isinstance(err, dict) else {}
        try:
            code = int(e.get("code") or 0)
        except (TypeError, ValueError):
            code = 0
        text = f"{what}: HTTP {r.status_code} code {code} subcode {e.get('error_subcode')} {safe(e.get('message') or err or '')}"
        if r.status_code in (401, 403, 429) or code in SIGN_IN | LIMITS or re.search(r"\bspam|limit reached|too many|temporarily blocked", str(e), re.I):
            raise Stop(text)
        if r.status_code >= 500 or code in (1, 2):
            raise NoAnswer(text)
        raise Refused(text)
    if not isinstance(d, dict) or r.status_code >= 300:
        raise NoAnswer(f"{what}: HTTP {r.status_code}, no readable answer")
    return d


def check_token(page):
    """Read only. A Page token answers /me with the Page itself; a personal token answers with a person, and is refused."""
    me = call("GET", f"{G}/me", "Token check", params={"fields": "id,name"})
    if str(me.get("id")) != page:
        raise Stop("Token check: this token does not belong to the Page in FB_PAGE_ID. Nothing is posted")
    if str(me.get("name", "")).strip().casefold() != NAME:
        raise Stop("Token check: the Page has another name than expected. Nothing is posted")
    print("Token check: it belongs to the right Page")


def prepare_reel(item, page):
    vid = call("POST", f"{G}/{page}/video_reels", "Start", data={"upload_phase": "start"}).get("video_id")
    if not vid:
        raise Refused("Start: no video id")
    if call("POST", f"{R}/{vid}", "Transfer", headers={"file_url": item["video"]}, timeout=300).get("success") is False:
        raise Refused("Transfer: not taken")
    return str(vid)


def publish(item, page, vid):
    """The one call that makes it public."""
    if item["type"] == "reel":
        d = call("POST", f"{G}/{page}/video_reels", "Publish", timeout=120, data={
            "upload_phase": "finish", "video_id": vid, "video_state": "PUBLISHED", "title": item["title"], "description": item["text"]})
        if d.get("success") is False:
            raise Refused("Publish: not taken")
        return vid
    if item["type"] == "video":
        d = call("POST", f"{G}/{page}/videos", "Publish", timeout=300, data={
            "file_url": item["video"], "title": item["title"], "description": item["text"]})
    else:
        d = call("POST", f"{G}/{page}/feed", "Publish", data={"message": item["text"], "link": item["link"]})
    if not d.get("id"):
        raise NoAnswer("Publish: no id in the answer")
    return str(d["id"])


def wait(vid, tries=40, pause=15):
    for n in range(tries):
        try:
            s = call("GET", f"{G}/{vid}", "Status", params={"fields": "status"}).get("status") or {}
        except (NoAnswer, Refused) as e:
            print(f"::warning::{e}"); return "sent"            # taken, only the look at it failed
        phase = (s.get("publishing_phase") or {}).get("status")
        if phase in ("complete", "published") or (phase is None and s.get("video_status") == "ready"):
            return "complete"
        if "error" in (phase, s.get("video_status"), (s.get("processing_phase") or {}).get("status")):
            return "error"
        if n + 1 < tries:
            time.sleep(pause)
    return "sent"


class Record:
    def __init__(self, path):
        self.path = path
        with open(path, encoding="utf-8") as f:
            self.d = json.load(f)
        if not isinstance(self.d, dict):
            raise ValueError("the record file is not as expected")

    def set(self, item, state, post=None):
        r = self.d.setdefault(item["id"], {"type": item["type"], "at": int(time.time())})
        r["state"] = state
        if post:
            r["post"] = post
        self.save()

    def drop(self, item):
        self.d.pop(item["id"], None); self.save()

    def save(self):
        with open(self.path + ".new", "w", encoding="utf-8") as f:
            json.dump(self.d, f, indent=1); f.write("\n")
        os.replace(self.path + ".new", self.path)

    def push(self):
        if os.environ.get("FB_RECORD_PUSH") != "1":
            return
        g = lambda *a: subprocess.run(["git", *a], capture_output=True, text=True, timeout=180)
        g("add", self.path)
        if g("diff", "--cached", "--quiet").returncode:
            if g("commit", "-qm", "Facebook record [upload]").returncode:
                raise Stop("The record could not be committed. Nothing more is posted")
        for n in range(5):
            if g("pull", "-q", "--rebase").returncode == 0 and g("push", "-q").returncode == 0:
                return
            time.sleep(5 * n)
        raise Stop("The record could not be saved in the repository. Nothing more is posted")

    def on_page(self, kinds=("reel", "video", "link")):
        return [r for r in self.d.values() if r.get("state") in RECORD and r.get("type") in kinds]


def day(t):
    return time.strftime("%Y-%m-%d", time.gmtime(t))


def room(rec, count, now=None):
    """How many items this run may post."""
    now = now or time.time()
    done = rec.on_page()
    today = sum(day(r["at"]) == day(now) for r in done)
    if not any(r["state"] in ("sent", "complete") for r in done):
        return min(count, 1) if today == 0 else 0                # the first one ever goes alone
    return max(0, min(count, A_DAY - today, REELS_24H - sum(now - r["at"] < 86400 for r in done)))


def choose(queue, links, rec, n, cap, now=None):
    now = now or time.time()
    ids = set()
    todo = [i for i in queue if i["id"] not in rec.d and not (i["id"] in ids or ids.add(i["id"]))]
    month = sum(day(r["at"])[:7] == day(now)[:7] for r in rec.on_page(("link",)))
    pages = [i for i in links if i["id"] not in rec.d] if n > 1 and month < cap else []      # never as the first item ever
    return todo, pages[:1]


def main(argv=None):
    a = argparse.ArgumentParser()
    a.add_argument("queue", nargs="?"); a.add_argument("posted", nargs="?"); a.add_argument("--links")
    a.add_argument("--count", type=int, default=A_DAY); a.add_argument("--gap", type=int, default=0)
    a.add_argument("--publish", action="store_true"); a.add_argument("--check-token", action="store_true")
    a = a.parse_args(argv)
    page = os.environ.get("FB_PAGE_ID", "").strip()
    if (a.publish or a.check_token) and not (page and token()):
        print("::notice::Waiting for the Facebook approval: FB_PAGE_ID or FB_PAGE_TOKEN is not set. Nothing was posted"); return 0
    try:
        if a.publish or a.check_token:
            if not page.isdigit():
                raise Stop("FB_PAGE_ID is not a number")
            check_token(page)
        if a.check_token:
            return 0
        return run(a, page)
    except (Stop, Refused, NoAnswer) as e:
        print(f"::error::Stopped. {e}"); return 1


def run(a, page):
    queue = json.load(open(a.queue, encoding="utf-8"))
    links = json.load(open(a.links, encoding="utf-8")) if a.links else []
    rec = Record(a.posted)
    try:
        cap = max(0, int(os.environ.get("FB_LINKS_PER_MONTH") or 0))
    except ValueError:
        raise Stop("FB_LINKS_PER_MONTH is not a number") from None
    n = room(rec, max(0, a.count)) if a.publish else max(0, a.count)
    todo, pages = choose(queue, links, rec, n, cap)
    print(f"{len(queue)} in the queue, {len(rec.d)} in the record, {len(todo)} to come, {n} now")
    for i, r in rec.d.items():
        if r.get("state") in ("sending", "unknown", "error", "failed"):
            print(f"::notice::{i} was left as '{r['state']}': look at the Page")
    sent = bad = skipped = 0
    for i in pages + todo:
        if sent >= n or bad >= BAD_ITEMS or skipped >= 5:
            break
        if i["type"] != "link":
            if LINK.search(i["text"]) or LINK.search(i["title"]):
                print(f"::error::SKIPPED {i['id']}: an address in the caption"); skipped += 1; continue
            try:
                h = requests.head(i["video"], timeout=60)
                code, kind = h.status_code, h.headers.get("Content-Type", "")
            except requests.RequestException as e:
                code, kind = type(e).__name__, ""
            if code != 200 or not kind.startswith("video/"):
                print(f"::error::SKIPPED {i['id']}: the video link answers {code} {kind}"); skipped += 1; continue
        if not a.publish:
            print(f"READY {i['type']} {i['id']}: {i['title']}"); sent += 1; continue
        if sent and a.gap:
            time.sleep(a.gap)
        vid = None
        try:
            if i["type"] == "reel":
                vid = prepare_reel(i, page)                     # nothing is public yet
        except Refused as e:
            rec.set(i, "failed", vid); bad += 1; print(f"::error::FAILED {i['id']}: {e}"); continue
        except NoAnswer as e:
            raise Stop(f"{i['id']} was not published, it stays in the queue. {e}") from None
        rec.set(i, "sending", vid); rec.push()
        try:
            vid = publish(i, page, vid)
        except Stop:
            rec.drop(i); raise                                  # a clear no: not on the Page
        except Refused as e:
            rec.set(i, "failed", vid); bad += 1; print(f"::error::FAILED {i['id']}: {e}"); continue
        except NoAnswer as e:
            rec.set(i, "unknown", vid)
            raise Stop(f"{i['id']} may be on the Page, it will not be sent again. {e}") from None
        rec.set(i, "complete" if i["type"] == "link" else "sent", vid); sent += 1
        if i["type"] != "link":
            state = wait(vid); rec.set(i, state); bad += state == "error"
        print(f"{rec.d[i['id']]['state'].upper()} {i['type']} {i['id']}")
    return 1 if bad or skipped else 0


if __name__ == "__main__":
    sys.exit(main())
