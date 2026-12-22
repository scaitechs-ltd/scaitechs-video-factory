#!/usr/bin/env python3
"""Scene-cue v3.x converter (Visual Standard v3, 21 Dec 2026): turns a final scene plan, its long-video script and
its short/reel file into a factory episode folder that tts.py, render_episode.py and reel.py already understand.

  python3 tools/cues_v3.py build  episodes/<ep> [...]   reads build.json and source_v3/*.md, writes the folder
  python3 tools/cues_v3.py check  episodes/<ep> [...]   builds into a temp copy and runs every check, writes nothing

build.json keys: name, code, narration, title, series, series_code, theme, cues, script, shortreel, publish,
                 speakers {label: Gemini voice}, max_seconds, hold
Writes into the episode folder:
  script.md, ssml/<narration>_partN.ssml, timings_est.json, spec.json, episode.json   (16:9 long video)
  short/ and reel/: reel.json (locked), ssml/, episode.json                            (2-3 min short, 40-60 s reel)
  checks.json                                                                          (validator results)
Rules:
  - narration word for word from the scene plan (cue lines and speaker labels stripped), checked against the script;
  - captions (script.md narration column) show written forms (DB2, ORACLE, SQL SERVER, SCAITECHS, MRI, Power BI);
  - the voice reads spoken forms from each script's pronunciation table ("D B two", "sequel server", "Sky Tecks");
  - one section per speaker turn, so retime.py snaps section boundaries to the pauses between turns;
  - a part never mixes the two challengers (Gemini multi-speaker takes two voices per request: Mei + one challenger).
Nothing here calls a network service or records audio.
"""
import json, math, os, re, shutil, sys, tempfile

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
WPM = 145
PW, PH = 1760, 698
DIM = 0.48
TAGLINE = "SCAITECHS LTD · Data Analytics, Engineering and Solution Architecture"
SPEAKERS = {"NARRATION": "Mei", "MEI": "Mei", "PRESENTER": "Mei",
            "[FRENCH CHALLENGER]": "FRENCH CHALLENGER", "[SPANISH CHALLENGER]": "SPANISH CHALLENGER"}
PART_WORDS = 520          # ~3.6 min of audio per Gemini request (the free tier counts requests, not length)
ILLUSTRATIVE = "Illustrative, confirm for your release"


# ---------------------------------------------------------------- parsing
def attrs_of(s):
    out = {}
    for m in re.finditer(r'\|\s*([a-z_]+)=("([^"]*)"|[^|\]]*)', s):
        out[m.group(1)] = (m.group(3) if m.group(3) is not None else m.group(2)).strip()
    return out


def parse_cues(path):
    """Linear stream of the scene plan: words (with speaker turns) and events at word positions."""
    raw = open(path, encoding="utf-8").read()
    body, _, rest = raw.partition("## Data payloads")
    data = {}
    if "```yaml" in rest:
        data = (yaml.safe_load(rest.split("```yaml", 1)[1].split("```", 1)[0]) or {}).get("data", {}) or {}
    words, events, turns = [], [], []
    chapter, started, speaker = None, False, None
    for line in body.split("\n"):
        s = line.strip()
        m = re.match(r"^## (\d+)\. (.+)$", s)
        if m:
            started = True; chapter = int(m.group(1)); speaker = None
            events.append({"pos": len(words), "kind": "chapter", "n": chapter, "title": m.group(2).strip()}); continue
        if not started or not s or s == "---":
            continue
        if s.startswith("## "):
            break
        m = re.match(r"^\[\[\+\s*(.*)\]\]$", s)
        if m:
            events.append({"pos": len(words), "kind": "step", "a": attrs_of("| " + m.group(1))}); continue
        m = re.match(r"^\[\[(\S+)\s+([a-z_0-9]+)(.*)\]\]$", s)
        if m:
            events.append({"pos": len(words), "kind": "scene", "code": m.group(1), "tpl": m.group(2), "a": attrs_of(m.group(3))}); continue
        if s.startswith("[["):
            raise SystemExit(f"{path}: unreadable cue line: {s[:120]}")
        m = re.match(r"^\*\*(.+?):\*\*\s*(.*)$", s)
        if m:
            if m.group(1) not in SPEAKERS:
                raise SystemExit(f"{path}: unknown speaker label: {s[:80]}")
            speaker = SPEAKERS[m.group(1)]
            turns.append({"speaker": speaker, "label": m.group(1), "start": len(words), "chapter": chapter})
            s = m.group(2)
        elif speaker is None:
            raise SystemExit(f"{path}: spoken text before any speaker label: {s[:80]}")
        words += s.split()
    for k, t in enumerate(turns):
        t["end"] = turns[k + 1]["start"] if k + 1 < len(turns) else len(words)
    turns = [t for t in turns if t["end"] > t["start"]]
    return {"words": words, "events": events, "turns": turns, "data": data}


def script_spoken(path):
    """Spoken words of the long-video script (R01 or v2 layout), for the word-for-word check."""
    t = open(path, encoding="utf-8").read()
    out = []
    if re.search(r"^NARRATION:\s*$", t, re.M):            # R01 layout
        body = re.split(r"^## (?:SHORT|REEL|PRONUNCIATION|CHANGES)\b", t, flags=re.M)[0]
        mode = None
        for line in body.split("\n"):
            s = line.strip()
            if s.startswith("## ") or s.startswith(("SCREEN:", "BAR:", "HEADING:", "WORDS:", "HOOK:")):
                mode = None; continue
            if s == "NARRATION:":
                mode = "n"; continue
            if s.startswith("QUESTION:"):
                out += s[len("QUESTION:"):].split(); mode = "n"; continue
            if mode and s and not s.startswith("- "):
                out += s.split()
    else:                                                   # v2 layout: **NARRATION:** / **MEI:** / **CHALLENGER:**
        body = re.split(r"^## (?:Short|Reel|CHANGES)\b", t, flags=re.M)[0]
        for m in re.finditer(r"^\*\*(NARRATION|MEI|CHALLENGER|\[FRENCH CHALLENGER\]|\[SPANISH CHALLENGER\]):\*\*\s*(.*)$", body, re.M):
            out += m.group(2).split()
    return out


def norm_words(ws):
    out = []
    for w in ws:
        w = re.sub(r"[^\w']", "", w.lower().replace("\u2019", "'"))
        if w: out.append(w)
    return out


def word_diff(a, b):
    import difflib
    sm = difflib.SequenceMatcher(a=a, b=b, autojunk=False)
    return [(op, " ".join(a[i1:i2]), " ".join(b[j1:j2])) for op, i1, i2, j1, j2 in sm.get_opcodes() if op != "equal"]


# ---------------------------------------------------------------- pronunciation: written (captions) <-> spoken (voice)
RESPELL = {"sky tecks", "sky tecks dot com", "sequel", "sequel server", "dacks", "dax", "burt", "cog-noss", "caff-em",
           "f sixty-four", "d b two", "trunk", "max attribute"}


def pron_table(script_path, extra=None):
    t = open(script_path, encoding="utf-8").read()
    rows = []
    sec = re.search(r"^## (?:Pronunciation[^\n]*|PRONUNCIATION)\n(.*?)(?=^## |\Z)", t, re.M | re.S)
    if sec:
        for line in sec.group(1).split("\n"):
            c = [x.strip() for x in line.strip().strip("|").split("|")]
            if len(c) < 2 or not c[0] or c[0] in ("TERM", "Write / show") or set(c[0]) <= set("-: "):
                continue
            says = [re.sub(r"\s*\(.*?\)\s*", " ", x.replace('"', "")).strip() for x in c[1].split(" or ")[0].split(" / ")]
            writes = [w.strip() for w in c[0].split(" / ")]
            for k, w in enumerate(writes):
                rows.append((w, says[min(k, len(says) - 1)]))
    for w, s in (extra or []):
        rows.append((w, s))
    return rows


def is_respelling(say):
    s = say.lower()
    return s in RESPELL or sum(1 for x in s.split() if re.fullmatch(r"[a-z]", x)) >= 2 or "sky tecks" in s \
        or "cog-noss" in s or "sequel" in s or s.endswith(" point oh")


def is_hint(write, say):
    """Stress hints such as 'or-uh-kul' or 'co-a-LESS': the voice gets the word itself plus a pronunciation note."""
    return "-" in say and " " not in write and not is_respelling(say) and say.lower() != "row-level security"


GENERIC_DISPLAY = [
    (r"\bSky Tecks dot com\b", "scaitechs.com"),
    (r"\bSky Tecks\b", "SCAITECHS"),
    (r"\bD B two\b", "DB2"),
    (r"\b[Ss]equel [Ss]erver\b", "SQL SERVER"),
    (r"\bsequel\b", "SQL"),
    (r"\bCog-noss\b", "Cognos"),
]


def to_display(raw, table):
    t = raw
    pairs = sorted([(s, w) for w, s in table if is_respelling(s) and s.lower() != w.lower()], key=lambda p: -len(p[0]))
    for s, w in pairs:
        t = re.sub(r"(?<![\w-])" + re.escape(s) + r"(?![\w-])", lambda m, w=w: w, t, flags=re.I)
    for rx, rep in GENERIC_DISPLAY:
        t = re.sub(rx, rep, t)
    # remaining spelled-out letters: "P D F" -> "PDF" (two or more single capitals)
    t = re.sub(r"\b[A-Z](?: [A-Z]\b)+(?:s\b)?", lambda m: m.group(0).replace(" ", ""), t)
    return t


DIGIT = {"0": "oh", "1": "one", "2": "two", "3": "three", "4": "four", "5": "five", "6": "six", "7": "seven",
         "8": "eight", "9": "nine", "x": "x"}


def to_spoken(display, table):
    """Plain spoken transcript for Gemini (Gemini reads text, not SSML markup)."""
    t, hints, store = display, [], []

    def keep(s):
        store.append(s); return f"\u0000{len(store) - 1}\u0000"
    for w, s in sorted(table, key=lambda p: -len(p[0])):
        if s.lower() == w.lower():
            continue
        if is_hint(w, s):
            hints.append((w, s)); rep = w.capitalize() if w.isupper() else w
        else:
            rep = s
        t = re.sub(r"(?<![\w.])" + re.escape(w) + r"(?!\w)", lambda m, rep=rep: keep(rep), t)
    t = re.sub(r"\bscaitechs\.com\b", lambda m: keep("Sky Tecks dot com"), t)
    t = re.sub(r"\bSCAITECHS\b", lambda m: keep("Sky Tecks"), t)
    t = re.sub(r"\bDB2\b", lambda m: keep("D B two"), t)
    t = re.sub(r"\bSQL SERVER\b|\bSQL Server\b", lambda m: keep("sequel server"), t)
    t = re.sub(r"\bORACLE\b", lambda m: keep("Oracle"), t)
    t = re.sub(r"\b(\d+)\.(\d+|x)(?:\.(\d+|x))?(?:\.(\d+|x))?\b",
               lambda m: keep(" point ".join(DIGIT.get(g, g) if len(g) == 1 else g for g in m.groups() if g)), t)
    while "\u0000" in t:
        t = re.sub(r"\u0000(\d+)\u0000", lambda m: store[int(m.group(1))], t)
    t = t.replace("&", " and ")
    return re.sub(r"\s+", " ", t).strip(), hints


def xml_esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


# ---------------------------------------------------------------- spec helpers (renderer v3.1 element shapes)
def box(i, x, y, w, h, title="", body="", style=None, op=1.0, ts=30, bs=22, **k):
    e = {"id": i, "type": "box", "x": round(x), "y": round(y), "w": round(w), "h": round(h), "title": title, "body": body,
         "title_size": ts, "body_size": bs}
    if style: e["style"] = style
    if op != 1.0: e["opacity"] = op
    e.update(k); return e


def text(i, x, y, t, size=24, weight="SemiBold", color="#0B2361", op=1.0, **k):
    t = str(t).strip() or "\u2014"
    e = {"id": i, "type": "text", "x": round(x), "y": round(y), "text": t, "size": size, "weight": weight, "color": color}
    if op != 1.0: e["opacity"] = op
    e.update(k); return e


def arrow(i, x1, y1, x2, y2, **k):
    e = {"id": i, "type": "arrow", "x1": round(x1), "y1": round(y1), "x2": round(x2), "y2": round(y2)}
    e.update(k); return e


def row(i, x, y, w, h, cols, header=False, size=20, op=1.0):
    n = max(1, len(cols))
    e = {"id": i, "type": "row", "x": round(x), "y": round(y), "w": round(w), "h": round(h), "cols": cols,
         "widths": [w / n] * n, "header": header, "size": size}
    if op != 1.0: e["opacity"] = op
    return e


def fade(at, ids, to=1.0, dur=0.5):
    return {"at": at, "op": "fade", "ids": ids, "to": to, "dur": dur}


def clip(s, n):
    s = re.sub(r"\s+", " ", str(s or "")).strip()
    return s if len(s) <= n else s[: n - 1].rsplit(" ", 1)[0] + "\u2026"


def split_items(s):
    return [x.strip() for x in re.split(r";\s*", s or "") if x.strip()]


def grid(n, top, bottom, left=40, right=PW - 40, gap=26, cols=None):
    cols = max(1, min(n, cols or (n if n <= 3 else 2 if n == 4 else 3)))
    rows = math.ceil(n / cols)
    w = (right - left - gap * (cols - 1)) / cols
    h = min(320, (bottom - top - gap * (rows - 1)) / rows)
    y0 = top + ((bottom - top) - (rows * h + (rows - 1) * gap)) / 2
    return [(left + (k % cols) * (w + gap), y0 + (k // cols) * (h + gap), w, h) for k in range(n)]


def yaml_rows(d):
    if isinstance(d, dict):
        for v in [d] + [x for x in d.values() if isinstance(x, dict)]:
            if isinstance(v.get("columns"), list) and isinstance(v.get("rows"), list):
                return [str(c) for c in v["columns"]], [[str(x) for x in (r if isinstance(r, list) else [r])] for r in v["rows"]]
    return None


def yaml_code(d):
    if not isinstance(d, dict):
        return []
    out = []
    code = d.get("code")
    if isinstance(code, str):
        out.append(("", code))
    elif isinstance(code, dict):
        out += [(str(k), str(v)) for k, v in code.items()]
    for k in ("before", "after", "left_sql", "right_sql", "oracle_original", "wrong", "right"):
        if isinstance(d.get(k), str):
            out.append((k.replace("_sql", "").replace("_", " ").capitalize(), d[k]))
    if isinstance(d.get("extra"), str):
        out.append(("", d["extra"]))
    return out


def yaml_numbers(d):
    out = []
    if isinstance(d, dict):
        for key in ("counters", "bars", "tiles"):
            for c in d.get(key, []) or []:
                if isinstance(c, dict):
                    out.append((str(c.get("label", "")), str(c.get("value", c.get("target", c.get("threshold", "")))),
                                str(c.get("unit", "") or ""), c.get("colour") or c.get("color")))
    return out


def num(v):
    try:
        return float(re.sub(r"[^\d.]", "", v))
    except ValueError:
        return None


# ---------------------------------------------------------------- templates -> scenes
def _scene_for(ev, steps, data, ctx):
    """One renderer scene for a v3 cue. steps: [(anchor or None, attrs)] in narration order.
    Photos, B-roll and the Mei avatar are not in the repository: those cues render as text cards (preview standard)."""
    code, a = ev["code"], ev["a"]
    sid = a.get("id", code)
    head = a.get("text", "")
    d = data.get(sid) if isinstance(data, dict) else None
    chapter = ctx["chapter_label"]
    if code == "TS":
        return {"chrome": "dark", "title": head, "subtitle": TAGLINE, "kicker": a.get("series") or ctx["series"]}
    if code == "EC":
        return {"chrome": "dark", "layout": "endscreen", "title": ctx["title"],
                "subtitle": "Read the full article at www.scaitechs.com", "kicker": ctx["series"]}
    if code in ("T01", "KT", "PH", "CW"):
        sub = a.get("tag") or ""
        return {"chrome": "dark", "title": head, "subtitle": sub, "kicker": chapter}
    els, st = [], []
    title_ok = len(head) <= 52
    sc = {"chrome": "full", "title": head if title_ok else chapter, "elements": els, "steps": st}
    top = 30
    if not title_ok:
        els.append(text("hd", 40, 22, head, 32, "Bold", w=PW - 80)); top = 110
    items = [(anc, s.get("text", "")) for anc, s in steps if s.get("text")]

    def reveal(ids, anc):
        if anc:
            st.append(fade(anc, ids))

    def cards(x0, y0, x1, y1, its, style="node", cols=None, pre="st"):
        if not its:
            return
        cells = grid(len(its), y0, y1, x0, x1, cols=cols or (1 if (x1 - x0) < 900 and len(its) <= 4 else None))
        for k, ((anc, t), (x, y, w, h)) in enumerate(zip(its, cells)):
            els.append(box(f"{pre}{k}", x, y, w, h, clip(t, 90), "", style, op=DIM if anc else 1.0, ts=30 if h > 120 else 24, pad=22))
            reveal([f"{pre}{k}"], anc)

    if code == "T15":
        who = a.get("who", "").strip("[]").title() or "Challenger"
        els.append(box("who", 40, 30, 480, PH - 60, "Challenger question", who + " (AI voice)", "navy", ts=34, bs=26))
        els[:] = [e for e in els if e["id"] != "hd"]
        sc["title"] = chapter or "Question"
        els.append(box("q", 560, 30, PW - 600, PH - 60, "\u201c" + head + "\u201d", "", "blue", ts=44 if len(head) < 70 else 36, pad=40))
        els[0]["y"] = 30; els[0]["h"] = PH - 60
        return sc
    if code in ("T02", "T03"):
        first = not ctx.get("presenter_shown")
        ctx["presenter_shown"] = True
        sub = "AI presenter, SCAITECHS Academy \u00b7 DATA, ANALYTICS AND REPORTING" if first else "AI presenter"
        els.append(box("mei", 40, top, 420, PH - top - 30, "Mei", sub, "navy", ts=44, bs=24))
        main = a.get("main") or ""
        x0 = 490
        if not items:
            els.append(box("main", x0, top, PW - x0 - 40, PH - top - 30, head if title_ok else "", clip(main, 220), "blue", ts=36, bs=24))
        else:
            y0 = top
            if title_ok:
                els.append(box("main", x0, top, PW - x0 - 40, 110, head, "", "blue", ts=34)); y0 = top + 136
            cards(x0, y0, PW - 40, PH - 30, items, cols=1 if len(items) <= 3 else 2)
        if a.get("label"):
            els.append(text("lbl", x0, PH - 26, a["label"], 18, "Regular", "#7A879F"))
        return sc
    if code == "T12":
        blocks, tbl = yaml_code(d), yaml_rows(d)
        wx1 = PW - 40 if not items else 1170
        els.append({"id": "win", "type": "window", "x": 40, "y": top, "w": wx1 - 40, "h": PH - top - 50,
                    "title": (a.get("lang") or "SQL") + " \u00b7 " + ILLUSTRATIVE})
        y = top + 72; avail = PH - 70 - y
        if tbl and not blocks:
            hdr, rows = tbl
            els.append(row("th", 60, y, wx1 - 100, 54, [clip(c, 40) for c in hdr], True, 19))
            rh = min(70, (avail - 64) / max(1, len(rows[:8])) - 6)
            for k, r in enumerate(rows[:8]):
                els.append(row(f"tr{k}", 60, y + 62 + k * (rh + 6), wx1 - 100, rh, [clip(c, 60) for c in (r + [""] * len(hdr))[:len(hdr)]], False, 17))
        else:
            lines = []
            for lab, c in blocks:
                if lab: lines.append(("lab", f"-- {lab}"))
                lines += [("code", ln) for ln in str(c).rstrip("\n").split("\n")]
            if not lines:
                lines = [("code", clip(a.get("brief") or head, 110))]
            size = max(14, min(24, int(avail / max(1, len(lines)) / 1.35)))
            for k, (kind, ln) in enumerate(lines[: max(1, int(avail / (size * 1.35)))]):
                if not ln.strip():
                    continue
                els.append(text(f"cl{k}", 70, y + k * size * 1.35, ln.replace("\t", "    "), size,
                                "SemiBold" if kind == "lab" else "Regular", "#0F7FC0" if kind == "lab" else "#23355D"))
        if items:
            cards(1200, top, PW - 40, PH - 30, items, cols=1)
        els.append(text("lbl", 60, PH - 40, ILLUSTRATIVE + " \u00b7 synthetic", 18, "Regular", "#7A879F"))
        return sc
    if code in ("T06", "T07") and (yaml_rows(d) or (a.get("left") and a.get("right"))):
        tbl = yaml_rows(d)
        if tbl:
            hdr, rows = tbl
            rows = rows[:7]
            els.append(row("th", 40, top, PW - 80, 58, [clip(c, 40) for c in hdr], True, 21))
            rh = min(92, (PH - top - 100) / max(1, len(rows)) - 8)
            ancs = [anc for anc, _ in items]
            for k, r in enumerate(rows):
                anc = ancs[k] if k < len(ancs) else None
                els.append(row(f"tr{k}", 40, top + 68 + k * (rh + 8), PW - 80, rh, [clip(c, 70) for c in (r + [""] * len(hdr))[:len(hdr)]],
                               False, 19, op=DIM if anc else 1.0))
                reveal([f"tr{k}"], anc)
        else:
            h = PH - top - 30 - (100 if a.get("footer") else 0)
            L, R = a["left"].split(":", 1) + [""], a["right"].split(":", 1) + [""]
            els.append(box("L", 40, top, (PW - 120) / 2, h, L[0], L[1].strip(), "node", ts=34, bs=26))
            els.append(box("R", 80 + (PW - 120) / 2, top, (PW - 120) / 2, h, R[0], R[1].strip(), "blue", op=DIM if items else 1.0, ts=34, bs=26))
            if items: reveal(["R"], items[0][0])
            if a.get("footer"):
                els.append(box("F", 40, PH - 110, PW - 80, 80, a["footer"], "", "navy", ts=28))
        return sc
    if code == "T08" and yaml_numbers(d):
        nums = yaml_numbers(d)
        cells = grid(len(nums), top, PH - 40)
        for k, ((lab, val, unit, col), (x, y, w, h)) in enumerate(zip(nums, cells)):
            anc = items[k][0] if k < len(items) else None
            style = "red" if (col or "") == "red" else "blue" if k == len(nums) - 1 else "node"
            els.append(box(f"n{k}", x, y, w, h, f"{val} {unit}".strip(), clip(lab, 110), style, op=DIM if anc else 1.0, ts=64, bs=24))
            reveal([f"n{k}"], anc)
        els.append(text("lbl", 40, PH - 30, "Synthetic figures", 18, "Regular", "#7A879F"))
        return sc
    if code == "T09":
        vals = [(lab, num(v), v, u) for lab, v, u, _ in yaml_numbers(d)]
        if vals and all(v is not None for _, v, _, _ in vals):
            mx = max(v for _, v, _, _ in vals) or 1
            n = len(vals); slot = (PW - 200) / n; bw = min(260, slot - 40); base = PH - 90
            for k, (lab, v, sval, unit) in enumerate(vals):
                x = 100 + k * slot + (slot - bw) / 2
                h = max(24, (base - top - 40) * v / mx)
                anc = items[k][0] if k < len(items) else None
                els.append(box(f"b{k}", x, base - h, bw, h, f"{sval} {unit}".strip(), "", "blue" if k == n - 1 else "node", op=DIM if anc else 1.0, ts=28))
                els.append(text(f"bl{k}", x, base + 10, clip(lab, 40), 19, "Regular", "#3A4A68", w=bw + 30))
                reveal([f"b{k}"], anc)
            els.append(text("lbl", 40, PH - 30, "Synthetic, illustrative", 18, "Regular", "#7A879F"))
            return sc
    if code in ("T04", "T05", "T14"):
        nodes = []
        if a.get("from") and a.get("to"):
            nodes = [a["from"]] + split_items(a.get("steps", "")) + [a["to"]]
        elif isinstance(d, dict) and isinstance(d.get("layers"), list):
            nodes = [str(x) for x in d["layers"]]
        elif a.get("items"):
            nodes = split_items(a["items"])
        nodes = [(items[k][0] if k < len(items) else None, t) for k, t in enumerate(nodes)] if nodes else items
        if nodes:
            nodes = nodes[:6]
            n = len(nodes); gap = 48; w = (PW - 80 - gap * (n - 1)) / n; h = min(380, PH - top - 60); y = top + (PH - top - 30 - h) / 2
            for k, (anc, t) in enumerate(nodes):
                x = 40 + k * (w + gap)
                hd, _, bd = t.partition(":")
                els.append(box(f"f{k}", x, y, w, h, clip(hd, 60), clip(bd, 90), "blue" if k == n - 1 else "node",
                               op=DIM if anc else 1.0, ts=28 if w > 300 else 22, bs=20))
                reveal([f"f{k}"], anc)
                if k < n - 1:
                    els.append(arrow(f"a{k}", x + w + 4, y + h / 2, x + w + gap - 4, y + h / 2))
            return sc
    if code == "T13":
        its = (split_items(a.get("items", "")) or [t for _, t in items])[:8]
        ancs = [anc for anc, _ in items]
        cells = grid(len(its), top, PH - 30, cols=1 if len(its) <= 4 else 2)
        for k, (t, (x, y, w, h)) in enumerate(zip(its, cells)):
            anc = ancs[k] if k < len(ancs) else None
            els.append(box(f"k{k}", x, y, w, min(h, 120), "\u2713   " + clip(t, 80), "", "green", op=DIM if anc else 1.0, ts=28, align="left", pad=28))
            reveal([f"k{k}"], anc)
        if its:
            return sc
    if code == "T11":
        half = (PW - 120) / 2
        els.append(box("w", 40, top, half, PH - top - 30, "\u26a0  " + (head if title_ok else "Pitfall"), clip(a.get("brief", ""), 160), "red", ts=34, bs=24))
        if a.get("fix"):
            els.append(box("fx", 80 + half, top, half, PH - top - 30, a["fix"], "", "blue", op=DIM if items else 1.0, ts=34))
            if items: reveal(["fx"], items[-1][0])
        return sc
    # generic: cards from the step texts, or the brief
    if items:
        cards(40, top, PW - 40, PH - 30, items)
    else:
        els.append(box("main", 40, top, PW - 80, PH - top - 30, head if title_ok else "", clip(a.get("brief") or a.get("main") or "", 220), "blue", ts=40, bs=26))
    return sc


# ---------------------------------------------------------------- long video
def unique_anchor(dwords, k):
    """Shortest phrase starting at display word k whose FIRST occurrence in the section text is at word k."""
    full = " ".join(dwords).lower()
    for n in range(3, 18):
        ph = " ".join(dwords[k:k + n])
        if not ph:
            return None
        i = full.find(ph.lower())
        if i >= 0 and (i == 0 or full[i - 1] == " ") and len(full[:i].split()) == k:
            return ph
        if k + n >= len(dwords):
            break
    return None


def freeze(spec):
    """Copy of a scene with every element in its final state (used when a scene runs on into the next turn)."""
    c = json.loads(json.dumps(spec))
    c["start"] = "start"; c["join_prev"] = True; c["steps"] = []
    for el in c.get("elements", []):
        if el.get("opacity") == DIM:
            el.pop("opacity")
    return c


def build_long(ep_dir, cfg, cues, table, problems, notes):
    words, events, turns, data = cues["words"], cues["events"], cues["turns"], cues["data"]
    chap_labels = {}
    for ev in events:
        if ev["kind"] == "scene" and ev["code"] == "CW":
            chap_labels[int(ev["a"].get("chapter", "0") or 0)] = re.sub(r"^Chapter \d+\s*-\s*", "", ev["a"].get("text", ""))
    for ev in events:
        if ev["kind"] == "chapter":
            chap_labels.setdefault(ev["n"], ev["title"])
    secs = []
    for k, t in enumerate(turns):
        raw = " ".join(words[t["start"]:t["end"]])
        disp = to_display(raw, table)
        spoken, hints = to_spoken(raw, table)
        secs.append({"id": f"{k + 1:02d}", "speaker": t["speaker"], "chapter_n": t["chapter"], "raw": raw, "display": disp,
                     "spoken": spoken, "hints": hints, "start": t["start"], "end": t["end"], "scenes": [],
                     "chapter": chap_labels.get(t["chapter"]) or None})
    if len(secs) > 98:
        problems.append(f"{len(secs)} sections: more than the renderer's two-digit ids allow")

    def locate(pos):
        for s in secs:
            if s["start"] <= pos < s["end"]:
                return s, pos - s["start"]
        return None, None

    def disp_index(s, k):
        return len(to_display(" ".join(s["raw"].split()[:k]), table).split()) if k else 0

    ctx = {"series": cfg["series"], "title": cfg["title"], "chapter_label": ""}
    scene_evs = [e for e in events if e["kind"] == "scene" and e["code"] != "CW"]
    step_evs = [e for e in events if e["kind"] == "step"]
    chap_evs = [e for e in events if e["kind"] == "chapter"]
    total_steps = anchored = 0
    for j, ev in enumerate(scene_evs):
        end_pos = scene_evs[j + 1]["pos"] if j + 1 < len(scene_evs) else len(words)
        cur = [c for c in chap_evs if c["pos"] <= ev["pos"]]
        ctx["chapter_label"] = chap_labels.get(cur[-1]["n"], "") if cur else ""
        s0, k0 = locate(ev["pos"])
        if s0 is None:
            notes.append(f"scene {ev['a'].get('id')} after the last spoken word: shown in the end hold only"); continue
        st = []          # (section, anchor) per step
        for e in step_evs:
            if not (ev["pos"] <= e["pos"] < end_pos):
                continue
            total_steps += 1
            se, ke = locate(e["pos"])
            anc = None
            if se is not None:
                di = disp_index(se, ke)
                anc = "start" if di == 0 else unique_anchor(se["display"].split(), di)
            if anc:
                anchored += 1
            else:
                notes.append(f"scene {ev['a'].get('id')} step {e['a'].get('step')}: no unique anchor, shown from the scene start")
            st.append((se, anc, e["a"]))
        spec = scene_for(ev, [(anc if se is s0 else None, a) for se, anc, a in st], data, ctx)
        di0 = disp_index(s0, k0)
        start = "start" if not di0 else unique_anchor(s0["display"].split(), di0)
        if start is None:
            notes.append(f"scene {ev['a'].get('id')}: no unique start phrase, starts with its turn"); start = "start"
        spec["start"] = start; spec["_cue"] = ev["a"].get("id", ev["code"])
        s0["scenes"].append(spec)
        # the scene runs on into later turns until the next cue
        for s in secs:
            if ev["pos"] < s["start"] < end_pos:
                later = [(anc, a) for se, anc, a in st if se is s]
                if later:
                    c = scene_for(ev, [(anc if (se is s) else None, a) for se, anc, a in st], data, dict(ctx, presenter_shown=True))
                    lit_here = {i for x in c.get("steps", []) for i in x.get("ids", [])}
                    for el in c.get("elements", []):
                        if el.get("opacity") == DIM and el["id"] not in lit_here:
                            el.pop("opacity")
                    c["start"] = "start"; c["join_prev"] = True
                else:
                    c = freeze(spec)
                c["_cue"] = spec["_cue"] + "+"
                s["scenes"].append(c)
    last = None
    for s in secs:
        if not s["scenes"] or s["scenes"][0]["start"] != "start":
            if last is None:
                problems.append(f"section {s['id']}: no scene at its start")
            else:
                c = freeze(last); c["_cue"] = last.get("_cue", "").rstrip("+") + "+"
                s["scenes"].insert(0, c)
        last = s["scenes"][-1] if s["scenes"] else last
        for i, sc in enumerate(s["scenes"]):
            sc["end"] = s["scenes"][i + 1]["start"] if i + 1 < len(s["scenes"]) else "end"
    # SSML parts: <= PART_WORDS words, never two different challengers in one part, cut at turn boundaries
    part, words_in, chal, assign = 1, 0, None, []
    for k, s in enumerate(secs):
        wc = len(s["spoken"].split())
        sp = None if s["speaker"] == "Mei" else s["speaker"]
        if k and (words_in + wc > PART_WORDS or (sp and chal and sp != chal)):
            part += 1; words_in = 0; chal = None
        words_in += wc
        chal = sp or chal
        assign.append(part)
    nparts = max(assign)
    narr = cfg["narration"]
    L = [f"# {cfg['title']}", "",
         f"{cfg['series']}. {cfg['name']}, built by tools/cues_v3.py from {cfg['cues']} (word for word) and {cfg['script']}.",
         "Presenter Mei (AI-generated), voice Gemini Aoede (free tier). Challenger questions: "
         + ", ".join(f"{k.title()} = Gemini {v}" for k, v in cfg.get("speakers", {}).items()) + " (provisional voices; names not approved).",
         "Captions show the narration column (written forms); the voice reads ssml/ (spoken forms from the script's pronunciation table).", "",
         "| # | Section | Start | Length | SSML part | Narration (as captions show it) | On screen |", "|---|---|---|---|---|---|---|"]
    tim = {"_note": f"Estimated at ~{WPM} wpm plus pauses; replaced by measured timings once the narration exists."}
    t = 0.0
    for s, p in zip(secs, assign):
        d = round(len(s["display"].split()) / WPM * 60 + 0.4, 1)
        tim[s["id"]] = d
        who = "" if s["speaker"] == "Mei" else f"{s['speaker'].title()} question; "
        L.append(f"| {s['id']} | {s['chapter'] or 'Title'} | {int(t // 60)}:{int(t % 60):02d} | {int(d // 60)}:{int(d % 60):02d} | {p} | "
                 f"{s['display'].replace('|', '/')} | {who}{' '.join(x.get('_cue', '') for x in s['scenes'])} |")
        t += d
    hold = float(cfg.get("hold", 4.0)); tim["99"] = hold
    total = t + hold
    open(os.path.join(ep_dir, "script.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
    json.dump(tim, open(os.path.join(ep_dir, "timings_est.json"), "w"), indent=1)
    sd = os.path.join(ep_dir, "ssml"); os.makedirs(sd, exist_ok=True)
    for f in os.listdir(sd):
        if f.endswith(".ssml"): os.remove(os.path.join(sd, f))
    hints = {}
    for s in secs:
        for w, h in s["hints"]: hints[w] = h
    for p in range(1, nparts + 1):
        body = [f'    <!-- Section {s["id"]}: {s["chapter"] or "Title"} ({s["speaker"]}) -->\n    <p speaker="{s["speaker"]}">{xml_esc(s["spoken"])}</p>'
                for s, a in zip(secs, assign) if a == p]
        open(os.path.join(sd, f"{narr}_part{p}.ssml"), "w", encoding="utf-8").write(
            f'<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="en-GB">\n'
            f'  <!-- {cfg["name"]}, part {p} of {nparts}. Gemini TTS (free tier), Mei = Aoede; spoken forms. Built by tools/cues_v3.py. -->\n'
            + "\n".join(body) + "\n</speak>\n")
    S = [{"id": s["id"], "chapter": s["chapter"], "scenes": [{k: v for k, v in sc.items() if not k.startswith("_")} for sc in s["scenes"]]}
         for s in secs]
    S.append({"id": "99", "narration": "", "hold": hold, "chapter": None,
              "scenes": [{"chrome": "dark", "layout": "endscreen", "title": cfg["title"],
                          "subtitle": "Read the full article at www.scaitechs.com", "kicker": cfg["series"]}]})
    json.dump({"series_label": cfg["series"], "theme": cfg["theme"], "script": "script.md", "sections": S},
              open(os.path.join(ep_dir, "spec.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    json.dump(episode_json(cfg, f"audio/{narr}_part{{n}}.mp3", hints), open(os.path.join(ep_dir, "episode.json"), "w"), indent=1, ensure_ascii=False)
    return {"sections": len(secs), "parts": nparts, "words": sum(len(s["display"].split()) for s in secs),
            "est_seconds": round(total, 1), "steps": total_steps, "steps_anchored": anchored,
            "scenes": len(scene_evs), "secs": secs}


def episode_json(cfg, parts, hints, **extra):
    e = {"name": cfg["name"], "title": cfg["title"], "spec": "spec.json", "script": "script.md", "timings": "timings_est.json",
         "ssml_dir": "ssml", "audio_dir": "audio", "parts": parts, "max_seconds": cfg.get("max_seconds", 900),
         "presenter": "MEI", "engine": "gemini", "gemini_strict": True, "series": cfg.get("series_code", ""),
         "theme": cfg["theme"], "gemini_speakers": cfg.get("speakers", {}), "gemini_hints": hints,
         "narration_locked": True,
         "publish_hold": "G1: nothing goes live before Flavio approves the preview (remake/mei-v3, 21 Dec 2026)"}
    e.update(extra)
    return e


# ---------------------------------------------------------------- short and reel (renderer/reel.py)
def parse_shortreel(path):
    t = open(path, encoding="utf-8").read() + "\n## END\n"
    out = {}
    for kind in ("SHORT", "REEL"):
        m = re.search(rf"^## {kind}\n(.*?)(?=^## )", t, re.M | re.S)
        if not m:
            continue
        b = m.group(1)
        hook = re.search(r"^HOOK:\s*(.*)$", b, re.M)
        nar = re.search(r"^NARRATION:\s*\n(.*?)(?=^SCREEN:|\Z)", b, re.M | re.S)
        scr = re.search(r"^SCREEN:\s*(\S+)", b, re.M)
        items = [[x.strip() for x in l[2:].split("|")] for l in b.split("\n") if l.startswith("- ")]
        paras = [re.sub(r"\s+", " ", p).strip() for p in re.split(r"\n", nar.group(1).strip()) if p.strip()] if nar else []
        out[kind] = {"hook": hook.group(1).strip() if hook else "", "paras": paras, "screen": scr.group(1) if scr else "cards", "items": items}
    return out


def sentences(s):
    return [x.strip() for x in re.split(r"(?<=[.?!])\s+(?=[A-Z\"'\u201c])", s) if x.strip()]


def build_cut(ep_dir, cfg, kind, sr, table, problems):
    """reel.json for renderer/reel.py (hook, title, chapters, why, cta): one SSML paragraph each, word for word."""
    folder = os.path.join(ep_dir, kind.lower())
    os.makedirs(os.path.join(folder, "ssml"), exist_ok=True)
    paras = list(sr["paras"])
    if len(paras) == 1:                       # one paragraph: its last sentence is the call to the full video
        ss = sentences(paras[0])
        paras = [" ".join(ss[:-1]), ss[-1]] if len(ss) > 1 else paras
    if len(paras) < 2:
        problems.append(f"{kind}: fewer than two narration paragraphs"); return None
    cta, bodyp = paras[-1], paras[:-1]
    if len(bodyp) == 1:                       # reel: one paragraph, split into sentences
        ss = sentences(bodyp[0])
        if len(ss) < 4:
            problems.append(f"{kind}: too few sentences"); return None
        hook, title_p, why, mid = ss[0], ss[1], ss[-1], ss[2:-1]
        n = 2 if len(mid) >= 4 else 1
        size = math.ceil(len(mid) / n)
        chunks = [" ".join(mid[i:i + size]) for i in range(0, len(mid), size)]
    else:
        ss = sentences(bodyp[0])
        hook, title_p = ss[0], " ".join(ss[1:])
        chunks, why = bodyp[1:-1], bodyp[-1]
        if not chunks:
            chunks, why = [bodyp[-1]], ""
    if not title_p:
        problems.append(f"{kind}: first paragraph has one sentence only"); return None
    items = sr["items"] or [["Key point", "", ""]]
    chapters = []
    for k, ch in enumerate(chunks):
        if sr["screen"] == "flow" and len(items) >= 3:
            vis = {"type": "flow", "items": [{"title": x[0], "body": x[1] if len(x) > 1 else ""} for x in items[:5]]}
        elif k % 2 == 0 or len(items) < 2:
            vis = {"type": "cards", "items": [{"title": x[0], "body": x[1] if len(x) > 1 else ""} for x in items[:4]]}
        else:
            vis = {"type": "checklist", "items": [{"title": x[0], "body": ""} for x in items[:4]]}
        chapters.append({"title": clip(items[k % len(items)][0], 30), "narration": to_display(ch, table), "visual": vis})
    texts = [hook, title_p, *chunks] + ([why] if why else []) + [cta]
    if not why:
        problems.append(f"{kind}: no closing paragraph before the call to action")
    disp = [to_display(x, table) for x in texts]
    spoken = [to_spoken(x, table)[0] for x in texts]
    name = f"{cfg['name']}_{kind.title()}_v1.1"
    nname = f"{cfg['code']}_{kind.title()}_Narration_v1.1"
    reel = {"name": name, "episode": cfg["name"], "title": cfg["title"], "series": cfg["series"], "episode_label": "",
            "theme": cfg["theme"], "presenter": "MEI", "engine": "gemini", "style": 2,
            "hook": disp[0], "chapters": chapters, "why": disp[-2], "cta": "Full video on scaitechs.com",
            "disclaimer": "General information only, not professional advice. All examples are synthetic. \u00a9 SCAITECHS LTD.",
            "avatar": {"engine": "none", "label": "AI presenter (Mei, AI-generated)", "segments": []},
            "max_seconds": 179 if kind == "SHORT" else 75, "locked": True,
            "on_screen_hook": sr["hook"], "source": f"{cfg['shortreel']} ## {kind} (word for word)"}
    json.dump(reel, open(os.path.join(folder, "reel.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    for f in os.listdir(os.path.join(folder, "ssml")):
        if f.endswith(".ssml"): os.remove(os.path.join(folder, "ssml", f))
    # reel.py takes captions from the SSML paragraphs (the text inside <sub>), tts.py's Gemini path reads the alias
    body = "\n".join(f'    <p speaker="Mei"><sub alias="{xml_esc(sp)}">{xml_esc(dd)}</sub></p>' for dd, sp in zip(disp, spoken))
    open(os.path.join(folder, "ssml", f"{nname}_part1.ssml"), "w", encoding="utf-8").write(
        f'<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="en-GB">\n'
        f'  <!-- {name}, {kind.lower()} narration, part 1 of 1. Gemini Aoede (free tier). Built by tools/cues_v3.py; locked. -->\n'
        f'{body}\n</speak>\n')
    ej = episode_json(cfg, f"audio/{nname}_part{{n}}.mp3", {}, name=name)
    for k in ("spec", "script", "timings"):
        ej.pop(k, None)
    ej["max_seconds"] = reel["max_seconds"]
    json.dump(ej, open(os.path.join(folder, "episode.json"), "w"), indent=1, ensure_ascii=False)
    sys.path.insert(0, os.path.join(ROOT, "renderer"))
    import teaser
    np_ = len(teaser.ssml_paragraphs(os.path.join(folder, "ssml", f"{nname}_part1.ssml")))
    if np_ != len(chapters) + 4:
        problems.append(f"{kind}: {np_} SSML paragraphs, reel.py needs {len(chapters) + 4} (hook, title, chapters, why, cta)")
    src, got = norm_words(" ".join(paras).split()), norm_words(" ".join(texts).split())
    if src != got:
        problems.append(f"{kind}: narration differs from the source ({len(word_diff(src, got))} differences)")
    words = sum(len(x.split()) for x in disp)
    return {"words": words, "paragraphs": len(texts), "est_seconds": round(words / 2.45 + 2, 1)}


# ---------------------------------------------------------------- driver
def build(ep_dir, write_checks=True):
    ep_dir = os.path.abspath(ep_dir)
    cfg = json.load(open(os.path.join(ep_dir, "build.json"), encoding="utf-8"))
    src = os.path.join(ep_dir, "source_v3")
    problems, notes = [], []
    cues = parse_cues(os.path.join(src, cfg["cues"]))
    table = pron_table(os.path.join(src, cfg["script"]), [tuple(x) for x in cfg.get("extra_pronunciation", [])])
    a = norm_words(cues["words"]); b = norm_words(script_spoken(os.path.join(src, cfg["script"])))
    diffs = word_diff(b, a)
    if diffs:
        problems.append(f"narration differs from {cfg['script']} in {len(diffs)} places: "
                        + "; ".join(f"{op}: script '{x}' / plan '{y}'" for op, x, y in diffs[:6]))
    labels = sorted({t["speaker"] for t in cues["turns"]})
    for sp in labels:
        if sp != "Mei" and sp not in cfg.get("speakers", {}):
            problems.append(f"speaker {sp} has no Gemini voice in build.json")
    res = build_long(ep_dir, cfg, cues, table, problems, notes)
    leaks = []
    for s in res["secs"]:
        for rx in (r"\bSky Tecks\b", r"\bD B two\b", r"\bsequel\b", r"\bM R I\b", r"\bB I\b", r"\bCog-noss\b"):
            if re.search(rx, s["display"]): leaks.append(f"{s['id']} caption: {rx}")
        for rx in (r"\bDB2\b", r"\bSCAITECHS\b", r"\bSQL SERVER\b", r"\bORACLE\b"):
            if re.search(rx, s["spoken"]): leaks.append(f"{s['id']} voice: {rx}")
    if leaks:
        problems.append("written/spoken forms: " + "; ".join(leaks[:8]))
    rows = {}
    for line in open(os.path.join(ep_dir, "script.md"), encoding="utf-8"):
        c = [x.strip() for x in line.strip().strip("|").split("|")]
        if line.startswith("|") and len(c) >= 7 and re.fullmatch(r"\d\d", c[0]):
            rows[c[0]] = c[5].lower()
    bad = []
    spec = json.load(open(os.path.join(ep_dir, "spec.json"), encoding="utf-8"))
    for sec in spec["sections"]:
        if sec["id"] == "99": continue
        if not sec["scenes"] or sec["scenes"][0].get("start") != "start":
            bad.append(f"{sec['id']}: first scene does not start with the turn")
        for sc in sec["scenes"]:
            for an in [sc.get("start"), sc.get("end")] + [x.get("at") for x in sc.get("steps", [])]:
                if an in (None, "start", "end"): continue
                if an.lower() not in rows[sec["id"]]: bad.append(f"{sec['id']}: {an!r}")
            ids = {e["id"] for e in sc.get("elements", [])}
            for x in sc.get("steps", []):
                bad += [f"{sec['id']}: step id {i} missing" for i in x.get("ids", []) if i not in ids]
    if bad:
        problems.append("anchors: " + "; ".join(bad[:8]))
    if res["est_seconds"] > cfg.get("max_seconds", 900):
        notes.insert(0, f"estimate {res['est_seconds']} s is over max_seconds {cfg.get('max_seconds', 900)}: measure the real narration")
    sr = parse_shortreel(os.path.join(src, cfg["shortreel"]))
    cuts = {}
    for kind in ("SHORT", "REEL"):
        if kind in sr:
            cuts[kind.lower()] = build_cut(ep_dir, cfg, kind, sr[kind], table, problems)
        else:
            problems.append(f"{kind} block missing in {cfg['shortreel']}")
    out = {"episode": cfg["name"], "sections": res["sections"], "ssml_parts": res["parts"], "words": res["words"],
           "est_runtime": f"{int(res['est_seconds'] // 60)}:{res['est_seconds'] % 60:04.1f}", "scenes": res["scenes"],
           "steps": res["steps"], "steps_anchored": res["steps_anchored"], "speakers": labels,
           "word_for_word_vs_script": "PASS" if not diffs else f"FAIL ({len(diffs)})",
           "short": cuts.get("short"), "reel": cuts.get("reel"),
           "problems": problems, "notes": notes[:40], "result": "PASS" if not problems else "FAIL"}
    if write_checks:
        json.dump(out, open(os.path.join(ep_dir, "checks.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    return out


def main():
    if len(sys.argv) < 3 or sys.argv[1] not in ("build", "check"):
        raise SystemExit(__doc__)
    rc = 0
    for ep in sys.argv[2:]:
        if sys.argv[1] == "check":
            tmp = tempfile.mkdtemp()
            dst = os.path.join(tmp, os.path.basename(os.path.abspath(ep)))
            shutil.copytree(ep, dst, ignore=shutil.ignore_patterns("audio", "*.mp3", "*.srt"))
            r = build(dst, write_checks=False)
            shutil.rmtree(tmp, ignore_errors=True)
        else:
            r = build(ep)
        print(json.dumps({k: v for k, v in r.items() if k != "notes"}, ensure_ascii=False))
        rc |= r["result"] != "PASS"
    sys.exit(rc)


if __name__ == "__main__":
    main()
