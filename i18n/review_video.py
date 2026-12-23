"""Gemini watches and listens to every finished language video, on the free allowance. One request = a long film, or the reel and the short of one topic.
python3 i18n/review_video.py RESDIR [--left|--wait]    Author: Flavio Negri."""
import os,sys,json,re,time,glob,subprocess,base64,shutil,datetime
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import gem,pool
R=sys.argv[1]; T0=time.time(); rd=lambda f:json.load(open(f,encoding='utf8')); REPO=os.environ.get('GITHUB_REPOSITORY',''); LAST=f'{R}/video_reviews/_last.txt'
def items():
    J={}
    for l in('it','es','fr'):
        for f in sorted(glob.glob(f'{R}/films/{l}/*result.json')):
            d=rd(f)
            if d['automatic']['pass'] and d.get('run',1): J[f"{l}_{d['key']}"]=(l,'film',[(f"{d['key']}_{l}",f"film-{l}-{d['key']}",d.get('run'),f'{R}/films/{l}/{d["key"]}_{l}.srt',str(d.get('run')))])
        P={}
        for f in sorted(glob.glob(f'{R}/films_shorts/{l}/*.json')):
            d=rd(f)
            if 'PASS' in d['check']: P.setdefault(d['name'].rsplit('_',1)[0],[]).append((f"{d['name']}_{l}",f"short-{l}-{d['name'].rsplit('_',1)[0]}",d['run'],f"{R}/films_shorts/{l}/{d['name']}_{l}.srt",d['sig']))
        for k,v in P.items():
            if len(v)==2: J[f'{l}_{k}_shorts']=(l,'shorts',v)
    return J
def todo(k,J): f=f'{R}/video_reviews/{k}.json'; return not(os.path.exists(f) and rd(f).get('of')==[x[4] for x in J[k][2]])
J=items()
if '--left' in sys.argv: print(sum(todo(k,J) for k in J)); sys.exit()
if '--wait' in sys.argv:   # nothing to do until the allowance starts again at 09.05 in Berlin, unless today's has not been used yet
    from zoneinfo import ZoneInfo as Z; n=datetime.datetime.now(Z('Europe/Berlin')); g=n.replace(hour=9,minute=5,second=0); g=g if n>=g else g-datetime.timedelta(days=1)
    last=float(open(LAST).read()) if os.path.exists(LAST) else 0
    if last<g.timestamp(): sys.exit(0)
    s=(g+datetime.timedelta(days=1)-n).total_seconds(); time.sleep(min(s,20000)); sys.exit(0 if s<=20000 else 7)
NAME={'it':'Italian','es':'Spanish of Spain','fr':'French of France'}
P="""You are the merciless independent peer reviewer of {N} finished {L} video(s) for SCAITECHS LTD about IBM Maximo, MRI Evolution, databases and AI. The owner cannot check this language, so you decide whether it may be published. Watch and listen to all of it. It is a small review copy: do NOT report picture sharpness, choppy movement, an AI-sounding voice (it is labelled), invented examples (labelled), code or product names left in English (house rule: products, systems, languages and IT terms are said in English), or taste.
Report, with the time: words mispronounced so that a native listener would not understand or would laugh; an English product name read as a {L} word; words missing, repeated or cut; the voice saying stage directions or anything that is not in the script; speech that differs from the script; wrong grammar or meaning on screen; text cut, overlapping or outside its box; a headline that says something different from the voice; picture and voice more than 2 seconds apart; empty or wrong pictures; missing disclaimer at the end.
Severity: critical or high = must be corrected before publishing; medium = weak but acceptable; low = small. verdict GREEN only with no high or critical issue.
One result per video, in the order given."""
SC={'type':'OBJECT','properties':{'videos':{'type':'ARRAY','items':{'type':'OBJECT','properties':{'name':{'type':'STRING'},'verdict':{'type':'STRING','enum':['GREEN','NOT_GREEN']},'voice':{'type':'INTEGER'},'language':{'type':'INTEGER'},'picture':{'type':'INTEGER'},'issues':{'type':'ARRAY','items':{'type':'OBJECT','properties':{x:{'type':'STRING'} for x in('time','kind','detail','severity')},'required':['time','kind','detail','severity']}}},'required':['name','verdict','voice','language','picture','issues']}}},'required':['videos']}
def work(k,m):
    l,kind,V=J[k]; D=f'/tmp/rv/{k}'; shutil.rmtree(D,ignore_errors=True); os.makedirs(D); parts=[]
    a=V[0]; q=['gh','api',f'repos/{REPO}/actions/artifacts?name={a[1]}&per_page=20','--jq','[.artifacts[]|select(.expired|not)]|sort_by(.created_at)|last|.id']; i=subprocess.run(q,capture_output=True,text=True).stdout.strip()
    with open(D+'/z.zip','wb') as o: subprocess.run(['gh','api',f'repos/{REPO}/actions/artifacts/{i}/zip'],stdout=o,check=True)
    for n,*_,srt,sig in V:
        subprocess.run(['unzip','-qoj',D+'/z.zip',f'*{n}.mp4','-d',D],check=True); s='640:-2' if kind=='film' else '-2:800'
        subprocess.run(['ffmpeg','-v','error','-y','-i',f'{D}/{n}.mp4','-vf',f'fps=2,scale={s}','-c:v','libx264','-crf','33','-preset','veryfast','-pix_fmt','yuv420p','-ac','1','-c:a','aac','-b:a','40k',f'{D}/r.mp4'],check=True)
        parts+=[{'text':f'VIDEO {n}. SCRIPT WITH TIMES:\n'+open(srt,encoding='utf8').read()},{'inlineData':{'mimeType':'video/mp4','data':base64.b64encode(open(f'{D}/r.mp4','rb').read()).decode()}}]; os.remove(f'{D}/{n}.mp4')
    shutil.rmtree(D,ignore_errors=True)
    b={'contents':[{'role':'user','parts':parts+[{'text':P.replace('{L}',NAME[l]).replace('{N}',str(len(V)))}]}],'generationConfig':{'temperature':.2,'maxOutputTokens':16000,'responseMimeType':'application/json','responseSchema':SC,'mediaResolution':'MEDIA_RESOLUTION_LOW'}}
    for t in range(4):
        try: r=gem.post(f'https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent',b,{'x-goog-api-key':gem.GK},900); o=gem.parse(''.join(p.get('text','') for p in r['candidates'][0]['content']['parts'] if not p.get('thought')))['videos']; break
        except gem.urllib.error.HTTPError as e:
            x=e.read().decode()[:1500]
            if e.code==429 and('PerDay' in x or 'limit: 0' in x or t==3): raise gem.Quota(x[:200])
            if e.code not in(429,500,502,503,504): raise RuntimeError(f'{e.code} {x[:200]}')
            time.sleep(62)
    else: raise RuntimeError('no usable answer')
    if len(o)!=len(V): raise RuntimeError('number of results')
    for x in o:
        if any(i['severity'].lower() in('high','critical') for i in x['issues']): x['verdict']='NOT_GREEN'
    return dict(key=k,lang=l,model=m,of=[x[4] for x in V],videos=o)
os.makedirs(f'{R}/video_reviews',exist_ok=True)
order=sorted(J,key=lambda k:(k.endswith('shorts'),{'it':0,'es':1,'fr':2}[J[k][0]]))
pool.run(R,'video_reviews',lambda m:(k for k in order if todo(k,J)),work,300*60,T0,lambda o:' '.join(x['verdict'] for x in o['videos']))
open(LAST,'w').write(str(time.time())); [subprocess.run(['git','-C',R,*a]) for a in(['add','video_reviews'],['commit','-qm','Video reviews, allowance of the day used'],['pull','-q','--rebase','origin','i18n-results'],['push','-q','origin','HEAD:i18n-results'])]
