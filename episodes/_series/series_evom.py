"""Series "IBM Maximo 7.6 to MRI Evolution Migration Guide" (EVOM, 7 episodes), 13 December 2026.

Additive only: shared builders are not edited. Importing this module registers EVOM in the CAFM series tables
at runtime, adds a few pronunciation rules, and provides build_evom(): the CAFM build plus the MRI area theme
(dark green) written into episode.json. Source of truth: the scaitechs.com Insights guide
"IBM Maximo 7.6 to MRI Evolution Migration Guide" (seven articles, group "Maximo to MRI Evolution").
"""
import json, os
import series
import series_cafm_extra as cx

CODE = "EVOM"
cx.SERIES[CODE] = {"label": "IBM Maximo 7.6 to MRI Evolution Migration Guide", "count": 7, "presenter": "auto", "folder": "evom"}
cx.TITLES[CODE] = {
    1: "Series Overview: Why This Migration Is Different",
    2: "Scope, Business Criteria and the Exclusion Register",
    3: "Object Mapping and Load Order",
    4: "Architecture, ETL Options, Costs and Risks",
    5: "Reconciliation Framework and Checks",
    6: "Issues, Pitfalls and Lessons Learned",
    7: "Archiving the Data Left Behind and Retiring IBM Maximo 7.6",
}
URLS = {
    1: "insights-maximo-to-mri-evolution-guide-00-overview",
    2: "insights-maximo-to-mri-evolution-guide-01-scope-exclusions",
    3: "insights-maximo-to-mri-evolution-guide-02-mapping-load-order",
    4: "insights-maximo-to-mri-evolution-guide-03-architecture-costs",
    5: "insights-maximo-to-mri-evolution-guide-04-reconciliation",
    6: "insights-maximo-to-mri-evolution-guide-05-pitfalls-lessons",
    7: "insights-maximo-to-mri-evolution-guide-06-archiving-retiring-maximo",
}
PRE = [
    (r"\bETL\b", '<sub alias="E T L">ETL</sub>'),
    (r"\bSSIS\b", '<sub alias="S S I S">SSIS</sub>'),
    (r"\bCSV\b", '<sub alias="C S V">CSV</sub>'),
    (r"\bG-Cloud\b", '<sub alias="G Cloud">G-Cloud</sub>'),
    (r"\bUTF-8\b", '<sub alias="U T F eight">UTF-8</sub>'),
    (r"\bE1\b", '<sub alias="E one">E1</sub>'), (r"\bE2\b", '<sub alias="E two">E2</sub>'),
    (r"\bE3\b", '<sub alias="E three">E3</sub>'), (r"\bE4\b", '<sub alias="E four">E4</sub>'),
    (r"\bE5\b", '<sub alias="E five">E5</sub>'),
]
if not getattr(series, "_evom_extended", False):
    series.SUBS[:0] = PRE
    series._evom_extended = True


def cards(heading, items, cols=None, **k):
    v = {"kind": "cards", "heading": heading, "items": [dict(zip(("t", "b", "at", "s"), it)) for it in items]}
    for it in v["items"]:
        for key in ("b", "at", "s"):
            if it.get(key) in (None, ""): it.pop(key, None)
    if cols: v["cols"] = cols
    v.update(k)
    return v


def meta(n, summary):
    ep = cx.ep_meta(CODE, n, f"scaitechs.com Insights guide 'IBM Maximo 7.6 to MRI Evolution Migration Guide', article {n} of 7", version="1.0")
    ep["date"] = "13 December 2026"
    ep["summary"] = summary
    ep["article_url"] = "https://www.scaitechs.com/" + URLS[n]
    ep["tags"] = "#IBMMaximo #MRIEvolution #CAFM #DataMigration #FacilitiesManagement #AssetManagement"
    return ep


def build_evom(here, ep):
    res = cx.build_cafm(here, ep)
    p = os.path.join(here, "episode.json")
    j = json.load(open(p)); j["theme"] = "mri"
    json.dump(j, open(p, "w"), indent=1)
    return res
