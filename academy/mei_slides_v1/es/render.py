"""Italian slides of Mei's welcome video. All times come from timing_es.json.
  python3 render.py                 render every slide to out/slideNN_es.mp4 (1920x1080, 25 fps, no sound)
  python3 render.py 4 17 23         only these shots (23 = final card)
  python3 render.py --stills [n..]  early, middle and final still of each shot in stills/
  python3 render.py --at 4 7.5 9.9  stills of one shot at given seconds
  python3 render.py --preview       contact sheet with the final state of every slide
Option --jobs N = shots rendered at the same time (default: number of CPU cores).
MEI_TIMING=/path/other.json uses another timing file."""
import sys,os,subprocess,time
from multiprocessing import Pool
from lib import C,W,H,FPS,FD,TIMING,dur,cairo,Image,ImageDraw,ImageFont
HERE=os.path.dirname(os.path.abspath(__file__)); ALL=[3,4,6,7,8,10,11,12,14,15,17,18,20,21,23]
def maker(n):
    if n in(4,6,8): m=__import__(f'shot{n:02d}'); return m.draw
    if n in(11,14,18,20,21):
        import scenes as S; f=getattr(S,f'mk{n}')()
        return lambda c,t:f(cairo.Context(c.s),t)
    import shots_new as N; return N.MK[n]()
def frame(c,f,t):
    c.c.save(); f(c,t); c.c.restore(); c.s.flush()
def canvas(n):
    c=C(); c.trk=-.02 if n in(4,6,8) else -.006; return c
def grab(n,ts):
    f=maker(n); c=canvas(n); o=[]
    for t in ts: frame(c,f,t); o.append(Image.frombuffer('RGBA',(W,H),bytes(c.s.get_data()),'raw','BGRA',0,1).convert('RGB'))
    return o
def clip(n):
    t0=time.time(); os.makedirs(f'{HERE}/out',exist_ok=True); f=maker(n); c=canvas(n); N=round(dur(n)*FPS); tmp=f'{HERE}/out/_tmp_{n:02d}.mp4'; dst=f'{HERE}/out/slide{n:02d}_es.mp4'
    ff=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt bgr0 -s {W}x{H} -r {FPS} -i - -an -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -c:v libx264 -preset fast -crf 16 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -movflags +faststart'.split()+[tmp],stdin=subprocess.PIPE)
    for i in range(N): frame(c,f,i/FPS); ff.stdin.write(c.s.get_data())
    ff.stdin.close(); assert ff.wait()==0,f'ffmpeg failed on shot {n}'
    os.replace(tmp,dst); return n,N,time.time()-t0
def stills(n):
    d=dur(n); os.makedirs(f'{HERE}/stills',exist_ok=True)
    for k,t,im in zip(('early','middle','final'),(ts:=(d*.12,d*.5,d-.04)),grab(n,ts)): im.save(f'{HERE}/stills/slide{n:02d}_{k}.png')
    return n
def preview():
    cw,ch,g,b=620,349,18,46; R=5; sh=Image.new('RGB',(3*cw+4*g,R*(ch+b)+g),'#ffffff'); d=ImageDraw.Draw(sh); ft=ImageFont.truetype(FD%'SemiBold',26)
    for i,n in enumerate(ALL):
        im=grab(n,[dur(n)-.04])[0].resize((cw,ch),Image.LANCZOS); x,y=g+(i%3)*(cw+g),g+(i//3)*(ch+b); sh.paste(im,(x,y)); d.text((x,y+ch+5),TIMING['shots'][str(n)]['name'],fill='#14203c',font=ft)
    sh.save(f'{HERE}/Mei_Slides_ES_preview_v1.jpg',quality=92); print('Mei_Slides_ES_preview_v1.jpg')
if __name__=='__main__':
    A=sys.argv[1:]; J=os.cpu_count() or 1
    if '--jobs' in A: i=A.index('--jobs'); J=int(A[i+1]); del A[i:i+2]
    if A[:1]==['--at']:
        n=int(A[1]); os.makedirs(f'{HERE}/stills',exist_ok=True); ts=[float(x) for x in A[2:]]
        for t,im in zip(ts,grab(n,ts)): im.save(f'{HERE}/stills/slide{n:02d}_at_{t:05.2f}.png')
    elif A[:1]==['--preview']: preview()
    else:
        st=A[:1]==['--stills']; A=A[1:] if st else A; S=[int(x) for x in A] or ALL; bad=set(S)-set(ALL)
        if bad: raise SystemExit(f'no slide for shot {sorted(bad)}; slides are {ALL}')
        t0=time.time(); S.sort(key=lambda n:-dur(n))
        with Pool(min(J,len(S))) as p:
            for r in p.imap_unordered(stills if st else clip,S): print(f'shot {r}' if st else f'shot {r[0]}: {r[1]} frames in {r[2]:.0f} s',flush=True)
        print(f'finished in {time.time()-t0:.0f} s')
