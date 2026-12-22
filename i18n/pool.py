"""One worker per model until its free daily allowance is used up; every finished item is pushed at once. Author: Flavio Negri."""
import json,os,subprocess,threading,time
import gem
MODELS=['gemini-3.8-flash','gemini-3.7-flash','gemini-4-helium','gemini-4-argon','gemini-4-carbon','gemini-4-hydrogen','gemini-4-neon','gemini-3.6-flash','gemini-3.5-flash','gemini-3-flash-preview','gemini-3.5-flash-lite','gemini-3.1-flash-lite']
def run(R,folder,jobs,work,LIMIT,T0,say,models=MODELS):
    L=threading.RLock(); busy=set(); fails={}
    git=lambda *a:subprocess.run(['git','-C',R,*a],capture_output=True,text=True)
    def one(m):
        err=0; idle=0
        while time.time()-T0<LIMIT and err<4:
            with L: k=next((k for k in jobs(m) if k not in busy and fails.get(k,0)<4),None); k and busy.add(k)
            if not k:
                if not busy or idle>30: return
                idle+=1; time.sleep(20); continue
            t=time.time()
            try:
                o=work(k,m)
                with L:
                    os.makedirs(f'{R}/{folder}',exist_ok=True); json.dump(o,open(f'{R}/{folder}/{k}.json','w'),ensure_ascii=False,indent=1); git('add',folder); git('commit','-qm',f'{folder} {k}')
                    for _ in range(8):
                        if git('push','-q','origin','HEAD:i18n-results').returncode==0: break
                        git('pull','-q','--rebase','origin','i18n-results'); time.sleep(3)
                print(time.strftime('%T'),m,k,round(time.time()-t),'s',say(o),flush=True); err=0
            except gem.Quota as e: print(m,'allowance used up',str(e)[:100],flush=True); return
            except Exception as e: err+=1; fails[k]=fails.get(k,0)+1; print(m,k,type(e).__name__,str(e)[:160],flush=True); time.sleep(15)
            finally: busy.discard(k)
            time.sleep(6)
    T=[threading.Thread(target=one,args=(m,)) for m in models]; [t.start() for t in T]; [t.join() for t in T]
