#!/usr/bin/env python3
"""Italian reels and shorts to the website storage.   Author: Flavio Negri, SCAITECHS LTD. 26 December 2026.
Rule of Flavio Negri, 25 Dec 2026: only what passes all its tests goes live. A clip is taken only when, for exactly this drawing run:
 1 the automatic checks passed (length, loudness, picture, text inside its boxes);
 2 Gemini watched and listened to it (never the light model) and says GREEN, without a high or critical remark;
 3 the picture sheet of every scene was looked at and is GREEN;
 4 the text has not changed after the recording and a second reader has read it.
The website shows it only while the English clip it was made from is still the live one.
usage: publish_lang_clips.py pending RESDIR | upload RESDIR CLIPDIR
Records: uploads/lang_clips_uploaded.json and status/lang_clips.json (read by the website build). Nothing goes to YouTube."""
import glob, hashlib, json, os, subprocess, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import publish_web as pw
P = lambda *a: os.path.join(pw.ROOT, *a)
DONE, SITE = P("uploads", "lang_clips_uploaded.json"), P("status", "lang_clips.json")


def load(p):
    try: return json.load(open(p, encoding="utf-8"))
    except Exception: return {}


def why_not(R, i):
    n = i["name"]; g, p, t = load(f"{R}/itc_rev/{n}.json"), load(f"{R}/itc_pic/{n}.json"), load(f"{R}/shorts_it/{n}.json"); w = []
    if f"{n} PASS |" not in i.get("check", "") or i.get("layout") or i.get("error"): w.append("automatic checks")
    if g.get("run") != i["run"] or g.get("verdict") != "GREEN" or "lite" in g.get("model", "lite") or any(q["severity"].lower() in ("high", "critical") for q in g.get("issues", [])): w.append("Gemini")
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
