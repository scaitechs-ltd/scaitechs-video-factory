"""Films of the testing and workflow series (31 December 2026). Items are named KEY-part: C3-long, C3-short, C3-reel, C3-R2."""
import hashlib, json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(H); sys.path[:0] = [ROOT, ROOT + '/tools']
VOICES = {'Ada': ('en-GB-OliviaNeural', '-5%'), 'Mei': ('en-GB-BellaNeural', '-5%'), 'Claire': ('en-GB-SoniaNeural', '+2%'), 'Lucia': ('en-GB-HollieNeural', '0%')}
SAY = [(r'scaitechs dot com', '<sub alias="Sky Tecks">SCAITECHS</sub> dot com'), (r'\bSCAITECHS\b(?!</sub>)', '<sub alias="Sky Tecks">SCAITECHS</sub>'), (r'\bERP\b', '<sub alias="E R P">ERP</sub>'), (r'\bSQL\b(?! S)', '<sub alias="sequel">SQL</sub>'), (r'\bCSV\b', '<sub alias="C S V">CSV</sub>')]
LANG = os.environ.get('TSF_LANG', 'it')     # this branch makes the Italian films; TSF_LANG=en gives the English ones
FIAMMA, ISABELLA = 'it-IT-FiammaNeural', 'it-IT-IsabellaMultilingualNeural'     # the approved Italian voices: Fiamma leads, Isabella answers her
def items(only=None):
    out = []
    for f in sorted(os.listdir(H + '/films')):
        k = f[:-5]; out += [f'{k}-{p}' for p in ('long', 'short', 'reel')]
        if os.path.exists(f'{H}/reels/{k}.json'): out += [f"{k}-{r['id']}" for r in json.load(open(f'{H}/reels/{k}.json'))['reels']]
    return [i for i in out if only is None or i in only]
def load(item):
    f = load1(item)
    if LANG != 'it': return f
    t = json.load(open(f"{H}/it/{item.split('-')[0]}.json"))[item]; assert len(t['lines']) == len(f['lines']), item
    who = [l['who'] for l in f['lines']]; lead = max(dict.fromkeys(who), key=who.count); f.update(title=t['title'], caption=t.get('caption', ''))
    for l, m in zip(f['lines'], t['lines']):
        l['say'] = m['say']; l['voice'] = FIAMMA if l['who'] == lead else ISABELLA
        if l.get('show'):
            l['show'].update(m.get('show', {}))
            if l['show'].get('file'): l['show']['file'] = l['show']['file'].replace('tsf/img/', 'tsf/img_it/')
    return f
def load1(item):
    f = load0(item); a = f"{H}/assign/{item.split('-')[0]}.json"
    if os.path.exists(a):                                                       # clips chosen by eye
        for i, c in json.load(open(a)).get(item, {}).items():
            s = f['lines'][int(i)].get('show') or {}
            if s.get('kind') == 'scene':
                if c: s['clip'] = c
                else: s.update(kind='title', sub='')
    return f
def load0(item):
    """style, title, lines with who, say, show"""
    k, p = item.split('-')
    if p.startswith('R'):
        r = next(x for x in json.load(open(f'{H}/reels/{k}.json'))['reels'] if x['id'] == p); L = [dict(l, who=r['voice']) for l in r['lines']]; return dict(style=r['style'], title=r['title'], lines=L, caption=r.get('caption', ''))
    F = json.load(open(f'{H}/films/{k}.json')); f = F[p]; f['title'] = F['title']; m = f'{H}/media/{k}.json'
    if os.path.exists(m):
        for i, s in json.load(open(m)).get(p, {}).items(): f['lines'][int(i)]['show'] = dict(kind='scene', **s)
    for l in f['lines']: (l.get('show') or {}).pop('photo', None)
    return f
def ssml(line):
    if line.get('voice'):
        import say_it; v = line['voice']; x = say_it.doc(re.sub(r'(?i)scaitechs punto com', 'SCAITECHS punto com', line['say'].replace('’', "'")), 'it', v, 'lang' if 'Multi' in v else 'sub', '-4%')
        return re.sub(r'(<voice [^>]*>)(.*)(</voice>)', r'\1<mstts:silence type="Leading-exact" value="0ms"/><mstts:silence type="Tailing-exact" value="0ms"/>\2\3', x, flags=re.S)
    import tts, html
    v, rate = VOICES[line['who']]; t = html.escape(line['say'].replace('’', "'"), quote=False)
    for a, b in SAY: t = re.sub(a, b, t)
    t = tts.it_terms(t)
    return f'<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xmlns:mstts="http://www.w3.org/2001/mstts" xml:lang="en-GB"><voice name="{v}"><mstts:silence type="Leading-exact" value="0ms"/><mstts:silence type="Tailing-exact" value="0ms"/><prosody rate="{rate}">{t}</prosody></voice></speak>'
def key(line): return hashlib.sha1(ssml(line).encode()).hexdigest()[:16]
def chars(line): return len(re.sub(r'</?(?:speak|voice)[^>]*>', '', ssml(line))) if line.get('voice') else len(line['say'])     # Italian: as Azure bills it, tags included
