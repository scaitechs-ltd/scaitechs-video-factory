"""Mei's French welcome narration on Azure, one voice for the whole video. Six takes of every paragraph; the take that says the words and the English terms best is kept. Author: Flavio Negri."""
import os,json,re,time,wave,urllib.request,urllib.error,numpy as np
from xml.sax.saxutils import escape
K,G=os.environ['AZURE_SPEECH_KEY'],os.environ['AZURE_SPEECH_REGION']; H={'Ocp-Apim-Subscription-Key':K,'User-Agent':'scaitechs'}
B=f'https://{G}.tts.speech.microsoft.com/cognitiveservices'; SR=24000; os.makedirs('out',exist_ok=True)
T=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/text.json'))
SAY={'Sky-tex Academy':'Sky Tecks Academy','Maximo Application Suite':'Maximo Application Suite','SQL Server Integration Services':'sequel server Integration Services','SQL Server Reporting Services':'sequel server Reporting Services','SQL Server':'sequel server','SQL':'sequel',
'Microsoft Power BI':'Microsoft Power B I','Power BI':'Power B I','Microsoft Fabric':'Microsoft Fabric','Azure Data Factory':'Azure Data Factory','Snowflake':'Snowflake','dbt':'D B T','IBM DataStage':'I B M DataStage','Pentaho':'Pentaho','MRI Evolution':'M R I Evolution','Maximo':'Maximo','DB2':'D B two','Oracle':'Oracle',
'BIRT':'birt','Cognos':'Cognos','Copilot':'Copilot','CAFM':'CAF M','EAM':'E A M','ETL':'E T L','PDF':'P D F','data warehouse':'data warehouse','lakehouse':'lakehouse','data engineer':'data engineer','Data engineer':'Data engineer','Academy':'Academy'}
R=re.compile(r'(?<!\w)('+'|'.join(map(re.escape,sorted(SAY,key=len,reverse=True)))+r')(?!\w)')
ALT={'Power BI':'Power BI','Microsoft Power BI':'Microsoft Power BI','CAFM':'Caff M','EAM':'EAM','MRI Evolution':'MRI Evolution','BIRT':'Burt','DB2':'DB2','dbt':'DBT','IBM DataStage':'IBM Data Stage','Copilot':'Co-pilot'}
def body(t,alt=0):
    t=t.replace('7.6','7 point 6').replace('9.2','9 point 2'); o='';p=0
    for m in R.finditer(t): o+=escape(t[p:m.start()])+f'<lang xml:lang="en-GB">{escape(ALT.get(m[1],SAY[m[1]]) if alt else SAY[m[1]])}</lang>'; p=m.end()
    return o+escape(t[p:])
def doc(t,alt,temp):
    return f'<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xmlns:mstts="https://www.w3.org/2001/mstts" xml:lang="fr-FR"><voice name="fr-FR-Vivienne:DragonHDLatestNeural" parameters="temperature={temp}"><lang xml:lang="fr-FR">{body(t,alt)}</lang></voice></speak>'
def syn(d):
    for a in range(6):
        try: return urllib.request.urlopen(urllib.request.Request(B+'/v1',data=d.encode(),headers={**H,'Content-Type':'application/ssml+xml','X-Microsoft-OutputFormat':'raw-24khz-16bit-mono-pcm'}),timeout=180).read()
        except urllib.error.HTTPError as e:
            r=f'{e.code} {e.read().decode()[:200]}'
            if e.code==400: break
        except Exception as e: r=repr(e)
        time.sleep(5*(a+1))
    raise SystemExit(r)
def trim(x):
    h=240; e=np.sqrt((x[:len(x)//h*h].reshape(-1,h).astype(float)**2).mean(1)); q=np.where(e>60)[0]; return x[max(0,q[0]*h-480):min(len(x),(q[-1]+1)*h+1200)]

import sys,unicodedata,torch
from faster_whisper import WhisperModel
from huggingface_hub import hf_hub_download
from transformers import AutoModelForCTC
from scipy.signal import resample_poly
k=int(sys.argv[1]); P=T[k-1]; IPA={'Power BI':'paʊəbiːaɪ','CAFM':'kæfɛm','EAM':'iːeɪɛm','MRI Evolution':'ɛmɑːaɪiːvəluːʃən','Maximo':'mæksɪməʊ','BIRT':'bɜːt','DB2':'diːbiːtuː','dbt':'diːbiːtiː','ETL':'iːtiːɛl','SQL':'siːkwəl','Snowflake':'snəʊfleɪk','Copilot':'kəʊpaɪlət','Cognos':'kɒɡnɒs','Azure Data Factory':'æʒədeɪtəfæktəri','Fabric':'fæbrɪk','DataStage':'deɪtəsteɪdʒ','Pentaho':'pɛntəhəʊ','Oracle':'ɒrəkəl','data warehouse':'deɪtəweəhaʊs','lakehouse':'leɪkhaʊs','data engineer':'deɪtəɛndʒɪnɪə','Ada':'ada','Academy':'əkædəmi','Sky-tex':'skaɪtɛks'}
eq=str.maketrans({'ɹ':'r','ɾ':'r','ʁ':'r','ɡ':'g','ɐ':'a','ɑ':'a','æ':'a','ʌ':'a','ə':'e','ɜ':'e','ɛ':'e','ɪ':'i','ʊ':'u','ɔ':'o','ɒ':'o','ɚ':'e','ɝ':'e','ʒ':'ʃ'}); nz=lambda s:re.sub(r'[ːˈˌ\s.ˑ̃]','',s).translate(eq)
def best(q,s):
    p=[0]*(len(s)+1)
    for i,x in enumerate(q,1):
        c=[i]
        for j,y in enumerate(s,1): c.append(min(p[j]+1,c[j-1]+1,p[j-1]+(x!=y)))
        p=c
    return min(p)
def lev(a,b):
    p=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        c=[i]
        for j,y in enumerate(b,1): c.append(min(p[j]+1,c[j-1]+1,p[j-1]+(x!=y)))
        p=c
    return p[-1]
pl=lambda t:re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFD',t.lower()).encode('ascii','ignore').decode())
W=WhisperModel('large-v3-turbo',device='cpu',compute_type='int8',cpu_threads=4); N='facebook/wav2vec2-lv-60-espeak-cv-ft'; vo={i:c for c,i in json.load(open(hf_hub_download(N,'vocab.json'))).items()}; M=AutoModelForCTC.from_pretrained(N).eval()
def look(x,t):
    y=resample_poly(x.astype(np.float32)/32768,2,3).astype(np.float32); s,_=W.transcribe(y,language='fr',beam_size=5,condition_on_previous_text=False); tx=' '.join(g.text.strip() for g in s)
    z=torch.tensor((y-y.mean())/(y.std()+1e-6))[None]
    with torch.no_grad(): i=M(z).logits.argmax(-1)[0].tolist()
    ph=nz(''.join(vo[c] for n,c in enumerate(i) if (n==0 or c!=i[n-1]) and vo[c] not in('<pad>','<s>','</s>','|')))
    sc={w:round(1-best(nz(q),ph)/len(nz(q)),2) for w,q in IPA.items() if w in t}; e=lev(pl(t.replace('Sky-tex','Skytex')),pl(tx))/len(pl(t))
    return tx,sc,round(e,3)
keep=[]; rep=[]
for i,t in enumerate(P):
    c=[]
    for alt,temp in ((0,.4),(0,.7),(0,1.0),(1,.4),(1,.7),(1,1.0)):
        x=trim(np.frombuffer(syn(doc(t,alt,temp)),np.int16)); tx,sc,e=look(x,t); r=round(len(t)/(len(x)/SR),1); m=np.mean(list(sc.values())) if sc else 1; lo=min(sc.values()) if sc else 1
        c.append((float(1.2*m+.6*lo-3*e-(.04*max(0,r-16.5))),alt,temp,sc,e,r,tx,x))
    c.sort(key=lambda q:-q[0]); b=c[0]; print('RES',k,i+1,'score',round(b[0],2),'others',[round(q[0],2) for q in c[1:]],'variant',b[1],b[2],'err',b[4],'chars/s',b[5],b[3],'\n   ',b[6],flush=True); keep.append(b[7]); rep.append([k,i+1,*[q for q in b[1:7]]])
    for n,q in enumerate(c[1:3],2):
        w=wave.open(f'out/alt_p{k}_{i+1:02d}_take{n}.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(q[7].tobytes()); w.close(); print('   second choice' if n==2 else '   third choice',q[1],q[2],q[4],q[3],flush=True)
rms=lambda x:20*np.log10(np.sqrt((x[np.abs(x)>200].astype(float)**2).mean())/32768); y=[np.zeros(int(.3*SR),np.int16)]
for i,x in enumerate(keep):
    g=10**((-19-rms(x))/20); g=min(g,30000/np.abs(x.astype(float)).max()); y.append((x*g).round().astype(np.int16)); y.append(np.zeros(int((.8 if i+1<len(keep) else .3)*SR),np.int16))
y=np.concatenate(y); w=wave.open(f'out/Mei_FR_full_A_part{k}.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(y.tobytes()); w.close(); json.dump(rep,open(f'out/report_part{k}.json','w'),ensure_ascii=False,indent=1); print('part',k,round(len(y)/SR,1),'s')
