from lib import *
globals().update(cues(6))
SP=2300
mv=[(some-.35,.8),(gets-.3,.75),(chk-.35,.75),(lnk-.3,.75),(only-.25,.9)]
def cam(t): return sum(io(t,a,d) for a,d in mv)
ZC=[(NAVY,'#1b2b52'),(CORAL,None),('#1d1550','#0c1328'),(TEAL,None),(WARM,None),(NAVY,None)]
BX,BY=110,-40  # target segment centre in chart
def hero(c,x,y,k,t,wob=1,glow=1):
    y+=8*math.sin(t*3)*wob
    c.glow(x,y,520*k*(1+.05*math.sin(t*5)),YEL,.75*glow)
    with c.at(x,y,k,.02*math.sin(t*2.1)*wob):
        c.R(0,0,560,340,34,WHITE,sh=30); c.ring(0,0,560,340,34,YEL,14)
        c.R(0,-105,500,76,18,YEL); c.T('ORDRE DE TRAVAIL',0,-105,44,NAVY,al='c',tr=.02,maxw=470)
        a=out(t,crea-.15,.35); 
        if a>0: c.T('OT 10482',-235,-10,66+30*(1-a),NAVY,a=a)
        else: c.R(-105,-10,260,30,15,GREY)
        b=out(t,fault,.35)
        if b>0: c.T('Fuite sur pompe',-235,80,50,SLATE,'Bold',a=b,maxw=470)
        else: c.R(-75,75,320,26,13,GREY)
def hx(t):
    """hero local offset per station (x,y,scale)"""
    P=[(0,95,1.35),(400,60,1.2),(-430,70,.85),(-480,90,1.12),(0,40,.98),(BX,BY,.25)]
    x,y,k=P[0]; X=0
    for i,(a,d) in enumerate(mv):
        q=io(t,a+(.0),d*1.05); n=P[i+1]; X+=SP*q; x,y,k=L(x,n[0],q),L(y,n[1],q)-90*math.sin(math.pi*q)*(i<4),L(k,n[2],q)
    # belt ride during the night load
    x+=900*io(t,load-.05,max(.8,chk-load-.35))*(1-io(t,*mv[2])); 
    return X+x,y,k
def chartzone(c,t,X):
    a=io(t,small-.1,.01)
    c.R(X,60,1500,800,40,NAVY2,sh=30); base=370
    for i in range(4): c.line([(X-680,base-i*160),(X+680,base-i*160)],WHITE,2,.12)
    hs=[330,460,250,None,390,300]; bad=out(t,bar2-.08,.25); fl=(math.sin((t-bar2)*13)>0) if bar2<t<bar2+1.0 else True
    for i,h in enumerate(hs):
        x=X-630+i*252-0; x=X+BX+(i-3)*220
        if h: hh=h*out(t,bar-.35+abs(i-3)*.09,.6); c.RL(x-75,base-hh,150,hh,14,'#2f4d7a')
        c.T('ABCDEF'[i],x,base+42,36,WHITE,'Bold','c',.75*(out(t,bar-.2,.4) if i!=3 else 1))
    grow=70*bad
    n=7; sh=82
    for j in range(n):
        o=pop(t,only+.3+j*.05); 
        if o<=0: continue
        y=base-(j+.5)*sh; col=BLUE
        if j!=5 or bad>0:
            cc=mix(BLUE if j!=5 else YEL,CORAL if fl else '#ffd0c8',bad); 
            c.R(X+BX,y,150*o,(sh-8)*o,12,cc)
def chips(c,t,X):
    N=['Signalement','Chargement','Contrôle','Rattachement']; w=330
    for i,n in enumerate(N):
        o=pop(t,iff-.12+i*.13)
        if o<=0: continue
        x=X-555+i*370; bad=out(t,wr1-.05,.25) if i==2 else 0
        if i: c.line([(x-205,-425),(x-165,-425)],WHITE,8,.5)
        with c.at(x+ (8*math.sin(t*45)*(wr1<t<wr1+.4) if i==2 else 0),-425,o*(1+.08*bad)):
            c.R(0,0,w,92,46,mix(TEAL,CORAL,bad),sh=14); c.T(n,-32,0,44,WHITE,al='c',maxw=222)
            if bad: c.cross(118,0,28,NAVY,pop(t,wr1))
            else: c.tick(118,0,28,WHITE,1,TEAL)
    u=io(t,wr1+.15,max(.3,bar2-wr1-.2))
    if 0<u<1:
        x0,y0,x1,y1=X+185,-370,X+BX,-190; x,y=L(x0,x1,u),L(y0,y1,u); c.glow(x,y,130,CORAL,1); c.circ(x,y,20,CORAL)
def draw(c,t):
    k=c.c; p=cam(t); cx=p*SP; 
    zoom=1+1.1*io(t,only+.1,.8)*(1-io(t,bar-.45,1.0)); zy=BY*(zoom-1)/zoom if zoom>1 else 0; zx=BX*(zoom-1)/zoom if zoom>1 else 0
    k.identity_matrix(); c.bg(NAVY)
    k.save(); k.translate(960,540); k.scale(zoom,zoom); k.translate(-(cx+zx),-zy)
    for i,(a,b) in enumerate(ZC):
        if abs(i-p)>1.2: continue
        x0,x1=i*SP-SP/2,i*SP+SP/2; k.move_to(x0+150-(3000 if i==0 else 0),-560); k.line_to(x1+150,-560); k.line_to(x1-150,560); k.line_to(x0-150-(3000 if i==0 else 0),560); k.close_path()
        if b: gr=cairo.LinearGradient(x0,-540,x1,540); gr.add_color_stop_rgb(0,*rgb(a)); gr.add_color_stop_rgb(1,*rgb(b)); k.set_source(gr)
        else: c.col(a)
        k.fill()
    vis=lambda i:abs(i-p)<1
    X=0
    if vis(0):
        for i in range(8): c.R(((i*290+t*60)%2300)-1150,-440+(i*331)%880,120,30,15,WHITE,.05)
        a=out(t,fol-.1,.4); b=out(t,one-.05,.4); c.T('Suivons',270,-370+50*(1-a),130,WHITE,al='r',a=a); c.T('un',305,-370+50*(1-b),130,YEL,al='l',a=b)
    X=SP
    if vis(1):
        c.circ(X-650,300,420,WHITE,.10); c.circ(X+700,-420,300,WHITE,.10)
        o=pop(t,some-.05); 
        with c.at(X-470,110+ (1-out(t,some-.1,.5))*500,1,-.06+.03*math.sin(t*30)*(t<fault)):
            c.R(0,0,360,680,56,NAVY,sh=34); c.R(0,0,316,600,30,WARM); c.circ(0,-120,92,BLUE); c.circ(0,-142,30,WHITE); c.path(-52,-100,104,52,40); c.col(WHITE); k.fill(); c.R(0,170,230,84,42,CORAL); c.T('Signaler',0,170,40,WHITE,al='c',maxw=200)
        f=pop(t,fault-.1)
        if f>0:
            with c.at(X-230,-150,f): c.R(0,0,360,130,40,YEL,sh=18); k.move_to(-150,40); k.line_to(-190,100); k.line_to(-80,60); k.close_path(); c.col(YEL); k.fill(); c.T('Une panne\u00a0!',0,0,66,NAVY,al='c',maxw=312)
        a=out(t,crea-.1,.4); r=out(t,some+.2,.4)
        c.T('Signalement',X+400,-350+40*(1-r),130,WHITE,al='c',a=r*(1-lin(t,crea-.2,.12))); c.T('Fiche créée',X+400,-350+30*(1-a),100,WHITE,al='c',a=a)
    X=2*SP
    if vis(2):
        for i in range(40):
            c.circ(X-1100+(i*i*137+i*733)%2200,-520+(i*i*89+i*397)%640,3+(i%3),WHITE,.35+.35*math.sin(t*3+i))
        my=-300+ -60*lin(t,gets-.3,3); c.glow(X+640,my,330,YEL,.35); c.circ(X+640,my,125,YEL); c.circ(X+700,my-35,110,'#19134a')
        a=out(t,load-.1,.35); b=out(t,over-.1,.35); c.T('Chargement',X-860,-385+40*(1-a),140,WHITE,a=a); c.T('de nuit',X-860,-240+40*(1-b),140,YEL,a=b)
        c.R(X,265,2500,34,0,'#3b3192'); 
        for i in range(26): c.circ(X-1200+i*100+(t*260)%100,300,24,'#5247b8')
        for i in range(-2,3):
            x=X+i*420+((t*320)%420)-900
            if x<X+520 and abs(x-(hx(t)[0]))>400 and x<hx(t)[0]: c.R(x,170,230,150,20,'#6a60c9'); c.RL(x-85,120,120,22,8,'#a59eea'); c.RL(x-85,165,170,14,7,'#8f87dd')
    X=3*SP
    if vis(3):
        c.circ(X-800,-400,360,WHITE,.09)
        a=out(t,chk-.1,.35); c.T('Contrôle',X-480,-330+40*(1-a),150,WHITE,al='c',a=a)
        u=out(t,chk-.05,.6)
        with c.at(X+470+(1-u)*300,0):
            c.R(0,0,760,880,40,WHITE,sh=36); c.path(-380,-440,760,130,40); c.col(NAVY); k.fill(); c.RL(-380,-370,760,60,0,NAVY); c.T('Référentiel d’équipements',0,-375,64,WHITE,al='c',maxw=680)
            hit=out(t,reg-.05,.3); sc=io(t,ass-.45,max(.4,reg-ass+.4))
            for i in range(5):
                y=-235+i*140; on=(i==3)*hit; c.R(0,y,670,112,22,mix('#eef1f6',YEL,on)); c.T('Pompe %02d'%(11+i),-290,y,54,NAVY,'Bold' if not on else 'ExtraBold'); c.tick(270,y,36,TEAL,pop(t,reg)) if i==3 and on else c.R(240,y,130,18,9,GREY)
            if t>chk and hit<1: y=L(-235,185,sc); c.R(0,y,720,122,26,BLUE,.28); c.ring(0,y,720,122,26,BLUE,8)
        if hit>0: c.line([(X-170,130),(X-170+300*hit,190)],YEL,14,1-lin(t,lnk-.3,.2))
    X=4*SP
    if vis(4):
        c.circ(X+850,-420,330,YEL,.25); c.circ(X-900,430,300,BLUE,.13)
        a=out(t,lnk-.1,.35); c.T('Rattachement',X,-400+40*(1-a),150,NAVY,al='c',a=a)
        for n,x,y,col,tt in(('Site',-660,40,BLUE,site),('Contrat',660,40,GREEN,cont),('Échéance',0,405,CORAL,targ)):
            u=out(t,tt-.12,.3)
            if u<=0: continue
            c.line([(X,40),(X+x*u,40+(y-40)*u)],col,16); o=pop(t,tt-.05)
            v=(t*1.1)%1; c.circ(X+x*v,40+(y-40)*v,17,col) if u==1 and x else None
            with c.at(X+x,y,o): c.R(0,0,600 if x==0 else 420,170 if x else 140,32,col,sh=26); c.T(n,0,0,70,WHITE,al='c')
    X=5*SP
    if vis(5):
        c.col(NAVY); chartzone(c,t,X)
    x,y,s=hx(t)
    zz=1
    if t<only+1.3:
        q=io(t,bec-.1,.45); sg=370-5.5*82
        if q<1: hero(c,x,L(y,sg,io(t,*mv[4])),s,t,1-lin(t,only,.4),1)
    if t>bec-.1:
        q=out(t,bec-.1,.45); sg=370-5.5*82; bad=lin(t,bar2-.08,.25); a=1-bad
        if a>0: c.glow(X+BX,sg,(220+40*math.sin(t*5)),YEL,.8*a*q); c.R(X+BX,sg,150*q,74*q,12,YEL,a)
    if vis(5):
        a=out(t,small-.1,.35)*(1-io(t,bar-.4,.4)); [c.T(s,X+BX-110,sg+dy,50,WHITE,al='r',a=a) for s,dy in(('Un petit',-29),('bout',29))] if a>0 else None
        a=out(t,bar+.35,.35)*(1-out(t,iff-.3,.25)); c.T('Une barre dans un graphique',X,-420,92,WHITE,al='c',a=a)
        if t>iff-.3: chips(c,t,X)
        o=pop(t,wr2-.08,.4)
        if o>0:
            with c.at(X+BX,40,o*(1+.04*math.sin(t*9)),-.07): c.R(0,0,700,190,40,WHITE,sh=36); c.T('Fausse',30,0,118,CORAL,al='c',maxw=570); 
            c.cross(X+BX-330,-26,56,CORAL,o)
    k.restore()
    c.label(SLATE if 3.6<p<4.45 else WHITE,out(t,crea-.1,.3))
