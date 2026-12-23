import subprocess,json,os,numpy as np
from scipy.io import wavfile
SR=48000; H=os.path.dirname(os.path.abspath(__file__))
def load(p,ch):
    r=subprocess.run(['ffmpeg','-v','error','-i',p,'-ac',str(ch),'-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout; return np.frombuffer(r,np.float32).reshape(-1,ch)
def lufs(x,d):
    f=d+'/t.wav'; wavfile.write(f,SR,(np.clip(x,-1,1)*32767).astype(np.int16)); o=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',f,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr; os.remove(f); return float(o.split('Summary:')[1].split('I:')[1].split('LUFS')[0])
SFX={'columns':'whoosh-medium-soft','flow':'whoosh-slow-soft','chapter':'whoosh-medium-soft','pitfall':'notification-error-soft','checks':'notification-success-soft','code':'keyboard-typing-steady-short','metric':'data-number-land','bars':'data-bar-grow','compare':'swipe-medium-soft','question':'pop-medium-in','steps':'tone-ding-mid','layers':'pop-small-in','grid':'pop-small-in','cycle':'digital-process-subtle'}
def mix(d,w,S,D):
    N=int(D*SR); v=np.zeros(N,np.float32); LEAD=.7
    from voice import track; v=track(w,[p[0] for p in w['parts']],d,N,LEAD)
    v*=10**((-16-lufs(v,d))/20); L=10**(-1.8/20); a=np.abs(v); h=a>L*.8; v[h]=np.sign(v[h])*(L*.8+L*.2*np.tanh((a[h]-L*.8)/(L*.2)))
    mu=load(H+'/audio/music.mp3',2); X=int(3*SR); bed=np.zeros((N,2),np.float32); p=0; f=np.linspace(0,1,X,dtype=np.float32)[:,None]; c=mu.copy(); c[:X]*=f; c[-X:]*=f[::-1]
    while p<N: k=min(len(c),N-p); bed[p:p+k]+=c[:k]; p+=len(c)-X
    bed*=10**((-16-14.3-lufs(mu,d))/20)
    st=480; e=np.sqrt(np.convolve(np.add.reduceat(v*v,np.arange(0,N,st))/st,np.ones(45)/45,'same')); g=np.where(e>10**(-42/20),1.,0.); g=np.convolve(g,np.ones(40)/40,'same'); gain=np.interp(np.arange(N),np.arange(len(g))*st,10**(-5*np.clip(g*1.4,0,1)/20)).astype(np.float32)
    n2=int(.3*SR); q=int(2.5*SR); gain[:n2]*=np.linspace(0,1,n2); gain[-q:]*=np.linspace(1,0,q)**1.5
    out=bed*gain[:,None]+v[:,None]; sy={x['id']:x['sync']['at'] for x in json.load(open(H+'/audio/sync_points.json'))}; last=-99; used=[]
    W=w['words']; ends=[t for _,t,_ in W]
    for s in S:
        n=SFX.get(s['type']); t=s['start']+.12
        if not n or t-last<11: continue
        x=load(f'{H}/audio/{n}.wav',2)*10**(-9.5/20); i=int((t+LEAD-sy.get(n,0))*SR); i=max(0,i); k=min(len(x),N-i); out[i:i+k]+=x[:k]; last=t; used.append([round(t,1),n])
    out*=10**(-1.3/20); K=10**(-2/20); a=np.abs(out); h=a>K*.85; out[h]=np.sign(out[h])*(K*.85+K*.15*np.tanh((a[h]-K*.85)/(K*.15)))   # voice and sound effect together never pass the ceiling
    wavfile.write(d+'/mix.wav',SR,(np.clip(out,-1,1)*32767).astype(np.int16)); json.dump(used,open(d+'/sfx.json','w'))
