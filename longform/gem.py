"""Only the Gemini review of films that are finished and passed the checks without AI.  python gem.py KEY dir_of_film   Nothing is published."""
import sys,os,re,json,subprocess,time,datetime,requests
API='https://generativelanguage.googleapis.com'; KEY=os.environ['GEMINI_API_KEY']; k,out=sys.argv[1:3]; H=os.path.dirname(os.path.abspath(__file__)); R=json.load(open(out+'/result.json')); NAME=R['name']; W=json.load(open(f'{H}/ep/{k}/words.json')); sb=json.load(open(f'{H}/ep/{k}/sb.json')); film=f'{out}/{NAME}.mp4'; q=R['automatic']; lc=R['listening']; dur=q['duration']; META=json.load(open(out+'/meta.json'))
AGAIN=k in json.load(open(H+'/gemini_queue.json')).get('again',[])   # a second, independent review; the first one is kept in the result as film_first
if R['film'].get('verdict') in('GREEN','NOT_GREEN') and not AGAIN: print(NAME,'already reviewed'); sys.exit()
if AGAIN: R['film_first']=R['film']
L=[m['name'].split('/')[1] for m in requests.get(API+'/v1beta/models?pageSize=200',headers={'x-goog-api-key':KEY},timeout=60).json().get('models',[]) if 'generateContent' in m.get('supportedGenerationMethods',[])]
print('models on this key:',' '.join(L))
bad=('tts','image','live','audio','embed','robotics','computer','gemma','learn','research','aqa','nano','omni','lyria','veo'); L=[m for m in L if m.startswith('gemini') and 'flash' in m and not any(b in m for b in bad)]
MODELS=['gemini-flash-latest']+sorted([m for m in L if 'lite' not in m and m!='gemini-flash-latest'],reverse=True)+['gemini-flash-lite-latest']+sorted([m for m in L if 'lite' in m and m!='gemini-flash-lite-latest'],reverse=True)
if k in json.load(open(H+'/gemini_queue.json')).get('full',[]): MODELS=[m for m in MODELS if 'lite' not in m]   # only the full models, no small one
CP=[dur*q_ for q_ in (.06,.17,.29,.41,.53,.66,.78,.9)]
P1='''You are an independent reviewer of explainer videos by SCAITECHS LTD about IBM Maximo, MRI Evolution, data migration and integration. Watch and LISTEN to the whole film (review copy: small, 4 pictures a second, 4 pictures a second). Judge:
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
R['film']=dict(model=m1,**v); R['when']=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'); high=[i for i in v.get('issues',[]) if i['severity']=='high']; R['verdict']='GREEN' if q['pass'] and lc['pass'] and v.get('verdict')=='GREEN' and not high and int(v['proof_ok'][0])>=5 else 'HOLD'
json.dump(R,open(f'{out}/result.json','w'),indent=1,ensure_ascii=False); os.remove(f); print(NAME,R['verdict'],'| automatic',q['pass'],q['why'],'| listening',lc['pass'],lc['match'],'| Gemini',m1,v.get('verdict'),v.get('score'),'proof',v.get('proof_ok'),len(v.get('issues',[])),'issues',len(high),'high')

if v.get('verdict')=='NOT_REVIEWED': sys.exit(1)
