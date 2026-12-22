"""Slides rebuilt for the Italian version: 3, 7, 10, 12, 15, 17 and the final card."""
from lib import *
INK='#0e1b34'; Y2='#f0bd2c'; TE='#1bae9c'; BL='#189edf'; CO='#fd6752'; PAPER='#fbfcf8'; TXT='#fcfcf8'
def fr(t,a,d=.45): return out(t,a,d)
def gt(n): return format(n,',d').replace(',','\u00a0')
def rise(c,txt,x,y,size,col,t,a,w='ExtraBold',al='l',dy=40,maxw=None):
    k=fr(t,a); c.T(txt,x,y+dy*(1-k),size,col,w,al,k,maxw=maxw)
def note(c,txt,col,a=.75): c.T(txt,W-48,H-34,20,col,'Medium','r',a)
def ticksign(c,x,y,s,col,k,lw=.2):
    """tick drawn progressively, no badge"""
    if k<=0: return
    p=[(x-s*.5,y+s*.02),(x-s*.14,y+s*.36),(x+s*.5,y-s*.34)]; a=cl(k/.4); b=cl((k-.4)/.6)
    pts=[p[0],(L(p[0][0],p[1][0],a),L(p[0][1],p[1][1],a))]+([(L(p[1][0],p[2][0],b),L(p[1][1],p[2][1],b))] if b>0 else []); c.line(pts,col,s*lw)
def lock(c,x,y,s,col,a=1):
    """padlock, s = body width"""
    c.R(x,y+s*.36,s,s*.76,s*.11,col,a); k=c.c; k.new_path(); k.set_line_cap(0); k.set_line_width(s*.18); k.arc(x,y+s*.0,s*.335,math.pi,2*math.pi); c.col(col,a); k.stroke()

# ---------------------------------------------------------------- 3 Power BI
def mk3():
    q=cues(3); power,sem,mod,rls,lk,only,pag,prn,lic,expl,plain=[q[k] for k in 'power sem models rls lock only pag print lic expl plain'.split()]
    CARDS=[('ÉQUIPEMENTS',829,238),('CALENDRIER',1643,168),('EMPLACEMENTS',1000,801),('CONTRATS',1653,791)]
    REG=[('Région Nord',418),('Région Sud',377),('Région Est',336),('Région Ouest',295),('Région Centre',254),('Région Littoral',213)]
    def back(c,t):
        c.bg('#161512','#2a2313')
        for i in range(21):
            h=60+((i*71-1)%240); x=(281+137*i+20*t)%2100-60; c.R(x+30,12+52*(i-1)+h/2,60,h,8,Y2,.10)
    def title(c,lines,t,a,b,y0=465,size=128):
        o=1-lin(t,b-.18,.18)
        for i,s in enumerate(lines):
            k=fr(t,a+i*.1); c.T(s,145+70*(1-k),y0+i*137,size,TXT,a=k*o)
    def card(c,s,x,y,col,k):
        with c.at(x,y,k):
            c.R(0,0,301,170,16,col,sh=16); c.T(s,0,-47,28,INK,'Bold','c',maxw=262)
            for i,w in enumerate((208,175,212)): c.R(-120+w/2,-4+i*28,w,12,6,'#a08a35' if col==Y2 else '#c9cedd')
    def f(c,t):
        if t>=expl-.12:
            c.bg(Y2)
            rise(c,'Expliquées',960,472,172,INK,t,expl-.08,al='c'); rise(c,'simplement.',960,662,172,INK,t,plain-.08,al='c',maxw=1640)
            w=1-lin(t,expl-.12,.12)
            if w>0: c.c.set_source_rgba(.13,.12,.07,w); c.c.paint()
            return
        back(c,t)
        o=1-lin(t,sem-.2,.18)
        if o>0:
            k=fr(t,-.15); c.T('Microsoft',150,396+30*(1-k),70,'#d6cda8','Medium',a=k*o); k=fr(t,-.05); c.T('Power BI',143,518+40*(1-k),192,TXT,a=k*o)
            tops=[]
            for i,h in enumerate((217,341,297,449,428,608)):
                g=fr(t,power-.35+i*.16,.55); hh=h*g; tops.append((1126+i*122,870-h-54)); c.RL(1080+i*122,870-hh,92,hh,12,Y2,o*(1 if i==5 else (.33,.42,.52,.6,.7)[i]))
            u=io(t,power+.55,max(.6,sem-power-1.0))*5
            if u>0:
                pts=[tops[0]]+[tops[i] for i in range(1,6) if i<=u]; j=int(u)
                if j<5: pts.append((L(tops[j][0],tops[j+1][0],u-j),L(tops[j][1],tops[j+1][1],u-j)))
                c.line(pts,TXT,9,o)
        if sem-.1<t<rls:
            o=1-lin(t,rls-.18,.18); title(c,['Modèles','sémantiques'],t,sem-.05,rls)
            k=c.c; k.push_group()
            for i,(s,x,y) in enumerate(CARDS):
                u=fr(t,sem+.45+i*.18,.4)
                if u>0: c.line([(1331,470),(L(1331,x,u),L(470,y,u))],Y2,6)
            card(c,'ORDRES DE TRAVAIL',1331,470,Y2,pop(t,sem+.05)*(1+.05*math.sin(math.pi*lin(t,q['defin']-.1,.5))))
            for i,(s,x,y) in enumerate(CARDS): card(c,s,x,y+4*math.sin(t*1.3+i*1.7),PAPER,pop(t,sem+.35+i*.18))
            k.pop_group_to_source(); k.paint_with_alpha(o)
        if rls-.1<t<pag:
            o=1-lin(t,pag-.18,.18); title(c,['Sécurité','au niveau','des lignes'],t,rls-.05,pag,403)
            k=c.c; k.push_group(); u=fr(t,rls-.05,.5); dx=120*(1-u); c.R(1335+dx,540,870,748,18,PAPER,sh=22)
            c.path(900+dx,166,870,90,18); c.col(Y2); k.fill(); c.RL(900+dx,210,870,46,0,Y2)
            c.T('RÉGION',950+dx,211,30,INK,'Bold'); c.T('INTERVENTIONS OUVERTES',1709+dx,211,30,INK,'Bold','r')
            for i,(n,v) in enumerate(REG):
                y=318+i*101.2; j=i if i<2 else i-1; a=fr(t,lk-.15+j*.14,.45) if i!=2 else 0; g=fr(t,only-.1,.35) if i==2 else 0
                if a>0: c.R(1335+dx,y,838,88,12,'#d9dfe7',a)
                if g>0: c.R(1335+dx,y,838,88,12,'#c9eae8',g)
                c.T(n,950+dx,y,36,INK,'Bold' if g>.5 else 'SemiBold',a=1-a); c.T(str(v),1709+dx,y,36,INK,'Bold',al='r',a=1-a)
                if a>0: lock(c,1335+dx,y,40,'#7f8aa0',a)
            k.pop_group_to_source(); k.paint_with_alpha(o*u)
        if t>pag-.1:
            title(c,['Rapports','paginés'],t,pag-.05,expl)
            for i in range(4,-1,-1):
                k=fr(t,pag-.05+(4-i)*.09,.5); sp=io(t,pag+.2,.7)
                if k<=0: continue
                with c.at(1232+83*i*sp,540-30*i*sp+700*(1-k),1,L(0,(-.047,-.018,.02,.055,.092)[i],sp)):
                    c.R(0,0,520,744,12,PAPER,sh=16); x0=-215
                    if i==0: c.RL(x0,-318,262,24,5,Y2)
                    for r in range(13):
                        sh=1 if i or t<prn else .55+.45*(abs(((t-prn)*9)%16-r)>1)
                        for m in range(4): c.RL(x0+m*113,-262+r*46,92,17,4,'#c7cddb' if r%2==0 else '#e0e3ec',sh)
                    c.T('Page 1' if i==0 else str(i+1),222,345,20,'#7f8699','Medium','r')
            k=pop(t,lic-.05)
            if k>0:
                with c.at(390,808,k): c.R(0,0,490,96,48,Y2,sh=10); c.T('+ licences',0,0,44,INK,'Bold','c')
    return f

# ---------------------------------------------------------------- 7 data road
def mk7():
    q=cues(7); src,fab,adf,snow,dbt,wh,dw,oper,wo,ass,sl=[q[k] for k in 'src fab adf snow dbt wh dw oper wo asset sl'.split()]
    LN='#b4c2d8'
    def box(c,x,y,w,h,col,a,b,t,t0,s1=49,s2=34):
        k=pop(t,t0)
        if k<=0: return
        with c.at(x,y,k):
            c.R(0,0,w,h,30,col,sh=16)
            if b: c.T(a,0,-30,s1,WHITE,'ExtraBold','c',tr=-.005,maxw=w-50); c.T(b,0,42,s2,'#e3ebf5','Medium','c',maxw=w-56)
            else: c.T(a,0,0,s1,WHITE,'ExtraBold','c',maxw=w-56)
    def road(c,pts,t,t0,d,col,speed=190):
        ln=[math.dist(a,b) for a,b in zip(pts,pts[1:])]; tot=sum(ln); u=io(t,t0,d)*tot
        if u<=0: return
        def P(s):
            for a,b,l in zip(pts,pts[1:],ln):
                if s<=l: return L(a[0],b[0],s/l),L(a[1],b[1],s/l)
                s-=l
            return pts[-1]
        r=u; ps=[pts[0]]
        for a,b,l in zip(pts,pts[1:],ln):
            if r<=0: break
            z=min(1,r/l); ps.append((L(a[0],b[0],z),L(a[1],b[1],z))); r-=l
        c.line(ps,LN,18)
        if t>t0+d*.8:
            n=max(1,round(tot/290))
            for j in range(n):
                s=(t*speed+j*tot/n)%tot
                if s<u: c.circ(*P(s),14,col)
    def f(c,t):
        c.bg('#f3f2e9','#dde7ee'); k=c.c
        for i in range(33):
            for j in range(18): c.circ(30+i*60,30+j*60,1.6,'#9fb0c6',.28)
        m=io(t,wh-.35,1.2); z=L(1,.752,m); cx=L(960,2306,m); cy=L(540,548,m)
        k.save(); k.translate(960,540); k.scale(z,z); k.translate(-cx,-cy)
        road(c,[(411,560),(954,254),(1540,560)],t,fab-.7,.9,BL); road(c,[(411,560),(954,866),(1540,560)],t,adf-.7,.9,TE)
        road(c,[(1540,560),(2303,573)],t,snow-.1,.9,Y2)
        for y,col,tt in((187,CO,wo),(556,BL,ass),(906,TE,sl)): road(c,[(2303,573),(2993,y)],t,tt-.45,.5,col)
        box(c,411,560,520,214,INK,'SOURCES','maintenance et gestion d’actifs',t,.05 if src>.3 else 0); box(c,954,254,520,214,'#0c7361','Microsoft Fabric','une plateforme de données unique',t,fab-.05); box(c,954,866,520,214,'#0461a9','Azure Data Factory','pipelines',t,adf-.05)
        box(c,1541,440,520,214,'#0d90c2','Snowflake','data warehouse dans le cloud',t,snow-.05); box(c,1541,706,520,214,'#e35025','dbt','transformations testées',t,dbt-.05)
        box(c,2303,573,745,214,INK,'WAREHOUSE + LAKEHOUSE','un seul modèle de confiance',t,wh+.45,50,36)
        for s,y,col,tt in(('Ordres de travail',187,CO,wo),('Équipements',556,BL,ass),('Niveaux de service',906,TE,sl)): box(c,2993,y,532,200,col,s,None,t,tt-.05,64)
        k.restore()
        for s,a,b in(('Extraire les données',-.1,snow-.15),('Transformer les données',snow-.15,wh-.1),('Conçu pour votre activité',wh-.1,1e9)):
            if a<=t<b: u=fr(t,a+(.12 if a>0 else 0),.35); c.T(s,96,82+18*(1-u),70,INK,a=u)
    return f

# ---------------------------------------------------------------- 10 engineers
CODE=[('SELECT','w.site, COUNT(*) AS open_jobs'),('FROM','staging.work_orders w'),('JOIN','dim.asset a ON a.asset_key = w.asset_key'),('WHERE',"w.status <> 'CLOSED'"),('GROUP BY','w.site;')]
def mk10():
    q=cues(10); etl,ssis,pent,ibm,tun,ora,mss,db2,qu=[q[k] for k in 'etl ssis pent ibm tun ora mss db2 query'.split()]
    def mono(c,s,x,y,size,col):
        k=c.c; k.select_font_face('DejaVu Sans Mono',0,1); k.set_font_size(size); c.col(col); k.move_to(x,y+size*.36); k.show_text(s); k.new_path()
    def dash(c,x0,w,t,y0=0):
        for i in range(7):
            x=(i*175+t*38+60)%(w+160)-130; y=[162,257,385,540,667,780,865][i]+y0; c.c.save(); c.c.rectangle(x0,0,w,H); c.c.clip(); c.R(x0+x+60,y,120,40,10,WHITE,.13); c.c.restore()
    def cyl(c,x,s,col,t,a,sz):
        k=pop(t,a)
        if k<=0: return
        with c.at(x,560,k):
            g=c.c; c.shadow(0,20,414,430,60,26,.9)
            def ell(y): g.save(); g.translate(0,y); g.scale(207,58); g.new_path(); g.arc(0,0,1,0,7); g.restore()
            ell(171); c.col(col); g.fill(); gr=cairo.LinearGradient(0,171,0,229); gr.add_color_stop_rgba(0,0,0,0,.30); gr.add_color_stop_rgba(1,0,0,0,0); ell(171); g.set_source(gr); g.fill()
            c.RL(-207,-172,414,343,0,col); ell(-172); c.col(WHITE,.27); g.fill(); c.T(s,0,17,sz,WHITE,'ExtraBold','c',tr=-.01,maxw=350)
        b=lin(t,a+.35,.2)
        if b>0:
            v=1-.78*io(t,a+.6,1.5); fast=v<.62; cc=TE if fast else CO; p=1+.35*math.sin(math.pi*lin(t,qu-.05+x/6000,.5))
            c.R(x,865,404,24*p,12,'#2b3341',b); c.RL(x-202,865-12*p,404*v*b,24*p,12,cc,b); c.T('plus rapide' if fast else 'lente',x,917,36,cc,'Bold','c',b)
    def f(c,t):
        c.bg('#020a18','#0c132d')
        if t<pent+.35:
            rise(c,'Pour les data engineers',108,126,78,TXT,t,-.2)
            c.R(639,550,1062,640,22,'#101834',sh=26); c.path(108,230,1062,56,22); c.col('#1a2646'); c.c.fill(); c.RL(108,260,1062,28,0,'#1a2646')
            for i,cc in enumerate((CO,Y2,TE)): c.circ(148+i*34,257,10,cc)
            n=int(max(0,t+.25)*62/max(1,(pent-.6)/2.4))
            for i,(a,b) in enumerate(CODE):
                y=357+i*92.2
                if n>0: mono(c,a[:n],150,y,32,'#6fd0f5')
                n-=len(a)
                if n>0: mono(c,b[:n],324,y,32,'#eef2fa')
                n-=len(b)
            for i,(s,cc,tc) in enumerate((('EXTRACT',BL,WHITE),('TRANSFORM',Y2,INK),('LOAD',TE,INK))):
                k=pop(t,etl-.05+i*.28)
                if k>0:
                    with c.at(1541,327+i*165,k): c.R(0,0,520,125,22,cc,sh=10); c.T(s,0,0,55,tc,'Bold','c')
            u=fr(t,ssis-.05); c.T('SQL Server Integration Services',1541,850+24*(1-u),34,TXT,'Bold','c',u,maxw=520)
        if pent-.25<t<tun+.3:
            for i,(s,cc,a,sz) in enumerate((('Pentaho','#0a69b3',pent,122),('IBM DataStage','#0c3ba0',ibm,116))):
                y=H*(1-io(t,a-.22,.55))
                if i==0 and y<H: c.c.save(); c.c.rectangle(960,y,960,H); c.c.clip(); c.bg('#020a18','#0c132d'); c.c.restore()
                if y<H: c.RL(i*960,y,960,H+2,0,cc); dash(c,i*960,960,t,y); c.T(s,480+i*960,534+y,sz,WHITE,al='c',maxw=850)
        if t>tun-.3:
            w=io(t,tun-.3,.45); c.c.save(); c.c.rectangle(0,0,W,H*w); c.c.clip(); c.bg('#020a18','#0c132d'); c.c.restore()
            rise(c,'Optimisation SQL',960,140,116,TXT,t,tun-.02,al='c')
            for x,s,cc,a,sz in((375,'ORACLE','#cf3529',ora,72),(960,'SQL SERVER','#2874d4',mss,72),(1545,'DB2','#169a57',db2,72)): cyl(c,x,s,cc,t,a-.05,sz)
    return f

# ---------------------------------------------------------------- 12 data quality
def mk12():
    q=cues(12); cnt,tgt,dif,proof=[q[k] for k in 'count target diff proof'.split()]; N=248310
    def f(c,t):
        c.bg('#020b1a','#0c132d'); rise(c,'Contrôles qualité des données',960,126,86,TXT,t,-.2,al='c')
        u=io(t,.7,max(1.5,proof-.35-.7)); 
        for x,s,cc,a in((516,'SOURCE',BL,-.1),(1402,'CIBLE',TE,.35)):
            k=fr(t,a,.6); g=.10*math.sin(math.pi*lin(t,(cnt if x<900 else tgt)-.05,.6))
            with c.at(x,445,1+.25*g): 
                c.R(0,0,828,432,30,'#101834',k); c.ring(0,0,828,432,30,cc,5+40*g,k); c.T(s,0,-138,44,cc,'Bold','c',k)
                c.T(gt(round(N*u)),0,17,152,TXT,al='c',a=k); c.T('ordres de travail',0,154,38,'#a3adc2','Medium','c',k)
        k=fr(t,proof-.1,.4)
        if k>0:
            with c.at(960,906,L(.9,1,pop(t,proof-.1))): c.R(0,0,1060,170,85,TE,k,sh=14); ticksign(c,-438,0,74,WHITE,lin(t,proof+.1,.55)*(k>0),.21); c.T('Migration prouvée',50,0,76,WHITE,'ExtraBold','c',k,maxw=850)
        note(c,'Chiffres fictifs','#8d99b3')
    return f

# ---------------------------------------------------------------- 15 AI
def mk15():
    q=cues(15); tec,ai,cop,ask,asked,ans,cha,gov,g1,g2,g3=[q[k] for k in 'tec ai cop ask asked ans chart gov g1 g2 g3'.split()]
    Q='Quels sites ont le plus d’interventions en retard\u00a0?'; BARS=[('Site A',38,CO),('Site D',28,Y2),('Site B',18,TE),('Site C',8,TE)]
    def back(c,t):
        c.bg('#e6f0ef','#efecfb')
        c.glow(340+30*math.sin(t*.5),190+14*math.cos(t*.4),520,'#7fd6c8',.42); c.glow(1560+40*math.sin(t*.35+1),150,470,'#8cc6f2',.48); c.glow(1690+40*math.cos(t*.4),820+20*math.sin(t*.5),480,'#bfa8f7',.46)
    def f(c,t):
        back(c,t); k=c.c
        if t<cop+.05:
            o=1-lin(t,cop-.2,.25); s=pop(t,-.1+0,.5) if t<.5 else 1; m=io(t,ai+.15,.6); x1=L(620,790,m); x2=L(1300,1130,m); tx1=L(560,x1-104,m)
            k.push_group(); c.circ(x1,540,331*s,'#0e1b34',.92)
            a=pop(t,ai-.1,.5); c.circ(x2,540,331*a,TE,.85)
            u=fr(t,min(.25,tec-.1)); c.T('Techniques',tx1,501,76,WHITE,al='c',a=u,maxw=350); c.T('éprouvées',tx1,588,62,WHITE,'Bold','c',u,maxw=350)
            if a>.05: c.T('IA',L(1360,1230,m),536,176*a,WHITE,al='c')
            k.pop_group_to_source(); k.paint_with_alpha(o)
        elif t<gov-.05:
            o=1-lin(t,gov-.3,.25); k.push_group(); u=fr(t,cop,.6)
            c.T('Copilot dans Power BI',142,112+20*(1-u),72,INK,a=u)
            c.R(960,268,1634*L(.94,1,u),131,65,PAPER,u,sh=20); n=int(cl((t-ask+.05)/max(.8,asked+.35-ask))*len(Q)); s=Q[:n]; w=c.T(s,208,268,54,INK,'SemiBold',maxw=None) or 0
            if (t*1.6)%1<.6: c.R(212+w+8*(n>0),268,5,54,2,TE,u)
            b=fr(t,ans-.05,.45)
            if b>0:
                c.R(960,756+30*(1-b),1634,566,36,PAPER,b,sh=20)
                for i,(s,v,cc) in enumerate(BARS):
                    y=679-0+(i-1)*119.5; g=fr(t,ans+.25+i*.1,.8); wb=L(20,v*28.95,g); c.T(s,208,y,43,INK,'SemiBold',a=b); c.RL(415,y-36,wb,72,16,cc,b); c.T(str(round(v*g)),415+wb+30,y,43,INK,'Bold',a=lin(g,.5,.3))
            k.pop_group_to_source(); k.paint_with_alpha(o); note(c,'Données fictives',SLATE,.8*o)
        else:
            u=fr(t,gov-.02); c.T('Gouvernance',148,290+40*(1-u),152,INK,a=u)
            for i,(s,a) in enumerate((('Qui peut poser des questions',g1),('Ce que Copilot peut voir',g2),('Comment les réponses sont vérifiées',g3))):
                e=fr(t,a-.12,.45)
                if e>0: x=80*(1-e); y=495+i*165; c.R(740+x,y,1181,130,28,PAPER,e,sh=14); c.circ(234+x,y,38,TE,e); ticksign(c,234+x,y,42,WHITE,lin(t,a+.12,.35),.21); c.T(s,311+x,y,56,INK,'Bold',a=e,maxw=985)
            p=pop(t,gov+.35,.5)
            if p>0:
                with c.at(1600,600,p*(1+.03*math.sin(t*2.2))): c.R(0,79,298,225,36,INK); k.new_path(); k.set_line_cap(0); k.set_line_width(53); k.arc(0,-50,99,math.pi,2*math.pi); c.col(INK); k.stroke()
    return f

# ---------------------------------------------------------------- 17 topics
def mk17():
    q=cues(17); top,keep,birt,cog,cog2,pbi,mig,m76,mas,n92,sc,pb2,get,sql,rs=[q[k] for k in 'top keep birt cog cog2 pbi mig m76 mas n92 sc pbi2 get sql rs'.split()]
    ROWS=[['BIRT','COGNOS'],['POWER BI','MAXIMO'],['TABLEAUX DE BORD','RAPPORTS'],['BIRT','COGNOS'],['POWER BI','MAXIMO'],['TABLEAUX DE BORD','RAPPORTS']]
    def s1(c,t):
        c.bg(Y2)
        for r,ws in enumerate(ROWS):
            sz=172; ln=[layout(w,'ExtraBold',0)[1]*sz+120 for w in ws]; per=sum(ln); x=-((t*(34 if r%2==0 else -34)+r*431)%per)-per*0
            j=0
            while x<W: c.T(ws[j%2],x,78+r*180,sz,'#d3a72b',tr=0); x+=ln[j%2]; j+=1
        k=max(.0,pop(t,-.12,.45))
        if k>0:
            with c.at(960,540,k): c.R(0,0,1240,340,44,INK,sh=30)
            rise(c,'Les sujets qui reviennent',960,474,144,TXT,t,min(.12,top-.1),al='c',maxw=1120); rise(c,'dans vos questions',960,614,86,Y2,t,keep-.08,'Bold','c',maxw=1120)
    def split(c,t,a,b,cl_,cr,tl,tr_,ta,tb):
        c.bg(cr); k=c.c; e=io(t,ta-.35,.5); x=L(-300,0,e); k.move_to(-10,0);k.line_to(1080+x*4,0);k.line_to(840+x*4,H);k.line_to(-10,H);k.close_path();c.col(cl_);k.fill()
        rise(c,a,480,532,152,tl,t,ta-.1,al='c',maxw=640); rise(c,b,1452,532,152 if b=='Cognos' else 136,tr_,t,tb-.1,al='c',maxw=620)
        p=pop(t,ta+.12)
        if p>0:
            with c.at(960,540,p): c.circ(0,0,93,PAPER); c.T('vs',0,-7,76,INK,'Bold','c')
    def s2(c,t): split(c,t,'BIRT','Cognos','#af3629','#172951',WHITE,WHITE,birt,cog)
    def s3(c,t): split(c,t,'Cognos','Power BI','#172951',Y2,WHITE,INK,cog2,pbi)
    def s4(c,t):
        c.bg('#063457','#0a1229'); rise(c,'Migrer des rapports BIRT',960,202,106,TXT,t,mig-.05,al='c')
        p=pop(t,m76-.05)
        if p>0:
            with c.at(355,590,p): c.R(0,0,574,404,36,'#2d4a74',sh=26); c.T('Maximo',0,-49,84,WHITE,'Bold','c'); c.T('7.6',0,62,100,WHITE,al='c')
        p=pop(t,mas-.15)
        if p>0:
            with c.at(1504,590,p): c.R(0,0,574,404,36,'#169ee1',sh=26); c.T('Maximo',0,-88,64,WHITE,'Bold','c'); c.T('Application Suite',0,-8,56,WHITE,'Bold','c',maxw=500); c.T('9.2',0,86,92,WHITE,al='c')
        st=m76+.55; en=max(st+1.8,n92+.35); d=1.25; g=(en-st-d)/6
        for i in range(7):
            u=lin(t,st+i*g,d)
            if 0<u<1:
                x=L(560,1235,u); y=590-190*math.sin(math.pi*u)-20
                with c.at(x,y,min(1,u*8,(1-u)*8),.22*math.sin(u*7)+.05): c.R(0,0,94,122,10,PAPER,sh=10); c.RL(-30,-46,54,12,4,CO); [c.RL(-34,-20+j*18,68 if j<3 else 46,7,3,'#c3cad9') for j in range(4)]
        a=en-.05; k=lin(t,a,.45); ticksign(c,910,926,78,TE,k,.22); c.T('terminé',984,922,68,TE,'Bold',a=fr(t,a+.15,.3))
    def s5(c,t):
        c.bg('#f1ece2','#e7dfc5'); m=io(t,pb2-.4,.6)
        for i in range(4):
            a=fr(t,sc-.05+i*.16,.5)*(1-lin(m,0,.6))
            if a>0:
                x,y=(638,1280)[i%2],(465,777)[i//2]; x=L(x,960,m*.3); c.R(x,y,564,270,22,'#d8dee6',a,sh=8); [c.RL(x-242,y-88+j*48,(490,424,356,430)[j],18,9,'#a4aebd',a) for j in range(4)]
        for s,a,b in(('Centres de démarrage Maximo',sc-.05,pb2-.12),('Microsoft Power BI',pb2-.12,1e9)):
            if a<=t<b: rise(c,s,960,174,97,INK,t,a,al='c',maxw=1090)
        def pan(x,y,w,h,i): 
            p=pop(t,pb2+i*.12-.02); 
            if p>0:
                with c.at(x+w/2,y+h/2,p): c.R(0,0,w,h,24,PAPER,sh=10)
            return p>=1 or t>pb2+i*.12+.3
        if pan(248,320,902,360,0):
            for i,h in enumerate((112,168,140,225,196,268)): hh=h*fr(t,pb2+.3+i*.06,.5); c.RL(298+i*140,640-hh,96,hh,10,CO if i==5 else Y2)
        if pan(1190,320,482,360,1):
            k=c.c; k.set_line_width(52); k.set_line_cap(0); k.new_path(); k.arc(1431,500,105,0,6.2832); c.col('#e3dbb2'); k.stroke(); k.new_path(); k.arc(1431,500,105,-1.5708,-1.5708+6.2832*.74*fr(t,pb2+.4,.9)); c.col(TE); k.stroke()
        if pan(248,710,441,240,2): c.T(f'{round(92*fr(t,pb2+.5,.8))} %',468,824,104,INK,al='c')
        if pan(729,710,943,240,3):
            P=[(790,870),(955,830),(1118,846),(1283,790),(1448,806),(1612,750)]; u=io(t,pb2+.55,.8)*5; j=int(u); pts=P[:j+1]
            if j<5: pts=pts+[(L(P[j][0],P[j+1][0],u-j),L(P[j][1],P[j+1][1],u-j))]
            c.line(pts,BL,10)
        if t>pb2: note(c,'Données fictives','#7b7460')
    def s6(c,t):
        c.bg('#54247f')
        for i in range(-1,9): c.R((i*260+t*9)%2340-110,540,110,1090,0,'#6f4793')
        rise(c,'Mieux exploiter',960,356,86,Y2,t,get-.02,'ExtraBold','c'); rise(c,'SQL Server',960,518,152,TXT,t,sql-.1,al='c'); rise(c,'Reporting Services',960,710,152,TXT,t,rs-.1,al='c')
    S3=max(cog2-.33,min(cog+.7,pbi-.2)) # leaves 'BIRT o Cognos' on screen long enough
    SC=[(-1,s1),(birt-.38,s2),(S3,s3),(mig-.3,s4),(sc-.3,s5),(get-.3,s6)]
    def f(c,t):
        i=max(j for j,(a,_) in enumerate(SC) if t>=a); a,g=SC[i]; w=io(t,a,.42) if i else 1; k=c.c
        if w<1:
            SC[i-1][1](c,t); k.save(); x=L(2200,-10,w); k.move_to(x,0);k.line_to(4400,0);k.line_to(4400,H);k.line_to(x-240,H);k.close_path();k.clip()
        g(c,t)
        if w<1: k.restore()
        if i>0:
            p=pop(t,SC[1][0]+.25)
            if p>0:
                with c.at(222,87,p): c.R(0,0,336,75,37,Y2,sh=6 if i in(1,2,3,5) else 0); c.T('VOS QUESTIONS',0,0,29,INK,'Bold','c',maxw=286)
    return f

# ---------------------------------------------------------------- final card
def mk23():
    def f(c,t):
        c.bg('#0a172e','#1a3060'); hx=[(649+66*math.cos(math.pi/6+i*math.pi/3-0),278+65*math.sin(math.pi/6+i*math.pi/3)) for i in range(6)]
        hx=[(705,245.5),(649,214),(593,245.5),(593,310),(649,341.5),(705,310)]; c.line(hx+[hx[0],hx[1]],WHITE,11.5)
        N=[(673,252),(625.5,267),(673,288.5),(625.5,304)]; c.line(N,WHITE,9.5); [c.circ(x,y,7.9,'#1aa2e8') for x,y in hx]; [c.circ(x,y,10.86,'#1aa2e8') for x,y in N]   # official logo v3: ten blue dots
        w=c.T('SCAI',761,277,100.5,WHITE,'Bold',tr=-.022); c.T('TECHS',1331,277,100.5,'#139fe1','Bold','r',tr=-.022)
        c.T('SCAITECHS Academy',960,428,53,'#cddcff','SemiBold','c',tr=0); c.R(960,482,200,5,2,'#189edf')
        c.T('Flavio Negri',960,567,76,WHITE,'Bold','c'); c.T('Director and Chief Architect, SCAITECHS LTD',960,643,41,'#cddcff','Medium','c'); c.T('info@scaitechs.com   ·   +44 (0)20 4577 0568',960,721,45,Y2,'Bold','c',tr=0)
        for i,s in enumerate(("Les présentatrices de cette vidéo sont des personnages générés par intelligence artificielle. Elles ne s’inspirent d’aucune personne réelle et n’ont aucun lien","avec une personne existante. Toute ressemblance serait fortuite. La voix est synthétique.","Contenu fourni à titre d’information générale uniquement. SCAITECHS LTD décline toute responsabilité en cas d’erreur dans ce contenu,","ainsi que pour toute utilisation qui en serait faite.")):
            c.T(s,960,868+i*37+(8 if i>1 else 0),23,'#a9b6d3','Medium','c',maxw=1740)
    return f
MK={3:mk3,7:mk7,10:mk10,12:mk12,15:mk15,17:mk17,23:mk23}
