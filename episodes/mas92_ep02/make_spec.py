#!/usr/bin/env python3
"""Builds script.md, ssml/, timings_est.json, spec.json and episode.json for this episode from content.py (series builder)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "_series")); sys.path.insert(0, HERE)
import series_mas92_extra  # noqa: F401  series label and extra pronunciations for "Moving to Maximo Application Suite 9.2"
from series import build
from content import EP
build(HERE, EP)
