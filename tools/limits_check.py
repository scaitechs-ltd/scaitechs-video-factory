#!/usr/bin/env python3
"""SCAITECHS limits watchdog v1.2 (15 Dec 2026).

Why: the earlier health checks only reacted to failures. They never measured how close each service was to its limit,
so the Zapier task cap and the YouTube daily limit were found only after they had blocked the pipeline (Flavio,
15 Dec 2026). This job measures every known limit BEFORE it bites and warns early:
  OK      below 70 %          WARN   70-90 %, or a limit was hit in the last 24 h but a fallback carried on
  BREACH  90 % or more, or a stage is blocked right now          UNKNOWN  the check itself could not run (a blind spot)
A check that cannot run is never silently OK: it is reported as UNKNOWN so blind spots stay visible.

Writes status/limits.json (in the workspace; committed by whoever runs it) and prints one line per limit.
Used by tools/alert.py (every Keeper tick, ~30 min) and read first by the autopilot every run.
env: GH_TOKEN (actions:read), REPO; optional YT_DAILY_CAP (default 30: 26 went up in 24 h on 14-15 Dec without a stop).
"""
import datetime as dt
import io
import json
import os
import re
import sys
import urllib.request
import zipfile
from concurrent.futures import ThreadPoolExecutor
from zoneinfo import ZoneInfo

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = os.environ.get("REPO", "scaitechs-ltd/scaitechs-video-factory")
TOKEN = os.environ.get("GH_TOKEN", "")
NOW = dt.datetime.now(dt.timezone.utc)
DAY_AGO = NOW - dt.timedelta(hours=24)
OUT = os.path.join(ROOT, "status", "limits.json")
RESULTS = []


def add(name, level, detail, plan_b="", used=None, limit=None):
    pct = round(100 * used / limit) if used is not None and limit else None
    RESULTS.append({"name": name, "level": level, "used": used, "limit": limit, "pct": pct,
                    "detail": detail, "plan_b": plan_b})


def level_for(pct):
    return "BREACH" if pct >= 90 else "WARN" if pct >= 70 else "OK"


def ts(s):
    return dt.datetime.fromisoformat(str(s).replace("Z", "+00:00"))


def gh(path, raw=False):
    req = urllib.request.Request("https://api.github.com/" + path, headers={
        "Authorization": "Bearer " + TOKEN, "Accept": "application/vnd.github+json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        data = r.read()
    return data if raw else json.loads(data or b"null")


def recent_runs(workflow, n=6):
    runs = gh(f"repos/{REPO}/actions/workflows/{workflow}/runs?per_page={n}").get("workflow_runs", [])
    return [r for r in runs if ts(r["created_at"]) >= DAY_AGO]


def run_log_text(run_id):
    try:
        z = zipfile.ZipFile(io.BytesIO(gh(f"repos/{REPO}/actions/runs/{run_id}/logs", raw=True)))
        return "\n".join(z.read(n).decode("utf-8", "replace") for n in z.namelist() if n.endswith(".txt"))
    except Exception:
        return ""


def check(fn):
    try:
        fn()
    except Exception as e:
        add(fn.__name__.replace("check_", ""), "UNKNOWN", f"check could not run: {str(e)[:120]}")


# ---------------------------------------------------------------- the checks
def check_azure_tts():
    u = json.load(open(os.path.join(ROOT, "status", "tts_usage.json"), encoding="utf-8"))
    sys.path.insert(0, os.path.join(ROOT, "tools")); import tts
    m = u.get(tts.azure_period(), {})
    used, limit = int(m.get("azure_chars", 0)), tts.azure_limit()
    pct = 100 * used / limit
    detail = f"{used:,} of {limit:,} English characters ({tts.azure_period()}, limit in status/azure_budget.json)"
    upd = m.get("updated")
    if upd and (NOW - ts(upd)).days >= 2:
        detail += f"; usage file last updated {ts(upd):%d %b}, so the figure may be low"
    add("Azure TTS allowance", level_for(pct), detail, "recording stops at the limit; raising it needs Flavio's OK", used, limit)


def check_youtube_daily():
    cap = int(os.environ.get("YT_DAILY_CAP", "30"))
    n = 0
    stop = ""
    for f in ("uploaded.json", "reels_uploaded.json"):
        p = os.path.join(ROOT, "uploads", f)
        if not os.path.exists(p):
            continue
        j = json.load(open(p, encoding="utf-8"))
        items = j.get("uploaded", j) if isinstance(j, dict) else {}
        if isinstance(items, dict):
            n += sum(1 for v in items.values() if isinstance(v, dict) and v.get("uploaded_at")
                     and ts(v["uploaded_at"]) >= DAY_AGO)
        st = j.get("state", {}) if isinstance(j, dict) else {}
        if st.get("stopped_at") and ts(st["stopped_at"]) >= DAY_AGO:
            stop = f"; YouTube stopped uploads at {ts(st['stopped_at']):%d %b %H:%M} UTC ({st.get('stop_reason', '')[:60]})"
    lvl = "BREACH" if stop else level_for(100 * n / cap)
    add("YouTube uploads (rolling 24 h)", lvl, f"{n} uploaded in the last 24 h, safe daily cap {cap}{stop}",
        "Spread uploads over days, oldest first; the quota resets at midnight Pacific", n, cap)


# v1.1 (15 Dec 2026): GitHub prints each step's own script in the log (cyan, ESC[36;1m). Our scripts contain the words
# "daily quota used up", so every idle run counted as a quota hit and the level sat on BREACH. Those lines are skipped.
ECHOED = "\x1b[36;1m"
RE_PREPAID = re.compile(r"\b402 (?:from|Payment)|\"code\": 402|Payment Required")
RE_DAILY = re.compile(r"PerDay|daily (?:free-tier )?quota used up", re.I)
RE_RATE = re.compile(r"\b429 from\b|HTTP (?:Error )?429\b|\"code\": 429\b|RESOURCE_EXHAUSTED")


def gemini_signs(text):
    """Real quota messages in one run log: lists of times for (daily quota, rate limit, prepaid credit gone)."""
    daily, rate, prepaid = [], [], []
    for line in text.splitlines():
        if ECHOED in line:
            continue
        hit = (prepaid if RE_PREPAID.search(line) else daily if RE_DAILY.search(line)
               else rate if RE_RATE.search(line) else None)
        m = re.match(r"\ufeff?(\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d)", line)
        if hit is not None and m:
            hit.append(ts(m.group(1) + "Z"))
    return daily, rate, prepaid


def last_gemini_reset(now=None):
    """The free daily quota resets at midnight Pacific (08:00 UTC in winter, 07:00 UTC in summer)."""
    local = (now or NOW).astimezone(ZoneInfo("America/Los_Angeles"))
    return local.replace(hour=0, minute=0, second=0, microsecond=0).astimezone(dt.timezone.utc)


def check_gemini():
    plan_b = "Gemma models; spread jobs; hold the rest to the 08:00 UTC reset"
    daily, rate, prepaid, ids, unread = [], [], [], [], 0
    for wf in ("review.yml", "translate_web.yml", "article_draft.yml", "second_review.yml", "autofix.yml"):
        try:
            ids += [r["id"] for r in recent_runs(wf, 50) if r.get("status") == "completed"
                    and r.get("conclusion") not in ("skipped", "cancelled")]
        except Exception:
            unread += 1
    with ThreadPoolExecutor(6) as pool:
        for text in pool.map(run_log_text, ids):
            if not text:
                unread += 1
                continue
            d, h, c = gemini_signs(text)
            daily, rate, prepaid = daily + d, rate + h, prepaid + c
    reset = last_gemini_reset()
    today = [t for t in daily if t >= reset]
    blind = f"; {unread} run logs or lists could not be read" if unread else ""
    if prepaid:
        add("Gemini free tier", "BREACH", f"prepaid credit used up (HTTP 402), latest {max(prepaid):%d %b %H:%M} UTC{blind}", plan_b)
    elif today:
        early = min(today).hour < 18
        add("Gemini free tier", "BREACH" if early else "WARN",
            f"daily quota used up since {min(today):%d %b %H:%M} UTC (reset was {reset:%H:%M} UTC)"
            + ("; ran out before evening, so the night is at risk" if early else "") + blind, plan_b)
    elif daily or rate:
        bits = ([f"daily quota ran out before the last reset, latest {max(daily):%d %b %H:%M} UTC"] if daily else []) \
            + ([f"short rate limits, latest {max(rate):%d %b %H:%M} UTC"] if rate else [])
        add("Gemini free tier", "WARN", f"no daily-quota message since the {reset:%d %b %H:%M} UTC reset; "
            + "; ".join(bits) + blind, plan_b)
    elif unread:
        add("Gemini free tier", "UNKNOWN", blind.lstrip("; "), plan_b)
    else:
        add("Gemini free tier", "OK", "no quota errors in the last 24 h", plan_b)


SECRET_SIGNS = {
    "linkedin.yml": (r"LINKEDIN_TOKEN not set|^\S+[ \t]+LINKEDIN_TOKEN:[ \t]*\r?$", "LINKEDIN_TOKEN"),
    "mailroom.yml": (r"Gmail permission|insufficient.*scope|idle until", "Google token with Gmail permission"),
    "youtube_upload.yml": (r"Secret YT_\w+ is not set", "YT_CLIENT_ID / YT_CLIENT_SECRET / YT_REFRESH_TOKEN"),
}


def check_secrets():
    missing, unknown = [], []
    for wf, (pat, label) in SECRET_SIGNS.items():
        try:
            runs = gh(f"repos/{REPO}/actions/workflows/{wf}/runs?per_page=1").get("workflow_runs", [])
        except Exception:
            unknown.append(label)
            continue
        if not runs:
            unknown.append(label + " (never run)")
            continue
        text = run_log_text(runs[0]["id"])
        if not text:  # an unreadable log (or a run still going) is a blind spot, never "present"
            unknown.append(label + " (log not readable)")
        elif re.search(pat, text, re.I | re.M):  # an empty env line also shows a missing secret in a preview run
            missing.append(label)
    if missing:
        add("Secrets the workers need", "WARN", "missing: " + ", ".join(missing)
            + ("; not checked: " + ", ".join(unknown) if unknown else ""),
            "Workers skip cleanly; steps in the private set-up guide and the Drive Connection_Check notes")
    else:
        add("Secrets the workers need", "OK" if not unknown else "UNKNOWN",
            "all present" if not unknown else "not checked: " + ", ".join(unknown))


def check_token_age():
    p = os.path.join(ROOT, "status", "secret_dates.json")
    d = json.load(open(p, encoding="utf-8")) if os.path.exists(p) else {}
    for name, life in (("LINKEDIN_TOKEN", 60), ("LINKEDIN_ORG_TOKEN", 60)):
        set_on = d.get(name)
        if not set_on:
            continue
        age = (NOW - ts(set_on)).days
        add(f"{name} age", level_for(100 * age / life), f"set {ts(set_on):%d %b}, {age} of {life} days",
            "Flavio renews the token (about 5 minutes) and the date in status/secret_dates.json", age, life)


def check_actions_minutes():
    repo = gh(f"repos/{REPO}")
    if not repo.get("private"):
        add("GitHub Actions minutes", "OK", "public repository: standard runners are free and unlimited")
        return
    add("GitHub Actions minutes", "UNKNOWN", "private repository: minutes not readable with this token",
        "Batch work; no card on the org, so runs stop at the cap instead of charging")


def check_scheduler_alive():
    runs = gh(f"repos/{REPO}/actions/workflows/keeper.yml/runs?per_page=1").get("workflow_runs", [])
    age = (NOW - ts(runs[0]["created_at"])).total_seconds() / 60 if runs else 9999
    lvl = "OK" if age <= 75 else "BREACH"
    add("Keeper (the only timer for the sweeps)", lvl, f"last tick {round(age)} min ago",
        "Its hourly schedule restarts it; else dispatch keeper.yml by hand")


def main():
    for fn in (check_azure_tts, check_youtube_daily, check_gemini, check_secrets, check_token_age,
               check_actions_minutes, check_scheduler_alive):
        check(fn)
    add("Not monitored (no access from here)", "UNKNOWN",
        "Azure Static Web Apps bandwidth (100 GB/month), Azure storage, Google API quotas beyond YouTube uploads",
        "Checked by hand in the autopilot's weekly review")
    worst = max((r["level"] for r in RESULTS if r["name"] != "Not monitored (no access from here)"),
                key=["OK", "UNKNOWN", "WARN", "BREACH"].index, default="OK")
    out = {"schema": "scaitechs.limits/1", "generated_at": NOW.strftime("%Y-%m-%dT%H:%M:%SZ"), "worst": worst,
           "limits": RESULTS}
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    json.dump(out, open(OUT, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    for r in RESULTS:
        print(f"{r['level']:7} {r['name']}: {r['detail']}")
    return out


if __name__ == "__main__":
    main()
