#!/usr/bin/env python3
"""Re-time an episode from its recorded narration and build the audio track.

Each narration part (e.g. one Azure Audio Content Creation export per part)
covers one or more script sections (the script table's "part" column). The
part's measured duration is shared between its sections in proportion to
their spoken word count, which is also how captions are timed inside a section.

Usage:
  python3 retime.py --script scripts/Video01_Script_v3.0.md \
      --parts "/path/Video01_Narration_v3_part{n}.mp3" --base timings/video01_v3_est.json \
      --out timings/video01_v3_measured.json --audio-out /tmp/video01_narration.wav [--lead 0.3]

Then: python3 render.py --spec ... --timings timings/video01_v3_measured.json --audio /tmp/video01_narration.wav --out ...
For exact sync, record one narration file per section and pass --per-section (then {n} is the section id).
"""
import argparse, json, re, subprocess

def dur(path):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path]).strip())

def silences(path, noise="-50dB", mind=0.3):
    """(start, end) of every silence of at least mind seconds in the file."""
    err = subprocess.run(["ffmpeg", "-hide_banner", "-i", path, "-af", f"silencedetect=n={noise}:d={mind}", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", err)]
    en = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", err)]
    return list(zip(st, en))

def snap(estimates, sil, total, tol=20.0):
    """Section boundaries from the pauses in the narration. Every section is one SSML paragraph, and the
    paragraph break (<break 600ms> after the sentence end) is about 0.25 s longer than any pause inside a
    paragraph, so the n-1 longest inner pauses of a part are its n-1 section boundaries. Each boundary goes
    0.15 s before the next section's first word. A pause more than tol seconds from its word-count estimate
    is not trusted and the estimate is kept."""
    inner = [(e - s0, s0, e) for s0, e in sil if s0 > 0.5 and e < total - 0.5]
    pick = sorted(sorted(inner, reverse=True)[:len(estimates)], key=lambda x: x[1])
    if len(pick) != len(estimates):
        return estimates
    out, prev = [], 0.0
    for est, (_, s0, e) in zip(estimates, pick):
        nb = e - 0.15 if abs(e - est) <= tol else est
        nb = max(nb, prev + 1.0); out.append(nb); prev = nb
    return out

def table(script):
    rows = []
    for line in open(script, encoding="utf-8"):
        c = [x.strip() for x in line.strip().strip("|").split("|")]
        if line.startswith("|") and len(c) >= 7 and re.fullmatch(r"\d\d", c[0]):
            rows.append({"id": c[0], "part": c[4], "words": len(c[5].split())})
    return rows

ap = argparse.ArgumentParser()
ap.add_argument("--script", required=True); ap.add_argument("--parts", required=True)
ap.add_argument("--base", required=True); ap.add_argument("--out", required=True)
ap.add_argument("--audio-out", required=True); ap.add_argument("--per-section", action="store_true")
a = ap.parse_args()
rows = table(a.script); timings = json.load(open(a.base)); files = []
if a.per_section:
    for r in rows:
        f = a.parts.format(n=r["id"]); timings[r["id"]] = round(dur(f), 3); files.append(f)
else:
    for part in sorted({r["part"] for r in rows}, key=int):
        secs = [r for r in rows if r["part"] == part]
        f = a.parts.format(n=part); d = dur(f); files.append(f)
        tot = sum(r["words"] for r in secs)
        est, acc = [], 0.0
        for r in secs[:-1]:
            acc += d * r["words"] / tot; est.append(acc)
        bounds = [0.0] + (snap(est, silences(f), d) if est else []) + [d]
        for i, r in enumerate(secs): timings[r["id"]] = round(bounds[i + 1] - bounds[i], 3)
        if est: print(f"part {part}: boundaries by words {[round(x, 2) for x in est]} -> snapped to pauses {[round(x, 2) for x in bounds[1:-1]]}")
timings["_note"] = "Measured from narration audio by retime.py"
json.dump(timings, open(a.out, "w"), indent=1)
lst = a.audio_out + ".txt"
open(lst, "w").write("".join(f"file '{f}'\n" for f in files))
subprocess.check_call(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-ar", "48000", "-ac", "2", a.audio_out])
print("timings ->", a.out, "| total %.1fs" % sum(v for k, v in timings.items() if not k.startswith("_") and k in {r['id'] for r in rows}))
