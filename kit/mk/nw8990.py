import json,os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from trap_dsl import *
H=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def W(k,t,nxt,sc): json.dump(dict(title=t,theme='maximo',next=nxt,scenes=sc),open(f'{H}/boards/{k}.json','w'),ensure_ascii=False,indent=1)
E=S('end',dur=5)
N='When the Licence Draws the Diagram: Four Odd Shapes and What They Cost'
V=S('validate',say=['p6s27','p6s28'],rows=[r('Invented team and prices','lightbulb',.2),r('Read your own agreement','book-open','agreement'),r('Vendor answer in writing','mail','writing')])
W('nw_89_reel','Eight cores or 128',N,[
 S('versus',say=['p5s3'],a=side('Database needs','8 cores','good','database'),b=side('Vendor may count','128','bad'),ask='Which one?',ask_at='cores',hold=.7),
 S('diagram','navy',['p5s4','p5s5'],[h(.1,'One database','on a shared cluster','cluster'),h('Four','4 hosts,','32 cores each','thirty-two'),h('hundred','128 cores','in the cluster','total','bad')],
  nodes=[n('d','8 cores','database',1,0,'virtual',type='db'),n('a','32 cores','server',.5,1.25,'cluster'),n('b','32 cores','server',1.5,1.25,'organisation'),n('c','32 cores','server',.5,2.4,'already'),n('e','32 cores','server',1.5,2.4,'has')],
  links=L('d-a','d-b','a-c','b-e'),events=[ev('d','good','Four'),ev('a','bad','hundred'),ev('b','bad','hundred+0.3'),ev('c','bad','hundred+0.6'),ev('e','bad','hundred+0.9')]),
 S('big',say=['p5s6'],media='cluster',lines=[bg('What would','m',.1),bg('the vendor','l','vendor-0.3','warn'),bg('count?','l','count')],hold=.5),
 S('columns','light',['p5s7','p5s8','p5s9'],[h(.1,'Perhaps','only 8 cores','eight','good'),h('Perhaps#2','Perhaps the','whole host','host'),h('Or','Or every host it','could move to','move','bad')],
  cols=[dict(label='Database',value=8,tone='good',at='eight'),dict(label='One host',value=32,tone='warn',at='host'),dict(label='Cluster',value=128,tone='bad',at='every')],pills=[r('Cores counted','cpu',.4,'main')]),
 S('table','deep',['p5s10'],[h(.1,'£1,000 a core,','an invented price','core'),h('£8,000','£8,000 a year','or £128,000?','£128,000','bad')],head=['Vendor counts','A year'],widths=[.56,.44],
  rows=[['8 cores','£8,000'],['32 cores','£32,000'],['128 cores','£128,000']],marks=[dict(r=0,tone='good',at='£8,000'),dict(r=1,tone='warn',at='£32,000'),dict(r=2,tone='bad',at='£128,000')]),
 S('steps','teal',['p5s15','p5s26','p5s28'],[h(.1,'One written answer','decides','decides'),h('Send','Ask with','a drawing','drawing'),h('Then','Plan for the','worst answer','worst')],
  rows=[r('Ask the vendor in writing','mail','written'),r('Send a drawing','map','drawing'),r('Price the worst answer','calculator' if 0 else 'scale','worst')]),
 V,E])
W('nw_89_short','Four odd shapes on the whiteboard',N,[
 S('quote','alarm',['p2s7','p2s8'],[h(.05,'Finance was told:','"no extra licence"','no'),h('It','Nobody mentioned','the typing','typing','bad')],text='No extra licence.',icon='file-text',at=.3,cps=16,fields=[fld('Licence','None extra','licence','good'),fld('Typing by hand','?','typing','bad')]),
 T('4','odd shapes',None,'What each one costs','clipboard-list','lock','file-text','database'),
 S('grid','navy',['p1s1','p1s12','p1s13','p1s14','p1s15'],[h(.1,'One whiteboard,','one new system','system'),h('person','Four shapes','look odd','clipboard'),h('file','Each one hides','a licence question','night')],late=True,
  cells=[r('A clipboard','clipboard-list','clipboard','warn'),r('A closed door','lock','door','warn'),r('A file that waits','file-text','file','warn'),r('A lonely database','database','database','warn')],pills=[r('An invented team','users','invented','white',until='person')]),
 S('compare','light',['p2s2','p2s3','p2s4','p2s5'],[h(.1,'The clipboard:','no signal on site','signal'),h('There','One tool works','with no signal','works'),h('module','They own a module,','but it needs signal','needs'),h('So','So they write','and type it later','type','bad')],part=1,
  a=dict(title='Specialist tool',icon='tablet',tone='deep',at=.3,points=[r(None or 'Works with no signal',None,'works','good'),r('Must be bought',None,'bought','bad')]),
  b=dict(title='Own module',icon='package',tone='deep',at=.7,points=[r('Already owned',None,'owns','good'),r('Needs a connection',None,'connection','bad')]),
  pills=[r('40 inspectors','users',.4,'main',until='So'),r('Paper first, typing later','pencil','paper','bad')]),
 S('bars','deep',['p2s9','p2s10','p2s12','p2s14','p2s15'],[h(.1,'The tool costs','£440,000','£440,000'),h('module','The "free" module:','£240,000','£240,000','good'),h('Now','Now add','the typing','typing'),h('So','The free module costs','£510,000','£510,000','bad')],part=1,
  rows=[dict(label='Specialist tool',value=440000,text='£440,000',tone='main',at='£440,000'),dict(label='Module',value=240000,text='£240,000',tone='good',at='£240,000'),dict(label='Typing',value=270000,text='£270,000',tone='warn',at='£270,000'),dict(label='Module + typing',value=510000,text='£510,000',tone='bad',at='£510,000')],
  pills=[r('Over five years','calendar',.4,'main')]),
 S('big',say=['p2s24'],media='factory',part=1,lines=[bg('Measure it.','l',.1,'warn'),bg('5 inspectors, a watch,','m','inspectors'),bg('one normal week,','m','normal'),bg('one busy one.','m','busy')]),
 S('counter','navy',['p3s1','p3s4'],[h(.1,'The closed door:','300 readers','hundred'),h('want','They only want','to read something','read'),h('Give','An account each','at £240 a year','£240'),h('bill','£72,000','just to read','£72,000','bad')],part=2,
  **{'from':0},to=72000,prefix='£',at='Give',at2='£72,000',label='a year for 300 accounts',tone='warn',pills=[r('300 people, reading only','eye','hundred','white')]),
 S('columns','light',['p3s9','p3s10'],[h(.1,'Weekly reader:','£5 a visit','visit','good'),h('person#2','Twice a year:','£120 a visit','visit#2','bad')],part=2,
  cols=[dict(label='Every week',value=5,text='£5',tone='good',at='costs'),dict(label='Twice a year',value=120,text='£120',tone='bad',at='costs#2')],pills=[r('Same £240 account','user','forty-eight','main')]),
 S('steps','teal',['p3s25'],[h(.1,'Before you move','anybody, ask','vendor'),h('before','Ask first,','move people later','move')],part=2,
  rows=[r('Contract owner asks','user',.4),r('Vendor answers in writing','mail','writing'),r('Then move the readers','users','move')]),
 S('diagram','navy',['p4s3','p4s16'],[h(.1,'The arrow:','a portal for 500','hundred'),h('Each','Each request sends','4 messages','three')],part=3,
  nodes=[n('u','500 people','users',1,0,'hundred',w=420),n('p','Portal','monitor',1,1.2,.3,w=420),n('m','Maintenance system','wrench',1,2.4,'requests',w=420)],links=L('u-p','p-m'),events=[ev('p-m','good','itself'),ev('m','good','status')],
  pills=[r('1 request + 3 status changes','mail','three','warn')]),
 S('table','light',['p4s18','p4s19'],[h(.1,'If records count:','£48,000 a year','£48,000' if 0 else 'each'),h('Send','Send only two','and halve the bill','final','good')],part=3,head=['Messages sent','A year'],widths=[.56,.44],
  rows=[['All four','£48,000'],['First and last','£24,000']],marks=[dict(r=0,tone='bad',at='each'),dict(r=1,tone='good',at='final')],pills=[r('Invented: 50p a record','mail','fifty','main')]),
 S('bars','deep',['p4s21','p4s22','p4s23','p4s25'],[h(.1,'But two messages','keep people informed','happening'),h('Suppose','They save 600 calls','every month','month'),h('So','Cutting them','costs more','expensive','bad')],part=3,
  rows=[dict(label='Two messages',value=24000,text='£24,000',tone='good',at='messages'),dict(label='Phone calls instead',value=28800,text='£28,800',tone='bad',at='calls')],pills=[r('£4 a call','phone','call,' if 0 else 'at','white'),]),
 S('compare','light',['p5s11','p5s12','p5s13','p5s15'],[h(.1,'The lonely database:','£50,000 a year','£50,000'),h('whole','On a shared cluster,','all cores may count','counts'),h('only','Or only','eight cores count','eight'),h('One','One written answer','decides','decides','good')],part=4,
  a=dict(title='All cores count',icon='boxes',tone='deep',at=.3,points=[r('Two servers save',None,'save','good'),r('£78,000 a year',None,'£78,000','good')]),
  b=dict(title='Only 8 count',icon='cpu',tone='deep',at=.7,points=[r('Two servers waste',None,'waste','bad'),r('£42,000 a year',None,'£42,000','bad')]),
  pills=[r('Two servers of its own','server','separate','main',until='One'),r('Ask the vendor in writing','mail','written','good')]),
 S('big','teal',['p6s24','p6s25'],lines=[bg('Give the licence','m',.1),bg('a chair.','l','chair','warn'),bg('Not the pen.','l','pen',mark='pen+0.4')],hold=.7),
 V,E])
N='The Licence Letter, Told Backwards: Evidence, Dates and One Good Page'
V=S('validate',say=['p6s26','p6s27'],rows=[r('Invented company and prices','lightbulb',.2),r('Ask your own colleagues','users','legal'),r('Vendor answer in writing','mail','writing')])
W('nw_90_reel','The servers that came back',N,[
 S('versus',say=['p1s1'],a=side('Old server','Off','dim' if 0 else 'deep','server'),b=side('Price on the list','£5,000','bad'),ask='Two years later',ask_at='switched',hold=.2),
 S('counter','navy',['p1s5','p1s8'],[h(.1,'This morning,','it is back','back','bad'),h('brought','With eleven','old friends','friends','bad')],**{'from':0},to=12,at='brought',at2='friends',label='old servers on the list',tone='bad',pills=[r('All switched off','server','server','white')],hold=.5),
 S('tank','light',['p2s1','p2s5','p2s6','p2s7','p2s8','p2s9'],[h(.1,'A letter arrives:','what do you run?','vendor'),h('Forty-four','44 production,','4 test servers','Four'),h('twelve','Plus 12 that','are switched off','off','bad'),h('company','60 on the list,','48 bought','forty-eight','bad')],
  label='Servers on the list',icon='server',levels=[dict(at='Forty-four',level=.62,tone='good'),dict(at='Four',level=.68,tone='good'),dict(at='twelve',level=.85,tone='bad')],line=dict(level=.68,text='48 bought',at='bought')),
 S('big',say=['p2s14','p2s15'],media='cluster',lines=[bg('12 servers','m','Twelve'),bg('at £5,000 each','m','£5,000'),bg('£60,000','xl','£60,000','warn'),bg('nobody can find them','m','machines')]),
 S('checklist','teal',['p2s28'],[h(.1,'Close a server','properly','closed'),h('machine','Switched off','is not closed','deleted'),h('ticket','Keep the ticket','in the folder','folder','good')],
  rows=[r('Software removed','package','removed','good'),r('Machine deleted','trash-2','deleted','good'),r('Ticket in the folder','archive','folder','good')],pills=[r('Your contract decides','file-text','closed','white')]),
 V,E])
W('nw_90_short','Four steps before the licence letter',N,[
 S('versus',say=['p3s6','p3s7'],a=side('Right size','£96,000','good','users'),b=side('Renewed at','£126,000','bad'),ask='Notice missed',ask_at='week'),
 T('4','steps to be ready',None,'For the licence letter','calendar','scale','file-text','mail'),
 S('counter','navy',['p3s8','p3s9'],[h(.1,'The right size was','£96,000','£96,000'),h('£30,000','£30,000','for being late','late','bad')],part=1,**{'from':0},to=30000,prefix='£',at='right',at2='£30,000+0.6',label='paid for being late',tone='bad',pills=[r('Invented example','lightbulb',.5,'white')]),
 S('steps','light',['p3s24','p3s25','p3s26','p3s27','p3s29'],[h(.1,'Step 1: book','four meetings','meetings'),h('Twelve','12 months before:','do we need it?','need'),h('Nine','9 months: does','another way work?','work'),h('Six','6 months:','the big decision','smaller'),h('three','3 months:','sign and prepare','sign','good')],part=1,
  rows=[r('12 months: still needed?','message-circle-question-mark','Twelve+0.5'),r('9 months: test another way','search','Nine+0.5'),r('6 months: stay, shrink or go','git-branch','Six+0.5'),r('3 months: sign, prepare','pencil','three+0.5')]),
 S('table','deep',['p4s3','p4s8','p4s9'],[h(.1,'Step 2: check','what "free" costs','free'),h('£10,000','£10,000','to set up','set'),h('£15,000','Then £15,000','every year','year'),h('Over','Free costs','£85,000','£85,000','bad')],part=2,
  head=['The free tool','Cost'],widths=[.6,.4],rows=[['Set up','£10,000'],['Every year','£15,000'],['Five years','£85,000']],marks=[dict(r=0,tone='warn',at='£10,000'),dict(r=1,tone='warn',at='£15,000'),dict(r=2,tone='bad',at='£85,000')],pills=[r('Servers and your own time','clock','servers','white')]),
 S('bars','light',['p4s10','p4s11','p4s12','p4s13','p4s15'],[h(.1,'The paid service:','£12,500 to set up','set'),h('Then','£1,500 a user','over five years','user'),h('So','With 20 users:','half the price','half','good'),h('They','They meet at','about 48 users','forty-eight')],part=2,
  rows=[dict(label='Free tool',value=85000,text='£85,000',tone='bad',at=.4),dict(label='Paid, set-up only',value=12500,text='£12,500',tone='main',at='£12,500'),dict(label='Paid, 20 users',value=42500,text='£42,500',tone='good',at='£42,500')],pills=[r('Over five years','calendar','five','main',until='They'),r('About 48 users: equal','scale','forty-eight','warn')]),
 S('pages','navy',['p5s5','p5s6'],[h(.1,'Step 3: write','one page','page'),h('We','We call it a','licence note','note')],part=3,n=1,at=.3,tone='main',stamp=st('Licence note','note','good','file-text'),pills=[r('Kept with the design','map','design','white')]),
 S('checklist','light',['p5s7','p5s8','p5s9','p5s10','p5s11'],[h(.1,'What does the','contract count?','count'),h('Where','Where is our','right to use it?','right'),h('cost','What does it','cost if it grows?','grows'),h('Why','Why this one, and','how do we leave?','leave'),h("don't",'What is still','unknown?','know')],part=3,
  rows=[r('What we count','list-checks','count','good'),r('Our right to use it','key','right','good'),r('Cost over five years','chart-column','cost','good'),r('Why, and the way out','route','leave','good'),r('What we do not know','message-circle-question-mark','know','good')]),
 S('tank','deep',['p5s15','p5s16','p5s18'],[h(.1,'The last line','is the best','last'),h('trigger','A number opens','the decision again','opens'),h('Look','Look again','before 48 users','forty-eight')],part=3,
  label='Users of the tool',icon='users',levels=[dict(at=.4,level=.33,tone='good'),dict(at='Look',level=.68,tone='warn')],line=dict(level=.8,text='48 users',at='number'),pills=[r('The trigger','bell','trigger','warn')]),
 S('quote','purple',['p2s1','p2s2'],[h(.1,'Step 4: read','the letter calmly','vendor'),h('compare','Used, against','what you bought','bought')],part=4,text='Please show us what you run.',icon='mail',at=.5,cps=14,fields=[fld('You run','?','run','deep'),fld('You bought','?','bought','deep')]),
 S('big',say=['p2s33','p2s34'],part=4,media='cluster',lines=[bg('The worst thing?','m',.1),bg('Speed.','xl','speed','warn'),bg('Script run, result sent','m','script'),bg('before lunch.','m','lunch')]),
 S('lanes','navy',['p2s35','p2s37','p2s38'],[h(.1,'First, is the','letter real?','real'),h('Then','Say it arrived,','with no figures','figures'),h('Choose','One person','speaks for you','speak','good')],part=4,
  rows=[dict(label='A contact you know',chip='Is it real?',icon='phone',tone='warn',at='contact'),dict(label='The vendor',chip='Received',icon='mail',tone='main',at='received'),dict(label='One person',chip='Speaks for you',icon='user',tone='good',at='Choose')]),
 S('big','teal',['p6s5'],lines=[bg('When the letter comes,','m','letter-0.5'),bg('it is just another','m','just'),bg('Thursday.','xl','Thursday','warn')],hold=.8),
 V,E])
