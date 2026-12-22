"""Local open model on the build machine (llama.cpp). Author: Flavio Negri."""
import json,os,subprocess,time,urllib.request,glob,re
MODELS={'gemma':('https://huggingface.co/bartowski/gemma-4-12B-it-GGUF/resolve/main/gemma-4-12B-it-Q4_K_M.gguf',{'enable_thinking':False}),
'tgemma':('https://huggingface.co/42ailab/TranslateGemma-12B-GGUF/resolve/main/translategemma-12b-it-Q4_K_M.gguf',{}),
'mistral':('https://huggingface.co/bartowski/mistralai_Ministral-3-14B-Instruct-2512-GGUF/resolve/main/mistralai_Ministral-3-14B-Instruct-2512-Q4_K_M.gguf',{}),
'qwen':('https://huggingface.co/bartowski/Qwen_Qwen3-14B-GGUF/resolve/main/Qwen_Qwen3-14B-Q4_K_M.gguf',{'enable_thinking':False})}
P=None
def start(name,ctx=8192):
    global P,KW
    stop(); url,KW=MODELS[name]; f=f'/tmp/{name}.gguf'
    if not os.path.exists(f):
        t=time.time(); subprocess.run(['curl','-sSfL','--retry','5','-o',f,url],check=True); print(name,'downloaded in',round(time.time()-t),'s',os.path.getsize(f)//2**20,'MB',flush=True)
    b=glob.glob('/tmp/llama/**/llama-server',recursive=True)[0]
    P=subprocess.Popen([b,'-m',f,'-c',str(ctx),'-t','4','--port','8099','--jinja','-np','1'],stdout=open('/tmp/llama.log','w'),stderr=subprocess.STDOUT,env={**os.environ,'LD_LIBRARY_PATH':os.path.dirname(b)})
    for _ in range(300):
        try:
            if json.load(urllib.request.urlopen('http://127.0.0.1:8099/health',timeout=3)).get('status')=='ok': return
        except Exception: pass
        if P.poll() is not None: print(open('/tmp/llama.log').read()[-3000:]); raise SystemExit('model did not start')
        time.sleep(2)
    raise SystemExit('model start timeout')
def stop():
    global P
    if P: P.terminate(); P.wait(); P=None
def ask(system,user,schema=None,temp=.3,n=3000):
    b={'messages':[{'role':'system','content':system},{'role':'user','content':user}],'temperature':temp,'max_tokens':n,'cache_prompt':True,'chat_template_kwargs':KW}
    if schema: b['response_format']={'type':'json_schema','json_schema':{'name':'r','schema':schema}}
    r=json.load(urllib.request.urlopen(urllib.request.Request('http://127.0.0.1:8099/v1/chat/completions',data=json.dumps(b).encode(),headers={'Content-Type':'application/json'}),timeout=1500))
    c=r['choices'][0]['message']['content']; return json.loads(c) if schema else c,r.get('timings',{}).get('predicted_per_second')
