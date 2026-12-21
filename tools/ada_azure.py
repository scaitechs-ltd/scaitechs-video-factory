#!/usr/bin/env python3
"""Ada on Azure (21 Dec 2026, Flavio): plan and bookkeeping for .github/workflows/ada_azure_narration.yml.

Ada (presenter ADA, CAFM and EAM) is narrated with Azure AI Speech, voice en-NG-EzinneNeural (tools/voices.json), on the
paid Standard S0 tier. The workflow records every Ada episode in PARALLEL (one job per episode) and renders previews.
This helper does the parts that must not run in parallel:

  python3 tools/ada_azure.py plan --src <branch>=<checkout> [--src ...] [--only "ep1 ep2"] [--github-output FILE]
      Finds Ada's episodes (episode.json "presenter": "ADA"; long videos and short/reel cuts) in each branch checkout,
      asks tools/tts.py --dry-run --engine azure what each one would record (only parts whose spoken text, voice or
      challenger voices changed), and checks the WHOLE batch against the hard monthly cap before anything is sent:
      characters already metered this month (status/tts_usage.json on main) + characters of the batch must stay within
      AZURE_TTS_HARD_CAP (default 1,500,000). Over the cap = exit 1, nothing starts. Episodes with nothing to record and
      an up-to-date preview record are left out. Writes matrix=<json>, count=<n>, chars=<n> to --github-output.
  python3 tools/ada_azure.py render-mark <episode folder>
      After a successful render: records the narration signature in <episode>/audio/.azure_render.json, so the next
      run renders the episode again only if its audio changed.
  python3 tools/ada_azure.py usage-merge <dir> [--run RUN_ID]
      Adds the characters every parallel job sent (one JSON per episode in <dir>) to status/tts_usage.json in ONE
      write (the jobs never write the shared meter themselves) and keeps a per-episode record in
      status/ada_azure_narration.json.
"""
import argparse, glob, hashlib, json, os, re, subprocess, sys
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import tts  # noqa: E402

RECORD = os.path.join(ROOT, "status", "ada_azure_narration.json")
PRESENTER = "ADA"


def load(p, default):
    try:
        return json.load(open(p, encoding="utf-8"))
    except (OSError, ValueError):
        return default


def discover(checkout):
    """[(item, folder)] of Ada's episodes in a branch checkout: episodes/<ep> and episodes/<ep>/{short,reel}."""
    out = []
    for cfg in sorted(glob.glob(os.path.join(checkout, "episodes", "*", "episode.json")) +
                      glob.glob(os.path.join(checkout, "episodes", "*", "short", "episode.json")) +
                      glob.glob(os.path.join(checkout, "episodes", "*", "reel", "episode.json"))):
        if load(cfg, {}).get("presenter") != PRESENTER:
            continue
        d = os.path.dirname(cfg)
        if not glob.glob(os.path.join(d, "ssml", "*.ssml")):
            continue
        out.append((os.path.relpath(d, os.path.join(checkout, "episodes")).replace(os.sep, "/"), d))
    return out


def kind(item):
    sub = item.split("/", 1)[1] if "/" in item else ""
    return sub if sub in ("short", "reel") else "long"


def signature(folder):
    """Narration signature: the recorder's hash records of the episode's current parts."""
    cfg = load(os.path.join(folder, "episode.json"), {})
    files = sorted(glob.glob(os.path.join(folder, "ssml", "*.ssml")))
    try:
        files = tts.current_parts(folder, files, cfg)
    except SystemExit:
        pass
    hashes = load(os.path.join(folder, "audio", ".tts_hashes.json"), {})
    names = [os.path.splitext(os.path.basename(f))[0] + ".mp3" for f in files]
    return hashlib.sha256(json.dumps([hashes.get(n) for n in names], sort_keys=True).encode()).hexdigest()[:16]


def dry_run(folder):
    """What tools/tts.py would record for this folder with Azure: (parts to record, characters, copies, engine line)."""
    pr = subprocess.run([sys.executable, os.path.join(ROOT, "tools", "tts.py"), folder, "--engine", "azure", "--force",
                         "--dry-run"], capture_output=True, text=True)
    if pr.returncode != 0:
        raise RuntimeError((pr.stdout + pr.stderr).strip().splitlines()[-1] if (pr.stdout + pr.stderr).strip() else
                           f"tts.py exit {pr.returncode}")
    parts = chars = copies = 0
    engine = ""
    for line in pr.stdout.splitlines():
        m = re.search(r"^would record .* \((\d+) SSML characters\)$", line)
        if m:
            parts += 1; chars += int(m.group(1))
        elif line.startswith("copy (same text"):
            copies += 1
        elif line.startswith("Engine:"):
            engine = line
    return parts, chars, copies, engine


def cmd_plan(a):
    only = set((a.only or "").replace(",", " ").split())
    rows, matrix, errors = [], [], []
    seen = set()
    for spec in a.src:
        branch, _, checkout = spec.partition("=")
        for item, folder in discover(checkout):
            if only and item not in only and item.split("/", 1)[0] not in only:
                continue
            if item in seen:
                errors.append(f"{item}: found on more than one branch ({branch}); give one branch only"); continue
            seen.add(item)
            try:
                parts, chars, copies, engine = dry_run(folder)
            except RuntimeError as e:
                errors.append(f"{item} ({branch}): {e}"); continue
            if "azure:" not in engine:
                errors.append(f"{item} ({branch}): not an Azure episode ({engine or 'no engine line'})"); continue
            rendered = load(os.path.join(folder, "audio", ".azure_render.json"), {}).get("signature")
            render_needed = bool(parts or copies) or rendered != signature(folder)
            rows.append((item, branch, parts, copies, chars, render_needed))
            if parts or copies or render_needed or a.rerender:
                matrix.append({"item": item, "branch": branch, "kind": kind(item), "parts": parts, "chars": chars,
                               "slug": item.replace("/", "-")})
    total = sum(r[4] for r in rows)
    used = tts.azure_used()
    cap = tts.AZURE_HARD_CAP
    print(f"Ada on Azure ({tts.load_json(tts.VOICES, {}).get('presenters', {}).get(PRESENTER, {}).get('azure_voice')}): "
          f"{len(rows)} episode(s) found, {len(matrix)} with work to do")
    print(f"  {'item':<16} {'branch':<18} {'parts':>5} {'copies':>6} {'chars':>8}  render")
    for item, branch, parts, copies, chars, rn in rows:
        print(f"  {item:<16} {branch:<18} {parts:>5} {copies:>6} {chars:>8}  {'yes' if rn else 'up to date'}")
    print(f"Characters to send: {total:,}. Metered this month before the run: {used:,}. Hard cap: {cap:,}. "
          f"After the run: {used + total:,} ({'within' if used + total <= cap else 'OVER'} the cap).")
    for e in errors:
        print(f"::error::{e}")
    ok = not errors and used + total <= cap
    if used + total > cap:
        print(f"::error::The batch ({total:,} characters) would pass the hard monthly cap ({used:,} already used of {cap:,}). "
              "Nothing was sent. Narrate fewer episodes (input 'only'), wait for the monthly reset, or raise the cap "
              "(repository variable AZURE_TTS_HARD_CAP) with Flavio's OK.")
    if a.github_output:
        with open(a.github_output, "a", encoding="utf-8") as f:
            f.write(f"matrix={json.dumps(matrix if ok else [])}\ncount={len(matrix) if ok else 0}\nchars={total}\n")
    return 0 if ok else 1


def cmd_render_mark(a):
    folder = a.folder.rstrip("/")
    p = os.path.join(folder, "audio", ".azure_render.json")
    json.dump({"signature": signature(folder), "rendered": datetime.now(timezone.utc).isoformat(timespec="seconds"),
               "run": os.environ.get("GITHUB_RUN_ID", "local")}, open(p, "w", encoding="utf-8"), indent=1, sort_keys=True)
    print(f"render recorded: {p}")


def cmd_usage_merge(a):
    files = sorted(glob.glob(os.path.join(a.dir, "**", "*.json"), recursive=True))
    recs = [r for r in (load(f, None) for f in files) if isinstance(r, dict) and "item" in r]
    total = sum(int(r.get("chars", 0)) for r in recs)
    print(f"{len(recs)} job record(s), {total:,} Azure characters sent in this run")
    if total:
        tts.add_azure_usage(total)
    log = load(RECORD, {})
    for r in recs:
        log[r["item"]] = {k: r.get(k) for k in ("branch", "chars", "parts_recorded", "rendered", "finished", "voice")}
        log[r["item"]]["run"] = a.run
    if recs:
        os.makedirs(os.path.dirname(RECORD), exist_ok=True)
        json.dump(log, open(RECORD, "w", encoding="utf-8"), indent=1, sort_keys=True)
    print(f"Azure characters metered this month now: {tts.azure_used():,} of {tts.AZURE_HARD_CAP:,}")


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("plan"); p.add_argument("--src", action="append", required=True, help="<branch>=<checkout path>")
    p.add_argument("--only", default=""); p.add_argument("--github-output"); p.add_argument("--rerender", action="store_true")
    r = sub.add_parser("render-mark"); r.add_argument("folder")
    u = sub.add_parser("usage-merge"); u.add_argument("dir"); u.add_argument("--run", default=os.environ.get("GITHUB_RUN_ID", "local"))
    a = ap.parse_args()
    sys.exit({"plan": cmd_plan, "render-mark": cmd_render_mark, "usage-merge": cmd_usage_merge}[a.cmd](a) or 0)


if __name__ == "__main__":
    main()
