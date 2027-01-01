#!/usr/bin/env python3
"""Italian films, shorts and reels of the testing series (TWG) to the website storage.   Author: Flavio Negri, SCAITECHS LTD. 1 January 2027.
A film is taken only when, for exactly this drawing run: the checks without AI passed; every picture was looked at (eye GREEN in the list);
it passed the free speech test on a machine that found planted wrong speech (Flavio, 27 Dec 2026); a long film was watched by a full Gemini model, never the light one, without a high remark,
or is in the list "speech_ok" that only Flavio can open; Gemini found no high fault in any of them ("cleared": why a remark is wrong); the English film is on the website.
publish/twg_it.json: {"items": {"C3-short": {"run": film run, "speech": speech run, "review": review run, "eye": "GREEN"}}, "speech_ok": []}
usage: publish_twg_it.py upload LIMIT | record        Records: uploads/twg_it_uploaded.json, status/lang_films.json, status/lang_clips.json. Nothing goes to YouTube."""
import glob, json, os, re, shutil, subprocess, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = lambda *a: os.path.join(ROOT, *a); REPO = os.environ.get("GITHUB_REPOSITORY", "")
DONE, FILMS, CLIPS = P("uploads", "twg_it_uploaded.json"), P("status", "lang_films.json"), P("status", "lang_clips.json"); STORE = "https://scaitechsvideos.blob.core.windows.net/videos/"; NEW = "/tmp/twg_it_new.json"
def load(p): return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else {}
def save(p, d): json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1, sort_keys=True)
def fetch(run, pattern, d): return subprocess.run(["gh", "run", "download", str(run), "-R", REPO, "-p", pattern, "-D", d], capture_output=True).returncode == 0
def names(i):
    k, p = i.split("-"); return dict(long=(f"TWG_{k}", "long"), short=(f"twg_{k.lower()}", "short"), reel=(f"twg_{k.lower()}", "reel")).get(p) or (f"twg_{k.lower()}_{p.lower()}", "reel")
def english(i):
    if i == "E1-short": return STORE + "reels/int/TWG_E1_v4.0_Reel_v3.0.1_916"      # corrected 1 Jan 2027
    k, p = i.split("-"); return STORE + ("reels/int/" + {"short": f"TWG_{k}_v4.0_Reel_v3.0_916", "reel": f"TWG_{k}_60s_v4.0_Reel_v3.0_916"}.get(p, f"TWG_{k}_{p}_60s_v4.0_Reel_v3.0_916"))
def why_not(i, q, d, ok):
    w = []; r = load(f"{d}/result.json"); S = {}
    if not r.get("automatic", {}).get("pass"): w.append("checks without AI")
    if q.get("eye") != "GREEN": w.append("pictures not looked at")
    if q.get("speech"):
        s = f"/tmp/speech_{q['speech']}"; os.path.isdir(s) or fetch(q["speech"], "speech-*", s); f = glob.glob(f"{s}/**/{i}.json", recursive=True); S = load(f[0]) if f else {}
    heard = bool(S.get("passed") and S.get("proof") and str(S.get("run")) == str(q["run"])); long = i.endswith("-long")
    v = f"/tmp/review_{i}"; q.get("review") and (os.path.isdir(v) or fetch(q["review"], f"result-{i}", v)); f = glob.glob(f"{v}/**/result.json", recursive=True); m = (load(f[0]) if f else {}).get("film", {})
    if not m or any(x.get("severity") == "high" for x in m.get("issues", [])) and not q.get("cleared") or int(str(m.get("proof_ok", "0")).split("/")[0]) < 5: w.append("Gemini")
    if long and i not in ok and "lite" in (m.get("model") or "lite"): w.append("full Gemini model")
    if not heard: w.append("free speech test")
    return w
def upload(limit):
    import publish_web as pw
    Q = load(P("publish", "twg_it.json")); D, N, bad = load(DONE), {}, 0
    for i, q in Q["items"].items():
        if len(N) >= limit: break
        if str(D.get(i, {}).get("run")) == str(q["run"]): continue
        d = f"/tmp/f/{i}"; shutil.rmtree(d, ignore_errors=True)
        if not fetch(q["run"], f"film-{i}", d): print(f"::warning::{i} film not found"); continue
        d = os.path.dirname(glob.glob(d + "/**/result.json", recursive=True)[0]); w = why_not(i, q, d, Q.get("speech_ok", []))
        if w: print(f"- {i}: held back, {', '.join(w)}", flush=True); continue
        mp4 = glob.glob(d + "/*.mp4")[0]; n = os.path.basename(mp4)[:-4]; old = D.get(i, {}); v = f".{old['n']}" if old else ""; long = i.endswith("-long")      # a corrected film gets a new address
        t = f"it/{n}{v}" if long else f"reels/it/{re.sub('_916$', '', n)}{v}_916"; vtt = tempfile.mkdtemp() + "/x.vtt"; subprocess.run([sys.executable, P("tools", "srt2vtt.py"), mp4[:-4] + ".srt", vtt], check=True)
        c = [pw.az_put(t + e, s, m) for e, s, m in ((".vtt", vtt, "text/vtt"), (".jpg", mp4[:-4] + ".jpg", "image/jpeg"), (".mp4", mp4, "video/mp4"))]
        if any(x[0] != 201 for x in c): bad += 1; print(f"::warning::{i} did not reach the storage: {[x[0] for x in c]}"); continue
        N[i] = dict(run=q["run"], url=STORE + t, title=q["title"], at=pw.now(), n=int(old.get("n", 0)) + 1); save(NEW, N); shutil.rmtree(f"/tmp/f/{i}", ignore_errors=True); print(f"- {i}: {STORE + t}", flush=True)
    sys.exit(1 if bad else 0)
def record():                                                            # written again on the newest main before every push: other jobs write the same two files
    N, D, F, C = load(NEW), load(DONE), load(FILMS), load(CLIPS)
    for i, x in N.items():
        D[i] = x; k, kind = names(i)
        if kind == "long": F.setdefault(k, {}).update(it=x["url"] + ".mp4", title_it=x["title"])
        else: C.setdefault(k, {}).setdefault("it", {})[kind] = dict(url=x["url"], english=english(i), title=x["title"])
    save(DONE, D); save(FILMS, F); save(CLIPS, C)
if __name__ == "__main__": upload(int(sys.argv[2])) if sys.argv[1] == "upload" else record()
