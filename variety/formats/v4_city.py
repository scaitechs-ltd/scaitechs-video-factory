"""City: one real skyline from dusk into night. A very slow pan, windows that go on one after another, a thin horizon line with a
small light travelling along it, and a few quiet words low on the frame. The windows are those of the photograph: at the start some
of them are painted out, then they come back a few at a time."""
import cairocffi as cairo
import numpy as np
from variety import pictures
from variety.core import clamp, lerp, seg, inout, hx
from variety.formats import v4_base as V
from variety.formats.v4_base import Base, NOTE, URL, clamp_a, face, logo, photo, pixels, record, shade

NAME, TITLE, VERTICAL = 'v4_city', 'City', True
KINDS = {'title': 'head (<=28 characters a line, \\n), sub, photo', 'number': 'value (<=6 characters), text, photo',
         'list': 'head, items [2-4 texts], photo (optional: the skyline stays)', 'end': 'version, date'}
TRAITS = dict(stage='one skyline', camera='pan', motion='light', opening='wide view', transition='dissolve')
PALE, SOFT, LIGHT, NIGHT = '#FBF4EA', '#E3DCD6', '#FFD9A0', '#0B1122'
STEPS = 9
_part, _sky = {}, {}

def windows(pid, up=2.0):
    """(picture enlarged, the same with its small lights painted out, switch-on step of every pixel, softness mask)"""
    if pid not in _part:
        import cv2
        a = clamp_a(cv2.resize(pixels(pid), None, fx=up, fy=up, interpolation=cv2.INTER_LANCZOS4)); a = clamp_a(a + .4 * (a - cv2.GaussianBlur(a, (0, 0), 1.6)))
        k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (17, 17)); low = cv2.GaussianBlur(cv2.morphologyEx(a, cv2.MORPH_OPEN, k), (0, 0), 5); low = low * .45 + low.mean(2, keepdims=True) * .55 * np.array([1.12, .98, .95], np.float32)
        sky = (cv2.GaussianBlur(cv2.morphologyEx(a.mean(2), cv2.MORPH_OPEN, np.ones((41, 41), np.uint8)), (0, 0), 3) > .27).astype(np.uint8); clear = cv2.erode(sky, np.ones((29, 29), np.uint8)); y = a.mean(2); thin = cv2.dilate((np.abs(y - cv2.GaussianBlur(y, (0, 0), 7)) > .028).astype(np.uint8), np.ones((13, 13), np.uint8)); clear = cv2.GaussianBlur((clear * (1 - thin)).astype(np.float32), (0, 0), 4)[..., None]       # without spires and cranes
        a = a * (1 - clear) + cv2.GaussianBlur(a, (0, 0), 9) * clear        # a clean sky: no traces of the small copy
        m = (((a - low).max(2) > .20) & (cv2.dilate(sky, np.ones((31, 31), np.uint8)) == 0)).astype(np.uint8)
        n, lab, st, _ = cv2.connectedComponentsWithStats(cv2.dilate(m, np.ones((3, 3), np.uint8))); r = np.random.RandomState(7).rand(n); step = np.where(r < .30, 0, 1 + (r - .30) / .70 * (STEPS - 1.01)).astype(np.int32); step[st[:, 4] > 420] = 0; step[0] = 0
        solid = (st[:, 4] > 350) & (st[:, 4] > .55 * st[:, 2] * st[:, 3]); solid[0] = False                                # a gap of sky between two buildings is not a window
        wide = cv2.dilate(lab.astype(np.float32), np.ones((5, 5), np.uint8)).astype(np.int32); w = ((wide > 0) & ~solid[wide]).astype(np.float32); dark = (1 - w)[..., None]
        fill = (cv2.GaussianBlur(a * dark, (0, 0), 7) + .06 * low) / (cv2.GaussianBlur(1 - w, (0, 0), 7) + .06)[..., None]      # an unlit window has the colour of the wall around it
        _part[pid] = a, np.minimum(fill, a), step[wide], w
    return _part[pid]
def open_sky(pid):
    """True for a skyline: a wide, smooth, light sky in the upper part. Only then do windows switch on and night fall."""
    if pid not in _sky:
        import cv2
        y = cv2.resize(pixels(pid).mean(2), (96, 80), interpolation=cv2.INTER_AREA)[:32]; _sky[pid] = record(pid)['kind'] != 'ai_people' and bool((np.abs(y - cv2.GaussianBlur(y, (0, 0), 2)) < .02).mean() > .7 and y.mean() > .25)
    return _sky[pid]
def state(pid, k):
    """Surface at step k of the evening: k = 0 dusk, STEPS - 1 night."""
    key = ('city', pid, k)
    if key not in V._surf:
        import cv2
        if not open_sky(pid): return V.surface(pid, lambda q: q * .92, 'city')
        a, low, step, m = windows(pid); off = cv2.GaussianBlur((m * (step > k)).astype(np.float32), (0, 0), 1.3)[..., None]; x = a * (1 - off) + low * off
        n = k / (STEPS - 1); lit = clamp_a((x.max(2) - .35) * 2) * cv2.GaussianBlur(m * (step <= k), (0, 0), 2.0); night = (x * .72 + x.mean(2, keepdims=True) * .28) * np.array([.66, .46, .47], np.float32)
        y = x * (1 - n) + night * n; V._surf[key] = V._to_surface(y + (x * 1.08 - y) * (lit * n)[..., None])
    return V._surf[key]

class Film(Base):
    PAGE = dict(bg=NIGHT, ink=PALE, dim=SOFT, accent=LIGHT, dark=True, head='V4 Barlow', body='V4 Barlow')
    def __init__(self, *a):
        super().__init__(*a); self.shots = []                     # [picture, start]: a beat without a picture keeps the view
        for b in self.B:
            if b.get('photo') and (not self.shots or self.shots[-1][0] != b['photo']): self.shots.append((b['photo'], b['t0'] if self.shots else 0.0))
    def draw(self, g, t): self.t = t; super().draw(g, t)
    # ---------- view ----------
    def view(self, g, pid, a):
        W, H = self.W, self.H; q = self.t / self.end * (STEPS - 1); k = min(int(q), STEPS - 2); f = inout(clamp(q - k)); e = self.B[-1]; up = seg(self.t, e['t0'] - .4, min(4.0, e['t1'] - e['t0']), inout); p = self.t / self.end; tall = self.v
        for s, al in ((state(pid, k), a), (state(pid, k + 1), a * f)):
            if al <= 0: continue
            iw, ih = s.get_width(), s.get_height(); z = max(W / iw, H / ih) * (1.0 if tall else 1.10); vw, vh = W / z, H / z; fx = record(pid).get('focus', [.5, .5])[0]
            x = (iw - vw) * (lerp(.30, 1.0, p) if tall and record(pid)['kind'] != 'ai_people' else clamp(fx + .1 * (p - .5)) if tall else p); y = (ih - vh) * lerp(.20, 0, up) if open_sky(pid) else clamp(record(pid).get('focus', [.5, .5])[1] * ih - vh * .5, 0, ih - vh)
            c = g.c; c.save(); c.scale(z, z); c.translate(-x, -y); c.set_source_surface(s, 0, 0); c.get_source().set_filter(cairo.FILTER_GOOD); c.get_source().set_extend(cairo.EXTEND_PAD); c.paint_with_alpha(al); c.restore()
    def scene(self, g, b, low=1.0):
        g.clear(NIGHT); W, H = self.W, self.H
        for pid, t0 in self.shots:
            if self.t >= t0 - 1.2: self.view(g, pid, 1.0 if not t0 else seg(self.t, t0 - 1.2, 2.4, inout))
        shade(g, 0, H * .58, W, H * .42, NIGHT, 0, .86 * low)
        self.now = next((p for p, t0 in reversed(self.shots) if self.t >= t0 - 1e-6), None)
    def corners(self, g, b):
        m = self.m; y = self.H - (148 if self.v else 108); logo(g, m, y, 58 if self.v else 42, True)
        if self.now:
            s = self.credit(dict(photo=self.now)); z = 30 if self.v else 26
            with face(g, 'V4 Barlow'): g.text(s, self.W - m, y + (40 if self.v else 30), z, SOFT, align='r')
    def horizon(self, g, u, d, y):
        """Thin line across the frame; the light crosses it once in a beat. Returns the x of the light."""
        W = self.W; x = -40 + (W + 80) * clamp(u / d) ** .62; on = 1.0 if self.i else seg(u, 0, 1.6); g.rect(0, y, W, 1.6, PALE, a=.42 * on); e = clamp(u / .8) * clamp((d - u) / .8)
        p = cairo.LinearGradient(x - 260, 0, x, 0); p.add_color_stop_rgba(0, *hx(LIGHT, 0)); p.add_color_stop_rgba(1, *hx(LIGHT, .95 * e)); g.c.rectangle(x - 260, y - .7, 260, 3); g.c.set_source(p); g.c.fill()
        r = cairo.RadialGradient(x, y + .8, 0, x, y + .8, 20); r.add_color_stop_rgba(0, *hx(LIGHT, .55 * e)); r.add_color_stop_rgba(1, *hx(LIGHT, 0)); g.c.arc(x, y + .8, 20, 0, 6.3); g.c.set_source(r); g.c.fill(); g.circle(x, y + .8, 5, '#FFF3DC', a=e); return x
    def when(self, x, d): return d * clamp((x + 40) / (self.W + 80)) ** (1 / .62)          # second at which the light passes x
    def fade(self, u, d, at): return seg(u, at, 1.1, inout) * clamp((d - u) / .6)
    def fit(self, g, s, size, w, least):
        while size > least and g.width(s, size) > w: size -= 1
        return size
    # ---------- kinds ----------
    def k_title(self, g, b, u, d):
        v, m, W, H = self.v, self.m, self.W, self.H; self.scene(g, b); y = H * .735 if v else 826; self.horizon(g, u, d, y); L = b['head'].split('\n'); sub = b.get('sub')
        with face(g, 'V4 Barlow'):
            if v:
                z = min(self.fit(g, l, 76, W - 2 * m, 50) for l in L)
                for i, l in enumerate(L): g.text(l, m, y + 96 + i * z * 1.2, z, PALE, a=self.fade(u, d, .3 + .5 * i))
                if sub: g.text(sub, m, y + 96 + len(L) * z * 1.2 + 6, self.fit(g, sub, 46, W - 2 * m, 44), SOFT, a=self.fade(u, d, 1.5))
            else:                                       # the words stand side by side along the line and come as the light passes
                z, zs = 58, 38; gap = 84; need = lambda: sum(g.width(l, z) for l in L) + gap * len(L) + (g.width(sub, zs) if sub else 0)
                while need() > W - 2 * m and z > 40: z -= 1
                x = m
                for l in L: g.text(l, x, y + 86, z, PALE, a=self.fade(u, d, min(self.when(x, d), d * .4))); x += g.width(l, z) + gap
                if sub:
                    if need() <= W - 2 * m: xs = W - m - g.width(sub, zs); g.text(sub, xs, y + 86, zs, SOFT, a=self.fade(u, d, min(self.when(xs, d), d * .45)))
                    else: g.text(sub, m, y - 34, zs, SOFT, a=self.fade(u, d, d * .3))
        self.corners(g, b)
    def k_number(self, g, b, u, d):
        v, m, W, H = self.v, self.m, self.W, self.H; self.scene(g, b); y = H * .775 if v else 826; self.horizon(g, u, d, y); z = 190 if v else 150
        with face(g, 'V4 Barlow'):
            g.text(b['value'], m - 6, y - 34, z, PALE, a=self.fade(u, d, .4))
            for i, l in enumerate(g.wrap(b['text'], 54 if v else 46, W - 2 * m)): g.text(l, m, y + 82 + i * 64, 54 if v else 46, PALE, a=self.fade(u, d, 1.0))
        self.corners(g, b)
    def k_list(self, g, b, u, d):
        v, m, W, H = self.v, self.m, self.W, self.H; I = b['items']; n = len(I); self.scene(g, b); y = H * .735 if v else 826; self.horizon(g, u, d, y)
        with face(g, 'V4 Barlow'):
            L = g.wrap(b['head'], 60 if v else 52, W - 2 * m)
            for i, l in enumerate(L): g.text(l, m, y - 36 - (len(L) - 1 - i) * 72, 60 if v else 52, PALE, a=self.fade(u, d, .1))
            for i, s in enumerate(I):
                cw = (W - 2 * m) / n; x = m if v else m + i * cw; at = .8 + i * min(.9, d * .14) if v else min(self.when(x, d), d * (.2 + .5 * i / n)) + .1; a = self.fade(u, d, at)
                if v: g.circle(m + 8, y + 72 + i * 74, 6, LIGHT, a=a); g.text(s, m + 44, y + 88 + i * 74, self.fit(g, s, 52, W - 2 * m - 44, 44), PALE, a=a)
                else:
                    g.rect(x, y - 7, 1.6, 15, LIGHT, a=a); z = 42
                    while z > 36 and len(g.wrap(s, z, cw - 40)) > 1: z -= 1
                    for j, l in enumerate(g.wrap(s, z, cw - 40)): g.text(l, x, y + 70 + j * z * 1.15, z, PALE, a=a)
        self.corners(g, b)
    def k_end(self, g, b, u, d):
        """The view rises into the open sky, where the logo stands; the lights stay below."""
        W, H, v, m = self.W, self.H, self.v, self.m; self.scene(g, b, 1.0); g.rect(0, 0, W, H, NIGHT, a=0 if self.now and open_sky(self.now) else .74 * seg(u, 0, 1.6, inout)); x = W / 2 if v else W * .655; y = 250 if v else 128; lh = 124 if v else 104; a = seg(u, .7, 1.4, inout)
        g.group(); logo(g, x, y, lh, True, 'c'); g.ungroup(a)
        with face(g, 'V4 Barlow'):
            g.text('Version ' + b['version'], x, y + lh + (126 if v else 104), 78 if v else 66, PALE, align='c', a=seg(u, 1.2, 1.2, inout)); g.text(b['date'], x, y + lh + (196 if v else 160), 48 if v else 40, PALE, align='c', a=seg(u, 1.5, 1.2, inout))
            yl = H * .80 if v else 868; self.horizon(g, u, d * 1.02, yl); g.text(URL, m, yl + (92 if v else 78), 60 if v else 50, PALE, a=seg(u, .5, 1.2, inout)); g.text(NOTE, m, yl + (150 if v else 134), 32 if v else 28, SOFT)
            c = pictures.AI_LABEL if self.ai else 'Photo: ' + record(self.now)['author'] if self.now else ''
            if c: g.text(c, m if v else W - m, yl + (200 if v else 134), 32 if v else 28, SOFT, align='l' if v else 'r')
def make(story, style, size): return Film(story, style, size)
