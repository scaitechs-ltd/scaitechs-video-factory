import json,os,glob,sys
R='res/'; sys.path.insert(0,'i18n'); Q=json.load(open('i18n/narrate_queue.json')); used=sum(json.load(open(f))['characters'] for f in [f for f in glob.glob(R+'voice/*/*.json') if '.words.' not in f]); cap=json.load(open('i18n/budget.json'))['ceiling']; J=[]; tot=0
for l in Q['langs']:
    for k in Q['keys']:
        f=f'{R}texts/{k}.json'; v=f'{R}voice/{l}/{k}_{l}.json'
        if not os.path.exists(f): print(k,'no text',file=sys.stderr); continue
        d=json.load(open(f))
        if not [r for r in d.get('reviews',[]) if 'lite' not in r['model'] and 'gemma' not in r['model']] or any(x[1]==l for x in d['faults']): print(k,l,'text not approved',file=sys.stderr); continue
        if os.path.exists(v) and not Q.get('again'): continue
        n=int(sum(len(u['t'][l]) for u in d['units'])*1.35)
        b=int(n*1.8)
        if used+tot+b>cap: print(k,l,'would pass the agreed ceiling: not recorded',file=sys.stderr); continue
        tot+=n; J.append(dict(key=k,lang=l,budget=b))
J=J[:250]; print('m='+json.dumps(J)); print('n=%d'%len(J)); print(len(J),'recordings planned, about',tot,'characters; used so far',used,'of',cap,file=sys.stderr)
