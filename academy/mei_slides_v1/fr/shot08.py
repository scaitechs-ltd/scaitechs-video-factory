from lib import *
globals().update(cues(8))
def s1(c,t):
    c.bg(GREEN)
    for i in range(12): c.R((i*233+t*110*(1+i%3*.4))%2300-180,70+(i*271)%960,170,46,23,WHITE,.09)
    u=out(t,0,max(.5,stay+.1)); c.ring(960-L(900,62,u),225,210,170,85,WHITE,34); c.ring(960+L(900,62,u),225,210,170,85,YEL,34)
    if u>.95: c.c.save(); c.c.rectangle(960,225,200,140); c.c.clip(); c.ring(960-L(900,62,u),225,210,170,85,WHITE,34); c.c.restore()
    a=out(t,stay-.15,.4); c.T('Au plus près',960,430+60*(1-a),120,YEL,al='c',a=a)
    for s,x,tt in(('Real',0,real),):
        a=out(t,tt-.1,.35); c.T('des systèmes réels',960,630+80*(1-a),240,WHITE,al='c',a=a,maxw=1720)
    u=out(t,syst-.05,.5); c.R(960,810,1180*u,22,11,YEL)
def s2(c,t):
    c.bg(NAVY,'#1b2b52')
    for i in range(8): c.R((i*290+t*40)%2300-150,60+(i*373)%980,120,26,13,WHITE,.035)
    y1,y2=350,770; xa,xb=470,1450; u=out(t,how1+.05,.7)
    for y,col,tt,lab in((y1,YEL,bat,'Par lots'),(y2,TEAL,chg,'Au fil de l’eau')):
        on=out(t,tt-.12,.4); c.RL(xa-60,y-10,(xb-xa+120)*u,150,30,mix('#1f2f55',col,.22*on))
        c.T(lab,960,y-85+30*(1-on),76,WHITE,al='c',a=on)
        if y==y1 and on>0:
            for b in range(12):
                ph=(t-bat)*.95+.5-b
                if ph<0: continue
                st=math.floor(ph)+io(ph%1,.1,.65); x=xa-190+st*470
                if x>xb+60: continue
                for i in range(12):
                    c.R(x+(i%4)*54-80,y+65+((i//4)-1)*42,46,34,8,YEL if i%5 else '#ffe08a')
        if y==y2 and on>0:
            for i in range(17):
                x=xa-60+((i*62+(t-chg)*420)%1100)
                if x<xa-60+(t-chg+.12)*1800: c.circ(x,y+65+16*math.sin(i*1.9+t*3),17,TEAL if i%4 else '#9ff0e0')
    a=pop(t,mx-.08)
    if a>0:
        with c.at(260,560,a): c.R(0,0,420,680,44,WHITE,sh=34); c.T('Maximo',0,-225,84,NAVY,al='c'); 
        if a>.9:
            for i in range(4): c.R(260,460+i*95,320,68,16,mix(GREY,(YEL if i%2 else TEAL),.8*(math.sin(t*4-i*1.3)>.3))); c.R(200,460+i*95,150,14,7,WHITE,.8)
    a=pop(t,snow-.08)
    if a>0:
        with c.at(1660,560,a): c.R(0,0,420,680,44,BLUE,sh=34); c.T('Snowflake',0,-225,72,WHITE,al='c')
        if a>.9:
            fl=lin(t,bat+.6,max(1,how2-bat))
            for i in range(4):
                c.R(1660,745-i*95,320,68,16,WHITE,.2); c.RL(1500,711-i*95,320*cl(fl*4-i),68,16,WHITE,.92)
def block(c,x,y,w,h,col,txt,tc,glow=0):
    for i in range(4): c.R(x-w/2+w*(i+.5)/4,y-h/2-10,86,44,12,mix(col,'#000000',.12))
    c.R(x,y,w,h,24,col,sh=26); c.R(x,y-h/2+14,w-40,8,4,WHITE,.25); c.T(txt,x,y+4,78,tc,al='c',maxw=w-70)
    if glow>0: c.ring(x,y,w+16+40*(1-glow),h+16+40*(1-glow),30,WHITE,10*glow,glow)
def s3(c,t):
    c.bg(ORANGE); c.circ(1380,560,470+12*math.sin(t*2),WHITE,.10); c.circ(1380,560,340,WHITE,.08)
    a=out(t,model-.15,.35); c.T('Modéliser',120,270+50*(1-a),120,WHITE,a=a)
    a=out(t,wo-.1,.35); c.T('les ordres de travail dans',120,405+50*(1-a),94,WHITE,a=a,maxw=880)
    a=pop(t,dbt-.1,.45)
    if a>0:
        with c.at(420,680,a): c.T('dbt',0,0,360,WHITE,al='c')
    for i,(n,y,col,tc,tt) in enumerate((('Source',820,NAVY,WHITE,how2+.4),('Nettoyage',640,TEAL,WHITE,model+.1),('Ordres de travail',460,YEL,NAVY,wo+.15))):
        k=lin(t,tt,.38); 
        if k<=0: continue
        yy=y-900*(1-k*k); l=t-tt-.38; j=6*math.exp(-9*max(0,l))*math.sin(40*max(0,l))
        block(c,1380,yy+j,620,166,col,n,tc,cl(1-l/.45) if l>0 else 0)
    o=pop(t,dbt+.1); 
    if o>0: c.tick(1690,375,62,GREEN,o)
def s4(c,t):
    c.bg(WARM,'#dfeaf5'); c.circ(960,1080,760+10*math.sin(t*2),YEL,.20); c.circ(960,1080,560,YEL,.22)
    on=out(t,wit-.15,.4)
    for x,tt,col in((480,az,BLUE),(1440,ms,GREEN)):
        u=out(t,tt+.2,.6)
        if u<=0: continue
        P=[(x,400),(x,800),(960,800)]; 
        q=u*880 ; pts=[P[0],(x,400+min(q,400))]+([(L(x,960,(q-400)/480),800)] if q>400 else []); c.line(pts,'#b9c4d6',18); 
        for j in range(7):
            v=((t*.55+j/7)%1)*880
            if v>u*880: continue
            px,py=(x,400+v) if v<400 else (L(x,960,(v-400)/480),800); c.circ(px,py,15,col)
    a=pop(t,and2-.1)
    b=1+.12*on*(1-.6*lin(t,mx2,.5))
    if a>0:
        with c.at(960,800,a*b): c.R(0,0,600,230,44,mix(NAVY2,YEL,out(t,mx2-.08,.25)),sh=34); c.T('Maximo',0,0,130,mix(WHITE,NAVY,out(t,mx2-.08,.25)),al='c')
    a=pop(t,az-.08)
    if a>0:
        with c.at(480,310+6*math.sin(t*2.5),a): c.R(0,0,720,300,44,'#0d65b5',sh=34); c.T('Azure',0,-58,96,WHITE,al='c'); c.T('Data Factory',0,54,96,WHITE,al='c')
    a=pop(t,ms-.08)
    if a>0:
        with c.at(1440,310+6*math.sin(t*2.5+2),a): c.R(0,0,720,300,44,GREEN,sh=34); c.T('Microsoft',0,-58,96,WHITE,al='c'); c.T('Fabric',0,54,96,WHITE,al='c',a=out(t,fab-.25,.3))
def draw(c,t):
    sc=[(0,s1),(how1-.12,s2),(how2+.12,s3),(and2-.12,s4)]; i=max(j for j,(a,_) in enumerate(sc) if t>=a or j==0); a,f=sc[i]; w=io(t,a,.5) if i else 1; k=c.c
    if w<1: 
        k.save()
        if i==2: k.translate(0,-1080*w*.3)
        sc[i-1][1](c,t); k.restore(); k.save()
        if i==1: x=L(2200,-10,w); k.move_to(x,0);k.line_to(4500,0);k.line_to(4500,1080);k.line_to(x-280,1080);k.clip()
        elif i==2: k.rectangle(0,1080*(1-w),W,H); k.clip()
        else: k.new_path(); k.arc(960,800,1500*w,0,7); k.clip()
    f(c,t)
    if w<1: k.restore()
