"""Drawing core of the variety engine: cairo canvas, easing, palettes, text and reusable parts.

Every format draws with the G class below, on a 1920x1080 (or 1080x1920) stage. Time is always seconds.
Nothing here decides a layout: layouts belong to the format modules, so that two formats never share one."""
import math, os, re
os.environ.setdefault('FONTCONFIG_FILE', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts', 'fonts.conf'))   # adds the V4 fonts to the system ones
import cairocffi as cairo
import numpy as np

# ---------- time ----------
def clamp(x, a=0.0, b=1.0): return a if x < a else b if x > b else x
def lerp(a, b, p): return a + (b - a) * p
def linear(p): return p
def out3(p): return 1 - (1 - p) ** 3
def inout(p): return 4 * p ** 3 if p < .5 else 1 - (-2 * p + 2) ** 3 / 2
def back(p): c = 1.70158; return 1 + (c + 1) * (p - 1) ** 3 + c * (p - 1) ** 2
def spring(p): return 1 - math.exp(-6 * p) * math.cos(11 * p) if p < 1 else 1.0
def seg(t, a, d, ease=out3):
    """Progress 0..1 of a move that starts at a and lasts d seconds."""
    return ease(clamp((t - a) / d)) if d > 0 else float(t >= a)
def pulse(t, a, d): return math.sin(math.pi * clamp((t - a) / d))
def rnd(*k):
    """Deterministic pseudo-random 0..1 from any key, so that every render is identical."""
    import hashlib
    return int(hashlib.md5(repr(k).encode()).hexdigest()[:8], 16) / 0xffffffff

# ---------- colour ----------
def hx(c, a=1.0):
    if isinstance(c, (tuple, list)): return tuple(c[:3]) + ((c[3] if len(c) > 3 else 1.0) * a,)
    c = c.lstrip('#'); return tuple(int(c[i:i + 2], 16) / 255 for i in (0, 2, 4)) + (a,)
def mix(c1, c2, p):
    a, b = hx(c1), hx(c2); return tuple(lerp(a[i], b[i], p) for i in range(4))

# main = section colour (fixed by the house style), pop = the one accent, warn/good = meaning only
THEMES = {
    'maximo':  dict(main='#1F5FBF', deep='#0B2447', soft='#DCE9FA', pop='#FF8A3D'),
    'mri':     dict(main='#1E6B4A', deep='#0C2B1F', soft='#DDF0E6', pop='#F2B632'),
    'powerbi': dict(main='#B8860B', deep='#2E2304', soft='#FBF0CF', pop='#2D7DD2'),
    'oracle':  dict(main='#C0392B', deep='#3A0F0A', soft='#FBE1DD', pop='#2A9D8F'),
    'java':    dict(main='#8E6CCF', deep='#26184A', soft='#ECE4FA', pop='#F4A259'),
    'devops':  dict(main='#5DAE57', deep='#17351A', soft='#E3F4E1', pop='#E4572E'),
}
GROUNDS = ('paper', 'night', 'tint', 'blueprint', 'solid')

def style(theme='maximo', ground='paper'):
    """Colour roles for one video. The section colour never changes; the ground gives the video its own look."""
    T = dict(THEMES[theme]); s = dict(T, theme=theme, ground=ground, good='#2E9E6B', warn='#D9480F')
    if ground == 'paper':       s.update(bg='#F7F5F0', panel='#FFFFFF', ink='#16202C', dim='#5C6673', line='#C9CDD3', accent=T['main'])
    elif ground == 'night':     s.update(bg=mix(T['deep'], '#000000', .35), panel=mix(T['deep'], '#FFFFFF', .08), ink='#F4F7FB', dim='#A9B6C6', line=mix(T['deep'], '#FFFFFF', .28), accent=mix(T['main'], '#FFFFFF', .35), good='#4CC38A', warn='#FF7A45')
    elif ground == 'tint':      s.update(bg=T['soft'], panel='#FFFFFF', ink=T['deep'], dim=mix(T['deep'], T['soft'], .35), line=mix(T['main'], '#FFFFFF', .55), accent=T['main'])
    elif ground == 'blueprint': s.update(bg=T['deep'], panel=mix(T['deep'], T['main'], .35), ink='#EAF2FF', dim=mix(T['soft'], T['deep'], .3), line=mix(T['main'], '#FFFFFF', .25), accent=T['pop'], good='#4CC38A', warn='#FF7A45')
    elif ground == 'solid':     s.update(bg=T['main'], panel='#FFFFFF', ink='#FFFFFF', dim=T['soft'], line=mix(T['main'], '#FFFFFF', .45), accent=T['pop'], good='#B9F6CA', warn='#FFD0B5')
    return s

CAPS = [(r"\bDb2\b", "DB2"), (r"\bOracle\b", "ORACLE"), (r"\bSQL Server\b", "SQL SERVER"), (r"\bPostgreSQL\b", "POSTGRESQL"), (r"\bMySQL\b", "MYSQL"), (r"\bSnowflake\b", "SNOWFLAKE")]
def house(s):
    for a, b in CAPS: s = re.sub(a, b, s)
    return s

class G:
    """Thin cairo wrapper. Colours are '#rrggbb' or tuples; a = opacity. Angles in radians."""
    SANS, MONO = 'Inter', 'DejaVu Sans Mono'
    def __init__(self, w=1920, h=1080, scale=1.0):
        self.W, self.H, self.scale = w, h, scale
        self.pw, self.ph = int(round(w * scale)), int(round(h * scale))
        self.surf = cairo.ImageSurface(cairo.FORMAT_RGB24, self.pw, self.ph)
        self.c = cairo.Context(self.surf); self.c.scale(scale, scale)
        self.texts = []            # (text, size) drawn in this frame: the checker reads it
        self._m = {}
    # frame
    def bgr(self):
        self.surf.flush()
        a = np.frombuffer(self.surf.get_data(), np.uint8).reshape(self.ph, self.surf.get_stride() // 4, 4)
        return a[:, :self.pw, :3].copy()
    def clear(self, col): self.c.set_source_rgba(*hx(col)); self.c.paint(); self.texts = []
    # state
    def push(self): self.c.save()
    def pop(self): self.c.restore()
    def move(self, x, y): self.c.translate(x, y)
    def rot(self, a): self.c.rotate(a)
    def zoom(self, s, sy=None): self.c.scale(max(s, 1e-4), max(sy if sy is not None else s, 1e-4))
    def camera(self, cx, cy, z=1.0, rot=0.0):
        """Look at world point (cx, cy) with zoom z. Call inside push/pop."""
        self.c.translate(self.W / 2, self.H / 2); self.c.rotate(rot); self.c.scale(z, z); self.c.translate(-cx, -cy)
    def clip_rrect(self, x, y, w, h, r=0): self._rr(x, y, w, h, r); self.c.clip()
    def group(self): self.c.push_group()
    def ungroup(self, a=1.0): self.c.pop_group_to_source(); self.c.paint_with_alpha(clamp(a))
    # shapes
    def _paint(self, fill, stroke, lw, a):
        if fill is not None:
            self.c.set_source_rgba(*hx(fill, a)); (self.c.fill_preserve if stroke is not None else self.c.fill)()
        if stroke is not None: self.c.set_source_rgba(*hx(stroke, a)); self.c.set_line_width(lw); self.c.stroke()
        self.c.new_path()
    def _rr(self, x, y, w, h, r):
        c = self.c; r = max(0, min(r, w / 2, h / 2)); c.new_sub_path()
        if r <= 0: c.rectangle(x, y, w, h); return
        for i, (ax, ay) in enumerate(((x + w - r, y + r), (x + w - r, y + h - r), (x + r, y + h - r), (x + r, y + r))):
            c.arc(ax, ay, r, (i - 1) * math.pi / 2, i * math.pi / 2)
        c.close_path()
    def rect(self, x, y, w, h, fill=None, stroke=None, lw=3, r=0, a=1.0):
        if w > 0 and h > 0: self._rr(x, y, w, h, r); self._paint(fill, stroke, lw, a)
    def circle(self, x, y, r, fill=None, stroke=None, lw=3, a=1.0):
        if r > 0: self.c.new_sub_path(); self.c.arc(x, y, r, 0, 2 * math.pi); self._paint(fill, stroke, lw, a)
    def arc(self, x, y, r, a0, a1, col, lw=8, a=1.0, cap=True):
        self.c.set_line_cap(cairo.LINE_CAP_ROUND if cap else cairo.LINE_CAP_BUTT); self.c.new_sub_path(); self.c.arc(x, y, max(r, .1), a0, a1); self._paint(None, col, lw, a)
    def poly(self, pts, fill=None, stroke=None, lw=3, a=1.0, close=True):
        self.c.set_line_join(cairo.LINE_JOIN_ROUND); self.c.set_line_cap(cairo.LINE_CAP_ROUND)
        for i, p in enumerate(pts): (self.c.line_to if i else self.c.move_to)(*p)
        if close: self.c.close_path()
        self._paint(fill, stroke, lw, a)
    def line(self, pts, col, lw=4, p=1.0, a=1.0, dash=None, head=0):
        """Polyline drawn up to fraction p of its length; head = arrow-head size at the moving end. Returns the end point."""
        q = along(pts, p); self.c.set_line_cap(cairo.LINE_CAP_ROUND); self.c.set_line_join(cairo.LINE_JOIN_ROUND)
        if dash: self.c.set_dash(dash)
        for i, k in enumerate(q): (self.c.line_to if i else self.c.move_to)(*k)
        self._paint(None, col, lw, a); self.c.set_dash([])
        if head and p > .02 and len(q) > 1:
            (x0, y0), (x, y) = q[-2], q[-1]; an = math.atan2(y - y0, x - x0)
            self.poly([(x + head * .35 * math.cos(an), y + head * .35 * math.sin(an))] + [(x + head * math.cos(an + s), y + head * math.sin(an + s)) for s in (2.55, -2.55)], fill=col, a=a)
        return q[-1]
    def curve(self, p0, p1, p2, p3, n=40): return [tuple((1 - k) ** 3 * p0[i] + 3 * (1 - k) ** 2 * k * p1[i] + 3 * (1 - k) * k * k * p2[i] + k ** 3 * p3[i] for i in (0, 1)) for k in (j / n for j in range(n + 1))]
    def shadow(self, x, y, w, h, r=16, a=.16, spread=14, dy=8):
        for i in range(5): k = spread * (i + 1) / 5; self.rect(x - k, y - k + dy, w + 2 * k, h + 2 * k, fill='#000000', r=r + k, a=a / 5)
    # text
    def font(self, size, bold=False, mono=False, italic=False):
        self.c.select_font_face(self.MONO if mono else self.SANS, cairo.FONT_SLANT_ITALIC if italic else cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL); self.c.set_font_size(size)
    def width(self, s, size, bold=False, mono=False):
        k = (self.SANS, s, size, bold, mono)
        if k not in self._m: self.font(size, bold, mono); self._m[k] = self.c.text_extents(s)[4]
        return self._m[k]
    def text(self, s, x, y, size=40, col='#000000', bold=False, mono=False, align='l', a=1.0, italic=False):
        """One line; y is the baseline; align l/c/r."""
        s = house(str(s))
        if a <= 0 or not s: return 0
        w = self.width(s, size, bold, mono); self.font(size, bold, mono, italic)
        self.c.move_to(x - (w / 2 if align == 'c' else w if align == 'r' else 0), y); self.c.set_source_rgba(*hx(col, a)); self.c.show_text(s); self.c.new_path()
        if a > .5: self.texts.append((s, size))
        return w
    def wrap(self, s, size, width, bold=False, mono=False):
        out = []
        for para in house(str(s)).split('\n'):
            cur = ''
            for w in para.split(' '):
                n = (cur + ' ' + w) if cur else w
                if cur and self.width(n, size, bold, mono) > width: out.append(cur); cur = w
                else: cur = n
            out.append(cur)
        return out
    def para(self, s, x, y, width, size=40, col='#000000', bold=False, mono=False, align='l', a=1.0, lead=1.28, max_lines=None, min_size=24, reveal=1.0):
        """Wrapped text; y is the TOP. Shrinks to fit max_lines, never below min_size (then raises: shorten the text).
        reveal <1 shows words one by one. Returns the height used."""
        while True:
            L = self.wrap(s, size, width, bold, mono); wide = max((self.width(l, size, bold, mono) for l in L), default=0)
            if (not max_lines or len(L) <= max_lines) and wide <= width + 1: break
            if size <= min_size: raise ValueError(f'text does not fit, shorten it: {s!r}')
            size -= 1
        n = sum(len(l.split()) for l in L); show = math.ceil(n * clamp(reveal)); k = 0
        ax = x if align == 'l' else x + width / 2 if align == 'c' else x + width
        for i, l in enumerate(L):
            ws = l.split(' '); vis = ' '.join(ws[:max(0, show - k)]); k += len(l.split())
            if vis:
                x0 = ax - (self.width(l, size, bold, mono) * (0 if align == 'l' else .5 if align == 'c' else 1))
                self.text(vis, x0, y + size * .95 + i * size * lead, size, col, bold, mono, 'l', a)
        return len(L) * size * lead
    # reusable parts, all centred on (x, y); s = size in px; p = build-in 0..1
    def icon(self, name, x, y, s, col, p=1.0, a=1.0, fill=None):
        if p <= 0: return
        lw = max(3, s * .055); self.push(); self.move(x, y); self.zoom(lerp(.6, 1, p)); a *= clamp(p * 1.5); f = fill; h = s / 2; c = self.c
        if name == 'db':
            for k in (-1, 0, 1): self._ell(0, k * s * .26 + s * .05, h * .8, s * .14); self._paint(f, col, lw, a)
            self.line([(-h * .8, -s * .21), (-h * .8, s * .31)], col, lw, a=a); self.line([(h * .8, -s * .21), (h * .8, s * .31)], col, lw, a=a)
        elif name == 'server':
            for k in (-1, 0, 1): self.rect(-h, k * s * .31 - s * .125, s, s * .25, f, col, lw, s * .05, a); self.circle(h * .7, k * s * .31, s * .035, col, a=a)
        elif name == 'person': self.circle(0, -s * .24, s * .19, f, col, lw, a); self.c.new_sub_path(); self.c.arc(0, h * .92, s * .36, math.pi, 0); self.c.close_path(); self._paint(f, col, lw, a)
        elif name == 'doc':
            self.poly([(-s * .34, -h), (s * .14, -h), (s * .34, -s * .3), (s * .34, h), (-s * .34, h)], f, col, lw, a)
            for k in range(3): self.line([(-s * .2, -s * .1 + k * s * .17), (s * .2, -s * .1 + k * s * .17)], col, lw * .8, a=a)
        elif name == 'gear':
            pts = [((h if (i // 2) % 2 else h * .76) * math.cos(i * math.pi / 16), (h if (i // 2) % 2 else h * .76) * math.sin(i * math.pi / 16)) for i in range(32)]; self.poly(pts, f, col, lw, a); self.circle(0, 0, s * .17, None, col, lw, a)
        elif name == 'pump':
            self.circle(0, 0, s * .3, f, col, lw, a); self.poly([(-s * .13, -s * .17), (s * .2, 0), (-s * .13, s * .17)], col, None, a=a); self.line([(-h, 0), (-s * .3, 0)], col, lw * 1.6, a=a); self.line([(0, -s * .3), (0, -h), (h, -h)], col, lw * 1.6, a=a); self.line([(-s * .3, h * .85), (s * .3, h * .85)], col, lw * 1.6, a=a)
        elif name == 'building':
            self.rect(-s * .32, -h, s * .64, s, f, col, lw, 4, a)
            for i in range(2):
                for j in range(3): self.rect(-s * .2 + i * s * .24, -s * .36 + j * s * .24, s * .15, s * .13, col, a=a)
        elif name == 'cloud':
            for q in ((-s * .26, s * .06, s * .2), (0, -s * .1, s * .27), (s * .27, s * .04, s * .21)): self.circle(*q, col, a=a)
            self.rect(-s * .4, s * .02, s * .82, s * .24, col, r=s * .12, a=a)
        elif name == 'clock': self.circle(0, 0, h, f, col, lw, a); self.line([(0, -s * .3), (0, 0), (s * .2, s * .1)], col, lw, a=a)
        elif name == 'tick': self.line([(-s * .36, 0), (-s * .08, s * .28), (s * .4, -s * .3)], col, lw * 2.2, a=a, p=clamp(p))
        elif name == 'cross': self.line([(-s * .3, -s * .3), (s * .3, s * .3)], col, lw * 2.2, a=a); self.line([(s * .3, -s * .3), (-s * .3, s * .3)], col, lw * 2.2, a=a)
        elif name == 'warning': self.poly([(0, -h), (h, h * .8), (-h, h * .8)], f, col, lw, a); self.line([(0, -s * .15), (0, s * .12)], col, lw * 1.4, a=a); self.circle(0, s * .26, lw * .8, col, a=a)
        elif name == 'lock': self.rect(-s * .33, -s * .05, s * .66, s * .5, f, col, lw, s * .06, a); self.c.new_sub_path(); self.c.arc(0, -s * .06, s * .21, math.pi, 0); self._paint(None, col, lw * 1.3, a); self.circle(0, s * .18, s * .06, col, a=a)
        elif name == 'search': self.circle(-s * .1, -s * .1, s * .3, f, col, lw * 1.3, a); self.line([(s * .13, s * .13), (h, h)], col, lw * 2.2, a=a)
        elif name == 'phone': self.rect(-s * .27, -h, s * .54, s, f, col, lw, s * .08, a); self.circle(0, s * .4, s * .035, col, a=a)
        elif name == 'screen': self.rect(-h, -s * .4, s, s * .62, f, col, lw, s * .05, a); self.line([(0, s * .22), (0, s * .42)], col, lw, a=a); self.line([(-s * .2, s * .42), (s * .2, s * .42)], col, lw, a=a)
        elif name == 'wrench': self.push(); self.rot(-math.pi / 4); self.rect(-s * .08, -s * .2, s * .16, s * .68, col, r=s * .08, a=a); self.arc(0, -s * .3, s * .17, -math.pi * .28 - math.pi / 2 + math.pi * .56, math.pi * 1.22, col, lw * 2, a); self.pop()
        elif name == 'calendar':
            self.rect(-h * .9, -h * .8, s * .9, s * .86, f, col, lw, s * .05, a); self.line([(-h * .9, -s * .17), (h * .9, -s * .17)], col, lw, a=a)
            for i in range(3):
                for j in range(2): self.rect(-s * .3 + i * s * .22, -s * .05 + j * s * .2, s * .12, s * .1, col, a=a)
        elif name == 'truck': self.rect(-h, -s * .26, s * .6, s * .46, f, col, lw, 4, a); self.poly([(s * .1, -s * .1), (s * .32, -s * .1), (h, s * .06), (h, s * .2), (s * .1, s * .2)], f, col, lw, a); [self.circle(q, s * .24, s * .1, col, a=a) for q in (-s * .25, s * .27)]
        else: self.pop(); raise KeyError(f'unknown icon {name}')
        self.pop()
    def _ell(self, x, y, rx, ry): c = self.c; c.save(); c.translate(x, y); c.scale(rx, ry); c.new_sub_path(); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
ICONS = ('db', 'server', 'person', 'doc', 'gear', 'pump', 'building', 'cloud', 'clock', 'tick', 'cross', 'warning', 'lock', 'search', 'phone', 'screen', 'wrench', 'calendar', 'truck')

def along(pts, p):
    """The part of a polyline up to fraction p of its length."""
    p = clamp(p); d = [math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]; left = sum(d) * p; out = [pts[0]]
    for i, k in enumerate(d):
        if left >= k: out.append(pts[i + 1]); left -= k
        else:
            if k: out.append((lerp(pts[i][0], pts[i + 1][0], left / k), lerp(pts[i][1], pts[i + 1][1], left / k)))
            break
    return out
def point_at(pts, p): return along(pts, p)[-1]
