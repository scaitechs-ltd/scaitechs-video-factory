"""Which films contain terms whose Italian pronunciation Flavio corrected on 26 Dec 2026, and the fingerprint a recording must have. Author: Flavio Negri."""
import re,hashlib
SAY='say2'
BAD={'Mark':r'SSIS|nvarchar|DB2|APIs?|AWS|Azure|assets?|cutover|files?|Maximo Application Suite|MRI Evolution|MRI','*':r'SSIS|nvarchar|DB2|APIs?|AWS|Azure|dashboards?|cutover|MRI Evolution|MRI|Demo Estates|row ?stamp'}
def bad(presenter): return re.compile(r'(?<!\w)(?:'+BAD.get(presenter,BAD['*'])+r')(?!\w)',re.I)
def sig(D,lang='it'):
    t='|'.join(u['t'][lang] for u in D['units'])
    if lang=='it' and bad(D['presenter']).search(' '.join(u['t'][lang] for u in D['units'])): t+='|'+SAY
    return hashlib.sha1(t.encode()).hexdigest()[:12]
