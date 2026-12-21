"""Director: plan.json (from tools/cues_v3_plan.py) -> shot list (shots.json) for the engine and the gate.

Decides, per episode: identity, on-screen structure (hook -> roadmap -> numbered chapters with progress ->
recap -> next-episode teaser), the scene class and layout template of every cue (never the same template twice in a
row), camera accents where a scene would otherwise hold still too long, and the SFX cue list."""
import json, re
from . import gfx
from .identity import identity
from . import scenes as S

TAIL = 3.0          # seconds of end card after the last word (music rises)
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
    objs, prev_layout = [], None
    rot = {"photo": 0, "kinetic": 0}
    brief_by_ch = {}
    for s in scenes:
        if s["kind"] in ("photo", "broll"):
            brief_by_ch[s["chapter_num"]] = (s["attrs"].get("photo") or s["attrs"].get("broll") or "") + " " + (s["attrs"].get("kw") or "")
    seen_recap = False
    for s in scenes:
        cls, fam = classify(s, first_ch, last_ch)
        if fam == "photo" or fam == "kinetic":
            options = ident["photo_rotation"] if fam == "photo" else ident["kinetic_rotation"]
            for k in range(len(options)):
                cand = options[(rot[fam] + k) % len(options)]
                if cand != prev_layout: break
            rot[fam] += 1
            s["layout"] = cand
            if fam == "kinetic" and cand == "kt_plate":
                s["_plate_brief"] = brief_by_ch.get(s["chapter_num"], "network")
        if cls is S.Presenter:
            s["layout"] = "presenter_right" if prev_layout == "presenter_split" else "presenter_split"
        if fam == "recap":
            s["layout"] = "recap_site" if seen_recap else "recap"; seen_recap = True
        o = cls(s, ctx)
        if o.layout == prev_layout and fam is None:
            pass
        objs.append(o); prev_layout = o.layout
    # camera accents: keep the picture changing every <= MAX_STILL s
    for o in objs:
        ev = [t for t, _ in o.schedule()] + [o.t1]
        acc = []
        for a, b in zip(ev, ev[1:]):
            n = int((b - a) / MAX_STILL)
            for k in range(1, n + 1):
                acc.append(a + (b - a) * k / (n + 1))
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
    return ident, objs, out_ch, sfx, ctx


def shots_json(plan, ident, objs, chapters, sfx):
    sh = []
    for o in objs:
        sh.append({"id": o.sc["id"], "kind": o.sc["kind"], "class": type(o).__name__, "layout": o.layout, "mode": o.mode,
                   "t0": round(o.t0, 3), "t1": round(o.t1, 3), "events": [[round(t, 3), l] for t, l in o.schedule()],
                   "accents": [round(x, 3) for x in o.accents],
                   "pip": bool(o.sc["attrs"].get("pip")) or o.layout in ("recap", "recap_site", "split_compare", "code_swap"),
                   "lower_third": bool(o.sc.get("carry", {}).get("lower_third") or o.sc["attrs"].get("lower_third")) or type(o).__name__ == "Presenter",
                   "kenburns": isinstance(o, (S.Photo, S.Hook)) or o.layout == "kt_plate",
                   "chapter": o.sc.get("chapter")})
    return {"episode": plan["episode"], "series": plan.get("series"), "title": plan.get("title"), "identity": ident,
            "duration": round(plan["duration"] + TAIL, 3), "structure": {
                "hook_end": next((x["t1"] for x in sh if x["class"] == "Hook"), None),
                "roadmap": any(x["class"] == "Roadmap" or x["layout"] == "title_roadmap" for x in sh), "recap": any(x["layout"] == "recap" for x in sh),
                "teaser": bool(plan.get("next_title")) and any(x["class"] == "EndCard" for x in sh),
                "chapters": sum(1 for c in chapters if c["kind"] == "chapter"), "progress_bar": True},
            "chapters": [{k: c[k] for k in ("num", "title", "short", "kind", "label", "t0", "t1")} for c in chapters],
            "wipe_seconds": 0.7, "sfx": sfx, "music": {"bed": True, "ducking": "sidechaincompress"}, "shots": sh}
