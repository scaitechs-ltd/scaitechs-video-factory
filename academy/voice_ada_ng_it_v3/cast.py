import base64,json,os,subprocess,urllib.request,time
from concurrent.futures import ThreadPoolExecutor
os.makedirs("out",exist_ok=True)
T=open("academy/voice_ada_ng_it_v3/ada_it.txt",encoding="utf-8").read()
S="Leggi in italiano corretto e perfettamente comprensibile, come una presentatrice professionale calda, sicura e naturale, ritmo medio. È una professionista nigeriana che parla un ottimo italiano: si sente un leggero, elegante accento nigeriano, mai caricaturale. Leggi le parole esattamente come sono scritte: 'Emerài' è una parola sola, senza pause. Pausa netta di un secondo tra i paragrafi."
def g(v):
    b={"contents":[{"parts":[{"text":S+"\n\n"+T}]}],"generationConfig":{"responseModalities":["AUDIO"],"speechConfig":{"voiceConfig":{"prebuiltVoiceConfig":{"voiceName":v}}}}}
    for m in ["gemini-2.5-flash-preview-tts","gemini-3.1-flash-tts-preview"]*2:
        try:
            d=json.load(urllib.request.urlopen(urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent",data=json.dumps(b).encode(),headers={"Content-Type":"application/json","x-goog-api-key":os.environ["GEMINI_API_KEY"]}),timeout=240))
            open(v,"wb").write(base64.b64decode(d["candidates"][0]["content"]["parts"][0]["inlineData"]["data"]))
            subprocess.run(["ffmpeg","-y","-v","error","-f","s16le","-ar","24000","-ac","1","-i",v,f"out/ADA_NG_{v}_it_v3.wav"],check=True);return f"OK {v} {m}"
        except Exception as e:err=e;time.sleep(3)
    return f"ERR {v} {err}"
with ThreadPoolExecutor(2) as e:
    for x in e.map(g,["Sulafat","Kore"]):print(x)
