#!/usr/bin/env python3
"""Builds script.md, ssml/, timings_est.json, spec.json, episode.json and youtube_description.txt from source/
(Script v2.2 narration word for word, Publish v1.3). Series builder: episodes/_series/series_bsad_v3.py."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "_series"))
from series_bsad_v3 import build_bsad
build_bsad(HERE, 7)
