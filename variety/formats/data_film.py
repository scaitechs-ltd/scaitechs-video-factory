"""The Data Film. One flock of dots (one per job, asset or record) carries the whole argument: it is never replaced,
only rearranged. Axes draw themselves, dots fly from one arrangement to the next, outliers get annotated, filters fade the rest.

How it works: every beat has a target state for all dots (position, radius, colour role). A frame blends the targets of the
beats still in motion, in screen space, so any t can be drawn alone. Everything that is not a dot is a list of simple
'furniture' items (text, line, card) with an entry time, which is also what the annotation placer reads to stay clear of them."""
import math
import numpy as np
from variety import core
from variety.core import clamp, lerp, seg, out3, rnd, mix
from variety.story import norm

NAME = 'data_film'; TITLE = 'The Data Film'
VERTICAL = True
_L = 'title (max 7 words), note (max 7 words), travel ("right"|"left"|"up"|"down"|false: camera flight to a new area), only {field: value} = use these marks and set the others aside'
_I = 'by (category field) OR items [[label, number], ...]'
KINDS = {
    'scatter':    f'loose cloud, or x and y (number fields) with x_label, y_label, optional limit {{"y": n, "label": str}}. {_L}',
    'bars':       f'dots pile into zero-based bars: {_I} (2-12), unit str, highlight label or list, tone "hi"|"warn". {_L}',
    'group':      f'dots gather in named clusters: {_I} (2-10), highlight, tone. {_L}',
    'matrix':     f'dots fill a grid of cells: cols (field, 2-8 values), rows (field, 1-7 values), highlight (a column). {_L}',
    'line':       f'dots string out along a zero-based trend: points [[label, number], ...] (2-24), unit str, highlight label. {_L}',
    'timeline':   f'dots stack along time: x (number field), ticks [[number, label], ...], lines {{"every": n, "start": n, "label": str}}, now {{"at": n, "label": str, "say": word that brings it in}}, lanes (field, 2-4 values), x_label. {_L}',
    'star_model': f'dots are the rows of the fact table, dimension tables around it: fact str, dims [str, ...] (1-6). {_L}',
    'table':      'adds one stand-alone table to the star model: name (max 3 words), value (max 3 words)',
    'filter':     'keeps the arrangement, fades the rest: where {field: value | [values] | ">n" | "<n"}, label (max 6 words), tone, keep true = others are set aside for the next beats, all true = everybody rejoins at the next arrangement; on a star_model also from (dimension), value (max 3 words), both true = filters run both ways (warning)',
    'callout':    'annotates dots: where {field: value} OR item (a bar or group label); without either the highlighted dots, else one typical dot; optional index (which match), text (max 7 words), note (max 7 words), tone "hi"|"warn", zoom 1.0-1.6',
    'total':      'a number: value, suffix, label (max 7 words), from (count-up start), of (whole), form "digits" (dots become the number) | "block". ' + _L,
}
TRAITS = dict(stage='chart', camera='pan', motion='flock rearranging', opening='a cloud of data already in the air', transition='morph')
DATA = 'story["data"] = {"n": 24-600, "name": "job", "seed": int, "fields": {field: [values] | {value: weight} | {"range": [a, b], "peak": m} | {"until_next": field, "every": n, "from": n, "times": n}}, "rows": [{explicit fields of the first marks}]}; story["source"] replaces the words "Invented data" when data is real'
LAYOUTS = ('scatter', 'bars', 'group', 'matrix', 'line', 'timeline', 'star_model', 'total')
BASE, HI, FADE, WARN = range(4)

def make(story, style, size): return Film(story, style, size)

# ---------- small helpers ----------
def nice(x):
    """Smallest 1, 2 or 5 x 10^k that is >= x."""
    if x <= 0: return 1
    e = math.floor(math.log10(x) + 1e-9)
    for m in (1, 2, 5, 10):
        if m * 10 ** e >= x * (1 - 1e-9): return m * 10.0 ** e
def fmt(v):
    if abs(v - round(v)) < 1e-6: return f'{int(round(v)):,}'
    return f'{v:,.2f}'.rstrip('0').rstrip('.')
def with_unit(v, u): return fmt(v) + (u if u in ('%', '') else ' ' + u)
def ticks_for(a, b, n=5):
    st = nice((b - a) / n); k = math.ceil(a / st - 1e-9); out = []
    while k * st <= b + st * 1e-6: out.append(k * st); k += 1
    return out
def smooth(p): return p ** 3 * (p * (6 * p - 15) + 10)
def plural(name, n): return name if n == 1 else name[:-1] + 'ies' if name.endswith('y') and name[-2:-1] not in 'aeiou' else name + 's'

class Marks:
    """The data behind the dots: one row per dot."""
    def __init__(self, d):
        if not isinstance(d, dict): raise ValueError('data must be an object: ' + DATA)
        rows = d.get('rows', []); self.n = n = int(d.get('n', max(240, len(rows)))); self.name = d.get('name', 'record'); self.f = {}
        if not 24 <= n <= 600: raise ValueError('data.n must be 24-600 dots')
        if len(rows) > n: raise ValueError('data.rows has more rows than data.n')
        rg = np.random.RandomState(int(d.get('seed', 1)) % 2 ** 31); F = d.get('fields', {})
        for k, v in F.items():
            if isinstance(v, dict) and 'until_next' in v: continue
            if isinstance(v, dict) and 'range' in v:
                a, b = map(float, v['range']); m = v.get('peak')
                if not a < b: raise ValueError(f'field {k!r}: range must be [low, high]')
                self.f[k] = rg.triangular(a, clamp(m, a, b), b, n) if m is not None else a + (b - a) * rg.permutation((np.arange(n) + .5) / n)
            else:
                w = v if isinstance(v, dict) else {x: 1 for x in v}
                if not w: raise ValueError(f'field {k!r} has no values')
                q = np.array(list(w.values()), float); q = q / q.sum() * n; c = np.floor(q).astype(int)
                for i in np.argsort(c - q)[:n - c.sum()]: c[i] += 1
                self.f[k] = rg.permutation(np.repeat(np.array([str(x) for x in w], object), c))
        for i, r in enumerate(rows):
            for k, v in r.items():
                num = isinstance(v, (int, float)) and not isinstance(v, bool)
                if k not in self.f: self.f[k] = np.full(n, np.nan) if num else np.full(n, '', object)
                if num != (self.f[k].dtype != object): raise ValueError(f'data.rows[{i}]: {k!r} mixes numbers and words')
                self.f[k][i] = v
        for k, v in F.items():
            if isinstance(v, dict) and 'until_next' in v:
                e = v['every']; self.f[k] = (e - np.mod(self.num(v['until_next']) - v.get('from', 0), e)) * v.get('times', 1)
        self.cats = {k: list(map(str, v)) for k, v in F.items() if not (isinstance(v, dict) and ('range' in v or 'until_next' in v))}
    def col(self, k):
        if k not in self.f: raise ValueError(f'unknown data field {k!r}; fields: {sorted(self.f)}')
        return self.f[k]
    def num(self, k):
        v = self.col(k)
        if v.dtype == object: raise ValueError(f'field {k!r} holds words, a number field is needed')
        return v
    def cat(self, k, on):
        v = self.col(k)
        if v.dtype != object: raise ValueError(f'field {k!r} holds numbers, a category field is needed')
        there = {x for x in v[on] if x}; o = [x for x in self.cats.get(k, []) if x in there]
        return v, o + sorted(there - set(o))
    def where(self, w):
        ok = np.ones(self.n, bool)
        if not isinstance(w, dict): raise ValueError('where must be {field: value}')
        for k, x in w.items():
            v = self.col(k)
            if isinstance(x, str) and x[:1] in '<>' and v.dtype != object:
                with np.errstate(invalid='ignore'): ok &= (v > float(x[1:])) if x[0] == '>' else (v < float(x[1:]))
            else: ok &= np.isin(v.astype(str), [str(y) for y in x]) if isinstance(x, list) else np.array([str(a) == str(x) for a in v]) if v.dtype == object else np.isclose(v, float(x))
        return ok

class State:
    """Where every dot wants to be after one beat."""
    def __init__(s, n): s.pos = np.zeros((n, 2)); s.rad = np.zeros(n); s.role = np.zeros(n, int); s.phase = np.full(n, -9.0)
    def copy(s): o = State(len(s.rad)); o.pos, o.rad, o.role, o.phase = s.pos.copy(), s.rad.copy(), s.role.copy(), s.phase.copy(); return o

class Film:
    def __init__(self, story, style, size):
        self.S = style; self.W, self.H = size; self.v = self.H > self.W; self.story = story
        self.m = core.G(16, 16)                                   # only measures text
        self.fs, self.fm, self.ft = (44, 48, 62) if self.v else (34, 38, 54)
        self.box = (70, 455, 1010, 1500) if self.v else (90, 215, 1830, 975)
        self.D = Marks(story.get('data', {})); n = self.D.n; self.total = story['total']
        self.colours(); self.words = [(x, w[1]) for w in story.get('words', []) for x in norm(w[0]).split()]
        self.seed = story.get('id', 'film'); self.source = story.get('source', 'Invented data')
        on = np.ones(n, bool); st = self.opening(); self.states = [st]; self.B = []; self.Ls = []; off = np.zeros(2); cam = (off, 1.0, self.mid())
        B = story['beats']
        if not B: raise ValueError('the story has no beats')
        if B[0].get('kind') not in LAYOUTS: self.layout(dict(kind='scatter', t0=-3.0, t1=0), on, off, 0)
        for k, b in enumerate(B):
            kind = b.get('kind')
            if kind not in KINDS: raise ValueError(f'beat {k}: unknown kind {kind!r}; use one of {", ".join(KINDS)}')
            try:
                for key, m in (('title', 7), ('note', 7), ('label', 7), ('text', 7)):
                    if len(str(b.get(key, '')).split()) > m: raise ValueError(f'{key} has more than {m} words: {b[key]!r}')
                if kind in LAYOUTS:
                    i = len(self.Ls); tr = b.get('travel', None if i % 3 != 2 else ('right', 'down', 'right', 'up')[i // 3 % 4])
                    if tr and i: off = off + np.array({'right': (1, 0), 'left': (-1, 0), 'down': (0, 1), 'up': (0, -1)}[tr]) * (self.W * 1.05, self.H * 1.05)
                    if b.get('only'):
                        on = on & self.D.where(b['only'])
                        if not on.any(): raise ValueError(f'no marks match {b["only"]}')
                    self.layout(b, on, off, k)
                else: on = getattr(self, 'do_' + kind)(b, on)
            except KeyError as e: raise ValueError(f'beat {k} ({kind}): missing or unknown {e}') from None
            except ValueError as e: raise ValueError(f'beat {k} ({kind}): {e}') from None
        for a, b in zip(self.Ls, self.Ls[1:]): a['out'] = b['t0']; a['fade'] = .35 if tuple(a['off']) == tuple(b['off']) else 1.3
        for i, a in enumerate(self.B): a['next'] = self.B[i + 1]['t0'] if i + 1 < len(self.B) else self.total
        for i, a in enumerate(self.B):                            # flight time: leave at least a second of hold
            if a['move']: a['dur'] = clamp((a['next'] - a['t0']) * .6, .75, 1.75)

    def colours(self):
        s = self.S; gr = s.get('ground'); bg = s['bg']
        base, hi, warn = s['main'], s['pop'], s['warn']
        if gr in ('night', 'blueprint'): base, hi = mix(s['main'], '#FFFFFF', .22), mix(s['pop'], '#FFFFFF', .22)
        if gr == 'solid': base, hi, warn = s['soft'], s['deep'], s['deep']
        fade = mix(bg, s['ink'], .17)
        self.C = [core.hx(c) for c in (base, hi, fade, warn)]
        self.panel_ink = s['deep'] if gr == 'solid' else s['ink']; self.panel_dim = mix(s['deep'], '#FFFFFF', .25) if gr == 'solid' else s['dim']
        self.axis = mix(bg, s['ink'], .45); self.hair = mix(bg, s['ink'], .14)

    def mid(self): x0, y0, x1, y1 = self.box; return ((x0 + x1) / 2, (y0 + y1) / 2)
    def w(self, s, size, bold=False): return self.m.width(core.house(str(s)), size, bold)
    def spoken(self, name, a, b):
        """The second at which these words are said between a and b, or None."""
        q = norm(name).split(); W = self.words
        for i in range(len(W) - len(q) + 1):
            if a <= W[i][1] < b and all(W[i + j][0].rstrip('s') == q[j].rstrip('s') for j in range(len(q))): return W[i][1]

    # ---------- furniture ----------
    def lines_of(self, s, width, size, bold=False, most=2, low=None):
        """Wrap into at most `most` lines, shrinking down to `low`; None when it does not fit."""
        low = low or self.fs
        while size >= low:
            L = self.m.wrap(s, size, width, bold)
            if len(L) <= most and max(self.w(l, size, bold) for l in L) <= width + 1: return L, size
            size -= 1
    def T(self, L, s, x, y, size=None, col='ink', bold=False, align='c', d=.5, hud=False, num=None, phase=None):
        size = size or self.fs; w = self.w(s, size, bold); bx = x - (w / 2 if align == 'c' else w if align == 'r' else 0)
        L['items'].append(dict(k='text', s=str(s), x=x, y=y, size=size, col=col, bold=bold, align=align, d=d, hud=hud, num=num, phase=phase, w=w, bx=bx))
        if not hud: L['boxes'].append((bx - 8, y - size, w + 16, size * 1.3))
    def Tl(self, L, lines, size, x, y, **kw):
        for i, s in enumerate(lines): self.T(L, s, x, y + i * size * 1.18, size, **kw)
    def Ln(self, L, pts, col='axis', lw=3, d=.2, dur=.7, dash=None, head=0, soft=False):
        L['items'].append(dict(k='line', pts=pts, col=col, lw=lw, d=d, dur=dur, dash=dash, head=head))
        if not soft:
            for a, b in zip(pts, pts[1:]):
                for q in np.linspace(0, 1, max(2, int(math.dist(a, b) / 30))): L['obst'].append((lerp(a[0], b[0], q), lerp(a[1], b[1], q)))

    # ---------- layouts ----------
    def layout(self, b, on, off, k):
        L = dict(b=b, kind=b['kind'], t0=b['t0'], t1=b['t1'], out=1e9, off=off, items=[], boxes=[], obst=[], subs=[], key='', on=on.copy(), cards=[], idle=[])
        prev = self.states[-1]; st = State(self.D.n); self.prev = prev; L['i'] = len(self.Ls)
        i = L['idx'] = np.flatnonzero(on); st.pos[:] = prev.pos; L['key'] = f'1 dot = 1 {self.D.name}'
        self.L = L
        if b.get('title'):
            f = self.lines_of(b['title'], self.W - 140 if self.v else 1080, self.ft, True, 2 if self.v else 1, 44 if not self.v else 50)
            if not f: raise ValueError(f'title is too long: {b["title"]!r}')
            self.Tl(L, *f, 70 if self.v else 90, 205 if self.v else 112, bold=True, align='l', d=.15, hud=True)
        if b.get('note'): L['subs'].append((b['t0'] + .3, b['note'], None, None))
        getattr(self, 'lay_' + b['kind'])(L, b, i, st)
        self.park(on, st); self.Ls.append(L); self.states.append(st)
        sty = ('order', 'x', 'centre', 'random')[int(rnd(self.seed, 'st', L['i']) * 3.99)]
        self.B.append(self.anim(b, 1.75, st, sty, cam=(off, 1.0, self.mid()), move=True, bend=(.16, -.2, .1, -.12)[L['i'] % 4]))

    def anim(self, b, dur, st, sty='order', cam=None, move=False, bend=0., wait=0.):
        """Per-dot delays 0..1 for the flight into state st."""
        n = self.D.n; r = np.array([rnd(self.seed, len(self.B), j) for j in range(n)])
        key = {'order': st.phase, 'x': self.states[-2].pos[:, 0], 'centre': -np.hypot(*(self.states[-2].pos - self.mid()).T), 'random': r}[sty]
        q = np.argsort(np.argsort(key, kind='stable'), kind='stable') / max(1, n - 1)
        return dict(t0=b['t0'], dur=dur, delay=.8 * q + .2 * r, bend=bend * (.5 + r), L=self.Ls[-1], cam=cam or self.B[-1]['cam'], move=move, wait=wait, st=st)

    def park(self, on, st):
        """Dots that were set aside wait in a small block under the key: the flock is never thrown away."""
        o = np.flatnonzero(~on)
        if not len(o): return
        c = 40; s = 8; x1 = self.W - (70 if self.v else 90); y0 = 376 if self.v else 132
        for j, i in enumerate(o): st.pos[i] = (x1 - 4 - (j // 6) * s, y0 + (j % 6) * s)
        st.rad[o] = -2.8; st.role[o] = BASE; st.phase[o] = -9           # negative radius marks a screen-fixed dot
        x = x1 - math.ceil(len(o) / 6) * s - 14
        self.L['items'].append(dict(k='text', s=f'{len(o)} set aside', x=x, y=y0 + 34, size=self.fs, col='dim', bold=False, align='r', d=.4, hud=True, num=None, phase=None, w=0, bx=0))
        self.L['aside'] = x - self.w(f'{len(o)} set aside', self.fs)

    def opening(self):
        """The first frame is already full: the cloud covers the whole picture, in one of four shapes chosen by the story id."""
        n = self.D.n; s = State(n); k = np.arange(n); u = np.mod(.5 + k * .7548776662, 1); v = np.mod(.5 + k * .5698402910, 1); W, H = self.W, self.H; c = int(rnd(self.seed, 'open') * 3.99)
        if c == 0: s.pos = np.c_[u * W, v * H]
        elif c == 1: a = k * 2.39996; r = np.sqrt((k + .5) / n); s.pos = np.c_[W / 2 + r * np.cos(a) * W * .5, H / 2 + r * np.sin(a) * H * .5]
        elif c == 2: s.pos = np.c_[u * W, H * (.5 + .3 * np.sin(u * 7) + (v - .5) * .34)]
        else: s.pos = np.c_[u * W, H * (.12 + .8 * v ** 2)]
        s.pos += np.array([[rnd(self.seed, j, 'a') - .5, rnd(self.seed, j, 'b') - .5] for j in range(n)]) * 90
        s.rad = 7 + 6 * np.mod(k * .381966, 1); return s

    def fill(self, st, idx, pos, rad, role=BASE, phase=0.):
        """Send marks idx to the slots pos, keeping their present left-to-right, bottom-to-top order so that paths stay calm."""
        idx = np.asarray(idx, int); pos = np.asarray(pos, float).reshape(-1, 2); p = self.prev.pos[idx]
        a = idx[np.lexsort((p[:, 0], -np.round(p[:, 1] / 60)))]; m = min(len(a), len(pos))
        st.pos[a[:m]] = pos[:m]; st.rad[a[:m]] = rad; st.role[a[:m]] = role; st.phase[a[:m]] = phase if np.isscalar(phase) else np.asarray(phase)[:m]
        if m < len(a): st.pos[a[m:]] = pos[-1] if m else self.mid()
        return a[:m]

    def series(self, b, i, lo, hi):
        """[(label, value, marks)], dot value, unit: from a data field or from explicit numbers."""
        unit = b.get('unit', '')
        if b.get('by'):
            v, C = self.D.cat(b['by'], i); S = [(c, float((v[i] == c).sum()), i[v[i] == c]) for c in C]; per = 1.0; unit = ''
        else:
            it = b['items']; S = []; val = [float(x[1]) for x in it]
            if min(val, default=0) < 0 or not sum(val): raise ValueError('items need positive numbers')
            c = [m * 10.0 ** e for e in range(-3, 9) for m in (1, 2, 5) if len(i) >= sum(max(1, round(x / (m * 10.0 ** e))) if x else 0 for x in val)]
            if not c: raise ValueError('not enough dots for these items')
            good = [p for p in c if all(abs(round(x / p) * p - x) <= .02 * x for x in val) and sum(val) / p >= min(40, len(i) / 3)]
            per = max(good) if good else c[0]; p = self.prev.pos[i]; q = list(i[np.lexsort((p[:, 1], np.round(p[:, 0] / 40)))])
            for (lab, _), x in zip(it, val): m = max(1, round(x / per)) if x else 0; S.append((str(lab), x, np.array(q[:m], int))); q = q[m:]
        if not lo <= len(S) <= hi: raise ValueError(f'needs {lo}-{hi} categories, got {len(S)}')
        if not b.get('by'): self.L['key'] = '1 dot = ' + (with_unit(per, unit) if unit == '%' else f'{fmt(per)} {unit or self.D.name}'); self.L['spare'] = True
        self.L['sets'] = {c: m for c, _, m in S}; return S, per, unit
    def role(self, b, lab):
        h = b.get('highlight', []); h = [h] if isinstance(h, str) else h
        return (WARN if b.get('tone') == 'warn' else HI) if lab in [str(x) for x in h] else BASE

    def lay_scatter(self, L, b, i, st):
        x0, y0, x1, y1 = self.box; m = len(i)
        if not b.get('x') and not b.get('y'):
            u = np.mod(.5 + np.arange(m) * .7548776662, 1); v = np.mod(.5 + np.arange(m) * .5698402910, 1)
            r = clamp(.2 * math.sqrt((x1 - x0) * (y1 - y0) / m), 6, 26); p = np.c_[lerp(x0 + 30, x1 - 30, u), lerp(y0 + 20, y1 - 20, v)]
            self.fill(st, i, p[np.lexsort((p[:, 0], -np.round(p[:, 1] / 60)))], r); st.phase[i] = (st.pos[i, 0] - x0) / (x1 - x0); return
        X, Y = self.D.num(b['x']), self.D.num(b['y']); i = i[~np.isnan(X[i]) & ~np.isnan(Y[i])]
        if not len(i): raise ValueError('no marks have both values')
        lim = b.get('limit'); fx = self.axis_y(L, float(np.min(Y[i])), max(float(np.max(Y[i])), lim['y'] if lim else -1e9), b.get('y_label', ''))
        ax0, ybase, top, ya, yb = fx; xa, xb = float(X[i].min()), float(X[i].max())
        T = b.get('ticks') or [(t, fmt(t)) for t in ticks_for(xa, xb, 4 if self.v else 7)]
        xa, xb = min([xa] + [t[0] for t in T]), max([xb] + [t[0] for t in T]); px = lambda v: lerp(ax0 + 34, x1 - 30, (v - xa) / ((xb - xa) or 1))
        self.axis_x(L, [(px(t), s) for t, s in T], ax0, x1, ybase, b.get('x_label', '')); py = lambda v: lerp(ybase, top, (v - ya) / (yb - ya))
        r = clamp(.18 * math.sqrt((x1 - ax0) * (ybase - top) / len(i)), 8, 22)
        st.pos[i] = np.c_[px(X[i]), py(Y[i])]; st.rad[i] = r; st.phase[i] = (st.pos[i, 0] - x0) / (x1 - x0)
        if lim:
            y = py(lim['y']); self.Ln(L, [(ax0, y), (x1, y)], 'ink', 3, .9, .8, dash=[14, 9])
            s = lim.get('label', ''); w = self.w(s, self.fs, True)
            L['cards'].append(dict(x=x1 - w - 28, y=y - self.fs * 1.55, w=w + 28, h=self.fs * 1.4, lines=[(s, self.fs, True)], d=1.3, plain=True)); L['boxes'].append((x1 - w - 28, y - self.fs * 1.55, w + 28, self.fs * 1.4))

    def axis_y(self, L, lo, hi, label, unit='', most=5, foot=None):
        """Vertical value axis starting at zero (unless the data is far from it or negative); returns its geometry."""
        x0, y0, x1, y1 = self.box; lo = 0.0 if lo >= 0 else lo; tk = ticks_for(lo, hi, most); st = tk[1] - tk[0] if len(tk) > 1 else 1
        if tk[0] > lo + 1e-9: tk.insert(0, tk[0] - st)
        vt = max(hi, tk[-1])
        gw = max(self.w(with_unit(t, unit), self.fs) for t in tk) + 18; ybase = y1 - (foot or self.fs * 2.75); top = y0 + (self.fs * 1.7 if label else 24)
        if label: self.T(L, label, x0, y0 + self.fs * .8, col='dim', align='l', d=.3)
        for j, t in enumerate(tk):
            y = lerp(ybase, top, (t - tk[0]) / (vt - tk[0])); self.T(L, with_unit(t, unit), x0 + gw - 18, y + self.fs * .35, col='dim', align='r', d=.25 + j * .07)
            self.Ln(L, [(x0 + gw, y), (x1, y)], 'axis' if j == 0 else 'hair', 3 if j == 0 else 2, .1 + j * .07, .8, soft=j > 0)
        return x0 + gw, ybase, top, tk[0], vt
    def axis_x(self, L, T, x0, x1, y, label):
        ws = [self.w(s, self.fs) for _, s in T]; at = [clamp(x, x0 + w / 2 - 20, x1 - w / 2) for (x, _), w in zip(T, ws)]
        k = next((k for k in range(1, len(T) + 1) if all(at[j + k] - at[j] >= (ws[j] + ws[j + k]) / 2 + 14 for j in range(0, len(T) - k, k))), 1)   # label every k-th tick when crowded
        for j, (x, s) in enumerate(T):
            self.Ln(L, [(x, y), (x, y + 10)], 'axis', 3, .3 + j * .04, .3)
            if j % k == 0: self.T(L, s, at[j], y + 16 + self.fs, col='dim', d=.35 + j * .04)
        if label: self.T(L, label, x1, y + 20 + self.fs * 2.15, col='dim', align='r', d=.7)

    def lay_bars(self, L, b, i, st):
        S, per, unit = self.series(b, i, 2, 12); x0, y0, x1, y1 = self.box; n = len(S); vm = max(v for _, v, _ in S); q = [len(m) for *_, m in S]
        slot = (x1 - x0 - 90) / n; labs = [self.lines_of(s, slot - 18, self.fm) for s, *_ in S]; flat = self.v or n > 8 or any(l is None for l in labs)
        if not flat:
            labs = [self.lines_of(s, slot - 18, min(l[1] for l in labs)) for s, *_ in S]
            two = max(len(l[0]) for l in labs); foot = 24 + self.fm * 1.2 * two; H = y1 - foot - y0 - self.fm * 1.4
            s, c = max((min(H / math.ceil(max(q) / c), slot * .72 / c, 62), c) for c in range(1, 26)); ax0, yb, top, _, tb = self.axis_y(L, 0, vm, '', unit, 5, foot)
            top = yb - tb / per / c * s                           # one row of c dots is c x per units high, so heights stay true
            self.retick(L, ax0, x1, yb, top, tb, unit); slot = (x1 - ax0) / n
            for j, (lab, v, idx) in enumerate(S):
                cx = ax0 + (j + .5) * slot; k = np.arange(len(idx)); row = k // c
                self.fill(st, idx, np.c_[cx + (k % c - (c - 1) / 2) * s, yb - 3 - (row + .5) * s], s * .43, self.role(b, lab), (j + row / (row.max() + 1 if len(row) else 1) * .8) / n)
                self.Tl(L, *labs[j], cx, yb + 14 + labs[j][1], d=.35 + j * .06, phase=(j + .4) / n)
                self.T(L, with_unit(v, unit), cx, yb - math.ceil(len(idx) / c) * s - 16, self.fm + 6, bold=True, d=1.0 + j * .06, num=(0, v, unit))
            return
        L['flat'] = True; gut = 0 if self.v else 430; h = (y1 - y0) / n; lab = [self.lines_of(s, (x1 - x0 - 20) if self.v else gut - 24, self.fm, False, 1 if self.v or h < 84 else 2) for s, *_ in S]
        if any(l is None for l in lab): raise ValueError('a bar label is too long, shorten it')
        vw = max(self.w(with_unit(v, unit), self.fm + 4, True) for _, v, _ in S) + 30; Wd = x1 - x0 - gut - vw; th = h - (self.fm * 1.35 if self.v else 0)
        s, c = max((min(Wd / math.ceil(max(q) / c), th * .8 / c, 56), c) for c in range(1, 26)); bx = x0 + gut
        h = min(h, c * s / .7 + (self.fm * 1.35 if self.v else 0) + 40); y0 += (y1 - y0 - h * n) * (.3 if self.v else .5)
        self.Ln(L, [(bx, y0), (bx, y0 + h * n)], 'axis', 3, .1, .8)
        for j, (name, v, idx) in enumerate(S):
            top = y0 + j * h; cy = top + (self.fm * 1.35 + (h - self.fm * 1.35) * .45 if self.v else h / 2); k = np.arange(len(idx)); row = k // c
            self.fill(st, idx, np.c_[bx + 4 + (row + .5) * s, cy + ((c - 1) / 2 - k % c) * s], s * .43, self.role(b, name), (j + row / (row.max() + 1 if len(row) else 1) * .8) / n)
            ls, sz = lab[j]; y = top + self.fm if self.v else cy + sz * .35 - (len(ls) - 1) * sz * .59
            self.Tl(L, ls, sz, bx + 14 if self.v else bx - 22, y, align='l' if self.v else 'r', d=.35 + j * .06, phase=(j + .4) / n)
            self.T(L, with_unit(v, unit), bx + 18 + math.ceil(len(idx) / c) * s, cy + self.fm * .4, self.fm + 4, bold=True, align='l', d=1.0 + j * .06, num=(0, v, unit))
    def retick(self, L, ax0, x1, yb, top, tb, unit):
        """Replace the provisional axis by one that matches the dot size exactly."""
        L['items'] = [t for t in L['items'] if t.get('hud')]; L['boxes'] = []; L['obst'] = []; y0 = self.box[1]
        tk = ticks_for(0, tb, 5)
        for j, t in enumerate(tk):
            y = lerp(yb, top, t / tb)
            if y < y0 - 6: break
            self.T(L, with_unit(t, unit), ax0 - 18, y + self.fs * .35, col='dim', align='r', d=.2 + j * .07)
            self.Ln(L, [(ax0, y), (x1, y)], 'axis' if j == 0 else 'hair', 3 if j == 0 else 2, .1 + j * .07, .8, soft=j > 0)

    def grid_for(self, n, w, h, foot):
        """Columns x rows for n cells, giving the largest usable square."""
        return max((min(w / c, h / math.ceil(n / c) - foot), -c) for c in range(1, n + 1))
    def lay_group(self, L, b, i, st):
        S, per, unit = self.series(b, i, 2, 10); x0, y0, x1, y1 = self.box; n = len(S); foot = self.fm * 2.7
        best, c = self.grid_for(n, x1 - x0, y1 - y0, foot); c = -c; R = math.ceil(n / c); ch = min((y1 - y0) / R, best * 1.12 + foot); y0 += (y1 - y0 - ch * R) * (.35 if self.v else .5)
        s = min(best * .47 / (.56 * math.sqrt(max(len(m) for *_, m in S)) + .35), 74)
        for j, (lab, v, idx) in enumerate(S):
            row = j // c; inrow = min(c, n - row * c); cx = (x0 + x1) / 2 + (j % c - (inrow - 1) / 2) * (x1 - x0) / c; cy = y0 + row * ch + (ch - foot) / 2
            m = len(idx); k = np.arange(m); r = s * .56 * np.sqrt(k + .5) if m > 1 else np.zeros(m); p = np.c_[cx + r * np.cos(k * 2.39996), cy + r * np.sin(k * 2.39996)]
            f = self.lines_of(lab, (x1 - x0) / c - 24, self.fm, False, 1)
            if not f: raise ValueError(f'group label is too long: {lab!r}')
            self.fill(st, idx, p, s * .42, self.role(b, lab), (j + .5 * k / max(1, m)) / n); y = min(cy + s * .56 * math.sqrt(m) + s * .5, y0 + (row + 1) * ch - foot) + self.fm * 1.1
            self.T(L, with_unit(v, unit), cx, y, self.fm + 8, bold=True, d=.9 + j * .07, num=(0, v, unit)); self.T(L, f[0][0], cx, y + f[1] * 1.25, f[1], d=.5 + j * .07, phase=(j + .3) / n)

    def lay_matrix(self, L, b, i, st):
        vc, C = self.D.cat(b['cols'], i); vr, R = self.D.cat(b['rows'], i); x0, y0, x1, y1 = self.box
        if not 2 <= len(C) <= 8 or not 1 <= len(R) <= 7: raise ValueError('cols needs 2-8 values and rows 1-7')
        gw = max(self.w(r, self.fs) for r in R) + 30; hh = self.fm * 1.6; cw = (x1 - x0 - gw) / len(C); ch = min((y1 - y0 - hh) / len(R), cw * 2.2 if self.v else 1e9); y0 += .3 * max(0, y1 - y0 - hh - ch * len(R)); mx = max(((vc[i] == c) & (vr[i] == r)).sum() for c in C for r in R)
        s, c0 = max((min((cw - 30) / c, (ch - 26) / math.ceil(mx / c), 46), c) for c in range(1, 30))
        f = [self.lines_of(c, cw - 10, self.fm, False, 1) for c in C]
        if any(q is None for q in f): raise ValueError('a column name is too long')
        for a, c in enumerate(C):
            ro = self.role(b, c); self.T(L, c, x0 + gw + (a + .5) * cw, y0 + self.fm * .95, min(q[1] for q in f), bold=ro != BASE, d=.2 + a * .06, phase=(a + .5) / len(C))
            for d, r in enumerate(R):
                if a == 0: self.T(L, r, x0 + gw - 24, y0 + hh + (d + .5) * ch + self.fs * .35, col='dim', align='r', d=.3 + d * .06)
                L['items'].append(dict(k='cell', x=x0 + gw + a * cw + 5, y=y0 + hh + d * ch + 5, w=cw - 10, h=ch - 10, d=.1 + (a + d) * .05, dur=.4, hot=ro != BASE))
                idx = i[(vc[i] == c) & (vr[i] == r)]; k = np.arange(len(idx)); rows = math.ceil(len(idx) / c0); wd = min(len(idx), c0)
                self.fill(st, idx, np.c_[x0 + gw + (a + .5) * cw + (k % c0 - (wd - 1) / 2) * s, y0 + hh + (d + .5) * ch + (k // c0 - (rows - 1) / 2) * s], s * .42, ro, (a + d / len(R)) / len(C))

    def lay_line(self, L, b, i, st):
        P = b['points']; unit = b.get('unit', ''); x0, y0, x1, y1 = self.box
        if not 2 <= len(P) <= 24: raise ValueError('points needs 2-24 entries')
        V = [float(p[1]) for p in P]; ax0, yb, top, a, z = self.axis_y(L, min(V), max(V) * 1.08 if max(V) > 0 else 0, b.get('y_label', ''), unit); L['key'] = ''; L['spare'] = True
        X = [lerp(ax0 + 60, x1 - 60, k / (len(P) - 1)) for k in range(len(P))]; Y = [lerp(yb, top, (v - a) / (z - a)) for v in V]; pts = list(zip(X, Y))
        self.axis_x(L, [(x, str(p[0])) for x, p in zip(X, P)], ax0, x1, yb, b.get('x_label', '')); self.Ln(L, pts, 'base', 4, .7, 1.4)
        d = np.r_[0, np.cumsum([math.dist(p, q) for p, q in zip(pts, pts[1:])])]; m = len(i); m2 = min(m, max(len(P), int(d[-1] / 17))); r = clamp(d[-1] / m2 * .36, 5, 11); u = np.linspace(0, d[-1], m2)[np.arange(m) * m2 // m]; own = np.r_[True, np.diff(np.arange(m) * m2 // m) > 0]
        i = i[np.argsort(self.prev.pos[i, 0], kind='stable')]; st.pos[i] = np.c_[np.interp(u, d, X), np.interp(u, d, Y)]; st.rad[i] = np.where(own, r, 0); st.phase[i] = u / d[-1]
        for k, dd in enumerate(d): st.rad[i[np.argmin(abs(u - dd))]] = 15; st.pos[i[np.argmin(abs(u - dd))]] = pts[k]
        show = {0, len(P) - 1, int(np.argmax(V)), int(np.argmin(V))} | {k for k, p in enumerate(P) if self.role(b, str(p[0])) != BASE}
        if len(P) <= (6 if self.v else 9): show = set(range(len(P)))
        for k in sorted(show):
            j = i[np.argmin(abs(u - d[k]))]; st.role[j] = self.role(b, str(P[k][0])); low = 0 < k < len(P) - 1 and Y[k] > max(Y[k - 1], Y[k + 1]) and Y[k] < yb - 90
            self.T(L, with_unit(V[k], unit), X[k], Y[k] + (self.fm + 34 if low else -34), self.fm + 4, bold=True, d=.9 + k * .8 / len(P), phase=k / (len(P) - 1))

    def lay_timeline(self, L, b, i, st):
        X = self.D.num(b['x']); i = i[~np.isnan(X[i])]; x0, y0, x1, y1 = self.box
        if not len(i): raise ValueError('no marks on this timeline')
        T = [(float(t), str(s)) for t, s in b.get('ticks') or [(t, fmt(t)) for t in ticks_for(X[i].min(), X[i].max(), 5 if self.v else 9)]]; lanes = [None]; gx = x0
        if b.get('lanes'):
            v, lanes = self.D.cat(b['lanes'], i)
            if not 2 <= len(lanes) <= 4: raise ValueError('lanes needs 2-4 values')
            gx = x0 + (0 if self.v else max(self.w(s, self.fm, True) for s in lanes) + 36)
        now, ln = b.get('now'), b.get('lines'); ev = ([now['at']] if now else [])
        xa, xb = min([X[i].min()] + [t[0] for t in T] + ev), max([X[i].max()] + [t[0] for t in T] + ev); px = lambda v: lerp(gx + 34, x1 - 34, (v - xa) / ((xb - xa) or 1))
        yb = y1 - self.fs * (2.75 if b.get('x_label') else 1.7); head = y0 + (self.fs * 1.7 if now or ln else 0); lh = (yb - head) / len(lanes); lab_h = self.fm * 1.6 if self.v and lanes[0] else 0
        s = 84.0
        while True:                                               # largest dot whose piles still fit
            ok, out = True, []
            for j, c in enumerate(lanes):
                idx = i if c is None else i[v[i] == c]; idx = idx[np.argsort(X[idx], kind='stable')]; last = []; lev = []
                for x in px(X[idx]):
                    for q, e in enumerate(last):
                        if x - e >= s * .98: last[q] = x; lev.append(q); break
                    else: last.append(x); lev.append(len(last) - 1)
                out.append((idx, np.array(lev))); ok &= (len(last) + .3) * s <= (lh - lab_h) * .92
            if ok or s < 8: break
            s *= .93
        for j, (idx, lev) in enumerate(out):
            base = head + (j + 1) * lh; st.pos[idx] = np.c_[px(X[idx]), base - 4 - (lev + .5) * s]; st.rad[idx] = s * .44; st.phase[idx] = (st.pos[idx, 0] - x0) / (x1 - x0)
            self.Ln(L, [(gx, base), (x1, base)], 'axis', 4 if j == len(out) - 1 else 2, .05, .9)
            if lanes[j]: self.T(L, lanes[j], x0, base - lh + self.fm * 1.3 if self.v else base - lh * .42, self.fm, bold=True, align='l', d=.4 + j * .2)
        self.axis_x(L, [(px(t), s_) for t, s_ in T], gx, x1, yb, b.get('x_label', ''))
        if ln:
            q = ln.get('start', xa); first = True
            while q <= xb + 1e-9:
                self.Ln(L, [(px(q), yb), (px(q), head - 4)], 'hi', 4, .5 + .13 * (q - xa) / ln['every'], .35, soft=True)
                if first and ln.get('label'): self.T(L, ln['label'], px(q) - 2, head - 16, align='l', bold=True, d=.8); first = False
                q += ln['every']
        if now:
            x = px(now['at']); self.Ln(L, [(x, yb), (x, head - 4)], 'ink', 4, 0, .6); w = self.w(now.get('label', ''), self.fs, True); at = self.spoken(now['say'], b['t0'], b['t0'] + 12) if now.get('say') else None; at = at - b['t0'] if at is not None else 1.0
            self.T(L, now.get('label', ''), clamp(x, x0 + w / 2, x1 - w / 2), head - 16, bold=True, d=at + .3); L['items'][-2]['d'] = at

    def lay_star_model(self, L, b, i, st):
        dims = [str(d) for d in b['dims']]; n = len(dims); x0, y0, x1, y1 = self.box
        if not 1 <= n <= 6: raise ValueError('dims needs 1-6 tables')
        m = len(i); side = 340 if self.v else 480; cx, cy = (540, 915) if self.v else (960, 588); c = math.ceil(math.sqrt(m)); s = min(side / c, 74); k = np.arange(m); rows = math.ceil(m / c); hw, hh = c * s / 2, rows * s / 2
        self.fill(st, i, np.c_[cx + (k % c - (c - 1) / 2) * s, cy - (k // c - (rows - 1) / 2) * s], s * .4, BASE, (k % c + k // c) / (2 * c)); L['fact'] = (cx - hw - 18, cy - hh - 18, 2 * hw + 36, 2 * hh + 36)
        L['items'].append(dict(k='frame', x=cx - hw - 18, y=cy - hh - 18, w=2 * hw + 36, h=2 * hh + 36, d=.9, dur=.8)); fx, fy, fw, fh = L['fact']
        name = str(b.get('fact', plural(self.D.name, 2).capitalize())); 
        if self.v: f = self.lines_of(name, fx - x0 - 24, self.fm + 6, True, 4, 40); self.need(f, name); self.Tl(L, *f, fx - 24, cy + 16 - (len(f[0]) - 1) * f[1] * .59, bold=True, align='r', d=.8)
        else: self.T(L, name, cx, fy - 18, self.fm + 6, bold=True, d=.8)
        L['tables'] = []
        for j, d in enumerate(dims):
            if self.v: top = (n + 1) // 2; up = j < top; q = j if up else j - top; tot = top if up else n - top; w = (x1 - x0 - 24 * (tot - 1)) / max(tot, 2); X = 540 + (q - (tot - 1) / 2) * (w + 24); Y = 530 if up else 1275; h = 150; ln = [(X, Y + (h / 2 if up else -h / 2)), (lerp(X, cx, .78), fy if up else fy + fh)]
            else:
                left = j % 2 == 0; tot = (n + 1) // 2 if left else n // 2; q = j // 2; w, h = 400, 200; X = x0 + w / 2 if left else x1 - w / 2; Y = cy + (q - (tot - 1) / 2) * (280 if tot == 3 else 420); Y = clamp(Y, y0 + h / 2, y1 - h / 2)
                ln = [(X + (w / 2 if left else -w / 2), Y), (fx if left else fx + fw, cy + (Y - cy) * .42)]
            f = self.lines_of(d, w - 36, self.fm + 2, True, 1)
            if not f: raise ValueError(f'table name is too long: {d!r}')
            nx = next((z['t0'] for z in self.story['beats'] if z['t0'] > b['t0'] and z['kind'] in LAYOUTS), self.total); at = self.spoken(d, b['t0'], min(nx, b['t0'] + 14)); at = at - b['t0'] if at is not None else .9 + j * .35
            L['tables'].append(dict(name=f[0][0], size=f[1], x=X - w / 2, y=Y - h / 2, w=w, h=h, at=max(at, .7), line=ln, j=j)); L['boxes'].append((X - w / 2, Y - h / 2, w, h))
            for q in np.linspace(0, 1, 14): L['obst'].append((lerp(ln[0][0], ln[1][0], q), lerp(ln[0][1], ln[1][1], q)))
        L['star'] = []

    def lay_total(self, L, b, i, st):
        v = float(b['value']); suf = b.get('suffix', ''); txt = with_unit(v, suf) if suf == '%' else fmt(v) + suf; x0, y0, x1, y1 = self.box; m = len(i); lab = b.get('label', ''); fr = float(b.get('from', 0))
        form = b.get('form') or ('digits' if len(txt) <= 5 and m >= 55 * len(txt.replace(',', '')) else 'block')
        if form not in ('digits', 'block'): raise ValueError('form must be digits or block')
        if form == 'digits':
            foot = self.fm * 3 if lab else 0; g = core.G(1000, 400); g.clear('#000000'); g.text(txt, 500, 330, 380 if len(txt) < 4 else 1180 / len(txt), '#FFFFFF', True, align='c'); im = g.bgr()[:, :, 0] > 128
            ys, xs = np.nonzero(im); bx, by, bw, bh = xs.min(), ys.min(), np.ptp(xs) + 1, np.ptp(ys) + 1; z = min((x1 - x0) / bw, (y1 - y0 - foot) / bh); best = None
            for s in np.arange(60, 9, -.5):                       # finest dot grid that the flock can fill
                gx, gy = np.meshgrid(np.arange(s * .5, bw * z, s), np.arange(s * .5, bh * z, s)); ok = im[(by + gy / z).astype(int).clip(0, 399), (bx + gx / z).astype(int).clip(0, 999)]; p = np.c_[gx[ok], gy[ok]]
                if len(p) > m: break
                best = (p, s)
            p, s = best; p = p + [(x0 + x1 - bw * z) / 2, y0 + (y1 - y0 - foot - bh * z) / 2]; a = np.lexsort((p[:, 0], -p[:, 1])); self.fill(st, i, p[a], s * .45, HI if b.get('tone') else BASE); st.phase[i] = (st.pos[i, 0] - x0) / (x1 - x0); L['key'] = ''; L['spare'] = True
            L['boxes'].append((*p.min(0), *np.ptp(p, 0)))
            if lab: f = self.lines_of(lab, x1 - x0, self.fm + 12, True, 1); self.need(f, lab); self.Tl(L, *f, (x0 + x1) / 2, p[:, 1].max() + self.fm * 2.4, bold=True, d=.8)
            return
        whole = float(b.get('of', 100 if suf == '%' else 0)); per = 1.0
        while max(whole, v) / per > m: per = nice(per * 1.5)
        lit = int(round(v / per)); cnt = int(round(whole / per)) if whole else m
        if suf == '%' or per > 1 or b.get('of'): L['key'] = f'1 dot = {with_unit(per, suf) if suf == "%" else fmt(per) + " " + self.D.name}'; L['spare'] = True
        w, h = (x1 - x0, (y1 - y0) * .6) if self.v else ((x1 - x0) * .52, y1 - y0 - 60); c = min(range(1, cnt + 1), key=lambda q: -min(w / q, h / math.ceil(cnt / q))) if suf != '%' else 10
        s = min(w / c, h / math.ceil(cnt / c), 104); rows = math.ceil(cnt / c); ox, oy = ((540 - c * s / 2, y0 + 440) if self.v else (x1 - w / 2 - c * s / 2, (y0 + y1) / 2 - rows * s / 2)); k = np.arange(cnt)
        role = np.where(k < lit, HI if cnt > lit else BASE, FADE); a = self.fill(st, i, np.c_[ox + (k % c + .5) * s, oy + (k // c + .5) * s], s * .41, role[:min(cnt, m)], k / cnt)
        big = 300 if not self.v else 280; lx = x0 if not self.v else 540; al = 'c' if self.v else 'l'; lw = x1 - x0 if self.v else (x1 - x0) * .42
        while max(self.w(txt, big, True), self.w(with_unit(fr, suf) if suf == '%' else fmt(fr) + suf, big, True)) > lw: big -= 5
        ty = y0 + 250 if self.v else (y0 + y1) / 2 + big * .2; self.T(L, txt, lx, ty, big, bold=True, align=al, d=.2, num=(fr, v, suf))
        if lab: f = self.lines_of(lab, lw, self.fm + 6, False, 2); self.need(f, lab); self.Tl(L, *f, lx, ty + self.fm * 1.75, align=al, d=.6)
    def need(self, f, s):
        if not f: raise ValueError(f'text is too long: {s!r}')

    # ---------- beats that keep the arrangement ----------
    def do_filter(self, b, on):
        L = self.Ls[-1]; st = self.states[-1].copy(); t = b['t0']; tone = WARN if b.get('tone') == 'warn' or b.get('both') else HI; wait = 0.
        vis = np.abs(st.rad) > 0; self.drop_calls(L, t)
        if L['kind'] == 'star_model' and (b.get('from') or b.get('both')):
            nm = [q['name'] for q in L['tables']]; src = b.get('from', nm[0])
            if src not in nm: raise ValueError(f'from must be one of {nm}')
            L['star'].append(dict(t0=t, src=nm.index(src), value=str(b.get('value', '')), both=bool(b.get('both')))); wait = .75
            if b.get('value') and self.w(b['value'], self.fs) > L['tables'][0]['w'] - 50: raise ValueError('value is too long')
        if b.get('all'):                                          # they rejoin the flock at the next arrangement
            st.rad = np.where(on, st.rad, -3.8); st.role[on] = BASE; on = np.ones(self.D.n, bool); hit = on
        elif b.get('where'):
            hit = self.D.where(b['where']) & on
            if not hit.any(): raise ValueError(f'no marks match {b["where"]}')
            if b.get('keep'):
                for q in L['items']:
                    if q.get('num'): q['end'] = t                 # counts of the full set would now be wrong
                on = hit; self.L = L; keepitems = len(L['items']); self.park(on, st); L['items'][keepitems:] = [dict(q, at=t) for q in L['items'][keepitems:]]; st.role[hit] = BASE
            else: st.role[on & ~hit] = FADE; st.role[hit] = tone
        else: hit = on
        lab = b.get('label', '')
        if lab: L['subs'].append((t + wait * .5, lab, int((hit & vis).sum()) if b.get('where') and not L.get('spare') else None, tone if not b.get('keep') else BASE))
        elif L['subs']: L['subs'].append((t, '', None, None))
        if b.get('all'):
            for q in L['items']:
                if q['k'] == 'text' and q['hud'] and 'set aside' in q['s']: q['end'] = t
        self.states.append(st); self.B.append(self.anim(b, .9 if not b.get('keep') and not b.get('all') else 1.5, st, 'x', bend=.12 if b.get('keep') else 0, wait=wait)); return on
    def drop_calls(self, L, t):
        for q in L.get('calls', ()): q['out'] = min(q['out'], t)
    def do_table(self, b, on):
        L = self.Ls[-1]
        if L['kind'] != 'star_model': raise ValueError('table needs a star_model before it')
        if any(q.get('solo') for q in L['tables']): raise ValueError('one extra table per star model')
        self.drop_calls(L, b['t0']); w, h = 460, 116 if self.v else 104; x, y = (540, 1452) if self.v else (960, 922); fx, fy, fw, fh = L['fact']
        if max(self.w(b['name'], self.fs, True), self.w(b.get('value', ''), self.fs)) > w - 40: raise ValueError('name or value is too long')
        L['tables'].append(dict(name=b['name'], value=b.get('value', ''), size=self.fs, x=x - w / 2, y=y - h / 2, w=w, h=h, at=b['t0'] - L['t0'], solo=True)); L['boxes'].append((x - w / 2, y - h / 2, w, h)); L['star'].append(dict(t0=b['t0'], src=None, value='', both=False))
        st = self.states[-1].copy(); st.role[on] = BASE; self.states.append(st); self.B.append(self.anim(b, .8, st, 'x')); 
        if L['subs']: L['subs'].append((b['t0'], '', None, None))
        return on

    def do_callout(self, b, on):
        L = self.Ls[-1]; st = self.states[-1].copy(); tone = WARN if b.get('tone') == 'warn' else HI; vis = on & (st.rad > 0)
        hit = np.flatnonzero((self.D.where(b['where']) if b.get('where') else np.ones(self.D.n, bool)) & vis)
        if not len(hit): raise ValueError(f'no visible marks match {b.get("where")}')
        role0 = st.role.copy()
        if b.get('item'):
            if b['item'] not in L.get('sets', {}): raise ValueError(f'item must be one of {sorted(L.get("sets", {}))}')
            hit = np.intersect1d(hit, L['sets'][b['item']])
        elif not b.get('where') and (st.role[hit] % 2 == 1).any(): hit = hit[st.role[hit] % 2 == 1]
        elif not b.get('where'):                                    # no condition: one typical dot near an edge that has room
            hit = hit[np.argsort(-np.hypot(*(st.pos[hit] - st.pos[hit].mean(0)).T), kind='stable')][int(b.get('index', 0)) % len(hit):][:1]
        elif 'index' in b: hit = hit[[int(b['index']) % len(hit)]]
        L.setdefault('calls', []); z = clamp(float(b.get('zoom', 1)), 1, 1.2 if self.v else 1.6); W1 = 640 if not self.v else 720; fa = self.lines_of(b['text'], W1, self.fm + 2, True, 2); self.need(fa, b['text']); fb = self.lines_of(b['note'], W1, self.fs, False, 2) if b.get('note') else ([], self.fs); self.need(fb, b.get('note'))
        lines = [(s, fa[1], True) for s in fa[0]] + [(s, fb[1], False) for s in fb[0]]; w = max(self.w(s, q, bo) for s, q, bo in lines) + 44; h = sum(q * 1.28 for _, q, _ in lines) + 26
        cen = st.pos[hit].mean(0); mid = np.array(self.mid()); pivot = np.array([self.box[0] if L.get('flat') else clamp(cen[0], *self.box[::2]), self.box[1]]) if z > 1 else mid
        x0, y0, x1, y1 = self.box; lo = pivot + (np.array([x0 - 20, y0 - 10]) - pivot) / z; hi = pivot + (np.array([x1 + 20, y1 + 10]) - pivot) / z
        gx, gy = np.meshgrid(np.arange(lo[0] + w / 2, max(hi[0] - w / 2, lo[0] + w / 2) + 1, 34), np.arange(lo[1] + h / 2, max(hi[1] - h / 2, lo[1] + h / 2) + 1, 26)); C = np.c_[gx.ravel(), gy.ravel()]
        def inside(P, pad, wt=None):
            P = np.asarray(P, float).reshape(-1, 2); o = (abs(C[:, None, 0] - P[None, :, 0]) < w / 2 + pad) & (abs(C[:, None, 1] - P[None, :, 1]) < h / 2 + pad); return (o * (1 if wt is None else wt)).sum(1)
        A = st.pos[vis]; rr = float(st.rad[vis].max()); near = st.pos[hit]; dd = np.hypot(C[:, None, 0] - near[None, :, 0], C[:, None, 1] - near[None, :, 1]); pick = dd.argmin(1); E = near[pick]
        score = inside(A, rr + 6) * 40. + inside(near, 34 + rr) * 900. + (inside(L['obst'], 8) * 14. if L['obst'] else 0) + dd.min(1) * 1.1
        for x, y, bw, bh in L['boxes'] + [q['rect'] for q in L['calls'][-2:]]:
            score += 4000. * ((abs(C[:, 0] - x - bw / 2) < (w + bw) / 2 + 10) & (abs(C[:, 1] - y - bh / 2) < (h + bh) / 2 + 8))
            for q in (.25, .5, .75): P = C + (E - C) * q; score += 500. * ((P[:, 0] > x) & (P[:, 0] < x + bw) & (P[:, 1] > y) & (P[:, 1] < y + bh))
        for q in np.linspace(.3, .9, 5): P = C + (E - C) * q; score += 22. * (np.hypot(P[:, None, 0] - A[None, :, 0], P[:, None, 1] - A[None, :, 1]) < rr + 3).sum(1)
        gap = np.maximum(abs(C[:, 0] - E[:, 0]) - w / 2, abs(C[:, 1] - E[:, 1]) - h / 2); score += np.where(gap < 40, 300., 0)
        j = int(score.argmin()); c, e = C[j], near[pick[j]]; ring = hit if len(hit) <= 8 else hit[[pick[j]]]
        c0 = dict(t0=b['t0'], rect=(c[0] - w / 2, c[1] - h / 2, w, h), end=e, lines=lines, ring=[(*st.pos[q], st.rad[q]) for q in ring], rt=float(st.rad[hit[pick[j]]]), tone=tone, out=1e9)
        for q in L['calls'][:-2]: q['out'] = min(q['out'], b['t0'])
        if z > 1:
            for q in L['calls']: q['out'] = min(q['out'], b['t0'])
        L['calls'].append(c0); st.role[hit] = np.where((role0[hit] == WARN) & ('tone' not in b), WARN, tone); self.states.append(st); self.B.append(self.anim(b, .6, st, 'x', cam=(L['off'], z, tuple(pivot)))); return on

    # ---------- a frame ----------
    def camera(self, t, k):
        """World offset, zoom and pivot at time t: blends the cameras of the beats still moving."""
        a = self.B[k]; o, z, p = a['cam']
        q = core.inout(clamp((t - a['t0']) / 1.5)) if k else 1
        if q >= 1: return np.asarray(o, float), z, np.asarray(p, float)
        o0, z0, p0 = self.camera(t, k - 1)
        if z0 == 1: p0 = np.asarray(p, float)
        elif z == 1: p = p0
        return o0 + (o - o0) * q, lerp(z0, z, q), p0 + (np.asarray(p) - p0) * q
    def dots(self, t, k, cam):
        """Screen position, radius and colour of every dot: blend of the state before beat k and its target."""
        a = self.B[k]; st = a['st']; o, z, p = cam; hud = st.rad < 0
        pos = np.where(hud[:, None], st.pos, (st.pos + a['L']['off'] - o - p) * z + p); rad = np.where(hud, -st.rad, st.rad * z); col = self.Ca[st.role]
        q = smooth(np.clip(((t - a['t0'] - a['wait']) / a['dur'] - a['delay'] * .45) / .55, 0, 1))
        if q.min() >= 1: return pos, rad, col
        if k: p0, r0, c0 = self.dots(t, k - 1, cam)
        else: s = self.states[0]; p0, r0, c0 = s.pos, s.rad, self.Ca[s.role]
        d = pos - p0; q1 = q[:, None]; arc = (np.sin(np.pi * q) * a['bend'])[:, None] * np.c_[-d[:, 1], d[:, 0]]
        return p0 + d * q1 + arc, r0 + (rad - r0) * q, c0 + (col - c0) * q1
    @property
    def Ca(self):
        if not hasattr(self, '_ca'): self._ca = np.array(self.C)[:, :3]
        return self._ca

    def draw(self, g, t):
        S = self.S; g.clear(S['bg']); k = 0
        while k + 1 < len(self.B) and self.B[k + 1]['t0'] <= t: k += 1
        cam = self.camera(t, k); o, z, p = cam; self.P = lambda x, y, off: ((x + off[0] - o[0] - p[0]) * z + p[0], (y + off[1] - o[1] - p[1]) * z + p[1])
        prev = self.camera(t - .05, k) if t > .05 else cam; sp = clamp(float(np.hypot(*(o - prev[0]))) / 60)
        if sp > .02: self.survey(g, o, sp)
        live = [L for L in self.Ls if L['t0'] <= t < L['out'] + L.get('fade', .35) or (L is self.Ls[0] and t < L['t0'])]
        last = max([self.B[k]['t0'] + self.B[k]['dur']] + ([] if k == 0 else [self.B[k - 1]['t0'] + self.B[k - 1]['dur']])); u = t - last - 1.6; foc = -1.
        if u > 0 and self.B[k]['L']['out'] - t > .3: foc = (u % 5.0) / 2.6 * 1.3 - .15          # slow reading sweep while the narration dwells
        for L in live: self.furniture(g, L, t, foc if L is self.B[k]['L'] else -1.)
        pos, rad, col = self.dots(t, k, cam)
        if foc > -1:
            e = np.exp(-((self.B[k]['st'].phase - foc) / .09) ** 2) * (self.B[k]['st'].role == BASE); rad = rad * (1 + .1 * e); col = col + (np.array(core.hx(self.S['ink'] if self.S['ground'] != 'solid' else self.S['deep'])[:3]) - col) * (.4 * e)[:, None]
        self.flock(g, pos, rad, col, self.B[k]['L']['kind'] == 'scatter' or self.busy(t))
        for L in live: self.overlay(g, L, t, foc if L is self.B[k]['L'] else -1.)
        self.hud(g, live, t)

    def flock(self, g, pos, rad, col, touching=True):
        """All dots in a few cairo paths, one per colour; a thin edge in the ground colour keeps touching dots apart."""
        c = g.c; ok = (rad > .4) & (pos[:, 0] > -30) & (pos[:, 0] < self.W + 30) & (pos[:, 1] > -30) & (pos[:, 1] < self.H + 30); idx = np.flatnonzero(ok)
        if not len(idx): return
        q = np.round(col[idx] * 24).astype(int); key = q[:, 0] * 10000 + q[:, 1] * 100 + q[:, 2]; fade = np.abs(col[idx] - self.Ca[FADE]).sum(1) < .05; bg = core.hx(self.S['bg']); tau = 2 * math.pi
        for kk in sorted(set(key.tolist()), key=lambda v: (not fade[np.argmax(key == v)], (key == v).sum() * -1)):
            j = idx[key == kk]
            for x, y, r in zip(pos[j, 0].tolist(), pos[j, 1].tolist(), (rad[j] - (0 if touching else .8)).tolist()): c.new_sub_path(); c.arc(x, y, r, 0, tau)
            c.set_source_rgba(*col[j[0]], 1)
            if touching: c.fill_preserve(); c.set_source_rgba(*bg); c.set_line_width(1.6); c.stroke()
            else: c.fill()                                        # dots at rest never touch: the edge is only needed in flight

    def survey(self, g, o, a):
        """Survey crosses, visible only while the camera flies, so that the journey can be read."""
        st = 240; c = g.c
        for i in range(-1, self.W // st + 2):
            for j in range(-1, self.H // st + 2):
                x, y = i * st - o[0] % st, j * st - o[1] % st; c.move_to(x - 12, y); c.line_to(x + 12, y); c.move_to(x, y - 12); c.line_to(x, y + 12)
        c.set_source_rgba(*core.hx(self.axis, a * .8)); c.set_line_width(2); c.stroke()
    def col(self, k): return {'ink': self.S['ink'], 'dim': self.S['dim'], 'axis': self.axis, 'hair': self.hair, 'hi': self.C[HI], 'base': self.C[BASE]}.get(k, k)
    def safe(self, x, y, w, h):
        """Opacity of a label near the edge of the picture: it fades out before it could be cut."""
        return clamp((min(x, self.W - x - w, y - (0 if self.v else 0), self.H - y - h) - 20) / 30)
    def furniture(self, g, L, t, foc):
        gone = 1 - seg(t, L['out'], L.get('fade', .35)); z = 1.0
        for it in L['items']:
            a0 = it.get('at', L['t0'] + it['d']); q = seg(t, a0, it.get('dur', .5))
            if q <= 0 or gone <= 0: continue
            if it['k'] == 'line':
                pts = [self.P(x, y, L['off']) for x, y in it['pts']]; g.line(pts, self.col(it['col']), it['lw'], q, gone, it['dash'], it['head'])
            elif it['k'] == 'cell':
                x, y = self.P(it['x'], it['y'], L['off']); f = self.S['main'] if self.S['ground'] != 'solid' else self.S['deep']; g.rect(x, y, it['w'] * self.zz(), it['h'] * self.zz(), mix(self.S['bg'], self.C[HI] if it['hot'] else f, .16 if it['hot'] else .07), r=8, a=q * gone)
            elif it['k'] == 'frame':
                x, y = self.P(it['x'], it['y'], L['off']); s = self.zz(); w, h = it['w'] * s, it['h'] * s; g.line([(x, y), (x + w, y), (x + w, y + h), (x, y + h), (x, y)], self.axis, 3, q, gone)
        if L.get('tables'): self.star(g, L, t, gone)
    def zz(self): x, _ = self.P(0, 0, (0, 0)); x1, _ = self.P(1, 0, (0, 0)); return x1 - x

    def overlay(self, g, L, t, foc):
        gone = 1 - seg(t, L['out'], L.get('fade', .35)); s = self.zz(); S = self.S
        if gone <= 0: return
        for it in L['items']:
            if it['k'] != 'text' or it['hud']: continue
            q = seg(t, it.get('at', L['t0'] + it['d']), .5)
            if q <= 0: continue
            if it.get('end'): q *= 1 - seg(t, it['end'], .4)
            x, y = self.P(it['x'], it['y'], L['off']); bx, by = self.P(it['bx'], it['y'], L['off']); a = q * gone * self.safe(bx, by - it['size'], it['w'] * s, it['size'] * 1.2); txt = it['s']
            if it['num']: fr, to, u = it['num']; e = core.inout(clamp((t - L['t0'] - it['d'] * .5) / 1.3)); v = lerp(fr, to, e); txt = it['s'] if e >= 1 else with_unit(round(v) if to == int(to) else round(v, 1), u) if u in ('%', '') or ' ' in it['s'] else fmt(round(v)) + u
            g.text(txt, x, y + (1 - q) * 14, it['size'] * s, self.col(it['col']), it['bold'], align=it['align'], a=a)
            if it['phase'] is not None and foc > -1:
                e = math.exp(-((it['phase'] - foc) / .07) ** 2)
                if e > .05: w = it['w'] * s * e; mx = bx + it['w'] * s / 2; g.line([(mx - w / 2, y + 12), (mx + w / 2, y + 12)], self.C[BASE], 5, a=a * e)
        for c in L['cards']:
            q = seg(t, L['t0'] + c['d'], .5)
            if q > 0: x, y = self.P(c['x'], c['y'], L['off']); g.rect(x, y, c['w'], c['h'], S['bg'], r=6, a=q * gone); s0, z0, bo = c['lines'][0]; g.text(s0, x + 14, y + z0 * 1.05, z0, S['ink'], bo, a=q * gone * self.safe(x, y, c['w'], c['h']))
        for c in L.get('calls', ()): self.callout(g, L, c, t, gone * (1 - seg(t, c['out'], .3)))
    def callout(self, g, L, c, t, a):
        q = seg(t, c['t0'], .45); q2 = seg(t, c['t0'] + .25, .45); q3 = seg(t, c['t0'] + .5, .35)
        if q <= 0 or a <= 0: return
        s = self.zz(); col = self.C[c['tone']]; ink = self.S['ink']
        for x, y, r in c['ring']: x, y = self.P(x, y, L['off']); R = r * s + lerp(46, 11, q); g.arc(x, y, R, -math.pi / 2, -math.pi / 2 + 2 * math.pi * q, ink, 4, a, False)
        x, y, w, h = c['rect']; x, y = self.P(x + w / 2, y + h / 2, L['off']); x -= w / 2; y -= h / 2; ex, ey = self.P(*c['end'], L['off'])
        px, py = clamp(ex, x + 24, x + w - 24), clamp(ey, y + 18, y + h - 18); px = x if ex < x else x + w if ex > x + w else px; py = y if ey < y else y + h if ey > y + h else py
        if ex < x or ex > x + w: py = clamp(ey, y + 24, y + h - 24)
        d = math.dist((px, py), (ex, ey)) or 1; R = c['rt'] * s + 13; e = (ex + (px - ex) * R / d, ey + (py - ey) * R / d)
        if q2 > 0 and d > R: g.line([e, (px, py)], ink, 3, q2, a)
        if q3 > 0:
            a *= q3 * self.safe(x, y, w, h); g.rect(x, y, w, h, self.S['panel'], self.S['line'], 2, 12, a); yy = y + 13
            for s0, z0, bo in c['lines']: g.text(s0, x + 22, yy + z0 * .98, z0, self.panel_ink if bo else self.panel_dim, bo, a=a); yy += z0 * 1.28

    def star(self, g, L, t, gone):
        S = self.S; off = L['off']; ev = [e for e in L['star'] if e['t0'] <= t]; e = ev[-1] if ev else None; et = t - e['t0'] if e else 0; warn = self.C[WARN]; pi = self.panel_ink; hi = self.C[HI]
        if S['ground'] == 'solid': tl = S['ink']
        else: tl = self.axis
        for T in L['tables']:
            solo = T.get('solo'); q = seg(t, L['t0'] + T['at'], .5); gh = seg(t, L['t0'] + .5 + .1 * T.get('j', 0), .5) if not solo else 0
            if max(q, gh) <= 0: continue
            x, y = self.P(T['x'], T['y'], off); w, h = T['w'], T['h']; both = e and e['both'] and not solo; src = e is not None and e['src'] == T.get('j') and not solo
            if not solo:
                a, b = (self.P(*p, off) for p in T['line']); g.line([a, b], self.hair, 4, gh, gone)
                bad = both and not src; rq = seg(et, .9 + .12 * T['j'], .6) if bad else 0; c = hi if src and not both else warn if both and (src or rq > 0) else tl; lit = src and et > .1
                g.line([a, b], c if lit or rq > 0 else tl, 7 if lit else 4, q, gone, head=30)
                if rq > 0: g.line([b, a], warn, 7, rq, gone, head=30)
                ux, uy = b[0] - a[0], b[1] - a[1]; d = math.hypot(ux, uy); ux /= d; uy /= d; nx, ny = (-uy, ux) if ux > 0 else (uy, -ux)
                if self.v: nx, ny = (1.2 if ux >= 0 else -1.2, 0)
                n1, n2 = (46 / max(abs(uy), .3), 44 / max(abs(uy), .3)) if self.v else (66, 52)
                for lab, p0 in (('1', (a[0] + ux * n1, a[1] + uy * n1)), ('*', (b[0] - ux * n2, b[1] - uy * n2))): g.text(lab, p0[0] - nx * (-30 if self.v and lab == '*' else 30), p0[1] - abs(ny) * 16 + (12 if lab == '*' else 0) + (14 if self.v else 0), self.fs + (12 if lab == '*' else 0), S['ink'], True, align='c', a=q * gone)
                if src or both:                                  # the filter travels along the relationship
                    for w_ in range(3):
                        r = (et * 1.15 - w_ * .13) if src or not both else (et - 1.4) * .9 - w_ * .13
                        if 0 < r < 1: p0 = core.point_at([a, b] if src else [b, a], r); g.circle(*p0, 13 - w_ * 3, hi if src and not both else warn, a=gone)
            if gh > 0 and q < 1: g.rect(x, y, w, h, None, self.hair, 3, 10, gh * gone)
            if q <= 0: continue
            sc = lerp(.9, 1, q); g.push(); g.move(x + w / 2, y + h / 2); g.zoom(sc); g.move(-w / 2, -h / 2); a = q * gone
            head = 58 if not self.v else 68; edge = (warn if both else hi) if (src and et > 0) or (both and et > 1.2) else S['line']; g.rect(0, 0, w, h, S['panel'], edge, 6 if edge is not S['line'] else 3, 10, a)
            if solo:
                g.text(T['name'], w / 2, h * .42, T['size'], pi, True, align='c', a=a); st = seg(t, L['t0'] + T['at'] + .7, .35, core.back)
                if st > 0: g.push(); g.move(w / 2, h * .84 - 12); g.zoom(lerp(1.6, 1, st)); g.text(T['value'], 0, 12, T['size'], self.panel_dim, align='c', a=a * clamp(st)); g.pop()
            else:
                g.text(T['name'], 20, head * .74, T['size'], pi, True, a=a); g.line([(0, head), (w, head)], S['line'], 3, a=a); rh = (h - head) / 2; f = src and e['value'] and et > 0
                if f: g.rect(8, head + 7, w - 16, h - head - 14, mix(S['panel'], warn if both else hi, .2), r=8, a=a * seg(et, 0, .3)); g.text(e['value'], w / 2, head + (h - head) / 2 + self.fs * .36, self.fs, pi, True, align='c', a=a * seg(et, 0, .3))
                else:
                    for r in range(2):
                        for cc in range(3): x_ = 20 + cc * (w - 40) / 3; g.rect(x_, head + (r + .5) * rh - 6, (w - 40) / 3 * (.45 + .35 * rnd(T['name'], r, cc)), 12, mix(S['panel'], self.panel_dim, .28), r=6, a=a)
            g.pop()

    def busy(self, t):
        """True while dots are in the air: the header then gets a plate so that it stays readable."""
        return any(a['t0'] <= t < a['t0'] + a['dur'] + .2 for a in self.B if a['move'] or a['dur'] > 1)
    def hud(self, g, live, t):
        """Title, status line and the key (what one dot stands for): fixed on the picture, not in the world."""
        S = self.S; m = 70 if self.v else 90; sy = 345 if self.v else 168
        busy = self.busy(t)
        for L in live:
            gone = 1 - seg(t, L['out'], .3); hold = t >= L['t0'] - 1e-9
            if not hold: continue
            for it in L['items']:
                if it['k'] == 'text' and it['hud']:
                    q = seg(t, it.get('at', L['t0'] + it['d']), .5) * (1 - seg(t, it.get('end', 1e9), .4)); w = g.width(core.house(it['s']), it['size'], it['bold'])
                    if busy: g.rect(it['x'] - (w if it['align'] == 'r' else 0) - 14, it['y'] - it['size'], w + 28, it['size'] * 1.35, S['bg'], r=10, a=.82 * q * gone)
                    g.text(it['s'], it['x'], it['y'] + (1 - q) * 16, it['size'], self.col(it['col']), it['bold'], align=it['align'], a=q * gone)
            subs = [s for s in L['subs'] if s[0] <= t]
            if subs:
                ts, s, cnt, tone = subs[-1]; q = seg(t, ts, .4); x = m; size = self.fs + 2; cut = self.W * (.93 if self.v else .6)
                if tone is not None and s: g.circle(m + 13, sy - 12, 13, self.C[tone], a=q * gone); x += 42
                if cnt is not None: s = f'{s}: {round(cnt * core.out3(clamp((t - ts) / .8)))} of {int(L["on"].sum())}'
                g.text(s, x, sy, min(size, max(24, size * (cut - x) / max(1, g.width(core.house(s), size)))), S['ink'] if tone is not None else S['dim'], a=q * gone)
        ka = 1 if self.B[0]['t0'] < 0 else seg(t, .7, .4)
        key = (live[-1] if live else self.Ls[0])['key']; y = 128 if self.v else 104; parts = [p for p in (key, self.source) if p]; x = self.W - m
        if self.v: x = m + sum(g.width(core.house(p), self.fs) for p in parts) + 40 * (len(parts) - 1) + (34 if key else 0)
        for j, s in enumerate(reversed(parts)):
            w = g.width(core.house(s), self.fs)
            if busy: g.rect(x - w - 46, y - self.fs, w + 60, self.fs * 1.4, S['bg'], r=10, a=.82 * ka)
            g.text(s, x - w, y, self.fs, S['dim'], a=ka); x -= w
            if s == key: g.circle(x - 22, y - 12, 10, self.C[BASE], a=ka)
            elif len(parts) > 1: g.circle(x - 20, y - 11, 3.5, S['dim'], a=ka); x -= 40
