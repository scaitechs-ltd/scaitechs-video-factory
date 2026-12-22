#!/usr/bin/env python3
"""Live status of every Academy video, worked out from evidence only (v1.0, 21 Dec 2026, Flavio: "always live").

Run by .github/workflows/live_status.yml (every 10 minutes, and when a narration, approval or preview run starts or
ends). Writes live.csv + live.json, which the workflow publishes on the branch "live-status" (never on main).
The Video Master Plan sheet loads live.csv into its tab "10 FACTORY LIVE"; the command centre dashboard reads that tab.
Nobody types a stage by hand, and a stage can go DOWN again (e.g. a script changed after it was recorded).

Stage of a long video (the highest one whose evidence exists NOW):
  3 Render-ready     episode files exist, narration not (fully) recorded with the chosen voice
  4 Narrated         every current part is recorded, but there is no preview made from that recording yet
  5 Preview ready    a non-expired, non-empty preview made after the current recording exists
  6 Approved         listed in .github/triggers/approved.txt, not on the website yet
  7 Live             status/approvals.json says this exact version is published, and it is not taken offline
"Hold" lists the faults that must be fixed before Flavio's OK; they are looked for in the recorded text itself, so a
hold disappears by itself once the text is corrected.

usage: python3 tools/live_status.py OUT_DIR      env: GH_TOKEN, GITHUB_REPOSITORY
"""
import csv, datetime, glob, hashlib, json, os, re, subprocess, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import tts  # noqa: E402

REPO = os.environ.get("GITHUB_REPOSITORY", "scaitechs-ltd/scaitechs-video-factory")
NARRATE = "azure_narrate_all.yml"
LIST = os.path.join(ROOT, ".github", "triggers", "azure_narrate_all.txt")
APPROVED = os.path.join(ROOT, ".github", "triggers", "approved.txt")
MIN_PREVIEW = 1_000_000  # bytes; a failed render leaves an artifact with captions only
COLS = ["Code", "Item", "Title", "Presenter", "Video stage", "Doing now", "Hold", "Preview made", "Preview link",
        "Live link", "On YouTube", "Version"]


def gh(path):
    for wait in (3, 8, 20, 0):  # GitHub answers 502 now and then
        r = subprocess.run(["gh", "api", f"repos/{REPO}/{path}"], capture_output=True, text=True)
        if r.returncode == 0:
            return json.loads(r.stdout)
        time.sleep(wait)
    raise SystemExit(f"GitHub read failed ({path}): {r.stderr.strip()[:200]}")  # keeps the last good file; its age shows


def git(*a):
    return subprocess.run(["git", "-C", ROOT, *a], capture_output=True, text=True, check=True).stdout


def load(rel, default):
    try:
        return json.load(open(os.path.join(ROOT, rel), encoding="utf-8"))
    except FileNotFoundError:
        return default


def lines(path):
    if not os.path.exists(path):
        return []
    out = [l.split("#", 1)[0].strip().strip("/") for l in open(path, encoding="utf-8")]
    return list(dict.fromkeys(l for l in out if l))


def code_for(folder):
    for rx, fmt in ((r"mas92_ep(\d+)", "MAS92 Ep{}"), (r"ai92_ep(\d+)", "AI92 Ep{}"), (r"sup_ep(\d+)", "SUP Ep{}"),
                    (r"bsad_ep(\d+)", "BSAD Ep{}"), (r"evo_ep(\d+)", "EVO Ep{}"), (r"a2_evom_ep(\d+)", "EVOM Ep{}"),
                    (r"a2_int_video(\d+)", "INT Video{}"), (r"a2_int_ep(\d+)", "INT Episode{}"),
                    (r"(?:a2_)?nt_?(\d+)", "NT{}")):
        m = re.fullmatch(rx, folder)
        if m:
            return fmt.format(m.group(1))
    return folder


def recording(item, cfg, cast, tracked):
    """(number of current parts, parts not recorded with the current text and voice, recorded text)."""
    d = os.path.join(ROOT, "episodes", item)
    tts.apply_episode_settings(cfg)
    files = tts.current_parts(d, sorted(glob.glob(os.path.join(d, "ssml", "*.ssml"))), cfg)
    p = cast["presenters"].get(tts.resolve_presenter(cfg.get("presenter"), cast), {})
    tag = f"azure:{p.get('azure_voice')}" + (f"~{p['azure_rate']}" if p.get("azure_rate") else "")
    hashes = load(f"episodes/{item}/audio/.tts_hashes.json", {})
    missing, text = 0, []
    for f in files:
        name = os.path.splitext(os.path.basename(f))[0] + ".mp3"
        said = tts.spoken(f)
        text.append(said)
        h = hashlib.sha256((said + tts.LEXICON_VERSION).encode()).hexdigest()[:16]
        prev = hashes.get(name, {})
        if f"episodes/{item}/audio/{name}" not in tracked or prev.get("hash") != h or prev.get("engine") != tag:
            missing += 1
    return len(files), missing, " ".join(text)


def presenter(item, cfg, cast):
    """Mark presents the MAS92 series (episode.json) and all of area 2 (episodes/_series/presenter_area2.json).
    21 Dec 2026 23:40 CET: never the name Flavio for a presenter."""
    if cfg.get("presenter_name"):
        return cfg["presenter_name"]
    if item.startswith("a2_"):
        return "Mark"
    code = tts.resolve_presenter(cfg.get("presenter"), cast)
    return code.title() if code in ("ADA", "MARK", "MEI") else "Ada"  # Building Safety files still name old test voices


def holds(item, cfg, text, who):
    """Known faults (audit requests R22, R25, R26 of 21 Dec 2026), found in the text that is spoken or shown."""
    out, t = [], re.sub(r"\s+", " ", text)
    if re.search(r"\bFlavio\b(?! Negri)", t):
        out.append("uses the name Flavio for the presenter (must be Mark)")
    if who == "Flavio":
        if re.search(r"I'?.?m Flavio, an A\.?\s?I\.?.generated presenter", t, re.I):
            out.append("introduces Flavio as an AI-generated presenter")
        if re.search(r"presenter and (the )?voice[^.]{0,30}\bA\.?\s?I\.?.generated", t, re.I):
            out.append("closing line says the presenter is AI-generated")
    if re.search(r"Maximo seven(?! point)", t, re.I):
        out.append("says 'Maximo seven' instead of 'Maximo 7.6'")
    spec = os.path.join(ROOT, "episodes", item, cfg.get("spec", "spec.json"))
    if os.path.exists(spec) and re.search(r'"span: ', open(spec, encoding="utf-8").read()):
        out.append("stray 'span:' text on one card")
    return out


def previews():
    """item id -> (created_at, run id) of the newest usable preview."""
    out, page = {}, 1
    while page <= 15:
        arts = gh(f"actions/artifacts?per_page=100&page={page}")["artifacts"]
        for a in arts:
            m = re.fullmatch(r"azure-preview-(.+)-\d+-\d+", a["name"])
            if m and not a["expired"] and a["size_in_bytes"] >= MIN_PREVIEW:
                if a["created_at"] > out.get(m.group(1), ("",))[0]:
                    out[m.group(1)] = (a["created_at"], a["workflow_run"]["id"])
        if len(arts) < 100:
            break
        page += 1
    return out


def factory_jobs():
    """What the narration workflow is doing now, and each item's result in its newest finished job."""
    now, last, active = {}, {}, 0
    for run in gh(f"actions/workflows/{NARRATE}/runs?per_page=6")["workflow_runs"]:  # newest first
        page = 1
        while True:
            js = gh(f"actions/runs/{run['id']}/jobs?per_page=100&page={page}")["jobs"]
            for j in js:
                m = re.match(r"narrate \(([^,]+),", j["name"])
                if not m:
                    continue
                it = m.group(1)
                if j["status"] != "completed":
                    step = next((s["name"] for s in j.get("steps", []) if s["status"] == "in_progress"), "")
                    what = "Queued" if j["status"] in ("queued", "waiting", "pending") else \
                        "Rendering" if "render" in step.lower() or "ffmpeg" in step.lower() or "upload" in step.lower() else "Narrating"
                    now.setdefault(it, what)
                    active += j["status"] == "in_progress"
                elif it not in last and j["conclusion"] in ("success", "failure"):
                    bad = next((s["name"] for s in j.get("steps", []) if s["conclusion"] == "failure"), "")
                    last[it] = (j["conclusion"], bad)
            if len(js) < 100:
                break
            page += 1
    return now, last, active


def main(out_dir):
    cast = load("tools/voices.json", {})
    tracked = set(git("ls-tree", "-r", "--name-only", "HEAD", "episodes").split("\n"))
    listed = [i for i in lines(LIST) if "/" not in i]
    waiting = sorted(os.path.basename(os.path.dirname(f)) for f in glob.glob(os.path.join(ROOT, "episodes", "bsad_ep*", "episode.json")))
    items = listed + [i for i in waiting if i not in listed]
    approved = set(lines(APPROVED))
    appr = load("status/approvals.json", {}).get("items", {})
    offline = load("status/content_holds.json", {}).get("holds", {})
    prev, (now, last, active), yt = previews(), factory_jobs(), load("status/previews.json", {})
    public = json.dumps(load("uploads/uploaded.json", {}))
    rows = []
    for it in items:
        cfg = load(f"episodes/{it}/episode.json", None)
        if cfg is None:
            continue
        name = cfg["name"]
        base = re.sub(r"_v[\d.]+$", "", name)
        n, missing, text = recording(it, cfg, cast, tracked)
        since = git("log", "-1", "--format=%cd", "--date=format-local:%Y-%m-%dT%H:%M:%SZ", "--", f"episodes/{it}/audio").strip()
        pv = prev.get(it.replace("/", "-"))
        ok_preview = bool(pv and pv[0] >= since)
        rec = appr.get(it, {})
        pub = rec.get("state") == "published" and rec.get("name") == name
        who = presenter(it, cfg, cast)
        hold = holds(it, cfg, text, who)
        doing = now.get(it, "")
        if pub and base not in offline:
            stage = "7 Live"
        elif it in approved and not pub:
            stage = "6 Approved, publishing"
            if rec.get("state") in ("held", "failed", "blocked", "waiting"):
                hold.append(f"publishing {rec['state']}: {rec.get('reason', '')}"[:160])
        elif n and not missing and ok_preview:
            stage = "5 Preview ready"
            if pub:
                hold.append("taken offline by the automatic review")
        elif n and not missing:
            stage = "4 Narrated, no preview yet"
            if not doing and last.get(it, ("",))[0] == "failure":
                hold.append("the preview render failed")
        else:
            stage = "3 Render-ready"
            if it not in listed:
                hold.append("not approved for recording yet")
            elif n and missing < n:
                hold.append(f"text changed after recording: {missing} of {n} parts to record again")
            elif not doing and last.get(it, ("",))[0] == "failure":
                hold.append("the narration failed")
        rows.append({"Code": code_for(it), "Item": it, "Title": cfg.get("title", ""),
                     "Presenter": who,
                     "Video stage": stage, "Doing now": doing, "Hold": "; ".join(hold),
                     "Preview made": pv[0] if ok_preview else "",
                     "Preview link": yt.get(name, {}).get("url", "") if ok_preview and str(yt.get(name, {}).get("source_run")) == str(pv[1]) else "",
                     "Live link": rec.get("url", "") if stage.startswith("7") else "",
                     "On YouTube": "yes" if f'"{name}"' in public else "", "Version": name})
    stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    meta = {c: "" for c in COLS}
    meta.update({"Code": "_META", "Item": stamp, "Title": f"{len(rows)} videos checked",
                 "Doing now": f"{active} running, {len(now) - active} queued" if now else "Nothing running",
                 "Version": git("rev-parse", "--short", "HEAD").strip()})
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "live.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, COLS); w.writeheader(); w.writerow(meta); w.writerows(rows)
    json.dump({"checked_at": stamp, "running": active, "videos": rows},
              open(os.path.join(out_dir, "live.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    count = {}
    for r in rows:
        count[r["Video stage"]] = count.get(r["Video stage"], 0) + 1
    print(stamp, json.dumps(count), "holds:", sum(bool(r["Hold"]) for r in rows), "|", meta["Doing now"])


if __name__ == "__main__":
    main(sys.argv[1])
