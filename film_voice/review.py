"""Gemini listens to each new scene next to the approved sample and scores it. Usage: review.py REF.mp3 OUT_DIR SAY.json [prune]"""
import base64, glob, json, os, re, sys, time, urllib.request, urllib.error
REF, O, SAY = sys.argv[1:4]; PRUNE = "prune" in sys.argv[4:]
KEYS = [k for k in (os.environ.get("GEMINI_FILM_KEY", "").strip(), os.environ.get("GEMINI_API_KEY", "").strip()) if k]
MODELS = ["gemini-3.8-flash", "gemini-3.6-flash", "gemini-3.1-pro-preview"]
T = json.load(open(SAY)); b64 = lambda f: {"inlineData": {"mimeType": "audio/mp3", "data": base64.b64encode(open(f, "rb").read()).decode()}}
ASK = """You are a strict voice director. AUDIO 1 is the approved reference. AUDIO 2 is a new recording of another part of the same film, which must sound like the same man in the same session.
Judge only what you hear, and do not be generous. The owner rejects anything mechanical, metallic, flat, over-acted or unclear.
The words AUDIO 2 should say (Sky Tecks = SCAITECHS, COBOL must sound like KOH-bol, never cobalt; Luseea = Lucia, said loo-SEE-ah, May = Mei): %s
Answer with JSON only: {"same_voice":0-10,"natural_tone":0-10,"modulation":0-10,"clarity":0-10,"accent_match":0-10,"wrong_or_missing_words":[],"noise_or_glitch":"","comment":"one sentence","pass":true or false}. pass is true only if every score is 8 or more, no word is wrong or missing and there is no glitch."""
def ask(f, text):
    body = json.dumps({"contents": [{"parts": [{"text": "AUDIO 1:"}, b64(REF), {"text": "AUDIO 2:"}, b64(f), {"text": ASK % text}]}], "generationConfig": {"temperature": 0, "responseMimeType": "application/json"}}).encode()
    err = ""
    for m in MODELS + MODELS:
        for key in KEYS:
            for n in range(1):
                try:
                    r = json.load(urllib.request.urlopen(urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent", body, {"Content-Type": "application/json", "x-goog-api-key": key}), timeout=100))
                    d = json.loads(re.search(r"\{.*\}", r["candidates"][0]["content"]["parts"][-1]["text"], re.S).group()); d["model"] = m; return d
                except urllib.error.HTTPError as e: err = f"{m} HTTP {e.code}"; time.sleep(8)
                except Exception as e: err = f"{m} {type(e).__name__}"; time.sleep(4)
    return {"pass": None, "comment": "not reviewed: " + err}
from concurrent.futures import ThreadPoolExecutor
F = sorted(glob.glob(f"{O}/scene_[0-9][0-9].mp3")); N = [int(f[-6:-4]) for f in F]
with ThreadPoolExecutor(3) as X: out = dict(zip(N, X.map(lambda f: ask(f, T[int(f[-6:-4]) - 1]), F)))
for i, d in out.items(): print(i, json.dumps(d, ensure_ascii=False), flush=True)
if PRUNE:
    L = json.load(open(f"{O}/log.json"))
    for i, d in out.items():
        if d["pass"] is False and str(i) in L["scenes"]:
            del L["scenes"][str(i)]; os.replace(f"{O}/scene_{i:02d}.mp3", f"{O}/take1_scene_{i:02d}.mp3")
    json.dump(L, open(f"{O}/log.json", "w"), indent=1, ensure_ascii=False); json.dump(out, open(f"{O}/review_take1.json", "w"), indent=1, ensure_ascii=False)
else: json.dump(out, open(f"{O}/review.json", "w"), indent=1, ensure_ascii=False)
