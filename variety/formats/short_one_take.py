"""One take (9:16). The same 24 pieces and two pointers are the whole film: a day dial unrolls into a time line, folds into a job list,
closes into a conversion, opens into a comparison... never a cut, never a new object. The last second folds back into the first frame."""
import math
from variety.core import clamp, lerp, seg, inout, out3, back, mix, linear
from variety.formats._captions import (Captions, begin, check, need, roles, on, fit, invented, contrast, X0, X1, CX, MIN)

NAME = 'short_one_take'; TITLE = 'One Take'; VERTICAL = True
KINDS = {
    'dial': '24-hour ring: hands [hour A, hour B] (0-24), names [2 texts <=13 chars], centre [1-2 texts <=8]; gap (<=6 chars) marks the distance between the hands',
    'line': 'the ring unrolled around midnight: days [2 texts <=5], names [2 texts <=13] (A right of midnight, B left); pick 0/1 = the day the system believes, says (<=16)',
    'rows': 'a list: items [[text<=13, tag<=6]] 3-6, window [first, count] held by the two pointers, good true/false',
    'convert': 'one value becomes another: from, to (<=11 chars), op (<=8 chars)',
    'pairs': 'two columns that must agree: names [2 texts <=9], rows [[a<=5, b<=5]] 3-6',
    'bars': 'columns: values [2-6 numbers >=0], labels [texts <=6], limit (number, optional), bad (index of the wrong column, optional), unit (<=2)'}
TRAITS = dict(stage='one object', camera='fixed', motion='morph', opening='object already contradicts itself', transition='morph, loops to frame one', captions='size')
N, CY, RAD = 24, 775, 285

def make(story, style, size): return Film(story, style, size)

class Film:
    def __init__(self, story, style, size):
        check(story, size, KINDS, NAME); self.st, self.C = style, roles(style); self.T0 = begin(story); self.end = story['total']; C = self.C; self.D = self.end - self.T0
        a = fit(style['accent'], style['bg'], 3.0); soft = mix(a, style['bg'], .62)
        self.hue = dict(a=a, b=soft, bad=C['warnfill'] if contrast(C['warnfill'], style['bg']) > 1.9 else C['bwarn'], good=C['goodfill'] if contrast(C['goodfill'], style['bg']) > 1.45 else C['bgood'], p=C['panel'] if contrast(C['panel'], style['bg']) > 1.25 else mix(C['panel'], C['ink'], .1), off=mix(C['ink'], C['bg'], .82))
        self.B = story['beats']; self.A = []
        for i, b in enumerate(self.B):
            h = b.get('head', '')
            if len(h) > 25: raise ValueError(f'beat {i}: head longer than 25 characters: {h!r}')
            self.A.append(getattr(self, 'k_' + b['kind'])(i, b))
        self.when = [b['t0'] for b in self.B]; self.dur = [min(1.05, .62 * (b['t1'] - b['t0'])) for b in self.B]
        last = max(self.B[-1]['t0'] + self.dur[-1] + .2, self.end - 1.15)          # fold back into the first frame
        if self.end - last > .3: self.A.append(self.A[0]); self.when.append(last); self.dur.append(self.end - last - .04)
        self.beatno = max(1, round(self.D / 3.2)); self.cap = Captions(story, self.T0, style, 'size')

    # every arrangement: P = 24 pieces (x, y, w, h, angle, colour), H = two pointers (x1, y1, x2, y2, colour), L = labels (text, x, y, size, colour, align, bold)
    def k_dial(self, i, b):
        h = need(b, i, 'hands', list, 2); nm = need(b, i, 'names', list, 2); c = b.get('centre', []); C = self.C; P = []; L = []
        for x in nm: assert_len(x, 13, i)
        for x in c: assert_len(x, 8, i)
        for k in range(N):
            an = (k + .5 - 12) / N * 2 * math.pi; P.append((CX + RAD * math.sin(an), CY - RAD * math.cos(an), 2 * math.pi * RAD / N - 7, 62, an, 'a' if k >= 12 else 'b'))
        H = []
        for k, x in enumerate(h):
            an = x / 24 * 2 * math.pi; s, q = math.sin(an), -math.cos(an); H.append((CX + 180 * s, CY + 180 * q, CX + 336 * s, CY + 336 * q, 'good' if k == 0 else 'bad'))
            r = 356; xx = CX + r * s; yy = CY + r * q; top = abs(s) < .5
            L.append((nm[k], clamp(xx + (18 if s >= 0 else -18) * (1 if top else 0), X0, X1), yy - (4 if q < 0 else -50), MIN + 4, 'bgood' if k == 0 else 'bwarn', 'l' if s >= 0 else 'r', True) if top else
                     (nm[k], CX, CY + 30 + (k * 2 - 1) * 130, MIN + 4, 'bgood' if k == 0 else 'bwarn', 'c', True))
        for k, x in enumerate(c): L.append((x, CX, CY + (36 if len(c) == 1 else -8 + 92 * k), 92, ('ink' if len(c) == 1 else ('bgood', 'bwarn')[k]), 'c', True))
        g = None
        if b.get('gap'): a0, a1 = sorted((h[0] if h[0] > 12 else h[0] + 24, h[1] if h[1] > 12 else h[1] + 24)); g = (a0 / 24 * 2 * math.pi - math.pi / 2, a1 / 24 * 2 * math.pi - math.pi / 2, b['gap'])
        return dict(P=P, H=H, L=L, kind='dial', gap=g, head=b.get('head', ''))
    def widths(self):
        w = [21.0] * N; w[11] = w[12] = (X1 - X0 - 22 * 21) / 2; return w
    def k_line(self, i, b):
        d = need(b, i, 'days', list, 2); nm = need(b, i, 'names', list, 2); pk = b.get('pick'); y = CY + 15; x = X0; P = []; C = self.C
        for k, w in enumerate(self.widths()):
            side = k >= 12; hot = pk is None or pk == side; P.append((x + w / 2 + (5 if side else -5) * 0, y, w - 6, 96, 0.0, ('bad' if pk is not None else ('a' if side else 'b')) if hot else 'off')); x += w
        w0 = self.widths()[12]; H = [(CX + w0 / 2, y - 190, CX + w0 / 2, y + 62, 'good'), (CX - w0 / 2, y - 290, CX - w0 / 2, y + 62, 'bad')]
        L = [(nm[0], CX + w0 / 2 + 24, y - 146, MIN + 6, 'bgood', 'l', True), (nm[1], CX - w0 / 2 + 24, y - 246, MIN + 6, 'bwarn', 'l', True)]
        L += [(d[0], X0 + 6, y + 172, 104, 'bwarn' if pk == 0 else 'ink' if pk is None else 'dim', 'l', True), (d[1], X1 - 6, y + 172, 104, 'bwarn' if pk == 1 else 'ink' if pk is None else 'dim', 'r', True)]
        if b.get('says'): assert_len(b['says'], 16, i); L.append((b['says'], X0 + 6, y + 268, 60, 'bwarn', 'l', True))
        else: L.append(('midnight', CX, y + 118, MIN, 'dim', 'c', False))
        return dict(P=P, H=H, L=L, kind='line', head=b.get('head', ''))
    def k_rows(self, i, b):
        it = need(b, i, 'items', list, 6); n = len(it); f, c = need(b, i, 'window', list, 2)
        if n < 3 or f < 0 or c < 1 or f + c > n: raise ValueError(f'beat {i} (rows): 3-6 items and a window inside them')
        rh = min(118, (1112 - 372) / n - 16); pit = rh + 16; per = N // n; P = []; L = []; y0 = 372; good = bool(b.get('good'))
        lw = X1 - X0
        for k in range(N):
            r = min(k // per, n - 1); q = min(k - r * per, per - 1) if k < per * n else per - 1; inn = f <= r < f + c; w = lw / per
            P.append((X0 + w * (q + .5), y0 + r * pit + rh / 2, w + .8, rh, 0.0, ('good' if good else 'bad') if inn else 'p'))
        for r, x in enumerate(it):
            assert_len(x[0], 13, i); assert_len(x[1], 6, i); col = ('@good' if good else '@bad') if f <= r < f + c else '@p'
            L += [(x[0], X0 + 32, y0 + r * pit + rh / 2 + 19, 54, col, 'l', True), (x[1], X1 - 32, y0 + r * pit + rh / 2 + 19, 54, col, 'r', False)]
        a, z = y0 + f * pit - 8, y0 + (f + c - 1) * pit + rh + 8; hc = 'good' if good else 'bad'
        return dict(P=P, H=[(X0 - 12, a, X1 + 12, a, hc), (X0 - 12, z, X1 + 12, z, hc)], L=L, kind='rows', head=b.get('head', ''))
    def k_convert(self, i, b):
        P = []; L = []; bh = 210; ys = (372 + bh / 2, 742, 1112 - bh / 2); W = X1 - X0
        for t_, m in (('from', 11), ('to', 11), ('op', 8)): need(b, i, t_, str, m)
        for k in range(N):
            r = k // 8; q = k % 8; w, h = (W / 4, bh / 2) if r != 1 else (300 / 4, 150 / 2); wd = w * 4
            P.append((CX - wd / 2 + w * (q % 4 + .5), ys[r] - h + h * (q // 4 + .5), w + .8, h + .8, 0.0, ('bad', 'a', 'good')[r]))
        L = [(b['from'], CX, ys[0] + 34, 100, '@bad', 'c', True), (b['op'], CX, ys[1] + 26, 76, '@a', 'c', True), (b['to'], CX, ys[2] + 34, 100, '@good', 'c', True)]
        return dict(P=P, H=[(CX, ys[0] + bh / 2 + 8, CX, ys[1] - 84, 'bad'), (CX, ys[1] + 84, CX, ys[2] - bh / 2 - 8, 'good')], L=L, kind='convert', head=b.get('head', ''))
    def k_pairs(self, i, b):
        R = need(b, i, 'rows', list, 6); n = len(R); nm = need(b, i, 'names', list, 2); P = []; L = []
        if n < 3: raise ValueError(f'beat {i} (pairs): 3-6 rows')
        y0 = 462; rh = min(130, (1112 - y0) / n - 14); pit = rh + 14; cw = 350
        for k in range(N):
            j = k % (2 * n); r, c = divmod(j, 2); same = str(R[r][0]) == str(R[r][1]); P.append(((X0 + cw / 2) if c == 0 else X1 - cw / 2, y0 + r * pit + rh / 2, cw, rh, 0.0, 'p' if c == 0 else 'good' if same else 'bad'))
        for r, x in enumerate(R):
            assert_len(x[0], 5, i); assert_len(x[1], 5, i); same = str(x[0]) == str(x[1]); y = y0 + r * pit + rh / 2
            L += [(str(x[0]), X0 + cw / 2, y + 24, 68, '@p', 'c', True), (str(x[1]), X1 - cw / 2, y + 24, 68, '@good' if same else '@bad', 'c', True), ('=' if same else '≠', CX, y + 26, 76, 'bgood' if same else 'bwarn', 'c', True)]
        for c in (0, 1): assert_len(nm[c], 9, i); L.append((nm[c], X0 + cw / 2 if c == 0 else X1 - cw / 2, y0 - 46, MIN + 8, 'ink', 'c', True))
        return dict(P=P, H=[(X1 - cw, y0 - 20, X1, y0 - 20, 'good'), (X0, y0 - 20, X0 + cw, y0 - 20, 'a')], L=L, kind='pairs', head=b.get('head', ''))
    def k_bars(self, i, b):
        V = need(b, i, 'values', list, 6); lb = need(b, i, 'labels', list, 6); n = len(V)
        if n < 2 or len(lb) != n or min(V) < 0: raise ValueError(f'beat {i} (bars): 2-6 values >= 0, one label each')
        lim = b.get('limit'); m = max(V + [lim or 0]) or 1; base = 1050; H_ = 560; per = N // n; W = (X1 - X0) / n; P = []; L = []
        for k in range(N):
            c = min(k // per, n - 1); q = min(k - c * per, per - 1); h = max(H_ * V[c] / m, 8) / per
            P.append((X0 + W * (c + .5), base - h * (q + .5), W - 24, h + .8, 0.0, 'bad' if (lim is not None and V[c] > lim) or c == b.get('bad') else 'a'))
        for c, v in enumerate(V): assert_len(lb[c], 6, i); L += [(lb[c], X0 + W * (c + .5), base + 62, MIN, 'ink', 'c', False), (f"{v:,}{b.get('unit', '')}", X0 + W * (c + .5), base - H_ * v / m - 18, 56, 'ink', 'c', True)]
        yl = base - H_ * lim / m if lim is not None else base
        return dict(P=P, H=[(X0, yl, X1, yl, 'bad' if lim is not None else 'a'), (X0, base + 4, X1, base + 4, 'a')], L=L, kind='bars', head=b.get('head', ''))

    def col(self, k): return self.on_(k[1:]) if k[0] == '@' else self.hue.get(k) or self.C[k]
    def on_(self, k): return on(self.hue[k], '#FFFFFF', self.st['deep'], '#10161F')
    def label(self, g, l, a, dy=0):
        if a > 0:
            s = l[3]
            while g.width(l[0], s, l[6]) > X1 - X0 and s > MIN: s -= 2
            w = g.width(l[0], s, l[6]); x = l[1]                                       # never outside the safe box
            x0 = x - (0 if l[5] == 'l' else w / 2 if l[5] == 'c' else w); x0 = clamp(x0, X0, X1 - w); g.text(l[0], x0, l[2] + dy, s, self.col(l[4]), l[6], a=a)
    def unroll(self, u, a, b):
        """dial -> line as a real unrolling: the ring opens at noon, midnight stays on top."""
        ws = self.widths(); tot = sum(ws); acc = 0; out = []; u = clamp(u)
        for k in range(N):
            wl = lerp(2 * math.pi * RAD / N, ws[k], u); out.append(wl)
        Ltot = sum(out); th = 2 * math.pi * (1 - u); s = -Ltot / 2; Q = []; yt = lerp(a['P'][11][1], b['P'][0][1], u)
        for k in range(N):
            m = s + out[k] / 2; s += out[k]
            if th < 1e-3: x, y, an = CX + m, yt, 0.0
            else: R = Ltot / th; an = m / R; x, y = CX + R * math.sin(an), yt + R * (1 - math.cos(an))
            pa, pb = a['P'][k], b['P'][k]; Q.append((x, y, out[k] - lerp(7, 6, u), lerp(pa[3], pb[3], u), an, mix(self.hue[pa[5]], self.hue[pb[5]], u)))
        return Q
    def draw(self, g, t):
        t = min(max(t, self.T0), self.end); C = self.C; g.clear(C['bg']); k = max(i for i, q in enumerate(self.when) if i == 0 or q <= t); B = self.A[k]; A = self.A[k - 1] if k else B
        d = max(self.dur[k], .05); raw = clamp((t - self.when[k]) / d) if k else 1.0; e = inout(raw); wave = ((t - self.T0) / self.D * self.beatno % 1) * (N + 8) - 4
        breath = math.sin(2 * math.pi * self.beatno * 2 * (t - self.T0) / self.D)
        # pieces
        if raw < 1 and {A['kind'], B['kind']} == {'dial', 'line'}: P = self.unroll(e, A, B) if A['kind'] == 'dial' else self.unroll(1 - e, B, A)
        else:
            P = []
            for i in range(N):
                a, b = A['P'][i], B['P'][i]; p = inout(clamp(raw * 1.45 - .45 * (i / N))); m = math.sin(math.pi * p); same = A['kind'] == B['kind']
                da = (b[4] - a[4] + math.pi) % (2 * math.pi) - math.pi; bend = 0 if same else 26 * m * (1 if i % 2 else -1)
                sh = 1 - (.0 if same else .22 * m)
                P.append((lerp(a[0], b[0], p) + bend, lerp(a[1], b[1], p), lerp(a[2], b[2], p) * sh, lerp(a[3], b[3], p) * sh, a[4] + da * p, mix(self.hue[a[5]], self.hue[b[5]], p)))
        hi = C['ink']
        for i, (x, y, w, h, an, c) in enumerate(P):
            f = max(0, 1 - abs(wave - i) / 2.2) * (.30 if B['kind'] in ('dial', 'line') else .10); c = mix(c, hi, f) if f else c
            if abs(an) < 1e-4: g.rect(x - w / 2, y - h / 2, w, h, c, r=5 if w > 30 else 3)
            else: g.push(); g.move(x, y); g.rot(an); g.rect(-w / 2, -h / 2, w, h, c, r=6); g.pop()
        # gap between the hands
        for S, a in ((A, 1 - clamp(raw * 3)), (B, clamp(raw * 2 - 1)) if k else (B, 1)):
            if S.get('gap') and a > 0 and not (S is A and k and A is B):
                a0, a1, tx = S['gap']; g.c.new_sub_path(); g.c.move_to(CX, CY); q = a0 + (a1 - a0) * a; g.poly([(CX + 100 * math.cos(q), CY + 100 * math.sin(q))] + [(CX + 246 * math.cos(lerp(a0, a1, j / 10)), CY + 246 * math.sin(lerp(a0, a1, j / 10))) for j in range(11)], C['bwarn'], None, a=.55 * a)
        # labels of the state that leaves, then of the state that arrives
        if k:
            keep = {l for l in A['L']} & {l for l in B['L']}
            for l in A['L']: self.label(g, l, 1 if l in keep else 1 - clamp(raw * 3.6))
            for j, l in enumerate(B['L']):
                if l not in keep: self.label(g, l, clamp((raw - .68 - .02 * min(j, 6)) / .2), 0)
        else: [self.label(g, l, 1) for l in B['L']]
        # pointers
        for j in (0, 1):
            a, b = A['H'][j], B['H'][j]; p = inout(clamp(raw * 1.25 - .12 * j)); q = [lerp(a[z], b[z], p) for z in range(4)]
            if j == 1:                                                              # the wrong pointer is never quite at rest
                n = math.hypot(q[2] - q[0], q[3] - q[1]) or 1; o = 5 * breath; q = [q[0] + o * abs(q[3] - q[1]) / n, q[1], q[2] + o * abs(q[3] - q[1]) / n, q[3]]
            c = mix(self.hue[a[4]], self.hue[b[4]], p); g.line([tuple(q[:2]), tuple(q[2:])], C['bg'], 24); g.line([tuple(q[:2]), tuple(q[2:])], c, 13)
            kn = 1 - p if A['kind'] in ('dial', 'line') else 0; kn = max(kn, p if B['kind'] in ('dial', 'line') else 0)
            if kn > 0: x, y = (q[2], q[3]) if B['kind'] == 'dial' or (A['kind'] == 'dial' and p < .5) else (q[0], q[1]); g.circle(x, y, 17 * kn, c)
        # one short headline
        h0, h1 = A['head'] if k else '', B['head']; L = lambda s: (s, X0, 318, 66, 'ink', 'l', True)
        if h0 == h1: self.label(g, L(h1), 1) if h1 else None
        else:
            if h0: self.label(g, L(h0), 1 - clamp(raw * 3.2), -30 * raw)
            if h1: self.label(g, L(h1), clamp(raw * 2.4 - 1.2) if k else 1, 24 * (1 - out3(raw)))
        if t < self.end - .3: self.cap.draw(g, t)
        invented(g, self.st)

def assert_len(x, n, i):
    if len(str(x)) > n: raise ValueError(f'beat {i}: text longer than {n} characters: {x!r}')
