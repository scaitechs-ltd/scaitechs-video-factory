#!/usr/bin/env python3
"""Builds script.md, ssml/, timings_est.json, spec.json, episode.json and youtube_description.txt from content.py (Academy new topic)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "_series")); sys.path.insert(0, HERE)
import nt_helpers as nt
from content import EP, THEME, AREA, FIRST_LINE, RELATED
nt.build(HERE, EP, THEME, AREA, FIRST_LINE, RELATED)
