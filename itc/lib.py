"""Texts of one clip: spoken lines per scene and short texts on screen, taken from the storyboard of the live English clip. Author: Flavio Negri."""
import json,re,os,sys,hashlib
sys.path[:0]=[os.path.join(os.getcwd(),p) for p in('tl/i18n','../tl/i18n') if os.path.isdir(p)]
SKIP={'type','bg','icon','icons','tone','media','id','state','node','link','size','to','side','caps','key','mood','moods_','pose','style','skin','hair','top','kind','theme','who','by','role','contact','series','pic','fmt','lib','stock','beats','s','e','winner_','clock','from_'}
FIXED={'Illustrative example':'Esempio illustrativo','General information only':'Solo informazioni generali','General information':'Informazioni generali','Watch next':'Per approfondire','Read next':'Per approfondire','Read the article':'Leggete l’articolo','Free to read on':'Da leggere gratis su','Migration Traps':'Le trappole della migrazione'}
def norm(t):
    import common as c
    return re.sub(r'\bAda\b','Ada',c.norm(t))
def scenes(T):
    """spoken text of every scene of the English clip"""
    S=T['scenes']; cap=[[] for _ in S]
    for x in T['caps']:
        m=(x[0]+x[1])/2; k=next(k for k,z in enumerate(S) if m<z['e'] and (k+1==len(S) or m<S[k+1]['s']+.32)); cap[k].append(x)
    return cap
def strings(T):
    """texts on screen in order of appearance: {english: (kind)}"""
    out={}
    def walk(o,path):
        for k in (o if isinstance(o,dict) else range(len(o))):
            v=o[k]; kk=k if isinstance(k,str) else path[-1] if path else ''
            if isinstance(v,(dict,list)):
                if k in('links','beats','icons','events') and k!='events': continue
                walk(v,path+[kk])
            elif isinstance(v,str) and kk not in SKIP and re.search(r'[A-Za-z]{2}',re.sub(r'<[^>]+>|&\w+;','',v)):
                if kk in('a','b') : continue
                if 'code' in path and kk=='lines': continue
                out.setdefault(v,kk)
    for s in T['scenes']: walk({k:v for k,v in s.items()},[s['type']])
    for k in('title','note'):
        if T.get(k) and T[k] not in FIXED: out.setdefault(T[k],k)
    return out
def en_sig(T): return hashlib.sha1(json.dumps([[' '.join(q[2] for q in c) for c in scenes(T)],list(strings(T))],ensure_ascii=False).encode()).hexdigest()[:12]
def limit(e,k):
    return 34 if k=='note' and len(e)<34 else 24 if k in('l1','l2') else max(len(e)+6,int(len(e)*1.45)+2)
def check(en,t):
    import common as c
    f=c.check(en,t,'it')
    if re.search(r'\bMark (it|the|them|each|a|every|your|that|this|as)\b',en): f=[x for x in f if not x.startswith('"Mark"')]
    return f
def hard(e,k): return limit(e,k) if k in('l1','l2') else max(len(e)+10,int(len(e)*1.75)+2)   # whether it really fits is measured on the drawing
def bad_label(e,t,k):
    import common as c
    f=[]; n=len(re.sub(r'<[^>]+>','',t)); m=max(hard(e,k),len(re.sub(r'<[^>]+>','',e)))
    if not t.strip(): return ['empty']
    if n>m: f.append(f'{n} characters, at most {m}')
    if re.sub(r'\D','',t)!=re.sub(r'\D','',e): f.append('digits differ from the English')
    for w in c.terms_in(e):
        if w not in('Word','Excel','Mark','Fabric') and not re.search(r'(?<!\w)'+re.escape(re.sub(r'(?<=[A-Z])s$','',w))+r's?(?!\w)',t): f.append(f'"{w}" must stay')
    if re.findall('<[^>]+>',t)!=re.findall('<[^>]+>',e): f.append('tags differ')
    if (e[:1]==' ')!=(t[:1]==' ') or (e[-1:]==' ')!=(t[-1:]==' '): f.append('keep the space at the start or end')
    if re.search(r'\b(tu|tuo|tua|tuoi|tue|puoi|devi)\b',t): f.append('use "voi"')
    return f
def skeleton(name,T,pres):
    U=[dict(id=f'S{i+1}',part=1,spk='P',sect=False,en=norm(' '.join(q[2] for q in c)),t={}) for i,c in enumerate(scenes(T)) if c]
    return dict(key=name,presenter=pres,en_sig=en_sig(T),units=U,labels={e:'' for e in strings(T)},kinds=strings(T))
