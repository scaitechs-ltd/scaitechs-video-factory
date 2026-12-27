import sys,types,json,glob,os,importlib.util
sys.modules['publish_web']=types.SimpleNamespace(ROOT='/home/claude/wt-main'); s=importlib.util.spec_from_file_location('pl','/home/claude/wt-main/tools/publish_lang_clips.py'); m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
import collections; R='/home/claude/wt-res'; D=m.load('/home/claude/wt-main/status/lang_clips.json'); live={f'{k}_{z}' for k,g in D.items() for z in g['it']}; c=collections.Counter(); L=[]
for f in sorted(glob.glob(R+'/itc/*.json')):
    i=m.load(f); w=m.why_not(R,i); n=i['name']
    if n in live: c['live']+=1; continue
    c[' + '.join(w) or 'READY']+=1
    if w==['picture sheet']: L.append(n)
print(c.most_common()); json.dump(L,open('/tmp/L.json','w')); print('need only the picture check',len(L),sum(n.endswith('short') for n in L))
T=[]
for f in sorted(glob.glob(R+'/itc/*.json')):
    i=m.load(f); n=i['name']; p=m.load(f'{R}/itc_pic/{n}.json'); w=m.why_not(R,i)
    if n in live or n in m.HOLD or p.get('run')==i['run'] or 'text' in w or 'automatic checks' in w: continue
    T.append(n)
json.dump(T,open('/tmp/L.json','w')); print('sheets to look at now',len(T))
