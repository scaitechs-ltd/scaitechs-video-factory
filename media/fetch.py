"""Free clips for the reels, from more than one gallery. Runs on GitHub only. Nothing readable is stored in this public repository:
every clip and every preview sheet is sealed. Sources: Pixabay (Content License), Openverse limited to CC0 and public domain. Author: Flavio Negri."""
import sys,os,json,subprocess,urllib.request,urllib.parse,time,datetime,re
class mf: UA='scaitechs-video-factory/1.0 (info@scaitechs.com)'; BRANDS=(r"\b(logo|logos|brand|brands|trademark|apple|google|microsoft|windows|amazon|ibm|oracle|iphone|ipad|macbook|imac|" r"samsung|dell|cisco|hp|lenovo|sony|nike|coca|facebook|instagram|twitter|youtube|tesla|bmw|audi|mercedes)\b")
VP=open('/tmp/pub.txt').read().strip(); SP='5df653c27bebecc44a5c15dd8cc23cf65f91c252c53876a1c11630163bcf1616'
Q=json.load(open('media/queries.json')); os.makedirs('/tmp/c',exist_ok=True); os.makedirs('out',exist_ok=True)
seal=lambda a,b,k:subprocess.run([sys.executable,'/tmp/vault.py','seal',a,b,k],check=True)
def get(u,o):
    with urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'scaitechs-video-factory/1.0 (info@scaitechs.com)'}),timeout=120) as r: open(o,'wb').write(r.read())
def pixabay(q,n):
    p={'key':os.environ['PIXABAY_API_KEY'],'q':q[:100],'safesearch':'true','per_page':20,'lang':'en'}; o=[]
    for h in json.load(urllib.request.urlopen(urllib.request.Request('https://pixabay.com/api/videos/?'+urllib.parse.urlencode(p),headers={'User-Agent':mf.UA}),timeout=40)).get('hits',[]):
        if re.search(mf.BRANDS,h.get('tags',''),re.I) or h.get('duration',9)<5: continue
        v=h['videos'].get('medium') or h['videos']['small']
        o.append(dict(id=f"pixabay_v{h['id']}",kind='video',dl=v['url'],page=h['pageURL'],author=h.get('user',''),tags=h.get('tags',''),licence='Pixabay Content License',gallery='Pixabay'))
    return o[:n]
def openverse(q,n):
    u='https://api.openverse.org/v1/images/?'+urllib.parse.urlencode({'q':q,'license':'cc0,pdm','size':'large','page_size':20,'mature':'false'})
    try: R=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'scaitechs-video-factory/1.0 (info@scaitechs.com)'}),timeout=40)).get('results',[])
    except Exception as e: print('openverse',q,e); return []
    return [dict(id='openverse_'+h['id'][:8],kind='photo',dl=h['url'],page=h.get('foreign_landing_url',''),author=h.get('creator') or '',tags=h.get('title') or '',licence=h['license'].upper()+' '+str(h.get('license_version') or ''),gallery='Openverse, '+str(h.get('source'))) for h in R if (h.get('width') or 0)>=1400 and not re.search(mf.BRANDS,h.get('title') or '',re.I)][:n]
rows=[]
for name,q in Q.items():
    qs=q if isinstance(q,list) else [q]; C=[]
    for x in qs:
        try: C+=pixabay(x,4)
        except Exception as e: print('pixabay',x,e)
        time.sleep(1)
    if name in ('papers','archive','blueprint','lab','bridge','control','gears','library') : C+=openverse(qs[0],2)
    k=0
    for c in C:
        if k>=5: break
        n=f'{name}_{k+1}'; src=f'/tmp/c/{n}.src'; mp=f'/tmp/c/{n}.mp4'
        try: get(c['dl'],src)
        except Exception as e: print(n,'download',e); continue
        crop='scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,fps=30,setsar=1'
        i=['-ss','0.5','-i',src] if c['kind']=='video' else ['-loop','1','-i',src]
        if subprocess.run(['ffmpeg','-v','error','-y',*i,'-t','4.2','-vf',crop,'-an','-c:v','libx264','-crf','27','-preset','medium','-pix_fmt','yuv420p',mp]).returncode: continue
        fr=int(subprocess.run(['ffprobe','-v','error','-count_packets','-select_streams','v','-show_entries','stream=nb_read_packets','-of','csv=p=0',mp],capture_output=True,text=True).stdout.strip().strip(',') or 0)
        if fr<90: continue
        k+=1; seal(mp,f'out/{n}.enc',VP); rows.append(dict(name=n,frames=min(fr,126),query=qs[0],**{z:c[z] for z in('id','page','author','licence','gallery','tags','kind')},date=str(datetime.date.today())))
    print(name,k,flush=True)
from PIL import Image,ImageDraw
W=[]
for r in rows:
    im=Image.new('RGB',(4*150,267+22),'#111')
    for j,t in enumerate((0.1,1.3,2.6,3.6)):
        f=f'/tmp/c/{r["name"]}_{j}.jpg'; subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',f'/tmp/c/{r["name"]}.mp4','-frames:v','1','-vf','scale=150:267',f])
        if os.path.exists(f): im.paste(Image.open(f),(j*150,22))
    ImageDraw.Draw(im).text((6,5),r['name'],fill='#fff'); W.append(im)
for s in range(0,len(W),15):
    g=W[s:s+15]; S=Image.new('RGB',(1800,289*5),'#000')
    for i,im in enumerate(g): S.paste(im,(i%3*600,i//3*289))
    S.save('/tmp/s.jpg',quality=80); seal('/tmp/s.jpg',f'out/sheet_{s//15:02d}.enc',SP)
json.dump(rows,open('/tmp/rows.json','w'),ensure_ascii=False,indent=1); seal('/tmp/rows.json','out/rows.enc',SP); print(len(rows),'clips')
