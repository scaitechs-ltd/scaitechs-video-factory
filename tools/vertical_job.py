"""Vertical films on autopilot (v1.0, 2 Jan 2027, Flavio Negri).
plan: films still to do. run: make, check, repair, second check by Gemini, upload. Nobody has to look at a film:
only status "ready" may be posted; "blocked" and "waiting" films are never posted and are tried again in later runs."""
import sys,os,json,re,base64,time,datetime,glob,requests
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));os.chdir(ROOT)
BASE='https://scaitechsvideos.blob.core.windows.net/videos/';START='2027-01-02T12:00';MAX_TRIES=3;MONTH_GB=30
J=lambda p,d=None:json.load(open(p,encoding='utf-8')) if os.path.exists(p) else d
st=lambda b:f'vertical/status/{b}.json'
now=lambda:datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
def plan():
    u=J('uploads/web_uploaded.json');up,old=u['uploaded'],u.get('superseded',{});H=set(J('status/content_holds.json',{}).get('holds',{}));T=J('vertical/titles.json');P=J('vertical/priority.json');f={}
    for k,v in up.items():
        m=re.match(r'(.+)_v5\.(\d+)$',k)
        if m and k not in old and v.get('mp4_status')==201 and v.get('vtt_status')==201 and(m[1] not in f or int(m[2])>int(f[m[1]].rsplit('.',1)[1])): f[m[1]]=k
    want=P+[b for b in f if b not in P and up[f[b]]['at']>START];out=[];miss=[]
    for b in want:
        if b in H or b not in f: continue
        s=J(st(b),{})
        if s.get('film')==f[b] and(s.get('status')=='ready' or(s.get('status')=='blocked' and s.get('tries',0)>=MAX_TRIES)): continue
        if b not in T: miss.append(b);continue
        out.append(dict(base=b,film=f[b],mp4=up[f[b]]['mp4'],vtt=up[f[b]]['vtt'],title=T[b]))
    gb=sum(x.get('source_mb',0) for x in(J(p) for p in glob.glob('vertical/status/*.json')) if x['at'][:7]==now()[:7])/1000
    if gb>MONTH_GB: print('::warning::monthly download budget used, only second checks run');out=[x for x in out if J(st(x['base']),{}).get('status')=='waiting']
    if miss: print('::warning::no title for',len(miss),'films:',miss[:20],file=sys.stderr)
    return out
ASK='''The four attached images are four separate screenshots, at different moments, of one vertical film (each screenshot is 9:16). You check the film before it is posted without any human check.
Design, correct as it is: company logo and title on top; a landscape film in the middle, across the full width; a large subtitle under it (none when nobody speaks); then the line "AI-generated presenter and voice" and the website address; empty dark background above and below. The landscape film has its own thin bar at the bottom with a chapter name and small text: also correct. Animated slides can be caught while an element is still appearing: not a fault.
Answer pass=false only for a clear visible fault: text cut off by the edge of the screenshot, text printed over other text, title or subtitle unreadable, film missing, black or distorted, AI line missing, text not in English. For each fault say which screenshot and quote the words concerned.'''
def judge(model,imgs,key):
    parts=[{'inline_data':{'mime_type':'image/jpeg','data':base64.b64encode(open(p,'rb').read()).decode()}} for p in imgs]+[{'text':ASK}]
    body={'contents':[{'parts':parts}],'generationConfig':{'temperature':0,'responseMimeType':'application/json','responseSchema':{'type':'OBJECT','properties':{'faults':{'type':'ARRAY','items':{'type':'STRING'}},'pass':{'type':'BOOLEAN'}},'required':['faults','pass']}}}
    for i in range(2):
        try:
            r=requests.post(f'https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent',headers={'x-goog-api-key':key},json=body,timeout=120)
            if r.status_code==200: return json.loads(r.json()['candidates'][0]['content']['parts'][0]['text']),''
            why=f'{model} {r.status_code}'
        except Exception as e: why=f'{model} {type(e).__name__}'
        time.sleep(20)
    return None,why
def second(imgs):
    """the light model looks first; a fault counts only when the stronger model confirms it. No answer = waiting, never posted"""
    key=os.environ.get('GEMINI_API_KEY','');a,why=judge('gemini-flash-lite-latest',imgs,key)
    if a and a['pass']: return {'pass':True,'faults':[]}
    b,why2=judge('gemini-flash-latest',imgs,key)
    if b is None: return {'pass':None,'faults':[why2],'first':a and a['faults']}
    return {'pass':b['pass'],'faults':[] if b['pass'] else b['faults'],'first':a and a['faults']}
def get(path,to):
    with requests.get(BASE+path,stream=True,timeout=300) as r:
        r.raise_for_status()
        with open(to,'wb') as f:
            for c in r.iter_content(1<<20): f.write(c)
def login():
    """fresh keyless storage login before each upload: the first one lasts only minutes"""
    import subprocess
    e=os.environ
    if 'ACTIONS_ID_TOKEN_REQUEST_URL' not in e: return
    for i in range(3):
        try:
            t=requests.get(e['ACTIONS_ID_TOKEN_REQUEST_URL']+'&audience=api://AzureADTokenExchange',headers={'Authorization':'bearer '+e['ACTIONS_ID_TOKEN_REQUEST_TOKEN']},timeout=60).json()['value']
            if subprocess.run(['az','login','--service-principal','-u',e['AZURE_CLIENT_ID'],'-t',e['AZURE_TENANT_ID'],'--federated-token',t,'--output','none'],capture_output=True).returncode==0: return
        except Exception: pass
        time.sleep(10)
    raise RuntimeError('storage login failed')
def one(x):
    import vertical_film as V
    from publish_web import az_put
    b=x['base'];s=J(st(b),{});s=s if s.get('film')==x['film'] else {};path=f"vertical/{x['film']}_916.mp4";out=f'w/{b}.mp4'
    if s.get('status')=='waiting': get(s['file'],out);R,log,ok=s['checks'],s['log'],True
    else:
        get(x['mp4'],'w/s.mp4');get(x['vtt'],'w/s.vtt');ok,R,log=V.auto('w/s.mp4','w/s.vtt',x['title'],out)
    s=dict(film=x['film'],title=x['title'],checks=R,log=log,tries=s.get('tries',0)+1,source_mb=s.get('source_mb') or round(os.path.getsize('w/s.mp4')/1e6,1),at=now())
    if ok:
        g=second(V.frames(out,'w/f'));s['second_check']=g
        if g['pass'] is False: s['status']='blocked'
        else:
            login();code,err=az_put(path,out,'video/mp4')
            s.update(status='blocked',upload_error=err) if code!=201 else s.update(status='ready' if g['pass'] else 'waiting',file=path,url=BASE+path,seconds=round(V.probe(out)['s'],1),mb=round(os.path.getsize(out)/1e6,1))
        if s['status']=='waiting': s['tries']=0
    else: s['status']='blocked'
    json.dump(s,open(st(b),'w'),ensure_ascii=False,indent=1);print(b,s['status'],log[-1]['failed'],s.get('second_check'),flush=True)
    for p in glob.glob('w/*'): os.remove(p)
    return s['status']
if __name__=='__main__':
    if sys.argv[1]=='selftest':
        import vertical_film as V;sys.exit(0 if V.selftest() else 1)
    L=plan()
    if sys.argv[1]=='plan': print(len(L))
    else:
        i,n=int(sys.argv[2]),int(sys.argv[3]);os.makedirs('w',exist_ok=True);os.makedirs('vertical/status',exist_ok=True);t0=time.time();bad=0;done=[]
        for x in L[i::n]:
            if time.time()-t0>4.5*3600: break
            try: done.append(one(x))
            except Exception as e: bad+=1;print(f"::error::{x['base']}: {type(e).__name__} {e}",flush=True)
        if len(done)>1 and set(done)=={'blocked'}: print('::error::every film of this lane was blocked: fault in the job, not in the films');bad=1
        sys.exit(1 if bad else 0)
