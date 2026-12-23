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
      scenes=[*sc,{'type':'end','say':list(say),'dur':6,'hold':1.2}]),open(f'{H}/boards/{key}_reel.json','w'),ensure_ascii=False,indent=1)
if 1:
 save('L12','Ten promises','Technology Should Make People More Human: Ten Promises for an IT Team',
 S('ten','navy',p(1,2),[h(0,'Ten promises.','Which one is the hardest?','which')],words=['A person answers','Check AI work','Say AI helped','Ask a colleague','A person for juniors','No blame','Talk, not type','Ask the team first','No secret watching','Respect time off'],step=.07,hi=[dict(n=i+1,at=f'which+{i*.17:.2f}',until=f'which+{i*.17+.3:.2f}') for i in range(10)],hold=.6),
 S('steps','light',p(3),[h(.05,'Three promises','about the work','work')],rows=[r('A person answers for every AI result','user','person'),r('We check AI work','search','check'),r('We say when AI helped','message-circle','say')]),
 S('grid','deep',p(4),[h(.05,'Four promises','about each other','other'),h('blame','No blame for','the first report','reports','good')],cells=[r('We ask a colleague','users','ask','warn'),r('Juniors get a person','graduation-cap','juniors','warn'),r('No blame for the first report','shield-check','blame','warn'),r('We talk, not type','phone','talk','warn')]),
 S('toggles','teal',p(5),[h(.05,'Three promises','about limits','limits')],rows=[r('Ask before a new tool','handshake','ask'),r('No secret watching','eye','nobody'),r('Respect time off','clock','time')]),
 S('big','navy',p(6),lines=[bg('Hard to keep,','m',.05),bg('in our opinion:','m','opinion'),bg('No blame','l','no','warn'),bg('Time off','l','time','warn')]),
 S('checklist','light',p(7,8),[h(.05,'This week, mark','the hardest one','hardest'),h('then','Then choose','two to keep','two','good')],rows=[r('Mark the hardest one','pencil','mark','good',sub='Each person, without a name'),r('Choose two to keep','handshake','choose','good'),r('Ask again in 4 weeks','calendar-check','ask','good',sub='Did we keep them?')]),
 say=p(9,10))
