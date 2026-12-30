"""Editorial: a page of a printed financial paper. Off-white stock, black ink and one red, one picture printed in dots, one very large
figure, and pages that turn. Everything on a page is fixed ink; rules wipe, pictures develop, and the page itself moves."""
import math
import cairocffi as cairo
import numpy as np
from variety import pictures
from variety.core import clamp, lerp, seg, inout, out3, hx, rnd
from variety.formats import v4_base as V
from variety.formats.v4_base import Base, face, logo, photo

NAME, TITLE, VERTICAL = 'v4_editorial', 'Editorial', True
KINDS = {'title': 'opening headline: head (<=28 characters a line, use \\n), sub, photo', 'number': 'one very large figure: value (<=6 characters), text (<=7 words), photo',
         'list': 'a column of 2 to 4 short lines: head, items, photo (optional)', 'end': 'version, date'}
TRAITS = dict(stage='printed page', camera='fixed', motion='page turn|rule wipe', opening='giant figure beside a halftone picture', transition='page turn')
PAPER, INK, DIM, RED, HAIR = '#F7F4EC', '#141414', '#55524B', '#C4161C', '#A9A498'
SERIF, SANS, FIGS = 'V4 Playfair Display', 'V4 Barlow', 'V4 Bitter'; TURN = 1.0

def halftone(cell):
    def grade(a):
        """Black dots on paper, over a pale continuous tone, so that a small copy reads as newsprint."""
        y = a @ np.array([.114, .587, .299], np.float32); lo, hi = np.percentile(y, (2, 99)); y = np.clip((y - lo) / (hi - lo + 1e-6), 0, 1) ** .72; h, w = y.shape
        Y, X = np.mgrid[0:h, 0:w].astype(np.float32); k = 2 * math.pi / cell / math.sqrt(2); s = (np.cos((X + Y) * k) + np.cos((X - Y) * k)) * .25 + .5
        ink = np.clip(((1 - y) - s) * 3.2 + .5, 0, 1) * .62 + (1 - y) * .36; r = np.random.default_rng(4).normal(0, .025, y.shape).astype(np.float32); ink = np.clip(ink + r, 0, 1)[..., None]
        p, d = (np.array(hx(c)[:3][::-1], np.float32) for c in ('#EFEBE0', INK)); return p + (d - p) * ink
    return grade

class Film(Base):
    PAGE = dict(bg=PAPER, ink=INK, dim=DIM, accent=RED, dark=False, head=SERIF, body=SANS)
    def draw(self, g, t):
        i = max([k for k, b in enumerate(self.B) if b['t0'] <= t + 1e-6] or [0]); b = self.B[i]; self.i = i; u, d = t - b['t0'], b['t1'] - b['t0']; T = min(TURN, d * .4)
        if i == 0 or u >= T: return self.page(g, i, u)
        self.page(g, i - 1, self.B[i - 1]['t1'] - self.B[i - 1]['t0'] + u); W, H, c = self.W, self.H, g.c; p = inout(clamp(u / T)); sk = H * .10
        F = lerp(W + sk, -sk - 4, p); fl = min(W + sk - F, W * .62) * lerp(1, .7, p); c.save(); c.move_to(F + sk, 0); c.line_to(W, 0); c.line_to(W, H); c.line_to(F - sk, H); c.close_path(); c.clip(); self.page(g, i, u)
        n = math.hypot(H, 2 * sk); nx, ny = H / n, 2 * sk / n; q = cairo.LinearGradient(F, H / 2, F + 90 * nx, H / 2 + 90 * ny); q.add_color_stop_rgba(0, 0, 0, 0, .28); q.add_color_stop_rgba(1, 0, 0, 0, 0); c.set_source(q); c.paint(); c.restore()
        # the back of the page that is turning
        q = cairo.LinearGradient(F - (fl + 60) * nx, H / 2 - (fl + 60) * ny, F - fl * nx, H / 2 - fl * ny); q.add_color_stop_rgba(0, 0, 0, 0, 0); q.add_color_stop_rgba(1, 0, 0, 0, .22); c.set_source(q); c.move_to(F + sk - fl - 80, 0); c.line_to(F + sk - fl + 1, 0); c.line_to(F - sk - fl + 1, H); c.line_to(F - sk - fl - 80, H); c.close_path(); c.fill()
        q = cairo.LinearGradient(F - fl * nx, H / 2 - fl * ny, F, H / 2)
        for s, col in ((0, '#FBF8F0'), (.5, '#F1ECE0'), (.8, '#FFFDF8'), (.93, '#E6E0D2'), (1, '#C2BBAA')): q.add_color_stop_rgba(s, *hx(col))
        c.set_source(q); c.move_to(F + sk - fl, 0); c.line_to(F + sk, 0); c.line_to(F - sk, H); c.line_to(F - sk - fl, H); c.close_path(); c.fill()
    def page(self, g, i, u):
        b = self.B[i]; self.i = i; getattr(self, 'k_' + b['kind'])(g, b, u, b['t1'] - b['t0'])

    # ---- ink ----
    def wait(self): return -1.0 if self.i == 0 else TURN * .45
    def rule(self, g, x, y, w, p, h=2, col=INK): g.rect(x, y, w * clamp(p), h, col)
    def masthead(self, g, u):
        g.clear(PAPER); m, W, v = self.m, self.W, self.v; y = 64 if v else 56; logo(g, m, y, 60 if v else 56); y += 84 if v else 76; g.rect(m, y, W - 2 * m, 7, INK); g.rect(m, y + 13, W - 2 * m, 1.6, INK); return y + 15
    def fit(self, g, lines, w, size, bold=True, name=SERIF, low=None):
        with face(g, name):
            k = max(g.width(s, 100, bold) for s in lines) / 100
        return max(low or (46 if self.v else 36), min(size, w / k))
    def head(self, g, lines, x, y, w, size, u, col=INK, lead=1.1):
        """Headline; y = top of the first capitals. Each line is printed from behind its own rule. Returns the last baseline."""
        z = self.fit(g, lines, w, size); y += z * .71
        for k, s in enumerate(lines):
            p = seg(u, k * .12, .55); c = g.c; c.save(); c.rectangle(x - 10, y - z * .95, w + 40, z * 1.28); c.clip()
            with face(g, SERIF): g.text(s, x, y + (1 - p) * z * 1.1, z, col, True)
            c.restore(); y += z * lead
        return y - z * lead
    def picture(self, g, b, x, y, w, h, u, d, way='down', cred=True):
        """The one picture, printed in dots; it develops behind a wipe and then drifts slowly under its frame."""
        p = seg(u, 0, .8, inout) if self.i else 1.0; r = V.record(b['photo']); up = max(1.0, round(1700 / r['px'][0], 2)); k = max(w / r['px'][0], h / r['px'][1]) / up; cell = max(7.0, (9.0 if self.v else 8.0) / k)
        c = g.c; c.save(); c.rectangle(x, y, w if way == 'down' else w * p, h * p if way == 'down' else h); c.clip()
        photo(g, b['photo'], x, y, w, h, halftone(cell), f'ed{cell:.1f}', zoom=1.05 + .10 * clamp(u / 8), dx=lerp(-.25, .25, clamp(u / 8)), up=up); c.restore()
        if p < 1: g.rect(x, y + h * p - 4, w, 8, RED) if way == 'down' else g.rect(x + w * p - 4, y, 8, h, RED)
        if cred:
            z = 28 if self.v else 24
            with face(g, SANS):
                s = self.credit(b); q = min(max(x, self.m), self.W - self.m - g.width(s, z)); g.text(s, q, y + h + z * 1.35, z, DIM)
    def ink(self, g, s):
        with face(g, self.cut(s)): g.font(100, True); return tuple(q / 100 for q in g.c.text_extents(s))      # x bearing, y bearing, width, height for 1 px of size
    def cut(self, s): return SERIF if len(s) == 1 else FIGS      # Playfair figures hang below the line: only for one figure alone
    def figure(self, g, s, x, y, w, h, u):
        """The figure with its ink filling the box as far as it goes, top left. Returns ink width and height."""
        bx, by, iw, ih, *_ = self.ink(g, s); z = min(w / iw, h / ih); p = seg(u, 0, .7) if self.i else 1.0; c = g.c; c.save(); c.rectangle(x - 6, y - 6, iw * z + 12, ih * z + 12); c.clip()
        with face(g, self.cut(s)): g.text(s, x - bx * z, y - by * z + (1 - p) * ih * z, z, RED, True)
        c.restore(); return iw * z, ih * z

    # ---- pages ----
    def k_title(self, g, b, u, d):
        y = self.masthead(g, u); u -= self.wait(); W, H, m = self.W, self.H, self.m; L = b['head'].split('\n'); ph = b.get('photo')
        if self.v:
            if ph: self.picture(g, b, m, y + 40, W - m, 720, u, d); y0 = y + 40 + 720 + 110
            else: y0 = y + 260
            self.rule(g, m, y0, W - 2 * m, seg(u, .2, .9, inout)); y = self.head(g, L, m, y0 + 56, 890, 150, u - .1)
            if b.get('sub'):
                with face(g, SANS): g.para(b['sub'], m, y + 56, 800, 54, DIM, a=seg(u, .5, .5), max_lines=3, min_size=44)
        else:
            w = 960 if ph else W - 2 * m
            if ph: self.picture(g, b, 1140, y + 34, W - 1140, 740, u, d)
            self.rule(g, m, 330, w, seg(u, .2, .9, inout)); y = self.head(g, L, m, 390, w, 140, u - .1)
            if b.get('sub'):
                with face(g, SANS): g.para(b['sub'], m, y + 50, w - 100, 48, DIM, a=seg(u, .5, .5), max_lines=2, min_size=36)
    def k_number(self, g, b, u, d):
        y = self.masthead(g, u); u -= self.wait(); W, H, m = self.W, self.H, self.m; ph = b.get('photo'); val = str(b['value']); _, _, iw, ih, *_ = self.ink(g, val); slim = iw / ih < .95
        if self.v:
            y += 44
            if slim or not ph:
                nw, nh = self.figure(g, val, m, y, 500 if ph else W - 2 * m, 830, u)
                if ph: x = m + nw + 56; self.picture(g, b, x, y, W - x, nh, u, d)
                y += nh + 100
            else:
                nw, nh = self.figure(g, val, m, y, W - 2 * m, 420, u); y += nh + 50; self.picture(g, b, m, y, W - m, 860 - nh, u, d); y += 860 - nh + 90
            self.rule(g, m, y, W - 2 * m, seg(u, .3, 1.0, inout)); self.words(g, b['text'], m, y + 52, 850, 118, u - .2, 4, 1600 - y - 52)
        else:
            y += 40; bot = 960
            if slim or not ph: nw, nh = self.figure(g, val, m, y, 620 if ph else 1000, bot - y, u)
            else: nw, nh = self.figure(g, val, m, y, 900, 430, u)
            if slim or not ph: x = m + nw + 80; ty = y + (430 if ph else 240)
            else: x = m; ty = y + nh + 60
            if ph:
                if slim: self.picture(g, b, x, y, W - x, 330, u, d)
                else: self.picture(g, b, m + nw + 80, y, W - (m + nw + 80), 700, u, d)
            w = (W - m - x) if slim or not ph else nw; self.rule(g, x, ty, w, seg(u, .3, 1.0, inout)); self.words(g, b['text'], x, ty + 44, w, 104, u - .2, 3, bot - ty - 44)
    def words(self, g, s, x, y, w, size, u, most, high):
        """Broken into lines of even length, as large as fits the box."""
        with face(g, SERIF):
            z = size
            while z > 46 and (len(g.wrap(s, z, w, True)) > most or len(g.wrap(s, z, w, True)) * z * 1.1 > high or max(g.width(q, z, True) for q in g.wrap(s, z, w, True)) > w): z -= 2
            n = len(g.wrap(s, z, w, True)); q = w
            while q > 200 and len(g.wrap(s, z, q - 10, True)) == n and max(g.width(l, z, True) for l in g.wrap(s, z, q - 10, True)) <= q - 10: q -= 10
            L = g.wrap(s, z, q, True)
        return self.head(g, L, x, y, w, z, u)
    def k_list(self, g, b, u, d):
        y = self.masthead(g, u); u -= self.wait(); W, H, m = self.W, self.H, self.m; ph = b.get('photo'); I = b['items'][:4]; n = len(I); L = b['head'].split('\n'); step = min(1.1, max(.3, (d - 2.6) / n))
        if self.v:
            if ph: self.picture(g, b, m, y + 40, W - m, 400, u, d); top = y + 40 + 400 + 100
            else: top = y + 130
            y = self.head(g, L, m, top, W - 2 * m, 130 if ph else 190, u); y0 = y + (70 if ph else 130); row = min(265, (1610 - y0) / n); x, w = m, W - 2 * m; tw = 960 - m
        else:
            hw = 620; self.head(g, L, m, y + 70, hw, 150, u)
            if ph: self.picture(g, b, 0, 520, m + hw, 390, u, d)
            x = m + hw + 110; w = W - m - x; tw = w; y0 = y + 70; row = min(230, (960 - y0) / n)
        num = min(row * .62, 130)
        nx = max(g_w(g, str(k + 1), num) for k in range(n)) + 44; z = min(self.fit(g, I, tw - nx, 76 if self.v else 72, True), row * .5)
        for k, s in enumerate(I):
            p = seg(u, .35 + k * step, .7, inout); yy = y0 + k * row; self.rule(g, x, yy, w, p, 2.2); a = seg(u, .55 + k * step, .4)
            base = yy + row * .5 + num * .35
            with face(g, FIGS): g.text(str(k + 1), x, base, num, RED, True, a=a)
            with face(g, SERIF): g.text(s, x + nx, base, z, INK, True, a=a)
        self.rule(g, x, y0 + n * row, w, seg(u, .35 + n * step, .7, inout), 2.2)
        # a red marker runs down the margin side of the column, so that the eye stays with the newest line
        k = clamp((u - .35) / step, 0, n - 1); f = int(k); g.rect(x, y0 + (f + (inout(clamp((k - f) * 3)) if f < n - 1 else 0)) * row - 5, 96, 10, RED, a=seg(u, .35, .3))
    def k_end(self, g, b, u, d):
        """The back page: a colophon set flush left under the double rule."""
        g.clear(PAPER); u -= self.wait(); W, H, m, v = self.W, self.H, self.m, self.v; p = seg(u, 0, 1.0, inout)
        y = 330 if v else 150; lh = 132 if v else 120; logo(g, m, y, lh); y += lh + 56; g.rect(m, y, (W - 2 * m) * p, 9, RED); g.rect(m, y + 17, (W - 2 * m) * p, 1.6, INK); y += 17
        z = self.fit(g, [f"Version {b['version']}"], W - 2 * m if v else 1000, 150 if v else 136, name=FIGS)
        with face(g, FIGS): g.text(f"Version {b['version']}", m, y + 90 + z * .72, z, INK, True)
        y += 90 + z * .72
        with face(g, SANS):
            g.text(b['date'], m, y + (110 if v else 90), 60 if v else 50, DIM)
            if v: y += 250; self.rule(g, m, y, W - 2 * m, seg(u, .4, 1.0, inout)); g.text(V.URL, m, y + 104, 66, INK, True); y += 180; f = 1500
            else: g.text(V.URL, W - m, y, 56, INK, True, align='r'); f = 930
            self.rule(g, m, f, W - 2 * m, seg(u, .6, 1.0, inout), 1.6, HAIR); z = 32 if v else 28; g.text(V.NOTE, m, f + 56, z, DIM)
            if self.ai: g.text(pictures.AI_LABEL, m if v else W - m, f + (104 if v else 56), z, DIM, align='l' if v else 'r')
        g.rect(m + (W - 2 * m - 96) * clamp(u / max(d, 1)), (330 if v else 150) + lh + 56, 96, 9, INK, a=p)       # keeps time to the last frame

def g_w(g, s, z):
    with face(g, FIGS): return g.width(s, z, True)
def make(story, style, size): return Film(story, style, size)
