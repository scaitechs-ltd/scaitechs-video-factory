import base64, json, os, re, subprocess, time, urllib.request, urllib.error
O = "samples/presenter_m1/same_man"; os.makedirs(O, exist_ok=True)
API = "https://generativelanguage.googleapis.com/v1beta/"; key = os.environ["GEMINI_API_KEY"]; H = {"Content-Type": "application/json", "x-goog-api-key": key}
EN = "Think of one compressor in a building's air conditioning. Somebody has to know where it is, who repaired it last, and what that repair cost."
TX = {
 "it": "Pensate a un compressore nell'impianto di condizionamento di un edificio. Qualcuno deve sapere dov'è, chi l'ha riparato l'ultima volta e quanto è costata quella riparazione. In Scai Tecs ci occupiamo del software che custodisce queste risposte, come IBM Maximo Application Suite e M R I Evolution. Nel nostro settore si chiamano E A M e C A F M. Lavoriamo con società di facility management e proprietari di immobili, e con i settori di acqua ed energia, trasporti, finanza e pubblica amministrazione, in tutto il Regno Unito.",
 "es": "Piensen en un compresor del aire acondicionado de un edificio. Alguien tiene que saber dónde está, quién lo reparó por última vez y cuánto costó esa reparación. En Scai Tecs nos ocupamos del software que guarda esas respuestas, como IBM Maximo Application Suite y M R I Evolution. En nuestro sector se llaman E A M y C A F M. Trabajamos con empresas de facility management y propietarios de inmuebles, y con los sectores del agua y la energía, el transporte, las finanzas y la administración pública, en todo el Reino Unido.",
 "fr": "Pensez à un compresseur dans la climatisation d'un bâtiment. Quelqu'un doit savoir où il se trouve, qui l'a réparé en dernier et combien cette réparation a coûté. Chez Scai Tecs, nous nous occupons des logiciels qui conservent ces réponses, comme IBM Maximo Application Suite et M R I Evolution. Dans notre secteur, on les appelle E A M et C A F M. Nous travaillons avec des sociétés de facility management et des propriétaires immobiliers, ainsi qu'avec les secteurs de l'eau et de l'énergie, des transports, de la finance et du service public, dans tout le Royaume-Uni."}
NAME = {"it": "Italian, with the native standard accent of Northern Italy", "es": "Castilian Spanish of Spain, with a native accent", "fr": "French, with a native Paris accent"}
MAN = ("The speaker is one man of fifty-six, a company director. His voice is mature, full and warm, with chest resonance and the calm weight of a man with long experience. "
       "Never young, never bright, light, thin, eager or boyish. He speaks to one person across a table, clear and confident, at a natural, slightly brisk pace. ")
def post(p, b, t=170): return json.load(urllib.request.urlopen(urllib.request.Request(API + p, json.dumps(b).encode(), H), timeout=t))
log = {"takes": {}, "errors": [], "check": {}}; dead = set()
def take(name, prompt):
    for m in ("gemini-3.1-flash-tts-preview", "gemini-2.5-flash-preview-tts"):
        if m in dead: continue
        for n in range(2):
            try:
                pcm = base64.b64decode(post(f"models/{m}:generateContent", {"contents": [{"parts": [{"text": prompt}]}], "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": "Iapetus"}}}}})["candidates"][0]["content"]["parts"][0]["inlineData"]["data"])
                subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "s16le", "-ar", "24000", "-ac", "1", "-i", "-", f"/tmp/{name}.wav"], input=pcm, check=True)
                subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", f"/tmp/{name}.wav", "-b:a", "128k", f"{O}/{name}_raw.mp3"], check=True)
                log["takes"][name] = {"model": m, "seconds": round(len(pcm) / 48000, 1)}; time.sleep(20); return True
            except urllib.error.HTTPError as e:
                t = e.read().decode(); log["errors"].append([name, m, e.code, re.findall(r'"quota(?:Id|Value)": "([^"]+)', t) or t[:200]])
                if e.code == 429 and "PerDay" in t: dead.add(m); break
            except Exception as e: log["errors"].append([name, m, type(e).__name__, str(e)[:120]])
            time.sleep(25)
    return False
import numpy as np
from faster_whisper import WhisperModel
pcm16 = lambda f: np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-i", f, "-f", "f32le", "-ac", "1", "-ar", "16000", "-"], capture_output=True, check=True).stdout, np.float32)
W = WhisperModel("small", device="cpu", compute_type="int8")
for l in ("it", "es", "fr"):
    a = take(f"{l}_one_take", f"Read aloud, as one recording by the same man. {MAN}He says the first paragraph in English, with the accent of a native Londoner. Then, after a pause of two seconds, he says the second paragraph in {NAME[l]}. It is exactly the same voice, the same man, the same pitch and the same age in both paragraphs. Read only the text after the colon: \n\n{EN}\n\n{TX[l]}")
    b = take(f"{l}_mature", f"Read aloud. {MAN}He speaks {NAME[l]}. Read only the text after the colon: {TX[l]}")
    for n in [f"{l}_one_take"] * a + [f"{l}_mature"] * b:
        cut = 0
        if "one_take" in n:   # the English part is cut away at the first word of the second language
            sil = subprocess.run(["ffmpeg", "-i", f"/tmp/{n}.wav", "-af", "silencedetect=n=-38dB:d=0.7", "-f", "null", "-"], capture_output=True, text=True).stderr
            E_ = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", sil)]; w = [x for s in W.transcribe(pcm16(f"/tmp/{n}.wav"), language="en", word_timestamps=True)[0] for x in s.words]
            c = next((x.end for x in w if x.start > 4 and re.sub(r"\W", "", x.word.lower()) in ("cost", "costs")), 8.5); cut = max(0, min([e for e in E_ if e > c - .3] or [c + .3], key=lambda e: abs(e - c)) - .15); log["takes"][n]["cut"] = cut
            subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", f"/tmp/{n}.wav", "-t", str(cut), "-b:a", "128k", f"{O}/{n}_english_part.mp3"])
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", str(cut), "-i", f"/tmp/{n}.wav", "-b:a", "128k", f"{O}/{n}.mp3"], check=True)
        log["takes"][n]["heard"] = " ".join(s.text.strip() for s in W.transcribe(pcm16(f"{O}/{n}.mp3"), language=l)[0])
Q = "Two recordings. The first is the reference. For the second answer in JSON only: age (your estimate in years of the second speaker), age_reference (same for the first), same_man 0-100 (could it be the same man), native 0-100 (native accent in its own language), clarity 0-10, note (one sentence)."
ref = base64.b64encode(open("samples/presenter_m1/london/Iapetus_london_31.mp3", "rb").read()).decode(); bad = set()
for n in log["takes"]:
    for m in ("gemini-4-hydrogen", "gemini-4-helium", "gemini-3.5-flash-lite", "gemini-flash-lite-latest"):
        if m in bad or len(log["check"].get(n, [])) > 1: continue
        try:
            d = post(f"models/{m}:generateContent", {"contents": [{"parts": [{"inlineData": {"mimeType": "audio/mp3", "data": ref}}, {"inlineData": {"mimeType": "audio/mp3", "data": base64.b64encode(open(f"{O}/{n}.mp3", "rb").read()).decode()}}, {"text": Q}]}], "generationConfig": {"responseMimeType": "application/json", "temperature": .2}}, 60)
            x = json.loads("".join(p.get("text", "") for p in d["candidates"][0]["content"]["parts"] if not p.get("thought"))); log["check"].setdefault(n, []).append(dict(x[0] if isinstance(x, list) else x, listener=m))
        except Exception as e: bad.add(m); log["errors"].append(["check", m, str(e)[:80]])
json.dump(log, open(f"{O}/log.json", "w"), indent=1, ensure_ascii=False)
