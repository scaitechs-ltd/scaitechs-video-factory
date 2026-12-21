"""Free narrator trials (13 Dec 2026, Flavio asked for better free voices than Kokoro).
python3 tools/voice_trials.py qwen|chatterbox  -> samples/voices/<name>/Voice_Trial.mp3
python3 tools/voice_trials.py gemini-blind samples/voice_trials/ada_blind_v1
            -> samples/voices/ada_blind_v1/J27_<code>_<line>_v1.wav/.mp3 (21 Dec 2026: Ada blind voice test, Gemini TTS
               free tier only; resumable: files already recorded are skipped, so a run cut by the daily quota is simply re-run)
qwen:       Qwen3-TTS 1.7B VoiceDesign (Apache-2.0): an invented voice made from a written description, no real person.
chatterbox: Chatterbox Turbo (MIT): copies the timbre of our own Kokoro presenters (synthetic, Apache-2.0), no real person."""
import os, sys, subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LINES = [l.strip() for l in open(os.path.join(ROOT, "samples/voice_trials/script.txt")) if l.strip()]
PAUSE = 0.5

def save(name, chunks, sr):
    import numpy as np, soundfile as sf
    gap = np.zeros(int(sr * PAUSE), dtype=np.float32)
    audio = np.concatenate([np.concatenate([np.asarray(c, dtype=np.float32).reshape(-1), gap]) for c in chunks])
    d = os.path.join(ROOT, "samples/voices", name); os.makedirs(d, exist_ok=True)
    wav = os.path.join(d, "Voice_Trial.wav"); sf.write(wav, audio, sr)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", wav, "-af", "loudnorm=I=-16:TP=-1.5", "-b:a", "160k",
                    os.path.join(d, "Voice_Trial.mp3")], check=True)
    os.remove(wav); print("saved", name, flush=True)

QWEN = {
    "qwen-design-M": "A native British English man in his forties, Received Pronunciation, warm, calm and confident, "
                     "a professional documentary narrator explaining IT projects, clear diction, medium pace, natural pauses.",
    "qwen-design-F": "A native British English woman in her late thirties, Received Pronunciation, warm, bright and confident, "
                     "a professional documentary narrator explaining IT projects, clear diction, medium pace, natural pauses.",
}

def qwen():
    import torch
    from qwen_tts import Qwen3TTSModel
    torch.set_num_threads(os.cpu_count())
    m = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign", device_map="cpu", dtype=torch.float32)
    for name, desc in QWEN.items():
        chunks, sr = [], None
        for line in LINES:
            wavs, sr = m.generate_voice_design(text=line, language="English", instruct=desc)
            chunks.append(wavs[0]); print(name, "line done", flush=True)
        save(name, chunks, sr)

def chatterbox():
    import torch, torchaudio as ta
    from chatterbox.tts_turbo import ChatterboxTurboTTS
    m = ChatterboxTurboTTS.from_pretrained(device="cpu")
    for name, ref_mp3 in [("chatterbox-M", "samples/voices/M3/Narrator_Test_part1.mp3"),
                          ("chatterbox-F", "samples/voices/F3/Narrator_Test_part1.mp3")]:
        ref = f"/tmp/{name}_ref.wav"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", os.path.join(ROOT, ref_mp3), "-t", "12", "-ac", "1", ref], check=True)
        chunks = []
        for line in LINES:
            w = m.generate(line, audio_prompt_path=ref); chunks.append(w.squeeze().cpu().numpy())
            print(name, "line done", flush=True)
        save(name, chunks, m.sr)

def gemini_blind(kit_dir):
    """Blind A/B samples with Gemini prebuilt voices (free tier). Voice names come from key.b64, never printed."""
    import base64, json, re, time, urllib.request, urllib.error
    kit = os.path.join(ROOT, kit_dir) if not os.path.isabs(kit_dir) else kit_dir
    q = json.load(open(os.path.join(kit, "queue.json"), encoding="utf-8"))
    key = json.loads(base64.b64decode(open(os.path.join(kit, "key.b64")).read()))
    out = os.path.join(ROOT, "samples", "voices", os.path.basename(kit.rstrip("/")))
    os.makedirs(out, exist_ok=True)
    api = os.environ.get("GEMINI_API_KEY")
    if not api:
        raise SystemExit("GEMINI_API_KEY not set")
    models = [m for m in os.environ.get("GEMINI_TTS_MODELS", "gemini-3.1-flash-tts-preview,gemini-2.5-flash-preview-tts").split(",") if m]
    done = failed = 0; last = 0.0; dead = set()
    for it in q["queue"]:
        mp3 = os.path.join(out, it["file"] + ".mp3"); wav = os.path.join(out, it["file"] + ".wav")
        if os.path.exists(mp3) and os.path.exists(wav):
            continue
        body = json.dumps({"contents": [{"parts": [{"text": it["text"]}]}],
                           "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": {"voiceConfig": {
                               "prebuiltVoiceConfig": {"voiceName": key[it["code"]]}}}}}).encode()
        ok = False
        for model in [m for m in models if m not in dead]:
            for attempt in range(3):
                wait = 21 - (time.time() - last)        # free tier: about 3 requests a minute
                if wait > 0: time.sleep(wait)
                last = time.time()
                req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",
                                             data=body, headers={"Content-Type": "application/json", "x-goog-api-key": api})
                try:
                    d = json.load(urllib.request.urlopen(req, timeout=300))
                    part = d["candidates"][0]["content"]["parts"][0]["inlineData"]
                    pcm = base64.b64decode(part["data"])
                    rate = re.search(r"rate=(\d+)", part.get("mimeType", ""))
                    rate = rate.group(1) if rate else "24000"
                    raw = os.path.join(out, ".tmp.pcm"); open(raw, "wb").write(pcm)
                    # loudness-matched (kit J27: compare voices, not levels)
                    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "s16le", "-ar", rate, "-ac", "1", "-i", raw,
                                    "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-ar", "24000", wav], check=True)
                    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", wav, "-b:a", "160k", mp3], check=True)
                    os.remove(raw)
                    print(f"ok {it['file']} ({model}, {len(pcm) / 2 / int(rate):.1f} s)", flush=True)
                    ok = True; done += 1
                    break
                except urllib.error.HTTPError as e:
                    msg = e.read().decode(errors="replace")[:300]
                    print(f"{it['file']} {model}: HTTP {e.code} {msg[:160]}", flush=True)
                    if e.code == 429 and re.search(r"(?i)per.?day|daily|RequestsPerDay", msg):
                        dead.add(model); break            # this model's daily quota is used up: next model
                    if e.code in (400, 404):
                        dead.add(model); break
                    time.sleep(30)
                except Exception as e:  # noqa: BLE001
                    print(f"{it['file']} {model}: {e}", flush=True); time.sleep(10)
            if ok:
                break
        if not ok:
            failed += 1
            if len(dead) == len(models):
                print("every free-tier model is out of quota for today: stop; re-run after the daily reset", flush=True)
                break
    have = sum(1 for it in q["queue"] if os.path.exists(os.path.join(out, it["file"] + ".mp3")))
    print(f"recorded now: {done}; failed: {failed}; complete: {have} of {len(q['queue'])}")
    open(os.path.join(out, "STATUS.txt"), "w").write(f"{have} of {len(q['queue'])} samples recorded (blind codes only).\n")


if __name__ == "__main__":
    if sys.argv[1] == "gemini-blind":
        gemini_blind(sys.argv[2] if len(sys.argv) > 2 else "samples/voice_trials/ada_blind_v1")
    else:
        {"qwen": qwen, "chatterbox": chatterbox}[sys.argv[1]]()
