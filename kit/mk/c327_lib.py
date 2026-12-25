import json
import os; K=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TT={l.split('\t')[0]:l.strip().split('\t')[1:] for l in open(f'{K}/TITLES.tsv')}
def hd(a):
    o=[]
    for x in a:
        d=dict(at=x[0],l1=x[1],l2=x[2],l2_at=x[3])
        if len(x)>4: d['tone']=x[4]
        o.append(d)
    return o
def S(t,bg,say,heads=None,part=None,**k):
    d=dict(type=t,say=say if isinstance(say,list) else say.split(),**k)
    if bg: d['bg']=bg
    if heads: d['heads']=hd(heads)
    if part: d['part']=part
    return d
def R(text,icon,at,tone=None,sub=None,**k):
    d=dict(text=text,icon=icon,at=at,**k)
    if tone: d['tone']=tone
    if sub: d['sub']=sub
    return d
def N(id,label,icon,x,y,at,tone=None,w=None,**k):
    d=dict(id=id,label=label,icon=icon,x=x,y=y,at=at,**k)
    if tone: d['tone']=tone
    if w: d['w']=w
    return d
def L(a,b,at): return dict(a=a,b=b,at=at)
def E(t,state,at,label=None):
    d=({'link':t} if '-' in t else {'node':t})|dict(state=state,at=at)
    if label: d['label']=label
    return d
def P(text,at=.5,icon='lightbulb',tone='main',**k): return dict(text=text,at=at,icon=icon,tone=tone,**k)
INV=P('Invented example')
def ST(text,at,tone='bad',icon='x'): return dict(text=text,at=at,tone=tone,icon=icon)
def C(id,fr=None,to=None,**k):
    d=dict(id=id,**k)
    if fr: d['from']=fr
    if to: d['to']=to
    return d
def V(say,*rows,**k): return S('validate',None,say,rows=[R(*r) for r in rows],**k)
def T(n,words,band,*ic): return S('title','yellow',[],dur=2.5,n=n,words=words,band={'text':band},icons=list(ic))
def VS(say,a,b,ask,ask_at,**k):
    A=dict(label=a[0],value=a[1],tone=a[2],icon=a[3],count=False); B=dict(label=b[0],value=b[1],tone=b[2],count=False)
    return S('versus','deep',say,a=A,b=B,ask=ask,ask_at=ask_at,**k)
def BIG(media,say,*lines,**k): return S('big',k.pop('bg','deep'),say,media=media,lines=[dict(text=l[0],size=l[1],at=l[2],**({'tone':l[3]} if len(l)>3 else {})) for l in lines],hold=k.pop('hold',.6),**k)
def side(title,icon,tone,at,*pts): return dict(title=title,icon=icon,tone=tone,at=at,points=[dict(text=p[0],tone=p[1],at=p[2]) for p in pts])
def save(key,kind,title,*sc,note=None):
    th,t=TT[key]; json.dump(dict(title=title,theme=th,next=t,**({'note':note} if note else {}),scenes=list(sc)+[dict(type='end',dur=5)]),open(f'{K}/boards/{key}_{kind}.json','w'),ensure_ascii=False,indent=0)
