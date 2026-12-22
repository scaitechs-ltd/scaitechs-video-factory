#!/usr/bin/env python3
"""Visual Standard v3 gate: fails a build whose shot list (episodes/<ep>/v3/shots.json, written by the v3 engine)
misses the standard's minimum counts, its on-screen structure, or looks too much like another episode of the same series.

  python3 tools/gate_v3.py episodes/mas92_ep00/v3/shots.json [--series-dir episodes] [--json]

Exit code 0 = pass, 1 = fail. Minimums from "SCAITECHS Video Visual Standard v3" (Google Doc 1BIXWjKjfh6n6vQV9igEocVCNI_J-6vxtkxPTyZ2a8DI)
plus Flavio's 21 Dec 2026 notes (every video different; hook -> roadmap -> numbered chapters -> recap -> teaser)
and 22 Dec 2026 (real photos and version-1 slides alternate with drawn scenes: photo >= 8, slide >= 6 per long video,
pro rata for shorter ones; never more than 2 scenes of one family in a row; --final fails on placeholder media)."""
import argparse, difflib, glob, json, os, sys

MIN = {"photo_broll_kenburns": 6, "pip_moments": 2, "diagram_builds": 4, "charts_counters": 3, "kinetic": 6,
       "challenger": 2, "layout_templates": 8, "lower_thirds": 1, "sfx_whoosh": 1, "sfx_tick": 1}
MAX_STILL = 12.0        # standard: picture change <= 12 s
TARGET_STILL = 6.0      # Flavio 21 Dec: a visual change every 3-6 s (reported, gated at MAX_STILL)
MAX_WIPE = 0.8
HOOK_BY = 5.0
SIMILAR = 0.85          # layout-sequence similarity that counts as "the same video"
# scene families (Flavio, 22 Dec 2026): real photos and version-1 style slides alternate with the drawn scenes
FAMILY_MIN_LONG = {"photo": 8, "slide": 6}   # per long video (10 min); shorter videos (trailer) pro rata
LONG_REF = 600.0
MAX_FAMILY_RUN = 2      # never more than 2 consecutive scenes of the same family
MIN_TRANSITION_TYPES = 3


def family_minimums(duration):
    import math
    return {k: max(1, math.ceil(v * min(1.0, duration / LONG_REF))) for k, v in FAMILY_MIN_LONG.items()}


def family_runs(sh):
    fams = [x.get("family", "drawn") for x in sh]
    worst, run, at = 1, 1, 0
    for i in range(1, len(fams)):
        run = run + 1 if fams[i] == fams[i - 1] else 1
        if run > worst: worst, at = run, i - run + 1
    return worst, at, fams


def counts(s):
    sh = s["shots"]
    L = lambda x, *names: any(x["layout"].startswith(n) for n in names)   # slide-family equivalents count too (22 Dec 2026)
    c = {
        "photo_broll_kenburns": sum(1 for x in sh if x["kenburns"]),
        "pip_moments": sum(1 for x in sh if x["pip"] or x["class"] == "Presenter"),
        "diagram_builds": sum(1 for x in sh if (x["class"] in ("Migration", "Arch", "ArchMorph", "Roadmap") or L(x, "sl_flow", "sl_stack", "sl_grid", "sl_rows", "sl_pair"))
                              and len(x["events"]) >= 3),
        "charts_counters": sum(1 for x in sh if x["class"] in ("Chart", "Metric", "Counters", "Checklist", "Heatmap") or L(x, "sl_bars", "sl_check")),
        "kinetic": sum(1 for x in sh if x["class"] == "Kinetic" or (L(x, "sl_point") and x["kind"] == "kinetic")),
        "challenger": sum(1 for x in sh if x["class"] == "Challenger"),
        "layout_templates": len({x["layout"] for x in sh}),
        "lower_thirds": sum(1 for x in sh if x["lower_third"]),
        "sfx_whoosh": sum(1 for x in s["sfx"] if x["name"].startswith("whoosh")),
        "sfx_tick": sum(1 for x in s["sfx"] if x["name"] == "tick"),
    }
    return c


def gaps(s):
    ev = sorted({t for x in s["shots"] for t, _ in x["events"]} | {t for x in s["shots"] for t in x["accents"]} | {c["t0"] for c in s["chapters"]})
    ev = [t for t in ev if t <= s["duration"]] + [s["duration"]]
    g = [(b - a, a) for a, b in zip(ev, ev[1:])]
    return max(g) if g else (0, 0), (sum(x for x, _ in g) / len(g) if g else 0)


def check(path, series_dir=None, final=False):
    s = json.load(open(path, encoding="utf-8"))
    res, ok = [], True

    def add(name, val, need, passed):
        nonlocal ok
        ok &= passed; res.append((name, val, need, "PASS" if passed else "FAIL"))

    c = counts(s)
    for k, m in MIN.items():
        add(k, c[k], f">= {m}", c[k] >= m)
    (mx, at), avg = gaps(s)
    add("longest still (s)", f"{mx:.1f} at {at:.1f}", f"<= {MAX_STILL}", mx <= MAX_STILL)
    add("mean time between changes (s)", f"{avg:.1f}", f"target <= {TARGET_STILL}", avg <= TARGET_STILL)
    lay = [x["layout"] for x in s["shots"]]
    rep = [i for i in range(1, len(lay)) if lay[i] == lay[i - 1]]
    add("same template twice in a row", len(rep), "0", not rep)
    # ---- scene families
    sh = s["shots"]
    need = family_minimums(s["duration"])
    n_photo = sum(1 for x in sh if x.get("family") == "photo" and x.get("media"))
    n_slide = sum(1 for x in sh if x.get("family") == "slide")
    n_drawn = sum(1 for x in sh if x.get("family", "drawn") == "drawn")
    scale = "long video" if s["duration"] >= LONG_REF else f"pro rata {s['duration'] / 60:.1f} of 10 min"
    add("photo family (real photo / B-roll)", n_photo, f">= {need['photo']} ({scale})", n_photo >= need["photo"])
    add("slide family (version-1 look, animated)", n_slide, f">= {need['slide']} ({scale})", n_slide >= need["slide"])
    res.append(("drawn family", n_drawn, "-", "INFO"))
    worst, at, fams = family_runs(sh)
    add("same family in a row (max run)", f"{worst} (from shot {sh[at]['id']})", f"<= {MAX_FAMILY_RUN}", worst <= MAX_FAMILY_RUN)
    ph = sorted({x["media"] for x in sh if x.get("placeholder")})
    if ph:
        r = ("placeholder media (replace before publishing)", f"{len(ph)} file(s): " + ", ".join(ph[:4]) + (" ..." if len(ph) > 4 else ""), "0 for --final")
        if final: add(*r, False)
        else: res.append(r + ("WARN",))
    tr = sorted({x.get("transition") for x in sh if x.get("transition") not in (None, "cut", "chapter")})
    add("transition types inside chapters", ", ".join(tr) or "-", f">= {MIN_TRANSITION_TYPES}", len(tr) >= MIN_TRANSITION_TYPES)
    res.append(("cuts moved onto narration pauses", sum(1 for x in sh if x.get("beat_synced")), "-", "INFO"))
    add("chapter wipe (s)", s.get("wipe_seconds"), f"<= {MAX_WIPE}", (s.get("wipe_seconds") or 9) <= MAX_WIPE)
    st = s["structure"]
    first = s["shots"][0]
    add("hook in first 5 s", f"{first['class']} first change {first['events'][1][0] if len(first['events']) > 1 else '-'}s", f"Hook, change < {HOOK_BY}",
        first["class"] == "Hook" and len(first["events"]) > 1 and first["events"][1][0] < HOOK_BY)
    add("roadmap", st["roadmap"], "True", bool(st["roadmap"]))
    add("numbered chapters + progress bar", f"{st['chapters']} / {st['progress_bar']}", ">= 3 / True", st["chapters"] >= 3 and st["progress_bar"])
    add("recap card", st["recap"], "True", bool(st["recap"]))
    add("next-episode teaser", st["teaser"], "True", bool(st["teaser"]))
    add("music bed + ducking", f"{s['music']['bed']} / {s['music']['ducking']}", "True / sidechain", s["music"]["bed"] and bool(s["music"]["ducking"]))
    # every video different: compare with the other episodes of the same series
    me = s["episode"]; idt = s["identity"]
    others = []
    for p in glob.glob(os.path.join(series_dir or os.path.join(os.path.dirname(path), "..", ".."), "*", "v3", "shots.json")):
        try:
            o = json.load(open(p, encoding="utf-8"))
        except (OSError, ValueError):
            continue
        if o.get("episode") != me and o.get("series") == s.get("series"):
            others.append(o)
    worst = ("-", 0.0)
    for o in others:
        oi = o["identity"]
        same_id = (oi["title_seq"], oi["chapter_card"], oi["motif"]) == (idt["title_seq"], idt["chapter_card"], idt["motif"])
        r = difflib.SequenceMatcher(None, lay, [x["layout"] for x in o["shots"]]).ratio()
        if r > worst[1]: worst = (o["episode"], r)
        add(f"differs from {o['episode']} (title/chapter-card/motif)", "same" if same_id else "different", "different", not same_id)
        add(f"layout order vs {o['episode']}", f"{r:.2f}", f"< {SIMILAR}", r < SIMILAR)
    if not others:
        res.append(("series comparison", "no other v3 episode of this series yet", "-", "INFO"))
    return ok, res, c, s


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("shots"); ap.add_argument("--series-dir"); ap.add_argument("--json", action="store_true")
    ap.add_argument("--final", action="store_true", help="publish gate: placeholder media fails")
    a = ap.parse_args()
    ok, res, c, s = check(a.shots, a.series_dir, a.final)
    if a.json:
        print(json.dumps({"pass": ok, "checks": res, "counts": c}, indent=1))
    else:
        print(f"Visual Standard v3 gate: {s['episode']} ({s.get('title')}) -> {'PASS' if ok else 'FAIL'}")
        w = max(len(r[0]) for r in res)
        for n, v, need, r in res:
            print(f"  {r:4}  {n:<{w}}  {v}  (need {need})")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
