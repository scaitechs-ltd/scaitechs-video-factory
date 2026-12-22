exec(open('/home/claude/w/res/pairs.py').read().split('a,b=')[0])
seen={}
for n in names:
    F=dict(x.split(' | ',1) for x in rd(f'/home/claude/w/shorts/fr/{n}.txt'))
    for x in rd(f'/home/claude/w/shorts/en/{n}.txt'):
        i,t=x.split(' | ',1); seen.setdefault((i[0],t,F.get(i,'MISSING')),[]).append(f'{n}:{i}')
out=[]; last=None
for k,((ty,en,fr),refs) in enumerate(seen.items()):
    n=refs[0].split(':')[0]
    if n!=last: out.append('## '+n); last=n
    out.append(f'{k} {ty} {en}\n> {fr}')
open('/home/claude/w/res/u.txt','w').write('\n'.join(out))
import pickle; pickle.dump(list(seen.items()),open('/home/claude/w/res/u.pkl','wb'))
print(len(seen),len('\n'.join(out)))
