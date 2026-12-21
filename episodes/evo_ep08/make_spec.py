#!/usr/bin/env python3
"""Builds this episode from source_v3/ (scene plan v3.1, script, short/reel) with tools/cues_v3.py."""
import os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.exit(subprocess.call([sys.executable, os.path.join(HERE, "..", "..", "tools", "cues_v3.py"), "build", HERE]))
