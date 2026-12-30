"""V4 style 'map': a real map of Europe (Natural Earth, Lambert conformal conic), seen from above, the camera flying between places.

Beats may carry "places": [[name, lon, lat], ...] and "routes": [[i, j], ...]; a beat without them keeps those of the beat before.
Units of the world are kilometres on the projected plane. Kinds: title, number, list, end (see v4_base)."""
import json, math, os
import cairocffi as cairo
from variety import core, pictures
from variety.core import seg, inout, lerp, clamp, hx
from variety.formats import v4_base as B
from variety.formats.v4_base import Base, face, logo, photo, record

NAME, TITLE, VERTICAL = 'v4_map', 'Map flight', True
KINDS = {'title': 'head, sub, places [[name, lon, lat]] (2-5), routes [[i, j]]', 'number': 'value (<=6 characters), text, places, routes, photo (optional)',
         'list': 'head, items [2-4 texts], places, routes, photo (optional)', 'end': 'version, date'}
TRAITS = dict(stage='map', camera='pan', motion='path', opening='flight over the first place', transition='camera')
SEA, SHELF, LAND, HOME, BORDER, COAST, GRID = '#0C2231', '#122D3A', '#35564F', '#47695D', '#88A096', '#A9BDB0', '#24465A'
INK, DIM, SAND = '#F4F1E8', '#B9C8C8', '#F0B45B'
FONT = 'V4 Space Grotesk'

# ---------- projection: Lambert conformal conic, 43 and 62 degrees north, centred on 10 east 52 north ----------
_r = math.radians; _t = lambda f: math.tan(math.pi / 4 + _r(f) / 2); N = math.log(math.cos(_r(43)) / math.cos(_r(62))) / math.log(_t(62) / _t(43)); F0 = math.cos(_r(43)) * _t(43) ** N / N; R0 = F0 / _t(52) ** N
def project(lon, lat):
    r = F0 / _t(lat) ** N; a = N * _r(lon - 10); return 6371 * r * math.sin(a), 6371 * (r * math.cos(a) - R0)
_world = {}
def _path(rings, close=True):
    """A cairo path in kilometres, kept as cairo's own data so that drawing it again costs no Python loop."""
    c = cairo.Context(cairo.ImageSurface(cairo.FORMAT_A8, 8, 8))
    for ring in rings:
        for k, q in enumerate(ring): (c.line_to if k else c.move_to)(*q)
        if close: c.close_path()
    return cairo.cairo.cairo_copy_path(c._pointer)
def _inside(q, ring):
    x, y = q; r = False
    for (x0, y0), (x1, y1) in zip(ring, ring[1:] + ring[:1]):
        if (y0 > y) != (y1 > y) and x < (x1 - x0) * (y - y0) / (y1 - y0) + x0: r = not r
    return r
def world():
    if not _world:
        D = json.load(open(os.path.join(B.HERE, 'geo', 'europe.json'), encoding='utf-8'))['countries']; C = {}
        for c in D:
            if c['name'] == 'Greenland': continue
            C[c['name']] = [[project(min(x, 95), max(y, 18)) for x, y in r] for r in c['rings'] if min(x for x, _ in r) > -40]
        _world['rings'] = C; _world['land'] = _path([r for v in C.values() for r in v]); g = [[project(x, y) for y in range(18, 81)] for x in range(-70, 96, 5)] + [[project(x, y) for x in range(-70, 96)] for y in range(20, 81, 5)]; _world['grid'] = _path(g, False)
    return _world
def home(name_xy):
    """The country a place lies in, as a path."""
    W = world(); k = ('home', name_xy)
    if k not in W:
        hit = [r for r in W['rings'].values() if any(_inside(name_xy, q) for q in r)]; W[k] = _path(hit[0]) if hit else None
    return W[k]

def fit(g, s, size, width, bold=False):
    while g.width(core.house(s), size, bold) > width: size -= 1
    return size

class Film(Base):
    PAGE = dict(bg=SEA, ink=INK, dim=DIM, accent=SAND, dark=True, head=FONT, body=FONT)
    def __init__(self, story, style, size):
        super().__init__(story, style, size); self.sea = {}; P, Q, self.data, self.keys = [['London', -.1276, 51.5072], ['Milan', 9.19, 45.4642], ['Madrid', -3.7038, 40.4168]], [], [], []
        for i, b in enumerate(self.B):
            if b.get('places'): P, Q = b['places'], b.get('routes', [])
            elif b.get('routes'): Q = b['routes']
            for p in P:
                if len(p) != 3 or not (-25 <= p[1] <= 45 and 34 <= p[2] <= 71): raise ValueError(f'beat {i}: place {p!r} must be [name, lon, lat] inside Europe')
            if any(not (0 <= k < len(P)) for q in Q for k in q): raise ValueError(f'beat {i}: a route names a place that is not there')
            self.data.append(([(n, project(x, y)) for n, x, y in P], Q)); self.plan(i, b)
    # ---------- camera: (time, x, y of the world, pixels per km, screen point where that world point sits) ----------
    def wide(self, pts, box):
        xs, ys = [p[0] for p in pts], [p[1] for p in pts]; k = min(box[2] / max(max(xs) - min(xs), 300), box[3] / max(max(ys) - min(ys), 300), 1.3); return (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2, k, box[0] + box[2] / 2, box[1] + box[3] / 2
    def plan(self, i, b):
        v, t, d, K = self.v, b['t0'], b['t1'] - b['t0'], self.keys; pts = [q for _, q in self.data[i][0]]; full = (200, 830, 660, 600) if v else (1120, 230, 570, 590); sx, sy = (560, 1130) if v else (1370, 560); near = 1.25
        move = lambda t0, t1, c: K.append((t0, t1, c))
        if b['kind'] == 'title':
            leg = d * .52 / len(pts)
            for k, q in enumerate(pts): move(t + (k - .62) * leg if k else t - 1, t + k * leg + leg * .1 if k else t, (*q, near, sx, sy))
            move(t + d * .43, t + d * .62, self.wide(pts, full))
        elif b['kind'] == 'number': q = pts[i % len(pts)]; move(t - .1, t + 1.5, (*q, 1.0, *((540, 1230) if v else (1420, 540))))
        elif b['kind'] == 'list': move(t - .1, t + 1.4, self.wide(pts, (330, 1060, 460, 340) if v else (1230, 270, 500, 520)))
        else: x, y = project(-9.5, 43 if not v else 50); move(t - .1, t + 1.6, (x, y, .62, *((1000, 1000) if v else (1500, 600))))
    def cam(self, t):
        c = None
        for t0, t1, to in self.keys:
            if c is None: c = to; continue
            if t <= t0: break
            p = seg(t, t0, t1 - t0, inout); far = math.dist(c[:2], to[:2]); hop = .30 * math.sin(math.pi * p) * min(1, far / 900) if abs(math.log(c[2] / to[2])) < .2 else 0
            z = math.exp(lerp(math.log(c[2]), math.log(to[2]), p) - hop); c = (*(lerp(a, b, p) for a, b in zip(c[:2], to[:2])), z, *(lerp(a, b, p) for a, b in zip(c[3:], to[3:])))
        z = c[2] * (1 + .006 * math.sin(t * .5)); return c[0], c[1], z, c[3], c[4]
    # ---------- the map ----------
    def map(self, g, t, homes=1.0):
        W = world(); X, Y, z, sx, sy = self.cam(t); c = g.c; g.clear(SEA); self.at = lambda q: (sx + (q[0] - X) * z, sy + (q[1] - Y) * z); app = cairo.cairo.cairo_append_path
        def trace(p): c.save(); c.translate(sx, sy); c.scale(z, z); c.translate(-X, -Y); c.new_path(); app(c._pointer, p); c.restore()
        def stroke(col, lw, a=1.0): c.set_source_rgba(*hx(col, a)); c.set_line_width(lw); c.stroke()
        c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_BUTT); trace(W['grid']); stroke(GRID, 1.4)
        trace(W['land']); stroke(SHELF, max(4, 70 * z))       # the shallow water, one flat tint
        trace(W['land']); stroke(COAST, 3.4); trace(W['land']); c.set_source_rgba(*hx(LAND)); c.set_fill_rule(cairo.FILL_RULE_WINDING); c.fill()
        for p in dict.fromkeys(home(q) for _, q in self.data[self.i][0]):
            if p is not None: trace(p); c.set_source_rgba(*hx(HOME, homes)); c.fill()
        trace(W['land']); stroke(BORDER, 1.3, .85)
    def arc(self, a, b):
        (x0, y0), (x1, y1) = a, b; h = .20; mx, my = (x0 + x1) / 2, (y0 + y1) / 2; n = (y1 - y0, x0 - x1); s = 1 if n[1] < 0 or n[1] == 0 and n[0] > 0 else -1
        q = (mx + s * n[0] * h * 1.6, my + s * n[1] * h * 1.6); return [((1 - k) ** 2 * x0 + 2 * k * (1 - k) * q[0] + k * k * x1, (1 - k) ** 2 * y0 + 2 * k * (1 - k) * q[1] + k * k * y1) for k in (j / 48 for j in range(49))]
    def network(self, g, t, u, start, free, on=None, veil=None):
        """Routes from `start` seconds into the beat (None = already there); names only inside the box `free`."""
        P, Q = self.data[self.i]; S = [self.at(q) for _, q in P]; v = self.v; cx, cy = (sum(q[k] for q in S) / len(S) for k in (0, 1)); size = 48 if v else 40
        for k, (i, j) in enumerate(Q):
            p = 1 if start is None else seg(u, start + k * .35, 1.0, inout)
            if p <= 0: continue
            A = self.arc(S[i], S[j]); g.line(A, SEA, 9, p, a=.55); g.line(A, SAND, 4.5, p)
            if p >= 1:
                for m in (0, .5): x, y = core.point_at(A, (t * .16 + m + k * .21) % 1); g.circle(x, y, 9, INK, SEA, 3)
        if veil: veil()
        for k, ((name, _), (x, y)) in enumerate(zip(P, S)):
            if veil and k != on: continue
            hot = on == k; r = 13 if hot else 11
            if hot: g.circle(x, y, 27, None, SAND, 4)
            g.circle(x, y, r + 5, SEA); g.circle(x, y, r, INK); g.circle(x, y, r * .45, SEA)
            with face(g, FONT):
                w = g.width(name, size, True); left = x < cx - 5 and len(P) > 1; Y = y + size * .34 + (0 if abs(y - cy) < 60 else -size * .55 if y < cy else size * .6); away = y - 38 if y < cy else y + 34 + size * .75
                spots = [(x - 34 - w if left else x + 34, Y), (x - w / 2, away), (x + 34 if left else x - 34 - w, Y)]; ok = [(X, Y) for X, Y in spots if X > free[0] and X + w < free[2] and Y - size > free[1] and Y < free[3]]
                if ok:
                    X, Y = ok[0]
                    c = g.c; g.font(size, True); c.move_to(X, Y); c.text_path(name); c.set_source_rgba(*hx('#1B3438')); c.set_line_width(8); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke(); g.text(name, X, Y, size, INK, True)
    def source(self, g, routes=True):
        v = self.v; s = 44 if v else 34; L = (['Example sites'] if routes and self.data[self.i][1] else []) + ['Map: Natural Earth']
        with face(g, FONT):
            w = max(g.width(l, s) for l in L); hh = len(L) * s * 1.3; left = not v and routes
            if not left: g.rect(self.W - 72 - w - 18, (1612 if v else 976) - hh + s * .12, w + 36, hh + s * .3, SEA, a=.78)
            if left:                                                      # over open sea, away from the islands
                for k, l in enumerate(L): g.text(l, self.m, 1004 - (len(L) - 1 - k) * s * 1.3, s, DIM)
                return
            for k, l in enumerate(L): g.text(l, self.W - 72, (1612 if v else 976) - (len(L) - 1 - k) * s * 1.3, s, DIM, align='r')
    def open_sea(self, b):
        """True when, with the camera at rest, no land lies under the words: then the veil stops short of the coast."""
        k = b['t0']
        if k not in self.sea:
            X, Y, z, sx, sy = self.cam(b['t1'] - .2); R = [r for v in world()['rings'].values() for r in v if len(r) > 60]; pts = [(x, y) for x in ((100, 540, 980) if self.v else (100, 340, 580, 800)) for y in ((150, 300, 450) if self.v else (120, 380, 600, 800))]
            self.sea[k] = not any(_inside((X + (x - sx) / z, Y + (y - sy) / z), r) for x, y in pts for r in R)
        return self.sea[k]
    def veil(self, g, a=.86, x=600):
        if self.v: g.rect(0, 0, self.W, 560, SEA, a=a); B.shade(g, 0, 560, self.W, 200, SEA, a, 0)
        else: g.rect(0, 0, x, self.H, SEA, a=a); B.shade(g, x, 0, 340, self.H, SEA, a, 0, 'right')
    def inset(self, g, b, x, y, w, h):
        if not b.get('photo'): return
        photo(g, b['photo'], x, y, w, h, lambda a: B.tone(a, '#0C2231', '#E9EDE4', 1.05), 'map'); g.rect(x, y, w, h, stroke=INK, lw=3)
        with face(g, FONT): B.tag(g, self.credit(b), x + w, y + h, 23)
    def heading(self, g, s, x, y, size, width, u):
        L = s.split('\n'); size = min(fit(g, l, size, width, True) for l in L)
        for i, l in enumerate(L): g.text(l, x, y + i * size * 1.14, size, INK, True, a=seg(u, .3 * i - .4, .5))
        return y + (len(L) - 1) * size * 1.14
    # ---------- kinds ----------
    def k_title(self, g, b, u, d):
        v, t = self.v, b['t0'] + u; self.map(g, t); start = d * .52; self.veil(g, .82, 600 - 110 * seg(u, d * .43, d * .19, inout) * self.open_sea(b)); self.network(g, t, u, start, (60, 640, 1020, 1500) if v else (850, 60, 1860, 890)); m = self.m; logo(g, m, 84, 58 if v else 54, True)
        with face(g, FONT):
            y = self.heading(g, b['head'], m, 290 if v else 420, 100 if v else 92, 936 if v else 800, u)
            if b.get('sub'): g.text(b['sub'], m, y + (96 if v else 90), fit(g, b['sub'], 54 if v else 48, 936 if v else 760), SAND, a=seg(u, 1.0, .6))
        if v: self.inset(g, b, 72, 1330, 380, 280)
        else: self.inset(g, b, 96, 660, 440, 316)
        self.source(g)
    def k_number(self, g, b, u, d):
        v, t = self.v, b['t0'] + u; self.map(g, t); P = self.data[self.i][0]; k = self.i % len(P); x, y = self.at(P[k][1]); z = self.cam(t)[2]
        for j in (1, 2, 3): g.arc(x, y, j * 110 * z, -math.pi / 2, -math.pi / 2 + 2 * math.pi * seg(u, 1.0 + .25 * j, 1.0, inout) + 1e-3, SAND, 2.4, .9 - .2 * j)
        self.network(g, t, u, None, (60, 740, 1020, 1500) if v else (1000, 60, 1860, 890), k, lambda: self.veil(g, .95, 900)); m = self.m
        with face(g, FONT):
            s = fit(g, b['value'], 330 if v else 320, 930 if v else 840, True); yy = 370 if v else 520; g.text(b['value'], m - 6, yy, s, SAND, True, a=seg(u, .1, .5)); g.para(b['text'], m, yy + 66, 936 if v else 800, 56 if v else 50, INK, a=seg(u, .7, .6), max_lines=2, min_size=44 if v else 36, lead=1.18)
        if v: self.inset(g, b, 72, 1330, 380, 280)
        else: self.inset(g, b, 96, 736, 380, 240)
        self.source(g)
    def k_list(self, g, b, u, d):
        v, t = self.v, b['t0'] + u; self.map(g, t); I = b['items'][:4]; n = len(I); gap = min(1.1, d * .55 / n); m = self.m; P = self.data[self.i][0]; now = clamp(int((u - .5) // gap), 0, n - 1); on = int(now) % len(P) if u > .5 else None
        if v: g.rect(0, 0, 1080, 900, SEA, a=.86); B.shade(g, 0, 900, 1080, 150, SEA, .86, 0)
        else: self.veil(g, .84, 600 - 60 * self.open_sea(b))
        self.network(g, t, u, None, (60, 1000, 1020, 1500) if v else (930, 60, 1860, 890), on)
        with face(g, FONT):
            y0 = 210 if v else 230; ph = b.get('photo'); hw = (580 if v else 480) if ph else (936 if v else 860); hs = (62 if v else 54) if ph else (76 if v else 70); g.para(b['head'], m, y0 - 70, hw, hs, INK, True, max_lines=2, min_size=50, lead=1.12); L = len(g.wrap(b['head'], hs, hw, True)); top = 400 if ph else y0 + (L - 1) * 80 + 60; step = (900 - top) / n if v else min(150, (890 - top) / n)
            for k, it in enumerate(I):
                p = seg(u, .5 + k * gap, .5); yy = top + (k + .5) * step; s = 54 if v else 46; g.line([(m, yy - step / 2), (m + (936 if v else 800), yy - step / 2)], '#4A6B78', 2, p); g.circle(m + 14, yy, 11, SAND, a=p); g.text(it, m + 54, yy + s * .34, fit(g, it, s, 870 if v else 760), INK, a=p)
        self.inset(g, b, *((676, 96, 332, 262) if v else (596, 96, 332, 262)))
        self.source(g)
    def k_end(self, g, b, u, d):
        """Out over the open Atlantic: the coast stays at the edge, the sea is the page."""
        v, t, m = self.v, b['t0'] + u, self.m; self.map(g, t); p = seg(u, .7, .7); q = seg(u, .1, .6)
        if v: g.rect(0, 0, self.W, self.H, SEA, a=.80 * q)
        else: g.rect(0, 0, 900, self.H, SEA, a=.84 * q); B.shade(g, 900, 0, 420, self.H, SEA, .84 * q, 0, 'right')
        y = 470 if v else 190; logo(g, m, y, 130 if v else 124, True)
        with face(g, FONT):
            g.text(f"Version {b['version']}", m, y + (370 if v else 330), 120 if v else 104, INK, True, a=p); g.text(b['date'], m, y + (460 if v else 410), 60 if v else 52, DIM, a=p); g.line([(m, y + (540 if v else 476)), (m + 560, y + (540 if v else 476))], SAND, 5, p); g.text(B.URL, m, y + (640 if v else 566), 62 if v else 54, INK, True, a=p)
            yy = 1470 if v else 976; g.text(B.NOTE, m, yy, 34 if v else 30, DIM)
            if self.ai: g.text(pictures.AI_LABEL, m, yy - 50, 34 if v else 30, DIM)
        self.source(g, False)

def make(story, style, size): return Film(story, style, size)
