"""Free speech test, step 1: a speech recogniser listens to the finished film (voice and music together) and writes down every word with its time.
It never sees the script. With "planted", eight seconds of speech from another place of the film are put over the right words, as in strong.py.
python3 speech_hear.py RESDIR LANG MODEL OUTDIR KEY[:planted] ...      Nothing is published.   Author: Flavio Negri, SCAITECHS LTD."""
import sys,os,json,subprocess,time,numpy as np
R,LANG,MODEL,OUT=sys.argv[1:5]; REPO=os.environ['GITHUB_REPOSITORY']; os.makedirs(OUT,exist_ok=True); SR=16000
def film(k):
    d=json.load(open(f'{R}/films/{LANG}/{k}_{LANG}.result.json',encoding='utf8')); D=f'/tmp/sp/{k}'; subprocess.run(['rm','-rf',D]); os.makedirs(D)
    i=subprocess.run(['gh','api',f'repos/{REPO}/actions/runs/{d["run"]}/artifacts?name=film-{LANG}-{k}','--jq','[.artifacts[]|select(.expired|not)]|sort_by(.created_at)|last|.id'],capture_output=True,text=True).stdout.strip()
    with open(D+'/z.zip','wb') as o: subprocess.run(['gh','api',f'repos/{REPO}/actions/artifacts/{i}/zip'],stdout=o,check=True)
    subprocess.run(['unzip','-qoj',D+'/z.zip',f'*{k}_{LANG}.mp4','-d',D],check=True); os.remove(D+'/z.zip')
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{D}/{k}_{LANG}.mp4','-vn','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).copy(); subprocess.run(['rm','-rf',D]); return d,x
def plant(x):
    t=len(x)/SR; a=int(.45*t*SR); b=int(.2*t*SR); y=x.copy(); y[a:a+8*SR]=x[b:b+8*SR]; return y,round(a/SR,2)
def model():
    from faster_whisper import WhisperModel
    return WhisperModel(MODEL,device='cpu',compute_type='int8',cpu_threads=os.cpu_count())
def hear(W,x):
    S,_=W.transcribe(x,language=LANG,beam_size=2,condition_on_previous_text=False,word_timestamps=True)
    return [[w.word.strip(),round(w.start,2),round(w.end,2),round(w.probability,2)] for s in S for w in (s.words or [])]
if __name__=='__main__':
    W=model()
    for a in sys.argv[5:]:
        k,_,p=a.partition(':'); d,x=film(k); at=None
        if p: x,at=plant(x)
        t=time.time(); w=hear(W,x); json.dump(dict(key=k,lang=LANG,run=d['run'],voice_sig=d['voice_sig'],model=MODEL,planted_at=at,seconds=round(len(x)/SR,2),took=round(time.time()-t),words=w),open(f"{OUT}/{k}{'_planted' if p else ''}_{MODEL}.json",'w',encoding='utf8'),ensure_ascii=False)
        print(k,p or 'clean',MODEL,len(w),'words',round(time.time()-t),'s for',round(len(x)/SR),'s of film',flush=True)
