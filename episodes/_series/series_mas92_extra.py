"""Extensions for the series "Moving to Maximo Application Suite 9.2" (Episodes 0 to 9).

series.py is shared with the earlier series and is not edited. Importing this module:
  - sets the series label written into spec.json;
  - prepends/appends extra SSML pronunciation rules to series.SUBS and series.LETTERS;
  - provides helpers for the house-style title section and end card.
"""
import series

SERIES_LABEL = "Moving to Maximo Application Suite 9.2"
series.SERIES = SERIES_LABEL

TITLES = {
    0: "Moving to Maximo Application Suite 9.2: The Series in Under 4 Minutes",
    1: "Moving Maximo 7.6 from Oracle to DB2 on Azure",
    2: "Migrating BIRT and Cognos Reports to Maximo Application Suite 9.2",
    3: "Maximo Application Suite 9.2 on OpenShift with DB2",
    4: "OpenShift, Azure and DB2 for Maximo Teams",
    5: "Choosing the Maximo Database on Azure",
    6: "Choosing the Maximo Database on AWS",
    7: "Choosing the Right Platform for Maximo Application Suite 9.2",
    8: "Sizing Maximo Application Suite 9.2 on Azure",
    9: "Sizing Maximo Application Suite 9.2 on AWS",
}
WORDS = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]
SUBTITLE = "SCAITECHS LTD · Data Analytics, Engineering and Solution Architecture"

# ---------------------------------------------------------------- pronunciation (applied before the shared rules)
PRE = [
    (r"\b(\d+)\.(\d+)\.(\d+)\.(\d+)\b", r'<sub alias="\1 point \2 point \3 point \4">\1.\2.\3.\4</sub>'),
    (r"\b(\d+)\.(\d+)\.(\d+)\b", r'<sub alias="\1 point \2 point \3">\1.\2.\3</sub>'),
    (r"Oracle Database@Azure", '<sub alias="Oracle Database at Azure">Oracle Database@Azure</sub>'),
    (r"\bSQL Server\b", '<sub alias="sequel server">SQL Server</sub>'),
    (r"\bPL/SQL\b", '<sub alias="P L sequel">PL/SQL</sub>'),
    (r"\bDb2u\b", '<sub alias="D B 2 U">Db2u</sub>'),
    (r"\bDb2\b", '<sub alias="D B 2">DB2</sub>'),
    (r"\bBIRT\b", '<sub alias="burt">BIRT</sub>'),
    (r"\bCognos\b", '<phoneme alphabet="ipa" ph="ˈkɒɡnɒs">Cognos</phoneme>'),
    (r"\bAzure\b", '<phoneme alphabet="ipa" ph="ˈæʒə">Azure</phoneme>'),
    (r"\bROSA\b", '<sub alias="Rosa">ROSA</sub>'),
    (r"\bIOPS\b", '<sub alias="eye ops">IOPS</sub>'),
    (r"\bvCPUs\b", '<sub alias="V C P Us">vCPUs</sub>'),
    (r"\bvCPU\b", '<sub alias="V C P U">vCPU</sub>'),
    (r"\bVMs\b", '<sub alias="V Ms">VMs</sub>'),
    (r"\bJVMs\b", '<sub alias="J V Ms">JVMs</sub>'),
    (r"\bDBAs\b", '<sub alias="D B As">DBAs</sub>'),
    (r"\bMongoDB\b", '<sub alias="Mongo D B">MongoDB</sub>'),
    (r"\bMAXSEQUENCE\b", '<sub alias="max sequence">MAXSEQUENCE</sub>'),
    (r"\bMAXATTRIBUTE\b", '<sub alias="max attribute">MAXATTRIBUTE</sub>'),
    (r"\bMAXOBJECT\b", '<sub alias="max object">MAXOBJECT</sub>'),
    (r"\bMAXSESSION\b", '<sub alias="max session">MAXSESSION</sub>'),
    (r"\bRUNSTATS\b", '<sub alias="run stats">RUNSTATS</sub>'),
    (r"\bROWNUM\b", '<sub alias="row num">ROWNUM</sub>'),
    (r"\bSYSDATE\b", '<sub alias="sys date">SYSDATE</sub>'),
    (r"\bDECODE\b", '<sub alias="decode">DECODE</sub>'),
    (r"\bCOALESCE\b", '<sub alias="coalesce">COALESCE</sub>'),
    (r"\bmaxinst\b", '<sub alias="max inst">maxinst</sub>'),
    (r"\bmust-gather\b", '<sub alias="must gather">must-gather</sub>'),
    (r"\boc\b", '<say-as interpret-as="characters">oc</say-as>'),
    (r"(?<![\w/])/(\d+)\b", r'<sub alias="slash \1">/\1</sub>'),
    (r"\bANSI\b", '<sub alias="an-see">ANSI</sub>'),
    (r"\bAnsible\b", '<phoneme alphabet="ipa" ph="ˈænsɪbəl">Ansible</phoneme>'),
    (r"\b[Rr]outers\b", r'<phoneme alphabet="ipa" ph="ˈruːtəz">\g<0></phoneme>'),
    (r"\b[Rr]outer\b", r'<phoneme alphabet="ipa" ph="ˈruːtə">\g<0></phoneme>'),
    (r"\bNULL\b", '<sub alias="null">NULL</sub>'),
    (r"\bSAML\b", '<sub alias="sam-ell">SAML</sub>'),
    (r"\bCASE\b", '<sub alias="case">CASE</sub>'),
    (r"\bFETCH FIRST\b", '<sub alias="fetch first">FETCH FIRST</sub>'),
    (r"\bREST\b", '<sub alias="rest">REST</sub>'),
    (r"\b(m|r)(6)(i)\b(?!\.)", r'<sub alias="\1 \2 \3">\1\2\3</sub>'),
    (r"\bui\b", '<sub alias="U I">ui</sub>'),
    (r"\bI/O\b", '<sub alias="I O">I/O</sub>'),
    (r"\bmas\b", '<sub alias="M A S">mas</sub>'),
    (r"\bmea\b", '<sub alias="M E A">mea</sub>'),
    (r"\bstandalonejms\b", '<sub alias="stand-alone J M S">standalonejms</sub>'),
    (r"\bMachineSet\b", '<sub alias="machine set">MachineSet</sub>'),
    (r"\bMachineSets\b", '<sub alias="machine sets">MachineSets</sub>'),
    (r"\bQBR\b", '<say-as interpret-as="characters">QBR</say-as>'),
    (r"\bS3\b", '<sub alias="S 3">S3</sub>'),
    (r"\bEC2\b", '<sub alias="E C 2">EC2</sub>'),
    (r"\bgp3\b", '<sub alias="G P 3">gp3</sub>'),
    (r"\bdb\.(r)(\d)(i)\.(\d+)xlarge\b", r'<sub alias="D B, R \2 I, \4 X large">db.\1\2\3.\4xlarge</sub>'),
    (r"\b(m|r|c)(\d)(i|a)\.(\d+)xlarge\b", r'<sub alias="\1 \2 \3, \4 X large">\1\2\3.\4xlarge</sub>'),
    (r"\bStandard_D(\d+)s_v5\b", r'<sub alias="Standard D \1 S, version 5">Standard_D\1s_v5</sub>'),
    (r"\bParquet\b", '<sub alias="par kay">Parquet</sub>'),
    (r"\bIceberg\b", '<sub alias="iceberg">Iceberg</sub>'),
    (r"\bAthena\b", '<phoneme alphabet="ipa" ph="əˈθiːnə">Athena</phoneme>'),
    (r"\bOpenJ9\b", '<sub alias="Open J 9">OpenJ9</sub>'),
    (r"\bXmx\b", '<sub alias="X M X">Xmx</sub>'),
    (r"\bT-shirt\b", '<sub alias="tee shirt">T-shirt</sub>'),
    (r"\bXS\b", '<sub alias="extra small">XS</sub>'),
    (r"\bXL\b", '<sub alias="extra large">XL</sub>'),
    (r"\.rptdesign\b", '<sub alias="R P T design">.rptdesign</sub>'),
]
# v2 remake additions (20 Dec 2026): capitalised house-style spellings and Maximo object names; existing rules unchanged.
PRE_V2 = [
    (r"\bAWS\b", '<sub alias="A W S">AWS</sub>'),
    (r"\bDB2U\b", '<sub alias="D B 2 U">DB2U</sub>'),
    (r"\bORACLE Database@Azure\b", '<sub alias="Oracle Database at Azure">ORACLE Database@Azure</sub>'),
    (r"\bPostgreSQL\b", '<sub alias="post gress Q L">PostgreSQL</sub>'),
    (r"\bio2\b", '<sub alias="I O 2">io2</sub>'),
    (r"\bSystemOut\b", '<sub alias="system out">SystemOut</sub>'),
    (r"\bH([1-5])\b", r'<sub alias="H \1">H\1</sub>'),
    (r"\bAzure SQL\b", '<sub alias="Azure sequel">Azure SQL</sub>'),
    (r"\bSQL database\b", '<sub alias="sequel database">SQL database</sub>'),
    (r"\bSQL SERVER\b", '<sub alias="sequel server">SQL SERVER</sub>'),
    (r"\bORACLE\b", '<sub alias="Oracle">ORACLE</sub>'),
    (r"\bDB2\b", '<sub alias="D B 2">DB2</sub>'),
    (r"\b[Gg]o-Live\b", r'<phoneme alphabet="ipa" ph="ˌɡəʊ ˈlaɪv">\g<0></phoneme>'),
    (r"\bKPIMAIN\b", '<sub alias="K P I main">KPIMAIN</sub>'),
    (r"\bMAXRELATIONSHIP\b", '<sub alias="max relationship">MAXRELATIONSHIP</sub>'),
    (r"\bMAXPROPVALUE\b", '<sub alias="max prop value">MAXPROPVALUE</sub>'),
    (r"\bLOCANCESTOR\b", '<sub alias="loc ancestor">LOCANCESTOR</sub>'),
    (r"\bASSETANCESTOR\b", '<sub alias="asset ancestor">ASSETANCESTOR</sub>'),
    (r"\bLOCKTIMEOUT\b", '<sub alias="lock timeout">LOCKTIMEOUT</sub>'),
    (r"\bAUTOSCRIPT\b", '<sub alias="auto script">AUTOSCRIPT</sub>'),
    (r"\bREPORTDESIGN\b", '<sub alias="report design">REPORTDESIGN</sub>'),
    (r"\bCONNECT BY\b", '<sub alias="connect by">CONNECT BY</sub>'),
    (r"\bVARCHAR_FORMAT\b", '<sub alias="varchar format">VARCHAR_FORMAT</sub>'),
    (r"\bTO_CHAR\b", '<sub alias="to char">TO_CHAR</sub>'),
    (r"\bmxe\.db\b", '<sub alias="M X E dot D B">mxe.db</sub>'),
    (r"\bISNULL\b", '<sub alias="is null">ISNULL</sub>'),
    (r"\bGETDATE\b", '<sub alias="get date">GETDATE</sub>'),
    (r"\bINSTR\b", '<sub alias="in string">INSTR</sub>'),
    (r"\bCHARINDEX\b", '<sub alias="char index">CHARINDEX</sub>'),
    (r"\bLOCATE\b", '<sub alias="locate">LOCATE</sub>'),
    (r"\bUPPER\b", '<sub alias="upper">UPPER</sub>'),
    (r"\bVARCHAR2\b", '<sub alias="varchar two">VARCHAR2</sub>'),
    (r"\bT-SQL\b", '<sub alias="T sequel">T-SQL</sub>'),
    (r"\bCTEs?\b", r'<say-as interpret-as="characters">\g<0></say-as>'),
    (r"\bDAYS\b", '<sub alias="days">DAYS</sub>'),
    (r"\bTOP\b", '<sub alias="top">TOP</sub>'),
]
POST = [  # generic version numbers last, after every specific rule
    (r"\b(\d+)\.(\d+)\b", r'<sub alias="\1 point \2">\1.\2</sub>'),
]
EXTRA_LETTERS = ["EBS", "EFS", "VPC", "IoT", "AWS", "RDS", "ARO", "SPCR", "HADR", "RWO", "RWX", "CPU", "TCO", "DBA", "VM", "RPO", "RTO", "DR", "HA",
                 "NFS", "CSI", "DMS", "ETL", "SLS", "EUS", "SQL", "UTC", "NVL", "JVM", "EAR", "SSD", "LDAP", "VMM", "SIB",
                 "OOTB", "DDL", "SMB", "JDBC", "BI", "DB", "SLOs", "SLO", "HCP", "AZ", "LUW", "ODF", "GB", "SaaS"]

_done = getattr(series, "_mas92_extended", False)
if not _done:
    series.SUBS[:0] = [p for p in PRE_V2 + PRE if p is not None]
    series.SUBS.extend(POST)
    for w in EXTRA_LETTERS:
        if w not in series.LETTERS:
            series.LETTERS.append(w)
    series._mas92_extended = True


# ---------------------------------------------------------------- section helpers
def ep_meta(n, source, version="1.1", narration=None):
    return {"name": f"MAS92_Ep{n:02d}_v{version}", "narration": f"MAS92_Ep{n:02d}_Narration_v{narration or version}", "version": version,
            "date": "11 December 2026", "title": TITLES[n],
            "series_line": f"{SERIES_LABEL}, Episode {n}.", "source": source, "hold": 20.0}


def title_sec(n):
    if n == 0:
        nar = "Moving to Maximo Application Suite 9.2: the series in under four minutes."
        kick = f"{SERIES_LABEL} · Episode 0: Series Introduction"
    else:
        nar = f"Moving to Maximo Application Suite 9.2, episode {WORDS[n]}: {TITLES[n]}."
        kick = f"{SERIES_LABEL} · Episode {n}"
    return {"id": "00", "chapter": "Title", "narration": nar,
            "visual": {"kind": "title", "kicker": kick, "title": TITLES[n], "subtitle": SUBTITLE},
            "notes": "Title card (house style): series and episode number, title, company. Narrator reads SCAITECHS, then the title."}


def end_sec(sid, n, narration, title=None):
    nxt = f"Episode {n + 1}: {TITLES[n + 1]}" if n < 9 else "Watch the whole series in the playlist, from Episode 0"
    sub = "Read the full guides at www.scaitechs.com/guides" if n == 0 else "Read the full guide at www.scaitechs.com/guides"
    return {"id": sid, "chapter": "Next", "narration": narration,
            "visual": {"kind": "end", "title": title or TITLES[n], "subtitle": sub, "next": nxt},
            "notes": "End card (renderer v3): title, guide link, 'Next in this series', author block with LinkedIn, website, email and phone. Right and lower areas clear for YouTube end-screen elements; 20 s hold follows."}


def fits_visual(focus, band_t, band_b, a1, a2, a3, aband):
    """'Where this episode fits' architecture strip, after the guides' Figure 1. focus: 0, 1, 2 or None (whole journey)."""
    nodes = [
        {"t": "On-premises Maximo 7.6", "b": "WebSphere servers · Oracle, SQL Server or DB2 · BIRT and Cognos · MIF · customisations", "at": a1},
        {"t": "Migration path", "b": "Choose database and hosting · upgrade or data move · reports · rebuild · size and test", "at": a2},
        {"t": "Maximo Application Suite 9.2", "b": "Red Hat OpenShift on Azure or AWS · Suite Core · Manage server bundles · Db2u or external database", "at": a3},
    ]
    for k, nd in enumerate(nodes):
        nd["s"] = "blue" if focus == k or focus is None else None
        if nd["s"] is None:
            del nd["s"]
    return {"kind": "flow", "heading": "Where this episode fits", "nodes": nodes,
            "band": {"t": band_t, "b": band_b, "s": "navy", "at": aband}}


DISCLAIMER = ("This video is general information, not professional advice. "
              "Always confirm details with the vendor's official documentation.")


def add_disclaimer(ep):
    """Spoken disclaimer at the end of the last content section, before the end card (v1.1)."""
    sec = ep["sections"][-2]
    if DISCLAIMER not in sec["narration"]:
        sec["narration"] = sec["narration"].rstrip() + " " + DISCLAIMER
    return ep
