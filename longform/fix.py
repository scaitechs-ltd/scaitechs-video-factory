"""Correct wrong sentences in a recording.  ep/KEY/fixes.json: [{"sentence":"first words of the wrong sentence","until":"optional: first words to keep again","say":"corrected sentence; leave out to cut","why":"..."}]
python3 fix.py want KEY...   lists the sentences to record (patches.json)      python3 fix.py apply KEY   applies cuts and recorded sentences"""
import sys,json,os,re,glob,hashlib,shutil,numpy as np
from build import nz,EP,REPO
from voice import load,part,trim,SR
def spec(k,f):
    s=open(sorted(glob.glob(f'{REPO}/episodes/{k}/v4/ssml/*_part1.ssml'))[0]).read(); vs=re.findall(r'<voice name="([^"]+)"',s); v=f.get('voice') or next(x for x in vs if 'Thomas' not in x)
    if f.get('voice')=='challenger': v='en-GB-ThomasNeural'
    ra=re.search(r'<voice name="%s">.*?<prosody rate="([^"]+)"'%re.escape(v),s,re.S) or re.search(r'<prosody rate="([^"]+)"',s); ra=ra[1] if ra else '0%'
    x=f'<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xmlns:mstts="http://www.w3.org/2001/mstts" xml:lang="en-GB"><voice name="{v}"><p><prosody rate="{ra}">{f["say"]}</prosody></p></voice></speak>'; return x,hashlib.sha1((k+x).encode()).hexdigest()[:12]
def fixes(k): p=f'{EP}/{k}/fixes.json'; return json.load(open(p)) if os.path.exists(p) else []
def want(ks):
    o=[]
    for k in ks:
        for f in fixes(k):
            if f.get('say'):
                x,h=spec(k,f)
                if not os.path.exists(f'{EP}/{k}/patch/{h}.mp3'): o.append(dict(key=k,id=h,ssml=x))
    json.dump(o,open(f'{EP}/../patches.json','w'),indent=0,ensure_ascii=False); print(len(o),'sentences to record,',sum(len(x['ssml']) for x in o),'characters')
def apply(k):
    from timing import words
    d=f'{EP}/{k}'; o=d+'/words0.json'
    if not os.path.exists(o): shutil.copy(d+'/words.json',o)
    w=json.load(open(o)); w.setdefault('edits',[]); paths=[p[0] for p in w['parts']]
    for f in fixes(k):
        W=w['words']; q=nz(f['sentence']); m=lambda i,q:sum([nz(x[0]) for x in W[i:i+len(q)]],[])[:len(q)]==q
        c=[i for i in range(len(W)) if m(i,q) and (i==0 or W[i-1][2]>=1)]
        if len(c)==0: print(f'{k}: already changed in the new recording, skipped: {f["sentence"]!r}'); continue
        if len(c)!=1: sys.exit(f'{k}: found {len(c)} times: {f["sentence"]!r}')
        i=c[0]; j=next(j for j in range(i,len(W)) if W[j][2]==2)+1
        for _ in range(f.get('sentences',1)-1): j=next(n for n in range(j,len(W)) if W[n][2]==2)+1
        if f.get('words'): j=i+f['words']
        if f.get('until'): u=nz(f['until']); j=next((n for n in range(i+1,min(len(W),i+60)) if m(n,u)),None)
        if f.get('until') and j is None: print(f'{k}: already changed, skipped'); continue
        if f.get('insert'): j=i   # nothing is taken out: the recorded sentence goes in before this one
        p=next(n for n,(_,t0,D) in enumerate(w['parts']) if t0<=W[i][1]<t0+D); _,t0,D=w['parts'][p]; x=part(w,p,paths[p],d); e=np.sqrt(np.add.reduceat(x*x,np.arange(0,len(x),240))/240)
        def quiet(t):
            c=int((t-t0)*200); lo=max(0,c-160); s=e[lo:c+14]<.004; best=(0,lo);a=None
            for n,v in enumerate(list(s)+[False]):
                if v and a is None: a=n
                if not v and a is not None:
                    if n-a>best[0]: best=(n-a,lo+a)
                    a=None
            return (best[1]+best[0]/2)/200,best[0]/200
        a,sa=quiet(W[i][1])
        if j<len(W) and W[j][1]<t0+D: b,sb=quiet(W[j][1])
        else: b,sb=len(x)/SR,.7
        old=' '.join(y[0] for y in W[i:j])
        if min(sa,sb)<.1: sys.exit(f'{k}: no pause to cut on ({sa:.2f}/{sb:.2f} s): {old!r}')
        nw=[];L=0;clip=None;pre=min(sa/2,.35);post=min(sb/2,.35)
        if f.get('say'):
            x_,h=spec(k,f); clip=h+'.mp3'; c=f'{d}/patch/{clip}'
            if not os.path.exists(c): sys.exit(f'{k}: not recorded yet: {f["say"]!r}')
            open('/tmp/p.ssml','w').write(x_); y,cut=trim(load(c)[:,0]); cw,_=words(c,'/tmp/p.ssml'); L=pre+len(y)/SR+post; nw=[[s,round(t0+a+pre+max(0,t-cut),2),v] for s,t,v in cw]; nw[-1][2]=2
        dl=L-(b-a); w['words']=W[:i]+nw+[[s,round(t+dl,2),v] for s,t,v in W[j:]]; w['parts']=[[m,s+(dl if n>p else 0),D_+(dl if n==p else 0)] for n,(m,s,D_) in enumerate(w['parts'])]; w['dur']=round(w['dur']+dl,2); w['edits'].append([p,round(a,3),round(b,3),clip,round(pre,3),round(post,3)])
        print(f'{k} {W[i][1]:.0f}s OUT: {old}\n      IN: {f.get("say","(cut)")}')
    json.dump(w,open(d+'/words.json','w')); o=[];ln=[]
    for c,t,v in w['words']:
        if not ln: s=t
        ln.append(c)
        if v==2: o.append(f'[{s:7.2f}] '+' '.join(ln)); ln=[]
    open(d+'/script.txt','w').write('\n'.join(o)+f"\n[{w['dur']:7.2f}] (end of recording)\n")
if __name__=='__main__': want(sys.argv[2:]) if sys.argv[1]=='want' else apply(sys.argv[2])
