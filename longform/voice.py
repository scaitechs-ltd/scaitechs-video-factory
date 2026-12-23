"""The spoken track of one episode, with corrected sentences cut or replaced. Shared by the mixer and the reviewer."""
import subprocess,os,numpy as np
SR=48000
def load(p,ch=1):
    r=subprocess.run(['ffmpeg','-v','error','-i',p,'-ac',str(ch),'-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout; return np.frombuffer(r,np.float32).reshape(-1,ch)
def level(x): e=np.sqrt(np.add.reduceat(x*x,np.arange(0,len(x),2400))/2400); e=e[e>.01]; return float(np.sqrt(np.mean(e*e))) if len(e) else 1.
def trim(x):
    e=np.sqrt(np.add.reduceat(x*x,np.arange(0,len(x),480))/480); k=np.where(e>.003)[0]; a=max(0,k[0]*480-960); b=min(len(x),(k[-1]+1)*480+1920); return x[a:b],a/SR
def edit(x,e,d):
    p,a,b,clip,pre,post=e[:6]; i,j=int(a*SR),int(b*SR); mid=[]
    if e[6:]==['soft']:   # cutline.py: whole samples and 5 ms of fade on both sides, so that the joint cannot click
        i,j=round(a*SR),round(b*SR); f=np.linspace(1,0,240,dtype=np.float32); x=x.copy(); x[i-240:i]*=f; x[j:j+240]*=f[::-1]
    if clip: c,_=trim(load(f'{d}/patch/{clip}')[:,0]); mid=[np.zeros(int(pre*SR),np.float32),c*(level(x)/level(c)),np.zeros(int(post*SR),np.float32)]
    return np.concatenate([x[:i]]+mid+[x[j:]])
def part(w,n,path,d):
    x=load(path)[:,0]
    for e in w.get('edits',[]):
        if e[0]==n: x=edit(x,e,d)
    return x
def track(w,paths,d,N,lead=.7):
    v=np.zeros(N,np.float32)
    for n,(m,t0,_) in enumerate(w['parts']):
        x=part(w,n,paths[n],d); i=int((t0+lead)*SR); k=min(len(x),N-i); v[i:i+k]+=x[:k]
    return v
