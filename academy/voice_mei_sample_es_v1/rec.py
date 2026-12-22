import os,json,base64,subprocess,time,urllib.request,urllib.error
os.makedirs("out",exist_ok=True);K=os.environ["GEMINI_API_KEY"]
EN="IT names said exactly as a native British speaker says them, letters included: CAFM = 'caff-em', EAM = 'ee-ay-em', IBM = 'eye-bee-em', Maximo = 'MAX-ih-moh', never the Spanish word máximo, MRI = 'em-ar-eye', DB2 = 'dee-bee-two', SQL = 'ess-queue-ell', BIRT = 'burt', Power BI = 'power bee-eye', Oracle, Cognos, asset = 'ASS-et', dashboard, workflow, analytics, Academy = 'uh-KAD-uh-mee', Sky-tex = 'SKY-teks'. Immediately after each English term go back to perfect native Castilian Spanish vowels, consonants and melody: no English colouring on the Spanish words."
WHO={"ADA":"Voice: a Black Nigerian woman of about 35 who lives and works in London and speaks beautiful, fluent Castilian Spanish to Spanish clients. Rich, warm, deep, resonant chest voice, generous and confident, a faint trace of West African musicality in the melody, never a caricature.",
"MEI":"Voice: a Chinese woman of about 29 who lives in London and speaks beautiful, fluent Castilian Spanish to Spanish clients. Bright, warm, clear, clever and friendly, with a very light trace of her origin in the melody, never a caricature."}
STYLE="Director's notes: calm unhurried pace, about 135 words a minute, clear pauses at commas and full stops, a full second between paragraphs. Maximum expressiveness: smile in the welcome, curiosity, small emphasis on the key words, a playful touch on the contrast, an inviting ending. Entertaining and very easy to follow. Never rushed, never flat, never like reading."
T=json.load(open(os.path.dirname(os.path.abspath(__file__))+"/text.json"))
M={"A":"gemini-3.1-flash-tts-preview","B":"gemini-2.5-flash-preview-tts","C":"gemini-2.5-pro-preview-tts"};L=[]
for s,m in M.items():
    for k,p in enumerate(T,1):
        n=f"Mei_ES_sample_{s}";q=f"{WHO['MEI']}\n{STYLE}\nLanguage: Spanish as spoken in Spain, the warm and natural delivery of a professional Spanish presenter. {EN} dbt = 'dee-bee-tee', ETL = 'ee-tee-ell', PDF = 'pee-dee-eff'. Microsoft Fabric, Azure Data Factory, Snowflake, Pentaho, DataStage, Copilot, SQL Server Integration Services, Start Center, Solution Architecture Academy: British English.\nKeep one identical voice, distance and energy from start to end.\nRead aloud only this text:\n\n"+"\n\n".join(p)
        b={"contents":[{"parts":[{"text":q}]}],"generationConfig":{"responseModalities":["AUDIO"],"speechConfig":{"voiceConfig":{"prebuiltVoiceConfig":{"voiceName":"Aoede"}}}}}
        for t in range(3):
            try:
                d=json.load(urllib.request.urlopen(urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent",data=json.dumps(b).encode(),headers={"Content-Type":"application/json","x-goog-api-key":K}),timeout=300))
                open("x.pcm","wb").write(base64.b64decode(d["candidates"][0]["content"]["parts"][0]["inlineData"]["data"]));subprocess.run(["ffmpeg","-y","-v","error","-f","s16le","-ar","24000","-ac","1","-i","x.pcm",f"out/{n}.wav"],check=True);r="OK";break
            except urllib.error.HTTPError as e:r=f"{e.code} "+" ".join(e.read().decode()[:600].split());time.sleep(25)
            except Exception as e:r=repr(e);time.sleep(10)
        print(n,r,flush=True);L.append([n,m,r])
json.dump(L,open("out/log.json","w"),indent=1)
