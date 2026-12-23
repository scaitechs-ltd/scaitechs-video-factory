"""People First in IT: storyboards. python3 mk/people.py (from kit/)"""
import json,os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
H=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
from trap_dsl import *
def p(*n,gap=.3): return [f'p1s{i}' if j==0 else {'id':f'p1s{i}','gap':gap} for j,i in enumerate(n)]
def save(key,title,nxt,*sc,say=()):
    for s in sc: s.setdefault('hold',.4); s.setdefault('lead',.3)
    sc[0].pop('lead')
    json.dump(dict(title=title,theme='people',series=True,next=nxt,tag='Read the article',cta='Free to read on',by='SCAITECHS LTD',role='People First in IT: The Impact of AI',note='General information only',
      disc='General information only, not professional advice. Examples are invented unless a source is named. SCAITECHS LTD accepts no responsibility for errors in, or reliance on, this content.',
      scenes=[*sc,{'type':'end','say':list(say),'dur':6,'hold':.7}]),open(f'{H}/boards/{key}_reel.json','w'),ensure_ascii=False,indent=1)
if 1:
 INV='Invented example'
 save('L01','200 messages','Always Connected, Often Alone: What Modern IT Tools Changed at Work',
 S('flood','navy',p(1,2),note=INV,heads=[h(0,'200 messages today.','How many conversations?','how')],at=.0,at2='many',to=200,sec=1.5,hold=.7),
 S('phone','light',p(3,4),[h(.05,'A normal Tuesday','in IT support','tuesday'),h('two','Two calls,','camera off','camera')],title='Tuesday',note=INV,items=[r('Chats','message-circle','chats','main'),r('Tickets','clipboard-list','tickets','warn'),r('Alerts','bell','alerts','deep'),r('Two calls','monitor','two','good')]),
 S('quote','deep',p(5,6),[h(.05,'In the evening,','somebody asks','somebody'),h('she','She has to','think about it','think')],text='Who did you talk to today?',icon='house',at='who',cps=20,note=INV,fields=[fld('Messages','200','talk'),fld('Conversations','?','think')]),
 S('pair','navy',p(7,8),[h(.05,'Connected is not','the same as close','same'),h('person','200 messages,','and still lonely','still')],wide=1,note='Illustrative example',a=dict(label='You',icon='user'),b=dict(label='A colleague',icon='user',tone='good'),pills=[r('Online','circle-check','close','good',until='messages'),r('200 messages','message-circle','messages','warn')]),
 S('grid','teal',p(9),[h(.05,'About 1 in 16','adults in the UK','adult'),h('lonely','felt lonely','often or always','often')],cols=4,note='Source: ONS, June 2026',cells=[r('','user','sixteen','warn') if i==5 else r('','user',.4+i*.05,'white') for i in range(16)],pills=[r('April 2026, not only IT staff','chart-column','april','dark')]),
 S('compare','light',p(10,11),[h(.05,'Are the tools','to blame?','blame'),h('research','The research','points both ways','both')],a=dict(title='Can help',icon='circle-check',tone='good',points=[r('Online support groups',None,'points','good'),r('Texts, a little',None,'help','good')]),b=dict(title='Can hurt',icon='triangle-alert',tone='bad',points=[r('Trust is harder on a screen',None,'points+0.4','bad'),r('Remote work: weak link',None,'hurt','bad')]),note='Sources in the article',hold=1.3),
 S('pair','deep',p(12,13),[h(.05,'So start small.','This week:','week','good'),h('contact','Contact one','quiet colleague','quiet')],wide=1,close=330,at2='contact',a=dict(label='You',icon='user'),b=dict(label='A colleague',icon='user',tone='good'),says=[dict(side='a',text='How are you?',at='quiet'),dict(side='b',row=1,text='Good to hear you!',at='task')],pills=[r('No task attached','heart-handshake','attached','warn')],hold=.9),
 say=p(14,15))
 save('L03','Ask a person too','AI Answers First: What Happens When We Stop Asking Colleagues?',
 S('diagram','navy',p(1),[h(0,'When did you last ask','a colleague, not the AI?','colleague')],nodes=[n('y','You','user',1,2.3,0,type='round',w=210),n('a','AI','bot',0,.5,.15,type='round',w=210,tone='main'),n('c','A colleague','user',2,.5,.3,type='round',w=210,tone='good')],links=L('y-a','y-c'),events=[ev('a','good','last'),ev('y-c','off','colleague'),ev('c','dim','colleague')],hold=1.3),
 S('quote','light',p(2,3),[h(.05,'The AI answers','in seconds','seconds'),h('that','That is','a real gain','real','good')],text='Why does this query fail?',icon='user',at=.1,cps=30,note='Illustrative example',fields=[fld('Answer','In seconds','seconds','good'),fld('Interrupted','Nobody','nobody','good')]),
 S('compare','deep',p(4,5),[h(.05,'But a colleague','may know the history','history'),h('two','Two people','learn','learn','good')],note='Illustrative comparison',a=dict(title='AI tool',icon='bot',tone='main',points=[r('In seconds',None,.5,'good'),r('One person learns',None,'two')]),b=dict(title='Colleague',icon='user',tone='good',points=[r('May know the history',None,'history','good'),r('Two people learn',None,'learn','good'),r('A short talk',None,'talk','good')])),
 S('steps','navy',p(6,7),[h(.05,'Solved with AI.','Nobody was told.','nobody'),h('second','A second developer','lost 3 hours','three','bad')],note=INV,rows=[r('Monday: import error solved','bot','solved'),r('No word to the team','message-circle','told','bad'),r('Tuesday: 3 hours lost','clock','lost','bad',sub='On the same error')]),
 S('big','light',p(8,9),lines=[bg('The research','m',.05),bg('is mixed.','l','mixed','main'),bg('A link to loneliness,','m','linked'),bg('no proof of a cause.','m','proof')],note='Source: APA, June 2023'),
 S('grid','teal',p(10,11),[h(.05,'So use both:','tool and person','both')],cols=1,cells=[r('Ask the tool','bot','ask','warn'),r('Check the answer','search','check','warn'),r('Talk to a person','users','talk','warn')]),
 S('pair','deep',p(12),[h(.05,'This week, take one','AI answer to a colleague','answer'),h('ask','And ask:','What did I miss?','what')],wide=1,close=330,at2='colleague',a=dict(label='You',icon='user'),b=dict(label='A colleague',icon='user',tone='good'),says=[dict(side='a',text='What did I miss?',at='what'),dict(side='b',row=1,text='Let me show you.',at='miss+0.5')],hold=1.7),
 say=p(13,14))
 save('L12','Ten promises','Technology Should Make People More Human: Ten Promises for an IT Team',
 S('ten','navy',p(1,2),[h(0,'Ten promises.','Which one is the hardest?','which')],words=['A person answers','Check AI work','Say AI helped','Ask a colleague','A person for juniors','No blame','Talk, not type','Ask the team first','No secret watching','Respect time off'],step=.07,hi=[dict(n=i+1,at=f'which+{i*.17:.2f}',until=f'which+{i*.17+.3:.2f}') for i in range(10)],hold=.6),
 S('steps','light',p(3),[h(.05,'Three promises','about the work','work')],rows=[r('A person answers for every AI result','user','person'),r('We check AI work','search','check'),r('We say when AI helped','message-circle','say')]),
 S('grid','deep',p(4),[h(.05,'Four promises','about each other','other'),h('blame','No blame for','the first report','reports','good')],cells=[r('We ask a colleague','users','ask','warn'),r('Juniors get a person','graduation-cap','juniors','warn'),r('No blame for the first report','shield-check','blame','warn'),r('We talk, not type','phone','talk','warn')]),
 S('toggles','teal',p(5),[h(.05,'Three promises','about limits','limits')],rows=[r('Ask before a new tool','handshake','ask'),r('No secret watching','eye','nobody'),r('Respect time off','clock','time')]),
 S('big','navy',p(6),lines=[bg('Hard to keep,','s',.05),bg('in our opinion:','s','opinion'),bg('No blame','l','no','warn'),bg('Time off','l','time','warn')]),
 S('checklist','light',p(7,8),[h(.05,'This week, mark','the hardest one','hardest'),h('then','Then choose','two to keep','two','good')],rows=[r('Mark the hardest one','pencil','mark','good',sub='Each person, without a name'),r('Choose two to keep','handshake','choose','good'),r('Ask again in 4 weeks','calendar-check','ask','good',sub='Did we keep them?')]),
 say=p(9,10))
