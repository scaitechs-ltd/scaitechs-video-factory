"""Horizontal film (16:9) to vertical (9:16) with an automatic quality gate. usage: vertical.py film.mp4 film.vtt "Title" out.mp4 [seconds]
Nothing is cropped: the whole film stays visible at full width, with the title above and large subtitles below."""
import sys,re,json,subprocess as sp,os
from PIL import Image,ImageDraw,ImageFont
W,H=1080,1920;FH=608;FY=600;SAFE=(60,230,1020,1560)   # area that the Instagram and Facebook buttons do not cover
HERE=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
font=lambda st:sp.run(['fc-match','-f','%{file}',f'Inter:style={st}'],capture_output=True,text=True).stdout
FB,FM=font('Bold'),font('Medium')
LOGO=os.path.join(HERE,'assets/brand/logo_reversed.png');AI='AI-generated presenter and voice'
run=lambda c:sp.run(c,capture_output=True,text=True)
def wrap(d,t,f,w):
    L=[''];
    for x in t.split():
        y=(L[-1]+' '+x).strip()
        if d.textlength(y,font=f)<=w: L[-1]=y
        else: L.append(x)
    return [l for l in L if l]
def cues(v):
    T=lambda s:sum(float(x)*m for x,m in zip(reversed(s.split(':')),(1,60,3600)))
    return [(T(a),T(b),' '.join(t.split())) for a,b,t in re.findall(r'([\d:.]+) --> ([\d:.]+)[^\n]*\n(.+?)(?:\n\n|\Z)',open(v,encoding='utf-8').read(),re.S)]
def back(title,png):
    im=Image.new('RGB',(W,H),(9,16,38));d=ImageDraw.Draw(im);box={}
    for y in range(H): d.line((0,y,W,y),fill=(9,16+int(18*y/H),38+int(40*y/H)))
    lg=Image.open(LOGO).convert('RGBA');lg.thumbnail((330,80));im.paste(lg,(60,240),lg)
    for s in range(64,39,-2):
        f=ImageFont.truetype(FB,s);L=wrap(d,title,f,W-120)
        if len(L)<=3: break
    y=FY-36-len(L)*int(s*1.16)
    box['title']=(60,y,60+max(d.textlength(l,font=f) for l in L),FY-36)
    for l in L: d.text((60,y),l,font=f,fill='white');y+=int(s*1.16)
    f=ImageFont.truetype(FM,32);d.text((60,1470),AI,font=f,fill=(190,205,230));d.text((60,1514),'www.scaitechs.com',font=f,fill=(255,216,74))
    box['ai']=(60,1470,60+d.textlength(AI,font=f),1556);box['title_lines']=len(L);box['title_size']=s
    im.save(png);return box
def subs(C,ass,size=62):
    d=ImageDraw.Draw(Image.new('RGB',(9,9)));f=ImageFont.truetype(FB,int(size*.84));mx=0
    t=lambda s:f'{int(s//3600)}:{int(s%3600//60):02}:{s%60:05.2f}'
    o='[Script Info]\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\n\n[V4+ Styles]\nFormat: Name,Fontname,Fontsize,PrimaryColour,OutlineColour,BackColour,Bold,Alignment,MarginL,MarginR,MarginV,BorderStyle,Outline,Shadow\nStyle: S,Inter,'+str(size)+',&H00FFFFFF,&H00000000,&H00000000,1,8,60,60,1250,1,0,0\n\n[Events]\nFormat: Layer,Start,End,Style,Text\n'
    for a,b,x in C:
        L=wrap(d,x,f,W-130);mx=max(mx,len(L));o+=f'Dialogue: 0,{t(a)},{t(b)},S,'+'\\N'.join(L).replace('{','(').replace('}',')')+'\n'
    open(ass,'w',encoding='utf-8').write(o);return mx
def probe(p):
    j=json.loads(run(['ffprobe','-v','error','-show_streams','-show_format','-of','json',p]).stdout or '{}');v=[s for s in j.get('streams',[]) if s['codec_type']=='video'];a=[s for s in j.get('streams',[]) if s['codec_type']=='audio']
    return dict(w=v and v[0]['width'],h=v and v[0]['height'],a=bool(a),s=float(j.get('format',{}).get('duration',0)),mb=int(j.get('format',{}).get('size',0))/1e6)
def loud(p,n):
    m=re.findall(r'I:\s+(-?[\d.]+) LUFS',run(['ffmpeg','-nostats','-t',str(n),'-i',p,'-vn','-af','ebur128','-f','null','-']).stderr);return float(m[-1]) if m else -99
def gate(src,out,C,box,mx,n):
    p=probe(out);q=probe(src);n=min(n or q['s'],q['s']);R={}
    R['size 1080x1920']=(p['w'],p['h'])==(W,H);R['sound present']=p['a'];R['length same as film']=abs(p['s']-n)<0.5;R['under 15 minutes']=p['s']<900;R['file under 500 MB']=p['mb']<500
    l,k=loud(out,n),loud(src,n);R['same loudness']=abs(l-k)<1 and l>-24
    R['text inside safe area']=all(box[x][0]>=SAFE[0]-1 and box[x][1]>=SAFE[1] and box[x][2]<=SAFE[2]+1 and box[x][3]<=SAFE[3] for x in('title','ai'))
    R['title at most 3 lines and large']=box['title_lines']<=3 and box['title_size']>=40;R['subtitles at most 3 lines']=0<mx<=3
    c=[x for x in C if x[0]<n];last=c[-1][1] if c else 0;R['subtitles cover the film']=bool(c) and c[0][0]<8 and n-last<20 and max([b[0]-a[1] for a,b in zip(c,c[1:])]+[0])<12
    low=1
    for i in range(1,9):
        t=n*i/9;x=run(['ffmpeg','-ss',f'{t:.2f}','-i',src,'-ss',f'{t:.2f}','-i',out,'-filter_complex',f'[0]scale={W}:{FH}[a];[1]crop={W}:{FH}:0:{FY}[b];[a][b]ssim','-frames:v','1','-f','null','-']).stderr
        m=re.search(r'All:([\d.]+)',x);low=min(low,float(m[1]) if m else 0)
    R['whole film visible, nothing cropped']=low>=0.9;R['_lowest match']=round(low,3);R['_loudness']=(l,k)
    # subtitles must really be on the picture: bright pixels below the film while a line is spoken
    hit=0;S=[x for x in c if x[1]<=n and x[1]-x[0]>1][::max(1,len(c)//8)][:8]
    for a,b,_ in S:
        r=sp.run(['ffmpeg','-v','error','-ss',f'{(a+b)/2:.2f}','-i',out,'-frames:v','1','-vf',f'crop={W}:200:0:1240,format=gray','-f','rawvideo','-'],capture_output=True).stdout;hit+=sum(v>200 for v in r[::7])>150
    R['subtitles really on screen']=bool(S) and hit==len(S)
    return all(v for k,v in R.items() if k[0]!='_'),R
def make(src,vtt,title,out,n=0,size=62,crf=21,af=None):
    C=cues(vtt);box=back(title,out+'.png');mx=subs(C,out+'.ass',size);n=n or probe(src)['s']
    r=run(['ffmpeg','-y','-v','error','-loop','1','-framerate','25','-i',out+'.png','-i',src,'-t',str(n),'-filter_complex',f"[1:v]scale={W}:{FH},fps=25[f];[0][f]overlay=0:{FY}:shortest=1,ass={out}.ass,format=yuv420p[v]",'-map','[v]','-map','1:a']+(['-af',af] if af else [])+['-c:v','libx264','-preset','veryfast','-crf',str(crf),'-c:a','aac','-b:a','160k','-movflags','+faststart',out])
    if r.returncode: return False,{'made':False,'_error':r.stderr[-300:]}
    return gate(src,out,C,box,mx,n)
def auto(src,vtt,title,out,n=0):
    """make, check, repair what failed, check again: at most three tries"""
    o=dict(size=62,crf=21,af=None);log=[]
    for _ in range(3):
        ok,R=make(src,vtt,title,out,n,**o);log.append({'settings':dict(o),'failed':[k for k,v in R.items() if k[0]!='_' and not v]})
        if ok: break
        F=log[-1]['failed']
        if 'subtitles at most 3 lines' in F: o['size']-=10
        if 'whole film visible, nothing cropped' in F: o['crf']=17
        if 'same loudness' in F: o['af']='loudnorm=I=-16:TP=-1.5'
    return ok,R,log
def frames(out,jpg):
    s=probe(out)['s'];c=['ffmpeg','-y','-v','error']
    for k in(.12,.35,.6,.85): c+=['-ss',f'{s*k:.1f}','-i',out]
    run(c+['-filter_complex','[0][1][2][3]hstack=4,scale=2160:-1','-frames:v','1',jpg])
