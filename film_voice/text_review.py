"""Gemini reviews a spoken text. Free key only."""
import json, os, re, sys, time, urllib.request, urllib.error
T = open(sys.argv[1]).read(); K = os.environ["GEMINI_API_KEY"].strip()
ASK = """Sei un editor italiano madrelingua, severo, esperto di discorsi per dirigenti IT. Il testo ITALIANO sara recitato in un film aziendale per CEO e responsabili IT; l'ENGLISH e l'originale approvato. Il committente ha bocciato una versione precedente: grezza, poco elegante, troppo letterale.
Trova solo difetti reali: calchi, frasi poco eleganti o burocratiche, frasi difficili da dire a voce, ripetizioni, errori di grammatica, significati persi, aggiunti o cambiati rispetto all'inglese.
Non toccare: Scena 1 (testo del committente, segnala solo errori di grammatica); nomi di prodotto in MAIUSCOLO; "asset e facility management" sempre completo; termini IT inglesi ammessi; i presentatori sono personaggi AI, mai chiamarli esperti.
Rispondi SOLO con JSON: {"verdict":"pronto|da correggere","comment":"una frase","corrections":[{"scene":n,"speaker":"","current":"frase esatta copiata dal testo","replacement":"frase nuova","reason":"poche parole","serious":true|false}]}. Massimo 20 correzioni.

"""
for m in ["gemini-3.1-pro-preview", "gemini-3.8-flash", "gemini-3.6-flash", "gemini-3.5-flash", "gemini-2.5-flash"] * 2:
    try:
        b = json.dumps({"contents": [{"parts": [{"text": ASK + T}]}], "generationConfig": {"temperature": 0.2, "responseMimeType": "application/json"}}).encode()
        r = json.load(urllib.request.urlopen(urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent", b, {"Content-Type": "application/json", "x-goog-api-key": K}), timeout=170))
        d = json.loads(re.search(r"\{.*\}", r["candidates"][0]["content"]["parts"][-1]["text"], re.S).group()); print("MODEL", m); print("RESULT " + json.dumps(d, ensure_ascii=False)); sys.exit()
    except urllib.error.HTTPError as e: print(m, "HTTP", e.code, flush=True); time.sleep(6)
    except Exception as e: print(m, type(e).__name__, flush=True); time.sleep(4)
sys.exit("::error::No answer from Gemini")
