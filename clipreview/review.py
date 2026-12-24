"""Gemini review of finished public clips: reads each file from the website storage, with its real sound. Publishes nothing."""
import sys,os,json,subprocess,re,time,base64,requests
KEY=os.environ['GEMINI_API_KEY']; MODELS=os.environ['GEMINI_MODEL'].split(','); B='https://scaitechsvideos.blob.core.windows.net/videos/reels/int/'
PROMPT='''You are the independent peer reviewer of a vertical short video for SCAITECHS LTD about facilities management and maintenance software (IBM Maximo, Maximo Application Suite, MRI Evolution, Power BI). Be strict and honest. Watch and listen to the whole video.
It is a smaller copy of the finished video: 540x960, 8 pictures a second, with its real sound. Do NOT report: choppy movement, timing offsets under 2 seconds, the fact that the voice is AI-generated (it is labelled), or that examples are invented (they are labelled "Illustrative example"). The company name is spoken "Sky Tecks". The end card names the author, which is correct. Capitals DB2, ORACLE, SQL SERVER are house style. A house rule asks for simple headlines, so wording may be shorter than the voice.
Check:
1. Hook: does the first scene show a clear problem or surprise within about 3 seconds?
2. Story: with sound off, do pictures and headlines tell one logical story? With picture off, do the sentences follow each other without a gap or a missing reference?
3. Facts: is every number and claim on screen supported by the ARTICLE or SPOKEN TEXT below and technically right? A headline must not say something different from the voice.
4. Text on screen: spelling (British English), text cut off, overlapping, outside its box, unreadable, empty scene.
5. Voice: words cut off, wrong or repeated sentences, mispronounced terms.
6. Disclaimer and AI label visible at the end. No client, employer or colleague names.
Severity: critical or high = wrong fact, misleading claim, broken or unreadable text, a sentence that makes no sense, cut-off speech. medium = weak but not wrong. low = taste.
Verdict GREEN only if there is no high or critical issue. Give scores 1 to 10 for hook, story, look.
Answer with JSON only: {"verdict":"GREEN"|"NOT_GREEN","scores":{"hook":n,"story":n,"look":n},"issues":[{"time":"mm:ss","type":"...","detail":"...","severity":"low|medium|high|critical"}]}
'''

os.makedirs('out',exist_ok=True)
for n in sys.argv[1:]:
    V={'R01':'3.0.2','R02':'3.0.1','R10':'3.0.1'}; f=f'ADA_{n}_v4.0_Reel_v{V.get(n,"3.0")}_916'; open('a.mp4','wb').write(requests.get(B+f+'.mp4',timeout=300).content); vtt=requests.get(B+f+'.vtt',timeout=60).content.decode()
    subprocess.run(['ffmpeg','-v','error','-y','-i','a.mp4','-vf','fps=8,scale=540:960','-c:v','libx264','-crf','28','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','64k','-ac','1','b.mp4'],check=True)
    art=open(f'articles/{n[:3]}.md',encoding='utf-8').read()[:45000]; why=[]; r=None
    body={'contents':[{'role':'user','parts':[{'inline_data':{'mime_type':'video/mp4','data':base64.b64encode(open('b.mp4','rb').read()).decode()}},{'text':PROMPT+f'\n\nSPOKEN TEXT:\n{vtt}\n\nARTICLE:\n{art}'}]}],'generationConfig':{'responseMimeType':'application/json','temperature':0.2}}
    for m in MODELS:
        for k in range(4):
            q=requests.post(f'https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent',headers={'x-goog-api-key':KEY},json=body,timeout=600)
            if q.status_code==200:
                try: r=json.loads(re.sub(r'^```(?:json)?|```$','',''.join(p.get('text','') for p in q.json()['candidates'][0]['content']['parts']).strip()).strip()); break
                except Exception: why.append(m+': no JSON'); continue
            why.append(f'{m}: HTTP {q.status_code}')
            if q.status_code==429 and 'PerDay' in q.text.replace(' ',''): break
            if q.status_code in(429,500,503): time.sleep(20*(k+1)); continue
            break
        if r: break
    o={'name':n,'model':m if r else None,**(r or {'verdict':'NOT_REVIEWED','why':why})}
    json.dump(o,open(f'out/{n}.json','w'),ensure_ascii=False,indent=1); print('RESULT '+json.dumps(o,ensure_ascii=False),flush=True)
