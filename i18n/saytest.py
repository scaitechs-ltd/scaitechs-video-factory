"""Flavio (native Italian) listened to 101 clips on 26 Dec 2026. This makes the terms he marked wrong in several spellings with both voices and measures the sounds. Nothing is published. Author: Flavio Negri."""
import os,json,re,subprocess,urllib.request,urllib.error,time,librosa,torch
from concurrent.futures import ThreadPoolExecutor
from transformers import AutoProcessor,AutoModelForCTC
K,G=os.environ['AZURE_SPEECH_KEY'],os.environ['AZURE_SPEECH_REGION']; os.makedirs('out',exist_ok=True); H={'Ocp-Apim-Subscription-Key':K,'User-Agent':'scaitechs','Content-Type':'application/ssml+xml','X-Microsoft-OutputFormat':'riff-24khz-16bit-mono-pcm'}
S=lambda a:f'<sub alias="{a}">X</sub>'; I=lambda p,w:f'<phoneme alphabet="ipa" ph="{p}">{w}</phoneme>'; E=lambda w,l='en-GB':f'<lang xml:lang="{l}">{w}</lang>'
C={ # term: (sentence, target sounds, variants)
'DB2':('I codici esatti per {} sono nella guida.','dibidue',[S('di bi due')]),
'API':('Prima controllate la {} del sistema.','eipiai',[S('ei pi ai'),S('éi pi ài'),'A P I']),
'AWS':('Il contratto con {} scade a giugno.','avuesse',[S('a vu esse')]),
'Azure':('Su {} il servizio costa di meno.','aʒur',[S('àziur'),S('àzur'),S('asiùr'),I('ˈaʒur','Azure'),'Azure']),
'dashboard':('La {} mostra il numero di ordini.','daʃbɔrd',[S('dàsc-bord'),S('dashbord'),S('dèscbord'),I('ˈdaʃbɔrd','dashboard'),'dashboard']),
'asset':('Un elenco di tutti gli {} della sede.','asset',[S('àsset'),S('assèt'),'asset']),
'cutover':('Il fine settimana del {} è vicino.','katɔver',[S('cat over'),S('catòver'),S('cat-òver'),'cutover']),
'file':('Aprite il {} e controllate le date.','fail',[S('fàil'),S('fail'),'file']),
'Maximo Application Suite':('Oggi {} cambia il posto degli utenti.','maksimoapplikeʃonsuit',[S('Màximo Applichéscion Suìt'),S('Màximo Applichèiscion Suit'),E('Maximo Application Suite'),'Maximo Application Suite']),
'MRI Evolution':('Il cliente usa {} da due anni.','emaraievoluʃon',[S('em ar ai Evolùscion'),S('èm ar ài Evolùscion'),S('emme erre i Evolùscion'),S('emàrai Evolùscion'),E('M R I Evolution')]),
'Demo Estates':('La nostra azienda inventata, {}, ha diciotto siti.','demoesteits',[S('Dèmo Estéits'),E('Demo Estates'),'Demo Estates']),
'row stamp':('Cercate il {} nella tabella.','roustamp',[S('ròu stamp'),S('ròu stèmp'),E('row stamp'),'row stamp'])}
V={'donna':'it-IT-FiammaNeural','uomo':'it-IT-MarcelloMultilingualNeural'}; J=[(t,v,i) for t in C for v in V for i in range(len(C[t][2]))]
def syn(j):
    t,v,i=j; s,g,x=C[t]; f=f"out/say_{re.sub(r'[^A-Za-z0-9]','',t)}_{v}_{i}"; b=f'<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="it-IT"><voice name="{V[v]}"><prosody rate="-4%">{s.format(x[i])}</prosody></voice></speak>'
    for a in range(5):
        try: open(f+'.wav','wb').write(urllib.request.urlopen(urllib.request.Request(f'https://{G}.tts.speech.microsoft.com/cognitiveservices/v1',data=b.encode(),headers=H),timeout=90).read()); return j,f
        except urllib.error.HTTPError as e:
            if e.code==400: return j,None
            time.sleep(4*(a+1))
    return j,None
with ThreadPoolExecutor(5) as ex: Rz=list(ex.map(syn,J))
N='facebook/wav2vec2-lv-60-espeak-cv-ft'; P=AutoProcessor.from_pretrained(N); M=AutoModelForCTC.from_pretrained(N).eval()
z=lambda s:re.sub(r'[\sːˈˌ.‿]','',s).replace('ɹ','r').replace('ɾ','r').replace('ɡ','g').replace('ʊ','u').replace('ɪ','i')
def near(q,s):
    p=[0]*(len(s)+1); e=[]
    for i,a in enumerate(q,1):
        c=[i]
        for j,b in enumerate(s,1): c.append(min(p[j]+1,c[j-1]+1,p[j-1]+(a!=b)))
        p=c
    m=min(range(len(p)),key=lambda j:p[j]); return p[m],s[max(0,m-len(q)-1):m+1]
rows=[]
for (t,v,i),f in Rz:
    if not f: rows.append(dict(term=t,voice=v,n=i,refused=True)); continue
    y,_=librosa.load(f+'.wav',sr=16000)
    with torch.no_grad(): ph=z(P.batch_decode(M(P(y,sampling_rate=16000,return_tensors='pt').input_values).logits.argmax(-1))[0])
    d,h=near(z(C[t][1]),ph); subprocess.run(['ffmpeg','-v','error','-y','-i',f+'.wav','-b:a','56k',f+'.mp3']); os.remove(f+'.wav'); rows.append(dict(term=t,voice=v,n=i,variant=C[t][2][i],far=d,heard=h,file=os.path.basename(f)+'.mp3')); print(t,v,i,d,h,C[t][2][i],flush=True)
json.dump(rows,open('out/say.json','w'),ensure_ascii=False,indent=1)
