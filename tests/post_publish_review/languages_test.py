#!/usr/bin/env python3
"""The notices are recognised in all four languages, and a text without them is still caught (no network)."""
import glob, json, os, sys
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."); sys.path.insert(0, os.path.join(R, "tools"))
import house_checks as hc
ok = {
 "it": "MRI Evolution. Voce generata con l'intelligenza artificiale. Informazioni generali, non consulenza professionale. SCAITECHS LTD è indipendente e non è affiliata a MRI Software.",
 "es": "MRI Evolution. Voz generada por inteligencia artificial. No constituye asesoramiento profesional. SCAITECHS LTD es independiente y no está afiliada a MRI Software.",
 "fr": "MRI Evolution, contrôles en retard. Voix générée par intelligence artificielle. Ne constitue pas un conseil professionnel. SCAITECHS LTD est indépendante.",
 "en": "MRI Evolution. The voice is AI-generated. General information only. SCAITECHS LTD is independent of MRI Software."}
high = lambda t: {f["rule"] for f in hc.check(t, "description", [], False) if f["severity"] == "HIGH"}
for l, t in ok.items(): assert not high(t), (l, high(t))
for t in ("MRI Evolution: guida pratica.", "MRI Evolution: guía práctica.", "MRI Evolution : guide pratique.", "MRI Evolution: a practical guide."):
    assert high(t) >= {"disclaimer_missing", "ai_notice_missing", "mri_line_missing"}, (t, high(t))
assert "inappropriate" in high("a retarded idea")
print("languages OK")
