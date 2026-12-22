"""render.py NAME public|media  -> seg/NAME/<first frame>.mp4  (public = everything without a stock photo, media = the rest)"""
import sys,os,json,subprocess,threading,http.server,multiprocessing as mp,base64,time
from playwright.sync_api import sync_playwright
import imageio_ffmpeg,glob
H=os.path.dirname(os.path.abspath(__file__)); FF=glob.glob(os.path.dirname(imageio_ffmpeg.__file__)+'/binaries/ffmpeg*')[0]; FPS=30; WD=.28
def segments(d):
    """frame ranges [first,last) with kind; a photo scene also covers the start of the next scene, where it still slides out"""
    n=round(d['dur']*FPS); m=[False]*n
    for i,s in enumerate(d['scenes']):
        if s.get('media'):
            for f in range(max(0,int(s['s']*FPS)-1),min(n,int((s['e']+WD)*FPS)+2)): m[f]=True
    o=[];a=0
    for f in range(1,n+1):
        if f==n or m[f]!=m[a]: o.append((a,f,'media' if m[a] else 'public')); a=f
    return o
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k): super().__init__(*a,directory=f'{H}/r',**k)
    def log_message(s,*a): pass
def work(a):
    name,f0,f1=a; out=f'{H}/seg/{name}/{f0:05d}.mp4'
    if os.path.exists(out): return
    srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),Q); threading.Thread(target=srv.serve_forever,daemon=True).start(); err=[]
    t=out[:-4]+'.tmp.mp4'
    p=subprocess.Popen([FF,'-v','error','-y','-f','image2pipe','-c:v','mjpeg','-framerate','30','-i','-','-vf','scale=out_range=tv:out_color_matrix=bt709,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-threads','2','-crf','17','-preset','veryfast','-x264-params','keyint=60:open-gop=0',t],stdin=subprocess.PIPE)
    with sync_playwright() as pw:
        b=pw.chromium.launch(executable_path=os.environ.get('CHROME','/usr/bin/google-chrome'),args=['--no-sandbox','--force-color-profile=srgb','--disable-background-networking'])
        g=b.new_page(viewport={'width':1080,'height':1920}); g.on('pageerror',lambda e:err.append(str(e))); g.goto(f'http://127.0.0.1:{srv.server_port}/kit.html?v=timed/{name}.json'); g.evaluate('init()')
        c=g.context.new_cdp_session(g)
        for f in range(f0,f1):
            g.evaluate(f'seek({f/FPS})'); p.stdin.write(base64.b64decode(c.send('Page.captureScreenshot',{'format':'jpeg','quality':92,'optimizeForSpeed':True})['data']))
        b.close()
    p.stdin.close(); srv.shutdown()
    if p.wait()==0 and not err: os.rename(t,out)
    else: raise SystemExit(f'{name} {f0}: {err[:2]}')
def main(name,kind,n):
    d=json.load(open(f'{H}/timed/{name}.json')); os.makedirs(f'{H}/seg/{name}',exist_ok=True); J=[]
    for a,b,k in segments(d):
        if k==kind:
            z=a
            while z<b: e=b if b-z<450 else z+300; J.append((name,z,e)); z=e
    t=time.time()
    with mp.Pool(n) as p: p.map(work,J,1)
    fr=sum(j[2]-j[1] for j in J); print(f'{name} {kind}: {fr} frames in {time.time()-t:.0f} s, {fr/max(1,time.time()-t):.1f} per second',flush=True)
if __name__=='__main__': main(sys.argv[1],sys.argv[2],int(sys.argv[3]) if len(sys.argv)>3 else os.cpu_count())
