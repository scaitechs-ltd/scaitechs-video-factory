"""Word timing for a story without a speech model: real pauses in the audio are matched to the script.

words(story)   -> [(word, start, end)] in seconds after the speed change (used by story.load)
prepare(story, out_wav) -> the voice track that words() describes: 48 kHz mono, parts joined, pauses trimmed, speed applied
voice_lufs(story) -> loudness of the untouched narration (used by sfx.py to place effects under it)

How it works: 16 kHz mono energy gives the silences. The SSML gives every word, how it is said (<sub>, <phoneme>, spelled
letters) and what should follow it (<break>, full stop, comma, nothing). Dynamic programming matches silences to word
boundaries: speech between two matched silences must fit the estimated length of the words between them, long silences
belong to breaks and sentence ends, short ones may be commas or no boundary at all. Words between two matched silences
share the speech time there by estimated length, so an error cannot travel past the next pause.

Words are exactly variety.story.spoken(ssml).split(), also when a tag cuts one ("MRI" + "'s"): write "on" texts that way.
A gap between two words is a real pause. Only the very last word is stretched, to the end of the audio (= story total).

story["trim_pauses"]: true (or a limit in seconds, default 0.45) shortens long silences. The limit counts in the finished
film, after the speed change. Longer silences keep a quarter of the excess, at most 0.75 s in all, so that a new section
still breathes more than a new sentence. Use it only with a renderer that takes its voice from prepare()."""
import hashlib, html, json, os, re, subprocess
import numpy as np
from variety import story as S

VERSION = 2                            # change it when timings change: old cache files are then ignored
CACHE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '.cache')
SR, HOP = 16000, 80                    # analysis rate; 5 ms steps
MIN_PAUSE = .09                        # shorter gaps are mostly closed consonants (p, t, k)
NONE, COMMA, COLON, SENT = range(4)    # what the script expects after a word

# ---------- script ----------
VOWELS_IPA = r'(?:[iɪyʏeøəɜɛœæaɑɒɔoʊuʌɐɨʉ][ːˑ]?)+'
LETTER = {'w': 3}
def _number(s):
    n = 0
    for d in re.findall(r'\d+', s):
        if len(d) > 4: n += sum(2 if c in '70' else 1 for c in d); continue
        v = int(d); one = lambda k: 2 if k in (7, 0) else 1
        if v < 20: n += one(v) if v < 11 else 3 if v in (11, 17) else 1 if v == 12 else 2
        elif v < 100: n += (3 if v // 10 == 7 else 2) + (one(v % 10) if v % 10 else 0)
        elif len(d) == 4 and v % 1000 and v >= 1100: n += _number(d[:2]) + (_number(str(int(d[2:]))) if int(d[2:]) else 2)
        else: n += sum(one(int(c)) for c in d if c != '0') + 2 * (len(d) - 2) + (2 if v % 100 else 0)
    return n + len(re.findall(r'\d[.]\d', s)) + 2 * s.count('%') + 1.5 * len(re.findall('[£$€]', s))

def syllables(w):
    """Estimated spoken syllables of one written word."""
    n = 0
    for x in re.findall(r"[A-Za-z']+|[\d.,%£$€]+", w):
        if re.search(r'\d', x): n += _number(x); continue
        x = x.strip("'"); low = x.lower().replace("'", '')
        if not re.search('[a-z]', low): continue
        if len(low) > 1 and x.isupper() and (len(low) <= 3 or not re.search('[AEIOUY]', x)): n += sum(LETTER.get(c, 1) for c in low); continue
        k = len(re.findall('[aeiouy]+', low))
        if re.search('[^aeiouyl]e$', low) or re.search('[aeiouy]le$', low) or re.search('[^aeiouytd]ed$', low) or re.search('[^aeiouysxzcgh]es$', low): k -= 1
        k += len(re.findall('i[ao](?!n)|eo(?!u)', low)); n += max(1, k)
    return n

def tokens(ssml):
    """[{w, len, after, gap}] : the word, its estimated length in units, the boundary after it, the scripted pause (s)."""
    raw = open(ssml, encoding='utf-8').read(); out = []; pos = 0; open_tag = None; lead = 0.0
    def flush(txt):
        ws = html.unescape(txt).split()
        for w in ws: out.append(dict(w=w, syl=syllables(w), after=NONE, gap=0.0))
        if open_tag and ws:   # the tag says how these words are spoken: share its syllables among them
            k, v = open_tag; new = out[-len(ws):]
            tot = sum(map(syllables, v.split())) if k == 'sub' else len(re.findall(VOWELS_IPA, v)) if k == 'ph' else sum(LETTER.get(c, 1) for c in ''.join(ws).lower() if c.isalnum())
            old = sum(t['syl'] for t in new) or 1
            for t in new: t['syl'] = tot * (t['syl'] / old if old else 1 / len(new))
    for m in re.finditer(r'<[^>]+>', raw):
        flush(raw[pos:m.start()]); pos = m.end(); g = m.group(0)
        q = re.search(r'''alias=["']([^"']*)''', g) if g.startswith('<sub') else None
        p = re.search(r'\bph="([^"]*)', g) if g.startswith('<phoneme') else None
        if q: open_tag = ('sub', html.unescape(q.group(1)))
        elif p: open_tag = ('ph', html.unescape(p.group(1)))
        elif g.startswith('<say-as') and 'characters' in g: open_tag = ('spell', '')
        elif g.startswith(('</sub', '</phoneme', '</say-as')): open_tag = None
        b = re.search(r'time="([\d.]+)(m?s)"', g) if g.startswith('<break') else None
        if b and out: out[-1]['gap'] += float(b.group(1)) / (1000 if b.group(2) == 'ms' else 1); out[-1]['after'] = max(out[-1]['after'], COLON)
        if g.startswith(('</p>', '</voice')) and out: out[-1]['after'] = SENT
    flush(raw[pos:])
    for i, t in enumerate(out):
        w = t['w'].rstrip('"\')]}”’'); e = w[-1:]
        k = SENT if e in tuple('.?!…') else COLON if e in tuple(':;—–') else COMMA if e == ',' else NONE
        t['after'] = max(t['after'], k)
        if not re.search(r'\w', t['w']): t['syl'] = 0
        if t['syl'] == 0 and i and not re.search(r'\w', t['w']):   # a lone "." after a tag: the pause comes after it, never before it
            t['after'] = max(t['after'], out[i - 1]['after']); t['gap'] += out[i - 1]['gap']; out[i - 1]['after'] = -1; out[i - 1]['gap'] = 0.0
        t['len'] = 0.0 if t['syl'] == 0 else t['syl'] + LETTER_W * len(re.findall(r'\w', t['w'])) + WORD_W + (FINAL if t['after'] > NONE else 0)
    return out
LETTER_W, WORD_W, FINAL = .15, .2, 1.0 # word length = syllables + these; FINAL: the last word before a stop or comma is drawn out

# ---------- audio ----------
def pcm(path, sr, af=None):
    cmd = ['ffmpeg', '-v', 'error', '-i', path] + (['-af', af] if af else []) + ['-ac', '1', '-ar', str(sr), '-f', 's16le', '-']
    return np.frombuffer(subprocess.check_output(cmd), np.int16).astype(np.float32) / 32768

def pauses(x, sr=SR, shortest=MIN_PAUSE):
    """[(start, end)] of the silences in seconds, edges included."""
    h = sr // 200; n = len(x) // h
    if not n: return []
    e = 10 * np.log10(np.mean(x[:n * h].reshape(n, h) ** 2, axis=1) + 1e-10); e = np.convolve(np.pad(e, 1, 'edge'), [.25, .5, .25], 'valid')
    loud = np.percentile(e, 90); floor = np.percentile(e, 3); q = e < max(loud - 36, min(floor + 8, loud - 24))
    d = np.flatnonzero(np.diff(np.concatenate(([0], q.astype(np.int8), [0]))))
    return [(a * h / sr, min(b * h, len(x)) / sr) for a, b in zip(d[::2], d[1::2]) if (b - a) * h / sr >= shortest or a == 0 or b == n]

# ---------- matching ----------
def match(tok, P, dur, reach=90, back=8):
    """Which word boundary belongs to each inner pause: {pause index: word index}, by dynamic programming."""
    n = len(tok); L = np.concatenate(([0.0], np.cumsum([t['len'] for t in tok])))
    lead = P[0][1] if P and P[0][0] <= 0 else 0.0; tail = P[-1][0] if P and P[-1][1] >= dur - .01 and P[-1][0] > 0 else dur
    I = [k for k, (a, b) in enumerate(P) if a > lead - 1e-6 and a > 0 and b < tail + 1e-6 and a < tail]
    A = np.array([lead] + [P[k][1] for k in I]); B = np.array([P[k][0] for k in I] + [tail]); D = np.array([P[k][1] - P[k][0] for k in I] + [0.0])
    m = len(I); rate = max((tail - lead - D.sum()) / max(L[-1], 1e-6), 1e-3)
    kind = np.array([t['after'] for t in tok]); gap = np.array([t['gap'] for t in tok])
    miss = np.where(gap >= .15, 9.0, np.choose(np.maximum(kind, 0), [0.0, .5, 1.5, 6.0])); miss[-1] = 0; M = np.concatenate(([0.0], np.cumsum(miss)))   # M[j] = cost of leaving words 0..j-1 without a pause
    drop = .3 + 9 * np.maximum(D - .12, 0); drop[-1] = 0; C = np.concatenate(([0.0], np.cumsum(drop)))
    sd = np.concatenate(([0.0], np.cumsum(D)))
    # typical pause of this voice at a sentence end: the median of the longest ones, as many as the script has
    ns = int((kind == SENT).sum()) - 1; typ = float(np.median(np.sort(D[:-1])[::-1][:ns])) if ns > 0 and m else .5
    def hit(k):   # cost of placing pause k after each word
        d = D[k]; c = np.full(n, np.inf)
        c[kind == NONE] = 2.2 + 14 * max(0, d - .15); c[kind == COMMA] = 3 * max(0, d - .7 * typ); c[kind == COLON] = 2 * max(0, .12 - d) * 10
        c[kind == SENT] = 5 * max(0, .75 - d / typ) ; c[gap >= .15] = 5 * max(0, .7 - d / typ) * (gap[gap >= .15] > .2); c[-1] = np.inf
        return c
    best = np.full((m + 1, n + 1), np.inf); prev = {}; best[0, 0] = 0.0      # state: pause k is matched, j words are done
    big = np.full((n + 1,), np.inf); offs = np.arange(1, min(reach, n) + 1)
    J = np.arange(n + 1)[:, None] - offs[None, :]; ok = J >= 0; Jc = np.maximum(J, 0)
    exp = (L[:, None] - L[Jc]) * rate; skipped = M[np.maximum(np.arange(n + 1) - 1, 0)][:, None] - M[Jc]
    sg = .07 + .11 * np.sqrt(np.maximum(exp, 0) * 1.0) + .04 * exp
    for k in range(1, m + 2):   # k = m+1 is the end of the speech
        last = k == m + 1; h = np.concatenate(([np.inf], hit(k - 1))) if not last else np.where(np.arange(n + 1) == n, 0.0, np.inf)
        top = big.copy(); arg = np.zeros((n + 1, 2), int)
        for q in range(max(0, k - back), k):
            if not np.isfinite(best[q]).any(): continue
            obs = B[k - 1] - A[q] - (sd[k - 1] - sd[q]); z = np.abs(obs - exp) / sg
            c = np.where(ok, best[q][Jc] + np.where(z < 2, z * z / 2, 2 * z - 2) + skipped, np.inf) + (C[k - 1] - C[q])
            a = np.argmin(c, axis=1); v = c[np.arange(n + 1), a]; w = v < top
            top[w] = v[w]; arg[w, 0] = q; arg[w, 1] = J[np.arange(n + 1), a][w]
        if last: end = arg[n]; ok_end = np.isfinite(top[n]); break
        best[k] = top + h; prev[k] = arg
    if not ok_end:
        if reach < n or back <= m: return match(tok, P, dur, max(reach * 3, 90), back * 3)
        return {}
    out = {}; k, j = end
    while k > 0: out[I[k - 1]] = int(j) - 1; k, j = prev[k][j]
    return out

def spread(tok, P, dur, hits):
    """Word times from matched pauses: [(start, end)]; unmatched pauses stay inside or between words."""
    lead = P[0][1] if P and P[0][0] <= 0 else 0.0; tail = P[-1][0] if P and P[-1][1] >= dur - .01 and P[-1][0] > 0 else dur
    M = sorted((j, k) for k, j in hits.items()); out = []; i0 = 0; t0 = lead
    for j, k in M + [(len(tok) - 1, None)]:
        t1 = P[k][0] if k is not None else tail; ws = tok[i0:j + 1]
        # voiced time inside the stretch, jumping over silences that were not matched
        cut = [p for q, p in enumerate(P) if q not in hits and p[0] > t0 and p[1] < t1]; X, Y = [t0], [0.0]
        for a, b in cut: Y += [Y[-1] + a - X[-1]] * 2; X += [a, b]
        Y.append(Y[-1] + t1 - X[-1]); X.append(t1); tot = sum(w['len'] for w in ws) or 1; c = 0.0
        for w in ws:
            a = float(np.interp(c / tot * Y[-1], Y, X)); c += w['len']; out.append((a, max(a, float(np.interp(c / tot * Y[-1], Y, X)))))
        i0 = j + 1; t0 = P[k][1] if k is not None else tail
    return out

# ---------- one part, cached ----------
def analyse(mp3, ssml):
    """{'words': [[word, start, end]], 'pauses': [[a, b]], 'dur': s, 'hits': {pause: word}} at the recorded speed."""
    mp3, ssml = (os.path.join(S.REPO, p) for p in (mp3, ssml)); h = hashlib.sha1(b'%d' % VERSION)
    for p in (mp3, ssml): h.update(open(p, 'rb').read())
    f = os.path.join(CACHE, 'align_' + h.hexdigest()[:20] + '.json')
    try: return json.load(open(f, encoding='utf-8'))
    except (OSError, ValueError): pass
    x = pcm(mp3, SR); dur = len(x) / SR; P = pauses(x); tok = tokens(ssml); hits = match(tok, P, dur) if tok else {}; T = spread(tok, P, dur, hits)
    r = dict(words=[[t['w'], round(a, 4), round(b, 4)] for t, (a, b) in zip(tok, T)], pauses=[[round(a, 4), round(b, 4)] for a, b in P], dur=dur, hits={str(k): v for k, v in hits.items()})
    _save(f, lambda q: json.dump(r, open(q, 'w', encoding='utf-8'))); return r

def _save(path, write):
    """Several render processes may work at once: write aside, then rename."""
    os.makedirs(CACHE, exist_ok=True); g = os.path.join(CACHE, '.gitignore')
    if not os.path.exists(g): open(g, 'w').write('*\n')
    q = f'{path}.{os.getpid()}'; write(q); os.replace(q, path)

# ---------- the whole story ----------
def limit(story):
    v = story.get('trim_pauses'); return None if not v else .45 if v is True else float(v)

def plan(story):
    """(words, pauses, kept pieces) on the raw time line of all parts joined, before trimming and speed."""
    W, P, t = [], [], 0.0
    for a in story['audio']:
        r = analyse(a['mp3'], a['ssml']); W += [(w, t + x, t + y) for w, x, y in r['words']]
        for x, y in r['pauses']:
            if P and x == 0 and abs(P[-1][1] - t) < .006: P[-1][1] = t + y      # end of one part + start of the next = one pause
            else: P.append([t + x, t + y])
        t += r['dur']
    L = limit(story); sp = story.get('speed', 1.0); K = [[0.0, t]]
    for a, b in P if L else []:
        d = (b - a) / sp
        if d <= L: continue
        new = min(max(.75, L), L + .25 * (d - L)) * sp; cut = a + .6 * new; K[-1][1] = cut; K.append([cut + (b - a) - new, t])
    return W, P, K

def mapper(K, sp):
    """Raw time -> film time."""
    X, Y, y = [], [], 0.0
    for a, b in K: X += [a, b]; Y += [y, y + b - a]; y += b - a
    return lambda t: float(np.interp(t, X, Y)) / sp

def words(story):
    W, P, K = plan(story); f = mapper(K, story.get('speed', 1.0)); out = [(w, f(a), f(b)) for w, a, b in W]
    if out: out[-1] = (out[-1][0], out[-1][1], f(K[-1][1]))     # story.load reads the total length from the last word
    return out

def prepare(story, out_wav, sr=48000):
    """Write the voice exactly as words() times it (pauses trimmed when the story asks, speed applied). Returns out_wav."""
    x = np.concatenate([pcm(os.path.join(S.REPO, a['mp3']), sr) for a in story['audio']]); K = plan(story)[2]; f = sr // 200; out = []
    for i, (a, b) in enumerate(K):
        y = x[round(a * sr):round(b * sr) if i + 1 < len(K) else len(x)].copy(); r = np.linspace(0, 1, f)
        if i and len(y) > f: y[:f] *= r             # 5 ms fades inside silence: no clicks at a join
        if i + 1 < len(K) and len(y) > f: y[-f:] *= r[::-1]
        out.append(y)
    y = (np.clip(np.concatenate(out), -1, 1) * 32767).round().astype('<i2').tobytes(); sp = story.get('speed', 1.0)
    os.makedirs(os.path.dirname(os.path.abspath(out_wav)), exist_ok=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 's16le', '-ar', str(sr), '-ac', '1', '-i', '-'] + (['-af', f'atempo={sp}'] if sp != 1 else []) + ['-c:a', 'pcm_s16le', out_wav], input=y, check=True)
    return out_wav

def voice_lufs(story):
    """Integrated loudness of the recorded narration, over all parts (cached)."""
    v = []
    for a in story['audio']:
        p = os.path.join(S.REPO, a['mp3']); f = os.path.join(CACHE, 'lufs_' + hashlib.sha1(open(p, 'rb').read()).hexdigest()[:20] + '.json')
        try: r = json.load(open(f))
        except (OSError, ValueError):
            e = subprocess.run(['ffmpeg', '-nostats', '-i', p, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
            r = [float(re.findall(r'I:\s+(-?[\d.]+) LUFS', e)[-1]), S.duration(p)]; _save(f, lambda q: json.dump(r, open(q, 'w')))
        v.append(r)
    return float(10 * np.log10(sum(d * 10 ** (l / 10) for l, d in v) / sum(d for l, d in v)))
