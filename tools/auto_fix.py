#!/usr/bin/env python3
"""Automatic fix loop for episodes whose newest version failed the Gemini review (v1.0, 13 Dec 2026).

Runs in GitHub Actions, so it keeps working when Claude is not available.
For each episode whose current version (episode.json "name") has a NOT_GREEN review:
  - only narration/pronunciation problems are fixed here (captions, visuals and timing go to Flavio's list);
  - Gemini proposes minimal SSML edits (a <sub alias="..."> or a small rewording) for the HIGH issues;
  - edits are applied only if every SSML file stays valid XML;
  - the version in episode.json is bumped (v1.4 -> v1.5) and the episode's narration is recorded again
    (the workflow then starts narration -> render -> review as usual).
At most MAX_ATTEMPTS automatic attempts per episode; after that it is listed in status/autofix.json
"needs_attention" and shown on the dashboard.

usage: python3 tools/auto_fix.py          (prints the changed episode folders, one per line, on stdout)
env:   GEMINI_API_KEY
"""
import glob, json, os, re, sys, time, xml.dom.minidom
import requests

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
API = "https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent"
MODELS = ["gemini-flash-latest", "gemini-flash-lite-latest", "gemini-pro-latest"]
MAX_ATTEMPTS = 3
FIXABLE = {"pronunciation", "narration", "audio", "spelling"}
STATE = os.path.join(ROOT, "status", "autofix.json")

PROMPT = """You fix narration scripts (SSML for a British English text-to-speech voice) for SCAITECHS LTD explainer videos.
A reviewer listened to the rendered video and reported the problems below. Propose the smallest edits to the SSML text
that will make the voice say it correctly next time. Tools you may use:
- wrap a word in <sub alias="how to say it">word</sub> (e.g. <sub alias="A W S">AWS</sub>, <sub alias="pro-file">profile</sub>);
- replace "Word:<break" with "Word.<break" when the voice adds a stray sound after a colon;
- reword a short phrase if a sub alias cannot fix it (keep the meaning and British spelling).
Never change the company name markup, <voice>, <speak> or <break> tags, and never invent facts.
If a problem is a one-off glitch of the voice (stutter, cut-off, repeated line, mixed voices) and no text change helps, propose no edit for it:
the narration is recorded again anyway.
Answer JSON only: {"edits":[{"file":"<file name>","find":"<exact text that occurs in that file>","replace":"<new text>"}],"note":"<one line>"}

Problems (time, type, detail):
{issues}

SSML files:
{files}
"""


def load(p, default):
    try:
        return json.load(open(p, encoding="utf-8"))
    except Exception:
        return default


def episodes():
    out = {}
    for p in glob.glob(os.path.join(ROOT, "episodes", "*", "episode.json")):
        e = load(p, {})
        if e.get("name") and not e.get("narration_locked"):   # 21 Dec 2026: locked v3 narration is word for word
            out[e["name"]] = os.path.basename(os.path.dirname(p))
    return out


def review_of(name):
    m = re.match(r"^(.*)_(v[\d.]+)$", name)
    return load(os.path.join(ROOT, "reviews", f"review_{m.group(1)}_{m.group(2)}.json"), None) if m else None


def bump(name):
    base, v = name.rsplit("_v", 1)
    parts = v.split(".")
    parts[-1] = str(int(parts[-1]) + 1)
    return f"{base}_v{'.'.join(parts)}"


def ask_gemini(key, issues, files):
    body = {"contents": [{"role": "user", "parts": [{"text": PROMPT.replace("{issues}", issues).replace("{files}", files)}]}],
            "generationConfig": {"responseMimeType": "application/json", "temperature": 0.1}}
    why = []
    for m in MODELS:
        for attempt in range(3):
            r = requests.post(API.format(m=m), params={"key": key}, json=body, timeout=300)
            if r.status_code == 404 or (r.status_code == 429 and "per day" in r.text.lower()):
                why.append(f"{m}: {r.status_code}"); break
            if r.status_code in (429, 500, 503):
                time.sleep(20 * (attempt + 1)); continue
            if r.status_code != 200:
                why.append(f"{m}: {r.status_code}"); break
            try:
                txt = "".join(p.get("text", "") for p in r.json()["candidates"][0]["content"]["parts"])
                return json.loads(re.sub(r"^```(?:json)?|```$", "", txt.strip()).strip())
            except Exception:
                why.append(f"{m}: unreadable answer"); break
    print("::warning::Gemini gave no fix (" + "; ".join(why) + "); the narration is recorded again unchanged", file=sys.stderr)
    return {"edits": []}


def valid(text):
    try:
        xml.dom.minidom.parseString(text.encode("utf-8"))
        return True
    except Exception:
        return False


def main():
    key = os.environ.get("GEMINI_API_KEY", "")
    state = load(STATE, {"attempts": {}, "needs_attention": {}, "log": []})
    changed = []
    for name, folder in sorted(episodes().items()):
        rev = review_of(name)
        if not rev or rev.get("verdict") != "NOT_GREEN":
            continue
        base = name.rsplit("_v", 1)[0]
        high = [i for i in rev.get("issues", []) if str(i.get("severity", "")).lower() in ("high", "critical")]
        other = [i for i in high if str(i.get("type", "")).lower() not in FIXABLE]
        n = state["attempts"].get(base, 0)
        if other or n >= MAX_ATTEMPTS:
            why = ("not a narration problem: " + "; ".join(f"{i.get('time')} {i.get('detail', '')[:90]}" for i in other)) if other \
                else f"still failing after {n} automatic fixes"
            state["needs_attention"][name] = why[:400]
            continue
        ssml_dir = os.path.join(ROOT, "episodes", folder, "ssml")
        paths = sorted(glob.glob(os.path.join(ssml_dir, "*.ssml")))
        texts = {os.path.basename(p): open(p, encoding="utf-8").read() for p in paths}
        issues = "\n".join(f"- {i.get('time')} | {i.get('type')} | {i.get('detail')}" for i in high)
        files = "\n\n".join(f"=== {k} ===\n{v}" for k, v in texts.items())
        ans = ask_gemini(key, issues, files) if key else {"edits": []}
        applied = 0
        for ed in ans.get("edits", [])[:40]:
            f, find, rep = ed.get("file"), ed.get("find") or "", ed.get("replace")
            if f not in texts or not find or rep is None or find not in texts[f]:
                continue
            new = texts[f].replace(find, rep)
            if valid(new) and ("SCAITECHS" in new) == ("SCAITECHS" in texts[f]):
                texts[f] = new
                applied += 1
        for p in paths:
            open(p, "w", encoding="utf-8").write(texts[os.path.basename(p)])
        # record the whole narration again (a voice glitch is often gone on a new take)
        h = os.path.join(ROOT, "episodes", folder, "audio", ".tts_hashes.json")
        if os.path.exists(h):
            os.remove(h)
        ej = os.path.join(ROOT, "episodes", folder, "episode.json")
        e = load(ej, {})
        e["name"] = bump(name)
        with open(ej, "w", encoding="utf-8") as fh:
            json.dump(e, fh, indent=1, ensure_ascii=False)
            fh.write("\n")
        state["attempts"][base] = n + 1
        state["needs_attention"].pop(name, None)
        state["log"] = (state.get("log", []) + [{"from": name, "to": e["name"], "edits": applied,
                        "note": str(ans.get("note", ""))[:200], "at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}])[-200:]
        print(folder)
        changed.append(folder)
        print(f"{name} -> {e['name']}: {applied} edit(s), attempt {n + 1}", file=sys.stderr)
    os.makedirs(os.path.dirname(STATE), exist_ok=True)
    json.dump(state, open(STATE, "w", encoding="utf-8"), indent=1, ensure_ascii=False)


if __name__ == "__main__":
    main()
