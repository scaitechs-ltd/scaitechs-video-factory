import os,re,json,base64,subprocess,urllib.request,urllib.error
os.makedirs("out",exist_ok=True)
k,r=os.environ["AZURE_SPEECH_KEY"],os.environ["AZURE_SPEECH_REGION"];H={"Ocp-Apim-Subscription-Key":k,"User-Agent":"scaitechs"}
T=open("academy/voice_mei_it_v4/text.txt",encoding="utf-8").read();P=[p.strip() for p in T.split("\n\n") if p.strip()]
L=[v["ShortName"] for v in json.load(urllib.request.urlopen(urllib.request.Request(f"https://{r}.tts.speech.microsoft.com/cognitiveservices/voices/list",headers=H))) if v["Locale"]=="zh-CN" and v["Gender"]=="Female" and ("Dragon" in v["ShortName"] or "ultiling" in v["ShortName"])]
print("OK list",L)
def go(v,n,tag):
    b="".join('<lang xml:lang="it-IT">'+(re.sub(r"\{(.*?)\}",r'</lang><lang xml:lang="en-US">\1</lang><lang xml:lang="it-IT">',p) if tag else re.sub(r"[{}]","",p))+'</lang><break time="600ms"/>' for p in P)
    b=re.sub(r'<lang xml:lang="it-IT">\s*</lang>','',b)
    b=f'<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="it-IT"><voice name="{v}">{b}</voice></speak>'
    try:
        d=urllib.request.urlopen(urllib.request.Request(f"https://{r}.tts.speech.microsoft.com/cognitiveservices/v1",data=b.encode(),headers={**H,"Content-Type":"application/ssml+xml","X-Microsoft-OutputFormat":"riff-24khz-16bit-mono-pcm"}),timeout=120).read()
        open(f"out/{n}.wav","wb").write(d);print("OK",n,len(d))
    except urllib.error.HTTPError as e:print("ERR",n,e.code,e.read()[:200])
go("zh-CN-XiaochenMultilingualNeural","a_xiaochen_tagged",1)
go("zh-CN-XiaochenMultilingualNeural","b_xiaochen_plain",0)
for v in L:
    if "Xiaochen" in v and "DragonHD" in v and "Latest" in v:go(v,"c_xiaochen_hd",0)
S="Leggi in italiano corretto e perfettamente comprensibile, come una esperta calda, sicura, espressiva, con intonazione viva e naturale, ritmo medio. È una giovane professionista nata in Cina che parla un ottimo italiano: si sente un leggero, elegante accento cinese, mai caricaturale. Le parole inglesi (asset, dashboard, analytics, data warehouse, Fabric, Data Factory) vanno dette con pronuncia americana. 'Skytex' si pronuncia skai-teks. Pausa di un secondo tra i paragrafi."
b={"contents":[{"parts":[{"text":S+"\n\n"+re.sub(r"[{}]","",T)}]}],"generationConfig":{"responseModalities":["AUDIO"],"speechConfig":{"voiceConfig":{"prebuiltVoiceConfig":{"voiceName":"Aoede"}}}}}
for m in ["gemini-2.5-flash-preview-tts","gemini-3.1-flash-tts-preview"]:
    try:
        d=json.load(urllib.request.urlopen(urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent",data=json.dumps(b).encode(),headers={"Content-Type":"application/json","x-goog-api-key":os.environ["GEMINI_API_KEY"]}),timeout=150))
        open("a","wb").write(base64.b64decode(d["candidates"][0]["content"]["parts"][0]["inlineData"]["data"]));subprocess.run(["ffmpeg","-y","-v","error","-f","s16le","-ar","24000","-ac","1","-i","a","out/d_aoede_cn.wav"],check=True);print("OK aoede",m);break
    except Exception as e:print("ERR",m,e)
