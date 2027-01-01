"""v4 style 'Big words': a street poster. One word per flat colour block, edge to edge; the blocks slide in and stack on the beat. Reels only.

Two flat colours (the section colour and its accent) plus ink and the white logo bar. The blocks share one column: when a new one slides in,
the others give way and their words stretch or settle with them. No gradients, no shadows, no lines."""
import cairocffi as cairo
import cv2
from variety import pictures
from variety.core import clamp, lerp, seg, inout, out3, hx, mix
from variety.formats import v4_base as V

NAME, TITLE, VERTICAL = 'v4_big_words', 'Big words', True
KINDS = {
    'title':  'head: 1-5 lines of at most 14 characters (use \\n; without it every word gets its own block), sub (<=36 characters), photo (library id, blurred behind the second block)',
    'number': 'value (<=6 characters), text (<=36 characters), photo (blurred behind the value)',
    'list':   'head (<=16 characters), items [2-4 texts, <=26 characters]',
    'end':    'version "4.0", date "December 2026"',
}
TRAITS = dict(stage='stacked colour blocks', camera='fixed', motion='blocks slide, stack and stretch', opening='one word fills the screen', transition='poster pushed up')
FONT, SMALL, INK, WHITE = 'V4 Archivo Black', 'V4 Barlow', '#101114', '#FFFFFF'
M, BAR, SAFE, BEAT = 60, 176, 1620, .5            # side margin, logo bar, lowest line for important text, seconds between two blocks
JOIN = {'a', 'an', 'the', 'in', 'on', 'at', 'of', 'to', 'by', 'for', 'from', 'with', 'and', 'or', 'your', 'our', 'is'}

def make(story, style, size): return Film(story, style, size)

def _lum(c):
    f = lambda v: v / 12.92 if v <= .03928 else ((v + .055) / 1.055) ** 2.4
    r, g, b = (f(v) for v in hx(c)[:3]); return .2126 * r + .7152 * g + .0722 * b
def on(c):
    """White or ink, whichever reads better on this colour (white wins from 4.5:1)."""
    return WHITE if 1.05 / (_lum(c) + .05) >= 4.5 else INK
def two(s):
    """One or two lines of similar length."""
    w = s.split(); return min(([' '.join(w[:k]), ' '.join(w[k:])] for k in range(1, len(w))), key=lambda p: max(map(len, p))) if len(w) > 1 else [s]

class Film(V.Base):
    PAGE = dict(bg=INK, ink=WHITE, dim='#C9CCD2', accent='#FF8A3D', dark=True, head=FONT, body=SMALL)
    def __init__(self, story, style, size):
        if size[1] <= size[0]: raise ValueError('v4_big_words is for 9:16 reels only')
        super().__init__(story, style, size); self.main, self.pop, self.fit_ = style['main'], style['pop'], {}
        for i, b in enumerate(self.B):
            def short(k, s, n):
                if len(s) > n: raise ValueError(f'beat {i} ({b["kind"]}): {k} {s!r} is longer than {n} characters')
            if b['kind'] == 'title':
                L = self.lines(b)
                if len(L) > 5: raise ValueError(f'beat {i} (title): {len(L)} blocks, at most 5')
                for l in L: short('head line', l, 14)
            if b['kind'] == 'number': short('value', str(b['value']), 6); short('text', b['text'], 36)
            if b['kind'] == 'list':
                if not 2 <= len(b['items']) <= 4: raise ValueError(f'beat {i} (list): 2 to 4 items')
                short('head', b['head'], 16)
                for x in b['items']: short('item', x, 26)
            if b.get('sub'): short('sub', b['sub'], 36)
    @staticmethod
    def lines(b): h = b['head'].strip().upper(); return h.split('\n') if '\n' in h else h.split()

    # ---------- parts ----------
    def draw(self, g, t):
        i = max([k for k, b in enumerate(self.B) if b['t0'] <= t + 1e-6] or [0]); b = self.B[i]; u = t - b['t0']; p = seg(u, 0, .42, inout) if i else 1; self.i = i
        show = lambda q, v: getattr(self, 'k_' + q['kind'])(g, q, v, q['t1'] - q['t0'])
        if p >= 1: return show(b, u)
        a = self.B[i - 1]; g.clear(INK)                                    # the next poster pushes the last one up
        for q, v, y in ((a, a['t1'] - a['t0'], -self.H * p), (b, u, self.H * (1 - p))): g.push(); g.move(0, y); g.clip_rrect(0, 0, self.W, self.H); show(q, v); g.pop()
    def measure(self, g, s):
        """(left bearing, ink width, cap height) for size 1."""
        if s not in self.fit_:
            c = cairo.Context(cairo.ImageSurface(cairo.FORMAT_A8, 8, 8)); c.select_font_face(FONT); c.set_font_size(1000); e = c.text_extents(s); self.fit_[s] = (e[0] / 1000, e[2] / 1000, c.text_extents('H')[3] / 1000)
        return self.fit_[s]
    def natural(self, g, s, w): m = self.measure(g, s); return m[2] * w / m[1]
    def word(self, g, s, x, y, w, h, col):
        """The word fills the box exactly: its ink is w wide, its capitals are h high."""
        s = getattr(g, "tr_", str)(s); b, k, cap = self.measure(g, s); z = w / k; y += h
        if set(s) & set('ÀÈÉÌÒÙQ'):                                         # the accent and the tail of Q stay inside the box
            c = cairo.Context(cairo.ImageSurface(cairo.FORMAT_A8, 8, 8)); c.select_font_face(FONT); c.set_font_size(1000); e = c.text_extents(s); top, low = -e[1] / 1000, max(0, (e[1] + e[3]) / 1000); q = h / (top + low); y -= low * q; h = cap * q
        if h < 4: return
        with V.face(g, FONT): g.push(); g.move(x - b * z, y); g.zoom(1, h / (cap * z)); g.text(s, 0, 0, z, col); g.pop()
    def picture(self, g, pid, x, y, w, h, u):
        """The blurred photograph, printed in ink and the section colour; it drifts slowly."""
        dark, light = mix(INK, self.main, .12), mix(self.main, WHITE, .3)
        grade = lambda a: V.tone(cv2.GaussianBlur(a, (0, 0), a.shape[1] / 230), dark, light, 1.45, .85)
        V.photo(g, pid, x, y, w, h, grade, f'bw{self.main}', zoom=1.3 + .02 * u, dx=lerp(-.9, .9, clamp(u / 6)), up=1.0)
    def bar(self, g): g.rect(0, 0, self.W, BAR, WHITE); V.logo(g, M, 62, 76)
    def stack(self, g, u, blocks, y0, y1, boost, gap=BEAT):
        """blocks: dict(col, paint(x, y, w, h, u), weight). Block k slides in at k * gap, from alternate sides, and takes its share of y0..y1."""
        P = [1.0 if k == 0 else seg(u, k * gap, .34, out3) for k in range(len(blocks))]; S = [p * q['weight'] * boost(k) for k, (p, q) in enumerate(zip(P, blocks))]; y = y0
        for k, (p, q) in enumerate(zip(P, blocks)):
            h = (y1 - y0) * S[k] / sum(S); dx = self.W * (1 - p) * (1 if k % 2 else -1)
            if p > 0: g.push(); g.clip_rrect(0, y, self.W, h + 1); g.move(dx, 0); q['paint'](y, h + 1); g.pop()
            y += h
    @staticmethod
    def turn(u, a, step):
        """Extra share of the column while a block has its turn."""
        return 1 + 1.1 * seg(u, a, .3, inout) * (1 - seg(u, a + step, .3, inout))
    def small(self, g, s, y, size=30, col=None):
        with V.face(g, SMALL): g.text(s, M, y, size, col or self.PAGE['dim'], True)

    # ---------- beats ----------
    def k_title(self, g, b, u, d):
        L = self.lines(b); n = len(L); done = (n - 1) * BEAT + .1; g.clear(INK); foot = seg(u, done, .4, inout); y1 = lerp(self.H, 1350 if b.get('sub') else SAFE, foot)
        where = min(1, n - 1) if b.get('photo') else -1; blocks = []
        for k, s in enumerate(L):
            col = self.pop if k % 2 == 0 else self.main
            def paint(y, h, s=s, k=k, col=col):
                g.rect(0, y, self.W, h, col)
                if k == where: self.picture(g, b['photo'], 0, y, self.W, h, u)
                pad = min(84 if k == where else 44, h * .2); self.word(g, s, M, y + pad, self.W - 2 * M, h - 2 * pad, WHITE if k == where else on(col))
            blocks.append(dict(weight=1.6 if k == where else 1.0, paint=paint))
        rest = done + .5; step = max(.5, min(1.0, (d - rest - 1.2) / max(n, 1)))       # then every word gets its turn, and the last second is still
        boost = lambda k: self.turn(u, rest + k * step, step)
        self.stack(g, u, blocks, BAR, y1, boost); self.bar(g)
        if b.get('sub') and foot > 0:
            with V.face(g, FONT):
                X = two(b['sub']); z = min(120, min(960 / max(1e-3, g.width(l, 100)) * 100 for l in X))
                for i, l in enumerate(X): g.text(l, M, y1 + 40 + z * .75 + i * z * 1.08, z, WHITE)
        if b.get('photo') and foot >= 1: self.small(g, self.credit(b), self.H - 70, 28)
    def k_number(self, g, b, u, d):
        g.clear(INK); p = seg(u, .5, .4, inout); y1 = lerp(self.H, 1130, p); g.rect(0, BAR, self.W, y1 - BAR, self.main)
        if b.get('photo'): self.picture(g, b['photo'], 0, BAR, self.W, y1 - BAR, u)
        v = str(b['value']); full = y1 - BAR - 120; h = min(full, lerp(full, self.natural(g, v, 960) * 2.6, seg(u, 1.1, .5, inout))); self.word(g, v, M, BAR + 60 + (full - h) / 2, self.W - 2 * M, h, WHITE if b.get('photo') else on(self.main))
        q = seg(u, .5, .34); L = two(b['text'].upper()); H = [self.natural(g, l, 960) for l in L]; box = SAFE - 1130; k = min(1.7, (box - 80 - 30 * (len(L) - 1)) / sum(H))
        g.push(); g.move(self.W * (1 - q), 0); g.rect(0, y1, self.W, box, self.pop); y = y1 + (box - k * sum(H) - 30 * (len(L) - 1)) / 2
        for l, h in zip(L, H): self.word(g, l, M, y, self.W - 2 * M, h * k, on(self.pop)); y += h * k + 30
        g.pop(); self.bar(g)
        if b.get('photo'): self.small(g, self.credit(b), self.H - 70, 28)
    def k_list(self, g, b, u, d):
        g.clear(INK); n = len(b['items']); hy = BAR; hh = 210; h0 = b['head'].upper(); self.word(g, h0, M, hy + 50, self.W - 2 * M, hh - 100, WHITE); blocks = []
        for k, s in enumerate(b['items']):
            w = s.upper().split(); j = 0
            while j < len(w) - 1 and w[j].lower() in JOIN: j += 1
            lead, big = ' '.join(w[:j]), ' '.join(w[j:]); L = [big] if len(big) <= 13 else two(big); N = [self.natural(g, l, 960) for l in L]; col = self.pop if k % 2 == 0 else self.main
            def paint(y, h, lead=lead, L=L, N=N, col=col):
                g.rect(0, y, self.W, h, col); ink = on(col); pad = min(46, h * .13); top = y + pad; room = h - 2 * pad - 26 * (len(L) - 1)
                if lead:
                    c = min(62, room * .28)
                    with V.face(g, FONT): z = c / self.measure(g, 'H')[2]; g.text(lead, M - self.measure(g, lead)[0] * z, top + c, z, ink)
                    top += c + min(34, room * .12); room -= c + min(34, room * .12)
                for l, q in zip(L, N): e = room * q / sum(N); self.word(g, l, M, top, self.W - 2 * M, e, ink); top += e + 26
            blocks.append(dict(weight=1.0, paint=paint))
        v = u - .3; rest = n * BEAT + .1; step = max(.5, min(1.0, (d - rest - 1.5) / n)); y1 = lerp(self.H, SAFE, seg(v, (n - 1) * BEAT, .4, inout))
        g.rect(self.W * (1 - seg(v, (n - 1) * BEAT, .34)) * (1 if n % 2 == 0 else -1), y1 - 1, self.W, self.H - y1 + 1, self.pop if n % 2 else self.main)            # the last colour runs to the edge
        self.stack(g, v, blocks, BAR + hh, y1, lambda k: self.turn(v, rest + k * step, step)); self.bar(g)
    def k_end(self, g, b, u, d):
        """Four sheets: logo, version, date, address."""
        W = self.W; g.clear(INK); T = [(0, 620, WHITE), (620, 380, self.main), (1000, 340, self.pop), (1340, 580, INK)]; p = [seg(u, .3 + .25 * k, .34) for k in range(4)]
        for k, (y, h, col) in enumerate(T):
            g.push(); g.move(0 if k == 0 else W * (1 - p[k]) * (1 if k % 2 else -1), 0); g.rect(0, y, W, h, col)
            if k == 0: V.logo(g, W / 2, 310 - 90, 180, align='c')
            if k == 1: self.word(g, f"Version {b['version']}", M, y + 80, W - 2 * M, h - 160, on(col))
            if k == 2: self.word(g, b['date'], M, y + 80, W - 2 * M, h - 160, on(col))
            if k == 3:
                self.word(g, V.URL, M, y + 80, W - 2 * M, 120, WHITE); self.small(g, V.NOTE, y + 280, 38)
                if self.ai: self.small(g, pictures.AI_LABEL, y + 336, 38)
            g.pop()
