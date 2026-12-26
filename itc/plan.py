"""Which clips are drawn now: text read by a second editor, no open rule fault, not drawn yet with this text, inside the agreed recording ceiling. Author: Flavio Negri."""
import json,os,glob,sys,time,hashlib
sys.path.insert(0,"itc"); import lib
R='res/'; Q=json.load(open('itc/make.json')); rd=lambda f:json.load(open(f)); O=Q.get('names') or [n for n in rd('itc/order.json')]; B=rd('tl/i18n/budget.json'); D=time.strftime('%Y-%m-%d')
V=[rd(f) for f in glob.glob(R+'voice/*/*.json') if '.words.' not in f]; over=D>B['credit']['until'] or B.get('credit_used_up'); used=sum(v['characters'] for v in V if not over or v.get('date','')>(B.get('credit_used_up') or B['credit']['until'])); cap=B['after']['total'] if over else B['credit']['ceiling']
if D>'2026-12-31': sys.exit('the budget is valid until 31 Dec 2026')
J=[]; no={}; cap-=Q.get('keep',1500000)   # room kept for the long films of the other chat
for n in O:
    f=f'{R}shorts_it/{n}.json'
    if len(J)>=Q.get('max',400): break
    if not os.path.exists(f) or not os.path.exists(f'en/{n}.json'): no['no text']=no.get('no text',0)+1; continue
    d=rd(f); w=None
    if not d.get('reviewed') or 'en_sig' not in d: w='not read yet'
    elif any(lib.check(u['en'],u['t'].get('it','')) for u in d['units']) or any(lib.bad_label(e,t,d['kinds'][e]) for e,t in d['labels'].items()): w='open faults'
    o=f'{R}itc/{n}.json'
    if not w and os.path.exists(o) and not Q.get('again') and n not in Q.get('fresh',[]):
        i=rd(o)
        if i.get('text_sig')==hashlib.sha1(json.dumps([d['units'],d['labels']]).encode()).hexdigest()[:12] and 'PASS' in i.get('check',''): w='done'
    if w: no[w]=no.get(w,0)+1; continue
    c=int(sum(len(u['t']['it']) for u in d['units'])*1.7*1.45)+400
    if used+c>cap: no['ceiling']=no.get('ceiling',0)+1; continue
    used+=c; J.append((n,rd(f'en/{n}.json')['engine']))
S=Q.get('size',4); M=[]
for e in('kit','x3','ai'):
    L=[n for n,x in J if x==e]; M+=[dict(names=' '.join(L[i:i+S]),e=e) for i in range(0,len(L),S)]
P={n:i for i,n in enumerate(O)}; M.sort(key=lambda m:P[m['names'].split()[0]]); M=[dict(m,i=i) for i,m in enumerate(M[:250])]
print('m='+json.dumps(M)); print('n=%d'%len(M)); print('layout='+('1' if Q.get('layout') else '0')); print(len(J),'clips in',len(M),'jobs; left out:',no,'characters used',used,file=sys.stderr)
