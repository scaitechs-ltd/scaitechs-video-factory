#!/usr/bin/env python3
"""Keeps the figures of the SCAITECHS command centre current all the time (v1.1, 23 Dec 2026). Author: Flavio Negri.

GitHub skips timed runs when it is busy, so the figures could be 45 minutes old. This job stays on instead: it looks for
changes about every 15 seconds and publishes board.csv on the branch "live-status" as soon as a figure changes, and at
least every two minutes. Read-only for everything else. Answers GitHub marks as unchanged do not count against its limit.

usage: python3 tools/live_loop.py OUT_DIR [MINUTES]     env: GH_TOKEN, GITHUB_REPOSITORY
"""
import csv, json, os, re, subprocess, sys, threading, time, traceback, urllib.error, urllib.request

import live_board as b

OUT, MINUTES = sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 340
PAUSE, HEARTBEAT, OLDER, SITE = 15, 120, 900, 300   # seconds: between looks, longest silence, live.csv, website pages
TOKEN = os.environ.get("GH_TOKEN") or (b.sh("gh", "auth", "token") or "").strip()
etags, finished, jobs_of, arts, heads, fetched, no_result = {}, {}, {}, {}, {}, {}, {}
left = "?"


def gh(path):
    """GitHub read that asks "has it changed?" first."""
    global left
    m = re.match(r"actions/runs/(\d+)/jobs", path)
    stamp = m and finished.get(m.group(1))
    if stamp and jobs_of.get(path, ("",))[0] == stamp:
        return jobs_of[path][1]
    for wait in (3, 8, 20, 0):
        q = urllib.request.Request(f"https://api.github.com/repos/{b.REPO}/{path}", headers={"Authorization": f"Bearer {TOKEN}", "Accept": "application/vnd.github+json"})
        if path in etags:
            q.add_header("If-None-Match", etags[path][0])
        try:
            with urllib.request.urlopen(q, timeout=30) as r:
                body, left = json.load(r), r.headers.get("x-ratelimit-remaining", left)
                if r.headers.get("etag"):
                    etags[path] = (r.headers["etag"], body)
                break
        except urllib.error.HTTPError as e:
            if e.code == 304:
                body = etags[path][1]
                break
        except (urllib.error.URLError, TimeoutError, ValueError, ConnectionError):
            pass
        time.sleep(wait)
    else:
        raise RuntimeError(f"GitHub read failed: {path}")
    if "finish.yml/runs" in path:
        finished.update({str(r["id"]): r["updated_at"] for r in body["workflow_runs"] if r["status"] == "completed"})
    if stamp:
        jobs_of[path] = (stamp, body)
        etags.pop(path, None)
    return body


def artifacts():
    """Usable files kept by GitHub: the whole list once an hour, only the new ones in between."""
    if not arts or time.time() - fetched.get("arts", 0) > 3600:
        arts.clear()
        fetched["arts"] = time.time()
    fresh = {}
    for page in range(1, 41):
        got = gh(f"actions/artifacts?per_page=100&page={page}")["artifacts"]
        new = [a for a in got if a["id"] not in arts]
        fresh.update({a["id"]: a["name"] if not a["expired"] and a["size_in_bytes"] > 10_000 else "" for a in new})
        if len(new) < len(got) or len(got) < 100 or min(a["created_at"] for a in got) < "2026-12-21":
            break
    for p in [p for p in etags if p.startswith("actions/artifacts") and not p.endswith("page=1")]:
        del etags[p]
    arts.update(fresh)
    return set(arts.values()) - {""}


def look():
    """Newest commit of every branch, in one question."""
    out = b.sh("git", "ls-remote", "--heads", "origin")
    if not out:
        raise RuntimeError("branches not readable")
    heads.clear()
    heads.update({l.split("refs/heads/")[1]: l.split()[0] for l in out.splitlines()})


branch_read, site_read, log_read, show_read, many_read = b.branch, b.site_articles, b.job_log, b.show, b.show_many
texts = {}   # branch -> (commit, {path: text}): files of a commit never change


def branch(name, needed=True):
    if name not in heads or fetched.get(name, ("",))[0] != heads[name]:
        fetched[name] = (heads.get(name), branch_read(name, needed))
    return fetched[name][1]


def texts_of(name):
    if texts.get(name, ("",))[0] != heads.get(name):
        texts[name] = (heads.get(name), {})
    return texts[name][1]


def show(name, path):
    known = texts_of(name)
    if path not in known:
        known[path] = show_read(name, path)
    return known[path]


def show_many(name, paths):
    known, paths = texts_of(name), list(paths)
    missing = [p for p in paths if p not in known]
    if missing:
        known.update(many_read(name, missing))
    return {p: known[p] for p in sorted(paths)}


def site_articles():
    if fetched.get("site") is None or time.time() - fetched.get("site_at", 0) > SITE:
        fetched["site"], fetched["site_at"] = site_read(), time.time()
    return fetched["site"]


def job_log(job):
    """A log without a result line is looked at again after half an hour, not every time."""
    if time.time() - no_result.get(job, 0) < 1800:
        return ""
    text = log_read(job)
    if not re.search(r"(\S+_v\d[\d.]*) (GREEN|HOLD) \|", text):
        no_result[job] = time.time()
    return text


def newest_main():
    """Brings the records of main up to date. False when these tools changed: the next run starts with the new ones."""
    here = b.sh("git", "rev-parse", "HEAD").strip()
    if heads["main"] == here:
        return True
    b.sh("git", "fetch", "-q", "--depth", "1", "--filter=blob:none", "origin", "main", check=True)
    changed = b.sh("git", "diff", "--name-only", here, "FETCH_HEAD", "--", "tools/live_board.py", "tools/live_loop.py", "tools/live_status.py", ".github/workflows/live_status.yml")
    if changed is None or changed.strip():
        return False
    b.sh("git", "reset", "-q", "--hard", "FETCH_HEAD", check=True)
    return True


def publish():
    url = f"https://x-access-token:{TOKEN}@github.com/{b.REPO}.git"
    git = lambda *a: subprocess.run(["git", "-C", OUT, "-c", "user.name=scaitechs-video-factory[bot]", "-c", "user.email=video-factory@users.noreply.github.com", *a], capture_output=True, text=True)
    if not os.path.isdir(os.path.join(OUT, ".git")):
        git("init", "-q", "-b", "live-status")
    git("add", "live.csv", "live.json", "board.csv")
    git("commit", "-q", "-m", time.strftime("Live status %Y-%m-%dT%H:%MZ", time.gmtime()), *(["--amend"] if git("rev-parse", "HEAD").returncode == 0 else []))
    r = git("push", "-qf", url, "live-status")
    if r.returncode:
        print("not published:", r.stderr.replace(TOKEN, "***").strip()[:200])
    else:
        tell_sheet(git("rev-parse", "HEAD").stdout.strip())
    return r.returncode == 0


def tell_sheet(version):
    """Asks the Google script (secret LIVE_BOARD_HOOK) to write these figures into tab 12 at once. Without it the sheet loads them later."""
    hook = os.environ.get("LIVE_BOARD_HOOK", "").strip()
    if not hook.startswith("https://script.google.com/"):
        return

    def call():
        try:
            q = urllib.request.Request(hook, data=json.dumps({"version": version}).encode(), headers={"Content-Type": "application/json"})
            print("  sheet:", urllib.request.urlopen(q, timeout=60).read(300).decode("utf-8", "replace").split("\n")[0][:120], flush=True)
        except Exception as e:   # the address is a secret: only the kind of error is shown
            print("  sheet not told:", type(e).__name__, getattr(e, "code", ""), flush=True)
    threading.Thread(target=call, daemon=True).start()


def main():
    b.gh, b.artifacts, b.branch, b.site_articles, b.job_log, b.show, b.show_many = gh, artifacts, branch, site_articles, job_log, show, show_many
    os.makedirs(OUT, exist_ok=True)
    end, sent, sent_at, older, wrong = time.time() + MINUTES * 60, None, 0, 0, 0
    while time.time() < end:
        t = time.time()
        try:
            look()
            if not newest_main():
                print("the tools changed: the next run takes over")
                return
            if t - older > OLDER or not os.path.exists(os.path.join(OUT, "live.csv")):
                subprocess.run([sys.executable, os.path.join(b.ROOT, "tools", "live_status.py"), OUT], check=True)
                older = time.time()
            b.PROBLEMS.clear()
            if not b.previous():   # without the last board the history line would be lost
                b._prev = None
                raise RuntimeError("last board not readable")
            b.main(OUT)
            rows = list(csv.DictReader(open(os.path.join(OUT, "board.csv"), encoding="utf-8", newline="")))
            if not any(r["Kind"] == "PAGES" for r in rows):   # website not reachable just now: keep what was known of it
                rows += [r for r in b.previous() if r["Kind"] == "PAGES"]
            b._prev = rows
            now = [tuple(r.values()) for r in rows if r["Kind"] not in ("META", "HIST")]
            if (now != sent or time.time() - sent_at > HEARTBEAT) and publish():
                sent, sent_at = now, time.time()
            wrong = 0
            print(f"  took {time.time() - t:.0f} s, GitHub requests left {left}", flush=True)
        except (Exception, SystemExit) as e:   # the last good file stays up and its age shows
            wrong += 1
            print("not read this time:", type(e).__name__, str(e).replace(TOKEN or "-", "***")[:300], flush=True)
            if wrong >= 10:
                traceback.print_exc()
                raise SystemExit("ten looks in a row failed")
            time.sleep(min(300, 15 * 2 ** wrong))
        time.sleep(max(2, PAUSE - (time.time() - t)))


if __name__ == "__main__":
    main()
