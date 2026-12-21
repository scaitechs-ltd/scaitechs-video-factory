#!/usr/bin/env python3
"""Area 2 importer (21 Dec 2026): approved scripts + scene plans v3.1 + publish sheets -> episodes/<folder>/content.json.

Source files are the FINAL versions listed in the Drive index INDEX_PeerReview_Mark_INT_EVOM_NT_v1.0 (ACADEMY_DAY_RUN_21Dec_v1),
downloaded to a local folder (not committed: they carry internal review notes). Usage:
    python3 tools/area2_import.py <source_dir>            # all episodes in MAP
    python3 tools/area2_import.py <source_dir> NT02 NT18  # some
The source folder holds <CODE>_Script.md, <CODE>_SceneCues.md and <CODE>_Publish.md per episode.

What it does, without changing a spoken word:
  - narration = the scene plan's spoken turns (narrator, presenter, challengers) in order, checked word for word against
    the approved script (the run fails on any difference);
  - the presenter's spoken self-introduction becomes the token {{PRESENTER_SELF_INTRO}} (episodes/_series/presenter_area2.json);
  - captions get the written forms (DB2, ORACLE, SQL SERVER, SCAITECHS, MRI, version numbers ...) through the script's own
    pronunciation table plus house rules; each converted span is stored as [[written|spoken]] so the voice still reads the
    approved spoken words (SSML <sub alias>);
  - visuals: each scene cue becomes a factory layout (cards, flow, check, window) anchored to the narration phrase that
    follows it; build steps reveal items on their phrase; photo, B-roll and chapter-wipe cues are covered by the chapter bar
    (no stock-asset step in the factory yet);
  - YouTube title and description come from the publish sheet;
  - owner-approved narration cuts (episodes/<folder>/source/cut_list_*.md, lines "- CUT <chapter> | <text>") are removed
    word for word from both the script and the scene plan before the check, with the cues that existed only for them.
Each episode's make_spec.py (episodes/_series/series_area2.py) then writes script.md, ssml/, spec.json and the rest.
"""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INT = "Maximo Application Suite 9 Integration"
EVOM = "Maximo 7.6.1.2 to MRI Evolution Migration"
# code -> (folder, script, scene plan, publish sheet, series label (None = from the scene plan), internal name)
MAP = {
    "Episode00": ("a2_int_ep00", "INT_Ep00_Script_v2.1.md", "Episode00_SceneCues_v3.1.md", "INT_Episode00_Publish_v1.2.md", INT, "INT_Ep00_v2.1"),
    "Video01": ("a2_int_video01", "INT_Video01_Script_v2.1.md", "Video01_SceneCues_v3.1.md", "INT_Video01_Publish_v1.2.md", INT, "INT_Video01_v2.1"),
    "Episode02": ("a2_int_ep02", "INT_Ep02_Script_v2.1.md", "Episode02_SceneCues_v3.1.md", "INT_Episode02_Publish_v1.2.md", INT, "INT_Ep02_v2.1"),
    "Episode03": ("a2_int_ep03", "INT_Ep03_Script_v2.1.md", "Episode03_SceneCues_v3.1.md", "INT_Episode03_Publish_v1.2.md", INT, "INT_Ep03_v2.1"),
    "Episode04": ("a2_int_ep04", "INT_Ep04_Script_v2.1.md", "Episode04_SceneCues_v3.1.md", "INT_Episode04_Publish_v1.2.md", INT, "INT_Ep04_v2.1"),
    "Episode05": ("a2_int_ep05", "INT_Ep05_Script_v2.1.md", "Episode05_SceneCues_v3.1.md", "INT_Episode05_Publish_v1.3.md", INT, "INT_Ep05_v2.1"),
    **{f"EVOM_Ep0{n}": (f"a2_evom_ep0{n}", f"EVOM_Ep0{n}_Script_v2.1.md", f"EVOM_Ep0{n}_SceneCues_v3.1.md",
                         f"EVOM_Ep0{n}_Publish_v1.{3 if n == 6 else 2}.md", EVOM, f"EVOM_Ep0{n}_v2.1") for n in range(1, 8)},
    "NT01": ("a2_nt01", "NT01_Script_v1.0.md", "NT01_SceneCues_v3.1.md", "NT01_Publish_v1.1.md", None, "NT01_v1.0"),
    "NT02": ("a2_nt02", "NT02_TwoStep_SQLSERVER_to_ORACLE_to_MAS92_Script_v1.1.md", "NT02_SceneCues_v3.1.md", "NT02_Publish_v1.1.md", None, "NT02_v1.1"),
    "NT05": ("a2_nt05", "NT05_Java_vs_Automation_Scripts_Script_v1.1.md", "NT05_SceneCues_v3.1.md", "NT05_Publish_v1.1.md", None, "NT05_v1.1"),
    "NT06": ("a2_nt06", "NT06_Customisations_Through_Upgrades_Script_v1.1.md", "NT06_SceneCues_v3.1.md", "NT06_Publish_v1.1.md", None, "NT06_v1.1"),
    "NT09": ("a2_nt09", "NT09_Migrating_Workflows_Maximo7_to_MRI_Evolution_Script_v1.1.md", "NT09_SceneCues_v3.1.md", "NT09_Publish_v1.1.md", None, "NT09_v1.1"),
    "NT15": ("a2_nt15", "NT15_First_Meetings_to_Feasibility_Script_v1.1.md", "NT15_SceneCues_v3.1.md", "NT15_Publish_v1.1.md", None, "NT15_v1.1"),
    "NT16": ("a2_nt16", "NT16_Maximo_Master_Data_and_Metadata_Script_v1.1.md", "NT16_SceneCues_v3.1.md", "NT16_Publish_v1.1.md", None, "NT16_v1.1"),
    "NT17": ("a2_nt17", "NT17_Mobilisation_Toolkit_Script_v1.1.md", "NT17_SceneCues_v3.1.md", "NT17_Publish_v1.1.md", None, "NT17_v1.1"),
    "NT18": ("a2_nt18", "NT18_Loading_Maximo_Data_With_MxLoader_Script_v1.1.md", "NT18_SceneCues_v3.1.md", "NT18_Publish_v1.1.md", None, "NT18_v1.1"),
}

SPEAKER = re.compile(r"^\*\*(NARRATION|MARK|\[FRENCH CHALLENGER\]|\[SPANISH CHALLENGER\]):\*\*\s*(.*)$")
INTRO = "I'm Mark, an AI-generated presenter."
TOKEN = "{{PRESENTER_SELF_INTRO}}"


def norm(t):
    t = t.replace("\u2019", "'").replace("\u2018", "'").replace("\u201c", '"').replace("\u201d", '"')
    return re.sub(r"\s+", " ", t).strip()


# ---------------------------------------------------------------- scene plan
def split_cue(inner):
    parts, cur, q, i = [], "", False, 0
    while i < len(inner):
        c = inner[i]
        if c == '"': q = not q
        if not q and inner[i:i + 3] == " | ":
            parts.append(cur); cur = ""; i += 3; continue
        cur += c; i += 1
    parts.append(cur)
    kv = {}
    for p in parts[1:]:
        k, _, v = p.partition("=")
        v = v.strip()
        if len(v) >= 2 and v[0] == '"' and v[-1] == '"': v = v[1:-1]
        kv[k.strip()] = v
    return parts[0].strip(), kv


def parse_cues(path):
    title, chapters, cur, spk = None, [], None, None
    for raw in open(path, encoding="utf-8"):
        line = raw.rstrip("\n")
        if title is None and line.startswith("# "):
            title = line[2:].strip(); continue
        m = re.match(r"^## (\d+)\. (.+)$", line)
        if m:
            cur = {"n": int(m.group(1)), "title": m.group(2).strip(), "ev": []}; chapters.append(cur); spk = None; continue
        if line.startswith("## "):
            if cur is not None: break
            continue
        if cur is None: continue
        s = line.strip()
        if not s or s == "---": continue
        if s.startswith("[[") and s.endswith("]]"):
            head, kv = split_cue(s[2:-2])
            if head.startswith("+"):
                kv.update(split_cue("x | " + head[1:].strip())[1]); cur["ev"].append(("step", kv))
            else:
                typ, _, name = head.partition(" ")
                kv["_type"], kv["_name"] = typ, name.strip(); cur["ev"].append(("cue", kv))
            continue
        m = SPEAKER.match(s)
        if m:
            spk = m.group(1); s = m.group(2)
            if not s: continue
        if s.startswith("**"): continue
        cur["ev"].append(("text", spk or "NARRATION", s))
    return title, chapters


# ---------------------------------------------------------------- approved script (word-for-word check)
def parse_script(path):
    txt = open(path, encoding="utf-8").read()
    if re.search(r"^## 01 ", txt, re.M):          # R01 format (NT01): written forms + PRONUNCIATION table
        body = txt.split("\n## SHORT")[0]
        chs = {}
        for m in re.finditer(r"^## (\d\d) (.+?)\n(.*?)(?=^## |\Z)", body, re.S | re.M):
            words, take = [], False
            for line in m.group(3).splitlines():
                s = line.strip()
                if s.startswith("NARRATION:"): take = True; s = s[10:].strip()
                elif s.startswith("QUESTION:"): take = True; s = s[9:].strip()
                elif s.startswith("SCREEN:"): take = False; continue
                elif s.startswith(("HEADING:", "BAR:", "- ")): continue
                if take and s: words.append(s)
            chs[int(m.group(1))] = norm(" ".join(words))
        pron = {}
        tm = re.search(r"^## PRONUNCIATION\n(.*?)(?=^## |\Z)", txt, re.S | re.M)
        for line in (tm.group(1).splitlines() if tm else []):
            if "|" in line and not line.startswith("TERM"):
                a, b = [x.strip() for x in line.split("|", 1)]
                pron[a] = b
        return "written", chs, pron
    chs = {}
    for m in re.finditer(r"^## (\d+)\. (.+?)\n(.*?)(?=^## |\Z)", txt, re.S | re.M):
        words = [mm.group(2) for mm in (SPEAKER.match(l.strip()) for l in m.group(3).splitlines()) if mm]
        if words: chs[int(m.group(1))] = norm(" ".join(words))
    pron = []
    tm = re.search(r"^## Pronunciation.*?\n(.*?)(?=^## |\Z)", txt, re.S | re.M)
    for line in (tm.group(1).splitlines() if tm else []):
        c = [x.strip() for x in line.strip().strip("|").split("|")]
        if line.startswith("|") and len(c) >= 2 and not set(c[0]) <= set("-: ") and not c[0].startswith("Write"):
            pron.append((c[0], c[1]))
    return "spoken", chs, pron


# ---------------------------------------------------------------- approved cuts (episodes/<folder>/source/cut_list_*.md)
CUT = re.compile(r"^- CUT (\d+) \| (.+)$")


def load_cuts(folder):
    """{chapter: [text, ...]} from every cut list in the episode's source folder (owner-approved narration cuts)."""
    d = os.path.join(ROOT, "episodes", folder, "source"); cuts, files = {}, []
    if os.path.isdir(d):
        for f in sorted(os.listdir(d)):
            if f.startswith("cut_list") and f.endswith(".md"):
                files.append(f"source/{f}")
                for line in open(os.path.join(d, f), encoding="utf-8"):
                    m = CUT.match(line.strip())
                    if m: cuts.setdefault(int(m.group(1)), []).append(norm(m.group(2)))
    return cuts, files


def cut_text(text, cuts, where, problems):
    for c in cuts:
        n = text.count(c)
        if n != 1: problems.append(f"{where}: cut text found {n} times (must be once): {c[:60]!r}"); continue
        text = text.replace(c, " ", 1)
    return norm(text)


def cut_events(ev, cuts, where, problems):
    """Removes the cut passages from the scene plan's spoken turns; drops a build step whose next spoken turn is entirely
    cut, and a scene cue whose spoken turns (up to the next cue) are all cut: they existed only for the removed words."""
    spans, joined = [], ""
    for i, e in enumerate(ev):
        if e[0] == "text":
            t = norm(e[2]); joined += (" " if joined else ""); spans.append((i, len(joined), len(joined) + len(t))); joined += t
    gone = [False] * len(joined)
    for c in cuts:
        n = joined.count(c)
        if n != 1: problems.append(f"{where}: cut text found {n} times in the scene plan (must be once): {c[:60]!r}"); continue
        a = joined.find(c)
        for k in range(a, a + len(c)): gone[k] = True
    new_text, dropped = {}, set()
    for i, a, b in spans:
        t = norm("".join(ch for k, ch in enumerate(joined[a:b], a) if not gone[k]))
        if t: new_text[i] = t
        else: dropped.add(i)
    out = []
    for i, e in enumerate(ev):
        if e[0] == "text":
            if i in new_text: out.append(("text", e[1], new_text[i]))
            continue
        nxt = [j for j in range(i + 1, len(ev)) if ev[j][0] == "text"]
        if e[0] == "step" and nxt and nxt[0] in dropped: continue
        if e[0] == "cue":
            stop = next((j for j in range(i + 1, len(ev)) if ev[j][0] == "cue"), len(ev))
            mine = [j for j in nxt if j < stop]
            if mine and all(j in dropped for j in mine): continue
        out.append(e)
    return out


# ---------------------------------------------------------------- spoken -> written (captions)
NUM = {"zero": "0", "oh": "0", "one": "1", "two": "2", "three": "3", "four": "4", "five": "5", "six": "6", "seven": "7",
       "eight": "8", "nine": "9", "ten": "10", "eleven": "11", "twelve": "12"}
NW = "|".join(sorted(NUM, key=len, reverse=True))
NO_REVERSE = {"planned maintenance", "service level", "query table", "action table", "is null", "null", "rest", "yes or no",
              "user acceptance testing", "red, amber, green", "custom reason field", "work order priority", "preventive maintenance",
              "the secure a p i key property", "patch", "merge", "case", "go live", "as written", "kafka", "maximo application suite",
              "websphere liberty", "bruno portaluri", "waiting approval", "in progress", "complete", "closed", "cancelled",
              "racy", "racey", "query", "action", "jason", "jay-son", "two hundred", "p m", "oracle"}


def table_pairs(pron):
    out = []
    for write, say in pron:
        says = re.findall(r'"([^"]+)"', say)
        if not says: continue
        writes = re.split(r"\s*(?:,| / | to )\s*", write) if len(says) > 1 else [write]
        if len(writes) != len(says): continue
        for w, s in zip(writes, says):
            w, s = w.strip(), s.strip()
            if not w or s.lower() in NO_REVERSE or s.lower() == w.lower(): continue
            if w.endswith(".x"): continue           # spoken "seven point six point one" -> 7.6.1 by the version rule
            out.append((s, w))
    return out


def version(m):
    return ".".join(NUM.get(x.lower(), x) for x in m.group(0).split(" point "))


HOUSE = [
    (r"\bSky Tecks dot com\b", "scaitechs.com"), (r"\bSky Tecks\b", "SCAITECHS"),
    (r"\bsequel server\b", "SQL SERVER"), (r"\bAzure sequel\b", "Azure SQL"), (r"\bP L sequel\b", "PL/SQL"), (r"\bsequel P L\b", "SQL PL"),
    (r"\b[Ss]equel\b", "SQL"), (r"\bD B two\b", "DB2"), (r"\bOracle(?! Text| Corporation)\b", "ORACLE"),
    (r"\b[Oo]pen [Ss]hift\b", "OpenShift"), (r"\bM X [Ll]oader\b", "MxLoader"), (r"\b[Rr]est A P I\b", "REST API"),
    (r"\bMaximo Application Suite nine(?! point)\b", "Maximo Application Suite 9"),
    (r"\bMaximo Manage nine(?! point)\b", "Maximo Manage 9"),
    (rf"(?<![\w-])(?:{NW})(?: point (?:{NW}|x))+\b", "VERSION"),
    (r"\b[A-Z](?: [A-Z])*(?: [A-Z](?:'s|s)?)(?![\w'])", "LETTERS"),
]


def convert_spoken(text, pairs):
    store = []

    def keep(w, s):
        store.append((w, s)); return f"\u0000{len(store) - 1}\u0000"
    t = text
    for s, w in sorted(pairs, key=lambda p: -len(p[0])):
        flags = 0 if re.fullmatch(r"[A-Z](?: [A-Z])+.*", s) else re.I
        t = re.sub(r"(?<![\w\u0000])" + re.escape(s) + r"(?![\w\u0000])", lambda m, w=w: keep(w, m.group(0)), t, flags=flags)
    for rx, w in HOUSE:
        if w == "VERSION":
            t = re.sub(rx, lambda m: keep(version(m), m.group(0)), t, flags=re.I)
        elif w == "LETTERS":
            t = re.sub(rx, lambda m: keep(m.group(0).replace(" ", ""), m.group(0)), t)
        else:
            t = re.sub(rx, lambda m, w=w: keep(w, m.group(0)), t)
    return re.sub(r"\u0000(\d+)\u0000", lambda m: "[[%s|%s]]" % store[int(m.group(1))], t)


def convert_written(text, pron):
    store = []

    def keep(w, s):
        store.append((w, s)); return f"\u0000{len(store) - 1}\u0000"
    t = text
    for w, s in sorted(pron.items(), key=lambda p: -len(p[0])):
        if s.lower() == w.lower(): continue
        t = re.sub(r"(?<![\w.\u0000])" + re.escape(w) + r"(?![\w\u0000])", lambda m, s=s: keep(m.group(0), s), t)
    return re.sub(r"\u0000(\d+)\u0000", lambda m: "[[%s|%s]]" % store[int(m.group(1))], t)


def caption(marked):
    return re.sub(r"\[\[([^|\]]*)\|[^\]]*\]\]", r"\1", marked)


def spoken_of(marked):
    return re.sub(r"\[\[[^|\]]*\|([^\]]*)\]\]", r"\1", marked)


# ---------------------------------------------------------------- visuals
SKIP = {"CW", "PH", "T01", "TS"}
FIX = [(r"\bOracle\b", "ORACLE"), (r"\bSQL Server\b", "SQL SERVER"), (r"\bDb2\b", "DB2"), (r"\bScaitechs\b", "SCAITECHS")]
QUOTE = re.compile(r"'([^']{3,})'")


def tidy(t):
    t = norm(t).strip(" ;")
    t = re.sub(r"\bMark\b(?! (?:end|the|it|each|every|as|all|any|them)\b)", "{{PRESENTER_NAME}}", t)
    for rx, rep in FIX: t = re.sub(rx, rep, t)
    return t


def split_items(s):
    return [x for x in (tidy(x) for x in re.split(r"\s*;\s*", s or "")) if x]


def item(t, style=None):
    t = tidy(t); st = {"s": style} if style else {}
    if ":" in t and len(t) > 34:
        a, b = t.split(":", 1)
        if 2 <= len(a) <= 48 and b.strip(): return {"t": a.strip(), "b": b.strip(), **st}
    if len(t) > 64:
        return {"t": " ".join(t.split()[:6]).rstrip(",.;:") + " …", "b": t, **st}
    return {"t": t, **st}


def items_of(kv):
    for key in ("items", "keywords", "steps", "data"):
        if kv.get(key):
            out = split_items(kv[key])
            if key == "keywords": out = [x for x in out if not x.endswith("...")] or out
            if out: return [x.replace("...", "…") for x in out]
    if kv.get("rows"): return split_items(kv["rows"])
    q = QUOTE.findall(kv.get("brief", ""))
    if q: return [tidy(x) for x in q][:6]
    return [tidy(kv["text"])] if kv.get("text") and not INTERNAL.search(kv["text"]) else []


INTERNAL = re.compile(r"\bT\d\d\b|one per beat|\bPiP\b|\bbrief\b|\.\.\.$|…$")


def heading_of(kv, fallback):
    t = tidy(kv.get("text", "")) or fallback
    if kv.get("_type") in ("KT", "T08", "T09") and len(t.split()) < 3: return fallback
    return t if len(t) <= 70 and not INTERNAL.search(t) else fallback


def visual_for(kv, chapter):
    typ = kv["_type"]; head = heading_of(kv, chapter); its = items_of(kv) or [head]
    if typ == "T15":
        return {"kind": "cards", "heading": "A Question We Often Hear", "cols": 1,
                "items": [{"t": tidy(kv.get("text", "")) or (its[0] if its else "Question"), "s": "amber"}]}
    if typ in ("T02", "T03"):
        its = [x for x in its if x != head][:4] or [head]
        return {"kind": "cards", "heading": "{{PRESENTER_NAME}}" if typ == "T02" else head,
                "items": [item(x) for x in its]}
    if typ == "T13":
        return {"kind": "check", "heading": head, "items": [{"t": x[:90]} for x in its[:10]] or [{"t": head}]}
    if typ in ("T04", "T05", "T14"):
        nodes = its
        if kv.get("from") or kv.get("to"):
            nodes = ([tidy(kv["from"])] if kv.get("from") else []) + split_items(kv.get("steps", "")) + ([tidy(kv["to"])] if kv.get("to") else [])
        if 2 <= len(nodes) <= 5 and all(len(x) <= 90 for x in nodes):
            risk = tidy(kv.get("risk", ""))
            return {"kind": "flow", "heading": head, "nodes": [dict(item(x), **({"s": "red"} if risk and x == risk else {})) for x in nodes]}
        return {"kind": "cards", "heading": head, "items": [item(x) for x in nodes[:6]]}
    if typ == "T12":
        code = kv.get("code", "")
        lines = [x for x in (tidy(x) for x in re.split(r"\\n|\n|\s*;\s*", code)) if x] if code else its
        return {"kind": "window", "title": head if len(head) <= 60 else "Illustrative example",
                "rows": [{"t": x[:110]} for x in lines[:5]],
                "side": [{"t": "Illustrative", "b": "Confirm for your release", "s": "amber"}]}
    if typ in ("T06", "T07") and kv.get("columns") and kv.get("rows"):
        cols = split_items(kv["columns"]); cells = [[c.strip() for c in r.split(" / ")] for r in split_items(kv["rows"])]
        n = min(len(c) for c in cells) if cells else 0
        if n >= 2 and len(cols) >= n:
            cols = cols[-n:]
            return {"kind": "cards", "heading": head,
                    "items": [{"t": c, "b": " · ".join(x[j] for x in cells)[:220]} for j, c in enumerate(cols)]}
    style = "red" if typ in ("T11", "T10") else None
    its = its[:6] or [head]
    v = {"kind": "cards", "heading": head, "items": [item(x, style) for x in its]}
    if len(its) == 1: v["cols"] = 1
    return v


def anchor_for(fragment_marked, section_caption, after):
    """Shortest phrase (>= 3 words, >= 12 chars) near the fragment start, found exactly once in the section captions at or after `after`."""
    words = caption(fragment_marked).replace(TOKEN, " ").split()
    low = section_caption.lower()
    for start in range(0, min(8, max(1, len(words) - 2))):
        for n in range(3, min(12, len(words) - start) + 1):
            ph = " ".join(words[start:start + n]).strip(" ,.;:\"'")
            if len(ph) < 12 or "{{" in ph: continue
            i = low.find(ph.lower())
            if i >= after and low.count(ph.lower()) == 1:
                return ph, i
    return None, after


# ---------------------------------------------------------------- publish sheet
def parse_publish(path):
    txt = open(path, encoding="utf-8").read()
    sec = {m.group(1).strip(): m.group(2).strip() for m in re.finditer(r"^## (.+?)\n(.*?)(?=^## |\Z)", txt, re.S | re.M)}
    m = re.search(r"Colour theme:([^\n]*)", sec.get("Thumbnail", "")); th = m.group(1) if m else ""
    theme = "mri" if "MRI" in th else "java" if "Java" in th else "oracle" if "ORACLE" in th else "maximo"
    return {"youtube_title": sec.get("YouTube title", ""), "description": sec.get("YouTube description", ""),
            "playlist": sec.get("Playlist", ""), "tags": sec.get("Tags", ""), "theme": theme}


# ---------------------------------------------------------------- one episode
def build_content(code, src):
    folder, script_f, cues_f, pub_f, series_label, name = MAP[code]
    mode, script_chs, pron = parse_script(os.path.join(src, f"{code}_Script.md"))
    cues_path = os.path.join(src, f"{code}_SceneCues.md")
    title, chapters = parse_cues(cues_path)
    pub = parse_publish(os.path.join(src, f"{code}_Publish.md"))
    if not series_label:
        m = re.search(r"Series banner: '([^']+)'", open(cues_path, encoding="utf-8").read())
        series_label = m.group(1).strip() if m else pub["playlist"]
    pairs = table_pairs(pron) if mode == "spoken" else None
    conv = (lambda t: convert_spoken(t, pairs)) if mode == "spoken" else (lambda t: convert_written(t, pron))
    problems, sections = [], []
    cuts, cut_files = load_cuts(folder)
    for n, cs in cuts.items():
        if n in script_chs: script_chs[n] = cut_text(script_chs[n], cs, f"{code} chapter {n} (script)", problems)
        else: problems.append(f"{code}: cut list names chapter {n}, which is not in the script")
    for ch in chapters:
        if ch["n"] in cuts: ch["ev"] = cut_events(ch["ev"], cuts[ch["n"]], f"{code} chapter {ch['n']}", problems)
    title_v = {"kind": "title", "kicker": series_label + " · SCAITECHS Academy", "title": tidy(title)}
    if chapters and chapters[0]["n"] != 0:
        sections.append({"id": "00", "chapter": "Title", "text": "", "hold": 5.0, "visual": title_v})
    for ch in chapters:
        spoken = norm(" ".join(e[2] for e in ch["ev"] if e[0] == "text"))
        ref = script_chs.get(ch["n"])
        if ref is None:
            problems.append(f"{code} chapter {ch['n']}: not in the script")
        elif norm(ref) != spoken:
            a, b = norm(ref).split(), spoken.split()
            k = next((i for i, (x, y) in enumerate(zip(a, b)) if x != y), min(len(a), len(b)))
            problems.append(f"{code} chapter {ch['n']}: scene plan differs from script at word {k}: {' '.join(a[k:k+8])!r} vs {' '.join(b[k:k+8])!r}")
        n_intro = spoken.count(INTRO)
        marked = conv(spoken.replace(INTRO, TOKEN))
        assert (spoken_of(marked) if mode == "spoken" else caption(marked)).replace(TOKEN, INTRO) == spoken, (code, ch["n"])
        cap = caption(marked)
        sec = {"id": f"{len(sections):02d}", "chapter": ch["title"] if ch["n"] else "Title", "bar": ch["title"][:40],
               "text": marked, "intro": n_intro}
        if ch["n"] == 0:
            sec["visual"] = title_v; sections.append(sec); continue
        scenes, pending, after, last = [], None, 0, None
        evs = ch["ev"]
        for k, ev in enumerate(evs):
            if ev[0] == "cue":
                if ev[1]["_type"] not in SKIP: pending = ev[1]
            elif ev[0] == "step":
                if last is None or last["v"]["kind"] == "end": continue
                nxt = next((e for e in evs[k + 1:] if e[0] == "text"), None)
                if not nxt: continue
                try: idx = int(ev[1].get("step", "0")) - 1
                except ValueError: continue
                v = last["v"]; key = {"flow": "nodes", "window": "rows"}.get(v["kind"], "items")
                if not (v.get(key) and 0 <= idx < len(v[key]) and "at" not in v[key][idx]): continue
                ph, pos = anchor_for(conv(nxt[2].replace(INTRO, TOKEN)), cap, after)
                if ph:
                    after = pos + 1; v[key][idx]["at"] = ph
            elif ev[0] == "text" and pending is not None:
                ph, pos = anchor_for(conv(ev[2].replace(INTRO, TOKEN)), cap, after)
                if ph:
                    after = pos + 1
                    v = {"kind": "end"} if pending["_type"] == "EC" else visual_for(pending, ch["title"])
                    last = {"v": v, "start": ph}; scenes.append(last)
                pending = None
        if not scenes:
            scenes = [{"v": {"kind": "cards", "heading": ch["title"], "cols": 1, "items": [{"t": ch["title"]}]}, "start": "start"}]
        scenes[0]["start"] = "start"
        subs = []
        for j, s in enumerate(scenes):
            v = dict(s["v"]); v["start"] = s["start"]
            v["end"] = scenes[j + 1]["start"] if j + 1 < len(scenes) else "end"
            subs.append(v)
        sec["visual"] = {"kind": "multi", "scenes": subs}
        sections.append(sec)
    out = {"code": code, "name": name, "narration_base": name.replace("_v", "_Narration_v"), "title": tidy(title),
           "series_label": series_label, "theme": pub["theme"], "youtube_title": pub["youtube_title"],
           "description": pub["description"], "playlist": pub["playlist"], "tags": pub["tags"],
           "sources": {"script": script_f, "scene_plan": cues_f, "publish_sheet": pub_f,
                       "index": "INDEX_PeerReview_Mark_INT_EVOM_NT_v1.0 (ACADEMY_DAY_RUN_21Dec_v1)", "imported": "21 December 2026", **({"cuts": cut_files} if cut_files else {})},
           "narration_mode": mode, "sections": sections}
    return folder, out, problems


MAKE_SPEC = '''#!/usr/bin/env python3
"""Builds script.md, ssml/, timings_est.json, spec.json, episode.json and youtube_description.txt from content.json
(Area 2, imported by tools/area2_import.py from the approved script, scene plan v3.1 and publish sheet).
Presenter name and voice come from episodes/_series/presenter_area2.json."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "_series"))
import series_area2
series_area2.build(HERE)
'''


def main():
    src = sys.argv[1]; codes = sys.argv[2:] or list(MAP)
    allp = []
    for code in codes:
        folder, content, problems = build_content(code, src)
        allp += problems
        d = os.path.join(ROOT, "episodes", folder); os.makedirs(d, exist_ok=True)
        json.dump(content, open(os.path.join(d, "content.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
        open(os.path.join(d, "make_spec.py"), "w").write(MAKE_SPEC)
        ns = sum(len(s["visual"].get("scenes", [])) for s in content["sections"])
        print(f"{code} -> episodes/{folder}: {len(content['sections'])} sections, {ns} scenes, "
              f"mode {content['narration_mode']}, self-intro tokens {sum(s.get('intro', 0) for s in content['sections'])}"
              + (f", cuts from {', '.join(content['sources']['cuts'])}" if content['sources'].get('cuts') else ""))
    if allp:
        print("\n".join(allp)); sys.exit(1)


if __name__ == "__main__":
    main()
