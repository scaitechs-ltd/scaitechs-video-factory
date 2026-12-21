#!/usr/bin/env python3
"""Azure multilingual voice samples (21 Dec 2026, Flavio confirmed ADA / MARK / MEI voices at 20:36 CET).

One ~20-second sample per voice and language, same neutral EAM/Maximo text (Maximo, Work Order and MAS stay in
English), written to samples/voice_trials/azure_multilingual_v1/<Name>_<lang>.mp3. Presenters use their
tools/voices.json "azure_voice" and "azure_rate"; the two challengers use voices.json "azure_speakers".
Characters sent are added to the monthly meter (status/tts_usage.json). Samples whose text, voice, rate and
language are unchanged are not sent again (.hashes.json in the output folder).

usage: python3 tools/azure_lang_samples.py [--dry-run] [--check-voices] [--force]
"""
import argparse, hashlib, json, os, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import tts  # noqa: E402

OUT = os.path.join(ROOT, "samples", "voice_trials", "azure_multilingual_v1")
LANGS = ["en-GB", "it-IT", "es-ES", "fr-FR"]

TEXT = {   # about 50 words each, roughly 20 seconds
    "en-GB": "In this short example, a maintenance team plans its work in Maximo. Every Work Order starts from an asset "
             "and a clear job plan. The planner checks the spare parts and assigns the right technicians. When the job "
             "is closed, its history is saved, so the next decision rests on real data. MAS keeps this way of working.",
    "it-IT": "In questo breve esempio, un team di manutenzione pianifica il proprio lavoro in Maximo. Ogni Work Order "
             "parte da un asset e da un piano di lavoro chiaro. Il pianificatore controlla i ricambi e assegna i tecnici "
             "giusti. Quando il lavoro è chiuso, lo storico viene salvato, così la decisione successiva si basa su dati "
             "reali. MAS mantiene questo modo di lavorare.",
    "es-ES": "En este breve ejemplo, un equipo de mantenimiento planifica su trabajo en Maximo. Cada Work Order parte de "
             "un activo y de un plan de trabajo claro. El planificador revisa los repuestos y asigna a los técnicos "
             "adecuados. Cuando el trabajo se cierra, su historial se guarda, así la siguiente decisión se basa en datos "
             "reales. MAS mantiene esta forma de trabajar.",
    "fr-FR": "Dans ce court exemple, une équipe de maintenance planifie son travail dans Maximo. Chaque Work Order part "
             "d'un équipement et d'un plan de travail clair. Le planificateur vérifie les pièces de rechange et affecte "
             "les bons techniciens. Quand le travail est clôturé, son historique est enregistré : la décision suivante "
             "repose ainsi sur des données réelles. MAS conserve cette façon de travailler.",
}


def voices():
    cast = json.load(open(tts.VOICES, encoding="utf-8"))
    p = cast["presenters"]
    sp = cast.get("azure_speakers", {})
    return [("Ada", p["ADA"]["azure_voice"], p["ADA"].get("azure_rate")),
            ("Mark", p["MARK"]["azure_voice"], p["MARK"].get("azure_rate")),
            ("Mei", p["MEI"]["azure_voice"], p["MEI"].get("azure_rate")),
            ("Remy", sp["FRENCH CHALLENGER"], None),
            ("Arabella", sp["SPANISH CHALLENGER"], None)]


def ssml_file(lang, voice):
    txt = TEXT[lang].replace("&", "&amp;")
    doc = (f'<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="en-GB">'
           f'<voice name="{voice}"><p>{txt}</p></voice></speak>')
    f = tempfile.NamedTemporaryFile("w", suffix=".ssml", delete=False, encoding="utf-8")
    f.write(doc); f.close()
    return f.name


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true"); ap.add_argument("--force", action="store_true")
    ap.add_argument("--check-voices", action="store_true", help="free voice-list check only (exit 1 if any is missing)")
    a = ap.parse_args()
    key, region = os.environ.get("AZURE_SPEECH_KEY"), os.environ.get("AZURE_SPEECH_REGION")
    vs = voices()
    if a.check_voices:
        missing = tts.azure_check_voices(key, region, [v for _, v, _ in vs])
        print("voices:", ", ".join(v for _, v, _ in vs))
        if missing:
            print(f"::error::region {region} does not offer: {', '.join(missing)}"); sys.exit(1)
        print("all voices available in", region); return
    if not a.dry_run and (not key or not region):
        sys.exit("AZURE_SPEECH_KEY and AZURE_SPEECH_REGION must be set")
    os.makedirs(OUT, exist_ok=True)
    hp = os.path.join(OUT, ".hashes.json")
    hashes = tts.load_json(hp, {})
    total = 0
    for name, voice, rate in vs:
        for lang in LANGS:
            out = os.path.join(OUT, f"{name}_{lang}.mp3")
            path = ssml_file(lang, voice)
            try:
                body = tts.azure_ssml(path, voice, None if lang == "en-GB" else lang, rate=rate)
                h = hashlib.sha256(body.encode()).hexdigest()[:16]
                n = len(tts.spoken(path))
                if not a.force and os.path.exists(out) and hashes.get(os.path.basename(out)) == h:
                    print(f"same as before, kept: {out}"); continue
                if a.dry_run:
                    print(f"would record {os.path.relpath(out, ROOT)} ({voice}, {lang}, rate {rate or 'default'}, {n} characters)")
                    total += n; continue
                tts.synth_azure(path, out, key, region, voice, None if lang == "en-GB" else lang, rate)
                tts.add_azure_usage(n); total += n
                hashes[os.path.basename(out)] = h; tts.save_json(hp, hashes)
                print(f"ok {os.path.relpath(out, ROOT)} ({voice}, {lang}, {n} characters)", flush=True)
            finally:
                os.unlink(path)
    print(f"Azure characters {'needed' if a.dry_run else 'sent'}: {total}")


if __name__ == "__main__":
    main()
