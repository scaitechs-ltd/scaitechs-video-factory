#!/usr/bin/env python3
"""Builds script.md, ssml/, timings_est.json, spec.json, episode.json and youtube_description.txt from content.json
(Area 2, imported by tools/area2_import.py from the approved script, scene plan v3.1 and publish sheet).
Presenter name and voice come from episodes/_series/presenter_area2.json."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "_series"))
import series_area2
series_area2.build(HERE)
