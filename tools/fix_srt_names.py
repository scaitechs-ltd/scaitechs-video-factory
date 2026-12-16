#!/usr/bin/env python3
"""Keep product names whole in SRT captions: never split 'Maximo Application Suite' across lines or cues."""
import sys, re
PHRASES = ["Maximo Application Suite", "Red Hat OpenShift", "Maximo Integration Framework"]
def wrap(words, maxlen=42):
    text = " ".join(words)
    if len(text) <= maxlen: return [text]
    # best two-line split not inside a phrase
    best=None
    for k in range(1,len(words)):
        l1=" ".join(words[:k]); l2=" ".join(words[k:])
        if any(p in text and (l1.endswith(p.rsplit(" ",1)[0].split(" ")[0]) and False) for p in PHRASES): pass
        bad=False
        for p in PHRASES:
            pw=p.split()
            for j in range(1,len(pw)):
                if l1.endswith(" ".join(pw[:j])) and l2.startswith(" ".join(pw[j:])): bad=True
        if bad: continue
        score=max(len(l1),len(l2))
        if best is None or score<best[0]: best=(score,[l1,l2])
    return best[1] if best else [text]
def main(src, dst):
    blocks=open(src,encoding="utf-8").read().strip().split("\n\n")
    cues=[]
    for b in blocks:
        L=b.split("\n"); cues.append([L[0],L[1]," ".join(L[2:]).split()])
    for i in range(len(cues)-1):
        a=cues[i][2]; b=cues[i+1][2]
        for p in PHRASES:
            pw=p.split()
            for j in range(1,len(pw)):
                norm=lambda ws:[re.sub(r'[^\w]','',x) for x in ws]
                if norm(a[-j:])==pw[:j] and norm(b[:len(pw)-j])==pw[j:]:
                    if len(a)>j:  # move head of phrase forward
                        cues[i][2]=a[:-j]; cues[i+1][2]=pw[:j]+b
                    else:
                        cues[i][2]=a+b[:len(pw)-j]; cues[i+1][2]=b[len(pw)-j:]
                    a=cues[i][2]; b=cues[i+1][2]
    out=[]; mx=0
    for n,t,w in cues:
        lines=wrap(w, 42 if len(" ".join(w))>60 else 60); mx=max(mx,*map(len,lines))
        out.append("\n".join([n,t]+lines))
    open(dst,"w",encoding="utf-8").write("\n\n".join(out)+"\n")
    print(dst, "max line", mx)
if __name__=="__main__": main(sys.argv[1], sys.argv[2])
