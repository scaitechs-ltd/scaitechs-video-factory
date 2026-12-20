#!/usr/bin/env python3
"""Render one episode end to end.

  python3 renderer/render_episode.py episodes/video01_v3 [--jobs 2] [--out out/Video01.mp4] [--silent] [--to 30]

1. If every narration part named by episode.json "parts" exists in the episode's audio folder,
   retime.py measures them, writes timings_measured.json and builds the narration track.
   Otherwise the estimated timings are used and the video is silent (a draft for checking visuals).
2. The video is rendered in time chunks in parallel (render.py --from/--to), then joined without re-encoding.
3. The narration is muxed in. If a music file exists in assets/music/ (none by default; never downloaded),
   it is mixed in quietly and ducked under the voice.
4. The caption track is written as an SRT next to the MP4.
Fails if the result is longer than episode.json "max_seconds" (YouTube's 15-minute limit for unverified channels).
"""
import argparse, glob, json, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)

def run(cmd, **k):
    print("+", " ".join(cmd), flush=True)
    subprocess.check_call(cmd, **k)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("episode"); ap.add_argument("--jobs", type=int, default=os.cpu_count() or 2)
    ap.add_argument("--out"); ap.add_argument("--silent", action="store_true", help="ignore narration audio even if present")
    ap.add_argument("--to", type=float, help="render only the first N seconds (quick test)")
    a = ap.parse_args()
    ep = os.path.abspath(a.episode); cfg = json.load(open(os.path.join(ep, "episode.json")))
    out_dir = os.path.join(REPO, "out"); os.makedirs(out_dir, exist_ok=True)
    out = os.path.abspath(a.out or os.path.join(out_dir, cfg["name"] + ".mp4"))
    work = os.path.join(out_dir, "_work_" + cfg["name"]); os.makedirs(work, exist_ok=True)
    spec, script = os.path.join(ep, cfg["spec"]), os.path.join(ep, cfg["script"])
    timings, narration = os.path.join(ep, cfg["timings"]), None

    # 1. narration and timings
    parts_pat = os.path.join(ep, cfg["parts"])
    nparts = sorted({int(r) for r in _parts_in_script(script)})
    have = [parts_pat.format(n=n) for n in nparts]
    if not a.silent and have and all(os.path.exists(p) for p in have):
        timings = os.path.join(ep, "timings_measured.json"); narration = os.path.join(work, "narration.wav")
        run([sys.executable, os.path.join(HERE, "retime.py"), "--script", script, "--parts", parts_pat,
             "--base", os.path.join(ep, cfg["timings"]), "--out", timings, "--audio-out", narration])
    elif a.silent:
        print("Silent draft requested: rendering with estimated timings.", flush=True)
    else:
        # 20 Dec 2026: never produce a silent video by accident (narration lost or not recorded yet)
        missing = [os.path.basename(p) for p in have if not os.path.exists(p)] or ["(no narration parts listed)"]
        print(f"::error::No complete narration for {cfg['name']}: missing {', '.join(missing)}. "
              "Not rendering a silent video. Record the narration first, or dispatch with silent=true for a draft.", flush=True)
        raise SystemExit(2)

    total = float(subprocess.check_output([sys.executable, os.path.join(HERE, "render.py"), "--spec", spec, "--script", script,
                                           "--timings", timings, "--out", "-", "--total",
                                           "--srt", os.path.splitext(out)[0] + ".srt"]).decode().split()[-1])
    if a.to: total = min(total, a.to)
    print(f"total {total:.1f}s", flush=True)
    if not a.to and total > cfg.get("max_seconds", 900):
        raise SystemExit(f"Episode is {total:.0f}s, over the {cfg.get('max_seconds')}s limit: trim the script before publishing.")

    # 2. parallel chunks
    n = max(1, a.jobs); step = total / n; procs, chunks = [], []
    for i in range(n):
        f, t = i * step, (i + 1) * step if i < n - 1 else total
        c = os.path.join(work, f"chunk{i:02d}.mp4"); chunks.append(c)
        procs.append(subprocess.Popen([sys.executable, os.path.join(HERE, "render.py"), "--spec", spec, "--script", script,
                                       "--timings", timings, "--out", c, "--from", f"{f:.3f}", "--to", f"{t:.3f}"]))
    if any(p.wait() for p in procs): raise SystemExit("a render chunk failed")
    lst = os.path.join(work, "chunks.txt"); open(lst, "w").write("".join(f"file '{c}'\n" for c in chunks))
    video = os.path.join(work, "video.mp4")
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", video])

    # 3. audio
    music = sorted(glob.glob(os.path.join(REPO, "assets", "music", "*.mp3")) + glob.glob(os.path.join(REPO, "assets", "music", "*.wav")))
    if narration and music:
        run(["ffmpeg", "-v", "error", "-y", "-i", video, "-i", narration, "-stream_loop", "-1", "-i", music[0], "-filter_complex",
             "[2:a]volume=0.12,afade=t=in:d=2[m];[m][1:a]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=400[duck];"
             "[1:a][duck]amix=inputs=2:duration=first:normalize=0,apad[a]",
             "-map", "0:v", "-map", "[a]", "-t", f"{total:.3f}", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out])
    elif narration:
        run(["ffmpeg", "-v", "error", "-y", "-i", video, "-i", narration, "-map", "0:v", "-map", "1:a", "-af", "apad",
             "-t", f"{total:.3f}", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out])
    else:
        run(["ffmpeg", "-v", "error", "-y", "-i", video, "-c", "copy", "-movflags", "+faststart", out])
    print("done", out, flush=True)

def _parts_in_script(script):
    import re
    for line in open(script, encoding="utf-8"):
        c = [x.strip() for x in line.strip().strip("|").split("|")]
        if line.startswith("|") and len(c) >= 7 and re.fullmatch(r"\d\d", c[0]) and c[4].isdigit():
            yield c[4]

if __name__ == "__main__":
    main()
