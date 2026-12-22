import sys
def rd(f): return [x.rstrip('\n') for x in open(f,encoding='utf8') if x.strip()]
names=' '.join(open(f'/home/claude/w/shorts/q{i}.txt').read() for i in range(1,5)).split()
a,b=int(sys.argv[1]),int(sys.argv[2])
for n in names[a:b]:
    print('##',n)
    F=dict(x.split(' | ',1) for x in rd(f'/home/claude/w/shorts/fr/{n}.txt'))
    for x in rd(f'/home/claude/w/shorts/en/{n}.txt'):
        i,t=x.split(' | ',1); print(i,'|',t); print('   >',F.get(i,'MISSING'))
