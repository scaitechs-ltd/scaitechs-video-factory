"""Free speech test of the finished Italian clips: a recogniser that never sees the script writes down what it hears, the fixed limits of i18n/film/speech_judge.py compare it with the script.
Every machine first has to find planted wrong speech. python3 speech.py RESDIR PART PARTS MINUTES   Results: itc_speech/NAME.json. Nothing is published.   Author: Flavio Negri, SCAITECHS LTD."""
import sys,os,json,time,subprocess,shutil,re,glob,numpy as np
G=os.getcwd(); R,PART,N,M=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]); REPO=os.environ['GITHUB_REPOSITORY']; sys.path.insert(0,G+'/tl/i18n/film'); sys.argv=[sys.argv[0],R,'it','large-v3-turbo','/tmp/none']
import speech_hear as H,speech_judge as J
T0=time.time(); rd=lambda f:json.load(open(f,encoding='utf8')); git=lambda *a:subprocess.run(['git','-C',R,*a],capture_output=True,text=True); out=R+'/itc_speech'; os.makedirs(out,exist_ok=True); L=[]
O=sorted(rd('itc/order.json'),key=lambda n:not os.path.exists(f'{R}/itc_rev/{n}.json'))   # the clips with a Gemini verdict first: they show how good this test is
for n in O:
    f=f'{R}/itc/{n}.json'
    if not os.path.exists(f): continue
    i=rd(f); o=f'{out}/{n}.json'
    if f'{n} PASS |' not in i.get('check',''): continue
    if os.path.exists(o):
        q=rd(o)
        if q['run']==i['run'] and(q.get('second') or(q['passed'] and not q['cut'])): continue   # a doubtful clip is heard a second time
    L.append(i)
L.sort(key=lambda i:not os.path.exists(f"{R}/itc_rev/{i['name']}.json")); L=L[PART::N]; print(len(L),'clips',flush=True)
if not L: sys.exit()
sec=lambda s:sum(float(x)*y for x,y in zip(s.replace(',','.').split(':'),(3600,60,1)))
def load(i):
    n=i['name']; D=f"/tmp/a/{i['run']}_{i['artifact']}"
    if not os.path.isdir(D):
        for x in glob.glob('/tmp/a/*'): shutil.rmtree(x)
        subprocess.run(['gh','run','download',str(i['run']),'-R',REPO,'-n',i['artifact'],'-D',D],check=True)
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{D}/{n}.mp4','-vn','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).copy(); W=[]
    for b in re.split(r'\n\s*\n',open(f'{D}/{n}.srt',encoding='utf8').read().strip()):
        l=b.split('\n'); t=[k for k,z in enumerate(l) if '-->' in z]
        if not t: continue
        a,e=[sec(z.strip()) for z in l[t[0]].split('-->')]; w=' '.join(l[t[0]+1:]).split(); c=sum(len(z)+1 for z in w); p=0
        for z in w: W.append([z,round(a+(e-a)*p/c,2)]); p+=len(z)+1
    return x,W
def cut(W,h):
    """words whose end was swallowed: the beginning of a script word is heard where the whole word should be"""
    f=[]
    for w,t,*_ in h:
        for a in J.fold(w):
            if len(a)<3 or J.NUM.match(a): continue
            near=[b for z,q in W if abs(q-t)<=2.2 for b in J.fold(z)]
            if a in near: continue
            c=[b for b in near if b.startswith(a) and 1<=len(b)-len(a)<=3]
            if c and not any(b in J.fold(y[0]) for b in c for y in h if abs(y[1]-t)<=2.2): f.append([a,c[0],t])
    return f
W=H.model(); proof=None
for i in L:
    if (time.time()-T0)/60>M: print('time is up'); break
    n=i['name']
    try: x,w=load(i)
    except Exception as e: print(n,'not read',repr(e)[:150],flush=True); continue
    d=len(x)/16000; h=H.hear(W,x); r=J.judge(w,h,d)
    if proof is None:
        y,at=H.plant(x); p=J.judge(w,H.hear(W,y),d); near=lambda q:[z for z in q['faults'] if at-5<=z['at']<=at+10]; good=bool(near(p)) and not near(r); print('PROOF on',n,'found:',good,flush=True)
        if not good:
            if r['faults']: continue
            sys.exit('this machine did not find the planted speech: no verdict written')
        proof=n
    ct=cut(w,h); second=None
    if not r['passed'] or ct:   # second hearing, two seconds later on the clock: only what is heard wrong both times counts
        g=H.hear(W,np.concatenate([np.zeros(32000,np.float32),x])); g=[[z[0],round(z[1]-2,2),round(z[2]-2,2),*z[3:]] for z in g]; r2=J.judge(w,g,d); c2=cut(w,g); second=dict(passed=r2['passed'],faults=r2['faults'],cut=c2)
        if r2['passed'] and not r['passed']: r=r2; h=g
        ct=[z for z in ct if any(z[1]==y[1] and abs(z[2]-y[2])<3 for y in c2)]
    o=dict(name=n,run=i['run'],text_sig=i['text_sig'],test='speech recogniser large-v3-turbo, fixed limits',proof=proof,at=time.strftime('%Y-%m-%dT%H:%MZ',time.gmtime()),cut=ct,second=second,**r,words=h)
    json.dump(o,open(f'{out}/{n}.json','w',encoding='utf8'),ensure_ascii=False); git('add','itc_speech'); git('commit','-qm','Italian clips, free speech test')
    for _ in range(12):
        if git('push','-q','origin','HEAD:i18n-results').returncode==0: break
        git('pull','-q','--rebase','-X','theirs','origin','i18n-results').returncode and git('rebase','--abort'); time.sleep(2)   # two tests of one clip: the newer record wins, never a file with both
    print(n,'PASS' if r['passed'] else 'FAIL',r['heard'],[(z['why'],z['at']) for z in r['faults']],o['cut'],round(d),'s',flush=True)
