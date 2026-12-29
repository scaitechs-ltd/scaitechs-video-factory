import base64, json, os, random, re, subprocess, time, urllib.request, urllib.error
O = "samples/presenter_m1/spanish_french"; os.makedirs(O, exist_ok=True)
API = "https://generativelanguage.googleapis.com/v1beta/"; key = os.environ["GEMINI_API_KEY"]; H = {"Content-Type": "application/json", "x-goog-api-key": key}
TX = {"es": "Piensen en un compresor del aire acondicionado de un edificio. Alguien tiene que saber dónde está, quién lo reparó por última vez y cuánto costó esa reparación. En Scai Tecs nos ocupamos del software que guarda esas respuestas: los sistemas E A M y C A F M. Trabajamos con empresas de facility management y propietarios de inmuebles, y con los sectores del agua y la energía, el transporte, las finanzas y la administración pública, en el Reino Unido y en Europa.",
 "fr": "Pensez à un compresseur dans la climatisation d'un bâtiment. Quelqu'un doit savoir où il se trouve, qui l'a réparé en dernier et combien cette réparation a coûté. Chez Scai Tecs, nous nous occupons des logiciels qui conservent ces réponses : les systèmes E A M et C A F M. Nous travaillons avec des sociétés de facility management et des propriétaires immobiliers, ainsi qu'avec les secteurs de l'eau et de l'énergie, des transports, de la finance et du service public, au Royaume-Uni et en Europe."}
TEXT = ""
BASE = "He is a company director of about fifty-five, speaking calmly to one person across a table: warm, lively, confident, clear, natural pauses, not like an advert. "
NOT = "Natural, slightly brisk pace. Never a foreign accent, never a regional caricature. "
S = {"es": "ACCENT: a native speaker of Castilian Spanish from Spain, educated standard Spanish of Madrid, natural and relaxed. ", "fr": "ACCENT: a native French speaker from Paris, educated standard French, natural and relaxed. "}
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
    tag = ("native Castilian Spanish from Spain" if "Castilian" in style else "native French from Paris") + ", calm, warm, slightly brisk"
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
for l in TX:
    TEXT = TX[l]
    take(f"Iapetus_{l}_31", M31, S[l]) or take(f"Iapetus_{l}_25pro", "gemini-2.5-pro-preview-tts", S[l]) or take(f"Iapetus_{l}_25", "gemini-2.5-flash-preview-tts", S[l])
    take(f"Iapetus_{l}_38lite", "gemini-3.8-flash-lite-tts", S[l])
json.dump(log, open(f"{O}/log.json", "w"), indent=1, ensure_ascii=False)
subprocess.run(f"git add -f {O} && git commit -qm 'Spanish and French voice samples [samples]' && git pull -q --rebase && git push -q", shell=True)
# blind check: the listener does not know what was asked
Q = ("Listen to this recording in Spanish or French. You are a native phonetician of that language. Answer in JSON only: accent (what the speaker's first language sounds like), native 0-100, region, foreign_trace (which, or none), clarity 0-10, natural 0-10, mispronounced (list of words said wrongly), transcript, note (one sentence).")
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
