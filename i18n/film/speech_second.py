"""Second listening for films that failed the free speech test. A recogniser sometimes skips a stretch of a long film. So only the stretches in question are cut out and heard again,
alone; the same fixed limits decide on the whole film. First the machine must show that planted wrong speech is still found after the second listening.
A film that fails here too stays failed. python3 speech_second.py RESDIR LANG PART PARTS   Nothing is published.   Author: Flavio Negri, SCAITECHS LTD."""
import sys,os,json,time,subprocess,datetime
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
R,LANG,PART,N=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); sys.argv=[sys.argv[0],R,LANG,'large-v3-turbo','/tmp/none']
import speech_hear as H,speech_judge as J
now=lambda:datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'); rd=lambda f:json.load(open(f,encoding='utf8')); git=lambda *a:subprocess.run(['git','-C',R,*a],capture_output=True,text=True); out=f'{R}/film_speech/{LANG}'
Q=rd(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','speech_films.json'))['films']; L=[]
for k,run in Q.items():
    f=f'{out}/{k}.json'
    if os.path.exists(f):
        o=rd(f); d=rd(f'{R}/films/{LANG}/{k}_{LANG}.result.json')
        if not o['passed'] and 'second' not in o and o['run']==run==d['run'] and o['voice_sig']==d['voice_sig']: L.append(k)
L=sorted(L)[PART::N]; print(len(L),'films',L,flush=True)
if not L: sys.exit()
W=H.model()
def words(k): return rd(f'{R}/voice/{LANG}/{k}_{LANG}.words.json')
def twice(w,x):
    h=H.hear(W,x); r=J.judge(w['words'],h,w['dur']); first=r
    for _ in range(2):
        if r['passed'] or len(r['faults'])>8: break
        for q in r['faults']:
            a=max(0.,q['at']-14); b=min(len(x)/H.SR,q['at']+J.WIN+14); z=[[t,s+a,e+a,p] for t,s,e,p in H.hear(W,x[int(a*H.SR):int(b*H.SR)])]; lo=a+(2 if a else 0); hi=b-2
            h=sorted([i for i in h if not lo<=i[1]<hi]+[i for i in z if lo<=i[1]<hi],key=lambda i:i[1])
        r=J.judge(w['words'],h,w['dur'])
    return first,r
def save(f,o,msg):
    json.dump(o,open(f,'w',encoding='utf8'),ensure_ascii=False,indent=1); git('add','film_speech'); git('commit','-qm',msg)
    for _ in range(12):
        if git('push','-q','origin','HEAD:i18n-results').returncode==0: return
        git('pull','-q','--rebase','origin','i18n-results'); time.sleep(2)
    sys.exit('result not saved')
k=L[0]; d,x=H.film(k); w=words(k); y,at=H.plant(x); f1,p=twice(w,y); good={i['why'] for i in p['faults'] if at-4<=i['at']<=at+9}=={'script not heard','speech that is not in the script here'}
save(f'{out}/proof/second_{k}.json',dict(film=k,when=now(),planted_at=at,found=good,planted=p),f'speech test, second listening, proof {k}'); print('PROOF on',k,good,flush=True)
if not good: sys.exit('planted speech not found after the second listening: no verdict written')
for k in L:
    f=f'{out}/{k}.json'; o=rd(f)
    try: d,x=H.film(k)
    except Exception as e: print(k,'film not read',repr(e)[:150]); continue
    f1,r=twice(words(k),x); save(f,dict({**o,**r},second=True,first_listening=o['faults'],proof='second_'+L[0],when=now()),f'speech test, second listening {k}_{LANG}')
    print(k,'PASS' if r['passed'] else 'FAIL',r['heard'],r['lowest_script'],r['lowest_speech'],r['faults'],flush=True)
