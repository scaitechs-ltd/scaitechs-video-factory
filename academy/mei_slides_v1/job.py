"""Welcome video slides on free runners, one job per slide.
job.py plan <folder with finished .key files>   prints the matrix: slides that are new or changed
job.py render <lang> <slide>                    writes out/<lang>/slideNN_<lang>.mp4 and .key
A slide listed under "wait" in plan.json is skipped; to render it later, update timing_<lang>.json and plan.json in one push."""
import sys,os,json,hashlib,subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); ALL=[3,4,6,7,8,10,11,12,14,15,17,18,20,21,23]
rd=lambda f:open(f,encoding='utf8').read()
def key(l,n):
    d=f'{HERE}/{l}'; t=json.loads(rd(f'{d}/timing_{l}.json'))['shots'][str(n)]; src=f'shot{n:02d}.py' if n in(4,6,8) else 'scenes.py' if n in(11,14,18,20,21) else 'shots_new.py'; c=rd(f'{d}/{src}')
    if src=='shots_new.py' and n!=23: c=c.split('def mk23')[0]
    return hashlib.md5((json.dumps(t,sort_keys=True)+rd(f'{d}/lib.py')+c).encode()).hexdigest()
if sys.argv[1]=='plan':
    L=[]
    for l,p in json.loads(rd(f'{HERE}/plan.json')).items():
        for n in ALL:
            f=f'{sys.argv[2]}/{l}/slide{n:02d}_{l}.key'
            if n not in p['wait'] and not(os.path.exists(f) and rd(f)==key(l,n)): L.append({'lang':l,'slide':n})
    print('matrix='+json.dumps({'include':L})); print('count='+str(len(L)))
else:
    l,n=sys.argv[2],int(sys.argv[3]); o=f'out/{l}'; os.makedirs(o,exist_ok=True); subprocess.run([sys.executable,'render.py',str(n),'--jobs','1'],cwd=f'{HERE}/{l}',check=True)
    b=f'slide{n:02d}_{l}'; f=f'{o}/{b}.mp4'; os.replace(f'{HERE}/{l}/out/{b}.mp4',f)
    want=round(json.loads(rd(f'{HERE}/{l}/timing_{l}.json'))['shots'][str(n)]['duration']*25); got=int(subprocess.run(['ffprobe','-v','error','-count_packets','-select_streams','v','-show_entries','stream=nb_read_packets','-of','csv=p=0',f],capture_output=True,text=True,check=True).stdout.strip().strip(','))
    assert got==want,(got,want); open(f'{o}/{b}.key','w').write(key(l,n)); print(b,got,'frames')
