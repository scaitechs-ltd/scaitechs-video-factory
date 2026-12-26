#!/usr/bin/env python3
"""Italian, Spanish and French long films to the website storage.   Author: Flavio Negri, SCAITECHS LTD. 25 December 2026.
Rule of Flavio Negri, 25 Dec 2026, 18:52: a film goes live only when all its tests pass. A film is taken only when, for exactly this drawing run:
 1 the checks without AI passed (length, loudness, black or frozen pictures, silence);
 2 the voice belongs to this text and the listening check heard at least 86% of the words;
 3 Gemini watched it (5 of 8 check points proved), says GREEN and has no high or medium remark;
 4 the picture check of every scene says GREEN; a full Gemini model (never the light one) listened to the same voice and passed it;
   for the closed list publish/speech_test_films.json only (Flavio, 26 Dec 2026) the free speech test of the same drawing run takes the place of that last review;
 5 the English film is on the website and its subject is not on hold.
publish/lang_films.txt: "<lang> <key> <run> <English name>"   e.g.  it nw_12 51825475094 LIB_Ep12_v5.0
usage: publish_lang_films.py pending RESDIR | upload RESDIR FILMDIR
Records: uploads/lang_films_uploaded.json and status/lang_films.json (read by the website build). Nothing goes to YouTube."""
import json, os, re, subprocess, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import saysig
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import publish_web as pw
P = lambda *a: os.path.join(pw.ROOT, *a)
LIST, DONE, SITE = P("publish", "lang_films.txt"), P("uploads", "lang_films_uploaded.json"), P("status", "lang_films.json")


def load(p, d=None):
    try:
        return json.load(open(p, encoding="utf-8"))
    except Exception:
        return {} if d is None else d


def why_not(R, l, k, run, name):
    """Empty list = every test passed."""
    n = f"{k}_{l}"; w = []; f = load(f"{R}/films/{l}/{n}.result.json"); v = load(f"{R}/voice/{l}/{n}.json"); g = load(f"{R}/film_reviews/{l}/{k}.json"); p = load(f"{R}/picture_reviews/{l}/{k}.json")
    if str(f.get("run")) != run or not f.get("automatic", {}).get("pass"): w.append("checks without AI")
    s = sum(x["dur"] for x in v.get("paragraphs", [])) or 1; heard = sum(x["heard"] * x["dur"] for x in v.get("paragraphs", [])) / s
    if v.get("sig") != f.get("voice_sig") or heard < .86 or v.get("missing"): w.append(f"listening {heard:.2f}")
    if str(g.get("run")) != run or not g.get("passed") or int(g.get("proof_ok", 0)) < 5 or any(i["severity"] == "high" or i["severity"] == "medium" and str(g.get("cleared", {}).get("run")) != run for i in g.get("issues", [])): w.append("Gemini")
    if str(p.get("run")) != run or p.get("verdict") != "GREEN": w.append("picture check")
    u = load(f"{R}/texts_{l}/{k}.json")
    if not u or saysig.sig(u, l) != v.get("sig"): w.append("the text or the pronunciation was corrected after the recording")
    t = load(f"{R}/film_reviews_strong/{l}/{k}.json")      # 25 Dec 2026, Flavio: the light Gemini model alone is not enough
    if not t.get("passed") or t.get("voice_sig") != f.get("voice_sig") or "lite" in t.get("model", "lite"):
        # 26 Dec 2026, Flavio: only for the films and drawing runs of the closed list, the free speech-recogniser test takes its place. A "no" of a full model still counts.
        q = load(P("publish", "speech_test_films.json")); c = load(f"{R}/film_speech/{l}/{k}.json"); said_no = bool(t) and "lite" not in t.get("model", "lite") and t.get("voice_sig") == f.get("voice_sig")
        if l != q.get("lang") or str(q.get("films", {}).get(k)) != run or said_no: w.append("second review by a full Gemini model")
        elif not c.get("passed") or str(c.get("run")) != run or c.get("voice_sig") != f.get("voice_sig") or not load(f"{R}/film_speech/{l}/proof/{c.get('proof')}.json").get("found"): w.append("free speech test")
    e = load(P("uploads", "web_uploaded.json")).get("uploaded", {}).get(name, {})
    if str(e.get("mp4_status")) not in ("200", "201"): w.append("English film not on the website")
    b = re.sub(r"_v[\d.]+$", "", name)
    if any(h == name or re.sub(r"_v[\d.]+.*$", "", h) == b for h in load(P("status", "content_holds.json")).get("holds", {})): w.append("subject on hold")
    return w


def rows():
    out = {}
    for x in open(LIST, encoding="utf-8"):
        x = x.split("#")[0].split()
        if len(x) == 4 and x[0] in ("it", "es", "fr") and re.fullmatch(r"\w+", x[1]) and x[2].isdigit() and re.fullmatch(r"\w+_v[\d.]+", x[3]):
            out[(x[0], x[1])] = x[2:]
    return out


def pending(R):
    D = load(DONE); todo = []
    for (l, k), (run, name) in rows().items():
        if str(D.get(f"{l}/{k}", {}).get("run")) == run:
            continue
        w = why_not(R, l, k, run, name)
        if w: print(f"- {l} {k}: held back, {', '.join(w)}", file=sys.stderr)
        else: todo.append(f"{l}:{k}:{run}")
    print(" ".join(todo[:30]))


def upload(R, d):
    D, S, bad = load(DONE), load(SITE), 0
    for (l, k), (run, name) in rows().items():
        n = f"{k}_{l}"; mp4 = f"{d}/{n}/{n}.mp4"
        if not os.path.exists(mp4) or str(D.get(f"{l}/{k}", {}).get("run")) == run or why_not(R, l, k, run, name):
            continue
        b, v = re.fullmatch(r"(\w+)_v([\d.]+)", name).groups(); old = D.get(f"{l}/{k}", {}); f = load(f"{R}/films/{l}/{n}.result.json")
        t = f"{l}/{b}_{l.upper()}_v{v}" + (f".{int(old.get('n', 0))}" if old else ""); vtt = os.path.join(tempfile.mkdtemp(), "x.vtt")   # a corrected film gets a new address
        subprocess.run([sys.executable, P("tools", "srt2vtt.py"), f"{d}/{n}/{n}.srt", vtt], check=True)
        c = [pw.az_put(t + e, s, m) for e, s, m in ((".vtt", vtt, "text/vtt"), (".jpg", f"{d}/{n}/{n}.jpg", "image/jpeg"), (".mp4", mp4, "video/mp4"))]
        if any(x[0] != 201 for x in c):
            bad += 1; print(f"::warning::{n} did not reach the storage: {[x[0] for x in c]}"); continue
        url = f"https://{pw.ACCOUNT}.blob.core.windows.net/{pw.CONTAINER}/{t}.mp4"
        D[f"{l}/{k}"] = dict(run=int(run), name=name, url=url, at=pw.now(), n=int(old.get("n", 0)) + 1); S.setdefault(b, {}).update({l: url, f"title_{l}": f["title"]})
        for p, o in ((DONE, D), (SITE, S)):
            json.dump(o, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1, sort_keys=True)
        print(f"- {n}: {url}", flush=True)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    pending(sys.argv[2]) if sys.argv[1] == "pending" else upload(sys.argv[2], sys.argv[3])
