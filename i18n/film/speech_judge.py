"""Free speech test, step 2: compares what the recogniser heard in the finished film with the script and its times. No AI model decides here, only fixed limits.
A film fails when, anywhere, in eight seconds too little of the script was heard, when words are heard that the script does not have there, or when the voice is not at its place.
Weak point, known and accepted by Flavio on 26 Dec 2026: it does not judge whether the voice sounds natural.   Author: Flavio Negri, SCAITECHS LTD."""
import re,json,sys,unicodedata,difflib,bisect
LEAD=.7; WIN=8.; HOP=1.; MIN_WORDS=6; LOW=.65; EXTRA=.65; SHIFT=1.6
fold=lambda s:re.sub(r'[^a-z0-9]+',' ',''.join(c for c in unicodedata.normalize('NFD',s.lower().replace('’',"'")) if unicodedata.category(c)!='Mn')).split()
NUM=re.compile(r'^(\d+\w?|[a-z]|uno|una|due|tre|quattro|cinque|sei|sette|otto|nove|dieci|undici|dodici|tredici|quattordici|quindici|sedici|diciassette|diciotto|diciannove|zero|virgola|punto|per|cento|mille|mila|(?:venti|trent|quarant|cinquant|sessant|settant|ottant|novant|cent|duecent|trecent|quattrocent|cinquecent|seicent|settecent|ottocent|novecent)\w*|\w+mila\w*|\w+cento\w*)$')
def toks(W): return [(x,t) for w,t in W for x in fold(w) if not NUM.match(x)]
def like(a,b):
    if a==b: return True
    if min(len(a),len(b))<4: return False
    return difflib.SequenceMatcher(None,a,b,autojunk=False).ratio()>=.7
def match(A,B):
    """Every script word looks for the same or a similar word heard within SHIFT+1.5 seconds; order is kept by a second pass."""
    tb=[t for _,t in B]; ma=[None]*len(A); mb=[None]*len(B)
    for ok in (lambda a,b:a==b,like):
        for i,(a,t) in enumerate(A):
            if ma[i] is not None: continue
            lo=bisect.bisect_left(tb,t-SHIFT); hi=bisect.bisect_right(tb,t+SHIFT); best=None
            for j in range(lo,hi):
                if mb[j] is None and ok(a,B[j][0]) and (best is None or abs(tb[j]-t)<abs(tb[best]-t)): best=j
            if best is not None: ma[i]=best; mb[best]=i
    # joined or split words ("work flow", "Power BI"): the letters of the neighbours together
    for S,m,O,mo in ((A,ma,B,mb),(B,mb,A,ma)):
        for i in range(len(S)-1):
            if m[i] is None and m[i+1] is None:
                z=S[i][0]+S[i+1][0]
                for j in range(len(O)):
                    if mo[j] is None and abs(O[j][1]-S[i][1])<=SHIFT and like(z,O[j][0]): m[i]=m[i+1]=j; mo[j]=i; break
    return ma,mb
def windows(S,m,end):
    T=[t for _,t in S]; o=[]; s=0.
    while s<end:
        a,b=bisect.bisect_left(T,s),bisect.bisect_left(T,s+WIN); n=b-a
        if n>=MIN_WORDS:
            L=sum(len(S[i][0]) for i in range(a,b)); o.append((sum(len(S[i][0]) for i in range(a,b) if m[i] is not None)/L,s,' '.join(S[i][0] for i in range(a,b))))
        s+=HOP
    return o
def judge(words,heard,dur):
    A=toks([(w[0],w[1]+LEAD) for w in words]); B=toks([(w[0],w[1]) for w in heard if w[1]<dur+LEAD+1]); ma,mb=match(A,B)
    a=windows(A,ma,dur+LEAD); b=windows(B,mb,dur+LEAD); f=[]
    def areas(o,lim,why):
        z=[x for x in o if x[0]<lim]; g=[]
        for x in z:
            if g and x[1]-g[-1][-1][1]<=WIN: g[-1].append(x)
            else: g.append([x])
        for q in g: w=min(q); f.append(dict(why=why,at=round(w[1],1),share=round(w[0],2),text=w[2][:160]))
    areas(a,LOW,'script not heard'); areas(b,EXTRA,'speech that is not in the script here')
    cov=sum(len(x) for (x,_),m in zip(A,ma) if m is not None)/max(1,sum(len(x) for x,_ in A))
    return dict(heard=round(cov,3),lowest_script=round(min(a)[0],2),lowest_script_at=min(a)[1],lowest_speech=round(min(b)[0],2) if b else 0,lowest_speech_at=min(b)[1] if b else None,faults=f,passed=not f and cov>=.93)
if __name__=='__main__':
    R=sys.argv[1]
    for x in sys.argv[2:]:
        h=json.load(open(x,encoding='utf8')); W=json.load(open(f"{R}/voice/{h['lang']}/{h['key']}_{h['lang']}.words.json",encoding='utf8')); r=judge(W['words'],h['words'],W['dur']); print(x.split('/')[-1],'planted at',h.get('planted_at'),json.dumps(r,ensure_ascii=False)[:900])
