import base64, json, os, random, re, subprocess, time, urllib.request, urllib.error
O = "samples/presenter_m1/london"; os.makedirs(O, exist_ok=True)
API = "https://generativelanguage.googleapis.com/v1beta/"; key = os.environ["GEMINI_API_KEY"]; H = {"Content-Type": "application/json", "x-goog-api-key": key}
TEXT = ("Think of one compressor in a building's air conditioning. Somebody has to know where it is, who repaired it last, and what that repair cost. "
        "At Sky Tecks, we look after the software that holds those answers, known as E A M and C A F M. "
        "We work with facilities companies and property owners, and with utilities, transport, finance and the public sector, across the UK and Europe.")
BASE = "He is a company director of about fifty-five, speaking calmly to one person across a table: warm, lively, confident, clear, natural pauses, not like an advert. "
NOT = "Never Slavic, Polish, Baltic, Russian or Romanian, never American, never theatrical or posh BBC, never Cockney caricature. "
S = {
 "london": "ACCENT: a native Londoner, born and raised in London: contemporary educated London English, relaxed and natural, as heard in a City office today. London vowels, non-rhotic, light glottal stops only where a Londoner would have them. Every word stays easy to understand. ",
 "london_italian": "ACCENT: contemporary educated London English, the accent of a man who has lived in London for many years. Only now and then, in the melody, a very faint trace of his Italian origin. ",
}
def post(p, b, t=120): return json.load(urllib.request.urlopen(urllib.request.Request(API + p, json.dumps(b).encode(), H), timeout=t))
L = []; tok = ""
while True:
    d = json.load(urllib.request.urlopen(urllib.request.Request(API + "models?pageSize=1000" + tok, headers=H), timeout=60)); L += [m["name"][7:] for m in d["models"]]
    if not d.get("nextPageToken"): break
    tok = "&pageToken=" + d["nextPageToken"]
tts = [m for m in L if "tts" in m]; log = {"tts_models": tts, "takes": {}, "errors": []}; print(tts, flush=True)
new = sorted([m for m in tts if re.search(r"3\.[89]|gemini-4", m)], reverse=True)
def take(name, model, style, voice="Iapetus"):
    full = "Read aloud. " + BASE + style + NOT + "Read only the text after the colon: " + TEXT
    sc = {"responseModalities": ["AUDIO"], "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voice}}}}
    tag = "relaxed native London accent, calm, warm" if "Italian" not in style else "London accent with a very faint Italian trace, calm, warm"
    if "3.8" in model:   # this model reads instructions aloud when they stand in the text
        ways = [("system", {"systemInstruction": {"parts": [{"text": BASE + style + NOT}]}, "contents": [{"parts": [{"text": TEXT}]}], "generationConfig": sc}),
                ("tag", {"contents": [{"parts": [{"text": f"[{tag}] {TEXT}"}]}], "generationConfig": sc})]
        if "way" in log: ways = [w for w in ways if w[0] == log["way"]]
    else: ways = [("text", {"contents": [{"parts": [{"text": full}]}], "generationConfig": sc})]
    for w, b in ways:
        try:
            pcm = base64.b64decode(post(f"models/{model}:generateContent", b)["candidates"][0]["content"]["parts"][0]["inlineData"]["data"]); n = round(len(pcm) / 48000, 1); time.sleep(21)
            if n > 40: log["errors"].append([name, model, w, f"instructions read aloud, {n} s"]); continue
            subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "s16le", "-ar", "24000", "-ac", "1", "-i", "-", "-b:a", "96k", f"{O}/{name}.mp3"], input=pcm, check=True)
            log["takes"][name] = {"model": model, "seconds": n, "way": w}
            if "3.8" in model: log["way"] = w
            return True
        except urllib.error.HTTPError as e: log["errors"].append([name, model, w, e.code, e.read().decode()[:700]])
        except Exception as e: log["errors"].append([name, model, w, type(e).__name__, str(e)[:150]])
        time.sleep(6)
    return False
M31 = "gemini-3.1-flash-tts-preview"
def best(name, style, voice):
    for m in new[:4] + [M31, "gemini-2.5-flash-preview-tts", "gemini-2.5-pro-preview-tts"]:
        if (m, "day") in dead_tts or m not in tts: continue
        if take(name, m, style, voice): return
        if log["errors"] and "PerDay" in str(log["errors"][-1]): dead_tts.add((m, "day"))
dead_tts = set()
best("Iapetus_london", S["london"], "Iapetus"); take("Iapetus_london_31", M31, S["london"], "Iapetus"); best("Iapetus_london_italian", S["london_italian"], "Iapetus")
for v in ["Orus", "Charon", "Algieba", "Alnilam", "Enceladus", "Schedar", "Zubenelgenubi", "Algenib"]: best(v + "_london", S["london"], v)
json.dump(log, open(f"{O}/log.json", "w"), indent=1, ensure_ascii=False)
subprocess.run(f"git add -f {O} && git commit -qm 'London voice samples [samples]' && git pull -q --rebase && git push -q", shell=True)
# blind check: the listener does not know what was asked
Q = ("Listen to this English recording. You are a phonetician. Answer in JSON only: accent (the first language of the speaker you hear, one word), second_guess, confidence 0-100, "
     "london 0-100 (how much it sounds like a native Londoner), italian 0-100, east_european 0-100, clarity 0-10, natural 0-10, transcript (every word you hear), note (one sentence on what gives the accent away).")
J = [m for m in L if re.match(r"gemini-(4|3\.[5-9]|3-flash|flash)", m) and not re.search(r"tts|image|live|audio|embed|robot|computer|transcri|translate|omni|research|cyber", m)]
J.sort(key=lambda m: ("lite" in m, m)); log["listeners"] = J
files = list(log["takes"]); random.shuffle(files); dead = set()
for f in files:
    a = base64.b64encode(open(f"{O}/{f}.mp3", "rb").read()).decode(); r = []
    for m in J:
        if m in dead or len(r) >= 2: continue
        try:
            d = post(f"models/{m}:generateContent", {"contents": [{"parts": [{"inlineData": {"mimeType": "audio/mp3", "data": a}}, {"text": Q}]}], "generationConfig": {"responseMimeType": "application/json", "temperature": .2}}, 90)
            x = json.loads("".join(p.get("text", "") for p in d["candidates"][0]["content"]["parts"] if not p.get("thought"))); r.append(dict(x[0] if isinstance(x, list) else x, listener=m)); time.sleep(4)
        except urllib.error.HTTPError as e:
            t = e.read().decode()
            if e.code in (400, 403, 404) or "PerDay" in t: dead.add(m)
        except Exception: pass
    log.setdefault("blind", {})[os.path.basename(f) if "scene1" not in f else "FIRST_TAKE"] = r
json.dump(log, open(f"{O}/log.json", "w"), indent=1, ensure_ascii=False); print(json.dumps(log, indent=1, ensure_ascii=False))
