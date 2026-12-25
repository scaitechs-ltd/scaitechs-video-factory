"""Short notation for the storyboards of nw_301 to nw_313."""
import json,os,re
K=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TT={l.split('\t')[0]:l.rstrip('\n').split('\t')[1:] for l in open(K+'/TITLES.tsv')}
c=lambda x:float(x) if re.fullmatch(r'-?\d*\.?\d+',x) and not x.isdigit() else (float(x) if x=='0' else x)   # "0.4" = seconds, "40" = the spoken word 40
def H(s):
    o=[]
    for l in s.strip().split('\n'):
        a,l1,l2,b,*t=[x.strip() for x in l.split('|')]+['']*0
        d=dict(at=c(a),l1=l1,l2=l2,l2_at=c(b))
        if t and t[0]: d['tone']=t[0]
        o.append(d)
    return o
def R(s,**kw):
    o=[]
    for l in s.strip().split('\n'):
        f=[x.strip() for x in l.split('|')]+['']*5
        d=dict(text=f[0])
        if f[1]: d['icon']=f[1]
        d['at']=c(f[2])
        if f[3]: d['to' if f[3] in 'ab' else 'tone']=f[3]
        if f[4]: d['sub']=f[4]
        o.append(d)
    return o
def says(s): return [dict(who=int(a),text=t,at=c(x),**({'tone':z} if z else {})) for a,t,x,z in ([y.strip() for y in (l+'|').split('|')][:4] for l in s.strip().split('\n'))]
def st(s): t,i,a,z=[x.strip() for x in s.split('|')]; return dict(text=t,icon=i,at=c(a),tone=z)
def N(s):
    o=[]
    for l in s.strip().split('\n'):
        f=[x.strip() for x in l.split('|')]+['']*4; d=dict(id=f[0],label=f[1],icon=f[2],x=float(f[3]),y=float(f[4]),at=c(f[5]))
        if f[6]=='db': d['type']='db'; d.pop('icon')
        elif f[6]: d['tone']=f[6]
        if f[7]: d['w']=int(f[7])
        if f[8]: d['sub']=f[8]
        o.append(d)
    return o
def LK(s): return [dict(a=x.split('-')[0],b=x.split('-')[1].split('@')[0],**({'at':c(x.split('@')[1])} if '@' in x else {})) for x in s.split()]
def EV(s):
    o=[]
    for l in s.strip().split('\n'):
        f=[x.strip() for x in l.split('|')]+['']; d={'link' if '-' in f[0] else 'node':f[0],'state':f[1],'at':c(f[2])}
        if f[3]: d['label']=f[3]
        o.append(d)
    return o
def BIG(s): return [dict(text=f[0],size=f[1],at=c(f[2]),**({'tone':f[3]} if f[3] else {})) for f in ([y.strip() for y in (l+'|').split('|')][:4] for l in s.strip().split('\n'))]
def BAR(s): return [dict(label=f[0],value=float(f[1]),text=f[2],at=c(f[3]),tone=f[4]) for f in ([y.strip() for y in l.split('|')] for l in s.strip().split('\n'))]
def CUES(*a): return [dict(at=x) for x in a]
def P(s): return [dict(text=t,icon=i,at=c(a),tone=z or 'white') for t,i,a,z in ([x.strip() for x in (l+'|').split('|')][:4] for l in s.strip().split('\n'))]
def SAY(s):
    if isinstance(s,(list,tuple)): return list(s)
    return s.split()
def S(type,bg,say,heads=None,part=None,**k):
    d=dict(type=type,say=SAY(say),bg=bg,**k)
    if heads: d['heads']=H(heads)
    if part: d['part']=part
    return d
def V(say,rows): return dict(type='validate',say=SAY(say),rows=[{k:v for k,v in r.items() if k in('text','icon','at')} for r in R(rows)])
def T(n,words,text,icons,big=None): return dict(type='title',say=[],bg='yellow',dur=2.5,n=str(n),words=words,band=({'big':big} if big else {})|{'text':text},icons=icons.split())
END=dict(type='end',dur=5)
ANA=dict(skin='#e8b48c',hair='#5b3a24',style='bob',top='#20B79F'); BEN=dict(skin='#8d5a3b',hair='#1d1512',style='short',top='#6A48C9',glasses=True)
CLEO=dict(skin='#c98d63',hair='#2b1c16',style='curly',top='#E0A100'); GRAN=dict(skin='#f0c6a4',hair='#c9ccd6',style='bun',top='#B3261E',glasses=True)
SITE=dict(skin='#d9a07a',style='helmet',top='#E5533D',hair='#4a3428'); OTTO=dict(skin='#f0c6a4',hair='#8a5a2b',style='short',top='#0F6CBD'); LIN=dict(skin='#eec39a',hair='#1b1b22',style='bun',top='#1FA56B')
def who(*p,arm=()): return [dict(x,**({'arm':True} if i in arm else {})) for i,x in enumerate(p)]
def save(key,kind,title,*sc):
    th,t=TT[key]; json.dump(dict(title=title,theme=th,next=t,scenes=list(sc)+[END]),open(f'{K}/boards/{key}_{kind}.json','w'),ensure_ascii=False,indent=1)
