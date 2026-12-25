"""Italian clip texts written or read by a person or a Claude helper instead of Gemini. Author: Flavio Negri.
agent.py show NAME...            English lines and limits (with the Italian, when it exists)
agent.py put FILE BY             writes the texts of FILE (### NAME, then lines "S1 = ..." or "L3 = ...") and lists the broken rules
agent.py read BY NAME:N...       marks clips as read by the second reader BY, with N corrections; refused while a rule is broken or when BY wrote it"""
import sys,os,json,re
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0,'itc'); import lib,common as c
rd=lambda f:json.load(open(f,encoding='utf8')); P=rd('itc/presenters.json'); F=lambda n:f'res/shorts_it/{n}.json'
def get(n):
    k=lib.skeleton(n,rd(f'en/{n}.json')['timed'],P.get(n.rsplit('_',1)[0],'Ada'))
    if os.path.exists(F(n)):
        d=rd(F(n))
        if d.get('en_sig')==k['en_sig']: return d
    return k
def faults(d):
    d['faults']=[[u['id'],'it',f] for u in d['units'] for f in [lib.check(u['en'],u['t'].get('it',''))] if f]
    d['label_faults']=[[e,t,f] for e,t in d['labels'].items() for f in [lib.bad_label(e,t,d['kinds'][e])] if f]; return d['faults']+d['label_faults']
def save(n,d): os.makedirs('res/shorts_it',exist_ok=True); json.dump(d,open(F(n),'w',encoding='utf8'),ensure_ascii=False,indent=1)
a=sys.argv
if a[1]=='show':
    for n in a[2:]:
        d=get(n); print(f"\n### {n}  (presenter {'a man' if d['presenter']=='Mark' else 'a woman'})")
        for u in d['units']: print(f"{u['id']} EN {u['en']}"); u['t'].get('it') and print(f"   IT {u['t']['it']}")
        for i,(e,t) in enumerate(d['labels'].items()): print(f"L{i+1} [{d['kinds'][e]}, max {max(lib.limit(e,d['kinds'][e]),len(e)) if len(e)>12 else max(len(e)+3,8)}] EN {e}"); t and print(f"   IT {t}")
elif a[1]=='put':
    n=None; D={}
    for l in open(a[2],encoding='utf8'):
        l=l.rstrip('\n')
        if l.startswith('### '): n=l[4:].split()[0]; D[n]=get(n); continue
        m=re.match(r'([SL])(\d+) ?= ?(.*)$',l)
        if not m or not n: continue
        d=D[n]; t=m[3].strip()
        if m[1]=='S':
            for u in d['units']:
                if u['id']=='S'+m[2]: u['t']['it']=c.tidy(t,'it')
        else:
            e=list(d['labels'])[int(m[2])-1]; d['labels'][e]=(' ' if e[:1]==' ' else '')+t.replace('—',',').replace(' – ',', ')+(' ' if e[-1:]==' ' else '')
    for n,d in D.items():
        f=faults(d); d.setdefault('translator',a[3])
        save(n,d); print(n,'OK' if not f else f'{len(f)} broken rules'); L=list(d['labels'])
        for x in d['faults']: print('  ',x[0],x[2])
        for x in d['label_faults']: print('  ',f"L{L.index(x[0])+1}",x[2],'|',x[1])
elif a[1]=='read':
    for x in a[3:]:
        n,k=x.rsplit(':',1); d=rd(F(n))
        if faults(d): print(n,'REFUSED: a rule is broken'); continue
        if d.get('translator')==a[2]: print(n,'REFUSED: the writer cannot be the second reader'); continue
        d['reviewed']=a[2]; d['log']=d.get('log',[])+[dict(reader=a[2],corrections=int(k))]; save(n,d); print(n,'read')
