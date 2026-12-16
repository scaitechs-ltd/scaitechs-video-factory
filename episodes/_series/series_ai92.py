"""Series "Maximo Application Suite 9.2 and AI" (AI92, 7 episodes), 13 December 2026.

Additive only: series.py, series_mas92_extra.py and series_cafm_extra.py are shared and not edited.
Importing this module registers AI92 in the CAFM series tables at runtime, adds the AI pronunciation
rules, and provides build_ai92(): the CAFM build plus, for illustrative scenarios, the legal note in the
YouTube description and an on-screen scenario banner on every content slide.
Source of truth: the scaitechs.com Insights group "Maximo Application Suite 9.2 and AI".
"""
import os
import series
import series_cafm_extra as cx

CODE = "AI92"
cx.SERIES[CODE] = {"label": "Maximo Application Suite 9.2 and AI", "count": 7, "presenter": "auto", "folder": "ai92"}
cx.TITLES[CODE] = {
    1: "The Agentic Maximo Assistant in Maximo Application Suite 9.2",
    2: "Connecting External AI Agents Through the Maximo MCP Server",
    3: "Scenario: A Governed AI Agent Pilot at a Transport Operator",
    4: "Maximo Condition Insight and the Maximo AI Service Explained",
    5: "Scenario: Getting Maximo 7.6 Pump Data Ready for Condition Insight",
    6: "Reliability Strategies 9.2: Location Strategies and Job Plans",
    7: "Scenario: Location Strategies and PM Rationalisation for a Healthcare Estate",
}

PRE = [
    (r"\bMCP\b", '<sub alias="M C P">MCP</sub>'),
    (r"\bwatsonx\.ai\b", '<sub alias="watson X dot A I">watsonx.ai</sub>'),
    (r"\bwatsonx\b", '<sub alias="watson X">watsonx</sub>'),
    (r"\bOSLC\b", '<sub alias="O S L C">OSLC</sub>'),
    (r"\bFMEAs\b", '<sub alias="F M E Ays">FMEAs</sub>'),
    (r"\bFMEA\b", '<sub alias="F M E A">FMEA</sub>'),
    (r"\bAPM\b", '<sub alias="A P M">APM</sub>'),
    (r"\bGranite\b", '<phoneme alphabet="ipa" ph="ˈɡrænɪt">Granite</phoneme>'),
    (r"\bAHU\b", '<sub alias="A H U">AHU</sub>'),
    (r"\bLTHW\b", '<sub alias="L T H W">LTHW</sub>'),
    (r"\bLV\b", '<sub alias="L V">LV</sub>'),
    (r"\bWAPPR\b", '<sub alias="waiting for approval">WAPPR</sub>'),
    (r"\bAPPR\b", '<sub alias="approved">APPR</sub>'),
    (r"\bAI\b", '<sub alias="A I">AI</sub>'),
]
if not getattr(series, "_ai92_extended", False):
    series.SUBS[:0] = PRE
    series._ai92_extended = True

BANNER = "Illustrative scenario: synthetic example for teaching"
LEGAL = ("Legal note: this scenario is entirely fictional. The organisations, people, sites, figures and events in it are invented for "
         "teaching and simulation. They are not based on, and do not refer to, any real organisation, client, engagement or incident, "
         "and any resemblance to a real case is coincidental. Where the scenario mentions real products, standards or regulations, "
         "that information comes only from publicly available sources, which are named on the related article page.")
LEGAL_SPOKEN = ("A reminder: this scenario is entirely fictional, invented for teaching and simulation. It is not based on, and does not refer to, "
                "any real organisation, client, engagement or incident, and any resemblance to a real case is coincidental. "
                "Real products, standards and regulations mentioned come only from publicly available sources, named on the related article page.")


def cards(heading, items, cols=None, **k):
    v = {"kind": "cards", "heading": heading, "items": [dict(zip(("t", "b", "at", "s"), it)) for it in items]}
    for it in v["items"]:
        for key in ("b", "at", "s"):
            if it.get(key) in (None, ""): it.pop(key, None)
    if cols: v["cols"] = cols
    v.update(k)
    return v


def _banner(v):
    if v.get("kind") in ("cards", "window"):
        v["note"] = BANNER
    for sub in v.get("scenes", []):
        _banner(sub)


def build_ai92(here, ep, scenario=False):
    if scenario:
        for s in ep["sections"]:
            _banner(s["visual"])
        end = ep["sections"][-1]
        if LEGAL_SPOKEN not in end["narration"]:
            end["narration"] = LEGAL_SPOKEN + " " + end["narration"]
    res = cx.build_cafm(here, ep)
    if scenario:
        p = os.path.join(here, "youtube_description.txt")
        t = open(p, encoding="utf-8").read().replace("All examples are synthetic.\n", "Illustrative scenario. " + LEGAL + "\n")
        open(p, "w", encoding="utf-8").write(t)
    return res
