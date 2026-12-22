import os,re,json,base64,subprocess,time,urllib.request,urllib.error
from concurrent.futures import ThreadPoolExecutor
os.makedirs("out",exist_ok=True);K=os.environ["GEMINI_API_KEY"]
def call(m,b,t=200):
    return json.load(urllib.request.urlopen(urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent",data=json.dumps(b).encode(),headers={"Content-Type":"application/json","x-goog-api-key":K}),timeout=t))
TX={"ADA":"""Benvenuti nella Sky-tex Academy, dedicata a CAFM ed EAM! Sono Ada, la vostra presentatrice generata con l'intelligenza artificiale.

Che lavoriate con IBM Maximo, con Maximo Application Suite o con MRI Evolution, qui troverete indicazioni pratiche, nate da progetti reali. Spiegate con chiarezza... e senza retorica.

Parleremo di asset, di dashboard, di workflow e di migrazioni su SQL Server, Oracle e DB2. Scegliete un argomento qui sotto, e iniziamo!""",
"MEI":"""Benvenuti nella Sky-tex Academy, dedicata a dati, analytics e reportistica! Sono Mei, e il mio lavoro è trasformare i dati dei vostri asset in numeri di cui fidarsi.

Una bella dashboard su dati sbagliati... resta sbagliata. Sembra solo più convincente! Per questo partiamo da Power BI, Microsoft Fabric e Azure Data Factory, e arriviamo fino a SQL Server, Oracle e DB2.

Vedremo anche BIRT, Cognos e i report di MRI Evolution. Scegliete un argomento qui sotto, e iniziamo!"""}
EN="IT names said exactly as a native British speaker says them, letters included: CAFM = 'caff-em', EAM = 'ee-ay-em', IBM = 'eye-bee-em', Maximo = 'MAX-ih-moh', MRI = 'em-ar-eye', DB2 = 'dee-bee-two', SQL = 'ess-queue-ell', BIRT = 'burt', Power BI = 'power bee-eye', Oracle, Cognos, asset = 'ASS-et', dashboard, workflow, analytics, Academy = 'uh-KAD-uh-mee', Sky-tex = 'SKY-teks'. Immediately after each English term go back to perfect native Italian vowels, rolled r and rhythm: no English colouring on the Italian words."
WHO={"ADA":"Voice: a Black Nigerian woman of about 35 who lives and works in London and speaks beautiful, fluent Italian to Italian clients. Rich, warm, deep, resonant chest voice, generous and confident, a faint trace of West African musicality in the melody, never a caricature.",
"MEI":"Voice: a Chinese woman of about 29 who lives in London and speaks beautiful, fluent Italian to Italian clients. Bright, warm, clear, clever and friendly, with a very light trace of her origin in the melody, never a caricature."}
STYLE="Director's notes: calm unhurried pace, about 135 words a minute, clear pauses at commas and full stops, a full second between paragraphs. Maximum expressiveness: smile in the welcome, curiosity, small emphasis on the key words, a playful touch on the contrast, an inviting ending. Entertaining and very easy to follow. Never rushed, never flat, never like reading."
def tts(who,v,extra,n):
    p=f"{WHO[who]}\n{STYLE}\nLanguage: Italian. {EN}\n{extra}\nRead aloud only this text:\n\n{TX[who]}"
    b={"contents":[{"parts":[{"text":p}]}],"generationConfig":{"responseModalities":["AUDIO"],"speechConfig":{"voiceConfig":{"prebuiltVoiceConfig":{"voiceName":v}}}}}
    err=""
    for m in ["gemini-3.1-flash-tts-preview","gemini-2.5-flash-preview-tts","gemini-3.1-flash-tts-preview"]:
        try:
            d=call(m,b);raw=f"{n}.pcm";open(raw,"wb").write(base64.b64decode(d["candidates"][0]["content"]["parts"][0]["inlineData"]["data"]))
            subprocess.run(["ffmpeg","-y","-v","error","-f","s16le","-ar","24000","-ac","1","-i",raw,f"out/{n}.wav"],check=True);subprocess.run(["ffmpeg","-y","-v","error","-i",f"out/{n}.wav","-b:a","96k",f"{n}.mp3"],check=True);return m
        except urllib.error.HTTPError as e:err=f"{e.code} {e.read()[:160]}";time.sleep(6)
        except Exception as e:err=str(e);time.sleep(4)
    print("ERR tts",n,err);return None
def review(who,n):
    q=f"""You are a strict Italian voice director and IT expert. Listen to this narration. Target: {WHO[who]} {STYLE} {EN}
Text: {TX[who]}
Return JSON only: {{"italian_native":0-10,"english_terms":0-10,"bad_terms":["term: what you heard"],"pace":0-10,"words_per_minute":n,"expressiveness":0-10,"character_fit":0-10,"overall":0-10,"english_colouring_on_italian":true/false,"fix":"one short instruction for the next take"}}. Be severe: 9 or 10 only if you would broadcast it."""
    b={"contents":[{"parts":[{"text":q},{"inlineData":{"mimeType":"audio/mp3","data":base64.b64encode(open(f"{n}.mp3","rb").read()).decode()}}]}],"generationConfig":{"responseMimeType":"application/json","temperature":0.2}}
    err=""
    for m in ["gemini-2.5-flash","gemini-3.5-flash","gemini-2.5-flash-lite","gemini-flash-latest"]:
        try:return json.loads(call(m,b)["candidates"][0]["content"]["parts"][0]["text"])|{"reviewer":m}
        except urllib.error.HTTPError as e:err=f"{m} {e.code}"
        except Exception as e:err=f"{m} {e}"
    return {"overall":-1,"fix":"","error":err}
def run(a):
    who,v=a;R=[];extra=""
    for k in range(3):
        n=f"{who}_{v}_take{k+1}";m=tts(who,v,extra,n)
        if not m:break
        r=review(who,n)|{"take":n,"tts":m};R.append(r);print("OK",json.dumps(r,ensure_ascii=False),flush=True)
        if r["overall"]>=9 and not r.get("bad_terms"):break
        extra="Correct these faults from the previous take: "+r.get("fix","")+" "+"; ".join(r.get("bad_terms",[]))
    return R
with ThreadPoolExecutor(2) as e:A=sum(e.map(run,[("ADA","Gacrux"),("ADA","Sulafat"),("MEI","Aoede"),("MEI","Leda")]),[])
json.dump(A,open("out/reviews.json","w"),ensure_ascii=False,indent=1)
