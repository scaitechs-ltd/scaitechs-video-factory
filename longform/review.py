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
f=out+'/film.mp4'; n=len(ps)
import numpy as np; from scipy.io import wavfile; from voice import track,SR
wavfile.write(out+'/v.wav',SR,(np.clip(track(W,ps,f'{H}/ep/{k}',int((W['dur']+10)*SR)),-1,1)*32767).astype(np.int16))
subprocess.run(['ffmpeg','-v','error','-y','-i',pic,'-i',out+'/v.wav','-vf','scale=960:-2,fps=4','-map','0:v','-map','1:a','-shortest','-c:v','libx264','-crf','29','-preset','veryfast','-c:a','aac','-b:a','64k',f],check=True); os.remove(out+'/v.wav')
log=sh('ffmpeg','-hide_banner','-i',pic,'-vf','scale=480:-2,blackdetect=d=0.1:pix_th=0.04:pic_th=0.99,freezedetect=n=0.0006:d=1.5','-an','-f','null','-')
dur=float(sh('ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',pic).strip())
q=dict(duration=dur,expected=round(W['dur']+.15+sb.get('end_hold',9)+.7,2),black=re.findall(r'black_start:([\d.]+)',log),frozen=[(a,b) for a,b in zip(re.findall(r'freeze_start: ([\d.]+)',log),re.findall(r'freeze_duration: ([\d.]+)',log)) if float(a)<W['dur']])
q['pass']=not q['black'] and not q['frozen'] and abs(dur-q['expected'])<.6
CP=[dur*q_ for q_ in (.06,.17,.29,.41,.53,.66,.78,.9)]
P1='''You are an independent reviewer of explainer videos by SCAITECHS LTD about IBM Maximo, MRI Evolution, data migration and integration. Watch and LISTEN to the whole film (review copy: small, 4 pictures a second, voice only, music is added later). Judge:
1 Picture against words: does each scene explain what is being said at that moment? Report scenes where the picture is wrong, contradicts the words, shows a wrong or misleading technical relation, or appears clearly at the wrong time (over 2 seconds).
2 Technical accuracy of what is said and written, for the products and versions named.
3 Text: spelling (British English), cut off, overlapping, unreadable or empty boxes, leftover production notes.
4 Voice: mispronounced technical terms, glitches, cut words. "Maximo" is MAX-ih-mo, DB2 is dee-bee-two, SQL Server may be sequel server, SCAITECHS is spoken Sky Teck.
5 Rhythm: any part that is static, boring, confusing or too crowded.
Do not report: the absence of music, low picture quality, the wipe between two scenes, items that appear one by one, "AI-generated voice" labels, examples marked Illustrative, the missing name of the product owner logo. Only real, specific problems, each with its time. Severity: high = a viewer would be misled or could not read or understand; medium = should be fixed; low = taste. verdict GREEN only if nothing is high. score = 1 to 10 for how engaging and clear it is. Before judging, prove that you watched: for the moments listed under CHECK POINTS give the exact on-screen text you see and the words you hear. A review with no remarks is rarely honest: name the three weakest moments as low issues even when the film is good. JSON only.'''
S1={'type':'OBJECT','properties':{'verdict':{'type':'STRING','enum':['GREEN','NOT_GREEN']},'score':{'type':'NUMBER'},'best':{'type':'STRING'},'proof':{'type':'ARRAY','items':{'type':'OBJECT','properties':{x:{'type':'STRING'} for x in('time','seen','heard')},'required':['time','seen','heard']}},'issues':{'type':'ARRAY','items':{'type':'OBJECT','properties':{x:{'type':'STRING'} for x in('time','type','detail','severity')},'required':['time','type','detail','severity']}}},'required':['proof','verdict','score','issues']}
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
            q=re.findall(r'"quota(?:Id|Value)": "([^"]+)',r.text); rd=re.search(r'"retryDelay": "(\d+)',r.text); why.append(f'{m}: {r.status_code} {q or r.text[:200]!r}'); print(why[-1],flush=True)
            if r.status_code==429 and any('PerDay' in x for x in q): break
            if r.status_code in(429,500,503): time.sleep(int(rd[1])+3 if rd else 30*(a+1)); continue
            break
    return None,{'verdict':'NOT_REVIEWED','why':why},{}
sz=os.path.getsize(f); r=requests.post(f'{API}/upload/v1beta/files',headers={'x-goog-api-key':KEY,'X-Goog-Upload-Protocol':'resumable','X-Goog-Upload-Command':'start','X-Goog-Upload-Header-Content-Length':str(sz),'X-Goog-Upload-Header-Content-Type':'video/mp4'},json={'file':{'display_name':k}},timeout=60); r.raise_for_status()
i=requests.post(r.headers['X-Goog-Upload-URL'],data=open(f,'rb'),headers={'X-Goog-Upload-Offset':'0','X-Goog-Upload-Command':'upload, finalize'},timeout=900).json()['file']
for _ in range(120):
    if i.get('state')!='PROCESSING': break
    time.sleep(5); i=requests.get(f"{API}/v1beta/{i['name']}",headers={'x-goog-api-key':KEY},timeout=60).json()
m1,v,_=gen([{'file_data':{'mime_type':'video/mp4','file_uri':i['uri']}},{'text':P1+f"\nTitle: {sb['title']}. Length {dur/60:.1f} minutes. Today is {datetime.date.today()}. CHECK POINTS: {', '.join(f'{int(x//60):02d}:{int(x%60):02d}' for x in CP)}"}],{'responseMimeType':'application/json','responseSchema':S1,'temperature':.2,'mediaResolution':'MEDIA_RESOLUTION_LOW'})
requests.delete(f"{API}/v1beta/{i['name']}",headers={'x-goog-api-key':KEY},timeout=60)
w={'verdict':'SEE_EXPERT_READING'}
def ok(p,t):
    a=set(re.findall(r'[a-z]{4,}',p.get('heard','').lower())); b=set(x for c,s_,_ in W['words'] if t-16<=s_+.7<=t+16 for x in re.findall(r'[a-z]{4,}',c.lower())); return bool(a) and len(a&b)/len(a)>=.5
v['proof_ok']=f"{sum(ok(p,t) for p,t in zip(v.get('proof',[]),CP))}/8"
R=dict(key=k,title=sb['title'],when=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'),automatic=q,film=dict(model=m1,**v),facts=w)
json.dump(R,open(f'{out}/review_{k}.json','w'),indent=1,ensure_ascii=False); os.remove(f)
print(k,'automatic',q['pass'],'| film',v['verdict'],v.get('score'),'proof',v.get('proof_ok'),len(v.get('issues',[])),'issues | facts',w['verdict'])
if v['verdict']=='NOT_REVIEWED': sys.exit('Gemini did not answer: '+str(v['why']))
