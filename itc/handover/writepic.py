import json,os,time,collections,glob
os.chdir('/home/claude/wt-res'); rd=lambda f:json.load(open(f)); V={}
for x in glob.glob('/tmp/ps/verdict_*.json'): V.update(rd(x))
L=rd('/tmp/L.json'); print('missing',set(L)-set(V)); c=collections.Counter()
for n in L:
    if n not in V: continue
    i=rd(f'itc/{n}.json'); v=V[n]; v.update(name=n,model='claude, stills viewed',run=i['run'],text_sig=i['text_sig'],at=time.strftime('%Y-%m-%dT%H:%MZ',time.gmtime()))
    if any(q['severity'] in('high','critical') for q in v['issues']): v['verdict']='NOT_GREEN'
    c[v['verdict']]+=1; json.dump(v,open(f'itc_pic/{n}.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(c)
