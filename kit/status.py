import json,os,glob
T=[l.rstrip('\n').split('\t') for l in open('TITLES.tsv')]; st=json.load(open('status.json')) if os.path.exists('status.json') else {}
S={'published':'PUBLISHED (website + YouTube)','web':'on website, YouTube to do','green':'passed both checks, not published','built':'video finished, waiting for AI review','fix':'needs a fix'}
def state(n):
    if n in st: return S.get(st[n],st[n])
    k=n.rsplit('_',1)[0]
    if os.path.exists(f'out/{n}.mp4'): return S['built']
    if not os.path.exists(f'boards/{n}.json'): return 'no storyboard'
    if os.path.exists(f'words/{k}.json'): return 'storyboard and timing ready, to draw and build'
    return 'storyboard ready, recording not timed yet'
rows=[];c={}
for k,_,t in T:
    if k=='mas92_ep03': rows.append((k,t,'approved sample','approved sample')); continue
    a,b=state(k+'_reel'),state(k+'_short'); rows.append((k,t,a,b)); c[a]=c.get(a,0)+1; c[b]=c.get(b,0)+1
print('# Shorts and reels: finished and unfinished\n\n68 topics, 136 videos (Building Safety left out). mas92_ep03 is the approved sample pair.\n')
for a,b in sorted(c.items(),key=lambda x:-x[1]): print(f'- {b} videos: {a}')
print('\n| Topic | Title | Reel | Short |\n|---|---|---|---|'); [print('| '+' | '.join(r)+' |') for r in rows]
