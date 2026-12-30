"""One narrator in English and Italian: the same short instruction for both; also both languages in one single take. python3 film_voice/pair.py VOICE OUT   Author: Flavio Negri, SCAITECHS LTD."""
import base64, difflib, json, os, re, subprocess, sys, time, urllib.request, urllib.error
import numpy as np
V, O = sys.argv[1:3]; os.makedirs(O, exist_ok=True); T = json.load(open("film_voice/pair_say.json")); K = os.environ["GEMINI_FILM_KEY"].strip()
MAN = "A 56-year-old male company director speaks calmly and confidently to a colleague across a table. He has a warm, deep, mature voice. The delivery is natural and relaxed, with smooth, conversational pacing and natural pauses. "
P = {"en": MAN + "He speaks English with a contemporary, educated London accent. Say only this text: ", "it": MAN + "He speaks Italian with a native standard Italian accent. Say only this text: ", "both": MAN + "He speaks English with a contemporary, educated London accent, pauses for two seconds, then goes on in Italian with a native standard Italian accent, as one man who speaks both languages. Say only this text: "}
API = "https://generativelanguage.googleapis.com/v1beta/models/"
def post(m, b): return json.load(urllib.request.urlopen(urllib.request.Request(API + m + ":generateContent", json.dumps(b).encode(), {"Content-Type": "application/json", "x-goog-api-key": K}), timeout=200))
for k, t in (("en", T[0]), ("it", T[1]), ("both", T[2])):
    for n in range(3):
        try:
            a = post("gemini-2.5-flash-preview-tts", {"contents": [{"parts": [{"text": P[k] + t}]}], "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": V}}}}})
            open("/tmp/a.pcm", "wb").write(base64.b64decode(a["candidates"][0]["content"]["parts"][0]["inlineData"]["data"])); break
        except urllib.error.HTTPError as e:
            print(k, "HTTP", e.code, e.read().decode()[:200], flush=True)
            if e.code != 500: sys.exit("::error::recording refused")
            time.sleep(10)
        except KeyError: time.sleep(5)
    else: sys.exit("::error::no audio")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "s16le", "-ar", "24000", "-ac", "1", "-i", "/tmp/a.pcm", "-b:a", "160k", f"{O}/{k}.mp3"], check=True)
from faster_whisper import WhisperModel
W = WhisperModel("small", device="cpu", compute_type="int8"); nz = lambda s: re.sub(r"[^\w ]", "", s.lower()).split(); R = {}
for k, t in (("en", T[0]), ("it", T[1])):
    h = " ".join(s.text.strip() for s in W.transcribe(f"{O}/{k}.mp3", language=k)[0]); R[k] = {"match": round(difflib.SequenceMatcher(None, nz(h), nz(t)).ratio(), 3), "heard": h}
REF = "film_voice/out/company_v20/it01_a/scene_01.mp3"; OLD = "film_voice/out/company_v20/en01_a/scene_01.mp3"
# checks that are not a chat model: who is speaking (ECAPA, 1 = same person) and sound quality (DNSMOS, 1 to 5)
try:
    import torch
    from speechbrain.inference.speaker import EncoderClassifier
    from torchmetrics.functional.audio.dnsmos import deep_noise_suppression_mean_opinion_score as DN
    C = EncoderClassifier.from_hparams(source="speechbrain/spkrec-ecapa-voxceleb", savedir="/tmp/ecapa")
    au = lambda f, a=0, b=None: torch.tensor(np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-i", f, "-f", "f32le", "-ac", "1", "-ar", "16000", "-"], capture_output=True, check=True).stdout, np.float32).copy())[a:b]
    em = lambda x: torch.nn.functional.normalize(C.encode_batch(x[None]).squeeze(), dim=0); both = au(f"{O}/both.mp3"); h = len(both)
    X = {"reference_it": au(REF, 0, 480000), "rejected_en": au(OLD, 0, 480000), "en": au(f"{O}/en.mp3"), "it": au(f"{O}/it.mp3"), "both_first_40pc": both[: int(h * .4)], "both_last_40pc": both[int(h * .6):]}
    Z = {k: em(x) for k, x in X.items()}; sim = lambda a, b: round(float(Z[a] @ Z[b]), 2)
    R["same_person"] = {"en_vs_it": sim("en", "it"), "inside_both": sim("both_first_40pc", "both_last_40pc"), "en_vs_reference": sim("en", "reference_it"), "it_vs_reference": sim("it", "reference_it"), "both_en_vs_reference": sim("both_first_40pc", "reference_it"), "CONTROL_rejected_en_vs_reference": sim("rejected_en", "reference_it")}
    R["quality_overall"] = {k: round(float(DN(x, 16000, False)[-1]), 2) for k, x in X.items()}
except Exception as e: R["measure_error"] = repr(e)[:300]
E = lambda f: {"inlineData": {"mimeType": "audio/mp3", "data": base64.b64encode(open(f, "rb").read()).decode()}}
Q = """You are a strict voice director. AUDIO 1 is the Italian reference voice the owner likes. AUDIO 2 is English. AUDIO 3 is Italian. AUDIO 4 is one take, English then Italian. The owner rejects anything metallic, robotic, choppy or rough, and wants one recognisable man in both languages. Be honest and do not be generous. JSON only: {"english_and_italian_same_man_2_3":0-10,"same_man_inside_4":0-10,"like_reference_1":0-10,"english_natural_2":0-10,"italian_natural_3":0-10,"english_natural_4":0-10,"italian_natural_4":0-10,"english_opening_ok_2":true or false,"english_opening_ok_4":true or false,"metallic_or_choppy":"where, or none","comment":"two sentences"}"""
parts = []
for i, f in enumerate([REF, f"{O}/en.mp3", f"{O}/it.mp3", f"{O}/both.mp3"], 1): parts += [{"text": f"AUDIO {i}:"}, E(f)]
for m in ("gemini-3.1-pro-preview", "gemini-3.8-flash", "gemini-3.6-flash"):
    try: R["gemini"] = json.loads(re.search(r"\{.*\}", post(m, {"contents": [{"parts": parts + [{"text": Q}]}], "generationConfig": {"temperature": 0, "responseMimeType": "application/json"}})["candidates"][0]["content"]["parts"][-1]["text"], re.S).group()); R["by"] = m; break
    except Exception as e: print(m, e, flush=True)
json.dump(R, open(f"{O}/result.json", "w"), indent=1, ensure_ascii=False); print("RESULT", V, json.dumps(R, ensure_ascii=False))
