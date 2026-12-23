"""AI in IT, Made Simple: spoken scripts -> ssml. Only facts of the article of the same topic."""
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from people_scripts import ssml,END
Z=END+' The full article is on the SCAITECHS website.'
R={
'J01':['The name AI is 70 years old. But what does it mean?',
 'AI is software that works out its answer from patterns, not only from rules that a person wrote.',
 'Think of junk email. With a rule, a person writes: stop the word prize. With a pattern, the software learns from many examples.',
 'A database query with a filter is not AI. A chat tool that writes text is.',
 'It predicts the next piece of text. So it can write well, and still be wrong.',
 'Ask about any tool: did a person write every rule, or did it learn from examples?',Z],
'J02':['A chatbot gave a wrong answer. Who had to pay?',
 'The airline did. A tribunal in Canada said so, in 2024.',
 'So ask one question about every AI tool: does it talk, does it help, or does it act?',
 'An invented example: a noisy pump. A chatbot lists common causes. An assistant drafts a work order, and you correct it. An agent creates the order, and books a date.',
 'The more it can do, the further a mistake can travel.',
 'Before you connect it, ask: what can it read, what can it change, who approves, and how do we stop it?',Z],
'J03':['Write an email about maintenance. What is wrong with this prompt?',
 'The AI must guess the day, the system and the reader. It may even invent a reason.',
 'A good prompt has five parts: the task, the context, the material, the format, and a check of what the AI is not sure about.',
 'Better: write a short notice for office staff, in 80 words. Reports are closed on Saturday, from 8 to 11.',
 'Never paste real names, passwords or client data into an open tool.',
 'And the first answer is a draft. Check it before you use it.',Z],
'J04':['Two orders cost 300 pounds. Why does the AI say 500?',
 'An invented example. The AI wrote a query, and it ran without an error. But two people worked on one order, so its cost was counted twice.',
 'AI chat tools predict which words usually follow. They can be wrong, and still sound completely sure.',
 'Watch for four mistakes: false references, old knowledge, wrong sums, and SQL that runs but is wrong.',
 'Do not ask: are you sure? The same tool answers again. Open the source, repeat the sum, or test the query with five rows.',
 'The bigger the possible damage, the stronger the check.',Z],
}
if __name__=='__main__':
    B='/home/claude/reels'
    for k,ps in R.items():
        d=f'{B}/work/f/episodes/{k}/v4/ssml'; os.makedirs(d,exist_ok=True); os.makedirs(f'{B}/{k}',exist_ok=True); s=ssml(ps)
        open(f'{d}/{k}_part1.ssml','w').write(s); open(f'{B}/branch/ssml/{k}.ssml','w').write(s)
        open(f'{B}/{k}/script.txt','w').write('\n\n'.join(ps)+'\n'); print(k,len(' '.join(ps).split()),'words',len(s),'characters')
