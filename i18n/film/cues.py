"""Reads an English storyboard, finds where every cue is spoken, and lists what has to be translated. Author: Flavio Negri."""
import re,json,copy,difflib,sys,os
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); import common as c
nz=lambda s:[w for w in re.sub(r"[^a-z0-9.%]+",' ',re.sub(r"[’']",'',str(s).lower())).split() for w in [w.strip('.')] if w]
SKIP={'type','from','bg','icon','center_icon','color','media','id','to','state','center_color','code_tag','kind','theme','tone','next'}
NOTEXT={'yes','no'}
def stream(units,f): # words with paragraph and position inside it
    out=[]
    for u in units:
        W=f(u).split(); L=[len(w)+2 for w in W]; T=sum(L) or 1; a=0
        for w,l in zip(W,L):
            for x in nz(w): out.append((x,u['id'],a/T))
            a+=l
    return out
def scan(key,sb,words):
    """-> list of texts [(path,text)], list of cues [(path,phrase,paragraph,fraction)]"""
    _,U=c.units(key); W=words['words']; tk=[(x,i) for i,(a,_,_) in enumerate(W) for x in nz(a)]; S=stream(U,lambda u:u['en'])
    m=[None]*len(tk)
    for b in difflib.SequenceMatcher(None,[t[0] for t in tk],[s[0] for s in S],autojunk=False).get_matching_blocks():
        for k in range(b.size): m[b.a+k]=b.b+k
    last=0
    for i in range(len(m)):
        if m[i] is None: m[i]=last
        last=m[i]
    T=[t[0] for t in tk]
    def find(p,a,b=None):
        q=nz(p); b=b or len(T)
        for i in range(a,min(b,len(T)-len(q)+1)):
            if q and T[i:i+len(q)]==q: return i
    texts=[];cues=[];st=[];pos=0; sc=sb['scenes']
    for n,s in enumerate(sc):
        if s['type']=='end': st.append(None); continue
        if n==0: st.append(0); continue
        i=find(s['from'],pos+1); i=pos+1 if i is None else i; st.append(i); pos=i
        cues.append((['scenes',n,'from'],s['from'],S[m[i]][1],S[m[i]][2]))
    for n,s in enumerate(sc):
        lo=st[n]; hi=next((x for x in st[n+1:] if x is not None),len(T))
        def walk(o,p):
            for k in (o if isinstance(o,dict) else range(len(o))):
                v=o[k]; q=p+[k]
                if isinstance(v,(dict,list)):
                    if k=='code': 
                        for j,x in enumerate(v):
                            if isinstance(x,dict):
                                for a in x:
                                    if a.endswith('at') and isinstance(x[a],str): cue(x[a],q+[j,a])
                    else: walk(v,q)
                elif isinstance(v,str):
                    if k=='at' or str(k).endswith('_at'): cue(v,q)
                    elif k not in SKIP and v.strip() and v not in NOTEXT and re.search('[A-Za-z]{2}',v): texts.append((q,v))
        def cue(v,q):
            i=find(v,lo,hi) if lo is not None else None
            if i is None: i=min((lo or 0)+2,len(T)-1)
            cues.append((q,v,S[m[i]][1],S[m[i]][2]))
        walk(s,['scenes',n])
    texts.append((['title'],sb['title'])); [texts.append((['chapters',i,'title'],x['title'])) for i,x in enumerate(sb['chapters'])]
    return U,texts,cues
def sents(W):
    """start and end fraction of every sentence of a word list"""
    L=[len(w)+2 for w in W]; T=sum(L) or 1; out=[]; st=0; acc=0
    for w,l in zip(W,L):
        acc+=l
        if re.search(r'[.?!:…]["»”)’]*$',w): out.append((st/T,acc/T)); st=acc
    if st<acc: out.append((st/T,acc/T))
    return out
def place(en,tr,fr):
    A,B=sents(en.split()),sents(tr)
    if not A or not B: return fr
    i=next((k for k,(x,y) in enumerate(A) if fr<y-1e-9),len(A)-1); inner=(fr-A[i][0])/max(1e-9,A[i][1]-A[i][0])
    if len(A)==len(B): j=i
    else:   # sentences were joined or split: the one that starts nearest
        j=min(range(len(B)),key=lambda k:abs(B[k][0]-A[i][0]))
        if abs(B[j][0]-A[i][0])>.08: return fr
    return B[j][0]+inner*(B[j][1]-B[j][0])
def put(o,p,v):
    for k in p[:-1]: o=o[k]
    o[p[-1]]=v
def apply(sb,units,lang,texts,cues,T,C,titles,words):
    """Storyboard in the target language, cues as seconds on the recorded voice. words = word list of the recording."""
    out=copy.deepcopy(sb); by={u['id']:u for u in units}; W=words['words']; pos={}; i=0
    for u in units:
        n=len(u['t'][lang].split()); pos[u['id']]=(i,i+n); i+=n
    if i!=len(W): raise SystemExit(f'{i} words in the text, {len(W)} in the recording')
    miss=0; near=0; sec=[]
    for k,(p,ph,pid,fr) in enumerate(cues):
        a,b=pos[pid]; L=[len(x[0])+2 for x in W[a:b]]; tot=sum(L); q=nz(C[k]) if C and C[k] else []; idx=None; flat=[(x,j) for j in range(a,b) for x in nz(W[j][0])]; f=[x for x,_ in flat]
        if q:
            hits=[flat[j][1] for j in range(len(f)-len(q)+1) if f[j:j+len(q)]==q]
            if hits:
                def frac(j): return sum(L[:j-a])/tot
                idx=min(hits,key=lambda j:abs(frac(j)-fr))
                if abs(frac(idx)-fr)>.55: idx=None
        if idx is None:
            # 1) a name or number said in both languages; 2) the same sentence, same place inside it
            en=by[pid]['en']; tr=[x[0] for x in W[a:b]]; cum=[0]
            for x in L: cum.append(cum[-1]+x/tot)
            keys=[w for w in re.findall(r"[A-Za-z0-9.]+",str(ph)) if re.search(r'[A-Z].*[A-Z]|\d',w) or w in c.TERMS]
            exp=place(en,tr,fr)
            hit=[j for j,w in enumerate(tr) if any(re.sub(r'\W','',w).lower()==re.sub(r'\W','',k).lower() for k in keys)]
            hit=[j for j in hit if abs(cum[j]-exp)<.12]
            if hit: idx=a+min(hit,key=lambda j:abs(cum[j]-exp)); near+=1
            else:
                idx=a+max(j for j in range(len(tr)) if cum[j]<=exp+.004); miss+=1
        sec.append((p,idx))
    fr={p[1]:i for p,i in sec if p[-1]=='from'}; last=0
    for n in sorted(fr):   # scene starts strictly in order
        last=max(last+3,fr[n]); fr[n]=min(last,len(W)-4)
    for p,i in sec:
        if p[-1]!='from': put(out,p,round(W[i][1]-.06,2))
    out['_starts']={str(n):round(max(0,W[i][1]-.32),2) for n,i in fr.items()}
    for (p,_),v in zip(texts,T): put(out,p,v)
    e=[s for s in out['scenes'] if s['type']=='end']
    for s in e: s['next']=titles.get(s.get('next'),s.get('next'))
    if out.get('next'): out['next']=titles.get(out['next'],out['next'])
    return out,miss
