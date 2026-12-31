import json, os, sys
import common as C, tts
Q = json.load(open('queue.json')); I = C.items(set(Q['items'])); assert len(I) == len(Q['items']), set(Q['items']) - set(I)
m = [dict(item=i, chars=sum(C.chars(l) for l in C.load(i)['lines'])) for i in I]; total = sum(x['chars'] for x in m); need = min(total, Q['chars']); used, cap = tts.azure_used(), tts.azure_limit()
print(f'{len(m)} films, at most {need:,} new characters (all lines {total:,}); meter {used:,}, limit {cap:,}')
if used + need > cap: sys.exit(f'::error::over the limit that Flavio set: {used + need:,} > {cap:,}. Nothing sent.')
if not Q.get('voice_run') and total > Q['chars']: sys.exit('::error::the queue allows fewer characters than the films need. Nothing sent.')
bad = [v for v in tts.azure_check_voices(os.environ['AZURE_SPEECH_KEY'], os.environ['AZURE_SPEECH_REGION'], {v for v, _ in C.VOICES.values()})]
if bad: sys.exit(f'::error::voice not offered: {bad}')
if any('flavio' in l['say'].lower() for i in I for l in C.load(i)['lines']): sys.exit('::error::a name that is never spoken')
open(os.environ['GITHUB_OUTPUT'], 'a').write(f"m={json.dumps(m)}\nvoice={Q.get('voice_run') or ''}\n")
