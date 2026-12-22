"""Whole scripts through Gemini's free daily allowance and GitHub's free models: few, large requests. Author: Flavio Negri."""
import os,json,re,time,urllib.request,urllib.error
GK=os.environ.get('GEMINI_API_KEY','')
class Quota(Exception): pass
def post(url,body,head,timeout=600):
    return json.load(urllib.request.urlopen(urllib.request.Request(url,data=json.dumps(body).encode(),headers={'Content-Type':'application/json',**head}),timeout=timeout))
def parse(t):
    t=re.sub(r'^```(?:json)?|```$','',t.strip(),flags=re.M).strip(); return json.loads(t)
def gemini(model,system,user,schema=None,temp=.6,out=60000):
    b={'systemInstruction':{'parts':[{'text':system}]},'contents':[{'role':'user','parts':[{'text':user}]}],'generationConfig':{'temperature':temp,'maxOutputTokens':out,'responseMimeType':'application/json'}}
    if schema: b['generationConfig']['responseSchema']=schema
    for t in range(4):
        try:
            r=post(f'https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent',b,{'x-goog-api-key':GK}); c=r['candidates'][0]
            return parse(''.join(p.get('text','') for p in c['content']['parts'] if not p.get('thought'))),r.get('usageMetadata',{})
        except urllib.error.HTTPError as e:
            m=e.read().decode()[:1500]
            if e.code==429:
                if 'PerDay' in m or 'limit: 0' in m or t==3: raise Quota(' '.join(re.findall(r'"quotaId": "([^"]+)"|limit: (\d+)',m)[0]) if re.findall(r'"quotaId": "([^"]+)"|limit: (\d+)',m) else m[:300])
                time.sleep(62)
            elif e.code in(500,502,503,504): time.sleep(25*(t+1))
            else: raise RuntimeError(f'{e.code} {m[:300]}')
        except (json.JSONDecodeError,KeyError,IndexError) as e: print('answer not readable, again',repr(e)[:80],flush=True)
    raise RuntimeError('no usable answer')
def ghm(model,system,user,temp=.3,out=4000):
    r=post('https://models.github.ai/inference/chat/completions',{'model':model,'messages':[{'role':'system','content':system},{'role':'user','content':user}],'temperature':temp,'max_tokens':out},{'Authorization':'Bearer '+os.environ['GITHUB_TOKEN']},300)
    return r['choices'][0]['message']['content']
