#!/usr/bin/env python3
"""Italian reels and shorts to the website storage.   Author: Flavio Negri, SCAITECHS LTD. 26 December 2026.
Rule of Flavio Negri, 25 Dec 2026: only what passes all its tests goes live. A clip is taken only when, for exactly this drawing run:
 1 the automatic checks passed (length, loudness, picture, text inside its boxes);
 2 Gemini watched and listened to it (never the light model) and says GREEN, without a high or critical remark,
   OR (decision of Flavio Negri, 27 Dec 2026, 12:57, Italian clips only) the free speech test itc/speech.py passed: planted wrong
   speech was found on that machine, the script is heard, nothing else is said, no word has lost its ending. A "no" of Gemini
   for the same drawing still blocks the clip;
 3 the picture sheet of every scene was looked at and is GREEN;
 4 the text has not changed after the recording and a second reader has read it;
 5 it is not in publish/it_clips_hold.json (sentences the content review has corrected in English, open doubts).
The website shows it only while the English clip it was made from is still the live one.
usage: publish_lang_clips.py pending RESDIR | upload RESDIR CLIPDIR
Records: uploads/lang_clips_uploaded.json and status/lang_clips.json (read by the website build). Nothing goes to YouTube."""
import glob, hashlib, json, os, re, subprocess, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import publish_web as pw
P = lambda *a: os.path.join(pw.ROOT, *a)
DONE, SITE = P("uploads", "lang_clips_uploaded.json"), P("status", "lang_clips.json")
HOLD = json.load(open(P("publish", "it_clips_hold.json"), encoding="utf-8"))["clips"]


def load(p):
    try: return json.load(open(p, encoding="utf-8"))
    except Exception: return {}


# what the recogniser invents over the closing silence, and English words it only spells differently
GHOST = re.compile(r"\b(grazie|sottotitoli|qtss|visione|revisione)\b")
SPELLING = {"java", "mxloader", "servicenow", "timeout", "sfg20", "base64", "isnull", "standby", "block", "bell", "dell", "dall", "nell", "workshop1", "dpia", "saml", "glue", "query", "sustained"}


def speech_ok(q, i):
    if q.get("run") != i["run"] or not q.get("proof") or q.get("heard", 0) < .93: return False
    end = max([w[1] for w in q.get("words", [])] or [0]); real = [z for z in q["faults"] if not (z["why"].startswith("speech") and GHOST.search(z["text"]) and z["at"] > end - 9)]
    return not real and all(c[1] in SPELLING for c in q.get("cut", []))


def why_not(R, i):
    n = i["name"]; g, p, t = load(f"{R}/itc_rev/{n}.json"), load(f"{R}/itc_pic/{n}.json"), load(f"{R}/shorts_it/{n}.json"); w = []
    if f"{n} PASS |" not in i.get("check", "") or i.get("layout") or i.get("error"): w.append("automatic checks")
    seen = g.get("run") == i["run"]; green = seen and g.get("verdict") == "GREEN" and "lite" not in g.get("model", "lite") and not any(q["severity"].lower() in ("high", "critical") for q in g.get("issues", []))
    if not green and (seen or not speech_ok(load(f"{R}/itc_speech/{n}.json"), i)): w.append("Gemini or speech test")
    if n in HOLD: w.append("on hold")
    if p.get("run") != i["run"] or p.get("verdict") != "GREEN": w.append("picture sheet")
    if not t.get("reviewed") or hashlib.sha1(json.dumps([t.get("units"), t.get("labels")]).encode()).hexdigest()[:12] != i.get("text_sig"): w.append("text")
    return w


def ready(R):
    D = load(DONE)
    for f in sorted(glob.glob(f"{R}/itc/*.json")):
        i = load(f); n = i.get("name")
        if not n or D.get(n, {}).get("run") == i["run"]: continue
        w = why_not(R, i)
        if w: print(f"- {n}: held back, {', '.join(w)}", file=sys.stderr)
        else: yield i


def upload(R, d):
    D, S, bad = load(DONE), load(SITE), 0
    for i in list(ready(R)):
        n = i["name"]; mp4 = f"{d}/{i['run']}_{i['artifact']}/{n}.mp4"
        if not os.path.exists(mp4): continue
        k, kind = n.rsplit("_", 1); old = D.get(n, {}); t = "reels/it/" + i["file"] + (f".{old['n']}" if old else "") + "_916"; vtt = os.path.join(tempfile.mkdtemp(), "x.vtt")   # a corrected clip gets a new address
        subprocess.run([sys.executable, P("tools", "srt2vtt.py"), mp4[:-4] + ".srt", vtt], check=True)
        c = [pw.az_put(t + e, s, m) for e, s, m in ((".vtt", vtt, "text/vtt"), (".jpg", mp4[:-4] + ".poster.jpg", "image/jpeg"), (".mp4", mp4, "video/mp4"))]
        if any(x[0] != 201 for x in c): bad += 1; print(f"::warning::{n} did not reach the storage: {[x[0] for x in c]}"); continue
        url = f"https://{pw.ACCOUNT}.blob.core.windows.net/{pw.CONTAINER}/{t}"
        D[n] = dict(run=i["run"], url=url, at=pw.now(), n=int(old.get("n", 0)) + 1); S.setdefault(k, {}).setdefault("it", {})[kind] = dict(url=url, english=i["url_en"], title=i["title"])
        for p, o in ((DONE, D), (SITE, S)): json.dump(o, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1, sort_keys=True)
        print(f"- {n}: {url}", flush=True)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    if sys.argv[1] == "pending": print(" ".join(sorted({f"{i['run']}:{i['artifact']}" for i in ready(sys.argv[2])})[:80]))
    else: upload(sys.argv[2], sys.argv[3])
