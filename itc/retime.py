"""One clip in Italian: the timing of the live English clip is moved onto the Italian voice and all texts are replaced.
python3 itc/retime.py NAME KIT RES VOICEDIR   Same method as i18n/shorts/retime.py, for every drawing kit in use. Author: Flavio Negri."""
import sys,os,json,re,copy
HERE=os.path.dirname(os.path.abspath(__file__)); name,KIT,RES,VD=sys.argv[1:5]; lang='it'; sys.path[:0]=[HERE,'tl/i18n','tl/i18n/film',KIT]
import cues,kit,lib
rd=lambda f:json.load(open(f,encoding='utf8')); key,kind=name.rsplit('_',1)
E=rd(f'en/{name}.json'); T=E['timed']; D=rd(f'{RES}/shorts_it/{name}.json'); W=rd(f'{VD}/{name}_it.words.json'); X=D['labels']; words=W['words']; TI=rd('itc/titles.json')
if D['en_sig']!=lib.en_sig(T): sys.exit('the Italian text belongs to another version of the English clip')
# where every scene is spoken in the new recording
S=T['scenes']; U={u['id']:u for u in D['units']}; pos={}; i=0
for u in D['units']: n=len(u['t'][lang].split()); pos[u['id']]=(i,i+n); i+=n
if i!=len(words): sys.exit(f'{i} words in the text, {len(words)} in the recording')
VP={p['id']:p['start'] for p in rd(f'{VD}/{name}_it.json')['paragraphs'] if p.get('part',1)==1}   # 27 Dec 2026: where each sentence really starts in the recording
for u in D['units']:                                                                                 # a first word timed too late lost its first syllable
    q=pos[u['id']][0]; z=VP.get(u['id'])
    if z is not None and .05<words[q][1]-z<1.5: print('start corrected',u['id'],round(words[q][1],2),'->',z); words[q][1]=z
cap=[[] for _ in S]
for x in T['caps']:
    m=(x[0]+x[1])/2; k=next(k for k,z in enumerate(S) if m<z['e'] and (k+1==len(S) or m<S[k+1]['s']+.32)); cap[k].append(x)
import numpy as np,subprocess
f=[os.path.join(r,x) for r,_,F in os.walk(VD) for x in F if x==W['parts'][0][0]][0]; x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32); e=np.sqrt(np.add.reduceat(x*x,np.arange(0,len(x),160))/160)
def tail(a,b):   # end of the sound between two moments
    q=np.where(e[int(a*100):int(b*100)]>.004)[0]; return a+(q[-1]+1)/100 if len(q) else b
VER=re.compile(r'^(5\.0|7\.[056]|9\.[012]|8\.(?:8|9|1\d)|4\.[12]\d|11\.5|12\.(?:1|9|90|10|100))$')   # product versions keep their point
def num(z):   # 4,000 -> 4.000, 99.5% -> 99,5%, 0.12 s -> 0,12 s
    if re.search(r'\d\.\d+\.\d',z) or '/' in z or VER.match(z.strip()): return z
    return re.sub(r'(?<![\d.,])\d+(?:,\d+)*(?:\.\d+)?(?![\d.,]*\d)',lambda m:m[0].translate(str.maketrans(',.','.,')) if re.fullmatch(r'\d{1,3}(?:,\d{3})*(?:\.\d+)?|\d+(?:\.\d+)?',m[0]) else m[0],z)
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
        n=mv(v); n=max(n,last+(min(.22,v-pv) if pv is not None else 0)); n=min(max(n,ns if v>=os_ else ns-.1),max(ns,ne-max(.3,min(.7,(ne-ns)/4))) if oe-v>.3 else ne-(oe-v)); M[v]=round(n,2); last=n; pv=v
    def walk(q,kk='',code=False):
        for a in (list(q) if isinstance(q,dict) else range(len(q))):
            z=q[a]
            if a in('t','t2','mark','ask_t','until') and isinstance(z,(int,float)): q[a]=M.get(z,round(mv(z),2))
            elif isinstance(z,(dict,list)):
                if a in('icons','beats'): continue
                walk(z,a if isinstance(a,str) else kk,code or a=='links' or (a=='lines' and q.get('type')=='code' if isinstance(q,dict) else False))
            elif isinstance(z,str) and f'{k}:{z}' in D.get('at',{}): q[a]=D['at'][f'{k}:{z}']   # the same English label, another Italian in this scene
            elif isinstance(z,str) and z in D.get('code',{}): q[a]=D['code'][z]   # a request in plain words inside a code box, a number with an Italian comma
            elif isinstance(z,str) and z in X and (a if isinstance(a,str) else kk) not in lib.SKIP|{'a','b','mood_a','mood_b','mark_tone','place'} and not code: q[a]=X[z]
            elif isinstance(z,str) and not code and not re.search('[A-Za-z]{2}',z): q[a]=num(z)
    if k in D.get('no_stamp',[]): o.pop('stamp',None)
    walk(o); o['s'],o['e']=ns,ne; t=ne
    if o['type']=='bars':   # 28 Dec 2026: the last bar needs 1.3 s to grow and show its number
        for q in o['rows']: q['t']=round(max(ns,min(q['t'],ne-1.3)),2)
    for w,z in D.get('edit',{}).get(str(k),{}).items():   # one drawing value of this scene set by hand, for example {"3":{"limit.x":325}}
        q=o; *h,last_=w.split('.')
        for y in h: q=q[int(y) if isinstance(q,list) else y]
        q[last_]=z
    if o['type']=='validate':
        for i_,q in enumerate(o['rows']): q['t']=round(min(q['t'],ns+.2+1.1*i_),2)
gap=2.4 if kind=='reel' else 3.2
for o in out['scenes']: o['beats']=kit.beats(o,gap) if o['type'] not in('end','validate') else []
out['title']=X.get(T['title'],T['title']); out['next']=TI[name]
for a in('tag','cta','note','role'):
    if T.get(a): out[a]=lib.FIXED.get(T[a]) or X.get(T[a]) or (T[a] if a=='role' else sys.exit(f'no Italian for {a}: {T[a]}'))
DISC='Solo informazioni generali, non una consulenza professionale. Gli esempi sono inventati, salvo dove è citata una fonte. SCAITECHS LTD declina ogni responsabilità per errori nei contenuti o per l’uso che ne viene fatto.'
if T.get('disc'):
    P='<span style="color:#F5C518;font-size:32px">SCAITECHS is independent and not a partner of Palantir.</span><br>'
    if not T['disc'].replace(P,'').startswith('General information only') or '<' in T['disc'].replace(P,''): sys.exit('new kind of disclaimer: '+T['disc'])
    out['disc']=(P.replace('is independent and not a partner of Palantir','è indipendente e non è partner di Palantir') if P in T['disc'] else '')+DISC
out.update(dur=round(t,2),cuts=cuts,caps=caps,real=True,lang=lang); import legal_source; legal_source.add_card(out,lang); os.makedirs(f'{KIT}/timed',exist_ok=True); json.dump(out,open(f'{KIT}/timed/{name}.json','w',encoding='utf8'),ensure_ascii=False)
d=f'{KIT}/../a4/{key}'; os.makedirs(d,exist_ok=True); import shutil; [os.remove(d+'/'+z) for z in os.listdir(d)]; shutil.copy(f,d+'/x_part1.mp3')
print(name,round(T['dur'],1),'->',out['dur'],'s |',len(cuts),'spoken scenes')
