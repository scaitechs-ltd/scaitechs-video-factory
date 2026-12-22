#!/usr/bin/env python3
"""Scene-cue script v3.x (Visual Standard v3) -> episodes/<ep>/content.py for the series builder (remake v3, 21 Dec 2026).

  python3 tools/mas92_v3_from_scenecues.py <SceneCues.md> <episode dir> --n <episode number> --title "<title>" \
      --next "<next title or ''>" [--script-id ID --scene-id ID --version 3.1] [--flags '{"json": "..."}']

Rules applied (handoff 21 Dec 2026):
  - narration is taken word for word from the scene plan (which carries the final script's narration), with the
    presenter self-introduction ("I'm Mark") replaced by the token {PRESENTER_NAME};
  - narration is stored in written form for the captions (series_mas92_v3.written); SSML speaks it back;
  - one section per chapter; each scene cue becomes a sub-scene starting at the first words spoken after it;
    build steps become cards revealed on the words that follow them; YAML payloads fill tables, counters, charts
    and code panels; code panels carry "Illustrative, confirm for your release";
  - no episode numbers in public text: the title card kicker is the series name only, the end card names the
    next title without a number.
"""
import argparse, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "episodes", "_series"))
import yaml  # noqa: E402
from series_mas92_v3 import written, TOKEN  # noqa: E402

SPEAKER = re.compile(r"^\*\*\[?([A-Z][A-Z ]+?)\]?:\*\*\s*(.*)$")
STYLE = {"red": "red", "blue": "blue", "green": "green", "amber": "amber", "navy": "navy", "slate": None, "teal": "blue"}
SKIP_KEYS = {"colour", "color", "note", "highlight_order"}
FAMILIES = ("drawn", "photo", "slide")   # v3 engine scene families (renderer/v3/director.py)


def parse_cue(line):
    body = line.strip()[2:-2]
    # keys are "key=value"; family and query may also be written "family: photo" / "query: server room aisle" (22 Dec 2026)
    parts = re.split(r"\s\|\s(?=[a-z_]+=|(?:family|query)\s*:)", body)
    head = parts[0].split()
    d = {"_type": head[0], "_kind": head[1] if len(head) > 1 else ""}
    if head[0] == "+":
        d["_kind"] = "step"
        m = re.match(r"\+\s*(step=\S+)?", parts[0])
    for p in parts[1:]:
        mk = re.match(r"(family|query)\s*:\s*(.*)$", p.strip(), re.S)
        k, _, v = (mk.group(1), ":", mk.group(2)) if mk and "=" not in p.split(":", 1)[0] else p.partition("=")
        v = v.strip()
        if len(v) >= 2 and v[0] == '"' and v[-1] == '"':
            v = v[1:-1]
        d[k.strip()] = v
    if "id" not in d:   # rewrite cues sometimes lose the ' | ' before id= (e.g. v1_style="..." id=S06)
        for k2, v2 in list(d.items()):
            m = re.search(r'\s+id=(\S+)\s*$', str(v2)) if not k2.startswith("_") else None
            if m:
                d["id"] = m.group(1); v2 = str(v2)[:m.start()].strip()
                d[k2] = v2[1:-1] if len(v2) >= 2 and v2[0] == '"' and v2[-1] == '"' else v2
                break
    for k2 in list(d):   # same slip on layout=v1_flow  id=S07
        if k2 == "layout" and " id=" in str(d[k2]):
            d[k2], _, rest = str(d[k2]).partition(" id=")
            d[k2] = d[k2].strip(); d.setdefault("id", rest.strip())
    if d.get("family", "").strip().lower() == "transition":
        d.pop("family")    # chapter wipes are marked family=transition: not a scene family
    if "family" in d:
        d["family"] = d["family"].strip().lower()
        if d["family"] not in FAMILIES:
            print(f"warning: cue {d.get('id', '?')}: family '{d['family']}' is not one of {'|'.join(FAMILIES)}; ignored", file=sys.stderr)
            d.pop("family")
    return d


def load(path):
    src = open(path, encoding="utf-8").read()
    m = re.search(r"```yaml\n(.*?)```", src, re.S)
    payload = (yaml.safe_load(m.group(1)) or {}).get("data", {}) if m else {}
    body = src.split("\n## Data payloads")[0]
    secs = []
    for block in re.split(r"\n(?=## [0-9]+[A-Z]?\. )", body)[1:]:
        lines = block.split("\n")
        head = re.match(r"## ([0-9]+[A-Z]?)\. (.*)", lines[0])
        items = []
        for ln in lines[1:]:
            s = ln.strip()
            if not s or s.startswith("---") or s.startswith("#"):
                continue
            if s.startswith("[[") and s.endswith("]]"):
                items.append(("cue", parse_cue(s)))
                continue
            m2 = SPEAKER.match(s)
            if m2:
                items.append(("say", m2.group(1).strip(), m2.group(2).strip()))
            else:
                items.append(("say", None, s))
        secs.append({"num": head.group(1), "title": head.group(2).strip(), "items": items})
    return secs, payload


def tokenise(text):
    """Presenter self-introduction -> token (the only intended narration change)."""
    return re.sub(r"\bI'm (Mark|Ada)\b", "I'm " + TOKEN, text)


def screen(s):
    s = s or ""
    s = re.sub(r"\bMark\b(?=, AI presenter| is an AI-generated presenter)", TOKEN, s)
    s = s.replace("->", "→")
    return s.strip()


def split_list(v):
    return [x.strip() for x in (v or "").split(";") if x.strip()]


def payload_items(p, cols_inline=None):
    """YAML payload -> (items, code, note)."""
    if not p:
        return [], None, None
    if "code" in p:
        return [], p["code"], p.get("note")
    items = []
    cols = p.get("columns") or cols_inline
    for r in p.get("rows", []) or []:
        if isinstance(r, list):
            t = str(r[0]); rest = r[1:]
            if cols and len(cols) == len(rest):
                b = " · ".join(f"{c}: {v}" for c, v in zip(cols, rest))
            else:
                b = " · ".join(str(v) for v in rest)
            items.append({"t": t, "b": b})
        elif isinstance(r, dict):
            keys = [k for k in r if k not in SKIP_KEYS]
            t = str(r[keys[0]]) if keys else ""
            b = " · ".join(str(r[k]) if k in ("status", "label", "value", "verdict") else f"{k}: {r[k]}" for k in keys[1:])
            it = {"t": t, "b": b}
            c = STYLE.get(str(r.get("colour", "")))
            if c: it["s"] = c
            items.append(it)
        else:
            items.append({"t": str(r)})
    for c in p.get("counters", []) or []:
        val = c.get("value", f"{c.get('from', '')} → {c.get('to', '')}")
        it = {"t": str(val), "b": str(c.get("label", ""))}
        s = STYLE.get(str(c.get("colour", "")))
        if s: it["s"] = s
        items.append(it)
    for b in p.get("bars", []) or []:
        it = {"t": f"{b.get('label', '')}", "b": str(b.get("value", ""))}
        s = STYLE.get(str(b.get("colour", "")))
        if s: it["s"] = s
        items.append(it)
    if p.get("series") and p.get("groups"):
        for gi, g in enumerate(p["groups"]):
            items.append({"t": str(g), "b": " · ".join(f"{s['name']}: {s['values'][gi]}" for s in p["series"] if gi < len(s.get("values", [])))})
    elif p.get("series"):
        for s in p["series"]:
            items.append({"t": str(s.get("name", "")), "b": " · ".join(str(x) for x in s.get("values", []))})
    for key in ("steps", "items", "layers", "checks", "nodes", "stages", "options"):
        for x in p.get(key, []) or []:
            if isinstance(x, dict):
                keys = [k for k in x if k not in SKIP_KEYS]
                items.append({"t": str(x[keys[0]]), "b": " · ".join(f"{k}: {x[k]}" for k in keys[1:])})
            else:
                items.append({"t": str(x)})
    return items, None, p.get("note") or p.get("title")


class Builder:
    def __init__(self):
        self.narr = ""          # written narration (with token)
        self.spoken = []        # spoken fragments as in the scene plan (with token)
        self.scenes = []        # list of dicts: cue, items, start_off
        self.pending_steps = [] # build steps waiting for their following words

    def add_text(self, txt):
        tok = tokenise(txt)
        self.spoken.append(tok)
        w = written(tok)
        off = len(self.narr) + (1 if self.narr else 0)
        self.narr = (self.narr + " " + w) if self.narr else w
        for st in self.pending_steps:
            st["off"] = off
        self.pending_steps = []
        if self.scenes and self.scenes[-1].get("start_off") is None:
            self.scenes[-1]["start_off"] = off


def anchor(narr, off, minw=3, maxw=9):
    words = narr[off:].split()
    for k in range(minw, min(maxw, len(words)) + 1):
        ph = " ".join(words[:k])
        ph = re.sub(r"[,;:.!?]+$", "", ph)
        if narr.lower().find(ph.lower()) == off and ph:
            return ph
    return None


def _scene_visual(sc, payload, chapter, narr, notes):
    cue = sc["cue"]; kind = cue["_kind"]; sid = cue.get("id", "")
    heading = screen(cue.get("text")) or chapter
    p = payload.get(sid) or {}
    items, code, note = payload_items(p, split_list(cue.get("cols")) or None)
    if code is not None:
        return {"kind": "code", "heading": heading, "code": code, "label": cue.get("label", "Illustrative, confirm for your release")}
    if not items:
        if cue.get("from") or cue.get("to"):
            items = [{"t": x} for x in split_list(cue.get("from"))] + [{"t": x, "s": "blue"} for x in split_list(cue.get("to"))]
        for key in ("items", "steps", "nodes", "layers", "checks", "rows", "left", "right", "top", "bottom"):
            if key in ("left", "right", "top", "bottom") and cue.get(key):
                items.append({"t": screen(cue[key])})
            else:
                items += [{"t": screen(x)} for x in split_list(cue.get(key))]
        if kind == "pitfall":
            items = [{"t": heading, "s": "red"}] + ([{"t": screen(cue["fix"]), "s": "green"}] if cue.get("fix") else [])
            heading = "Pitfall and fix"
    # build steps with on-screen text become extra cards; steps without text reveal the next listed item
    listed = len(items)
    reveal = 0
    for st in sc["steps"]:
        a = anchor(narr, st["off"]) if st.get("off") is not None else None
        if st.get("text"):
            items.append({"t": screen(st["text"]), "at": a})
        elif a and reveal < listed:
            reveal += 1
            if reveal < listed:
                items[reveal]["at"] = a
    if kind == "challenger":
        items = [{"t": heading, "b": "Question from the audience", "s": "amber"}] + [i for i in items if i.get("t") != heading]
        heading = "Question"
    if not items:
        items = [{"t": heading, "s": "blue"}]
        heading = chapter
    items = [i for i in items if i.get("t")]
    if not items:
        items = [{"t": heading, "s": "blue"}]
    # keep at most 12 cards, no duplicate titles
    seen, out = set(), []
    for i in items:
        if i["t"] in seen: continue
        seen.add(i["t"]); out.append({k: v for k, v in i.items() if v is not None})
    if len(out) > 12:
        notes.append(f"{sid}: {len(out)} cards, kept 12")
        out = out[:12]
    vk = "check" if kind == "checklist" else ("flow" if kind in ("architecture", "timeline", "migration_path") and 2 <= len(out) <= 6 else "cards")
    v = {"kind": vk, "heading": heading}
    if vk == "flow":
        v["nodes"] = out
    else:
        v["items"] = out
    if note and vk != "flow" and len(note) < 110:
        v["note"] = note
    if cue.get("illustrative") == "true" and vk == "cards" and "note" not in v:
        v["note"] = "Illustrative values"
    return v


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


def scene_visual(sc, payload, chapter, narr, notes):
    v = _scene_visual(sc, payload, chapter, narr, notes)
    v["v3cue"] = v3cue(sc["cue"], sc["cue"].get("_kind"))
    return v


def convert(path, n, title, nxt, version, sources, flags):
    secs, payload = load(path)
    out_secs, notes, spoken_all = [], [], {}
    sid_n = 0
    end_narr = None
    for s in secs:
        b = Builder()
        title_cue = None
        cur = None
        end_seen = False
        end_b = Builder()
        for it in s["items"]:
            if it[0] == "cue":
                c = it[1]
                if c["_kind"] == "chapter_wipe":
                    continue
                if c["_kind"] == "end_card":
                    end_seen = True; continue
                if c["_kind"] == "step":
                    if cur is not None:
                        st = {"text": c.get("text"), "off": None}
                        cur["steps"].append(st); b.pending_steps.append(st)
                    continue
                if c["_kind"] == "title_slide":
                    title_cue = c
                cur = {"cue": c, "steps": [], "start_off": None}
                b.scenes.append(cur)
            else:
                (end_b if end_seen else b).add_text(it[2])
        if end_seen:
            end_narr = end_b
        if not b.narr:
            continue
        chapter = s["title"]
        is_title = s["num"] == "0"
        if is_title:
            vis = {"kind": "title", "kicker": "Moving to Maximo Application Suite 9.2", "title": title, "subtitle": ""}
            sec = {"id": f"{sid_n:02d}", "chapter": "Title", "narration": b.narr, "visual": vis,
                   "notes": "House title slide: series name, title, company line. No episode number."}
        else:
            subs = []
            for k, sc in enumerate(b.scenes):
                if sc.get("start_off") is None:
                    continue
                if sc["cue"]["_kind"] == "title_slide":
                    v = {"kind": "title", "kicker": "Moving to Maximo Application Suite 9.2", "title": title,
                         "subtitle": "SCAITECHS LTD · Data Analytics, Engineering and Solution Architecture"}
                else:
                    v = scene_visual(sc, payload, chapter, b.narr, notes)
                st = "start" if not subs else anchor(b.narr, sc["start_off"])
                if st is None:
                    notes.append(f"{sc['cue'].get('id')}: no unique start anchor, merged into previous scene")
                    continue
                if subs:
                    v["start"] = st
                subs.append(v)
            if not subs:
                subs = [{"kind": "cards", "heading": chapter, "items": [{"t": chapter, "s": "blue"}]}]
            # drop item anchors that fall before their scene starts or are missing
            vis = subs[0] if len(subs) == 1 else {"kind": "multi", "scenes": subs}
            if len(subs) > 1:
                for k in range(len(subs) - 1):
                    subs[k]["end"] = subs[k + 1]["start"]
                subs[0]["start"] = "start"; subs[-1]["end"] = "end"
            sec = {"id": f"{sid_n:02d}", "chapter": chapter, "bar": chapter if len(chapter) <= 34 else chapter[:32].rsplit(" ", 1)[0].rstrip(",;:"),
                   "narration": b.narr, "visual": vis}
        spoken_all[sec["id"]] = " ".join(b.spoken)
        out_secs.append(sec); sid_n += 1
    # end card section
    end_text = end_narr.narr if end_narr and end_narr.narr else ""
    out_secs.append({"id": f"{sid_n:02d}", "chapter": "Next", "narration": end_text,
                     "visual": {"kind": "end", "title": title, "subtitle": "Read the full guide at www.scaitechs.com",
                                "next": ("Next in this series: " + nxt) if nxt else "Watch the whole series in the playlist"},
                     "notes": "End card: author block, guide link, next title (no episode number), AI-presenter notice, disclaimer."})
    spoken_all[f"{sid_n:02d}"] = " ".join(end_narr.spoken) if end_narr else ""
    return out_secs, notes, spoken_all


def write_content(epdir, n, title, secs, version, sources, flags):
    ep = {"name": f"MAS92_Ep{n:02d}_v{version}", "narration": f"MAS92_Ep{n:02d}_Narration_v{version}", "version": version,
          "date": "21 December 2026", "title": title, "series_line": "Moving to Maximo Application Suite 9.2.",
          "source": f"{sources.get('scene_plan')} (narration word for word from {sources.get('script')})", "hold": float(flags.pop("hold", 20.0)) if flags else 20.0,
          "sources": sources, "sections": secs}
    body = json.dumps(ep, indent=1, ensure_ascii=False)
    py = ('# Generated by tools/mas92_v3_from_scenecues.py from the final scene plan (remake v3, 21 Dec 2026). Do not hand-edit narration:\n'
          '# it is the scene plan\'s narration word for word, in written caption form; {PRESENTER_NAME} comes from\n'
          '# episodes/_series/presenter_solution_architecture.json. Regenerate with tools/mas92_v3_build_all.py.\n'
          'import json\n'
          f'EP = json.loads(r"""{body}""")\n'
          f'FLAGS = json.loads(r"""{json.dumps(flags or {}, ensure_ascii=False)}""")\n')
    open(os.path.join(epdir, "content.py"), "w", encoding="utf-8").write(py)
    mk = ('#!/usr/bin/env python3\n'
          '"""Builds script.md, ssml/, timings_est.json, spec.json and episode.json from content.py (remake v3 builder)."""\n'
          'import os, sys\n'
          'HERE = os.path.dirname(os.path.abspath(__file__))\n'
          'sys.path.insert(0, os.path.join(HERE, "..", "_series")); sys.path.insert(0, HERE)\n'
          'from series_mas92_v3 import build_v3\n'
          'from content import EP, FLAGS\n'
          'build_v3(HERE, EP, FLAGS)\n')
    open(os.path.join(epdir, "make_spec.py"), "w", encoding="utf-8").write(mk)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("scenecues"); ap.add_argument("epdir")
    ap.add_argument("--n", type=int, required=True); ap.add_argument("--title", required=True); ap.add_argument("--next", default="")
    ap.add_argument("--version", default="3.1"); ap.add_argument("--sources", default="{}"); ap.add_argument("--flags", default="{}")
    a = ap.parse_args()
    secs, notes, spoken = convert(a.scenecues, a.n, a.title, a.next, a.version, json.loads(a.sources), json.loads(a.flags))
    write_content(a.epdir, a.n, a.title, secs, a.version, json.loads(a.sources), json.loads(a.flags))
    json.dump(spoken, open(os.path.join(a.epdir, "source", "spoken_sections.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    for x in notes: print("note:", x)
    print(f"{a.epdir}: {len(secs)} sections")
