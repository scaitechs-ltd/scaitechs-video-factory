#!/usr/bin/env python3
"""SCAITECHS alert job v1.0 (14 Dec 2026, autopilot). Replaces the Zapier Alert Repeaters / 30-min Status Zaps.

Free route only: runs in GitHub Actions (public repo, free minutes) and tells Flavio through
  1. one GitHub issue titled "Pipeline alert" (GitHub emails / pushes it to repository watchers), and
  2. ntfy.sh, only when the repo secret NTFY_TOPIC is set (the topic is never written into this public repo).

Rules (Flavio, 14 Dec 2026):
  - Quiet nights 22:00-07:00 London: only SERIOUS problems ring (website down, status unreadable or stale > 3 h,
    something publishing wrongly). Everything else is held for one short morning line at 07:00-07:59.
  - Brief: one or two lines per message.
  - Repeat at most every 30 minutes while a problem stays open; close the issue when everything is clear.
Decisions waiting for Flavio are NOT alerts: they go only into the morning line.
"""
import datetime
import json
import os
import sys
import urllib.request
from zoneinfo import ZoneInfo

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = os.environ.get("REPO", "scaitechs-ltd/scaitechs-video-factory")
TOKEN = os.environ.get("GH_TOKEN", "")
NTFY = os.environ.get("NTFY_TOPIC", "").strip()
WEBSITE = "https://scaitechs.com"
TITLE = "Pipeline alert"
NOW = datetime.datetime.now(datetime.timezone.utc)
LON = NOW.astimezone(ZoneInfo("Europe/London"))
QUIET = LON.hour >= 22 or LON.hour < 7
MORNING = LON.hour == 7


def gh(method, path, body=None):
    req = urllib.request.Request("https://api.github.com/" + path, method=method,
                                 data=json.dumps(body).encode() if body is not None else None,
                                 headers={"Authorization": "Bearer " + TOKEN, "Accept": "application/vnd.github+json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read() or b"null")


def site_up():
    for _ in range(2):
        try:
            req = urllib.request.Request(WEBSITE, headers={"User-Agent": "scaitechs-alert/1.0"})
            with urllib.request.urlopen(req, timeout=20) as r:
                if r.status < 500:
                    return True
        except urllib.error.HTTPError as e:
            if e.code < 500:
                return True
        except Exception:
            pass
    return False


def problems():
    serious, normal, needs = [], [], []
    try:
        s = json.load(open(os.path.join(ROOT, "status", "pipeline.json"), encoding="utf-8"))
    except Exception:
        return ["Pipeline status cannot be read: the video factory may be down."], [], []
    try:
        age_h = (NOW - datetime.datetime.fromisoformat(s["generated_at"].replace("Z", "+00:00"))).total_seconds() / 3600
    except Exception:
        age_h = 99
    if age_h > 3:
        serious.append(f"Pipeline status not updated for {round(age_h)} h: the status job has stopped.")
    for b in s.get("blockers", []):
        (serious if "publish" in b.lower() and "wrong" in b.lower() else normal).append(str(b)[:200])
    needs = [str(n)[:160] for n in s.get("needs_flavio", [])]
    if not site_up():
        serious.insert(0, "scaitechs.com is not answering (checked twice).")
    return serious, normal, needs


def ntfy(title, body, priority):
    if not NTFY:
        return "no topic"
    req = urllib.request.Request("https://ntfy.sh/" + NTFY, data=body[:3500].encode(), method="POST",
                                 headers={"Title": title, "Priority": priority, "Tags": "rotating_light" if priority == "urgent" else "bar_chart"})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.status
    except Exception as e:
        return "failed " + str(e)[:80]


def main():
    serious, normal, needs = problems()
    issues = gh("GET", f"repos/{REPO}/issues?state=open&per_page=50") or []
    issue = next((i for i in issues if i.get("title") == TITLE), None)
    ring = serious + ([] if QUIET else normal)
    stamp = LON.strftime("%d %b %H:%M")
    print(f"London {stamp} quiet={QUIET} serious={len(serious)} normal={len(normal)} needs={len(needs)}")

    if MORNING:
        # one morning line: held problems plus how many decisions wait (sent once: only if not already sent today)
        today = LON.strftime("%Y-%m-%d")
        sent_today = False
        if issue:
            cs = gh("GET", f"repos/{REPO}/issues/{issue['number']}/comments?per_page=100") or []
            sent_today = any(c["body"].startswith("Morning " + today) for c in cs)
        if not sent_today and (normal or serious):
            line = f"Morning {today}: " + "; ".join((serious + normal)[:3]) + \
                   (f". {len(needs)} decision(s) wait on the programme board." if needs else ".")
            if not issue:
                issue = gh("POST", f"repos/{REPO}/issues", {"title": TITLE, "body": line})
            else:
                gh("POST", f"repos/{REPO}/issues/{issue['number']}/comments", {"body": line})
            print("ntfy", ntfy("SCAITECHS morning", line, "default"))
            return

    if not ring:
        if issue and not (serious or normal):
            gh("POST", f"repos/{REPO}/issues/{issue['number']}/comments", {"body": f"Cleared {stamp} London."})
            gh("PATCH", f"repos/{REPO}/issues/{issue['number']}", {"state": "closed"})
            print("closed")
        return

    body = f"{stamp} London: " + "; ".join(ring[:3]) + ("" if len(ring) <= 3 else f" (+{len(ring) - 3} more)")
    if issue:
        upd = datetime.datetime.fromisoformat(issue["updated_at"].replace("Z", "+00:00"))
        if (NOW - upd).total_seconds() < 29 * 60:
            print("repeat suppressed (< 30 min)")
            return
        gh("POST", f"repos/{REPO}/issues/{issue['number']}/comments", {"body": body})
    else:
        gh("POST", f"repos/{REPO}/issues", {"title": TITLE, "body": body + "\n\nRaised by tools/alert.py (GitHub Actions); closes itself when clear."})
    print("ntfy", ntfy("SCAITECHS: " + ring[0][:60], body, "urgent" if serious else "high"))


if __name__ == "__main__":
    try:
        main()
    except Exception as e:  # an alert job must never fail noisily itself; the log shows why
        print("alert job error:", e)
        sys.exit(0)
