#!/usr/bin/env python3
"""Builds script.md, ssml/, timings_est.json, spec.json and episode.json for AI92_Ep05 (Ada's section) from source/.
Same as: python3 tools/ada_section.py build ai92_ep05"""
import os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.exit(subprocess.call([sys.executable, os.path.join(HERE, "..", "..", "tools", "ada_section.py"), "build", "ai92_ep05"]))
