"""Shared parts of the v4 styles: photographs, logo, labels, music mark, the end picture. Layouts belong to the style modules.

A style module holds:   NAME, TITLE, KINDS, TRAITS, VERTICAL = True, PAGE = dict(...)   and   class Film(Base) with one method per kind:
    def k_title(self, g, b, u, d)      u = seconds since the beat began, d = its length; draws the WHOLE frame
make() is  lambda story, style, size: Film(story, style, size).  Draw is a pure function of time (see CONTRACT.md).

Beats (all texts 7 words or fewer; 34 px or larger on 16:9, 44 px on 9:16; the footer and labels may be small)
    title   head (<=28 characters a line, use \\n), sub, photo (library id)
    number  value (<=6 characters), text, photo
    list    head, items [2-4 texts], photo (optional)
    end     version "4.0", date "December 2026"          always the last beat"""
import math, os
import cairocffi as cairo
import numpy as np
from variety import core, pictures
from variety.core import clamp, lerp, seg, inout, out3, linear, hx, mix, rnd

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); ROOT = os.path.dirname(HERE)
URL, NOTE = 'www.scaitechs.com', 'General information, not professional advice'
_img, _surf = {}, {}

# ---------- photographs ----------
def path_of(rec):
    """Pictures that are not public are not in this repository: their folder is named by V4_PRIVATE_PICTURES."""
    d = os.path.join(HERE, 'photos') if rec.get('public') else os.environ.get('V4_PRIVATE_PICTURES', ''); p = os.path.join(d, rec['file'])
    if not os.path.exists(p): raise ValueError(f"picture {rec['id']!r} is not here" + ('' if rec.get('public') else ': set V4_PRIVATE_PICTURES to its folder'))
    return p
def record(pid):
    r = pictures.get(pid)
    if not r: raise ValueError(f'picture {pid!r} is not in variety/photos/library.json')
    return r
def pixels(pid):
    """BGR float picture 0..1, read once."""
    if pid not in _img:
        import cv2
        _img[pid] = cv2.imread(path_of(record(pid))).astype(np.float32) / 255
    return _img[pid]
def _to_surface(a):
    a = np.clip(a * 255, 0, 255).astype(np.uint8); h, w = a.shape[:2]; st = cairo.ImageSurface.format_stride_for_width(cairo.FORMAT_RGB24, w)
    b = np.zeros((h, st), np.uint8); q = b[:, :w * 4].reshape(h, w, 4); q[..., :3] = a; q[..., 3] = 255
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, w, h, bytearray(b.tobytes()), st); return s
def tone(a, dark, light, contrast=1.0, gamma=1.0):
    """Two-colour print of a picture: dark and light are '#rrggbb'."""
    y = clamp_a((a @ np.array([.114, .587, .299], np.float32) - .5) * contrast + .5) ** gamma; d, l = (np.array(hx(c)[:3][::-1], np.float32) for c in (dark, light)); return d + (l - d) * y[..., None]
def clamp_a(a): return np.clip(a, 0, 1)
def surface(pid, grade=None, key='', up=2.0):
    """The picture after grade(array) -> array, enlarged smoothly by `up`; kept under (pid, key): give every grade its own key."""
    k = (pid, key, up)
    if k not in _surf:
        import cv2
        a = pixels(pid)
        if up != 1: a = clamp_a(cv2.resize(a, None, fx=up, fy=up, interpolation=cv2.INTER_LANCZOS4)); a = clamp_a(a + .35 * (a - cv2.GaussianBlur(a, (0, 0), 1.6)))
        _surf[k] = _to_surface(grade(a) if grade else a)
    return _surf[k]
def photo(g, pid, x, y, w, h, grade=None, key='', zoom=1.0, dx=0.0, dy=0.0, focus=None, a=1.0, r=0, up=2.0):
    """Fills the box with the picture (never stretched). zoom >= 1; dx, dy -1..1 move the view inside what is left over."""
    s = surface(pid, grade, key, up); iw, ih = s.get_width(), s.get_height(); f = focus or record(pid).get('focus', [.5, .5]); k = max(w / iw, h / ih) * max(1.0, zoom); vw, vh = w / k, h / k
    cx = clamp(f[0] * iw + dx * (iw - vw) / 2, vw / 2, iw - vw / 2); cy = clamp(f[1] * ih + dy * (ih - vh) / 2, vh / 2, ih - vh / 2)
    c = g.c; c.save(); g._rr(x, y, w, h, r); c.clip(); c.translate(x, y); c.scale(k, k); c.translate(-(cx - vw / 2), -(cy - vh / 2)); c.set_source_surface(s, 0, 0); c.get_source().set_filter(cairo.FILTER_BEST if g.scale > .6 else cairo.FILTER_GOOD); c.paint_with_alpha(clamp(a)); c.restore()
def shade(g, x, y, w, h, col, a0, a1, way='down'):
    """Soft darkening or lightening so that text reads: opacity a0 to a1, 'down' (top to bottom) or 'right'."""
    p = cairo.LinearGradient(x, y, x, y + h) if way == 'down' else cairo.LinearGradient(x, y, x + w, y); p.add_color_stop_rgba(0, *hx(col, a0)); p.add_color_stop_rgba(1, *hx(col, a1)); g.c.rectangle(x, y, w, h); g.c.set_source(p); g.c.fill()

# ---------- fixed parts ----------
class face:
    """with face(g, 'V4 Oswald'): ...   Families: V4 Oswald, V4 Barlow, V4 Playfair Display, V4 Nunito, V4 Bitter, V4 Space Grotesk (regular and bold),
    V4 Courier Prime (regular and bold), V4 Special Elite, V4 Archivo Black (one weight)."""
    def __init__(self, g, name): self.g, self.name = g, name
    def __enter__(self): self.old = self.g.SANS; self.g.SANS = self.name; return self.g
    def __exit__(self, *a): self.g.SANS = self.old
def logo(g, x, y, h=52, dark=False, align='l'):
    """The company logo, never recoloured; dark = the reversed one for dark pictures. Returns its width."""
    k = ('logo', dark)
    if k not in _surf: _surf[k] = cairo.ImageSurface.create_from_png(os.path.join(ROOT, 'assets', 'brand', 'logo_reversed.png' if dark else 'logo_header.png'))
    s = _surf[k]; z = h / s.get_height(); w = s.get_width() * z; c = g.c; c.save(); c.translate(x - (w if align == 'r' else w / 2 if align == 'c' else 0), y); c.scale(z, z); c.set_source_surface(s, 0, 0); c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.restore(); return w
def tag(g, s, x, y, size=None, bg='#000000', col='#FFFFFF', align='r'):
    """Small readable label on its own plate; (x, y) = its lower corner on the `align` side."""
    size = size or (28 if g.H > g.W else 26); w = g.width(s, size) + 28; h = size * 1.7; x0 = x - w if align == 'r' else x; g.rect(x0, y - h, w, h, bg, a=.72); g.text(s, x0 + 14, y - h * .32, size, col)

class Base:
    PAGE = dict(bg='#FFFFFF', ink='#111111', dim='#555555', accent='#C4161C', dark=False, head='Inter', body='Inter')
    def __init__(self, story, style, size):
        self.s, self.st, (self.W, self.H) = story, style, size; self.v = size[1] > size[0]; self.B = story['beats']; self.end = story['total']; self.m = 72 if self.v else 96; P = self.PAGE
        if not self.B or self.B[-1]['kind'] != 'end': raise ValueError('the last beat must be of kind "end" with "version" and "date"')
        self.ai = any(record(b[k])['kind'] == 'ai_people' for b in self.B for k in ('photo',) if b.get(k))
        for i, b in enumerate(self.B):
            if not hasattr(self, 'k_' + b['kind']): raise ValueError(f"beat {i}: this style has no kind {b['kind']!r}")
            for k in {'title': ('head',), 'number': ('value', 'text'), 'list': ('head', 'items'), 'end': ('version', 'date')}.get(b['kind'], ()):
                if not b.get(k): raise ValueError(f"beat {i} ({b['kind']}): {k!r} is missing")
            if b.get('photo'): path_of(record(b['photo']))
    def draw(self, g, t):
        i = max([k for k, b in enumerate(self.B) if b['t0'] <= t + 1e-6] or [0]); b = self.B[i]; self.i = i; getattr(self, 'k_' + b['kind'])(g, b, t - b['t0'], b['t1'] - b['t0'])
    # small print, the same words in every style; the style chooses where
    def credit(self, b):
        """What must be written on the picture: the AI label, or the photo credit."""
        if not b.get('photo'): return ''
        r = record(b['photo']); return pictures.AI_LABEL if r['kind'] == 'ai_people' else 'Photo: ' + r['author'] + (' (edited)' if r.get('edited') else '')
    def k_end(self, g, b, u, d):
        """The last picture. A style may override it, but must keep: logo, version with month and year, address, disclaimer, AI note."""
        P = self.PAGE; W, H, v = self.W, self.H, self.v; g.clear(P['bg']); p = seg(u, 0, .8); lh = 120 if v else 110; y = H * .36
        lw = lh * 1554 / 292; logo(g, W / 2 - lw / 2, y - lh - 40 * (1 - p), lh, P['dark'])
        g.line([(W / 2 - lw / 2 * p, y + 70), (W / 2 + lw / 2 * p, y + 70)], P['accent'], 6)
        with face(g, P['body']): g.text(URL, W / 2, y + 170, 56 if v else 48, P['ink'], True, align='c')
        with face(g, P['head']): g.text(f"Version {b['version']}", W / 2, y + 330, 84 if v else 72, P['ink'], True, align='c'); 
        with face(g, P['body']):
            g.text(b['date'], W / 2, y + 400, 48 if v else 40, P['dim'], align='c'); yy = H - (150 if v else 90)
            g.text(NOTE, W / 2, yy, 30 if v else 28, P['dim'], align='c')
            if self.ai: g.text(pictures.AI_LABEL, W / 2, yy - 48, 30 if v else 28, P['dim'], align='c')

class Notes:
    """1 Jan 2027: after every film the protection line alone on its own picture, large enough for a phone. The sentences come from
    data/legal_notes.json on main (variety/legal_source.py), never from here. "ai_voice": true in the story, or a recorded voice, adds the voice note."""
    def __init__(self, film, story, style, size):
        from variety import legal_source as L
        self.film, self.at, (self.W, self.H), self.S = film, story['total'], size, L.NL; self.T0 = getattr(film, 'T0', 0.0); lang = story.get('lang', 'en')
        P = getattr(film, 'PAGE', None) or getattr(film, 'page', None) or dict(bg=style['bg'], ink=style['ink'], accent=style['pop']); self.P = P; self.dark = sum(hx(P['bg'])[:3]) < 1.35
        self.rows = ([L.voice(lang) + '.'] if story.get('audio') or story.get('ai_voice') else []) + L.rows(lang); story['total'] = round(self.at + self.S, 3); story['notes_s'] = self.S; story['notes_text'] = ' '.join(self.rows); self.box = None
    def draw(self, g, t):
        if t < self.at: return self.film.draw(g, t)
        W, H, P = self.W, self.H, self.P; v = H > W; u = t - self.at; a = seg(u, 0, .3); g.clear(P['bg']); x = 90 if v else 180; bw = W - 2 * x; z = 50
        logo(g, x, H * .17 if v else 120, 84, self.dark); y = H * .17 + 210 if v else 330
        for r in self.rows:
            for l in g.wrap(r, z, bw): g.text(l, x, y, z, P['ink'], a=a); y += z * 1.32
            y += z * .5
        g.rect(x, 1560 if v else 960, bw * clamp(u / self.S), 9, P['accent'])
    def __getattr__(self, k): return getattr(self.__dict__['film'], k)

class Closing:
    """Puts the logo on an older drawn film and adds the v4 last picture: "closing": {"version": "4.0", "date": "December 2026"}."""
    SECONDS = 4.0
    def __init__(self, film, story, style, size):
        self.film, self.at, (self.W, self.H) = film, story['total'], size; self.T0 = getattr(film, 'T0', 0.0); self.b = dict(story['closing'], kind='end'); story['total'] += self.SECONDS
        for k in ('version', 'date'):
            if not self.b.get(k): raise ValueError(f'closing: {k!r} is missing')
        dark = sum(hx(style['bg'])[:3]) < 1.35; self.dark = dark; e = Base.__new__(Base); e.W, e.H, e.v, e.ai = *size, size[1] > size[0], False
        e.PAGE = dict(bg=style['bg'], ink=style['ink'], dim=style['dim'], accent=style['pop'], dark=dark, head='Inter', body='Inter'); self.end = e
    def draw(self, g, t):
        if t >= self.at: return self.end.k_end(g, self.b, t - self.at, self.SECONDS)
        self.film.draw(g, t); h = 40; w = h * 1554 / 292; v = self.H > self.W; x, y = self.W - 60 - w, 44 if v else self.H - 60 - h
        g.rect(x - 16, y - 12, w + 32, h + 24, '#0B1220' if self.dark else '#FFFFFF', r=10, a=.9); logo(g, x, y, h, self.dark)
