import os,json,time,urllib.request,urllib.error,sys
import gem,common as c,brief
os.makedirs('/tmp/res',exist_ok=True); L=[]
r=json.load(urllib.request.urlopen(urllib.request.Request('https://generativelanguage.googleapis.com/v1beta/models?pageSize=200',headers={'x-goog-api-key':gem.GK}))); names=[m['name'][7:] for m in r['models'] if 'generateContent' in m.get('supportedGenerationMethods',[])]; print(names)
try:
    q=json.load(urllib.request.urlopen(urllib.request.Request('https://models.github.ai/catalog/models',headers={'Authorization':'Bearer '+os.environ['GITHUB_TOKEN'],'Accept':'application/json'}))); print('GITHUB',[(m['id'],m.get('rate_limit_tier')) for m in q])
    print(gem.ghm('openai/gpt-4.1','Answer briefly.','Say ciao')[:80])
except urllib.error.HTTPError as e: print('GitHub models',e.code,e.read()[:300])
except Exception as e: print('GitHub models',repr(e)[:300])
S,U=brief.translate(['evo_ep02'])
for m in [x for x in ['gemini-3.5-pro','gemini-3.1-pro-preview','gemini-3-pro-preview','gemini-3.5-flash','gemini-3.6-flash','gemini-3-flash-preview','gemini-2.5-pro','gemini-2.5-flash','gemini-flash-latest','gemini-3.1-flash-lite','gemini-3.1-flash-lite-preview','gemini-flash-lite-latest'] if x in names]:
    t=time.time()
    try: a,u=gem.gemini(m,S,U,brief.SCHEMA); json.dump(a,open(f'/tmp/res/{m}.json','w'),ensure_ascii=False,indent=1); print('OK',m,round(time.time()-t),'s',u.get('candidatesTokenCount'),u.get('thoughtsTokenCount'),flush=True)
    except Exception as e: print('NO',m,type(e).__name__,str(e)[:260],flush=True)
