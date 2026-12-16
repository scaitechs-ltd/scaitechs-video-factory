"""Series "BIRT Reporting in Maximo Application Suite 9.2" (BIRT, 7 episodes), 14 December 2026.

Additive only: series.py, series_mas92_extra.py and series_cafm_extra.py are shared and not edited.
Importing this module registers BIRT in the CAFM series tables at runtime and adds the reporting
pronunciation rules (English way: BIRT said "burt", SQL, XML, CPU and JDBC letter by letter, REST as a word).
build_birt() is the CAFM build. Area theme: maximo (tools/themes.json).
Source of truth: the scaitechs.com Insights group "BIRT Reporting in Maximo Application Suite 9.2".
"""
import series
import series_cafm_extra as cx

CODE = "BIRT"
cx.SERIES[CODE] = {"label": "BIRT Reporting in Maximo Application Suite 9.2", "count": 7, "presenter": "auto", "folder": "birt"}
cx.TITLES[CODE] = {
    1: "Hands-On BIRT Migration from Maximo 7.6 to Maximo Application Suite 9.2",
    2: "A SQL Dialect Cookbook for BIRT Data Sets: Oracle and SQL Server to IBM Db2",
    3: "Measuring and Tuning BIRT Report Performance in Maximo Application Suite 9.2",
    4: "Extending Maximo Reporting with Microsoft Power BI",
    5: "Moving BIRT Reports to SSRS and Power BI Paginated Reports",
    6: "Reverse Engineering Scripted BIRT Data Sets into SQL",
    7: "From Maximo Start Centers to Power BI Dashboards",
}

# Rules placed before the shared ones. SQL, XML, CPU and JDBC are already spelled letter by letter by the shared
# LETTERS lists (series.py, series_mas92_extra.py); "SQL Server" stays "sequel server" as in the shared rules.
PRE = [
    (r"\bREPORTUSAGELOG\b", '<sub alias="report usage log">REPORTUSAGELOG</sub>'),
    (r"\bREPORTSCHEDULE\b", '<sub alias="report schedule">REPORTSCHEDULE</sub>'),
    (r"\bReportImport\b", '<sub alias="report import">ReportImport</sub>'),
    (r"\.?\brptdesign\b", '<sub alias="R P T design">rptdesign</sub>'),
    (r"\b4\.21\b", '<sub alias="4 point 2 1">4.21</sub>'),
    (r"\bBIRT\b", '<sub alias="burt">BIRT</sub>'),
    (r"\bDb2\b", '<sub alias="D B 2">Db2</sub>'),
    (r"\bSSRS\b", '<sub alias="S S R S">SSRS</sub>'),
    (r"\bPDFs\b", '<sub alias="P D Fs">PDFs</sub>'),
    (r"\bPDF\b", '<sub alias="P D F">PDF</sub>'),
    (r"\bXML\b", '<sub alias="X M L">XML</sub>'),
    (r"\bCPU\b", '<sub alias="C P U">CPU</sub>'),
    (r"\bJDBC\b", '<sub alias="J D B C">JDBC</sub>'),
    (r"\bREST\b", '<sub alias="rest">REST</sub>'),
    (r"\bURL\b", '<sub alias="U R L">URL</sub>'),
    (r"\bAI\b", '<sub alias="A I">AI</sub>'),
]
EXTRA_LETTERS = ["SQL"]

if not getattr(series, "_birt_extended", False):
    series.SUBS[:0] = PRE
    for w in EXTRA_LETTERS:
        if w not in series.LETTERS:
            series.LETTERS.append(w)
    series._birt_extended = True


def cards(heading, items, cols=None, **k):
    """items: (title, body, anchor phrase, style) tuples; empty fields are dropped."""
    v = {"kind": "cards", "heading": heading, "items": [dict(zip(("t", "b", "at", "s"), it)) for it in items]}
    for it in v["items"]:
        for key in ("b", "at", "s"):
            if it.get(key) in (None, ""): it.pop(key, None)
    if cols: v["cols"] = cols
    v.update(k)
    return v


def build_birt(here, ep):
    return cx.build_cafm(here, ep)
