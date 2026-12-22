"""Word times for a recorded part. Sentences are matched to the pauses in the recording, words are placed inside by length and commas."""
import re,subprocess,html,numpy as np
def sil(mp3):
    o=subprocess.run(['ffmpeg','-hide_banner','-i',mp3,'-af','silencedetect=noise=-38dB:d=0.12','-f','null','-'],capture_output=True,text=True).stderr
    s=[float(x) for x in re.findall(r'silence_start: (-?[\d.]+)',o)]; e=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',o)]
    h,m,x=re.search(r'Duration: (\d+):(\d+):([\d.]+)',o).groups(); D=int(h)*3600+int(m)*60+float(x)
    return [(max(0,a),b) for a,b in zip(s,e+[D]*(len(s)-len(e)))],D
def ssml_text(x):
    x=re.sub(r'<!--.*?-->','',x,flags=re.S); x=re.sub(r'<sub alias="([^"]*)">(.*?)</sub>',lambda m:'\x01'+re.sub(r'\s+','\x02',re.sub('<.*?>','',m[2]).strip())+'\x03'+re.sub(r'\s+','\x02',m[1])+'\x04',x,flags=re.S)
    br=lambda m:' \x05 ' ; x=re.sub(r'<break[^>]*>',br,x); x=re.sub(r'</p>|</voice>|</s>',' \x05 ',x); x=re.sub(r'<[^>]+>','',x); return html.unescape(x)
def syl(w): # rough spoken length
    w0=re.sub(r"[^A-Za-z0-9.]",'',w); n=0
    for t in re.findall(r'\d+(?:\.\d+)*|[A-Z]{2,}(?![a-z])|[A-Za-z]+',w0):
        if t[0].isdigit(): n+=sum(1.35 for c in t if c!='.')+t.count('.')*1.2
        elif t.isupper() and len(t)<6: n+=len(t)*1.05
        else: n+=max(1,len(re.findall(r'[aeiouy]+',t.lower()))-(t.lower().endswith('e') and len(t)>3))
    return max(.6,n)+.35
def words(mp3,ssml):
    gaps,D=sil(mp3); t=ssml_text(open(ssml,encoding='utf8').read()); toks=[]
    for w in t.split():
        if w=='\x05':
            if toks: toks[-1][3]=max(toks[-1][3],2)
            continue
        m=re.findall('\x01(.*?)\x03(.*?)\x04',w); shown=re.sub('\x01(.*?)\x03(.*?)\x04',lambda m:m[1],w).replace('\x02',' '); said=re.sub('\x01(.*?)\x03(.*?)\x04',lambda m:m[2],w).replace('\x02',' ')
        p=2 if re.search(r'[.?!:]["”)]*$',shown) else 1 if re.search(r'[,;)]["”]*$|[–—]$',shown) else 0
        toks.append([shown,said,sum(syl(x) for x in said.split()),p])
    # segments between any punctuation; DP assigns segment ends to pauses (or to no pause)
    seg=[];cur=[]
    for k in toks:
        cur.append(k)
        if k[3]: seg.append(cur);cur=[]
    if cur: seg.append(cur)
    st=0.0; G=[g for g in gaps if g[1]-g[0]>=.12]
    if G and G[0][0]<.05: st=G[0][1]; G=G[1:]
    end=D
    if G and G[-1][1]>D-.05: end=G[-1][0]; G=G[:-1]
    L=[sum(k[2] for k in s) for s in seg]; sp=(end-st-sum(b-a for a,b in G))/sum(L); n=len(seg); m=len(G)
    INF=1e18; best=np.full((n+1,m+1),INF); bk={}; best[0][0]=0 # after i segments, last pause used index j (1-based), 0 = start
    for i in range(n):
        for j in range(m+1):
            if best[i][j]>=INF: continue
            a=G[j-1][1] if j else st; dur=0
            for q in range(i,min(n,i+7)):       # segments i..q share one stretch without a used pause
                dur+=L[q]*sp; skip=sum(3.5 if s[-1][3]==2 else .25 for s in seg[i:q])
                if q==n-1:
                    c=best[i][j]+((end-a-dur)/(.25+.12*dur))**2+skip
                    if c<best[n][m]: best[n][m]=c; bk[(n,m)]=(i,j,None)
                    break
                for r in range(j+1,min(m+1,j+14)):
                    g=G[r-1]; d=g[0]-a
                    if d>dur*2+1.5: break
                    ig=sum(min(3,(y-x)*5) for x,y in G[j:r-1]); eff=d-sum(y-x for x,y in G[j:r-1]); ln=g[1]-g[0]
                    c=best[i][j]+((eff-dur)/(.18+.13*dur))**2+skip+ig+(max(0,.5-ln)*4 if seg[q][-1][3]==2 else 0)
                    if c<best[q+1][r]: best[q+1][r]=c; bk[(q+1,r)]=(i,j,g)
    cuts=[];k=(n,m)
    while k[0]>0: i,j,g=bk[k]; cuts.append((i,k[0],G[j-1][1] if j else st,g[0] if g else end)); k=(i,j)
    out=[]
    for i,q,a,b in reversed(cuts):
        ks=[x for s in seg[i:q] for x in s]; inner=[g for g in G if g[0]>a+.05 and g[1]<b-.05]; tot=sum(x[2] for x in ks); sp_=(b-a-sum(y-x for x,y in inner)); acc=0
        for x in ks:
            t=a+sp_*acc/tot
            for u,v in inner:
                if t>=u-.12: t+=v-u
            out.append((x[0],round(t,2),x[3])); acc+=x[2]
    return out,D
