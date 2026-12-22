import cairocffi as C, math, random, json, re, subprocess, sys, os
from contextlib import contextmanager
W,H,FPS=1920,1080,25
def hx(s): return tuple(int(s[i:i+2],16)/255 for i in (1,3,5))
NAVY,NAVY2,YEL,TEAL,BLUE,CORAL,GREEN,ORANGE,PURP,WARM=[hx(c) for c in '#0c1328 #14203c #f3c232 #20b39b #1aa3e8 #ff6b57 #147a62 #e8562a #5b2a86 #f7f5ef'.split()]
WH=(1,1,1); GREY=hx('#8b95ab'); LG=hx('#d5dbe5')
cl=lambda v,a=0,b=1:max(a,min(b,v))
def lin(t,a,d=.5): return cl((t-a)/d)
def eo(t,a,d=.5): return 1-(1-lin(t,a,d))**3
def eio(t,a,d=.6):
    p=lin(t,a,d); return 4*p**3 if p<.5 else 1-(-2*p+2)**3/2
def pop(t,a,d=.45):
    p=lin(t,a,d); 
    return 0 if p<=0 else 1+2.4*(p-1)**3+1.4*(p-1)**2
mix=lambda a,b,p:a+(b-a)*p
mc=lambda a,b,p:tuple(mix(x,y,p) for x,y in zip(a,b))
def rr(x,X,Y,w,h,r):
    r=min(r,w/2,h/2); x.new_sub_path()
    x.arc(X+w-r,Y+r,r,-math.pi/2,0);x.arc(X+w-r,Y+h-r,r,0,math.pi/2)
    x.arc(X+r,Y+h-r,r,math.pi/2,math.pi);x.arc(X+r,Y+r,r,math.pi,1.5*math.pi);x.close_path()
def box(x,X,Y,w,h,r,c,a=1,sh=0,st=None,sw=4):
    if w<=1 or h<=1 or a<=0: return
    if sh:
        for i in range(12):
            g=(11-i)*sh*.55; x.set_source_rgba(.03,.06,.15,(.004+.0011*i)*a); rr(x,X-g,Y-g+sh*2,w+2*g,h+2*g,r+g); x.fill()
    rr(x,X,Y,w,h,r); x.set_source_rgba(*c,a); x.fill_preserve() if st else x.fill()
    if st: x.set_source_rgba(*st,a); x.set_line_width(sw); x.stroke()
def tx(x,s,X,Y,size,c,a=1,al='c',f='Inter',b=1,maxw=None):
    if a<=0: return 0
    x.select_font_face(f,0,b); x.set_font_size(size)
    e=x.text_extents(s)
    if maxw and e[4]>maxw: size*=maxw/e[4]; x.set_font_size(size); e=x.text_extents(s)
    x.move_to(X-(e[4]/2 if al=='c' else 0),Y+size*.363); x.set_source_rgba(*c,a); x.show_text(s); x.new_path(); return e[4]
XB='Inter ExtraBold'
def big(x,s,X,Y,size,c,a=1,al='c',maxw=None): return tx(x,s,X,Y,size,c,a,al,XB,0,maxw)
@contextmanager
def at(x,X,Y,s=1,r=0):
    x.save(); x.translate(X,Y); x.rotate(r); s=max(s,.001); x.scale(s,s); yield; x.restore()
def grad(x,a,b):
    g=C.LinearGradient(0,0,W,H); g.add_color_stop_rgb(0,*a); g.add_color_stop_rgb(1,*b); x.set_source(g); x.paint()
def tick(x,X,Y,s,c,a=1,p=1):
    x.set_line_cap(1);x.set_line_join(1);x.set_line_width(s*.22);x.set_source_rgba(*c,a)
    x.move_to(X-s*.42,Y+s*.02);x.line_to(X-s*.12,Y+s*.32)
    if p>.4:x.line_to(X-s*.12+s*.58*(p-.4)/.6,Y+s*.32-s*.66*(p-.4)/.6)
    x.stroke()
def badge(x,X,Y,r,c,s,p=1,q=1):
    if s<=0:return
    with at(x,X,Y,s):
        x.arc(0,0,r,0,7);x.set_source_rgb(*c);x.fill(); tick(x,0,0,r*.95,WH,1,q)
def ill(x,c,a=.65): 
    x.select_font_face('Inter',0,0); x.set_font_size(20); w=x.text_extents('Données fictives')[4]
    x.move_to(W-40-w,H-34); x.set_source_rgba(*c,a); x.show_text('Données fictives'); x.new_path()
def pill(x,s,X,Y,size,bg,fg,sc=1,pad=44):
    if sc<=0: return
    with at(x,X,Y,sc):
        x.select_font_face(XB,0,0); x.set_font_size(size); w=x.text_extents(s)[4]+2*pad
        box(x,-w/2,-size*.95,w,size*1.9,size*.95,bg,1,5); big(x,s,0,0,size,fg)

# ---------- timing: everything comes from timing_fr.json
from lib import cues,dur
class T:
    def __init__(s,n): s.c=cues(n); s.d=dur(n)
    def __call__(s,k): return s.c[k]
# ---------- shot11
def mk11():
    T0=T(11); a,r,j,m,g,ix,ask,co,db,sk,sa,fa=map(T0,'a r j m g ix ask co db sk sa fa'.split())
    rnd=random.Random(4); NC,NR=12,45; cw,rh=W/NC,H/NR
    lens=[[rnd.uniform(.5,.9) for _ in range(NR)] for _ in range(NC)]
    SL=(21,22,23)
    cols=[('Ordre',1),('Équipement',0),('Site',1),('Notes',0),('Statut',1),('Auteur',0)]
    data=[['10482','Ventilateur 3','Site A','...','Ouvert',''],['10483','Chaudière 1','Site C','...','Clos',''],['10484','Ascenseur 2','Site B','...','Ouvert','']]
    def f(x,t):
        if t<sa+.55:
            grad(x,NAVY,NAVY2)
            wave=cl((t-a+.25)/(r+.2-a+.25)) ; off=eo(t,g,ix-g+.5); zoom=1+.05*math.sin(t*.5)+.9*eio(t,ask-.25,.7)
            wa=1-lin(t,ask-.1,.4)
            if wa>0:
                x.save();x.translate(W/2,H/2);x.scale(zoom,zoom);x.translate(-W/2,-H/2)
                for i in range(NC):
                    for k in range(NR):
                        lit=cl((wave*(NC*1.0+4)-(i+ (k%7)*.35))) if wave<1 else 1
                        sl=k in SL; tw=.75+.25*math.sin(t*5+i*1.7+k*.9)
                        c=mc(hx('#24345c'),YEL,lit*tw*(1 if sl else 1-off)*(1 if t<j or sl else 1-.45*eo(t,j,.5)))
                        if sl: c=mc(c,TEAL,eo(t,m-.1,.4))
                        x.set_source_rgba(*c,wa*(1 if sl else 1-.55*off)); x.rectangle(i*cw+10,k*rh+6,(cw-20)*lens[i][k] if not sl else mix((cw-20)*lens[i][k],cw,eo(t,m-.1,.5)),rh-10)
                        x.fill()
                x.restore()
            # headline card
            s=pop(t,0.0,.5)*(1-eio(t,j,.35)) if t>0 else .0
            s=max(s, .82 if t<.12 else 0)
            if s>.02:
                with at(x,W/2,H/2,s):
                    box(x,-640,-190,1280,380,44,NAVY2,1,9)
                    big(x,'Tous les ordres de travail',0,-62,132,WH,1,'c',1180)
                    n=int(2418306*wave**1.4); tx(x,f'{n:,}'.replace(',','\u00a0')+' lignes lues',0,92,68,YEL)
            # this month tag
            y=mix(330,300,eo(t,g,.5))
            s=pop(t,m-.05)*(1-eio(t,ask-.25,.35))
            if s>0: pill(x,'Ce mois-ci',W/2,y if t<ix else 330,96,TEAL,WH,s,70)
            s=pop(t,ix-.05)*(1-eio(t,ask-.25,.35))
            if s>0:
                yy=790; x.set_source_rgba(*YEL,cl(s)); x.set_line_width(10); x.set_line_cap(1)
                tip=mix(yy-90,600,eo(t,ix+.1,.4)); x.move_to(W/2,yy-80);x.line_to(W/2,tip);x.stroke()
                x.move_to(W/2-30,tip+32);x.line_to(W/2,tip);x.line_to(W/2+30,tip+32);x.stroke()
                pill(x,'Le bon index',W/2,yy,96,YEL,NAVY,s,70)
            # table of columns
            if t>ask-.1:
                s=pop(t,ask-.1,.5); cp=eo(t,co,.5); sp=eio(t,sk,.7)
                # skipped rows rushing by
                if t>db-.1:
                    al=eo(t,db-.1,.4)
                    for side in (0,1):
                        for k in range(9):
                            for i in range(6):
                                u=((k*62+(t-db)*mix(120,950,sp))%558)
                                yy=(330-u) if side==0 else (800+u-40)
                                if 80<yy<262 : continue
                                x.set_source_rgba(*hx('#3a4c7c'),al*.55); rr(x,110+i*290,yy,250,30,10); x.fill()
                big(x,'Seulement les colonnes utiles' if t<sk-.1 else 'Ignorer le reste',W/2,170,112,WH,eo(t,ask if t<sk-.1 else sk-.1,.35))
                if s>0:
                    with at(x,W/2,590,s):
                        ws=[270 if n else mix(270,0,sp) for _,n in cols]; tot=sum(ws)+60
                        full=mix(1.06,1.4,sp); x.scale(full,full)
                        box(x,-tot/2,-200,tot,400,30,WH,1,9)
                        X=-tot/2+30
                        for q,(nm,need) in enumerate(cols):
                            w=ws[q]
                            if w>8:
                                dim=1 if need else 1-.8*cp
                                hc=mc(hx('#5d6b8a'),TEAL,cp) if need else mc(hx('#5d6b8a'),LG,cp)
                                x.save(); x.rectangle(X,-200,w,400); x.clip()
                                box(x,X+6,-182,w-12,84,16,hc); tx(x,nm,X+w/2,-140,36,WH if need else mc(WH,GREY,cp))
                                for z in range(3):
                                    yy=-50+z*85
                                    if data[z][q] and data[z][q]!='...': tx(x,data[z][q],X+w/2,yy,36,NAVY2,dim)
                                    else: box(x,X+36,yy-9,max(1,w-72),18,9,LG,dim)
                                x.restore()
                            X+=w
            box(x,W-222,H-60,202,38,19,NAVY,.8); ill(x,WH,.85)
        if t>=sa-.1:   # yellow wipe with the timer
            p=eio(t,sa-.1,.45); x.save(); x.rectangle(0,H*(1-p),W,H*p+1); x.clip(); x.set_source_rgb(*YEL); x.paint()
            x.translate(0,(1-p)*200)
            q=eio(t,sa+.35,max(.9,fa-sa+.2)); v=48*(1-q)+.4*q
            cx,cy,R=560,560,300
            x.arc(cx,cy+12,R+34,0,7);x.set_source_rgba(.3,.2,0,.14);x.fill()
            box(x,cx-46,cy-R-92,92,80,18,NAVY2); x.arc(cx,cy,R+26,0,7);x.set_source_rgb(*NAVY2);x.fill()
            x.arc(cx,cy,R-14,0,7);x.set_source_rgb(*WH);x.fill()
            x.move_to(cx,cy);x.arc(cx,cy,R-30,-math.pi/2,-math.pi/2+2*math.pi*max(.012,v/60));x.close_path();x.set_source_rgb(*mc(CORAL,TEAL,q));x.fill()
            x.arc(cx,cy,R-90,0,7);x.set_source_rgb(*WH);x.fill()
            big(x,(f'{v:.0f} s' if v>=9.5 else f'{v:.1f} s'.replace('.',',')),cx,cy,132,NAVY2)
            s=pop(t,sa+.05)
            if s>0:
                with at(x,1370,420,s): badge(x,-370,0,58,TEAL,1,1,lin(t,sa+.2,.3)); big(x,'Même réponse',-280,0,108,NAVY2,1,'l',715)
            s=pop(t,fa)
            if s>0:
                with at(x,1370,700,s*(1+.012*math.sin((t-fa)*5))): box(x,-430,-110,860,220,44,NAVY2,1,8); big(x,'Bien moins de travail',0,0,112,YEL,1,'c',780)
            x.restore(); 
            if p>.9: ill(x,NAVY2)
    return f

# ---------- shot14
def pump(x,X,Y,s,c,a=1,spin=0):
    with at(x,X,Y,s):
        d=mc(c,NAVY,.35)
        box(x,-150,72,300,24,8,d,a)
        box(x,-10,-50,150,100,18,c,a)
        for i in range(5): box(x,14+i*24,-50,9,100,3,d,a)
        box(x,138,-24,26,48,8,d,a)
        box(x,-118,-122,56,80,8,c,a); box(x,-130,-134,80,22,8,d,a)
        x.arc(-80,8,74,0,7);x.set_source_rgba(*c,a);x.fill()
        x.arc(-80,8,50,0,7);x.set_source_rgba(1,1,1,a);x.fill()
        x.set_source_rgba(*d,a);x.set_line_width(13);x.set_line_cap(1)
        for k in range(3):
            an=spin+k*2*math.pi/3; x.move_to(-80,8);x.line_to(-80+34*math.cos(an),8+34*math.sin(an));x.stroke()
def mk14():
    T0=T(14); sp,e3,nm,u,h,nc,cm,fm,ma,ag,su,on,oh=map(T0,'sp e3 nm u h nc cm fm ma ag su on oh'.split())
    names=['POMPE-014','Pompe circ. 14','P14 (sous-sol)']; CS=[CORAL,BLUE,PURP]
    have=[(0,3),(1,4),(2,5)]
    def tl(x,X,Y,w,hv,t,t0,col,gap,r=17):
        x.set_line_width(8);x.set_source_rgb(*LG);x.move_to(X-w/2,Y);x.line_to(X-w/2+w*eo(t,t0,.5),Y);x.stroke()
        for i in range(6):
            xx=X-w/2+w*i/5
            if i in hv:
                s=pop(t,t0+.12+i*.07,.35)
                if s>0:x.arc(xx,Y,r*1.25*s,0,7);x.set_source_rgb(*col);x.fill()
            else:
                s=pop(t,gap+i*.06,.35)
                if s>0:
                    x.arc(xx,Y,r*1.25*s,0,7);x.set_source_rgb(*WH);x.fill_preserve();x.set_source_rgb(*CORAL);x.set_line_width(5);x.set_dash([7,6]);x.stroke();x.set_dash([])
                    tx(x,'?',xx,Y,26*s,CORAL)
    def f(x,t):
        grad(x,WARM,hx('#e3edf5'))
        go=eio(t,on-.05,.6)
        if t<on+.6:
            split=eio(t,e3,.55)
            tt=[(0.0,sp-.05,'Déjà vu\u00a0?'),(sp-.05,e3,'La même pompe'),(e3,u,'Saisie trois fois'),(u,h,'Trois noms différents'),(h,nc,'Trois historiques'),(nc,fm,'Aucun n’est complet'),(fm,ag,'Repérer les doublons'),(ag,on,'Une seule fiche conservée')]
            for a,b,s in tt:
                if a<=t<b: p=eo(t,a,.25) if a>0 else 1; big(x,s,W/2,140+30*(1-p),112,NAVY2 if s!='Aucun n’est complet' else CORAL,p)
            if split<=0:
                s=max(.75,pop(t,0,.5)) if t<.6 else 1
                b=1.0+.1*eo(t,sp,.4)
                with at(x,W/2,600,s*b): box(x,-380,-290,760,580,48,WH,1,10); pump(x,0,20,1.75,BLUE,1,t*4)
            else:
                order=[0,2,1]
                for i in order:
                    X=mix(W/2,[350,960,1570][i],split); X=mix(X,W/2,go)
                    dim=eo(t,su-.1,.4) if i!=1 else 0
                    sc=mix(1.15,1,split)*(1-.1*dim)*(1+.05*eo(t,su-.1,.4)*(i==1)); al=1
                    if i!=1 and go>=1: continue
                    y=600+8*math.sin(t*1.6+i*2)
                    if i==0 and t>=ma-.05:
                        q=eo(t,ma-.05,.45); x.set_source_rgba(*TEAL,1-go);x.set_line_width(14)
                        for s0 in(0,1): xa=[600,1210][s0]; x.move_to(xa-30,600);x.line_to(xa-30+170*q,600);x.stroke()
                    with at(x,X,y,sc):
                        mt=t>=ma-.05
                        box(x,-265,-330,530,660,40,mc(WH,hx('#dfe4ec'),dim),1,8,TEAL if mt and not dim else None,10)
                        pump(x,0,-165,.95,mc(mc(BLUE,CS[i],split),GREY,dim*.7),1,t*4)
                        s=pop(t,u+(nm-u)*i/3+.05)
                        if s>0:
                            with at(x,0,25,s): box(x,-235,-48,470,96,24,mc(CS[i],GREY,dim)); big(x,names[i],0,0,54,WH,1,'c',430)
                        else: box(x,-170,8,340,34,17,LG,split)
                        if t>=h: tl(x,0,175,400,have[i],t,h+i*.18,mc(CS[i],GREY,dim),nc+i*.15)
                        else: 
                            for k in range(2): box(x,-190,140+k*48,[380,250][k],22,11,LG,split)
                    if i==1:
                        s=pop(t,su-.1)*(1-go)
                        if s>0: pill(x,'À garder',X,960,56,TEAL,WH,s)
        if t>=on-.05:
            R=2300*eio(t,on+.1,.6)
            x.save();x.arc(W/2,600,R,0,7);x.clip();x.set_source_rgb(*GREEN);x.paint();x.restore()
            s=mix(.55,1,pop(t,on,.5))*(1 if go>.15 else 0)
            if s>0:
                with at(x,W/2,620,s):
                    box(x,-720,-300,1440,600,52,WH,1,12)
                    pump(x,-470,-75,1.25,BLUE,1,t*4)
                    big(x,'Pompe de circulation 14',-210,-130,86,NAVY2,1,'l',850)
                    box(x,-210,-50,320,72,36,TEAL); tx(x,'Une seule fiche',-50,-14,36,WH,maxw=290)
                    x.set_line_width(12);x.set_source_rgb(*LG);x.move_to(-560,165);x.line_to(560,165);x.stroke()
                    x.set_source_rgb(*TEAL);x.move_to(-560,165);x.line_to(-560+1120*eo(t,oh-.5,.8),165);x.stroke()
                    for i in range(6):
                        q=pop(t,oh-.5+i*.1,.35)
                        if q>0:badge(x,-560+i*224,165,34,TEAL,q)
            p=eo(t,on+.35,.35)
            if t<oh-.1: big(x,'Une seule pompe',W/2,165,128,WH,p)
            else:
                p=pop(t,oh-.1); 
                with at(x,W/2,165,p*(1+.012*math.sin((t-oh)*5))): big(x,'Un seul historique',0,0,128,YEL)
            ill(x,WH,.8 if t>on+.5 else 0)
        if t<on+.4: ill(x,NAVY2)
    return f

# ---------- shot18
def mk18():
    T0=T(18); de,bi,no,wh,le,ya=map(T0,'de bi no wh le ya'.split())
    N=391; PAR=[('Données',BLUE,250,de+.25),('Filtres',YEL,540,no+.15),('Mise en page',CORAL,830,wh+.15)]
    toks=['<data-set>','SELECT','params[0]','<table>','beforeFactory','row["site"]','<cell>','filter','WHERE','<style>','groupBy','onRender']
    def f(x,t):
        grad(x,NAVY,hx('#1c2b52'))
        for i in range(44):
            X=(i%4)*500+((i//4)%2)*120+20;Y=(i//4)*110-((t*26)%110)+10
            tx(x,toks[(i*5+i//4)%12],X,Y,34,hx('#6f86c4'),.16,'l','DejaVu Sans Mono',1)
        calm=eo(t,de,2.5); kx=mix(960,560,eio(t,de-.1,.8)); 
        for j in range(3):
          for n,(nm,c,y1,t0) in enumerate(PAR):
            p=eio(t,t0,.9); pts=[]
            for i in range(N):
                v=i/(N-1); a=v*2*math.pi
                w=t*.55*(1-.6*calm)
                kx_=kx+(330*math.sin(a*(3+n)+n*2.1+w)+70*math.sin(a*7+n))*1.0; cy=mix(560,655,eio(t,de-.1,.8)); am=mix(1,.84,eio(t,de-.1,.8)); ky=cy+am*(270*math.cos(a*(2+n*1.0+1)+n*1.3-w*.8)+60*math.cos(a*9+n*2))
                sx=mix(60,1180,v); e=v*v*(3-2*v); sy=mix(600+(n-1)*110,y1,e)+ (10*math.sin(v*9-t*4))*(1-v)
                q=eio(p*1.6-.6*v,0,1) if p<1 else 1
                pts.append((mix(kx_,sx,q),mix(ky,sy,q)))
            if j==0: continue
            x.set_line_cap(1);x.set_line_join(1)
            lo,hi=(0,N) if j==1 else (0,N)
            seg=range(0,N-1,39)
            for s0 in seg:
                if (j==2)!=((s0//39+n)%2==0): continue
                q=pts[s0:s0+40]
                for lw,cc in((34,NAVY),(20,c)):
                    x.set_line_cap(0 if lw==34 else 1)
                    x.set_line_width(lw);x.set_source_rgb(*cc);x.move_to(*q[0]);[x.line_to(*z) for z in q[1:]];x.stroke()
        for n,(nm,c,y1,t0) in enumerate(PAR):
            if t>t0+.95:
                for g in range(2):
                    v=((t*.55+g*.5+n*.17)%1); e=v*v*(3-2*v); X=mix(60,1180,v); Y=mix(600+(n-1)*110,y1,e)+10*math.sin(v*9-t*4)*(1-v)
                    x.new_path();x.arc(X,Y,17,0,7);x.set_source_rgb(*WH);x.fill()
            s=pop(t,t0+.4)
            if s>0:
                gl=1+.05*math.sin(math.pi*lin(t,ya+n*.12,.4))
                with at(x,1480,y1,s*gl):
                    box(x,-320,-115,640,230,44,c,1,10); fc=NAVY2 if n==1 else WH
                    big(x,nm,60,0,104,fc,1,'c',400)
                    x.set_source_rgb(*fc);x.set_line_width(9);x.set_line_cap(1);x.set_line_join(1)
                    if n==0:
                        for k in range(3):box(x,-275,-50+k*36,82,26,8,fc)
                    elif n==1: x.move_to(-280,-42);x.line_to(-190,-42);x.line_to(-222,4);x.line_to(-222,46);x.line_to(-248,30);x.line_to(-248,4);x.close_path();x.fill()
                    else: box(x,-280,-46,92,28,8,fc);box(x,-280,-8,40,56,8,fc);box(x,-230,-8,42,56,8,fc)
        s=pop(t,0,.4) if t>.3 else .85
        s*=1-eio(t,de-.15,.3)
        if s>.02: pill(x,'Code du rapport',960,560,104,WH,NAVY2,s,70)
        s=pop(t,bi-.05)
        if s>0: 
            with at(x,470,150,s): big(x,'Rapports BIRT',0,0,118,WH,1,'c',800)
        s=pop(t,no-.05)
        if s>0: pill(x,'Aucune documentation',462,285,50,CORAL,WH,s)
        s=pop(t,le-.05)
        if s>0: pill(x,'Auteur parti il y a des années',462,970,46,WH,NAVY2,s)
    return f

# ---------- shot20
def mk20():
    T0=T(20)
    # each label: lines, box width
    L=[('Manager',CORAL,T0('man'),[(('Tableaux','de bord'),T0('n11'),530),(('Niveaux','de service'),T0('n12'),440)]),
      ('Analyste',BLUE,T0('ana'),[(('Modèles','sémantiques'),T0('n21'),460),(('Migration','de rapports'),T0('n22'),520)]),
      ('Data engineer',TEAL,T0('eng'),[(('ETL',),T0('n31'),230),(('Optimisation','SQL'),T0('n32'),500),(('Qualité','des données'),T0('n33'),360)])]
    st=[0,T0('st1'),T0('st2')]
    P=[(0,[(270,210),(520,210),(570,170),(1180,170),(1240,230),(1500,230)],[(880,170),(1500,230)]),
       (0,[(270,540),(530,540),(580,500),(1170,500),(1240,570),(1520,570)],[(900,500),(1520,570)]),
       (0,[(270,870),(510,870),(570,830),(930,830),(980,900),(1380,900),(1430,850),(1640,850)],[(745,830),(1160,900),(1640,850)])]
    end=T0.d; last=L[2][3][2][1]
    CAM=[(960,520,1.03),(960,540,1.03),(960,560,1.03)]
    def plen(pts): return [math.dist(a,b) for a,b in zip(pts,pts[1:])]
    def along(pts,d):
        for a,b,l in zip(pts,pts[1:],plen(pts)):
            if d<=l: return (mix(a[0],b[0],d/l),mix(a[1],b[1],d/l))
            d-=l
        return pts[-1]
    def dist_at(pts,q):
        best=(1e9,0);tot=sum(plen(pts));k=0
        while k<=tot:
            z=along(pts,k);dd=math.dist(z,q)
            if dd<best[0]:best=(dd,k)
            k+=8
        return best[1]
    ND=[[0]+[dist_at(p[1],q) for q in p[2]] for p in P]
    def draw(x,pts,d,c,lw):
        x.set_source_rgb(*c);x.set_line_width(lw);x.set_line_cap(1);x.set_line_join(1);x.move_to(*pts[0]);r=d
        for a,b,l in zip(pts,pts[1:],plen(pts)):
            if r<=0:break
            q=min(1,r/l);x.line_to(mix(a[0],b[0],q),mix(a[1],b[1],q));r-=l
        x.stroke()
    def f(x,t):
        grad(x,WARM,hx('#dfeaf5'))
        k1=eio(t,st[1]-.15,.8);k2=eio(t,st[2]-.15,.8);kz=eio(t,last+.45,.8)
        c=[mix(mix(mix(CAM[0][i],CAM[1][i],k1),CAM[2][i],k2),(960,535,1)[i],kz) for i in range(3)]
        k0=eo(t,0,.7); z=mix(1,c[2],k0); cx,cy=mix(960,c[0],k0),mix(535,c[1],k0)
        cx=960+ (0)
        x.save();x.translate(W/2,H/2);x.scale(z,z);x.translate(-cx,-cy)
        # faint map contours
        x.set_line_width(3)
        for g in range(-2,24):
            x.set_source_rgba(.55,.65,.8,.16);x.move_to(g*110-100,-300);x.line_to(g*110-100,1500);x.stroke()
            x.move_to(-400,g*110-250);x.line_to(2400,g*110-250);x.stroke()
        act=0 if t<st[1]-.1 else 1 if t<st[2]-.1 else 2
        for i,(who,col,tw,nodes) in enumerate(L):
            pts=P[i][1]; draw(x,pts,9e9,hx('#c3cddc'),20)
            ts=[tw+.15]+[n[1] for n in nodes]; d=0
            for a in range(len(nodes)):
                d+=(ND[i][a+1]-ND[i][a])*eio(t,max(ts[a+1]-.5,ts[a]) ,.5)
            if t>ts[-1]: d+=(sum(plen(pts))-ND[i][-1])*eo(t,ts[-1]+.2,.4)
            if d>0:
                draw(x,pts,d,col,24)
                for q in range(4):
                    dd=((t*300+q*330)%1320)
                    if dd<d: 
                        z0=along(pts,dd);x.arc(*z0,9,0,7);x.set_source_rgb(*WH);x.fill()
            on=eo(t,tw-.1,.3) if i or True else 1
            b=1+.12*math.sin(math.pi*lin(t,tw-.1,.45))
            with at(x,*pts[0],b):
                on_=on; box(x,-205,-85,480,170,85,mc(hx('#e6ebf2'),col,on_),1,7 if on_>.5 else 3)
                fc=mc(hx('#7c89a1'),WH,on_)
                x.arc(-137,-22,23,0,7);x.set_source_rgb(*fc);x.fill();x.arc(-137,46,39,math.pi,0);x.close_path();x.fill()
                big(x,who,80,0,60,fc,1,'c',304)
            for (ls,tn,w),q in zip(nodes,P[i][2]):
                on=eo(t,tn-.05,.25); b=1+.16*math.sin(math.pi*lin(t,tn-.05,.45))
                x.select_font_face(XB,0,0); x.set_font_size(72); lz=min(72,*[72*(w-44)/x.text_extents(z)[4] for z in ls])
                with at(x,q[0],q[1],b):
                    box(x,-w/2,-95,w,190,36,mc(WH,col,on),1,7 if on>.5 else 3,None if on>.5 else hx('#c3cddc'),4)
                    [big(x,z.capitalize() if 0 else z,0,(k-(len(ls)-1)/2)*74,lz,mc(hx('#7c89a1'),WH,on),1,'c') for k,z in enumerate(ls)]
        x.restore()
    return f

# ---------- shot21
def mk21():
    T0=T(21); ad,nx,ar,so,sar,sac=map(T0,'ad nx ar so sar sac'.split())
    LB=hx('#0f6fc0');RD=hx('#252f49')
    sq=[(.14,.30),(.78,.10),(.30,.62),(.52,.88),(.88,.55),(.05,.75)]
    def f(x,t):
        for h in(0,1):
            x.save();x.rectangle(h*960,0,960,H);x.clip();x.set_source_rgb(*(LB,RD)[h]);x.paint()
            foc=1-.55*eo(t,ar-.05,.45) if h==0 else .5+.5*eo(t,ar-.05,.45)
            for i,(a,b) in enumerate(sq):
                Y=((b*H+(1 if (i+h)%2 else -1)*t*42)%(H+200))-160
                box(x,h*960+(a if h==0 else 1-a)*840,Y,120,150,16,WH,.075 if h==0 else .05)
            cx=480+h*960
            tx(x,['Plateformes CAFM et EAM','Architecture et migration'][h],cx,364,58,WH,foc,'c','Inter SemiBold',0)
            if h==0:
                s=pop(t,ad-.05)
                if s>0:
                    with at(x,cx,526,s): big(x,'L’Academy d’Ada',0,0,110,WH,foc,"c",860)
                s=pop(t,nx-.05)
                if s>0:
                    with at(x,cx,696,s): box(x,-180,-42,360,84,42,mc(LB,YEL,mix(.62,1,(foc-.45)/.55)),1); tx(x,'Juste à côté',0,0,40,NAVY2)
            else:
                s=pop(t,so-.05)
                if s>0:
                    with at(x,cx,526,s): big(x,'Academy',0,0,110,WH)
                s=pop(t,sar-.05)
                if s>0:
                    with at(x,cx,650,s): big(x,'d’architecture',0,0,110,WH)
                s=pop(t,sac-.05)
                if s>0:
                    with at(x,cx,774,s): big(x,'de solutions',0,0,110,WH)
                w=560*eo(t,sac+.25,.5); box(x,cx-w/2,868,w,14,7,YEL)
            x.restore()
    return f

