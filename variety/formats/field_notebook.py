"""Field Notebook: an engineer's notebook on a desk. A pen writes, sketches, corrects, ticks and highlights; pages turn.

Everything is planned in make(): beats become blocks, blocks get places on spreads, strokes get times. draw(t) only plays the plan.
Speed: finished ink is baked into one picture of the desk per spread (deterministic, rebuilt when time goes backwards)."""
import math, re, unicodedata
import cairocffi as cairo
import cv2
import numpy as np
from variety import core
from variety.core import clamp, lerp, mix, hx, rnd, seg, inout, out3

NAME = 'field_notebook'; TITLE = 'Field Notebook'; VERTICAL = False
KINDS = {
    'page': 'turn to a new spread. title: str <= 34 characters',
    'sketch': 'items: 1-6 of {draw: one of SKETCHES, label: <= 7 words, value?: <= 6 characters written inside a screen/doc/tag, mark?: tick|cross|question, mark_on?: words, id?, on?: words}; flow?: true joins them with arrows; invented?: true',
    'note': 'lines: 1-5 of str or {text: <= 7 words, id?, on?}; draw?: a sketch beside the lines',
    'highlight': 'of: id or text of something already written (marker sweep), words?: the part to mark; or text: <= 6 words, written large and marked',
    'sticky': 'text: <= 8 words, id?, draw?; or move: id of an earlier sticky (it is lifted and put down here)',
    'compare': 'left and right: {title: <= 3 words, draw, value?, mark?, points: 0-3 of str or {text: <= 26 characters, on?, id?}, on?}; invented?: true. Takes a whole spread',
    'checklist': 'items: 2-7 of str or {text: <= 7 words, id?, on?, tick_on?}; ticked?: true ticks each item as it is written; or tick: [ids or texts] ticks earlier items',
    'correct': 'of: id or text already written, to: <= 7 words (struck out, new words written under it); or wrong: + right:',
    'arrow': 'from, to: ids or texts already on the page; label?: <= 4 words',
}
TRAITS = dict(stage='notebook on a desk', camera='pan and close-up over a page', motion='pen strokes', opening='cover opens', transition='page turn')

PW, PH = 880, 1000                      # one page, in world units; the spine is x = 0, the page top is y = 0
X0, X1, Y0, Y1 = 62, 812, 46, 940       # writing area of the right page (mirrored on the left one)
WX, WY0, WY1 = 1180, -140, 1190         # the desk that is ever seen
TURN, MIN = 1.25, 40                    # page-turn seconds; smallest writing

# ---------------------------------------------------------------- handwriting: a single-stroke alphabet, cap height 14, x-height 10
_B = 'C 1.6 9 3 10 4.7 10 C 9.4 10 9.4 0 4.7 0 C 3 0 1.6 .8 .9 3'
GLYPH = {
 'a': (8.6, 'A 4.4 5 3.9 5 38 322', 'M 8.3 10 L 8.2 0'), 'b': (8.4, 'M .9 14.6 L .9 0', 'M .9 6 ' + _B), 'c': (7.8, 'A 4.7 5 4.2 5 48 312'),
 'd': (8.6, 'A 4.4 5 3.9 5 38 322', 'M 8.3 14.6 L 8.2 0'), 'e': (8.4, 'M .8 5.1 L 8.3 5.5 C 8.2 11.6 .5 11.8 .5 5 C .5 -1.3 6.4 -.8 8.2 1.9'),
 'f': (6.2, 'M 6.6 13.8 C 4 15.4 2.8 13.6 2.8 11 L 2.8 0', 'M .3 9.4 L 5.8 9.6'), 'g': (8.6, 'A 4.4 5 3.9 5 38 322', 'M 8.3 10 L 8.2 -1 C 8.2 -5.6 3 -5.5 1 -3.4'),
 'h': (8.2, 'M .9 14.6 L .9 0', 'M .9 5.8 C 2 9 3.4 10 5 10 C 7.4 10 7.9 8.4 7.9 6 L 7.9 0'), 'i': (1.8, 'M .9 10 L .9 0', 'M .8 13.3 L 1.05 13.7'),
 'j': (3, 'M 2.4 10 L 2.4 -1.5 C 2.4 -4.6 .8 -4.9 -.8 -4', 'M 2.3 13.3 L 2.55 13.7'), 'k': (7.4, 'M .9 14.6 L .9 0', 'M 7 10 L 1.1 4.4', 'M 3.2 6.4 L 7.5 0'),
 'l': (2.4, 'M .9 14.6 L .9 2 C .9 .3 1.7 0 2.7 .3'), 'm': (12.2, 'M .9 10 L .9 0', 'M .9 6.2 C 1.8 9 3 10 4.2 10 C 6 10 6.4 8.5 6.4 6.5 L 6.4 0', 'M 6.4 6.2 C 7.3 9 8.5 10 9.7 10 C 11.5 10 11.9 8.5 11.9 6.5 L 11.9 0'),
 'n': (8.2, 'M .9 10 L .9 0', 'M .9 5.8 C 2 9 3.4 10 5 10 C 7.4 10 7.9 8.4 7.9 6 L 7.9 0'), 'o': (9.2, 'A 4.7 5 4.2 5 100 462'), 'p': (8.4, 'M .9 10 L .9 -4.8', 'M .9 6 ' + _B),
 'q': (8.6, 'A 4.4 5 3.9 5 38 322', 'M 8.3 10 L 8.2 -4.8'), 'r': (5.4, 'M .9 10 L .9 0', 'M .9 5.6 C 1.8 8.8 3.4 10.4 5.6 9.7'),
 's': (7.4, 'M 6.8 8.6 C 5.5 10.6 1 10.5 1 7.6 C 1 4.6 7.2 5.6 7.2 2.7 C 7.2 -.7 2 -.8 .5 1.6'), 't': (6.2, 'M 2.9 13.5 L 2.9 2.6 C 2.9 -.3 4.8 -.4 6.4 .8', 'M .3 9.7 L 6 9.9'),
 'u': (8.2, 'M .9 10 L .9 4 C .9 1.2 2 0 3.9 0 C 6 0 7.2 1.5 7.9 4', 'M 7.9 10 L 7.9 0'), 'v': (7.8, 'M .4 10 L 4 0 L 7.6 10'), 'w': (12, 'M .4 10 L 3.3 0 L 6.1 9 L 8.9 0 L 11.8 10'),
 'x': (7.4, 'M .5 10 L 7.2 0', 'M 7 10 L .3 0'), 'y': (7.8, 'M .4 10 L 4.1 .6', 'M 7.7 10 L 3.2 -2.6 C 2.5 -4.6 1.4 -4.9 .2 -4.5'), 'z': (7.2, 'M .7 9.8 L 6.8 9.8 L .5 .2 L 7 .2'),
 'A': (10.6, 'M .3 0 L 5.4 14 L 10.4 0', 'M 2.3 4.8 L 8.5 4.9'), 'B': (9.2, 'M .9 14 L .9 0', 'M .9 13.9 C 9.4 14.6 9 7.6 1 7.5 C 11 7.8 11 -.4 .9 .1'), 'C': (10, 'A 6.2 7 5.7 7 48 312'),
 'D': (10.4, 'M .9 14 L .9 0', 'M .9 13.9 C 13.4 14.4 13.4 -.4 .9 .1'), 'E': (8, 'M 7.8 13.9 L .9 13.9 L .9 .1 L 8 .1', 'M .9 7.3 L 6.8 7.4'), 'F': (7.6, 'M 7.8 13.9 L .9 13.9 L .9 0', 'M .9 7.2 L 6.6 7.3'),
 'G': (11, 'A 6.2 7 5.7 7 48 300', 'M 6.6 6 L 10.8 6.1 L 10.7 .4'), 'H': (10, 'M .9 14 L .9 0', 'M 9.5 14 L 9.5 0', 'M .9 7.2 L 9.5 7.3'), 'I': (1.8, 'M .9 14 L .9 0'),
 'J': (7, 'M 6.2 14 L 6.2 4 C 6.2 -1.2 1.4 -1 .3 2.6'), 'K': (9, 'M .9 14 L .9 0', 'M 8.6 14 L 1 6', 'M 3.5 8.6 L 9 0'), 'L': (7.6, 'M .9 14 L .9 .1 L 7.6 .1'),
 'M': (12.4, 'M .8 0 L 1.3 14 L 6.3 3.4 L 11.3 14 L 11.8 0'), 'N': (10.4, 'M .9 0 L .9 14 L 9.8 0 L 9.8 14'), 'O': (12.2, 'A 6.2 7 5.8 7 100 462'), 'P': (8.8, 'M .9 14 L .9 0', 'M .9 13.9 C 10.8 14.6 10.8 6 .9 6.3'),
 'Q': (12.2, 'A 6.2 7 5.8 7 100 462', 'M 7.6 3.4 L 11.8 -.8'), 'R': (9.4, 'M .9 14 L .9 0', 'M .9 13.9 C 10.6 14.6 10.6 6.4 .9 6.8', 'M 4.6 6.7 L 9.2 0'),
 'S': (9, 'M 8.3 11.9 C 6.8 14.9 1 14.6 1 10.6 C 1 6.4 8.9 7.8 8.9 3.6 C 8.9 -.9 2 -1 .4 2.4'), 'T': (9.6, 'M .2 13.9 L 9.5 13.9', 'M 4.9 13.9 L 4.9 0'), 'U': (10, 'M .9 14 L .9 5 C .9 -1.7 9.4 -1.7 9.4 5 L 9.4 14'),
 'V': (10, 'M .3 14 L 5.1 0 L 9.8 14'), 'W': (14.6, 'M .3 14 L 4 0 L 7.4 12 L 10.8 0 L 14.4 14'), 'X': (9.4, 'M .6 14 L 9.1 0', 'M 8.9 14 L .4 0'), 'Y': (9.4, 'M .3 14 L 4.8 7 L 9.2 14', 'M 4.8 7 L 4.8 0'),
 'Z': (9, 'M .7 13.9 L 8.6 13.9 L .5 .1 L 8.8 .1'),
 '0': (9, 'A 4.7 7 4.2 7 100 462'), '1': (5, 'M .8 11 L 3.8 14 L 3.8 0'), '2': (8.4, 'M .8 10.6 C 1.4 15.2 8 15 8 10.4 C 8 7 3 4 .6 .1 L 8.4 .1'), '3': (8.4, 'M .9 12.6 C 3 15 8 14.4 7.8 10.8 C 7.6 7.8 4.8 7.6 3.4 7.6 C 5.4 7.6 8.6 7 8.4 3.6 C 8.2 -.7 2 -1 .4 1.8'),
 '4': (9.4, 'M 6.4 14 L .5 4.4 L 9.2 4.4', 'M 6.9 8.2 L 6.8 0'), '5': (8.6, 'M 7.8 13.9 L 1.8 13.9 L 1.2 7.8 C 4 9.6 8.6 8.6 8.5 4.4 C 8.4 -.9 2 -1 .4 1.8'), '6': (8.8, 'M 7 13.8 C 3 12.6 .7 8.4 .7 4.6 C .7 -1.4 8.6 -1.4 8.6 4.2 C 8.6 9.4 1.8 9.4 .8 4.8'),
 '7': (8.4, 'M .6 13.9 L 8.2 13.9 L 3 0'), '8': (8.8, 'M 4.7 7.6 C -.2 9 .8 14 4.7 14 C 8.6 14 9.6 9 4.7 7.6 C -1.2 6 .2 0 4.7 0 C 9.2 0 10.6 6 4.7 7.6'), '9': (8.8, 'M 8.2 9.6 C 7.6 4.6 .6 4.8 .6 9.6 C .6 15.4 8.4 15.4 8.4 9.2 C 8.4 5 6.4 1.6 3.4 0'),
 '.': (1.4, 'M .6 .3 L .8 .5'), ',': (1.8, 'M 1.1 .6 L .3 -2.4'), ':': (1.6, 'M .7 1.2 L .9 1.4', 'M .7 7.6 L .9 7.8'), ';': (1.8, 'M 1.1 .6 L .3 -2.4', 'M 1 7.6 L 1.2 7.8'), "'": (1.4, 'M .8 14.6 L .5 11.4'), '"': (4, 'M .8 14.6 L .5 11.4', 'M 3.6 14.6 L 3.3 11.4'),
 '!': (1.6, 'M .8 14 L .8 4', 'M .7 .3 L .9 .5'), '?': (7.6, 'M .6 11 C 1 15.2 7.4 15 7.4 11 C 7.4 7.8 4 7.8 3.9 4', 'M 3.8 .3 L 4 .5'), '-': (5.6, 'M .4 5.4 L 5.2 5.5'), '+': (8.4, 'M .4 5.6 L 8 5.7', 'M 4.2 9.6 L 4.2 1.8'), '=': (8, 'M .4 7.4 L 7.6 7.5', 'M .4 3.6 L 7.6 3.7'),
 '/': (6.6, 'M 6.4 15 L .3 -1.4'), '(': (3.4, 'M 3.2 15 C .1 11 .1 2.4 3.2 -1.6'), ')': (3.4, 'M .3 15 C 3.4 11 3.4 2.4 .3 -1.6'), '%': (11.4, 'M 10 14 L 1.6 0', 'A 2.8 11 2.3 2.9 100 462', 'A 8.8 3 2.3 2.9 100 462'), '&': (10.4, 'M 10.2 .2 L 2.4 9.8 C .8 14.6 7.6 15.2 6.9 11 C 6.4 8.2 .5 7 .6 3.4 C .7 -1.2 7.6 -1.6 9.8 5.4'),
 '#': (9.4, 'M 3.4 13 L 1.8 1', 'M 7.8 13 L 6.2 1', 'M .4 9 L 9.2 9.1', 'M .1 4.8 L 8.9 4.9'), '£': (8.8, 'M 8 11.6 C 7 15 2.6 14.8 2.9 10.6 C 3.2 7 3.6 3 .6 .2 L 8.6 .2', 'M .8 7 L 6.4 7.1'), '€': (9.4, 'A 6 7 5 7 48 312', 'M .1 8.6 L 6.6 8.6', 'M .1 5.6 L 6 5.6'), '_': (8, 'M 0 -1.5 L 8 -1.4'), '<': (7.4, 'M 7 10 L .6 5.6 L 7 1.2'), '>': (7.4, 'M .6 10 L 7 5.6 L .6 1.2'),
 '¿': (7.6, 'M 7.2 -1 C 6.8 -5.2 .4 -5 .4 -1 C .4 2.2 3.8 2.2 3.9 6', 'M 3.9 9.7 L 4 9.9'), '¡': (1.6, 'M .8 -4 L .8 6', 'M .8 9.7 L .9 9.9'),
}
ACCENT = {'\u0301': 'M -1 0 L 1.4 2.4', '\u0300': 'M 1 0 L -1.4 2.4', '\u0302': 'M -2 0 L 0 2.2 L 2 0', '\u0303': 'M -2.4 .4 C -1.2 2.6 .8 -.6 2.4 1.6', '\u0308': 'M -1.9 1 L -1.7 1.2 M 1.7 1 L 1.9 1.2', '\u0327': 'M 0 -14 C 1.8 -15.4 .6 -16.8 -1 -16.4'}

def _path(s):
    """'M x y L x y C .. A cx cy rx ry a0 a1' -> list of point lists (y up)."""
    k = s.split(); i = 0; out = []; cur = None
    def nums(n): nonlocal i; v = [float(x) for x in k[i:i + n]]; i += n; return v
    while i < len(k):
        c = k[i]; i += 1
        if c == 'M': cur = [tuple(nums(2))]; out.append(cur)
        elif c == 'L':
            x, y = nums(2); (a, b) = cur[-1]; m = max(1, int(math.dist((a, b), (x, y)) / 3)); cur += [(lerp(a, x, j / m), lerp(b, y, j / m)) for j in range(1, m + 1)]
        elif c == 'C':
            v = nums(6); p0 = cur[-1]; P = [p0, v[:2], v[2:4], v[4:]]
            cur += [tuple((1 - q) ** 3 * P[0][d] + 3 * (1 - q) ** 2 * q * P[1][d] + 3 * (1 - q) * q * q * P[2][d] + q ** 3 * P[3][d] for d in (0, 1)) for q in (j / 9 for j in range(1, 10))]
        elif c == 'A':
            cx, cy, rx, ry, a0, a1 = nums(6); cur = [(cx + rx * math.cos(math.radians(lerp(a0, a1, j / 18))), cy + ry * math.sin(math.radians(lerp(a0, a1, j / 18)))) for j in range(19)]; out.append(cur)
    return out
_G = {}
def _glyph(ch):
    if ch not in _G:
        d = unicodedata.normalize('NFD', ch); base = d[0]
        if base not in GLYPH: base = {'’': "'", '‘': "'", '“': '"', '”': '"', '–': '-', '—': '-', '…': '.'}.get(base, '?')
        w, *st = GLYPH[base]; S = [p for s in st for p in _path(s)]
        for acc in d[1:]:
            top = 15.6 if base.isupper() else 12
            if acc in ACCENT:
                if base == 'i': S = S[:1]
                S += [[(x + w / 2, y + (top if acc != '\u0327' else 14)) for x, y in p] for p in _path(ACCENT[acc])]
        _G[ch] = (w, S)
    return _G[ch]
U = .727 / 14            # glyph units -> size
def tw(s, size): return sum(5.2 if c == ' ' else _glyph(c)[0] + 2.5 for c in s) * U * size - 2.5 * U * size
def write(s, x, y, size, key=None):
    """Strokes of a line of handwriting; y is the baseline."""
    out = []; u = U * size; key = key or s
    for i, c in enumerate(s):
        if c == ' ': x += 5.2 * u; continue
        w, S = _glyph(c); r = (rnd(key, i, 'r') - .5) * .055; k = 1 + (rnd(key, i, 'k') - .5) * .07; dy = (rnd(key, i, 'y') - .5) * 1.1; sh = .06 + (rnd(key, i, 's') - .5) * .05
        for p in S:
            q = [((a + sh * b) * k, b * k + dy) for a, b in p]; out.append([(x + (a * math.cos(r) - b * math.sin(r)) * u, y - (b * math.cos(r) + a * math.sin(r)) * u) for a, b in q])
        x += (w + 2.5) * u
    return out
def wrap(s, size, w):
    out = []; cur = ''
    for k in s.split():
        n = (cur + ' ' + k).strip()
        if cur and tw(n, size) > w: out.append(cur); cur = k
        else: cur = n
    return out + [cur]
def fit(s, w, lines, big, small=MIN, few=True):
    """Largest size at which s fits w in the given number of lines, without a single short word left alone."""
    for n in range(1, lines if few else 1):                 # fewer lines are better if the writing stays large
        if max(small, big * .74) < big and min(len(s.split()), lines) > n:
            try: return fit(s, w, n, big, max(small, int(big * .74)))
            except ValueError: pass
    size = big
    while size >= small:
        L = wrap(s, size, w)
        if len(L) <= lines and max(tw(l, size) for l in L) <= w:
            if len(L) > 1:       # balance the lines
                lo = w
                while lo > w * .4 and len(wrap(s, size, lo - 12)) == len(L) and max(tw(l, size) for l in wrap(s, size, lo - 12)) <= lo - 12: lo -= 12
                L = wrap(s, size, lo)
            return size, L
        size -= 2
    raise ValueError(f'field_notebook: text too long for its place, shorten it: {s!r}')

def fitrow(s, w, step, big):
    """One line if it can be large enough, else two lines that stay inside a row of this height."""
    try:
        z, L = fit(s, w, 1, max(MIN, min(big, step * .62)))
        if z >= 46: return z, L
    except ValueError: z = None
    if step * .42 >= MIN:
        try: return fit(s, w, 2, min(big, step * .42), few=False)
        except ValueError: pass
    if z: return z, L
    return fit(s, w, 3 if step * .285 >= MIN else 1, max(MIN, min(big, step * .285)), few=False)

# ---------------------------------------------------------------- hand-made lines
def wob(pts, key, amp=1.7, over=0):
    """Resample a polyline and push it off course the way a hand does: slow drift, no jitter."""
    L = [math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]; tot = sum(L)
    if tot < 1: return pts
    n = max(3, int(tot / 13)); f1, f2, a, b, c, d = (rnd(key, j) for j in range(6)); out = []; k = 0; acc = 0
    amp = min(amp, tot / 40 + .5); keep = [0]
    for l in L: keep.append(keep[-1] + l)
    ds = sorted(set([tot * j / n for j in range(n + 1)] + keep))
    for s in ds:
        while k < len(L) - 1 and s > keep[k + 1] + 1e-6: k += 1
        q = (s - keep[k]) / L[k] if L[k] else 0; x = lerp(pts[k][0], pts[k + 1][0], q); y = lerp(pts[k][1], pts[k + 1][1], q)
        w1, w2 = s / (95 + 60 * f1), s / (38 + 25 * f2)
        out.append((x + amp * (math.sin(w1 * 6.28 + a * 6) * .75 + math.sin(w2 * 6.28 + b * 6) * .3), y + amp * (math.sin(w1 * 6.28 + c * 6) * .75 + math.sin(w2 * 6.28 + d * 6) * .3)))
    if over and len(out) > 2:
        (x0, y0), (x, y) = out[-2], out[-1]; m = math.dist(out[-2], out[-1]) or 1; out.append((x + (x - x0) / m * over, y + (y - y0) / m * over))
    return out
def ell(cx, cy, rx, ry, a0=0, a1=360, n=30): return [(cx + rx * math.cos(math.radians(lerp(a0, a1, i / n))), cy + ry * math.sin(math.radians(lerp(a0, a1, i / n)))) for i in range(n + 1)]
def box(x, y, w, h): return [(x, y), (x + w, y), (x + w, y + h), (x, y + h), (x, y)]
def bez(p0, p1, p2, n=26): return [tuple((1 - q) ** 2 * p0[d] + 2 * (1 - q) * q * p1[d] + q * q * p2[d] for d in (0, 1)) for q in (i / n for i in range(n + 1))]

# sketches in a unit square centred on 0,0. 'w' = flat colour behind, 'l' = main line, 'f' = fine line, 'a' = accent line, 'v' = place of the value (x, y, width, size)
def _sk(name, val):
    W, L, F, A, V = [], [], [], [], None
    if name == 'screen':
        W = [box(-.46, -.36, .92, .58)]; L = [box(-.5, -.4, 1, .64), [(-.06, .24), (-.09, .4)], [(.06, .24), (.09, .4)], [(-.22, .41), (.22, .41)]]; F = [[(-.5, -.27), (.5, -.27)], ell(-.43, -.335, .018, .018, n=8), ell(-.36, -.335, .018, .018, n=8)]
        if val: V = (0, .1, .8, .34)
        else: F += [box(-.42, -.2, .2, .36), [(-.12, -.14), (.4, -.14)], [(-.12, -.02), (.32, -.02)], [(-.12, .1), (.38, .1)]]
    elif name == 'dashboard':
        W = [box(-.46, -.36, .92, .58)]; L = [box(-.5, -.4, 1, .64), [(-.06, .24), (-.09, .4)], [(.06, .24), (.09, .4)], [(-.22, .41), (.22, .41)]]
        F = [ell(.28, -.2, .11, .11, n=16), [(.28, -.2), (.28, -.31)], [(.28, -.2), (.37, -.14)], [(-.4, .14), (.4, .14)]]; A = [box(-.38 + i * .13, .14 - h, .08, h) for i, h in enumerate((.12, .2, .16))] + [[(.08, .1), (.18, .02), (.28, .06), (.4, -.04)]]
        if val: V = (-.16, -.12, .5, .25)
    elif name == 'grid':
        W = [box(-.46, -.4, .92, .16)]; L = [box(-.48, -.4, .96, .74)]; F = [[(-.48, y), (.48, y)] for y in (-.23, -.05, .14)] + ([[(x, -.4), (x, .34)] for x in (-.16, .16)] if not val else [])
        if val: F = [[(-.48, -.23), (.48, -.23)], [(-.16, -.4), (-.16, -.23)], [(.16, -.4), (.16, -.23)]]; V = (0, .2, .8, .34)
    elif name in ('phone', 'tablet'):
        a, b = (.27, .48) if name == 'phone' else (.38, .48); W = [box(-a + .04, -b + .08, 2 * a - .08, 2 * b - .2)]; L = [box(-a, -b, 2 * a, 2 * b)]; F = [ell(0, b - .055, .025, .025, n=10), [(-.06, -b + .04), (.06, -b + .04)]]
        A = [box(-a + .1, -.28 + i * .2, .09, .09) for i in range(3)]; F += [[(-a + .26, -.23 + i * .2), (a - .08, -.23 + i * .2)] for i in range(3)]
        if val: A = []; F = F[:2]; V = (0, .06, 2 * a - .12, .26)
    elif name in ('doc', 'report'):
        W = [[(-.32, -.44), (.14, -.44), (.34, -.24), (.34, .46), (-.32, .46), (-.32, -.44)]]; L = [[(-.36, -.48), (.12, -.48), (.34, -.26), (.34, .46), (-.36, .46), (-.36, -.48)], [(.12, -.48), (.12, -.26), (.34, -.26)]]
        F = [[(-.24, -.3), (.02, -.3)], [(-.24, -.16), (.2, -.16)]]; A = [[(-.24, .3), (-.1, .14), (.04, .2), (.22, .0)], [(-.24, .36), (.24, .36)]] if name == 'report' else []
        F += [] if name == 'report' or val else [[(-.24, y), (.22, y)] for y in (-.02, .12, .26)]
        if val: A = []; V = (-.01, .22, .56, .28)
    elif name == 'calendar':
        W = [box(-.42, -.36, .86, .19)]; L = [box(-.44, -.38, .88, .82), [(-.22, -.46), (-.22, -.3)], [(.22, -.46), (.22, -.3)], [(-.44, -.17), (.44, -.17)]]
        F = [] if val else [box(-.34 + i * .19, -.09 + j * .17, .1, .09) for j in range(3) for i in range(4)]
        if val: V = (0, .3, .74, .32)
    elif name == 'filter':
        W = [[(-.44, -.38), (.44, -.38), (.09, .04), (.09, .28), (-.09, .4), (-.09, .04), (-.44, -.38)]]; L = [[(-.46, -.4), (.46, -.4), (.1, .04), (.1, .3), (-.1, .42), (-.1, .04), (-.46, -.4)]]; F = [[(-.34, -.28), (.34, -.28)], [(-.24, -.16), (.24, -.16)]]; A = [ell(.0, .5, .025, .03, n=8), ell(.26, .12, .035, .035, n=8), ell(.36, .24, .035, .035, n=8)]
    elif name == 'person':
        W = [ell(.02, -.24, .19, .2), [(-.36, .46), (-.3, .14), (0, .04), (.3, .14), (.36, .46), (-.36, .46)]]; L = [ell(0, -.26, .19, .21, -80, 285), [(-.38, .46), (-.33, .16), (-.14, .04), (0, .1), (.14, .04), (.33, .16), (.38, .46)]]; F = [[(-.07, .1), (0, .24), (.07, .1)], [(-.38, .46), (.38, .46)]]
    elif name == 'team':
        for dx, s in ((-.3, .7), (.3, .7), (0, 1)):
            w, l, *_ = _sk('person', None); W += [[(x * s * .8 + dx, y * s * .8 + .05) for x, y in p] for p in w]; L += [[(x * s * .8 + dx, y * s * .8 + .05) for x, y in p] for p in l]
    elif name == 'pump':
        W = [ell(-.06, .06, .27, .27)]; L = [ell(-.08, .04, .28, .28, -60, 305), [(-.08, -.24), (.24, -.24), (.24, -.44)], [(.18, .1), (.18, -.1), (.36, -.1), (.36, -.44)], [(-.5, -.02), (-.35, -.02)], [(-.5, .12), (-.35, .12)], [(-.32, .44), (-.22, .28)], [(.16, .44), (.06, .28)], [(-.42, .45), (.3, .45)]]
        F = [ell(-.08, .04, .07, .07, n=14), [(.16, -.45), (.44, -.45)], [(-.5, -.1), (-.5, .2)]]; A = [bez((-.02, .0), (.1, -.06), (.12, .06)), bez((-.12, .1), (-.12, .22), (-.0, .22)), bez((-.14, .0), (-.24, -.06), (-.18, -.14))]
    elif name == 'building':
        W = [box(-.3, -.46, .4, .92)]; L = [box(-.34, -.48, .42, .94), [(.08, -.14), (.4, -.14), (.4, .46)], [(-.46, .46), (.48, .46)]]; F = [box(-.26 + i * .17, -.38 + j * .19, .09, .1) for i in range(2) for j in range(4)] + [box(.18, .0, .12, .09), box(.18, .2, .12, .09)]
    elif name in ('db', 'server'):
        if name == 'db': W = [box(-.32, -.32, .66, .66)]; L = [ell(0, -.34, .34, .11), [(-.34, -.34), (-.34, .36)], [(.34, -.34), (.34, .36)], ell(0, .36, .34, .11, 180, 0, 16)]; F = [ell(0, -.1, .34, .11, 180, 0, 16), ell(0, .13, .34, .11, 180, 0, 16)]
        else: W = [box(-.4, -.4, .84, .24)]; L = [box(-.44, -.44 + i * .3, .88, .25) for i in range(3)]; F = [[(-.34, -.315 + i * .3), (.08, -.315 + i * .3)] for i in range(3)]; A = [ell(.3, -.315 + i * .3, .03, .03, n=8) for i in range(3)]
    elif name == 'gear':
        P = [((.47 if (i // 2) % 2 else .35) * math.cos((i + .3 * (i % 2)) * math.pi / 16), (.47 if (i // 2) % 2 else .35) * math.sin((i + .3 * (i % 2)) * math.pi / 16)) for i in range(33)]; W = [P]; L = [P, ell(0, 0, .14, .14)]
    elif name == 'clock': W = [ell(.02, .02, .4, .4)]; L = [ell(0, 0, .44, .44, -90, 275)]; F = [[(.36 * math.cos(a), .36 * math.sin(a)), (.41 * math.cos(a), .41 * math.sin(a))] for a in (i * math.pi / 6 for i in range(12))]; A = [[(0, 0), (0, -.29)], [(0, 0), (.2, .11)]]
    elif name == 'mail': W = [box(-.44, -.28, .9, .6)]; L = [box(-.48, -.32, .96, .64), [(-.48, -.32), (0, .08), (.48, -.32)]]; F = [[(-.48, .32), (-.14, -.02)], [(.48, .32), (.14, -.02)]]
    elif name == 'bell': P = [(-.36, .26), (-.28, .14), (-.26, -.12), (-.16, -.32), (0, -.38), (.16, -.32), (.26, -.12), (.28, .14), (.36, .26), (-.36, .26)]; W = [P]; L = [P, ell(0, .3, .09, .09, 0, 180, 10), [(0, -.38), (0, -.46)]]; A = [bez((-.44, -.1), (-.46, -.28), (-.34, -.4)), bez((.44, -.1), (.46, -.28), (.34, -.4))]
    elif name == 'lock': W = [box(-.3, -.02, .62, .46)]; L = [box(-.33, -.05, .66, .5), [(-.2, -.05)] + ell(0, -.2, .2, .22, 180, 360, 16) + [(.2, -.05)]]; A = [ell(0, .15, .05, .05, n=10), [(0, .2), (0, .32)]]
    elif name == 'cloud': P = ell(-.24, .08, .2, .2, 90, 250, 10) + ell(-.02, -.1, .24, .24, 200, 330, 12) + ell(.28, .08, .19, .19, 280, 450, 10); P.append(P[0]); W = [P]; L = [P]
    elif name in ('sensor', 'chiller'):
        if name == 'sensor': W = [box(-.2, -.02, .42, .42)]; L = [box(-.22, -.04, .44, .46)]; F = [[(-.12, .3), (.12, .3)]]; A = [ell(0, .12, .06, .06, n=12)] + [ell(0, -.08, r, r, 215, 325, 12) for r in (.18, .3, .42)]
        else: W = [box(-.44, -.3, .9, .64)]; L = [box(-.48, -.34, .96, .68), ell(-.22, 0, .19, .19), ell(.24, 0, .19, .19), [(-.38, .34), (-.38, .44)], [(.38, .34), (.38, .44)]]; A = [bez((x, 0), (x + .1 * math.cos(q), .1 * math.sin(q)), (x + .15 * math.cos(q + .8), .15 * math.sin(q + .8)), 8) for x in (-.22, .24) for q in (0, 2.1, 4.2)]
    elif name == 'wrench': P = [(-.42, .32), (.1, -.14), (.08, -.3), (.22, -.44), (.36, -.44), (.26, -.32), (.32, -.22), (.44, -.32), (.44, -.16), (.3, -.03), (.18, -.04), (-.32, .43), (-.42, .32)]; W = [P]; L = [P]; F = [ell(-.32, .33, .03, .03, n=8)]
    elif name == 'truck': W = [box(-.46, -.26, .56, .42)]; L = [box(-.48, -.28, .6, .46), [(.12, -.12), (.32, -.12), (.46, .04), (.46, .18), (.12, .18)], ell(-.28, .22, .1, .1), ell(.28, .22, .1, .1)]; F = [[(.2, -.05), (.3, -.05), (.37, .04), (.2, .04), (.2, -.05)]]
    elif name == 'folder': W = [box(-.42, -.2, .86, .56)]; L = [[(-.46, .38), (-.46, -.34), (-.14, -.34), (-.06, -.22), (.46, -.22), (.46, .38), (-.46, .38)]]; F = [[(-.46, -.1), (.46, -.1)]]
    elif name == 'pin': P = [(0, .46)] + ell(0, -.14, .28, .3, 150, 390, 20) + [(0, .46)]; W = [P]; L = [P]; A = [ell(0, -.16, .1, .1, n=14)]
    elif name == 'warning': P = [(0, -.42), (.46, .4), (-.46, .4), (0, -.42)]; W = [P]; L = [P]; A = [[(0, -.14), (0, .14)], [(0, .25), (0, .28)]]
    elif name == 'tag': P = [(-.46, 0), (-.28, -.24), (.46, -.24), (.46, .24), (-.28, .24), (-.46, 0)]; W = [P]; L = [P]; F = [ell(-.32, 0, .035, .035, n=8)]; V = (.08, .13, .66, .32) if val else None
    elif name in ('falling', 'rising'):
        W = [box(-.4, -.4, .84, .8)]; L = [[(-.44, -.44), (-.44, .42), (.48, .42)]]; q = [(-.38, -.3), (-.2, -.27), (-.06, -.04), (.1, -.0), (.2, .2), (.4, .3)]
        A = [q if name == 'falling' else [(x, -y + .02) for x, y in q]]; e = A[0][-1]; s = -1 if name == 'falling' else 1; A += [[(e[0] - .13, e[1] + s * .01 - .02 * -s), e, (e[0] - .05, e[1] + s * .12)]]; F = [[(-.48, -.2), (-.4, -.2)], [(-.48, .05), (-.4, .05)]]
    elif name == 'search': W = [ell(-.08, -.08, .3, .3)]; L = [ell(-.1, -.1, .32, .32, 40, 405), [(.13, .13), (.44, .44)], [(.17, .1), (.47, .4)]]; F = [ell(-.1, -.1, .22, .22, 190, 250, 8)]
    elif name == 'key': W = [ell(-.26, 0, .18, .18)]; L = [ell(-.28, 0, .19, .19), [(-.09, -.04), (.46, -.04), (.46, .16), (.36, .16), (.36, .05), (.28, .05), (.28, .13), (.18, .13), (.18, .04), (-.09, .04)]]; F = [ell(-.32, 0, .06, .06, n=10)]
    else: raise KeyError(name)
    return W, L, F, A, V
SKETCHES = ('screen', 'dashboard', 'grid', 'phone', 'tablet', 'doc', 'report', 'calendar', 'filter', 'person', 'team', 'pump', 'building', 'db', 'server', 'gear', 'clock', 'mail', 'bell', 'lock', 'cloud', 'sensor', 'chiller', 'wrench', 'truck', 'folder', 'pin', 'warning', 'tag', 'falling', 'rising', 'search', 'key')
VALUES = ('screen', 'dashboard', 'grid', 'phone', 'tablet', 'doc', 'report', 'calendar', 'tag')
MARKS = ('tick', 'cross', 'question')

def look(st):
    """Desk, paper and pens for each ground, all from the style."""
    T = core.THEMES[st['theme']]; g = st['ground']; m, d, s = T['main'], T['deep'], T['soft']
    c = dict(paper=dict(desk=mix(m, s, .55), page='#FCFAF4', ink=d, rule=mix('#FCFAF4', d, .2), cover=m),
             tint=dict(desk=mix(d, m, .55), page=mix(s, '#FFFFFF', .45), ink=d, rule=mix(s, m, .35), cover=mix(m, d, .55)),
             solid=dict(desk=m, page='#FFFFFF', ink=d, rule=mix('#FFFFFF', m, .3), cover=d),
             night=dict(desk=mix(d, '#000000', .5), page=mix(mix(d, '#000000', .25), m, .22), ink='#F4F7FB', rule=mix(d, m, .55), cover=m),
             blueprint=dict(desk=mix(d, m, .12), page=mix(d, m, .52), ink='#F2F7FF', rule=mix(mix(d, m, .55), '#FFFFFF', .2), cover=mix(m, '#FFFFFF', .25)))[g]
    dark = g in ('night', 'blueprint'); c['dark'] = dark
    c['pen2'] = mix(m, '#FFFFFF', .62) if dark else m                                 # second pen: section colour
    c['red'] = st['warn'] if g != 'solid' else '#D9480F'; c['good'] = c['pen2'] if dark else m
    c['pencil'] = mix(c['page'], c['ink'], .62)
    c['wash'] = mix(d, m, 1.0) if g == 'blueprint' else mix(d, m, .75) if dark else mix(s, m, .28)
    if g == 'blueprint': c['wash'] = mix(m, '#000000', .45)
    c['mark'] = mix(T['pop'], '#000000', .5) if dark else mix(T['pop'], '#FFFFFF', .42)
    c['note'] = mix(T['pop'], '#FFFFFF', .5); c['note_ink'] = d; c['pop'] = T['pop']; c['main'] = m; c['deep'] = d; c['soft'] = s
    return c

# ---------------------------------------------------------------- things that happen on paper
class Op:
    """A run of strokes drawn by one tool between t0 and t1. strokes = [(points, colour, width, alpha)]"""
    def __init__(o, strokes, dur, tool='pen', text=None, size=0, sweep=None):
        o.s = strokes; o.dur = dur; o.tool = tool; o.text = text; o.size = size; o.sweep = sweep; o.t0 = o.t1 = 0
        o.len = [sum(math.dist(p[i], p[i + 1]) for i in range(len(p) - 1)) + 6 for p, *_ in strokes]; o.tot = sum(o.len)
        P = [q for p, *_ in strokes for q in p]; o.bb = (min(p[0] for p in P), min(p[1] for p in P), max(p[0] for p in P), max(p[1] for p in P))
    def draw(o, c, p, dark):
        left = o.tot * p; c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
        if o.tool == 'wash':                      # a flat colour patch swept in from the left
            c.save(); x0, y0, x1, y1 = o.bb; c.rectangle(x0 - 9, y0 - 9, (x1 - x0 + 18) * p, y1 - y0 + 18); c.clip(); c.set_operator(cairo.OPERATOR_SCREEN if dark else cairo.OPERATOR_MULTIPLY)
            for pts, col, lw, a in o.s:
                c.move_to(*pts[0]); [c.line_to(*q) for q in pts[1:]]; c.close_path(); c.set_source_rgba(*hx(col, a)); c.fill()
            c.restore(); return
        if o.tool == 'marker': c.save(); c.set_line_cap(cairo.LINE_CAP_BUTT); c.set_operator(cairo.OPERATOR_SCREEN if dark else cairo.OPERATOR_MULTIPLY)
        last = None
        for (pts, col, lw, a), l in zip(o.s, o.len):
            if left <= 0: break
            q = pts if left >= l else core.along(pts, left / l); left -= l
            if last != (col, lw, a):
                if last: c.stroke()
                c.set_source_rgba(*hx(col, a)); c.set_line_width(lw); last = (col, lw, a)
            c.move_to(*q[0]); [c.line_to(*k) for k in q[1:]]
        if last: c.stroke()
        if o.tool == 'marker': c.restore()
    def tip(o, p):
        if o.tool == 'wash': return lerp(o.bb[0], o.bb[2], p), lerp(o.bb[1], o.bb[3], .5 + .3 * math.sin(p * 14))
        left = o.tot * p
        for (pts, *_), l in zip(o.s, o.len):
            if left <= l: return core.point_at(pts, left / l)
            left -= l
        return o.s[-1][0][-1]

class Film:
    def __init__(f, story, st, size):
        f.S, f.st, f.C = story, st, look(st); f.total = story.get('total') or story['beats'][-1].get('t1') or 10.0; f.W, f.H = size; f.cache = {}
        f.spreads = []; f.reg = {}; f.stick = []; f.groups = []; f.turns = []; f.seed = str(story.get('id', '')) + str(story.get('title', ''))
        f.words = [(core.re.sub(r'[^a-z0-9 ]', '', x[0].lower().replace('-', ' ')), x[1]) for x in story.get('words', [])]
        f.check(); f.plan(); f.schedule(); f.cameras()

    # ------------------------------------------------ reading the story
    def bad(f, i, msg): raise ValueError(f"field_notebook beat {i} ({f.S['beats'][i].get('kind')}): {msg}")
    def txt(f, i, s, words=7, chars=48, name='text'):
        s = s.get('text') if isinstance(s, dict) else s
        if not isinstance(s, str) or not s.strip(): f.bad(i, f'{name} is missing')
        s = core.house(s.strip())
        if len(s.split()) > words or len(s) > chars: f.bad(i, f'{name} is longer than {words} words / {chars} characters: {s!r}')
        return s
    def check(f):
        for i, b in enumerate(f.S['beats']):
            k = b.get('kind')
            if k not in KINDS: f.bad(i, f'unknown kind, use one of {", ".join(KINDS)}')
            def dr(d):
                if d.get('draw') not in SKETCHES: f.bad(i, f"draw must be one of {', '.join(SKETCHES)}, not {d.get('draw')!r}")
                if d.get('mark') and d['mark'] not in MARKS: f.bad(i, 'mark must be tick, cross or question')
                if d.get('value') is not None and (d['draw'] not in VALUES or len(str(d['value'])) > 6): f.bad(i, f"value needs one of {', '.join(VALUES)} and at most 6 characters")
            if k == 'page': f.txt(i, b.get('title'), 7, 34, 'title')
            elif k == 'sketch':
                it = b.get('items') or []
                if not 1 <= len(it) <= 6: f.bad(i, 'needs 1 to 6 items')
                for d in it: dr(d); f.txt(i, d.get('label'), 7, 44, 'label')
            elif k == 'note':
                if not 1 <= len(b.get('lines') or []) <= 5: f.bad(i, 'needs 1 to 5 lines')
                [f.txt(i, l) for l in b['lines']]; b.get('draw') and dr(b)
            elif k == 'compare':
                for s in ('left', 'right'):
                    d = b.get(s) or f.bad(i, f'{s} is missing'); dr(d); f.txt(i, d.get('title'), 4, 24, 'title')
                    if len(d.get('points') or []) > 3: f.bad(i, 'at most 3 points a side')
                    [f.txt(i, p, 6, 26, 'point') for p in d.get('points') or []]
            elif k == 'checklist':
                if not b.get('tick'):
                    if not 2 <= len(b.get('items') or []) <= 7: f.bad(i, 'needs 2 to 7 items')
                    [f.txt(i, p) for p in b['items']]
            elif k == 'sticky': b.get('move') or f.txt(i, b.get('text'), 8, 48); b.get('draw') and dr(b)
            elif k == 'highlight': b.get('of') or f.txt(i, b.get('text'), 6, 40)
            elif k == 'correct':
                if b.get('of'): f.txt(i, b.get('to'), name='to')
                else: f.txt(i, b.get('wrong'), name='wrong'); f.txt(i, b.get('right'), name='right')
            elif k == 'arrow': [b.get(s) or f.bad(i, f'{s} is missing') for s in ('from', 'to')]; b.get('label') and f.txt(i, b['label'], 4, 26, 'label')
    def cue(f, b, on, i, n):
        """Seconds at which item i of n is spoken: its own 'on' words, else spread over the beat."""
        t0, t1 = b['t0'], b['t1']
        if on and f.words:
            q = core.re.sub(r'[^a-z0-9 ]', '', on.lower().replace('-', ' ')).split(); W = [(w, t) for x, t in f.words for w in x.split() if t >= t0 - .05]
            for j in range(len(W) - len(q) + 1):
                if W[j][1] > t1 + .05: break
                if all(W[j + m][0] == q[m] for m in range(len(q))): return W[j][1]
            raise ValueError(f"field_notebook: the words {on!r} are not spoken inside the beat {b.get('on')!r}")
        return t0 + (t1 - t0) * .78 * i / max(n, 1)

    # ------------------------------------------------ where everything goes
    def need(f, b, i):
        """Smallest height that the block of this beat needs on one page (0 = it is drawn onto something already there)."""
        k = b['kind']
        if k == 'sketch': n = len(b['items']); return {1: 350, 2: 520 if b.get('flow') else 440, 3: 760 if b.get('flow') else 616, 4: 2000 if b.get('flow') else 720}.get(n, 2000)
        if k == 'note': return max(340 if b.get('draw') else 0, 40 + sum((152 if b.get('draw') else 100) + (76 if f.fixed(l) else 0) for l in b['lines']))
        if k == 'checklist': n = sum(104 + (76 if f.fixed(l) else 0) for l in b.get('items') or []); return 0 if b.get('tick') else 40 + n if n < 700 else 2000
        if k == 'sticky': return 250
        if k == 'compare': return 2000
        if k == 'highlight': return 0 if b.get('of') else 230
        if k == 'correct': return 0 if b.get('of') else 230
        return 0
    def fixed(f, l):
        """Will this line be corrected later? Then leave room under it."""
        s, d = (l, {}) if isinstance(l, str) else (l.get('text') or l.get('label'), l)
        return any(b['kind'] == 'correct' and b.get('of') and (b['of'] == d.get('id') or b['of'].lower() == s.lower()) for b in f.S['beats'])
    def names(f, b):
        """Everything a later beat may call this beat's words by."""
        if not b: return set()
        P = [b, *(b.get('items') or []), *(b.get('lines') or []), *[x for s in ('left', 'right') if isinstance(b.get(s), dict) for x in [b[s], *(b[s].get('points') or [])]]]; out = set()
        for d in P:
            if isinstance(d, str): d = {'text': d}
            out |= {core.house(str(d[k])).strip().lower() if k != 'id' else str(d[k]).lower() for k in ('id', 'text', 'label', 'title', 'to', 'wrong') if isinstance(d.get(k), str)} if b['kind'] != 'arrow' else set()
        return out | ({str(b['right']).lower()} if isinstance(b.get('right'), str) else set())
    def both(f, name):
        """id and text of the same words."""
        for b in f.S['beats']:
            for d in [b, *(b.get('items') or []), *(b.get('lines') or []), *[x for s in ('left', 'right') if isinstance(b.get(s), dict) for x in [b[s], *(b[s].get('points') or [])]]]:
                if isinstance(d, dict):
                    v = [str(d[k]).lower() for k in ('id', 'text', 'label', 'title', 'to') if d.get(k)]
                    if name in v and b['kind'] != 'arrow': return v
        return [name]
    def find(f, name, sp):
        r = f.reg.get(str(name).lower()); return r if r and r['sp'] == sp else None
    def add(f, name, rid, r):
        for k in (name, rid):
            if k: f.reg[str(k).lower()] = r
    def plan(f):
        B = f.S['beats']; runs = []                  # a run = one titled part: [page beat or None, [(index, beat)]]
        for i, b in enumerate(B):
            if b['kind'] == 'page' or not runs: runs.append([b if b['kind'] == 'page' else None, []])
            if b['kind'] != 'page': runs[-1][1].append((i, b))
        for ri, (pg, bs) in enumerate(runs):
            rows = []                                 # stickies share a row in twos; drawn-on beats stay with the row before them
            for i, b in bs:
                h = f.need(b, i)
                if h == 0: rows.append(dict(h=0, bs=[], on=[(i, b)])); continue
                if b['kind'] == 'sticky' and rows and rows[-1]['bs'] and rows[-1]['bs'][-1][1]['kind'] == 'sticky' and len(rows[-1]['bs']) < 2: rows[-1]['bs'].append((i, b)); continue
                rows.append(dict(h=h, bs=[(i, b)], on=[]))
            if not rows: rows = [dict(h=0, bs=[], on=[])]
            sheets = []; cap = Y1 - Y0; hs = lambda q: sum(x['h'] + 26 for x in q) - 26 if q else 0
            isst = lambda r: bool(r['bs']) and r['bs'][0][1]['kind'] == 'sticky'
            def share(al, top):
                """Best way to put these rows on two pages: reading order is kept, only sticky notes may go to either side."""
                best = None; st = [j for j, r in enumerate(al) if isst(r) and j]; rest = [j for j in range(len(al)) if j not in st]
                for k in range(1, len(rest) + 1):
                    for m in range(2 ** len(st)):
                        L = [j for j in range(len(al)) if j in rest[:k] or (j in st and m >> st.index(j) & 1)]; R = [j for j in range(len(al)) if j not in L]; a_, b_ = hs([al[j] for j in L]) + top, hs([al[j] for j in R])
                        if a_ > cap or b_ > cap: continue
                        c = abs(a_ - b_) + 60 * sum(1 for j in st if j in L and j - 1 in R)
                        if best is None or c < best[0]: best = (c, [al[j] for j in L], [al[j] for j in R])
                return best
            for r in rows:                             # as many rows on a spread as fit, then a new one
                top = 128 if pg and len(sheets) == 1 else 0
                if r['on']:                            # drawn onto words of this spread; words from an older spread are noted again first
                    b = r['on'][0][1]; T = [str(x).lower() for x in ([b['from'], b['to']] if b['kind'] == 'arrow' else b['tick'] if b['kind'] == 'checklist' else [b['of']])]; here = sheets[-1]['names'] if sheets else f.names(pg)
                    miss = [x for x in T if x not in here]
                    if not miss and sheets: sheets[-1]['L'][-1]['on'] += r['on']; sheets[-1]['names'] |= f.names(b); continue
                    r['h'] = 250 if b['kind'] != 'checklist' else 40 + 90 * len(miss)
                    r['names'] = set(T) | {str(q).lower() for m in miss for q in f.both(m)}
                nm = r.get('names', set()).union(*[f.names(b) for _, b in r['bs'] + r['on']])
                if r['h'] >= 2000:
                    if len(sheets) or not pg: sheets.append(dict(L=[r], R=[], wide=True, names=nm))
                    else: sheets.append(dict(L=[r], R=[], wide=True, names=nm | f.names(pg)))
                    continue
                if sheets and not sheets[-1]['wide'] and len(sheets[-1]['L']) < 6 and share(sheets[-1]['L'] + [r], top): sheets[-1]['L'].append(r); sheets[-1]['names'] |= nm
                else: sheets.append(dict(L=[r], R=[], wide=False, names=nm | (f.names(pg) if not sheets else set())))
            for si, s in enumerate(sheets):
                title = pg if si == 0 else None; top = 128 if title else 0
                if not s['wide']: _, s['L'], s['R'] = share(s['L'], top) or (0, s['L'], [])
                n = len(f.spreads); first = (s['L'] + s['R'])[0]; fb = title or (first['bs'] or first['on'] or [(0, B[0])])[0][1]
                f.spreads.append(dict(t=fb['t0'], ops=[], boxes=[], paper=(ri + int(rnd(f.seed, 'paper') * 3)) % 3, tone=ri % 3 == 2))
                solo = not s['wide'] and not s['R'] and len(s['L']) == 1
                small = solo and first['bs'] and (len(first['bs'][0][1].get('items') or []) < 2) and first['bs'][0][1]['kind'] != 'sticky'
                f.later = []
                if title: f.title(n, title, big=bool(small))
                if s['wide']: f.block(n, first, [(-X1, Y0 + top, X1 - X0, cap - top), (X0, Y0 + top, X1 - X0, cap - top)])
                elif solo and first['bs'] and first['bs'][0][1]['kind'] in ('sketch', 'checklist') and not small: f.block(n, first, [(-X1, Y0 + top, X1 - X0, cap - top), (X0, Y0 + top, X1 - X0, cap - top)])
                elif small and title: f.block(n, first, [(X0, Y0, X1 - X0, cap)])
                else:
                    for side, tp in (('L', top), ('R', 0)):
                        R = s[side]
                        if not R: continue
                        spare = (cap - tp - sum(x['h'] for x in R) - 26 * (len(R) - 1)); y = Y0 + tp; wt = [x['h'] or 1 for x in R]
                        for r, k in zip(R, wt):
                            h = r['h'] + spare * k / sum(wt); f.block(n, r, [(-X1 if side == 'L' else X0, y, X1 - X0, h)]); y += h + 26
                for i, b, bx in sorted(f.later, key=lambda q: q[0]): f.on_top(n, i, b, bx)

    # ------------------------------------------------ making strokes
    def line(f, s, x, y, size, col=None, key=None, lw=None, a=1.0):
        """Op that writes one line of text."""
        lw = lw or size * .082; return Op([(p, col or f.C['ink'], lw, a) for p in write(s, x, y, size, (f.seed, key or s, round(x), round(y)))], .12 + .036 * len(s), text=s, size=size)
    def sketch(f, d, cx, cy, s, key):
        """Colour patch, lines, details, value and mark of one sketch."""
        C = f.C; val = d.get('value'); W, L, F, A, V = _sk(d['draw'], val); put = lambda p: [(cx + x * s, cy + y * s) for x, y in p]; lw = max(5, s * .021); off = s * .022; K = (f.seed, key)
        ops = [Op([(wob([(x + off, y + off) for x, y in put(p)], (K, 'w', i), 3), C['wash'], 0, 1.0) for i, p in enumerate(W)], .22, 'wash')]
        st = [(wob(put(p), (K, 'l', i), 1.0 if d['draw'] == 'gear' else 1.9, 5), C['ink'], lw, 1) for i, p in enumerate(L)] + [(wob(put(p), (K, 'f', i), 1.2), C['ink'], lw * .55, .85) for i, p in enumerate(F)]
        st += [(wob([(x + 1.5, y - 1.2) for x, y in put(p)], (K, 'l2', i), 2.6), C['ink'], lw * .35, .5) for i, p in enumerate(L)]
        ops.append(Op(st, clamp(sum(len(p[0]) for p in st) * 13 / 2600, .45, .95)))
        if A: ops.append(Op([(wob(put(p), (K, 'a', i), 1.2), C['red'] if d['draw'] in ('falling', 'warning') else C['pen2'], lw * 1.15, 1) for i, p in enumerate(A)], .3))
        if V:
            v = core.house(str(val)); z = min(V[3] * s, V[2] * s / tw(v, 1)); ops.append(f.line(v, cx + V[0] * s - tw(v, z) / 2, cy + V[1] * s, z, C['pen2'] if not C['dark'] else C['ink'], lw=z * .1))
        if d.get('mark') and not d.get('mark_on'): ops += f.mark(d['mark'], *f.corner(L, cx, cy, s), s * .27, K)
        return ops
    def corner(f, L, cx, cy, s): P = [q for p in L for q in p]; return cx + s * min(.44, max(q[0] for q in P) - .04), cy + s * max(-.38, min(q[1] for q in P) + .04)
    def mark(f, m, x, y, s, key):
        C = f.C; lw = s * .13
        if m == 'question': return [Op([(p, C['red'], lw, 1) for p in write('?', x - s * .25, y + s * .5, s * 1.35, key)], .25)]
        P = [[(x - s * .45, y + s * .02), (x - s * .12, y + s * .4), (x + s * .5, y - s * .5)]] if m == 'tick' else [[(x - s * .42, y - s * .4), (x + s * .42, y + s * .42)], [(x + s * .44, y - s * .42), (x - s * .4, y + s * .4)]]
        return [Op([(wob(p, (key, m, i), 2.2), C['good'] if m == 'tick' else C['red'], lw, 1) for i, p in enumerate(P)], .25)]
    def words_at(f, s, x, y, w, lines, big, align='l', col=None, key=None):
        """Lines of text with the top at y. Returns (ops, boxes of the lines, bottom)."""
        size, L = fit(s, w, lines, big); ops = []; bx = []
        for i, l in enumerate(L):
            q = tw(l, size); xx = x + (w - q) / 2 if align == 'c' else x + w - q if align == 'r' else x; by = y + size * .8 + i * size * 1.16
            ops.append(f.line(l, xx, by, size, col, (key, i))); bx.append((xx, by - size * .76, q, size * .98, l))
        return ops, bx, y + size * .8 + (len(L) - 1) * size * 1.16 + size * .26
    def group(f, sp, t, ops, bb, beat, **k):
        g = dict(sp=sp, t=t, ops=ops, bb=bb, beat=beat, **k); f.groups.append(g); f.spreads[sp]['boxes'].append((t, bb)); return g
    def title(f, sp, b, big=False):
        s = f.txt(0, b['title'], 7, 34, 'title'); C = f.C
        if big: ops, bx, y1 = f.words_at(s, -X1, 300, X1 - X0, 3, 104, col=C['pen2'], key='title')
        else: ops, bx, y1 = f.words_at(s, -X1, Y0 + 4, X1 - X0, 1, 74, col=C['pen2'], key='title')
        for o in ops: o.s = [(p, c, lw * 1.35, a) for p, c, lw, a in o.s]
        w = max(q[2] for q in bx); y = y1 + 6; ops.append(Op([(wob([(-X1 - 6, y), (-X1 + w + 16, y - 5)], (f.seed, s, 'u'), 3), C['pen2'], 5, 1), (wob([(-X1 + w * .1, y + 12), (-X1 + w * .8, y + 8)], (f.seed, s, 'u2'), 3), C['pen2'], 3, 1)], .3))
        f.add(s, b.get('id'), dict(sp=sp, lines=bx, bb=(-X1, bx[0][1], w, y1 - bx[0][1]), room=None)); f.group(sp, b['t0'], ops, (-X1 - 6, bx[0][1], w + 24, y + 16 - bx[0][1]), b, title=True)
    def cells(f, n, boxes, seed, flow=False):
        """One place per item: (x, y, w, h, 'under' | 'side' | 'flip')."""
        out = []; left = n
        for bi, (x, y, w, h) in enumerate(boxes):
            m = math.ceil(left / (len(boxes) - bi)); left -= m
            if m == 0: continue
            if m <= 3 and h >= 200 * m and (m > 1 or h < 400): out += [(x, y + h / m * j, w, h / m, 'flip' if (j + bi + seed) % 2 and not flow else 'side') for j in range(m)]
            elif m <= 3: out += [(x + w / m * j, y, w / m, h, 'under') for j in range(m)]
            else: c = 2 if h > 740 or m == 4 else 3; r = math.ceil(m / c); out += [(x + w / c * (j % c) + (w / c / 2 if j // c == r - 1 and m % c == 1 and c == 2 else 0), y + h / r * (j // c), w / c, h / r, 'under') for j in range(m)]
        return out
    def item(f, sp, b, d, cell, t, key):
        x, y, w, h, how = cell; lab = f.txt(0, d['label'], 7, 44, 'label'); room = (110 if how == 'under' else 76) if f.fixed(d) else 0
        if how == 'under':
            rx = (x + 13, w - 26); nl = 3 if w < 450 else 2; size, L = fit(lab, w - 26, nl, 56 if w > 500 else 46); lh = size * 1.16 * len(L) + 10 + room; s = min(h - lh - 46, w * .74, 470); yy = y + max(0, (h - s - lh - 24) / 2); cx = x + w / 2
            ops = f.sketch(d, cx, yy + s / 2 + 8, s, key); my = yy + s / 2 + 8; tops, bx, y1 = f.words_at(lab, x + 13, yy + s + 26, w - 26, nl, size, 'c', key=key); sb = (cx - s * .56, yy, s * 1.12, s + 12)
        else:
            s = min(h - (92 if b.get('flow') else 36), w * .45); cx = x + s * .56 + 6 if how == 'side' else x + w - s * .56 - 6; rx = (x + s * 1.12 + 44 if how == 'side' else x, w - s * 1.12 - 44); tx = x + s * 1.12 + 44 if how == 'side' else x; tws = w - s * 1.12 - 44
            size, L = fit(lab, tws, 3, 64); th = size * 1.16 * len(L) + room; ops = f.sketch(d, cx, y + h / 2, s, key); my = y + h / 2; tops, bx, y1 = f.words_at(lab, tx, y + h / 2 - th / 2, tws, 3, size, 'l' if how == 'side' else 'r', key=key); sb = (cx - s * .56, y + h / 2 - s / 2 - 6, s * 1.12, s + 12)
        r = dict(sp=sp, lines=bx, sk=sb, bb=union([sb] + [q[:4] for q in bx]), room=(y1, *rx), beat=b); f.add(lab, d.get('id'), r); r['g'] = f.group(sp, t, ops + tops, r['bb'], b, reg=r)
        if d.get('mark_on'): f.group(sp, f.cue(b, d['mark_on'], 0, 1), f.mark(d['mark'], *f.corner(_sk(d['draw'], d.get('value'))[1], cx, my, s), s * .27, key), r['bb'], b)
        return r
    def textrow(f, sp, b, l, x, y, w, size, t, key, pre=None, lines=1):
        s = f.txt(0, l); ops, bx, y1 = f.words_at(s, x, y, w, lines, size, key=key); bb = union([q[:4] for q in bx]); pre = pre or []
        if pre: bb = union([bb, (x - 80, bb[1], 80, bb[3])])
        r = dict(sp=sp, lines=bx, bb=bb, room=(y1, x, w), beat=b); f.add(s, l.get('id') if isinstance(l, dict) else None, r); r['g'] = f.group(sp, t, pre + ops, bb, b, reg=r); return r
    def block(f, sp, row, boxes):
        C = f.C; n = len(row['bs'])
        for j, (i, b) in enumerate(row['bs']):
            k = b['kind']; x, y, w, h = boxes[0]; key = (i, k)
            if n == 2: w = w / 2; x += w * j
            if k == 'sketch':
                it = b['items']; R = [f.item(sp, b, d, c, f.cue(b, d.get('on'), q, len(it)), (key, q)) for q, (d, c) in enumerate(zip(it, f.cells(len(it), boxes, int(rnd(f.seed, i) * 2), b.get('flow'))))]
                if b.get('flow'): [f.arrow(sp, b, R[q], R[q + 1], None, R[q + 1]['g'], (key, q)) for q in range(len(R) - 1)]
            elif k == 'note':
                L = b['lines']; tw_ = w
                if b.get('draw'): s = min(w * .36, h - 30, 330); ops = f.sketch(b, x + w - s * .56, y + h / 2, s, key); f.group(sp, b['t0'], ops, (x + w - s * 1.12, y + h / 2 - s / 2, s * 1.12, s), b); tw_ = w - s * 1.2 - 20
                extra = [76 if f.fixed(l) else 0 for l in L]; step = min((h - 20 - sum(extra)) / len(L), 170); yy = y + max(0, (h - step * len(L) - sum(extra)) / 2)
                for q, l in enumerate(L):
                    z, LL = fitrow(f.txt(i, l), tw_ - 60, step, 76); f.textrow(sp, b, l, x + 56, yy + 8, tw_ - 60, z, f.cue(b, l.get('on') if isinstance(l, dict) else None, q, len(L)), (key, q), [Op([(wob([(x + 4, yy + 8 + z * .52), (x + 34, yy + 6 + z * .5)], (f.seed, key, q)), C['pen2'], 7, 1)], .08)], len(LL)); yy += step + extra[q]
            elif k == 'checklist':
                L = b['items']; per = math.ceil(len(L) / len(boxes)); ex = [76 if f.fixed(l) else 0 for l in L]
                for q, l in enumerate(L):
                    bx, by, bw, bh = boxes[q // per]; p0 = per * (q // per); more = max(sum(ex[p:p + per]) for p in range(0, len(L), per)); step = min((bh - more) / per, 210); yy = by + (bh - step * per - more) / 2 * (.7 if len(boxes) > 1 else 1) + step * (q % per) + sum(ex[p0:q]); z, LL = fitrow(f.txt(i, l), bw - 104, step, 66); th = z * 1.16 * len(LL); ty = yy + (step - th) / 2; s = 56; cy = ty + z * .46
                    sq = Op([(wob(box(bx + 6, cy - s / 2, s, s), (f.seed, key, q), 1.8, 6), C['ink'], 5, 1)], .2); d = l if isinstance(l, dict) else {}
                    r = f.textrow(sp, b, l, bx + 96, ty, bw - 104, z, f.cue(b, d.get('on'), q, len(L)), (key, q), [sq], 2); r['tick'] = (bx + 6 + s * .55, cy - 8, s * 1.15)
                    if b.get('ticked') and not d.get('tick_on'): r['g']['ops'] += f.mark('tick', *r['tick'], (key, q, 't'))
                    elif d.get('tick_on'): f.group(sp, f.cue(b, d['tick_on'], q, len(L)), f.mark('tick', *r['tick'], (key, q, 't')), r['bb'], b)
            elif k == 'sticky': f.sticky(sp, i, b, x, y, w, h, n)
            elif k == 'compare':
                f.group(sp, b['t0'], [Op([(wob([(0, boxes[0][1] + 40), (1, Y1 - 30)], (f.seed, key), 0), C['pencil'], 1, .01)], .01)], (-20, boxes[0][1], 40, 60), b)
                tot = sum(1 + len(b[s].get('points') or []) for s in ('left', 'right')); q = 0
                for s, (bx, by, bw, bh) in zip(('left', 'right'), boxes):
                    d = b[s]; P = d.get('points') or []; tt = f.txt(i, d['title'], 4, 24, 'title'); px_ = [76 if f.fixed(p) else 0 for p in P]; ph = 96 * len(P) + sum(px_); ph = max(96 * len(b[v].get('points') or []) + sum(76 for p in b[v].get('points') or [] if f.fixed(p)) for v in ('left', 'right')); sz = min(bh - ph - 130, 400, bw * .6); yy = by + (bh - ph - 100 - sz - 20) / 2
                    ops, lb, y1 = f.words_at(tt, bx, yy, bw, 1, 70, 'c', C['pen2'], (key, s)); sk = f.sketch(d, bx + bw / 2, yy + 100 + sz / 2, sz, (key, s)); bb = union([lb[0][:4], (bx + bw / 2 - sz * .56, yy + 96, sz * 1.12, sz + 8)])
                    r = dict(sp=sp, lines=lb, sk=(bx + bw / 2 - sz * .56, yy + 96, sz * 1.12, sz + 8), bb=bb, room=None, beat=b); f.add(tt, d.get('id'), r); r['g'] = f.group(sp, f.cue(b, d.get('on'), q, tot), ops + sk, bb, b, reg=r); q += 1
                    tz = min([fit(f.txt(i, p), bw - 180, 1, 58)[0] for p in P] or [58]); wmax = max([tw(f.txt(i, p), tz) for p in P] or [0]); px = bx + (bw - wmax - 60) / 2
                    for m, p in enumerate(P): yp = yy + 116 + sz + 20 + 96 * m + sum(px_[:m]); f.textrow(sp, b, p, px + 60, yp, wmax + 4, tz, f.cue(b, p.get('on') if isinstance(p, dict) else None, q, tot), (key, s, m), [Op([(wob(ell(px + 18, yp + tz * .48, 9, 9, n=12), (f.seed, key, s, m), 1), C['pen2'], 7, 1)], .08)]); q += 1
            elif k == 'highlight':
                s = f.txt(i, b['text'], 6, 40); z, LL = fit(s, w - 40, 2, 104); r = f.textrow(sp, b, s, x + 20, y + (h - z * 1.16 * len(LL)) / 2, w - 40, z, b['t0'], key, lines=2); r['g']['ops'] += f.sweep(r, b.get('words'), key)
            elif k == 'correct':
                r = f.textrow(sp, b, b['wrong'], x + 20, y + h / 2 - 90, w - 40, 72, b['t0'], key); f.strike(sp, b, r, b['right'], b['t0'] + (b['t1'] - b['t0']) * .35, key)
            if b.get('invented'):
                xx = boxes[-1][0] + boxes[-1][2] - tw('Invented data', MIN); f.group(sp, b['t0'] + .1, [f.line('Invented data', xx, Y1 + 6, MIN, C['pencil'], key)], (xx, Y1 - 28, tw('Invented data', MIN), 40), b, side=True)
        f.later += [(i, b, boxes[0]) for i, b in row['on']]
    def on_top(f, sp, i, b, bx):
        """highlight / correct / arrow / tick on something already written. If that is on an older page it is noted again here."""
        k = b['kind']; key = (i, k)
        def get(name, slot=0, of=1):
            r = f.find(name, sp)
            if r: return r
            old = f.reg.get(str(name).lower())
            if not old and k != 'arrow' and k != 'checklist': f.bad(i, f'nothing written before is called {name!r}')
            s = ' '.join(l[4] for l in old['lines']) if old else str(name)
            x, w = (bx[0] + 60, X1 - X0 - 60) if of == 1 else (bx[0] + slot * 400, 340); y = bx[1] + (20 + slot * (bx[3] - 20) / max(1, len(b['tick'])) if k == 'checklist' else 50 if of == 2 else 24); r = f.textrow(sp, b, s, x, y, w, 60 if of == 1 else 50, b['t0'], (key, slot), lines=1 if k == 'checklist' else 2 if of == 1 else 3); f.add(str(name), old and old.get('id'), r); return r
        if k == 'highlight': r = get(b['of']); f.group(sp, b['t0'] + (.6 if r['beat'] is b else 0), f.sweep(r, b.get('words'), key), r['bb'], b)
        elif k == 'correct': f.strike(sp, b, get(b['of']), b['to'], b['t0'], key)
        elif k == 'arrow':
            r1, r2 = get(b['from'], 0, 2), get(b['to'], 1, 2); g = f.group(sp, b['t0'] + (.05 if b not in (r1['beat'], r2['beat']) else .8), [], union([r1['bb'], r2['bb']]), b); f.arrow(sp, b, r1, r2, b.get('label'), g, key)
        else:
            for q, name in enumerate(b['tick']):
                r = get(name, q); x, y, s = r.get('tick') or (r['bb'][0] - 34, r['bb'][1] + 30, 50); f.group(sp, f.cue(b, None, q, len(b['tick'])), f.mark('tick', x, y, s, (key, q)), r['bb'], b)
    def sweep(f, r, words, key):
        out = []; full = ' '.join(l[4] for l in r['lines']); j0 = 0; j1 = len(full); pos = 0
        if words:
            j0 = full.lower().find(core.house(words).lower()); j1 = j0 + len(core.house(words))
            if j0 < 0: raise ValueError(f'field_notebook: {words!r} is not part of {full!r}')
        for i, (x, y, w, h, s) in enumerate(r['lines']):
            a, b = max(j0 - pos, 0), min(j1 - pos, len(s)); pos += len(s) + 1; z = h / .98
            if b <= a: continue
            x += tw(s[:a] + 'n', z) - tw('n', z) if a else 0; w = tw(s[a:b].strip(), z)
            out.append(Op([(wob([(x - 12, y + h * .47), (x + w + 14, y + h * .44)], (f.seed, key, i), 2.5), f.C['mark'], h * .92, 1)], .3 + w / 1500, 'marker'))
        return out
    def strike(f, sp, b, r, to, t, key):
        C = f.C; S = []; r['struck'] = True
        for i, (x, y, w, h, s) in enumerate(r['lines']):
            n = max(4, int(w / 44)); S.append((wob([(x - 10 + (w + 20) * j / n, y + h * (.66 if j % 2 else .3)) for j in range(n + 1)], (f.seed, key, i), 3), C['red'], 5.5, .95))
        g = f.group(sp, t, [Op(S, .45)], r['bb'], b); to = f.txt(0, to); y, x, w = r['room'] or (r['bb'][1] + r['bb'][3], r['bb'][0], X1 - X0)
        z, L = fit(to, w, 2, 60 if len(r['lines']) < 2 or w > 500 else 48); L_ = []
        for j, l in enumerate(L):
            q = tw(l, z); cx = min(max(r['lines'][0][0], x), x + w - q); yy = y + 12 + j * z * 1.12; g['ops'].append(f.line(l, cx, yy + z * .8, z, C['pen2'], (key, j), z * .1)); L_.append((cx, yy + z * .04, q, z * .98, l))
        bb = union([q[:4] for q in L_]); nb = union([r['bb'], bb]); g['bb'] = nb; f.spreads[sp]['boxes'].append((t, nb)); nr = dict(sp=sp, lines=L_, bb=bb, room=None, beat=b); f.add(to, b.get('id'), nr); g['reg'] = nr
    def arrow(f, sp, b, r1, r2, label, g, key):
        """Curved arrow that bends away from the writing."""
        others = [q for r in {id(v): v for v in f.reg.values() if v['sp'] == sp}.values() for q in ([l[:4] for l in r['lines']] + ([r['sk']] if r.get('sk') else []))]; best = None
        A, B = (r1.get('sk') or r1['bb'], r2.get('sk') or r2['bb']); lines = [(l[0], l[1], l[2], l[3]) for r in (r1, r2) for l in r['lines']]
        def edge(q, other, side):
            x, y, w, h = q; cx, cy = x + w / 2, y + h / 2
            return {'l': (x - 10, cy), 'r': (x + w + 10, cy), 't': (cx, y - 10), 'b': (cx, y + h + 10)}[side]
        for a_, b_ in ((A, B), (r1['bb'], r2['bb'])):
            for s1 in 'lrtb':
                for s2 in 'lrtb':
                    p, q = edge(a_, b_, s1), edge(b_, a_, s2); d = math.dist(p, q)
                    if d < 50: continue
                    for bow in (-.45, -.25, -.12, .12, .25, .45):
                        m = ((p[0] + q[0]) / 2 - (q[1] - p[1]) * bow, (p[1] + q[1]) / 2 + (q[0] - p[0]) * bow); P = bez(p, m, q)
                        hit = sum(1 for z in P[1:-1] for o in others if o[0] - 6 < z[0] < o[0] + o[2] + 6 and o[1] - 6 < z[1] < o[1] + o[3] + 6); out = sum(1 for z in P if not (-X1 - 40 < z[0] < X1 + 40 and Y0 - 20 < z[1] < Y1))
                        sc = hit * 400 + out * 300 + d + abs(bow) * 160 + (160 if p[0] * q[0] < 0 else 0) * 0
                        if best is None or sc < best[0]: best = (sc, P)
        P = best[1] if best else [(A[0] + A[2], A[1]), (B[0], B[1])]; (x0, y0), (x, y) = P[-4], P[-1]; an = math.atan2(y - y0, x - x0); H = [(x + 30 * math.cos(an + s), y + 30 * math.sin(an + s)) for s in (2.6, -2.6)]; c = f.C['pen2']
        g['ops'].append(Op([(wob(P, (f.seed, key, 'a'), 2), c, 6, 1), (wob([H[0], (x, y), H[1]], (f.seed, key, 'h'), 1), c, 6, 1)], .4))
        xs, ys = [q[0] for q in P], [q[1] for q in P]; f.spreads[sp]['boxes'].append((g['t'], (min(xs) - 14, min(ys) - 14, max(xs) - min(xs) + 28, max(ys) - min(ys) + 28)))
        if label:
            z = 44; w = tw(label, z); m = P[len(P) // 2]; cand = [(m[0] + dx - w / 2, m[1] + dy) for dy in (-64, 22, -110, 66, -22, 110, -160, 160) for dx in (0, w * .6 + 20, -w * .6 - 20, w + 40, -w - 40)]
            def cost(c):
                bb = (c[0], c[1], w, z); s = math.dist((c[0] + w / 2, c[1] + z / 2), m) * .2
                s += 500 * sum(1 for o in others if hit2(bb, o, 8)) + 60 * sum(1 for p in P if c[0] - 8 < p[0] < c[0] + w + 8 and c[1] - 6 < p[1] < c[1] + z + 6)
                return s + (900 if (c[0] < 0) != (c[0] + w < 0) or c[0] < -X1 or c[0] + w > X1 or c[1] < Y0 or c[1] + z > Y1 else 0)
            x, y = min(cand, key=cost); g['ops'].append(f.line(label, x, y + z * .8, z, c, key)); g['bb'] = union([g['bb'], (x, y, w, z)]); f.spreads[sp]['boxes'].append((g['t'], (x, y, w, z)))
    def sticky(f, sp, i, b, x, y, w, h, n):
        t = b['t0']; W = min(w - 40, 480 if n == 1 else 345); H = min(h - 44, 320 if n == 1 else 300); cx = x + w / 2 + (0 if n == 2 else (rnd(f.seed, i) - .5) * (w - W) * .5); cy = y + h / 2; rot = (rnd(f.seed, i, 'r') - .5) * .1 or .02
        if b.get('move'):
            s = next((s for s in f.stick if s['id'] == str(b['move']).lower() or s['text'].lower() == str(b['move']).lower()), None) or f.bad(i, f"no earlier sticky is called {b['move']!r}"); W, H = s['w'], s['h']
        else: s = dict(id=str(b.get('id', '')).lower(), text=f.txt(i, b['text'], 8, 48), w=W, h=H, draw=b.get('draw'), keys=[], i=i); f.stick.append(s); f.inkstick(s, b)
        s['keys'].append([t, sp, cx, cy, rot]); bb = (cx - W / 2 - 8, cy - H / 2 - 8, W + 16, H + 16); r = dict(sp=sp, lines=[(cx - W * .4, cy - 20, W * .8, 40, s['text'])], sk=bb, bb=bb, room=None, beat=b); f.add(s['text'], b.get('id') or b.get('move'), r); f.group(sp, t, [], bb, b, sticky=s, key=len(s['keys']) - 1)
    def inkstick(f, s, b):
        W, H = s['w'], s['h']; ops = []; C = f.C; top = -H / 2 + 16; room = H - 40
        if s['draw']:
            z = min(H * .5, 160); C0 = dict(C); f.C = dict(C, ink=C['note_ink'], pen2=C['deep'], wash=mix(C['note'], C['pop'], .55), dark=False, red='#C43D0A', good=C['deep']); s['ops0'] = f.sketch(dict(b, value=b.get('value')), 0, top + z / 2 + 4, z, s['i']); f.C = C0; top += z + 8; room -= z + 8
        size = 76
        while True:
            size, L = fit(s['text'], W - 56, 4, size, few=False)
            if size * 1.16 * len(L) <= room: break
            size -= 2
            if size < MIN: raise ValueError(f"field_notebook: sticky text is too long: {s['text']!r}")
        y = top + (room - size * 1.16 * len(L)) / 2 + size * .84; s['ops'] = s.get('ops0', []) + [f.line(l, -tw(l, size) / 2, y + k * size * 1.16, size, C['note_ink'], (s['i'], k), size * .088) for k, l in enumerate(L)]; s['size'] = size

    # ------------------------------------------------ when everything happens
    def schedule(f):
        f.open = (.45, 1.55); G_ = f.groups; order = {id(g): k for k, g in enumerate(G_)}; f.turns = []
        prev = 0
        for n, s in enumerate(f.spreads[1:], 1): t = max(s['t'] - .7, prev + TURN + .4 if n > 1 else f.open[1] + .3); f.turns.append((t, n)); prev = t
        ready = lambda sp: f.open[1] + .2 if sp == 0 else f.turns[sp - 1][0] + TURN + .2
        G_.sort(key=lambda g: (g['sp'], g['t'], order[id(g)])); busy = 0
        for k, g in enumerate(G_):
            t = max(g['t'] - .12, ready(g['sp']), busy); nx = next((h for h in G_[k + 1:]), None)
            lim = f.total - .3 if nx is None else nx['t'] if nx['sp'] == g['sp'] else f.turns[nx['sp'] - 1][0] - .25
            N = sum(o.dur for o in g['ops']) + .03 * len(g['ops']); q = clamp((lim - t) * .94 / N, .22, 1) if N else 1; g['start'] = t
            if g.get('sticky'):
                K = g['sticky']['keys'][g['key']]; K[0] = t; K.append(t + .75); g['end'] = K[-1]; busy = max(busy, K[-1] - .35); continue
            for o in g['ops']: o.t0 = t; o.t1 = t + o.dur * q; t = o.t1 + .03 * q
            g['end'] = t; busy = t; f.spreads[g['sp']]['ops'] += g['ops']
        # long silences on the page: pencil emphasis on the things just discussed, one after the other
        for sp, s in enumerate(f.spreads):
            end = f.turns[sp][0] if sp < len(f.turns) else f.total; T = [g for g in G_ if g['sp'] == sp]; add = []
            for k, g in enumerate(T):
                nx = T[k + 1]['start'] if k + 1 < len(T) else end; t = g['end'] + 3.6; pool = [h for h in T[:k + 1] if h.get('reg') and not h['reg'].get('struck') and h['beat'] is g['beat']] or [h for h in T[:k + 1] if h.get('reg') and not h['reg'].get('struck')]; m = 0
                while pool and nx - t > 1.8:
                    h = pool[m % len(pool)]; o = f.emph(h['reg'], m // len(pool), (sp, k, m))
                    if o: o.t0 = t; o.t1 = t + .5; add.append(dict(sp=sp, t=t, start=t, end=t + .5, bb=h['reg'].get('sk') or h['bb'], ops=[o], beat=g['beat'], emph=True)); s['ops'].append(o)
                    else: add.append(dict(sp=sp, t=t, start=t, end=t + .5, bb=h['bb'], ops=[], beat=g['beat'], emph=True))
                    t += 4.2; m += 1
            G_ += add; s['ops'].sort(key=lambda o: o.t1)
        G_.sort(key=lambda g: g['start']); f.pen = sorted([o for s in f.spreads for o in s['ops']], key=lambda o: o.t0)
    def emph(f, r, turn, key):
        c = f.C['pencil']; bx = r['lines']; x, y, w, h = bx[-1][:4]
        if turn == 0: return Op([(wob([(x - 6, y + h + 5), (x + w + 8, y + h + 2)], (f.seed, key), 2.5), c, 5, 1), (wob([(x + w + 4, y + h + 10), (x + w * .15, y + h + 12)], (f.seed, key, 2), 2.5), c, 4, .8)], .5)
        if turn == 1 and r.get('sk'):
            x, y, w, h = r['sk']; return Op([(wob([(x - 4, y + h * .2), (x - 4, y - 4), (x + w * .2, y - 4)], (f.seed, key), 2), c, 5, 1), (wob([(x + w * .8, y - 4), (x + w + 4, y - 4), (x + w + 4, y + h * .2)], (f.seed, key, 1), 2), c, 5, 1)], .5)

        x, y, w, h = r['bb']
        if turn == 2: return Op([(wob([(x - 16 - 9 * i, y + 4), (x - 16 - 9 * i, y + h - 4)], (f.seed, key, i), 2), c, 4.5, 1) for i in (0, 1)], .5)

    # ------------------------------------------------ camera: as close as it can be without cutting any writing
    def view(f, sp, t, bb, till):
        B = [q for a, q in f.spreads[sp]['boxes'] if a < till] + [(s['keys'][0][2] - s['w'] / 2, s['keys'][0][3] - s['h'] / 2, s['w'], s['h']) for s in f.stick if s['keys'][0][1] == sp and s['keys'][0][0] < till]; x, y, w, h = bb; cx0, cy0 = x + w / 2, y + h / 2
        for z in (1.7, 1.55, 1.4, 1.28, 1.18, 1.08):
            sx, st_, sb = 890 / z, 470 / z, 440 / z; hw, hh = 960 / z, 540 / z
            if w > 2 * sx or h > st_ + sb: continue
            best = None
            for i in range(-4, 5):
                for j in range(-4, 5):
                    cx = cx0 + i / 4 * (sx - w / 2); cy = cy0 + (st_ - sb) / 2 + j / 4 * ((st_ + sb - h) / 2)
                    cx = clamp(cx, hw - WX + 90, WX - 90 - hw); cy = clamp(cy, WY0 + 60 + hh, WY1 - 60 - hh); ok = True
                    for q in B + [bb]:
                        inn = q[0] >= cx - sx and q[0] + q[2] <= cx + sx and q[1] >= cy - st_ and q[1] + q[3] <= cy + sb; out = q[0] > cx + hw or q[0] + q[2] < cx - hw or q[1] > cy + hh or q[1] + q[3] < cy - hh
                        if not (inn or (out and q is not bb)): ok = False; break
                    if ok:
                        d = math.hypot(cx - cx0, (cy - cy0) * 1.3)
                        if best is None or d < best[0]: best = (d, (cx, cy, z))
            if best: return best[1]
        return (0, 512, 1.0)
    def cameras(f):
        K = [(0, 0, (300, 520, .9)), (f.open[0] - .1, 1.3, (0, 512, 1.0))]; last = 1.0; cur = K[-1][2]; csp = 0; tt = {n: t for t, n in f.turns}
        for g in f.groups:
            if g.get('side'): continue
            if g['sp'] != csp: csp = g['sp']; t = tt[csp]; K.append((t - .35, .7, (0, 512, .97))); cur = K[-1][2]; last = t + TURN - .5
            same = [h['bb'] for h in f.groups if h['beat'] is g['beat'] and h['start'] <= g['start'] + 1.6 and h['start'] > g['start'] - 3 and h['sp'] == g['sp']]; bb = union(same + [g['bb']]); v = f.view(g['sp'], g['start'], bb, g['start'] + 2.0)
            t = g['start'] - .35
            if t - last < 2.4 and not (last == 1.0): 
                x, y, w, h = g['bb']; inside = abs(x + w / 2 - cur[0]) + w / 2 < 900 / cur[2] and abs(y + h / 2 - cur[1]) + h / 2 < 460 / cur[2]
                if inside: continue
            if abs(v[2] - cur[2]) < .06 and math.dist(v[:2], cur[:2]) < 90: continue
            t = max(t, last + .1 if last > 1 else f.open[1] - .2); K.append((t, 1.0, v)); cur = v; last = t
        f.K = []; pos = K[0][2]
        for t, d, v in K:
            pos = f.cam(t) if f.K else v; f.K.append((t, d, pos, v))
    def cam(f, t):
        k = f.K[0]
        for q in f.K:
            if q[0] <= t: k = q
            else: break
        p = seg(t, k[0], k[1], inout); return tuple(lerp(k[2][i], k[3][i], p) for i in range(3))

    # ------------------------------------------------ pictures
    def surf(f, Q):
        s = cairo.ImageSurface(cairo.FORMAT_RGB24, int(2 * WX * Q), int((WY1 - WY0) * Q)); c = cairo.Context(s); c.scale(Q, Q); c.translate(WX, -WY0); return s, c
    def base(f, sp, Q, closed=False):
        """Desk with the open notebook on it, nothing written."""
        s, c = f.surf(Q); C = f.C; N = max(1, len(f.spreads)); c.set_source_rgba(*hx(C['desk'])); c.paint()
        def rr(x, y, w, h, r, col, a=1): c.new_sub_path(); [c.arc(px, py, r, q * math.pi / 2, (q + 1) * math.pi / 2) for px, py, q in ((x + w - r, y + r, 3), (x + w - r, y + h - r, 0), (x + r, y + h - r, 1), (x + r, y + r, 2))]; c.close_path(); c.set_source_rgba(*hx(col, a)); c.fill()
        up = '#FFFFFF' if C['dark'] else '#000000'
        for i in range(64):                             # long quiet grain of the desk
            y = WY0 + (WY1 - WY0) * (i + rnd('g', i)) / 64; c.set_source_rgba(*hx('#000000' if i % 3 else '#FFFFFF', .035)); c.set_line_width(1 + 4 * rnd('gw', i)); c.move_to(-WX, y); c.curve_to(-400, y + 18 * (rnd('a', i) - .5), 400, y + 18 * (rnd('b', i) - .5), WX, y); c.stroke()
        g = cairo.RadialGradient(-250, 350, 500, -100, 450, 1500); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, .45 if C['dark'] else .34); c.set_source(g); c.paint()
        # steel rule along the top edge, and the pad of sticky notes
        rr(-690, -118, 1000, 62, 5, '#000000', .16); st = mix(C['soft'], '#7C8894', .35); rr(-694, -126, 1000, 62, 5, st)
        for i in range(97): c.set_source_rgba(*hx(C['deep'], .75)); c.set_line_width(2); c.move_to(-680 + i * 10, -64); c.line_to(-680 + i * 10, -64 - (28 if i % 10 == 0 else 19 if i % 5 == 0 else 11)); c.stroke()
        for i in range(5): rr(930 - i, 610 - i * 4, 235, 225, 3, mix(C['note'], '#000000', .14 if i < 4 else 0))
        x0 = -14 if closed else -PW - 16
        for i in range(6): rr(x0 - 6 * i - 2, -14 - 4 * i + 12, PW + 16 - x0 + 12 * i, PH + 30 + 8 * i, 18, '#000000', .055)
        rr(x0, -16, PW + 16 - x0, PH + 32, 16, C['cover'])
        th = 9; frac = (sp + 1) / (N + 1)               # page edges: the left pile grows as the right one shrinks
        for i in range(th, 0, -1):
            e = mix(C['page'], '#000000', .1 + .12 * (i % 2)); 
            if not closed and i <= 2 + th * frac: rr(-PW - i, i * .8, PW, PH, 4, e)
            if i <= 2 + th * (1 - frac): rr(i, i * .8, PW, PH, 4, e)
        P = f.spreads[sp]; page = C['page'] if not P['tone'] else mix(C['page'], C['main'], .16 if C['dark'] else .1)
        for side in ((1,) if closed else (-1, 1)):
            rr(0 if side > 0 else -PW, 0, PW, PH, 5, page); a, b = (X0 - 34, X1 + 34) if side > 0 else (-X1 - 34, -X0 + 34); c.set_source_rgba(*hx(C['rule'], .85))
            if P['paper'] == 0:
                for q in range(18, PW, 36):
                    for r in range(18, PH, 36): c.rectangle(side * q - 1.6, r - 1.6, 3.2, 3.2)
                c.fill()
            elif P['paper'] == 1:
                c.set_source_rgba(*hx(C['rule'], .5)); c.set_line_width(1.3)
                for q in range(20, PW, 40): c.move_to(side * q, 0); c.line_to(side * q, PH)
                for r in range(20, PH, 40): c.move_to(0, r); c.line_to(side * PW, r)
                c.stroke()
            else:
                c.set_source_rgba(*hx(C['rule'], .6)); c.set_line_width(1.6)
                for r in range(150, PH - 30, 58): c.move_to(side * 14, r); c.line_to(side * (PW - 14), r)
                c.stroke()
            g = cairo.LinearGradient(0, 0, side * 150, 0); g.add_color_stop_rgba(0, 0, 0, 0, .34); g.add_color_stop_rgba(.12, 0, 0, 0, .17); g.add_color_stop_rgba(.5, 0, 0, 0, .04); g.add_color_stop_rgba(1, 0, 0, 0, 0); c.set_source(g); c.rectangle(min(0, side * PW), 0, PW, PH); c.fill()
            g = cairo.LinearGradient(side * 120, 0, side * PW, 0); g.add_color_stop_rgba(0, 1, 1, 1, 0); g.add_color_stop_rgba(.3, 1, 1, 1, .05 if C['dark'] else .25); g.add_color_stop_rgba(1, 0, 0, 0, .02); c.set_source(g); c.rectangle(min(0, side * PW), 0, PW, PH); c.fill()
        if not closed: c.set_source_rgba(0, 0, 0, .35); c.set_line_width(2); c.move_to(0, 0); c.line_to(0, PH); c.stroke()
        g = cairo.RadialGradient(-250, 350, 500, -100, 450, 1500); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, .3 if C['dark'] else .2); c.set_source(g); c.paint_with_alpha(.12)
        return s, c
    def paper(f, sp, t, Q):
        """Picture of a spread with all strokes finished by time t."""
        ops = f.spreads[sp]['ops']; n = sum(1 for o in ops if o.t1 <= t); e = f.cache.get(('p', sp, Q))
        if e is None or e[0] > n:
            for k in [k for k in f.cache if k[0] == 'p' and abs(k[1] - sp) > 1]: del f.cache[k]
            e = [0, *f.base(sp, Q)]; f.cache[('p', sp, Q)] = e
        while e[0] < n: ops[e[0]].draw(e[2], 1, f.C['dark']); e[0] += 1
        return e[1]
    def arr(f, s): s.flush(); return np.frombuffer(s.get_data(), np.uint8).reshape(s.get_height(), s.get_stride() // 4, 4)
    def still(f, sp, t, Q, tag):
        """Spread with its stickies glued on, used while a page turns."""
        k = ('t', tag, sp, Q)
        if k not in f.cache:
            for q in [q for q in f.cache if q[0] == 't']:
                if q[1][1] != tag[1]: del f.cache[q]
            src = f.paper(sp, t, Q); s, c = f.surf(Q); c.save(); c.identity_matrix(); c.set_source_surface(src); c.paint(); c.restore()
            for q in f.stick:
                if f.where(q, t)[:2] == (sp, False) and f.where(q, t + TURN)[1] is False: f.note(c, q, t)
            f.cache[k] = s
        return f.cache[k]
    def cover(f, Q):
        if ('c', Q) not in f.cache:
            C = f.C; w, h = PW + 16, PH + 32; s = cairo.ImageSurface(cairo.FORMAT_ARGB32, int(w * Q), int(h * Q)); c = cairo.Context(s); c.scale(Q, Q); c.set_source_rgba(*hx(C['cover'])); c.paint()
            for i in range(420): c.set_source_rgba(*hx('#000000' if i % 2 else '#FFFFFF', .035)); c.arc(rnd('cx', i) * w, rnd('cy', i) * h, 1 + 3 * rnd('cr', i), 0, 7); c.fill()
            c.set_source_rgba(0, 0, 0, .18); c.rectangle(0, 0, 46, h); c.fill(); c.set_source_rgba(*hx('#FFFFFF', .12)); c.rectangle(46, 0, 3, h); c.fill()
            x, y, ww, hh = 130, 190, w - 210, 470; c.set_source_rgba(0, 0, 0, .2); c.rectangle(x + 4, y + 8, ww, hh); c.fill(); pg = '#FCFAF4'; c.set_source_rgba(*hx(pg)); c.rectangle(x, y, ww, hh); c.fill(); c.set_source_rgba(*hx(C['main'])); c.set_line_width(5); c.rectangle(x + 16, y + 16, ww - 32, hh - 32); c.stroke()
            t = core.house(f.S.get('title') or 'Field notebook'); t = t if len(t) <= 60 else t[:t.rfind(' ', 0, 58)]
            z, L = fit(t, ww - 110, 4, 96, 36, few=False); yy = y + hh / 2 - z * 1.2 * len(L) / 2 + z * .82; f.ct = [(l, z) for l in L]
            for k, l in enumerate(L): Op([(p, C['deep'], z * .1, 1) for p in write(l, x + 55, yy + k * z * 1.2, z)], 1).draw(c, 1, False)
            f.cache[('c', Q)] = s
        return f.cache[('c', Q)]
    # ------------------------------------------------ frame
    def draw(f, g, t):
        g.clear(f.C['desk']); Q = 1.5 if g.scale > .7 else .8; cx, cy, z = f.cam(t); k = z * g.scale; M = np.float32([[k, 0, g.pw / 2 - cx * k], [0, k, g.ph / 2 - cy * k]]); g.surf.flush(); dst = f.arr(g.surf)
        sp = 0; turn = None
        for a, n in f.turns:
            if t >= a: sp = n; turn = (a, n) if t < a + TURN else None
        I = lambda m: np.float32([[m[0, 0] / Q, 0, m[0, 2] - WX * m[0, 0]], [0, m[1, 1] / Q, m[1, 2] + WY0 * m[1, 1]]])          # picture pixels -> screen
        warp = lambda s: cv2.warpAffine(f.arr(s), I(M), (g.pw, g.ph), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        live = True
        if t < f.open[1]: f.opening(g, dst, warp, M, Q, seg(t, f.open[0], f.open[1] - f.open[0], inout)); live = False
        elif turn:
            q = .7 if g.scale > .7 else 1; small = np.empty((int(g.ph * q), int(g.pw * q), 4), np.uint8); N = M * np.float32([[q], [q]]); f.turning(small, lambda s: cv2.warpAffine(f.arr(s), I(N), (small.shape[1], small.shape[0]), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE), N, Q, turn, t, k * q); live = False
            dst[:, :g.pw] = small if q == 1 else cv2.resize(small, (g.pw, g.ph), interpolation=cv2.INTER_LINEAR)
        else: cv2.warpAffine(f.arr(f.paper(sp, t, Q)), I(M), (g.pw, g.ph), dst=dst if dst.shape[1] == g.pw else None, flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        g.surf.mark_dirty(); g.push(); g.camera(cx, cy, z); c = g.c
        if live:
            for o in f.spreads[sp]['ops']:
                if o.t0 <= t: 
                    if o.t1 > t: o.draw(c, (t - o.t0) / (o.t1 - o.t0), f.C['dark'])
                    if o.text and (t - o.t0) > .5 * (o.t1 - o.t0) and cx - 960 / z < o.bb[2] and o.bb[0] < cx + 960 / z and cy - 540 / z < o.bb[3] and o.bb[1] < cy + 540 / z: g.texts.append((o.text, o.size * z))
        for s in f.stick:
            w = f.where(s, t)
            if w[1] or (live and w[0] == sp): f.note(c, s, t); g.texts.append((s['text'], s['size'] * z))
        f.tool(g, c, t); g.pop()
    def where(f, s, t):
        """(spread, moving) of a sticky at t; spread -1 = still on the pad."""
        K = [k for k in s['keys'] if k[0] <= t]
        return (-1, False) if not K else (K[-1][1], t < K[-1][5])
    def note(f, c, s, t):
        i = max((j for j, k in enumerate(s['keys']) if k[0] <= t), default=None)
        if i is None: return
        t0, sp, x, y, r, t1 = s['keys'][i]; p = seg(t, t0, t1 - t0, inout); x0, y0, r0 = (1050, 720, .05) if i == 0 else s['keys'][i - 1][2:5] if s['keys'][i - 1][1] == sp else (-1250, y + 60, -.2); up = math.sin(math.pi * p) if p < 1 else 0
        X, Y = lerp(x0, x, p), lerp(y0, y, p) - 90 * up; R = lerp(r0, r, p) + .12 * up; W, H = s['w'], s['h']; c.save(); c.translate(X, Y); c.rotate(R); k = 1 + .1 * up; c.scale(k, k)
        for j in range(5): e = 2 + j * (3 + 5 * up); c.set_source_rgba(0, 0, 0, .05); c.rectangle(-W / 2 + 6 + 14 * up - e, -H / 2 + 14 + 40 * up - e, W + 2 * e - 8, H + 2 * e - 6); c.fill()
        lift = 9 + 26 * up; c.move_to(-W / 2, -H / 2); c.line_to(W / 2, -H / 2); c.curve_to(W / 2, H * .1, W / 2 - 1, H * .35, W / 2 - lift * .6, H / 2 - lift); c.curve_to(W * .2, H / 2 - 2, 0, H / 2, -W / 2, H / 2); c.close_path()
        g = cairo.LinearGradient(0, -H / 2, W * .25, H / 2); n = f.C['note']; g.add_color_stop_rgba(0, *mix(n, '#000000', .07)); g.add_color_stop_rgba(.16, *hx(n)); g.add_color_stop_rgba(.8, *hx(n)); g.add_color_stop_rgba(1, *mix(n, '#FFFFFF', .35)); c.set_source(g); c.fill()
        for o in s['ops']: o.draw(c, 1, False)
        c.restore()
    def tool(f, g, c, t):
        """The pen in use: it follows the stroke, travels between strokes and leaves when nothing is written."""
        P = f.pen; o = nx = None
        for q in P:
            if q.t0 <= t: o = q
            else: nx = q; break
        if o and t <= o.t1: x, y = o.tip((t - o.t0) / max(o.t1 - o.t0, 1e-3)); up = 0; T = o.tool
        else:
            off = lambda p: (p[0] + 900, p[1] + 900); a = o.tip(1) if o else None; b = nx.tip(0) if nx else None; ga = t - o.t1 if o else 9; gb = nx.t0 - t if nx else 9; T = (nx.tool if nx and (gb < .3 or not o) else o.tool if o else 'pen')
            if a and b and ga + gb < .75: p = inout(ga / (ga + gb)); x, y = lerp(a[0], b[0], p), lerp(a[1], b[1], p); up = math.sin(math.pi * p)
            elif a and ga < .55: p = clamp((ga - .1) / .45) ** 2; e = off(a); x, y = lerp(a[0], e[0], p), lerp(a[1], e[1], p); up = clamp(p * 6)
            elif b and gb < .4: p = out3(1 - gb / .4); e = off(b); x, y = lerp(e[0], b[0], p), lerp(e[1], b[1], p); up = 1 - p
            else: return
        C = f.C; big = T in ('marker', 'wash'); w = 27 if big else 15; L = 620; an = .86
        for sh in (1, 0):
            c.save(); c.translate(x + (sh * (10 + 34 * up)), y - 12 * up + sh * (8 + 26 * up)); c.rotate(an + sh * .05); 
            if sh: c.set_source_rgba(0, 0, 0, .16); c.move_to(0, 0); c.line_to(60, -w); c.line_to(L, -w); c.line_to(L, w); c.line_to(60, w); c.close_path(); c.fill(); c.restore(); continue
            body = C['pop'] if T == 'marker' else mix(C['main'], '#FFFFFF', .12) if T == 'wash' else mix(C['deep'], '#FFFFFF', .1)
            c.set_source_rgba(*hx(mix(body, '#000000', .25) if big else '#D8DCE0')); c.move_to(0, -3 if not big else -9); c.line_to(0, 3 if not big else 11); c.line_to(34 if big else 20, 13 if big else 4); c.line_to(34 if big else 20, -13 if big else -4); c.close_path(); c.fill()
            a0 = 32 if big else 18; c.set_source_rgba(*mix(body, '#FFFFFF', .72)); c.move_to(a0, -w * .45); c.line_to(82, -w); c.line_to(82, w); c.line_to(a0, w * .45); c.close_path(); c.fill()
            G_ = cairo.LinearGradient(0, -w, 0, w); G_.add_color_stop_rgba(0, *mix(body, '#FFFFFF', .28)); G_.add_color_stop_rgba(.35, *hx(body)); G_.add_color_stop_rgba(1, *mix(body, '#000000', .35)); c.set_source(G_); c.rectangle(80, -w, L, 2 * w); c.fill()
            c.set_source_rgba(*mix(C['soft'], '#FFFFFF', .3)); c.rectangle(150, -w, 16, 2 * w); c.fill(); c.restore()
    def opening(f, g, dst, warp, M, Q, p):
        k = ('p0', 0, Q)
        if k not in f.cache: f.cache[k] = f.base(0, Q, closed=True)
        im = warp(f.cache[k][0]); th = math.pi * p; w = PW + 16; X = w * math.cos(th); e = 1 / (1 - w * math.sin(th) / 3400); top, bot = -16, PH + 16; mid = PH / 2
        q = np.float32([(0, top), (X * e, mid + (top - mid) * e), (X * e, mid + (bot - mid) * e), (0, bot)]); scr = q @ M[:, :2].T + M[:, 2]
        if p < .5: s = f.cover(Q); src = f.arr(s); a, b = s.get_width(), s.get_height(); S = np.float32([(0, 0), (a, 0), (a, b), (0, b)]); [g.texts.append(z) for z in f.ct]
        else: src = f.arr(f.paper(0, 0, Q)); x0, x1, y0, y1 = (WX - w) * Q, WX * Q, (top - WY0) * Q, (bot - WY0) * Q; S = np.float32([(x1, y0), (x0, y0), (x0, y1), (x1, y1)])
        if abs(X) > 4:
            H = cv2.getPerspectiveTransform(S, np.float32(scr)); lay = cv2.warpPerspective(src, H, (dst.shape[1], dst.shape[0]), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); m = np.zeros(dst.shape[:2], np.uint8); cv2.fillConvexPoly(m, np.int32(scr * 16), 255, cv2.LINE_AA, 4)
            if 0 < p < 1:       # shadow that the cover throws, and its own shading
                sh = np.zeros(dst.shape[:2], np.uint8); r = 60 * math.sin(th) * M[0, 0]; cv2.fillConvexPoly(sh, np.int32((scr + (r * .5, r)) * 16), 255, cv2.LINE_AA, 4); n = max(1, int(r / 2) * 2 + 1); sh = cv2.blur(sh, (n, n)); im = cv2.multiply(im, cv2.merge([255 - (sh // 3)] * 4), scale=1 / 255)
                lay = cv2.convertScaleAbs(lay, alpha=1 - .28 * math.sin(th))
            m4 = cv2.merge([m] * 4); im = cv2.add(cv2.multiply(lay, m4, scale=1 / 255), cv2.multiply(im, 255 - m4, scale=1 / 255))
        dst[:] = im[:, :dst.shape[1]]
    def turning(f, dst, warp, M, Q, turn, t, k):
        """The right page peels off round a slanted roll and lands on the left: every pixel is traced back to the sheet."""
        a, n = turn; p = clamp((t - a) / TURN); A = f.still(n - 1, a, Q, ('A', n)); B = f.still(n, a, Q, ('B', n)); e = inout(p) * .55 + p * .45
        tan = .42 * (1 - e) ** 1.1; al = math.atan(tan); nx, ny = math.cos(al), math.sin(al); ax = lerp(PW + PH / 2 * tan, 0, e); tan2 = min(tan, ax / 560); al = math.atan(tan2); nx, ny = math.cos(al), math.sin(al); R = 12 + 150 * math.sin(math.pi * clamp(e * .92 + .04)) ** .8 * clamp(ax / 200 + .1); R = max(6, min(R, ax * .9 + 6))
        h, w = dst.shape[:2]; D = 2; X = ((np.arange(0, w // D, dtype=np.float32) + .5) * D - .5 - M[0, 2]) / M[0, 0]; Y = ((np.arange(0, h // D, dtype=np.float32) + .5) * D - .5 - M[1, 2]) / M[1, 1]; X, Y = np.meshgrid(X, Y); d = (X - ax) * nx + (Y - PH / 2) * ny
        up = lambda m: cv2.resize(m, (w, h), interpolation=cv2.INTER_LINEAR); u = np.clip(d / R, 0, 1); asn = np.arcsin(u)
        s1 = np.where(d > 0, R * asn - d, 0); fx, fy = X + nx * s1, Y + ny * s1                                    # front of the sheet
        s2 = R * (math.pi - asn) - np.minimum(d, 0) - d; bx, by = X + nx * s2, Y + ny * s2                           # back of the sheet
        s2 = np.where(d <= 0, math.pi * R - d - d, R * (math.pi - asn) - d); bx, by = X + nx * s2, Y + ny * s2
        px = lambda m: np.clip(m * k + .5, 0, 1).astype(np.float32); inside = lambda x, y: np.minimum(np.minimum(PW - x, x + 2), np.minimum(y, PH - y))
        aF = np.maximum(px(-d), px(np.minimum(inside(fx, fy), R - d))); aF = np.where(X < 0, 1, aF).astype(np.float32); aB = px(np.minimum(inside(bx, by), R - d))
        rgt = (X > 0) & (X < PW + 14) & (Y > 0) & (Y < PH); gB = np.where(rgt, 1 - .42 * np.exp(-np.maximum(d - R * .55, 0) / (30 + R * .7)), 1); edge = np.maximum(bx - PW, 0); lit = (by > -10) & (by < PH + 10) & (d < R)
        gA = np.where(lit, 1 - .34 * np.exp(-edge / (14 + R * .35)), 1) * (1 - .22 * u); gK = 1 - .30 * u ** 2 + .06 * np.sin(np.clip(-d / (R * 1.6), 0, 1) * math.pi) - .10 * np.exp(-np.maximum(PW - bx, 0) / 30)
        def layer(S, mx, my, gain): im = cv2.remap(f.arr(S), up(((mx + WX) * Q).astype(np.float32)), up(((my - WY0) * Q).astype(np.float32)), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); return mul(im, up(gain.astype(np.float32)))
        def mul(im, m): return cv2.multiply(im, cv2.merge([cv2.convertScaleAbs(m, alpha=200)] * 4), scale=1 / 200)
        def over(top, m, bot): q = cv2.merge([cv2.convertScaleAbs(up(m), alpha=255)] * 4); return cv2.add(cv2.multiply(top, q, scale=1 / 255), cv2.multiply(bot, 255 - q, scale=1 / 255))
        im = over(layer(A, fx, fy, gA), aF, mul(warp(B), up(gB.astype(np.float32)))); im = over(layer(B, -bx, by, gK), aB, im); dst[:] = im

def hit2(a, b, m=0): return a[0] - m < b[0] + b[2] and b[0] - m < a[0] + a[2] and a[1] - m < b[1] + b[3] and b[1] - m < a[1] + a[3]
def union(Q): x0, y0 = min(q[0] for q in Q), min(q[1] for q in Q); return (x0, y0, max(q[0] + q[2] for q in Q) - x0, max(q[1] + q[3] for q in Q) - y0)

def make(story, style, size):
    if size[0] < size[1]: raise ValueError('field_notebook is made for 16:9 only')
    if not story.get('beats'): raise ValueError('field_notebook: the story has no beats')
    B = story['beats']
    for i, b in enumerate(B):
        if 't0' not in b: raise ValueError(f'field_notebook beat {i}: no time, load the story with variety.story.load')
        b.setdefault('t1', B[i + 1]['t0'] if i + 1 < len(B) else story.get('total', b['t0'] + 5))
    return Film(story, style, size)
