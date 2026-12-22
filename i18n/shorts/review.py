"""Second editor for the shorts and reels on Gemini's free allowance. Corrections are applied only when they pass the rule checks.
python3 i18n/shorts/review.py RESDIR LANG... [--left]   Author: Flavio Negri."""
import os,sys,json,re,time,glob,subprocess
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); import gem,pool,brief,common as c
R=sys.argv[1]; LS=[x for x in sys.argv[2:] if x[0]!='-']; T0=time.time(); rd=lambda f:json.load(open(f,encoding='utf8'))
G={}
for l in LS:
    F=sorted(glob.glob(f'{R}/shorts_{l}/*.json')); 
    for i in range(0,len(F),6): G[f'{l}-{i//6+1:02d}']=(l,F[i:i+6])
left=[k for k,(l,F) in G.items() if any(not rd(f).get('reviewed') for f in F)]
if '--left' in sys.argv: print(len(left)); sys.exit()
NAME={'it':'Italian','es':'Spanish of Spain','fr':'French of France'}
S="""You are a merciless independent native editor of {L} and an IBM Maximo / MRI Evolution / database expert. The owner cannot read this language, so you are the last pair of eyes before recording. You get vertical videos: S lines are spoken, one per scene; L lines are short on-screen labels in order of appearance, and headline labels come in pairs of consecutive lines that must read together as one sentence. Compare every line with its English. Report ONLY real faults: wrong or missing meaning, numbers, wrong technical term, grammar, agreement across two headline halves, wrong form of address, fragments that make no sense, calques, English left untranslated without need. Never for taste. For each give name, id, the complete corrected line (labels as short as the present one, a headline half at most 24 characters, HTML tags kept) and the reason. An empty list is a valid answer only if the text is truly perfect.
"""+brief.RULES
SC={'type':'OBJECT','properties':{'corrections':{'type':'ARRAY','items':{'type':'OBJECT','properties':{x:{'type':'STRING'} for x in('name','id','text','why')},'required':['name','id','text','why']}}},'required':['corrections']}
def work(k,m):
    l,F=G[k]; D={rd(f)['key']:(f,rd(f)) for f in F}; b=''
    for n,(f,d) in D.items():
        b+=f'\n### {n}\n'+'\n'.join(f"{u['id']} EN {u['en']}\n   {l.upper()} {u['t'][l]}" for u in d['units'])+'\n'+'\n'.join(f'L{i+1} EN {a}\n   {l.upper()} {t}' for i,(a,t) in enumerate(d['labels'].items()))+'\n'
    a=gem.gemini(m,S.replace('{L}',NAME[l]),b,SC,.2)[0]['corrections']; log=[]
    for x in a:
        if x['name'] not in D: continue
        d=D[x['name']][1]; t=x['text'].strip(); i=x['id'].strip(); ok=False
        if i[:1]=='S':
            for u in d['units']:
                if u['id']==i: t=c.tidy(t,l); ok=len(c.check(u['en'],t,l))<=len(c.check(u['en'],u['t'][l],l)) and .5<len(t)/max(1,len(u['t'][l]))<1.4; old=u['t'][l]; u['t'][l]=t if ok else old
        elif i[1:].isdigit() and 0<int(i[1:])<=len(d['labels']):
            e=list(d['labels'])[int(i[1:])-1]; old=d['labels'][e]; ok=len(t)<=max(len(old)+4,len(e)*1.35+3) and re.sub(r'\D','',t)==re.sub(r'\D','',old) and all(re.search(r'(?<!\w)'+re.escape(w)+r's?(?!\w)',t) for w in c.terms_in(e) if w not in('Word','Excel')) and re.findall('<[^>]+>',t)==re.findall('<[^>]+>',old)
            if ok: d['labels'][e]=t
        else: continue
        log.append(dict(x,old=old,applied=ok))
    for f,d in D.values(): d['reviewed']=m; json.dump(d,open(f,'w',encoding='utf8'),ensure_ascii=False,indent=1)
    for _ in range(9):
        if subprocess.run(['git','-C',R,'add',f'shorts_{l}']).returncode==0: break
        time.sleep(2)
    return dict(key=k,model=m,corrections=log)
jobs=lambda m:(k for k,(l,F) in G.items() if any(not rd(f).get('reviewed') for f in F))
pool.run(R,'shorts_reviews',jobs,work,340*60,T0,lambda o:f"{sum(x['applied'] for x in o['corrections'])} corrected of {len(o['corrections'])}")
