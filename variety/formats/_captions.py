"""Shared parts of the vertical shorts: big word-by-word captions, the start point, the safe box and readable colours.

The narration files open with a presenter introduction, which a short must not have. A short story may therefore carry
"start_on": "exact words": the film opens there. begin() returns that second; render with  --from <that second>."""
import re
from variety.core import clamp, seg, lerp, out3, inout, house, hx, mix
from variety.story import norm

X0, X1, Y0, Y1 = 60, 900, 250, 1350          # everything that matters stays inside
VIS_Y1 = 1130                                # the picture ends here, captions follow
CX = (X0 + X1) / 2
MIN = 48

# ---------- start point ----------
def begin(story):
    """Second at which the short opens (0 without "start_on"); also moves the first beat there."""
    q = norm(story.get('start_on', '')).split(); t = 0.0
    if q:
        toks = [(n, w[1]) for w in story['words'] for n in norm(w[0]).split()]
        for i in range(len(toks) - len(q) + 1):
            if all(toks[i + j][0] == q[j] for j in range(len(q))): t = toks[i][1]; break
        else: raise ValueError(f"start_on words not found: {story['start_on']!r}")
    B = story['beats']; B[0]['t0'] = max(t, B[0]['t0'])
    if len(B) > 1 and B[1]['t0'] <= B[0]['t0']: raise ValueError('start_on must come before the second beat')
    return B[0]['t0']

def check(story, size, kinds, name):
    if size[0] >= size[1]: raise ValueError(f'{name} is a vertical format: use "size": "9:16"')
    if not story.get('beats'): raise ValueError(f'{name}: the story has no beats')
    for i, b in enumerate(story['beats']):
        if b.get('kind') not in kinds: raise ValueError(f"beat {i}: unknown kind {b.get('kind')!r}; {name} knows {', '.join(kinds)}")

def need(b, i, key, typ=str, mx=None):
    v = b.get(key)
    if not isinstance(v, typ) or v == '' or v == []: raise ValueError(f"beat {i} ({b['kind']}): {key!r} is missing or has the wrong type")
    if mx and len(v) > mx: raise ValueError(f"beat {i} ({b['kind']}): {key!r} is longer than {mx}: {v!r}")
    return v

# ---------- colour ----------
def lum(c):
    f = lambda v: v / 12.92 if v <= .03928 else ((v + .055) / 1.055) ** 2.4
    r, g, b = map(f, hx(c)[:3]); return .2126 * r + .7152 * g + .0722 * b
def contrast(a, b): x, y = sorted((lum(a), lum(b)), reverse=True); return (x + .05) / (y + .05)
def on(bg, *cands):
    """The candidate that reads best on bg."""
    return max(cands or ('#FFFFFF', '#10161F'), key=lambda c: contrast(c, bg))
def fit(col, bg, want=4.5):
    """col, darkened or lightened only as far as it must be to read on bg."""
    to = '#000000' if lum(bg) > .18 else '#FFFFFF'
    for k in range(11):
        c = mix(col, to, k / 10)
        if contrast(c, bg) >= want: return c
    return c
def roles(s):
    """Extra colour roles that hold on every ground: text and meaning colours on the page (b*) and on panels (p*)."""
    P, B = s['panel'], s['bg']; ink = on(P, s['ink'], s['deep'])
    good, bad = fit(s['good'], B), fit(s['warn'], B)
    if contrast(good, bad) < 1.25 and lum(good) < .12 and lum(B) > .18 and s['ground'] == 'solid': good, bad = '#FFFFFF', s['deep']      # a mid-tone page: meaning by light and dark
    return dict(s, pink=ink, pdim=fit(mix(ink, P, .4), P), pmain=fit(s['main'], P, 3.2), pwarn=fit('#D9480F', P), pgood=fit('#2E9E6B', P),
                bmain=fit(s['accent'], B, 3.2), bwarn=bad, bgood=good, bdim=fit(s['dim'], B),
                warnfill=mix('#D9480F', '#000000', .08), goodfill=mix('#2E9E6B', '#000000', .22),
                edge=mix(ink, P, .72))

# ---------- spoken forms -> what is written ----------
NUM = {w: i for i, w in enumerate('zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split())}
NUM.update({w: 10 * i for i, w in enumerate('_ _ twenty thirty forty fifty sixty seventy eighty ninety'.split()) if w != '_'})
PHRASES = {'d b two': 'DB2', 'd b 2': 'DB2', 'db two': 'DB2', 'db 2': 'DB2', 'sequel server': 'SQL SERVER', 'sql server': 'SQL SERVER', 's q l server': 'SQL SERVER',
           'power b i': 'Power BI', 'power bi': 'Power BI', 'burt': 'BIRT', 'cog noss': 'Cognos', 'cognoss': 'Cognos', 'post gres': 'POSTGRESQL', 'postgres': 'POSTGRESQL', 'postgresql': 'POSTGRESQL',
           'my sequel': 'MYSQL', 'mysql': 'MYSQL', 'oracle': 'ORACLE', 'db2': 'DB2', 'snowflake': 'SNOWFLAKE', 'c sharp': 'C#', 'dot net': '.NET', 'today function': 'TODAY function'}
PH = sorted(((k.split(), v) for k, v in PHRASES.items()), key=lambda x: -len(x[0]))

def _split(w): return re.match(r'^([^\w]*)(.*?)([^\w%#+]*)$', w, re.S).groups()
def written(words):
    """[(word, start, end)] as spoken -> [(text, start, end)] as it must be written. One item may cover several spoken words."""
    T = [(*_split(w), a, b) for w, a, b in words]; low = [t[1].lower().replace('-', ' ') for t in T]; out = []; i = 0; n = len(T)
    def put(txt, k): out.append((T[i][0] + txt + T[i + k - 1][2], T[i][3], T[i + k - 1][4])); return i + k
    open_ = lambda k: all(not T[i + j][2] for j in range(k - 1))      # no punctuation inside the phrase
    def value(j):
        p = low[j].split() if j < n else []
        if not p or any(x not in NUM for x in p): return None
        return sum(NUM[x] for x in p) if len(p) < 3 else None
    while i < n:
        hit = False
        for q, v in PH:
            k = 0; got = []
            while len(got) < len(q) and i + k < n: got += low[i + k].split(); k += 1
            if got == q and open_(k): i = put(v, k); hit = True; break
        if hit: continue
        v = value(i)
        if v is not None:
            if i + 2 < n and low[i + 1] == 'point' and value(i + 2) is not None and open_(3):
                k = 3; d = str(value(i + 2))
                while i + k < n and open_(k + 1) and value(i + k) is not None and value(i + k) < 10: d += str(value(i + k)); k += 1
                while i + k + 1 < n and open_(k + 2) and low[i + k] == 'point' and value(i + k + 1) is not None: d += f'.{value(i + k + 1)}'; k += 2
                i = put(f'{v}.{d}', k); continue
            if i + 2 < n and low[i + 1] == 'per' and low[i + 2] == 'cent' and open_(3): i = put(f'{v}%', 3); continue
            if i + 1 < n and low[i + 1] == 'percent' and open_(2): i = put(f'{v}%', 2); continue
        k = 0
        while i + k < n and re.fullmatch(r'[A-Z]', T[i + k][1]) and (k == 0 or not T[i + k - 1][2]): k += 1
        if k >= 2: i = put(''.join(T[i + j][1] for j in range(k)), k); continue
        i = put(house(T[i][1]), 1)
    return out

# ---------- captions ----------
class Captions:
    """look: 'pill' = a block slides from word to word; 'size' = the spoken word is larger and coloured; 'rule' = a bar runs under it."""
    def __init__(self, story, t0, sty, look='pill', y=1224, size=70, bg=None):
        self.look, self.y, self.size, self.end = look, y, size, story['total']; R = roles(sty)
        bg = bg or sty['bg']; self.bg = bg; self.ink = on(bg, sty['ink'], sty['deep'], '#FFFFFF')
        self.hot = fit(sty['accent'], bg, 4.5); 
        if contrast(self.hot, self.ink) < 1.6 and contrast('#FFFFFF', bg) >= 3: self.hot = '#FFFFFF'
        self.pill = fit(sty['accent'], bg, 3.2); self.pilltext = on(self.pill, '#FFFFFF', sty['deep'])
        self.L = None; W = [w for w in written(story['words']) if w[1] >= t0 - .02]; self.chunks = []; cur = []
        phrases = []
        for w in W:
            cur.append(w)
            if re.search(r'[.?!,;:]["”\')]*$', w[0]): phrases.append(cur); cur = []
        if cur: phrases.append(cur)
        merged = []
        for p in phrases:                                     # a single word joins its neighbour
            if merged and (len(p) == 1 or len(merged[-1]) == 1) and len(p) + len(merged[-1]) <= 5 and not re.search(r'[.?!]$', merged[-1][-1][0]): merged[-1] += p
            else: merged.append(list(p))
        for p in merged:
            def cost(j, k):
                seg_ = p[j:k]; ch = sum(len(w[0]) + 1 for w in seg_); lens = len(seg_)
                if ch > 34 and lens > 1: return 1e6
                return (lens - 3.6) ** 2 + (30 if lens == 1 and len(p) > 1 else 0) + (3 if seg_[-1][0].lower() in WEAK and k < len(p) else 0)
            best = [0.0] + [1e9] * len(p); frm = [0] * (len(p) + 1)
            for k in range(1, len(p) + 1):
                for j in range(max(0, k - 5), k):
                    c = best[j] + cost(j, k)
                    if c < best[k]: best[k], frm[k] = c, j
            cuts = []; k = len(p)
            while k: cuts.append((frm[k], k)); k = frm[k]
            for j, k in reversed(cuts): self.chunks.append([(re.sub(r'[.,;:]+$', '', w[0]), w[1], w[2]) for w in p[j:k]])
    def _layout(self, g):
        self.L = []
        for ch in self.chunks:
            s = self.size
            while True:
                sp = s * .36; ws = [g.width(w[0], s, True) for w in ch]; lines = [[0]]; tot = sum(ws) + sp * (len(ws) - 1)
                if tot <= X1 - X0 - 44: lines = [list(range(len(ch)))]
                else:                                         # two balanced lines
                    c = min(range(1, len(ch)), key=lambda c: max(sum(ws[:c]) + sp * (c - 1), sum(ws[c:]) + sp * (len(ch) - c - 1)), default=0)
                    lines = [list(range(c)), list(range(c, len(ch)))] if c else [[0]]
                wide = max(sum(ws[i] for i in l) + sp * (len(l) - 1) for l in lines)
                if (wide <= X1 - X0 - 44 and (len(lines) == 1 or s <= 60)) or s <= MIN: break
                s -= 2
            pos = []
            for r, l in enumerate(lines):
                x = CX - (sum(ws[i] for i in l) + sp * (len(l) - 1)) / 2; y = self.y + (r - (len(lines) - 1) / 2) * s * 1.16 + s * .36
                for i in l: pos.append((x, y, ws[i])); x += ws[i] + sp
            self.L.append((s, pos))
    def draw(self, g, t):
        if self.L is None: self._layout(g)
        k = -1
        for i, c in enumerate(self.chunks):
            if c[0][1] <= t + 1e-6: k = i
        if k < 0: return
        c = self.chunks[k]; s, pos = self.L[k]
        nx = self.chunks[k + 1][0][1] if k + 1 < len(self.chunks) else self.end
        if t > c[-1][2] + 1.2 and nx - c[-1][2] > 1.6: return
        i = max((j for j, w in enumerate(c) if w[1] <= t + 1e-6), default=0); p = seg(t, c[i][1], .13); x, y, w = pos[i]; pr = pos[i - 1] if i else pos[0]; p = p if i else 1.0
        if self.look == 'pill':
            same = abs(pr[1] - y) < 2; bx = lerp(pr[0], x, p) if same else x; bw = lerp(pr[2], w, p) if same else w
        elif self.look == 'rule':
            q = clamp((t - c[i][1]) / max(.12, c[i][2] - c[i][1])); g.rect(x, y + s * .16, w * out3(q), 9, self.hot, r=4)
        for j, (wd, (x, y, w)) in enumerate(zip(c, pos)):
            col = self.ink; al = .62 if j > i else 1.0; z = 1.0
            if j == i and self.look != 'pill': col = self.hot; z = 1 + (.07 * seg(t, wd[1], .1) if self.look == 'size' else 0)
            if z != 1: g.push(); g.move(x + w / 2, y - s * .3); g.zoom(z); g.text(wd[0], -w / 2, s * .3, s, col, True, a=al); g.pop()
            else: g.text(wd[0], x, y, s, col, True, a=al)
        if self.look == 'pill':                               # the block inverts whatever it covers
            y = pos[i][1]; g.rect(bx - 13, y - s * .84, bw + 26, s * 1.12, self.pill, r=14); g.push(); g.clip_rrect(bx - 13, y - s * .84, bw + 26, s * 1.12, 14)
            for wd, q in zip(c, pos):
                if abs(q[1] - y) < 2: g.text(wd[0], q[0], q[1], s, self.pilltext, True)
            g.pop()
WEAK = set('a an the of to in on for and or but with by from as at is are that this it its be if so not no every each into'.split())

def invented(g, sty, y=1342):
    g.text('Invented data', CX, y, MIN, fit(sty['dim'], sty['bg'], 4.5), align='c')
def bg_loop(t, period): return 6.283185307 * t / period
