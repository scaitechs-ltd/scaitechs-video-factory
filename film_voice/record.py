"""Records one speaker, several scenes in each request so that the voice stays the same, then cuts them into scenes and checks every word.
python3 record.py LANG VOICE TEXTS.json OUT   Uses the prepaid film key first, then the free key. Nothing is published. Author: Flavio Negri, SCAITECHS LTD."""
import base64, difflib, json, os, re, subprocess, sys, time, urllib.request, urllib.error
import numpy as np
LG, VOICE, SRC, O = sys.argv[1:5]; 
SAMPLE = os.environ.get("SAMPLE") == "1"  # one short sample of scene 1, for the owner to hear before he approves a voice
if not SAMPLE and json.load(open("film_voice/approved.json"))["approved"].get(LG) != VOICE: sys.exit(f"::error::NOT APPROVED by Flavio: {LG} {VOICE}. Nothing recorded, nothing spent")
# REVIEW LOCK (Flavio, 30 Dec 2026): no recording unless Gemini, ChatGPT and Perplexity have all reviewed exactly this text and Flavio has said yes to it
import hashlib
if not SAMPLE:
    H = hashlib.sha256(open(SRC, "rb").read()).hexdigest(); RV = json.load(open("film_voice/reviews.json")).get(H, {})
    MISS = [x for x in ("Gemini", "ChatGPT", "Perplexity", "Flavio yes") if not RV.get(x)]
    if MISS: sys.exit(f"::error::REVIEW LOCK: {SRC} is missing: {', '.join(MISS)}. Nothing recorded, nothing spent")
os.makedirs(O, exist_ok=True); T = json.load(open(SRC)); P = json.load(open("film_voice/prompts.json"))[os.environ.get("SOLO") or os.environ.get("STYLE") or LG]
API = "https://generativelanguage.googleapis.com/v1beta/"; KEYS = [k for k in (os.environ.get("GEMINI_FILM_KEY", "").strip(), os.environ.get("GEMINI_API_KEY", "").strip()) if k]; MAXTOK = int(os.environ.get("MAX_AUDIO_TOKENS", "40000"))
if not KEYS: sys.exit("::error::No recording key is set")
MODELS = os.environ.get("MODELS", "gemini-3.1-flash-tts-preview").split(","); TAG = {"en": "[relaxed native London accent, mature man of fifty-five, calm, warm, confident] "}
GROUPS = json.loads(os.environ["GROUPS_"]) if os.environ.get("GROUPS_") else ([[0,1,2,3],[4,5],[6,7,14],[8,9],[10,11],[12,13]] if len(T) == 15 else [[k] for k in range(len(T))])  # one scene per request, as in the approved sample
GROUPS = GROUPS; GROUPS = [[0]] if SAMPLE else GROUPS; log = {"scenes": {}, "errors": [], "groups": {}}; dead = set(); used = 0; low = []
if os.path.exists(f"{O}/log.json"): log = json.load(open(f"{O}/log.json")); log["errors"] = []
ANCHOR = "" if LG == "en" or os.environ.get("SOLO") else "Before we start any job, you get a written plan, the likely cost and the main risks. One task or the whole programme, one contract, one company accountable.\n\n"  # same take opens in the approved English voice, then this part is cut away
sh = lambda c: subprocess.run(c, check=True)
def say(text):
    global used
    for kn, key in enumerate(KEYS):
        for m in MODELS:
            for n in range(4):
                if (kn, m) in dead: break
                if used >= MAXTOK: print("::error::Safety stop: this run reached its own audio limit"); low.append("limit of the run"); return None
                b = {"contents": [{"parts": [{"text": (TAG.get(LG, "") if "3.8" in m else P) + text}]}], "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": VOICE}}}}}
                try:
                    a = json.load(urllib.request.urlopen(urllib.request.Request(API + f"models/{m}:generateContent", json.dumps(b).encode(), {"Content-Type": "application/json", "x-goog-api-key": key}), timeout=400))
                    pcm = base64.b64decode(a["candidates"][0]["content"]["parts"][0]["inlineData"]["data"]); used += len(pcm) // 48000 * 25; return pcm
                except urllib.error.HTTPError as e:
                    t = e.read().decode(); log["errors"].append([m, e.code, re.findall(r'"quota(?:Id|Value)": "([^"]+)', t) or t[:200]]); print(log["errors"][-1], flush=True)
                    if e.code == 402 or (e.code == 429 and "PerDay" in t) or e.code in (400, 401, 403):
                        dead.add((kn, m)); low.append(f"key {kn + 1} of {len(KEYS)}: HTTP {e.code}"); print(f"::error::Recording credit or key refused (HTTP {e.code}), key {kn + 1} of {len(KEYS)}: Flavio must be told at once", flush=True); break
                except Exception as e: log["errors"].append([m, type(e).__name__, str(e)[:120]])
                time.sleep(30)
from faster_whisper import WhisperModel
W = WhisperModel("small", device="cpu", compute_type="int8"); nz = lambda s: re.sub(r"[^\w]", "", s.lower())
def heard(f):
    x = np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-i", f, "-f", "f32le", "-ac", "1", "-ar", "16000", "-"], capture_output=True, check=True).stdout, np.float32)
    return [w for s in W.transcribe(x, language=LG, word_timestamps=True)[0] for w in s.words]
for g in GROUPS:
    if all(str(i + 1) in log["scenes"] for i in g): continue
    pcm = say(ANCHOR + "\n\n".join(T[i] for i in g))
    if not pcm: break
    n = f"{O}/raw_" + "_".join(str(i + 1) for i in g); open("/tmp/g.pcm", "wb").write(pcm); sh(["ffmpeg", "-loglevel", "error", "-y", "-f", "s16le", "-ar", "24000", "-ac", "1", "-i", "/tmp/g.pcm", "/tmp/g.wav"]); sh(["ffmpeg", "-loglevel", "error", "-y", "-i", "/tmp/g.wav", "-b:a", "160k", n + ".mp3"])
    w = heard("/tmp/g.wav"); A = [nz(x.word) for x in w]; B = []; own = []
    for i in g:
        for x in T[i].split(): B.append(nz(x)); own.append(i)
    m = difflib.SequenceMatcher(None, A, B, autojunk=False); first, last, hit = {}, {}, {}
    for a, b, k in m.get_matching_blocks():
        for q in range(k): i = own[b + q]; first.setdefault(i, a + q); last[i] = a + q; hit[i] = hit.get(i, 0) + 1
    sil = subprocess.run(["ffmpeg", "-i", "/tmp/g.wav", "-af", "silencedetect=n=-40dB:d=0.25", "-f", "null", "-"], capture_output=True, text=True).stderr
    S = list(zip([float(x) for x in re.findall(r"silence_start: ([\d.]+)", sil)], [float(x) for x in re.findall(r"silence_end: ([\d.]+)", sil)])); cuts = [0]
    if ANCHOR: t0 = w[first[g[0]]].start; cuts = [min([s for s in S if s[1] > 4], key=lambda s: abs(s[1] - t0))]
    for a, b in zip(g, g[1:]):
        mid = (w[last[a]].end + w[first[b]].start) / 2; cuts.append(min(S, key=lambda s: abs((s[0] + s[1]) / 2 - mid) - .3 * (s[1] - s[0])))
    cuts.append(len(pcm) / 48000)
    for j, i in enumerate(g):
        a = cuts[j][1] - .12 if j or ANCHOR else 0; b = cuts[j + 1][0] + .25 if j < len(g) - 1 else cuts[-1]; f = f"{O}/scene_{i + 1:02d}.mp3"
        sh(["ffmpeg", "-loglevel", "error", "-y", "-ss", f"{a:.3f}", "-to", f"{b:.3f}", "-i", "/tmp/g.wav", "-af", "atempo=" + os.environ.get("TEMPO", "1.10"), "-b:a", "160k", f])
        h = " ".join(x.word.strip() for x in heard(f)); r = difflib.SequenceMatcher(None, [nz(x) for x in h.split()], [nz(x) for x in T[i].split()], autojunk=False).ratio()
        log["scenes"][str(i + 1)] = {"seconds": round((b - a) / float(os.environ.get("TEMPO", "1.10")), 1), "match": round(r, 3), "heard": h}; print(i + 1, log["scenes"][str(i + 1)], flush=True)
    json.dump(log, open(f"{O}/log.json", "w"), indent=1, ensure_ascii=False); time.sleep(20)
json.dump(log, open(f"{O}/log.json", "w"), indent=1, ensure_ascii=False)
left = [i + 1 for g in GROUPS for i in g if str(i + 1) not in log["scenes"]]
print(f"Audio tokens used: {used}. Scenes not recorded: {left or 'none'}")
bad = [k for k, v in log["scenes"].items() if v["match"] < .7 or not 6 < v["seconds"] < 130]
if bad: sys.exit(f"::error::WORD CHECK FAILED, scenes {bad}: not to be used")
if low or left: sys.exit("::error::NOT FINISHED, scenes left: " + str(left) + "; reasons: " + str(low))
