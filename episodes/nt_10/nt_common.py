"""Academy new topics (NT), MRI Evolution and MRI Concept track, 20 December 2026.
Registers the series at runtime in the CAFM tables (shared builders are not edited) and provides
title/end helpers that work for episode numbers above twelve. Presenter-free narration; challenger
questions are spoken by the narrator and shown as a card. Synthetic examples only."""
import json, os
import series
import series_cafm_extra as cx

CODE = "MRIC"
LABEL = "MRI Evolution and MRI Concept"
TITLES = {
    10: "MRI Evolution Configuration",
    11: "Workflow Automation and Optimisation in MRI Evolution",
    13: "Instruction Sets in MRI Evolution",
    14: "Planned Preventive Maintenance in MRI Evolution",
}
cx.SERIES[CODE] = {"label": LABEL, "count": 14, "presenter": "auto", "folder": "mric"}
cx.TITLES[CODE] = dict(TITLES)
PRE = [(r"\bFSI\b", '<sub alias="F S I">FSI</sub>'), (r"\bSMS\b", '<sub alias="S M S">SMS</sub>'), (r"\bMRI\b", '<sub alias="M R I">MRI</sub>')]
if not getattr(series, "_mric_extended", False):
    series.SUBS[:0] = PRE
    series._mric_extended = True
NUM = {10: "ten", 11: "eleven", 13: "thirteen", 14: "fourteen"}


def cards(heading, items, cols=None, **k):
    v = {"kind": "cards", "heading": heading, "items": [dict(zip(("t", "b", "at", "s"), it)) for it in items]}
    for it in v["items"]:
        for key in ("b", "at", "s"):
            if it.get(key) in (None, ""): it.pop(key, None)
    if cols: v["cols"] = cols
    v.update(k)
    return v


def q(text, anchor="A question we often hear"):
    return cards("A Question We Often Hear", [(text, "", anchor, "amber")], cols=1, start=anchor)


def meta(nt, n, summary, area):
    return {"code": CODE, "n": n, "nt": nt, "area": area,
            "name": f"NT{nt:02d}_v1.0", "narration": f"NT{nt:02d}_Narration_v1.0", "version": "1.0",
            "date": "20 December 2026", "title": TITLES[n],
            "series_line": f"{LABEL}, Episode {n}.",
            "source": f"SCAITECHS Academy new topic NT{nt:02d}: article v1.0 and long-video script v1.0 (scaitechs.com, Insights)",
            "hold": 20.0, "summary": summary, "article_url": "https://www.scaitechs.com/insights",
            "tags": "#MRIEvolution #CAFM #FacilitiesManagement #AssetManagement #SCAITECHSAcademy"}


def title_sec(n, spoken):
    return {"id": "00", "chapter": "Title", "narration": spoken,
            "visual": {"kind": "title", "kicker": f"{LABEL} · Episode {n}", "title": TITLES[n], "subtitle": cx.SUBTITLE},
            "notes": "Title card (house style): series and episode number, title, company."}


def end_sec(n, next_line, nxt, article_hint=None):
    nar = (f"Read the full article{(' ' + article_hint) if article_hint else ''} at www.scaitechs.com, in Insights. "
           f"{next_line} Subscribe to follow the series. Thanks for watching.")
    return {"id": "99e", "chapter": "Next", "narration": nar,
            "visual": {"kind": "end", "title": TITLES[n], "subtitle": "Read the full article at www.scaitechs.com/insights", "next": nxt},
            "notes": "End card: title, article link, next in series, author block (renderer)."}


def build(here, ep):
    n = ep["n"]; nxt = min([k for k in TITLES if k > n], default=None)
    gap = nxt is not None and nxt != n + 1
    if gap:  # the next published episode is not n + 1: borrow its title for the description, then fix the number
        cx.TITLES[CODE][n + 1] = TITLES[nxt]
    res = cx.build_cafm(here, ep)
    if gap:
        d = os.path.join(here, "youtube_description.txt")
        t = open(d, encoding="utf-8").read().replace(f"Episode {n + 1}, {TITLES[nxt]}", f"Episode {nxt}, {TITLES[nxt]}")
        open(d, "w", encoding="utf-8").write(t)
        del cx.TITLES[CODE][n + 1]
    p = os.path.join(here, "episode.json")
    j = json.load(open(p))
    j.update({"theme": "mri", "area": ep["area"], "nt": f"NT{ep['nt']:02d}"})
    json.dump(j, open(p, "w"), indent=1)
    return res
