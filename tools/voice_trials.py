"""Free narrator trials (13 Dec 2026, Flavio asked for better free voices than Kokoro).
python3 tools/voice_trials.py qwen|chatterbox  -> samples/voices/<name>/Voice_Trial.mp3
qwen:       Qwen3-TTS 1.7B VoiceDesign (Apache-2.0): an invented voice made from a written description, no real person.
chatterbox: Chatterbox Turbo (MIT): copies the timbre of our own Kokoro presenters (synthetic, Apache-2.0), no real person."""
import os, sys, subprocess, numpy as np, soundfile as sf
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LINES = [l.strip() for l in open(os.path.join(ROOT, "samples/voice_trials/script.txt")) if l.strip()]
PAUSE = 0.5

def save(name, chunks, sr):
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

if __name__ == "__main__":
    {"qwen": qwen, "chatterbox": chatterbox}[sys.argv[1]]()
