"""Checks the spoken text of episodes against vendor documentation with Google Search. python facts.py OUT KEY... Nothing is published."""
import sys,os,re,json,time,datetime,requests
API='https://generativelanguage.googleapis.com'; KEY=os.environ['GEMINI_API_KEY']; MODELS=['gemini-flash-latest','gemini-flash-lite-latest']
H=os.path.dirname(os.path.abspath(__file__))
def gen(parts,cfg,tools=None):
    why=[]
    for m in MODELS:
        for a in range(5):
            b={'contents':[{'role':'user','parts':parts}],'generationConfig':cfg}
            if tools: b['tools']=tools
            r=requests.post(f'{API}/v1beta/models/{m}:generateContent',headers={'x-goog-api-key':KEY},json=b,timeout=900)
            if r.status_code==200:
                try: c=r.json()['candidates'][0]; t=''.join(p.get('text','') for p in c['content']['parts'] if not p.get('thought')); t=re.sub(r'^```(?:json)?|```$','',t.strip()).strip(); return m,json.loads(t[t.index('{'):t.rindex('}')+1]),c.get('groundingMetadata',{})
                except Exception as e: why.append(f'{m}: unusable answer {type(e).__name__}'); continue
            q=re.findall(r'"quota(?:Id|Value)": "([^"]+)',r.text); rd=re.search(r'"retryDelay": "(\d+)',r.text); why.append(f'{m}: {r.status_code} {q or r.text[:200]!r}'); print(why[-1],flush=True)
            if r.status_code==429 and any('PerDay' in x for x in q): break
            if r.status_code in(429,500,503): time.sleep(int(rd[1])+3 if rd else 30*(a+1)); continue
            break
    return None,{'verdict':'NOT_REVIEWED','why':why},{}

def check(k,title):
    W=json.load(open(f'{H}/ep/{k}/words.json')); sb={'title':title}; t=[];ln='';st=0
    for a,b,p in W['words']:
        if not ln: st=b
        ln+=a+' '
        if p==2: t.append(f'[{int((st+.7)//60):02d}:{int((st+.7)%60):02d}] {ln.strip()}'); ln=''
    m2,w,g=gen([{'text':f'''Today is {datetime.date.today()}. Fact-check this narration of a professional training video ("{sb['title']}"). Use Google Search and prefer vendor documentation (IBM, IBM Maximo GitHub pages, Red Hat, Microsoft, MRI, official standards and UK government pages). Look only for statements that are WRONG or contradicted by the documentation, or commands, table names, versions, dates or limits that do not exist. Do not report simplifications, opinions, illustrative examples, or statements you merely cannot find. For each problem give the time, the exact sentence, what is right, and the address of the page that shows it. severity: high if a professional would be misled. Also list up to 8 key claims you confirmed, with addresses. Answer with JSON only: {{"verdict":"GREEN" or "NOT_GREEN" (NOT_GREEN only for a high problem),"problems":[{{"time":"","sentence":"","correct":"","source":"","severity":"high|medium|low"}}],"confirmed":[{{"claim":"","source":""}}]}}\n\n'''+'\n'.join(t)}],{'temperature':.1},[{'google_search':{}}])
    return dict(model=m2,searches=len(g.get('webSearchQueries',[])),pages=[c.get('web',{}).get('title') for c in g.get('groundingChunks',[])][:12],**w)
if __name__=='__main__':
    out=sys.argv[1]; os.makedirs(out,exist_ok=True)
    for k in sys.argv[2:]:
        r=check(k,json.load(open(f'{H}/titles.json')).get(k,k)); json.dump(dict(key=k,**r),open(f'{out}/facts_{k}.json','w'),indent=1,ensure_ascii=False); print(k,r.get('model'),r['searches'],'searches',r.get('verdict'),len(r.get('problems',[])),'problems',flush=True); time.sleep(12)
