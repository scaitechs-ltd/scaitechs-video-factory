#!/usr/bin/env python3
"""Builds script.md, ssml/, timings_est.json, spec.json, episode.json and youtube_description.txt from content.py
(SCAITECHS Academy new-topic builder: CAFM build + area, theme and topic fields + Academy description lines)."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "_series")); sys.path.insert(0, HERE)
import series_cafm_extra as cx
import content as C

cx.build_cafm(HERE, C.EP)

p = os.path.join(HERE, "episode.json")
j = json.load(open(p))
j.update({"theme": C.THEME, "area": C.AREA, "topic": f"NT{C.TOPIC}", "track": C.TRACK})
json.dump(j, open(p, "w"), indent=1)

d = os.path.join(HERE, "youtube_description.txt")
t = open(d, encoding="utf-8").read()
t = t.replace(f"Episode 1 of 1 in the series \"{cx.SERIES[C.CODE]['label']}\": {C.TITLE}.",
              f"SCAITECHS Academy, {C.TRACK}, Topic {C.TOPIC}: {C.TITLE}.")
t = t.replace(f"This is the last episode of {cx.SERIES[C.CODE]['label']}.", f"Next in the Academy: {C.NEXT}.")
t = t.replace(f"Playlist: {cx.SERIES[C.CODE]['label']}, on", "Playlist: SCAITECHS Academy, on")
t = t.replace("All examples are synthetic.", "All examples are synthetic. The narration voice is AI-generated.")
open(d, "w", encoding="utf-8").write(t)
