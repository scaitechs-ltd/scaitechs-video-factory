"""Documentary: full-screen real pictures in steel grey and amber, tall narrow capitals, hard cuts, a slow push, film grain.
Mark the amber part of a headline with *stars* in the story text."""
import cairocffi as cairo
import numpy as np
from variety import pictures
from variety.core import clamp, lerp, seg, inout, out3, linear, rnd
from variety.formats.v4_base import Base, NOTE, URL, clamp_a, face, logo, photo, pixels, record, shade, tag

NAME, TITLE, VERTICAL = 'v4_documentary', 'Documentary', True
KINDS = {'title': 'head (<=28 characters a line, \\n, one *amber* part), sub, photo', 'number': 'value (<=6 characters), text, photo',
         'list': 'head, items [2-4 texts], photo (optional)', 'end': 'version, date'}
TRAITS = dict(stage='full-screen picture', camera='push', motion='rule', opening='picture', transition='cut')
AMBER, WHITE, STEEL, BLACK = '#F5A623', '#F4F6F7', '#AEB9C2', '#07090B'
HEAD, BODY = 'V4 Oswald', 'V4 Barlow'
_grain, _side = [], {}

def steel(a, keep=.75):
    """Cold grey print; only what is really orange or yellow in the picture keeps its colour, moved to amber."""
    import cv2
    y = a @ np.array([.114, .587, .299], np.float32); lo, hi = np.percentile(y, (2, 99.6)); y = clamp_a((y - lo) / max(hi - lo, .12)) ** .92
    d, l = np.array([.055, .042, .034], np.float32), np.array([.90, .86, .81], np.float32); out = d + (l - d) * y[..., None]
    b, gr, r = a[..., 0], a[..., 1], a[..., 2]; warm = clamp_a((np.minimum(r, r * .35 + gr) - b) * 5 - .55) * clamp_a((r - .16) * 7); warm = cv2.GaussianBlur(warm, (0, 0), 3.2)[..., None]
    return clamp_a(out * (1 - warm * keep) + warm * keep * np.array([.14, .65, .96], np.float32) * clamp_a(y * 1.25 + .06)[..., None])
def plain(a): return steel(a, 0.0)          # people: no amber on skin
def quiet_side(pid):
    """'l' or 'r': the half of the picture with the least detail, where words can stand."""
    if pid not in _side:
        y = pixels(pid).mean(2); m = y.shape[1] // 2; e = np.abs(np.diff(y, axis=1)); _side[pid] = 'l' if e[:, :m].mean() <= e[:, m:].mean() * 1.25 else 'r'
    return _side[pid]
def grain(g, t, a=1.0):
    """Fine film grain, another pattern twelve times a second."""
    if not _grain:
        import cv2
        for k in range(3):
            n = cv2.GaussianBlur(np.random.RandomState(40 + k).randn(720, 720).astype(np.float32), (0, 0), .55); n = n / n.std() * .042
            al = np.clip(np.abs(n), 0, .22); v = np.where(n > 0, al, 0); q = np.stack([v, v, v, al], -1); _grain.append(cairo.ImageSurface(cairo.FORMAT_ARGB32, 720, 720, bytearray((q * 255).round().astype(np.uint8).tobytes()), 2880))
    f = int(t * 12); s = _grain[f % 3]; p = cairo.SurfacePattern(s); p.set_extend(cairo.EXTEND_REPEAT); p.set_filter(cairo.FILTER_GOOD); g.push(); g.move(-int(rnd('gx', f) * 700), -int(rnd('gy', f) * 700)); g.c.set_source(p); g.c.paint_with_alpha(a); g.pop()

class Film(Base):
    PAGE = dict(bg=BLACK, ink=WHITE, dim=STEEL, accent=AMBER, dark=True, head=HEAD, body=BODY)
    def draw(self, g, t): self.t = t; super().draw(g, t)
    # ---------- picture ----------
    def shot(self, g, pid, u, d, cuts=(), side='l', deep=0.0):
        """The full-screen shot: slow push, and a hard cut to a closer frame at every second in `cuts`."""
        W, H = self.W, self.H; g.clear(BLACK)
        if pid:
            n = sum(u >= c for c in cuts); a = ([0] + list(cuts))[n]; e = (list(cuts) + [d])[n]; p = clamp((u - a) / max(e - a, .1)); z = [1.0, 1.22, 1.08, 1.3, 1.14][n % 5] + .05 * p
            f = [.72, .5] if side == 'r' and not self.v else None                    # keep the quiet part of the picture under the words
            who = record(pid)['people'] in ('face', 'side'); photo(g, pid, 0, 0, W, H, plain if who else steel, 'plain' if who else 'steel', z, dx=0 if f else [0, .1, -.12, .08, 0][n % 5], focus=f, dy=[0, .25, -.2, .1, 0][n % 5], up=3.0)
        if deep: g.rect(0, 0, W, H, BLACK, a=deep)
        if self.v: shade(g, 0, H * .36, W, H * .34, BLACK, 0, .88); g.rect(0, H * .70 - 1, W, H * .30 + 1, BLACK, a=.88); shade(g, 0, 0, W, 300, BLACK, .62, 0)
        else:
            if side == 'l': shade(g, 0, 0, W * .68, H, BLACK, .94, 0, 'right'); shade(g, W * .62, 0, W * .38, H, BLACK, 0, .5, 'right')
            else: shade(g, W * .36, 0, W * .2, H, BLACK, 0, .82, 'right'); g.rect(W * .56 - .5, 0, W * .44 + 1, H, BLACK, a=.82)
            shade(g, 0, 0, W, 210, BLACK, .5, 0); shade(g, 0, H - 230, W, 230, BLACK, 0, .75)
        grain(g, self.t)
    def frame(self, g, b):
        W, H, m = self.W, self.H, self.m
        if self.v: logo(g, m, 84, 72, True)
        else: logo(g, W - m, 62, 60, True, 'r')
        with face(g, BODY):
            g.text(URL, m, H - (84 if self.v else 66), 30 if self.v else 28, STEEL)
            c = self.credit(b)
            if c: tag(g, c, W - m, H - (68 if self.v else 52) - (56 if self.v and len(c) > 24 else 0), 28 if self.v else 24, BLACK, WHITE)
    # ---------- letters ----------
    def rich(self, g, s, x, y, size, a=1.0):
        """One line of capitals; the part between *stars* is amber."""
        for k, q in enumerate(s.upper().split('*')):
            if q: g.text(q, x, y, size, AMBER if k % 2 else WHITE, True, a=a); x += g.width(q, size, True)
    def head(self, g, s, x, y, w, size, u):
        """Headline from the top y; each line cuts in. Returns the bottom."""
        L = self.split(g, s, size, w)
        with face(g, HEAD):
            while size > 60 and max(g.width(l.replace('*', '').upper(), size, True) for l in L) > w: size -= 2
            for i, l in enumerate(L):
                p = seg(u, .25 + .22 * i, .3)
                g.push(); g.c.rectangle(x - 10, y + i * size * 1.16 - size * .1, w + 40, size * 1.22); g.c.clip(); self.rich(g, l, x, y + size * .92 + i * size * 1.16 + (1 - p) * size * .5, size, 1.0 if p > 0 else 0); g.pop()
        return y + len(L) * size * 1.16
    def rule(self, g, x, y, w, u, at=.1, d=1.1): p = seg(u, at, d, inout); g.rect(x, y, w * p, 5, AMBER)
    def column(self, b, wide=800):
        side = quiet_side(b['photo']) if b.get('photo') else 'l'
        return ('l', self.m, self.W - 2 * self.m) if self.v else (side, self.m if side == 'l' else self.W - self.m - wide, wide)
    def split(self, g, s, size, w):
        """The lines of a headline: as written, or in two even lines when one line would have to shrink a lot."""
        L = s.split('\n'); W = s.split()
        with face(g, HEAD):
            wide = lambda q: g.width(q.replace('*', '').upper(), size, True)
            if len(L) > 1 or wide(s) * .82 <= w or len(W) < 2: return L
            return list(min(((' '.join(W[:k]), ' '.join(W[k:])) for k in range(1, len(W)) if ' '.join(W[:k]).count('*') % 2 == 0), key=lambda q: max(map(wide, q)), default=(s,)))
    def lines(self, g, s, size, w): return len(self.split(g, s, size, w))
    # ---------- kinds ----------
    def k_title(self, g, b, u, d):
        v = self.v; side, x, w = self.column(b); self.shot(g, b.get('photo'), u, d, (d * .56,) if d > 3.5 else (), side); size = 176 if v else 156; n = self.lines(g, b['head'], size, w)
        y = self.H * ((.74 if b.get('photo') and record(b['photo'])['people'] == 'face' else .66) if v else .52) - n * size * .58; y1 = self.head(g, b['head'], x, y, w, size, u); self.rule(g, x, y1 + 30, w * (.5 if v else .42), u)
        if b.get('sub'):
            with face(g, BODY): g.para(b['sub'], x, y1 + 62, w, 54 if v else 46, WHITE, a=seg(u, .9, .4), max_lines=2, min_size=44 if v else 36)
        self.frame(g, b)
    def k_number(self, g, b, u, d):
        v = self.v; side, x, w = self.column(b); self.shot(g, b.get('photo'), u, d, (d * .5,) if d > 3.5 else (), side); size = 470 if v else 430; y = self.H * (.70 if v else .60)
        with face(g, HEAD):
            while g.width(b['value'].upper(), size, True) > w: size -= 6
            g.push(); g.c.rectangle(x - 20, y - size, w + 60, size * 1.03); g.c.clip(); g.text(b['value'].upper(), x - size * .03, y + (1 - seg(u, .15, .45)) * size * .6, size, AMBER, True, a=float(u > .15)); g.pop()
        self.rule(g, x, y + 44, w * .42, u)
        with face(g, BODY): g.para(b['text'], x, y + 80, w, 64 if v else 54, WHITE, True, a=seg(u, .8, .4), max_lines=2, min_size=46 if v else 38)
        self.frame(g, b)
    def k_list(self, g, b, u, d):
        v = self.v; I = b['items']; n = len(I); at = [min(d * .16, 1.1) + k * min(1.3, d * .6 / n) for k in range(n)]; side, x, w = self.column(b, 900); self.shot(g, b.get('photo'), u, d, at[1:], side)
        size = 104 if v else 88; gap = 128 if v else 122; k = self.lines(g, b['head'], size, w); tall = k * size * 1.16 + 60 + n * gap; y = self.H * (.86 if v else .53) - tall * (1 if v else .5)
        y1 = self.head(g, b['head'], x, y, w, size, u) + 26; self.rule(g, x, y1, w, u)
        for i, s in enumerate(I):
            p = seg(u, at[i], .3); yy = y1 + 86 + i * gap; now = i == sum(u >= q for q in at) - 1
            with face(g, HEAD): g.text(str(i + 1), x, yy, 72 if v else 64, AMBER if now else STEEL, True, a=float(p > 0))
            with face(g, BODY):
                z = 58 if v else 52
                while g.width(s, z, True) > w - 90: z -= 1
                g.text(s, x + 84 - (1 - p) * 24, yy - 4, z, WHITE, True, a=p)
            if i < n - 1: g.rect(x, yy + 32, w * seg(u, at[i], .5), 1.5, STEEL, a=.45)
        self.frame(g, b)
    def k_end(self, g, b, u, d):
        W, H, m, v = self.W, self.H, self.m, self.v; pid = b.get('photo') or next((q['photo'] for q in reversed(self.B) if q.get('photo')), None)
        self.shot(g, pid, u, d, (), 'l', .30); x = m; y = H * .50 if v else 330; logo(g, x, y - 150, 126 if v else 118, True); self.rule(g, x, y + 44, W - 2 * m if v else 1100, u, .1, 1.3)
        with face(g, HEAD): p = seg(u, .5, .35); z = 190 if v else 210; g.push(); g.c.rectangle(0, y + 60, W, z * 1.2); g.c.clip(); w = g.text('Version ' + b['version'], x - 4, y + 70 + z + (1 - p) * 80, z, AMBER, True, a=float(p > 0)); g.pop()
        with face(g, BODY):
            g.text(b['date'], x, y + 70 + z + (106 if v else 96), 62 if v else 54, WHITE, a=seg(u, .9, .4)); g.text(URL, x, y + 70 + z + (200 if v else 180), 58 if v else 50, WHITE, True, a=seg(u, 1.2, .4)); yy = H - (100 if v else 74)
            g.text(NOTE, x, yy, 32 if v else 28, STEEL)
            if self.ai: g.text(pictures.AI_LABEL, x, yy - 46, 32 if v else 28, STEEL)
            elif pid: tag(g, 'Photo: ' + record(pid)['author'], x if v else W - m, yy - (54 if v else -14), 28 if v else 24, BLACK, WHITE, 'l' if v else 'r')
def make(story, style, size): return Film(story, style, size)
