"""Independent review of one finished film. python review.py KEY picture.mp4 audio_dir out_dir
1. automatic, no AI: black gaps, frozen pictures, length, voice loudness
2. Gemini watches and listens to the whole film
3. Gemini checks the spoken text against vendor documentation, with Google Search
Nothing is published. Author: Flavio Negri, SCAITECHS LTD."""
import sys,os,re,json,glob,subprocess,time,datetime,requests
API='https://generativelanguage.googleapis.com'; KEY=os.environ['GEMINI_API_KEY']; MODELS=['gemini-flash-latest','gemini-flash-lite-latest']
k,pic,aud,out=sys.argv[1:5]; H=os.path.dirname(os.path.abspath(__file__)); os.makedirs(out,exist_ok=True); W=json.load(open(f'{H}/ep/{k}/words.json')); sb=json.load(open(f'{H}/ep/{k}/sb.json'))
def sh(*a): r=subprocess.run(a,capture_output=True,text=True); return r.stdout+r.stderr
ps=sorted(glob.glob(aud+'/**/*_part*.mp3',recursive=True),key=lambda p:int(re.search(r'part(\d+)',p)[1]))
assert len(ps)==len(W['parts']),'recording parts do not match'
CUT={p:f",aselect='not(between(t,{a},{b}))',asetpts=N/SR/TB" for p,a,b in W.get('cuts',[])}; f=out+'/film.mp4'; n=len(ps)
subprocess.run(['ffmpeg','-v','error','-y','-i',pic]+sum([['-i',p] for p in ps],[])+['-filter_complex',''.join(f'[{i+1}:a]aresample=48000,aformat=channel_layouts=mono{CUT.get(i,"")}[a{i}];' for i in range(n))+''.join(f'[a{i}]' for i in range(n))+f'concat=n={n}:v=0:a=1,adelay=700,apad[a];[0:v]scale=960:-2,fps=4[v]','-map','[v]','-map','[a]','-shortest','-c:v','libx264','-crf','29','-preset','veryfast','-c:a','aac','-b:a','64k',f],check=True)
log=sh('ffmpeg','-hide_banner','-i',pic,'-vf','scale=480:-2,blackdetect=d=0.1:pix_th=0.04:pic_th=0.99,freezedetect=n=0.0006:d=1.5','-an','-f','null','-')
dur=float(sh('ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',pic).strip())
q=dict(duration=dur,expected=round(W['dur']+.15+sb.get('end_hold',9)+.7,2),black=re.findall(r'black_start:([\d.]+)',log),frozen=[(a,b) for a,b in zip(re.findall(r'freeze_start: ([\d.]+)',log),re.findall(r'freeze_duration: ([\d.]+)',log)) if float(a)<W['dur']])
q['pass']=not q['black'] and not q['frozen'] and abs(dur-q['expected'])<.6
P1='''You are an independent reviewer of explainer videos by SCAITECHS LTD about IBM Maximo, MRI Evolution, data migration and integration. Watch and LISTEN to the whole film (review copy: small, 4 pictures a second, voice only, music is added later). Judge:
1 Picture against words: does each scene explain what is being said at that moment? Report scenes where the picture is wrong, contradicts the words, shows a wrong or misleading technical relation, or appears clearly at the wrong time (over 2 seconds).
2 Technical accuracy of what is said and written, for the products and versions named.
3 Text: spelling (British English), cut off, overlapping, unreadable or empty boxes, leftover production notes.
4 Voice: mispronounced technical terms, glitches, cut words. "Maximo" is MAX-ih-mo, DB2 is dee-bee-two, SQL Server may be sequel server, SCAITECHS is spoken Sky Teck.
5 Rhythm: any part that is static, boring, confusing or too crowded.
Do not report: the absence of music, low picture quality, the wipe between two scenes, items that appear one by one, "AI-generated voice" labels, examples marked Illustrative, the missing name of the product owner logo. Only real, specific problems, each with its time. Severity: high = a viewer would be misled or could not read or understand; medium = should be fixed; low = taste. verdict GREEN only if nothing is high. score = 1 to 10 for how engaging and clear it is. JSON only.'''
S1={'type':'OBJECT','properties':{'verdict':{'type':'STRING','enum':['GREEN','NOT_GREEN']},'score':{'type':'NUMBER'},'best':{'type':'STRING'},'issues':{'type':'ARRAY','items':{'type':'OBJECT','properties':{x:{'type':'STRING'} for x in('time','type','detail','severity')},'required':['time','type','detail','severity']}}},'required':['verdict','score','issues']}
def gen(parts,cfg,tools=None):
    why=[]
    for m in MODELS:
        for a in range(5):
            b={'contents':[{'role':'user','parts':parts}],'generationConfig':cfg}
            if tools: b['tools']=tools
            r=requests.post(f'{API}/v1beta/models/{m}:generateContent',headers={'x-goog-api-key':KEY},json=b,timeout=900)
            if r.status_code==200:
                try: c=r.json()['candidates'][0]; t=''.join(p.get('text','') for p in c['content']['parts'] if not p.get('thought')); t=re.sub(r'^```(?:json)?|```$','',t.strip()).strip(); return m,json.loads(t[t.index('{'):t.rindex('}')+1]),c.get('groundingMetadata',{})
                except Exception as e: why.append(f'{m}: unusable answer {type(e).__name__}'); continue
            why.append(f'{m}: {r.status_code} {r.text[:160]!r}')
            if r.status_code==429 and 'day' in r.text.lower(): break
            if r.status_code in(429,500,503): time.sleep(40*(a+1)); continue
            break
    return None,{'verdict':'NOT_REVIEWED','why':why},{}
sz=os.path.getsize(f); r=requests.post(f'{API}/upload/v1beta/files',headers={'x-goog-api-key':KEY,'X-Goog-Upload-Protocol':'resumable','X-Goog-Upload-Command':'start','X-Goog-Upload-Header-Content-Length':str(sz),'X-Goog-Upload-Header-Content-Type':'video/mp4'},json={'file':{'display_name':k}},timeout=60); r.raise_for_status()
i=requests.post(r.headers['X-Goog-Upload-URL'],data=open(f,'rb'),headers={'X-Goog-Upload-Offset':'0','X-Goog-Upload-Command':'upload, finalize'},timeout=900).json()['file']
for _ in range(120):
    if i.get('state')!='PROCESSING': break
    time.sleep(5); i=requests.get(f"{API}/v1beta/{i['name']}",headers={'x-goog-api-key':KEY},timeout=60).json()
m1,v,_=gen([{'file_data':{'mime_type':'video/mp4','file_uri':i['uri']}},{'text':P1+f"\nTitle: {sb['title']}. Length {dur/60:.1f} minutes. Today is {datetime.date.today()}."}],{'responseMimeType':'application/json','responseSchema':S1,'temperature':.2})
requests.delete(f"{API}/v1beta/{i['name']}",headers={'x-goog-api-key':KEY},timeout=60)
t=[];ln='';st=0
for a,b,p in W['words']:
    if not ln: st=b
    ln+=a+' '
    if p==2: t.append(f'[{int((st+.7)//60):02d}:{int((st+.7)%60):02d}] {ln.strip()}'); ln=''
m2,w,g=gen([{'text':f'''Today is {datetime.date.today()}. Fact-check this narration of a professional training video ("{sb['title']}"). Use Google Search and prefer vendor documentation (IBM, IBM Maximo GitHub pages, Red Hat, Microsoft, MRI, official standards and UK government pages). Look only for statements that are WRONG or contradicted by the documentation, or commands, table names, versions, dates or limits that do not exist. Do not report simplifications, opinions, illustrative examples, or statements you merely cannot find. For each problem give the time, the exact sentence, what is right, and the address of the page that shows it. severity: high if a professional would be misled. Also list up to 8 key claims you confirmed, with addresses. Answer with JSON only: {{"verdict":"GREEN" or "NOT_GREEN" (NOT_GREEN only for a high problem),"problems":[{{"time":"","sentence":"","correct":"","source":"","severity":"high|medium|low"}}],"confirmed":[{{"claim":"","source":""}}]}}\n\n'''+'\n'.join(t)}],{'temperature':.1},[{'google_search':{}}])
R=dict(key=k,title=sb['title'],when=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'),automatic=q,film=dict(model=m1,**v),facts=dict(model=m2,searches=len(g.get('webSearchQueries',[])),**w))
json.dump(R,open(f'{out}/review_{k}.json','w'),indent=1,ensure_ascii=False); os.remove(f)
print(k,'automatic',q['pass'],'| film',v['verdict'],v.get('score'),len(v.get('issues',[])),'issues | facts',w.get('verdict'),len(w.get('problems',[])),'problems')
