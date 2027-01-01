"""The sentences of the closing notes. They live in ONE file, data/legal_notes.json on the main branch; nothing is typed here.
LEGAL_NOTES=/path/legal_notes.json uses a local copy (tests, work without network). When the file cannot be read, the build stops:
no film is made without its notes. 1 January 2027, Flavio Negri."""
import json,os,re,time,urllib.request
URL='https://raw.githubusercontent.com/scaitechs-ltd/scaitechs-video-factory/main/data/legal_notes.json'
NL=3.2   # seconds of the notes card at the end
_D=None
def data():
    global _D
    if _D is None:
        p=os.environ.get('LEGAL_NOTES'); err=None
        if p: _D=json.load(open(p,encoding='utf-8'))
        else:
            for k in range(4):
                try: _D=json.load(urllib.request.urlopen(URL,timeout=20)); break
                except Exception as e: err=e; time.sleep(2*(k+1))
            else: raise SystemExit(f'legal_notes.json cannot be read ({err}): no film without its notes')
    return _D
def rows(lang='en'):
    """protection line, one sentence after the other, whole"""
    return re.split(r'(?<=[.!?])\s+',data()['line2'][lang])
def voice(lang='en'): return data()['line1']['voice'][lang].strip().rstrip('.')
def add_card(d,lang='en',top=179.5):
    """Notes for kit.js, and time for them: the last scene becomes NL longer, as far as a short stays under three minutes.
    What is missing is taken from the end card. Safe to call twice."""
    if 'notes_add' not in d:
        x=round(max(0,min(NL,top-d['dur'])),2); d['scenes'][-1]['e']=round(d['scenes'][-1]['e']+x,3); d['dur']=round(d['dur']+x,2); d['notes_add']=x
    d['notes']=rows(lang); d['notes_s']=NL; d['voice_note']=voice(lang); return d
