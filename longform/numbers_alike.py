"""Numbers written alike: 'nine hundred and ninety-eight thousand' and '998,000' become the same. Used by the listening check of finish.py
on both sides, what the script says and what the listener heard (Flavio Negri, 25 December 2026). A different number stays different."""
import re
nz=lambda t:re.sub(r"[^a-z0-9 ]+",' ',t.lower().replace("'",'')).split()
ONE='zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split(); TEN='zero ten twenty thirty forty fifty sixty seventy eighty ninety'.split()
V={w:i for i,w in enumerate(ONE)}; V.update({w:i*10 for i,w in enumerate(TEN) if i>1}); ORD=dict(first=1,second=2,third=3,fifth=5,sixth=6,thirtieth=30)
def num(t):
    """clause by clause, so that two numbers in neighbouring sentences never run together"""
    return [z for c in re.split(r'(?<=[.?!,;:])["”’)]*\s+',t) for z in clause(c)]
def clause(t):
    t=re.sub(r'(?<=\d),(?=\d{3})','',t.lower().replace('’',"'")); t=re.sub(r'£\s?(\d+(?:\.\d+)?)',r'\1 pounds',t); t=t.replace('%',' per cent ').replace('percent','per cent'); t=re.sub(r'(\d)(st|nd|rd|th)\b',r'\1',t)
    a=nz(t); o=[]; i=0
    while i<len(a):
        j=i; tot=0; cur=None; last=None
        while j<len(a):
            w=a[j]; v=V.get(w,int(w) if w.isdigit() else None)
            if v is not None:
                if cur is None: cur=v
                elif last=='h' and v<100: cur+=v
                elif last=='t' and v<10: cur+=v
                elif last=='k' and v<1000: tot+=cur; cur=v
                else: break
                last='t' if w in TEN[2:] else 'n'
            elif w=='hundred' and (cur is None or cur<100): cur=(cur or 1)*100; last='h'
            elif w=='thousand' and (cur is None or cur<1000): cur=(cur or 1)*1000; last='k'
            elif w=='and' and last in('h','k') and j+1<len(a) and (a[j+1] in V or a[j+1].isdigit()): pass
            elif w=='a' and cur is None and j+1<len(a) and a[j+1] in('hundred','thousand'): pass
            else: break
            j+=1
        if cur is None: o.append(str(ORD.get(a[i],a[i]))); i+=1
        else: o.append(str(tot+cur)); i=j
    x=[]
    for z in o:
        if x and x[-1]=='20' and re.fullmatch(r'\d\d',z): x[-1]+=z
        elif z=='point' and x and x[-1].isdigit(): pass
        else: x.append(z)
    return x
def same(said,heard):
    """True when every number said in this passage was heard with the same value. Needs a number of four digits or more: short ones are not proof."""
    a=[z for z in num(said) if z.isdigit()]; b=[z for z in num(heard) if z.isdigit()]
    return bool(a) and any(len(z)>=4 for z in a) and all(z in b for z in a)
