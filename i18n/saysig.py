"""Which films contain terms whose Italian pronunciation Flavio corrected on 26 Dec 2026, and the fingerprint a recording must have. Author: Flavio Negri."""
import re,hashlib
SAY='say2'
BAD={'Mark':r'DB2|APIs?|AWS|Azure|assets?|cutover|files?|Maximo Application Suite|MRI Evolution|MRI','*':r'DB2|APIs?|AWS|Azure|dashboards?|cutover|MRI Evolution|MRI|Demo Estates|row ?stamp'}
NEW='SSIS|nvarchar|Lakebridge|Git|GitHub|deployment'   # re-recorded when a film is recorded again, but older films stay valid
def _re(p,new=''): return re.compile(r'(?<!\w)(?:'+new+BAD.get(p,BAD['*'])+r')(?!\w)',re.I)
def bad(presenter): return _re(presenter,NEW+'|')
def sig(D,lang='it'):
    t='|'.join(u['t'][lang] for u in D['units'])
    if lang=='it' and _re(D['presenter']).search(' '.join(u['t'][lang] for u in D['units'])): t+='|'+SAY
    return hashlib.sha1(t.encode()).hexdigest()[:12]
