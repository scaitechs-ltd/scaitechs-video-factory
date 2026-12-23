"""Lists items of a scene that appear before the item above them. Diagrams may do this on purpose; bars, columns and steps usually should not."""
import sys,glob,os,json;sys.path.insert(0,'.');import kit
s=open('boards/nw_01_short.json').read(); print(json.dumps(kit.compile_('nw_01_short')[2]['scenes'][7].get('cols')))
def tm(x):
    for k in ('at','t','in','s','show'):
        if isinstance(x.get(k),(int,float)): return x[k]
def scan(n):
    o=[];k,kind,d,p=kit.compile_(n)
    for si,c in enumerate(d['scenes']):
        for key,v in c.items():
            if isinstance(v,list) and len(v)>1 and all(isinstance(x,dict) for x in v):
                t=[tm(x) for x in v]
                if None not in t and t!=sorted(t): o.append((n,si+1,c.get('type'),key,[((x.get('label') or x.get('text') or x.get('l1') or x.get('name')),round(y,1)) for x,y in zip(v,t)]))
    return o
open('boards/nw_01_short.json','w').write(s.replace('three#3','three#2')); print('must find it:',scan('nw_01_short')); open('boards/nw_01_short.json','w').write(s); print('fixed:',scan('nw_01_short'))
for f in sorted(glob.glob('boards/nw_*.json')):
    try: r=scan(os.path.basename(f)[:-5])
    except Exception as e: r=[]
    for x in r: print(*x)
