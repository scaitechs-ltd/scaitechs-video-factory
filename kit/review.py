"""review.py NAME... (runs on GitHub): automatic Gemini peer review of one vertical video.
Review copy = every scene drawn at 4 pictures a second, 540x960, with the recorded voice. Photo scenes have a plain background
and there is no music, because licensed files are never stored in this public repository. Writes reviews/NAME.json"""
import sys,os,json,glob,subprocess,re,time,base64,threading,http.server,datetime
import requests, numpy as np
from playwright.sync_api import sync_playwright
import imageio_ffmpeg, render
H=render.H; FF=render.FF; API='https://generativelanguage.googleapis.com'; KEY=os.environ['GEMINI_API_KEY']; ROOT=os.environ.get('CONTENT','content')
MODELS=[m for m in os.environ.get('GEMINI_MODEL','gemini-flash-latest,gemini-flash-lite-latest').split(',') if m]
PROMPT='''You are the independent peer reviewer of a vertical short video for SCAITECHS LTD about facilities management and maintenance software (IBM Maximo, Maximo Application Suite, MRI Evolution, Power BI). Be strict and honest. Watch and listen to the whole video.
It is a review copy: 540x960, 4 pictures a second, voice only. Do NOT report: missing music or sound effects, plain backgrounds, choppy movement, timing offsets under 2 seconds, the fact that the voice is AI-generated (it is labelled), or that examples are invented (they are labelled "Illustrative example"). The company name is spoken "Sky Tecks". The end card names the author, which is correct. Capitals DB2, ORACLE, SQL SERVER are house style. A house rule asks for simple headlines, so wording may be shorter than the voice.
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
def copy(name,d):
    os.makedirs('rev',exist_ok=True); n=int(d['dur']*4); srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),render.Q); threading.Thread(target=srv.serve_forever,daemon=True).start()
    p=subprocess.Popen([FF,'-v','error','-y','-f','image2pipe','-c:v','mjpeg','-framerate','4','-i','-','-c:v','libx264','-crf','24','-preset','veryfast','-pix_fmt','yuv420p',f'rev/{name}_v.mp4'],stdin=subprocess.PIPE)
    with sync_playwright() as pw:
        b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); g=b.new_page(viewport={'width':1080,'height':1920}); g.goto(f'http://127.0.0.1:{srv.server_port}/kit.html?v=timed/{name}.json'); g.evaluate('init()'); g.evaluate('for(const k in MEDIA)delete MEDIA[k]')
        import cv2
        for i in range(n):
            g.evaluate(f'seek({i/4+.1})'); im=cv2.imdecode(np.frombuffer(g.screenshot(type='jpeg',quality=88),np.uint8),1); p.stdin.write(cv2.imencode('.jpg',cv2.resize(im,(540,960),interpolation=cv2.INTER_AREA))[1].tobytes())
        b.close()
    p.stdin.close(); p.wait(); srv.shutdown()
    SR=24000; v=np.zeros(int(d['dur']*SR),np.float32); key=name.rsplit('_',1)[0]
    for c in d['cuts']:
        f=glob.glob(f'audio/{key}/*part{c["part"]}.mp3')[0]; r=subprocess.run([FF,'-v','error','-ss',str(c['a']),'-t',str(c['b']-c['a']),'-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout
        x=np.frombuffer(r,np.float32); i=int(c['at']*SR); x=x[:len(v)-i]; v[i:i+len(x)]+=x
    (np.clip(v,-1,1)*32767).astype(np.int16).tofile(f'rev/{name}.pcm')
    subprocess.run([FF,'-v','error','-y','-i',f'rev/{name}_v.mp4','-f','s16le','-ar',str(SR),'-ac','1','-i',f'rev/{name}.pcm','-c:v','copy','-c:a','aac','-b:a','64k',f'rev/{name}.mp4'],check=True); return f'rev/{name}.mp4'
def ask(video,text):
    b64=base64.b64encode(open(video,'rb').read()).decode(); body={'contents':[{'role':'user','parts':[{'inline_data':{'mime_type':'video/mp4','data':b64}},{'text':PROMPT+text}]}],'generationConfig':{'responseMimeType':'application/json','temperature':.2}}; why=[]
    for m in MODELS:
        for k in range(5):
            r=requests.post(f'{API}/v1beta/models/{m}:generateContent',headers={'x-goog-api-key':KEY},json=body,timeout=600)
            if r.status_code==200:
                t=''.join(p.get('text','') for p in r.json()['candidates'][0].get('content',{}).get('parts',[])); t=re.sub(r'^```(?:json)?|```$','',t.strip()).strip()
                try:
                    a=json.loads(t); a=a[0] if isinstance(a,list) and len(a)==1 else a
                    if isinstance(a,dict): return m,a
                    raise ValueError('answer is not one object')
                except Exception: why.append(f'{m}: no JSON'); continue
            why.append(f'{m}: HTTP {r.status_code}')
            if r.status_code==429 and 'PerDay' in r.text.replace(' ',''): break
            if r.status_code in (429,500,503): time.sleep(20*(k+1)); continue
            break
    return None,'; '.join(why)
for name in sys.argv[1:]:
    d=json.load(open(f'{H}/timed/{name}.json')); key=name.rsplit('_',1)[0]; art=open(f'{ROOT}/episodes/{key}/v4/article.md',encoding='utf-8').read()[:45000]
    said='\n'.join(f"{int(a//60)}:{int(a%60):02d} {t}" for a,b,t in d['caps']); f=copy(name,d); m,r=ask(f,f'\n\nSPOKEN TEXT:\n{said}\n\nARTICLE:\n{art}')
    o={'name':name,'model':m,'at':datetime.datetime.utcnow().isoformat()[:16]+'Z','seconds':d['dur']}
    if m is None: o|={'verdict':'NOT_REVIEWED','why':r}
    else:
        bad=[i for i in r.get('issues',[]) if str(i.get('severity')).lower() in('high','critical')]; o|=r; o['verdict']='GREEN' if r.get('verdict')=='GREEN' and not bad else 'NOT_GREEN'
    os.makedirs(f'{H}/reviews',exist_ok=True); json.dump(o,open(f'{H}/reviews/{name}.json','w'),ensure_ascii=False,indent=1); print(name,o['verdict'],o.get('scores'),len(o.get('issues',[])),o.get('why',''),flush=True)
    for i in o.get('issues',[]): print('   issue',name,i.get('time'),i.get('severity'),i.get('type'),'|',i.get('detail'),flush=True)
