"""Italian texts of the clips on Gemini's free allowance: translation, automatic rule checks, then a second model reads as native editor.
python3 itc/tr.py RESDIR [--left]   Order: itc/order.json. Finished texts are pushed at once to i18n-results/shorts_it. Author: Flavio Negri."""
import os,sys,json,re,time,threading,subprocess
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import lib
import gem,common as c,brief
R=sys.argv[1]; T0=time.time(); rd=lambda f:json.load(open(f,encoding='utf8')); LK=threading.RLock()
X48=set(rd('itc/order_48.json')); O=rd('itc/order.json'); O=[n for n in O if os.path.exists(f'en/{n}.json') and (set(O)==X48 or n not in X48)]   # nw_503 to 550 belong to their own run (itc_text48.yml)
PRES=rd('itc/presenters.json'); LIMIT=int(os.environ.get('MINUTES','330'))*60
MODELS=['gemini-4-helium','gemini-4-hydrogen','gemini-3.8-flash','gemini-3.7-flash','gemini-3.6-flash','gemini-3.5-flash','gemini-3-flash-preview','gemini-flash-latest']; MINE=set(rd('itc/mine.json')) if os.path.exists('itc/mine.json') else set(); PULL=[time.time()]
P=lambda n:f'{R}/shorts_it/{n}.json'; EN={}; ST={}
def sk(n):
    if n not in EN: EN[n]=lib.skeleton(n,rd(f'en/{n}.json')['timed'],PRES.get(n.rsplit('_',1)[0],'Ada'))
    return json.loads(json.dumps(EN[n]))
nz=lambda s:re.sub(r'[^a-z0-9]','',s.lower())
def state(n):
    """0 to translate, 1 to read again, 2 ready"""
    if ST.get(n)==2: return 2
    s=0
    if os.path.exists(P(n)):
        d=rd(P(n)); k=sk(n)
        if d.get('en_sig')==k['en_sig']: s=2 if d.get('reviewed') else 1
        elif 'en_sig' not in d and [(u['id'],nz(u['en'])) for u in d['units']]==[(u['id'],nz(u['en'])) for u in k['units']] and all(e in d['labels'] for e in k['labels']):
            for u,v in zip(k['units'],d['units']): u['t']=v['t']      # earlier text of the same English: kept
            k['labels']={e:d['labels'][e] for e in k['labels']}; k['presenter']=PRES.get(n.rsplit('_',1)[0],d['presenter'])
            if d.get('reviewed'): k['reviewed']=d['reviewed']
            faults(k); json.dump(k,open(P(n),'w',encoding='utf8'),ensure_ascii=False,indent=1); s=2 if d.get('reviewed') else 1
    ST[n]=s; return s
def faults(d):
    d['faults']=[[u['id'],'it',f] for u in d['units'] for f in [lib.check(u['en'],u['t'].get('it',''))] if f]
    d['label_faults']=[[e,t,f] for e,t in d['labels'].items() for f in [lib.bad_label(e,t,d['kinds'][e])] if f]; return len(d['faults'])+len(d['label_faults'])
IT=brief.RULES.split('TERMS Spanish')[0].replace('Italian of Italy, Spanish of Spain, French of France. Each is written by a native scriptwriter, straight from the English, never one from another.','Italian of Italy, written by a native scriptwriter straight from the English.')
S1="""You are an award-winning Italian scriptwriter and an IBM Maximo, MRI Evolution, database and AI expert. You write the Italian version of vertical videos (reels and shorts) for professionals.
For every video you get S lines, spoken by the presenter, one per scene, and L lines, short texts drawn on the screen, in order of appearance, with their maximum number of characters.
"""+IT+"""
SPOKEN LINES: the whole chain S1, S2, S3 must flow as one natural Italian text. If an English line ends with a comma or colon the Italian line may end the same way.
SCREEN LINES: l1 and l2 are the two halves of one headline: together they must read as one natural, correct sentence (agreement, articles). Never longer than the maximum; shorter is better: rephrase instead of cutting. Same digits as the English (thousands with a point: 4,000 is 4.000; decimals with a comma). Keep HTML tags and a space at the start or end. Text inside a code or data example, field names, statuses that are real product values and product names stay as they are; everything else is Italian. Use the same Italian term on screen and in the voice.
Never use a dash as punctuation. Never write MAS: always Maximo Application Suite. Return JSON only."""
S2="""You are a merciless independent native Italian editor and an IBM Maximo, MRI Evolution, database and AI expert. The owner cannot proofread, so you are the last pair of eyes before recording. Compare every Italian line with its English. S lines are spoken, one per scene; L lines are drawn on screen, l1 and l2 are two halves of one headline and must read together as one sentence. Report real faults: wrong, missing or added meaning, numbers, wrong technical term, grammar, agreement, "tu" or "Lei" instead of "voi", calques and phrases no Italian would say aloud, truncated or senseless fragments, English left without need, a term different between voice and screen. Never for taste. For each give name, id, the complete corrected line (at most the maximum characters for L lines, tags and digits kept) and the reason in English. An empty list is right only if the text is truly perfect.
"""+IT
OB=lambda p,r=None:{'type':'OBJECT','properties':p,'required':r or list(p)}; ST_={'type':'STRING'}; AR=lambda x:{'type':'ARRAY','items':x}
SC1=OB({'videos':AR(OB({'name':ST_,'lines':AR(OB({'id':ST_,'it':ST_}))}))}); SC2=OB({'corrections':AR(OB({'name':ST_,'id':ST_,'text':ST_,'why':ST_}))})
def show(d,it=False):
    o=f"\n### {d['key']}  (presenter {'a man' if d['presenter']=='Mark' else 'a woman'})\n"
    for u in d['units']: o+=f"{u['id']} EN {u['en']}\n"+(f"   IT {u['t']['it']}\n" if it else '')
    for i,(e,t) in enumerate(d['labels'].items()): o+=f"L{i+1} [{d['kinds'][e]}, max {max(lib.limit(e,d['kinds'][e]),len(e))}] EN {e}\n"+(f"   IT {t}\n" if it else '')
    return o
def put(d,i,t):
    i=i.strip().split()[0].strip(':')
    if i[:1]=='S':
        for u in d['units']:
            if u['id']==i: u['t']['it']=c.tidy(t,'it'); return
    elif i[1:].isdigit() and 0<int(i[1:])<=len(d['labels']):
        e=list(d['labels'])[int(i[1:])-1]; t=t.strip().replace('—',',').replace(' – ',', '); d['labels'][e]=(' ' if e[:1]==' ' else '')+t+(' ' if e[-1:]==' ' else '')
def complaints(d):
    o=''; L=list(d['labels'])
    for i,_,f in d['faults']: o+=f"{d['key']} {i}: {'; '.join(f)}. English: {next(u['en'] for u in d['units'] if u['id']==i)} | yours: {next(u['t'].get('it','') for u in d['units'] if u['id']==i)}\n"
    for e,t,f in d['label_faults']: o+=f"{d['key']} L{L.index(e)+1} [{d['kinds'][e]}]: {'; '.join(f)}. English: {e} | yours: {t}\n"
    return o
def translate(N,m):
    D={n:sk(n) for n in N}; a=gem.gemini(m,S1,'Write the Italian of every S and L line of every video.\n'+''.join(show(d) for d in D.values()),SC1,.5)[0]['videos']
    for v in a:
        d=D.get(v['name'].strip().split()[0])
        if d:
            for x in v['lines']: put(d,x['id'],x['it'])
    for t in range(3):
        n=sum(faults(d) for d in D.values())
        if not n: break
        a=gem.gemini(m,S1,'These lines broke a rule. Write only these lines again, correctly. For a headline half look at the other half too.\n'+''.join(complaints(d) for d in D.values())+'\nFull videos for reference:\n'+''.join(show(d,True) for d in D.values()),SC1,.4)[0]['videos']
        for v in a:
            d=D.get(v['name'].strip().split()[0])
            if d:
                for x in v['lines']: put(d,x['id'],x['it'])
    for d in D.values(): faults(d); d['translator']=m
    return D
def review(N,m):
    D={n:rd(P(n)) for n in N}; a=gem.gemini(m,S2,''.join(show(d,True) for d in D.values()),SC2,.2)[0]['corrections']
    for d in D.values(): d['log']=[]
    for x in a:
        d=D.get(x['name'].strip().split()[0])
        if not d: continue
        o=json.dumps(d['units'])+json.dumps(d['labels']); keep=json.loads(json.dumps([d['units'],d['labels']])); b=faults(d); put(d,x['id'],x['text'])
        ok=faults(d)<=b
        if not ok: d['units'],d['labels']=keep; faults(d)
        d['log'].append(dict(x,applied=ok))
    for t in range(2):
        if not any(d['faults'] or d['label_faults'] for d in D.values()): break
        for v in gem.gemini(m,S1,'These lines break a rule. Write only these lines again, correctly.\n'+''.join(complaints(d) for d in D.values())+'\nFull videos for reference:\n'+''.join(show(d,True) for d in D.values()),SC1,.3)[0]['videos']:
            d=D.get(v['name'].strip().split()[0])
            if d:
                for x in v['lines']: put(d,x['id'],x['it'])
        for d in D.values(): faults(d)
    for d in D.values(): d['reviewed']=m
    return D
git=lambda *a:subprocess.run(['git','-C',R,*a],capture_output=True,text=True)
def save(D,msg):
    with LK:
        for n,d in D.items():
            json.dump(d,open(P(n),'w',encoding='utf8'),ensure_ascii=False,indent=1); ST[n]=2 if d.get('reviewed') else 1
        git('add','shorts_it'); git('commit','-qm',msg)
        for _ in range(8):
            if git('push','-q','origin','HEAD:i18n-results').returncode==0: return
            git('pull','-q','--rebase','origin','i18n-results'); time.sleep(3)
busy=set(); fails={}
if '--left' in sys.argv: print(sum(state(n)<2 for n in O)); sys.exit()
def pick(m):
    with LK:
        if time.time()-PULL[0]>90: git('pull','-q','--rebase','origin','i18n-results'); PULL[0]=time.time()
        A=[n for n in O if n not in busy and fails.get((n,m),0)<2]; r=[n for n in A if state(n)==1 and rd(P(n)).get('translator')!=m]; t=[n for n in A if state(n)==0]
        t=[n for n in t if n not in MINE]
        if r and (len(r)>=8 or not t): j=('review',r[:10])
        elif t: j=('translate',t[:8])
        else: return None
        busy.update(j[1]); return j
def worker(m):
    err=idle=0
    while time.time()-T0<LIMIT and err<4:
        j=pick(m)
        if not j:
            if idle>60: return
            idle+=1; time.sleep(15); continue
        w,N=j; t=time.time()
        try:
            D=(translate if w=='translate' else review)(N,m); save(D,f'Italian clips {w} {N[0]}'); err=0
            print(time.strftime('%T'),m,w,' '.join(N),round(time.time()-t),'s','faults',sum(len(d['faults'])+len(d['label_faults']) for d in D.values()),'corrected' if w!='translate' else '',sum(x['applied'] for d in D.values() for x in d.get('log',[])),flush=True)
        except gem.Quota as e: print(m,'allowance used up:',str(e)[:120],flush=True); return
        except Exception as e:
            err+=1; print(m,w,N[0],type(e).__name__,str(e)[:200],flush=True); time.sleep(15)
            for n in N: fails[(n,m)]=fails.get((n,m),0)+1
        finally:
            with LK: busy.difference_update(N)
        time.sleep(4)
print('to translate',sum(state(n)==0 for n in O),'to read',sum(state(n)==1 for n in O),'ready',sum(state(n)==2 for n in O),flush=True); save({},'Italian clips, earlier texts kept')
TH=[threading.Thread(target=worker,args=(m,)) for m in MODELS]; [t.start() for t in TH]; [t.join() for t in TH]
print('left',sum(state(n)<2 for n in O))
