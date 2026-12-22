"""Which voice and which method says English product names best inside each language. Measured, not guessed. Author: Flavio Negri."""
import os,json,re,subprocess,urllib.request,urllib.error,time,sys
from concurrent.futures import ThreadPoolExecutor
import say
K,G=os.environ['AZURE_SPEECH_KEY'],os.environ['AZURE_SPEECH_REGION']; os.makedirs('out',exist_ok=True)
TX={'it':"Un ordine di lavoro nasce in Maximo, e finisce in Power BI. Ma in mezzo? In mezzo c'è DB2, c'è ORACLE, c'è SQL SERVER, e qualche report in BIRT che nessuno apre più! Con MRI Evolution cambia tutto: il CAFM, la API, perfino il workflow. Nella SCAITECHS Academy lo vediamo passo per passo. Pronti? Allora partiamo da IBM Maximo e arriviamo a Maximo Application Suite, su OpenShift.",
'es':"Una orden de trabajo nace en Maximo y termina en Power BI. ¿Y en medio? En medio está DB2, está ORACLE, está SQL SERVER, ¡y algún informe en BIRT que ya nadie abre! Con MRI Evolution cambia todo: el CAFM, la API, incluso el workflow. En la SCAITECHS Academy lo vemos paso a paso. ¿Preparados? Pues empezamos en IBM Maximo y llegamos a Maximo Application Suite, sobre OpenShift.",
'fr':"Un bon de travail naît dans Maximo et finit dans Power BI. Et entre les deux ? Entre les deux, il y a DB2, il y a ORACLE, il y a SQL SERVER, et quelques rapports BIRT que plus personne n'ouvre ! Avec MRI Evolution, tout change : le CAFM, la API, même le workflow. Dans la SCAITECHS Academy, nous le voyons pas à pas. Prêts ? Alors partons de IBM Maximo pour arriver à Maximo Application Suite, sur OpenShift."}
V={'it':['it-IT-FiammaNeural','it-IT-IsabellaMultilingualNeural','it-IT-MarcelloMultilingualNeural','it-IT-GiuseppeMultilingualNeural','it-IT-AlessioMultilingualNeural','it-IT-IsabellaNeural'],
'es':['es-ES-AbrilNeural','es-ES-ArnauNeural','es-ES-XimenaMultilingualNeural','es-ES-ArabellaMultilingualNeural','es-ES-IsidoraMultilingualNeural','es-ES-TristanMultilingualNeural'],
'fr':['fr-FR-BrigitteNeural','fr-FR-HenriNeural','fr-FR-VivienneMultilingualNeural','fr-FR-RemyMultilingualNeural','fr-FR-LucienMultilingualNeural']}
H={'Ocp-Apim-Subscription-Key':K,'User-Agent':'scaitechs'}
have={v['ShortName'] for v in json.load(urllib.request.urlopen(urllib.request.Request(f'https://{G}.tts.speech.microsoft.com/cognitiveservices/voices/list',headers=H)))}
jobs=[]
for l in V:
    for v in V[l]:
        if v not in have: print('not offered',v); continue
        for m in (['lang','plain'] if 'Multi' in v else ['sub','ipa','plain']): jobs.append((l,v,m))
n=0
def syn(j):
    l,v,m=j; b=say.doc(TX[l],l,v,m); f=f"out/{v}_{m}.wav"
    for a in range(5):
        try:
            open(f,'wb').write(urllib.request.urlopen(urllib.request.Request(f'https://{G}.tts.speech.microsoft.com/cognitiveservices/v1',data=b.encode(),headers={**H,'Content-Type':'application/ssml+xml','X-Microsoft-OutputFormat':'riff-24khz-16bit-mono-pcm'}),timeout=90).read()); return j,f,len(b)
        except urllib.error.HTTPError as e:
            if e.code==400: return j,None,'400 '+e.read().decode()[:200]
            time.sleep(4*(a+1))
    return j,None,'failed'
with ThreadPoolExecutor(6) as ex: R=list(ex.map(syn,jobs))
print('characters sent',sum(x[2] for x in R if x[1])); [print('ERR',x) for x in R if not x[1]]
import torch,numpy as np,soundfile as sf,librosa
from transformers import AutoProcessor,AutoModelForCTC
from faster_whisper import WhisperModel
P=AutoProcessor.from_pretrained('facebook/wav2vec2-lv-60-espeak-cv-ft'); M=AutoModelForCTC.from_pretrained('facebook/wav2vec2-lv-60-espeak-cv-ft').eval()
WM=WhisperModel('large-v3-turbo',device='cpu',compute_type='int8',cpu_threads=4)
eq=str.maketrans({'ɹ':'r','ɾ':'r','ʁ':'r','ɡ':'g','ɐ':'a','ɑ':'a','æ':'a','ʌ':'a','ə':'e','ɜ':'e','ɛ':'e','ɪ':'i','ʊ':'u','ɔ':'o','ɒ':'o','ɚ':'e','ɝ':'e','ʒ':'ʃ'})
nz=lambda s:re.sub(r'[ːˈˌ\s.ˑ̃]','',s).translate(eq)
def best(q,s): # cost of the best matching stretch
    prev=[0]*(len(s)+1)
    for i,a in enumerate(q,1):
        cur=[i]
        for j,b in enumerate(s,1): cur.append(min(prev[j]+1,cur[j-1]+1,prev[j-1]+(a!=b)))
        prev=cur
    return min(prev)
Q=[k for k in say.T if k in TX['it'] or k in('API','workflow')]
rows=[]
for (l,v,m),f,_ in R:
    if not f: continue
    y,sr=librosa.load(f,sr=16000); ph=''
    for i in range(0,len(y),16000*14):
        with torch.no_grad(): z=M(P(y[i:i+16000*15],sampling_rate=16000,return_tensors='pt').input_values).logits
        ph+=P.batch_decode(z.argmax(-1))[0]
    s=nz(ph); sc={k:round(1-best(nz(say.T[k][0]),s)/len(nz(say.T[k][0])),2) for k in Q}
    seg,_=WM.transcribe(y.astype(np.float32),language=l); tx=' '.join(x.text.strip() for x in seg)
    f0,_,_=librosa.pyin(y,fmin=70,fmax=450,sr=16000); f0=f0[~np.isnan(f0)]; st=12*np.log2(f0/np.median(f0))
    heard=[k for k in Q if re.sub(r'\W','',k).lower() in re.sub(r'\W','',tx).lower()]
    r=dict(lang=l,voice=v,mode=m,terms=round(float(np.mean(list(sc.values()))),3),heard=f'{len(heard)}/{len(Q)}',melody=round(float(np.std(st)),2),wpm=round(len(TX[l].split())/(len(y)/16000/60)),low={k:x for k,x in sc.items() if x<.7},text=tx); rows.append(r); print(json.dumps({k:r[k] for k in r if k!='text'},ensure_ascii=False),flush=True)
json.dump(rows,open('out/voices.json','w'),ensure_ascii=False,indent=1)
