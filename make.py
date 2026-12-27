import json,os,subprocess,sys,time
from prompts import face
c=json.load(open('settings.json')); n=int(sys.argv[1]); os.makedirs('out',exist_ok=True)
b=os.path.expanduser('~/sd/build/bin/'); b+= 'sd-cli' if os.path.exists(b+'sd-cli') else 'sd'; m=os.path.expanduser('~/m/')
for i in range(c['start'],c['start']+c['count']):
    if i%c['jobs']!=n: continue
    f=face(i); t=time.time()
    r=subprocess.run([b,'--diffusion-model',m+'model.gguf','--vae',m+'ae.safetensors','--llm',m+'llm.gguf','-p',f['prompt'],'--cfg-scale','1.0','--steps',str(c['steps']),'-W',str(c['size']),'-H',str(c['size']),'--seed',str(f['seed']),'-t','4','--vae-tiling','-o',f['id']+'.png'],capture_output=True,text=True)
    f['seconds']=round(time.time()-t); f['ok']=os.path.exists(f['id']+'.png')
    if f['ok']: subprocess.run(['convert',f['id']+'.png','-quality','90',f"out/{f['id']}.jpg"],check=True)
    else: f['log']=(r.stdout+r.stderr)[-1500:]
    json.dump(f,open(f"out/{f['id']}.json",'w'),indent=1); print(f['id'],f['ok'],f['seconds'],flush=True)
