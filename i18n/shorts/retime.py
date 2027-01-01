"""One short or reel in one language: the finished English timing is moved onto the new voice and the texts are replaced.
python3 retime.py NAME LANG KIT RES VOICEDIR   -> KIT/timed/NAME.json, KIT/../a4/KEY/x_part1.mp3, KIT/r/kit.js in the language. Author: Flavio Negri."""
import sys,os,json,re,copy,glob,difflib
name,lang,KIT,RES,VD=sys.argv[1:6]; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[HERE,HERE+'/../film',KIT]
import cues,kit
sys.path.insert(0,HERE+'/..'); import legal_source
rd=lambda f:json.load(open(f,encoding='utf8')); key,kind=name.rsplit('_',1)
T=rd(f'{KIT}/timed/{name}.json'); D=rd(f'{RES}/shorts_{lang}/{name}.json'); W=rd(f'{RES}/voice/{lang}_shorts/{name}_{lang}.words.json'); X=D['labels']; words=W['words']
FIX={'it':{'Full video on':'Video completo su','Choose this':'Meglio questa','Watch next':'Da vedere dopo','AI-generated voice':'Voce generata dall’IA','Illustrative example':'Esempio illustrativo','Examples are synthetic unless a source is named. General information only, not professional advice. Independent of the vendors named. SCAITECHS LTD accepts no responsibility for errors in, or reliance on, this content.':'Gli esempi sono inventati, salvo dove è citata una fonte. Informazioni generali, non una consulenza professionale. Contenuto indipendente dai produttori citati. SCAITECHS LTD declina ogni responsabilità per errori nei contenuti o per l’uso che ne viene fatto.'},
'es':{'Full video on':'Vídeo completo en','Choose this':'Mejor esta','Watch next':'A continuación','AI-generated voice':'Voz generada por IA','Illustrative example':'Ejemplo ilustrativo','Examples are synthetic unless a source is named. General information only, not professional advice. Independent of the vendors named. SCAITECHS LTD accepts no responsibility for errors in, or reliance on, this content.':'Los ejemplos son inventados, salvo que se cite una fuente. Información general, no asesoramiento profesional. Contenido independiente de los fabricantes citados. SCAITECHS LTD no se responsabiliza de errores en este contenido ni del uso que se haga de él.'},
'fr':{'Full video on':'Vidéo complète sur','Choose this':'Le bon choix','Watch next':'À voir ensuite','AI-generated voice':'Voix générée par IA','Illustrative example':'Exemple illustratif','Examples are synthetic unless a source is named. General information only, not professional advice. Independent of the vendors named. SCAITECHS LTD accepts no responsibility for errors in, or reliance on, this content.':'Les exemples sont inventés, sauf si une source est citée. Informations générales, sans valeur de conseil professionnel. Contenu indépendant des éditeurs cités. SCAITECHS LTD décline toute responsabilité en cas d’erreur ou d’utilisation de ce contenu.'}}[lang]
js=open(KIT+'/r/kit.js',encoding='utf8').read()
assert 'notesCard' in js,'the kit of shorts-render has no notes card yet: apply its patch first'
for a,b in sorted(FIX.items(),key=lambda x:-len(x[0])): js=js.replace(a,b)
js=js.replace('at(540,1402,','at(540,1446,')   # the translated disclaimer is one line longer
js=js.replace("'en-GB'",f"'{cues.c.LOC[lang]}'"); open(KIT+'/r/kit.js','w',encoding='utf8').write(js)
# where every scene is spoken in the new recording
S=T['scenes']; U={u['id']:u for u in D['units']}; pos={}; i=0
for u in D['units']: n=len(u['t'][lang].split()); pos[u['id']]=(i,i+n); i+=n
if i!=len(words): sys.exit(f'{i} words in the text, {len(words)} in the recording')
cap=[[] for _ in S]
for x in T['caps']:
    m=(x[0]+x[1])/2; k=next(k for k,z in enumerate(S) if m<z['e'] and (k+1==len(S) or m<S[k+1]['s']+.32)); cap[k].append(x)
import numpy as np,subprocess
f=[os.path.join(r,x) for r,_,F in os.walk(VD) for x in F if x==W['parts'][0][0]][0]; x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32); e=np.sqrt(np.add.reduceat(x*x,np.arange(0,len(x),160))/160)
def tail(a,b):   # end of the sound between two moments
    q=np.where(e[int(a*100):int(b*100)]>.004)[0]; return a+(q[-1]+1)/100 if len(q) else b
out=copy.deepcopy(T); cuts=[]; caps=[]; t=.12; NS=[]
sid=[f'S{k+1}' for k in range(len(S))]
for k,s in enumerate(S):
    o=out['scenes'][k]; os_,oe=s['s'],s['e']; ns=0 if k==0 else round(NS[-1][1]-.32,3)
    if sid[k] in U:
        a,b=pos[sid[k]]; wa=words[a][1]; nx=words[b][1] if b<len(words) else len(x)/16000; a0=max(0,wa-.08); a1=min(tail(wa,nx-.05)+.12,nx-.04); at=t; off=at-a0; L=a1-a0
        cuts.append(dict(part=1,a=round(a0,3),b=round(a1,3),at=round(at,3))); w=words[a:b]; ph=[]
        for z in w:
            ph.append(z)
            if z[2]==2 or (z[2]==1 and len(' '.join(q[0] for q in ph))>50): caps.append([round(ph[0][1]+off,2),None,' '.join(q[0] for q in ph)]); ph=[]
        if ph: caps.append([round(ph[0][1]+off,2),None,' '.join(q[0] for q in ph)])
        for j in range(len(caps)):
            if caps[j][1] is None: caps[j][1]=round(min(at+L,caps[j+1][0]-.03 if j+1<len(caps) else at+L),2)
        hold=max(.3,min(1.2,oe-cap[k][-1][1])); ne=at+L+hold; en=' '.join(q[2] for q in cap[k]); tot=len(en)+1; tr=[q[0] for q in w]; ls=[len(q)+2 for q in tr]; cum=[0]
        for q in ls: cum.append(cum[-1]+q/sum(ls))
        def mv(v):
            if v<=cap[k][0][0]: return ns+(v-os_) if k else v
            if v>=cap[k][-1][1]: return ne-(oe-v) if oe-v<hold else at+L
            acc=0
            for c0,c1,c2 in cap[k]:
                if v<=c1: fr=(acc+len(c2)*max(0,(v+.06-c0)/(c1-c0)))/tot; break
                acc+=len(c2)+1
            p=cues.place(en,tr,min(.999,fr)); j=max(j for j in range(len(tr)) if cum[j]<=p+.004); return w[j][1]+off-.06
    else: ne=t+max(.3,oe-(os_+(.32 if k else .12))); mv=lambda v,d=ns-os_:v+d
    ns=round(ns,3); ne=round(ne,3); NS.append((ns,ne)); V=sorted({v for v in kit.times({q:z for q,z in s.items() if q not in('s','e','beats')})}|({s['until']} if isinstance(s.get('until'),(int,float)) else set())); M={}; last=-9; pv=None
    for v in V:
        n=mv(v); n=max(n,last+(min(.22,v-pv) if pv is not None else 0)); n=min(max(n,ns if v>=os_ else ns-.1),ne-.3 if oe-v>.3 else ne-(oe-v)); M[v]=round(n,2); last=n; pv=v
    def walk(q,top=False):
        for a in (list(q) if isinstance(q,dict) else range(len(q))):
            z=q[a]
            if a in('t','t2','mark','ask_t','until') and isinstance(z,(int,float)): q[a]=M.get(z,round(mv(z),2))
            elif isinstance(z,(dict,list)):
                if a in('icons','beats') or (a=='lines' and q.get('type')=='code'): 
                    if a=='lines': pass
                    continue
                walk(z)
            elif isinstance(z,str) and z in X and a not in('type','icon','bg','tone','id','size','state','node','link','media','to','side'): q[a]=X[z]
    walk(o); o['s'],o['e']=ns,ne; t=ne
    if o['type']=='validate':
        for i_,q in enumerate(o['rows']): q['t']=round(min(q['t'],ns+.2+1.1*i_),2)
gap=2.4 if kind=='reel' else 3.2
for o in out['scenes']: o['beats']=kit.beats(o,gap) if o['type'] not in('end','validate') else []
tt={}
for z in ('titles.json',): tt=rd(f'{RES}/boards_{lang}/{z}')
MAN={'119 Failure Modes for One Pump':{'it':'119 modi di guasto per una sola pompa','es':'119 modos de fallo para una sola bomba','fr':'119 modes de défaillance pour une seule pompe'},'Four Plant Rooms, One Building':{'it':'Quattro locali tecnici, un solo edificio','es':'Cuatro salas técnicas, un solo edificio','fr':'Quatre locaux techniques, un seul bâtiment'},'Workflow Design in Maximo 7.6 and Maximo Application Suite 9':{'it':'Progettare i workflow in Maximo 7.6 e Maximo Application Suite 9','es':'Diseñar workflows en Maximo 7.6 y Maximo Application Suite 9','fr':'Concevoir des workflows dans Maximo 7.6 et Maximo Application Suite 9'},'Maximo Integration after the Move to Maximo Application Suite 9: the Series Guide':{'it':'Integrare Maximo dopo il passaggio a Maximo Application Suite 9: la guida alla serie','es':'Integrar Maximo tras el paso a Maximo Application Suite 9: la guía de la serie','fr':'Intégrer Maximo après le passage à Maximo Application Suite 9 : le guide de la série'}}
n=T['next']; m=[n] if n in tt else difflib.get_close_matches(n,list(tt),1,.55); out['next']=MAN[n][lang] if n in MAN else tt[m[0]]; out['title']=X.get(T['title'],T['title'])
out.update(dur=round(t,2),cuts=cuts,caps=caps,real=True,lang=lang); legal_source.add_card(out,lang); json.dump(out,open(f'{KIT}/timed/{name}.json','w',encoding='utf8'),ensure_ascii=False)
d=f'{KIT}/../a4/{key}'; os.makedirs(d,exist_ok=True); import shutil; shutil.copy(f,d+'/x_part1.mp3')
left=[z for z in set(X) if False]; print(name,lang,round(T['dur'],1),'->',out['dur'],'s |',len(cuts),'spoken scenes | next:',out['next'])
