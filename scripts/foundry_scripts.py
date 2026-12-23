"""Palantir Foundry and AI in IT: spoken scripts -> ssml. Only facts of the article of the same topic."""
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from people_scripts import ssml,END
R={
'K01':['Everybody says Palantir. Who can explain it in 40 seconds?',
 'Palantir Foundry is a data and application platform. The vendor says that it joins data from many systems, and gives it a shared meaning.',
 'An invented example: one pump. One system knows the jobs, one knows the temperature, and a spreadsheet knows the spare parts.',
 'The planner sees all three on one screen, and approves the work.',
 'It is not a maintenance system, and it is not magic. People still write the rules.',
 'For one report, a simpler tool may be enough. For a large platform, compare at least two suppliers.',
 'And before you sign, ask about cost, skills and exit.',
 END+' The full article is on the SCAITECHS website.'],
'K05':['The AI answer sounds perfect. So why is it wrong?',
 'An invented example. A manager asks: how many open jobs does this pump have? The AI says: none.',
 'But last night, only half of the work orders arrived. Nobody saw it.',
 'Three things help. A pipeline moves the data, a check tests it, and lineage shows where it came from.',
 'The vendor says that Palantir Foundry has all three. The ideas also exist in other tools.',
 'Could wrong data send a person to the wrong pump? Stop the load. Is only a phone number missing? A warning may be enough.',
 'And give every alarm to one person. A tool runs the rule, but people own it.',
 END+' The full article is on the SCAITECHS website.'],
'K06':['Would you let another system write into your Maximo tables?',
 'An invented example. A team wrote a job status straight into the database. The test looked good. But the history had no entry, and the closing checks did not run.',
 'There are four ways to connect Maximo and Palantir Foundry: files, a database link, an API, and events.',
 'Start with reading only. To write back, use the front door, the API, where the rules and the rights of the application apply.',
 'Give every record one master. In our example, the job status belongs to Maximo.',
 'And ask each supplier about licences. Writing back may need more of them.',
 END+' The full article is on the SCAITECHS website.'],
}
if __name__=='__main__':
    B='/home/claude/reels'
    for k,ps in R.items():
        d=f'{B}/work/f/episodes/{k}/v4/ssml'; os.makedirs(d,exist_ok=True); os.makedirs(f'{B}/{k}',exist_ok=True); s=ssml(ps)
        open(f'{d}/{k}_part1.ssml','w').write(s); open(f'{B}/branch/ssml/{k}.ssml','w').write(s)
        open(f'{B}/{k}/script.txt','w').write('\n\n'.join(ps)+'\n'); print(k,len(' '.join(ps).split()),'words',len(s),'characters')
