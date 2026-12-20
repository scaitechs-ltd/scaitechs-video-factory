#!/usr/bin/env python3
"""Peer review of rendered episodes with the Gemini API (File API upload + generateContent).

usage: python3 tools/gemini_review.py <dir with rendered mp4/srt> [--episodes "episode02 mas92_ep03"]
env:   GEMINI_API_KEY (secret), GEMINI_MODEL (optional), GEMINI_MEDIA_RESOLUTION (optional,
       e.g. MEDIA_RESOLUTION_LOW), RENDER_RUN_ID (run that produced the videos), GITHUB_STEP_SUMMARY.
Writes reviews/review_<episode>_<version>.json and .md for every video reviewed.
A video is GREEN only if Gemini says GREEN and no issue is high or critical severity.
"""
import argparse, datetime, glob, json, os, re, subprocess, sys, tempfile, time
import requests

API = "https://generativelanguage.googleapis.com"
# v1.4 13 Dec 2026: gemini-2.5-flash retired by Google; aliases only, so a retirement never stops the chain again.
# Each model has its own free daily quota, so the Lite model is the overflow when Flash is used up.
DEFAULT_MODELS = ["gemini-flash-latest", "gemini-flash-lite-latest"]
QUOTA_EXIT = 4  # every failure was a used-up daily quota: deferred, the hourly sweep retries after the reset
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

PROMPT = """You are the peer reviewer for SCAITECHS LTD explainer videos about IBM Maximo, MRI Evolution and CAFM data.
Review the attached video (a reduced review copy: 960x540, 2 frames per second, mono audio) against these criteria.

1. Narration quality and pronunciation (LISTEN to the whole soundtrack; any mispronunciation is severity HIGH, the video cannot be GREEN):
   natural pace, native British English delivery, no glitches or cut-off words. The narrator must sound like an IT professional.
   Check every technical term, for example: "go-live" must sound "go LYVE" (HIGH if it sounds like "go leave"); "Agile" = "AJ-ile";
   "DB2" = "dee bee two"; "SQL Server" = "sequel server"; "JSON" = "JAY-son"; "Maximo" = "MAX-ih-mo"; "CAFM" = "CAFF-em";
   "Azure" = "AZH-er"; acronyms such as API, REST, ETL, SLA spelled letter by letter. Quote the timestamp of every mispronounced word.
2. Technical accuracy for Maximo Application Suite 9.2 and Maximo 7.6 (and related IBM, Red Hat OpenShift, DB2, Azure and AWS facts; House style: database and server names in capitals on screen (DB2, ORACLE, SQL SERVER, POSTGRESQL), never flag it); for the CAFM series (Building Safety and Asset Data, MRI Evolution Deep Dives, Support and Hypercare) also MRI Evolution, CAFM and FM practice, and UK building safety facts (Building Safety Act 2022, golden thread, Building Safety Regulator).
3. Title slide in the house style: series and episode, title, company line exactly "SCAITECHS LTD · Data Analytics, Engineering and Solution Architecture".
4. End card: "Flavio Negri · Director and Chief Architect, SCAITECHS LTD", LinkedIn, website, info@scaitechs.com and +44 (0)20 4577 0568.
5. Captions: present, readable, in step with the narration, product names not split across lines.
6. British English spelling everywhere on screen and in the narration.
7. Titles in Title Case.
8. Product names never abbreviated on screen or in captions (for example "Maximo Application Suite", not "MAS").

Known false flags (do NOT report these):
- House rule (12 Dec 2026): the narration does NOT open with the company name (the title slide shows it); wherever the company name is spoken it is pronounced "Sky Tecks" (web address "Sky Tecks dot com"). Flag it if the narration opens with the company name or spells it out letter by letter; do not flag the "Sky Tecks" pronunciation itself.
- MAS92_Ep09: on the Checklist slide item 1 lights at 08:21.0, exactly at its audio onset (measured on the full-quality file); it is in sync.
- Maximo uses database sequences (MAXSEQUENCE), not DB2 identity columns; statements about resetting sequences are correct.
- Deliberate pauses between sections are fine.
- CAFM series: "CAFM" is spoken "caff-em"; worked examples and case studies are deliberately synthetic (DEMO- references, invented figures) and say so on screen; figures quoted from public surveys are labelled as such. Do not flag these.
- Slide changes use a 0.3 s cross-fade: a frame where the outgoing and incoming slide titles overlap (for example "Tips" over "Checklist") is the transition, not corrupted text. Checked on the full-quality MAS92_Ep01_v1.3 file: at 09:04.2 the fade is in progress, from 09:04.5 the title reads "Checklist" cleanly.
- The 2 fps copy can make highlights and animations look about 2 seconds late; do not flag any timing offset under 3 seconds.

Only report real, specific problems. Give each issue the time (mm:ss) where it appears, a type
(narration, pronunciation, accuracy, title_slide, end_card, captions, spelling, title_case, product_name, visual, other),
a short detail and a severity (low, medium, high, critical).
Verdict GREEN only if there are no high or critical issues; otherwise NOT_GREEN.
Answer with JSON only, exactly in this shape: {"verdict": "GREEN" | "NOT_GREEN", "issues": [{"time": "mm:ss", "type": "...", "detail": "...", "severity": "..."}]}
"""

SCHEMA = {
    "type": "OBJECT",
    "properties": {
        "verdict": {"type": "STRING", "enum": ["GREEN", "NOT_GREEN"]},
        "issues": {"type": "ARRAY", "items": {"type": "OBJECT", "properties": {
            "time": {"type": "STRING"}, "type": {"type": "STRING"},
            "detail": {"type": "STRING"}, "severity": {"type": "STRING"}},
            "required": ["time", "type", "detail", "severity"]}},
    },
    "required": ["verdict", "issues"],
}


def log(*a):
    print(*a, flush=True)


def episode_index():
    """name in episode.json (e.g. MAS92_Ep03_v1.3) -> episode folder, title, script text."""
    idx = {}
    for p in glob.glob(os.path.join(ROOT, "episodes", "*", "episode.json")):
        try:
            j = json.load(open(p, encoding="utf-8"))
        except Exception:
            continue
        folder = os.path.basename(os.path.dirname(p))
        script = os.path.join(os.path.dirname(p), "script.md")
        idx[j["name"]] = {"folder": folder, "title": j.get("title", ""),
                          "script": open(script, encoding="utf-8").read() if os.path.exists(script) else ""}
    return idx


def split_name(name):
    m = re.match(r"^(.*)_(v\d+(?:\.\d+)*)$", name)
    return (m.group(1), m.group(2)) if m else (name, "v0")


def reduce_copy(src, dst):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src,
                    "-vf", "scale=960:540:force_original_aspect_ratio=decrease,pad=960:540:(ow-iw)/2:(oh-ih)/2,fps=2",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "30",
                    "-c:a", "aac", "-ac", "1", "-b:a", "64k", dst], check=True)


def upload_file(key, path, display):
    size = os.path.getsize(path)
    r = requests.post(f"{API}/upload/v1beta/files", params={"key": key}, timeout=60, headers={
        "X-Goog-Upload-Protocol": "resumable", "X-Goog-Upload-Command": "start",
        "X-Goog-Upload-Header-Content-Length": str(size), "X-Goog-Upload-Header-Content-Type": "video/mp4",
        "Content-Type": "application/json"}, json={"file": {"display_name": display}})
    r.raise_for_status()
    url = r.headers["X-Goog-Upload-URL"]
    with open(path, "rb") as f:
        r = requests.post(url, data=f, timeout=1800, headers={
            "Content-Length": str(size), "X-Goog-Upload-Offset": "0",
            "X-Goog-Upload-Command": "upload, finalize"})
    r.raise_for_status()
    info = r.json()["file"]
    for _ in range(120):  # wait until the video is processed (max ~10 min)
        if info.get("state") == "ACTIVE":
            return info
        if info.get("state") == "FAILED":
            raise RuntimeError(f"Gemini could not process {display}: {info}")
        time.sleep(5)
        info = requests.get(f"{API}/v1beta/{info['name']}", params={"key": key}, timeout=60).json()
    raise RuntimeError(f"Timed out waiting for Gemini to process {display}")


def delete_file(key, name):
    try:
        requests.delete(f"{API}/v1beta/{name}", params={"key": key}, timeout=60)
    except Exception:
        pass


def generate(key, models, file_info, extra):
    gen = {"responseMimeType": "application/json", "responseSchema": SCHEMA, "temperature": 0.2}
    if os.environ.get("GEMINI_MEDIA_RESOLUTION"):
        gen["mediaResolution"] = os.environ["GEMINI_MEDIA_RESOLUTION"]
    body = {"contents": [{"role": "user", "parts": [
        {"file_data": {"mime_type": "video/mp4", "file_uri": file_info["uri"]}},
        {"text": PROMPT + extra}]}], "generationConfig": gen}
    reasons = []
    for model in models:
        for attempt in range(4):
            r = requests.post(f"{API}/v1beta/models/{model}:generateContent", params={"key": key},
                              json=body, timeout=900)
            if r.status_code == 404:
                reasons.append(f"model {model} not found"); break          # try the next model
            if r.status_code == 429 and "per day" in r.text.lower():
                reasons.append(f"model {model}: daily free-tier quota used up"); break   # daily cap: try the next model now
            if r.status_code in (429, 500, 503) and attempt < 3:
                time.sleep(30 * (attempt + 1)); continue
            if r.status_code != 200:
                raise RuntimeError(f"Gemini error {r.status_code}: {r.text[:500]}")
            parts = r.json()["candidates"][0]["content"]["parts"]
            text = "".join(p.get("text", "") for p in parts).strip()
            text = re.sub(r"^```(?:json)?|```$", "", text).strip()
            try:
                return model, json.loads(text)
            except json.JSONDecodeError:
                reasons.append(f"model {model}: answer was not valid JSON")
                continue
    raise RuntimeError("No usable Gemini answer (" + "; ".join(reasons or ["no model answered"]) + ")")


def to_markdown(rev):
    out = [f"### {rev['name']}: **{rev['verdict']}**", "",
           f"Title: {rev['title']}  ", f"Model: {rev['model']}, reviewed {rev['reviewed_at']}, render run {rev['render_run_id']}", ""]
    if rev["issues"]:
        out += ["| Time | Type | Severity | Detail |", "|---|---|---|---|"]
        for i in rev["issues"]:
            out.append(f"| {i.get('time','')} | {i.get('type','')} | {i.get('severity','')} | {str(i.get('detail','')).replace('|', '/')} |")
    else:
        out.append("No issues reported.")
    if rev.get("note"):
        out += ["", rev["note"]]
    return "\n".join(out) + "\n"


def quota_only(summary):
    fails = [x for x in summary if "REVIEW FAILED" in x]
    return bool(fails) and all("quota" in x and "not valid JSON" not in x for x in fails)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video_dir")
    ap.add_argument("--episodes", default="", help="episode folders or names to review; blank = all MP4s found")
    a = ap.parse_args()
    key = os.environ.get("GEMINI_API_KEY")
    if not key:
        sys.exit("GEMINI_API_KEY secret is not set (Settings, Secrets and variables, Actions).")
    models = [m for m in [os.environ.get("GEMINI_MODEL", "").strip()] if m] + DEFAULT_MODELS
    idx = episode_index()
    wanted = set(a.episodes.split())
    mp4s = sorted(glob.glob(os.path.join(a.video_dir, "**", "*.mp4"), recursive=True))
    todo = []
    for p in mp4s:
        name = os.path.splitext(os.path.basename(p))[0]
        meta = idx.get(name, {"folder": "", "title": "", "script": ""})
        if wanted and name not in wanted and meta["folder"] not in wanted:
            continue
        todo.append((p, name, meta))
    if os.environ.get("LANES"):  # parallel lanes: every video belongs to exactly one lane (stable hash of its name)
        import zlib
        lanes, lane = int(os.environ["LANES"]), int(os.environ.get("LANE", "0"))
        todo = [t for t in todo if zlib.crc32(t[1].encode()) % lanes == lane]
        log(f"Lane {lane + 1} of {lanes}: {len(todo)} video(s)")
        if not todo:
            print("Nothing in this lane"); return
    if os.environ.get("SWEEP") == "1":  # hourly sweep: only the newest version of each episode, never reviewed before
        reviewed = set()
        for rp in glob.glob(os.path.join(ROOT, "reviews", "review_*.json")):
            try:
                reviewed.add(json.load(open(rp, encoding="utf-8")).get("name"))
            except Exception:
                pass
        newest = {}
        for n in list(idx) + [t[1] for t in todo]:
            e, v = split_name(n)
            key_v = tuple(int(x) for x in re.findall(r"\d+", v))
            if key_v >= newest.get(e, ()):
                newest[e] = key_v
        seen, keep = set(), []
        for t in todo:
            e, v = split_name(t[1])
            if t[1] in reviewed or t[1] in seen or tuple(int(x) for x in re.findall(r"\d+", v)) != newest.get(e):
                continue
            seen.add(t[1]); keep.append(t)
        log(f"Sweep: {len(keep)} newest unreviewed video(s) of {len(todo)} found")
        todo = keep
        if not todo:
            print("Sweep: nothing waiting for review"); return
    if not todo:
        sys.exit(f"No matching MP4 found in {a.video_dir} (wanted: {' '.join(wanted) or 'all'}).")
    os.makedirs(os.path.join(ROOT, "reviews"), exist_ok=True)
    summary, failed = [], 0
    done = {}
    for rp in glob.glob(os.path.join(ROOT, "reviews", "review_*.json")):
        try:
            r = json.load(open(rp, encoding="utf-8"))
            done[r.get("name")] = str(r.get("render_run_id", "")).split()
        except Exception:
            pass
    skipped = 0
    for path, name, meta in todo:
        ep, ver = split_name(name)
        first = os.path.relpath(path, a.video_dir).split(os.sep)[0]
        env_ids = os.environ.get("RENDER_RUN_ID", "").split()
        run_id = first if first.isdigit() else (env_ids[0] if env_ids else "")
        # idempotent: the same render of the same episode is reviewed once (FORCE_REVIEW=1 to redo)
        if run_id and run_id in done.get(name, []) and os.environ.get("FORCE_REVIEW") != "1":
            log(f"{name}: already reviewed for render run {run_id}, skipped")
            skipped += 1
            continue
        log(f"Reviewing {name} ...")
        try:
            with tempfile.TemporaryDirectory() as td:
                small = os.path.join(td, f"{name}_review.mp4")
                reduce_copy(path, small)
                info = upload_file(key, small, f"{name}_review")
                try:
                    extra = (f"\nEpisode title: {meta['title']}\n"
                             f"For accuracy checks, this is the episode script (narration column = captions):\n"
                             f"{meta['script'][:30000]}\n") if meta["script"] else ""
                    model, ans = generate(key, models, info, extra)
                finally:
                    delete_file(key, info["name"])
            issues = ans.get("issues") or []
            verdict = "GREEN" if str(ans.get("verdict")).upper() == "GREEN" else "NOT_GREEN"
            note = ""
            if verdict == "GREEN" and any(str(i.get("severity", "")).lower() in ("high", "critical") for i in issues):
                verdict, note = "NOT_GREEN", "Verdict set to NOT_GREEN because a high or critical issue was reported."
            rev = {"episode": ep, "version": ver, "name": name, "episode_folder": meta["folder"],
                   "title": meta["title"], "verdict": verdict, "issues": issues, "note": note, "model": model,
                   "reviewed_at": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
                   "render_run_id": run_id}
        except Exception as e:  # keep going with the other episodes
            failed += 1
            log(f"::error::{name}: {e}")
            summary.append(f"### {name}: **REVIEW FAILED**\n\n{e}\n")
            continue
        base = os.path.join(ROOT, "reviews", f"review_{ep}_{ver}")
        json.dump(rev, open(base + ".json", "w", encoding="utf-8"), indent=1, ensure_ascii=False)
        md = to_markdown(rev)
        open(base + ".md", "w", encoding="utf-8").write(md)
        summary.append(md)
        log(f"{name}: {verdict}, {len(issues)} issue(s)")
    text = "## Gemini review\n\n" + "\n".join(summary)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8").write(text)
    print(text)
    if failed and quota_only(summary):
        log("::warning::Gemini free daily quota used up; the rest waits for the hourly sweep after the 08:00 UK reset")
        sys.exit(QUOTA_EXIT)
    if failed and failed == len(todo) - skipped:
        sys.exit(1)
    if failed:
        sys.exit(3)  # some failed: the workflow waits and retries; finished ones are skipped


if __name__ == "__main__":
    main()
