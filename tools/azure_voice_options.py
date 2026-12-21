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
ITALIAN = {
    "Italiana (female)": [
        "it-IT-IsabellaMultilingualNeural", "it-IT-ElsaNeural", "it-IT-IsabellaNeural", "it-IT-FiammaNeural",
        "it-IT-PalmiraNeural", "it-IT-PierinaNeural", "en-GB-AdaMultilingualNeural"],
    "Italiano (male)": [
        "it-IT-GiuseppeMultilingualNeural", "it-IT-AlessioMultilingualNeural", "it-IT-MarcelloMultilingualNeural",
        "it-IT-DiegoNeural", "it-IT-BenignoNeural", "it-IT-GianniNeural", "en-GB-OllieMultilingualNeural"],
}
SPANISH = {
    "Espanola (female)": [
        "es-ES-ArabellaMultilingualNeural", "es-ES-XimenaMultilingualNeural", "es-ES-ElviraNeural", "es-ES-AbrilNeural",
        "es-ES-EstrellaNeural", "es-ES-IreneNeural", "es-ES-LaiaNeural", "en-GB-AdaMultilingualNeural"],
    "Espanol (male)": [
        "es-ES-TristanMultilingualNeural", "es-ES-IsidoraMultilingualNeural", "es-ES-AlvaroNeural", "es-ES-ArnauNeural",
        "es-ES-DarioNeural", "es-ES-EliasNeural", "es-ES-NilNeural", "en-GB-OllieMultilingualNeural"],
}
FRENCH = {
    "Francaise (female)": [
        "fr-FR-VivienneMultilingualNeural", "fr-FR-DeniseNeural", "fr-FR-BrigitteNeural", "fr-FR-CelesteNeural",
        "fr-FR-CoralieNeural", "fr-FR-EloiseNeural", "fr-FR-JosephineNeural", "en-GB-AdaMultilingualNeural"],
    "Francais (male)": [
        "fr-FR-RemyMultilingualNeural", "fr-FR-LucienMultilingualNeural", "fr-FR-HenriNeural", "fr-FR-AlainNeural",
        "fr-FR-ClaudeNeural", "fr-FR-JeromeNeural", "fr-FR-YvesNeural", "en-GB-OllieMultilingualNeural"],
}
LANG = os.environ.get("OPTIONS_LANG", "en-GB")
OPTIONS = {"it-IT": ITALIAN, "es-ES": SPANISH, "fr-FR": FRENCH}.get(LANG, OPTIONS)
OUT = os.path.join(tts.ROOT if hasattr(tts, "ROOT") else os.getcwd(), "samples", "voice_trials", "azure_options_v1" if LANG == "en-GB" else f"azure_options_{LANG}_v1")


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
            path = als.ssml_file(LANG, v)
            chars = len(tts.spoken(path))
            try:
                tts.synth_azure(path, out, key, region, v, (LANG if (LANG != "en-GB" and "Multilingual" in v) else None), "-5%")
            except SystemExit as e:
                print(f"{v}: failed: {e}"); continue
            tts.add_azure_usage(chars); total += chars
            print(f"{pres}: option {n} = {v} -> {out}")
    print(f"Characters sent: {total}")


if __name__ == "__main__":
    main()
