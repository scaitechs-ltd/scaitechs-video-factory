"""Building Safety and Asset Data, remake v3 (21 December 2026).

Flavio approved the series name "Building Safety and Asset Data" and the texts v2.2 on 21 Dec 2026 (12:33 CET).
Each episode folder keeps its inputs under source/ (Script v2.2, SceneCues v3.2, ShortReel, Publish v1.3) and
make_spec.py calls build_bsad(). Everything spoken comes from the script's NARRATION and QUESTION blocks, word for
word, in order; nothing is added (no spoken title, no spoken episode number, no appended disclaimer: the script's
own close carries it). Captions show the written forms of the script; the voice gets the spoken forms through SSML
(the script's PRONUNCIATION table, rules below).

Presenter: Ada (AI-generated presenter). Ada's narration voice is NOT chosen yet: episode.json "presenter": "ADA",
whose only voice setting is tools/voices.json presenters.ADA.voice = "TBD". tools/tts.py refuses to record while
it is TBD, so nothing can be narrated in a wrong voice.

House rules applied here: no episode numbers in public text (title card, end card, description); series name
"Building Safety and Asset Data" everywhere; regulatory lines as at December 2026 (as written in the scripts).
"""
import glob, json, os, re

import series
import series_cafm_extra as cx  # noqa: F401  CAFM / building safety pronunciation rules (extends series.SUBS)

LABEL = "Building Safety and Asset Data"
PRESENTER = "ADA"
SCRIPT_VERSION = "2.2"
VERSION = "3.0"           # factory build version of the episode (v1.x = old content, v2.0 = other branch)

# Titles as approved by Flavio in the episode table (21 Dec 2026); used on the title card and end-card pointers.
TITLES = {
    1: "The Golden Thread and Your CAFM Data",
    2: "A Standalone Building Safety Regulator: What It Means for Your Maintenance Records",
    3: "Task Standards, Audit Trails and Maintenance Evidence in CAFM",
    4: "Asset Register Data Quality: How to Measure It, Fix It and Keep It",
    5: "Keeping Asset Data Accurate Through Migrations and Business as Usual",
    6: "Worked Example: Golden Thread Data for Twelve High-Rise Blocks",
    7: "Worked Example: Asset Register Verification During an FM Mobilisation",
    8: "Worked Example: Handing Over a New Hospital Block",
}
COUNT = 8

# ---------------------------------------------------------------- pronunciation (scripts' PRONUNCIATION tables)
BSAD_PRE = [
    (r"www\.scaitechs\.com", '<sub alias="www dot Sky Tecks dot com">www.scaitechs.com</sub>'),
    (r"scaitechs\.com", '<sub alias="Sky Tecks dot com">scaitechs.com</sub>'),
    (r"\bSCAITECHS\b", '<sub alias="Sky Tecks">SCAITECHS</sub>'),
    (r"\bIBM Maximo 7\.6\.1\.2\b", '<sub alias="I B M Maximo seven point six point one point two">IBM Maximo 7.6.1.2</sub>'),
    (r"\bMaximo 7\.6\.1\.2\b", '<sub alias="Maximo seven point six point one point two">Maximo 7.6.1.2</sub>'),
    (r"\b7\.6\.1\.2\b", '<sub alias="seven point six point one point two">7.6.1.2</sub>'),
    (r"\bMaximo Application Suite 9\.2\b", '<sub alias="Maximo Application Suite nine point two">Maximo Application Suite 9.2</sub>'),
    (r"\bISO 19650\b", '<sub alias="I S O nineteen six five oh">ISO 19650</sub>'),
    (r"\bMRI Software\b", '<sub alias="M R I Software">MRI Software</sub>'),
    (r"\bMicrosoft Power BI\b", '<sub alias="Microsoft Power B I">Microsoft Power BI</sub>'),
    (r"\bREST API\b", '<sub alias="rest A P I">REST API</sub>'),
    (r"\bDBAs\b", '<sub alias="D B As">DBAs</sub>'),
    (r"\bTamsin Quay\b", '<sub alias="Tamsin Key">Tamsin Quay</sub>'),
    (r"\bCorvel\b", '<sub alias="Cor-vel">Corvel</sub>'),
    (r"\bHollowfern\b", '<sub alias="Hollow-fern">Hollowfern</sub>'),
    (r"\bQuillfield\b", '<sub alias="Quill-field">Quillfield</sub>'),
    (r"\bSaltmere\b", '<sub alias="Salt-meer">Saltmere</sub>'),
    (r"\bLTD\b", '<sub alias="Limited">LTD</sub>'),
    (r"\bPDFs\b", '<sub alias="P D Fs">PDFs</sub>'),
    (r"\bAI-generated\b", '<sub alias="A I generated">AI-generated</sub>'),
    (r"\bAI\b", '<sub alias="A I">AI</sub>'),
]
BSAD_LETTERS = ["HTM", "NHS", "PM", "SQL", "CSV"]

if not getattr(series, "_bsad_v3", False):
    series.SUBS[:0] = BSAD_PRE
    for w in BSAD_LETTERS:
        if w not in series.LETTERS:
            series.LETTERS.append(w)
    series._bsad_v3 = True


# ---------------------------------------------------------------- source parsing
def _src(here, kind):
    m = sorted(glob.glob(os.path.join(here, "source", f"*_{kind}_v*.md")))
    if not m:
        raise SystemExit(f"{here}: no source/*_{kind}_v*.md")
    return m[-1]


def parse_script(path):
    """R01 long-video script: '## NN Title' chapters with BAR, NARRATION, QUESTION, SCREEN, HEADING and '- t | b | anchor' items.
    Stops at the SHORT / REEL / PRONUNCIATION / CHANGES sections."""
    text = open(path, encoding="utf-8").read()
    body = text.split("\n---\n", 1)[1] if text.startswith("---") else text
    h1 = re.search(r"^# (.+)$", body, re.M).group(1).strip()
    chapters, cur, mode = [], None, None
    for raw in body.splitlines():
        line = raw.rstrip()
        m = re.match(r"^## (\d\d) (.+)$", line)
        if m:
            cur = {"num": m.group(1), "title": m.group(2).strip(), "bar": None, "narr": [], "question": None, "answer": [],
                   "screen": None, "heading": None, "items": []}
            chapters.append(cur); mode = None; continue
        if line.startswith("## "):
            cur = None; mode = None; continue
        if cur is None:
            continue
        if line.startswith("BAR:"):
            cur["bar"] = line[4:].strip(); continue
        if line.startswith("NARRATION:"):
            mode = "narr"; rest = line[10:].strip()
            if rest: cur["narr"].append(rest)
            continue
        if line.startswith("QUESTION:"):
            cur["question"] = line[9:].strip(); mode = "answer"; continue
        if line.startswith("SCREEN:"):
            cur["screen"] = line[7:].strip(); mode = "screen"; continue
        if line.startswith("HEADING:"):
            cur["heading"] = line[8:].strip(); continue
        if mode == "screen" and line.startswith("- "):
            parts = [p.strip() for p in line[2:].split("|")]
            while len(parts) < 3: parts.append("")
            cur["items"].append({"t": parts[0], "b": parts[1], "at": parts[2]}); continue
        if mode in ("narr", "answer") and line.strip():
            cur[mode].append(line.strip())
    return h1, chapters


def parse_publish(path):
    text = open(path, encoding="utf-8").read()
    sec = {}
    for m in re.finditer(r"^## (.+?)\n(.*?)(?=^## |\Z)", text, re.M | re.S):
        sec[m.group(1).strip()] = m.group(2).strip()
    return sec


# ---------------------------------------------------------------- visuals
def _first_words(s, n=5):
    w = re.sub(r"[\"“”]", "", s).split()
    return " ".join(w[:n]).rstrip(",;:.?!")


def _visual(ch):
    kind, items = ch["screen"], ch["items"]
    head = ch["heading"] or ch["title"]
    if kind == "flow":
        return {"kind": "flow", "heading": head, "nodes": [dict(i) for i in items]}
    if kind == "check":
        return {"kind": "check", "heading": head,
                "items": [{"t": f"{i['t']}: {i['b']}" if i["b"] else i["t"], "at": i["at"]} for i in items]}
    if kind == "window":
        return {"kind": "window", "heading": head, "title": head, "rows": [dict(i) for i in items]}
    if kind == "code2":   # side-by-side comparison: one column per item
        return {"kind": "cards", "heading": head, "cols": len(items), "items": [dict(i) for i in items]}
    return {"kind": "cards", "heading": head, "items": [dict(i) for i in items]}


def _pos(narr, phrase):
    return narr.lower().find(phrase.lower()) if phrase else -1


def _anchors_of(v):
    return [i.get("at") for i in v.get("items", v.get("nodes", v.get("rows", []))) if i.get("at")]


def section_for(ch, n, first):
    narr_parts = list(ch["narr"])
    qtext = None
    if ch["question"]:
        qtext = ch["question"]
        narr_parts += [qtext] + ch["answer"]
    narration = " ".join(narr_parts)
    main = _visual(ch)
    problems = [a for a in _anchors_of(main) if _pos(narration, a) < 0]
    if problems:
        raise SystemExit(f"Ep{n:02d} chapter {ch['num']}: SCREEN anchor not in narration: {problems}")
    scenes = []
    if first:   # house title card over the presenter's first sentence (nothing extra spoken)
        sents = re.split(r"(?<=[.?!])\s+", narration)
        cut = _first_words(sents[1]) if len(sents) > 1 else "end -1.0s"
        scenes.append({"kind": "title", "kicker": LABEL, "title": TITLES[n], "subtitle": series.TAGLINE if hasattr(series, "TAGLINE") else "",
                       "start": "start", "end": cut})
        main["start"] = cut
    if qtext:
        qpos = _pos(narration, qtext)
        last = max([_pos(narration, a) for a in _anchors_of(main)] + [0])
        qa = _first_words(qtext, 6)
        if last < qpos and _pos(narration, qa) == qpos:
            ans = ch["answer"][0] if ch["answer"] else ""
            first_sent = re.split(r"(?<=[.?!])\s+", ans)[0] if ans else ""
            items = [{"t": qtext, "s": "amber", "at": qa}]
            if first_sent and len(first_sent) <= 120:
                items.append({"t": first_sent, "s": "green", "at": _first_words(first_sent, 5)})
            main["end"] = qa
            scenes.append(main)
            scenes.append({"kind": "cards", "heading": "A Question We Often Hear", "cols": 1, "items": items, "start": qa})
        else:
            scenes.append(main)
    else:
        scenes.append(main)
    visual = scenes[0] if len(scenes) == 1 else {"kind": "multi", "scenes": scenes}
    return {"id": ch["num"], "chapter": ch["title"], "bar": ch["bar"] or ch["title"], "narration": narration, "visual": visual,
            "notes": f"{ch['screen']}: {ch['heading']}" + (" + question card" if qtext else "")}


def _hashtags(tags_line, extra=()):
    out = []
    for t in list(extra) + [x.strip() for x in tags_line.split(",")]:
        if not t: continue
        h = "#" + "".join(w[:1].upper() + w[1:] for w in re.sub(r"[^A-Za-z0-9 ]", " ", t).split())
        if h.lower() not in [o.lower() for o in out]:
            out.append(h)
    return out[:15]


# ---------------------------------------------------------------- build
def build_bsad(here, n):
    script_p, pub_p = _src(here, "Script"), _src(here, "Publish")
    h1, chapters = parse_script(script_p)
    pub = parse_publish(pub_p)
    secs = [section_for(ch, n, k == 0) for k, ch in enumerate(chapters)]
    for s in secs:   # house Title Case for slide headings (same rule as the other CAFM series)
        cx._tc_visual(s["visual"])
    # end card (the factory's 20 s hold after the script's own close): title, article pointer, next title, no numbers
    nxt = f"Next: {TITLES[n + 1]}" if n < COUNT else "Watch the whole series in the playlist"
    end = {"kind": "end", "title": TITLES[n], "subtitle": "Full article on the topic page at www.scaitechs.com", "next": nxt}
    # series.build takes the 20 s end card from the last section's visual (title / subtitle / next). Wrap the close
    # visual in a one-scene "multi" so those keys never clash with a window's own "title".
    last = secs[-1]["visual"]
    if last["kind"] != "multi":
        last = secs[-1]["visual"] = {"kind": "multi", "scenes": [last]}
    last.update({"title": end["title"], "subtitle": end["subtitle"], "next": end["next"]})
    yt_title = pub.get("YouTube title", TITLES[n]).splitlines()[0].strip()
    code = f"BSAD_Ep{n:02d}"
    ep = {"code": "BSAD", "n": n, "name": f"{code}_v{VERSION}", "narration": f"{code}_Narration_v{SCRIPT_VERSION}",
          "version": VERSION, "date": "21 December 2026", "title": yt_title,
          "series_line": f"{LABEL}.", "source": f"{os.path.basename(script_p)} (narration word for word), "
          f"{os.path.basename(_src(here, 'SceneCues'))}, {os.path.basename(pub_p)}", "hold": 20.0, "sections": secs}
    series.SERIES = LABEL
    res = series.build(here, ep)
    # episode.json: presenter Ada, voice TBD (tools/voices.json presenters.ADA), theme kept from the publish pack
    theme = "maximo" if "blue" in pub.get("Thumbnail", "").lower() else "mri"
    p = os.path.join(here, "episode.json"); j = json.load(open(p))
    j.update({"series": "BSAD", "series_label": LABEL, "presenter": PRESENTER, "engine": "auto", "theme": theme,
              "max_seconds": 840, "script_source": os.path.basename(script_p),
              "presenter_note": "Ada, AI-generated presenter. Narration voice not chosen: tools/voices.json presenters.ADA.voice = TBD."})
    json.dump(j, open(p, "w"), indent=1)
    sp =os.path.join(here, "script.md")
    t = open(sp, encoding="utf-8").read().replace(
        "Voice: en-GB-RyanNeural, British English.",
        "Presenter: Ada (AI-generated). Narration voice: TBD (not chosen; tools/voices.json presenters.ADA), British English.")
    open(sp, "w", encoding="utf-8").write(t)
    # SSML header comment: no fixed voice claimed
    for f in glob.glob(os.path.join(here, "ssml", "*.ssml")):
        s = open(f, encoding="utf-8").read().replace("Voice: en-GB-RyanNeural.", "Voice: Ada, TBD (tools/voices.json).").replace(
            "SCAITECHS = SKY-techs.", "SCAITECHS = Sky Tecks.")
        open(f, "w", encoding="utf-8").write(s)
    write_description(here, n, pub, res, yt_title)
    return res


def write_description(here, n, pub, res, yt_title):
    desc = pub.get("YouTube description", "").strip()
    chapters = "\n".join(f"- {c}" for c in res["chapters"])
    tags = _hashtags(pub.get("Tags", ""), extra=["Building Safety", "Golden Thread"])
    nxt = (f"Next in this series: {TITLES[n + 1]}." if n < COUNT else f"This is the last video in {LABEL}.")
    txt = (f"{desc}\n\nChapters\n{chapters}\n\n{nxt}\n"
           f"Playlist: {LABEL}, on the SCAITECHS LTD channel. Subscribe: https://www.youtube.com/@scaitechsltd?sub_confirmation=1\n\n"
           "Presenter: Ada, an AI-generated presenter. Script and content: Flavio Negri, Director and Chief Architect, SCAITECHS LTD\n"
           "Website: https://www.scaitechs.com\nEmail: info@scaitechs.com\n\n" + " ".join(tags) + "\n")
    open(os.path.join(here, "youtube_description.txt"), "w", encoding="utf-8").write(txt)
