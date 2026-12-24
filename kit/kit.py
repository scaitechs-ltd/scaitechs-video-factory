#!/usr/bin/env python3
"""SCAITECHS reels and shorts kit.
  kit.py script KEY            write script/KEY.txt: every recorded sentence with its id
  kit.py check  NAME...        compile boards/NAME.json, run every check, print problems
  kit.py stills NAME [t,t,..]  contact sheet stills/NAME.jpg (default: one per ~1.7 s)
  kit.py render NAME...        full video out/NAME.mp4 (needs the recording)
NAME = KEY_reel or KEY_short"""
import sys,os,re,json,glob,html,subprocess,functools,threading,http.server
H=os.path.dirname(os.path.abspath(__file__)); W=os.path.dirname(H); EP=f'{W}/f/episodes'; AU=f'{W}/a4'
nz=lambda s:re.sub(r'[^a-z0-9]','',s.lower().replace('’',"'"))

def recorded(key):
    """{part: whole recorded text}, second voice included, and for every letter of it who speaks (c or p)"""
    P={};V={}
    for f in glob.glob(f'{EP}/{key}/v4/ssml/*.ssml'):
        s=open(f,encoding='utf-8').read(); t=lambda x:html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'<sub alias="[^"]*">(.*?)</sub>',r'\1',x)))
        n=int(re.search(r'part(\d+)',f)[1]); P[n]=t(s); V[n]=''.join(('c' if 'Thomas' in v else 'p')*len(nz(t(b))) for v,b in re.findall(r'<voice name="([^"]+)">(.*?)</voice>',s,re.S))
    return P,V

def sentences(key):
    """The storyboards of the nw_ topics are numbered by script/KEY.txt (questions of the second voice counted, halves of a sentence with a colon apart).
    Their text must be, part by part, exactly what was recorded."""
    f=f'{H}/script/{key}.txt'
    if not key.startswith('nw_') or not os.path.exists(f): return sentences_ssml(key)
    P,V=recorded(key); out=[]; at={}
    for l in open(f,encoding='utf-8'):
        if '\t' not in l: continue
        i,x=l.rstrip('\n').split('\t')[:2]; x=x.replace('[challenger] ','',1).strip(); p=int(re.match(r'p(\d+)',i)[1]); k=at.get(p,0); at[p]=k+len(nz(x))
        out.append((i,'CHALLENGER' if V[p][k:k+1]=='c' else 'PRESENTER',x,x,p))
    for p,t in P.items():
        a=''.join(nz(q[2]) for q in out if q[4]==p)
        if a!=nz(t):
            k=next((n for n,(u,v) in enumerate(zip(a,nz(t))) if u!=v),min(len(a),len(nz(t)))); raise Bad(f'{key} part {p}: script and recording differ at "{a[max(0,k-20):k+30]}" / "{nz(t)[max(0,k-20):k+30]}"')
    for i,q in json.load(open(f'{H}/extra.json')).get(key,{}).items(): out.append((i,'PRESENTER',q['text'],q['text'],int(re.match(r'p(\d+)',i)[1])))   # corrected sentences, patch/KEY_partNN.mp3
    return out

def sentences_ssml(key):
    """[(id, speaker, shown text, spoken text, part)] from the SSML that was really recorded"""
    out=[]
    for f in sorted(glob.glob(f'{EP}/{key}/v4/ssml/*.ssml'),key=lambda f:int(re.search(r'part(\d+)',f)[1])):
        n=int(re.search(r'part(\d+)',f)[1]); s=open(f,encoding='utf-8').read(); k=0
        for v,body in re.findall(r'<voice name="([^"]+)">(.*?)</voice>',s,re.S):
            for para in re.findall(r'<prosody[^>]*>(.*?)</prosody>',body,re.S):
                shown=html.unescape(re.sub(r'<[^>]+>','',para)); marks=[]
                def al(m): marks.append((re.sub(r'<[^>]+>','',m[2]),m[1])); return re.sub(r'<[^>]+>','',m[2])
                re.sub(r'<sub alias="([^"]+)">(.*?)</sub>',al,para)
                shown=re.sub(r'\s+',' ',shown).strip()
                for x in re.split(r'(?<=[.!?])\s+(?=[A-Z0-9“"\'])',shown):
                    if not x: continue
                    k+=1; out.append((f'p{n}s{k}','CHALLENGER' if 'Thomas' in v else 'PRESENTER',x,x,n))
    for i,q in json.load(open(f'{H}/extra.json')).get(key,{}).items(): out.append((i,'PRESENTER',q['text'],q['text'],int(re.match(r'p(\d+)',i)[1])))
    return out

def words(text): return [w for w in text.split() if nz(w)]
def est(text):
    """estimated word times (s from 0) at the recorded pace, about 145 words a minute"""
    t=0;r=[]
    for w in words(text):
        d=.115+.052*len(nz(w))+(.09*len(re.findall(r'\d',w))); r.append([w,round(t,2),round(t+d,2)]); t+=d
        if w[-1] in ',;:': t+=.32
    return r,t

def beats(s,gap):
    """quiet stretches get a gentle push in or out, so something always moves"""
    T={x for x in times(s) if x>=s['s']}|{s['s'],s['e']}
    if s['type'] in ('code','quote'):   # typing counts as movement
        n=len('\n'.join(s['lines']) if s['type']=='code' else s['text']); r=s.get('cps') or (max(24,n/2.6) if s['type']=='code' else 20); a=s.get('t',s['s']+.4); T|={a+j for j in range(int(n/r)+1)}|{a+n/r}
    if s['type']=='counter': T|={s['t']+j for j in range(int(max(0,s.get('t2',s['t']+1.2)-s['t']))+1)}
    T=sorted(T); o=[]
    for a,z in zip(T,T[1:]):
        n=int((z-a)/gap)
        o+=[round(a+(z-a)*(j+1)/(n+1),2) for j in range(n)]
    return o
class Bad(Exception): pass
MOODS='work confused stuck overloaded waiting worried blocked idea relieved angry point happy'.split()
LIB=json.load(open(f'{H}/lib.json')) if os.path.exists(f'{H}/lib.json') else {}
BANNED=json.load(open(f'{H}/banned.json')) if os.path.exists(f'{H}/banned.json') else {}
def cap(x,first,last):
    """subtitle of a sentence that was cut: starts with a capital, ends with a full stop"""
    if first: x=x[0].upper()+x[1:]
    return re.sub(r'[,;:]$','.',x) if last else x
def load(name): 
    key,kind=name.rsplit('_',1); kind=kind.rstrip('0123456789'); return key,kind,json.load(open(f'{H}/boards/{name}.json',encoding='utf-8'))
def compile_(name):
    key,kind,b=load(name); S={i:(sp,x,p) for i,sp,x,_,p in sentences(key)}; real=f'{H}/words/{key}.json'
    RW=json.load(open(real)) if os.path.exists(real) else None
    t=0.12; scenes=[];cuts=[];caps=[];prob=[]
    for si,sc in enumerate(b['scenes']):
        c=dict(sc); start=max(0,t-(0.12 if si==0 else c.pop('lead',.32))) if si else 0; c.pop('lead',None)
        if si: t=start+(sc.get('lead',.32))
        ws=[]; say=c.pop('say',[]); half=lambda u,k:0<=k<len(say) and isinstance(say[k],dict) and say[k]['id']==u['id']   # the other half of the sentence is next to it
        for j,u in enumerate(say):
            u=u if isinstance(u,dict) else {'id':u}
            if u['id'] not in S: raise Bad(f'scene {si+1}: no sentence {u["id"]}')
            sp,x,part=S[u['id']]
            if u['id'] in BANNED.get(key,{}) and not any(nz(b['old']) and 0 for b in ()): prob.append(f'scene {si+1}: {u["id"]} was corrected by the content review, do not use it')
            if sp!='PRESENTER': prob.append(f'scene {si+1}: {u["id"]} is the challenger voice, do not use')
            if RW: w=[list(q) for q in RW[u['id']]['w']]; a0,a1=RW[u['id']]['a'],RW[u['id']]['b']
            else: w,d=est(x); a0,a1=0,d
            n0=len(w)
            if 'from' in u or 'to' in u:
                nw=[nz(q[0]) for q in w]
                def find(p,st=0):
                    q=[nz(z) for z in p.split()]
                    for i in range(st,len(nw)-len(q)+1):
                        if nw[i:i+len(q)]==q: return i
                    raise Bad(f'scene {si+1}: "{p}" not in {u["id"]}')
                i0=find(u['from']) if 'from' in u else 0; i1=(find(u['to'],i0)+len(u['to'].split())) if 'to' in u else len(w)
                if i0 and w[i0-1][0][-1] not in ',;:.?!': prob.append(f'scene {si+1}: cut before "{u["from"]}" is not at a comma or full stop, it would sound chopped')
                if i1<len(w) and w[i1-1][0][-1] not in ',;:.?!': prob.append(f'scene {si+1}: cut after "{u["to"]}" is not at a comma or full stop')
                a0=(w[i0-1][2]+w[i0][1])/2 if i0 else a0; a1=(w[i1-1][2]+w[i1][1])/2 if i1<len(w) else a1; w=w[i0:i1]
            if j: t+=u.get('gap',.38)
            o=t-a0; ws+=[[q[0],round(q[1]+o,2),round(q[2]+o,2)] for q in w]
            cuts.append({'part':part,'a':round(a0,3),'b':round(a1,3),'at':round(t,3)}); caps.append([round(t,2),round(t+a1-a0,2),cap(' '.join(q[0] for q in w),'from' in u and i0>0 and not half(u,j-1),'to' in u and i1<n0 and not half(u,j+1))]); t+=a1-a0
        end=t+c.pop('hold',.38)
        if 'dur' in c: end=max(end,start+c.pop('dur'))
        c['s'],c['e']=round(start,3),round(end,3); t=end
        def cue(v,k):
            if isinstance(v,(int,float)): return round(start+v,2)
            m=re.match(r'^(.*?)(?:#(\d+))?([+-]\d*\.?\d+)?$',v); q,n,d=nz(m[1]),int(m[2] or 1),float(m[3] or 0)
            hit=[z for z in ws if nz(z[0])==q] or [z for z in ws if nz(z[0]).startswith(q)]
            if len(hit)<n or not q: raise Bad(f'scene {si+1}: cue "{v}" not spoken in this scene. Words: '+' '.join(z[0] for z in ws))
            return round(max(start,hit[n-1][1]-.06+d),2)
        M={'at':'t','until':'until','mark':'mark','at2':'t2','ask_at':'ask_t','l2_at':'t2'}
        def walk(o,k=None):
            if isinstance(o,list):
                auto=[x for x in o if isinstance(x,dict)]
                if auto and k in AUTO and not any('at' in x for x in auto):
                    n=len(auto); a=start+.45; z=max(a+.25*n,start+(end-start)*.62)
                    for i,x in enumerate(auto): x['t']=round(a+(z-a)*i/max(1,n),2)
                return [walk(x,k) for x in o]
            if isinstance(o,dict):
                r={}
                for kk,v in o.items():
                    if kk in M: r[M[kk]]=cue(v,kk) if v is not None else None
                    else: r[kk]=walk(v,kk)
                return r
            return o
        AUTO={'rows','cells','nodes','lines','cols','levels','items','fields','links','points','heads','verdicts','bubbles','moods','moods_a','moods_b'}
        for k in list(c):
            if isinstance(c[k],(dict,list)): c[k]=walk(c[k],k)
            elif k in M: c[M[k]]=cue(c.pop(k),k)
        for k in ('band','stamp','sign','a','b','winner','line','limit'):
            if isinstance(c.get(k),dict) and 't' not in c[k] and not (k in 'ab' and c['type']=='versus'): c[k]['t']=round(start+(.9 if k=='band' else .4 if k in 'ab' else (end-start)*.6),2)
        if c['type'] in ('counter','quote') and 't' not in c: c['t']=round(start+.35,2)
        for l in c.get('links',[]): l.setdefault('t',round(max([n['t'] for n in c['nodes'] if n['id'] in (l['a'],l['b'])]+[start])+.2,2))
        scenes.append(c)
    for si,s in enumerate(scenes):           # headlines: never half finished for long, never hidden by the next one
        hh=s.get('heads') or []
        for j,h in enumerate(hh):
            nx=hh[j+1]['t'] if j+1<len(hh) else s['e']
            if nx-h['t']<1.1: prob.append(f'scene {si+1}: headline "{h["l1"]}" is hidden after {nx-h["t"]:.1f} s by the next one. The next cue word is spoken earlier too: use "word#2"')
            if h.get('t2') is not None:
                if h['t2']-h['t']>3.6: h['t2']=round(h['t']+2.6,2)
                if h['t2']>nx-1: h['t2']=round(max(h['t']+.3,nx-1.4),2)
    gap=2.4 if kind=='reel' else 3.2
    for s in scenes:
        if s['type']=='validate':
            for i,q in enumerate(s['rows']): q['t']=round(min(q['t'],s['s']+.2+1.1*i),2)
        if s['type']=='counter' and s['t']-s['s']>1.2: s['t']=round(s['s']+.8,2)
    for s in scenes: s['beats']=beats(s,gap) if s['type'] not in ('end','validate') else []
    d={k:b[k] for k in b if k!='scenes'}; d['scenes']=scenes; d['parts']=max([s.get('part',0) for s in scenes]); d['dur']=round(t,2); d['cuts']=cuts; d['caps']=caps; d['real']=bool(RW); d['lib']={s['media']:LIB[s['media']]['frames'] for s in scenes if s.get('media') in LIB}
    json.dump(d,open(f'{H}/timed/{name}.json','w'),ensure_ascii=False)
    return key,kind,d,prob

def alltext(o,path=''):
    if isinstance(o,dict):
        for k,v in o.items():
            if k not in ('type','bg','tone','icon','media','id','state','node','link','a_','size','to','side','mood','mood_a','mood_b','place','caps','note','key'): yield from alltext(v,k)
    elif isinstance(o,list):
        for v in o: yield from alltext(v,path)
    elif isinstance(o,str): yield path,o
def times(o):
    if isinstance(o,dict):
        for k,v in o.items():
            if k in ('t','t2','mark','ask_t') and isinstance(v,(int,float)): yield v
            else: yield from times(v)
    elif isinstance(o,list):
        for v in o: yield from times(v)
RULES=[(r'\bMAS\b','write Maximo Application Suite'),(r'\bD[Bb]2\b(?<!DB2)','DB2 in capitals'),(r'\bOracle\b','ORACLE in capitals'),(r'\bSQL Server\b(?! (?:Reporting|Integration|Management))','SQL SERVER in capitals'),(r'\bFlavio\b','never his name except on the end card'),(r'(?i)\bepisode\b','no episode numbers'),(r'—|–','no long dashes'),(r'(?i)\b(utilize|leverage|color|organization|customize|prioritize|optimize|center)\b','British spelling and plain words'),(r'[\U0001F300-\U0001FAFF]','no emoji'),(r'(?i)\bNext Tuesday\b','')]
def lint(name):
    try: key,kind,d,prob=compile_(name)
    except Bad as e: return None,[str(e)]
    S=d['scenes']; ty=[s['type'] for s in S]; lo,hi=(40,60) if kind=='reel' else (120,180)
    if not lo<=d['dur']<=hi: prob.append(f'length {d["dur"]:.0f} s, must be {lo} to {hi}')
    if ty[0] not in ('versus','stamp','counter','big','quote','table','grid','person','duo'): prob.append('scene 1 must be a hook: versus, stamp, counter, big, quote, table, grid, person or duo')
    if S[0]['e']>(8.6 if kind=='short' else 8.7): prob.append(f'hook scene lasts {S[0]["e"]:.1f} s, too long')
    if ty[-1]!='end' or ty[-2]!='validate': prob.append('the last two scenes must be validate then end')
    if not 4.5<=S[-1]['e']-S[-1]['s']<=7: prob.append('end card must last 4.5 to 7 s (dur)')
    for i in range(1,len(S)):
        if ty[i]==ty[i-1]: prob.append(f'scenes {i} and {i+1} have the same layout ({ty[i]})')
        if S[i].get('bg','deep')==S[i-1].get('bg','deep') and not S[i].get('media') and not S[i-1].get('media') and not {ty[i],ty[i-1]}&{'versus','stamp','validate','end'}: prob.append(f'scenes {i} and {i+1} have the same background')
    nd=len(set(ty)); need=6 if kind=='reel' else 10
    if nd<need: prob.append(f'only {nd} different scene types, need {need}')
    m=sum(1 for s in S if s.get('media')); x3=name[-1].isdigit() or json.load(open(f'{H}/boards/{name}.json')).get('v')
    if not (1<=m<=((3 if kind=='reel' else 4) if x3 else (1 if kind=='reel' else 2))): prob.append(f'{m} photo or clip scenes; use 2 or 3 in a reel, 2 to 4 in a short')
    if x3:
        if m<2: prob.append('two or three scenes need a photo or clip ("media")')
        pe=[s for s in S if s['type'] in ('person','duo')]
        if not 2<=len(pe)<=(3 if kind=='reel' else 4): prob.append(f'{len(pe)} scenes with people; use 2 or 3 in a reel (person, duo), 2 to 4 in a short')
        if len({s.get('who',s.get('who_a',0)) for s in pe})>1 and not any(s['type']=='duo' for s in pe): prob.append('the same person ("who") must stay from the problem to the solution')
        for i,s in enumerate(S):
            if s.get('media') and s['media'] not in LIB and s['media'] not in ('disk','fibre','cluster','factory','network'): prob.append(f'scene {i+1}: no clip called {s["media"]}')
            if s.get('media') and s['type'] not in ('big','counter'): prob.append(f'scene {i+1}: media works only with big or counter')
            for q in s.get('moods',[])+s.get('moods_a',[])+s.get('moods_b',[]):
                if q.get('mood') not in MOODS: prob.append(f'scene {i+1}: no mood "{q.get("mood")}"')
    for i,s in enumerate(S):
        if ty[i] not in ('versus','stamp','big','title','validate','end') and not s.get('heads'): prob.append(f'scene {i+1} ({ty[i]}) has no heads')
        for h in s.get('heads',[]):
            for l in ('l1','l2'):
                if len(re.sub(r'<[^>]+>','',h.get(l,'')))>24: prob.append(f'scene {i+1}: headline longer than 24 characters: {h[l]}')
    if kind=='short' and not 3<=d['parts']<=6: prob.append('a short needs 3 to 6 numbered parts ("part")')
    for p,x in alltext({'scenes':S,'next':d['next']}):
        if p in ('title','code') and False: continue
        for r,msg in RULES:
            if msg and re.search(r,x) and not (p=='lines' and 'Oracle' in msg): prob.append(f'"{x[:50]}": {msg}')
        if x!=x.strip() and p not in ('lines','suffix','prefix','text'): prob.append(f'spaces around "{x}"')
    return d,prob

class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k): super().__init__(*a,directory=f'{H}/r',**k)
    def log_message(s,*a): pass
def browser(name,fn):
    import fcntl,random,time
    while True:   # at most 3 browsers at once on this machine
        ok=False
        for i in range(3):
            L=open(f'/tmp/kit{i}.lock','w')
            try: fcntl.flock(L,fcntl.LOCK_EX|fcntl.LOCK_NB); ok=True; break
            except OSError: L.close()
        if ok: break
        time.sleep(.5+random.random())
    from playwright.sync_api import sync_playwright
    srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),Q); threading.Thread(target=srv.serve_forever,daemon=True).start(); err=[]
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--force-color-profile=srgb','--disable-background-networking'])
        g=b.new_page(viewport={'width':1080,'height':1920}); g.on('pageerror',lambda e:err.append(str(e)))
        g.goto(f'http://127.0.0.1:{srv.server_port}/kit.html?v=timed/{name}.json'); g.evaluate('init()'); r=fn(g); b.close()
    srv.shutdown(); return r,err
def visual(name,d):
    T=[]
    for s in d['scenes']:
        T+=[min(x+.75,s['e']-.04) for x in set(times(s)) if s['s']<=x<s['e']-.1]+[s['e']-.04]
    T=sorted({round(x,2) for x in T}); ic=set(json.load(open(f'{H}/r/icons.json')))
    bad={x for x in re.findall(r'"icon": ?"([^"]+)"',json.dumps(d['scenes']))}|{x for s in d['scenes'] for x in s.get('icons',[])}
    out=[f'icon "{x}" does not exist' for x in bad-ic]
    if out: return out
    def fn(g):
        o=[]
        for t in T:
            try: g.evaluate(f'seek({t})'); o+=[(t,*x) for x in g.evaluate('audit()')]
            except Exception as e: o.append((t,'script error',str(e)[:160])); break
        return o
    r,err=browser(name,fn); seen=set()
    for x in r:
        if (x[1],x[2]) not in seen: seen.add((x[1],x[2])); out.append(f'{x[0]:.1f} s: {x[1]}: "{x[2]}"')
    return out+[f'script error: {e[:200]}' for e in dict.fromkeys(err)]
def stills(name,ts=None):
    import cv2,numpy as np
    d=compile_(name)[2]; ts=ts or [min(s['s']+(s['e']-s['s'])*f,s['e']-.05) for s in d['scenes'] for f in ([.45,.98] if s['e']-s['s']<5 else [.3,.6,.98])]
    def fn(g):
        o=[]
        for t in ts: g.evaluate(f'seek({t})'); o.append(cv2.resize(cv2.imdecode(np.frombuffer(g.screenshot(type='jpeg',quality=88),np.uint8),1),(270,480),interpolation=cv2.INTER_AREA))
        return o
    im,err=browser(name,fn); n=min(9,len(im))
    while len(im)%n: im.append(np.zeros_like(im[0]))
    cv2.imwrite(f'{H}/stills/{name}.jpg',np.vstack([np.hstack(im[i:i+n]) for i in range(0,len(im),n)]),[1,86]); print(f'stills/{name}.jpg',len(ts),'frames',err[:2])
if __name__=='__main__':
    c,a=sys.argv[1],sys.argv[2:]
    if c=='script':
        for k in a:
            with open(f'{H}/script/{k}.txt','w') as f:
                for i,sp,x,_,p in sentences(k): f.write(f'{i}\t{"[challenger] " if sp!="PRESENTER" else ""}{x}\t({est(x)[1]:.1f}s)\n')
    elif c=='check':
        for n in a:
            d,p=lint(n)
            if d and not any('cue' in x or 'no sentence' in x for x in p): p+=visual(n,d)
            print(f'{n}: '+('PASS' if not p else f'{len(p)} problem(s)')+(f', {d["dur"]:.0f} s, {len(d["scenes"])} scenes' if d else '')); [print('  -',x) for x in p[:40]]
    elif c=='stills': stills(a[0],[float(x) for x in a[1].split(',')] if len(a)>1 else None)
