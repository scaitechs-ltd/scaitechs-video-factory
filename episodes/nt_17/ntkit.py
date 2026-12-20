"""Helpers for the SCAITECHS Academy new topics (NT series, 20 December 2026). Additive only: the shared
builders in episodes/_series are not edited. Registers a one-topic series at runtime, adds a few
pronunciation rules, and builds with the CAFM builder; then writes the area, theme and a YouTube
description of its own (each NT topic is a stand-alone episode inside an Academy track)."""
import json, os
import series
import series_cafm_extra as cx

PRE = [
    (r"\bMaximo Application Suite 9\.2\b", '<sub alias="Maximo Application Suite 9 point 2">Maximo Application Suite 9.2</sub>'),
    (r"\bMaximo Manage 9\.0\b", '<sub alias="Maximo Manage 9 point oh">Maximo Manage 9.0</sub>'),
    (r"\bMaximo 7\.6\b(?!\.)", '<sub alias="Maximo 7 point 6">Maximo 7.6</sub>'),
    (r"\bTUPE\b", '<sub alias="tew pee">TUPE</sub>'),
    (r"\bRAID\b", '<sub alias="raid">RAID</sub>'),
    (r"\bBS 8210\b", '<sub alias="B S eighty-two ten">BS 8210</sub>'),
    (r"\bISO\b", '<sub alias="I S O">ISO</sub>'),
    (r"\bAddChange\b", '<sub alias="add change">AddChange</sub>'),
    (r"\bLOCANCESTOR\b", '<sub alias="loc ancestor">LOCANCESTOR</sub>'),
    (r"\bCASE\b", '<sub alias="case">CASE</sub>'),
    (r"\bPMs\b", '<sub alias="P Ms">PMs</sub>'),
    (r"\bPM\b", '<sub alias="P M">PM</sub>'),
]
if not getattr(series, "_nt_extended", False):
    series.SUBS[:0] = PRE
    series._nt_extended = True

AREAS = {1: "CAFM / EAM", 2: "Solution Architecture, Migration and Modernisation", 3: "Data, Analytics and Reporting"}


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


def meta(n, track, title, summary, area, theme, tags, source):
    code = f"NT{n:02d}"
    cx.SERIES[code] = {"label": track, "count": n, "presenter": "auto", "folder": f"nt_{n:02d}"}
    cx.TITLES[code] = {n: title}
    return {"code": code, "n": n, "name": f"NT{n:02d}_v1.0", "narration": f"NT{n:02d}_Narration_v1.0", "version": "1.0",
            "date": "20 December 2026", "title": title, "series_line": f"SCAITECHS Academy, {track}, Topic {n}.",
            "source": source, "hold": 20.0, "summary": summary, "area": area, "theme": theme, "tags": tags, "track": track,
            "article_url": "https://www.scaitechs.com/insights"}


def title_sec(ep, spoken):
    return {"id": "00", "chapter": "Title", "narration": spoken,
            "visual": {"kind": "title", "kicker": f"SCAITECHS Academy · {ep['track']} · Topic {ep['n']}", "title": ep["title"], "subtitle": cx.SUBTITLE},
            "notes": "Title card (house style): Academy track and topic number, title, company."}


def end_sec(ep, next_title, article_hint=""):
    nar = (f"Read the full article{(' ' + article_hint) if article_hint else ''} at www.scaitechs.com, in Insights. "
           f"Next in this track: {next_title}. Subscribe to follow the SCAITECHS Academy. Thanks for watching.")
    return {"id": "99e", "chapter": "Next", "narration": nar,
            "visual": {"kind": "end", "title": ep["title"], "subtitle": "Read the full article at www.scaitechs.com/insights", "next": f"Next: {next_title}"},
            "notes": "End card: title, article link, next topic, author block (renderer)."}


def build_nt(here, ep, next_title):
    res = cx.build_cafm(here, ep)
    p = os.path.join(here, "episode.json")
    j = json.load(open(p))
    j.update({"series": "NT", "theme": ep["theme"], "area": ep["area"], "area_name": AREAS[ep["area"]], "track": ep["track"]})
    json.dump(j, open(p, "w"), indent=1)
    txt = (f"SCAITECHS Academy, {ep['track']}, Topic {ep['n']}: {ep['title']}.\n\n{ep['summary']}\n\n"
           f"Read the full article at {ep['article_url']}\n\n"
           "Chapters\n" + "\n".join(f"- {c}" for c in res["chapters"]) + "\n\n"
           f"Next in this track: {next_title}.\n"
           "SCAITECHS Academy on the SCAITECHS LTD channel. Subscribe: https://www.youtube.com/@scaitechsltd?sub_confirmation=1\n\n"
           "Author: Flavio Negri, Director and Chief Architect, SCAITECHS LTD\nLinkedIn: https://www.linkedin.com/in/flavionegri\n\n"
           "SCAITECHS LTD – EAM / CAFM consulting, data migration and integration\n"
           "Website: https://www.scaitechs.com\nEmail: info@scaitechs.com\nPhone: +44 (0)20 4577 0568\n\n"
           "All examples are synthetic. The voice is AI-generated.\n\n"
           f"{ep['tags']}\n\n"
           "Disclaimer: general information only, not professional, legal or security advice. The criteria used may be out of date, "
           "incorrect or not applicable to your scenario: always confirm with official guidance, the vendor's documentation and your own advisers. "
           "Views are those of SCAITECHS LTD only, not of any client, employer or vendor. SCAITECHS LTD and Flavio Negri accept no responsibility "
           "for any damage or problem arising from following this video. Product names are trademarks of their owners; SCAITECHS LTD is independent "
           "and not affiliated with any software vendor. Full terms: www.scaitechs.com/terms\n")
    open(os.path.join(here, "youtube_description.txt"), "w", encoding="utf-8").write(txt)
    return res
