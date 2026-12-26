"""Gemini watches and listens to every finished Italian clip on the free allowance, two or three per request, one worker per model.
python3 itc/review.py RESDIR   Results: itc_rev/NAME.json on i18n-results and /tmp/rev for the publishing job. Author: Flavio Negri."""
import os,sys,json,re,time,glob,subprocess,base64,shutil,threading
import gem
R=sys.argv[1]; T0=time.time(); rd=lambda f:json.load(open(f,encoding='utf8')); REPO=os.environ['GITHUB_REPOSITORY']; LK=threading.RLock(); O=rd('itc/order.json'); LIMIT=int(os.environ.get('MINUTES','300'))*60
MODELS=['gemini-3.8-flash','gemini-3.7-flash','gemini-4-helium','gemini-4-argon','gemini-4-carbon','gemini-4-hydrogen','gemini-4-neon','gemini-3.6-flash','gemini-3.5-flash','gemini-3-flash-preview']
os.makedirs(R+'/itc_rev',exist_ok=True); os.makedirs('/tmp/rev',exist_ok=True); J=[]
for n in O:
    f=f'{R}/itc/{n}.json'
    if not os.path.exists(f): continue
    i=rd(f); v=f'{R}/itc_rev/{n}.json'
    if f'{n} PASS |' not in i.get('check',''): continue
    if os.path.exists(v) and rd(v).get('run')==i['run'] and rd(v)['verdict']!='NOT_REVIEWED': shutil.copy(v,'/tmp/rev/'); continue
    J.append(i)
print(len(J),'to review',flush=True)
P="""You are the merciless independent peer reviewer of {N} finished Italian vertical videos for SCAITECHS LTD about IBM Maximo, MRI Evolution, databases, AI and work. The owner cannot proofread, so you decide whether they may be published. Watch and listen to all of each one. It is a small review copy: do NOT report picture sharpness, choppy movement, an AI-sounding voice (it is labelled), invented examples (labelled), code or product, system and language names and ordinary IT terms left in English (house rule: they are said in English; MRI is said "em ar ai"; the company name is said "skai teks"), DB2, ORACLE and SQL SERVER in capitals (house style), or taste.
The title inside the blue box of the last card is the published title of an article and may use "tu": never an issue. A line that says the presenter and the voice are made with AI is a legal notice and is right even when no presenter is on screen: never an issue. Today is {D}: dates up to today are in the past. The drawings move: numbers count up from 0 to their value, quotations, code and headlines are typed letter by letter, and the second half of a headline arrives when the voice says it. An unfinished number, word or headline is therefore an issue only when it is STILL wrong at the end of its scene: compare with the SCREEN TEXTS given for each video before you report it. A badge that touches the notice pill for a moment is low.
Report, with the time: words mispronounced so that a native Italian would not understand or would laugh; words missing, repeated or cut; speech that differs from the script; wrong grammar, agreement, spelling or meaning on screen or in the voice, also against the English text given; a headline whose two halves do not form one correct sentence; "tu" or "Lei" instead of "voi"; text cut, overlapping or outside its box; a headline that says something different from the voice; picture and voice more than 2 seconds apart; empty or wrong pictures; missing disclaimer at the end; any client, employer or colleague name.
Severity: critical or high = must be corrected before publishing; medium = weak but acceptable; low = small. verdict GREEN only with no high or critical issue. One result per video, in the order given, with its exact name."""
SC={'type':'OBJECT','properties':{'videos':{'type':'ARRAY','items':{'type':'OBJECT','properties':{'name':{'type':'STRING'},'verdict':{'type':'STRING','enum':['GREEN','NOT_GREEN']},'voice':{'type':'INTEGER'},'language':{'type':'INTEGER'},'picture':{'type':'INTEGER'},'issues':{'type':'ARRAY','items':{'type':'OBJECT','properties':{x:{'type':'STRING'} for x in('time','kind','detail','severity')},'required':['time','kind','detail','severity']}}},'required':['name','verdict','voice','language','picture','issues']}}},'required':['videos']}
def fetch(i):
    D=f"/tmp/a/{i['run']}_{i['artifact']}"
    with LK:
        if not os.path.isdir(D): subprocess.run(['gh','run','download',str(i['run']),'-R',REPO,'-n',i['artifact'],'-D',D],check=True)
    return f"{D}/{i['name']}"
def work(N,m):
    parts=[]
    for i in N:
        f=fetch(i); r=f"/tmp/{i['name']}.r.mp4"; subprocess.run(['ffmpeg','-v','error','-y','-i',f+'.mp4','-vf','fps=2,scale=-2:854','-c:v','libx264','-crf','31','-preset','veryfast','-pix_fmt','yuv420p','-ac','1','-c:a','aac','-b:a','48k',r],check=True)
        t=rd(f"{R}/shorts_it/{i['name']}.json"); en=' '.join(u['en'] for u in t['units'])
        parts+=[{'text':f"VIDEO {i['name']}. ENGLISH TEXT: {en}\nSCREEN TEXTS, English = Italian: {' / '.join(e+' = '+x for e,x in t['labels'].items())}\nITALIAN SCRIPT WITH TIMES:\n"+open(f+'.srt',encoding='utf8').read()},{'inlineData':{'mimeType':'video/mp4','data':base64.b64encode(open(r,'rb').read()).decode()}}]; os.remove(r)
    b={'contents':[{'role':'user','parts':parts+[{'text':P.replace('{N}',str(len(N))).replace('{D}',time.strftime('%d %B %Y'))}]}],'generationConfig':{'temperature':.2,'maxOutputTokens':16000,'responseMimeType':'application/json','responseSchema':SC}}
    for t in range(4):
        try: r=gem.post(f'https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent',b,{'x-goog-api-key':gem.GK},900); o=gem.parse(''.join(p.get('text','') for p in r['candidates'][0]['content']['parts'] if not p.get('thought')))['videos']; break
        except gem.urllib.error.HTTPError as e:
            x=e.read().decode()[:1500]
            if e.code==429 and('PerDay' in x or 'limit: 0' in x or t==3): raise gem.Quota(x[:200])
            if e.code not in(429,500,502,503,504): raise RuntimeError(f'{e.code} {x[:200]}')
            time.sleep(62)
    else: raise RuntimeError('no usable answer')
    by={x['name'].split()[0]:x for x in o}
    if set(by)!={i['name'] for i in N}: raise RuntimeError('names of the results')
    for i in N:
        x=by[i['name']]
        if any(q['severity'].lower() in('high','critical') for q in x['issues']): x['verdict']='NOT_GREEN'
        x.update(name=i['name'],model=m,run=i['run'],artifact=i['artifact'],file=i['file'],text_sig=i['text_sig'],at=time.strftime('%Y-%m-%dT%H:%MZ',time.gmtime())); i['x']=x
git=lambda *a:subprocess.run(['git','-C',R,*a],capture_output=True,text=True); F={}
def worker(m):
    err=idle=0
    while time.time()-T0<LIMIT and err<3:
        with LK: N=[J.pop(0) for _ in range(min(len(J),6 if J and J[0]['seconds']<80 else 2))]
        if not N:
            if idle>8: return
            idle+=1; time.sleep(20); continue
        t=time.time()
        try:
            work(N,m); err=0
            with LK:
                for i in N:
                    for p in(f"{R}/itc_rev",'/tmp/rev'): json.dump(i['x'],open(f"{p}/{i['name']}.json",'w',encoding='utf8'),ensure_ascii=False,indent=1)
                git('add','itc_rev'); git('commit','-qm','Italian clips reviewed')
                for _ in range(8):
                    if git('push','-q','origin','HEAD:i18n-results').returncode==0: break
                    git('pull','-q','--rebase','origin','i18n-results'); time.sleep(3)
            print(time.strftime('%T'),m,*[f"{i['name']}={i['x']['verdict']}" for i in N],round(time.time()-t),'s',flush=True)
        except Exception as e:
            q=isinstance(e,gem.Quota); err+=1; print(m,'allowance used up' if q else type(e).__name__,str(e)[:160],flush=True)
            with LK:
                for i in N:
                    F[i['name']]=F.get(i['name'],0)+(not q)
                    if F[i['name']]<5: J.append(i)
            if q: return
        time.sleep(4)
T=[threading.Thread(target=worker,args=(m,)) for m in MODELS]; [t.start() for t in T]; [t.join() for t in T]; print('not reviewed',len(J))
