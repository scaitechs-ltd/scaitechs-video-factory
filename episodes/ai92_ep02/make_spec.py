#!/usr/bin/env python3
"""Builds script.md, ssml/, timings_est.json, spec.json, episode.json and youtube_description.txt from content.py (AI92 series builder)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "_series")); sys.path.insert(0, HERE)
from series_ai92 import build_ai92
from content import EP
build_ai92(HERE, EP, scenario=EP.get("scenario", False))
