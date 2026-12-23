"""People First in IT: spoken scripts -> ssml. Only facts of the article of the same topic."""
import os,re,sys
from xml.sax.saxutils import escape
VOICE,RATE='en-GB-OliviaNeural','-5%'
END='General information only, not professional advice.'
R={
'L01':['200 messages today. How many conversations?',
 'Imagine a support analyst on a normal Tuesday. Chats, tickets, alerts, and two calls with the camera off.',
 'In the evening, somebody asks: who did you talk to today? She has to think about it.',
 'Connected is not the same as close. A person can have 200 messages, and still feel lonely.',
 'In the UK, about one adult in sixteen felt lonely often or always, in April 2026.',
 'Are the tools to blame? The research points both ways: they can help, and they can hurt.',
 'So start small. This week, contact one colleague who has been quiet, with no task attached.',
 END+' The article, with places to find help, is on the SCAITECHS website.'],
'L03':['When did you last ask a colleague, not the AI?',
 'The AI answers in seconds, and nobody is interrupted. That is a real gain.',
 'But a colleague may know the history of your system. Two people learn, and you have a short talk.',
 'In an invented example, one developer solved an import error with AI, and told nobody. The next day, a second developer lost three hours on the same error.',
 'The research is mixed. In a 2023 paper, frequent AI use was linked to loneliness, but that is not proof of a cause.',
 'So use both. Ask the tool, check the answer, then talk to a person.',
 'This week, take one AI answer to a colleague, and ask: what did I miss?',
 END+' The article, with places to find help, is on the SCAITECHS website.'],
'L12':['Ten promises. Which one is the hardest?',
 'About the work: a person answers for every AI result, we check it, and we say when AI helped.',
 'About each other: we ask before we struggle alone, juniors get a person, we do not blame the first person who reports a mistake, and we talk when it is difficult.',
 'About limits: we ask the team before a new tool arrives, nobody is watched in secret, and time off is respected.',
 'In our opinion, two are especially hard: no blame, and time off.',
 'This week, let each person mark the hardest one, without a name. Then choose two to keep, and ask again in four weeks.',
 END+' The full list is on the SCAITECHS website.'],
}
def ssml(ps):
    x='\n<break time="350ms"/>'.join(f'<p><prosody rate="{RATE}">{escape(p).replace("SCAITECHS",chr(60)+"sub alias="+chr(34)+"Sky Tecks"+chr(34)+chr(62)+"SCAITECHS</sub>")}</prosody></p>' for p in ps)
    return f'<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xmlns:mstts="http://www.w3.org/2001/mstts" xml:lang="en-GB">\n<voice name="{VOICE}"><mstts:silence type="Leading-exact" value="400ms"/>\n{x}\n<break time="600ms"/></voice>\n</speak>\n'
if __name__=='__main__':
    B='/home/claude/reels'
    for k,ps in R.items():
        d=f'{B}/work/f/episodes/{k}/v4/ssml'; os.makedirs(d,exist_ok=True); s=ssml(ps)
        open(f'{d}/{k}_part1.ssml','w').write(s); open(f'{B}/branch/ssml/{k}.ssml','w').write(s)
        open(f'{B}/{k}/script.txt','w').write('\n\n'.join(ps)+'\n'); print(k,len(' '.join(ps).split()),'words',len(s),'characters')
