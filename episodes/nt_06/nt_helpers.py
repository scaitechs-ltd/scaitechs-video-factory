"""Runtime helpers for the Academy new topics (NT, 20 December 2026). Additive only: shared builders are not edited."""
import json, os
import series
import series_cafm_extra as cx
from series_cafm_extra import SUBTITLE

PRE = [
    (r"\bROWSTAMP\b", '<sub alias="row stamp">ROWSTAMP</sub>'),
    (r"\bDATEDIFF\b", '<sub alias="date diff">DATEDIFF</sub>'),
    (r"\bMAXPROPVALUE\b", '<sub alias="max prop value">MAXPROPVALUE</sub>'),
    (r"\bJython\b", '<sub alias="Jython">Jython</sub>'),
    (r"\bNashorn\b", '<sub alias="Nass horn">Nashorn</sub>'),
    (r"\bMBO\b", '<sub alias="M B O">MBO</sub>'),
    (r"\bweb\.xml\b", '<sub alias="web dot X M L">web.xml</sub>'),
    (r"\bDBC\b", '<sub alias="D B C">DBC</sub>'),
    (r"\bXSL\b", '<sub alias="X S L">XSL</sub>'),
    (r"\bJava 17\b", '<sub alias="Java seventeen">Java 17</sub>'),
    (r"\bJava 25\b", '<sub alias="Java twenty-five">Java 25</sub>'),
    (r"\bJava 8\b", '<sub alias="Java eight">Java 8</sub>'),
    (r"\bAL32UTF8\b", '<sub alias="A L thirty-two U T F eight">AL32UTF8</sub>'),
]
if not getattr(series, "_nt_extended", False):
    series.SUBS[:0] = PRE
    series._nt_extended = True

AREAS = {1: "Area 1 CAFM / EAM", 2: "Area 2 Solution Architecture, Migration and Modernisation",
         3: "Area 3 Data, Analytics and Reporting"}
AI_NOTE = ("Thanks for watching. The voice in this video is AI-generated. Examples are synthetic; "
           "always validate with the vendor's documentation and your own testing.")


def register(code, label, n, title, count=None):
    count = count or n
    cx.SERIES[code] = {"label": label, "count": count, "presenter": "auto", "folder": "nt"}
    cx.TITLES.setdefault(code, {})[n] = title


def meta(code, nt, n, title_spoken, summary, article_url, tags):
    ep = cx.ep_meta(code, n, f"Academy new topic NT{nt:02d}: article v1.0 and long-video script v1.0", version="1.0")
    ep.update({"name": f"NT{nt:02d}_v1.0", "narration": f"NT{nt:02d}_Narration_v1.0", "date": "20 December 2026",
               "summary": summary, "article_url": article_url, "tags": tags, "_title_spoken": title_spoken})
    return ep


def title_sec(code, n, kicker, spoken):
    return {"id": "00", "chapter": "Title", "narration": spoken,
            "visual": {"kind": "title", "kicker": kicker, "title": cx.TITLES[code][n], "subtitle": SUBTITLE},
            "notes": "Title card (house style): series banner, title, company."}


def end_sec(code, n, nar, nxt):
    return {"id": "99e", "chapter": "Next", "narration": nar,
            "visual": {"kind": "end", "title": cx.TITLES[code][n], "subtitle": "Read the full article at www.scaitechs.com/insights", "next": nxt},
            "notes": "End card: title, article link, related topics, author block, disclaimer and AI notice (renderer)."}


def build(here, ep, theme, area, first_line=None, related=None):
    res = cx.build_cafm(here, ep)
    p = os.path.join(here, "episode.json")
    j = json.load(open(p))
    j.update({"name": ep["name"], "presenter": "auto", "engine": "auto", "max_seconds": 840, "theme": theme, "area": AREAS[area]})
    json.dump(j, open(p, "w"), indent=1)
    if first_line:
        d = os.path.join(here, "youtube_description.txt")
        t = open(d, encoding="utf-8").read().split("\n", 1)
        body = t[1]
        if related:
            label = cx.SERIES[ep["code"]]["label"]
            body = body.replace(f"This is the last episode of {label}.", related)
        open(d, "w", encoding="utf-8").write(first_line + "\n" + body)
    return res
