import os,re,json,base64,subprocess,time,urllib.request,urllib.error
from concurrent.futures import ThreadPoolExecutor
os.makedirs("out",exist_ok=True)
k,r=os.environ["AZURE_SPEECH_KEY"],os.environ["AZURE_SPEECH_REGION"];H={"Ocp-Apim-Subscription-Key":k,"User-Agent":"scaitechs"}
T="""Benvenuti nella {SCAITECHS Academy}. Il mio lavoro è trasformare i dati dei vostri sistemi di {asset} e manutenzione in numeri di cui fidarsi.
C'è una {dashboard} per i tecnici che usano {MRI Evolution} e {IBM Maximo}, e i {report} in {Power BI}. {Microsoft Fabric} e {Azure Data Factory} estraggono i dati, e {Snowflake} li archivia in un {data warehouse}.
Lavoriamo con {SQL Server}, {Oracle} e {DB2}, e con i {report BIRT} e {Cognos}. Scegliete un argomento qui sotto, e iniziamo."""
SAY={"SCAITECHS Academy":"Skytex Academy","IBM Maximo":"I B M Maximo","MRI Evolution":"M R I Evolution","DB2":"D B 2","report BIRT":"BIRT","SQL Server":"S Q L Server"}
L=[v for v in json.load(urllib.request.urlopen(urllib.request.Request(f"https://{r}.tts.speech.microsoft.com/cognitiveservices/voices/list",headers=H))) if v["Gender"]=="Female" and "Multilingual" in v["ShortName"] and "it-IT" in v.get("SecondaryLocaleList",[])+[v["Locale"]]]
N=[v["ShortName"] for v in L];print("OK available",N)
def az(v):
    t="".join('<lang xml:lang="it-IT">'+re.sub(r"\{(.*?)\}",lambda m:'</lang><lang xml:lang="en-GB">'+SAY.get(m[1],m[1])+'</lang><lang xml:lang="it-IT">',p.replace("i {report BIRT}","i {report BIRT}"))+'</lang><break time="350ms"/>' for p in T.split("\n"))
    t=re.sub(r'<lang xml:lang="it-IT">\s*</lang>','',t)
    b=f'<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="it-IT"><voice name="{v}">{t}</voice></speak>'
    try:
        d=urllib.request.urlopen(urllib.request.Request(f"https://{r}.tts.speech.microsoft.com/cognitiveservices/v1",data=b.encode(),headers={**H,"Content-Type":"application/ssml+xml","X-Microsoft-OutputFormat":"riff-24khz-16bit-mono-pcm"}),timeout=120).read()
        n="az_"+re.sub("[^A-Za-z]","_",v);open(f"out/{n}.wav","wb").write(d);return f"OK {n}"
    except urllib.error.HTTPError as e:return f"ERR {v} {e.code} {e.read()[:120]}"
def gm(v):
    S="Leggi come una professionista italiana madrelingua, calda, sicura ed espressiva, ritmo medio. REGOLA ASSOLUTA: tutti i nomi di prodotti, sistemi, linguaggi e i termini informatici inglesi (Academy, asset, dashboard, report, MRI Evolution, IBM Maximo, Power BI, Microsoft Fabric, Azure Data Factory, Snowflake, data warehouse, SQL Server, Oracle, DB2, BIRT, Cognos) vanno pronunciati esattamente come li dice un inglese madrelingua, sigle comprese (em-ar-eye, eye-bee-em, bee-eye, ess-queue-ell, dee-bee-two). Il resto in italiano perfetto."
    b={"contents":[{"parts":[{"text":S+"\n\n"+re.sub(r"[{}]","",T).replace("SCAITECHS","Skytex")}]}],"generationConfig":{"responseModalities":["AUDIO"],"speechConfig":{"voiceConfig":{"prebuiltVoiceConfig":{"voiceName":v}}}}}
    for m in ["gemini-2.5-flash-preview-tts","gemini-3.1-flash-tts-preview"]:
        try:
            d=json.load(urllib.request.urlopen(urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent",data=json.dumps(b).encode(),headers={"Content-Type":"application/json","x-goog-api-key":os.environ["GEMINI_API_KEY"]}),timeout=150))
            open(v,"wb").write(base64.b64decode(d["candidates"][0]["content"]["parts"][0]["inlineData"]["data"]));subprocess.run(["ffmpeg","-y","-v","error","-f","s16le","-ar","24000","-ac","1","-i",v,f"out/gm_{v}.wav"],check=True);return f"OK gm_{v} {m}"
        except Exception as e:err=e
    return f"ERR {v} {err}"
W=[v for v in N if any(x in v for x in("it-IT-Isabella","en-GB-Ada","US-Ava","US-Emma","Vivienne","Seraphina","Ximena","Thalita"))]
with ThreadPoolExecutor(4) as e:
    for x in e.map(az,W):print(x)
    for x in e.map(gm,["Aoede","Sulafat"]):print(x)
