#!/usr/bin/env python3
"""Light 720p copies of the welcome videos of Ada and Mei, for visitors on a slow connection (27 Dec 2026, Flavio Negri).
The full film stays the normal one: the website plays the copy only when it notices a slow connection (slow-line.js there).
Used by .github/workflows/light_welcome.yml. Each film is taken from the video storage, made smaller, compared with the
original (length, frames, sound) and uploaded beside it as <name>-720p.mp4. A copy already there is checked, never replaced."""
import json, os, subprocess, sys, tempfile, urllib.error, urllib.request

BASE = "https://scaitechsvideos.blob.core.windows.net/videos/"
FILMS = ["academy/cafm-eam/ada-welcome-en-v3", "academy/data/mei-welcome-en-v3", "academy/cafm-eam/ada-welcome-it-v3", "academy/data/mei-welcome-it-v2",
         "academy/cafm-eam/ada-welcome-es-v2", "academy/data/mei-welcome-es-v2", "academy/cafm-eam/ada-welcome-fr-v1", "academy/data/mei-welcome-fr-v1"]


def get(blob, path):
    try: urllib.request.urlretrieve(BASE + blob, path)
    except urllib.error.HTTPError as e:
        if e.code == 404: return False
        raise
    return True


def facts(path):
    d = json.loads(subprocess.run(["ffprobe", "-v", "error", "-count_packets", "-show_entries", "stream=codec_type,height,nb_read_packets,duration", "-of", "json", path], check=True, capture_output=True, text=True).stdout)
    s = {x["codec_type"]: x for x in d["streams"]}
    return s["video"]["height"], int(s["video"]["nb_read_packets"]), int(s["audio"]["nb_read_packets"]), float(s["video"]["duration"])


def same(a, b):
    """same film: 720 lines, every picture and every piece of sound still there"""
    x, y = facts(a), facts(b)
    return y[0] == 720 and x[1] == y[1] and x[2] == y[2] and abs(x[3] - y[3]) < .1 and os.path.getsize(b) < os.path.getsize(a)


bad = 0
for f in FILMS:
    with tempfile.TemporaryDirectory() as t:
        full, light, back = f"{t}/full.mp4", f"{t}/light.mp4", f"{t}/back.mp4"
        if not get(f + ".mp4", full): print(f"::error::{f}.mp4 is not in the storage"); bad = 1; continue
        if not get(f + "-720p.mp4", back):
            subprocess.run(["ffmpeg", "-v", "error", "-i", full, "-vf", "scale=-2:720:flags=lanczos", "-c:v", "libx264", "-preset", "slow", "-profile:v", "high", "-level", "3.1", "-crf", "25",
                            "-maxrate", "900k", "-bufsize", "1800k", "-g", "50", "-keyint_min", "25", "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", light], check=True)
            if not same(full, light): print(f"::error::{f}: the copy differs from the film, not uploaded"); bad = 1; continue
            subprocess.run(["az", "storage", "blob", "upload", "--auth-mode", "login", "--account-name", "scaitechsvideos", "--container-name", "videos", "--name", f + "-720p.mp4", "--file", light,
                            "--content-type", "video/mp4", "--content-cache-control", "public, max-age=86400", "--overwrite", "false", "--only-show-errors", "--output", "none"], check=True)
            get(f + "-720p.mp4", back)
        ok = same(full, back) and subprocess.run(["ffmpeg", "-v", "error", "-xerror", "-i", back, "-f", "null", "-"]).returncode == 0
        print(f"{'VERIFIED' if ok else '::error::NOT GOOD'} {BASE}{f}-720p.mp4 {os.path.getsize(back) / 1e6:.1f} MB, the full film has {os.path.getsize(full) / 1e6:.1f} MB"); bad |= not ok
sys.exit(bad)
