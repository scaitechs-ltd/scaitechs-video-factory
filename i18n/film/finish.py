"""Finishes one language film: voice and music mixed, captions, chapters, thumbnail and checks without AI. Nothing is published.
python3 finish.py KEY LANG WORDS.json VOICEDIR PICTURE.mp4 PICTURE.json MUSIC|- OUTDIR   Author: Flavio Negri, SCAITECHS LTD."""
import sys,os,json,re,subprocess,numpy as np
from scipy.io import wavfile
key,lang,WF,VD,PIC,PJ,MUS,OUT=sys.argv[1:9]; SR=48000; LEAD=.7; os.makedirs(OUT,exist_ok=True); W=json.load(open(WF,encoding='utf8')); P=json.load(open(PJ,encoding='utf8')); NAME=f'{key}_{lang}'
def sh(*a): r=subprocess.run(a,capture_output=True,text=True); return r.stdout+r.stderr
def load(p,ch): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac',str(ch),'-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,ch).copy()
def lufs(x):
    f=OUT+'/_t.wav'; wavfile.write(f,SR,(np.clip(x,-1,1)*32767).astype(np.int16)); o=sh('ffmpeg','-hide_banner','-nostats','-i',f,'-af','ebur128','-f','null','-'); os.remove(f); return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',o)[-1])
D=float(sh('ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',PIC).strip()); N=int(D*SR); v=np.zeros(N,np.float32); have={f:os.path.join(r,f) for r,_,F in os.walk(VD) for f in F}
for m,t0,_ in W['parts']: x=load(have[m],1)[:,0]; i=int((t0+LEAD)*SR); k=min(len(x),N-i); v[i:i+k]+=x[:k]
v*=10**((-16-lufs(v))/20); L=10**(-1.8/20); a=np.abs(v); h=a>L*.8; v[h]=np.sign(v[h])*(L*.8+L*.2*np.tanh((a[h]-L*.8)/(L*.2))); out=np.repeat(v[:,None],2,1)
if MUS!='-':   # same recipe as the English films: bed 14.3 LU under the voice, 5 dB lower while someone speaks
    mu=load(MUS,2); X=3*SR; bed=np.zeros((N,2),np.float32); p=0; f=np.linspace(0,1,X,dtype=np.float32)[:,None]; c=mu.copy(); c[:X]*=f; c[-X:]*=f[::-1]
    while p<N: k=min(len(c),N-p); bed[p:p+k]+=c[:k]; p+=len(c)-X
    bed*=10**((-16-14.3-lufs(mu))/20); st=480; e=np.sqrt(np.convolve(np.add.reduceat(v*v,np.arange(0,N,st))/st,np.ones(45)/45,'same')); g=np.convolve(np.where(e>10**(-42/20),1.,0.),np.ones(40)/40,'same')
    G=np.interp(np.arange(N),np.arange(len(g))*st,10**(-5*np.clip(g*1.4,0,1)/20)).astype(np.float32); n2=int(.3*SR); q=int(2.5*SR); G[:n2]*=np.linspace(0,1,n2); G[-q:]*=np.linspace(1,0,q)**1.5; out+=bed*G[:,None]
out*=10**((-14.6-lufs(out))/20); pk=np.abs(out).max(); C=10**(-1.3/20)
if pk>C: a=np.abs(out); h=a>C*.8; out[h]=np.sign(out[h])*(C*.8+C*.2*np.tanh((a[h]-C*.8)/(C*.2)))
wavfile.write(OUT+'/_m.wav',SR,(np.clip(out,-1,1)*32767).astype(np.int16)); film=f'{OUT}/{NAME}.mp4'
subprocess.run(['ffmpeg','-v','error','-y','-i',PIC,'-i',OUT+'/_m.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart','-metadata','artist=Flavio Negri','-metadata','title='+P['title'],'-metadata','copyright=SCAITECHS LTD','-metadata:s:a:0','language='+{'it':'ita','es':'spa','fr':'fra'}[lang],film],check=True); os.remove(OUT+'/_m.wav')
sh('ffmpeg','-v','error','-y','-ss','4.2','-i',film,'-frames:v','1','-q:v','3',f'{OUT}/{NAME}.jpg')
cues=[];cur=[]
def flush():
    global cur
    if cur: cues.append([cur[0][1]+LEAD,cur[-1][1]+LEAD,' '.join(x[0] for x in cur)]); cur=[]
for x in W['words']:
    if cur and (len(' '.join(y[0] for y in cur))+1+len(x[0])>80 or x[1]-cur[0][1]>6.5): flush()
    cur.append(x)
    if x[2]==2 or (x[2]==1 and len(' '.join(y[0] for y in cur))>44): flush()
flush(); ts=lambda t:f'{int(t//3600):02d}:{int(t//60)%60:02d}:{int(t%60):02d},{int(round(t%1*1000))%1000:03d}'; o=[]
for i,(a,b,t) in enumerate(cues):
    e=min(b+1.1,cues[i+1][0]-.04) if i+1<len(cues) else b+1.4; w=t.split()
    if len(t)>42 and len(w)>1: j=min(range(1,len(w)),key=lambda j:abs(len(' '.join(w[:j]))-len(' '.join(w[j:])))); t=' '.join(w[:j])+'\n'+' '.join(w[j:])
    o.append(f'{i+1}\n{ts(a)} --> {ts(max(e,a+.5))}\n{t}\n')
open(f'{OUT}/{NAME}.srt','w',encoding='utf-8').write('\n'.join(o))
log=sh('ffmpeg','-hide_banner','-i',film,'-vf','scale=480:-2,blackdetect=d=0.1:pix_th=0.04:pic_th=0.99,freezedetect=n=0.0006:d=1.5','-af','ebur128=peak=true,silencedetect=n=-50dB:d=1.5','-f','null','-'); s=log.split('Summary:')[-1]
q=dict(seconds=round(D,1),expected=round(W['dur']+.15+9+.7,1),loudness=float(re.search(r'I:\s+(-?[\d.]+)',s)[1]),peak=float(re.search(r'Peak:\s+(-?[\d.]+)',s)[1]),black=re.findall(r'black_start:([\d.]+)',log),frozen=[(a,b) for a,b in zip(re.findall(r'freeze_start: ([\d.]+)',log),re.findall(r'freeze_duration: ([\d.]+)',log)) if float(a)<W['dur']-1 and float(b)>2.6],silence=[x for x in re.findall(r'silence_start: ([\d.]+)',log) if float(x)<W['dur']],captions=len(cues),music=MUS!='-')
q['why']=[n for n,b in dict(length=abs(D-q['expected'])>3,loudness=not -15.5<=q['loudness']<=-13,peak=q['peak']>-.7,black=q['black'],frozen=q['frozen'],silence=q['silence']).items() if b]; q['pass']=not q['why']
json.dump(dict(P,key=key,lang=lang,automatic=q),open(f'{OUT}/{NAME}.result.json','w',encoding='utf8'),ensure_ascii=False,indent=1); print(NAME,q)
