"""One film in one language: translated storyboard + recorded voice -> pictures. The film builder itself is used unchanged.
python3 make.py KEY LANG RES ENGINE VOICEWORDS OUT.mp4 [check]   RES = results branch, ENGINE = longform folder. Author: Flavio Negri."""
import sys,os,json,re,shutil
key,lang,RES,ENG,WF,OUT=sys.argv[1:7]; CHECK=len(sys.argv)>7
sys.path.insert(0,ENG); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); os.environ.setdefault('EPDIR',ENG+'/ep')
import build,cues
rd=lambda f:json.load(open(f,encoding='utf8'))
FIX={'it':{'Illustrative example':'Esempio illustrativo','Good question':'Bella domanda','AI-generated voice':"Voce generata dall'IA",'Watch next':'Da vedere dopo','Director and Chief Architect, SCAITECHS LTD':'Director and Chief Architect, SCAITECHS LTD','The voice in this video is AI-generated.':"La voce in questo video è generata dall'intelligenza artificiale.",'Worked examples are illustrative.':'Gli esempi sono illustrativi.','Check the vendor documentation for your release.':'Verificate la documentazione del produttore per la vostra versione.','General information only, not professional advice.':'Informazioni generali, non una consulenza professionale.','SCAITECHS LTD accepts no responsibility for errors in, or reliance on, this content.':"SCAITECHS LTD declina ogni responsabilità per errori nei contenuti o per l'uso che ne viene fatto.",'Product names are trademarks of their owners.':'I nomi dei prodotti sono marchi dei rispettivi proprietari.'},
'es':{'Illustrative example':'Ejemplo ilustrativo','Good question':'Buena pregunta','AI-generated voice':'Voz generada por IA','Watch next':'A continuación','The voice in this video is AI-generated.':'La voz de este vídeo está generada por inteligencia artificial.','Worked examples are illustrative.':'Los ejemplos son ilustrativos.','Check the vendor documentation for your release.':'Consulten la documentación del fabricante para su versión.','General information only, not professional advice.':'Información general, no asesoramiento profesional.','SCAITECHS LTD accepts no responsibility for errors in, or reliance on, this content.':'SCAITECHS LTD no se responsabiliza de errores en este contenido ni del uso que se haga de él.','Product names are trademarks of their owners.':'Los nombres de productos son marcas de sus propietarios.'},
'fr':{'Illustrative example':'Exemple illustratif','Good question':'Bonne question','AI-generated voice':'Voix générée par IA','Watch next':'À voir ensuite','The voice in this video is AI-generated.':'La voix de cette vidéo est générée par intelligence artificielle.','Worked examples are illustrative.':'Les exemples sont illustratifs.','Check the vendor documentation for your release.':'Consultez la documentation de l’éditeur pour votre version.','General information only, not professional advice.':'Informations générales, sans valeur de conseil professionnel.','SCAITECHS LTD accepts no responsibility for errors in, or reliance on, this content.':'SCAITECHS LTD décline toute responsabilité en cas d’erreur ou d’utilisation de ce contenu.','Product names are trademarks of their owners.':'Les noms de produits sont des marques de leurs propriétaires.'}}
_f=lambda a:next(x for x in(f'{RES}/{a}_{lang}/{key}.json',f'{RES}/{a}/{key}.json') if os.path.exists(x)); D=rd(_f('texts')); B=rd(_f('boards'))
if os.path.dirname(_f('boards')).endswith(lang): B=dict(texts={a:{lang:b} for a,b in B['texts'].items()},cues={},at=B.get('at',{}))
W=rd(WF); d=f'{ENG}/ep/{key}'; sb=rd(d+'/sb.json'); EN=rd(d+'/words.json')
cues.c.units=lambda k:(D['presenter'],D['units'])   # 25 Dec 2026: the English kept beside the translation already has the later corrections
_,T,C=cues.scan(key,sb,EN); titles={}
for x in ([rd(f'{RES}/boards_{lang}/titles.json')] if os.path.exists(f'{RES}/boards_{lang}/titles.json') else []): titles.update(x)
lost=[t for _,t in T if t not in B['texts']]
if lost: print('texts without translation, storyboard newer than translation:',lost[:5]); sys.exit(3)
VERLAB=re.compile(r'(lowest|highest) OpenShift|OpenShift version|DB2 version|^version of|dual support',re.I)
for s_ in sb['scenes']:
    for x_ in s_.get('items') or []:
        if isinstance(x_,dict) and x_.get('label')=='Pink': x_['color']='pink'
    for x_ in s_.get('items') or []:
        if isinstance(x_,dict) and VERLAB.search(str(x_.get('label',''))) and re.fullmatch(r'\d+\.\d+',str(x_.get('value',''))): x_['ver']=1
out,miss=cues.apply(sb,D['units'],lang,T,C,[re.match(r'\s*',t)[0]+(B.get('at',{}).get(str(p_[1]+1) if p_[0]=='scenes' else 'film',{}).get(t) or B['texts'][t][lang]).strip()+(re.search(r'\s*$',t)[0] if t.strip() else '') for p_,t in T],[B['cues'].get(str(i),{}).get(lang) for i in range(len(C))],titles,W)
print(f'{len(C)} cues, {miss} placed by position')
# 25 Dec 2026: numbers on screen follow the language (1,185 -> it 1.185, es 1185, fr 1 185; 3.5 -> 3,5; versions stay)
TS={'it':'.','es':'.','fr':'\u202f'}[lang]; VER=re.compile(r'^(?:7\.6|8\.\d+|9\.[0-2])$')
def num(x,dec=False):
    if re.fullmatch(r'\d\.\d+E\+\d+',x): return x.replace('.',',')
    if key=='nw_55' and x=='14.3': return x   # an iOS version
    if (dec or x.rstrip().endswith('%')) and re.fullmatch(r'\D{0,2}\d+\.\d+(?:\s?[^\d\s]{0,2})',x) and not VER.match(x): x=x.replace('.',',')
    elif not dec and (re.search(r'[=×%£€$°]',x) or re.match(r'\s*0\.\d',x) or len(re.findall(r'\d+(?:\.\d+)?',x))>2 or re.search(r'(?<![\d.])(?:[2-9]\d|\d{3,})\.\d+(?![\d.])',x)):   # sums and amounts, never a version alone
        x=re.sub(r'(?<![\d.])(\d+)\.(\d+)(?![\d.])',lambda m:m[0] if VER.match(m[0]) and not re.search('[=%£]',x) else m[1]+','+m[2],x) if not re.search(r'\d+\.\d+\.\d',x) else x
    return re.sub(r'\d{1,3}(?:,\d{3})+(?!\d)',lambda m:m[0].replace(',','' if lang=='es' and len(m[0])<6 else TS),x)
def numbers(o,k=''):
    for a in (o if isinstance(o,dict) else range(len(o))):
        v=o[a]; n=a if isinstance(o,dict) else k
        if n=='value' and isinstance(v,str) and re.search(r'\d',v) and not re.fullmatch(r'[\d.,]+',v): o[a]=num(v+'%')[:-1] if not re.search('[A-Za-z]{2}',v) else v; continue   # "+123,456.78", "1,500+"
        if n=='code' or n in cues.SKIP or n=='value' or n=='at' or str(n).endswith('_at'): continue   # values are formatted when drawn
        if n=='unit' and isinstance(v,str) and v.strip() in('m','bn') and lang=='it' and isinstance(o,dict) and (v.strip()=='bn' or re.search('[£$€]',str(o.get('pre',''))) or key in('nw_09','a2_nt02')): o[a]=' mln' if v.strip()=='m' else ' mld'; continue   # millions, not metres
        if n=='vs' and v=='&': o[a]='e'; continue
        if lang=='it' and isinstance(v,str) and re.fullmatch(r'(\d{1,2})(?:[:.](\d\d))? ?([ap])\.?m\.?',v.strip()):
            z=re.fullmatch(r'(\d{1,2})(?:[:.](\d\d))? ?([ap])\.?m\.?',v.strip()); o[a]=f"{int(z[1])%12+12*(z[3]=='p')}:{z[2] or '00'}"; continue
        if n not in('cells','value') and v in('yes','Yes'): o[a]={'it':'sì','es':'sí','fr':'oui'}[lang] if v=='yes' else {'it':'Sì','es':'Sí','fr':'Oui'}[lang]; continue
        if n=='unit' and isinstance(v,str) and v.strip()=='d': o[a]=v.replace('d',{'it':'g','es':'d','fr':'j'}[lang]); continue   # days
        if isinstance(v,(dict,list)): numbers(v,n)
        elif isinstance(v,str) and not re.search('[A-Za-z]{2}',v): o[a]=num(v,n=='cells')
numbers(out['scenes'])
for s_,e_ in zip(out['scenes'],sb['scenes']):   # the badge between two sides: never a double "not", never a bare "to"
    st_=lambda d:[x.get('state') for x in (d or {}).get('items',[]) if isinstance(x,dict)] if isinstance(d,dict) else []
    ti_=lambda d:str(d.get('title','')) if isinstance(d,dict) else ''
    if s_.get('vs') in('non','no','pas','not') and (set(st_(s_.get('left')))=={'bad'} and set(st_(s_.get('right')))=={'ok'} or any(re.match(r'(non|mai|nessun|no|nunca|ne|jamais|pas|aucun)',ti_(s_.get(q_)),re.I) and re.match(r'(non|mai|nessun\w*|no|nunca|ne|jamais|pas|aucune?)\b',ti_(s_.get(q_)),re.I) for q_ in('left','right'))): s_['vs']='vs'
    if e_.get('vs')=='to' and s_.get('vs') in('a','à','to'): s_['vs']='→'
for s_ in out['scenes']:   # photos with large English words: the same lines on a plain ground
    if s_.get('type')=='photo' and s_.get('media') in('media/pixabay_1756278.jpg',): s_['type']='lines'; s_.pop('media'); s_.setdefault('bg','dark')
for n_,d_ in rd(_f('boards')).get('patch',{}).items():   # one value of one scene: {"30":{"right.items.0.state":"ok"}}
    for p_,v_ in d_.items():
        o_=out['scenes'][int(n_)-1]; *h_,z_=p_.split('.')
        for q_ in h_: o_=o_[int(q_) if q_.isdigit() else q_]
        if v_=='__del__': del o_[int(z_) if z_.isdigit() else z_]
        elif v_=='__reverse__': o_[z_].reverse()
        elif isinstance(v_,str) and v_.startswith('__as__ '):   # the same value (a time, mostly) as another place of the scene
            c_=out['scenes'][int(n_)-1]
            for q_ in v_[7:].split('.'): c_=c_[int(q_) if q_.isdigit() else q_]
            o_[int(z_) if z_.isdigit() else z_]=c_
        else: o_[int(z_) if z_.isdigit() else z_]=v_
B_=rd(_f('boards')).get('code',{})                      # ordinary words inside the dark panels: {"scene:line":[English,translation]}
for a_,(e_,v_) in B_.items():
    q_=[int(x) for x in a_.split(':')]; c_=out['scenes'][q_[0]-1].get('code') or []
    if len(c_)>q_[1] and c_[q_[1]].get('text')==e_: c_[q_[1]]['text']=v_
S=out['scenes']; st=out.pop('_starts')
for n,s in enumerate(S): s['start']=-.7 if n==0 else round(W['dur']+.15,2) if s['type']=='end' else st[str(n)]
for n,s in enumerate(S): s['end']=S[n+1]['start'] if n+1<len(S) else round(s['start']+out.get('end_hold',9),2)
short=[n+1 for n,s in enumerate(S) if s['end']-s['start']<1.6]
def clamp(o,a,b):
    if isinstance(o,dict):
        for k,v in o.items():
            if (k=='at' or k.endswith('_at')) and isinstance(v,(int,float)): o[k]=round(min(max(v,a),b),2)
            else: clamp(v,a,b)
    elif isinstance(o,list): [clamp(x,a,b) for x in o]
def order(L):  # items keep the order of the storyboard
    p=-9
    for x in L:
        if isinstance(x,dict) and isinstance(x.get('at'),(int,float)): x['at']=round(max(x['at'],p+.25),2); p=x['at']
for s in S:
    if s['type']=='end': continue
    a=max(0,s['start']); 
    for f in ('items','lines','nodes','cols','rows','code'):
        if isinstance(s.get(f),list) and s['type']!='layers': order(s[f])   # layers are listed from the bottom, spoken in any order
    if s['end']-a>3:                     # 25 Dec 2026: the last thing of a scene stays visible for a moment before the cut
        for f in ('items','lines','nodes','rows'):
            L_=[x for x in (s.get(f) if isinstance(s.get(f),list) else []) if isinstance(x,dict) and isinstance(x.get('at'),(int,float))]
            if s['type']=='layers': L_=sorted(L_,key=lambda x:x['at'])
            for i_,x in enumerate(L_): x['at']=round(max(a+.2+.1*i_,min(x['at'],s['end']-1.7-.35*(len(L_)-1-i_))),2)
    num_=lambda v:isinstance(v,(int,float))
    for f in ('items','nodes','cols'):   # 25 Dec 2026: a tick or cross never comes before its box
        for x in s.get(f) or []:
            if isinstance(x,dict) and num_(x.get('at')):
                for q in ('state_at','ok_at','bad_at','sub_at'):
                    if num_(x.get(q)) and x[q]<x['at']+.35: x[q]=round(x['at']+.35,2)
    if s['type']=='flow':                # nor a line before the two boxes it joins
        at={x.get('id'):x['at'] for x in s['nodes'] if num_(x.get('at'))}
        for k in s.get('links') or []:
            if num_(k.get('at')): k['at']=round(max(k['at'],at.get(k.get('from'),-9)+.1,at.get(k.get('to'),-9)-.1),2)
            if num_(k.get('state_at')) and num_(k.get('at')): k['state_at']=max(k['state_at'],k['at'])
    clamp(s,a+.25 if s['start']>0 else .1,max(a+.3,s['end']-.45))
ch=[dict(title=c['title'],start=S[c['scene']-1]['start']) for c in out['chapters']]; ch[0]['start']=-.7
web=d+'/web'; M=build.media(d,S) if os.path.isdir(ENG+'/lib') else {}
os.makedirs(web,exist_ok=True)
if not M: [s.pop('media',None) for s in S]
for f in os.listdir(ENG+'/r'):
    p=f'{ENG}/r/{f}'
    if os.path.isfile(p):
        if f.endswith('.js'):
            t=open(p,encoding='utf8').read()
            for a,b in sorted(FIX[lang].items(),key=lambda x:-len(x[0])): t=t.replace(a,b.replace("'","’"))
            
            if f=='types.js':
                a=":m.value,U=m.unit"; b="String(x.value).replace(/\\B(?=(\\d{3})+(?!\\d)(?:\\.|$))/g,',')"
                if t.count(a)!=1 or t.count(b)!=1: sys.exit('the drawing code changed: number format not found')
                for w,gap in (('w',34),('1250',30)):   # many long lines: smaller text, so the last one stays above the footer
                    q=f'fs=Math.min(...ff.map(f=>f.fs)),FF=L.map(l=>fit(l.text,{w},fs,2,40))'
                    if t.count(q)!=1: sys.exit('the drawing code changed: big lines not found')
                    t=t.replace(q,q.replace('fs=Math.min(...ff.map(f=>f.fs))',f'fs=RM(L,{w},Math.min(...ff.map(f=>f.fs)),{gap})'))
                t+="\nfunction RM(L,w,fs,gap){const h=z=>L.reduce((a,l)=>{const f=fit(l.text,w,z,2,40);return a+f.n*f.fs*1.06+gap+(l.accent?22:0)},0);while(fs>48&&h(fs)>870)fs-=4;return fs}\n"
                for a_,b_ in (   # 25 Dec 2026, picture check: Italian titles are longer; nothing below may cover their second line
                    ("f=fit(s.title,s.n?max-170:max,fs,2,44);return","f=(z=>z.n==1?z:fit(s.title,s.n?max-170:max,72,2,44))(fit(s.title,s.n?max-170:max,fs,1,62));if(f.n>1)y=46;return"),
                    ("nc<=4&&nr<=3?465:600","nc<=4&&nr<=3?465:nc<=5&&nr<=1?350:600"),("nc<=4&&nr<=3?365:450","nc<=4&&nr<=3?365:nc<=5&&nr<=1?290:450"),   # five boxes in a row all stay visible
                    ("white:'#ffffff',purple:'#5b3fa8'}","white:'#ffffff',purple:'#5b3fa8',pink:'#e0559b'}"),
                    ("h0=Math.min(150,700/n)","h0=Math.min(150,(s.title?655:700)/n)"),
                    ("cy=s.title?570:512,rx=560,ry=280","cy=s.title?592:512,rx=560,ry=s.title?262:280"),
                    ("h=(s.title?740:900)/r","h=(s.title?(s.code_tag?690:740):900)/r"),
                    ("f=fit(full,w-80,n==1?300:n==2?200:140,1,60)","f=fit(full,w-(n<3?180:110),n==1?300:n==2?200:140,1,40)"),
                    ("iw=hz?Math.min(h*.5,84):Math.min(h*.36,120),tw=hz?w-iw-90","iw0=hz?Math.min(h*.5,84):Math.min(h*.36,120),tw=hz?w-iw0-90"),
                    ("let f=fit(label,tw,","let iw=iw0,f=fit(label,tw,"),
                    ("{const room=h-30-(hz?0:iw+14)-(g?g.n*g.fs*1.1+8:0);if(f.n*f.fs*1.06>room)f={...f,fs:Math.max(24,room/(f.n*1.06))}}","for(const F0=f,Z=hz?[1]:[1,.8,.62,.48,.36],l=Z.length,i={v:0};i.v<l;i.v++){iw=iw0*Z[i.v];const room=h-30-(hz?0:iw+14)-(g?g.n*g.fs*1.1+8:0);f=F0.n*F0.fs*1.06>room?{...F0,fs:Math.max(24,room/(F0.n*1.06))}:F0;if(f.fs>=Math.min(40,F0.fs))break}")):
                    if t.count(a_)!=1: sys.exit('the drawing code changed: '+a_[:60])
                    t=t.replace(a_,b_)
                g='g=x.sub?fit(x.sub,mw,48,3,28):null'   # room for the small caption at the bottom
                if t.count(g)!=1: sys.exit('the drawing code changed: columns not found')
                t=t.replace(g,'g=x.sub?fit(x.sub,mw,s.code_tag?38:48,s.code_tag?2:3,s.code_tag?24:28):null')
                t=t.replace(a,":m.value,LT=num?(m.ver?tx:LX(tx,1)):tx,U=m.unit").replace("esc((m.pre||'')+tx+U)","esc((m.pre||'')+LT+U)").replace(b,'LX('+b+',1)')
                t+="\nconst LX=(s,q)=>{s=String(s);if(!q&&/^(7\\.6|8\\.\\d+|9\\.[0-2])$/.test(s))return s;return s.replace(/(\\d)\\.(\\d)/g,'$1\\u0001$2').replace(/\\d{1,3}(?:,\\d{3})+(?!\\d)/g,m=>m.replace(/,/g,"+json.dumps('' if lang=='es' else TS)+")).replace(/\\u0001/g,',')};\n"
            t=t.replace("'en-GB'",f"'{cues.c.LOC[lang]}'"); open(f'{web}/{f}','w',encoding='utf8').write(t)
        else: shutil.copy(p,web)
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/..'); import legal_source as ls   # 1 Jan 2027: the notes card at the end, in this language
if 'notesCard' not in open(web+'/types.js',encoding='utf8').read(): sys.exit('the film builder of long-videos-v5 has no notes card yet: apply its patch first')
json.dump(dict(scenes=S,chapters=ch,media=M,notes=ls.rows(lang),notes_s=ls.NL,voice_note=ls.voice(lang)),open(web+'/sb.json','w'))
json.dump(dict(key=key,lang=lang,title=out['title'],chapters=[dict(at=round(max(0,c['start']+.7),1),title=c['title']) for c in ch],dur=W['dur'],cues=len(C),by_position=miss,short=short),open(OUT+'.json','w'),ensure_ascii=False,indent=1)
if CHECK:
    import cv2,numpy as np; from film import run
    ts=[];lab=[]
    for n,s in enumerate(S):
        L=s['end']-s['start']
        for f in ((.55,.93) if L>4 else (.85,)): ts.append(max(0,s['start']+.7+L*f)); lab.append(n+1)
    ims=[];E=[];k=[0]
    def cb(t,j,au):
        n=lab[k[0]]; k[0]+=1; E.extend(f'scene {n}: {x}' for x in au); im=cv2.resize(cv2.imdecode(np.frombuffer(j,np.uint8),1),(480,270),interpolation=cv2.INTER_AREA); cv2.putText(im,str(n),(425,21),0,.7,(0,255,255),2); ims.append(im)
    run(web,ts,cb,audit=True)
    while len(ims)%6: ims.append(np.zeros_like(ims[0]))
    for q in range(0,len(ims),36): cv2.imwrite(f'{OUT}_{q//36+1}.jpg',np.vstack([np.hstack(ims[i:i+6]) for i in range(q,min(q+36,len(ims)),6)]),[1,84])
    E=list(dict.fromkeys(E)); print(len(S),'scenes, too short:',short,'| layout faults:',len(E)); [print('  ',x) for x in E[:40]]; json.dump(E,open(OUT+'.faults.json','w'))
else:
    from film import render; render(d,S[-1]['end']+.7,OUT,out,int(os.environ.get('PROCS','4')),audio=False); print('drawn',OUT)
