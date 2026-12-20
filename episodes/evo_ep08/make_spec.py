#!/usr/bin/env python3
"""Builds script.md, ssml/, timings_est.json, spec.json, episode.json and youtube_description.txt from content.py (CAFM series builder).
Version 2.0 (20 December 2026): presenter-free narration from the long-video script v2.0; area theme kept in episode.json."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "_series")); sys.path.insert(0, HERE)
from series_cafm_extra import build_cafm
from content import EP
build_cafm(HERE, EP)
p = os.path.join(HERE, "episode.json")
j = json.load(open(p)); j["theme"] = "powerbi"
json.dump(j, open(p, "w"), indent=1)
