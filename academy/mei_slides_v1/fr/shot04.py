from lib import *
globals().update(cues(4))
JOBS=[('08:00','Contrôle pompe'),('09:30','Panne ascenseur'),('11:00','Entretien chaudière'),('14:00','Porte coupe-feu')]
def sceneA(c,t):
    c.bg(WARM,'#e3ecf5'); k=c.c
    c.circ(1900-60*t/8,80,340,YEL,.16); c.circ(60+40*t/8,1060,260,BLUE,.12)
    for s,y,tt in(('Tableau de bord',430,dash),('technicien',550,tech)):
        o=out(t,tt-.08,.4); c.T(s,120,y+50*(1-o),108,NAVY,a=o,maxw=630)
    p=pop(t,mri-.05)
    if p>0:
        with c.at(120+190,690,p): c.R(0,0,380,92,46,YEL,sh=14); c.T('MRI Evolution',0,0,44,NAVY,'Bold','c')
    u=out(t,there-.1,.7); oy=(1-u)*900
    c.R(1330,540+oy,1030,850,48,NAVY2,sh=40); c.R(1330,540+oy,970,790,26,'#e9eef5')
    c.path(845,145+oy,970,85,26); c.col(NAVY); k.fill(); c.RL(845,190+oy,970,45,0,NAVY)
    if t>there+.25: c.T('Ma journée',885,190+oy,38,WHITE,'Bold'); c.circ(1765,190+oy,22,YEL)
    # B bars
    b=pop(t,dash)
    if b>0:
        with c.at(1577,415,b):
            c.R(0,0,420,300,22,WHITE,sh=14)
            for i,h in enumerate((90,140,110,190,160,215)): 
                hh=h*out(t,dash+.15+i*.07,.5)*(1+.04*math.sin(t*2.2+i)); c.RL(-175+i*60,115-hh,42,hh,8,CORAL if i==5 else BLUE)
    b=pop(t,built+.05)
    if b>0:
        with c.at(1465,745,b):
            c.R(0,0,198,310,22,WHITE,sh=14); k.set_line_width(28); k.set_line_cap(0); k.new_path(); k.arc(0,0,58,0,6.3); c.col('#e6dcc0'); k.stroke(); k.arc(0,0,58,-1.57,-1.57+6.28*(.78*out(t,built+.2,1.2)+.02*math.sin(t*2))); c.col(TEAL); k.stroke()
    b=pop(t,built+.35)
    if b>0:
        with c.at(1687,745,b): c.R(0,0,198,310,22,YEL,sh=14); c.T(str(round(6*out(t,built+.4,.8))),0,-46,130,NAVY,al='c'); c.T('interventions',0,64,32,NAVY,'Bold','c',maxw=180); c.T('restantes',0,104,32,NAVY,'Bold','c',maxw=180)
    z=io(t,today-.45,.7)
    if z>0: c.col(NAVY,.5*z); k.paint()
    # tile A: teal full screen shrinks into the tile, grows again
    q=io(t,there-.12,.75); r0=(0,0,1920,1080); r1=(870,265,475,635); r2=(780,120,1080,840)
    r=[L(L(a,b_,q),d,z) for a,b_,d in zip(r0,r1,r2)]; x,y,w,h=r
    if q>.02: c.shadow(x+w/2,y+h/2+16,w,h,26,30)
    c.path(x,y,w,h,L(0,L(24,44,z),q)); c.col(TEAL); k.fill()
    if q<1:
        a=1-lin(t,there-.12,.25)
        for s,xx,tt,yy in(('Place à',0,put,480),('la pratique.',0,work-.12,710)):
            o=out(t,tt-.1,.35); c.T(s,960,yy+70*(1-o),230,WHITE,al='c',a=o*a)
        mvv=out(t,put-.2,.45); cy=L(540,190,mvv); ks=L(1,.42,mvv)
        for i,(dx,dy,ww,hh,cc) in enumerate(((-115,-75,210,330,WHITE),(115,-155,210,170,YEL),(115,65,210,210,NAVY),(-115,135,210,50,WHITE))):
            o=pop(t,-.12+i*.13,.4)
            if o>0 and a>0: c.R(960+dx*ks,cy+dy*ks,ww*ks*o,hh*ks*o,26*ks,cc,a)
        for i in range(7):
            c.R((i*310+t*150)%2200-140,130 if i%2 else 960,150,40,20,WHITE,.13*a)
    if q>.7:
        c.T('Interventions du jour',x+w*.065,y+L(62,96,z),L(46,92,z),WHITE,a=lin(t,there+.5,.3),maxw=w*.87)
        for i,(h_,n) in enumerate(JOBS):
            o=pop(t,(dash+.35,tech+.1,built+.1,mri)[i]); 
            if o<=0: continue
            rh=L(108,134,z); ry=y+L(172,262,z)+i*L(126,156,z); fi=out(t,first-.05,.35) if i==0 else 0
            with c.at(x+w/2,ry,o*(1+.035*fi)):
                c.R(0,0,w*.87,rh,18,mix(WHITE,YEL,fi),sh=10)
                xl=-w*.435; c.T(h_,xl+L(16,40,z),0,L(32,56,z),GREEN if not fi else NAVY,'ExtraBold'); c.T(n,xl+L(134,260,z),0,L(31,60,z),NAVY,'Bold',maxw=L(250,530,z))
                if z>.6 and i==0: c.tick(w*.435-75,0,36,TEAL,pop(t,first+.15))
                elif z>.6: c.circ(w*.435-75,0,14+4*math.sin(t*5-i),GREY,z)
    p=pop(t,person-.05)
    if p>0 and z<1:
        with c.at(230,900+6*math.sin(t*4),p):
            c.circ(0,0,112,CORAL); c.circ(0,-20,42,NAVY); c.path(-66,30,132,62,54); c.col(NAVY); k.fill(); k.new_path(); k.arc(0,-34,48,math.pi,0); k.close_path(); c.col(YEL); k.fill(); c.R(0,-34,122,13,6,YEL)
        u=out(t,person+.35,max(.3,sees-person))
        for j in range(5):
            if u>j/5: c.circ(400+j*95,900-(j*22),13+4*math.sin(t*6-j),YEL,1-z)
    c.label(a=lin(t,there+.6,.3)) if z<.3 else c.label('#c9d3e6')
def server(c,x,y,col,led,t,k=1,sq=0):
    with c.at(x,y+210,k*(1+sq*.05),0,k*(1-sq*.08)):
        c.R(0,-210,440,420,34,col,sh=34)
        for i in range(3):
            c.R(0,-330+i*120,372,92,18,NAVY,.55)
            for j in range(3): c.circ(-150+j*36,-330+i*120,11,led,.45+.55*(math.sin(t*(9 if led==CORAL else 5)+i*2+j*1.7)>-.2))
            c.R(80,-330+i*120,150,14,7,WHITE,.18); 
            c.RL(5,-337+i*120,150*(.5+.45*math.sin(t*2.4+i*1.9)),14,7,led,.9)
def sceneB(c,t):
    c.bg(NAVY,'#1b2b52')
    for i in range(9): c.R((i*260+t*40)%2300-150,100+(i*373)%900,120,26,13,WHITE,.035)
    m=io(t,away-.1,1.15); ld=1-out(t,away+.35,.5); land=away+1.0
    lx,rx=690,1440; 
    # own server arrives before the slide
    r=pop(t,away-.35,.5); sq2=math.exp(-6*max(0,t-land))*math.sin(18*max(0,t-land)) if t>land else 0
    l=pop(t,AND+.15,.5); shake=ld*5*math.sin(t*38)*(t>AND+.6)
    # people and their stream
    ppls=[(250,430,YEL),(250,640,CORAL),(250,850,BLUE)]
    if l>0: server(c,lx+shake,650,mix('#2f4d7a',CORAL,.35*ld),CORAL if ld>.5 else TEAL,t,l,ld*.8)
    if r>0: server(c,rx,650,BLUE,YEL,t,r,sq2)
    for i,(px,py,pc) in enumerate(ppls):
        a=pop(t,ppl-.1+i*.13)
        if a<=0: continue
        for j in range(2):
            u=((t-ppl)*.95+j/2+i*.21)%1
            if t-ppl>.2: 
                xx=L(px+90,lx-215,u); yy=L(py,650+(i-1)*110,u); s=min(1,6*u,6*(1-u))
                with c.at(xx,yy,s): c.R(0,0,74,52,10,WHITE,sh=8); c.RL(-25,-13,34,8,4,pc); c.RL(-25,4,50,7,3,GREY)
        with c.at(px,py+6*math.sin(t*4+i),a):
            c.circ(0,0,82,pc); c.circ(0,-20,28,NAVY); c.path(-46,18,92,46,40); c.col(NAVY); c.c.fill()
    a=out(t,live-.1 if t>away else live-.1,.4)
    a1=out(t,scen,.4); c.T('Système en production',lx,955,60,WHITE,al='c',a=a1)
    a2=out(t,away+.15,.4); c.T('Serveur dédié',rx,955,60,WHITE,al='c',a=a2)
    # slow / fast pill
    p=pop(t,scen+.25); 
    if p>0:
        fl=ld<.5; s=pop(t,away+.55,.4) if fl else p; b=1+.12*math.exp(-3*max(0,t-slow))*(t>slow)
        with c.at(lx+225,470,s*b): c.R(0,0,224,84,42,TEAL if fl else CORAL,sh=16); c.T('Rapide' if fl else 'Lent',0,0,46,WHITE,'ExtraBold','c')
    # the heavy report
    o=pop(t,scen-.05,.5) 
    if o>0:
        x=L(lx,rx,m); y=262-55*math.sin(math.pi*m)+ (0 if m else shake); rot=.10*math.sin(math.pi*2*m)*(1 if m<1 else 0)
        y+= (1-out(t,scen-.05,.35))*-300+ld*22
        with c.at(x,y,o*(1+.05*pop(t,heavy-.05)),rot):
            for q in(3,2,1): c.R(q*9,-q*7,330,330,18,mix(WHITE,GREY,.35*q),sh=0)
            c.R(0,0,330,330,18,WHITE,sh=26); c.RL(-135,-138,150,24,8,CORAL)
            for i in range(6):
                for j in range(4): c.RL(-135+j*70,-90+i*40,56,12,5,GREY)
            tg=pop(t,month-.05)
            if tg>0:
                with c.at(0,40,tg,-.05): c.R(0,0,430,170,24,YEL,sh=20); c.T('Rapport',0,-34,66,NAVY,al='c'); c.T('de fin de mois',0,36,60,NAVY,al='c',maxw=390)
def draw(c,t):
    w=io(t,AND-.15,.6)
    if w<1: sceneA(c,t)
    if w>0:
        if w<1:
            c.c.save(); x=L(2250,-20,w); c.c.move_to(x,0); c.c.line_to(4400,0); c.c.line_to(4400,1080); c.c.line_to(x-300,1080); c.c.clip()
        sceneB(c,t)
        if w<1: c.c.restore(); c.line([(x,-20),(x-305,1100)],YEL,26,cap=0)
