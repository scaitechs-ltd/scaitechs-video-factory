#!/usr/bin/env python3
"""Circuit breaker v1.0 (22 Dec 2026, Flavio: "get rid of the failure storms forever").

Runs every 30 minutes in GitHub Actions (free, outside Claude). Two checks:
  1. A workflow whose last 3 finished runs all FAILED is switched off (gh workflow disable, reversible with
     `gh workflow enable`), so it can never fail 50 times in a row again.
  2. Mass firing: more than STORM_LIMIT runs started in the last hour: the workflow that started the most is switched
     off and an alert rings (22 Dec 2026).
Every action is written to status/circuit_breaker.json and announced once via ntfy (repo secret NTFY_TOPIC).
It never deletes anything and never re-enables a workflow by itself: re-enabling is a decision for Flavio.
"""
import datetime, json, os, subprocess, urllib.request

REPO = os.environ.get("REPO", "scaitechs-ltd/scaitechs-video-factory")
NTFY = os.environ.get("NTFY_TOPIC", "").strip()
FAILS = int(os.environ.get("BREAKER_FAILS", "3"))
STORM_LIMIT = int(os.environ.get("STORM_LIMIT", "150"))
KEEP = {"Circuit breaker"}          # never switches itself off
LOG = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "status", "circuit_breaker.json")
NOW = datetime.datetime.now(datetime.timezone.utc)


def gh(*args):
    return json.loads(subprocess.run(["gh", "api", *args], capture_output=True, text=True, check=True).stdout or "{}")


def ntfy(title, body):
    if not NTFY:
        print(f"(no NTFY_TOPIC) {title}: {body}"); return
    req = urllib.request.Request(f"https://ntfy.sh/{NTFY}", data=body.encode(), method="POST",
                                 headers={"Title": title, "Priority": "high", "Tags": "warning"})
    try:
        urllib.request.urlopen(req, timeout=20).read()
    except Exception as e:  # an alert problem must not break the breaker
        print(f"ntfy failed: {e}")


def main():
    log = []
    try:
        log = json.load(open(LOG))
    except (OSError, ValueError):
        pass
    acted = []
    for w in gh(f"repos/{REPO}/actions/workflows?per_page=100").get("workflows", []):
        if w.get("state") != "active" or w.get("name") in KEEP:
            continue
        runs = gh(f"repos/{REPO}/actions/workflows/{w['id']}/runs?status=completed&per_page=10").get("workflow_runs", [])
        done = [r for r in runs if r.get("conclusion") in ("success", "failure")][:FAILS]
        if len(done) == FAILS and all(r["conclusion"] == "failure" for r in done):
            subprocess.run(["gh", "api", "-X", "PUT", f"repos/{REPO}/actions/workflows/{w['id']}/disable"], check=True)
            line = f"switched off '{w['name']}' after {FAILS} failed runs in a row (last: {done[0]['html_url']})"
            acted.append(line); print(line)
    since = (NOW - datetime.timedelta(hours=1)).strftime("%Y-%m-%dT%H:%M:%SZ")
    n = gh(f"repos/{REPO}/actions/runs?created=>={since}&per_page=1").get("total_count", 0)
    if n > STORM_LIMIT:
        # 22 Dec 2026: a storm is stopped, not only reported: the workflow that started most runs in the hour is switched off
        counts, page = {}, 1
        while page <= 10:
            rs = gh(f"repos/{REPO}/actions/runs?created=>={since}&per_page=100&page={page}").get("workflow_runs", [])
            for r in rs:
                counts[(r["workflow_id"], r["name"])] = counts.get((r["workflow_id"], r["name"]), 0) + 1
            if len(rs) < 100:
                break
            page += 1
        top = sorted(((c, k) for k, c in counts.items() if k[1] not in KEEP), reverse=True)
        line = f"mass firing: {n} runs started in the last hour (limit {STORM_LIMIT})"
        if top:
            c, (wid, name) = top[0]
            subprocess.run(["gh", "api", "-X", "PUT", f"repos/{REPO}/actions/workflows/{wid}/disable"], check=True)
            line += f"; switched off '{name}' ({c} runs this hour)"
        acted.append(line); print(line)
    if acted:
        log = (log + [{"at": NOW.isoformat(timespec="seconds"), "what": a} for a in acted])[-200:]
        os.makedirs(os.path.dirname(LOG), exist_ok=True)
        json.dump(log, open(LOG, "w"), indent=1)
        ntfy("SCAITECHS factory: circuit breaker", "\n".join(acted))
    else:
        print(f"all clear ({n} runs in the last hour)")


if __name__ == "__main__":
    main()
