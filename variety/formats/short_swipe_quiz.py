"""Swipe quiz (9:16). Records fall through a wall of rules. The viewer predicts how many get through before the clock runs out;
then the wrong answers are swiped away, the records really fall, and the wall shows why. A new question swipes the whole world up."""
import math
from variety.core import clamp, lerp, seg, pulse, out3, inout, back, mix, rnd
from variety.formats._captions import (Captions, begin, check, need, roles, on, fit, invented, X0, X1, CX, MIN)

NAME = 'short_swipe_quiz'; TITLE = 'Swipe Quiz'; VERTICAL = True
KINDS = {
    'ask': 'starts a round: q (<=44 chars), tiles [{id<=5 chars, tag<=8, ok bool}] 2-6, gate [1-3 lines of code, <=27 chars], options [2-3 texts <=4 chars], answer index, unit (<=8)',
    'gate': 'the wall is rewritten: gate [same number of lines], hot = line to point at, good = true when it is the fix (blocked records then return and pass); head optional',
    'point': 'points at one line: hot index; head optional (<=44 chars)',
    'reveal': 'wrong answers are swiped away, records start to fall; head (<=44 chars)',
    'blocked': 'the records with ok=false hit the wall and fall off; hot index; head',
    'total': 'a measured bar shrinks or grows: label (<=16), from, to (numbers), prefix (<=2), note (<=8); head optional',
    'note': 'a fact with an icon: head (<=44 chars), icon',
    'check': 'two rows compared record by record: a, b = lists of 0/1 (2-6), names [2 texts <=7 chars]; head',
    'rule': 'what to remember: head (<=44 chars)'}
TRAITS = dict(stage='record wall', camera='swipe up per question', motion='fall and block', opening='question with running clock', transition='swipe', captions='pill')

HY, TY, GY = 250, 414, 690                       # head, records, wall
TW, TH, GAP, LH = 268, 120, 18, 64

def make(story, style, size): return Film(story, style, size)

class Film:
    def __init__(self, story, style, size):
        check(story, size, KINDS, NAME); self.s, self.st, self.C = story, style, roles(style); self.T0 = begin(story); self.end = story['total']
        self.R = []
        for i, b in enumerate(story['beats']):
            k = b['kind']
            if i == 0 and k != 'ask': raise ValueError('the first beat must be an "ask"')
            if k == 'ask':
                need(b, i, 'q', str, 44); tl = need(b, i, 'tiles', list, 6); g = need(b, i, 'gate', list, 3); o = need(b, i, 'options', list, 3)
                if len(tl) < 2 or len(o) < 2: raise ValueError(f'beat {i} (ask): at least 2 tiles and 2 options')
                if any(len(str(x)) > 4 for x in o): raise ValueError(f'beat {i} (ask): options have 4 characters at most')
                if not 0 <= b.get('answer', -1) < len(o): raise ValueError(f'beat {i} (ask): answer must be the index of an option')
                for x in tl:
                    if len(str(x['id'])) > 5 or len(x.get('tag', '')) > 8: raise ValueError(f'beat {i} (ask): tile text too long: {x}')
                self.R.append(dict(b=b, t0=b['t0'], t1=self.end, heads=[(b['t0'], b['q'], None)], gates=[(b['t0'], g, False)], hot=[], rev=None, blk=None, fix=None, tot=[], n=len(g)))
            r = self.R[-1]
            if 'gate' in b and k == 'gate':
                need(b, i, 'gate', list, 3)
                if len(b['gate']) != r['n']: raise ValueError(f"beat {i} (gate): needs {r['n']} lines, as in the question")
                r['gates'].append((b['t0'], b['gate'], bool(b.get('good'))))
                if b.get('good'): r['fix'] = b['t0'] + .9
            for l in b.get('gate', []):
                if len(l) > 27: raise ValueError(f'beat {i}: code line longer than 27 characters: {l!r}')
            if 'hot' in b:
                if not 0 <= b['hot'] < r['n']: raise ValueError(f'beat {i}: hot must be a line of the wall')
                r['hot'].append((b['t0'], b['hot'], k == 'gate' and bool(b.get('good'))))
            if k in ('reveal', 'blocked') and r['rev'] is None: r['rev'] = b['t0']
            if k == 'blocked' and r['blk'] is None: r['blk'] = b['t0']
            if k == 'total': need(b, i, 'label', str, 16); [need(b, i, q, (int, float)) for q in ('from', 'to')]; r['tot'].append((b['t0'], b['t1'], b))
            if k == 'check':
                if not (2 <= len(need(b, i, 'a', list, 6)) == len(need(b, i, 'b', list, 6))): raise ValueError(f'beat {i} (check): a and b need the same length, 2-6')
                r['tot'].append((b['t0'], b['t1'], b))
            if k in ('reveal', 'blocked', 'note', 'check', 'rule'): need(b, i, 'head', str, 44)
            if b.get('head'): r['heads'].append((b['t0'], b['head'], b.get('icon')))
        for a, b in zip(self.R, self.R[1:]): a['t1'] = b['t0']
        for r in self.R:
            if r['rev'] is None: r['rev'] = max(r['t0'] + 1, min(r['t1'] - 1.2, r['t0'] + 8))      # every question gets its answer
            if r['blk'] is None: r['blk'] = r['rev'] + .9
            ok = [i for i, x in enumerate(r['b']['tiles']) if x.get('ok', True)]; no = [i for i in range(len(r['b']['tiles'])) if i not in ok]
            r['slot'] = {j: i for i, j in enumerate(ok + no)}; r['ok'] = set(ok); r['gh'] = r['n'] * LH + 36; r['by'] = GY + r['gh'] + 20
        self.cap = Captions(story, self.T0, style, 'pill'); self.heads = {}
        C = self.C; self.wall = mix(style['deep'], style['main'], .25 if style['ground'] in ('night', 'blueprint') else 0)
        if style['ground'] == 'blueprint': self.wall = mix(style['deep'], '#000000', .45)
        self.code = on(self.wall, '#FFFFFF'); self.wdim = mix(self.code, self.wall, .38)

    # ---- small parts ----
    def head(self, g, r, t):
        H = r['heads']; k = max(i for i, h in enumerate(H) if i == 0 or h[0] <= t); C = self.C
        def one(h, dy, a):
            if a <= 0: return
            w = 640 if t < r['rev'] + .4 and h is H[0] else 840; x = X0
            if h[2]: w -= 140
            key = (h[1], w)
            if key not in self.heads:
                z = 70
                while True:
                    L = g.wrap(h[1], z, w, True)
                    if (len(L) <= 2 and max(g.width(l, z, True) for l in L) <= w) or z <= MIN: break
                    z -= 2
                self.heads[key] = (z, L)
            z, L = self.heads[key]; y0 = HY + 70 - len(L) * z * .56 + dy
            if h[2]: g.icon(h[2], x + 56, HY + 70 + dy, 104, C['bmain'], seg(t, h[0], .5), a); x += 140
            for i, l in enumerate(L): g.text(l, x, y0 + z * .92 + i * z * 1.12, z, C['ink'], True, a=a)
        p = seg(t, H[k][0], .42) if k else 1
        if k and p < 1: one(H[k - 1], -90 * p, 1 - p * 2.4)
        one(H[k], 60 * (1 - p), clamp(p * 2.4 - 1.4))
    def timer(self, g, r, t):
        C = self.C; left = r['rev'] - t; tot = r['rev'] - r['t0']; a = 1 - seg(t, r['rev'], .25)
        if a <= 0: return
        f = clamp(left / tot); tick = 1 + .10 * max(0, 1 - (-left % 1) * 4) * (left < 3.2); col = C['bwarn'] if left < 3 else C['bmain']
        g.push(); g.move(828, HY + 70); g.zoom(tick * (1 + .5 * (1 - a))); g.circle(0, 0, 62, None, C['line'], 10, a)
        g.arc(0, 0, 62, -math.pi / 2, -math.pi / 2 + 2 * math.pi * f + .001, col, 12, a); g.text(max(1, math.ceil(left)), 0, 24, 68, C['ink'], True, align='c', a=a); g.pop()
    def tile(self, g, x, y, w, h, tl, q, bad=0.0, rot=0.0, a=1.0):
        """q 0 = record with its tag, 1 = small landed record. x, y = centre."""
        C = self.C; fill = mix(C['panel'], C['warnfill'], bad); ink = C['pink'] if bad < .5 else '#FFFFFF'
        g.push(); g.move(x, y); g.rot(rot)
        g.rect(-w / 2 + 5, -h / 2 + 8, w, h, '#000000', r=14, a=.16 * a); g.rect(-w / 2, -h / 2, w, h, fill, mix(C['edge'], C['warnfill'], bad), 3, 14, a)
        g.text(tl['id'], 0, lerp(-8, 17, q), MIN, ink, True, align='c', a=a)
        if tl.get('tag'):
            col = ink if bad > .5 else (C['pmain'] if tl.get('ok', True) else C['pwarn']); g.text(tl['tag'], 0, 44, MIN, col, False, align='c', a=a * clamp(1 - q * 3))
        g.pop()
    def codeline(self, g, x, y, old, new, p, col):
        """Rewrites a line: shared start and end stay, only what changed moves."""
        z = MIN; cw = g.width('0', z, mono=True)
        if old == new or p >= 1: g.text(new, x, y, z, col, mono=True); return
        if p <= 0: g.text(old, x, y, z, col, mono=True); return
        a = 0
        while a < min(len(old), len(new)) and old[a] == new[a]: a += 1
        e = 0
        while e < min(len(old), len(new)) - a and old[-1 - e] == new[-1 - e]: e += 1
        if e < 3: e = 0
        if a < 3: a = 0
        mo, mn = old[a:len(old) - e], new[a:len(new) - e]
        if a: g.text(old[:a], x, y, z, col, mono=True)
        g.text(mo, x + a * cw, y - 34 * p, z, col, mono=True, a=clamp(1 - 2 * p)); g.text(mn, x + a * cw, y + 34 * (1 - p), z, col, mono=True, a=clamp(2 * p - 1))
        if e: g.text(old[len(old) - e:], x + lerp(len(old) - e, len(new) - e, inout(p)) * cw, y, z, col, mono=True)
    def gate(self, g, r, t):
        C = self.C; y = GY; h = r['gh']; hit = sum(pulse(t, r['blk'] + .22 + .22 * i, .3) for i in range(len(r['b']['tiles']) - len(r['ok']))) if r['blk'] <= t < r['blk'] + 2 else 0
        G = r['gates']; k = max(i for i, q in enumerate(G) if i == 0 or q[0] <= t); good = seg(t, G[k][0] + .5, .4) if G[k][2] else 0
        g.push(); g.move(0, 6 * hit); g.rect(-20, y, g.W + 40, h, self.wall)
        H = [q for q in r['hot'] if q[0] <= t]
        if H:
            q = H[-1]; prev = H[-2][1] if len(H) > 1 else q[1]; p = seg(t, q[0], .4, inout); yy = lerp(prev, q[1], p)
            bad = '#D9480F' if t < r['rev'] or not q[2] else '#2E9E6B'; bar = mix(self.wall, mix(bad, '#000000', .12), .95 if t >= r['rev'] or q[2] else .8)
            g.rect(-20, y + 18 + yy * LH, (g.W + 40) * (1 if len(H) > 1 else p), LH, bar)
        for i in range(r['n']):
            p = seg(t, G[k][0] + .1 + .16 * i, .5, inout) if k else 1; self.codeline(g, X0 + 8, y + 18 + i * LH + 49, G[k - 1][1][i] if k else '', G[k][1][i], p, self.code)
        g.pop()
    # ---- records ----
    def tiles(self, g, r, t, front):
        C = self.C; T = r['b']['tiles']; n = len(T); by = r['by']; cols = 3 if n > 4 or n == 3 else 2; mw = (X1 - X0 - 10 * (n - 1)) / n; mw = min(mw, 170); ord_ok = -1; nb = -1
        rows = math.ceil(n / cols); oy = TY + (2 - rows) * (TH + GAP) / 2
        for i, tl in enumerate(T):
            row, c = divmod(i, cols); w = (X1 - X0 - GAP * (cols - 1)) / cols; sx = X0 + w / 2 + c * (w + GAP); sy = oy + TH / 2 + row * (TH + GAP)
            sl = r['slot'][i]; ex = X0 + mw / 2 + sl * (mw + 10); ey = by + 158; ok = i in r['ok']
            if ok: ord_ok += 1
            else: nb += 1
            tin = r['t0'] - .34 + .06 * i; sx += 900 * (1 - out3(clamp((t - tin) / .6))); y0 = sy
            idle = 5 * math.sin(2.1 * t + i * 1.7) * (1 if t < r['rev'] else 0)
            def fall(p):                                     # behind the wall, into the tray
                q = p * p * (1.6 - .6 * p); y = lerp(sy, ey, q); k = clamp((y - GY) / (by - GY)); return lerp(sx, ex, inout(k)), y, lerp(w, mw, k), lerp(TH, 88, k), k
            if ok:
                p = clamp((t - r['rev'] - .15 - .11 * ord_ok) / .75)
                if front: continue
                x, y, ww, hh, q = fall(p) if p > 0 else (sx, y0 + idle, w, TH, 0); self.tile(g, x, y, ww, hh, tl, q)
            else:
                h0 = r['blk'] + .22 * nb; back_ = r['fix']
                if back_ and t >= back_:
                    p1 = seg(t, back_ + .15 * nb, .55); p2 = clamp((t - back_ - .75 - .16 * nb) / .75)
                    if front: continue
                    if p2 > 0: x, y, ww, hh, q = fall(p2); self.tile(g, x, y, ww, hh, dict(tl, ok=False), q)
                    else: self.tile(g, lerp(1250, sx, p1), sy, w, TH, tl, 0)
                    continue
                if (t >= h0 + .18) != front: continue
                stop = GY - TH / 2 + 6; d = clamp((t - h0) / .18); y = lerp(y0 + idle, stop, d * d)
                if t < h0 + .18: self.tile(g, sx, y, w, TH, tl, 0, bad=d); continue
                u = t - h0 - .18                             # bounced off, tumbles away in front
                side = 1 if sx > 400 else -1; hold = .62; wob = 16 * math.exp(-5 * u) * abs(math.sin(9 * u)); v = max(0, u - hold)
                if v < 1.3: self.tile(g, sx + side * 520 * v, stop - wob - 260 * v + 1500 * v * v, w, TH, tl, 0, bad=1, rot=side * (.10 * clamp(u / .3) + 2.4 * v))
    def tray(self, g, r, t):
        """Answer chips first; the right one opens into the tray that collects the records."""
        C = self.C; b = r['b']; O = b['options']; n = len(O); by = r['by']; h = 1130 - by; w = (X1 - X0 - GAP * (n - 1)) / n; p = seg(t, r['rev'] + .12, .5, inout)
        for i, o in enumerate(O):
            x = X0 + i * (w + GAP); x += 900 * (1 - out3(clamp((t - r['t0'] + .34 - .09 * i) / .6)))
            if i != b['answer']:
                q = seg(t, r['rev'], .45, lambda v: v * v); s = -1 if i < b['answer'] or (i == 0) else 1
                if q >= 1: continue
                dx, rot = s * 1200 * q, s * .22 * q; g.push(); g.move(x + w / 2 + dx, by + h / 2 ); g.rot(rot)
                g.rect(-w / 2, -h / 2, w, h, C['panel'], C['edge'], 4, 22); z = min(112, 112 * (w - 36) / g.width(str(o), 112, True)); g.text(o, 0, z * .36, z, C['pink'], True, align='c'); g.pop()
            else:
                xx, ww = lerp(x, X0, p), lerp(w, X1 - X0, p); yy = by 
                if p < 1: g.rect(xx, yy, ww, h, mix(C['panel'], C['bg'], p), mix(C['edge'], C['bmain'], p), 4, 22)
                if p > 0: g.rect(xx, by + 108, ww, 100, None, C['line'], 3, 16, a=p)
                fixd = seg(t, r['fix'] + 1.4, .3) if r['fix'] else 0; tot = len(b['tiles']); z = lerp(min(112, 112 * (w - 36) / g.width(str(o), 112, True)), 84, p)
                got = len(r['ok']) if p > 0 and (not r['fix'] or t < r['fix'] + 1.5) else tot
                txt = str(o) if p <= 0 or t < r['rev'] + .5 else str(got)
                pop_ = 1 + .25 * pulse(t, r['rev'] + .05, .4) + (.25 * pulse(t, r['fix'] + 1.45, .4) if r['fix'] else 0)
                col = C['pink'] if p < .35 else (C['bgood'] if fixd > .5 else C['bwarn'] if len(r['ok']) < tot else C['bgood']); tw = g.width(txt, z, True)
                g.push(); g.move(lerp(x + w / 2, X0 + tw / 2 + 4, p), lerp(yy + h / 2 + 10, by + 52, p)); g.zoom(pop_); g.text(txt, 0, z * .34, z, col, True, align='c'); g.pop()
                if p > .6: g.text(f"of {tot} {b.get('unit', '')[:8]}", X0 + tw + 30, by + 78, 60, C['ink'], True, a=clamp(p * 2.5 - 1.5))
    def ghosts(self, g, r, t):
        """The places the records left: a tick for each one that passed, a cross for each one that was lost."""
        if t < r['rev']: return
        C = self.C; T = r['b']['tiles']; n = len(T); cols = 3 if n > 4 or n == 3 else 2; rows = math.ceil(n / cols); w = (X1 - X0 - GAP * (cols - 1)) / cols; oy = TY + (2 - rows) * (TH + GAP) / 2
        busy = max([seg(t, a - .05, .25) * (1 - seg(t, min([q for q, *_ in r['tot'] if q > a] + ([r['fix'] - .5] if r['fix'] and r['fix'] - .5 > a else []) + [r['t1']]), .3)) for a, _, _ in r['tot']] or [0]); A = 1 - busy
        if A <= 0: return
        for i, tl in enumerate(T):
            row, c = divmod(i, cols); x = X0 + c * (w + GAP); y = oy + row * (TH + GAP); ok = i in r['ok'] or (r['fix'] and t > r['fix'] + .7)
            at = r['rev'] + .5 + .11 * i if i in r['ok'] else (r['fix'] + 1.3 if ok else r['blk'] + 1.3); p = seg(t, at, .4, back); col = C['bgood'] if ok else C['bwarn']
            self_dash = [14, 12]; g.c.set_dash(self_dash); g.rect(x + 3, y + 3, w - 6, TH - 6, None, col, 4, 14, A * clamp(p)); g.c.set_dash([])
            g.icon('tick' if ok else 'cross', x + w / 2, y + TH / 2, 56, col, p, A)
    def measure(self, g, r, t):
        C = self.C
        for a, z, b in r['tot']:
            nxt = min([q for q, *_ in r['tot'] if q > a] + ([r['fix'] - .5] if r['fix'] and r['fix'] - .5 > a else []) + [r['t1']]); A = seg(t, a, .4) * (1 - seg(t, nxt - .05, .3)) if t < r['t1'] else 0
            if A <= 0: continue
            if b['kind'] == 'total':
                p = seg(t, a + .55, .9, inout); v = lerp(b['from'], b['to'], p); m = max(b['from'], b['to']); y = TY + 8; pre = b.get('prefix', ''); bad = C['bwarn']
                g.text(b['label'], X0, y + 50, 56, C['ink'], a=A); g.text(f'{pre}{v:,.0f}', X1, y + 50, 72, C['ink'], True, align='r', a=A)
                fw = (X1 - X0) * seg(t, a, .4); g.rect(X0, y + 84, fw, 92, mix(bad, C['bg'], .55), None, r=12, a=A); g.rect(X0, y + 84, fw * v / m, 92, C['bmain'], r=12, a=A)
                if b.get('note'):                             # the lost part drops out of the bar
                    q = seg(t, a + 1.35, .4, back); g.text(b['note'], X1, y + 250, 72 * max(.3, q), bad, True, align='r', a=A * clamp(q))
            else:
                n = len(b['a']); N = b.get('names', ['Before', 'After']); lw = 196; cw = (X1 - X0 - lw) / n; q = clamp((t - a - .5) / max(.8, min(2.2, z - a - 1.2))) * n
                for k, (row, nm) in enumerate(((b['a'], N[0]), (b['b'], N[1]))):
                    y = TY + 6 + k * 128; g.text(nm, X0, y + 68, MIN, C['ink'], True, a=A)
                    for i, v in enumerate(row):
                        x = X0 + lw + i * cw; w = cw - 12; e = seg(t, a + .05 * i + .12 * k, .35); dn = q > i + .5; same = b['a'][i] == b['b'][i]
                        f = (C['goodfill'] if same else C['warnfill']) if k and dn else C['panel']
                        g.rect(x, y + (1 - e) * 40, w, 104, f if v else None, C['edge'] if v else C['bwarn'], 4, 12, A * e)
                        if k and dn: g.icon('tick' if same else 'cross', x + w / 2, y + 52, 50, '#FFFFFF' if v else C['bwarn'], seg(q, i + .5, .5), A)
                        elif v: [g.rect(x + 18, y + 30 + 22 * j, (w - 36) * (1 - .35 * (j == 1)), 8, C['edge'], r=4, a=A * e) for j in range(3)]
                x = X0 + lw + clamp(q / n) * (cw * n) - 6; on_ = clamp(q * 3) * clamp((n - q) * 6)
                g.line([(x, TY - 6), (x, TY + 246)], C['bmain'], 7, a=A * on_)
    def round(self, g, r, t):
        self.ghosts(g, r, t); self.measure(g, r, t); self.tray(g, r, t); self.tiles(g, r, t, False); self.gate(g, r, t); self.head(g, r, t); self.timer(g, r, t); self.tiles(g, r, t, True)
    def draw(self, g, t):
        t = min(max(t, self.T0), self.end); C = self.C; g.clear(C['bg']); k = max(i for i, r in enumerate(self.R) if i == 0 or r['t0'] - .25 <= t); r = self.R[k]
        p = seg(t, r['t0'] - .25, .5, inout) if k else 1
        g.push()
        if p < 1: g.push(); g.move(0, -1500 * p); g.clip_rrect(-30, 200, 1140, 960); self.round(g, self.R[k - 1], min(t, r['t0'])); g.pop(); g.move(0, 1500 * (1 - p))
        self.round(g, r, max(t, r['t0'] if k else t)); g.pop()
        if p < 1: g.rect(0, 1140, g.W, 780, C['bg'])
        self.cap.draw(g, t); invented(g, self.st)
