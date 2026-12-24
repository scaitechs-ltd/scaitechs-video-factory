"""Finishing step of the new films: takes the spoken sentence "I'm NAME, an AI-generated presenter." out of the voice and the picture together,
and writes a small permanent note "AI-generated presenter" in the bottom bar. No new picture render is needed.
Further cuts are listed in cuts.json: [{"key":"nw_10","sentence":"first words to take out","until":"first words to keep again","why":"..."}] (without "until": to the end of the sentence). Author: Flavio Negri, SCAITECHS LTD.
python3 cutline.py plan KEY...                         shows the cut of each film and says if it is not safe (changes nothing)
from cutline import sound; w,sb,S=sound(k,d,w,sb,S)    before the mix: voice, words, scenes and chapters without the sentence (also written to ep/KEY)
python3 cutline.py picture KEY rendered.mp4 out.mp4    after sound: the same frames taken out, the scene change repaired, the note drawn, one encode
All times are counted in whole pictures (30 a second), so voice and picture lose exactly the same length."""
import sys,os,json,math,re,subprocess,numpy as np
from build import nz,EP,H
from voice import load,SR
FPS=30; LEAD=.7; WD=.42; WX,WY,WW,WH=1920,1080,1920*1080,1920*1080*3//2
SHIFT=110; NX,NY=1264,1024          # the chapter dots move left by SHIFT; place of note.png
QUIET=.004                          # -48 dB, the same limit as fix.py
frame=lambda t:math.ceil((t+LEAD)*FPS-1e-6)   # first picture that shows time t
class Unsafe(Exception): pass
def extra(key): return [x for x in json.load(open(H+'/cuts.json')) if x['key']==key]
def find(w,x=None):
    W=w['words']
    if x:
        m=lambda i,q:sum([nz(z[0]) for z in W[i:i+len(q)]],[])[:len(q)]==q; c=[i for i in range(1,len(W)) if m(i,nz(x['sentence']))]
        if len(c)!=1: raise Unsafe(f'{x["sentence"]!r} was found {len(c)} times')
        i=c[0]; j=next((n for n in range(i+1,min(len(W),i+60)) if (m(n,nz(x['until'])) if x.get('until') else W[n-1][2]==2)),None)
        if j is None: raise Unsafe(f'the words after {x["sentence"]!r} were not found')
        return i,j
    c=[i for i in range(len(W)-1) if (lambda q:q[:1]==['im'] and q[2:]==['an','ai','generated','presenter'])(sum([nz(x[0]) for x in W[i:i+5]],[]))]
    if len(c)!=1: raise Unsafe(f'the sentence was found {len(c)} times')
    i=c[0]
    if i and W[i-1][2]<2: raise Unsafe('the sentence is part of a longer sentence')
    return i,next(n for n in range(i+5,min(len(W),i+40)) if W[n-1][2]==2)   # with everything that the presenter adds up to the full stop
def plan(w,S,d,x_=None):
    i,j=find(w,x_); W=w['words']; t0,t1=W[i][1],W[j][1]; A,B=frame(round(t0-.32,2)),frame(round(t1-.32,2))
    p=next(q for q,x in enumerate(w['parts']) if x[1]<=t0<x[1]+x[2]); f,s0,D=w['parts'][p]
    if t1>=s0+D: raise Unsafe('the next sentence is in another recorded part')
    from voice import part
    x=part(w,p,f,d); st=SR//200; e=np.sqrt(np.add.reduceat(x*x,np.arange(0,len(x),st))/st); q=e<QUIET; k=lambda t:int(round(t*200))
    ok=lambda a,t:k(a)>=8 and q[k(a)-8:max(k(a)+8,k(t-.1))].all()      # quiet 40 ms before the cut and from there to the next word
    run=lambda c,s:next((m for m in range(400) if not 0<=c+s*m<len(q) or not q[c+s*m]),400)/200; mid=W[i-1][2]<2
    if mid:   # the words before end inside a sentence: leave the pause that follows the words taken out, as after any other sentence
        g0,g1=k(t0-.06-s0),k(t1-.06-s0); g0-=run(g0,-1)*200; b0=g1-run(g1,-1)*200; b1=g1+run(g1,1)*200; A=B-round(((b1-g0)-(b1-b0))/200*FPS)   # silence start to silence start
    n=B-A; L=n/FPS; p0,p1=A/FPS-LEAD,B/FPS-LEAD
    a0=(g0+10)/200 if mid else p0-s0; off=next((o for o in sorted((o/200 for o in range(-60,51)),key=abs) if ok(a0+o,t0-s0) and ok(a0+o+L,t1-s0)),None)
    if off is None: raise Unsafe('no quiet place on both sides of the sentence')
    a=round(a0+off,6)
    if sum(A<=frame(z['start'])<B-2 for z in S)>1: raise Unsafe('the cut goes over more than one scene')
    s=next((m for m,z in enumerate(S) if abs(z['start']-p1)<.06),None); own=s is not None and any(abs(z['start']-p0)<.06 for z in S[:s])
    return dict(sentence=' '.join(z[0] for z in W[i:j]),words=[i,j],frames=[A,B],seconds=round(L,4),out=[round(p0,4),round(p1,4)],part=p,mid=mid,voice=[a,round(a+L,6)],voice_offset=off,pause=round(run(k(a)-1,-1)+run(k(a+L),1),2),
        kind='own scene' if own else 'ends a scene' if s is not None else 'starts a scene' if any(abs(z['start']-p0)<.06 for z in S) else 'inside a scene',
        wipe=dict(start=S[s]['start'] if s is not None else round(p1,4),shape=s%3 if s is not None else 1 if any(p0-.06<=z['start']<p1 for z in S) else 3))
def plans(key,w,S,d):   # all cuts of a film, the last one first, so that earlier times stay true
    if w.get('cutline'): raise Unsafe('already cut')
    c=sorted([plan(w,S,d,x) for x in [None]*(key.startswith('nw_') or 'generated presenter' in ' '.join(sum([nz(z[0]) for z in w['words']],[])))+extra(key)],key=lambda c:-c['frames'][0])
    if any(b['frames'][1]+15>a['frames'][0] for a,b in zip(c,c[1:])): raise Unsafe('two cuts are too close to each other')
    return c
def sound(key,d,w,sb,S):
    C=plans(key,w,S,d); src=json.load(open(d+'/sb.json')); m=json.load(open(d+'/meta.json'))
    CH=[[frame(-LEAD if n==0 else S[x['scene']-1]['start']),x['title']] for n,x in enumerate(sb['chapters'])]; full=frame(S[-1]['end'])
    for c in C:
        i,j=c['words']; p0,p1=c['out']; L=(c['frames'][1]-c['frames'][0])/FPS; mv=lambda t:round(t if t<=p0+.04 else p0 if t<p1-.04 else t-L,4); W=w['words']
        if c['mid']: W[i-1]=[re.sub(r'[,;:]$','',W[i-1][0])+'.',W[i-1][1],2]
        w['words']=W[:i]+[[a,round(t-L,2),v] for a,t,v in W[j:]]; w.setdefault('edits',[]).append([c['part'],*c['voice'],None,0,0,'soft'])
        w['parts']=[[f,s-(L if n>c['part'] else 0),D-(L if n==c['part'] else 0)] for n,(f,s,D) in enumerate(w['parts'])]; w['dur']=round(w['dur']-L,2)
        for s in S: s['start'],s['end']=mv(s['start']),mv(s['end'])
        gone=[n for n,s in enumerate(S) if s['end']-s['start']<.1]
        if len(gone)!=(c['kind']=='own scene'): raise Unsafe(f'{len(gone)} scenes would disappear')
        S=[s for n,s in enumerate(S) if n not in gone]; src['scenes']=[s for n,s in enumerate(src['scenes']) if n not in gone]
        for o in (src,sb):
            for x in o['chapters']: x['scene']-=sum(n<x['scene']-1 for n in gone)
        for x in m['chapters']: x['at']=round(x['at']-L,2) if x['at']>p1 else x['at']
        print(key,'cut:',c['sentence'],'|',c['kind'],'%.2f to %.2f s'%tuple(c['out']),'pause left',c['pause'],'s')
    for x in m['chapters']: x['at']=round(x['at'],1)
    sb['scenes']=S; w['cutline']=dict(cuts=C[::-1],chapters=CH,pictures=full)
    for f,o in (('words',w),('sb',src),('meta',m)): json.dump(o,open(f'{d}/{f}.json','w'),ensure_ascii=False)
    return w,sb,S
def grab(f,n,c=1):
    r=subprocess.run(['ffmpeg','-v','error','-ss',f'{max(0,n-.5)/FPS:.5f}','-i',f,'-frames:v',str(c),'-f','rawvideo','-pix_fmt','yuv420p','-'],capture_output=True,check=True).stdout
    if len(r)!=WH*c: raise SystemExit(f'{f}: picture {n} could not be read')
    return np.frombuffer(r,np.uint8).reshape(c,WH)
def bar(y,gap=90):   # title, dots, "AI-generated voice": left and right edge of each group in the bottom bar
    b=y[:WW].reshape(1080,1920)[1032:1076].astype(int); x=np.where((np.abs(b-np.median(b))>24).any(0))[0]; g=np.split(x,np.where(np.diff(x)>gap)[0]+1); return [(int(v[0]),int(v[-1])) for v in g]
def mask(p,shape):  # part of the picture that already shows the new scene, the same three shapes as r/types.js
    if shape==3: return np.full((1080,1920),p)     # same scene before and after: a short cross-fade
    X,Y=np.meshgrid(np.arange(1920)+.5,np.arange(1080)+.5); q=(1-p)
    return np.clip(X-q*1920+.5 if shape==0 else Y-q*1080+.5 if shape==1 else p*1150-np.hypot(X-960,Y-512)+.5,0,1)
count=lambda f:int(re.findall(r'\d+',subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=nb_frames','-of','csv=p=0',f],capture_output=True,text=True).stdout)[0])
def picture(key,src,dst,limit=None,vf=''):
    c=json.load(open(f'{EP}/{key}/words.json'))['cutline']; C=c['cuts']; n0=count(src)
    if abs(n0-c['pictures'])>2: raise SystemExit(f"{key}: the picture was not made from this storyboard ({n0} pictures, expected {c['pictures']})")
    # 1 the scene change after a cut still showed the scene that is gone: put the last kept picture there
    io=lambda p:4*p**3 if p<.5 else 1-(-2*p+2)**3/2; seg=[]; a0=0
    for h,x in enumerate(C):
        A,B=x['frames']; old=grab(src,A-1)[0].astype(np.float32); T=[(B+m)/FPS-LEAD-x['wipe']['start'] for m in range(14)]; K=[m for m in range(14) if T[m]<WD]; new=grab(src,B,len(K)); raw=f'{dst}.wipe{h}.yuv'
        with open(raw,'wb') as f:
            for m in K:
                a=mask(io(max(0,min(1,T[m]/WD))),x['wipe']['shape']); a[1024:]=1; u=a.reshape(540,2,960,2).mean((1,3)).ravel(); a=np.concatenate([a.ravel(),u,u]).astype(np.float32); f.write(np.round(old*(1-a)+new[m]*a).astype(np.uint8).tobytes())
        seg+=[(a0,A,None),(B,B+len(K),raw)]; a0=B+len(K)
    seg.append((a0,None,None)); out=lambda f:f-sum(min(f,x['frames'][1])-x['frames'][0] for x in C if f>x['frames'][0])
    # 2 the bar: the chapter dots move left where the note needs the room
    ch=c['chapters']; ends=[x[0] for x in ch[1:]]+[n0-330]; G=[]
    for (s,t),e in zip(ch,ends):
        m=next(v for v in range((s+e)//2,e) if all(not x['frames'][0]-2<=v<=x['frames'][1]+15 for x in C)); g=bar(grab(src,m)[0])
        if len(g)!=3 or not 1610<=g[2][0]<=1630: raise SystemExit(f'{key}: the bottom bar is not as expected at picture {m}: {g}')
        l,r=g[1]; l-=l%2
        G.append((l,r,g,t))
    SHIFT=max(110,max(x[1] for x in G)-NX+100); SHIFT+=SHIFT%2      # 13 or more chapters: a wider row of dots moves further left
    for l,r,g,t in G:
        if l-g[0][1]<SHIFT+30: raise SystemExit(f'{key}: no room for the note in the bar of "{t}": {g}')
    G=[x[:2] for x in G]
    w=max(r-l for l,r in G)+SHIFT+20; w+=w%2
    ex=str(G[-1][0]-10)
    for (l,_),e in list(zip(G,ends))[-2::-1]: ex=f'if(lt(n,{out(e)}),{l-10},{ex})'
    # 3 one encode
    I=[];F='';N=''
    for h,(a,b,raw) in enumerate(seg):
        if raw: I+=['-f','rawvideo','-pix_fmt','yuv420p','-s','1920x1080','-r',str(FPS),'-i',raw]; F+=f'[{h}:v]setsar=1[s{h}];'
        else: I+=(['-ss',f'{(a-.5)/FPS:.5f}'] if a else [])+(['-t',f'{(b-a+3)/FPS:.4f}'] if b else [])+['-i',src]; F+=f'[{h}:v]'+(f'trim=end_frame={b-a},' if b else '')+f'setpts=PTS-STARTPTS,setsar=1[s{h}];'
        N+=f'[s{h}]'
    fc=(F+N+f"concat=n={len(seg)}:v=1:a=0,settb=1/{FPS},setpts=N,split[v][q];"
        f"[q]crop={w}:46:'{ex}':1030[q];[v][q]overlay=x='{ex}-{SHIFT}':y=1030:format=yuv420[v];[{len(seg)}:v]scale=out_color_matrix=bt709:out_range=tv,format=yuva420p[t];[v][t]overlay={NX}:{NY}:format=yuv420,format=yuv420p{vf}[o]")
    subprocess.run(['ffmpeg','-v','error','-y',*I,'-i',H+'/note.png','-filter_complex',fc,'-map','[o]',*(['-t',str(limit)] if limit else []),'-r',str(FPS),
        '-c:v','libx264','-crf','18','-preset','veryfast','-x264-params','keyint=60:open-gop=0','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-video_track_timescale','15360','-movflags','+faststart',dst],check=True); [os.remove(x[2]) for x in seg if x[2]]
    # 4 checks: length, and the note is there in every chapter
    if vf: return
    n1=count(dst); want=out(n0) if not limit else round(limit*FPS)
    if n1!=want: raise SystemExit(f'{key}: {n1} pictures, expected {want}')
    for s,e in zip([0]+[out(x) for x in ends[:-1]],[out(x) for x in ends]):
        if (s+e)//2<n1:
            g=bar(grab(dst,(s+e)//2)[0],28)   # films with 12 chapters or more: the dots end close to the note, 28 px is enough
            if len(g)!=3 or not 1262<=g[2][0]<=1270 or g[2][0]-g[1][1]<20: raise SystemExit(f'{key}: the note is not right at picture {(s+e)//2}: {g}')
    print(key,'picture done:',n1,'pictures,',n0-out(n0),'taken out, note in',len(G),'chapters')
if __name__=='__main__':
    if sys.argv[1]=='picture': picture(*sys.argv[2:5],limit=float(sys.argv[5]) if len(sys.argv)>5 else None)
    else:
        import build
        for k in sys.argv[2:]:
            try:
                d,w,sb,S,ch,err=build.resolve(k)
                for c in plans(k,w,S,d)[::-1]: print(k,'safe',c['kind'],'|',c['sentence'],'|',c['out'],c['frames'],'voice offset',c['voice_offset'],'pause left',c['pause'],flush=True)
            except Unsafe as e: print(k,'NOT SAFE:',e,flush=True)
