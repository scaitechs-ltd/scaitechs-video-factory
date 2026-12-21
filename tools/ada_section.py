#!/usr/bin/env python3
"""Ada's section (Area 1, CAFM and EAM): build and validate every render-ready episode from its final scene plan.

  python3 tools/ada_section.py build      # regenerate script.md, ssml/, spec.json, timings, episode.json for every episode
  python3 tools/ada_section.py check      # validators only (exit 1 on any failure); writes status/ada_section.json
  python3 tools/ada_section.py list       # episode folders, one per line (used by .github/workflows/ada_section.yml)

Final inputs (21 Dec 2026): the peer-review indexes INDEX_PeerReview_Ada_AI92_EVO_v1.0 and INDEX_PeerReview_Ada_SUP_BSAD_NT_v1.0
(Drive, ACADEMY_DAY_RUN_21Dec_v1). Each episode folder keeps the exact files those indexes list in source/:
<CODE>_SceneCues_v3.x.md (scene plan, spoken lines = final script) and <CODE>_Script_vX.md (final script, for the
pronunciation table and the word-for-word check). Building Safety (BSAD) is out of this section until Flavio approves it.

Checks per episode (all must pass):
  1 words      spoken lines of the scene plan == narration of the final script, word for word
  2 voice      text sent to the voice (tools/tts.py gemini_text of every SSML part) == spoken lines, word for word
  3 captions   written forms in captions: no "D B two", "sequel server", "Sky Tecks", "M R I", "Db2" ...
  4 public     no episode numbers, no "MAS", no "Chapter n", no retired names in narration or on-screen text
  5 anchors    every scene and build step resolves in the renderer (renderer/render.py build())
  6 length     estimated runtime (145 wpm + sentence pauses + 20 s end hold) between 10:00 and 15:30; warning outside
               10:30-14:30: measure after narration (render_episode.py refuses anything over 15:00)
  7 voice cfg  presenter ADA exists in tools/voices.json with engine gemini, strict (no fallback voice)
  8 speakers   every SSML part builds a valid Gemini request (Ada + at most one challenger voice, from episode.json)
"""
import glob, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "episodes", "_series"))
sys.path.insert(0, os.path.join(ROOT, "tools"))
sys.path.insert(0, os.path.join(ROOT, "renderer"))

EPISODES = [  # folder, code (file prefix)
    ("ai92_ep01", "AI92_Ep01"), ("ai92_ep02", "AI92_Ep02"), ("ai92_ep03", "AI92_Ep03"), ("ai92_ep04", "AI92_Ep04"),
    ("ai92_ep05", "AI92_Ep05"), ("ai92_ep06", "AI92_Ep06"), ("ai92_ep07", "AI92_Ep07"),
    ("evo_ep01", "EVO_Ep01"), ("evo_ep02", "EVO_Ep02"), ("evo_ep03", "EVO_Ep03"), ("evo_ep04", "EVO_Ep04"),
    ("evo_ep05", "EVO_Ep05"), ("evo_ep06", "EVO_Ep06"), ("evo_ep07", "EVO_Ep07"),
    ("evo_ep09", "EVO_Ep09"), ("evo_ep10", "EVO_Ep10"), ("evo_ep11", "EVO_Ep11"), ("evo_ep12", "EVO_Ep12"),
    ("sup_ep01", "SUP_Ep01"), ("sup_ep02", "SUP_Ep02"), ("sup_ep03", "SUP_Ep03"), ("sup_ep04", "SUP_Ep04"), ("sup_ep05", "SUP_Ep05"),
    ("nt_07", "NT07"), ("nt_08", "NT08"), ("nt_10", "NT10"), ("nt_11", "NT11"), ("nt_13", "NT13"), ("nt_14", "NT14"),
    ("nt_22", "NT22"), ("nt_24", "NT24"),
]
PRESENTER = "ADA"
SPOKEN_LEFT_IN_CAPTIONS = [r"\bD B two\b", r"\bsequel server\b", r"\bSky Tecks\b", r"\bM R I\b", r"\bDb2\b", r"\bM C P\b",
                           r"\bOpen Shift\b", r"\bE A M\b", r"\bCAF M\b"]


def sources(folder):
    d = os.path.join(ROOT, "episodes", folder, "source")
    cues = sorted(glob.glob(os.path.join(d, "*_SceneCues_v*.md")))
    script = sorted(glob.glob(os.path.join(d, "*_Script_v*.md")))
    if len(cues) != 1 or len(script) != 1:
        raise SystemExit(f"{folder}: expected one scene plan and one script in source/, found {cues + script}")
    return cues[0], script[0]


def words(t):
    t = t.lower().replace("\u2019", "'").replace("\u2018", "'").replace("\u2014", " ").replace("\u2013", " ")
    t = re.sub(r"[-/]", " ", t)
    w = re.findall(r"[a-z0-9']+(?:\.[0-9]+)*", t)
    return [DIGITS.get(x, x) for x in w]


DIGITS = dict(zip("0123456789", ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]))


def script_spoken(path):
    """Narration of a final script: v2 (NARRATION / ADA / CHALLENGER lines) or R01 (NARRATION blocks up to SCREEN)."""
    txt = open(path, encoding="utf-8").read()
    out = []
    if re.search(r"^\*\*NARRATION:\*\*", txt, flags=re.M):
        for m in re.finditer(r"^\*\*(?:NARRATION|ADA|CHALLENGER|QUESTION|\[FRENCH CHALLENGER\]|\[SPANISH CHALLENGER\]):\*\*\s*(.+)$", txt, flags=re.M):
            out.append(m.group(1))
        return " ".join(out)
    body = re.split(r"^## (?:SHORT|REEL|PRONUNCIATION|CHANGES)\b", txt, flags=re.M)[0]
    on = False
    for line in body.splitlines():
        s = line.strip()
        if s.startswith("NARRATION:"):
            on = True; rest = s[len("NARRATION:"):].strip()
            if rest: out.append(rest)
            continue
        if s.startswith(("SCREEN:", "## ")):
            on = False; continue
        if not on or not s or s.startswith(("HEADING:", "- ", "BAR:", "WORDS:", "|")):
            continue
        out.append(re.sub(r"^(QUESTION|CHALLENGER|ANSWER|ADA):\s*", "", s))
    return " ".join(out)


def diff_words(a, b, n=6):
    import difflib
    sm = difflib.SequenceMatcher(a=a, b=b, autojunk=False)
    out = []
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op != "equal":
            out.append(f"{op}: [{' '.join(a[i1:i2])}] -> [{' '.join(b[j1:j2])}] near '{' '.join(a[max(0, i1 - 4):i1])}'")
        if len(out) >= n:
            break
    return out


def build_one(folder, code):
    import series_v3
    here = os.path.join(ROOT, "episodes", folder)
    cues, script = sources(folder)
    return series_v3.build(here, cues, script, presenter=PRESENTER, folder_code=code)


def check_one(folder, code, res=None):
    import series_v3, tts, render
    here = os.path.join(ROOT, "episodes", folder)
    cues, script = sources(folder)
    res = res or series_v3.build(here, cues, script, presenter=PRESENTER, folder_code=code)
    r = {"folder": folder, "name": res["name"], "scene_plan": os.path.basename(cues), "script": os.path.basename(script),
         "words": res["words"], "parts": res["parts"], "scenes": res["scenes"], "est": res["est"], "checks": {}, "ok": True}

    def put(k, ok, detail=""):
        r["checks"][k] = {"ok": bool(ok), "detail": detail}
        if not ok: r["ok"] = False
    a, raw, b = words(script_spoken(script)), words(res["raw"]), words(res["spoken"])
    put("1_words", a == raw, "identical" if a == raw else "; ".join(diff_words(a, raw)))
    cfg = json.load(open(os.path.join(here, "episode.json")))
    ssml = sorted(glob.glob(os.path.join(here, "ssml", "*.ssml")), key=lambda f: int(re.search(r"part(\d+)", f).group(1)))
    tts.apply_episode_settings(cfg)
    sent_txt, bad_req = [], []
    for f in ssml:
        turns = tts.gemini_turns(f)
        sent_txt.append(" ".join(t for _, t in turns) if turns else tts.gemini_text(f))
        try:   # the exact request tools/tts.py will send (presenter + at most one challenger voice per part)
            tts.gemini_request(f, "VOICE", None, cfg.get("gemini_speakers"), cfg.get("gemini_hints"))
        except ValueError as e:
            bad_req.append(str(e)[:120])
    sent = words(" ".join(sent_txt))
    put("2_voice", sent == b, "identical" if sent == b else "; ".join(diff_words(b, sent)))
    put("8_speakers", not bad_req, "; ".join(bad_req) or "every part: Ada plus at most one challenger voice")
    caps = open(os.path.join(here, "script.md"), encoding="utf-8").read()
    left = [m for rx in SPOKEN_LEFT_IN_CAPTIONS for m in re.findall(rx, caps)]
    put("3_captions", not left, ", ".join(sorted(set(left))) or "written forms only")
    put("4_public", not res["problems"], "; ".join(res["problems"][:5]) or "clean")
    try:
        scs, _, _ = render.build(os.path.join(here, "spec.json"), os.path.join(here, "timings_est.json"), [])
        gaps, prev = [], 0.0
        for sc in scs:                      # scenes must follow each other without gaps or reversed times
            if sc.t1 <= sc.t0 or sc.t0 > prev + 0.05:
                gaps.append(f"{prev:.1f}-{sc.t0:.1f}s ({sc.spec.get('title', '')[:30]})")
            prev = max(prev, sc.t1)
        put("5_anchors", not gaps, "all scenes and steps resolve, no gaps" if not gaps else "gaps: " + "; ".join(gaps[:4]))
    except Exception as e:  # noqa: BLE001
        put("5_anchors", False, str(e)[:200])
    sec = res["est_seconds"]
    r["warn"] = sec > 870 or sec < 630
    put("6_length", 600 <= sec <= 930, f"{res['est']} estimated" + (" (near the 14:30 cap: measure after narration)" if sec > 870 else "")
        + (" (near the 10:00 floor: measure after narration)" if sec < 630 else ""))
    v = json.load(open(os.path.join(ROOT, "tools", "voices.json")))["presenters"].get(cfg.get("presenter"), {})
    put("7_voice_cfg", v.get("engine") == "gemini" and v.get("strict") is True and v.get("fallback") is None,
        f"presenter {cfg.get('presenter')}, gemini_voice {v.get('gemini_voice')!r}")
    return r


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else "check"
    only = sys.argv[2:]
    eps = [e for e in EPISODES if not only or e[0] in only]
    if cmd == "list":
        print("\n".join(f for f, _ in eps)); return
    os.environ.setdefault("INTER_FONT_DIR", "/usr/share/fonts/opentype/inter")
    results, bad = [], 0
    for folder, code in eps:
        res = build_one(folder, code)
        if cmd == "build":
            print(f"{folder}: {res['name']} {res['words']} words, {res['parts']} parts, {res['scenes']} scenes, est {res['est']}")
            continue
        r = check_one(folder, code, res)
        results.append(r); bad += not r["ok"]
        flags = " ".join(("OK " if c["ok"] else "FAIL ") + k for k, c in r["checks"].items())
        print(f"{'PASS' if r['ok'] else 'FAIL'} {folder:10s} {r['name']:16s} {r['est']:>6s} {r['words']:5d}w {r['parts']}p {r['scenes']:3d}sc | {flags}")
        for k, c in r["checks"].items():
            if not c["ok"]:
                print(f"     {k}: {c['detail']}")
    if cmd == "check":
        os.makedirs(os.path.join(ROOT, "status"), exist_ok=True)
        json.dump({"section": "Ada (Area 1, CAFM and EAM)", "episodes": results, "pass": len(results) - bad, "fail": bad},
                  open(os.path.join(ROOT, "status", "ada_section.json"), "w"), indent=1, ensure_ascii=False)
        print(f"{len(results) - bad} PASS, {bad} FAIL")
        sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
