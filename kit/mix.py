"""sound and subtitles of one compiled video: mix(name) -> work/NAME.wav + out/NAME.srt"""
import json,subprocess,os,sys,glob,functools
import numpy as np
from scipy.io import wavfile
H=os.path.dirname(os.path.abspath(__file__)); W=os.path.dirname(H); SR=48000
SY={x['id']:x['sync']['at'] for x in json.load(open(f'{W}/open/sound_effects/sync_points.json'))}
@functools.lru_cache(12)
def load(p,ch=1):
    r=subprocess.run(['ffmpeg','-v','error','-i',p,'-ac',str(ch),'-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout
    return np.frombuffer(r,np.float32).reshape(-1,ch).astype(np.float64)
def loud(x):
    wavfile.write(f'/tmp/l{os.getpid()}.wav',SR,(np.clip(x,-1,1)*32767).astype(np.int16)); o=subprocess.run(['ffmpeg','-hide_banner','-i',f'/tmp/l{os.getpid()}.wav','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr.split('Integrated loudness:')[1]
    return float(o.split('I:')[1].split('LUFS')[0]),float(o.split('Peak:')[1].split('dBFS')[0])
def cues(d):
    """soft effects at the moments that matter, never closer than 0.55 s"""
    F=[];S=d['scenes']
    for i,s in enumerate(S):
        if i: F.append((1,'whoosh-slow-soft' if s.get('media') or s['type']=='title' else 'whoosh-medium-soft',s['s']+.12,-9))
        ty=s['type']
        if i==0: F.append((0,'notification-error-soft',s.get('ask_t') or (s['s']+1.25 if ty=='stamp' else s.get('t2') or max(.9,min([x for x in tm(s) if x>.6] or [1.2]))),-9))
        if isinstance(s.get('stamp'),dict) and s['stamp'].get('t'): F.append((2,'notification-success-soft' if s['stamp'].get('tone')=='good' else 'pop-large-bubble',s['stamp']['t'],-9))
        if ty=='toggles':
            for r in s['rows']: F.append((3,'click-toggle-on-soft',r['t']+.1,-8))
        elif ty in ('checklist','steps','lanes','grid','buckets','tree','layers','phone'):
            for r in s.get('rows') or s.get('cells') or s.get('items'): F.append((3,'notification-error-soft' if r.get('tone')=='bad' and ty in('checklist','lanes') else 'pop-small-in',r['t'],-13))
        elif ty in('bars','columns'):
            for r in s.get('rows') or s.get('cols'): F.append((3,'data-bar-grow',r['t'],-12))
        elif ty=='counter' and i: F.append((2,'data-number-land',s.get('t2',s['t']+1.2),-9))
        elif ty=='diagram':
            for e in s.get('events',[]):
                if e.get('state') in('bad','good'): F.append((3,'pop-medium-in' if e['state']=='good' else 'pop-large-bubble',e['t'],-11))
        elif ty=='code':
            F.append((3,'keyboard-typing-steady-short',s.get('t',s['s']+.4),-14)); F+= [(2,'notification-success-soft' if v.get('tone')=='good' else 'pop-large-bubble',v['t'],-10) for v in s.get('verdicts',[])]
        elif ty in('person','duo'):
            for e in (s.get('moods') or [])+(s.get('moods_a') or [])+(s.get('moods_b') or []): F.append((2,'notification-success-soft' if e.get('mood') in('idea','relieved','happy') else 'pop-large-bubble',e['t'],-11))
            for e in s.get('bubbles') or []: F.append((3,'pop-medium-in',e['t'],-12))
            if s.get('sign'): F.append((1,'notification-error-soft',s['sign']['t'],-10))
        elif ty=='end': F.append((0,'sting-minimal-short',s['s']+.45,-7))
        elif ty=='table': F+= [(3,'pop-medium-in',m['t'],-12) for m in s.get('marks',[])]
    keep=[]
    for f in sorted(F,key=lambda f:f[0]):
        if all(abs(f[2]-k[2])>=.55 for k in keep): keep.append(f)
    return keep
def tm(o):
    if isinstance(o,dict):
        for k,v in o.items():
            if k in('t','t2') and isinstance(v,(int,float)): yield v
            elif isinstance(v,(dict,list)): yield from tm(v)
    elif isinstance(o,list):
        for v in o: yield from tm(v)
def mix(name):
    d=json.load(open(f'{H}/timed/{name}.json')); assert d['real'],'no recording yet'; key=name.rsplit('_',1)[0]; N=int(d['dur']*SR); v=np.zeros(N); warn=[]
    C=d['cuts']; same=lambda p,q:p['part']==q['part'] and abs(p['b']-q['a'])<.004 and abs(p['at']+p['b']-p['a']-q['at'])<.004   # spoken without a pause: one piece
    for i,c in enumerate(C):
        j0=i>0 and same(C[i-1],c); j1=i+1<len(C) and same(c,C[i+1])
        x=load(glob.glob(f'{W}/a4/{key}/*part{c["part"]}.mp3')[0])[int(c['a']*SR):int(c['b']*SR),0].copy(); f=int(.025*SR)
        for z,ed in((x[:f],'start'),(x[-f:],'end')):
            if not (j0 if ed=='start' else j1) and np.sqrt((z**2).mean())>.02: warn.append(f'{ed} of sentence at {c["at"]} s is cut in sound')
        x[:f]*=1 if j0 else np.linspace(0,1,f);x[-f:]*=1 if j1 else np.linspace(1,0,f); i=int(c['at']*SR); x=x[:N-i]; v[i:i+len(x)]+=x
    v*=10**((-15.5-loud(v[:,None])[0])/20)
    mu=load(f'{W}/m/audiodollar.mp3',2)
    if len(mu)<N:                       # loop with a 2 s crossfade
        x=2*SR; r=np.linspace(0,1,x)[:,None]; m=mu
        while len(m)<N: m=np.vstack([m[:-x],m[-x:]*(1-r)+mu[:x]*r,mu[x:]])
        mu=m
    mu=mu[:N]*10**((-15.5-15+12.8)/20)
    env=np.convolve(np.abs(v),np.ones(4800)/4800,'same')>10**(-42/20) if N<SR*70 else (np.sqrt(np.add.reduceat(v**2,np.arange(0,N,480))/480)>10**(-42/20)).repeat(480)[:N]
    k=int(.35*SR); cs=np.cumsum(np.r_[np.zeros(k),env.astype(float),np.zeros(k)]); du=(cs[k:]-cs[:-k])[k//2:k//2+N]/k
    g=10**(-6.5*np.clip(du*1.6,0,1)/20); fd=np.ones(N); a=int(.25*SR); fd[:a]=np.linspace(0,1,a); a=int(1.6*SR); fd[-a:]=np.linspace(1,0,a)**1.5
    m=mu*(g*fd)[:,None]+v[:,None]
    for _,n,t,db in cues(d):
        x=load(f'{W}/open/sound_effects/{n}.wav',2)*10**(db/20); i=max(0,int((t-SY.get(n,.1))*SR)); L=min(len(x),N-i)
        if L>0: m[i:i+L]+=x[:L]
    # to -14 LUFS with a soft limiter at -1.6 dB
    m*=10**((-14-loud(m)[0])/20); lim=10**(-1.8/20); pk=np.abs(m).max(1); w=240
    red=np.minimum(1,lim/np.maximum(pk,1e-9))
    from scipy.ndimage import minimum_filter1d,uniform_filter1d
    m*=uniform_filter1d(minimum_filter1d(red,2*w+1),w)[:,None]
    I,P=loud(m); wavfile.write(f'{H}/work/{name}.wav',SR,(np.clip(m,-1,1)*32767).astype(np.int16))
    ts=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t//60%60,t%60,round(t%1*1000)%1000); o=[];n=0
    for a,b,x in d['caps']:             # subtitles: at most about 84 characters each
        x=x.replace('Sky Tecks','SCAITECHS').replace('CAF-M','CAFM'); W_=x.split(); g_=[[]]
        for q in W_:
            if len(' '.join(g_[-1]+[q]))>84: g_.append([])
            g_[-1].append(q)
        L=len(x);p=0
        for z in g_:
            z=' '.join(z); n+=1; s=a+(b-a)*p/L; p+=len(z)+1; e=a+(b-a)*min(1,p/L)
            if len(z)>42: h=min([i for i,c in enumerate(z) if c==' '],key=lambda i:abs(i-len(z)/2)); z=z[:h]+'\n'+z[h+1:]
            o.append(f'{n}\n{ts(s)} --> {ts(e)}\n{z}\n')
    open(f'{H}/out/{name}.srt','w').write('\n'.join(o)); return I,P,warn
if __name__=='__main__':
    os.makedirs(f'{H}/work',exist_ok=True);os.makedirs(f'{H}/out',exist_ok=True)
    for n in sys.argv[1:]: print(n,*mix(n))
