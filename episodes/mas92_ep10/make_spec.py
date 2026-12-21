#!/usr/bin/env python3
"""Builds script.md, ssml/, timings_est.json, spec.json and episode.json from content.py (remake v3 builder)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "_series")); sys.path.insert(0, HERE)
from series_mas92_v3 import build_v3
from content import EP, FLAGS
build_v3(HERE, EP, FLAGS)
