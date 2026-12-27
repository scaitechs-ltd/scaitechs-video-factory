"""word timing of every recorded sentence -> words/KEY.json"""
import sys,os,re,json,glob,subprocess,time
import numpy as np
from pocketsphinx import Decoder
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import kit
W=kit.W
DEC=Decoder(samprate=16000,beam=1e-80,wbeam=1e-60,pbeam=1e-80,loglevel='FATAL')
LET=dict(zip('abcdefghijklmnopqrstuvwxyz','AH0,B IY,S IY,D IY,IY,EH F,JH IY,EY CH,AY,JH EY,K EY,EH L,EH M,EH N,OW,P IY,K Y UW,AA R,EH S,T IY,Y UW,V IY,D AH B AH L Y UW,EH K S,W AY,Z IY'.split(','))); LET['a']='EY'
LP={'a':'AE','b':'B','c':'K','d':'D','e':'EH','f':'F','g':'G','h':'HH','i':'IH','j':'JH','k':'K','l':'L','m':'M','n':'N','o':'AA','p':'P','q':'K','r':'R','s':'S','t':'T','u':'AH','v':'V','w':'W','x':'K S','y':'IY','z':'Z'}
DI={'th':'TH','sh':'SH','ch':'CH','ph':'F','oo':'UW','ee':'IY','ea':'IY','ou':'AW','ow':'OW','ai':'EY','ay':'EY','ck':'K','ng':'NG','qu':'K W','oa':'OW','igh':'AY','tion':'SH AH N','er':'ER','or':'AO R','ar':'AA R','ur':'ER'}
def g2p(w):
    if len(w)==1: return LET[w]
    o=[];i=0
    while i<len(w):
        for n in (4,3,2):
            if w[i:i+n] in DI: o.append(DI[w[i:i+n]]); i+=n; break
        else:
            if not(i and w[i]==w[i-1]) and not(i==len(w)-1 and w[i]=='e' and i>2): o.append(LP.get(w[i],'AH'))
            i+=1
    return ' '.join(o)
from functools import lru_cache
ONES='zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split(); TENS='x x twenty thirty forty fifty sixty seventy eighty ninety'.split()
def say(n):
    if n<20: return ONES[n]
    if n<100: return TENS[n//10]+('' if n%10==0 else ' '+ONES[n%10])
    if n<1000: return ONES[n//100]+' hundred'+('' if n%100==0 else ' and '+say(n%100))
    return say(n//1000)+' thousand'+('' if n%1000==0 else ' '+say(n%1000)) if n<10**6 else 'million'
added=set(); ALIAS={'SAP':'s ay p','DB2':'d b two','ORACLE':'oracle','SQL':'sequel','CAFM':'caf m','SCAITECHS':'sky tecks','SFG20':'s f g twenty','PM':'p m','PMs':'p ems','PPM':'p p m','PPMs':'p p ems','IOPS':'eye ops','PLSQL':'p l sequel','SLA':'s l a','SLAs':'s l ays','API':'a p i','APIs':'a p eyes','KPI':'k p i','KPIs':'k p eyes','IBM':'i b m','MRI':'m r i','AWS':'a w s'}
def toks(w):
    """spoken tokens of one written word"""
    w=ALIAS.get(re.sub(r'[^A-Za-z0-9]','',w),w).replace('’',"'").replace('%',' percent').replace('&',' and '); w=re.sub(r'(\d),(\d{3})',r'\1\2',w)
    w=re.sub(r'(\d)\.(\d)',r'\1 point \2',w); w=re.sub(r'\d+',lambda m:' '+(say(int(m[0])) if len(m[0])<8 else 'number')+' ',w).lower()
    out=[]
    for t in re.findall(r"[a-z']+",w):
        t=t.strip("'")
        if not t: continue
        if DEC.lookup_word(t) is None and t not in added: DEC.add_word(t,g2p(re.sub(r"[^a-z]",'',t)) or 'AH',False); added.add(t)
        out.append(t)
    return out
def pcm(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout,np.int16)
def align(x,words):
    T=[toks(w) for w in words]; flat=[t for q in T for t in q]
    DEC.set_align_text(' '.join(flat)); DEC.start_utt(); DEC.process_raw(x.tobytes(),full_utt=True); DEC.end_utt()
    s=[(q.start_frame/100,(q.end_frame+1)/100) for q in (DEC.seg() or []) if q.word[0] not in '<[+']
    if len(s)!=len(flat): return None
    o=[];i=0
    for q in T:
        if q: o.append((s[i][0],s[i+len(q)-1][1])); i+=len(q)
        else: o.append(None)
    for j in range(len(o)):
        if o[j] is None: z=o[j-1][1] if j else 0; o[j]=(z,z+.05)
    return o
def quiet(x,win=.02):
    n=int(16000*win); e=np.sqrt((x[:len(x)//n*n].reshape(-1,n).astype(float)**2).mean(1)); return e<max(60,np.percentile(e,90)*.02)
def full(key,p):
    """every spoken sentence of a part in order, the second voice included (id None)"""
    import html
    if p>90 or key.startswith('nw_') and os.path.exists(f'{kit.H}/script/{key}.txt'): return [(i,kit.words(x)) for i,_,x,_,q in kit.sentences(key) if q==p]
    s=open(glob.glob(f'{kit.EP}/{key}/v4/ssml/*part{p}.ssml')[0],encoding='utf-8').read(); ids=iter([(i,x) for i,_,x,_,q in kit.sentences(key) if q==p]); o=[];n=0
    # same splitting as kit.sentences, plus any text outside <prosody>; spoken forms (alias) are used for the timing
    for v,body in re.findall(r'<voice name="([^"]+)">(.*?)</voice>',s,re.S):
        for pro,para,other in re.findall(r'(<prosody[^>]*>)(.*?)</prosody>|<(?:p|s)>((?!\s*<prosody)(?:(?!</(?:p|s)>).)*)</(?:p|s)>',body,re.S):
            if not pro:
                t=html.unescape(re.sub(r'<[^>]+>',' ',other)).strip()
                if t: n+=1; o.append((f'x{n}',kit.words(t)))
                continue
            t=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>','',para))).strip()
            for x in re.split(r'(?<=[.!?])\s+(?=[A-Z0-9“"\'])',t):
                if x: i,y=next(ids); assert x==y; o.append((i,kit.words(x)))
    assert next(ids,None) is None; return o
def hand(key,out):
    """edges.json: [start, end] spreads the words evenly between the edges; [start, end, 1] keeps the word times and only moves the outer words"""
    for i,(u,v,*keep) in json.load(open(f'{kit.H}/edges.json')).get(key,{}).items():       # set by hand from the pauses in the recording
        o=out[i]; o['a'],o['b']=u,v
        if keep:
            w=o['w']; w[0][1]=round(max(w[0][1],u+.06),2); w[-1][2]=round(v-.12,2)
            if w[0][2]<w[0][1]+.1: w[0][2]=round(min(w[0][1]+.3,w[1][1] if len(w)>1 else v-.12),2)
        else: ws,T=kit.est(' '.join(w[0] for w in o['w'])); z=(v-u-.18)/T; o['w']=[[w,round(u+.06+p*z,2),round(u+.06+q*z,2)] for w,p,q in ws]
def topic(key):
    t0=time.time(); S=kit.sentences(key); out={}; bad=[]
    for p in sorted({s[4] for s in S}):
        f=glob.glob(f'{W}/a4/{key}/*part{p}.mp3')
        if not f and p>90: print(key,'part',p,'has no recording, left out'); continue
        x=pcm(f[0]); R=full(key,p)
        q=quiet(x); E50=np.sqrt((x[:len(x)//320*320].reshape(-1,320).astype(float)**2).mean(1)); runs=[];i=0           # pauses >= 0.14 s
        while i<len(q):
            if q[i]:
                j=i
                while j<len(q) and q[j]: j+=1
                if j-i>=7: runs.append((i*.02,j*.02))
                i=j
            else: i+=1
        pos=0.; k=0
        while k<len(R):                    # chunks of about 25 s, ending in a real pause, re-anchored each time
            n=k;w=[]
            while n<len(R) and (n==k or len(w)+len(R[n][1])<70): w+=R[n][1]; n+=1
            look=n;lw=list(w)              # one more sentence as look-ahead so the end is anchored
            if look<len(R): lw+=R[look][1]
            d=len(' '.join(lw))*.075+4; z=min(len(x),int((pos+d)*16000)); a=None
            for ex in (0,4,9,18,30):
                a=align(x[int(pos*16000):min(len(x),z+ex*16000)] if look<len(R) else x[int(pos*16000):],lw)
                if a: break
            if not a:                      # end the piece at a real pause instead of a guessed time
                for cnt in dict.fromkeys((n-k,max(1,(n-k)//2),1)):
                    n=k+cnt; w=[q for r in R[k:n] for q in r[1]]; e0=pos+sum(kit.est(' '.join(r[1]))[1]+.45 for r in R[k:n])
                    for r in sorted(runs,key=lambda r:abs((r[0]+r[1])/2-e0))[:16]:
                        if r[0]<pos+.5: continue
                        a=align(x[int(pos*16000):int((r[0]+min(.25,(r[1]-r[0])*.6))*16000)],w)
                        if a:
                            # accept only if the last word really ends at that pause and speech speed is normal
                            sp=(a[-1][1]-a[0][0])/max(.1,sum(kit.est(' '.join(q[1]))[1] for q in R[k:n])); lw=w
                            if .6<sp<1.6: break
                            a=None
                    if a: break
            if not a and n-k>1:            # try a shorter group
                n=k+max(1,(n-k)//2); w=[q for r in R[k:n] for q in r[1]]; lw=w+(R[n][1] if n<len(R) else [])
                for ex in (0,6,14):
                    a=align(x[int(pos*16000):min(len(x),int((pos+len(' '.join(lw))*.075+4+ex)*16000))],lw)
                    if a: break
            if not a:                      # last resort: word times of the film engine (from the pauses in the recording)
                import urllib.request
                try: D=json.load(urllib.request.urlopen(f'https://raw.githubusercontent.com/scaitechs-ltd/scaitechs-video-factory/long-videos-v5/longform/ep/{key}/words.json',timeout=30))
                except Exception: D=None
                if D:
                    f0,s0,L0=next((z for z in D['parts'] if f'part{p}.' in z[0]),('',-1,0)); WW=[z for z in D['words'] if s0<=z[1]<s0+L0]; c0=sum(len(r[1]) for r in R[:k]); T=[q for r in R for q in r[1]]
                    if len(WW)==len(T): n=len(R); a=[(z[1]-s0-pos,(WW[h+1][1]-s0 if h+1<len(WW) else L0-.4)-pos-.03) for h,z in enumerate(WW) if h>=c0]; print('  film engine times from',R[k][0])
            if not a and k==len(R)-1:      # only the last sentence of the part: spread its words to the end of the recording
                n=len(R); w=R[k][1]; e0=len(x)/16000-.4-pos; a=[(e0*h/len(w),e0*(h+1)/len(w)-.02) for h in range(len(w))]; print('  last sentence spread evenly:',R[k][0])
            if not a: raise SystemExit(f'{key} part {p} {R[k][0]} cannot align')
            c=0
            for m in range(k,n):
                L=len(R[m][1]); s=[(u+pos,v+pos) for u,v in a[c:c+L]]; c+=L; out[R[m][0]]={'part':p,'a':s[0][0],'b':s[-1][1],'w':[[t,round(u,2),round(v,2)] for t,(u,v) in zip(R[m][1],s)]}
            # cut point = pause nearest to the last boundary
            e=out[R[n-1][0]]['b']; r=min(runs,key=lambda r:0 if r[0]-.15<=e<=r[1]+.15 else abs((r[0]+r[1])/2-e)); pos=max(e-.02,(r[0]+r[1])/2) if abs((r[0]+r[1])/2-e)<.8 else e; k=n
        ids=[r[0] for r in R]             # tidy sentence edges into the pauses around them
        for j,i in enumerate(ids):
            o=out[i]; lo=out[ids[j-1]]['b'] if j else 0; hi=out[ids[j+1]]['a'] if j+1<len(ids) else len(x)/16000
            pa=[r for r in runs if r[0]-.3<=o['a']<=r[1]+.3]; pb=[r for r in runs if r[0]-.3<=o['b']<=r[1]+.3]
            if pa: r=min(pa,key=lambda r:abs(r[1]-o['a'])); o['a']=max(r[0],r[1]-.06); o['ga']=round(r[1]-r[0],2)
            if pb: r=min(pb,key=lambda r:abs(r[0]-o['b'])); o['b']=min(r[1],r[0]+.12); o['gb']=round(r[1]-r[0],2)
            for e,has in (('a',pa),('b',pb)):
                near=[r for r in runs if r[1]-r[0]>=.18 and abs((r[0]+r[1])/2-o[e])<1.0]
                if not has and near and not (j==0 and e=='a') and not (j==len(ids)-1 and e=='b'):   # the words were placed a little wrong: the real pause is close
                    r=min(near,key=lambda r:abs((r[0]+r[1])/2-o[e])); o[e]=max(r[0],r[1]-.06) if e=='a' else min(r[1],r[0]+.12)
                elif not has:
                    c=int(o[e]*50); L=range(max(0,c-9),min(len(E50),c+10)); o[e]=min(L,key=lambda k:E50[k]+abs(k-c)*8)*.02+.01
            o['a']=round(o['a'],3);o['b']=round(o['b'],3)
            if not pa or not pb: bad.append(i)
    for i in [i for i in out if i[0]=='x']: del out[i]
    hand(key,out)
    bad=[i for i in bad if i[0]!='x']
    json.dump(out,open(f'{kit.H}/words/{key}.json','w'))
    print(key,len(out),'sentences, unclear edges:',len(bad),bad[:6],f'{time.time()-t0:.0f}s',flush=True)
if __name__=='__main__':
    for k in sys.argv[1:]:
        if os.path.exists(f'{kit.H}/words/{k}.json'): continue
        try: topic(k)
        except BaseException as e: print(k,'FAILED',repr(e)[:200],flush=True)
