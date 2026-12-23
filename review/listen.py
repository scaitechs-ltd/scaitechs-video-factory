"""Blind listening test: Gemini gets only the three voice recordings, no script, and writes what it hears. One request. Result: review/listen.json"""
import base64, json, os, re, time, urllib.error, urllib.request
KEY = os.environ["GEMINI_API_KEY"]; MODELS = os.environ["MODELS"].split(","); K = ["L01", "L03", "L12"]
T = """These are three short voice recordings in British English. You have no script. For each one, in order: (1) write exactly what is said, word for word; (2) for the last sentence, the word directly before "website" is a company name: write how it sounds in simple English syllables and in IPA, and its time; (3) write each number and year as it is spoken; (4) judge the voice: natural, calm, warm? Name every click, cut word, wrong stress, odd pause or mispronounced word with its time, or say that there is none; (5) say if the voice is too fast for people who are not native speakers. Answer with JSON only: [{"text":"...","company_name":{"syllables":"...","ipa":"...","time":"mm:ss"},"numbers":["..."],"voice":"...","faults":[{"time":"mm:ss","detail":"..."}],"speed":"..."}]"""
parts = [{"inline_data": {"mime_type": "audio/mp3", "data": base64.b64encode(open(f"audio/{k}.mp3", "rb").read()).decode()}} for k in K] + [{"text": T}]
body = json.dumps({"contents": [{"role": "user", "parts": parts}], "generationConfig": {"responseMimeType": "application/json", "temperature": 0}}).encode(); why = []; o = None
for m in MODELS:
    for a in range(4):
        try:
            d = json.load(urllib.request.urlopen(urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent", data=body, headers={"x-goog-api-key": KEY, "Content-Type": "application/json"}), timeout=600))
            x = "".join(p.get("text", "") for p in d["candidates"][0]["content"]["parts"]); o = {"model": d.get("modelVersion", m), "result": json.loads(re.sub(r"^```(?:json)?|```$", "", x.strip()).strip())}; break
        except urllib.error.HTTPError as e:
            b = e.read().decode(errors="replace"); why.append(f"{m}: HTTP {e.code}")
            if e.code not in (429, 500, 502, 503) or "PerDay" in b: break
            time.sleep(30 * (a + 1))
        except (KeyError, IndexError, ValueError, OSError) as e: why.append(f"{m}: {type(e).__name__}"); time.sleep(20)
    if o: break
json.dump((o or {"result": "NOT_DONE"}) | {"tries": why}, open("review/listen.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1); print(why, bool(o))
