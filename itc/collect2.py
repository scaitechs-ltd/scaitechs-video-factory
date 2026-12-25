"""Second pass for the clips whose captions were changed only in product names, and for the first reels of the AI series. Author: Flavio Negri."""
import json,re,os,sys,glob,shutil,difflib,urllib.request,importlib.util
L=json.load(open('itc/live.json')); lost=json.load(open('itc/lost.json')); C={}; left=[]
nz=lambda s:re.sub(r'[^a-z0-9]','',s.lower())
def said(v): return ' '.join(l for l in v.split('\n') if l.strip() and '-->' not in l and not l.startswith(('WEBVTT','NOTE')) and not l.strip().isdigit())
def last(v): h,m,s,f=re.findall(r'--> (?:(\d+):)?(\d+):(\d+)[.,](\d+)',v)[-1]; return int(h or 0)*3600+int(m)*60+int(s)+int(f)/1000
def add(n,e,f,d,clip): C.setdefault(n,[]).append((e,f,d,clip))
for f in glob.glob('src/kit/timed/*.json'): add(os.path.basename(f)[:-5],'kit',f,json.load(open(f)),os.path.basename(f)[:-5])
for f in glob.glob('x3out/*_reel[23].json'):
    b=os.path.basename(f)[:-5]; k,z=b.rsplit('_',1); add(f'{k}_r{z[-1]}_reel','x3',f,json.load(open(f)),b)
# AI series, first reels: board + word times
H=os.path.abspath('ai/xkit'); s=importlib.util.spec_from_file_location('kai',H+'/kit.py'); K=importlib.util.module_from_spec(s); s.loader.exec_module(K)
for d in('boards','words','timed'): os.makedirs(f'{H}/{d}',exist_ok=True)
for f in glob.glob('ai/boards/*.json')+glob.glob('ai/words/*.json'): shutil.copy(f,H+'/'+f.split('/')[1])
K.H=H; K.EP=os.path.abspath('aiep')
for f in glob.glob('ai/boards/*_reel.json'):
    n=os.path.basename(f)[:-5]; k=n[:-5]; os.makedirs(f'aiep/{k}/v4/ssml',exist_ok=True); shutil.copy(f'ai/ssml/{k}.ssml',f'aiep/{k}/v4/ssml/{k}_part1.ssml')
    try: d=K.compile_(n)[2]
    except BaseException as x: print(n,repr(x)[:200]); continue
    for p in('pfit_','aims_','fndr_'): add(p+k.lower()+'_reel','ai',f,json.loads(json.dumps(d)),n)
for n,w in lost:
    u=L[n]['url']; v=urllib.request.urlopen(u+'.vtt',timeout=60).read().decode(); best=None
    for e,f,d,clip in C.get(n,[]):
        a=[nz(x) for x in said(v).split()]; b=[nz(x) for x in ' '.join(q[2] for q in d['caps']).split()]; r=difflib.SequenceMatcher(None,a,b,autojunk=False).ratio(); t=abs(d['caps'][-1][1]-last(v))
        diff=[(' '.join(a[i:j]),' '.join(b[k:l])) for o,i,j,k,l in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes() if o!='equal'][:4]; print(n,e,round(r,3),round(t,2),diff)
        if r>.9 and t<.5 and (best is None or r>best[0]): best=(r,e,f,d,clip)
    if best: json.dump(dict(name=n,score=2,engine=best[1],run=0,artifact=best[2],at='',size=0,clip=best[4],timed=best[3]),open(f'en/{n}.json','w'),ensure_ascii=False)
    else: left.append([n,'not found'])
json.dump(left,open('itc/lost.json','w'),indent=0); print('left',len(left),[x[0] for x in left])
