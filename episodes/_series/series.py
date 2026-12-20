#!/usr/bin/env python3
"""Series builder for "Maximo Application Suite 9 Integration" (Episodes 2 to 5).

Each episode folder holds content.py (sections: chapter, narration, visual) and a make_spec.py that calls build().
build() writes, from that one source:
  script.md            renderer table (section, part, narration = captions, on-screen notes)
  ssml/<name>_partN.ssml   narration for Azure AI Speech, en-GB-RyanNeural, pronunciation fixed by SSML
  timings_est.json     estimated timings (~145 wpm), replaced by measured timings after recording
  spec.json            scenes for renderer v3.1 (title card, chapter bar labels, end card)
  episode.json         factory settings (name, parts pattern, 14:00 hard limit)
House rules: British English, product names in full, synthetic examples only, inactive elements at 48% opacity,
title card first (title, company, "Episode n of 5"), last ~20 s clear for YouTube end-screen elements.
"""
import json, math, os, re, sys

WPM = 145
SERIES = "Maximo Application Suite 9 · Integration"

# ---------------------------------------------------------------- pronunciation (SSML)
SUBS = [  # longest first; applied to narration text to build SSML
    (r"www\.scaitechs\.com", '<sub alias="www dot sky techs dot com">www.scaitechs.com</sub>'),
    (r"scaitechs\.com", '<sub alias="sky techs dot com">scaitechs.com</sub>'),
    (r"SCAITECHS", '<sub alias="SKY-techs">SCAITECHS</sub>'),
    (r"Maximo Application Suite (\d+)\.(\d+)", r'<sub alias="Maximo Application Suite \1 point \2">Maximo Application Suite \1.\2</sub>'),
    (r"Maximo Manage (\d+)\.(\d+)", r'<sub alias="Maximo Manage \1 point \2">Maximo Manage \1.\2</sub>'),
    (r"Manage (\d+)\.(\d+)", r'<sub alias="Manage \1 point \2">Manage \1.\2</sub>'),
    (r"Maximo 7\.6\.1\.2\b", '<sub alias="Maximo seven point six point one point two">Maximo 7.6.1.2</sub>'),
    (r"Maximo 7\.6\.1\b", '<sub alias="Maximo seven point six point one">Maximo 7.6.1</sub>'),
    (r"Maximo 7\.6\.0\.(\d)\b", r'<sub alias="Maximo seven point six point zero point \1">Maximo 7.6.0.\1</sub>'),
    (r"Maximo 7\.6(?![.\d])", '<sub alias="Maximo seven point six">Maximo 7.6</sub>'),
    (r"\b7\.6\b", '<sub alias="seven point six">7.6</sub>'),
    (r"\bTLS 1\.2\b", '<say-as interpret-as="characters">TLS</say-as> <sub alias="one point two">1.2</sub>'),
    (r"/maximo/api", '<sub alias="slash maximo slash A P I">/maximo/api</sub>'),
    (r"/maxrest", '<sub alias="slash max rest">/maxrest</sub>'),
    (r"\bMxLoader\b", '<sub alias="M X Loader">MxLoader</sub>'),
    (r"\bMAXAUTH\b", '<sub alias="max auth">MAXAUTH</sub>'),
    (r"\bMXAPI\b", '<sub alias="M X A P I">MXAPI</sub>'),
    (r"\bBMXAA\b", '<say-as interpret-as="characters">BMXAA</say-as>'),
    (r"\bOAuth\b", '<sub alias="oh auth">OAuth</sub>'),
    (r"\bOpenShift\b", '<sub alias="Open Shift">OpenShift</sub>'),
    (r"\bAppPoints\b", '<sub alias="App Points">AppPoints</sub>'),
    (r"\bRACI\b", '<sub alias="racy">RACI</sub>'),
    (r"\bSOAP\b", '<sub alias="soap">SOAP</sub>'),
    (r"\bDNS\b", '<say-as interpret-as="characters">DNS</say-as>'),
    (r"\bJSON\b", '<phoneme alphabet="ipa" ph="ˈdʒeɪsən">JSON</phoneme>'),
    (r"\bKafka\b", '<phoneme alphabet="ipa" ph="ˈkæfkə">Kafka</phoneme>'),
    (r"\bidempotency\b", '<phoneme alphabet="ipa" ph="ˌaɪdɛmˈpəʊtənsi">idempotency</phoneme>'),
    (r"\bidempotent\b", '<phoneme alphabet="ipa" ph="ˌaɪdɛmˈpəʊtənt">idempotent</phoneme>'),
    (r"\b401\b", '<sub alias="four oh one">401</sub>'),
    (r"\b403\b", '<sub alias="four oh three">403</sub>'),
    (r"\brunbook\b", '<sub alias="run book">runbook</sub>'),
    (r"\b[Gg]o-live\b", r'<phoneme alphabet="ipa" ph="ˌɡəʊ ˈlaɪv">\g<0></phoneme>'),
    (r"\bGit\b", '<phoneme alphabet="ipa" ph="ɡɪt">Git</phoneme>'),
    (r"\bMaximo\b", '<phoneme alphabet="ipa" ph="ˈmæksɪməʊ">Maximo</phoneme>'),
]
LETTERS = ["APIs", "API", "MIF", "JMS", "TLS", "SFTP", "FTP", "PGP", "OIDC", "PEM", "HTTPS", "HTTP", "CSV", "XML", "EAR",
           "RMI", "IBM", "MQ", "IP", "ID", "IDs", "UK", "ES", "PC", "IC", "INT", "MX"]

def to_ssml(text):
    # protect placeholders so later rules never touch inserted markup
    store = []
    def keep(m_or_s):
        store.append(m_or_s); return f"\u0000{len(store) - 1}\u0000"
    t = text.replace("&", "and")
    for pat, rep in SUBS:
        t = re.sub(pat, lambda m: keep(m.expand(rep)), t)
    for w in sorted(LETTERS, key=len, reverse=True):
        if w == "APIs":
            t = re.sub(r"\bAPIs\b", lambda m: keep('<say-as interpret-as="characters">API</say-as>s'), t)
        else:
            t = re.sub(rf"\b{w}\b", lambda m: keep(f'<say-as interpret-as="characters">{m.group(0)}</say-as>'), t)
    t = re.sub(r":\s", lambda m: keep(':<break time="250ms"/> '), t)
    t = re.sub(r"(?<=[.?!])\s+(?=[A-Z0-9\u0000])", lambda m: keep(' <break time="350ms"/> '), t)
    while "\u0000" in t:
        t = re.sub(r"\u0000(\d+)\u0000", lambda m: store[int(m.group(1))], t)
    return t

# ---------------------------------------------------------------- spec helpers (same shapes as video01_v3/make_spec.py)
def box(i, x, y, w, h, title="", body="", style=None, op=None, ts=None, bs=None, groups=None, **k):
    e = {"id": i, "type": "box", "x": x, "y": y, "w": w, "h": h, "title": title, "body": body}
    if style: e["style"] = style
    if op is not None: e["opacity"] = op
    if ts: e["title_size"] = ts
    if bs: e["body_size"] = bs
    if groups: e["groups"] = groups
    e.update(k); return e
def arrow(i, x1, y1, x2, y2, op=None, **k):
    e = {"id": i, "type": "arrow", "x1": x1, "y1": y1, "x2": x2, "y2": y2}
    if op is not None: e["opacity"] = op
    e.update(k); return e
def text(i, x, y, t, size=24, weight="SemiBold", color="#0B2361", op=None, **k):
    e = {"id": i, "type": "text", "x": x, "y": y, "text": t, "size": size, "weight": weight, "color": color}
    if op is not None: e["opacity"] = op
    e.update(k); return e
def fade(at, ids, to=1, dur=0.5): return {"at": at, "op": "fade", "ids": ids, "to": to, "dur": dur}
def spot(at, group, ids, frame=True, dur=0.5): return {"at": at, "op": "spotlight", "group": group, "ids": ids, "frame": frame, "dur": dur}
def cam(at, fit, maxz=1.3, dur=1.4, **k):
    d = {"at": at, "op": "camera", "fit": fit, "maxz": maxz, "dur": dur}; d.update(k); return d

PW, PH = 1760, 698   # panel size (full chrome) in world units

# ---------------------------------------------------------------- visual layouts
DIM = 0.48   # house standard: every element is on screen from the start, inactive ones at 48%, lit on its narration cue

def v_cards(sid, v):
    """Grid of cards revealed one per anchor; the newest is spotlighted, the rest held at 48%; all undimmed at the end."""
    items = v["items"]; n = len(items); cols = v.get("cols") or (n if n <= 3 else 2 if n == 4 else 3)
    rows = math.ceil(n / cols); g = 30
    w = (PW - 100 - g * (cols - 1)) / cols; h = min(400 if rows == 1 else 300, (PH - 80 - g * (rows - 1)) / rows)
    top = (PH - (rows * h + (rows - 1) * g)) / 2
    els, steps, grp = [], [], f"g{sid}"
    ts = 36 if h >= 280 else 30; bs = 27 if h >= 280 else 23
    for k, it in enumerate(items):
        x = 50 + (k % cols) * (w + g); y = top + (k // cols) * (h + g)
        els.append(box(f"c{k}", round(x), round(y), round(w), round(h), it["t"], it.get("b", ""), it.get("s"),
                       op=DIM if it.get("at") else 1, ts=ts, bs=bs, groups=[grp], pad=26))
    shown = []
    for k, it in enumerate(items):
        if it.get("at"):
            steps.append(fade(it["at"], [f"c{k}"])); shown.append(k)
            if v.get("spot", True) and len(shown) > 1: steps.append(spot(it["at"], grp, [f"c{k}"]))
    if v.get("spot", True) and len(shown) > 1:
        steps.append({"at": v.get("undim", "end -2.0s"), "op": "undim", "group": grp})
    if v.get("note"): els.append(text("note", 50, PH - 40, v["note"], 20, "Regular", "#7A879F"))
    return els, steps, None

def v_flow(sid, v):
    """Left-to-right flow with arrows; each node lit at its anchor; camera pans when the flow is wider than the panel."""
    nodes = v["nodes"]; n = len(nodes); gap = 70
    fit_w = (PW - 120 - gap * (n - 1)) / n
    w = min(520, fit_w) if n <= 5 else v.get("w", 300)          # up to five nodes always fit without panning
    world_w = max(PW, 60 + n * w + (n - 1) * gap + 60)
    h = v.get("h", 320 if v.get("band") else 380)
    y = v.get("y", 60 if v.get("band") else (PH - h) / 2)
    els, steps, grp = [], [], f"f{sid}"
    for k, nd in enumerate(nodes):
        x = 60 + k * (w + gap)
        els.append(box(f"n{k}", round(x), round(y), round(w), h, nd["t"], nd.get("b", ""), nd.get("s"), op=0.48 if nd.get("at") else 1,
                       ts=32 if w >= 360 else 28, bs=24 if w >= 360 else 21, groups=[grp], pad=24))
        if k < n - 1: els.append(arrow(f"a{k}", x + w + 6, y + h / 2, x + w + gap - 6, y + h / 2, groups=[grp]))
    if v.get("band"):
        b = v["band"]; els.append(box("band", 60, y + h + 60, world_w - 120, 170, b["t"], b.get("b", ""), b.get("s", "dashed"), op=DIM, ts=28, bs=22))
        steps_band = [fade(b["at"], ["band"])]
    else: steps_band = []
    pan = world_w > PW + 1
    if pan: steps.append(cam("start", [f"n{k}" for k in range(min(n, 4))], 1.0, 0.01, padx=60, clamp=False))
    for k, nd in enumerate(nodes):
        if nd.get("at"):
            steps.append(spot(nd["at"], grp, [f"n{k}"]))
            if pan: steps.append(cam(nd["at"], [f"n{j}" for j in range(max(0, k - 2), min(n, k + 2))], 1.0, 1.4, padx=60))
    if pan: steps.append(cam(v.get("zoomout", "end -3.0s"), "full", 1.0, 1.6))
    steps.append({"at": v.get("undim", "end -2.0s"), "op": "undim", "group": grp})
    steps += steps_band
    return els, steps, [world_w, PH] if pan else None

def v_check(sid, v):
    """Checklist: one ticked row per anchor (two columns when long)."""
    items = v["items"]; n = len(items); cols = 2 if n > 6 else 1
    per = math.ceil(n / cols); g = 18; h = min(116, (PH - 60 - g * (per - 1)) / per)
    top = max(30, (PH - (per * h + (per - 1) * g)) / 2)
    w = (PW - 100 - 30 * (cols - 1)) / cols; els, steps = [], []
    for k, it in enumerate(items):
        c, r = divmod(k, per); x = 50 + c * (w + 30); y = top + r * (h + g)
        els.append(box(f"k{k}", round(x), round(y), round(w), round(h), "✓   " + it["t"], "", it.get("s", "green"),
                       op=DIM if it.get("at") else 1, ts=28 if h >= 90 else 24, align="left", pad=30))
        if it.get("at"): steps.append(fade(it["at"], [f"k{k}"]))
    return els, steps, None

def v_window(sid, v):
    """Generic mock-up window (never a real product screen) with rows of synthetic content, plus side cards."""
    els = [{"id": "win", "type": "window", "x": 40, "y": 30, "w": v.get("w", 1040), "h": 630, "title": v["title"]}]
    steps = []; y = 110
    for k, r in enumerate(v["rows"]):
        els.append(box(f"r{k}", 90, y, v.get("w", 1040) - 100, 96, r["t"], r.get("b", ""), r.get("s"), op=DIM if r.get("at") else 1, ts=24, bs=19, align="left", pad=22))
        if r.get("at"): steps.append(fade(r["at"], [f"r{k}"]))
        y += 108
    x0 = 40 + v.get("w", 1040) + 40; wside = PW - x0 - 40
    side = v.get("side", []); hs = (PH - 60 - 24 * (len(side) - 1)) / max(1, len(side))
    for k, c in enumerate(side):
        els.append(box(f"s{k}", x0, 30 + k * (hs + 24), wside, hs, c["t"], c.get("b", ""), c.get("s", "navy"), op=DIM if c.get("at") else 1, ts=28, bs=21, pad=24))
        if c.get("at"): steps.append(fade(c["at"], [f"s{k}"]))
    if v.get("note"): els.append(text("note", 50, PH - 32, v["note"], 20, "Regular", "#7A879F"))
    return els, steps, None

def v_code2(sid, v):
    """Two side-by-side mock-up windows (e.g. ORACLE left, DB2 right) with rows of code or text, each row lit at its anchor.
    v = {"kind": "code2", "heading": ..., "left": {"title": ..., "rows": [{"t", "b", "s", "at"}]}, "right": {...}, "note": ...}"""
    els, steps = [], []; w = (PW - 120) / 2
    for side, x in (("left", 40), ("right", 80 + w)):
        p = v[side]; els.append({"id": f"w{side}", "type": "window", "x": round(x), "y": 30, "w": round(w), "h": 630, "title": p["title"]})
        rows = p["rows"]; rh = min(110, (520 - 12 * (len(rows) - 1)) / max(1, len(rows))); y = 110
        for k, r in enumerate(rows):
            els.append(box(f"{side[0]}{k}", round(x) + 30, round(y), round(w) - 60, round(rh), r["t"], r.get("b", ""), r.get("s"),
                           op=DIM if r.get("at") else 1, ts=24, bs=19, align="left", pad=20))
            if r.get("at"): steps.append(fade(r["at"], [f"{side[0]}{k}"]))
            y += rh + 12
    if v.get("note"): els.append(text("note", 50, PH - 32, v["note"], 20, "Regular", "#7A879F"))
    return els, steps, None

LAYOUTS = {"cards": v_cards, "flow": v_flow, "check": v_check, "window": v_window, "code2": v_code2}

def scene_for(sid, chapter, v, narration):
    kind = v["kind"]
    if kind == "title":
        return [{"chrome": "dark", "title": v["title"], "subtitle": v["subtitle"], "kicker": v["kicker"]}]
    if kind == "end":
        return [{"chrome": "dark", "layout": "endscreen", "title": v["title"], "subtitle": v["subtitle"], "kicker": v.get("next")}]
    if kind == "multi":
        out = []
        for k, sub in enumerate(v["scenes"]):
            sc = scene_for(sid + str(k), chapter, sub, narration)[0]
            sc["start"] = sub.get("start", "start"); sc["end"] = sub.get("end", "end")
            out.append(sc)
        return out
    els, steps, world = LAYOUTS[kind](sid, v)
    sc = {"chrome": v.get("chrome", "full"), "title": v.get("heading", chapter), "elements": els, "steps": steps}
    if world: sc["world"] = world
    return [sc]

def _anchors(scenes):
    for sc in scenes:
        for a in [sc.get("start"), sc.get("end")] + [st.get("at") for st in sc.get("steps", [])]:
            if a and a not in ("start", "end") and not re.fullmatch(r"(end|start)?\s*[+-]?\d+(\.\d+)?s", a):
                yield re.sub(r"\s*[+-]\d+(\.\d+)?s$", "", a)

# House title-slide company line (approved 11 December 2026), applied to every episode by build().
TAGLINE = "SCAITECHS LTD · Data Analytics, Engineering and Solution Architecture"

# ---------------------------------------------------------------- build
def build(here, ep):
    name = ep["name"]; parts_name = ep["narration"]
    secs = ep["sections"]
    for s in secs:  # house rule (12 Dec 2026): the narration never opens with the company name; the title slide shows it
        s["narration"] = re.sub(r"^\s*SCAITECHS\.\s*", "", s["narration"])
    for s in secs:  # house title-slide company line, the same in every episode
        if s["visual"].get("kind") == "title": s["visual"]["subtitle"] = TAGLINE
    # part assignment: section 00 (spoken title) alone in part 1, then parts of at most ~430 words (Azure request < 3 min)
    part, words, assign = 1, 0, []
    for k, s in enumerate(secs):
        wc = len(s["narration"].split())
        if k == 1 or (k > 1 and words + wc > 430): part += 1; words = 0
        words += wc; assign.append(part)
    # checks
    problems = []
    for s in secs:
        sc = scene_for(s["id"], s["chapter"], s["visual"], s["narration"])
        for a in _anchors(sc):
            if a.lower() not in s["narration"].lower(): problems.append(f"{s['id']}: anchor not in narration: {a!r}")
        for bad in re.findall(r"\bMAS\b|\bMaximo Application Suite(?! \d)", s["narration"]):
            if bad == "MAS": problems.append(f"{s['id']}: abbreviation MAS in narration")
    if problems: raise SystemExit("\n".join(problems))
    # script.md
    L = [f"# {ep['title']}", "", f"{ep['series_line']} Version {ep['version']}, {ep['date']}. Author: Flavio Negri (SCAITECHS LTD).", "",
         "Voice: en-GB-RyanNeural, British English. Built to SCAITECHS Video Production Standard v1. Source: " + ep["source"] + ".",
         "Synthetic examples only; no client names, scenarios or data. Captions show the narration column; the voice uses ssml/.", "",
         "| # | Section | Start | Length | SSML part | Narration (as captions show it) | On screen |", "|---|---|---|---|---|---|---|"]
    tim = {"_note": f"Estimated at ~{WPM} wpm plus pauses; replaced by measured timings once the narration exists."}
    t = 0.0
    for s, p in zip(secs, assign):
        d = round(len(s["narration"].split()) / WPM * 60 + 0.35 * s["narration"].count(".") + 0.5, 1)
        tim[s["id"]] = d
        L.append(f"| {s['id']} | {s['chapter']} | {int(t // 60)}:{int(t % 60):02d} | {int(d // 60)}:{int(d % 60):02d} | {p} | {s['narration']} | {s.get('notes', s['visual']['kind'])} |")
        t += d
    hold = ep.get("hold", 20.0); tim["99"] = hold
    total = t + hold
    open(os.path.join(here, "script.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
    json.dump(tim, open(os.path.join(here, "timings_est.json"), "w"), indent=1)
    # SSML
    sd = os.path.join(here, "ssml"); os.makedirs(sd, exist_ok=True)
    for f in os.listdir(sd):
        if f.endswith(".ssml"): os.remove(os.path.join(sd, f))
    nparts = max(assign)
    for p in range(1, nparts + 1):
        body = []
        for s, a in zip(secs, assign):
            if a != p: continue
            body.append(f"    <!-- Section {s['id']}: {s['chapter']} -->\n    <p>{to_ssml(s['narration'])}</p><break time=\"600ms\"/>")
        lead = '    <mstts:silence type="Leading-exact" value="400ms"/>\n' if p == 1 else ""
        x = (f'<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xmlns:mstts="http://www.w3.org/2001/mstts" xml:lang="en-GB">\n'
             f'  <!-- {name}, part {p} of {nparts}. Voice: en-GB-RyanNeural. Default rate and pitch. SCAITECHS = SKY-techs. -->\n'
             f'  <voice name="en-GB-RyanNeural">\n{lead}' + "\n".join(body) + "\n  </voice>\n</speak>\n")
        open(os.path.join(sd, f"{parts_name}_part{p}.ssml"), "w", encoding="utf-8").write(x)
    # spec.json
    S = []
    for s in secs:
        S.append({"id": s["id"], "chapter": s.get("bar", s["chapter"]) if s["visual"]["kind"] not in ("title", "end") else None,
                  "scenes": scene_for(s["id"], s["chapter"], s["visual"], s["narration"])})
    endv = secs[-1]["visual"]
    S.append({"id": "99", "narration": "", "hold": hold, "chapter": None,
              "scenes": [{"chrome": "dark", "layout": "endscreen", "title": endv["title"], "subtitle": endv["subtitle"], "kicker": endv.get("next")}]})
    json.dump({"series_label": SERIES, "script": "script.md", "sections": S},
              open(os.path.join(here, "spec.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    json.dump({"name": name, "title": ep["title"], "spec": "spec.json", "script": "script.md", "timings": "timings_est.json",
               "ssml_dir": "ssml", "audio_dir": "audio", "parts": f"audio/{parts_name}_part{{n}}.mp3", "max_seconds": 840},
              open(os.path.join(here, "episode.json"), "w"), indent=1)
    words = sum(len(s["narration"].split()) for s in secs)
    chapters = [s["chapter"] for s in secs if s["visual"]["kind"] not in ("title", "end")]
    print(f"{name}: {len(secs)} sections, {len(chapters)} chapters, {nparts} SSML parts, {words} words, est. {int(total // 60)}:{int(total % 60):02d} incl. {hold:.0f}s hold")
    return {"total": total, "words": words, "chapters": chapters, "parts": nparts}
