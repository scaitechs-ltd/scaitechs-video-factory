"""Remove one wrong sentence from a recording, on silence. python3 cut.py KEY "first words of the sentence" """
import sys,json,numpy as np
from build import nz,EP
from mix import load,SR
k,ph=sys.argv[1:3]; d=f'{EP}/{k}'; w=json.load(open(d+'/words.json')); W=w['words']; q=nz(ph)
i=next(i for i in range(len(W)) if sum([nz(x[0]) for x in W[i:i+len(q)]],[])[:len(q)]==q and (i==0 or W[i-1][2]==2)); j=next(j for j in range(i,len(W)) if W[j][2]==2)+1
p=next(n for n,(m,t0,D) in enumerate(w['parts']) if t0<=W[i][1]<t0+D); m,t0,D=w['parts'][p]
assert not w.get('cuts') or all(c[0]!=p for c in w['cuts']),'one cut per part supported'
x=load(m,1)[:,0]; st=SR//200; e=np.sqrt(np.add.reduceat(x*x,np.arange(0,len(x),st))/st)
def quiet(t):  # middle of the silence just before the word at t
    c=int((t-t0)*200); lo=max(0,c-160); s=e[lo:c+12]<.004; best=(0,lo);a=None
    for n,v in enumerate(list(s)+[False]):
        if v and a is None: a=n
        if not v and a is not None:
            if n-a>best[0]: best=(n-a,lo+a)
            a=None
    return (best[1]+best[0]/2)/200,best[0]/200
a,sa=quiet(W[i][1]); b,sb=quiet(W[j][1]); L=b-a; print('removed:',' '.join(x[0] for x in W[i:j]),f'| part {p+1} {a:.2f}-{b:.2f}, silences {sa:.2f}/{sb:.2f} s'); assert sa>.15 and sb>.15
W=W[:i]+W[j:]; W=[[c,round(t-L,2) if t>t0+a else t,v] for c,t,v in W]; P=[]
for n,(m,s,D) in enumerate(w['parts']): P.append([m,s-(L if n>p else 0),D-(L if n==p else 0)])
w.update(words=W,parts=P,dur=round(w['dur']-L,2),cuts=w.get('cuts',[])+[[p,round(a,3),round(b,3)]]); json.dump(w,open(d+'/words.json','w'))
o=[];ln=[]
for c,t,v in W:
    if not ln: s=t
    ln.append(c)
    if v==2: o.append(f'[{s:7.2f}] '+' '.join(ln)); ln=[]
open(d+'/script.txt','w').write('\n'.join(o)+f"\n[{w['dur']:7.2f}] (end of recording)\n")
