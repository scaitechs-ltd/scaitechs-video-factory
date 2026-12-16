#!/usr/bin/env python3
"""Builds script.md, ssml/, timings_est.json, spec.json, episode.json and youtube_description.txt from content.py (EVOM series builder)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "_series")); sys.path.insert(0, HERE)
from series_evom import build_evom
from content import EP
build_evom(HERE, EP)
