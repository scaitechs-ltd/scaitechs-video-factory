"""People First in IT: spoken scripts -> ssml. Only facts of the article of the same topic."""
import os,re,sys
from xml.sax.saxutils import escape
VOICE,RATE='en-GB-OliviaNeural','-5%'
END='General information only, not professional advice.'
R={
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
