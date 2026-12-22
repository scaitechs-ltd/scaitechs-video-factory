import http.server,threading,subprocess,os,sys,json
def serve(root):
    class Q(http.server.SimpleHTTPRequestHandler):
        def __init__(s,*a,**k): super().__init__(*a,directory=root,**k)
        def log_message(s,*a): pass
    v=http.server.ThreadingHTTPServer(('127.0.0.1',0),Q); threading.Thread(target=v.serve_forever,daemon=True).start(); return v.server_port
def run(root,times,cb,audit=False,q=92):
    from playwright.sync_api import sync_playwright
    port=serve(root)
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--no-sandbox','--force-color-profile=srgb']); g=b.new_page(viewport={'width':1920,'height':1080}); er=[]; g.on('pageerror',lambda e:er.append(str(e)))
        g.goto(f'http://127.0.0.1:{port}/page.html'); g.evaluate('init()')
        for t in times: g.evaluate(f'seek({t})'); cb(t,g.screenshot(type='jpeg',quality=q),(g.evaluate('audit()')+er) if audit else [])
        b.close()
    if er: raise SystemExit(er[0])
def chunk(root,a,b,out):
    t=out+'.tmp.mp4'; p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-c:v','mjpeg','-framerate','30','-i','-','-vf','scale=out_range=tv:out_color_matrix=bt709,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-crf','19','-preset','veryfast','-x264-params','keyint=60:open-gop=0',t],stdin=subprocess.PIPE)
    run(root,[i/30 for i in range(a,b)],lambda t,j,x:p.stdin.write(j)); p.stdin.close()
    if p.wait()==0: os.rename(t,out)
def render(d,D,out,sb,procs,audio=True):
    n=int(D*30); step=1800; J=[(a,min(n,a+step)) for a in range(0,n,step)]; fs=[]; live=[]
    for i,(a,b) in enumerate(J):
        f=f'{d}/c{i:03d}.mp4'; fs.append(f)
        if os.path.exists(f): os.remove(f)
    todo=list(zip(J,fs))
    while todo or live:
        while todo and len(live)<procs:
            (a,b),f=todo.pop(0); live.append(subprocess.Popen([sys.executable,os.path.abspath(__file__),d+'/web',str(a),str(b),f]))
        live[0].wait(); live=[x for x in live if x.poll() is None]
    miss=[f for f in fs if not os.path.exists(f)]
    if miss: raise SystemExit('missing chunks '+str(miss))
    open(d+'/l.txt','w').write(''.join(f"file '{f}'\n" for f in fs))
    if not audio: subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',d+'/l.txt','-c','copy','-movflags','+faststart',out],check=True); return
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',d+'/l.txt','-i',d+'/mix.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','160k','-movflags','+faststart','-metadata','artist=Flavio Negri','-metadata','title='+sb['title'],'-metadata','copyright=SCAITECHS LTD',out],check=True)
    [os.remove(f) for f in fs]; print('rendered',out)
if __name__=='__main__': chunk(sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4])
