"""Translate one script, review it with a second model, check it by rule. python3 i18n/translate.py KEY LANG OUT [--first N] [--tr gemma] [--rv mistral]
Only paragraphs whose English changed are translated again (compared by hash with the last result). Author: Flavio Negri."""
import sys,json,os,time,argparse
import common as c, llm
a=argparse.ArgumentParser(); [a.add_argument(x) for x in('key','lang','out')]; a.add_argument('--first',type=int,default=0); a.add_argument('--tr',default='gemma'); a.add_argument('--rv',default='mistral'); a.add_argument('--old'); a=a.parse_args()
L=c.LANG[a.lang]; pres,U=c.units(a.key); U=U[:a.first] if a.first else U; t0=time.time()
old={}
if a.old and os.path.exists(a.old): old={u['id']+u['h']:u for u in json.load(open(a.old))['units'] if not u.get('faults')}
for u in U:
    o=old.get(u['id']+u['h'])
    if o: u.update({k:o[k] for k in o if k not in('sect','spk','part')})
todo=[u for u in U if 'tr' not in u]; print(a.key,a.lang,pres,len(U),'paragraphs,',len(todo),'to translate',flush=True)
SYS=f"""You are a senior {L} scriptwriter and translator, native speaker, with twenty years in enterprise asset management and databases. You translate the spoken narration of professional training videos from British English into {L} as spoken in {dict(it='Italy',es='Spain',fr='France')[a.lang]}.
The presenter is {pres}, a {'man' if pres=='Mark' else 'woman'}. Text marked "challenger" is a colleague who interrupts with a question.
It will be read aloud by a voice, so it must sound as if it had been written in {L}: warm, lively, clear, with the wit, rhythm, short sentences and emphasis of the original. Never word for word, never bureaucratic. Keep every fact, number, condition and warning. Add nothing.
{c.ADDR[a.lang]}
Keep these exactly as written, never translated or inflected: product, company, system, language and standard names, SQL keywords, table and field names, menu names in English (Maximo, IBM Maximo, Maximo Application Suite, MRI Evolution, DB2, ORACLE, SQL SERVER, Power BI, BIRT, CAFM, EAM, SFG20, SCAITECHS, API, REST and similar).
Numbers: digits stay digits; numbers written in English words are written in {L} words. "seven point six" style versions become words with "{dict(it='punto',es='punto',fr='point')[a.lang]}".
Terminology: {c.GLOSS[a.lang]}
One translated paragraph for each English paragraph, same order. No line breaks, quotes only where the English has them, no markdown."""
def sch(n): return {'type':'object','properties':{'t':{'type':'array','items':{'type':'string'},'minItems':n,'maxItems':n}},'required':['t']}
speeds=[]
def tr(batch,extra='',temp=.3):
    i=U.index(batch[0]); ctx=U[max(0,i-2):i]
    m=''.join(f"[already translated, for context only] {x['en']} => {x.get('tr','')}\n" for x in ctx)
    m+=f"Translate these {len(batch)} paragraphs into {L}. Answer with JSON {{\"t\":[...]}}.\n"+'\n'.join(f"{k+1}. {'(challenger) ' if x['spk']=='C' else ''}{x['en']}" for k,x in enumerate(batch))+extra
    r,s=llm.ask(SYS,m,sch(len(batch)),temp); speeds.append(s or 0); return [' '.join(x.split()) for x in r['t']]
def fix_until_ok(u,why,tries=3):
    best=(len(why),u['tr'],why)
    for k in range(tries):
        try: x=tr([u],f"\nA previous version had these faults: {'; '.join(why)}. Previous version: {u['tr']}\nWrite it again without the faults.",.2+.2*k)[0]
        except Exception as e: print('retry',e); continue
        f=c.check(u['en'],x,a.lang)
        if len(f)<best[0]: best=(len(f),x,f)
        if not f: break
        why=f
    u['tr']=best[1]; u['faults']=best[2]
if todo:
    llm.start(a.tr); b=[]
    def flush():
        global b
        if not b: return
        try: r=tr(b)
        except Exception as e: print('batch failed, one by one:',e); r=[tr([x])[0] for x in b]
        for u,x in zip(b,r): u['tr']=x
        for u in b:
            f=c.check(u['en'],u['tr'],a.lang); u['faults']=f
            if f: print(u['id'],f); fix_until_ok(u,f)
        b=[]
    for u in todo:
        if b and (sum(len(x['en']) for x in b)+len(u['en'])>1500 or U.index(u)!=U.index(b[-1])+1): flush()
        b.append(u)
    flush(); print('translated in',round(time.time()-t0),'s',round(sum(speeds)/max(1,len(speeds)),1),'tokens/s',flush=True)
    # second opinion by a different model family
    llm.start(a.rv); RS=f"""You are the strictest native {L} editor of an IT publisher. You compare a {L} narration with its English source, paragraph by paragraph. The product names, SQL words and acronyms in English are correct and must stay.
Report only real faults: wrong or missing meaning, wrong number or condition, wrong technical term, grammar or agreement error, unnatural phrase that a native speaker would never say aloud, literal translation of an idiom, wrong form of address ({c.ADDR[a.lang]}).
House terms: {c.GLOSS[a.lang]}
Do not change style for taste. If a paragraph is good, leave "fix" empty. If it is faulty, give the complete corrected paragraph in "fix", the reason in "why" in English, and severity "major" (meaning, number, term, grammar) or "minor"."""
    R={'type':'object','properties':{'r':{'type':'array','items':{'type':'object','properties':{'n':{'type':'integer'},'why':{'type':'string'},'severity':{'type':'string','enum':['none','minor','major']},'fix':{'type':'string'}},'required':['n','why','severity','fix']}}},'required':['r']}
    for i in range(0,len(todo),5):
        g=todo[i:i+5]
        try: r,s=llm.ask(RS,'\n'.join(f"{k+1}. EN: {x['en']}\n   {a.lang.upper()}: {x['tr']}" for k,x in enumerate(g))+'\nAnswer with JSON {"r":[{"n":1,"why":"","severity":"none","fix":""},...]}, one entry for each paragraph.',R,.1)
        except Exception as e: print('review failed',e); [x.update(review='failed') for x in g]; continue
        for z in r['r']:
            if not 1<=z['n']<=len(g): continue
            u=g[z['n']-1]; u['review']=z['severity']
            if z['severity']!='none' and z['fix'].strip(): u['proposal']=' '.join(z['fix'].split()); u['why']=z['why'][:300]
    print('reviewed at',round(time.time()-t0),'s',flush=True)
    # the first model judges each proposal blind (A/B), so one model's taste never wins alone
    P=[u for u in todo if u.get('proposal') and u['proposal']!=u['tr'] and not c.check(u['en'],u['proposal'],a.lang)]
    if P:
        llm.start(a.tr)
        for k,u in enumerate(P):
            A,B=(u['tr'],u['proposal']) if k%2 else (u['proposal'],u['tr'])
            r,_=llm.ask(f"You are a native {L} linguist and IT expert. Choose the better spoken {L} version of the English text: first accuracy, then correct grammar and terms, then natural speech.",f"English: {u['en']}\nA: {A}\nB: {B}\nA remark about one of them: {u['why']}\nAnswer JSON.",{'type':'object','properties':{'reason':{'type':'string'},'better':{'type':'string','enum':['A','B']}},'required':['reason','better']},.0,400)
            new=(r['better']=='B') if k%2 else (r['better']=='A')
            u['judge']='reviewer' if new else 'translator'
            if new: u['first']=u['tr']; u['tr']=u['proposal']
    llm.stop()
for u in U: u['faults']=c.check(u['en'],u['tr'],a.lang)
os.makedirs(os.path.dirname(a.out),exist_ok=True)
json.dump(dict(key=a.key,lang=a.lang,presenter=pres,seconds=round(time.time()-t0),translator=a.tr,reviewer=a.rv,units=U),open(a.out,'w'),ensure_ascii=False,indent=1)
print('faults left:',sum(bool(u['faults']) for u in U),'| reviewer fixes accepted:',sum(u.get('judge')=='reviewer' for u in U),'refused:',sum(u.get('judge')=='translator' for u in U),'| minutes:',round((time.time()-t0)/60,1))
