"""What the recordings of each language cost, and the limit Flavio agreed. 27 Dec 2026. Author: Flavio Negri.
Every run writes its own file itc/spent/LANG/KEY_RUN_ATTEMPT.json on i18n-results; nothing is overwritten, so repeated recordings count too.
Several machines work at once, so the total can pass the limit by what those machines are recording at that moment."""
import os,sys,json,glob
B=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'budget.json')))
def folder(text,lang): return os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(text))),'itc','spent',lang)
def spent(d): return sum(json.load(open(f))['characters'] for f in glob.glob(d+'/*.json'))
def check(lang,budget,text):
    cap=0 if B.get('stopped') else B.get('allowed',{}).get(lang,0)
    if not cap: sys.exit(f'STOPPED by Flavio: no recording in "{lang}", see i18n/budget.json. Nothing sent to Azure.')
    n=spent(folder(text,lang))
    if n+budget>cap: sys.exit(f'LIMIT for "{lang}": {n} characters used, {budget} asked, {cap} allowed. Nothing sent to Azure.')
    print(f'{lang}: {n} of {cap} characters used')
def write(lang,key,n,text):
    if not n: return
    d=folder(text,lang); os.makedirs(d,exist_ok=True); r=os.environ.get
    f=f"{d}/{key}_{r('GITHUB_RUN_ID','local')}_{r('GITHUB_RUN_ATTEMPT','1')}.json"
    if os.path.exists(f): n+=json.load(open(f))['characters']
    json.dump(dict(key=key,lang=lang,characters=n,run=r('GITHUB_RUN_ID','')),open(f,'w'))
