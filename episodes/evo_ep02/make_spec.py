#!/usr/bin/env python3
"""Builds script.md, ssml/, timings_est.json, spec.json, episode.json and youtube_description.txt from content.py (CAFM series builder).
v2.0: keeps the older narration SSML files and the episode's presenter and MRI theme in episode.json."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "_series")); sys.path.insert(0, HERE)
from series_cafm_extra import build_cafm
from content import EP

sd = os.path.join(HERE, "ssml"); ep_json = os.path.join(HERE, "episode.json")
old_ssml = {f: open(os.path.join(sd, f), encoding="utf-8").read() for f in os.listdir(sd)
            if f.endswith(".ssml") and not f.startswith(EP["narration"] + "_")} if os.path.isdir(sd) else {}
old = json.load(open(ep_json)) if os.path.exists(ep_json) else {}
build_cafm(HERE, EP)
for f, t in old_ssml.items():
    p = os.path.join(sd, f)
    if not os.path.exists(p):
        open(p, "w", encoding="utf-8").write(t)
# episode-level spelled abbreviations (EP["spell"]), e.g. floor codes, applied to this version's SSML only
import re
for f in os.listdir(sd):
    if f.startswith(EP["narration"] + "_") and EP.get("spell"):
        p = os.path.join(sd, f); x = open(p, encoding="utf-8").read()
        for w in EP["spell"]:
            x = re.sub(r"(?<![\w>\"])" + re.escape(w) + r"(?![\w<])", f'<say-as interpret-as="characters">{w}</say-as>', x)
        open(p, "w", encoding="utf-8").write(x)
j = json.load(open(ep_json))
j["theme"] = old.get("theme", "mri")
if old.get("presenter"):
    j["presenter"] = old["presenter"]
json.dump(j, open(ep_json, "w"), indent=1)
