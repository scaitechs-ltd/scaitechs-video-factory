"""One line per clip that is not finished: on the site or not, what blocks it, the three verdicts. Reads itc/live.json (English urls on the website; itc/collect.run renews it). Author: Flavio Negri."""
import sys,types,json,importlib.util
sys.modules['publish_web']=types.SimpleNamespace(ROOT='/home/claude/wt-main'); s=importlib.util.spec_from_file_location('pl','/home/claude/wt-main/tools/publish_lang_clips.py'); m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
R='/home/claude/wt-res'; C={n:v.get("url") for n,v in json.load(open("/home/claude/wt-itc/itc/live.json")).items()}; D=m.load('/home/claude/wt-main/status/lang_clips.json'); live={f'{k}_{z}':q for k,g in D.items() for z,q in g['it'].items()}; U=m.load('/home/claude/wt-main/uploads/lang_clips_uploaded.json')
import glob
for f in sorted(glob.glob(R+'/itc/*.json')):
    i=m.load(f); n=i['name']; w=m.why_not(R,i)
    if not w and U.get(n,{}).get('run')==i['run'] : continue
    if n in live and U.get(n,{}).get('run')==i['run'] and live[n]['english']==C.get(n): continue
    p=m.load(f'{R}/itc_pic/{n}.json'); g=m.load(f'{R}/itc_rev/{n}.json'); q=m.load(f'{R}/itc_speech/{n}.json'); r=i['run']
    print(n,'LIVEOLD' if n in live else '-','url' if i['url_en']==C.get(n) else 'URLOLD','|',w,'| pic',p.get('verdict') if p.get('run')==r else '-','| gem',(g.get('verdict'),[x['detail'][:140] for x in g['issues'] if x['severity'].lower() in('high','critical')]) if g.get('run')==r else '-','| sp',m.speech_ok(q,i) if q.get('run')==r else '-')
