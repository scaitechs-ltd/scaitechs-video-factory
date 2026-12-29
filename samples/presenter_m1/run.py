import base64, json, os, random, re, subprocess, time, urllib.request, urllib.error
O = "samples/presenter_m1/iapetus_italian"; os.makedirs(O, exist_ok=True)
API = "https://generativelanguage.googleapis.com/v1beta/"; key = os.environ["GEMINI_API_KEY"]; H = {"Content-Type": "application/json", "x-goog-api-key": key}
TEXT = ("Think of one compressor in a building's air conditioning. Somebody has to know where it is, who repaired it last, and what that repair cost. "
        "At Sky Tecks, we look after the software that holds those answers, known as E A M and C A F M. "
        "We work with facilities companies and property owners, and with utilities, transport, finance and the public sector, across the UK and Europe.")
BASE = "He is a company director of about fifty-five, speaking calmly to one person across a table: warm, lively, confident, clear, natural pauses, not like an advert. "
NOT = "Never Slavic, Polish, Baltic, Russian or Romanian: no dark L, no hard or palatal consonants, no flat or falling monotone. "
S = {
 "A_italian_clear": "ACCENT: a cultured Italian from Milan speaking fluent English. The Italian accent is easy to recognise: pure open vowels, crisp dental T and D, a light tapped R, musical rising and falling Italian melody, stress slightly lengthened on the key word. Every word stays easy to understand. ",
 "B_italian_light": "ACCENT: an Italian who has lived in London for sixteen years. Mostly British English, with a light but recognisable Italian melody and pure Italian vowels. ",
 "C_almost_british": "ACCENT: modern standard southern British English, with only a faint trace of Italian in the melody. ",
}
def post(p, b, t=120): return json.load(urllib.request.urlopen(urllib.request.Request(API + p, json.dumps(b).encode(), H), timeout=t))
L = []; tok = ""
while True:
    d = json.load(urllib.request.urlopen(urllib.request.Request(API + "models?pageSize=1000" + tok, headers=H), timeout=60)); L += [m["name"][7:] for m in d["models"]]
    if not d.get("nextPageToken"): break
    tok = "&pageToken=" + d["nextPageToken"]
tts = [m for m in L if "tts" in m]; log = {"tts_models": tts, "takes": {}, "errors": []}; print(tts, flush=True)
new = sorted([m for m in tts if re.search(r"3\.[89]|gemini-4", m)], reverse=True)
def take(name, model, style):
    b = {"contents": [{"parts": [{"text": "Read aloud. " + BASE + style + NOT + "Read only the text after the colon: " + TEXT}]}], "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": "Iapetus"}}}}}
    try:
        pcm = base64.b64decode(post(f"models/{model}:generateContent", b)["candidates"][0]["content"]["parts"][0]["inlineData"]["data"])
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "s16le", "-ar", "24000", "-ac", "1", "-i", "-", "-b:a", "96k", f"{O}/{name}.mp3"], input=pcm, check=True)
        log["takes"][name] = {"model": model, "seconds": round(len(pcm) / 48000, 1)}; time.sleep(21); return True
    except urllib.error.HTTPError as e: log["errors"].append([name, model, e.code, e.read().decode()[:250]])
    except Exception as e: log["errors"].append([name, model, type(e).__name__, str(e)[:150]])
    time.sleep(6); return False
for k, s in S.items():
    take(k + "_31", "gemini-3.1-flash-tts-preview", s)
    for m in new[:3]:
        if take(k + "_" + re.sub(r"gemini-|-preview|-tts", "", m), m, s): break
# blind check: the listener does not know what was asked
Q = ("Listen to this English recording. You are a phonetician. Answer in JSON only: accent (the first language of the speaker you hear, one word), second_guess, confidence 0-100, "
     "italian 0-100 (how Italian it sounds), east_european 0-100, clarity 0-10, natural 0-10, transcript (every word you hear), note (one sentence on what gives the accent away).")
J = [m for m in L if re.match(r"gemini-(4|3\.[5-9]|3-flash|flash)", m) and not re.search(r"tts|image|live|audio|embed|robot|computer|transcri|translate|omni|research|cyber", m)]
J.sort(key=lambda m: ("lite" in m, m)); log["listeners"] = J
files = ["../scene1/Iapetus"] + list(log["takes"]); random.shuffle(files); dead = set()
for f in files:
    a = base64.b64encode(open(f"{O}/{f}.mp3", "rb").read()).decode(); r = []
    for m in J:
        if m in dead or len(r) >= 3: continue
        try:
            d = post(f"models/{m}:generateContent", {"contents": [{"parts": [{"inlineData": {"mimeType": "audio/mp3", "data": a}}, {"text": Q}]}], "generationConfig": {"responseMimeType": "application/json", "temperature": .2}}, 90)
            x = json.loads("".join(p.get("text", "") for p in d["candidates"][0]["content"]["parts"] if not p.get("thought"))); r.append(dict(x[0] if isinstance(x, list) else x, listener=m)); time.sleep(4)
        except urllib.error.HTTPError as e:
            t = e.read().decode()
            if e.code in (400, 403, 404) or "PerDay" in t: dead.add(m)
        except Exception: pass
    log.setdefault("blind", {})[os.path.basename(f) if "scene1" not in f else "FIRST_TAKE"] = r
json.dump(log, open(f"{O}/log.json", "w"), indent=1, ensure_ascii=False); print(json.dumps(log, indent=1, ensure_ascii=False))
