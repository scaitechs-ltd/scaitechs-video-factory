"""Read-only second look at films held by the listening check.  python held_check.py KEY dir_of_film
The score of finish.py is worked out again unchanged. Beside it, for information only, the same comparison is made after numbers are
written the same way on both sides ('two hundred and twenty-six thousand pounds' = '£226,000'). Nothing here changes a result file."""
import sys,json,re,os,subprocess,difflib,numpy as np
k,d=sys.argv[1:3]; H=os.path.dirname(os.path.abspath(__file__)); W=json.load(open(f'{H}/ep/{k}/words.json')); R=json.load(open(d+'/result.json')); film=f"{d}/{R['name']}.mp4"
AU=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',film,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).copy()
nz=lambda t:re.sub(r"[^a-z0-9 ]+",' ',t.lower().replace("'",'')).split()
ONE='zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split(); TEN='zero ten twenty thirty forty fifty sixty seventy eighty ninety'.split()
V={w:i for i,w in enumerate(ONE)}; V.update({w:i*10 for i,w in enumerate(TEN) if i>1}); ORD=dict(first=1,second=2,third=3,fifth=5,sixth=6,thirtieth=30)
def num(t):
    t=re.sub(r'(?<=\d),(?=\d{3})','',t.lower().replace('’',"'")); t=re.sub(r'£\s?(\d+(?:\.\d+)?)',r'\1 pounds',t); t=t.replace('%',' per cent ').replace('percent','per cent'); t=re.sub(r'(\d)(st|nd|rd|th)\b',r'\1',t)
    a=nz(t); o=[]; i=0
    while i<len(a):
        j=i; tot=0; cur=None; last=None
        while j<len(a):
            w=a[j]; v=V.get(w,int(w) if w.isdigit() else None)
            if v is not None:
                if cur is None: cur=v
                elif last=='h' and v<100: cur+=v
                elif last=='t' and v<10: cur+=v
                elif last=='k' and v<1000: tot+=cur; cur=v
                else: break
                last='t' if w in TEN[2:] else 'n'
            elif w=='hundred' and (cur is None or cur<100): cur=(cur or 1)*100; last='h'
            elif w=='thousand' and (cur is None or cur<1000): cur=(cur or 1)*1000; last='k'
            elif w=='and' and last in('h','k') and j+1<len(a) and (a[j+1] in V or a[j+1].isdigit()): pass
            elif w=='a' and cur is None and j+1<len(a) and a[j+1] in('hundred','thousand'): pass
            else: break
            j+=1
        if cur is None: o.append(str(ORD.get(a[i],a[i]))); i+=1
        else: o.append(str(tot+cur)); i=j
    x=[]
    for z in o:
        if x and x[-1]=='20' and re.fullmatch(r'\d\d',z): x[-1]+=z
        elif z=='point' and x and x[-1].isdigit(): pass
        else: x.append(z)
    return x
spoken=' '.join(x[0] for x in W['words'])
tw=[(x,t) for w,t,_ in W['words'] for x in num(w)]
def when(words):
    s=' '.join(z for z,_ in tw); q=' '.join(words[:3]); p=s.find(q); return round(tw[s[:p].count(' ')][1]+.7,1) if p>=0 and q else None
print(f'RESULT {k} '+json.dumps({x:R[x] for x in('name','verdict','automatic','listening','film')},ensure_ascii=False))
from faster_whisper import WhisperModel
for m in ('small.en','medium.en'):
    seg,_=WhisperModel(m,device='cpu',compute_type='int8',cpu_threads=4).transcribe(AU,beam_size=1 if m=='small.en' else 5,vad_filter=False,condition_on_previous_text=False); S=[(x.start,x.text) for x in seg]; heard=' '.join(t for _,t in S)
    for how,f in (('as in finish.py',nz),('numbers written alike',num)):
        a,b=f(spoken),f(heard); M=difflib.SequenceMatcher(None,a,b,autojunk=False); print(f'SCORE {k} {m} {how}: {sum(x.size for x in M.get_matching_blocks())/len(a):.3f} of {len(a)} words')
    for t,i,j,x,y in M.get_opcodes():
        if t!='equal': print(f"DIFF {k} {m} | {' '.join(a[max(0,i-3):i])} [{' '.join(a[i:j])}] {' '.join(a[j:j+2])} | heard [{' '.join(b[x:y])}]")
    if m=='medium.en': print(f'HEARD {k} '+' '.join(f'({int(s)}){t.strip()}' for s,t in S))
