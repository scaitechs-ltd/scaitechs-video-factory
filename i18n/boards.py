"""On-screen text and cue words of every storyboard in three languages, on the free allowance. python3 i18n/boards.py RESDIR BOARDSRC
BOARDSRC = checkout of the film builder's branch. Same worker pool as texts.py. Author: Flavio Negri."""
import os,sys,json,time,threading,hashlib,re
sys.path.insert(0,'film'); R,SRC=sys.argv[1:3]; Q=json.load(open('boards_queue.json')); T0=time.time(); LIMIT=Q.get('minutes',300)*60
import gem,common as c,brief,cues,pool
S="""You localise the on-screen text of motion-graphics training videos into Italian, Spanish (Spain) and French. You get the narration (English and the three final translations) and two lists.
TEXTS: short labels shown on screen while the voice speaks. Translate each into a label a native designer would put on screen: as short as the English or shorter where possible, never more than 15% longer plus 3 characters, same capitalisation style (sentence case, not Title Case), no final full stop unless the English has one. Use exactly the terms of the translated narration. A text identical to a product, table, field, code or SQL word stays as it is.
CUES: English words spoken at a certain moment in the paragraph named. For each language give the 1 to 4 consecutive words of the TRANSLATED paragraph that carry the same idea, copied character for character from it. If the idea is not there, give the nearest words.
Numbers: digits stay digits, but thousands and decimals follow the language (1,900 -> it 1.900, es 1900, fr 1 900; 0.5 -> 0,5), except versions such as 7.6.1.
"""+brief.RULES
IT={'type':'ARRAY','items':{'type':'OBJECT','properties':{'n':{'type':'INTEGER'},'it':{'type':'STRING'},'es':{'type':'STRING'},'fr':{'type':'STRING'}},'required':['n','it','es','fr']}}
SC={'type':'OBJECT','properties':{'texts':IT,'cues':IT},'required':['texts','cues']}
rd=lambda f:json.load(open(f))
def src(k): return rd(f'{SRC}/longform/ep/{k}/sb.json'),rd(f'{SRC}/longform/ep/{k}/words.json')
def ready(k):
    f=f'{R}/texts/{k}.json'
    if not os.path.exists(f) or not os.path.exists(f'{SRC}/longform/ep/{k}/sb.json'): return None
    d=rd(f); return d if [r for r in d.get('reviews',[]) if 'lite' not in r['model'] and 'gemma' not in r['model']] else None
def sig(k,d): return hashlib.sha1((json.dumps(src(k)[0],sort_keys=True)+json.dumps([u['t'] for u in d['units']],sort_keys=True)).encode()).hexdigest()[:12]
def faults(en,x):
    f=[]
    for l in c.LANG:
        v=x[l].strip()
        if not v: f.append(l+' empty')
        if len(v)>max(len(en)*1.35+4,len(en)+6): f.append(f'{l} too long ({len(v)} for {len(en)})')
        for w in c.terms_in(en):
            if w not in('Word','Excel') and not re.search(r'(?<!\w)'+re.escape(w)+r's?(?!\w)',v): f.append(f'{l} lost {w}')
    return f
def ask(m,U,texts,qs,d,extra=''):
    P='\n'.join(f"{u['id']} EN {u['en']}\n   IT {u['t']['it']}\n   ES {u['t']['es']}\n   FR {u['t']['fr']}" for u in d['units'])
    body=f"NARRATION\n{P}\n\nTEXTS\n"+'\n'.join(f'{n} | {t}' for n,t in texts)+"\n\nCUES\n"+'\n'.join(f'{n} | {p} | {q}' for n,q,p in qs)+extra+'\nReturn JSON {"texts":[{"n","it","es","fr"}...],"cues":[{"n","it","es","fr"}...]}, every number present.'
    return gem.gemini(m,S,body,SC,.3)[0]
def work(k,m):
    d=ready(k); sb,w=src(k); U,texts,qs=cues.scan(k,sb,w); uniq=list(dict.fromkeys(t for _,t in texts)); C=[(i,q[1],q[2]) for i,q in enumerate(qs) if q[0][-1]!='from' or q[3]>.02]
    a=ask(m,U,list(enumerate(uniq)),C,d); TX={x['n']:x for x in a['texts']}; CU={x['n']:x for x in a['cues']}
    bad=[(n,t) for n,t in enumerate(uniq) if n not in TX or faults(t,TX[n])]; miss=[q for q in C if q[0] not in CU]
    if bad or len(miss)>5:
        ex='\n\nFor these texts the last answer was wrong, write them again: '+'; '.join(f"{n}: {', '.join(faults(t,TX[n])) if n in TX else 'missing'}" for n,t in bad[:80])
        b=ask(m,U,bad,miss,d,ex); [TX.__setitem__(x['n'],x) for x in b['texts'] if x['n']<len(uniq) and (x['n'] not in TX or len(faults(uniq[x['n']],x))<len(faults(uniq[x['n']],TX[x['n']])))]; [CU.__setitem__(x['n'],x) for x in b['cues']]
    if [n for n in range(len(uniq)) if n not in TX]: raise RuntimeError('texts missing')
    return dict(key=k,sig=sig(k,d),model=m,texts={t:{l:TX[n][l].strip() for l in c.LANG} for n,t in enumerate(uniq)},cues={str(n):{l:CU[n][l] for l in c.LANG} for n in CU},faults=[[t,faults(t,TX[n])] for n,t in enumerate(uniq) if faults(t,TX[n])])
def jobs(m):
    for k in Q['keys']:
        d=ready(k)
        if not d: continue
        f=f'{R}/boards/{k}.json'
        if os.path.exists(f) and rd(f)['sig']==sig(k,d): continue
        yield k
pool.run(R,'boards',jobs,work,LIMIT,T0,lambda o:f"{len(o['texts'])} texts, {len(o['faults'])} to look at")
