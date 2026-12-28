"""Draws the Italian clips given on the command line: voice, times, layout check on small pictures first (long labels are shortened there), then the drawing once, sound, captions, checks.
Everything goes to /tmp/out and to res/. Nothing is published. Author: Flavio Negri."""
import os,sys,json,re,subprocess,shutil,hashlib,glob,time
sys.path.insert(0,'itc'); import lib; import gem
rd=lambda f:json.load(open(f,encoding='utf8')); G=os.getcwd(); RUN=os.environ['GITHUB_RUN_ID']; ART=os.environ['ART']; REPO=os.environ['GITHUB_REPOSITORY']; OUT='/tmp/out'; LAYOUT=os.environ.get('LAYOUT')=='1'
os.makedirs(OUT,exist_ok=True); os.makedirs('res/voice/it_shorts',exist_ok=True); os.makedirs('res/itc',exist_ok=True)
wr=lambda f,d:json.dump(d,open(f,'w',encoding='utf8'),ensure_ascii=False,indent=1)
sh=lambda c,**k:subprocess.run(c,shell=isinstance(c,str),**k)


def need_media(n,E,K):
    d=E['timed']
    if E['engine']=='x3':
        L=rd('x3/kit/lib.json')
        for m in {s.get('media') for s in d['scenes']}&set(L):
            if os.path.isdir(f'{K}/r/m/{m}'): continue
            sh(['python3','tl/i18n/film/vault.py','open',f"med/{L[m]['file']}.enc",'/tmp/m.mp4'],check=True); os.makedirs(f'{K}/r/m/{m}'); sh(['ffmpeg','-v','error','-y','-i','/tmp/m.mp4','-frames:v',str(L[m]['frames']),'-q:v','4',f'{K}/r/m/{m}/%03d.jpg'],check=True)
    if E['engine']=='ai' and d.get('stock'):
        os.makedirs(K+'/boards',exist_ok=True); shutil.copy(f"ai/boards_extra/{E['clip']}.json",f"{K}/boards/{E['clip']}.json"); sh(['python3','-u',K+'/stock.py','ai/stock/candidates.json',E['clip']],check=True)
def texts(n): return rd(f'res/shorts_it/{n}.json')
def sig(d): return hashlib.sha1('|'.join(u['t']['it'] for u in d['units']).encode()).hexdigest()[:12]
def old_voice(n,d,r):
    """28 Dec 2026: only a corrected sentence is recorded. The last recording is fetched and each of its sentences gets the number of the scene that says exactly the same now."""
    try:
        o=rd(r+'.json'); W=rd(r+'.words.json')['words']; K=f'/tmp/keep/{n}'; T=f'/tmp/old/{n}'; os.makedirs(K,exist_ok=True)
        sh(['gh','run','download',str(o['artifact_run']),'-R',REPO,'-n',o.get('artifact') or 'short-it-'+n.rsplit('_',1)[0],'-D',T],check=True)
        for f in glob.glob(f'{T}/**/{n}_it_part*.mp3',recursive=True): shutil.copy(f,K)
        P0={p['part']:p['t0'] for p in o['parts']}; free={}
        for u in d['units']: free.setdefault(u['t']['it'],[]).append(u['id'])
        for i,p in enumerate(o['paragraphs']):
            lo=P0[p['part']]+p['start']-.02; t=' '.join(w[0] for w in W if lo<=w[1]<lo+p['dur']+.03); p['id']=free[t].pop(0) if free.get(t) else f'old{i}'
        wr(f'{K}/{n}_it.json',o); shutil.copy(r+'.words.json',f'{K}/{n}_it.words.json')
        q='tl/i18n/narrate.py'; s=open(q,encoding='utf8').read(); z=" or BAD and BAD.search(u['tr'])"
        if o.get('date','')>='2026-12-27' and z in s: open(q,'w',encoding='utf8').write(s.replace(z,''))      # recorded with today's pronunciations: nothing to say again
        elif o.get('date','')<'2026-12-27' and z not in s: open(q,'w',encoding='utf8').write(s.replace("!=u['tr'].split(): continue","!=u['tr'].split()"+z+": continue"))
        return ['--keep',K]
    except Exception as x: print('no earlier recording to keep:',repr(x)[:200],flush=True); return []
def voice(n):
    d=texts(n); V=f'/tmp/v/{n}'; os.makedirs(V,exist_ok=True); r=f'res/voice/it_shorts/{n}_it'
    if os.path.exists(r+'.json') and n not in rd('itc/make.json').get('fresh',[]):   # "fresh": recorded again although the text is the same
        o=rd(r+'.json')
        if o['sig']==sig(d) and o.get('artifact_run'):
            sh(['gh','run','download',str(o['artifact_run']),'-R',REPO,'-n',o.get('artifact') or 'short-it-'+n.rsplit('_',1)[0],'-D',f'/tmp/old/{n}'])
            f=glob.glob(f'/tmp/old/{n}/**/{n}_it_part1.mp3',recursive=True)
            if f: shutil.copy(f[0],V); shutil.copy(r+'.words.json',V); shutil.copy(r+'.json',V); print('voice kept'); return True
    c=int(sum(len(u['t']['it']) for u in d['units'])*1.7*1.45)+400
    k=old_voice(n,d,r) if n not in rd('itc/make.json').get('fresh',[]) else []
    if sh(['python3','-u','narrate.py',f'{G}/res/shorts_it/{n}.json',V,'--budget',str(c),'--lang','it']+k,cwd='tl/i18n').returncode: return False
    o=rd(f'{V}/{n}_it.json'); o['artifact_run']=int(RUN); o['artifact']=ART; wr(f'{V}/{n}_it.json',o)
    for z in('.json','.words.json'): shutil.copy(f'{V}/{n}_it{z}',f'res/voice/it_shorts/{n}_it{z}')
    return True
def layout(n,K):
    """faults of the drawing; a text that is only sliding in at that moment is measured again when it has stopped"""
    p=f"""import kit,json,re
d=json.load(open('timed/{n}.json')); F=kit.visual('{n}',d); Q=[]
for f in F:
    m=re.match(r'([\\d.]+) s: (off-screen|out of its box): "(.*)"$',f,re.S)
    if m:
        t=float(m[1]); s=next((x for x in d['scenes'] if x['s']<=t<x['e']+.05),None)
        Q.append((f,m[2],m[3],[min(t+z,s['e']-.04) for z in (.35,.8)] if s else []))
def fn(g):
    o=[]
    for f,k,x,T in Q:
        still=not T
        for t in T:
            g.evaluate(f'seek({{t}})'); still=any(a[0]==k and a[1]==x for a in g.evaluate('audit()'))
        if still: o.append(f)
    return o
keep=kit.browser('{n}',fn)[0] if Q else []; q={{x[0] for x in Q}}
print('@@'+json.dumps([f for f in F if f not in q or f in keep]))"""
    r=sh(['python3','-c',p],cwd=K,capture_output=True,text=True)
    if r.returncode: raise RuntimeError('layout check: '+r.stderr[-200:])
    return json.loads(r.stdout.split('@@')[1])
def shorter(n,F,t):
    """texts that do not fit are written shorter, never smaller"""
    d=texts(n); hit=[]; nz=lambda s:re.sub(r'\W','',re.sub(r'<[^>]+>','',s)).lower()
    for f in F:
        m=re.search(r': "(.*)"$',f,re.S)
        for e,x in d['labels'].items():
            a,b=nz(m[1]) if m else '',nz(x)
            if a and b and (b.startswith(a) or a in b or (len(b)>4 and b in a)) and e not in hit: hit.append(e)
    if not hit: return False
    q='These Italian texts are drawn on screen and are too long for their box. Write each one shorter and natural, same meaning, same digits, product names unchanged, "voi" form, at most the given number of characters. Headline halves (l1, l2) must still read as one sentence with the other half.\n'+'\n'.join(f"{i}. max {max(5,int(len(d['labels'][e])*(.8-.12*t)))} | EN {e} | IT {d['labels'][e]} | kind {d['kinds'][e]}" for i,e in enumerate(hit))+'\nAll texts of the video in order: '+' / '.join(d['labels'].values())
    S={'type':'OBJECT','properties':{'items':{'type':'ARRAY','items':{'type':'OBJECT','properties':{'n':{'type':'INTEGER'},'it':{'type':'STRING'}},'required':['n','it']}}},'required':['items']}
    for m in('gemini-3.8-flash','gemini-3.7-flash','gemini-3.6-flash','gemini-3.5-flash','gemini-3-flash-preview','gemini-flash-latest','gemini-3.5-flash-lite'):
        try: a=gem.gemini(m,'You are a native Italian editor of short on-screen texts about IBM Maximo, databases and AI. JSON only.',q,S,.3)[0]['items']; break
        except Exception as x: print(m,str(x)[:80])
    else: return False
    k=0
    for x in a:
        if 0<=x['n']<len(hit):
            e=hit[x['n']]; v=x['it'].strip()
            if len(v)<len(d['labels'][e]) and not lib.bad_label(e,v,d['kinds'][e]): print('shorter:',d['labels'][e],'->',v); d.setdefault('shortened',[]).append([e,d['labels'][e],v]); d['labels'][e]=v; k+=1
    wr(f'res/shorts_it/{n}.json',d); return k>0
def sheet(n,K,o):
    p=f"""import kit,json,cv2,numpy as np
d=json.load(open('timed/{n}.json')); ts=[min(s['s']+(s['e']-s['s'])*f,s['e']-.05) for s in d['scenes'] for f in (.5,.97)]
def fn(g):
    o=[]
    for t in ts: g.evaluate(f'seek({{t}})'); o.append(cv2.resize(cv2.imdecode(np.frombuffer(g.screenshot(type='jpeg',quality=85),np.uint8),1),(270,480),interpolation=cv2.INTER_AREA))
    return o
im,err=kit.browser('{n}',fn)
while len(im)%8: im.append(np.zeros_like(im[0]))
cv2.imwrite('{o}',np.vstack([np.hstack(im[i:i+8]) for i in range(0,len(im),8)]),[1,80]); print('sheet',len(ts),err[:2])"""
    sh(['python3','-c',p],cwd=K)
bad=0
for n in os.environ['NAMES'].split():
    t0=time.time(); print('==',n,flush=True); E=rd(f'en/{n}.json'); K=f"{G}/k_{E['engine']}/kit"; info=dict(name=n,run=int(RUN),artifact=ART,engine=E['engine'],en_sig=texts(n)['en_sig'],url_en=rd('itc/live.json')[n]['url'])
    info['file']=re.sub(r'_v4\.0_.*$','',info['url_en'].rsplit('/',1)[1])+'_IT_v4.0_Reel_v3.0'
    try:
        if not voice(n): raise RuntimeError('no recording')
        shutil.copy(f'/tmp/v/{n}/{n}_it_part1.mp3',OUT); need_media(n,E,K)
        FIT={}; F=[]
        for t in range(8):   # smaller letters first (down to 80%), then a shorter text, then down to 66%
            r=sh(['python3','-u','itc/retime.py',n,K,'res',f'/tmp/v/{n}'],capture_output=True,text=True); print(r.stdout,r.stderr[-600:],flush=True)
            if r.returncode: raise RuntimeError('times: '+r.stderr[-200:])
            q=rd(f'{K}/timed/{n}.json'); q['fit']=FIT; json.dump(q,open(f'{K}/timed/{n}.json','w',encoding='utf8'),ensure_ascii=False)
            F=layout(n,K); print('layout faults',len(F),*F[:12],sep='\n',flush=True)
            if not F: break
            low=.8 if t<3 else .66; hit=0
            for f in F:
                m=re.search(r'(?:off-screen|out of its box): "(.*)"$',f,re.S)
                if m and FIT.get(m[1],1)>low: FIT[m[1]]=round(max(low,FIT.get(m[1],1)-.08),2); hit=1
            if t in(3,5): hit=shorter(n,F,t//4) or hit
            if not hit and t>5: break
        d=rd(f'{K}/timed/{n}.json'); v=rd(f'/tmp/v/{n}/{n}_it.json'); info.update(seconds=d['dur'],fit=FIT,title=d['title'],next=d['next'],layout=F,voice=v['status'],voice_open=v['open'],text_sig=hashlib.sha1(json.dumps([texts(n)['units'],texts(n)['labels']]).encode()).hexdigest()[:12])
        sheet(n,K,f'{OUT}/{n}.sheet.jpg'); shutil.copy(f'{OUT}/{n}.sheet.jpg',f'res/itc/{n}.sheet.jpg')
        if F: raise RuntimeError('text does not fit')
        if LAYOUT: raise RuntimeError('layout only')
        r=sh(f'python3 render.py {n} public && python3 assemble.py {n}',cwd=K,capture_output=True,text=True); a=[l for l in r.stdout.split('\n') if l.startswith(n+' ') and ('PASS' in l or 'CHECK' in l or 'ERR' in l)]; print(r.stdout[-500:],r.stderr[-800:],flush=True)
        info['check']=a[-1] if a else 'not finished'; open(f'{OUT}/{n}.txt','w').write(info['check']+'\n')
        shutil.move(f'{K}/out/{n}.mp4',OUT); shutil.copy(f'{K}/out/{n}.srt',OUT); shutil.copy(f'{K}/out/{n}.srt',f'res/itc/{n}_it.srt'); shutil.copy(f'{K}/timed/{n}.json',f'{OUT}/{n}.timed.json')
        sh(['ffmpeg','-v','error','-y','-ss','2.5','-i',f'{OUT}/{n}.mp4','-frames:v','1','-vf','scale=360:-2','-q:v','4',f'{OUT}/{n}.poster.jpg']); shutil.rmtree(f'{K}/seg/{n}',ignore_errors=True)
    except Exception as x: info['error']=f'{type(x).__name__} {x}'[:300]; print('NOT DONE',info['error'],flush=True); bad=1
    wr(f'{OUT}/{n}.info.json',info); wr(f'res/itc/{n}.json',info); print(n,info.get('check'),round(time.time()-t0),'s',flush=True)
sys.exit(bad)
