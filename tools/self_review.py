"""Daily self-challenge review, free tier only (v1.0, 13 Dec 2026, Flavio Negri).

Reads the pipeline status and the last 3 days of GitHub Actions runs, measures each stage
(queue wait and run time, failures), and asks Gemini (free tier, "-latest" aliases) to challenge
the whole chain: speed, parallelism, reliability, review and research quality, single points of
failure. Writes status/self_review/SCAITECHS_Self_Review_<yyyymmdd>_v1.md (status data that is
already published in this repository; no secrets, no alert topics). Uses no Claude capacity and no paid service.
"""
import datetime, json, os, statistics, urllib.request, urllib.error

REPO = os.environ.get("GITHUB_REPOSITORY", "scaitechs-ltd/scaitechs-video-factory")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOW = datetime.datetime.now(datetime.timezone.utc)
MODELS = ["gemini-pro-latest", "gemini-flash-latest", "gemini-flash-lite-latest"]


def get(url, headers=None):
    req = urllib.request.Request(url, headers=headers or {})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read().decode())


def ts(s):
    return datetime.datetime.fromisoformat(s.replace("Z", "+00:00"))


def stage_stats():
    h = {"Accept": "application/vnd.github+json"}
    if os.environ.get("GITHUB_TOKEN"):
        h["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]
    since = (NOW - datetime.timedelta(days=3)).strftime("%Y-%m-%d")
    runs = []
    for page in range(1, 6):
        d = get(f"https://api.github.com/repos/{REPO}/actions/runs?per_page=100&page={page}&created=>={since}", h)
        runs += d.get("workflow_runs", [])
        if len(d.get("workflow_runs", [])) < 100:
            break
    by = {}
    for r in runs:
        if r.get("status") != "completed" or not r.get("run_started_at"):
            continue
        s = by.setdefault(r["name"], {"runs": 0, "fail": 0, "cancelled": 0, "wait_min": [], "run_min": [], "events": {}})
        s["runs"] += 1
        s["fail"] += r.get("conclusion") == "failure"
        s["cancelled"] += r.get("conclusion") == "cancelled"
        s["events"][r["event"]] = s["events"].get(r["event"], 0) + 1
        s["wait_min"].append((ts(r["run_started_at"]) - ts(r["created_at"])).total_seconds() / 60)
        s["run_min"].append((ts(r["updated_at"]) - ts(r["run_started_at"])).total_seconds() / 60)
    out = {}
    for k, s in by.items():
        out[k] = {"runs": s["runs"], "failed": s["fail"], "cancelled": s["cancelled"], "events": s["events"],
                  "median_queue_min": round(statistics.median(s["wait_min"]), 1),
                  "median_run_min": round(statistics.median(s["run_min"]), 1),
                  "max_run_min": round(max(s["run_min"]), 1)}
    return out


def ask(prompt):
    key = os.environ.get("GEMINI_API_KEY", "")
    why = []
    for m in MODELS:
        body = json.dumps({"contents": [{"parts": [{"text": prompt}]}],
                           "generationConfig": {"temperature": 0.4}}).encode()
        req = urllib.request.Request(
            f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent?key={key}",
            data=body, headers={"Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=300) as r:
                d = json.loads(r.read().decode())
            return m, d["candidates"][0]["content"]["parts"][0]["text"]
        except urllib.error.HTTPError as e:
            why.append(f"{m}: HTTP {e.code}")
        except Exception as e:  # keep going with the next model
            why.append(f"{m}: {e}")
    return None, "Gemini unavailable: " + "; ".join(why)


def main():
    status = json.load(open(os.path.join(ROOT, "status", "pipeline.json"), encoding="utf-8"))
    eps = status.pop("episodes", {})
    stats = stage_stats()
    prev = sorted(f for f in os.listdir(os.path.join(ROOT, "status", "self_review")) if f.endswith(".md")) \
        if os.path.isdir(os.path.join(ROOT, "status", "self_review")) else []
    last = open(os.path.join(ROOT, "status", "self_review", prev[-1]), encoding="utf-8").read()[:6000] if prev else "none"
    open_work = {n: e.get("next") for n, e in eps.items() if e.get("next") and not e["next"].startswith(("superseded", "linkedin", "done"))}
    prompt = f"""You are the independent reviewer of SCAITECHS LTD's automated video and article factory.
Owner's objectives: everything runs in the cloud with his laptop off; no silent failures; maximum parallelism,
no needless sequencing; one failing item never blocks others; free services only; machine processing time cut by
up to 70%; reviews and research as rich and complete as possible; narration must sound like a native British IT
professional; no client names in public content.
Challenge everything, including the tools and AIs in the chain (Claude, Gemini, Zapier, GitHub Actions, YouTube).

Pipeline status (summary): {json.dumps(status)[:12000]}
Open work per episode: {json.dumps(open_work)[:6000]}
Stage timings, last 3 days (GitHub Actions): {json.dumps(stats)}
Previous review (check which recommendations were not acted on and say so): {last}

Write a concise report in British English with these sections:
1. Where time is lost (rank stages by total delay, quote the numbers above).
2. Failures and silent stalls, with the root cause you suspect.
3. Top 5 changes, each with: expected gain, effort (S/M/L), free or not, exact file or workflow to change.
4. How to make reviews and research richer and more complete without extra paid AI capacity.
5. Risks and single points of failure, with a plan B for each.
6. Previous recommendations still not done.
Be specific; no generic advice."""
    model, text = ask(prompt)
    day = NOW.strftime("%Y%m%d")
    os.makedirs(os.path.join(ROOT, "status", "self_review"), exist_ok=True)
    path = os.path.join(ROOT, "status", "self_review", f"SCAITECHS_Self_Review_{day}_v1.md")
    with open(path, "w", encoding="utf-8") as f:
        f.write(f"# SCAITECHS self-challenge review {NOW.strftime('%d %b %Y %H-%M')} UTC\n\n")
        f.write(f"Reviewer: {model or 'none'} (free tier). Stage timings below are measured, not estimated.\n\n")
        f.write("## Measured stage timings (last 3 days)\n\n| Stage | Runs | Failed | Cancelled | Median queue (min) | Median run (min) | Max run (min) |\n|---|---|---|---|---|---|---|\n")
        for k, s in sorted(stats.items(), key=lambda x: -x[1]["median_run_min"] * x[1]["runs"]):
            f.write(f"| {k} | {s['runs']} | {s['failed']} | {s['cancelled']} | {s['median_queue_min']} | {s['median_run_min']} | {s['max_run_min']} |\n")
        f.write("\n" + text + "\n")
    print(path)


if __name__ == "__main__":
    import urllib.parse
    main()
