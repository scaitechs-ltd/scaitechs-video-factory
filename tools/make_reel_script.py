#!/usr/bin/env python3
"""Reel script builder (v1.1, 13 Dec 2026).

Distils a 10-15 minute episode into a 2:40-2:55 vertical reel (hard cap 3:00, so one file fits YouTube Shorts,
Instagram Reels, TikTok, LinkedIn and X): a hook on the problem (no title card, 26 Dec 2026), 5-7 chapters (each with its own visual:
cards, flow, stat or checklist, taken from the episode's own on-screen boxes), why it matters and the call to action.
Reads episode.json, script.md and spec.json; writes
  episodes/<ep>/reel/reel.json        content plan used by renderer/reel.py
  episodes/<ep>/reel/ssml/<Name>_Reel_Narration_v1.0_part1.ssml
  episodes/<ep>/reel/episode.json     so tools/tts.py records it like any episode
A hand-edited reel.json with "locked": true is never overwritten. Gemini rewrites the copy when GEMINI_API_KEY is
set (same facts only); otherwise the copy is extracted from the script.

usage: python3 tools/make_reel_script.py episodes/mas92_ep01 [episodes/evo_ep02 ...] [--no-ai]
"""
import hashlib, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import make_teaser_script as T  # parse_script, sentences, clip_words, title_case, score, best, esc, SKIP

VERSION = "1.1"
WORDS_MAX = 375          # v1.1: the voices run about 2.2 words/s with pauses, so 375 words land near 2:50
CHAPTERS_MAX = 7
NUM = re.compile(r"\b(\d{1,3}(?:[.,]\d+)?\s?(?:%|per cent|percent|times|days|weeks|months|hours|minutes|GB|TB))(?![\w.])")


def wc(s):
    return len(re.sub(r"<[^>]+>", " ", s).split())


def visuals_for(section):
    """Cards from the first scene of a spec section that has boxes; flow when it has arrows."""
    for sc in section.get("scenes", []):
        els = sc.get("elements", [])
        boxes = [e for e in els if e.get("type") == "box" and e.get("title")]
        if not boxes:
            continue
        items = [{"title": T.clip_words(b["title"], 5), "body": T.clip_words(b.get("body", ""), 9)} for b in boxes][:5]
        arrows = any(e.get("type") == "arrow" for e in els)
        return {"type": "flow" if arrows and 3 <= len(items) <= 5 else "cards", "items": items}
    return None


def pick_visual(sec, narration, k):
    v = visuals_for(sec) if sec else None
    m = NUM.search(narration)
    if m and (not v or k % 3 == 2):
        sent = next((s for s in T.sentences(narration) if m.group(1) in s), narration)
        return {"type": "stat", "value": m.group(1).strip(), "label": T.clip_words(sent, 12)}
    if v:
        return v
    ss = T.sentences(narration)
    return {"type": "checklist", "items": [{"title": T.clip_words(s, 6), "body": ""} for s in ss[:3]] or
            [{"title": "Key point", "body": ""}]}


def gemini_polish(cfg, series, content, draft):
    import requests
    src = "\n".join(f"## {r['section']}\n{r['narration']}" for r in content)[:20000]
    prompt = (
        "You write the narration and on-screen copy for a vertical social-media reel (2 minutes 40 to 2 minutes 50, "
        "hard maximum 370 spoken words in total) summarising a SCAITECHS LTD explainer video. Use ONLY facts in the source. "
        "British English, sounds like a senior British IT architect talking to peers, plain and concrete. Product names in "
        "full (Maximo Application Suite, never MAS; MRI Evolution). No client names, no hype words (game-changer, unlock, "
        "delve, revolutionise, seamless), no emojis, no exclamation marks, never start with the company name. "
        "The hook is the first thing heard: name the viewer's mistake, its cost or its symptom in the first sentence, "
        "max 10 words; no greeting, no presenter introduction, no series or episode name. "
        "Keep the draft's chapter order and its visual blocks; you may shorten their wording. Return JSON only, same shape "
        "as the draft: {hook, chapters:[{title (Title Case, max 6 words), narration (2-3 sentences, 35-55 words), "
        "visual}], why (max 18 words)}.\n"
        f"Series: {series}\nEpisode title: {cfg['title']}\nDraft: {json.dumps(draft, ensure_ascii=False)}\nSource:\n{src}")
    key = os.environ["GEMINI_API_KEY"]
    for model in ("gemini-flash-latest", "gemini-2.5-flash"):
        r = requests.post(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",
                          params={"key": key}, timeout=180,
                          json={"contents": [{"parts": [{"text": prompt}]}],
                                "generationConfig": {"responseMimeType": "application/json", "temperature": 0.4}})
        if not r.ok:
            continue
        d = json.loads(r.json()["candidates"][0]["content"]["parts"][0]["text"])
        ch = d.get("chapters") or []
        if d.get("hook") and d.get("why") and 4 <= len(ch) <= CHAPTERS_MAX and all(c.get("narration") for c in ch):
            for c, old in zip(ch, draft["chapters"]):
                c["title"] = T.title_case(T.clip_words(c.get("title") or old["title"], 6))
                c["visual"] = c.get("visual") or old["visual"]
            return d["hook"].strip(), ch, d["why"].strip()
    raise RuntimeError("no usable answer")


def build(ep):
    cfg = json.load(open(os.path.join(ep, "episode.json"), encoding="utf-8"))
    out_dir = os.path.join(ep, "reel")
    rj = os.path.join(out_dir, "reel.json")
    if os.path.exists(rj) and json.load(open(rj, encoding="utf-8")).get("locked"):
        print(f"{ep}: reel.json is locked, kept as it is"); return rj
    script = os.path.join(ep, cfg.get("script", "script.md"))
    rows = T.parse_script(script)
    spec = json.load(open(os.path.join(ep, cfg.get("spec", "spec.json")), encoding="utf-8"))
    series = spec.get("series_label", "") or cfg.get("series", "")
    m = re.search(r"Episode (\d+) of (\d+)", open(script, encoding="utf-8").read(600))
    ep_label = f"Episode {m.group(1)} of {m.group(2)}" if m else ""
    secs = {s["id"]: s for s in spec.get("sections", [])}
    content = [r for r in rows if r["id"] != "00" and not T.SKIP.match(r["section"])] or rows[1:]
    hook_rows = [r for r in content if re.match(r"hook", r["section"], re.I)]
    body = [r for r in content if r not in hook_rows] or content
    early = [x for r in (hook_rows or content[:1]) for x in T.sentences(r["narration"])] or [cfg["title"]]
    hook = " ".join(early[:2]) if wc(" ".join(early[:2])) <= 34 else T.best(early, T.PAIN)
    n = max(4, min(CHAPTERS_MAX, len(body)))
    idx = sorted({round(i * (len(body) - 1) / max(1, n - 1)) for i in range(n)}) if len(body) > 1 else [0]
    chapters = []
    for k, i in enumerate(idx):
        r = body[i]; sec = secs.get(r["id"], {})
        title = T.title_case(T.clip_words(sec.get("chapter") or r["section"], 6))
        ss = [s for s in T.sentences(r["narration"]) if not T.DISCLAIM.search(s)]
        narr, w = [], 0
        for s in ss:
            if w + wc(s) > 50 and narr:
                break
            narr.append(s); w += wc(s)
        narration = " ".join(narr) or r["narration"]
        chapters.append({"title": title, "narration": narration, "visual": pick_visual(sec, r["narration"], k)})
    late = [x for r in content[-2:] for x in T.sentences(r["narration"])] or [cfg["title"]]
    why = T.clip_words(T.best(late, T.WHY), 18) + "."
    draft = {"hook": hook, "chapters": chapters, "why": why}
    if os.environ.get("GEMINI_API_KEY") and "--no-ai" not in sys.argv:
        try:
            hook, chapters, why = gemini_polish(cfg, series, content, draft)
        except Exception as e:  # never block a reel on the copywriter
            print(f"{ep}: Gemini copy polish skipped ({e})")
    # keep the spoken length under the cap: trim the longest chapter's last sentence until it fits
    outro = "The full video, with every step and diagram, is on scaitechs.com."
    total = lambda: wc(hook) + sum(wc(c["narration"]) for c in chapters) + wc(why) + wc(outro)
    while total() > WORDS_MAX:
        c = max(chapters, key=lambda c: wc(c["narration"]))
        ss = T.sentences(c["narration"])
        if len(ss) < 2:
            chapters.remove(min(chapters, key=lambda c: wc(c["narration"])))
            if len(chapters) <= 4: break
            continue
        c["narration"] = " ".join(ss[:-1])
    name = f"{cfg['name']}_Reel_v{VERSION}"
    data = {
        "name": name, "episode": cfg["name"], "title": cfg["title"], "series": series, "episode_label": ep_label,
        "theme": cfg.get("theme"), "presenter": cfg.get("presenter"), "engine": cfg.get("engine", "auto"),
        "style": int(hashlib.sha256((cfg["name"].split("_v")[0] + "reel").encode()).hexdigest(), 16) % 4,
        "opening": "problem",
        "hook": hook, "chapters": chapters, "why": why,
        "cta": "Full video on scaitechs.com",
        "disclaimer": "General information only, not professional advice. © SCAITECHS LTD.",   # the renderer adds the last card with data/legal_notes.json
        "avatar": {"engine": "sadtalker", "label": "AI presenter (synthetic, not a real person)",
                   "segments": ["hook", "why", "cta"]},
        "max_seconds": 179, "locked": False,
    }
    os.makedirs(os.path.join(out_dir, "ssml"), exist_ok=True)
    json.dump(data, open(rj, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    e = T.esc
    paras = [f"<p>{e(hook)}</p><break time=\"450ms\"/>"]
    for c in chapters:
        paras.append(f"<p>{e(c['title'])}.<break time=\"250ms\"/> {e(c['narration'])}</p><break time=\"450ms\"/>")
    paras.append(f"<p>{e(why)}</p><break time=\"400ms\"/>")
    paras.append("<p>The full video, with every step and diagram, is on <sub alias=\"Sky Teck dot com\">scaitechs.com</sub>.</p>")
    ssml = ('<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xmlns:mstts="http://www.w3.org/2001/mstts" xml:lang="en-GB">\n'
            f'  <!-- {name}, reel narration, part 1 of 1. Generated by tools/make_reel_script.py. -->\n'
            '  <voice name="en-GB-RyanNeural">\n    <mstts:silence type="Leading-exact" value="300ms"/>\n    '
            + "\n    ".join(paras) + "\n  </voice>\n</speak>\n")
    sp = os.path.join(out_dir, "ssml", f"{cfg['name'].split('_v')[0]}_Reel_Narration_v{VERSION}_part1.ssml")
    open(sp, "w", encoding="utf-8").write(ssml)
    tcfg = {"name": name, "title": cfg["title"], "ssml_dir": "ssml", "audio_dir": "audio",
            "parts": f"audio/{os.path.basename(sp)[:-5].replace('part1', 'part{n}')}.mp3",
            "series": cfg.get("series"), "presenter": cfg.get("presenter"), "engine": cfg.get("engine", "auto"),
            "theme": cfg.get("theme")}
    json.dump(tcfg, open(os.path.join(out_dir, "episode.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print(f"{ep}: {name}  {len(chapters)} chapters  {total()} words  style {data['style']}")
    return rj


if __name__ == "__main__":
    for a in sys.argv[1:]:
        if not a.startswith("--"):
            build(a.rstrip("/"))
