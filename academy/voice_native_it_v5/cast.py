import os,re,urllib.request,urllib.error
from concurrent.futures import ThreadPoolExecutor
os.makedirs("out",exist_ok=True)
k,r=os.environ["AZURE_SPEECH_KEY"],os.environ["AZURE_SPEECH_REGION"]
T="""Benvenuti nella Skai-teks Academy. Il mio lavoro è trasformare i dati dei vostri sistemi di asset e manutenzione in numeri di cui fidarsi.
C'è una dashboard per i tecnici che usano MRI Evolution e Màximo, e i report in Power BI. Microsoft Fabric e Azure Data Factory estraggono i dati dai vostri asset.
Una bella dashboard su dati sbagliati resta sbagliata: sembra solo più convincente. Scegliete un argomento qui sotto, e iniziamo."""
ph=lambda w,p:f'<phoneme alphabet="ipa" ph="{p}">{w}</phoneme>'
def go(v):
    hd="Dragon" in v;multi="Multilingual" in v
    t=T.replace("MRI","Emerài" if hd else "\x01")
    if multi:
        for w in ["Microsoft Fabric","Azure Data Factory","dashboard","asset","Power BI","Evolution","Academy"]:t=t.replace(w,f'</lang><lang xml:lang="en-US">{w}</lang><lang xml:lang="it-IT">')
        t='<lang xml:lang="it-IT">'+t+'</lang>'
    elif not hd:
        t=t.replace("dashboard",ph("dashboard","ˈdɛʃbord")).replace("asset",ph("asset","ˈasset").replace("ˈasset","ˈɛsset"))
    t=t.replace("\x01",ph("MRI","ɛmɛˈrai") if not multi else "Emerài")
    b=f'<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="it-IT"><voice name="{v}">'+t.replace("\n",'<break time="350ms"/>' if not multi else '</lang><break time="350ms"/><lang xml:lang="it-IT">')+'</voice></speak>'
    b=re.sub(r'<lang xml:lang="it-IT">\s*</lang>','',b)
    for body in (b,re.sub(r'</?phoneme[^>]*>','',b).replace("MRI","Emerài")):
        try:
            d=urllib.request.urlopen(urllib.request.Request(f"https://{r}.tts.speech.microsoft.com/cognitiveservices/v1",data=body.encode(),headers={"Ocp-Apim-Subscription-Key":k,"User-Agent":"scaitechs","Content-Type":"application/ssml+xml","X-Microsoft-OutputFormat":"riff-24khz-16bit-mono-pcm"}),timeout=120).read()
            n=re.sub("[^A-Za-z]","_",v[6:]);open(f"out/{n}.wav","wb").write(d);return f"OK {n} {len(d)} {'phoneme' if body is b else 'plain'}"
        except urllib.error.HTTPError as e:err=f"ERR {v} {e.code} {e.read()[:150]}"
    return err
with ThreadPoolExecutor(4) as e:
    for x in e.map(go,["it-IT-Isabella:DragonHDLatestNeural","it-IT-IsabellaMultilingualNeural","it-IT-ElsaNeural","it-IT-FiammaNeural","it-IT-PalmiraNeural","it-IT-FabiolaNeural","it-IT-ImeldaNeural","it-IT-IrmaNeural"]):print(x)
