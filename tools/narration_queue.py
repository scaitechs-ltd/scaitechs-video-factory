#!/usr/bin/env python3
"""Shared narration queue (21 Dec 2026): ONE queue owns the Gemini TTS free-tier quota for every section.

The ordered list is .github/triggers/narration_queue.txt (one item per line, '#' starts a comment):
    mas92_ep03            long video in episodes/mas92_ep03
    mas92_ep02/short      the short cut in episodes/mas92_ep02/short (rendered by renderer/reel.py)
    mas92_ep02/reel       the reel cut in episodes/mas92_ep02/reel
Items are worked in list order, one at a time:
  1. Narration: tools/tts.py <folder> --strict --force. Gemini TTS free tier only, with the episode's own voice
     (episode.json "presenter" / tools/voices.json). Never Azure, never Kokoro. Each recorded part is kept and
     committed at once (tts.py strict mode). When the free-tier day is used up (tts.py exit 75) narration stops for
     the day; the next scheduled run (daily cron) carries on exactly where this one stopped. Only parts whose spoken
     text, engine or voice changed are recorded (tts.py hashes), so a one-word change re-records only that part.
  2. Skipped, without blocking the items behind them: folders not on this branch yet, non-Gemini episodes, and
     episodes whose Gemini voice is not chosen yet ("TBD", e.g. Ada until Flavio picks her voice).
  3. Render: every item whose narration is complete and whose audio changed since its last render:
     renderer/render_episode.py (long, 16:9 + SRT) or renderer/reel.py (short/reel, 9:16 + 16:9). Files go to out/,
     which the workflow uploads as an artifact (previews). Nothing is reviewed, uploaded or published.
State: status/narration_queue.json (per item, plus a per-day request log). Rendered items recorded by the earlier
Mei-only queue (status/mei_v3.json) are taken over so they are not rendered twice.

usage: python3 tools/narration_queue.py [--plan] [--per-day N] [--narrate-only | --render-only] [--commit] [--push]
  --plan     no requests, no rendering, no writes: prints what would be recorded, in order, and on which free-tier day
  --commit   commit state/audio/captions after each step (the workflow uses --push, which implies --commit)
exit 0 = every listed (non-skipped) item narrated and rendered; 3 = work left (quota, skipped or errors)
"""
import argparse, glob, json, os, re, shutil, subprocess, sys, time
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import tts  # noqa: E402  (planning helper + same hashing as the recorder)

LIST = os.path.join(ROOT, ".github", "triggers", "narration_queue.txt")
STATE = os.path.join(ROOT, "status", "narration_queue.json")
MEI_STATE = os.path.join(ROOT, "status", "mei_v3.json")
# tts.py --strict exits 75 for any GeminiQuotaExhausted; these say WHY (quota or key: stop for today; else item error)
QUOTA_RX = re.compile(r"(?i)daily quota used up|HTTP 429|RESOURCE_EXHAUSTED|GEMINI_API_KEY not set")
KEY_RX = re.compile(r"(?i)API_KEY_INVALID|API key not valid|PERMISSION_DENIED|HTTP 401|HTTP 403")


def now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def today():
    # the free-tier day resets at midnight Pacific time; 08:00 UTC is used as the boundary
    t = datetime.now(timezone.utc).timestamp() - 8 * 3600
    return datetime.fromtimestamp(t, timezone.utc).strftime("%Y-%m-%d")


def read_list(path=LIST):
    out = []
    for line in open(path, encoding="utf-8"):
        line = line.split("#", 1)[0].strip()
        if line and line not in out:
            out.append(line.strip("/"))
    return out


def folder(item):
    return os.path.join(ROOT, "episodes", item)


def kind(item):
    sub = item.split("/", 1)[1] if "/" in item else ""
    return sub if sub in ("short", "reel") else "long"


def load(path, default):
    try:
        return json.load(open(path, encoding="utf-8"))
    except (OSError, ValueError):
        return default


def save(st):
    os.makedirs(os.path.dirname(STATE), exist_ok=True)
    json.dump(st, open(STATE, "w", encoding="utf-8"), indent=1, sort_keys=True)


def plan(item):
    d = folder(item)
    if not os.path.isfile(os.path.join(d, "episode.json")):
        return {"skip": "not on this branch yet (no episode.json)"}
    p = tts.gemini_plan(d)
    if p.get("error"):
        return {"skip": p["error"]}
    if p["engine"] != "gemini":
        return {"skip": f"engine {p['engine']!r} is not Gemini (this queue never uses another engine)"}
    if not tts.voice_chosen(p["voice"]):
        return {"skip": f"Gemini voice not chosen yet ({p['voice']!r})"}
    return p


class Git:
    def __init__(self, commit, push):
        self.commit, self.push = commit or push, push

    def save(self, msg):
        if not self.commit:
            return
        subprocess.call(["git", "add", "-A", "episodes", "status/narration_queue.json"], cwd=ROOT)
        if subprocess.call(["git", "diff", "--cached", "--quiet"], cwd=ROOT) == 0:
            return
        subprocess.check_call(["git", "commit", "-qm", msg], cwd=ROOT)
        if not self.push:
            return
        branch = os.environ.get("GITHUB_REF_NAME") or subprocess.check_output(
            ["git", "rev-parse", "--abbrev-ref", "HEAD"], cwd=ROOT).decode().strip()
        for i in range(8):
            if subprocess.call(["git", "pull", "-q", "--rebase", "origin", branch], cwd=ROOT) == 0 and \
               subprocess.call(["git", "push", "-q", "origin", f"HEAD:{branch}"], cwd=ROOT) == 0:
                return
            subprocess.call(["git", "rebase", "--abort"], cwd=ROOT, stderr=subprocess.DEVNULL)
            time.sleep(5 * (i + 1))
        print("::warning::could not push; the next run records again only what is missing", flush=True)


def run_tts(d):
    """tools/tts.py --strict --force, output streamed and kept; returns (rc, output)."""
    pr = subprocess.Popen([sys.executable, os.path.join(ROOT, "tools", "tts.py"), d, "--strict", "--force"], cwd=ROOT,
                          stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
                          env=dict(os.environ, GEMINI_QUOTA_OWNER="narration_queue"))
    out = []
    for line in pr.stdout:
        print("   " + line, end="", flush=True); out.append(line)
    return pr.wait(), "".join(out)


def narrate(items, st, git):
    if not os.environ.get("GEMINI_API_KEY"):
        print("GEMINI_API_KEY is not set: no narration this run (nothing is ever recorded with another engine).", flush=True)
        return "no-key"
    day = st.setdefault("_days", {}).setdefault(today(), {"requests_ok": 0, "quota_hit": None})
    for item in items:
        rec = st.setdefault(item, {})
        p = plan(item)
        if p.get("skip"):
            rec.update(skipped=p["skip"], checked=now()); save(st)
            print(f"== skip {item}: {p['skip']}", flush=True); continue
        rec.pop("skipped", None)
        rec.update(voice=p["voice"], parts=len(p["parts"]), missing_parts=p["pending"])
        if not p["pending"]:
            rec["narrated"] = rec.get("narrated") or now(); save(st); continue
        print(f"== narrate {item} (Gemini {p['voice']}): {len(p['pending'])} of {len(p['parts'])} part(s) to record", flush=True)
        rc, out = run_tts(folder(item))
        q = plan(item)
        got = len(p["pending"]) - len(q.get("pending", p["pending"]))
        day["requests_ok"] += max(0, got)
        rec["missing_parts"] = q.get("pending", p["pending"])
        if not rec["missing_parts"]:
            rec["narrated"] = now(); rec.pop("error", None)
        else:
            rec.pop("narrated", None)
        if rc == 75 and QUOTA_RX.search(out):
            day["quota_hit"] = now()
            save(st); git.save(f"Narration queue: {item} ({len(q.get('parts', [])) - len(rec['missing_parts'])}/{len(q.get('parts', []))} parts) [narration-queue]")
            print(f"Gemini free-tier day used up after {day['requests_ok']} recorded request(s) today: narration stops here; "
                  "the next scheduled run carries on.", flush=True)
            return "quota"
        if rc == 75 and KEY_RX.search(out):
            rec["error"] = f"Gemini key refused at {now()}"; save(st)
            print("::error::the Gemini key was refused (invalid or not allowed): narration stops; fix secret GEMINI_API_KEY", flush=True)
            return "key"
        if rc != 0:
            rec["error"] = f"tts.py exit {rc} at {now()}: " + " | ".join(out.strip().splitlines()[-3:])[:400]
            print(f"::warning::{item}: tts.py exit {rc}; the queue goes on with the next item", flush=True)
        save(st)
        git.save(f"Narration queue: {item} ({len(q.get('parts', [])) - len(rec['missing_parts'])}/{len(q.get('parts', []))} parts) [narration-queue]")
    return "done"


def take_over_mei(st, items):
    """Items already rendered by the Mei-only queue keep their render (same audio)."""
    mei = load(MEI_STATE, {})
    for item in items:
        if item in st or not mei.get(item if "/" in item else f"{item}/long", {}).get("rendered"):
            continue
        p = plan(item)
        if p.get("skip") or p["pending"]:
            continue
        m = mei[item if "/" in item else f"{item}/long"]
        st[item] = {"narrated": m.get("narrated") or now(), "rendered": m["rendered"], "render_run": m.get("render_run"),
                    "rendered_signature": p["signature"], "from": "status/mei_v3.json", "voice": p["voice"], "parts": len(p["parts"])}


def render(items, st, git, deadline):
    os.makedirs(os.path.join(ROOT, "out"), exist_ok=True)
    for item in items:
        rec = st.setdefault(item, {})
        p = plan(item)
        if p.get("skip") or p["pending"]:
            continue
        if rec.get("rendered") and rec.get("rendered_signature") == p["signature"]:
            continue
        if rec.get("render_failed_signature") == p["signature"]:
            continue   # failed once with this exact audio: not retried daily (fix the episode or delete this key)
        if deadline and time.time() > deadline:
            print(f"time budget used: {item} and later renders wait for the next run", flush=True); return
        print(f"== render {item} ({kind(item)})", flush=True)
        d, k = folder(item), kind(item)
        if k == "long":
            rc = subprocess.call([sys.executable, os.path.join(ROOT, "renderer", "render_episode.py"), d, "--jobs", "4"], cwd=ROOT)
            name = json.load(open(os.path.join(d, "episode.json"), encoding="utf-8"))["name"]
            srt = os.path.join(ROOT, "out", name + ".srt")
            if rc == 0 and os.path.exists(srt):
                shutil.copy(srt, os.path.join(d, name + ".srt"))
        else:
            env = dict(os.environ, REEL_SUBDIR=k)
            rc = subprocess.call([sys.executable, os.path.join(ROOT, "renderer", "reel.py"), os.path.dirname(d),
                                  "--ratios", "916,169", "--out-dir", os.path.join(ROOT, "out")], cwd=ROOT, env=env)
            names = {json.load(open(f, encoding="utf-8")).get("name") for f in glob.glob(os.path.join(d, "*.json"))
                     if f.endswith(("episode.json", "reel.json"))} - {None}
            for f in glob.glob(os.path.join(ROOT, "out", "*.srt")):
                if os.path.splitext(os.path.basename(f))[0] in names:
                    shutil.copy(f, d)
        if rc == 0:
            rec.update(rendered=now(), rendered_signature=p["signature"], render_run=os.environ.get("GITHUB_RUN_ID", "local"))
            rec.pop("render_error", None); rec.pop("render_failed_signature", None)
        else:
            rec["render_error"] = f"exit {rc} at {now()}, run {os.environ.get('GITHUB_RUN_ID', 'local')} (see its log; e.g. longer than episode.json max_seconds)"
            rec["render_failed_signature"] = p["signature"]
        save(st)
        git.save(f"Narration queue render record: {item} [narration-queue]")


def owns(ep, items):
    """True if episodes/<ep> is narrated by this queue, never by tts.yml: listed in the queue file, marked
    "narration_locked" / "gemini_strict", or voiced by a Gemini presenter (tts.yml would fall back to Kokoro)."""
    if ep in items or any(i.split("/", 1)[0] == ep for i in items):
        return True
    cfg = load(os.path.join(folder(ep), "episode.json"), {})
    if cfg.get("narration_locked") or cfg.get("gemini_strict"):
        return True
    p = tts.gemini_plan(folder(ep))
    return p.get("engine") == "gemini"


def show_plan(items, per_day):
    total, rows = 0, []
    for item in items:
        p = plan(item)
        if p.get("skip"):
            rows.append(f"  SKIP  {item:<22} {p['skip']}"); continue
        n = len(p["pending"])
        first = total // per_day + 1 if n else None
        total += n
        last = (total - 1) // per_day + 1 if n else None
        when = "narrated" if not n else (f"day {first}" if first == last else f"days {first}-{last}")
        rows.append(f"  {n:>4}  {item:<22} Gemini {p['voice']:<8} {len(p['parts'])} part(s); {when}")
    print(f"Narration queue plan ({len(items)} items, {total} Gemini requests, at about {per_day} requests per free-tier day):")
    print("  reqs  item")
    print("\n".join(rows))
    print(f"Estimated free-tier days: {-(-total // per_day) if total else 0}. Nothing was requested, rendered or written.")
    return total


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--plan", action="store_true"); ap.add_argument("--per-day", type=int, default=int(os.environ.get("QUEUE_PER_DAY", "20")))
    ap.add_argument("--narrate-only", action="store_true"); ap.add_argument("--render-only", action="store_true")
    ap.add_argument("--commit", action="store_true"); ap.add_argument("--push", action="store_true")
    ap.add_argument("--list", default=LIST)
    ap.add_argument("--todo", action="store_true", help="print todo=true|false (workflow pre-check), nothing else")
    ap.add_argument("--owns", metavar="EPISODE", help="exit 0 if this queue narrates episodes/EPISODE (used by tts.yml to skip it)")
    a = ap.parse_args()
    items = read_list(a.list)
    if a.owns:
        sys.exit(0 if owns(a.owns.strip("/"), items) else 1)
    if a.plan:
        show_plan(items, a.per_day); return
    if a.todo:
        st = load(STATE, {})
        todo = []
        for i in items:
            p, r = plan(i), st.get(i, {})
            if p.get("skip"):
                continue
            if p["pending"] or p["signature"] not in (r.get("rendered_signature") if r.get("rendered") else None,
                                                      r.get("render_failed_signature")):
                todo.append(i)
        print("todo=" + ("true" if todo else "false")); print(f"{len(todo)} item(s) with work left", file=sys.stderr); return
    git = Git(a.commit, a.push)
    budget = float(os.environ.get("QUEUE_RENDER_BUDGET_MIN", "0") or 0)
    deadline = time.time() + budget * 60 if budget else None
    st = load(STATE, {})
    take_over_mei(st, items)
    save(st)
    if not a.render_only:
        narrate(items, st, git)
    if not a.narrate_only:
        render(items, st, git, deadline)
    st = load(STATE, {})
    left = []
    for item in items:
        r, p = st.get(item, {}), plan(item)
        if p.get("skip"):
            s = "skipped: " + p["skip"]
        elif p["pending"]:
            s = f"waiting for narration ({len(p['pending'])} of {len(p['parts'])} part(s))"
        elif r.get("rendered") and r.get("rendered_signature") == p["signature"]:
            s = "rendered"
        else:
            s = "narrated, render pending" + (f" ({r['render_error']})" if r.get("render_error") else "")
        if s != "rendered":
            left.append(item)
        print(f"  {item:<22} {s}")
    sys.exit(0 if not left else 3)


if __name__ == "__main__":
    main()
