#!/usr/bin/env python3
"""Builds script.md, ssml/, timings_est.json, spec.json, episode.json and youtube_description.txt from content.py (NT series)."""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "_series")); sys.path.insert(0, HERE)
import series_cafm_extra as cx
from content import EP, AREA, THEME
cx.build_cafm(HERE, EP)
p = os.path.join(HERE, "episode.json")
j = json.load(open(p)); j["theme"] = THEME; j["area"] = AREA; j["name"] = EP["name"]
json.dump(j, open(p, "w"), indent=1)
