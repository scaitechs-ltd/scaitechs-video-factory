from c327_lib import *
A=dict(skin='#e8b48c',hair='#5b3a24',style='bob',top='#20B79F'); B=dict(skin='#8d5a3b',hair='#1d1512',style='short',top='#6A48C9',glasses=True)
C_=dict(skin='#c98d63',hair='#2b1c16',style='curly',top='#E0A100'); D=dict(skin='#f0c7a4',hair='#b8b4ae',style='short',top='#0F6CBD'); F=dict(skin='#a9714b',hair='#241812',style='bun',top='#B3261E'); G=dict(skin='#e2ab84',hair='#7a4a2a',style='bald',top='#0E6B45',glasses=True)
def arm(p): return {**p,'arm':True}
def s_(who,text,at,tone=None): return dict(who=who,text=text,at=at,**({'tone':tone} if tone else {}))
def pr(text,icon,at,tone=None): return R(text,icon,at,tone)
def put(name,typ,n,people,says,props=(),moods=(),pills=None,heads=None):
    f=f'{K}/boards/{name}.json'; d=json.load(open(f)); i=[j for j,s in enumerate(d['scenes']) if s['type']==typ][n]; o=d['scenes'][i]
    t=dict(type='talk',say=o['say'],people=people,says=says,bg=o['bg'],heads=hd(heads) if heads else o['heads'])
    if props: t['props']=list(props)
    if moods: t['moods']=[dict(who=w,mood=m,at=a) for w,m,a in moods]
    if pills or o.get('pills'): t['pills']=pills or o['pills']
    for k in('part','hold'):
        if k in o: t[k]=o[k]
    d['scenes'][i]=t; json.dump(d,open(f,'w'),ensure_ascii=False,indent=0)
put('nw_327_reel','diagram',0,[arm(A)],[s_(0,'I used my own account','own'),s_(0,'I can read this channel','private','warn'),s_(0,'Oh no. Everybody?','everybody','bad')],[pr('Her account','key','account'),pr('Private channel','lock','private','warn'),pr('Read for all','users','everybody','bad')],[(0,'happy',.1),(0,'sad','everybody')])
put('nw_327_short','checklist',0,[arm(C_),D],[s_(0,'Can we start the pilot?',.2),s_(1,'Speak with us first','officer','good'),s_(1,'Read, stored, logged?','stored','warn')])
put('nw_328_reel','steps',0,[arm(F),B],[s_(0,'We decided it!','decide'),s_(1,'One sentence, please','one','warn'),s_(0,'With a link. Done!','link','good')],[],[(0,'happy','link')])
put('nw_328_short','checklist',0,[arm(D)],[s_(0,'Let me read it first',.2),s_(0,'Everybody can see it!','whole','bad'),s_(0,'Names out','names','good')],[pr('Whole project','users','whole','bad'),pr('Names out','user','names','good'),pr('Details out','lock','private','good')],[(0,'sad','whole'),(0,'happy','names')])
put('nw_329_reel','checklist',0,[arm(B)],[s_(0,'Not yet!',.15),s_(0,'One is missing','missing','bad'),s_(0,'And one came twice','twice','bad')],[pr('Missing: 1','search','missing','bad'),pr('Twice: 1','files','twice','bad'),pr('Total: perfect','check','perfect','good')],[(0,'sad','missing')])
put('nw_329_short','toggles',0,[F],[s_(0,'Switch them off first',.2),s_(0,'Not on a Saturday!','thousands','bad')],[pr('Alerts: off','bell','off','good'),pr('1,000s of emails','mail','emails','bad')],[(0,'cross','thousands')])
put('nw_330_reel','lanes',0,[arm(A),G],[s_(0,'I own the state','state','good'),s_(1,'I own the build data','build','good')],[],[(0,'happy','state'),(1,'happy','build')])
put('nw_330_short','quote',0,[C_,arm(D)],[s_(0,"People aren't ready",'only'),s_(1,'Then train them for a day','training','good')],[pr('Costs less','trending-down','costs','good')])
put('nw_331_reel','checklist',0,[D,arm(F)],[s_(0,'We gave the scores','gave'),s_(1,'Nobody asked me!','nobody','bad')],[],[(0,'happy','gave'),(1,'cross','nobody')],pills=[INV])
put('nw_331_short','buckets',0,[arm(B),A],[s_(0,'I need it every day','needs','good'),s_(1,'I click a few times','clicks','warn')],[])
put('nw_332_reel','grid',0,[G],[s_(0,'Is our tool too small?',.2),s_(0,'We do it by hand','hand','warn'),s_(0,'Who changed this?','knows','bad')],[pr('Copied','files','copy','bad'),pr('By hand','pencil','report','bad'),pr('By email','mail','approvals','bad'),pr('No history','clock','changed','bad')],[(0,'sad','hand')])
put('nw_332_short','phone',0,[arm(D),A],[s_(0,'Report a fault, please','report'),s_(1,'Found it again!','find','good'),s_(1,'Next, they repair it','happens','good')],[pr('Under 5 minutes?','timer','five','warn')],[(1,'happy','find')])
put('nw_333_reel','pages',0,[arm(C_),B],[s_(0,'Is this ticket done?',.2),s_(1,'Write it down first','write','good')],[pr('One meaning','check','everybody','good')])
put('nw_333_short','phone',0,[arm(A),D],[s_(0,'We will close this soon','polite','warn'),s_(1,'I still need it!','answer','good')],[],[(1,'happy','answer')])
put('nw_334_reel','grid',0,[F],[s_(0,'Now box twelve',.2),s_(0,'Every plate is broken!','broken','bad'),s_(0,'I only counted them','counted')],[pr('40 boxes','box',.5),pr('Broken plates','x','broken','bad'),pr('Not opened','eye','inside','warn')],[(0,'happy',.1),(0,'sad','broken')])
put('nw_334_short','counter',0,[arm(C_)],[s_(0,'300 wrong dates!','hundred','bad'),s_(0,"I'll fix them by hand",'correct','warn')],[pr('300 wrong','calendar','wrong','bad'),pr('Fixed by hand','hammer','directly','warn')],[(0,'sad','hundred'),(0,'happy','correct')])
put('nw_335_reel','compare',0,[arm(D)],[s_(0,'Is the house safe?',.15),s_(0,'Or is it broken?','broken','bad'),s_(0,'Press the button!','press','good')],[pr('Silent alarm','bell',.6,'warn'),pr('Test button','target','button','good')],[(0,'sad','broken'),(0,'happy','press')])
put('nw_335_short','grid',0,[C_,arm(G)],[s_(0,'No licence fee!','fee','good'),s_(1,'Your licences still count','apply','warn'),s_(1,'So ask me first','ask','good')],[pr('May write to source','pencil','write','bad')],[(0,'happy','fee')])
put('nw_336_reel','steps',0,[arm(B)],[s_(0,'Force a failover!',.15),s_(0,'Was it saved twice?','trap','bad'),s_(0,'No. One number.','stop','good')],[pr('Under load','gauge','load','warn'),pr('Unique number','key','unique','good')],[(0,'happy','stop')])
put('nw_336_short','pages',0,[A,arm(D)],[s_(0,'Night one: steps missing','missing','bad'),s_(1,'Night two: the list works','works','good')],[],[(0,'sad','missing'),(1,'happy','works')])
put('nw_337_reel','checklist',0,[arm(C_),F],[s_(0,'400 tests, all green!',.2,'good'),s_(1,'My discount is wrong','wrong','bad')],[],[(0,'happy',.1),(1,'cross','wrong'),(0,'sad','miss')])
put('nw_337_short','checklist',0,[arm(C_),G],[s_(1,'I define these tests','competent','good'),s_(0,'Which tool? Which data?','tool'),s_(1,'Never personal data','personal','bad')],[],[(1,'cross','personal')])
put('nw_338_reel','steps',0,[arm(A)],[s_(0,'No tests yet, please',.15,'warn'),s_(0,'What is still open?','list'),s_(0,'Now stop and wait','stop','good')],[pr('Questions first','message-circle-question-mark','questions','good'),pr('A list from AI','cpu','settle'),pr('AI waits','hourglass','wait','warn')])
put('nw_338_short','toggles',0,[arm(B)],[s_(0,'It is no guarantee','guarantee','bad'),s_(0,'We have not run it',"haven't",'warn'),s_(0,'Try an invented rule','try','good')],[pr('It may ignore you','cpu','ignore','bad'),pr('Your own trial','play','first','good')])
put('nw_339_reel','lanes',0,[arm(D),A],[s_(0,'Every line ran!','ran','good'),s_(1,'But who looked at it?','anybody','bad')],[],[(0,'happy','ran'),(1,'cross','anybody'),(0,'sad','result')])
put('nw_339_short','lanes',0,[arm(B),F],[s_(1,'I am the reviewer','reviewer','good'),s_(0,'I asked for the tests','asked'),s_(1,'AI is not a person',"can't",'bad')],[pr('AI adds ideas','cpu','ideas','warn')])
import glob
for i in range(327,340):
    for q in('reel','short'):
        f=f'{K}/boards/nw_{i}_{q}.json'; d=json.load(open(f))
        for s in d['scenes']:
            if s['type']=='talk' and s['bg']=='teal':
                for o in s['says']+s.get('props',[]):
                    if o.get('tone')=='good': del o['tone']
            if s['type']=='talk':
                for o in s['says']:
                    if o['text']=='No. One number.': o['text']='One number, one order'
        json.dump(d,open(f,'w'),ensure_ascii=False,indent=0)
