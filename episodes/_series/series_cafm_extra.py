"""Extensions for the CAFM article series (website v58.10 Insights groups), 12 December 2026:
  BSAD  "Building Safety and Asset Data"   (8 episodes, presenter M3)
  EVO   "MRI Evolution Deep Dives"         (12 episodes, presenter F3)
  SUP   "Support and Hypercare"            (5 episodes, presenter M3)

series.py and series_mas92_extra.py are shared and not edited. Importing this module reuses the
Maximo Application Suite 9.2 pronunciation rules, adds the CAFM / building safety terms, and
provides title, end and worked-example helpers. build_cafm() sets the series label, runs the shared
build(), then writes the presenter and engine into episode.json (presenter rotation M2/F2,
Azure first while the monthly allowance covers the episode, otherwise the presenter's Kokoro blend).
"""
import json, os
import series
import series_mas92_extra as mx  # noqa: F401  shared pronunciation rules (DB2, SQL Server, version numbers ...)

SERIES = {
    "BSAD": {"label": "Building Safety and Asset Data", "count": 8, "presenter": "M3", "folder": "bsad"},
    "EVO": {"label": "MRI Evolution Deep Dives", "count": 12, "presenter": "F3", "folder": "evo"},
    "SUP": {"label": "Support and Hypercare", "count": 5, "presenter": "M3", "folder": "sup"},
}

TITLES = {
    "BSAD": {
        1: "The Golden Thread and Your CAFM Data",
        2: "A Standalone Building Safety Regulator: What It Means for Your Maintenance Records",
        3: "Task Standards, Audit Trails and Maintenance Evidence in CAFM",
        4: "Asset Register Data Quality",
        5: "Keeping Asset Data Accurate Through Migrations and Business as Usual",
        6: "Worked Example: Golden Thread Data for Twelve High-Rise Blocks",
        7: "Worked Example: Asset Register Verification During an FM Mobilisation",
        8: "Worked Example: Handing Over a New Hospital Block into Maximo Application Suite 9.2",
    },
    "EVO": {
        1: "What Changes in MRI Evolution v7",
        2: "Building a Location Hierarchy in MRI Evolution That Lasts",
        3: "An Asset Register You Can Trust in MRI Evolution",
        4: "Planned Preventive Maintenance in MRI Evolution: The Three Layers",
        5: "Case Study: A University Sets Up Planned Maintenance in MRI Evolution",
        6: "Helpdesk, Reactive Jobs and SLAs in MRI Evolution",
        7: "Mobile Working With MRI Evolution Go",
        8: "A Microsoft Power BI Technician Dashboard for MRI Evolution Users",
        9: "Client Portals With MRI Evolution Reach",
        10: "CAFM vs IWMS: Choosing the Right Platform",
        11: "Moving Data Into MRI Evolution From Any Source System",
        12: "Case Study: Onboarding a 300-Site Asset Register Into MRI Evolution",
    },
    "SUP": {
        1: "What Good Level 1 to Level 3 Support Looks Like",
        2: "Hypercare After a CAFM or EAM Go-Live",
        3: "Worked Example: Month-End Report Failure",
        4: "Worked Example: Escalating a Data Corruption Issue",
        5: "Worked Example: A Six-Week Hypercare Plan",
    },
}

WORDS = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve"]
SUBTITLE = "SCAITECHS LTD · Data Analytics, Engineering and Solution Architecture"

# ---------------------------------------------------------------- pronunciation (before the shared rules)
PRE = [
    (r"\bMRI Evolution v7\b", '<sub alias="M R I Evolution version 7">MRI Evolution v7</sub>'),
    (r"\bv(\d+)\b", r'<sub alias="version \1">v\1</sub>'),
    (r"\bCAFM\b", '<sub alias="caff em">CAFM</sub>'),
    (r"\bIWMS\b", '<sub alias="I W M S">IWMS</sub>'),
    (r"\bPPMs\b", '<phoneme alphabet="ipa" ph="ˌpiː piː ˈɛmz">PPMs</phoneme>'),
    (r"\bPPM\b", '<sub alias="P P M">PPM</sub>'),
    (r"\bSLAs\b", '<phoneme alphabet="ipa" ph="ˌɛs ɛl ˈeɪz">SLAs</phoneme>'),
    (r"\bSLA\b", '<sub alias="S L A">SLA</sub>'),
    (r"\bKPIs\b", '<phoneme alphabet="ipa" ph="ˌkeɪ piː ˈaɪz">KPIs</phoneme>'),
    (r"\bKPI\b", '<sub alias="K P I">KPI</sub>'),
    (r"\bMRI\b", '<sub alias="M R I">MRI</sub>'),
    (r"\bEAM\b", '<sub alias="E A M">EAM</sub>'),
    (r"\bBSR\b", '<sub alias="B S R">BSR</sub>'),
    (r"\bHSE\b", '<sub alias="H S E">HSE</sub>'),
    (r"\bUK GDPR\b", '<sub alias="U K G D P R">UK GDPR</sub>'),
    (r"\bGDPR\b", '<sub alias="G D P R">GDPR</sub>'),
    (r"\bCOBie\b", '<sub alias="co-bee">COBie</sub>'),
    (r"\bBIM\b", '<sub alias="bim">BIM</sub>'),
    (r"\bSFG20\b", '<sub alias="S F G twenty">SFG20</sub>'),
    (r"\bPower BI\b", '<sub alias="Power B I">Power BI</sub>'),
    (r"\beAudit\b", '<sub alias="E audit">eAudit</sub>'),
    (r"\bFM\b", '<sub alias="F M">FM</sub>'),
    (r"\bRAG\b", '<sub alias="rag">RAG</sub>'),
    (r"\bLOLER\b", '<sub alias="low-ler">LOLER</sub>'),
    (r"\bHVAC\b", '<sub alias="H vac">HVAC</sub>'),
    (r"\bQR\b", '<sub alias="Q R">QR</sub>'),
    (r"\bRCA\b", '<sub alias="R C A">RCA</sub>'),
    (r"\bITIL\b", '<sub alias="eye till">ITIL</sub>'),
    (r"\bUAT\b", '<sub alias="U A T">UAT</sub>'),
    (r"\bSaaS\b", '<sub alias="sass">SaaS</sub>'),
    (r"\bAPI\b", '<sub alias="A P I">API</sub>'),
    (r"\bL1\b", '<sub alias="level one">L1</sub>'),
    (r"\bL2\b", '<sub alias="level two">L2</sub>'),
    (r"\bL3\b", '<sub alias="level three">L3</sub>'),
    (r"\bP1\b", '<sub alias="P one">P1</sub>'),
    (r"\bP2\b", '<sub alias="P two">P2</sub>'),
    (r"\bP3\b", '<sub alias="P three">P3</sub>'),
    (r"\bP4\b", '<sub alias="P four">P4</sub>'),
    (r"(\d+(?:\.\d+)?)%", r"\1 percent"),
]
EXTRA_LETTERS = ["UPRN", "CDE", "ERP", "HR", "SFTP", "CMMS", "PPE"]

if not getattr(series, "_cafm_extended", False):
    series.SUBS[:0] = PRE
    for w in EXTRA_LETTERS:
        if w not in series.LETTERS and w.isalnum():
            series.LETTERS.append(w)
    series._cafm_extended = True


# ---------------------------------------------------------------- helpers
def ep_meta(code, n, source, version="1.1", narration="1.0"):
    s = SERIES[code]
    return {"code": code, "n": n,
            "name": f"{code}_Ep{n:02d}_v{version}", "narration": f"{code}_Ep{n:02d}_Narration_v{narration}", "version": version,
            "date": "12 December 2026", "title": TITLES[code][n],
            "series_line": f"{s['label']}, Episode {n} of {s['count']}.", "source": source, "hold": 20.0}


def title_sec(code, n):
    s = SERIES[code]
    nar = f"{s['label']}, episode {WORDS[n]}: {TITLES[code][n]}."
    return {"id": "00", "chapter": "Title", "narration": nar,
            "visual": {"kind": "title", "kicker": f"{s['label']} · Episode {n} of {s['count']}", "title": TITLES[code][n], "subtitle": SUBTITLE},
            "notes": "Title card (house style): series and episode number, title, company."}


def synthetic_sec(at_phrase, narration, heading="Illustrative Scenario"):
    """Opening statement for worked examples: the scenario is synthetic and built for teaching."""
    return {"id": "01", "chapter": "About This Example", "bar": "About this example", "narration": narration,
            "visual": {"kind": "cards", "heading": heading, "cols": 1, "items": [
                {"t": "Synthetic scenario, built for teaching", "b": "No real organisation, building, person or data", "s": "amber", "at": at_phrase}]}}


def end_sec(code, n, article_hint=None):
    s = SERIES[code]
    if n < s["count"]:
        nt = TITLES[code][n + 1]
        nxt = f"Episode {n + 1}: {nt}"
        nar_next = f"Next in the series, episode {WORDS[n + 1]}: {nt}."
    else:
        nxt = "Watch the whole series in the playlist"
        nar_next = f"That completes the {s['label']} series. Watch the other episodes in the playlist, and see our related series on the channel."
    nar = (f"Read the full article{(' ' + article_hint) if article_hint else ''} at www.scaitechs.com, in Insights. "
           f"{nar_next} Subscribe to follow the series. Thanks for watching.")
    return {"id": "99e", "chapter": "Next", "narration": nar,
            "visual": {"kind": "end", "title": TITLES[code][n], "subtitle": "Read the full article at www.scaitechs.com/insights", "next": nxt},
            "notes": "End card: title, article link, next in series, author block (renderer)."}


DISCLAIMER = ("This video is general information, not professional or legal advice. "
              "Always confirm details with official guidance and the vendor's documentation.")


def finish(ep):
    """Sequential ids and the spoken disclaimer at the end of the last content section."""
    for k, s in enumerate(ep["sections"]):
        s["id"] = f"{k:02d}"
    sec = ep["sections"][-2]
    if DISCLAIMER not in sec["narration"]:
        sec["narration"] = sec["narration"].rstrip() + " " + DISCLAIMER
    return ep


SMALL = {"a", "an", "and", "as", "at", "but", "by", "for", "in", "of", "on", "or", "the", "to", "vs", "with", "from", "into", "per"}


def title_case(t):
    """House Title Case for slide headings (v1.1): small words lower case except first and after a colon;
    words with capitals or digits inside (MRI, PPM, v7, Power BI) kept as written; hyphenated parts capitalised."""
    out, first = [], True
    words = t.split(" ")
    for i, w in enumerate(words):
        def cap(x):
            return x if (not x or any(c.isupper() or c.isdigit() for c in x[1:]) or x[0].isupper()) else x[0].upper() + x[1:]
        core = w.strip("()'\"")
        if not first and i < len(words) - 1 and core.lower() in SMALL:
            out.append(w.lower() if w == core else w)
        else:
            out.append("-".join(cap(p) for p in w.split("-")))
        first = w.endswith(":")
    return " ".join(out)


def _tc_visual(v):
    if isinstance(v, dict):
        if isinstance(v.get("heading"), str):
            v["heading"] = title_case(v["heading"])
        for sub in v.get("scenes", []):
            _tc_visual(sub)


def build_cafm(here, ep):
    code = ep["code"]
    if ep.get("title_case_headings", True):
        for s in ep["sections"]:
            _tc_visual(s["visual"])
    series.SERIES = SERIES[code]["label"]
    finish(ep)
    res = series.build(here, ep)
    p = os.path.join(here, "episode.json")
    j = json.load(open(p))
    j.update({"series": code, "presenter": SERIES[code]["presenter"], "engine": "auto", "max_seconds": 840})
    json.dump(j, open(p, "w"), indent=1)
    # script.md header: voice line follows the presenter rule rather than one fixed voice
    sp = os.path.join(here, "script.md")
    t = open(sp, encoding="utf-8").read().replace(
        "Voice: en-GB-RyanNeural, British English.",
        f"Voice: house presenter {SERIES[code]['presenter']} (Azure neural voice while the monthly allowance lasts, otherwise the Kokoro blend), British English.")
    open(sp, "w", encoding="utf-8").write(t)
    # YouTube description (read by tools/youtube_upload.py and the pipeline status feed)
    write_description(here, ep, res)
    return res


def write_description(here, ep, res):
    code, n = ep["code"], ep["n"]; s = SERIES[code]
    chapters = res["chapters"]
    nxt = (f"Next in this series: Episode {n + 1}, {TITLES[code][n + 1]}." if n < s["count"]
           else f"This is the last episode of {s['label']}.")
    tags = ep.get("tags", "#CAFM #FacilitiesManagement #AssetManagement")
    txt = (f"Episode {n} of {s['count']} in the series \"{s['label']}\": {TITLES[code][n]}.\n\n"
           f"{ep.get('summary', '')}\n\n"
           f"Read the full article at {ep.get('article_url', 'https://www.scaitechs.com/insights')}\n\n"
           "Chapters\n" + "\n".join(f"- {c}" for c in chapters) + "\n\n"
           f"{nxt}\n"
           f"Playlist: {s['label']}, on the SCAITECHS LTD channel. Subscribe: https://www.youtube.com/@scaitechsltd?sub_confirmation=1\n\n"
           "Author: Flavio Negri, Director and Chief Architect, SCAITECHS LTD\n"
           "LinkedIn: https://www.linkedin.com/in/flavionegri\n\n"
           "SCAITECHS LTD – EAM / CAFM consulting, data migration and integration\n"
           "Website: https://www.scaitechs.com\nEmail: info@scaitechs.com\nPhone: +44 (0)20 4577 0568\n\n"
           "All examples are synthetic.\n\n"
           f"{tags}\n\n"
           "Disclaimer: general information only, not professional, legal or security advice. The criteria used may be out of date, "
           "incorrect or not applicable to your scenario: always confirm with official guidance, the vendor's documentation and your own advisers. "
           "Views are those of SCAITECHS LTD only, not of any client, employer or vendor. SCAITECHS LTD and Flavio Negri accept no responsibility "
           "for any damage or problem arising from following this video. Product names are trademarks of their owners; SCAITECHS LTD is independent "
           "and not affiliated with any software vendor. Full terms: www.scaitechs.com/terms\n")
    open(os.path.join(here, "youtube_description.txt"), "w", encoding="utf-8").write(txt)
