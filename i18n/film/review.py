"""Gemini watches and listens to every finished Italian, Spanish or French film, with proof that it watched. Same rule as for the English films.
python3 review.py RESDIR LANG SHARD SHARDS MINUTES    works on until nothing new comes or the time is up. Nothing is published.
A film passes with verdict GREEN, no high remark, and at least 5 of 8 check points proved.   Author: Flavio Negri, SCAITECHS LTD."""
import sys,os,re,json,glob,time,subprocess,threading,datetime,zlib,requests
R,LANG,S,N,M=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5]); T0=time.time(); API='https://generativelanguage.googleapis.com'; KEY=os.environ['GEMINI_API_KEY']; H={'x-goog-api-key':KEY}; REPO=os.environ['GITHUB_REPOSITORY']; Q=json.load(open('i18n/film_review_queue.json'))
LOCK=threading.RLock(); busy=set(); fails={}; gone=set(); OUT=f'{R}/film_reviews/{LANG}'; os.makedirs(OUT,exist_ok=True); NAME={'it':'Italian','es':'Spanish of Spain','fr':'French of France'}[LANG]
git=lambda *a:subprocess.run(['git','-C',R,*a],capture_output=True,text=True)
rd=lambda f:json.load(open(f,encoding='utf8'))
L=[m['name'].split('/')[1] for m in requests.get(API+'/v1beta/models?pageSize=200',headers=H,timeout=60).json().get('models',[]) if 'generateContent' in m.get('supportedGenerationMethods',[])]
bad=('tts','image','live','audio','embed','robotics','computer','gemma','learn','research','aqa','nano','omni','lyria','veo'); L=[m for m in L if m.startswith('gemini') and 'flash' in m and not any(b in m for b in bad)]
MODELS=sorted([m for m in L if 'lite' not in m],reverse=True)+sorted([m for m in L if 'lite' in m],reverse=True); print('models',MODELS,flush=True)
P="""You are the merciless independent peer reviewer of a finished {L} training film by SCAITECHS LTD about IBM Maximo, MRI Evolution, databases, reporting or AI. The owner cannot check this language, so you decide whether it may be published. Watch and LISTEN to all of it. It is a small review copy: do NOT report picture sharpness, choppy movement, items that appear one by one, scenes that look alike, an AI-sounding voice (it is labelled), invented examples (labelled), text inside dark code panels in English, code, field, status, product and menu names in English, usual IT words in English (query, workflow, dashboard, backup, go-live), or taste.
Report, with the time: words mispronounced so that a native listener would not understand or would laugh; words missing, repeated or cut; the voice saying something that is not in the script; wrong grammar or meaning, spoken or on screen; ordinary English left on screen; text cut, overlapping or outside its box; a headline that contradicts the voice; picture and voice more than 2 seconds apart; empty or wrong pictures; a technical statement that is wrong for the product named.
Only real, specific problems. Severity: high = a viewer would be misled or could not read or understand; medium = a clear mistake that should be corrected; low = small. verdict GREEN only with nothing high. Before judging, prove that you watched: for each moment under CHECK POINTS give the exact on-screen text you see and the {L} words you hear. Name the weakest moments as low issues even when the film is good. "detail" in English, quoting the {L} words. JSON only."""
X={'type':'STRING'}; SC={'type':'OBJECT','properties':{'verdict':{'type':'STRING','enum':['GREEN','NOT_GREEN']},'voice':{'type':'INTEGER'},'language':{'type':'INTEGER'},'picture':{'type':'INTEGER'},'proof':{'type':'ARRAY','items':{'type':'OBJECT','properties':{'time':X,'seen':X,'heard':X},'required':['time','seen','heard']}},'issues':{'type':'ARRAY','items':{'type':'OBJECT','properties':{'time':X,'type':X,'detail':X,'severity':{'type':'STRING','enum':['high','medium','low']}},'required':['time','type','detail','severity']}}},'required':['proof','verdict','voice','language','picture','issues']}
class Empty(Exception): pass
def todo():
    J=[]
    for f in sorted(glob.glob(f'{R}/films/{LANG}/*_{LANG}.result.json'),key=lambda f:rd(f).get('run',0)):
        d=rd(f); k=d['key']
        if zlib.crc32(k.encode())%N!=S or not d['automatic']['pass'] or not d.get('run') or (d['run']<Q['from_run'] and Q.get('also',{}).get(k)!=d['run']): continue
        v=f'{R}/voice/{LANG}/{k}_{LANG}.json'
        if not os.path.exists(v) or rd(v)['sig']!=d.get('voice_sig'): continue
        o=f'{OUT}/{k}.json'
        if os.path.exists(o) and rd(o)['run']==d['run'] and rd(o)['when']>=Q.get('again',{}).get(k,''): continue   # again: {film: time}, asked once more
        if k not in busy and fails.get(k,0)<3: J.append((k,d))
    return J
def ask(parts):
    why=[]
    for m in MODELS:
        if m in gone: continue
        for a in range(4):
            r=requests.post(f'{API}/v1beta/models/{m}:generateContent',headers=H,json={'contents':[{'role':'user','parts':parts}],'generationConfig':{'responseMimeType':'application/json','responseSchema':SC,'temperature':.2,'mediaResolution':'MEDIA_RESOLUTION_LOW'}},timeout=900)
            if r.status_code==200:
                try: t=''.join(p.get('text','') for p in r.json()['candidates'][0]['content']['parts'] if not p.get('thought')); return m,json.loads(t[t.index('{'):t.rindex('}')+1])
                except Exception as e: why.append(f'{m} unusable'); continue
            q=re.findall(r'"quota(?:Id|Value)": "([^"]+)',r.text); w=re.search(r'"retryDelay": "(\d+)',r.text); why.append(f'{m} {r.status_code} {q or r.text[:120]}')
            if r.status_code==429 and any('PerDay' in x for x in q) or r.status_code in(400,403,404): gone.add(m); print('no more',why[-1],flush=True); break
            if r.status_code in(429,500,503): time.sleep(int(w[1])+3 if w else 25*(a+1)); continue
            break
    raise Empty(' | '.join(why[-4:]))
def work(k,d):
    n=f'{k}_{LANG}'; D=f'/tmp/rv/{n}'; subprocess.run(['rm','-rf',D]); os.makedirs(D); t0=time.time()
    i=subprocess.run(['gh','api',f'repos/{REPO}/actions/runs/{d["run"]}/artifacts?name=film-{LANG}-{k}','--jq','[.artifacts[]|select(.expired|not)]|sort_by(.created_at)|last|.id'],capture_output=True,text=True).stdout.strip()
    with open(D+'/z.zip','wb') as o: subprocess.run(['gh','api',f'repos/{REPO}/actions/artifacts/{i}/zip'],stdout=o,check=True)
    subprocess.run(['unzip','-qoj',D+'/z.zip',f'*{n}.mp4','-d',D],check=True); os.remove(D+'/z.zip'); s=D+'/s.mp4'
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'{D}/{n}.mp4','-vf','fps=2,scale=960:-2','-c:v','libx264','-crf','30','-preset','veryfast','-pix_fmt','yuv420p','-ac','1','-c:a','aac','-b:a','64k',s],check=True)
    r=requests.post(f'{API}/upload/v1beta/files',headers={**H,'X-Goog-Upload-Protocol':'resumable','X-Goog-Upload-Command':'start','X-Goog-Upload-Header-Content-Length':str(os.path.getsize(s)),'X-Goog-Upload-Header-Content-Type':'video/mp4'},json={'file':{'display_name':n}},timeout=60); r.raise_for_status()
    F=requests.post(r.headers['X-Goog-Upload-URL'],data=open(s,'rb'),headers={'X-Goog-Upload-Offset':'0','X-Goog-Upload-Command':'upload, finalize'},timeout=900).json()['file']
    try:
        for _ in range(120):
            if F.get('state')!='PROCESSING': break
            time.sleep(5); F=requests.get(f"{API}/v1beta/{F['name']}",headers=H,timeout=60).json()
        dur=d['automatic']['seconds']; CP=[dur*x for x in (.06,.17,.29,.41,.53,.66,.78,.9)]; W=rd(f'{R}/voice/{LANG}/{n}.words.json')['words']
        m,v=ask([{'file_data':{'mime_type':'video/mp4','file_uri':F['uri']}},{'text':P.replace('{L}',NAME)+f"\nTitle: {d['title']}. Length {dur/60:.1f} minutes. Today is {datetime.date.today()}. CHECK POINTS: {', '.join(f'{int(x//60):02d}:{int(x%60):02d}' for x in CP)}\nSCRIPT WITH TIMES:\n"+open(f'{R}/films/{LANG}/{n}.srt',encoding='utf8').read()}])
    finally: requests.delete(f"{API}/v1beta/{F['name']}",headers=H,timeout=60); subprocess.run(['rm','-rf',D])
    w=lambda t:set(re.findall(r'[^\W\d_]{4,}',t.lower())); ok=0
    for p,t in zip(v.get('proof',[]),CP):
        a=w(p.get('heard','')); b=set().union(*[w(x[0]) for x in W if t-16<=x[1]+.7<=t+16] or [set()]); ok+=bool(a) and len(a&b)/len(a)>=.5
    hi=[x for x in v['issues'] if x['severity']=='high']; v.update(proof_ok=ok,passed=v['verdict']=='GREEN' and not hi and ok>=5)
    o=dict(key=k,lang=LANG,run=d['run'],model=m,when=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),**v)
    with LOCK:
        json.dump(o,open(f'{OUT}/{k}.json','w',encoding='utf8'),ensure_ascii=False,indent=1); git('add','film_reviews'); git('commit','-qm',f'film review {n}')
        for _ in range(10):
            if git('push','-q','origin','HEAD:i18n-results').returncode==0: break
            git('pull','-q','--rebase','origin','i18n-results'); time.sleep(2)
    print(time.strftime('%T'),n,m,v['verdict'],'proof',ok,{x:sum(y['severity']==x for y in v['issues']) for x in('high','medium','low')},round(time.time()-t0),'s',flush=True)
def one():
    idle=0
    while time.time()-T0<M*60 and len(gone)<len(MODELS):
        with LOCK:
            J=todo(); k,d=J[0] if J else (None,None); k and busy.add(k)
        if not k:
            idle+=1
            if idle>Q.get('wait_rounds',40): return
            time.sleep(60)
            with LOCK: git('pull','-q','--rebase','origin','i18n-results')
            continue
        idle=0
        try: work(k,d)
        except Empty as e: print(k,'no model left or free now:',e,flush=True); fails[k]=fails.get(k,0)+1; time.sleep(60)
        except Exception as e: fails[k]=fails.get(k,0)+1; print(k,type(e).__name__,str(e)[:200].replace(KEY,'KEY'),flush=True); time.sleep(10)
        finally: busy.discard(k)
T=[threading.Thread(target=one) for _ in range(3)]; [t.start() for t in T]; [t.join() for t in T]; print('left',len(todo()),'models used up',len(gone),'of',len(MODELS))
