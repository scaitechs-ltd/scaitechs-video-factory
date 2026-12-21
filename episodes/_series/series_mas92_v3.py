"""Remake v3 (21 Dec 2026) of "Moving to Maximo Application Suite 9.2": helpers on top of series.py + series_mas92_extra.py.

What this module adds (series.py and series_mas92_extra.py are not edited):
  - PRESENTER: the Solution Architecture section's presenter name and voice from ONE file,
    episodes/_series/presenter_solution_architecture.json. Narration and on-screen text carry the token
    {PRESENTER_NAME}; build_v3() resolves it and writes episode.json "presenter": "gemini:<VOICE>" for tools/tts.py.
  - written(): spoken script forms -> written caption forms ("D B two" -> DB2, "sequel server" -> SQL SERVER,
    "Sky Tecks" -> SCAITECHS, "Open Shift" -> OpenShift, "nine point two" -> 9.2 ...). Captions come from the
    narration column, the voice from SSML, so extra SSML rules below turn the written forms back into the spoken ones.
  - a "code" layout (illustrative code panel in a generic window) and colours for card items.
  - build_v3(): resolves tokens, calls series.build(), then completes episode.json (engine, voice, theme, flags).
"""
import json, os, re

import series
import series_mas92_extra  # noqa: F401  (series label + MAS92 pronunciation rules)

HERE = os.path.dirname(os.path.abspath(__file__))
CONFIG = os.path.join(HERE, "presenter_solution_architecture.json")
TOKEN = "{PRESENTER_NAME}"


def presenter():
    return json.load(open(CONFIG, encoding="utf-8"))


# ---------------------------------------------------------------- spoken -> written (captions)
_N = {"zero": 0, "nought": 0, "one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8,
      "nine": 9, "ten": 10, "eleven": 11, "twelve": 12, "thirteen": 13, "fourteen": 14, "fifteen": 15, "sixteen": 16,
      "seventeen": 17, "eighteen": 18, "nineteen": 19, "twenty": 20, "twenty-five": 25, "thirty": 30}
_NUM = r"(?:" + "|".join(sorted(_N, key=len, reverse=True)) + r")"
_VER = re.compile(r"(?i)\b(" + _NUM + r")((?: point " + _NUM + r")+)\b")
_PRODUCT_BEFORE = re.compile(r"(?i)(Suite|Manage|Maximo|version|release|Java|DB2|OpenShift|SERVER|ORACLE|Liberty|RHEL|EUS)\s*$")

WRITTEN = [
    (r"\bSky Tecks\b", "SCAITECHS"),
    (r"\bD B two U\b", "DB2U"),
    (r"\bD B two\b", "DB2"),
    (r"\bD B As\b", "DBAs"),
    (r"\bD B A\b", "DBA"),
    (r"\bE C two\b", "EC2"),
    (r"\bS three\b", "S3"),
    (r"\bG P three\b", "gp3"),
    (r"\bR six I\b", "r6i"),
    (r"\bV C P U\b", "vCPU"),
    (r"\bA W S D M S\b", "AWS DMS"),
    (r"\bS P C R\b", "SPCR"),
    (r"\bH A D R\b", "HADR"),
    (r"\bJ D B C\b", "JDBC"),
    (r"\bR D S\b", "RDS"),
    (r"\bA W S\b", "AWS"),
    (r"\bE F S\b", "EFS"),
    (r"\bE B S\b", "EBS"),
    (r"\bV P C\b", "VPC"),
    (r"\bD N S\b", "DNS"),
    (r"\boverlay I P\b", "overlay IP"),
    (r"\b[Ss]equel [Ss]erver\b", "SQL SERVER"),
    (r"\bSQL Server\b", "SQL SERVER"),
    (r"\bOracle\b", "ORACLE"),
    (r"\bOpen Shift\b", "OpenShift"),
    (r"\bRosa\b", "ROSA"),
]


def _ver(m, text):
    parts = [m.group(1)] + re.findall(r"point (\w+(?:-\w+)?)", m.group(2))
    before = text[:m.start()]
    if len(parts) < 3 and not _PRODUCT_BEFORE.search(before):
        return m.group(0)
    return ".".join(str(_N[p.lower()]) for p in parts)


def written(spoken):
    t = spoken
    for pat, rep in WRITTEN:
        t = re.sub(pat, rep, t)
    out, last = [], 0
    for m in _VER.finditer(t):
        out.append(t[last:m.start()]); out.append(_ver(m, t)); last = m.end()
    out.append(t[last:])
    return "".join(out)


# ---------------------------------------------------------------- extra SSML rules for the written forms
PRE_V3 = [
    (r"\bDB2U\b", '<sub alias="D B 2 U">DB2U</sub>'),
    (r"\bSQL SERVER\b", '<sub alias="sequel server">SQL SERVER</sub>'),
    (r"\bORACLE\b", '<sub alias="Oracle">ORACLE</sub>'),
    (r"\bAWS DMS\b", '<say-as interpret-as="characters">AWS</say-as> <say-as interpret-as="characters">DMS</say-as>'),
    (r"\br6i\b", '<sub alias="R 6 I">r6i</sub>'),
    (r"\bvCPU\b", '<sub alias="V C P U">vCPU</sub>'),
]
if not getattr(series, "_mas92_v3", False):
    series.SUBS[:0] = PRE_V3
    for w in ["EFS", "EBS", "VPC", "DBA"]:
        if w not in series.LETTERS:
            series.LETTERS.append(w)
    series._mas92_v3 = True


# ---------------------------------------------------------------- code panel layout
def v_code(sid, v):
    lines = v["code"].rstrip("\n").split("\n")[:14]
    n = len(lines); size = 30 if n <= 8 else 25 if n <= 11 else 21
    els = [{"id": "win", "type": "window", "x": 40, "y": 24, "w": series.PW - 80, "h": series.PH - 96,
            "title": v.get("heading", "Illustrative")}]
    y = 110
    for k, ln in enumerate(lines):
        els.append(series.text(f"l{k}", 90, y, re.sub(r"^ +", lambda m: "\u00a0" * len(m.group(0)), ln.replace("\t", "    ")) or " ", size, "Regular", "#0B2361"))
        y += round(size * 1.55)
    els.append(series.text("label", 50, series.PH - 52, v.get("label", "Illustrative, confirm for your release"), 22, "SemiBold", "#B4500A"))
    return els, [], None


series.LAYOUTS["code"] = v_code


# ---------------------------------------------------------------- build
def _resolve(o, name):
    if isinstance(o, str):
        return o.replace(TOKEN, name)
    if isinstance(o, list):
        return [_resolve(x, name) for x in o]
    if isinstance(o, dict):
        return {k: _resolve(x, name) for k, x in o.items()}
    return o


def build_v3(here, ep, flags=None):
    cfg = presenter()
    name = cfg["PRESENTER_NAME"]
    ep = _resolve(ep, name)
    res = series.build(here, ep)
    p = os.path.join(here, "episode.json")
    e = json.load(open(p, encoding="utf-8"))
    e.update({"engine": "gemini", "presenter": f"gemini:{cfg['VOICE']}", "theme": "maximo", "max_seconds": 900,
              "presenter_name": name, "brand_say": "Sky Tecks", "presenter_config": "episodes/_series/presenter_solution_architecture.json",
              "presenter_status": {"name": cfg.get("PRESENTER_NAME_STATUS"), "voice": cfg.get("VOICE_STATUS")},
              "sources": ep.get("sources", {}),
              # 21 Dec 2026: narrated only by the shared Gemini queue (.github/workflows/narration_queue.yml), never by
              # tts.yml (which falls back to Kokoro when the free quota runs out)
              "gemini_strict": True, "narration_locked": True, "narrated_by": "narration_queue.yml"})
    if flags:
        e.update(flags)
    json.dump(e, open(p, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    return res
