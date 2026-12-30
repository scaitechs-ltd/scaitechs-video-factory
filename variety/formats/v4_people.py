"""People: warm daylight. The picture of people leads and stays; a cream hill (upright) or a cream shore (wide) rises and falls beside the
faces and carries the words. One continuous picture, one soft edge that moves, no cuts."""
import math
import cairocffi as cairo
import numpy as np
from variety import pictures
from variety.core import clamp, lerp, seg, inout, out3, back, linear, hx
from variety.formats import v4_base as V
from variety.formats.v4_base import Base, face, logo, photo

NAME, TITLE, VERTICAL = 'v4_people', 'People', True
KINDS = {'title': 'opening line: head (<=28 characters a line, use \\n), sub, photo', 'number': 'value (<=6 characters), text (<=7 words), photo',
         'list': 'head, 2 to 4 items, photo (optional: the picture before stays)', 'end': 'version, date'}
TRAITS = dict(stage='continuous photograph', camera='zoom', motion='rising curved edge', opening='people in daylight', transition='dissolve|morph')
CREAM, WHITE, INK, DIM, CORAL, SUN = '#FFF4E1', '#FFFFFF', '#43291C', '#7A5A48', '#D9532C', '#FFC24A'; FONT = 'V4 Nunito'; R = 2600; MOVE = 1.0
FACES = {'face_colleagues': (.42, .565), 'face_worried': (.5, .53)}       # middle of the faces; other pictures: their focus

def daylight(a):
    """Late-afternoon office into a warm morning: open shadows, less blue, soft highlights, a little bloom."""
    import cv2
    y = (a @ np.array([.114, .587, .299], np.float32))[..., None]; a = a + (y - a) * .06; b = np.clip(a, 0, 1) ** .60; b = b * np.array([.90, .985, 1.055], np.float32) + np.array([.030, .040, .055], np.float32)
    cold = np.clip((a[..., :1] - a[..., 2:]) * 3, 0, 1) * y; b = b + (np.array([.89, .965, 1.0], np.float32) - b) * cold * .55; s = cv2.GaussianBlur(np.clip(b - .62, 0, 1), (0, 0), a.shape[1] / 30); b = 1 - (1 - np.clip(b, 0, 1)) * (1 - s * .55)
    return np.clip((b - .5) * 1.06 + .5, 0, 1)

class Film(Base):
    PAGE = dict(bg=CREAM, ink=INK, dim=DIM, accent=CORAL, dark=False, head=FONT, body=FONT)
    def __init__(self, *a):
        super().__init__(*a); self.pid, p = [], next((b['photo'] for b in self.B if b.get('photo')), None)
        for b in self.B: p = b.get('photo') or p; self.pid.append(p)
    # ---- the world: picture, light, edge ----
    def edge(self, i): return ({'title': 1240, 'number': 1130, 'list': 1050, 'end': 770} if self.v else {'title': 790, 'number': 790, 'list': 830, 'end': 850})[self.B[i]['kind']]
    def view(self, g, i, E, t, a=1.0):
        W, H, pid = self.W, self.H, self.pid[i]; x, y, w, h = (0, 0, W, E + 70) if self.v else (E - 70, 0, W - E + 70, H)
        if not pid: g.rect(x, y, w, h, '#FFDDA6', a=a); g.circle(x + w * .6, y + h * .45, min(w, h) * .3, SUN, a=a); return
        j = i
        while j and self.pid[j - 1] == pid: j -= 1
        k = i
        while k + 1 < len(self.B) and self.pid[k + 1] == pid: k += 1
        q = clamp((t - self.B[j]['t0']) / max(8, self.B[k]['t1'] - self.B[j]['t0'])); f = FACES.get(pid) or V.record(pid).get('focus', (.5, .5))
        photo(g, pid, x, y, w, h, daylight, 'day', zoom=1.02 + .13 * math.sin(q * math.pi / 2), focus=f, a=a)
    def label(self, g, i, E, a=1.0):
        s = self.credit(dict(photo=self.pid[i]))
        if not s: return
        z = 30 if self.v else 28
        with face(g, FONT):
            w = g.width(s, z, True) + 44; h = z * 1.8; x, y = (56, E - 34 - h) if self.v else (self.W - 60 - w, 970 - h); g.rect(x, y, w, h, CREAM, r=h / 2, a=.94 * a); g.text(s, x + 22, y + h * .5 + z * .35, z, INK, True, a=a)
    def shore(self, g, E):
        W, H, c = self.W, self.H, g.c; x, y = (W / 2, E + R) if self.v else (E - R, H / 2); g.circle(x, y, R + 16, SUN); g.circle(x, y, R, CREAM)
    def draw(self, g, t):
        i = max([k for k, b in enumerate(self.B) if b['t0'] <= t + 1e-6] or [0]); b = self.B[i]; self.i = i; u, d = t - b['t0'], b['t1'] - b['t0']; T = min(MOVE, d * .4); q = inout(clamp(u / T)) if i else 1.0
        E = lerp(self.edge(max(i - 1, 0)), self.edge(i), q); g.clear(CREAM); new = i and self.pid[i] != self.pid[i - 1]
        self.view(g, i - 1 if new and q < .5 else i, E, t)
        if new and q < 1: g.rect(0, 0, self.W, self.H, CREAM, a=out3(1 - abs(2 * q - 1)))        # through light, so that two faces never mix
        # daylight from the window, breathing slowly
        W, H = self.W, self.H; sx, sy = W * (.95 + .06 * math.sin(t * .5)), H * .06; r = max(W, H) * .62; s = cairo.RadialGradient(sx, sy, 0, sx, sy, r); al = .34 + .08 * math.sin(t * .8); s.add_color_stop_rgba(0, 1, .90, .66, al); s.add_color_stop_rgba(1, 1, .86, .60, 0); g.c.set_source(s); g.c.paint()
        self.shore(g, E); self.label(g, i - 1 if new and q < .5 else i, E)
        if b['kind'] != 'end': self.sign(g, 1.0)
        elif i and u < .35 * T: self.sign(g, 1 - u / (.35 * T))
        if i and u < .35 * T: o = self.B[i - 1]; self.words(g, i - 1, o['t1'] - o['t0'], E, 1 - u / (.35 * T))
        elif i: self.words(g, i, u - .35 * T, E, 1.0)
        else: self.words(g, i, u + .9, E, 1.0)
    def sign(self, g, a):
        if a < 1: g.group()
        logo(g, self.m, 1748 if self.v else 72, 56 if self.v else 60)
        if a < 1: g.ungroup(a)
    def words(self, g, i, u, E, a):
        if a < 1: g.group()
        self.E = E; b = self.B[i]
        with face(g, FONT): getattr(self, 'k_' + b['kind'])(g, b, u, b['t1'] - b['t0'])
        if a < 1: g.ungroup(a)

    # ---- words, always on the cream ----
    def box(self): return (self.m, self.E + 78, 870) if self.v else (self.m, 0, self.E - self.m - 100)
    def fit(self, g, L, w, size, low): k = max(g.width(s, 100, True) for s in L) / 100; return max(low, min(size, w / k))
    def lines(self, g, L, x, y, z, u, col=INK, lead=1.1):
        """y = first baseline; every line settles softly. Returns the last baseline."""
        for k, s in enumerate(L): p = seg(u, k * .14, .6); g.text(s, x, y + k * z * lead + 26 * (1 - p), z, col, True, a=clamp(p * 1.6))
        return y + (len(L) - 1) * z * lead
    def k_title(self, g, b, u, d):
        x, y, w = self.box(); L = b['head'].split('\n'); n = len(L)
        if self.v: z = min(self.fit(g, L, w, 116, 46), 250 / n / 1.05); y = self.lines(g, L, x, y + z * .8, z, u); g.para(b.get('sub', ''), x, y + 48, w, 50, DIM, a=seg(u, .4, .5), max_lines=2, min_size=44) if b.get('sub') else 0
        else:
            z = self.fit(g, L, w, 108, 38); y = self.lines(g, L, x, 500 - (n - 1) * z * .5, z, u)
            if b.get('sub'): g.para(b['sub'], x, y + 44, w - 40, 44, DIM, a=seg(u, .4, .5), max_lines=3, min_size=36)
    def k_number(self, g, b, u, d):
        x, y, w = self.box(); s = str(b['value']); p = seg(u, 0, .7)
        if self.v:
            z = min(400, w / (g.width(s, 100, True) / 100)); nw = g.width(s, z, True)
            if nw < 380: g.text(s, x, y + 20 + z * .705, z, CORAL, True, a=p); h = z * .705; q = 64; n = len(g.wrap(b['text'], q, w - nw - 50, True)); g.para(b['text'], x + nw + 50, y + 20 + h / 2 - n * q * .6, w - nw - 50, q, INK, True, a=seg(u, .3, .5), max_lines=4, min_size=46, lead=1.2)
            else: z = min(z, 330); g.text(s, x, y + 10 + z * .705, z, CORAL, True, a=p); g.para(b['text'], x, y + 40 + z * .705, w, 62, INK, True, a=seg(u, .3, .5), max_lines=2, min_size=46, lead=1.15)
        else:
            z = min(400, w / (g.width(s, 100, True) / 100)); g.text(s, x, 560, z, CORAL, True, a=p); g.para(b['text'], x, 610, w - 20, 60, INK, True, a=seg(u, .3, .5), max_lines=4, min_size=40, lead=1.18)
    def k_list(self, g, b, u, d):
        x, y, w = self.box(); L = b['head'].split('\n'); I = b['items'][:4]; n = len(I); step = min(1.0, max(.3, (d - 2.4) / n))
        if self.v: z = self.fit(g, L, w, 96, 48); y = self.lines(g, L, x, y + z * .75, z, u) + 48; row = min(124, (1650 - y) / n)
        else: z = self.fit(g, L, w, 96, 40); y = self.lines(g, L, x, 330, z, u) + 60; row = min(130, (970 - y) / n)
        h = row - 18; f = min(self.fit(g, I, w - h - 40, 56 if self.v else 50, 44 if self.v else 34), h * .62)
        for k, s in enumerate(I):
            q = u - .5 - k * step; p = seg(q, 0, .6); a = clamp(p * 1.6); yy = y + k * row; tw = g.width(s, f, True); ww = h + tw + 40; xx = x - 40 * (1 - p)
            if a <= 0: continue
            g.rect(xx, yy + 5, ww, h, '#E9C79A', r=h / 2, a=.55 * a); g.rect(xx, yy, ww, h, WHITE, r=h / 2, a=a); g.circle(xx + h / 2, yy + h / 2, h * .27 * clamp(back(clamp(q / .6))), CORAL if q < step or k == n - 1 else SUN, a=a); g.text(s, xx + h, yy + h / 2 + f * .35, f, INK, True, a=a)
    def k_end(self, g, b, u, d):
        """The cream comes up, the people stay in the light above it."""
        W, H, v, E = self.W, self.H, self.v, self.E; p = seg(u, 0, .6); a = clamp(p * 1.6); o = 24 * (1 - p); q = V.NOTE
        if a <= 0: return
        g.group(); far = pictures.AI_LABEL if self.ai and self.credit(dict(photo=self.pid[self.i])) != pictures.AI_LABEL else ''
        if v:
            lh = 128; logo(g, W / 2, E + 110 + o, lh, align='c'); y = E + 110 + lh; g.text(V.URL, W / 2, y + 120 + o, 62, CORAL, True, align='c'); g.text(f"Version {b['version']}", W / 2, y + 280 + o, 96, INK, True, align='c'); g.text(b['date'], W / 2, y + 356 + o, 52, DIM, align='c'); g.text(q, W / 2, y + 520, 32, DIM, align='c'); far and g.text(far, W / 2, y + 568, 32, DIM, align='c')
        else:
            x = self.m; logo(g, x, 190 + o, 116); g.text(V.URL, x, 410 + o, 54, CORAL, True); g.text(f"Version {b['version']}", x, 590 + o, 96, INK, True); g.text(b['date'], x, 662 + o, 46, DIM); g.text(q, x, 890, 28, DIM); far and g.text(far, x, 932, 28, DIM)
        g.ungroup(a)
def make(story, style, size): return Film(story, style, size)
