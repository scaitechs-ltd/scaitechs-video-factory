"""Translate and review every script with the free daily allowance of all available models, one worker per model.
python3 i18n/texts.py RESDIR   reads i18n/texts_queue.json {"keys":[...]}; finished work is pushed as it is done. Author: Flavio Negri."""
import os,sys,json,time,threading,subprocess,re,collections
import gem,common as c,brief
R=sys.argv[1]; Q=json.load(open('texts_queue.json')); LOCK=threading.RLock(); T0=time.time(); LIMIT=Q.get('minutes',300)*60
MODELS=Q.get('models') or ['gemini-3.8-flash','gemini-3.7-flash','gemini-4-helium','gemini-4-argon','gemini-4-carbon','gemini-4-hydrogen','gemini-4-neon','gemini-3.6-flash','gemini-3.5-flash','gemini-3-flash-preview','gemini-flash-latest']
WEAK=Q.get('weak',[])   # the light models approve everything (22 Dec): not used as reviewers
path=lambda k:f'{R}/texts/{k}.json'
def git(*a): return subprocess.run(['git','-C',R,*a],capture_output=True,text=True)
def save(k,d,msg):
    with LOCK:
        os.makedirs(R+'/texts',exist_ok=True); json.dump(d,open(path(k),'w'),ensure_ascii=False,indent=1); git('add','texts'); git('commit','-qm',msg)
        for _ in range(8):
            if git('push','-q','origin','HEAD:i18n-results').returncode==0: return
            git('pull','-q','--rebase','origin','i18n-results'); time.sleep(3)
import language_tool_python as lt
LT={l:lt.LanguageTool({'it':'it','es':'es','fr':'fr'}[l]) for l in c.LANG}; LL=threading.Lock()
SKIP=re.compile(r'WHITESPACE|TYPOGR|QUOTES|UPPERCASE_SENTENCE|COMMA_PAREN|APOS|FRENCH_WHITESPACE|ESPACE|REPEATED|REP_|STYLE|DASH|ELLIPSIS')
def grammar(t,l):
    out=[]
    with LL:
        try: M=LT[l].check(t)
        except Exception as e: print('grammar tool',repr(e)[:100]); return out
    for m in M:
        rid=getattr(m,'rule_id',None) or m.ruleId; w=t[m.offset:m.offset+(getattr(m,'error_length',None) or m.errorLength)]
        if SKIP.search(rid) or m.category in('STYLE','REDUNDANCY','TYPOGRAPHY','CASING','PUNCTUATION'): continue
        if m.category in('TYPOS','MISSPELLING') or 'MORFOLOGIK' in rid or 'SPELL' in rid:
            if re.search(r'[A-Z0-9]',w) or w.lower() in Q.get('ok_words',[]): continue
            out.append(f'spelling? "{w}"')
        else: out.append(f'{m.message[:110]} -> "{w}"')
    return out
RS={'type':'OBJECT','properties':{'fixes':{'type':'ARRAY','items':{'type':'OBJECT','properties':{'id':{'type':'STRING'},'lang':{'type':'STRING','enum':['it','es','fr']},'severity':{'type':'STRING','enum':['major','minor']},'why':{'type':'STRING'},'fix':{'type':'STRING'}},'required':['id','lang','severity','why','fix']}},'verdict_it':{'type':'INTEGER'},'verdict_es':{'type':'INTEGER'},'verdict_fr':{'type':'INTEGER'}},'required':['fixes','verdict_it','verdict_es','verdict_fr']}
def do_translate(k,m):
    S,U=brief.translate([k]); a,_=gem.gemini(m,S,U,brief.SCHEMA); pres,u=c.units(k); A={x['id'].split(':')[-1].split()[0]:x for x in a['items']}; miss=[x['id'] for x in u if x['id'] not in A]
    if miss: raise RuntimeError(f'missing paragraphs {miss[:5]}')
    for x in u: x['t']={l:c.tidy(A[x['id']][l],l) for l in c.LANG}
    f=f'{R}/texts_it/{k}.json'          # Italian already written and reviewed: kept as it is
    if os.path.exists(f):
        I={x['id']+x['h']:x['t']['it'] for x in json.load(open(f))['units']}
        for x in u: x['t']['it']=I.get(x['id']+x['h'],x['t']['it'])
    return dict(key=k,presenter=pres,translator=m,stage='translated',units=u)
def do_review(d,m):
    n=0; L=[]
    for u in d['units']:
        L.append(f"\n{u['id']}{' (colleague)' if u['spk']=='C' else ''}\nEN {u['en']}")
        for l in c.LANG:
            f=c.check(u['en'],u['t'][l],l)+grammar(u['t'][l],l); L.append(f"{l.upper()} {u['t'][l]}"+(f"\n   automatic remark on {l}: {'; '.join(f)}" if f else ''))
    S=f"""You are three merciless native editors, Italian, Spanish (Spain) and French, and an IBM Maximo, MRI Evolution and database expert. A narration was translated from English; your corrected text goes straight to recording and nobody will read it again before millions of viewers hear it.
Compare every paragraph with the English in all three languages. Correct: wrong, missing or added meaning (who does what, negations, conditions, numbers, order), wrong technical term, grammar and agreement, gender of the presenter ({d['presenter']}), a phrase no native would say aloud, literal idioms, inconsistency of the same term within the video, English words that should have been translated, sentences too long to speak in one breath. Automatic remarks may be false alarms: judge them.
Leave good paragraphs alone and do not list them: no changes for taste. In "fix" give the complete corrected paragraph. "why" in English, at most 15 words. Finally score each language 1 to 10 after your corrections.
"""+brief.RULES
    a,_=gem.gemini(m,S,f"VIDEO {d['key']}\n"+'\n'.join(L),RS,.2); by={u['id']:u for u in d['units']}; log=[]
    for x in a['fixes']:
        u=by.get(x['id'].split(':')[-1].split()[0]); l=x['lang']; new=c.tidy(x['fix'],l)
        if not u or not new or new==u['t'][l]: continue
        bad=c.check(u['en'],new,l); old=c.check(u['en'],u['t'][l],l); ok=len(bad)<=len(old)
        log.append(dict(id=u['id'],lang=l,severity=x['severity'],why=x['why'][:160],before=u['t'][l],after=new,applied=ok,**({} if ok else {'refused':bad})))
        if ok: u['t'][l]=new
    r=dict(model=m,scores={l:a['verdict_'+l] for l in c.LANG},major=sum(x['severity']=='major' for x in log),minor=sum(x['severity']=='minor' for x in log),log=log); d.setdefault('reviews',[]).append(r)
    d['faults']=[[u['id'],l,f] for u in d['units'] for l in c.LANG for f in [c.check(u['en'],u['t'][l],l)] if f]
    d['stage']=f"reviewed{len(d['reviews'])}"; return d
def load(k):
    if not os.path.exists(path(k)): return None
    d=json.load(open(path(k))); by={u['id']:u for u in d['units']}
    for r in reversed(d.get('reviews',[])):          # changes made by a light model are taken back
        if 'lite' in r['model'] or 'gemma' in r['model']:
            for x in r['log']:
                if x.get('applied') and by[x['id']]['t'][x['lang']]==x['after']: by[x['id']]['t'][x['lang']]=x['before']
    d['reviews']=[r for r in d.get('reviews',[]) if 'lite' not in r['model'] and 'gemma' not in r['model']]
    for u in d['units']: u['t']={l:c.tidy(u['t'][l],l) for l in c.LANG}
    return d
def fresh(k,d): return d and [(u['id'],u['h']) for u in d['units']]==[(u['id'],u['h']) for u in c.units(k)[1]]
WANT=Q.get('reviews',2); busy=set(); dead={}
def pick(m):
    with LOCK:
        jobs=[]
        for i,k in enumerate(Q['keys']):
            if k in busy: continue
            d=load(k)
            if not fresh(k,d):
                if m not in WEAK: jobs.append((1,i,'translate',k,None))
            else:
                rv=d.get('reviews',[])
                if m in [d['translator']]+[r['model'] for r in rv]: continue
                # a second review is needed only when the first one still found serious faults
                if not rv: jobs.append((0,i,'review',k,d))
                elif len(rv)<WANT and (rv[-1]['major']>0 or min(rv[-1]['scores'].values())<9): jobs.append((2,i,'review',k,d))
        if not jobs: return None
        j=min(jobs,key=lambda x:x[:2]); busy.add(j[3]); return j
def left(): return [k for k in Q['keys'] if not fresh(k,load(k)) or not load(k).get('reviews')]
def worker(m):
    err=0; idle=0
    while time.time()-T0<LIMIT and err<4:
        j=pick(m)
        if not j:
            if not busy or idle>40: return
            idle+=1; time.sleep(20); continue
        _,_,what,k,d=j; t=time.time()
        try:
            d=do_translate(k,m) if what=='translate' else do_review(d,m)
            save(k,d,f'{what} {k}'); r=d.get('reviews',[{}])[-1]; print(f"{time.strftime('%T')} {m} {what} {k} {time.time()-t:.0f}s",(r.get('scores'),r.get('major'),r.get('minor'),'faults',len(d['faults'])) if what=='review' else '',flush=True); err=0
        except gem.Quota as e: print(m,'allowance used up:',str(e)[:140],flush=True); dead[m]=1; return
        except Exception as e: err+=1; print(m,what,k,type(e).__name__,str(e)[:200],flush=True); time.sleep(20)
        finally:
            with LOCK: busy.discard(k)
        time.sleep(6)
TH=[threading.Thread(target=worker,args=(m,)) for m in MODELS+WEAK]; [t.start() for t in TH]; [t.join() for t in TH]
print('not finished:',left(),'| models used up:',list(dead))
