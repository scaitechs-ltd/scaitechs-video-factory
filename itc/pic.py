"""The picture sheet of every finished Italian clip (two moments of every scene) is looked at on its own, one still beside the other, by a strong Gemini model on the free allowance.
python3 itc/pic.py RESDIR   Results: itc_pic/NAME.json on i18n-results, read by tools/publish_lang_clips.py. Author: Flavio Negri."""
import os,sys,json,time,glob,base64,threading,subprocess
import gem
R=sys.argv[1]; T0=time.time(); rd=lambda f:json.load(open(f,encoding='utf8')); O=rd('itc/order.json'); LK=threading.RLock(); LIMIT=int(os.environ.get('MINUTES','300'))*60
MODELS=['gemini-4-helium','gemini-4-argon','gemini-4-carbon','gemini-4-neon','gemini-4-hydrogen','gemini-3.8-flash','gemini-3.7-flash','gemini-3.6-flash','gemini-3.5-flash','gemini-3-flash-preview']
os.makedirs(R+'/itc_pic',exist_ok=True); J=[]; F={}
for n in O:
    f=f'{R}/itc/{n}.json'; o=f'{R}/itc_pic/{n}.json'
    if not os.path.exists(f) or not os.path.exists(f'{R}/itc/{n}.sheet.jpg'): continue
    i=rd(f)
    if f'{n} PASS |' in i.get('check','') and not(os.path.exists(o) and rd(o).get('run')==i['run']): J.append(i)
print(len(J),'sheets to look at',flush=True)
P="""You are the merciless picture checker of finished Italian vertical videos of SCAITECHS LTD. The owner cannot check, so you decide whether they may be published. For each video you get one sheet: small stills in reading order, two of every scene (the middle and the end of the scene); black tiles at the end are only filling. You also get every text that is drawn, English = Italian.
Look at every still. The drawings move: in the MIDDLE still of a scene, items may not have arrived yet, numbers may still count and a headline may show only its first half. Judge completeness on the END still.
Report: text cut, overlapping another text or an icon, outside its box or the frame, unreadable; a box or card that is still empty at the end of its scene; a headline whose two halves do not read as correct Italian; wrong spelling, grammar or agreement; English text that should be Italian (product and system names, code, ordinary IT terms and SCAITECHS stay English); a picture that shows something different from its text; a missing disclaimer on the last card. Not issues: a small picture size, taste, texts repeated from another scene, the published article title in the box of the last card, DB2, ORACLE and SQL SERVER in capitals, the notice pill at the bottom.
Severity: high = must be corrected before publishing; medium = weak but acceptable; low = small. verdict GREEN only without a high issue. Give the position of the still (row and column). One result per video with its exact name."""
SC={'type':'OBJECT','properties':{'videos':{'type':'ARRAY','items':{'type':'OBJECT','properties':{'name':{'type':'STRING'},'verdict':{'type':'STRING','enum':['GREEN','NOT_GREEN']},'stills':{'type':'INTEGER'},'issues':{'type':'ARRAY','items':{'type':'OBJECT','properties':{x:{'type':'STRING'} for x in('still','detail','severity')},'required':['still','detail','severity']}}},'required':['name','verdict','stills','issues']}}},'required':['videos']}
def work(N,m):
    q=[]
    for i in N:
        t=rd(f"{R}/shorts_it/{i['name']}.json"); q+=[{'text':f"VIDEO {i['name']}. TEXTS: "+' / '.join(e+' = '+x for e,x in t['labels'].items())},{'inlineData':{'mimeType':'image/jpeg','data':base64.b64encode(open(f"{R}/itc/{i['name']}.sheet.jpg",'rb').read()).decode()}}]
    b={'contents':[{'role':'user','parts':q+[{'text':P}]}],'generationConfig':{'temperature':.2,'maxOutputTokens':16000,'responseMimeType':'application/json','responseSchema':SC}}
    for t in range(4):
        try: r=gem.post(f'https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent',b,{'x-goog-api-key':gem.GK},600); o=gem.parse(''.join(p.get('text','') for p in r['candidates'][0]['content']['parts'] if not p.get('thought')))['videos']; break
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
        if any(z['severity'].lower() in('high','critical') for z in x['issues']): x['verdict']='NOT_GREEN'
        x.update(name=i['name'],model=m,run=i['run'],text_sig=i['text_sig'],at=time.strftime('%Y-%m-%dT%H:%MZ',time.gmtime())); i['x']=x
git=lambda *a:subprocess.run(['git','-C',R,*a],capture_output=True,text=True)
def worker(m):
    err=idle=0
    while time.time()-T0<LIMIT and err<3:
        with LK: N=[J.pop(0) for _ in range(min(len(J),6))]
        if not N:
            if idle>6: return
            idle+=1; time.sleep(20); continue
        try:
            work(N,m); err=0
            with LK:
                for i in N: json.dump(i['x'],open(f"{R}/itc_pic/{i['name']}.json",'w',encoding='utf8'),ensure_ascii=False,indent=1)
                git('add','itc_pic'); git('commit','-qm','Italian clips, picture sheets looked at')
                for _ in range(8):
                    if git('push','-q','origin','HEAD:i18n-results').returncode==0: break
                    git('pull','-q','--rebase','origin','i18n-results'); time.sleep(3)
            print(time.strftime('%T'),m,*[f"{i['name']}={i['x']['verdict']}" for i in N],flush=True)
        except Exception as e:
            q=isinstance(e,gem.Quota); err+=1; print(m,'allowance used up' if q else type(e).__name__,str(e)[:160],flush=True)
            with LK:
                for i in N:
                    F[i['name']]=F.get(i['name'],0)+(not q)
                    if F[i['name']]<5: J.append(i)
            if q: return
        time.sleep(4)
T=[threading.Thread(target=worker,args=(m,)) for m in MODELS]; [t.start() for t in T]; [t.join() for t in T]; print('not looked at',len(J))
