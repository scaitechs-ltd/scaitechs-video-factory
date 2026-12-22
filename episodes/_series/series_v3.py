#!/usr/bin/env python3
"""Builder for v3 scene-cue scripts (SCAITECHS Video Visual Standard v3, scene plans v3.x), Ada's section first.

One source file per episode: source/<CODE>_SceneCues_v3.x.md, copied unchanged from Drive (the final version named in the
peer-review index). The spoken lines in it are the final script, word for word. build() writes, from that one file:
  script.md            renderer table (section, part, narration as captions show it, on-screen notes)
  ssml/<name>_partN.ssml   narration for tools/tts.py: every word of the script, spelled as the script says it
                       (<sub alias="spoken form">written form</sub> where the two differ)
  timings_est.json     estimated timings (145 wpm plus reading holds); replaced by measured timings after recording
  spec.json            scenes for the house renderer (renderer/render.py), one per scene cue, steps on the cue words
  episode.json         factory settings; "presenter" names the section presenter in tools/voices.json
  checks.json          results of the build checks (word-for-word, captions, anchors, banned public text)

Captions show written forms (DB2, ORACLE, SQL SERVER, SCAITECHS, MRI, OpenShift, REST, MCP ...) built from the
narration through the script's own pronunciation table; the voice reads the spoken forms. No episode numbers in public
text. The renderer has no photo/B-roll/presenter compositing yet: photo, B-roll and presenter cues are drawn as house
cards carrying the cue's on-screen text (the HeyGen presenter slots stay marked in script.md, gate G2).
"""
import json, math, os, re, sys
from xml.sax.saxutils import escape

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import series as S  # noqa: E402  (layouts and spec helpers shared with the other series builders)

WPM = 145
TAGLINE = S.TAGLINE
END_HOLD = 20.0
PART_WORDS = 430

# ---------------------------------------------------------------- house pronunciation (both directions)
# (written form on screen and in captions, spoken form for the voice). Applied after the script's own table.
HOUSE = [
    ("SCAITECHS", "Sky Tecks"), ("www.scaitechs.com", "www dot Sky Tecks dot com"), ("scaitechs.com", "Sky Tecks dot com"),
    ("info@scaitechs.com", "info at Sky Tecks dot com"),
    ("DB2", "D B two"), ("SQL SERVER", "sequel server"), ("ORACLE", "Oracle"), ("MRI", "M R I"), ("OpenShift", "Open Shift"),
    ("MCP", "M C P"), ("CAFM", "CAF M"), ("EAM", "E A M"), ("API", "A P I"), ("APIs", "A P Is"), ("SLA", "S L A"), ("SLAs", "S L As"),
    ("PPM", "P P M"), ("KPI", "K P I"), ("KPIs", "K P Is"), ("OSLC", "O S L C"), ("IoT", "I o T"), ("Power BI", "Power B I"),
    ("Go-Live", "go live"),
]
# spoken forms mapped back to the written form in captions: letter-by-letter spellings, numbers read out, brand words.
# Ordinary words ("planned maintenance", "rest", "service level") are never turned into acronyms.
REVERSE_WORDS = {"Sky Tecks", "sequel server", "sequel", "Oracle", "open shift", "Open Shift", "caff-em", "oh auth", "oh wasp",
                 "app points", "G Cloud", "racey", "M X loader", "Facilities I Q", "loc ancestor", "class ancestor",
                 "strategy builder", "strategy implementer", "W F transaction", "W F instance", "W F assignment"}
NO_REVERSE = {"go live", "planned maintenance", "service level", "performance indicator", "rest", "degrees", "kilowatt",
              "around the clock", "text message", "eight till six", "priority one", "priority two", "priority three",
              "Maximo Application Suite", "Evolution Go", "use for", "Demo North", "Demo Transit", "depot one", "building seven",
              "rule twelve", "waiting for approval", "approved", "shiftable family", "meter reading table", "measurement table",
              "low-voltage", "low-temperature hot water", "mobile device management", "bring your own device", "air handling unit",
              "ninetieth percentile", "six point three", "four point three", "Assistant", "T minus ten", "bee-sa",
              "M R I AG-or-a Insights", "M R I AG-or-a Assistant"}


def reversible(s):
    if s in NO_REVERSE:
        return False
    return s in REVERSE_WORDS or bool(re.search(r"(?:^|\s)[A-Z](?:\s|$)", s)) or " point " in s or "dot com" in s or "underscore" in s


def _quoted(cell):
    q = re.findall(r'"([^"]+)"', cell)
    return q


def pron_table(script_text):
    """Rows (written, spoken) from the script's pronunciation table (v2 markdown table or R01 'TERM | spoken as')."""
    rows = []
    v2 = re.search(r"^## Pronunciation[^\n]*\n(.*?)(?=^## |\Z)", script_text, flags=re.S | re.M)
    if v2:
        for line in v2.group(1).splitlines():
            c = [x.strip() for x in line.strip().strip("|").split("|")]
            if len(c) < 2 or c[0] in ("Write / show", "") or set(c[0]) <= set("-"):
                continue
            says = _quoted(c[1])
            if not says:
                continue
            writes = [w.strip() for w in re.split(r"\s*/\s*|,\s*", c[0])] if len(says) > 1 else [c[0]]
            if len(says) > 1 and len(writes) != len(says):
                writes = [c[0]] * len(says) if len(says) == 1 else writes[:len(says)]
            for w, s in zip(writes, says):
                rows.append((w, s))
    r01 = re.search(r"^## PRONUNCIATION\s*\n(.*?)(?=^## |\Z)", script_text, flags=re.S | re.M)
    if r01:
        for line in r01.group(1).splitlines():
            if "|" not in line or line.lower().startswith("term"):
                continue
            w, s = [x.strip() for x in line.split("|", 1)]
            if not s or s.lower().startswith("not spoken"):
                continue
            ws = [x.strip() for x in w.split(",")]; ss = [x.strip() for x in s.split(",")]
            pairs = list(zip(ws, ss)) if len(ws) == len(ss) and len(ws) > 1 else [(w, s)]
            rows += pairs
    return rows


def make_rules(table):
    """Ordered list of (regex, written, spoken). Longest phrases first so 'MRI Evolution' wins over 'MRI'."""
    seen, out = set(), []
    for w, s in table + HOUSE:
        if not w or not s or w == s:
            continue
        if (w, s) in seen:
            continue
        seen.add((w, s))
        out.append((w, s))
    rules = []
    for w, s in out:
        # written form found in the narration -> show it, say the spoken form
        rules.append((len(w), re.compile(r"(?<![\w@.-])" + re.escape(w) + r"(?![\w-]|\.\w)"), w, s))
        # spoken form found in the narration -> say it as the script wrote it, show the written form
        if reversible(s):
            rules.append((len(s), re.compile(r"(?<![\w-])" + re.escape(s) + r"(?![\w-])", re.I if s in REVERSE_WORDS else 0), w, s))
    rules.sort(key=lambda r: -r[0])
    return [(rx, w, s) for _, rx, w, s in rules]


def spans(text, rules):
    """Claim non-overlapping matches, longest rules first. -> sorted [(start, end, written, spoken_for_voice)]."""
    claimed = []
    for rx, w, s in rules:
        for m in rx.finditer(text):
            a, b = m.span()
            if any(a < e and s0 < b for s0, e, _, _ in claimed):
                continue
            orig = m.group(0)
            # written form in the script: the voice says the spoken form; spoken form in the script: said as written there
            claimed.append((a, b, w, s if orig == w else orig))
    return sorted(claimed)


def convert(text, rules):
    """Return (display_text, ssml_text, spoken_text, offset_map) for one speaker turn of the script.
    offset_map(raw_char_offset) -> display_char_offset (start of the replaced span when inside one)."""
    sp = spans(text, rules)
    disp, ssml, spk, marks = [], [], [], []   # marks: (raw_start, raw_end, disp_start)
    i = 0; dpos = 0
    for a, b, w, s in sp + [(len(text), len(text), "", "")]:
        plain = text[i:a]
        marks.append((i, a, dpos, False)); disp.append(plain); spk.append(plain); ssml.append(escape(plain)); dpos += len(plain)
        if b > a:
            marks.append((a, b, dpos, True)); disp.append(w); spk.append(s); dpos += len(w)
            ssml.append(escape(w) if w == s else f'<sub alias="{escape(s, {chr(34): "&quot;"})}">{escape(w)}</sub>')
        i = b

    def omap(c):
        for r0, r1, d0, rep in marks:
            if r0 <= c < r1 or (c == r1 and not rep and r1 == len(text)):
                return d0 if rep else d0 + (c - r0)
        return dpos
    return "".join(disp), "".join(ssml), "".join(spk), omap


HOST = "Ada"
GUEST_VOICES = {"FRENCH CHALLENGER": "Puck", "SPANISH CHALLENGER": "Leda"}   # provisional, as the scene plans state


def speaker_of(label):
    """Script label -> TTS speaker: presenter lines (NARRATION, ADA) are the host; challengers keep their placeholder."""
    if label and "CHALLENGER" in label:
        return label.strip("[]")
    if label == "QUESTION":
        return "CHALLENGER"
    return HOST


# ---------------------------------------------------------------- cue file parsing
CUE_RX = re.compile(r"^\[\[(.*)\]\]\s*$")
SPEAK_RX = re.compile(r"^\*\*(NARRATION|ADA|MEI|MARK|\[FRENCH CHALLENGER\]|\[SPANISH CHALLENGER\]|CHALLENGER|QUESTION):\*\*\s*(.*)$")
ATTR_RX = re.compile(r'(\w+)=("([^"]*)"|[^|]*)')


def parse_cue(body):
    head, _, rest = body.partition("|")
    head = head.strip()
    d = {}
    if head.startswith("+"):
        d["kind"] = "+"
        m = re.search(r"step=(\d+)", body)
        d["step"] = int(m.group(1)) if m else 0
    else:
        bits = head.split()
        d["kind"] = bits[0]; d["template"] = bits[1] if len(bits) > 1 else ""
    for m in ATTR_RX.finditer(rest if not head.startswith("+") else body):
        k = m.group(1); v = m.group(3) if m.group(3) is not None else m.group(2).strip()
        d.setdefault(k, v)
    return d


def parse_cues(path):
    """-> dict(title, code, version, series, theme, sections=[{num, title, lines:[(kind, payload)]}])"""
    txt = open(path, encoding="utf-8").read()
    fm = dict(re.findall(r"^(\w+):\s*(.*)$", txt.split("\n---", 1)[0], flags=re.M)) if txt.startswith("---") else {}
    body = txt.split("\n---\n", 1)[1] if txt.startswith("---") else txt
    title = re.search(r"^# (.+)$", body, flags=re.M).group(1).strip()
    accent = re.search(r"\*\*Accent colour:\*\*([^\n]*)", body)
    theme = "mri" if accent and "MRI Evolution dark green" in accent.group(1) else "maximo"
    secs = []
    cur = None
    for line in body.splitlines():
        if re.match(r"^## (Self-check|Short \(|Data payloads|How to read)", line):
            cur = None; continue
        m = re.match(r"^## (\d+)\.\s+(.+)$", line)
        if m:
            cur = {"num": int(m.group(1)), "title": m.group(2).strip(), "lines": []}; secs.append(cur); continue
        if cur is None:
            continue
        s = line.strip()
        if not s or s == "---" or s.startswith("#"):
            continue
        m = CUE_RX.match(s)
        if m:
            cur["lines"].append(("cue", parse_cue(m.group(1)))); continue
        m = SPEAK_RX.match(s)
        if m:
            cur["lines"].append(("say", (m.group(1), m.group(2).strip()))); continue
        if s.startswith("**") or s.startswith("```") or s.startswith("|") or s.startswith("- "):
            raise SystemExit(f"{os.path.basename(path)}: unexpected line in section {cur['num']}: {s[:80]}")
        cur["lines"].append(("say", (None, s)))   # continuation of the current speaker
    return {"title": title, "fm": fm, "theme": theme, "sections": secs, "raw": txt}


def series_name(doc, code):
    for ln in doc["sections"]:
        for kind, p in ln["lines"]:
            if kind == "cue" and p.get("kind") == "TS":
                if p.get("series"):
                    return p["series"]
                m = re.search(r"Series banner: '([^']+)'", p.get("brief", ""))
                if m:
                    return m.group(1)
    m = re.search(r"\*\*Series on screen:\*\*\s*([^.(]+)", doc["raw"])
    if m:
        return m.group(1).strip()
    return {"AI92": "Maximo Application Suite 9.2 and AI", "EVO": "MRI Evolution Deep Dives",
            "SUP": "Support and Hypercare"}.get(code.split("_")[0], "SCAITECHS Academy")


# ---------------------------------------------------------------- visuals
def _split_items(v):
    return [x.strip() for x in re.split(r";\s*", v or "") if x.strip()]


def _card(txt, at=None, s=None):
    t, b = txt, ""
    m = re.match(r"^([^:]{2,42}):\s+(.+)$", txt)
    if m:
        t, b = m.group(1), m.group(2)
    t = t.replace("?:", "?")
    it = {"t": t}
    if b: it["b"] = b
    if at: it["at"] = at
    if s: it["s"] = s
    return it


NOTE_ILLUSTRATIVE = "Illustrative example. Synthetic data."
NOTE_CODE = "Illustrative, confirm for your release"


def _visual_for(cue, steps, prev, chapter):
    """cue: scene cue attrs; steps: [(text or None, anchor)]; prev: previous visual (for 'previous visual returns')."""
    k = cue["kind"]; text = cue.get("text", "").strip()
    note = None
    if cue.get("illustrative") == "true" or cue.get("tag"):
        note = cue.get("tag") or NOTE_ILLUSTRATIVE
    if k == "T12":
        note = NOTE_CODE
    if k == "TS":
        return {"kind": "title", "title": text, "subtitle": TAGLINE, "kicker": cue.get("_series", "")}
    if k == "EC":
        return {"kind": "end", "title": text or "SCAITECHS Academy", "subtitle": cue.get("disclaimer", ""),
                "next": cue.get("ai_notice", "")}
    if "previous visual returns" in cue.get("brief", "") and prev and prev.get("kind") in ("cards", "check", "flow"):
        v = json.loads(json.dumps(prev))
        for key in ("start", "end", "_cue"):
            v.pop(key, None)
        key = "nodes" if v["kind"] == "flow" else "items"
        for it in v[key]:
            it.pop("at", None)
        for st, at in steps:
            if st:
                for it in v[key]:
                    if _match(st, it):
                        it["at"] = at; break
        return v
    items = _split_items(cue.get("items"))
    if k == "T05" and not items and cue.get("steps"):
        items = [cue.get("from", "")] + _split_items(cue.get("steps")) + [cue.get("to", "")]
        items = [x for x in items if x]
    if k == "T07" and not items and (cue.get("left") or cue.get("right")):
        items = [x for x in (cue.get("left"), cue.get("right")) if x]
    if k == "T14" and not items and cue.get("milestones"):
        items = _split_items(cue.get("milestones"))
    heading = text or chapter
    if items and _norm(items[0]) == _norm(text):
        items = items[1:]
    cards = [_card(x) for x in items]
    for st, at in steps:
        if not st:
            continue
        hit = next((c for c in cards if _match(st, c) and "at" not in c), None)
        if hit:
            hit["at"] = at
        elif len(cards) < 9:
            cards.append(_card(st, at))
    if not cards:
        # single statement card (photo, B-roll, kinetic text, metric, presenter slot, challenger question)
        if k == "T15":
            return _v_cards("A question we often hear", [{"t": text, "s": "amber"}], note, cols=1)
        if k in ("T02", "T03"):
            kw = _split_items(cue.get("keywords"))
            cards = [{"t": text or chapter, "b": "Ada, AI presenter, SCAITECHS Academy", "s": "navy"}]
            return _v_cards(chapter, cards, note, cols=1)
        return _v_cards(chapter, [{"t": text or chapter, "s": "navy" if k in ("T01", "KT", "PH", "T08") else None}], note, cols=1)
    if k == "T15":
        for c in cards: c.setdefault("s", "amber")
    if k in ("T05", "T14") and 2 <= len(cards) <= 5:
        v = {"kind": "flow", "heading": heading, "nodes": cards}
        return v
    if k == "T13" or len(cards) > 6:
        v = {"kind": "check", "heading": heading, "items": [{"t": (c["t"] + (": " + c["b"] if c.get("b") else "")), **({"at": c["at"]} if c.get("at") else {})} for c in cards]}
        return v
    return _v_cards(heading, cards, note)


# ---------------------------------------------------------------- v3 pass-through (22 Dec 2026)
# The visual above is the old card/flow/check/code preview. The v3 engine (renderer/v3, plan built by
# tools/cues_v3_plan.py) needs the cue's own instructions, so they ride along untouched under "v3cue"
# instead of being dropped: photo, broll, motion, beats, pip, lower_third, sfx, hold, wipe/chapter, ...
V3_PASS = ("photo", "broll", "kw", "src", "motion", "beats", "pip", "slot", "lower_third", "sfx", "hold", "chapter",
           "layout", "illustrative", "tag", "who", "fix", "from", "to", "steps", "items", "cols", "rows", "main", "label", "text")


def v3cue(cue, kind=None):
    out = {k: cue[k] for k in V3_PASS if cue.get(k) not in (None, "")}
    if kind: out["kind"] = kind
    out["wipe"] = kind == "chapter_wipe" or cue.get("_kind") == "chapter_wipe"
    return out


def visual_for(cue, steps, prev, chapter):
    v = _visual_for(cue, steps, prev, chapter)
    if isinstance(v, dict):
        v = dict(v); v["v3cue"] = v3cue(cue, cue.get("kind"))
    return v


def _v_cards(heading, cards, note, cols=None):
    for c in cards:
        if c.get("s") is None: c.pop("s", None)
    v = {"kind": "cards", "heading": heading, "items": cards}
    if cols: v["cols"] = cols
    if note: v["note"] = note
    return v


def _norm(s):
    return re.sub(r"[^a-z0-9]+", " ", (s or "").lower()).strip()


def _match(st, card):
    a = _norm(st).replace("...", ""); b = _norm(card["t"] + " " + card.get("b", ""))
    return bool(a) and (a in b or b in a or _norm(card["t"]) == a)


def clean_bar(title):
    """Chapter-bar label from the scene plan's section title, without production words."""
    t = re.sub(r"^Title and series banner$", "", title.strip())
    t = re.sub(r",?\s*(?:and\s+)?end card$", "", t, flags=re.I).strip()
    t = re.sub(r",\s*close$", " and close", t)
    return t


def _display_strings(v, rules):
    """On-screen text uses written forms too (scene plans sometimes carry the spoken form, e.g. 'M C P')."""
    if isinstance(v, str):
        return convert(v, rules)[0]
    if isinstance(v, list):
        return [_display_strings(x, rules) for x in v]
    if isinstance(v, dict):
        return {k: (x if k in ("kind", "start", "end", "at", "s", "_cue") else _display_strings(x, rules)) for k, x in v.items()}
    return v


# ---------------------------------------------------------------- anchors
def anchor_at(text, pos):
    """Shortest phrase starting at word index pos whose first occurrence in text is at pos (renderer: str.find)."""
    words = text.split()
    if pos <= 0:
        return "start"
    if pos >= len(words):
        return "end -0.8s"
    low = text.lower()
    for n in range(2, 40):
        if pos + n > len(words):
            break
        ph = " ".join(words[pos:pos + n])
        if re.search(r"[+-]\d+(\.\d+)?s$", ph):
            continue
        i = low.find(ph.lower())
        if i >= 0 and len(text[:i].split()) == pos and (i == 0 or text[i - 1] == " "):
            return ph
    # no unique phrase (the words after the cue repeat earlier in the section): time from the end of the section
    return f"end -{(len(words) - pos) / WPM * 60:.1f}s"


# ---------------------------------------------------------------- build
def build(here, cues_file, script_file=None, presenter="ADA", folder_code=None):
    doc = parse_cues(cues_file)
    code = folder_code or re.search(r"([A-Z0-9]+(?:_Ep\d\d)?)_SceneCues", os.path.basename(cues_file)).group(1)
    version = re.search(r"_v(\d+\.\d+)", os.path.basename(cues_file)).group(1)
    name = f"{code}_v{version}"
    parts_name = f"{code}_Narration_v{version}"
    series = series_name(doc, code)
    table = pron_table(open(script_file, encoding="utf-8").read()) if script_file else []
    rules = make_rules(table)
    problems, warnings = [], []
    secs = []
    spoken_all, raw_all = [], []
    prev_visual = None
    for k, sec in enumerate(doc["sections"]):
        sid = f"{k:02d}"
        raw_turns = []                    # [speaker, raw text]
        scenes = []                       # [cue, (turn, char), steps:[(text, (turn, char))]]
        speaker = None

        def here_pos():
            if not raw_turns:
                return (0, 0)
            t = raw_turns[-1][1]
            return (len(raw_turns) - 1, len(t) + (1 if t else 0))
        for kind, p in sec["lines"]:
            if kind == "cue":
                pos = here_pos()
                if p["kind"] == "+":
                    if scenes:
                        scenes[-1][2].append((p.get("text"), pos))
                    continue
                if p["kind"] == "CW":
                    continue
                if p["kind"] == "TS":
                    p["_series"] = series
                scenes.append([p, pos, []])
                continue
            who, line = p
            raw_all.append(line)
            if who is not None and (not raw_turns or who != raw_turns[-1][0] or True):
                speaker = who
                raw_turns.append([speaker, line])
            elif raw_turns:
                raw_turns[-1][1] += " " + line
            else:
                raw_turns.append([speaker, line])
        turns, omaps, dstarts, dtext = [], [], [], ""
        for who, raw in raw_turns:
            d, x, sp, om = convert(raw, rules)
            spoken_all.append(sp)
            dstarts.append(len(dtext) + (1 if dtext else 0))
            dtext = (dtext + " " + d) if dtext else d
            turns.append((who, d, x, sp)); omaps.append(om)

        def wpos(tc):
            ti, c = tc
            if ti >= len(turns):
                return len(dtext.split())
            dc = dstarts[ti] + omaps[ti](min(c, len(raw_turns[ti][1])))
            return len(dtext[:dc].split())
        display = dtext
        bar = clean_bar(sec["title"])
        scenes = [[cue, wpos(pos), [(t, wpos(sp)) for t, sp in steps]] for cue, pos, steps in scenes]
        # one scene per word position (the later cue wins), first scene from the start of the section
        byp = {}
        for sc in scenes:
            if sc[1] in byp:
                byp[sc[1]][2].extend(sc[2])
                if sc[0]["kind"] not in ("T15",) or True:
                    old = byp[sc[1]]; byp[sc[1]] = [sc[0], sc[1], old[2]]
            else:
                byp[sc[1]] = sc
        ordered = [byp[p] for p in sorted(byp)]
        if ordered and ordered[0][1] != 0:
            ordered[0][1] = 0
        vis = []
        for i, (cue, pos, steps) in enumerate(ordered):
            st = [(t, anchor_at(display, sp)) for t, sp in steps if sp > pos or (sp == pos and t)]
            v = visual_for(cue, st, prev_visual, bar or series)
            v = _display_strings(v, rules)
            if cue["kind"] not in ("TS", "EC", "PH", "T01", "KT", "T15", "T02", "T03", "T08"):
                prev_visual = v
            v["start"] = anchor_at(display, pos)
            if i + 1 < len(ordered):
                v["end"] = anchor_at(display, ordered[i + 1][1])
            v["_cue"] = f"{cue['kind']} {cue.get('template', '')} {cue.get('id', '')}".strip()
            vis.append(v)
        is_title = k == 0 and doc["sections"][0]["num"] == 0
        secs.append({"id": sid, "chapter": bar or series, "bar": bar, "title_section": is_title or not bar,
                     "narration": display, "turns": turns, "visuals": vis})
    # ---- checks
    words_total = sum(len(s["narration"].split()) for s in secs)
    for s in secs:
        for v in s["visuals"]:
            for a in [v.get("start"), v.get("end")] + [it.get("at") for it in v.get("items", []) + v.get("nodes", [])]:
                if a and not re.fullmatch(r"start|end( -?\d+(\.\d+)?s)?|end -0\.8s", a):
                    if a.endswith("%"):
                        problems.append(f"{s['id']}: no unique anchor for a cue ({a})")
                    elif a.lower() not in s["narration"].lower():
                        problems.append(f"{s['id']}: anchor not in narration: {a!r}")
    public = " ".join(s["narration"] for s in secs) + " " + json.dumps([s["visuals"] for s in secs], ensure_ascii=False)
    for bad, why in [(r"\b[Ee]pisode (?:\d+|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve)\b", "episode number"),
                     (r"\bEp\s?\d", "episode number"), (r"\bMAS\b", "abbreviation MAS"), (r"\bDb2\b", "Db2 (must be DB2)"),
                     (r"\bChapter \d", "chapter number"), (r"\b(?:Alan|Hana|Hugo|Lucía|Lucia|Antonia)\b", "retired name")]:
        for m in re.finditer(bad, public):
            problems.append(f"public text: {why}: ...{public[max(0, m.start() - 40):m.end() + 20]}...")
    # ---- outputs: script.md, timings, ssml, spec, episode.json
    # parts: title section alone, then at most ~PART_WORDS words, and never two different challengers in one part
    # (Gemini multi-speaker TTS takes two voices per request: the presenter and one guest)
    part, words, assign, guests = 1, 0, [], set()
    for k, s in enumerate(secs):
        wc = len(s["narration"].split())
        g = {speaker_of(w) for w, *_ in s["turns"]} - {HOST}
        if len(g) > 1:
            problems.append(f"{s['id']}: two different challengers in one section ({sorted(g)}): split needed for two-voice TTS")
        if (k == 1 and secs[0]["title_section"]) or (k > 0 and (words + wc > PART_WORDS or len(guests | g) > 1)):
            part += 1; words = 0; guests = set()
        words += wc; guests |= g; assign.append(part)
    L = [f"# {doc['title']}", "",
         f"{series}. Version {version} (scene plan {os.path.basename(cues_file)}). Author: Flavio Negri (SCAITECHS LTD).", "",
         f"Presenter: Ada (AI-generated presenter, labelled as AI). Voice: tools/voices.json presenter {presenter} (Gemini TTS, free tier).",
         "Captions show the narration column (written forms); the voice reads ssml/ (spoken forms, word for word from the final script).",
         "Synthetic examples only; no client names, scenarios or data. Presenter slots [ADA ON SCREEN] are listed under On screen.", "",
         "| # | Section | Start | Length | SSML part | Narration (as captions show it) | On screen |", "|---|---|---|---|---|---|---|"]
    tim = {"_note": f"Estimated at ~{WPM} wpm plus pauses; replaced by measured timings once the narration exists."}
    t = 0.0
    for s, p in zip(secs, assign):
        n = s["narration"]
        d = round(len(n.split()) / WPM * 60 + 0.35 * len(re.findall(r"[.?!](\s|$)", n)) + 0.5, 1)
        tim[s["id"]] = d
        onscreen = "; ".join(v["_cue"] for v in s["visuals"])
        slots = sum(1 for v in s["visuals"] if v["_cue"].startswith(("T02", "T03")))
        if slots: onscreen += f" ({slots} presenter slot{'s' if slots > 1 else ''} [ADA ON SCREEN])"
        L.append(f"| {s['id']} | {s['chapter']} | {int(t // 60)}:{int(t % 60):02d} | {int(d // 60)}:{int(d % 60):02d} | {p} | {n.replace('|', '/')} | {onscreen} |")
        t += d
    total = t + END_HOLD
    tim["99"] = END_HOLD
    open(os.path.join(here, "script.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
    json.dump(tim, open(os.path.join(here, "timings_est.json"), "w"), indent=1)
    sd = os.path.join(here, "ssml"); os.makedirs(sd, exist_ok=True)
    for f in os.listdir(sd):
        if f.endswith(".ssml"): os.remove(os.path.join(sd, f))
    nparts = max(assign)
    for p in range(1, nparts + 1):
        body = []
        for s, a in zip(secs, assign):
            if a != p: continue
            body.append(f"    <!-- Section {s['id']}: {escape(s['chapter'])} -->")
            for who, d, x, sp in s["turns"]:
                body.append(f'    <p speaker="{speaker_of(who)}">{x.strip()}</p>')
            body.append('    <break time="600ms"/>')
        lead = '    <mstts:silence type="Leading-exact" value="400ms"/>\n' if p == 1 else ""
        xml = (f'<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xmlns:mstts="http://www.w3.org/2001/mstts" xml:lang="en-GB">\n'
               f'  <!-- {name}, part {p} of {nparts}. Presenter {presenter}: voice from tools/voices.json. Spoken forms in sub alias. -->\n'
               f'  <voice name="en-GB-SoniaNeural">\n{lead}' + "\n".join(body) + "\n  </voice>\n</speak>\n")
        open(os.path.join(sd, f"{parts_name}_part{p}.ssml"), "w", encoding="utf-8").write(xml)
    spec_secs = []
    end_v = None
    for s in secs:
        scs = []
        for v in s["visuals"]:
            vv = {kk: vv_ for kk, vv_ in v.items() if not kk.startswith("_")}
            if vv["kind"] == "end":
                end_v = vv
            sc = S.scene_for(s["id"] + str(len(scs)), s["chapter"], vv, s["narration"])[0]
            sc["start"] = v.get("start", "start"); sc["end"] = v.get("end", "end")
            scs.append(sc)
        spec_secs.append({"id": s["id"], "chapter": None if s["title_section"] else s["bar"], "scenes": scs})
    end_v = end_v or {"title": "SCAITECHS Academy", "subtitle": "General information only, not professional advice. Examples are synthetic.", "next": "Ada is an AI-generated presenter. The voice is synthetic."}
    spec_secs.append({"id": "99", "narration": "", "hold": END_HOLD, "chapter": None,
                      "scenes": [{"chrome": "dark", "layout": "endscreen", "title": end_v["title"], "subtitle": end_v["subtitle"], "kicker": end_v.get("next")}]})
    json.dump({"series_label": series, "script": "script.md", "sections": spec_secs},
              open(os.path.join(here, "spec.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    json.dump({"name": name, "title": doc["title"], "spec": "spec.json", "script": "script.md", "timings": "timings_est.json",
               "ssml_dir": "ssml", "audio_dir": "audio", "parts": f"audio/{parts_name}_part{{n}}.mp3", "max_seconds": 900,
               "series": series, "presenter": presenter, "engine": "gemini", "theme": doc["theme"],
               "narration_locked": True, "brand_say": "Sky Tecks", "gemini_presenter": HOST,
               "gemini_speakers": {k: v for k, v in GUEST_VOICES.items()},
               "source": os.path.relpath(cues_file, here), "section": "Ada (Area 1, CAFM and EAM)"},
              open(os.path.join(here, "episode.json"), "w"), indent=1, ensure_ascii=False)
    res = {"name": name, "sections": len(secs), "parts": nparts, "words": words_total,
           "est": f"{int(total // 60)}:{int(total % 60):02d}", "est_seconds": round(total, 1),
           "scenes": sum(len(s["visuals"]) for s in secs), "problems": problems, "warnings": warnings,
           "spoken": " ".join(spoken_all), "raw": " ".join(raw_all)}
    return res
