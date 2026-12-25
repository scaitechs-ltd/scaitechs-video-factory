"""Finishes one film and reviews it twice. python finish.py KEY picture.mp4 soundtrack.m4a out_dir
1. picture and soundtrack joined, English captions and thumbnail made
2. checks without AI: length, black gaps, frozen pictures, loudness, peaks, forbidden words, captions, licences
3. listening check: faster-whisper writes down what is really said and this is compared with the script
4. Gemini watches and listens to the whole film
Nothing is published here. Author: Flavio Negri, SCAITECHS LTD."""
import sys,os,re,json,csv,subprocess,time,datetime,difflib,requests
API='https://generativelanguage.googleapis.com'; KEY=os.environ.get('GEMINI_API_KEY',''); MODELS=['gemini-flash-latest','gemini-flash-lite-latest']
k,pic,snd,out=sys.argv[1:5]; H=os.path.dirname(os.path.abspath(__file__)); os.makedirs(out,exist_ok=True); W=json.load(open(f'{H}/ep/{k}/words.json')); sb=json.load(open(f'{H}/ep/{k}/sb.json')); META=json.load(open(f'{H}/ep/{k}/meta.json')); json.dump(META,open(out+'/meta.json','w'),indent=1,ensure_ascii=False); NAME=json.load(open(H+'/filmnames.json'))[k]
def sh(*a): r=subprocess.run(a,capture_output=True,text=True); return r.stdout+r.stderr
film=f'{out}/{NAME}.mp4'; subprocess.run(['ffmpeg','-v','error','-y','-i',pic,'-i',snd,'-map','0:v','-map','1:a','-c','copy','-movflags','+faststart','-metadata','artist=Flavio Negri','-metadata','title='+sb['title'],'-metadata','copyright=SCAITECHS LTD',film],check=True)
from build import resolve; cover=resolve(k)[3][0]['end']+.7-.15   # just before the first scene change, when the first scene is complete (0.7 s = lead-in)
subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{cover:.3f}','-i',film,'-frames:v','1','-q:v','3',f'{out}/{NAME}.jpg'],check=True)
# captions: whole phrases, two lines of 42 characters at most
cues=[];cur=[];L=.7
def flush():
    global cur
    if cur: cues.append([cur[0][1]+L,cur[-1][1]+L,' '.join(x[0] for x in cur)]); cur=[]
from written import written
for i,x in enumerate(written(W['words'])):
    if cur and (len(' '.join(y[0] for y in cur))+1+len(x[0])>80 or x[1]-cur[0][1]>6.5): flush()
    cur.append(x)
    if x[2]==2 or (x[2]==1 and len(' '.join(y[0] for y in cur))>44): flush()
flush()
def ts(t): return f'{int(t//3600):02d}:{int(t//60)%60:02d}:{int(t%60):02d},{int(round(t%1*1000))%1000:03d}'
o=[]
for i,(a,b,t) in enumerate(cues):
    e=min(b+1.1,cues[i+1][0]-.04) if i+1<len(cues) else b+1.4; w=t.split(); 
    if len(t)>42: j=min(range(1,len(w)),key=lambda j:abs(len(' '.join(w[:j]))-len(' '.join(w[j:])))); t=' '.join(w[:j])+'\n'+' '.join(w[j:])
    o.append(f'{i+1}\n{ts(a)} --> {ts(max(e,a+.5))}\n{t}\n')
open(f'{out}/{NAME}.srt','w',encoding='utf-8').write('\n'.join(o))
# automatic checks
log=sh('ffmpeg','-hide_banner','-i',film,'-vf','scale=480:-2,blackdetect=d=0.1:pix_th=0.04:pic_th=0.99,freezedetect=n=0.0006:d=1.5','-af','ebur128=peak=true,silencedetect=n=-50dB:d=1.5','-f','null','-')
dur=float(sh('ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',film).strip()); s_=log.split('Summary:')[1]
exp=round(W['dur']+.15+sb.get('end_hold',9)+.7,2); full=' '.join(x[0] for x in W['words'])+' '+json.dumps({x:y for x,y in sb.items()})
FORB=['TODO','lorem ipsum']  # client and colleague names are scanned privately before the hand-over
q=dict(duration=dur,expected=exp,loudness=float(re.search(r'I:\s+(-?[\d.]+)',s_)[1]),peak=float(re.search(r'Peak:\s+(-?[\d.]+)',s_)[1]),black=re.findall(r'black_start:([\d.]+)',log),frozen=[(a,b) for a,b in zip(re.findall(r'freeze_start: ([\d.]+)',log),re.findall(r'freeze_duration: ([\d.]+)',log)) if float(a)<W['dur']-1],silence=[x for x in re.findall(r'silence_start: ([\d.]+)',log) if float(x)<W['dur']],forbidden=[p for p in FORB if re.search(p,full,re.I)],cues=len(cues))
q['why']=[n for n,b in dict(length=abs(dur-exp)>.8,loudness=not -15.5<=q['loudness']<=-13,peak=q['peak']>-.7,black=q['black'],frozen=[x for x in q['frozen'] if float(x[1])>2],silence=q['silence'],forbidden=q['forbidden']).items() if b]; q['pass']=not q['why']; print('automatic',q)
# listening check
import numpy as np; AU=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',film,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).copy()
from faster_whisper import WhisperModel
seg,_=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=4).transcribe(AU,beam_size=1,vad_filter=False,condition_on_previous_text=False); H_=[(x.start,x.text) for x in seg]
nz=lambda t:re.sub(r"[^a-z0-9 ]+",' ',t.lower().replace("'",'')).split(); a=nz(' '.join(x[0] for x in W['words'])); hv=' '.join(t for _,t in H_); b=nz(hv); m=difflib.SequenceMatcher(None,a,b,autojunk=False); plain=sum(x.size for x in m.get_matching_blocks())/len(a)
from numbers_alike import num,same   # 25 Dec 2026, Flavio: a number said in words and heard as digits is the same number; the limit stays 0.86
na,nb=num(' '.join(x[0] for x in W['words'])),num(hv); hit=sum(x.size for x in difflib.SequenceMatcher(None,na,nb,autojunk=False).get_matching_blocks())/len(na)
gaps=[(' '.join(a[i:j]),' '.join(b[x:y])) for t,i,j,x,y in m.get_opcodes() if t!='equal' and max(j-i,y-x)>=9]
# a passage that the first listening skipped is listened to again on its own before it counts as missing
M_=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=4) if gaps else None; keep=[]
idx=[(x,t) for w_,t,_ in W['words'] for x in nz(w_)]; at=[n for n,x in enumerate(W['words']) for _ in nz(x[0])]
for t,i,j,x,y in m.get_opcodes():
    if t=='equal' or max(j-i,y-x)<9: continue
    j=max(j,i+1); t0=idx[max(0,i-3)][1]; t1=idx[min(len(idx)-1,j+3)][1]+1.5; g,_=M_.transcribe(AU[int(max(0,t0)*16000):int((t1+.7)*16000)],beam_size=5,condition_on_previous_text=False); gt=' '.join(z.text for z in g); g=nz(gt); a2=[z for z,_ in idx[max(0,i-3):min(len(idx),j+4)]]
    r=sum(z.size for z in difflib.SequenceMatcher(None,a2,g,autojunk=False).get_matching_blocks())/max(1,len(a2)); print('listened again',round(t0),round(t1),round(r,2),' '.join(g)[:160])
    NUM=set('zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty thirty forty fifty sixty seventy eighty ninety hundred thousand oh percent point and'.split()); c=[z for z in a2 if len(z)>1 and z not in NUM and not z.isdigit()]
    US={'licences':'licenses','licence':'license','gigabytes':'gb','gigabyte':'gb','terabytes':'tb','megabytes':'mb'}; c=[US.get(z,z) for z in c]; u=[US.get(z,z) for q in g for z in re.sub(r'(\d)(gb|tb|mb)$',r'\1 \2',q).split()]   # the listener writes American spelling and 256gb for 'gigabytes'
    r=max(r,sum(z in u for z in c)/max(1,len(c)))   # numbers and spelled codes are written differently, so the plain words decide
    DG=dict(zip('zero oh one two three four five six seven eight nine'.split(),'00123456789')); q1=''.join(DG.get(z,'') for z in a[i:j]); q2=''.join(DG.get(z,''.join(filter(str.isdigit,z))) for z in g)
    if len(q1)>=4 and all(z in DG or z in('point','to','and','dot') for z in a[i:j]) and q1 in q2: r=1   # a run of version numbers: 'four point one eight' is heard as 4.18
    UN=NUM|{'pound','pounds','per','cent'}; w_=[z for z in a[i:j] if z.isalpha() and z not in UN]   # the listener writes pounds and per cent as signs
    if same(' '.join(x[0] for x in W['words'][at[i]:at[j-1]+1]),gt) and sum(z in g for z in w_)>=.7*len(w_): r=1
    if r<.7 and j-i>=6: keep.append((' '.join(a[i:j]),' '.join(g)))
gaps=keep
FL=[r'\bgo leave\b',r'\bdib (two|2)\b',r'\bdeb (two|2)\b',r'\bscai ?techs?\b',r'\bmaxi mow\b']; FL+=[r'\bgenerated presenter\b']*('cutline' in W)   # this spoken sentence was cut out by cutline.py and must not be heard
red=[p for p in FL if re.search(p,' '.join(b))]
lc=dict(match=round(hit,3),match_plain=round(plain,3),gaps=gaps[:12],red_flags=red); lc['pass']=hit>=.86 and not red and not gaps; print('listening',lc)
CP=[dur*q_ for q_ in (.06,.17,.29,.41,.53,.66,.78,.9)]
P1='''You are an independent reviewer of explainer videos by SCAITECHS LTD about IBM Maximo, MRI Evolution, data migration and integration. Watch and LISTEN to the whole film (review copy: small, 4 pictures a second, 4 pictures a second). Judge:
1 Picture against words: does each scene explain what is being said at that moment? Report scenes where the picture is wrong, contradicts the words, shows a wrong or misleading technical relation, or appears clearly at the wrong time (over 2 seconds).
2 Technical accuracy of what is said and written, for the products and versions named.
3 Text: spelling (British English), cut off, overlapping, unreadable or empty boxes, leftover production notes.
4 Voice: mispronounced technical terms, glitches, cut words. "Maximo" is MAX-ih-mo, DB2 is dee-bee-two, SQL Server may be sequel server, SCAITECHS is spoken Sky Teck.
5 Rhythm: any part that is static, boring, confusing or too crowded.
Do not report: the absence of music, low picture quality, the wipe between two scenes, items that appear one by one, "AI-generated voice" and "AI-generated presenter" labels, examples marked Illustrative, the missing name of the product owner logo. Only real, specific problems, each with its time. Severity: high = a viewer would be misled or could not read or understand; medium = should be fixed; low = taste. verdict GREEN only if nothing is high. score = 1 to 10 for how engaging and clear it is. Before judging, prove that you watched: for the moments listed under CHECK POINTS give the exact on-screen text you see and the words you hear. A review with no remarks is rarely honest: name the three weakest moments as low issues even when the film is good. JSON only.'''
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
f=out+'/small.mp4'; subprocess.run(['ffmpeg','-v','error','-y','-i',film,'-vf','scale=960:-2,fps=4','-c:v','libx264','-crf','29','-preset','veryfast','-ac','1','-c:a','aac','-b:a','64k',f],check=True)
sz=os.path.getsize(f); r=requests.post(f'{API}/upload/v1beta/files',headers={'x-goog-api-key':KEY,'X-Goog-Upload-Protocol':'resumable','X-Goog-Upload-Command':'start','X-Goog-Upload-Header-Content-Length':str(sz),'X-Goog-Upload-Header-Content-Type':'video/mp4'},json={'file':{'display_name':k}},timeout=60); r.raise_for_status()
i=requests.post(r.headers['X-Goog-Upload-URL'],data=open(f,'rb'),headers={'X-Goog-Upload-Offset':'0','X-Goog-Upload-Command':'upload, finalize'},timeout=900).json()['file']
for _ in range(120):
    if i.get('state')!='PROCESSING': break
    time.sleep(5); i=requests.get(f"{API}/v1beta/{i['name']}",headers={'x-goog-api-key':KEY},timeout=60).json()
m1,v,_=gen([{'file_data':{'mime_type':'video/mp4','file_uri':i['uri']}},{'text':P1+f"\nTitle: {sb['title']}. Length {dur/60:.1f} minutes. Today is {datetime.date.today()}. CHECK POINTS: {', '.join(f'{int(x//60):02d}:{int(x%60):02d}' for x in CP)}"}],{'responseMimeType':'application/json','responseSchema':S1,'temperature':.2,'mediaResolution':'MEDIA_RESOLUTION_LOW'})
requests.delete(f"{API}/v1beta/{i['name']}",headers={'x-goog-api-key':KEY},timeout=60)
def ok(p,t):
    a=set(re.findall(r'[a-z]{4,}',p.get('heard','').lower())); b=set(x for c,s_,_ in W['words'] if t-16<=s_+.7<=t+16 for x in re.findall(r'[a-z]{4,}',c.lower())); return bool(a) and len(a&b)/len(a)>=.5
v['proof_ok']=f"{sum(ok(p,t) for p,t in zip(v.get('proof',[]),CP))}/8"
R=dict(key=k,name=NAME,title=META['title'],chapters=META['chapters'],when=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),automatic=q,listening=lc,film=dict(model=m1,**v))
high=[i for i in v.get('issues',[]) if i['severity']=='high']; R['verdict']='GREEN' if q['pass'] and lc['pass'] and v.get('verdict')=='GREEN' and not high and int(v['proof_ok'][0])>=5 else 'HOLD'
json.dump(R,open(f'{out}/result.json','w'),indent=1,ensure_ascii=False); os.remove(f); print(NAME,R['verdict'],'| automatic',q['pass'],q['why'],'| listening',lc['pass'],lc['match'],len(gaps),'| Gemini',m1,v.get('verdict'),v.get('score'),'proof',v.get('proof_ok'),len(v.get('issues',[])),'issues',len(high),'high')
