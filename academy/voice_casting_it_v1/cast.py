import base64,json,os,re,subprocess,sys,time,urllib.request,urllib.error
os.makedirs("out",exist_ok=True)
T="Benvenuti nella Skai-teks Academy. Vedremo come i dati di Màximo e di Em-Ar-Ai Evolution diventano report di cui fidarsi, con Power Bi-Ai, Microsoft Fabric e Data Factory. Una bella dashboard su dati sbagliati resta sbagliata: sembra solo più convincente. Scegliete un argomento qui sotto, e iniziamo."
k,r=os.environ["AZURE_SPEECH_KEY"],os.environ["AZURE_SPEECH_REGION"]
H={"Ocp-Apim-Subscription-Key":k,"User-Agent":"scaitechs"}
L=json.load(urllib.request.urlopen(urllib.request.Request(f"https://{r}.tts.speech.microsoft.com/cognitiveservices/voices/list",headers=H)))
it=[v for v in L if v["Locale"]=="it-IT" and v["Gender"]=="Female"]
for v in it: print("VOICE",v["ShortName"],v.get("Status"),v.get("VoiceType"))
have={v["ShortName"] for v in it}
for v in ["it-IT-Isabella:DragonHDLatestNeural","it-IT-IsabellaMultilingualNeural","it-IT-ElsaNeural","it-IT-FiammaNeural","it-IT-PalmiraNeural","it-IT-Harper:MAI-Voice-2.1","it-IT-Rosa:MAI-Voice-2.1"]:
    if v not in have: print("SKIP",v); continue
    b=f'<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="it-IT"><voice name="{v}">{T}</voice></speak>'.encode()
    try:
        d=urllib.request.urlopen(urllib.request.Request(f"https://{r}.tts.speech.microsoft.com/cognitiveservices/v1",data=b,headers={**H,"Content-Type":"application/ssml+xml","X-Microsoft-OutputFormat":"riff-24khz-16bit-mono-pcm"}),timeout=120).read()
        n="azure_"+re.sub(r"\W","_",v[6:]); open(f"out/{n}.wav","wb").write(d); print("OK",n,len(d))
    except urllib.error.HTTPError as e: print("ERR",v,e.code,e.read()[:200])
S="Leggi come una professionista italiana, madrelingua, calda, sicura e naturale, con ritmo medio. Termini informatici pronunciati all'inglese."
for v in ["Kore","Leda"]:
    b={"contents":[{"parts":[{"text":S+"\n\n"+T}]}],"generationConfig":{"responseModalities":["AUDIO"],"speechConfig":{"voiceConfig":{"prebuiltVoiceConfig":{"voiceName":v}}}}}
    for m in ["gemini-2.5-flash-preview-tts","gemini-3.1-flash-tts-preview"]:
        try:
            d=json.load(urllib.request.urlopen(urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent",data=json.dumps(b).encode(),headers={"Content-Type":"application/json","x-goog-api-key":os.environ["GEMINI_API_KEY"]}),timeout=200))
            open("a.pcm","wb").write(base64.b64decode(d["candidates"][0]["content"]["parts"][0]["inlineData"]["data"]))
            subprocess.run(["ffmpeg","-y","-v","error","-f","s16le","-ar","24000","-ac","1","-i","a.pcm",f"out/gemini_{v}.wav"],check=True); print("OK",v,m); break
        except urllib.error.HTTPError as e: print("ERR",v,m,e.code)
