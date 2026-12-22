import json
TT={l.split('\t')[0]:l.strip().split('\t')[1:] for l in open('/home/claude/w/kit/TITLES.tsv')}
def h(at,l1,l2=None,a2=None,tone=None):
    d={'at':at,'l1':l1}
    if l2: d['l2']=l2
    if a2 is not None: d['l2_at']=a2
    if tone: d['tone']=tone
    return d
def r(text,icon=None,at=None,tone=None,**k):
    d={'text':text,**k}
    if icon: d['icon']=icon
    if at is not None: d['at']=at
    if tone: d['tone']=tone
    return d
def fld(label,value,at,tone=None): d=dict(label=label,value=value,at=at); d.update({'tone':tone} if tone else {}); return d
def n(id,label,icon,x,y,at,**k): return dict(id=id,label=label,icon=icon,x=x,y=y,at=at,**k)
def L(*p): return [dict(a=x.split('-')[0],b=x.split('-')[1]) for x in p]
def ev(t,state,at): return ({'link':t} if '-' in t else {'node':t})|{'state':state,'at':at}
def st(text,at,tone='bad',icon='x'): return dict(text=text,at=at,tone=tone,icon=icon)
def bg(text,size,at,tone=None,mark=None): d=dict(text=text,size=size,at=at); d.update({'tone':tone} if tone else {}); d.update({'mark':mark} if mark else {}); return d
def side(label,value,tone,icon=None,**k): d=dict(label=label,value=value,tone=tone,**k); d.update({'icon':icon} if icon else {}); return d
def S(type,bg=None,say=(),heads=None,part=None,**k):
    d=dict(type=type,say=list(say),**k)
    if bg: d['bg']=bg
    if heads: d['heads']=heads
    if part: d['part']=part
    return d
def cut(id,to=None,fr=None,**k): return {'id':id,**({'to':to} if to else {}),**({'from':fr} if fr else {}),**k}
def V(say,*rows): return S('validate',say=say,rows=[r(*x) for x in rows])
def T(n_,words,big,text,*icons): return S('title','yellow',dur=2.5,n=n_,words=words,band=({'big':big} if big else {})|{'text':text},icons=list(icons))
END={'type':'end','dur':5}
def save(key,kind,title,*sc): th,t=TT[key]; json.dump(dict(title=title,theme=th,next=t,scenes=list(sc)+[END]),open(f'/home/claude/w/kit/boards/{key}_{kind}.json','w'),ensure_ascii=False,indent=0)
