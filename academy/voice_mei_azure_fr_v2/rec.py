"""Mei's French welcome narration on Azure, one voice for the whole video. Two versions of the same voice are recorded and compared. Author: Flavio Negri."""
import os,json,re,time,wave,urllib.request,urllib.error,numpy as np
from xml.sax.saxutils import escape
K,G=os.environ['AZURE_SPEECH_KEY'],os.environ['AZURE_SPEECH_REGION']; H={'Ocp-Apim-Subscription-Key':K,'User-Agent':'scaitechs'}
B=f'https://{G}.tts.speech.microsoft.com/cognitiveservices'; SR=24000; os.makedirs('out',exist_ok=True)
T=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/text.json'))
SAY={'Sky-tex Academy':'Sky Tecks Academy','Maximo Application Suite':'Maximo Application Suite','SQL Server Integration Services':'sequel server Integration Services','SQL Server Reporting Services':'sequel server Reporting Services','SQL Server':'sequel server','SQL':'sequel',
'Microsoft Power BI':'Microsoft Power B I','Power BI':'Power B I','Microsoft Fabric':'Microsoft Fabric','Azure Data Factory':'Azure Data Factory','Snowflake':'Snowflake','dbt':'D B T','IBM DataStage':'I B M DataStage','Pentaho':'Pentaho','MRI Evolution':'M R I Evolution','Maximo':'Maximo','DB2':'D B two','Oracle':'Oracle',
'BIRT':'birt','Cognos':'Cognos','Copilot':'Copilot','CAFM':'CAF M','EAM':'E A M','ETL':'E T L','PDF':'P D F','data warehouse':'data warehouse','lakehouse':'lakehouse','data engineer':'data engineer','Data engineer':'Data engineer','Academy':'Academy'}
R=re.compile(r'(?<!\w)('+'|'.join(map(re.escape,sorted(SAY,key=len,reverse=True)))+r')(?!\w)')
def body(t):
    t=t.replace('7.6','7 point 6').replace('9.2','9 point 2'); o='';p=0
    for m in R.finditer(t): o+=escape(t[p:m.start()])+f'<lang xml:lang="en-GB">{escape(SAY[m[1]])}</lang>'; p=m.end()
    return o+escape(t[p:])
def doc(t,v,hd):
    x=body(t); x=x if hd else f'<prosody rate="-4%">{x}</prosody>'
    return f'<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xmlns:mstts="https://www.w3.org/2001/mstts" xml:lang="fr-FR"><voice name="{v}"><lang xml:lang="fr-FR">{x}</lang></voice></speak>'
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
have={v['ShortName'] for v in json.load(urllib.request.urlopen(urllib.request.Request(B+'/voices/list',headers=H)))}
V={'ML':('fr-FR-VivienneMultilingualNeural',0),'HD':('fr-FR-Vivienne:DragonHDLatestNeural',1)}; L=[]
for n,(v,hd) in V.items():
    if v not in have: print('not offered',v); L.append([n,v,'not offered']); continue
    for k,P in enumerate(T,1):
        y=[np.zeros(int(.3*SR),np.int16)]
        for i,t in enumerate(P):
            y.append(trim(np.frombuffer(syn(doc(t,v,hd)),np.int16)))
            if i+1<len(P): y.append(np.zeros(int(.8*SR),np.int16))
        y.append(np.zeros(int(.3*SR),np.int16)); y=np.concatenate(y); f=f'out/Mei_FR_{n}_A_part{k}.wav'
        w=wave.open(f,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(y.tobytes()); w.close(); print(f,round(len(y)/SR,1),'s',flush=True); L.append([n,v,k,round(len(y)/SR,1)])
json.dump(L,open('out/log.json','w'),indent=1)
