"""Which shorts and reels are ready to be made: text reviewed, not yet made with this text. Author: Flavio Negri."""
import json,os,glob,sys,hashlib,time
R='res/'; Q=json.load(open('i18n/shorts_queue.json')); B=json.load(open('i18n/budget.json')); Q['langs']=os.environ.get('LANGS','').split() or Q['langs']; D=time.strftime('%Y-%m-%d'); V=[json.load(open(f)) for f in glob.glob(R+'voice/*/*.json') if '.words.' not in f]
over=D>B['credit']['until'] or B.get('credit_used_up'); used=sum(v['characters'] for v in V if not over or v.get('date','')>(B.get('credit_used_up') or B['credit']['until'])); cap=B['after']['total'] if over else B['credit']['ceiling']; J=[]
for l in Q['langs']:
    K={}
    for f in sorted(glob.glob(f'{R}shorts_{l}/*.json')):
        n=os.path.basename(f)[:-5]; k=n.rsplit('_',1)[0]
        if Q.get('names') and n not in Q['names'] and k not in Q['names']: continue
        d=json.load(open(f))
        if l!='es' and not d.get('reviewed'): print(n,l,'not reviewed yet',file=sys.stderr); continue
        sig=hashlib.sha1((json.dumps(d,sort_keys=True)+str(Q.get('build',1))).encode()).hexdigest()[:12]; o=f'{R}films_shorts/{l}/{n}.json'
        if os.path.exists(o) and json.load(open(o)).get('sig')==sig: continue
        c=int(sum(len(u['t'][l]) for u in d['units'])*1.7*1.45)+400
        if used+c>cap: print(n,l,'would pass the agreed ceiling',file=sys.stderr); continue
        used+=c; K.setdefault(k,[]).append(f'{n}:{sig}:{c}')
    J+=[dict(key=k,lang=l,names=' '.join(v)) for k,v in K.items()]
J=J[:250]; print('m='+json.dumps(J)); print('n=%d'%len(J)); print(len(J),'topics planned',file=sys.stderr)
