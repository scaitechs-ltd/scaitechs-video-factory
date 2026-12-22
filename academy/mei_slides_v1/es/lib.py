import cairocffi as cairo, math, json, re, os, sys, subprocess, functools
from PIL import Image, ImageFilter, ImageDraw, ImageFont, features
import numpy as np
W,H=1920,1080; FPS=25
NAVY='#0c1328';NAVY2='#14203c';YEL='#f3c232';TEAL='#20b39b';BLUE='#1aa3e8';CORAL='#ff6b57';GREEN='#147a62';ORANGE='#e8562a';WARM='#f7f5ef';WHITE='#ffffff';GREY='#d5dbe6';SLATE='#5b6780'
def rgb(c): return tuple(int(c[i:i+2],16)/255 for i in (1,3,5))
def mix(a,b,k): 
    k=max(0,min(1,k)); a,b=rgb(a),rgb(b); return '#%02x%02x%02x'%tuple(round(255*(p+(q-p)*k)) for p,q in zip(a,b))
cl=lambda x:max(0.,min(1.,x))
def lin(t,a,d): return cl((t-a)/d)
def out(t,a,d=.5): return 1-(1-lin(t,a,d))**3
def io(t,a,d=.8):
    k=lin(t,a,d); return k*k*k*(k*(6*k-15)+10)
def pop(t,a,d=.45):
    k=lin(t,a,d)
    if k<=0: return 0
    s=1.4; k-=1; return k*k*((s+1)*k+s)+1
L=lambda a,b,k:a+(b-a)*k
FD='/usr/share/fonts/opentype/inter/Inter-%s.otf'
@functools.lru_cache(None)
def pf(w): return ImageFont.truetype(FD%w,1000,layout_engine=ImageFont.Layout.RAQM if features.check('raqm') else ImageFont.Layout.BASIC)
@functools.lru_cache(4000)
def layout(s,w,tr):
    f=pf(w); xs=[f.getlength(s[:i+1])-f.getlength(s[i])+i*tr*1000 for i in range(len(s))]
    return [x/1000 for x in xs],(f.getlength(s)+max(0,len(s)-1)*tr*1000)/1000
FAM={'ExtraBold':'Inter ExtraBold','Bold':'Inter','SemiBold':'Inter SemiBold','Medium':'Inter Medium'}
class C:
    def __init__(s):
        s.s=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H); s.c=cairo.Context(s.s)
        o=cairo.FontOptions(); o.set_antialias(cairo.ANTIALIAS_GRAY); o.set_hint_style(cairo.HINT_STYLE_NONE); o.set_hint_metrics(cairo.HINT_METRICS_OFF); s.c.set_font_options(o)
    def col(s,c,a=1): s.c.set_source_rgba(*rgb(c),a)
    def bg(s,c1,c2=None):
        if c2:
            g=cairo.LinearGradient(0,0,W,H); g.add_color_stop_rgb(0,*rgb(c1)); g.add_color_stop_rgb(1,*rgb(c2)); s.c.set_source(g)
        else: s.col(c1)
        s.c.paint()
    def T(s,txt,x,y,size,c=WHITE,w='ExtraBold',al='l',a=1,tr=None,maxw=None):
        """y = optical centre of capitals"""
        if a<=0 or size<1: return
        if tr is None: tr=getattr(s,'trk',-.02) if size>50 else 0
        xs,tw=layout(txt,w,tr); size=min(size,maxw/tw) if maxw else size; k=s.c; k.select_font_face(FAM[w],0,1 if w=='Bold' else 0); k.set_font_size(size); s.col(c,a)
        x-= {'l':0,'c':tw/2,'r':tw}[al]*size; y+=size*.364
        for ch,dx in zip(txt,xs):
            if ch!=' ': k.move_to(x+dx*size,y); k.show_text(ch)
        return tw*size
    def path(s,x,y,w,h,r):
        r=min(r,w/2,h/2); k=s.c; k.new_sub_path(); p=math.pi/2
        k.arc(x+w-r,y+r,r,-p,0);k.arc(x+w-r,y+h-r,r,0,p);k.arc(x+r,y+h-r,r,p,2*p);k.arc(x+r,y+r,r,2*p,3*p);k.close_path()
    def R(s,cx,cy,w,h,r,c,a=1,sh=0):
        if w<=0 or h<=0 or a<=0: return
        if sh: s.shadow(cx,cy+sh*.45,w,h,r,sh,a)
        s.path(cx-w/2,cy-h/2,w,h,r); s.col(c,a); s.c.fill()
    def RL(s,x,y,w,h,r,c,a=1): s.R(x+w/2,y+h/2,w,h,r,c,a)
    def ring(s,cx,cy,w,h,r,c,lw,a=1): s.path(cx-w/2,cy-h/2,w,h,r); s.col(c,a); s.c.set_line_width(lw); s.c.stroke()
    def shadow(s,cx,cy,w,h,r,b,a=1):
        Wq,Hq=max(8,int(round(w/16)*16)),max(8,int(round(h/16)*16)); m=shad(Wq,Hq,int(r),int(b)); k=s.c; k.save(); pad=b*2
        k.translate(cx-(w/2+pad),cy-(h/2+pad)); k.scale((w+2*pad)/m.get_width(),(h+2*pad)/m.get_height()); k.set_source_rgba(.03,.05,.12,.34*a); k.mask_surface(m,0,0); k.restore()
    def circ(s,x,y,r,c,a=1):
        if r>0: s.c.new_sub_path(); s.c.arc(x,y,r,0,7); s.col(c,a); s.c.fill()
    def glow(s,x,y,r,c,a):
        g=cairo.RadialGradient(x,y,0,x,y,r); q=rgb(c); g.add_color_stop_rgba(0,*q,a); g.add_color_stop_rgba(.5,*q,a*.35); g.add_color_stop_rgba(1,*q,0); s.c.set_source(g); s.c.rectangle(x-r,y-r,2*r,2*r); s.c.fill()
    def line(s,pts,c,lw,a=1,dash=None,off=0,cap=1):
        k=s.c; k.save(); k.set_line_width(lw); k.set_line_cap(cap); k.set_line_join(1)
        if dash: k.set_dash(dash,off)
        k.move_to(*pts[0]); [k.line_to(*p) for p in pts[1:]]; s.col(c,a); k.stroke(); k.restore()
    def tick(s,x,y,r,c,k=1,fg=WHITE):
        s.circ(x,y,r*k,c)
        if k>.3: s.line([(x-r*.42*k,y+r*.02*k),(x-r*.1*k,y+r*.34*k),(x+r*.45*k,y-r*.32*k)],fg,r*.19*k)
    def cross(s,x,y,r,c,k=1):
        s.circ(x,y,r*k,c); q=r*.36*k
        if k>.3: s.line([(x-q,y-q),(x+q,y+q)],WHITE,r*.2*k); s.line([(x-q,y+q),(x+q,y-q)],WHITE,r*.2*k)
    def at(s,x,y,k=1,rot=0,ky=None):
        return Grp(s.c,x,y,k,rot,ky)
    def label(s,c=SLATE,a=1,txt='Datos de ejemplo'): s.T(txt,W-40,H-36,20,c,'Medium','r',a)
class Grp:
    def __init__(s,c,x,y,k,rot,ky): s.c=c; s.v=(x,y,max(k,.001),rot,max(ky if ky is not None else k,.001))
    def __enter__(s): s.c.save(); x,y,k,r,ky=s.v; s.c.translate(x,y); s.c.rotate(r); s.c.scale(k,ky)
    def __exit__(s,*a): s.c.restore()
@functools.lru_cache(200)
def shad(w,h,r,b):
    q=4; p=b*2; im=Image.new('L',((w+2*p)//q,(h+2*p)//q),0); ImageDraw.Draw(im).rounded_rectangle([p//q,p//q,(p+w)//q,(p+h)//q],max(1,r//q),fill=255)
    a=np.asarray(im.filter(ImageFilter.GaussianBlur(b/q*.8))); hh,ww=a.shape; st=cairo.ImageSurface.format_stride_for_width(cairo.FORMAT_A8,ww)
    buf=np.zeros((hh,st),np.uint8); buf[:,:ww]=a; return cairo.ImageSurface(cairo.FORMAT_A8,ww,hh,bytearray(buf.tobytes()),st)
# ---- timing: everything comes from timing_es.json
HERE=os.path.dirname(os.path.abspath(__file__))
TIMING=json.load(open(os.environ.get('MEI_TIMING') or os.path.join(HERE,'timing_es.json'),encoding='utf8'))
def cues(n): return {k:v['t'] for k,v in TIMING['shots'][str(n)]['cues'].items()}
def dur(n): return TIMING['shots'][str(n)]['duration']
