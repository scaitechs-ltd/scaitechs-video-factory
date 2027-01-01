"""Short samples of one Gemini voice in four languages, free key only, nothing published.
python3 presenters_4lang.py WHO VOICE OUT   Author: Flavio Negri, SCAITECHS LTD."""
import base64, json, os, re, subprocess, sys, time, urllib.request, urllib.error
WHO, VOICE, O = sys.argv[1:4]; os.makedirs(O, exist_ok=True); M = "gemini-3.1-flash-tts-preview"
T = dict(zip(("en", "it", "es", "fr"), json.load(open("film_voice/presenters_4lang_say.json"))))
WHOIS = {"pedro": "a man of about thirty, friendly and practical", "claire": "a woman of about thirty, composed, warm and reassuring", "lucia": "a woman of about thirty, bright, warm and thoughtful", "marco": "a man of about thirty-five, calm, confident and precise"}[WHO]
ACC = {"en": "clear, contemporary, educated British English", "it": "a native speaker of standard Italian from Italy, with no English accent at all", "es": "a native speaker of Castilian Spanish from Spain, with no English accent at all", "fr": "a native speaker of standard French from France, with no English accent at all"}
K = os.environ["GEMINI_API_KEY"].strip(); log = {}
from faster_whisper import WhisperModel
W = WhisperModel("small", device="cpu", compute_type="int8")
for lg, text in T.items():
    p = f"Read aloud. The speaker is {WHOIS}, talking to senior managers across a meeting table: calm, confident, warm, natural, never like an advert and never robotic. ACCENT: {ACC[lg]}. The product name Maximo and the company name Sky Tecks are said in English. Read only the text after the colon: "
    b = {"contents": [{"parts": [{"text": p + text}]}], "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": VOICE}}}}}
    for n in range(5):
        try:
            a = json.load(urllib.request.urlopen(urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{M}:generateContent", json.dumps(b).encode(), {"Content-Type": "application/json", "x-goog-api-key": K}), timeout=120))
            open("/tmp/g.pcm", "wb").write(base64.b64decode(a["candidates"][0]["content"]["parts"][0]["inlineData"]["data"]))
            f = f"{O}/{lg}.mp3"; subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "s16le", "-ar", "24000", "-ac", "1", "-i", "/tmp/g.pcm", "-b:a", "96k", f], check=True)
            s, i = W.transcribe(f); log[lg] = {"heard": " ".join(x.text.strip() for x in s), "language": i.language, "seconds": round(i.duration, 1)}; break
        except urllib.error.HTTPError as e:
            t = e.read().decode(); log[lg] = {"error": e.code, "why": re.findall(r'"quotaId": "([^"]+)', t) or t[:150]}; print(lg, log[lg], flush=True)
            if e.code in (400, 401, 402, 403) or "PerDay" in t: break
        except Exception as e: log[lg] = {"error": type(e).__name__}
        time.sleep(20)
    print(lg, log.get(lg), flush=True)
json.dump(log, open(f"{O}/log.json", "w"), indent=1, ensure_ascii=False)
