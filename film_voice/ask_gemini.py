"""Gemini hears all recordings together, without knowing which is which, and advises. Author: Flavio Negri, SCAITECHS LTD."""
import base64, json, os, sys, time, urllib.request, urllib.error
E = lambda f: {"inlineData": {"mimeType": "audio/mp3", "data": base64.b64encode(open(f, "rb").read()).decode()}}
P = json.load(open("film_voice/prompts.json")); O = "film_voice/out/company_v20/"
parts = [{"text": "REFERENCE, Italian. The owner likes this voice:"}, E(O + "it01_a/scene_01.mp3")]
for n, f in (("RECORDING 1, English", "en01deepB_a"), ("RECORDING 2, English", "en01_a"), ("RECORDING 3, English", "en01deepA_a")): parts += [{"text": n + ":"}, E(O + f + "/scene_01.mp3")]
parts.append({"text": """You are a senior voice director and an expert in Gemini speech generation. All four recordings use the prebuilt voice Iapetus. The owner says the English narrator does not sound like the same man as the Italian reference, that the English is rough and metallic, worst in the opening seconds, and that the first English version cannot be used.
The film is a company introduction for busy CEOs and senior IT managers. It must exist in English, Italian, Spanish and French with one recognisable narrator, a mature man, natural, never metallic.
Be strict and honest. Answer in short plain English:
1. For each English recording: does it sound like the same man as the reference (0 to 10), is it natural (0 to 10), any metallic, rough or joined words, with the seconds, and the opening 10 seconds separately.
2. Which English recording is best, and is it good enough to publish, yes or no.
3. The most likely cause of the difference.
4. The exact speaking instruction you would use for English so that it matches the reference. Current one: """ + P["en_deep"] + """
5. How to keep one voice in four languages, and which prebuilt male voices you would try if Iapetus is not good enough."""})
body = json.dumps({"contents": [{"parts": parts}], "generationConfig": {"temperature": 0}}).encode()
for m in ("gemini-3.1-pro-preview", "gemini-3.8-flash", "gemini-3.6-flash"):
    for k in filter(None, (os.environ.get("GEMINI_API_KEY", "").strip(), os.environ.get("GEMINI_FILM_KEY", "").strip())):
        try:
            r = json.load(urllib.request.urlopen(urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent", body, {"Content-Type": "application/json", "x-goog-api-key": k}), timeout=150))
            print("ANSWER FROM", m); print("\n".join(x.get("text", "") for x in r["candidates"][0]["content"]["parts"]).replace("\n", "\nG> ")); sys.exit()
        except urllib.error.HTTPError as e: print(m, "HTTP", e.code, e.read().decode()[:150].replace("\n", " "), flush=True)
        except Exception as e: print(m, type(e).__name__, flush=True)
sys.exit("::error::Gemini did not answer")
