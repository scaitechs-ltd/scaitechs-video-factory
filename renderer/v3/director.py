"""Director: plan.json (from tools/cues_v3_plan.py) -> shot list (shots.json) for the engine and the gate.

Decides, per episode: identity, on-screen structure (hook -> roadmap -> numbered chapters with progress ->
recap -> next-episode teaser), the scene class and layout template of every cue (never the same template twice in a
row), camera accents where a scene would otherwise hold still too long, and the SFX cue list."""
import json, re
from . import gfx
from .identity import identity
from . import scenes as S
from . import slides as SL
from . import media as M

NOTES_S = 3.2       # the last seconds show the protection line alone (data/legal_notes.json, scenes.EndCard)
TAIL = 3.0 + NOTES_S  # seconds of end card after the last word (music rises)
MAX_STILL = 4.5     # longest gap between picture changes before the director adds a camera accent


def short_title(s):
    return s


def classify(sc, first_chapter, last_chapter):
    k = sc["kind"]
    if k == "hook_burst": return S.Hook, None
    if k == "title_slide": return S.Title, None
    if k == "timeline" and str(sc["chapter_num"]).startswith("0"): return S.Roadmap, None
    if k == "timeline": return S.Timeline, None
    if k in ("photo", "broll"): return S.Photo, "photo"
    if k == "kinetic": return S.Kinetic, "kinetic"
    if k in ("code", "code_diff"): return S.Code, None
    if k == "chart": return S.Chart, None
    if k == "counters": return S.Counters, None
    if k == "metric":
        labels = " ".join(str(c.get("label", "")) for c in (sc.get("payload") or {}).get("counters", []))
        return (S.Metric, None) if "amed" in labels and "eak" in labels else (S.Counters, None)
    if k == "architecture":
        mo = sc["attrs"].get("motion", "")
        return (S.ArchMorph, None) if len(re.findall(r"\([^)]*,[^)]*\)", mo)) >= 2 else (S.Arch, None)
    if k == "migration_path": return S.Migration, None
    if k == "risk_heatmap" and (sc.get("payload") or {}).get("risks"): return S.Heatmap, None
    if k in ("matrix", "risk_heatmap"): return S.Matrix, None
    if k == "pitfall": return S.Pitfall, None
    if k == "comparison": return S.Compare, None
    if k == "checklist": return S.Checklist, None
    if k == "challenger": return S.Challenger, None
    if k in ("pip", "presenter") and sc["chapter_num"] == last_chapter: return S.Recap, "recap"
    if k == "end_card": return S.EndCard, None
    if k in ("pip", "presenter"): return S.Presenter, None
    return S.Kinetic, "kinetic"


def direct(plan, voice=None):
    ident = identity(plan["episode"], plan.get("theme", "maximo"), plan.get("series", ""))
    gfx.set_palette(plan.get("theme", "maximo"))
    total = plan["duration"]
    scenes = [s for s in plan["scenes"] if s["kind"] != "chapter_wipe"]
    for s in scenes:
        if s["kind"] == "end_card": s["t1"] = total + TAIL
    # chapters (progress bar), short names from the intro timeline when it lists one per chapter
    tl = next((s for s in scenes if s["kind"] == "timeline" and str(s["chapter_num"]).startswith("0")), None)
    shorts = [x.strip() for x in (tl["attrs"].get("steps", "") if tl else "").split(";") if x.strip()]
    chs = plan["chapters"]
    out_ch = []
    n = 0
    for i, c in enumerate(chs):
        t1 = chs[i + 1]["t0"] if i + 1 < len(chs) else total + TAIL
        title = re.sub(r"^Chapter \d+\s*[-\u2013:]\s*", "", c["title"]).strip()
        kind = "intro" if str(c["num"]).startswith("0") else ("close" if title.lower().startswith(("close", "next")) or i == len(chs) - 1 and "close" in title.lower() else "chapter")
        if kind == "chapter": n += 1
        out_ch.append({"num": c["num"], "title": title, "kind": kind, "n": n if kind == "chapter" else None,
                       "label": f"CHAPTER {n:02d}" if kind == "chapter" else ("CLOSE" if kind == "close" else title.upper()), "t0": c["t0"], "t1": t1})
    inner = [c for c in out_ch if c["kind"] == "chapter"]
    for k, c in enumerate(inner):
        c["short"] = shorts[k] if len(shorts) == len(inner) else c["title"]
    for c in out_ch:
        c.setdefault("short", c["title"])
    plan["_chapters"] = out_ch
    plan["_shorts"] = shorts or [c["short"] for c in inner]

    def chapter_of(t):
        for i, c in enumerate(out_ch):
            if c["t0"] - 0.01 <= t < c["t1"]: return i, c
        return None, None
    plan["_chapter_of"] = chapter_of
    # route bar stages
    mp = next((s for s in scenes if s["kind"] == "migration_path" and s["payload"].get("stages")), None)
    if mp:
        plan["_stages"] = [x.replace("Maximo Application Suite", "Maximo Application Suite") for x in mp["payload"]["stages"]]
        plan["_stage"] = mp["payload"].get("episode_to_stage", {})
    # takeaways for the recap: one per inner chapter
    tk = []
    for c in inner:
        cs = [s for s in scenes if c["t0"] - 0.01 <= s["t0"] < c["t1"]]
        kt = next((s for s in cs if s["kind"] == "kinetic"), None) or next((s for s in cs if s["kind"] not in ("photo", "challenger")), None)
        take = S.caps((kt or {}).get("attrs", {}).get("text", "")).replace(" (illustrative)", "")
        tk.append({"short": c["short"], "take": take})
    plan["_takeaways"] = tk
    plan["series"] = plan.get("series") or next((s["attrs"].get("series") for s in scenes if s["attrs"].get("series")), "")

    first_ch = {chs[0]["num"]} if chs else set()
    last_ch = chs[-1]["num"] if chs else None
    plan["_has_roadmap"] = any(s["kind"] == "timeline" and str(s["chapter_num"]).startswith("0") for s in scenes)
    ctx = S.Ctx(plan, ident, voice)
    brief_by_ch = {}
    for s in scenes:
        if s["kind"] in ("photo", "broll"):
            brief_by_ch[s["chapter_num"]] = (s["attrs"].get("photo") or s["attrs"].get("broll") or "") + " " + (s["attrs"].get("kw") or "")
    pauses = beat_sync(plan, scenes, out_ch)
    fams = choose_families(plan, scenes, first_ch, last_ch, brief_by_ch, total)
    objs, prev_layout = [], None
    rot = {"photo": 0, "kinetic": 0, "real": 0}
    seen_recap = False
    nphoto = 0
    for s, fam_choice in zip(scenes, fams):
        cls, fam = classify(s, first_ch, last_ch)
        s["_family"] = fam_choice
        if fam_choice == "photo":
            s["_kb"] = M.KB_ORDER[(nphoto + ident["n"]) % len(M.KB_ORDER)]
            s["_duo"] = 0.0 if s["kind"] in ("photo", "broll", "hook_burst") and nphoto % 2 == 0 else 0.85
            nphoto += 1
        if fam_choice == "slide" and cls is not S.EndCard:
            s["layout_alt"] = prev_layout
            if fam == "recap": seen_recap = True
            o = SL.Slide(s, ctx)
            objs.append(o); prev_layout = o.layout
            continue
        if fam_choice == "photo" and cls is S.Kinetic:
            s["layout"] = "ph_words"
        elif fam_choice == "photo" and cls in (S.Challenger, S.Presenter):
            s["_photo_bg"] = True
        if fam == "photo" or (fam == "kinetic" and s.get("layout") != "ph_words"):
            if fam == "photo" and s.get("_media"):
                options = [x for x in ident["photo_rotation"]] + ["ph_lower", "ph_side"]
                options = options[ident["n"] % 3:] + options[:ident["n"] % 3]
                key = "real"
            else:
                options = ident["photo_rotation"] if fam == "photo" else ident["kinetic_rotation"]
                key = fam
            for k in range(len(options)):
                cand = options[(rot[key] + k) % len(options)]
                if cand != prev_layout: break
            rot[key] += 1
            s["layout"] = cand
            if fam == "kinetic" and cand == "kt_plate":
                s["_plate_brief"] = brief_by_ch.get(s["chapter_num"], "network")
        if cls is S.Presenter:
            s["layout"] = "presenter_right" if prev_layout == "presenter_split" else "presenter_split"
        if fam == "recap":
            s["layout"] = "recap_site" if seen_recap else "recap"; seen_recap = True
        o = cls(s, ctx)
        objs.append(o); prev_layout = o.layout
    for o in objs:
        o.family = getattr(o, "family", "drawn")
    choose_transitions(objs, out_ch)
    # camera accents: keep the picture changing every <= MAX_STILL s
    for o in objs:
        ev = [t for t, _ in o.schedule()] + [o.t1]
        acc = []
        for a, b in zip(ev, ev[1:]):
            n = int((b - a) / MAX_STILL)
            for k in range(1, n + 1):
                x = a + (b - a) * k / (n + 1)
                near = [p for p in pauses if a + 1.0 < p < b - 1.0 and abs(p - x) < 1.2]
                acc.append(min(near, key=lambda p: abs(p - x)) if near else x)   # punch-in on a narration pause
        o.accents = acc
    # sound effects
    sfx = [{"t": 0.0, "name": "riser"}, {"t": 0.12, "name": "hit"}]
    for c in out_ch[1:]:
        sfx.append({"t": max(0, c["t0"] - 0.3), "name": "whoosh"})
    for o in objs:
        if isinstance(o, S.Kinetic): sfx.append({"t": o.wt[0], "name": "tick"})
        elif isinstance(o, S.Challenger): sfx.append({"t": o.t0 + 0.1, "name": "pop"})
        elif isinstance(o, (S.Checklist,)): sfx += [{"t": t, "name": "tick"} for t in o.ti]
        elif isinstance(o, S.Title): sfx.append({"t": o.t0 + 0.6, "name": "hit"})
        elif isinstance(o, S.Pitfall): sfx.append({"t": o.tf, "name": "whoosh_s"})
        elif isinstance(o, SL.Slide):
            sfx.append({"t": o.t0 + 0.1, "name": "whoosh_s"})
            if o.layout.startswith("sl_check"): sfx += [{"t": t, "name": "tick"} for t in o.ti]
            elif o.layout.startswith("sl_point") and o.ti: sfx.append({"t": o.ti[-1], "name": "tick"})
    return ident, objs, out_ch, sfx, ctx


def shots_json(plan, ident, objs, chapters, sfx):
    sh = []
    for o in objs:
        sh.append({"id": o.sc["id"], "kind": o.sc["kind"], "class": type(o).__name__, "layout": o.layout, "mode": o.mode,
                   "t0": round(o.t0, 3), "t1": round(o.t1, 3), "events": [[round(t, 3), l] for t, l in o.schedule()],
                   "accents": [round(x, 3) for x in o.accents],
                   "pip": truthy(o.sc["attrs"].get("pip")) or o.layout in ("recap", "recap_site", "split_compare", "code_swap"),
                   "lower_third": bool(o.sc.get("carry", {}).get("lower_third") or o.sc["attrs"].get("lower_third")) or type(o).__name__ == "Presenter",
                   "kenburns": isinstance(o, (S.Photo, S.Hook)) or o.layout in ("kt_plate", "ph_words") or bool(getattr(o, "photo_bg", None)),
                   "family": o.family, "media": o.sc.get("_media") if o.family == "photo" else None,
                   "placeholder": bool(o.sc.get("_media_placeholder")) if o.family == "photo" else False,
                   "query": o.sc.get("_query"), "transition": getattr(o, "trans", ("cut", 0))[0], "beat_synced": bool(o.sc.get("_beat")),
                   "chapter": o.sc.get("chapter")})
    return {"episode": plan["episode"], "series": plan.get("series"), "title": plan.get("title"), "identity": ident,
            "duration": round(plan["duration"] + TAIL, 3), "structure": {
                "hook_end": next((x["t1"] for x in sh if x["class"] == "Hook"), None),
                "roadmap": any(x["class"] == "Roadmap" or x["layout"] == "title_roadmap" for x in sh), "recap": any(x["layout"] == "recap" or x["layout"].startswith("sl_recap") for x in sh),
                "teaser": bool(plan.get("next_title")) and any(x["class"] == "EndCard" for x in sh),
                "chapters": sum(1 for c in chapters if c["kind"] == "chapter"), "progress_bar": True},
            "chapters": [{k: c[k] for k in ("num", "title", "short", "kind", "label", "t0", "t1")} for c in chapters],
            "families": {f: sum(1 for o in objs if o.family == f) for f in ("drawn", "photo", "slide")},
            "wipe_seconds": 0.7, "sfx": sfx, "music": {"bed": True, "ducking": "sidechaincompress"}, "shots": sh}


# ---------------------------------------------------------------------------------------------- families (22 Dec 2026)
FAMILIES = ("drawn", "photo", "slide")
MAX_RUN = 2                 # never more than 2 consecutive scenes from the same family
LONG_REF = 600.0            # a long video (10 min) needs photo >= 8, slide >= 6; shorter ones pro rata
MIN_LONG = {"photo": 8, "slide": 6}
SAME_PREV, SAME_PREV2 = 0.5, 0.3   # DP penalties: same family as the previous scene / as the one before it
SLIDE_OK = {"counters", "code", "code_diff", "chart", "metric", "architecture", "migration_path", "matrix", "comparison", "checklist",
            "pitfall", "timeline", "kinetic", "risk_heatmap"}


def truthy(v):
    return bool(v) and str(v).strip().lower() not in ("false", "no", "0", "none", "off")


def want_photo_pip(a):
    return truthy(a.get("pip"))


def family_minimums(duration):
    import math as _m
    return {k: max(1, _m.ceil(v * min(1.0, duration / LONG_REF))) for k, v in MIN_LONG.items()}


def cue_query(s, brief_by_ch=None):
    a = s["attrs"]
    q = a.get("query") or s.get("query") or ""
    if not q:
        q = " ; ".join(x for x in (a.get("kw"), a.get("photo"), a.get("broll")) if x)
    if not q and brief_by_ch is not None:
        q = brief_by_ch.get(s["chapter_num"], "")
    return q


def choose_families(plan, scenes, first_ch, last_ch, brief_by_ch, total):
    """Per scene: options {family: cost} from the cue (explicit family= wins), then a DP that keeps every run of one
    family <= MAX_RUN and prefers alternation, then a pass that tops up photo / slide to the pro-rata minimums."""
    lib = M.Library.get(); lib.uses = {}
    opts, peeked = [], []
    for s in scenes:
        cls, fam = classify(s, first_ch, last_ch)
        a = s["attrs"]; k = s["kind"]
        if want_photo_pip(a): s["_pip"] = True
        want = (a.get("family") or s.get("family") or "").strip().lower() or None
        o = {}
        asset = None
        q = cue_query(s)
        if k in ("photo", "broll", "hook_burst") or (want == "photo"):
            asset = lib.best(q or cue_query(s, brief_by_ch)) if (q or brief_by_ch) else None
            if asset:
                s["_media"] = asset.file; s["_media_placeholder"] = asset.placeholder; s["_query"] = q
                o["photo"] = 0.0
            else:
                o["drawn"] = 0.0     # no matching asset: the cue's drawn illustration
                if q: print(f"media: no asset for {s['id']} ({q[:60]}); drawn fallback")
        else:
            o["drawn"] = 0.0
            if cls not in (S.Title, S.EndCard, S.ArchMorph, S.Hook) and not (cls is S.Heatmap):
                if k in SLIDE_OK or (cls is S.Recap and k == "pip"):
                    o["slide"] = 0.6 if (cls is S.Arch and "as named" in a.get("motion", "")) else (0.45 if k == "kinetic" else 0.2)
                if cls in (S.Kinetic, S.Challenger, S.Presenter):
                    pk = lib.best(cue_query(s, brief_by_ch) + " ; " + q, min_score=0.8, reuse_penalty=0.5)
                    if pk:
                        lib.uses[pk.file] -= 1   # a peek; committed only if chosen
                        peeked.append((len(opts), pk)); o["photo"] = 0.3 if cls is S.Kinetic else 0.45
            if k == "slide": o = {"slide": 0.0}       # version-1 slide cue from the rewrite agents
            if cls is S.Recap: s["_recap"] = True
            if want == "slide" and "slide" not in o and cls not in (S.Title, S.EndCard): o["slide"] = 0.0
            if want in o: o = {want: 0.0}
        opts.append(o)
    # DP over (family, run length, family before): no run > MAX_RUN, and variety over any three scenes in a row
    INF = 1e9
    best = [{} for _ in scenes]
    for f, c in opts[0].items(): best[0][(f, 1, None)] = (c, None)
    for i in range(1, len(scenes)):
        for (pf, run, ppf), (pc, _) in best[i - 1].items():
            for f, c in opts[i].items():
                r = run + 1 if f == pf else 1
                cost = pc + c + (SAME_PREV if f == pf else 0.0) + (SAME_PREV2 if f == ppf else 0.0) + (INF if r > MAX_RUN else 0.0)
                key = (f, r, pf)
                if key not in best[i] or cost < best[i][key][0]:
                    best[i][key] = (cost, (pf, run, ppf))
    st = min(best[-1], key=lambda x: best[-1][x][0]); out = []
    for i in range(len(scenes) - 1, -1, -1):
        out.append(st[0]); st = best[i][st][1]
    fams = out[::-1]

    def runs_ok(fs):
        r = 1
        for i in range(1, len(fs)):
            r = r + 1 if fs[i] == fs[i - 1] else 1
            if r > MAX_RUN: return False
        return True
    need = family_minimums(total)
    for fam in ("slide", "photo"):
        for i in sorted(range(len(scenes)), key=lambda i: opts[i].get(fam, 9)):
            if sum(1 for f in fams if f == fam) >= need[fam]: break
            if fam in opts[i] and fams[i] != fam:
                trial = fams[:]; trial[i] = fam
                if runs_ok(trial): fams = trial
    # commit the peeked photos that were chosen
    for i, pk in peeked:
        if fams[i] == "photo":
            a2 = lib.best(cue_query(scenes[i], brief_by_ch), min_score=0.8, reuse_penalty=0.5) or pk
            scenes[i]["_media"] = a2.file; scenes[i]["_media_placeholder"] = a2.placeholder; scenes[i]["_query"] = cue_query(scenes[i], brief_by_ch)
    if not runs_ok(fams):
        print("director: WARNING - a run of more than", MAX_RUN, "scenes of one family could not be avoided")
    return fams


def beat_sync(plan, scenes, chapters):
    """Move each scene cut (not chapter starts) into the narration pause just before it, when one is within 0.45 s.
    Returns the list of pause mid-points (also used to place camera punch-ins)."""
    sents = plan["sentences"]
    pauses = []
    for a, b in zip(sents, sents[1:]):
        if b["t0"] - a["t1"] >= 0.12: pauses.append(round((a["t1"] + b["t0"]) / 2, 3))
    # word-level pauses inside sentences (commas)
    for snt in sents:
        ws = snt["words"]
        for w1, w2 in zip(ws, ws[1:]):
            if w1[0][-1:] in ",;:" and w2[1] - w1[2] >= 0.0: pauses.append(round(w1[2] + 0.05, 3))
    pauses.sort()
    starts = {round(c["t0"], 3) for c in chapters}
    for i in range(1, len(scenes)):
        s, p = scenes[i], scenes[i - 1]
        if round(s["t0"], 3) in starts or s["kind"] == "end_card": continue
        near = [x for x in pauses if abs(x - s["t0"]) <= 0.45 and p["t0"] + 1.0 < x < s["t1"] - 1.0]
        if near:
            x = min(near, key=lambda x: abs(x - s["t0"]))
            s["t0"] = x; p["t1"] = x; s["_beat"] = True
    return pauses


TRANS = {"dissolve": 0.3, "wipe": 0.4, "slide": 0.45, "zoom": 0.4, "match": 0.25}


def choose_transitions(objs, chapters):
    starts = [c["t0"] for c in chapters if c["t0"] > 1.0]
    k = 0
    for i, o in enumerate(objs):
        if i == 0: o.trans = ("cut", 0.0); continue
        if any(abs(o.t0 - x) < 0.05 for x in starts): o.trans = ("chapter", 0.7); continue
        p = objs[i - 1]
        a, b = p.family, o.family
        if b == "photo" and a != "photo": choices = ["zoom", "wipe"]
        elif a == "photo" and b == "slide": choices = ["slide", "wipe"]
        elif {a, b} == {"slide", "drawn"}: choices = ["wipe", "slide", "zoom"]
        elif o.layout in ("ph_words",) or type(o).__name__ == "Kinetic" or o.layout == "sl_point": choices = ["match", "zoom"]
        else: choices = ["dissolve", "slide", "match"]
        t = choices[k % len(choices)]; k += 1
        o.trans = (t, TRANS[t])
