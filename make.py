import json,os,subprocess,sys,time
from prompts import face
c=json.load(open('settings.json')); n=int(sys.argv[1]); R=os.path.expanduser('~/res')
g=lambda *a:subprocess.run(['git','-C',R,*a],capture_output=True,text=True)
url=subprocess.run(['git','remote','get-url','origin'],capture_output=True,text=True).stdout.strip()
subprocess.run(['git','worktree','add','--detach',R],check=True)
def sync(): g('fetch','-q','origin','+presenter-faces-out:refs/remotes/origin/out')
sync(); assert g('checkout','-q','-B','out','origin/out').returncode==0
g('config','user.name','Claude'); g('config','user.email','noreply@anthropic.com'); os.makedirs(R+'/result',exist_ok=True)
b=os.path.expanduser('~/sd/build/bin/'); b+= 'sd-cli' if os.path.exists(b+'sd-cli') else 'sd'; m=os.path.expanduser('~/m/'); slow=0
for i in range(c['start'],c['start']+c['count']):
    if i%c['jobs']!=n: continue
    f=face(i); o=f"{R}/result/{f['id']}.jpg"
    if os.path.exists(o): continue
    t=time.time(); png=f['id']+'.png'
    try: r=subprocess.run([b,'--diffusion-model',m+'model.gguf','--vae',m+'ae.safetensors','--llm',m+'llm.gguf','-p',f['prompt'],'--cfg-scale','1.0','--steps',str(c['steps']),'-W',str(c['size']),'-H',str(c['size']),'--seed',str(f['seed']),'-t','4','--vae-tiling','-o',png],capture_output=True,text=True,timeout=600)
    except subprocess.TimeoutExpired: print('machine too slow, stopping'); break
    f['seconds']=round(time.time()-t)
    if not os.path.exists(png): print(f['id'],'FAILED',(r.stdout+r.stderr)[-800:],flush=True); f['code']=r.returncode; f['log']=(r.stdout+r.stderr)[-800:]
    else: subprocess.run(['convert',png,'-quality','90',o],check=True)
    json.dump(f,open(o[:-3]+'json','w'),indent=1); g('add','-A'); g('commit','-qm',f"Face {f['id']}")
    for k in range(8):
        sync(); g('rebase','-q','origin/out')
        if g('push','origin','out:presenter-faces-out').returncode==0: break
        time.sleep(2+k)
    print(f['id'],f['seconds'],'saved' if k<7 else 'push failed',flush=True)
