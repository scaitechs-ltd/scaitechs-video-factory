#!/usr/bin/env python3
"""Teaser script builder (v1.0, 13 Dec 2026).

Distils a long episode into a 40-60 second intro: a hook, 3-5 key points, one "why it matters" line and a
call to action. Reads the episode's episode.json, script.md and spec.json; writes
  episodes/<ep>/teaser/teaser.json            content and timings plan used by renderer/teaser.py
  episodes/<ep>/teaser/ssml/<Name>_Teaser_Narration_v1.0_part1.ssml   short narration (about 110-140 words)
A hand-edited teaser.json with "locked": true is never overwritten.

usage: python3 tools/make_teaser_script.py episodes/evo_ep02 [episodes/mas92_ep01 ...]
"""
import hashlib, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VERSION = "1.0"
SKIP = re.compile(r"^(title|summary|recap|close|closing|end|wrap|next|key takeaways?|takeaways?|introduction|intro|"
                  r"what this episode covers|checklist|in short|tips|a few tips|disclaimer|sources)\b", re.I)
SMALL = {"a", "an", "and", "as", "at", "but", "by", "for", "in", "of", "on", "or", "the", "to", "vs", "with", "from", "into"}
WORDNUM = {2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight", 9: "nine", 10: "ten",
           11: "eleven", 12: "twelve", 1: "one", 0: "zero"}


def title_case(s):
    out = []
    for i, w in enumerate(s.split()):
        if i and w.lower() in SMALL:
            out.append(w.lower())
        elif w[:1].islower():
            out.append(w[:1].upper() + w[1:])
        else:
            out.append(w)
    return " ".join(out)


def parse_script(path):
    rows = []
    for ln in open(path, encoding="utf-8"):
        if not ln.startswith("|") or ln.startswith("|---") or ln.startswith("| #"):
            continue
        cells = [c.strip() for c in ln.strip().strip("|").split("|")]
        if len(cells) >= 6 and re.match(r"^\d+$", cells[0]):
            rows.append({"id": cells[0], "section": cells[1], "narration": cells[5]})
    return rows


def sentences(text):
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+(?=[A-Z])", text) if s.strip()]


def clip_words(s, n):
    w = s.split()
    if len(w) <= n:
        return s.rstrip(".")
    cut = " ".join(w[:n])
    cut = re.sub(r"[,;:]\s*\S*$", "", cut)
    return cut.rstrip(",;:. ")


BAD_START = re.compile(r"^(first|second|third|finally|and|but|so|also|a few|here|in this|this episode|today|"
                       r"always confirm|mri software's public|ibm's public|microsoft's public|according to)\b", re.I)
PAIN = re.compile(r"\b(fail|fails|break|breaks|broken|wrong|risk|cost|costs|surpris|problem|still|depends|lost|late|"
                  r"miss|never|without|too many|hidden|nobody|every)\w*", re.I)
WHY = re.compile(r"\b(once|means|so that|reliable|trust|faster|cheaper|saves|avoid|confidence|matters|pays)\w*", re.I)
DISCLAIM = re.compile(r"(official guidance|vendor's documentation|not professional advice|confirm details)", re.I)


def score(sent, want=None):
    n = len(sent.split())
    sc = 0 if 7 <= n <= 20 else -abs(n - 13) / 3
    if BAD_START.match(sent): sc -= 3
    if DISCLAIM.search(sent): sc -= 10
    if sent.endswith("?"): sc += 1
    if want is not None and want.search(sent): sc += 2
    return sc


def best(sents, want=None, avoid=()):
    cands = [x for x in sents if x not in avoid] or sents
    return max(cands, key=lambda x: score(x, want)) if cands else ""


def gemini_polish(title, series, content, hook, points, why):
    """Optional: Gemini rewrites the extracted copy into punchier lines (same facts, nothing new)."""
    import requests
    src = "\n".join(f"## {r['section']}\n{r['narration']}" for r in content)[:12000]
    prompt = (
        "You write the copy for a 45-second LinkedIn teaser of a SCAITECHS LTD explainer video. Use ONLY facts in the source. "
        "British English, product names in full (Maximo Application Suite, never MAS), no client names, no hype words "
        "(game-changer, unlock, delve, revolutionise), no emojis, no exclamation marks. Return JSON only: "
        '{"hook": "<a question or pain point, max 12 words>", "points": [{"title": "<Title Case, max 6 words>", '
        '"line": "<one plain sentence, max 14 words>"}] (3 to 5 items), "why": "<why it matters, max 14 words>"}\n'
        f"Series: {series}\nEpisode title: {title}\nDraft: {json.dumps({'hook': hook, 'points': points, 'why': why})}\n"
        f"Source narration:\n{src}")
    key = os.environ["GEMINI_API_KEY"]
    for model in ("gemini-flash-latest", "gemini-2.5-flash"):
        r = requests.post(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",
                          params={"key": key}, timeout=120,
                          json={"contents": [{"parts": [{"text": prompt}]}],
                                "generationConfig": {"responseMimeType": "application/json", "temperature": 0.4}})
        if r.ok:
            d = json.loads(r.json()["candidates"][0]["content"]["parts"][0]["text"])
            pts = [{"title": title_case(clip_words(p["title"], 6)), "line": clip_words(p["line"], 16) + "."}
                   for p in d.get("points", [])][:5]
            if len(pts) >= 3 and d.get("hook") and d.get("why"):
                h = clip_words(d["hook"], 14); h = h if h.endswith("?") else h + "."
                return h, pts, clip_words(d["why"], 16) + "."
    raise RuntimeError("no usable answer")


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def build(ep):
    cfg = json.load(open(os.path.join(ep, "episode.json"), encoding="utf-8"))
    out_dir = os.path.join(ep, "teaser")
    tj = os.path.join(out_dir, "teaser.json")
    if os.path.exists(tj) and json.load(open(tj, encoding="utf-8")).get("locked"):
        print(f"{ep}: teaser.json is locked, kept as it is")
        return tj
    rows = parse_script(os.path.join(ep, cfg.get("script", "script.md")))
    spec = json.load(open(os.path.join(ep, cfg.get("spec", "spec.json")), encoding="utf-8"))
    series = spec.get("series_label", "") or cfg.get("series", "")
    head = open(os.path.join(ep, cfg.get("script", "script.md")), encoding="utf-8").read(600)
    m = re.search(r"Episode (\d+) of (\d+)", head)
    ep_label = f"Episode {m.group(1)} of {m.group(2)}" if m else ""
    # spec scene titles are the short on-screen headings; use them as key points
    scene_titles = {}
    for sec in spec.get("sections", []):
        for sc in sec.get("scenes", []):
            if sc.get("title"):
                scene_titles.setdefault(sec["id"], sc["title"])
                break
    content = [r for r in rows if r["id"] != "00" and not SKIP.match(r["section"])]
    if not content:
        content = rows[1:]
    # hook: a pain point from the first content section, phrased as the opening line
    early = [x for r in content[:2] for x in sentences(r["narration"])] or [cfg["title"]]
    hook_src = best(early, PAIN)
    hook = clip_words(hook_src, 14)
    if not hook.endswith("?"):
        hook = hook + "."
    # 3-5 key points spread evenly across the episode
    n = max(3, min(5, len(content)))
    idx = sorted({round(i * (len(content) - 1) / max(1, n - 1)) for i in range(n)}) if len(content) > 1 else [0]
    points = []
    for i in idx:
        r = content[i]
        title = clip_words(title_case(scene_titles.get(r["id"], r["section"])), 8)
        ss = sentences(r["narration"])
        line = clip_words(best(ss, None, avoid=(hook_src,)), 16) if ss else ""
        points.append({"title": title, "line": line + "."})
    late = [x for r in content[-2:] for x in sentences(r["narration"])] or [cfg["title"]]
    why = clip_words(best(late, WHY, avoid=(hook_src,) + tuple(x for r in content[-1:] for x in sentences(r["narration"])[:0]) + tuple(pp["line"].rstrip(".") + "." for pp in points)), 16) + "."
    if os.environ.get("GEMINI_API_KEY") and "--no-ai" not in sys.argv:
        try:
            hook, points, why = gemini_polish(cfg["title"], series, content, hook, points, why)
        except Exception as e:  # never block a teaser on the copywriter
            print(f"{ep}: Gemini copy polish skipped ({e})")
    data = {
        "name": f"{cfg['name']}_Teaser_v{VERSION}",
        "episode": cfg["name"], "title": cfg["title"], "series": series, "episode_label": ep_label,
        "theme": cfg.get("theme"), "presenter": cfg.get("presenter"), "engine": cfg.get("engine", "auto"),
        "style": int(hashlib.sha256(cfg["name"].split("_v")[0].encode()).hexdigest(), 16) % 4,
        "hook": hook, "points": points, "why": why,
        "cta": "Full video: scaitechs.com",
        "disclaimer": "General information only, not professional advice. © SCAITECHS LTD.",
        "locked": False,
    }
    os.makedirs(os.path.join(out_dir, "ssml"), exist_ok=True)
    json.dump(data, open(tj, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    # narration: hook, "in this episode", one line per point, why it matters, call to action (no brand at the start)
    words = lambda s: len(re.sub(r"<[^>]+>", " ", s).split())
    body = [f"<p>{esc(hook)}</p><break time=\"350ms\"/>",
            f"<p>{esc(series)}{', ' + ep_label.lower().replace(' of ', ' of ') if ep_label else ''}: {esc(cfg['title'])}.</p><break time=\"400ms\"/>"]
    for i, p in enumerate(points):
        body.append(f"<p>{esc(p['title'])}.<break time=\"200ms\"/> {esc(p['line'])}</p><break time=\"350ms\"/>")
    body.append(f"<p>{esc(why)}</p><break time=\"350ms\"/>")
    body.append("<p>Watch the full video on <sub alias=\"Sky Tecks dot com\">scaitechs.com</sub>.</p>")
    # keep it short: drop point lines from the end until under 140 words
    while sum(words(b) for b in body) > 125 and any(". " in b for b in body[2:-2]):
        for k in range(len(body) - 3, 1, -1):
            b = body[k]
            if "<break time=\"200ms\"/> " in b:
                body[k] = b.split("<break time=\"200ms\"/> ")[0] + "</p><break time=\"300ms\"/>"
                break
        else:
            break
    ssml = ('<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xmlns:mstts="http://www.w3.org/2001/mstts" xml:lang="en-GB">\n'
            f'  <!-- {data["name"]}, teaser narration, part 1 of 1. Generated by tools/make_teaser_script.py. -->\n'
            '  <voice name="en-GB-RyanNeural">\n    <mstts:silence type="Leading-exact" value="300ms"/>\n    '
            + "\n    ".join(body) + "\n  </voice>\n</speak>\n")
    sp = os.path.join(out_dir, "ssml", f"{cfg['name'].split('_v')[0]}_Teaser_Narration_v{VERSION}_part1.ssml")
    for old in os.listdir(os.path.join(out_dir, "ssml")):
        if old.endswith(".ssml") and os.path.join(out_dir, "ssml", old) != sp:
            pass  # older versions stay, never renamed or deleted
    open(sp, "w", encoding="utf-8").write(ssml)
    # a tiny episode.json so tools/tts.py can record the teaser like any episode
    tcfg = {"name": data["name"], "title": cfg["title"], "ssml_dir": "ssml", "audio_dir": "audio",
            "parts": f"audio/{os.path.basename(sp)[:-5].replace('part1', 'part{n}')}.mp3",
            "series": cfg.get("series"), "presenter": cfg.get("presenter"), "engine": cfg.get("engine", "auto"),
            "theme": cfg.get("theme")}
    json.dump(tcfg, open(os.path.join(out_dir, "episode.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print(f"{ep}: {data['name']}  style {data['style']}  {sum(words(b) for b in body)} words")
    return tj


if __name__ == "__main__":
    for e in sys.argv[1:]:
        build(e.rstrip("/"))
