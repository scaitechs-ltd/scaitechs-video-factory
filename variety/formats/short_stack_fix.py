"""Stack and fix (9:16). The error is on screen in frame 0. Each cause slides in underneath and presses it tighter against the top;
then a mallet knocks the causes out one layer at a time, the tower drops, and what is left standing is the fix."""
import math
from variety.core import clamp, lerp, seg, pulse, out3, inout, back, mix, rnd, ICONS
from variety.formats._captions import (Captions, begin, check, need, roles, on, fit, invented, X0, X1, CX, MIN)

NAME = 'short_stack_fix'; TITLE = 'Stack and Fix'; VERTICAL = True
KINDS = {
    'error': 'starts a tower: text (<=22), after = text once fixed (<=22), cells [2-4 labels <=6] and only = index that stays open when fixed; or icon',
    'cause': 'a layer pushed in under the tower: text (<=20), icon',
    'strain': 'the tower shakes and the error flares; no data',
    'knock': 'layers knocked out: out [texts of layers in this tower, 1-4]',
    'fix': 'a green layer that stays: text (<=20), icon, out [layers it removes] optional',
    'proof': 'the error turns into the fixed state; no data'}
TRAITS = dict(stage='tower', camera='fixed, pan per tower', motion='press, knock out, drop', opening='error flaring', transition='pan', captions='rule')
FLOOR, TOP, W, DEP = 1112, 262, 800, 26

def make(story, style, size): return Film(story, style, size)

class Film:
    def __init__(self, story, style, size):
        check(story, size, KINDS, NAME); self.st, self.C = style, roles(style); self.T0 = begin(story); self.end = story['total']; self.W = []
        for i, b in enumerate(story['beats']):
            k = b['kind']; t = b['t0']; room = b['t1'] - t
            if i == 0 and k != 'error': raise ValueError('the first beat must be an "error"')
            if b.get('icon') and b['icon'] not in ICONS: raise ValueError(f"beat {i}: unknown icon {b['icon']!r}")
            if k == 'error':
                need(b, i, 'text', str, 22); need(b, i, 'after', str, 22); c = b.get('cells', [])
                if c and (not 2 <= len(c) <= 4 or any(len(x) > 6 for x in c) or not 0 <= b.get('only', -1) < len(c)): raise ValueError(f'beat {i} (error): 2-4 cells of 6 characters, and only = the one that stays')
                self.W.append(dict(b=b, t0=t, S=[], strain=[], proof=None))
            w = self.W[-1]
            if k in ('cause', 'fix'): need(b, i, 'text', str, 20); w['S'].append(dict(text=b['text'], icon=b.get('icon'), fix=k == 'fix', t=t, out=1e9, n=len(w['S'])))
            if k == 'strain': w['strain'].append(t)
            if k == 'proof': w['proof'] = t
            out = need(b, i, 'out', list, 4) if k == 'knock' else b.get('out', []); lag = .55 if k == 'fix' else .3; gap = min(.6, max(.25, (room - lag - .2) / max(1, len(out))))
            for j, name in enumerate(out):
                hit = [s for s in w['S'] if s['text'] == name and s['out'] > 1e8]
                if not hit: raise ValueError(f'beat {i} ({k}): no layer called {name!r} is standing')
                hit[0]['out'] = t + lag + gap * j
        for w in self.W:
            ts = sorted([s['t'] for s in w['S']]); mx = max([sum(s['t'] <= q < s['out'] for s in w['S']) for q in ts] or [0]); w['h'] = 122 if mx <= 5 else 100
        self.cap = Captions(story, self.T0, style, 'rule')
        C = self.C; m = style['main']
        self.cause = [mix(style['deep'], m, .12), mix(style['deep'], m, .4)] if style['ground'] == 'solid' else [m, mix(m, style['deep'], .5)]; self.good = C['goodfill']; self.bad = C['warnfill']
        if style['theme'] in ('mri', 'devops'): self.cause = [mix(style['soft'], m, .22), mix(style['soft'], m, .42)]      # green sections: causes stay pale, only the fix is solid green

    # ---- heights ----
    def up(self, s, t):
        """0..1: how much room a layer takes in the tower."""
        a = seg(t, s['t'] - .05, .32, out3)
        if t > s['out'] + .06: a *= 1 - clamp((t - s['out'] - .06) / .24) ** 2
        return a
    def heights(self, w, t):
        S = [s for s in w['S'] if s['t'] - .05 < t and t < s['out'] + .3]; H = {}; newer = 0.0
        for s in reversed(S):                                # older layers thin out when the tower is very long
            u = self.up(s, t); thin = clamp(newer - 5); gone = clamp(newer - 8); H[s['n']] = u * lerp(lerp(w['h'], 22, thin), 0, gone); newer += u
        return S, H
    def slab(self, g, x, y, ww, h, col, text='', icon=None, a=1.0, jag=0):
        """A layer with a top and a side face; x, y = top left of the front."""
        if h < 2: return
        g.poly([(x, y), (x + DEP, y - DEP * .55), (x + ww + DEP, y - DEP * .55), (x + ww, y)], mix(col, '#FFFFFF', .28), None, a=a)
        g.poly([(x + ww, y), (x + ww + DEP, y - DEP * .55), (x + ww + DEP, y + h - DEP * .55), (x + ww, y + h)], mix(col, '#000000', .3), None, a=a)
        g.rect(x, y, ww, h, col, r=0, a=a); ink = on(col, '#FFFFFF', self.st['deep'])
        if text and h > 70:
            z = 58
            while g.width(text, z, True) > ww - 170 and z > MIN: z -= 2
            g.text(text, x + 132, y + h / 2 + z * .35, z, ink, True, a=a)
            if icon: g.icon(icon, x + 70, y + h / 2, 62, ink, 1, a)
    def plate(self, g, w, t, bot):
        """The error itself: fills whatever room the tower leaves it."""
        C = self.C; b = w['b']; pr = w['proof']; q = seg(t, pr + .15, .55, inout) if pr else 0; top = TOP; h = bot - top; x = X0 + 4; col = self.bad
        flare = max([0] + [1 - clamp((t - s) / 1.6) for s in w['strain'] if t >= s]); fl = .5 + .5 * math.sin(7.5 * (t - self.T0) + 1.2)
        self.slab(g, x, top, W, h, col)
        if q > 0:                                            # the fixed state wipes in from the foundation
            g.push(); g.clip_rrect(x - 2, bot - (h + 30) * q, W + DEP + 4, (h + 30) * q + 1); self.slab(g, x, top, W, h, self.good); g.pop()
        ink = '#FFFFFF'; z = 74
        while max(g.width(b['text'], z, True), g.width(b['after'], z, True)) > W - 64: z -= 2
        c = b.get('cells'); ty = top + (min(112, h * .42) if c or b.get('icon') else h / 2 + z * .35)
        g.text(b['text'], x + 32, ty, z, ink, True, a=clamp(1 - 2 * q)); g.text(b['after'], x + 32, ty, z, ink, True, a=clamp(2 * q - 1))
        y0 = ty + 34; ch = bot - y0 - 28
        if c:
            n = len(c); cw = (W - 64 - 16 * (n - 1)) / n; u = (t - self.T0) * 1.1 + .22; m = 2 * n - 2; j = int(u) % m; fr = inout(clamp((u % 1) / .5))
            go = lambda v: v if v < n else m - v; at = lerp(go(j), go((j + 1) % m), fr)      # to the last site and back again
            for i, l in enumerate(c):
                keep = i == b['only']; lit = 1 if keep else 1 - q; hot = max(0, 1 - abs(at - i)) * (1 - q) + flare * fl * (not keep)
                xx = x + 32 + i * (cw + 16); base = mix(self.bad, self.good, q); f = mix(mix(base, '#FFFFFF', .94), base, 1 - lit) if lit < 1 else mix(base, '#FFFFFF', .94)
                lift = 10 * hot; f = mix(f, mix(base, '#FFFFFF', .62), clamp(hot) * .6); g.rect(xx, y0 - lift, cw, ch, f, mix(base, '#FFFFFF', .55), 4, 8); tc = mix(mix('#FFFFFF', base, .1), mix(base, '#000000', .45), clamp(lit * 1.5 - .3))
                s = MIN
                if ch > 220:
                    v = clamp((ch - 220) / 60); ic = min(cw * .66, ch * .42); up = ch * .16 * clamp((ch - 400) / 80); g.text(l, xx + cw / 2, y0 + ch - 34 - lift, s, tc, True, align='c')
                    if lit > .5: g.icon('building', xx + cw / 2, y0 + (ch - 70) / 2 - lift - up, ic, tc, 1, v * clamp(lit * 2 - 1))
                    else: g.icon('lock', xx + cw / 2, y0 + (ch - 70) / 2 - lift - up, ic, tc, 1, v * clamp(1 - lit * 2))
                elif ch > 56: g.text(l, xx + cw / 2, y0 + ch / 2 + 17 - lift, s, tc, True, align='c')
            pv = clamp((ch - 400) / 80)
            if pv > 0:                                       # the one user walks through every open site; after the fix only through the own one
                pos = lerp(at, b['only'], q); hop = math.sin(math.pi * fr) * (1 - q); s = min(cw * .6, 118)
                px, py = x + 32 + pos * (cw + 16) + cw / 2, y0 + ch - 100 - s * .55 - 26 * hop; tc = mix(self.bad, self.good, q); g.circle(px, py, s * .66, tc, a=pv); g.icon('person', px, py, s * .72, '#FFFFFF', 1, pv)
        elif b.get('icon') and ch > 90: s = min(ch * .8, 330); g.icon(b['icon'] if q < .5 else 'tick', x + W / 2, y0 + ch / 2, s * (1 + .05 * fl * (1 - q)), ink)
    def mallet(self, g, x, y, h, a=1.0):
        C = self.C; hd = mix(self.st['pop'], '#000000', .12); m = y + h / 2; g.rect(x - 700, m - 15, 640, 30, C['ink'], r=15, a=a); g.rect(x - 118, m - h * .62, 118, h * 1.24, hd, r=16, a=a); g.rect(x - 30, m - h * .62, 30, h * 1.24, mix(hd, '#000000', .25), r=10, a=a)
    def tower(self, g, w, t):
        C = self.C; S, H = self.heights(w, t); y = FLOOR; hits = [s['out'] for s in w['S'] if s['out'] < t]; land = max(hits) + .3 if hits else -9
        bounce = 12 * math.exp(-7 * (t - land)) * abs(math.sin(16 * (t - land))) if t >= land > 0 else 0
        st = max([0] + [1 - clamp((t - s) / 1.5) for s in w['strain'] if t >= s]); calm = seg(t, w['proof'], .4) if w['proof'] else 0; load = len(S)
        shake = lambda q: (math.sin(31 * t) + .6 * math.sin(47 * t)) * (1.1 * (1 - calm) + 7 * st) * q
        sway = math.sin(1.9 * t) * min(load, 6) * 1.5 * (1 - calm)
        mal = []
        for k, s in enumerate(reversed(S)):
            h = H[s['n']]; full = w['h']; jx = (rnd('jx', s['n'], s['text']) - .5) * 26 * (0 if s['fix'] else 1); col = self.good if s['fix'] else self.cause[s['n'] % 2]; hgt = (FLOOR - y) / 860
            x = X0 + 4 + jx + sway * hgt + shake(hgt); u = t - s['out']
            if u < 0:
                p = seg(t, s['t'] + .02, .42, out3); y -= h; self.slab(g, lerp(-W - 60, x, p), y, W, max(h, 1), col, s['text'], s['icon'])
                if s['out'] - t < .3: mal.append((lerp(X0 - 330, x, clamp((.3 - s['out'] + t) / .3) ** 2), y, h))
            else:
                y -= h; yy = y + h - full; v = max(0, u - .28)       # shoots out sideways, then falls
                mal.append((x + 130 * math.sin(min(u / .3, 1) * math.pi) - 520 * clamp((u - .12) / .18), yy, full))
        self.plate(g, w, t, y + (bounce if S else 0))
        for x, yy, h in mal: self.mallet(g, x, yy, h)
        for s in w['S']:                                     # layers in flight are in front of everything
            u = t - s['out']
            if 0 <= u < 1.1:
                col = self.good if s['fix'] else self.cause[s['n'] % 2]; below = sum(H.get(q['n'], 0) for q in S if q['n'] > s['n']); y0 = FLOOR - below - w['h']
                g.push(); g.move(CX + 1500 * u, y0 + w['h'] / 2 + 900 * u * u); g.rot(.5 * u); self.slab(g, -W / 2, -w['h'] / 2, W, w['h'], col, s['text'], s['icon']); g.pop()
    def draw(self, g, t):
        t = min(max(t, self.T0), self.end); C = self.C; g.clear(C['bg']); k = max(i for i, w in enumerate(self.W) if i == 0 or w['t0'] - .3 <= t); p = seg(t, self.W[k]['t0'] - .3, .6, inout) if k else 1
        ground = mix(C['bg'], C['ink'], .16)
        for j, dx in ((k - 1, -1200 * p), (k, 1200 * (1 - p))) if p < 1 else ((k, 0),): g.push(); g.move(dx, 0); self.tower(g, self.W[j], min(t, self.W[k]['t0']) if j < k else max(t, self.W[k]['t0'] if k else t)); g.pop()
        g.rect(-10, FLOOR, g.W + 20, 14, ground); self.cap.draw(g, t); invented(g, self.st)
