"""Area 2 builder (21 Dec 2026): Integration, Maximo 7.6.1.2 to MRI Evolution migration and the Area 2 new topics.

Additive only: the shared builders are not edited; the layouts come from series.scene_for().
Input: <episode>/content.json (tools/area2_import.py) and presenter_area2.json (ONE config: presenter name and voice).
Output, the same files every factory episode has:
  script.md              renderer table; the narration column is what the captions show (written forms: DB2, ORACLE ...)
  ssml/<name>_partN.ssml the approved spoken words: every [[written|spoken]] span is <sub alias="spoken">written</sub>
  timings_est.json       ~145 wpm estimate, replaced by measured timings after recording
  spec.json              scenes (title card, chapter bar labels, end card)
  episode.json           factory settings; presenter "gemini:<VOICE>" from the config
  youtube_description.txt  description from the approved publish sheet
build() refuses to write anything if a house check fails (see check()).
"""
import json, os, re
from xml.sax.saxutils import escape
import series

HERE = os.path.dirname(os.path.abspath(__file__))
CONFIG = os.path.join(HERE, "presenter_area2.json")
WPM = 145
TAGLINE = "SCAITECHS LTD · Data Analytics, Engineering and Solution Architecture"
MARK = re.compile(r"\[\[([^|\]]*)\|([^\]]*)\]\]")
EPNUM = re.compile(r"\b[Ee]pisode (?:\d+|one|two|three|four|five|six|seven|eight|nine|ten)\b|\bEp ?\d|\bVideo ?0\d|\bPart \d+ of \d+")
SPOKEN_FORMS = ["sequel", "D B two", "Sky Tecks", "M R I", "Open Shift", "open shift", "M X Loader", "or-uh-kul"]


def config():
    c = json.load(open(CONFIG, encoding="utf-8"))
    c["intro"] = c["PRESENTER_SELF_INTRO"].replace("{PRESENTER_NAME}", c["PRESENTER_NAME"])
    return c


def resolve(obj, cfg):
    if isinstance(obj, str):
        return obj.replace("{{PRESENTER_SELF_INTRO}}", cfg["intro"]).replace("{{PRESENTER_NAME}}", cfg["PRESENTER_NAME"])
    if isinstance(obj, list): return [resolve(x, cfg) for x in obj]
    if isinstance(obj, dict): return {k: resolve(v, cfg) for k, v in obj.items()}
    return obj


def caption(t): return MARK.sub(r"\1", t)
def spoken(t): return MARK.sub(r"\2", t)


def to_ssml(t):
    out, pos = [], 0
    for m in MARK.finditer(t):
        out.append(escape(t[pos:m.start()]))
        out.append(f'<sub alias="{escape(m.group(2), {chr(34): "&quot;"})}">{escape(m.group(1))}</sub>')
        pos = m.end()
    out.append(escape(t[pos:]))
    s = "".join(out)
    return re.sub(r"(?<=[.?!])\s+(?=[A-Z0-9<])", ' <break time="350ms"/> ', s)


def strings(v):
    if isinstance(v, str): yield v
    elif isinstance(v, list):
        for x in v: yield from strings(x)
    elif isinstance(v, dict):
        for k, x in v.items():
            if k not in ("start", "end", "at", "kind", "s"): yield from strings(x)


def end_visual(ep, credit):
    sub = "Read the full article at www.scaitechs.com" + (" · MxLoader by Bruno Portaluri" if credit else "")
    return {"kind": "end", "title": ep["title"], "subtitle": sub, "next": ep["playlist"] + " playlist"}


def check(ep, secs, specs, desc, total):
    P = []
    caps_all = " ".join(caption(s["text"]) for s in secs)
    vis_all = " ¦ ".join(strings([s["visual"] for s in secs]))
    for s, sp in zip(secs, specs):
        nar = caption(s["text"]).lower(); last = -1
        for sc in sp["scenes"]:
            for a in [sc.get("start")] + [st.get("at") for st in sc.get("steps", [])]:
                if not a or a in ("start", "end") or re.fullmatch(r"(end|start)?\s*[+-]?\d+(\.\d+)?s", a): continue
                a0 = re.sub(r"\s*[+-]\d+(\.\d+)?s$", "", a).lower()
                if a0 not in nar: P.append(f"{s['id']}: anchor not in narration: {a!r}")
            st = sc.get("start")
            if st and st not in ("start", "end"):
                i = nar.find(st.lower())
                if i < last: P.append(f"{s['id']}: scene start out of order: {st!r}")
                last = max(last, i)
        if "|" in caption(s["text"]): P.append(f"{s['id']}: '|' in narration breaks the script table")
        for f in SPOKEN_FORMS:
            if re.search(r"\b" + re.escape(f) + r"\b", caption(s["text"])): P.append(f"{s['id']}: spoken form {f!r} in captions")
    for label, txt in (("captions", caps_all), ("on-screen text", vis_all + " " + ep["title"]), ("description", desc + " " + ep["youtube_title"])):
        if "{{" in txt or "[[" in txt: P.append(f"unresolved token in {label}")
        if EPNUM.search(txt): P.append(f"episode number in {label}: {EPNUM.search(txt).group(0)!r}")
        if re.search(r"\bMAS\b", txt): P.append(f"abbreviation MAS in {label}")
        # 21 Dec 2026 23:40 CET: the presenter is Mark (presenter_area2.json); Flavio's name is never a presenter name
        if re.search(r"\bFlavio\b(?! Negri)", txt): P.append(f"owner's first name used as presenter name in {label}")
        if re.search(r"\bOracle\b(?! Text| Corporation)|\bSql Server\b|\bSQL Server\b(?! Reporting)|\bDb2\b", txt) and label != "description":
            P.append(f"database name not in capitals in {label}: {re.search(r'.{30}(?:Oracle|Sql Server|SQL Server|Db2).{20}', txt).group(0)!r}")
    every = caps_all + " " + vis_all + " " + desc
    if "MxLoader" in every and "Bruno Portaluri" not in vis_all + " " + desc:
        P.append("MxLoader shown without the Bruno Portaluri credit")
    return P


def build(here):
    cfg = config()
    raw = json.load(open(os.path.join(here, "content.json"), encoding="utf-8"))
    ep = resolve(raw, cfg)
    secs = ep["sections"]
    name, parts_name = ep["name"], ep["narration_base"]
    every = " ".join(caption(s["text"]) for s in secs) + " " + " ".join(strings([s["visual"] for s in secs])) + " " + ep["description"]
    credit = "MxLoader" in every
    endv = end_visual(ep, credit)
    for s in secs:
        if s["visual"]["kind"] == "title": s["visual"]["subtitle"] = TAGLINE
        for sc in s["visual"].get("scenes", []):
            if sc["kind"] == "end":
                sc.update({k: v for k, v in endv.items() if k != "kind"})
    desc = ep["description"].strip()
    if credit and "Bruno Portaluri" not in desc:
        desc += "\n\nMxLoader is a free community tool by Bruno Portaluri (bportaluri.com); SCAITECHS LTD is not affiliated with it."
    # parts: a spoken title alone in part 1, then <= ~430 words per part
    spoken_secs = [s for s in secs if s["text"].strip()]
    part, words, assign = 0, 0, {}
    for k, s in enumerate(spoken_secs):
        wc = len(caption(s["text"]).split())
        if k == 0 or (k == 1 and spoken_secs[0]["id"] == "00") or words + wc > 430: part += 1; words = 0
        words += wc; assign[s["id"]] = part
    # spec + checks
    specs = []
    for s in secs:
        if s["visual"]["kind"] == "title":
            sc = series.scene_for(s["id"], s["chapter"], s["visual"], "")
        else:
            sc = series.scene_for(s["id"], s["chapter"], s["visual"], caption(s["text"]))
        entry = {"id": s["id"], "chapter": None if s["visual"]["kind"] == "title" else s.get("bar", s["chapter"]), "scenes": sc}
        if not s["text"].strip(): entry.update({"narration": "", "hold": s.get("hold", 5.0)})
        specs.append(entry)
    tim = {"_note": f"Estimated at ~{WPM} wpm plus pauses; replaced by measured timings once the narration exists."}
    t = 0.0
    rows = ["| # | Section | Start | Length | SSML part | Narration (as captions show it) | On screen |", "|---|---|---|---|---|---|---|"]
    for s in secs:
        if not s["text"].strip():
            tim[s["id"]] = s.get("hold", 5.0); t += tim[s["id"]]; continue
        cap = caption(s["text"])
        d = round(len(cap.split()) / WPM * 60 + 0.35 * cap.count(".") + 0.5, 1)
        tim[s["id"]] = d
        kinds = ", ".join(sorted({x["kind"] for x in s["visual"].get("scenes", [s["visual"]])}))
        rows.append(f"| {s['id']} | {s['chapter']} | {int(t // 60)}:{int(t % 60):02d} | {int(d // 60)}:{int(d % 60):02d} | {assign[s['id']]} | {cap} | {kinds} |")
        t += d
    hold = 20.0; tim["99"] = hold; total = t + hold
    problems = check(ep, secs, specs, desc, total)
    if problems: raise SystemExit(f"{name}: " + "\n".join(problems))
    # write
    src = ep["sources"]
    head = [f"# {ep['title']}", "",
            f"{ep['series_label']}. Version {name.rsplit('_v', 1)[1]}, {src['imported']}. Author: Flavio Negri (SCAITECHS LTD).", "",
            f"Presenter: {cfg['PRESENTER_NAME']}. Voice: Gemini {cfg['VOICE']} (presenter config episodes/_series/presenter_area2.json), British English.",
            f"Sources (final versions, {src['index']}): script {src['script']}, scene plan {src['scene_plan']}, publish sheet {src['publish_sheet']}.",
            "Narration is word for word from the approved script except the presenter's self-introduction (config token)"
            + (f" and the owner-approved cuts in {', '.join(src['cuts'])} (whole sentences removed, nothing reworded)." if src.get("cuts") else "."),
            "Synthetic examples only. Captions show the narration column (written forms); the voice reads ssml/ (approved spoken forms).", ""]
    open(os.path.join(here, "script.md"), "w", encoding="utf-8").write("\n".join(head + rows) + "\n")
    json.dump(tim, open(os.path.join(here, "timings_est.json"), "w"), indent=1)
    sd = os.path.join(here, "ssml"); os.makedirs(sd, exist_ok=True)
    for f in os.listdir(sd):
        if f.endswith(".ssml"): os.remove(os.path.join(sd, f))
    nparts = max(assign.values())
    for p in range(1, nparts + 1):
        body = [f"    <!-- Section {s['id']}: {escape(s['chapter'])} -->\n    <p>{to_ssml(s['text'])}</p><break time=\"600ms\"/>"
                for s in spoken_secs if assign[s["id"]] == p]
        lead = '    <mstts:silence type="Leading-exact" value="400ms"/>\n' if p == 1 else ""
        x = (f'<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xmlns:mstts="http://www.w3.org/2001/mstts" xml:lang="en-GB">\n'
             f'  <!-- {name}, part {p} of {nparts}. Presenter {cfg["PRESENTER_NAME"]}, Gemini voice {cfg["VOICE"]}. Spoken forms as approved. -->\n'
             f'  <voice name="en-GB-RyanNeural">\n{lead}' + "\n".join(body) + "\n  </voice>\n</speak>\n")
        open(os.path.join(sd, f"{parts_name}_part{p}.ssml"), "w", encoding="utf-8").write(x)
    specs.append({"id": "99", "narration": "", "hold": hold, "chapter": None,
                  "scenes": [{"chrome": "dark", "layout": "endscreen", "title": endv["title"], "subtitle": endv["subtitle"], "kicker": endv["next"]}]})
    json.dump({"series_label": ep["series_label"], "script": "script.md", "theme": ep["theme"], "sections": specs},
              open(os.path.join(here, "spec.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    json.dump({"name": name, "title": ep["youtube_title"] or ep["title"], "spec": "spec.json", "script": "script.md",
               "timings": "timings_est.json", "ssml_dir": "ssml", "audio_dir": "audio", "parts": f"audio/{parts_name}_part{{n}}.mp3",
               "max_seconds": 870, "series": "A2_" + ep["code"].split("_")[0].upper(), "presenter": f"{cfg['VOICE_ENGINE']}:{cfg['VOICE']}",
               "engine": cfg["VOICE_ENGINE"], "theme": ep["theme"], "playlist": ep["playlist"],
               "area": "Area 2 Solution Architecture, Migration and Modernisation"},
              open(os.path.join(here, "episode.json"), "w"), indent=1)
    open(os.path.join(here, "youtube_description.txt"), "w", encoding="utf-8").write(desc + "\n")
    if total > 870:
        print(f"WARNING {name}: estimated {int(total // 60)}:{int(total % 60):02d} at {WPM} wpm, over the 14:30 cap; measured narration decides (render stops above max_seconds)")
    w = sum(len(caption(s["text"]).split()) for s in secs)
    nsc = sum(len(x["scenes"]) for x in specs)
    print(f"{name}: {len(secs)} sections, {nsc} scenes, {nparts} SSML parts, {w} words, est. {int(total // 60)}:{int(total % 60):02d} incl. {hold:.0f}s hold")
    return {"total": total, "words": w, "parts": nparts}
