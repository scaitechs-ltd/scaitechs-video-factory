"""SCAITECHS long video builder. python3 build.py prep|check|audio|render KEY. Author: Flavio Negri."""
import sys,os,re,json,glob,subprocess,shutil,csv
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
REPO=os.environ.get('FAC','/home/claude/work/v4/fac'); EP=os.environ.get('EPDIR',H+'/ep')
nz=lambda s:[w for w in re.sub(r"[^a-z0-9.%]+",' ',re.sub(r"[’']",'',str(s).lower())).split() for w in [w.strip('.')] if w]
def load(key):
    d=f'{EP}/{key}'; return d,json.load(open(d+'/words.json'))
def prep(key):
    from timing import words
    d=f'{EP}/{key}'; os.makedirs(d+'/audio',exist_ok=True)
    if not glob.glob(d+'/audio/*.mp3'):
        need=len(glob.glob(f'{REPO}/episodes/{key}/v4/ssml/*_part*.ssml')); c=[l.rstrip('\n').split('\t') for l in open('/tmp/art22.tsv')]
        c=sorted([x for x in c if re.fullmatch(rf'v4-audio-{key}(-\d+)*',x[1])],key=lambda x:x[3],reverse=True); ok=False
        for x in c:
            subprocess.run(f'rm -rf {d}/audio/*; timeout 100 gh api repos/scaitechs-ltd/scaitechs-video-factory/actions/artifacts/{x[0]}/zip > {d}/a.zip && unzip -q -o {d}/a.zip -d {d}/audio; rm -f {d}/a.zip',shell=True)
            if len(glob.glob(d+'/audio/*_part*.mp3'))==need: ok=True; break
        if not ok: sys.exit(f'{key}: no complete recording ({need} parts needed)')
    t0=0;W=[];parts=[];txt=[]
    for m in sorted(glob.glob(d+'/audio/*_part*.mp3'),key=lambda p:int(re.search(r'part(\d+)',p)[1])):
        n=re.search(r'part(\d+)',m)[1]; s=glob.glob(f'{REPO}/episodes/{key}/v4/ssml/*_part{n}.ssml')[0]; w,D=words(m,s)
        W+=[[a,round(t+t0,2),p] for a,t,p in w]; parts.append([m,t0,D]); t0+=D
    json.dump(dict(words=W,parts=parts,dur=round(t0,2)),open(d+'/words.json','w'))
    line=[];st=None
    for a,t,p in W:
        if st is None: st=t
        line.append(a)
        if p==2: txt.append(f'[{st:7.2f}] '+' '.join(line)); line=[];st=None
    open(d+'/script.txt','w').write('\n'.join(txt)+f'\n[{t0:7.2f}] (end of recording)\n'); print(key,'recording',round(t0/60,2),'min,',len(W),'words')
def resolve(key):
    d,w=load(key); sb=json.load(open(d+'/sb.json')); W=w['words']; idx=[(x,i) for i,(a,_,_) in enumerate(W) for x in nz(a)]; tk=[x for x,_ in idx]; err=[]
    def find(ph,start,end=None):
        q=nz(ph); end=end or len(tk)
        for i in range(start,min(end,len(tk)-len(q)+1)):
            if tk[i:i+len(q)]==q: return i
        return None
    pos=0; S=sb['scenes']; st=[]
    for n,s in enumerate(S):
        if s['type']=='end': st.append(None); continue
        if n==0: st.append(0); continue
        i=find(s['from'],pos+1)
        if i is None: err.append(f"scene {n+1} ({s['type']}): \"from\" phrase not found after the previous scene: {s['from']!r}"); i=pos+1
        st.append(i); pos=i
    for n,s in enumerate(S):
        if st[n] is None: s['start']=round(w['dur']+.15,2); continue
        s['start']=0 if n==0 else round(max(0,W[idx[min(st[n],len(idx)-1)][1]][1]-.32),2)
    for n,s in enumerate(S): s['end']=S[n+1]['start'] if n+1<len(S) else round(s['start']+sb.get('end_hold',9),2)
    S[0]['start']=-.7
    for n,s in enumerate(S):
        if st[n] is None: continue
        lo=st[n]; hi=next((x for x in st[n+1:] if x is not None),len(tk)); cur=[lo]
        def walk(o,path):
            if isinstance(o,dict):
                for k in list(o):
                    if (k=='at' or k.endswith('_at')) and isinstance(o[k],str):
                        i=find(o[k],lo,hi)
                        if i is None: err.append(f"scene {n+1} ({s['type']}): {path}{k} phrase not spoken inside this scene: {o[k]!r}"); o.pop(k)
                        else: o[k]=round(W[idx[i][1]][1]-.06,2)
                    elif isinstance(o[k],(dict,list)): walk(o[k],path+k+'.')
            elif isinstance(o,list):
                for j,x in enumerate(o): walk(x,path+f'{j+1}.')
        walk(s,'')
        for f in ('items','lines','nodes','cols','rows','code'):
            for x in (s.get(f) if isinstance(s.get(f),list) else []):
                if isinstance(x,dict) and 'at' in x: x['at']=max(x['at'],s['start']+.25)
    ch=[dict(title=c['title'],start=S[c['scene']-1]['start']) for c in sb['chapters']]; ch[0]['start']=-.7
    return d,w,sb,S,ch,err
BANNED=[(r'\bMAS\b','write Maximo Application Suite'),(r'\bDb2\b','DB2'),(r'\bOracle\b','ORACLE'),(r'\bSQL Server\b(?! (Reporting|Integration|Management|Analysis))','SQL SERVER'),(r'\b(Hugo|Lucía|Alan|Hana)\b','retired presenter name'),(r'\bEp(isode)?\s?\d+','no episode numbers'),(r'\b(organiz|optimiz|color\b|center\b|analyz)','British spelling'),(r'\b(tick|span:|TODO|placeholder)\b','production note?')]
def lint(S,ch):
    e=[];w=[]
    ic=json.load(open(H+'/r/icons.json'))
    def texts(o):
        if isinstance(o,str): yield o
        elif isinstance(o,dict):
            for k,v in o.items():
                if k in('icon','center_icon') and v not in ic: e.append(f'unknown icon {v}')
                if k not in('icon','center_icon','type','from','bg','color','media','id','to','state','center_color') and not k.endswith('at'): yield from texts(v)
        elif isinstance(o,list):
            for x in o: yield from texts(x)
    for n,s in enumerate(S):
        L=s['end']-s['start']
        if L<1.6: e.append(f"scene {n+1} ({s['type']}) lasts only {L:.1f} s")
        ev=[s['start']]; 
        def ats(o):
            if isinstance(o,dict):
                for k,v in o.items():
                    if (k=='at' or k.endswith('_at')) and isinstance(v,(int,float)): ev.append(v)
                    else: ats(v)
            elif isinstance(o,list): [ats(x) for x in o]
        ats(s)
        if s['type']!='end':
            ev=sorted(x for x in ev if s['start']<=x<=s['end'])+[s['end']]; g=max(b-a for a,b in zip(ev,ev[1:]))
            if g>4.6: (e if g>6 else w).append(f"scene {n+1} ({s['type']}) {g:.1f} s without a new element (from {[a for a,b in zip(ev,ev[1:]) if b-a==g][0]:.1f})")
        if n and s['type']==S[n-1]['type'] and s['type'] not in('photo',): e.append(f"scenes {n} and {n+1}: same layout twice in a row ({s['type']})")
        if n and s.get('bg') and s.get('bg')==S[n-1].get('bg'): w.append(f"scenes {n} and {n+1}: same background {s['bg']}")
        for t in texts(s):
            for p,m in BANNED:
                if re.search(p,t): e.append(f'scene {n+1}: "{t[:60]}": {m}')
            if len(t)>95: e.append(f'scene {n+1}: text too long ({len(t)}): "{t[:60]}..."')
    ph=[s for s in S if s.get('media')]
    if len(ph)<len(ch): w.append(f'only {len(ph)} photos or clips for {len(ch)} chapters')
    if len(set(s['type'] for s in S))<10: e.append('fewer than 10 different scene types')
    return e,w
def media(d,S):
    M={}; lib={r['file']:r for r in csv.DictReader(open(H+'/media.csv'))}; os.makedirs(d+'/web',exist_ok=True); reg=[]
    for s in S:
        f=s.get('media')
        if not f or f in M: 
            if f: reg.append((f,s)); 
            continue
        p=H+'/lib/'+f; o=re.sub(r'\W+','_',f); reg.append((f,s))
        if f.endswith('.mp4'):
            q=f'{d}/web/{o}'
            if not glob.glob(q+'/*.jpg'): os.makedirs(q,exist_ok=True); subprocess.run(['ffmpeg','-v','error','-y','-i',p,'-t','12','-vf','fps=30,scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080','-q:v','4',q+'/%04d.jpg'],check=True)
            M[f]=dict(kind='clip',dir=o,frames=len(glob.glob(q+'/*.jpg')))
        else:
            q=f'{d}/web/{o}.jpg'
            if not os.path.exists(q): subprocess.run(['ffmpeg','-v','error','-y','-i',p,'-vf','scale=2300:-2','-frames:v','1','-q:v','2',q],check=True)
            M[f]=dict(kind='image',src=o+'.jpg')
    with open(d+'/asset_register.csv','w') as fh:
        c=csv.writer(fh); c.writerow(['file','type','source address','author','licence','used at (s)'])
        for f,s in reg: r=lib[f]; c.writerow([f,r['kind'],r['source_url'],r['author'],r['licence'],s['start']])
        c.writerow(['audiodollar-background-loop-background-549580.mp3','music','https://pixabay.com/music/corporate-background-loop-background-549580/','AudioDollar','Pixabay Content License','whole video'])
        c.writerow(['SFX Kit','sound effects','https://github.com/wyzowl/sfx-kit','Wyzowl','CC0 1.0','whole video']); c.writerow(['Lucide icons','icons','https://lucide.dev','Lucide','ISC','whole video']); c.writerow(['Inter, JetBrains Mono','fonts','https://fontsource.org','font projects','SIL OFL 1.1','whole video'])
    return M
def make(key):
    d,w,sb,S,ch,err=resolve(key); lib={r['file'] for r in csv.DictReader(open(H+'/media.csv'))}
    for n,s in enumerate(S):
        if s.get('media') and s['media'] not in lib: err.append(f"scene {n+1}: media not in the library: {s['media']}"); s.pop('media')
    e,wn=lint(S,ch); M=media(d,S); web=d+'/web'
    for f in glob.glob(H+'/r/*'):
        if os.path.isfile(f) and not f.endswith('sb.json'): shutil.copy(f,web)
    json.dump(dict(scenes=S,chapters=ch,media=M),open(web+'/sb.json','w')); return d,S,err+e,wn,w
if __name__=='__main__':
    cmd,key=sys.argv[1:3]
    if cmd=='prep': prep(key)
    elif cmd=='check':
        import cv2,numpy as np
        from film import run
        d,S,e,wn,w=make(key); rng=sys.argv[3] if len(sys.argv)>3 else None; a,b=map(int,rng.split('-')) if rng else (1,len(S)); ims=[]
        ts=[];lab=[]
        for n in range(a-1,b):
            s=S[n]; L=s['end']-s['start']
            for f in ((.55,.93) if L>4 else (.85,)): ts.append(max(0,s['start']+.7+L*f)); lab.append(n+1)
        k=[0]
        def cb(t,j,au):
            n=lab[k[0]]; k[0]+=1
            for x in au: e.append(f'scene {n}: {x}')
            im=cv2.resize(cv2.imdecode(np.frombuffer(j,np.uint8),1),(480,270),interpolation=cv2.INTER_AREA); cv2.rectangle(im,(400,0),(480,26),(0,0,0),-1); cv2.putText(im,str(n),(410,21),0,.7,(0,255,255),2); ims.append(im)
        import fcntl,time  # LOCK: at most two browsers at a time
        lk=None
        while not lk:
            for i in (0,1):
                f=open(f'/tmp/check{i}.lock','w')
                try: fcntl.flock(f,fcntl.LOCK_EX|fcntl.LOCK_NB); lk=f; break
                except OSError: f.close()
            else: time.sleep(1)
        run(d+'/web',ts,cb,audit=True)
        while len(ims)%6: ims.append(np.zeros_like(ims[0]))
        for q in range(0,len(ims),36): cv2.imwrite(f'{d}/sheet_{q//36+1}.jpg',np.vstack([np.hstack(ims[i:i+6]) for i in range(q,min(q+36,len(ims)),6)]),[1,86])
        e=list(dict.fromkeys(e)); print(f"{key}: {len(S)} scenes, {S[-1]['end']/60:.1f} min, {len(e)} errors, {len(wn)} warnings"); [print('ERROR',x) for x in e]; [print('warn ',x) for x in wn]
        print('sheets:',' '.join(sorted(glob.glob(d+'/sheet_*.jpg'))[:(len(ims)+35)//36]))
    elif cmd=='silent':
        from film import render
        d,S,e,wn,w=make(key)
        if e: sys.exit('not rendered, errors remain:\n'+'\n'.join(e))
        render(d,S[-1]['end']+.7,sys.argv[3],json.load(open(d+'/sb.json')),int(os.environ.get('PROCS','4')),audio=False)
    elif cmd=='mux':
        from mix import mix
        d,w,sb,S,ch,err=resolve(key); D=S[-1]['end']+.7; mix(d,w,S,D)
        subprocess.run(['ffmpeg','-v','error','-y','-i',sys.argv[3],'-i',d+'/mix.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','160k','-movflags','+faststart','-metadata','artist=Flavio Negri','-metadata','title='+sb['title'],'-metadata','copyright=SCAITECHS LTD',f'{d}/{key}.mp4'],check=True); print('done',f'{d}/{key}.mp4')
    elif cmd=='render':
        from film import render; from mix import mix
        d,S,e,wn,w=make(key)
        if e: sys.exit('not rendered, errors remain:\n'+'\n'.join(e))
        D=S[-1]['end']+.7; mix(d,w,S,D); render(d,D,sys.argv[3] if len(sys.argv)>3 else f'{d}/{key}.mp4',json.load(open(d+'/sb.json')),int(os.environ.get('PROCS','2')))
