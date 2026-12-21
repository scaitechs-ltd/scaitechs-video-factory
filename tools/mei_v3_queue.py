#!/usr/bin/env python3
"""Mei v3 preview queue (21 Dec 2026): narrates and renders Mei's six Academy videos, one item at a time.

Items, in order, per episode: long 16:9 video, short (2-3 min, 9:16 + 16:9), reel (40-60 s, 9:16 + 16:9).
  1. Narration: tools/tts.py (Gemini TTS free tier, Mei = Aoede, strict: never another engine). Each recorded part is
     committed at once; when the free-tier day is used up (tts.py exit 75) narration stops and the next run carries on.
  2. Render: every item whose narration is complete and not yet rendered: renderer/render_episode.py (long) or
     renderer/reel.py with REEL_SUBDIR=short|reel. Files go to out/ (uploaded as a workflow artifact by the workflow).
  3. State in status/mei_v3.json. Nothing is uploaded to YouTube, LinkedIn or the website, and nothing is reviewed.

usage: python3 tools/mei_v3_queue.py [--narrate-only] [--render-only] [--push]
exit 0 = every item rendered; 3 = items still waiting (quota or errors); see status/mei_v3.json
"""
import argparse, glob, json, os, re, subprocess, sys, time
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EPISODES = ["mas92_ep02", "evo_ep08", "nt_19", "nt_20", "nt_21", "nt_23"]
STATE = os.path.join(ROOT, "status", "mei_v3.json")


def now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def items():
    for e in EPISODES:
        for kind in ("long", "short", "reel"):
            yield e, kind


def folder(ep, kind):
    return os.path.join(ROOT, "episodes", ep) if kind == "long" else os.path.join(ROOT, "episodes", ep, kind)


def parts_complete(ep, kind):
    d = folder(ep, kind)
    cfg = json.load(open(os.path.join(d, "episode.json"), encoding="utf-8"))
    stem = os.path.splitext(os.path.basename(cfg["parts"]))[0]
    rx = re.compile("^" + re.escape(stem).replace(re.escape("{n}"), r"(\d+)") + r"\.ssml$")
    ns = [int(m.group(1)) for f in os.listdir(os.path.join(d, "ssml")) for m in [rx.match(f)] if m]
    missing = [n for n in ns if not os.path.exists(os.path.join(d, cfg["parts"].format(n=n)))]
    hashes = {}
    try:
        hashes = json.load(open(os.path.join(d, "audio", ".tts_hashes.json"), encoding="utf-8"))
    except (OSError, ValueError):
        pass
    stale = [n for n in ns if not str(hashes.get(os.path.basename(cfg["parts"].format(n=n)), {}).get("engine", "")).startswith("gemini:")]
    return ns, sorted(set(missing) | set(stale))


def load():
    try:
        return json.load(open(STATE, encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def save(st):
    os.makedirs(os.path.dirname(STATE), exist_ok=True)
    json.dump(st, open(STATE, "w", encoding="utf-8"), indent=1, sort_keys=True)


def git_commit(msg, push):
    subprocess.call(["git", "add", "-A", "episodes", "status/mei_v3.json"], cwd=ROOT)
    if subprocess.call(["git", "diff", "--cached", "--quiet"], cwd=ROOT) == 0:
        return
    subprocess.check_call(["git", "commit", "-qm", msg], cwd=ROOT)
    if push:
        branch = os.environ.get("GITHUB_REF_NAME") or subprocess.check_output(["git", "rev-parse", "--abbrev-ref", "HEAD"], cwd=ROOT).decode().strip()
        for i in range(8):
            if subprocess.call(["git", "pull", "-q", "--rebase", "origin", branch], cwd=ROOT) == 0 and \
               subprocess.call(["git", "push", "-q", "origin", f"HEAD:{branch}"], cwd=ROOT) == 0:
                return
            subprocess.call(["git", "rebase", "--abort"], cwd=ROOT, stderr=subprocess.DEVNULL)
            time.sleep(5 * (i + 1))
        print("::warning::could not push; the next run records again only what is missing", flush=True)


def narrate(st, push):
    for ep, kind in items():
        key = f"{ep}/{kind}"
        ns, todo = parts_complete(ep, kind)
        rec = st.setdefault(key, {})
        rec["parts"] = len(ns)
        if not todo:
            rec["narrated"] = rec.get("narrated") or now(); continue
        print(f"== narrate {key}: {len(todo)} of {len(ns)} part(s) to record", flush=True)
        rc = subprocess.call([sys.executable, os.path.join(ROOT, "tools", "tts.py"), folder(ep, kind)], cwd=ROOT)
        ns, todo = parts_complete(ep, kind)
        rec["missing_parts"] = todo
        if not todo:
            rec["narrated"] = now(); rec.pop("error", None)
        save(st)
        git_commit(f"Mei v3 narration: {key} ({len(ns) - len(todo)}/{len(ns)} parts) [mei-v3]", push)
        if rc == 75:
            print("Gemini free-tier day used up: narration stops here; rendering what is complete.", flush=True)
            return False
        if rc != 0:
            rec["error"] = f"tts.py exit {rc} at {now()}"; save(st)
    return True


def render(st, push):
    os.makedirs(os.path.join(ROOT, "out"), exist_ok=True)
    for ep, kind in items():
        key = f"{ep}/{kind}"
        rec = st.setdefault(key, {})
        ns, todo = parts_complete(ep, kind)
        if todo or rec.get("rendered"):
            continue
        print(f"== render {key}", flush=True)
        if kind == "long":
            rc = subprocess.call([sys.executable, os.path.join(ROOT, "renderer", "render_episode.py"), folder(ep, "long"), "--jobs", "4"], cwd=ROOT)
            name = json.load(open(os.path.join(folder(ep, "long"), "episode.json")))["name"]
            srt = os.path.join(ROOT, "out", name + ".srt")
            if rc == 0 and os.path.exists(srt):
                import shutil
                shutil.copy(srt, os.path.join(folder(ep, "long"), name + ".srt"))
        else:
            env = dict(os.environ, REEL_SUBDIR=kind)
            rc = subprocess.call([sys.executable, os.path.join(ROOT, "renderer", "reel.py"), os.path.join(ROOT, "episodes", ep),
                                  "--ratios", "916,169", "--out-dir", os.path.join(ROOT, "out")], cwd=ROOT, env=env)
            for f in glob.glob(os.path.join(ROOT, "out", f"*_{kind.title()}_v*.srt")):
                import shutil
                shutil.copy(f, folder(ep, kind))
        if rc == 0:
            rec["rendered"] = now(); rec["render_run"] = os.environ.get("GITHUB_RUN_ID", "local"); rec.pop("render_error", None)
        else:
            rec["render_error"] = f"exit {rc} at {now()}"
        save(st)
        git_commit(f"Mei v3 render record: {key} [mei-v3]", push)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--narrate-only", action="store_true"); ap.add_argument("--render-only", action="store_true")
    ap.add_argument("--push", action="store_true")
    a = ap.parse_args()
    st = load()
    if not a.render_only:
        narrate(st, a.push)
    if not a.narrate_only:
        render(st, a.push)
    st = load()
    left = [k for k, v in st.items() if not v.get("rendered")]
    st_summary = {k: ("rendered" if v.get("rendered") else "narrated" if v.get("narrated") else f"waiting ({len(v.get('missing_parts', []))} parts)")
                  for k, v in sorted(st.items())}
    print(json.dumps(st_summary, indent=1))
    sys.exit(0 if not left and len(st) == 18 else 3)


if __name__ == "__main__":
    main()
