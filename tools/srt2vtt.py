#!/usr/bin/env python3
"""srt2vtt.py in.srt out.vtt : keep product names whole (fix_srt_names_v3), then convert to WebVTT."""
import os, re, subprocess, sys, tempfile
src, dst = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
fd, tmp = tempfile.mkstemp(suffix=".srt"); os.close(fd)
subprocess.run([sys.executable, os.path.join(here, "fix_srt_names_v3.py"), src, tmp], check=True)
t = open(tmp, encoding="utf-8").read().replace("\r", "").strip()
out = ["WEBVTT", ""]
for b in t.split("\n\n"):
    L = b.split("\n")
    if len(L) < 3:
        continue
    out += [L[0], re.sub(r"(\d\d:\d\d:\d\d),(\d\d\d)", r"\1.\2", L[1])] + L[2:] + [""]
open(dst, "w", encoding="utf-8").write("\n".join(out))
os.remove(tmp)
print(dst, sum("-->" in x for x in out), "cues")
