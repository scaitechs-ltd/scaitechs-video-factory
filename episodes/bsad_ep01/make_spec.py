#!/usr/bin/env python3
"""Builds script.md, ssml/, timings_est.json, spec.json, episode.json and youtube_description.txt from content.py (CAFM series builder).
Version 2.0: keeps the MRI Evolution area theme and the episode's presenter in episode.json."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "_series")); sys.path.insert(0, HERE)
from series_cafm_extra import build_cafm
from content import EP
p = os.path.join(HERE, "episode.json")
old = json.load(open(p)) if os.path.exists(p) else {}
build_cafm(HERE, EP)
j = json.load(open(p)); j["theme"] = "mri"
if old.get("presenter"): j["presenter"] = old["presenter"]
json.dump(j, open(p, "w"), indent=1)
