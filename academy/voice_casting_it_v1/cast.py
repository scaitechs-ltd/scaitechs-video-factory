import base64,json,os,re,subprocess,sys,time,urllib.request,urllib.error
os.makedirs("out",exist_ok=True)
T="Benvenuti nella Skai-teks Academy. Vedremo come i dati di Màximo e di Em-Ar-Ai Evolution diventano report di cui fidarsi, con Power Bi-Ai, Microsoft Fabric e Data Factory. Una bella dashboard su dati sbagliati resta sbagliata: sembra solo più convincente. Scegliete un argomento qui sotto, e iniziamo."
k,r=os.environ["AZURE_SPEECH_KEY"],os.environ["AZURE_SPEECH_REGION"]
H={"Ocp-Apim-Subscription-Key":k,"User-Agent":"scaitechs"}
L=json.load(urllib.request.urlopen(urllib.request.Request(f"https://{r}.tts.speech.microsoft.com/cognitiveservices/voices/list",headers=H)))
for v in L:
    if v["Gender"]=="Female" and ((v["Locale"].startswith("zh-CN") and "ultiling" in v["ShortName"]) or v["Locale"]=="en-NG"): print("VOICE",v["ShortName"],v.get("Status"),"it-IT" in v.get("SecondaryLocaleList",[]))
have={v["ShortName"] for v in L}
for v in ["zh-CN-XiaoxiaoMultilingualNeural","zh-CN-XiaochenMultilingualNeural","zh-CN-XiaoyuMultilingualNeural","en-NG-EzinneNeural"]:
    if v not in have: print("SKIP",v); continue
    b=f'<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xmlns:mstts="https://www.w3.org/2001/mstts" xml:lang="it-IT"><voice name="{v}"><lang xml:lang="it-IT">{T}</lang></voice></speak>'.encode()
    try:
        d=urllib.request.urlopen(urllib.request.Request(f"https://{r}.tts.speech.microsoft.com/cognitiveservices/v1",data=b,headers={**H,"Content-Type":"application/ssml+xml","X-Microsoft-OutputFormat":"riff-24khz-16bit-mono-pcm"}),timeout=120).read()
        n="r2_azure_"+re.sub(r"\W","_",v); open(f"out/{n}.wav","wb").write(d); print("OK",n,len(d))
    except urllib.error.HTTPError as e: print("ERR",v,e.code,e.read()[:200])
B="Leggi in italiano corretto e perfettamente comprensibile, come una professionista calda, sicura e naturale, ritmo medio. "
for n,v,S in [("mei_cn_Aoede","Aoede",B+"È una giovane professionista nata in Cina che parla un ottimo italiano: si sente un leggero, elegante accento cinese, mai caricaturale."),("ada_ng_Sulafat","Sulafat",B+"È una professionista nigeriana che parla un ottimo italiano: si sente un leggero, elegante accento nigeriano, mai caricaturale."),("ada_ng_Kore","Kore",B+"È una professionista nigeriana che parla un ottimo italiano: si sente un leggero, elegante accento nigeriano, mai caricaturale.")]:
    b={"contents":[{"parts":[{"text":S+"\n\n"+T}]}],"generationConfig":{"responseModalities":["AUDIO"],"speechConfig":{"voiceConfig":{"prebuiltVoiceConfig":{"voiceName":v}}}}}
    for m in ["gemini-2.5-flash-preview-tts","gemini-3.1-flash-tts-preview"]:
        try:
            d=json.load(urllib.request.urlopen(urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent",data=json.dumps(b).encode(),headers={"Content-Type":"application/json","x-goog-api-key":os.environ["GEMINI_API_KEY"]}),timeout=200))
            open("a.pcm","wb").write(base64.b64decode(d["candidates"][0]["content"]["parts"][0]["inlineData"]["data"]))
            subprocess.run(["ffmpeg","-y","-v","error","-f","s16le","-ar","24000","-ac","1","-i","a.pcm",f"out/r2_{n}.wav"],check=True); print("OK",n,m); break
        except Exception as e: print("ERR",n,m,e)
