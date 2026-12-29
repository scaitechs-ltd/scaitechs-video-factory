import base64, json, os, subprocess, time, urllib.request, urllib.error
TEXT = ("Think of one compressor in a building's air conditioning. Somebody has to know where it is, who repaired it last, and what that repair cost. "
        "At Sky Tecks, we look after the software that holds those answers, known as E A M and C A F M. "
        "We work with facilities companies and property owners, and with utilities, transport, finance and the public sector, across the UK and Europe.")
STYLE = ("Read this as a company director of about fifty-five, speaking calmly to one person across a table. "
         "He is Italian and has lived in England for many years: fluent, clear British English with a light, natural Italian accent, never exaggerated. "
         "Warm, lively and confident, medium pitch, not deep, not like an advert. Natural pauses. Read only the text after the colon: ")
VOICES = ["Iapetus", "Umbriel", "Sadaltager", "Rasalgethi"]
MODELS = ["gemini-3.1-flash-tts-preview", "gemini-2.5-flash-preview-tts"]
key = os.environ["GEMINI_API_KEY"]; log = {}
os.makedirs("samples/presenter_m1/scene1", exist_ok=True)
for v in VOICES:
    for m in MODELS:
        body = json.dumps({"contents": [{"parts": [{"text": STYLE + TEXT}]}], "generationConfig": {"responseModalities": ["AUDIO"],
            "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": v}}}}}).encode()
        rq = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent", body,
            {"Content-Type": "application/json", "x-goog-api-key": key})
        try:
            d = json.load(urllib.request.urlopen(rq, timeout=90))
            pcm = base64.b64decode(d["candidates"][0]["content"]["parts"][0]["inlineData"]["data"])
            subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "s16le", "-ar", "24000", "-ac", "1", "-i", "-", "-b:a", "96k",
                            f"samples/presenter_m1/scene1/{v}.mp3"], input=pcm, check=True)
            log[v] = {"model": m, "seconds": round(len(pcm) / 48000, 1)}; time.sleep(21); break
        except urllib.error.HTTPError as e:
            log.setdefault(v + "_errors", []).append([m, e.code, e.read().decode()[:300]]); time.sleep(5)
        except Exception as e:
            log.setdefault(v + "_errors", []).append([m, type(e).__name__]); time.sleep(5)
json.dump(log, open("samples/presenter_m1/scene1/log.json", "w"), indent=1)
print(json.dumps(log, indent=1))
