"""Audio review: Gemini listens to every recording next to the reference voice the owner likes. File names are never sent. python3 film_voice/listen.py REF.mp3 LANG SAY.json OUT.json NAME=SCENE=FILE ..."""
import base64, json, os, re, sys, time, urllib.request, urllib.error
REF, LANG, SAY, OUT = sys.argv[1:5]; T = json.load(open(SAY)); E = lambda f: {"inlineData": {"mimeType": "audio/mp3", "data": base64.b64encode(open(f, "rb").read()).decode()}}
KEYS = [k for k in (os.environ.get("GEMINI_API_KEY", "").strip(), os.environ.get("GEMINI_FILM_KEY", "").strip()) if k]
MODELS = ["gemini-3.8-flash", "gemini-3.6-flash", "gemini-3.1-pro-preview"]
ASK = """You are a strict voice director. AUDIO 1 is the reference voice, which the owner likes. AUDIO 2 is a recording in %s for the same film. The language may differ: ignore the language and compare the man, his age, depth, warmth and tone. Judge only what you hear and do not be generous. The owner rejects anything metallic, mechanical, rough, flat or with words run together.
The words AUDIO 2 should say: %s
Answer with JSON only: {"same_man":0-10,"depth_and_warmth":0-10,"natural_tone":0-10,"clarity":0-10,"metallic_or_robotic":"none, slight or strong, and at which seconds","words_run_together":[],"wrong_or_missing_words":[],"comment":"one sentence","pass":true or false}. pass is true only if every score is 8 or more, there is nothing metallic and no word is wrong."""
def ask(f, text):
    body = json.dumps({"contents": [{"parts": [{"text": "AUDIO 1:"}, E(REF), {"text": "AUDIO 2:"}, E(f), {"text": ASK % (LANG, text)}]}], "generationConfig": {"temperature": 0, "responseMimeType": "application/json"}}).encode(); err = []
    for m in MODELS:
        for k in KEYS:
            try:
                r = json.load(urllib.request.urlopen(urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent", body, {"Content-Type": "application/json", "x-goog-api-key": k}), timeout=120))
                d = json.loads(re.search(r"\{.*\}", r["candidates"][0]["content"]["parts"][-1]["text"], re.S).group()); d["model"] = m; return d
            except urllib.error.HTTPError as e: err.append(f"{m} HTTP {e.code}")
            except Exception as e: err.append(f"{m} {type(e).__name__}")
            time.sleep(4)
    return {"pass": None, "comment": "NOT REVIEWED: " + ", ".join(err)}
R = {}
for a in sys.argv[5:]:
    n, s, f = a.split("=", 2); R[n] = [ask(f, T[int(s) - 1]) for _ in range(2)]; print(n, json.dumps(R[n], ensure_ascii=False), flush=True)
json.dump(R, open(OUT, "w"), indent=1, ensure_ascii=False)
