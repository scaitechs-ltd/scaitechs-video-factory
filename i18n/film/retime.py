"""New word times, from the sound of the finished film, for paragraphs whose times were squeezed together. Words and sound stay as they are. python3 retime.py RESDIR LANG KEY ...   Author: Flavio Negri, SCAITECHS LTD."""
import sys,os,json,re,ast,difflib
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); R,LANG=sys.argv[1:3]; KEYS=sys.argv[3:]; sys.argv=[sys.argv[0],R,LANG,'large-v3-turbo','/tmp/none']
import speech_hear as H,speech_judge as J
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','narrate.py'),encoding='utf8').read(); G=dict(difflib=difflib,SR=1,fold=J.fold); exec(src[src.index('def times('):src.index("U=D['units']; best={}")],G); times=G['times']
def squeezed(w):
    o=set();i=0
    while i<len(w)-1:
        j=i
        while j<len(w)-1 and w[j+1][1]-w[j][1]<=.035: j+=1
        if j-i>=6: o.update(range(i,j+1))
        i=max(j,i+1)
    return o
W=None
for k in KEYS:
    f=f'{R}/voice/{LANG}/{k}_{LANG}.words.json'; d=json.load(open(f,encoding='utf8')); O=json.load(open(f'{R}/voice/{LANG}/{k}_{LANG}.json',encoding='utf8')); w=d['words']; bad=squeezed(w)
    if not bad: print(k,'nothing to do'); continue
    W=W or H.model(); _,x=H.film(k); P0={p['part']:p for p in O['parts']}; n=0
    U=json.load(open(f'{R}/texts_{LANG}/{k}.json',encoding='utf8'))['units']; C=[len(u['t'][LANG].split()) for u in U]; assert [x_ for u in U for x_ in u['t'][LANG].split()]==[z[0] for z in w] and [u['id'] for u in U]==[p['id'] for p in O['paragraphs']],k+': text and times differ'; c0=0
    for p,c in zip(O['paragraphs'],C):
        lo=P0[p['part']]['t0']+p['start']; hi=lo+p['dur']; I=list(range(c0,c0+c)); c0+=c   # by the text, not by the time: squeezed words can lie in the next paragraph
        if not bad&set(I): continue
        a=max(0,lo+J.LEAD-1); h=[(t,s+a-J.LEAD) for t,s,e,q in H.hear(W,x[int(a*H.SR):int((hi+J.LEAD+1)*H.SR)])]; h=[z for z in h if lo-.5<=z[1]<=hi+.3]; T=times(' '.join(w[i][0] for i in I),h,(lo,hi)); assert len(T)==len(I)
        for i,t in zip(I,T): w[i][1]=round(float(lo+t),3)
        n+=1; print(k,p['id'],len(I),'words from',round(lo,1),'to',round(hi,1),[z[1] for z in (w[i] for i in I)][::8],flush=True)
    assert not squeezed(w) and all(w[i][1]<=w[i+1][1]+.001 for i in range(len(w)-1)),k
    json.dump(d,open(f,'w',encoding='utf8'),ensure_ascii=False); print(k,n,'paragraphs timed again')
