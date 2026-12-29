"""Second review of every finished film by the full Gemini Flash models only, never by the light one. Three films (sound) per request, all models at the same time, because the free limit counts requests.
Before a model is trusted it gets one film with eight seconds of wrong speech put into it on purpose. If it does not find them, its verdicts are not used.
python3 strong.py RESDIR LANG MINUTES PER_MODEL     Nothing is published. Results: film_reviews_strong/LANG/KEY.json   Author: Flavio Negri, SCAITECHS LTD."""
import sys,os,re,json,glob,time,subprocess,datetime,requests,threading
R,LANG,M,CAP=sys.argv[1],sys.argv[2],float(sys.argv[3]),int(sys.argv[4]); T0=time.time(); API='https://generativelanguage.googleapis.com'; KEY=os.environ['GEMINI_API_KEY']; H={'x-goog-api-key':KEY}; REPO=os.environ['GITHUB_REPOSITORY']
Q=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','film_strong_order.json'))); OUT=f'{R}/film_reviews_strong/{LANG}'; os.makedirs(OUT,exist_ok=True); NAME={'it':'Italian','es':'Spanish of Spain','fr':'French of France'}[LANG]
git=lambda *a:subprocess.run(['git','-C',R,*a],capture_output=True,text=True); rd=lambda f:json.load(open(f,encoding='utf8')); now=lambda:datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
L=[m['name'].split('/')[1] for m in requests.get(API+'/v1beta/models?pageSize=200',headers=H,timeout=60).json().get('models',[]) if 'generateContent' in m.get('supportedGenerationMethods',[])]
bad=('tts','image','live','audio','embed','robotics','computer','learn','research','nano','omni','cyber','lite'); MODELS=sorted([m for m in L if re.match(r'gemini-(\d|flash)',m) and 'flash' in m and not any(b in m for b in bad)],reverse=True); print('models',MODELS,flush=True)
P="""You are the merciless independent second reviewer of finished {L} training films by SCAITECHS LTD about IBM Maximo, MRI Evolution, databases, reporting or AI. A light model has already said yes and it makes mistakes: do not trust it. You get the SOUND of {N} separate films. LISTEN to every second of each one as a demanding {L} mother-tongue listener, and compare what you hear with its script. Judge each film on its own.
Report, with the time inside that film: words mispronounced so that a native listener would not understand or would laugh, wrong stress on a common word included; words missing, repeated or cut; speech that is not in the script; wrong grammar or wrong meaning; a technical statement that is wrong for the product named.
Do NOT report an AI-sounding voice (it is labelled), invented examples (labelled), code, field, status, product and menu names in English, usual IT words in English said the English way, or taste. Only real, specific problems that you are sure of.
Severity: high = a listener would be misled or could not understand; medium = a clear mistake that should be corrected; low = small. verdict GREEN only when nothing is high or medium. For each moment under CHECK POINTS give the {L} words you hear there. "detail" in English, quoting the {L} words and saying what is right. JSON only."""
X={'type':'STRING'}; F1={'type':'OBJECT','properties':{'film':{'type':'INTEGER'},'proof':{'type':'ARRAY','items':{'type':'OBJECT','properties':{'time':X,'heard':X},'required':['time','heard']}},'issues':{'type':'ARRAY','items':{'type':'OBJECT','properties':{'time':X,'type':X,'detail':X,'severity':{'type':'STRING','enum':['high','medium','low']}},'required':['time','type','detail','severity']}},'verdict':{'type':'STRING','enum':['GREEN','NOT_GREEN']}},'required':['film','proof','issues','verdict']}; SC={'type':'ARRAY','items':F1}
FACTS=rd(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','checked_facts.json'))
def todo():
    J=[]; o={k:i for i,k in enumerate(Q['order'])}
    for f in glob.glob(f'{R}/films/{LANG}/*_{LANG}.result.json'):
        d=rd(f); k=d['key']; v=f'{R}/voice/{LANG}/{k}_{LANG}.json'; g=f'{R}/film_reviews/{LANG}/{k}.json'; s=f'{OUT}/{k}.json'
        if not d.get('run') or not d['automatic']['pass'] or not os.path.exists(v) or rd(v)['sig']!=d.get('voice_sig') or not os.path.exists(g): continue
        if os.path.exists(s) and rd(s).get('voice_sig')==d['voice_sig'] or fails.get(k,0)>1: continue      # the voice is what is judged: the same voice is not judged twice
        pr=f'{R}/picture_reviews/{LANG}/{k}.json'; pg=os.path.exists(pr) and rd(pr).get('verdict')=='GREEN' and str(rd(pr).get('run'))==str(d['run']); J.append((not pg,o.get(k,9999),k,d))   # good pictures first: these can go live at once
    return [(k,d) for _,_,k,d in sorted(J,key=lambda x:x[:3])]
def fetch(k,d,damage):
    n=f'{k}_{LANG}'; D=f'/tmp/st/{n}{"_x" if damage else ""}_{threading.get_ident()}'; subprocess.run(['rm','-rf',D]); os.makedirs(D)
    i=subprocess.run(['gh','api',f'repos/{REPO}/actions/runs/{d["run"]}/artifacts?name=film-{LANG}-{k}','--jq','[.artifacts[]|select(.expired|not)]|sort_by(.created_at)|last|.id'],capture_output=True,text=True).stdout.strip()
    with open(D+'/z.zip','wb') as o: subprocess.run(['gh','api',f'repos/{REPO}/actions/artifacts/{i}/zip'],stdout=o,check=True)
    subprocess.run(['unzip','-qoj',D+'/z.zip',f'*{n}.mp4','-d',D],check=True); os.remove(D+'/z.zip'); s=D+'/s.mp4'; a=[]; at=None
    if damage:
        t=d['automatic']['seconds']; at=.45*t; b=.2*t; a=['-filter_complex',f'[0:a]asplit=3[x][y][z];[x]atrim=0:{at},asetpts=PTS-STARTPTS[p];[y]atrim={b}:{b+8},asetpts=PTS-STARTPTS[q];[z]atrim={at+8},asetpts=PTS-STARTPTS[r];[p][q][r]concat=n=3:v=0:a=1[o]','-map','0:v','-map','[o]']
    s=D+'/s.mp3'; subprocess.run(['ffmpeg','-v','error','-y','-i',f'{D}/{n}.mp4',*[x for x in a if x!='0:v' ],'-vn','-ac','1','-ar','24000','-b:a','64k',s] if not a else ['ffmpeg','-v','error','-y','-i',f'{D}/{n}.mp4','-filter_complex',a[1],'-map','[o]','-ac','1','-ar','24000','-b:a','64k',s],check=True)
    r=requests.post(f'{API}/upload/v1beta/files',headers={**H,'X-Goog-Upload-Protocol':'resumable','X-Goog-Upload-Command':'start','X-Goog-Upload-Header-Content-Length':str(os.path.getsize(s)),'X-Goog-Upload-Header-Content-Type':'audio/mpeg'},json={'file':{'display_name':n}},timeout=60)
    F=requests.post(r.headers['X-Goog-Upload-URL'],data=open(s,'rb'),headers={'X-Goog-Upload-Offset':'0','X-Goog-Upload-Command':'upload, finalize'},timeout=900).json()['file']; subprocess.run(['rm','-rf',D])
    for _ in range(120):
        if F.get('state')!='PROCESSING': break
        time.sleep(5); F=requests.get(f"{API}/v1beta/{F['name']}",headers=H,timeout=60).json()
    return F,at
def ask(m,B,damage):
    U=[];parts=[];CPS=[]
    try:
        for i,(k,d) in enumerate(B):
            F,at=fetch(k,d,damage and i==0); U.append(F); n=f'{k}_{LANG}'; dur=d['automatic']['seconds']; cp=[dur*x for x in (.08,.22,.36,.5,.64,.78,.92)] if not(damage and i==0) else [dur*x for x in (.08,.3,.7,.9)]; CPS.append(cp); at0=at if i==0 else at0
            parts+=[{'text':f'FILM {i+1}'},{'file_data':{'mime_type':'audio/mpeg','file_uri':F['uri']}},{'text':f"FILM {i+1} is \"{d['title']}\", {dur/60:.1f} minutes. CHECK POINTS: {', '.join(f'{int(x//60):02d}:{int(x%60):02d}' for x in cp)}\nSCRIPT OF FILM {i+1} WITH TIMES:\n"+open(f'{R}/films/{LANG}/{n}.srt',encoding='utf8').read()+(f'\nCHECKED FACTS FOR FILM {i+1} (read on the source page, newer than your training; do not report a statement that agrees with them): '+' '.join(FACTS[k]) if k in FACTS else '')}]
        parts.append({'text':P.replace('{L}',NAME).replace('{N}',str(len(B)))+f'\nToday is {datetime.date.today()}. Answer with one entry for each film.'})
        a=0
        while time.time()-T0<M*60:
            try: r=requests.post(f'{API}/v1beta/models/{m}:generateContent',headers=H,json={'contents':[{'role':'user','parts':parts}],'generationConfig':{'responseMimeType':'application/json','responseSchema':SC,'temperature':0.2}},timeout=600)
            except requests.RequestException as e: print(time.strftime('%T'),m,type(e).__name__,flush=True); time.sleep(60); continue
            if r.status_code==200:
                t=''.join(p.get('text','') for p in r.json()['candidates'][0]['content']['parts'] if not p.get('thought')); return json.loads(t[t.index('['):t.rindex(']')+1]),CPS,at0
            q=re.findall(r'"quota(?:Id|Value)": "([^"]+)',r.text); w=re.search(r'"retryDelay": "(\d+)',r.text); a+=1; print(time.strftime('%T'),m,r.status_code,q or r.text[:120].replace('\n',' '),flush=True)
            if r.status_code==429 and any('PerDay' in x for x in q) or r.status_code in(400,403,404): raise LookupError(m)
            time.sleep(int(w[1])+5 if w else min(900,300*a))   # a busy model counts against the day's requests: ask rarely
        raise RuntimeError('no answer')
    finally: [requests.delete(f"{API}/v1beta/{F['name']}",headers=H,timeout=60) for F in U]
sec=lambda t:sum(int(x)*60**i for i,x in enumerate(reversed(re.findall(r'\d+',t.split('.')[0])[:2])))
def save(f,o,msg):
    os.makedirs(os.path.dirname(f),exist_ok=True); json.dump(o,open(f,'w',encoding='utf8'),ensure_ascii=False,indent=1); git('add','film_reviews_strong'); git('commit','-qm',msg)
    for _ in range(10):
        if git('push','-q','origin','HEAD:i18n-results').returncode==0: break
        git('pull','-q','--rebase','origin','i18n-results'); time.sleep(2)
fails={}; LK=threading.RLock(); busy=set()
def work(m):
    used=0; trusted=False
    while used<CAP and time.time()-T0<M*60:
        with LK:
            git('pull','-q','--rebase','origin','i18n-results'); B=[]; s=0
            for k,d in todo():
                if k in busy: continue
                if len(B)<3 and s+d['automatic']['seconds']<2500: B.append((k,d)); s+=d['automatic']['seconds']
                elif len(B)>=2: break
            busy.update(k for k,_ in B)
        if not B:
            time.sleep(300); continue      # new films arrive all day
        try:
            A,CPS,at=ask(m,B,not trusted); used+=1; V={int(a['film'])-1:a for a in A}
            with LK:
                if not trusted:
                    hit=[x for x in V.get(0,{}).get('issues',[]) if at-15<=sec(x['time'])<=at+25 and x['severity']!='low']; trusted=bool(hit)
                    save(f'{R}/film_reviews_strong/tests/{m}_{now()[:10]}.json',dict(model=m,when=now(),film=B[0][0],wrong_speech_at=at,found=trusted,answer=V.get(0)),f'review model test {m}'); print(m,'TEST found the wrong speech:',trusted,flush=True)
                    if not trusted: return
                for i,(k,d) in enumerate(B):
                    if i==0 and at is not None: continue
                    v=V.get(i)
                    if not v: fails[k]=fails.get(k,0)+1; continue
                    W=rd(f'{R}/voice/{LANG}/{k}_{LANG}.words.json')['words']; w=lambda t:set(re.findall(r'[^\W\d_]{4,}',t.lower())); ok=0
                    for p,t in zip(v.get('proof',[]),CPS[i]):
                        a=w(p.get('heard','')); b=set().union(*[w(x[0]) for x in W if t-16<=x[1]+.7<=t+16] or [set()]); ok+=bool(a) and len(a&b)/len(a)>=.5
                    if ok<5: fails[k]=fails.get(k,0)+1; print(k,m,'proof only',ok,flush=True); continue
                    sev=[x['severity'] for x in v['issues']]; save(f'{OUT}/{k}.json',dict(key=k,lang=LANG,run=d['run'],voice_sig=d['voice_sig'],model=m,when=now(),proof_ok=ok,passed='high' not in sev and 'medium' not in sev,verdict=v['verdict'],issues=v['issues']),f'second review {k}_{LANG}')
                    print(time.strftime('%T'),k,m,v['verdict'],'proof',ok,{x:sev.count(x) for x in('high','medium','low')},flush=True)
        except LookupError: return
        except Exception as e:
            print(m,[k for k,_ in B],type(e).__name__,str(e)[:200].replace(KEY,'KEY'),flush=True); used+=1
            for k,_ in B: fails[k]=fails.get(k,0)+1
        finally:
            with LK: busy.difference_update(k for k,_ in B)
T=[threading.Thread(target=work,args=(m,)) for m in MODELS]; [t.start() for t in T]; [t.join() for t in T]
print('left',len(todo()))
