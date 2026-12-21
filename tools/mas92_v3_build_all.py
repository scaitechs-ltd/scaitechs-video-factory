#!/usr/bin/env python3
"""Remake v3 of "Moving to Maximo Application Suite 9.2" (Area 2, presenter from presenter_solution_architecture.json).

  python3 tools/mas92_v3_build_all.py [--src DIR] [--only 03,04] [--check-only]

For each episode (Ep02 belongs to the Mei section and is not handled here):
  1. (with --src) copies the final Script and SceneCues files from DIR into episodes/<ep>/source/
  2. generates content.py + make_spec.py from the scene plan (tools/mas92_v3_from_scenecues.py)
  3. runs make_spec.py (series builder checks: every visual anchor is in the narration, no "MAS")
  4. word-for-word check: the text the Gemini engine will actually read (tools/tts.py lexicon + gemini_text on the
     SSML) must equal the scene plan's spoken narration, word for word, apart from the presenter-name token
     and spelling-only differences (digits vs number words, letter spacing, "Sky Teck(s)").
  5. public-text check: no episode numbers and no hard-coded presenter name in captions or on screen.
Writes status/mas92_v3_check.json.
"""
import argparse, glob, importlib.util, json, os, re, shutil, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "episodes", "_series")); sys.path.insert(0, os.path.join(ROOT, "tools"))

FINAL = {  # INDEX_PeerReview_Mark_MAS92_v1.0 (Drive 1OchvUx8MG_IP_Cm6XGXUQm06K2X4n1qs), ACADEMY_DAY_RUN_21Dec_v1
    0: ("MAS92_Ep00_Script_v2.1.md", "1CyVSFZ-C-UljkjMY2Shq_W5YgMgYra1T", "MAS92_Ep00_SceneCues_v3.1.md", "1d5Am0S2vrEDBSM-t1ElPURaBZueCVcMl",
        "MAS92_Ep00_ShortReel_v1.1.md", "MAS92_Ep00_Publish_v1.2.md", "The Series in Under 4 Minutes"),
    1: ("MAS92_Ep01_Script_v2.3.md", "1q21iu6TzQgtY1Q12Unssz32juBP6hN1d", "MAS92_Ep01_SceneCues_v3.1.md", "1YOXmNj5QczWcQVoS7LNMs5bW5BKeUZ4n",
        "MAS92_Ep01_ShortReel_v1.md", "MAS92_Ep01_Publish_v1.3.md", "Moving IBM Maximo 7.6.1.2 from ORACLE to DB2"),
    3: ("MAS92_Ep03_Script_v2.2.md", "1Xxx7oOPOyAzWXfX--bhlNfhhd5YOIH_Q", "MAS92_Ep03_SceneCues_v3.1.md", "1tY01xEfbjNCOrPazWj0MUP1t6gsgTyDB",
        "MAS92_Ep03_ShortReel_v1.md", "MAS92_Ep03_Publish_v1.2.md", "Maximo Application Suite 9.2 on OpenShift with DB2"),
    4: ("MAS92_Ep04_Script_v2.2.md", "1tCK6WlahcT97fJHDFtg7oUXPlZKGDMKZ", "MAS92_Ep04_SceneCues_v3.1.md", "1f4uvUQYqi6HPHsanV7faTsDQBOqPhlkJ",
        "MAS92_Ep04_ShortReel_v1.md", "MAS92_Ep04_Publish_v1.2.md", "OpenShift, Azure and DB2 for Maximo Teams"),
    5: ("MAS92_Ep05_Script_v2.2.md", "1iStNNkYX2U68EgiTPt52UWCyMRN2fAuG", "MAS92_Ep05_SceneCues_v3.1.md", "16tvaWwU23dyZWneCXG7KT6RYYBxvv2so",
        "MAS92_Ep05_ShortReel_v1.md", "MAS92_Ep05_Publish_v1.2.md", "Choosing the Maximo Database on Azure"),
    6: ("MAS92_Ep06_Script_v2.1.md", "10HPTxXR1GsEXLy06nyPqqO-b4kRtTD_Y", "MAS92_Ep06_SceneCues_v3.1.md", "1j-JGP_oaw5Bg9s87hXVr071DPyc6wC6Q",
        "MAS92_Ep06_ShortReel_v1.md", "MAS92_Ep06_Publish_v1.2.md", "Choosing the Maximo Database on AWS"),
    # Ep07 v2.3 / v3.2 (21 Dec 2026): trimmed in the repo for the 15:00 cap; not yet in Drive (v2.2 / v3.1 Drive ids kept in source/_deprecated)
    7: ("MAS92_Ep07_Script_v2.3.md", "repo only (supersedes Drive 1oNuw4vQrZx3CvgOr3S3bpXhvjPk8e4R4)", "MAS92_Ep07_SceneCues_v3.2.md", "repo only (supersedes Drive 1GAhIb9pR9U7MYCmfhGX8Mq9x4Nh4d3y-)",
        "MAS92_Ep07_ShortReel_v1.1.md", "MAS92_Ep07_Publish_v1.3.md", "Choosing the Right Platform for Maximo Application Suite 9.2"),
    8: ("MAS92_Ep08_Script_v2.3.md", "1K15FKM7iWjI06-DddQEwcpUDa4XqNd-T", "MAS92_Ep08_SceneCues_v3.1.md", "1NrlecxpbPRGi9yKOdVi3mKVOqBjnKpDT",
        "MAS92_Ep08_ShortReel_v1.1.md", "MAS92_Ep08_Publish_v1.3.md", "Sizing Maximo Application Suite 9.2 on Azure"),
    9: ("MAS92_Ep09_Script_v2.1.md", "1-OJaOEgJiy1Edt-_ta5CbDjf2IBLxqqw", "MAS92_Ep09_SceneCues_v3.1.md", "12c_UtFvOhCwx3X_cj1hjgJuD6kUNPAQB",
        "MAS92_Ep09_ShortReel_v1.md", "MAS92_Ep09_Publish_v1.2.md", "Sizing Maximo Application Suite 9.2 on AWS"),
    10: ("MAS92_Ep10_Script_v2.2.md", "1B3wjRP2DnWVML6_Ltskqm7S5F3hq3-Tc", "MAS92_Ep10_SceneCues_v3.1.md", "1OPE7i_yzzk323es5w7E-ngFs3ZvKDSFG",
         "MAS92_Ep10_ShortReel_v1.md", "MAS92_Ep10_Publish_v1.3.md", "Pre-Migration Discovery"),
}
EP02_TITLE = "Moving BIRT and Cognos Reports to DB2: A SQL Dialect Cookbook for ORACLE and SQL SERVER"  # Mei section
ORDER = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
FLAGS = {3: {"pilot": True, "status": "approved",
             "status_detail": "v3 pilot APPROVED by Flavio 21 Dec 2026 12:36 CET (top priority; publish after his preview, alone, ahead of the rest of the section)."}}


# End-screen hold (s): 8 s instead of 20 s where the estimate is over 888 s (arbiter, 21 Dec 2026: Ep01 step A; Ep07 at 896 s)
HOLD = {1: 8.0, 7: 8.0}
# Build version per episode (default 3.1). Ep07 3.2: trimmed under the 15:00 cap (v3.1 measured 15:01 with Azure).
VERSION = {7: "3.2"}
# episode.json fields that the v3 builder resets to Gemini values but that must keep their Azure-era values
# (21 Dec 2026: narration moved to Azure AI Speech, .github/workflows/azure_narrate_all.yml)
KEEP_AFTER_BUILD = {7: {"engine": "azure", "drop": ["gemini_strict", "narration_locked"],
                        "narration_note": "21 Dec 2026 (Flavio): narrated with Azure AI Speech (en-GB-OllieMultilingualNeural) by .github/workflows/azure_narrate_all.yml; Gemini voices retired."}}


def title(n):
    return EP02_TITLE if n == 2 else FINAL[n][6]


def next_title(n):
    k = ORDER.index(n)
    return title(ORDER[k + 1]) if k + 1 < len(ORDER) else ""


# ---------------------------------------------------------------- word-for-word check
_ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
_TENS = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()


def num_words(n):
    n = int(n)
    if n < 20: return _ONES[n]
    if n < 100: return _TENS[n // 10] + ("" if n % 10 == 0 else " " + _ONES[n % 10])
    if n < 1000: return _ONES[n // 100] + " hundred" + ("" if n % 100 == 0 else " and " + num_words(n % 100))
    if n < 10000 and n % 1000 == 0: return _ONES[n // 1000] + " thousand"
    return " ".join(_ONES[int(d)] for d in str(n))


def norm(t, name):
    t = t.replace("{PRESENTER_NAME}", name)
    t = re.sub(r"(?i)\bsky[- ]?tecks\b|\bSCAITECHS\b|\bscaitechs\b", "skytecks", t)   # strict: "Sky Teck" no longer matches
    t = re.sub(r"\.com\b", " dot com", t)
    t = re.sub(r"(\d)\.(?=\d)", r"\1 point ", t)
    t = t.replace("’", "'").replace("–", " ").replace("—", " ")
    t = re.sub(r"(\d),(\d{3})", r"\1\2", t)
    t = re.sub(r"\d+", lambda m: " " + num_words(m.group(0)) + " ", t)
    t = t.replace("nought", "zero")
    t = re.sub(r"[^A-Za-z' ]+", " ", t).lower()
    words = t.split()
    # spelled letters: "d b" -> "db" so "D B two" == "DB2" spoken letters either way
    out = []
    for w in words:
        if len(w) == 1 and w not in ("a", "i") and out and re.fullmatch(r"[a-z]+", out[-1]) and out[-1].isalpha() and getattr(norm, "_ltr", False):
            out[-1] += w
        else:
            out.append(w)
    return " ".join(out)


HOUSE_EQUIV = [  # spelling-only differences created by the house pronunciation rules (same sounds)
    (r" 's\b", "'s"), (r"\brun book\b", "runbook"), (r"\bmongo db\b", "mongodb"),
    (r"\bburt\b", "birt"), (r"\bracy\b", "raci"), (r"\beye ops\b", "iops"), (r"\bsequel server\b", "sql server"), (r"\bp l sequel\b", "p l sql"),
]


def letters_join(s):
    for rx, rep in HOUSE_EQUIV:
        s = re.sub(rx, rep, s)
    # join any run of single letters (except a word 'a'/'i' that stands alone between longer words)
    toks = s.split(); out = []; run = []
    for w in toks:
        if len(w) == 1 and w.isalpha():
            run.append(w)
        else:
            if run: out.append("".join(run)); run = []
            out.append(w)
    if run: out.append("".join(run))
    return " ".join(out)


def check_episode(epdir, name):
    import tts  # tools/tts.py (lexicon + Gemini transcript), the exact text sent to the engine
    spoken = json.load(open(os.path.join(epdir, "source", "spoken_sections.json"), encoding="utf-8"))
    ssml = sorted(glob.glob(os.path.join(epdir, "ssml", "*.ssml")), key=lambda p: int(re.search(r"part(\d+)", p).group(1)))
    engine_text = " ".join(tts.gemini_text(p) for p in ssml)
    src_text = " ".join(spoken[k] for k in sorted(spoken))
    a = letters_join(norm(engine_text, name)).split(); b = letters_join(norm(src_text, name)).split()
    import difflib
    sm = difflib.SequenceMatcher(a=b, b=a, autojunk=False)
    diffs = [(op, " ".join(b[i1:i2]), " ".join(a[j1:j2])) for op, i1, i2, j1, j2 in sm.get_opcodes() if op != "equal"]
    # same letters, different spacing only (e.g. "open shift" / "openshift", "max object" / "maxobject"): same sounds
    diffs = [d for d in diffs if d[1].replace(" ", "") != d[2].replace(" ", "")]
    return {"source_words": len(b), "engine_words": len(a), "differences": len(diffs), "diff": diffs[:40]}


PUBLIC_BAD = [r"\bEpisode \d", r"\bepisode (one|two|three|four|five|six|seven|eight|nine|ten)\b", r"\bEp ?\d\d\b", r"\bGuide \d\d\b",
              r"\bAda\b", r"\bFlavio\b(?! Negri)", r"\bof 9\b"]  # 21 Dec 2026 23:40 CET: presenter is Mark; never Flavio


def public_check(epdir):
    spec = json.load(open(os.path.join(epdir, "spec.json"), encoding="utf-8"))
    script = open(os.path.join(epdir, "script.md"), encoding="utf-8").read().split("|---|", 1)[-1]
    hits = []
    blob = json.dumps(spec, ensure_ascii=False) + "\n" + script
    for rx in PUBLIC_BAD:
        for m in re.finditer(rx, blob):
            hits.append(blob[max(0, m.start() - 40): m.end() + 30].replace("\n", " "))
    return hits


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src"); ap.add_argument("--only", default=""); ap.add_argument("--check-only", action="store_true")
    a = ap.parse_args()
    only = [int(x) for x in a.only.split(",") if x]
    cfg = json.load(open(os.path.join(ROOT, "episodes", "_series", "presenter_solution_architecture.json"), encoding="utf-8"))
    report = {"presenter": {k: cfg[k] for k in ("PRESENTER_NAME", "PRESENTER_NAME_STATUS", "VOICE", "VOICE_STATUS")}, "episodes": {}}
    for n, f in FINAL.items():
        if only and n not in only: continue
        ep = f"mas92_ep{n:02d}"; epdir = os.path.join(ROOT, "episodes", ep); srcdir = os.path.join(epdir, "source")
        os.makedirs(srcdir, exist_ok=True)
        if a.src:
            for fn in (f[0], f[2]):
                shutil.copyfile(os.path.join(a.src, fn), os.path.join(srcdir, fn))
        if not a.check_only:
            sources = {"script": f[0], "script_drive_id": f[1], "scene_plan": f[2], "scene_plan_drive_id": f[3],
                       "short_reel": f[4], "publish_sheet": f[5], "index": "INDEX_PeerReview_Mark_MAS92_v1.0.md (1OchvUx8MG_IP_Cm6XGXUQm06K2X4n1qs)"}
            subprocess.run([sys.executable, os.path.join(ROOT, "tools", "mas92_v3_from_scenecues.py"), os.path.join(srcdir, f[2]), epdir,
                            "--n", str(n), "--title", title(n), "--next", next_title(n), "--version", VERSION.get(n, "3.1"),
                            "--sources", json.dumps(sources), "--flags", json.dumps({**FLAGS.get(n, {}), **({"hold": HOLD[n]} if n in HOLD else {})})], check=True)
            for old in glob.glob(os.path.join(epdir, "ssml", "*.ssml")):
                os.remove(old)
            r = subprocess.run([sys.executable, os.path.join(epdir, "make_spec.py")], capture_output=True, text=True)
            print(r.stdout.strip(), r.stderr.strip()[-2000:])
            if r.returncode:
                report["episodes"][ep] = {"build": "FAIL", "error": r.stderr[-1500:]}; continue
            if n in KEEP_AFTER_BUILD:
                ej = os.path.join(epdir, "episode.json"); e = json.load(open(ej, encoding="utf-8")); keep = dict(KEEP_AFTER_BUILD[n])
                for k in keep.pop("drop", []):
                    e.pop(k, None)
                e.update(keep)
                json.dump(e, open(ej, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
        res = check_episode(epdir, cfg["PRESENTER_NAME"])
        pub = public_check(epdir)
        e = json.load(open(os.path.join(epdir, "episode.json"), encoding="utf-8"))
        t = json.load(open(os.path.join(epdir, "timings_est.json"), encoding="utf-8"))
        est = sum(v for k, v in t.items() if not k.startswith("_"))
        report["episodes"][ep] = {"build": "OK", "name": e["name"], "est_seconds": round(est, 1), "word_for_word": res,
                                  "public_text_hits": pub, "status": e.get("status", "ready")}
        print(f"{ep}: words {res['source_words']} -> engine {res['engine_words']}, differences {res['differences']}, public hits {len(pub)}, est {est/60:.1f} min")
    os.makedirs(os.path.join(ROOT, "status"), exist_ok=True)
    json.dump(report, open(os.path.join(ROOT, "status", "mas92_v3_check.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)


if __name__ == "__main__":
    main()
