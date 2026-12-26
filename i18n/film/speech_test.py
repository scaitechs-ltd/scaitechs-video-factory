"""Free speech test for the closed list i18n/speech_films.json (Flavio, 26 Dec 2026). First every machine must prove itself: eight seconds of wrong speech are planted in its first film.
Only when the test finds them at that place, and not in the untouched film, are its verdicts written. python3 speech_test.py RESDIR LANG PART PARTS MINUTES
Results: film_speech/LANG/KEY.json. Nothing is published.   Author: Flavio Negri, SCAITECHS LTD."""
import sys,os,json,time,subprocess,datetime
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
R,LANG,PART,N,M=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5]); sys.argv=[sys.argv[0],R,LANG,'large-v3-turbo','/tmp/none']
import speech_hear as H,speech_judge as J
T0=time.time(); now=lambda:datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'); rd=lambda f:json.load(open(f,encoding='utf8')); git=lambda *a:subprocess.run(['git','-C',R,*a],capture_output=True,text=True)
Q=rd(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','speech_films.json')); out=f'{R}/film_speech/{LANG}'; os.makedirs(out,exist_ok=True); L=[]
for k,run in list(Q['films'].items())[PART::N]:
    d=rd(f'{R}/films/{LANG}/{k}_{LANG}.result.json'); f=f'{out}/{k}.json'
    if d.get('run')!=run: print(k,'drawn again since the list was closed: not tested here'); continue
    if os.path.exists(f) and rd(f).get('run')==run and rd(f).get('voice_sig')==d['voice_sig']: continue
    L.append(k)
print(len(L),'films',flush=True)
if not L: sys.exit()
W=H.model()
def words(k): return rd(f'{R}/voice/{LANG}/{k}_{LANG}.words.json')
def save(f,o,msg):
    json.dump(o,open(f,'w',encoding='utf8'),ensure_ascii=False,indent=1); git('add','film_speech'); git('commit','-qm',msg)
    for _ in range(12):
        if git('push','-q','origin','HEAD:i18n-results').returncode==0: return
        git('pull','-q','--rebase','origin','i18n-results'); time.sleep(2)
    sys.exit('result not saved')
proof=None
for k in L:
    if (time.time()-T0)/60>M: print('time is up'); break
    try: d,x=H.film(k)
    except Exception as e: print(k,'film not read',repr(e)[:150],flush=True); continue
    w=words(k); r=J.judge(w['words'],H.hear(W,x),w['dur'])
    if proof is None:
        y,at=H.plant(x); p=J.judge(w['words'],H.hear(W,y),w['dur']); near=lambda q:[i for i in q['faults'] if at-4<=i['at']<=at+9]; good={i['why'] for i in near(p)}=={'script not heard','speech that is not in the script here'} and not near(r)
        os.makedirs(out+'/proof',exist_ok=True); save(f'{out}/proof/{k}.json',dict(film=k,when=now(),planted_at=at,found=good,planted=p,untouched=r),f'speech test proof {k}'); print('PROOF on',k,'found:',good,flush=True)
        if not good: sys.exit('this machine did not find the planted speech, or the film has a fault there: no verdict written')
        proof=k
    save(f'{out}/{k}.json',dict(key=k,lang=LANG,run=d['run'],voice_sig=d['voice_sig'],test='speech recogniser large-v3-turbo, fixed limits',proof=proof,when=now(),**r),f'speech test {k}_{LANG}'); print(k,'PASS' if r['passed'] else 'FAIL',r['heard'],r['lowest_script'],r['lowest_speech'],[(i['why'],i['at']) for i in r['faults']],flush=True)
