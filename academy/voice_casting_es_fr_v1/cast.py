import base64,json,os,re,subprocess,urllib.request,urllib.error
from concurrent.futures import ThreadPoolExecutor
os.makedirs("out",exist_ok=True)
T={"es":{"MEI":"Le damos la bienvenida a la SCAITECHS Academy. Soy Mei, y mi trabajo es convertir los datos de sus activos en informes fiables, con Power BI, Microsoft Fabric y Data Factory. Elija un tema, y empecemos.",
 "ADA":"Le damos la bienvenida a la SCAITECHS Academy. Soy Ada, su presentadora generada por inteligencia artificial. Tanto si trabaja con IBM Maximo como con MRI Evolution, encontrará orientación práctica, explicada con claridad."},
"fr":{"MEI":"Bienvenue à la SCAITECHS Academy. Je suis Mei, et mon métier est de transformer les données de vos actifs en rapports fiables, avec Power BI, Microsoft Fabric et Data Factory. Choisissez un sujet, et commençons.",
 "ADA":"Bienvenue à la SCAITECHS Academy. Je suis Ada, votre présentatrice générée par l’intelligence artificielle. Que vous travailliez avec IBM Maximo ou MRI Evolution, vous trouverez des conseils pratiques, expliqués clairement."}}
T={l:{w:t.replace("SCAITECHS",{"es":"Skaiteks","fr":"Skaïtèxe"}[l]) for w,t in d.items()} for l,d in T.items()}
LC={"es":"es-ES","fr":"fr-FR"}
k,r=os.environ["AZURE_SPEECH_KEY"],os.environ["AZURE_SPEECH_REGION"]
H={"Ocp-Apim-Subscription-Key":k,"User-Agent":"scaitechs"}
L={v["ShortName"]:v for v in json.load(urllib.request.urlopen(urllib.request.Request(f"https://{r}.tts.speech.microsoft.com/cognitiveservices/voices/list",headers=H)))}
A={"MEI":["zh-CN-XiaoxiaoMultilingualNeural","zh-CN-XiaochenMultilingualNeural","zh-CN-XiaoyuMultilingualNeural"],"ADA":["en-NG-EzinneNeural","it-IT-IsabellaMultilingualNeural"]}
for v in sum(A.values(),[]): print("LANG",v,[x in L[v].get("SecondaryLocaleList",[]) for x in ("it-IT","es-ES","fr-FR")])
def az(a):
    w,v,l=a;b=f'<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="{LC[l]}"><voice name="{v}"><lang xml:lang="{LC[l]}">{T[l][w]}</lang></voice></speak>'.encode()
    try:
        d=urllib.request.urlopen(urllib.request.Request(f"https://{r}.tts.speech.microsoft.com/cognitiveservices/v1",data=b,headers={**H,"Content-Type":"application/ssml+xml","X-Microsoft-OutputFormat":"riff-24khz-16bit-mono-pcm"}),timeout=120).read()
        n=f"{l}_{w}_{re.sub('[^A-Za-z]','_',v)}";open(f"out/{n}.wav","wb").write(d);return "OK "+n
    except urllib.error.HTTPError as e:return f"ERR {a} {e.code}"
S={"es":"Lee en español de España correcto y claro, como una profesional nigeriana cálida y segura que habla muy bien español, con un ligero y elegante acento nigeriano, nunca caricaturesco. Ritmo medio.","fr":"Lis en français correct et clair, comme une professionnelle nigériane chaleureuse et sûre d'elle qui parle très bien français, avec un léger et élégant accent nigérian, jamais caricatural. Rythme moyen."}
def gm(a):
    v,l=a;b={"contents":[{"parts":[{"text":S[l]+"\n\n"+T[l]["ADA"]}]}],"generationConfig":{"responseModalities":["AUDIO"],"speechConfig":{"voiceConfig":{"prebuiltVoiceConfig":{"voiceName":v}}}}}
    for m in ["gemini-3.1-flash-tts-preview","gemini-2.5-flash-preview-tts"]:
        try:
            d=json.load(urllib.request.urlopen(urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent",data=json.dumps(b).encode(),headers={"Content-Type":"application/json","x-goog-api-key":os.environ["GEMINI_API_KEY"]}),timeout=150))
            f=f"{v}{l}.pcm";open(f,"wb").write(base64.b64decode(d["candidates"][0]["content"]["parts"][0]["inlineData"]["data"]))
            subprocess.run(["ffmpeg","-y","-v","error","-f","s16le","-ar","24000","-ac","1","-i",f,f"out/{l}_ADA_gemini_{v}.wav"],check=True);return f"OK {a} {m}"
        except Exception as e:err=e
    return f"ERR {a} {err}"
with ThreadPoolExecutor(4) as e:
    for x in e.map(az,[(w,v,l) for l in T for w in A for v in A[w]]):print(x)
    for x in e.map(gm,[(v,l) for l in T for v in ("Sulafat","Kore")]):print(x)
