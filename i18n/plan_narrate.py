import json,os,glob,sys,hashlib,time
R='res/'; sys.path.insert(0,'i18n'); Q=json.load(open('i18n/narrate_queue.json')); B=json.load(open('i18n/budget.json')); D=time.strftime('%Y-%m-%d')
if B.get('stopped'): print('m=[]'); print('n=0'); print('STOPPED by Flavio, see i18n/budget.json',file=sys.stderr); sys.exit()
V=[json.load(open(f)) for f in glob.glob(R+'voice/*/*.json') if '.words.' not in f]
if D<=B['credit']['until'] and not B.get('credit_used_up'): used,cap=sum(v['characters'] for v in V),B['credit']['ceiling']
else: used,cap=sum(v['characters'] for v in V if v.get('date','')>(B.get('credit_used_up') or B['credit']['until'])),B['after']['total']   # about 49 pounds in total from here on, half of the 100 pounds shared with the English recordings
J=[]; tot=0
for l in Q['langs']:
    for k in Q['keys']:
        f=f'{R}texts_{l}/{k}.json'; f=f if os.path.exists(f) else f'{R}texts/{k}.json'; v=f'{R}voice/{l}/{k}_{l}.json'
        if not os.path.exists(f): print(k,'no text',file=sys.stderr); continue
        d=json.load(open(f))
        if not [r for r in d.get('reviews',[]) if 'lite' not in r['model'] and 'gemma' not in r['model']] or any(x[1]==l for x in d['faults']): print(k,l,'text not approved',file=sys.stderr); continue
        sig=__import__('saysig').sig(d,l)
        if os.path.exists(v) and json.load(open(v)).get('sig')==sig and not Q.get('again'): continue
        n=int(sum(len(u['t'][l]) for u in d['units'])*1.45)
        b=int(n*1.7)
        if os.path.exists(v): n=int(n*.35)   # good paragraphs are kept from the last recording
        if used+tot+n*1.2>cap: print(k,l,'would pass the agreed ceiling: not recorded',file=sys.stderr); continue
        tot+=n; J.append(dict(key=k,lang=l,budget=b,text=f[len(R):]))
J=J[:250]; print('m='+json.dumps(J)); print('n=%d'%len(J)); print(len(J),'recordings planned, about',tot,'characters; used so far',used,'of',cap,file=sys.stderr)
