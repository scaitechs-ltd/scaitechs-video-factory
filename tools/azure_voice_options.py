"""More English voice options per presenter (21 Dec 2026, Flavio: "for each presenter I want more options").
Records the same ~20-second English text (tools/azure_lang_samples.py TEXT["en-GB"]) with several Azure voices per
presenter, at -5% pace, into samples/voice_trials/azure_options_v1/<Presenter>_<n>_<Voice>.mp3.
Voices the region does not offer are skipped (free check first). Characters are added to the Azure meter.
Nothing is published and no episode audio is touched."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tts  # noqa: E402
import azure_lang_samples as als  # noqa: E402

OPTIONS = {
    "Ada (female, British)": [
        "en-GB-AdaMultilingualNeural", "en-GB-Ada:DragonHDLatestNeural", "en-GB-SoniaNeural",
        "en-GB-LibbyNeural", "en-GB-HollieNeural", "en-GB-OliviaNeural"],
    "Mark (male, British)": [
        "en-GB-OllieMultilingualNeural", "en-GB-Ollie:DragonHDLatestNeural", "en-GB-RyanNeural",
        "en-GB-ThomasNeural", "en-GB-ElliotNeural", "en-GB-AlfieNeural"],
    "Mei (female, second voice)": [
        "en-US-EmmaMultilingualNeural", "en-US-AvaMultilingualNeural", "en-US-JennyMultilingualNeural",
        "en-US-SerenaMultilingualNeural", "en-GB-BellaNeural", "en-GB-AbbiNeural"],
}
OUT = os.path.join(tts.ROOT if hasattr(tts, "ROOT") else os.getcwd(), "samples", "voice_trials", "azure_options_v1")


def main():
    key, region = os.environ.get("AZURE_SPEECH_KEY"), os.environ.get("AZURE_SPEECH_REGION")
    if not key or not region:
        raise SystemExit("AZURE_SPEECH_KEY / AZURE_SPEECH_REGION are missing")
    allv = [v for vs in OPTIONS.values() for v in vs]
    missing = set(tts.azure_check_voices(key, region, allv) or [])
    if missing:
        print("Not offered in this region, skipped:", ", ".join(sorted(missing)))
    os.makedirs(OUT, exist_ok=True)
    total = 0
    for pres, voices in OPTIONS.items():
        name = pres.split()[0]
        n = 0
        for v in voices:
            if v in missing:
                continue
            n += 1
            label = v.split("-", 2)[2].replace("Neural", "").replace(":", "-")
            out = os.path.join(OUT, f"{name}_{n}_{label}.mp3")
            if os.path.exists(out):
                continue
            path = als.ssml_file("en-GB", v)
            chars = len(tts.spoken(path))
            try:
                tts.synth_azure(path, out, key, region, v, None, "-5%")
            except SystemExit as e:
                print(f"{v}: failed: {e}"); continue
            tts.add_azure_usage(chars); total += chars
            print(f"{pres}: option {n} = {v} -> {out}")
    print(f"Characters sent: {total}")


if __name__ == "__main__":
    main()
