"""Finds, for every English clip that is live, the exact storyboard with times it was drawn from, and keeps it in en/.
A drawing job belongs to a live clip when the size of its video is the size of the file in the website storage; otherwise the spoken text and the times decide.
Only the small files are read from the job results (partial download). Nothing is published. Author: Flavio Negri."""
import json,os,re,sys,io,glob,subprocess,urllib.request,zipfile
from concurrent.futures import ThreadPoolExecutor as TP
R=os.environ['GITHUB_REPOSITORY']; TK=os.environ['GH_TOKEN']; L=json.load(open('itc/live.json'))
L={n:v for n,v in L.items() if not os.path.exists(f'en/{n}.json')}   # only clips not collected yet
api=lambda u:json.loads(subprocess.run(['gh','api',u],capture_output=True,text=True,check=True).stdout)
nz=lambda s:re.sub(r'[^a-z0-9]','',s.lower())
class NR(urllib.request.HTTPRedirectHandler):
    def redirect_request(s,*a): return None
class Far(io.RawIOBase):
    def __init__(s,i):
        s.i=i; s.p=0; s.new(); r=urllib.request.urlopen(urllib.request.Request(s.u,headers={'Range':'bytes=0-0'}),timeout=60); s.n=int(r.headers['Content-Range'].split('/')[1])
    def new(s):
        try: urllib.request.build_opener(NR).open(urllib.request.Request(f'https://api.github.com/repos/{R}/actions/artifacts/{s.i}/zip',headers={'Authorization':'Bearer '+TK}),timeout=60)
        except urllib.error.HTTPError as e:
            if e.code!=302: raise
            s.u=e.headers['Location']
    def seekable(s): return True
    def readable(s): return True
    def tell(s): return s.p
    def seek(s,o,w=0): s.p=o if w==0 else s.p+o if w==1 else s.n+o; return s.p
    def readinto(s,b):
        n=min(len(b),s.n-s.p)
        if n<=0: return 0
        for t in range(4):
            try: x=urllib.request.urlopen(urllib.request.Request(s.u,headers={'Range':f'bytes={s.p}-{s.p+n-1}'}),timeout=90).read(); break
            except Exception:
                if t==3: raise
                s.new()
        b[:len(x)]=x; s.p+=len(x); return len(x)
def live(n):
    u=L[n]['url']; o={}
    for t in range(3):
        try:
            o['size']=int(urllib.request.urlopen(urllib.request.Request(u+'.mp4',method='HEAD'),timeout=60).headers['Content-Length']); o['vtt']=urllib.request.urlopen(u+'.vtt',timeout=60).read().decode(); break
        except Exception as e: o['err']=repr(e)[:80]
    return n,o
with TP(24) as ex: LV=dict(ex.map(live,L))
print('live files read',sum('vtt' in v for v in LV.values()),'of',len(LV),flush=True)
def said(v): return nz(''.join(l for l in v.split('\n') if l.strip() and '-->' not in l and not l.startswith(('WEBVTT','NOTE','STYLE')) and not l.strip().isdigit()))
def last(v): z=re.findall(r'--> (?:(\d+):)?(\d+):(\d+)[.,](\d+)',v); h,m,s,f=z[-1]; return int(h or 0)*3600+int(m)*60+int(s)+int(f)/1000
C={}   # clip -> candidates
def add(n,**k): C.setdefault(n,[]).append(k)
A=[]
for w,e in (('shorts_make','kit'),('x3_make','x3'),('ai_series_make','ai')):
    for p in range(1,6):
        r=api(f'repos/{R}/actions/workflows/{w}.yml/runs?per_page=100&page={p}')['workflow_runs']
        for x in r:
            for q in range(1,4):
                a=api(f"repos/{R}/actions/runs/{x['id']}/artifacts?per_page=100&page={q}")['artifacts']
                A+=[(e,x['id'],z['name'],z['id'],z['created_at']) for z in a if not z['expired'] and z['name'].startswith(('short-en','x3-','ai-reels'))]
                if len(a)<100: break
        if len(r)<100: break
print(len(A),'job results',flush=True)
def name(n,e):   # name in the job -> name on the website
    k,z=n.rsplit('_',1)
    if e=='ai': return 'pfit_'+k.lower()+'_reel'
    if z in('reel2','reel3'): return f'{k}_r{z[-1]}_reel'
    if z in('r2reel','r3reel'): return f'{k}_{z[:2]}_reel'   # corrected second and third reels, 27 Dec 2026
    return n
def read(a):
    e,run,art,i,at=a; o=[]
    try:
        z=zipfile.ZipFile(io.BufferedReader(Far(i),200000)); N={x.filename:x for x in z.infolist()}
        for f,x in N.items():
            if not f.endswith('.mp4'): continue
            n=f[:-4]; d=json.loads(z.read(n+'.json')) if n+'.json' in N else None
            o.append((name(n,e),dict(engine=e,run=run,artifact=art,at=at,size=x.file_size,clip=n,d=d)))
    except Exception as x: print(art,run,repr(x)[:120],flush=True)
    return o
with TP(12) as ex:
    for o in ex.map(read,A):
        for n,k in o: add(n,**k)
import datetime
for d,e in (('src/kit/timed','kit'),('x3/kit/timed','kit'),('x3out','x3')):
    for f in glob.glob(d+'/*.json'):
        n=os.path.basename(f)[:-5]
        if not re.search(r'_(reel\d?|r[23]reel|short)$',n): continue
        try: j=json.load(open(f))
        except Exception: continue
        if isinstance(j,dict) and 'scenes' in j and 'caps' in j: add(name(n,e),engine=e,run=0,artifact=d,at='',size=0,clip=n,d=j)
# boards whose times were never kept: worked out again from the board and the word times
sys.path.insert(0,'src/kit'); import kit as K1
def again(H,ep,e,pre):
    K1.H=H; K1.EP=ep
    for f in sorted(glob.glob(H+'/boards/*.json')):
        n=os.path.basename(f)[:-5]; k=n.rsplit('_',1)[0]
        if not os.path.exists(f'{H}/words/{k}.json'): continue
        t=f'{H}/timed/{n}.json'; os.makedirs(H+'/timed',exist_ok=True); keep=open(t).read() if os.path.exists(t) else None
        try: j=K1.compile_(n)[2]; add(pre(n),engine=e,run=0,artifact='again',at='',size=0,clip=n,d=json.loads(json.dumps(j)))
        except BaseException as x: print('again',n,repr(x)[:100])
        if keep: open(t,'w').write(keep)
again(os.path.abspath('src/kit'),os.path.abspath('f/episodes'),'kit',lambda n:n)
os.makedirs('en',exist_ok=True); lost=[]; cnt={}
for n in L:
    v=LV[n]; best=None
    if 'vtt' not in v: lost.append((n,'not in the storage')); continue
    for c in C.get(n,[]):
        d=c['d']
        if not d: continue
        same=said(v['vtt'])==nz(''.join(x[2] for x in d['caps'])); s=(3 if c['size']==v['size'] else 0)+(2 if same else 0)+(1 if abs(d['caps'][-1][1]-last(v['vtt']))<.4 else 0)
        if s>=3 and (best is None or (s,c['at'])>best[:2]): best=(s,c['at'],c)
    if not best: lost.append((n,[(c['engine'],c['run'],c['clip'],bool(c['d']),c['size']==v['size'],said(v['vtt'])==nz(''.join(x[2] for x in c['d']['caps'])) if c['d'] else None) for c in C.get(n,[])])); continue
    c=best[2]; d=c.pop('d'); cnt[(c['engine'],best[0])]=cnt.get((c['engine'],best[0]),0)+1
    json.dump(dict(name=n,score=best[0],**c,timed=d),open(f'en/{n}.json','w'),ensure_ascii=False)
json.dump(lost,open('itc/lost.json','w'),indent=0); print(cnt,'lost',len(lost)); print('\n'.join(map(str,lost[:60])))
