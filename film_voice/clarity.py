"""Listens for unclear words. For every word: how well the sound fits the script (forced alignment), what a second listener hears (Whisper), how fast it goes by.
For every sentence: sound quality (NISQA: overall, breaks, coloration). Free, no keys. python3 clarity.py LANG AUDIO_DIR TEXTS.json OUT.json"""
import difflib, glob, json, os, re, subprocess, sys, unicodedata
import numpy as np, torch, torchaudio
from faster_whisper import WhisperModel
from torchmetrics.functional.audio.nisqa import non_intrusive_speech_quality_assessment as nisqa
LG, D, TX, OUT = sys.argv[1:5]; T = json.load(open(TX))[LG]; SR = 16000
B = torchaudio.pipelines.MMS_FA; M = B.get_model(); TK, AL = B.get_tokenizer(), B.get_aligner(); W = WhisperModel("large-v3-turbo", device="cpu", compute_type="int8")
rom = lambda w: re.sub(r"[^a-z']", "", unicodedata.normalize("NFKD", w.replace("œ", "oe").replace("’", "'").lower()).encode("ascii", "ignore").decode())
nz = lambda s: re.sub(r"[^\w]", "", s.lower()); syl = lambda w: max(1, len(re.findall(r"[aeiouy]+", rom(w))))
def load(f, sr=SR): return np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-i", f, "-f", "f32le", "-ac", "1", "-ar", str(sr), "-"], capture_output=True, check=True).stdout, np.float32).copy()
R = {}
for f in sorted(glob.glob(f"{D}/{LG}*.mp3")):
    k = os.path.basename(f)[:-4]; i = int(re.match(r"[a-z]+(\d+)", k)[1]) - 1; x = load(f); x48 = load(f, 48000)
    S = [s for s in re.split(r"(?<=[.;:?!])\s+|\n\n", T[i]) if rom(s)]; ws = [(w, j) for j, s in enumerate(S) for w in re.split(r"[\s\-—]+", s) if rom(w)]
    with torch.inference_mode(): em, _ = M(torch.from_numpy(x)[None]); sp = AL(em[0], TK([rom(w) for w, _ in ws]))
    r = len(x) / em.shape[1] / SR; al = [(a[0].start * r, a[-1].end * r, sum(c.score * len(c) for c in a) / sum(len(c) for c in a)) for a in sp]
    h = [w for s in W.transcribe(x, language=LG, word_timestamps=True, condition_on_previous_text=False)[0] for w in s.words]
    A = [nz(w.word) for w in h]; m = difflib.SequenceMatcher(None, A, [nz(w) for w, _ in ws], autojunk=False); ok = {b + q: h[a + q].probability for a, b, n in m.get_matching_blocks() for q in range(n)}
    words = [{"w": w, "s": j, "t": round(a, 2), "d": round(b - a, 2), "fit": round(float(c), 2), "heard": round(ok[n], 2) if n in ok else 0, "rate": round(syl(w) / max(b - a, .04), 1)} for n, ((w, j), (a, b, c)) in enumerate(zip(ws, al))]
    sent = []
    for j, s in enumerate(S):
        q = [w for w in words if w["s"] == j]; a, b = q[0]["t"], q[-1]["t"] + q[-1]["d"]; c = x48[int(max(0, a - .1) * 48000):int((b + .15) * 48000)]
        try: n = [round(float(v), 2) for v in nisqa(torch.from_numpy(c), 48000)]
        except Exception as e: n = [str(e)[:40]]
        sent.append({"text": s, "from": a, "to": round(b, 2), "rate": round(sum(syl(w["w"]) for w in q) / max(b - a, .1), 2), "fit": round(float(np.mean([w["fit"] for w in q])), 3), "low": [w["w"] for w in q if w["fit"] < .45 or w["heard"] < .4], "nisqa": n})
    R[k] = {"heard": " ".join(w.word.strip() for w in h), "words": words, "sentences": sent}
    print(k, [(s["rate"], s["fit"], s["nisqa"], s["low"]) for s in sent], flush=True); json.dump(R, open(OUT, "w"), indent=1, ensure_ascii=False)
