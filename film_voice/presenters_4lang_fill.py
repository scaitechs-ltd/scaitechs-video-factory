"""Fills the missing short samples, one by one, on the second free engine. Saves each file at once, stops at the daily limit.
Author: Flavio Negri, SCAITECHS LTD."""
import base64, json, os, re, subprocess, time, urllib.request, urllib.error
M = "gemini-2.5-flash-preview-tts"; B = "film_voice/out/presenters_4lang"; K = os.environ["GEMINI_API_KEY"].strip()
T = dict(zip(("en", "it", "es", "fr"), json.load(open("film_voice/presenters_4lang_say.json"))))
WHOIS = {"pedro": "a man of about thirty, friendly and practical", "claire": "a woman of about thirty, composed, warm and reassuring", "lucia": "a woman of about thirty, bright, warm and thoughtful", "marco": "a man of about thirty-five, calm, confident and precise"}
ACC = {"it": "a native speaker of standard Italian from Italy", "es": "a native speaker of Castilian Spanish from Spain", "fr": "a native speaker of standard French from France"}
ORDER = "marco_Sadaltager_it marco_Algieba_fr pedro_Achird_it pedro_Achird_fr claire_Sulafat_it claire_Sulafat_fr lucia_Leda_es lucia_Leda_it lucia_Leda_fr marco_Sadaltager_es marco_Sadaltager_fr lucia_Laomedeia_es lucia_Laomedeia_it lucia_Laomedeia_fr pedro_Umbriel_es pedro_Umbriel_it pedro_Umbriel_fr claire_Vindemiatrix_it claire_Vindemiatrix_fr".split()
stop = False
for x in ORDER:
    who, v, lg = x.split("_"); f = f"{B}/{who}_{v}/{lg}.mp3"
    if os.path.exists(f) or stop: continue
    p = f"Read aloud. The speaker is {WHOIS[who]}, talking to senior managers across a meeting table: calm, confident, warm, natural, never robotic. ACCENT: {ACC[lg]}, with no English accent at all. The names Maximo and Sky Tecks are said in English. Read only the text after the colon: "
    b = {"contents": [{"parts": [{"text": p + T[lg]}]}], "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": v}}}}}
    for n in range(3):
        try:
            a = json.load(urllib.request.urlopen(urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{M}:generateContent", json.dumps(b).encode(), {"Content-Type": "application/json", "x-goog-api-key": K}), timeout=120))
            open("/tmp/g.pcm", "wb").write(base64.b64decode(a["candidates"][0]["content"]["parts"][0]["inlineData"]["data"]))
            subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "s16le", "-ar", "24000", "-ac", "1", "-i", "/tmp/g.pcm", "-b:a", "96k", f], check=True); open(f[:-4] + "_engine.txt", "w").write(M); print("made", x, flush=True); break
        except urllib.error.HTTPError as e:
            t = e.read().decode(); print(x, e.code, re.findall(r'"quotaId": "([^"]+)', t) or t[:150], flush=True)
            if "PerDay" in t or e.code in (400, 401, 402, 403, 404): stop = True; break
            time.sleep(25)
        except Exception as e: print(x, type(e).__name__, flush=True); break
    time.sleep(8)
