"""V4 style 'archive': a toned print taped on warm paper; a blueprint-blue drawing grows over its edge and becomes the new building.

The drawing follows the photograph: DRAW holds, per photo id, the line of the old front in picture units (0..1 of the width).
Photos without an entry get the general one. Kinds: title, number, list, end (see v4_base)."""
import math
import numpy as np
from variety import core, pictures
from variety.core import seg, inout, out3, lerp, clamp
from variety.formats import v4_base as B
from variety.formats.v4_base import Base, face, logo, photo, record

NAME, TITLE, VERTICAL = 'v4_archive', 'Archive print and blueprint', True
KINDS = {'title': 'head (2 lines, <=28 characters each), sub, photo', 'number': 'value (<=6 characters), text, photo (optional)',
         'list': 'head, items [2-4 texts], photo (optional)', 'end': 'version, date'}
TRAITS = dict(stage='desk', camera='fixed', motion='assembly', opening='print laid on paper', transition='redraw')
PAPER, INK, DIM, BLUE, PALE, WASH = '#EFE7D8', '#2A2520', '#6A5F52', '#1B4B9B', '#9DB4D3', '#E3EAF1'
TYPE, BODY = 'V4 Special Elite', 'V4 Courier Prime'
# base: a point on the top edge of the old front; slope: its fall to the right; keep: lines of the front to trace (height at the left edge, slope); cols: column edges (x0, y0, x1)
DRAW = {'stock_exchange': dict(base=(.30, .004), slope=.58, keep=((-.170, .58), (-.095, .58), (.168, .49)), cols=((.0, .50), (.135, .56), (.335, .70), (.505, .76)))}
DRAW['classical_front'] = DRAW['stock_exchange']          # the same picture without its lettering
PLAIN = dict(base=(.30, .10), slope=.0, keep=((.10, 0), (.16, 0)), cols=())
FLOORS = (3, 3, 4, 5, 6, 7, 7)

def print_tone(a):
    h, w = a.shape[:2]; q = B.tone(a, '#43352A', '#F6EBD6', 1.02, .80); r = np.random.RandomState(7)
    n = r.normal(0, .030, (h, w, 1)).astype(np.float32); y, x = np.mgrid[0:h, 0:w]; e = np.minimum(np.minimum(x, w - x) / w, np.minimum(y, h - y) / h); fade = np.clip(1 - e / .07, 0, 1)[..., None] * .22
    return B.clamp_a((q + n) * (1 - fade) + np.array([.80, .90, .96], np.float32) * fade)

def ln(g, pts, col, lw=4, p=1.0, **k):
    if p > .001: g.line(pts, col, lw, p, **k)
def fit(g, s, size, width, bold=False):
    while g.width(core.house(s), size, bold) > width: size -= 1
    return size

class Film(Base):
    PAGE = dict(bg=PAPER, ink=INK, dim=DIM, accent=BLUE, dark=False, head=TYPE, body=BODY)
    # ---------- the table ----------
    def paper(self, g):
        W, H = self.W, self.H; g.clear(PAPER)
        for i in range(520):
            x, y, a = core.rnd('f', i) * W, core.rnd('g', i) * H, core.rnd('h', i) * 6.3; n = 5 + 16 * core.rnd('l', i); ln(g, [(x, y), (x + n * math.cos(a), y + n * math.sin(a))], '#A08C6C', 1, a=.20)
    def sheet(self, g, x, y, w, h, p=1.0, step=30):
        """Squared drawing paper, its lines ruled one after the other."""
        g.rect(x + 5, y + 7, w, h, '#6B5B45', a=.13 * min(1, p * 3)); g.rect(x, y, w, h, '#F5F2EA', a=min(1, p * 3)); n, m = int(w // step), int(h // step)
        for i in range(n + 1): ln(g, [(x + i * step, y), (x + i * step, y + h)], PALE, 1.8 if i % 5 == 0 else 1, seg(p, .5 * i / (n + 1), .5), a=.62 if i % 5 == 0 else .38)
        for j in range(m + 1): ln(g, [(x, y + j * step), (x + w, y + j * step)], PALE, 1.8 if j % 5 == 0 else 1, seg(p, .5 * j / (m + 1), .5), a=.62 if j % 5 == 0 else .38)
    def tape(self, g, x, y, an, w=150, h=44):
        g.push(); g.move(x, y); g.rot(an); g.rect(-w / 2, -h / 2, w, h, '#DCC48E', a=.74)
        for k in (-.22, .15): g.rect(-w / 2, h * k, w, 2, '#FFFFFF', a=.25)
        for s in (-1, 1): ln(g, [(s * w / 2, -h / 2), (s * w / 2, h / 2)], '#B89B60', 1.5, a=.5)
        g.pop()
    def card(self, g, b, x, y, w, small=False):
        """The mounted print. (x, y, w) is the picture itself; returns its height."""
        r = record(b['photo']); h = w * r['px'][1] / r['px'][0]; e = 14 if small else 22; cs = 30 if self.v and not small else 22 if small else 24; foot = cs * 2.1
        for k, a in ((3, .10), (8, .08), (15, .05)): g.rect(x - e + k * .5, y - e + k, w + 2 * e, h + e + foot, '#3A2A14', a=a)
        g.rect(x - e, y - e, w + 2 * e, h + e + foot, '#FBF7EE'); photo(g, b['photo'], x, y, w, h, print_tone, 'archive', up=2.0); g.rect(x, y, w, h, stroke='#8A7A63', lw=1.2, a=.6)
        with face(g, BODY): c = self.credit(b); g.text(c, x + w, y + h + foot * .66, fit(g, c, cs, w), DIM, align='r')
        return h
    # ---------- the drawing that grows out of the print ----------
    def drawing(self, g, b, x, y, w, u, dur):
        D = DRAW.get(b['photo'], PLAIN); r = record(b['photo']); hh = r['px'][1] / r['px'][0]; m = D['slope']; bx, by = D['base']; bw, fh, x0 = .136, .124, .19; lw = 3.2 if not self.v else 3.8
        P = lambda X, Y: (x + X * w, y + Y * w); base = lambda X: by + m * (X - bx); n = len(FLOORS); q = lambda a, d: seg(u, a * dur, d * dur, inout)
        # construction lines first: thin, long, past the print on both sides
        for k, (y0, sl) in enumerate(D['keep']):
            f = lambda X: y0 + sl * X; ln(g, [P(-.08, f(-.08)), P(1.16, f(1.16))], '#F5F2EA', lw * 2.2, q(.02 + .04 * k, .22), a=.55); ln(g, [P(-.08, f(-.08)), P(1.16, f(1.16))], BLUE, lw * (1 if k == 0 else .6), q(.02 + .04 * k, .22))
        for k, (cx, cy) in enumerate(D['cols']):
            for wd, col, a in ((lw * 2.2, '#F5F2EA', .55), (lw * .8, BLUE, 1)): ln(g, [P(cx, cy), P(cx + .012, hh)], col, wd, q(.10 + .03 * k, .16), a=a)
        # new floors: washed faces, then lines, bay by bay
        for i in reversed(range(n)):
            X0, X1 = x0 + i * bw, x0 + (i + 1) * bw; low = FLOORS[i - 1] if i else 0; s = .20 + .055 * i
            for j in range(FLOORS[i]):
                p = q(s + .045 * j, .11)
                if p <= 0: continue
                a, c = base(X0) - j * fh, base(X1) - j * fh; Q = [P(X0, a), P(X1, c), P(X1, c - fh), P(X0, a - fh)]
                g.poly(Q, fill=WASH if (i * 3 + j * 5) % 7 else '#B9CCE4', a=p); ln(g, Q + Q[:1], BLUE, lw, p)
                mid = [(P(lerp(X0, X1, .5), lerp(a, c, .5))), P(lerp(X0, X1, .5), lerp(a, c, .5) - fh)]; ln(g, mid, BLUE, lw * .4, p, a=.8)
                if j >= low:     # the side that turns the corner, seen from below
                    dx, dy = -.075, .036; S = [P(X0, a), P(X0 + dx, a + dy), P(X0 + dx, a + dy - fh), P(X0, a - fh)]; g.poly(S, fill='#8FABD0', a=p); ln(g, S, BLUE, lw * .9, p)
        # dimension along the right side and over the roof
        X = x0 + n * bw + .035; yb, yt = base(X), base(X) - FLOORS[-1] * fh; p = q(.70, .14); ln(g, [P(X, yb), P(X, yt)], BLUE, lw * .55, p)
        for j in range(FLOORS[-1] + 1):
            if p > 0 and p >= j / FLOORS[-1]: a, c = P(X, yb - j * fh); ln(g, [(a - 9, c + 9), (a + 9, c - 9)], BLUE, lw * .8)
    def heading(self, g, s, x, y, size, width, u, col=INK):
        L = s.split('\n'); size = min(fit(g, l, size, width) for l in L); k = 0; n = int(clamp(u / .9) * len(s) + .5)
        for i, l in enumerate(L): g.text(l[:max(0, n - k)], x, y + i * size * 1.28, size, col); k += len(l) + 1
        return y + (len(L) - 1) * size * 1.28, size
    # ---------- kinds ----------
    def k_title(self, g, b, u, d):
        v, W, H = self.v, self.W, self.H; self.paper(g); dur = min(d * .72, 5.2); ph = b.get('photo')
        if v: x, y, w, S = 122, 905, 740, (60, 520, 960, 1110); tx, ty, tw, ts = 72, 268, 936, 78
        else: x, y, w, S = 1130, 432, 590, (1000, 60, 860, 930); tx, ty, tw, ts = 96, 408, 850, 76
        self.sheet(g, *S, p=seg(u, 0, 1.2, inout) * .75 + .25)
        if ph:
            g.push(); g.move(x + w / 2, y + w * .4); g.rot(-.030); z = 1 + .012 * clamp(u / d); g.zoom(z); g.move(-x - w / 2, -y - w * .4)
            h = self.card(g, b, x, y, w); self.drawing(g, b, x, y, w, u - .3, dur); e = 22; self.tape(g, x - e + 6, y - e + 10, -.75, 130 if v else 112, 40); self.tape(g, x - e + 8, y + h + 44, .75, 130 if v else 112, 40); g.pop()
        logo(g, tx, 84 if v else 96, 58 if v else 54)
        with face(g, TYPE): yy, sz = self.heading(g, b['head'], tx, ty, ts, tw, u + .35)
        if b.get('sub'):
            with face(g, BODY): g.text(b['sub'], tx, yy + (78 if v else 92), fit(g, b['sub'], 46 if v else 40, tw), BLUE, True, a=seg(u, .9, .6))
    def k_number(self, g, b, u, d):
        v, W, H = self.v, self.W, self.H; self.paper(g); ph = b.get('photo'); p = seg(u, .1, 1.3, inout); S = (60, 180, 960, 760 if ph else 1200) if v else (72, 72, 1060 if ph else 1776, 900); self.sheet(g, *S, p=seg(u, 0, 1.0) * .7 + .3)
        x, y, w = (150, 610, 780) if v else (210, 560, 790 if ph else 1300)
        if not ph and v: y = 760
        with face(g, TYPE):
            s = fit(g, b['value'], 380 if v else 400, w); tw = g.width(b['value'], s); top = y - s * .70
            x = S[0] + (S[2] - tw) / 2
            g.text(b['value'], x, y, s, INK, a=seg(u, 0, .5))
        # measured like a part: construction lines, then a dimension under it
        for yy in (top, y): ln(g, [(S[0], yy), (S[0] + S[2], yy)], BLUE, 2.4, p)
        for xx in (x, x + tw): ln(g, [(xx, top - 60), (xx, y + 125)], BLUE, 2.4, seg(u, .5, .8, inout))
        q = seg(u, 1.0, .8, inout); m = x + tw / 2; ln(g, [(m, y + 100), (m - tw / 2, y + 100)], BLUE, 4, q, head=22); ln(g, [(m, y + 100), (m + tw / 2, y + 100)], BLUE, 4, q, head=22)
        with face(g, BODY): g.para(b['text'], S[0] + 50, y + 150, S[2] - 100, 54 if v else 50, INK, True, align='c', a=seg(u, 1.2, .6), max_lines=2, min_size=44 if v else 36)
        if ph:
            px, py, pw = (190, 1010, 640) if v else (1250, 270, 520); g.push(); g.move(px + pw / 2, py + 200); g.rot(.028); g.move(-px - pw / 2, -py - 200); h = self.card(g, b, px, py, pw); self.tape(g, px + pw / 2, py - 22, .04); g.pop()
    def elevation(self, g, x, y, s, k, n, u):
        """The same small front in four states: outlined, marked, extended, joined. (x, y) = lower left corner, s = width."""
        q = lambda a, d=.5: seg(u, a, d, inout); f = s * .56; h = s * .40; L = lambda pts, a, lw=3.4, d=.5, dash=None: ln(g, [(x + X * s, y - Y * s) for X, Y in pts], BLUE, lw, q(a, d), dash=dash); R = lambda X, Y, w_, h_, a, col=BLUE: g.rect(x + X * s, y - (Y + h_) * s, w_ * s, h_ * s, col, a=q(a) * .95)
        last = k == n - 1 and n > 2 or k >= 2
        if last:
            for i in range(4):
                for j in range(4):
                    a = .15 + .06 * (i + j); X, Y = .06 + i * .10, .40 + j * .13; R(X, Y, .10, .13, a, '#B9CCE4' if (i * 2 + j) % 5 == 0 else WASH); L([(X, Y), (X + .10, Y), (X + .10, Y + .13), (X, Y + .13), (X, Y)], a, 2.6, .35)
            g.poly([(x, y - .40 * s), (x + .52 * s, y - .40 * s), (x + .26 * s, y - .56 * s)], fill=BLUE, a=q(.3))          # the old front stays in front
        dash = [10, 9] if k == 0 else None; solid = k >= 1
        if solid:
            for i in range(4): R(.055 + i * .128, .06, .055, .28, .25 + .1 * i)
            R(0, 0, .52, .035, .2)
            c = q(.6); g.poly([(x, y - .40 * s), (x + .52 * s, y - .40 * s), (x + .26 * s, y - .56 * s)], fill=BLUE, a=.95 * c)
        L([(0, 0), (.52, 0), (.52, .06), (0, .06), (0, 0)], .0, dash=dash); L([(0, .34), (.52, .34), (.52, .40), (0, .40), (0, .34)], .3, dash=dash); L([(0, .40), (.26, .56), (.52, .40)], .5, dash=dash)
        for i in range(4):
            for e in (0, .055): L([(.055 + i * .128 + e, .06), (.055 + i * .128 + e, .34)], .15 + .08 * i, 2.6, dash=dash)
        L([(-.06, 0), (1.06, 0)], 0, 2)
    def k_list(self, g, b, u, d):
        v, W, H = self.v, self.W, self.H; self.paper(g); I = b['items'][:4]; n = len(I); ph = b.get('photo'); gap = min(1.1, d * .6 / n); hw = (540 if ph else 936) if v else (1240 if ph else 1700)
        S = (48, 430, 984, 1170) if v else (72, 410 if ph else 330, 1776, 580 if ph else 650); self.sheet(g, *S, p=seg(u, 0, 1.0) * .7 + .3)
        with face(g, TYPE):
            hs, x0 = 74, self.m
            if v and g.width(b['head'], 74) > hw or ph and v: g.para(b['head'], x0, 170, hw, 70, INK, max_lines=3, min_size=50, lead=1.2)
            else: g.text(b['head'], x0, 300 if v else 226, fit(g, b['head'], hs, hw), INK)
        logo(g, self.m, 84 if v else 60, 58 if v else 54)
        if ph:
            pw = 322; px, py = (682, 84) if v else (1500, 66); g.push(); g.move(px, py); g.rot(.03); g.move(-px, -py); self.card(g, b, px, py, pw, small=True); g.pop()
        for k, it in enumerate(I):
            t = u - .25 - k * gap; p = seg(t, 0, .4)
            if v:
                rh = S[3] / n; y0 = S[1] + k * rh; s = min(310, rh * .92); self.elevation(g, 104, y0 + rh * .5 + s * .38, s, k, n, t)
                with face(g, BODY): L = g.wrap(it, 50, 500, True); g.para(it, 480, y0 + rh / 2 - len(L) * 31, 500, 50, INK, True, a=p, max_lines=3, min_size=44, lead=1.2)
                if k: ln(g, [(S[0], y0), (S[0] + S[2], y0)], BLUE, 2.4, p)
            else:
                cw = S[2] / n; x0 = S[0] + k * cw; s = min(450, cw * .82); self.elevation(g, x0 + (cw - s) / 2, 800, s, k, n, t)
                with face(g, BODY): g.para(it, x0 + 30, 838, cw - 60, 42, INK, True, align='c', a=p, max_lines=2, min_size=34, lead=1.2)
                if k: ln(g, [(x0, S[1]), (x0, S[1] + S[3])], BLUE, 2.4, p)
    def k_end(self, g, b, u, d):
        """The title block of a drawing: ruled cells, logo on top."""
        v, W, H = self.v, self.W, self.H; self.paper(g); q = lambda a, dd=.6: seg(u, a, dd, inout)
        x, y, w, h = (72, 420, 936, 1090) if v else (260, 130, 1400, 740); self.sheet(g, x, y, w, h, p=seg(u, 0, .9) * .7 + .3)
        ln(g, [(x, y), (x + w, y), (x + w, y + h), (x, y + h), (x, y)], BLUE, 6, q(0, .9)); a, c = (y + h * .36, y + h * .72) if v else (y + h * .44, y + h * .74); lh = 130 if v else 140; lw = lh * 1554 / 292; g.rect(x + 3, y + 3, w - 6, a - y - 3, '#FBF8F1')
        ln(g, [(x, a), (x + w, a)], BLUE, 4, q(.3)); ln(g, [(x, c), (x + w, c)], BLUE, 4, q(.45)); logo(g, W / 2, (y + a) / 2 - lh / 2, lh, False, 'c'); ver = f"Version {b['version']}"; t = q(.6)
        with face(g, TYPE):
            if v: g.text(ver, W / 2, a + 190, 104, INK, align='c', a=t)
            else: ln(g, [(x + w / 2, a), (x + w / 2, c)], BLUE, 4, q(.5)); g.text(ver, x + w * .25, (a + c) / 2 + 24, 72, INK, align='c', a=t); g.text(b['date'], x + w * .75, (a + c) / 2 + 20, 54, INK, align='c', a=t)
        with face(g, BODY):
            if v: g.text(b['date'], W / 2, a + 290, 54, DIM, True, align='c', a=t)
            g.text(B.URL, W / 2, (c + y + h) / 2 + 18, 60, BLUE, True, align='c', a=q(.75)); yy = 1590 if v else 958; g.text(B.NOTE, W / 2, yy, 32 if v else 30, DIM, align='c')
            if self.ai: g.text(pictures.AI_LABEL, W / 2, yy - (48 if v else 42), 32 if v else 30, DIM, align='c')
        self.tape(g, x + 10, y + 6, -.75); self.tape(g, x + w - 10, y + 6, .75)

def make(story, style, size): return Film(story, style, size)
