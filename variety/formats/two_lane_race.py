"""Two-Lane Race: two methods do the same job at the same time on a split stage.

The divider IS the race track: a dark spine with one rail per lane, stations for the steps, hurdles, and a chequered
line at the far end. It slides towards the lane that matters less, and leans with the lead. Beside it, each lane has one
working bay where the mechanism of the current step really runs, and running meters. A new `start` = a new stretch of
the same track. Wide: lanes side by side, race upwards. Tall: lanes stacked, race to the right."""
import bisect, math
from variety.core import G, back, clamp, hx, inout, lerp, mix, out3, pulse, rnd, seg

NAME = 'two_lane_race'; TITLE = 'Two-Lane Race'; VERTICAL = True
_SC = ('scene = {"work": one of WORKS, "label": heading of the bay (30), ...fields of that work}. WORKS: '
       'write{lines:[code, 30 chars, max 5], count:int total lines} compile{in,out: 10} link{top,bottom: 22} build{items:int blocks, note: 24} '
       'restart{items:[3 names, 14]} save{what: 12, state: 8} wait{what: 22} gate{word: 9, outcome: caught|missed, result: 24} '
       'slot{base,mine: 10, mode: clash|choice, good,bad: 9} chain{items:[2-3, 20], mine:int} form{if:[field 14,value 8], then:[field 14,state 10]} '
       'scan{rows:int, read:int, what: 14} checks{items:[1-4, 20]} pass{from,to: 11} tiles{n:number, unit: 16, max:number, approx:bool}')
KINDS = {
    'start': 'a new job on a new stretch: job(30), form{if,then} optional card. ' + _SC,
    'step': 'lane a|b + scene; adds a station on that rail. plan:true = laid out, runner stays. next:{scene} = second station halfway. '
            'before:"label" inserts the station earlier. add:{meter id: amount}',
    'obstacle': 'lane a|b|both + scene; a hurdle drops in front of the runner, which bounces off it; falls when the lane runs on, or clear:true',
    'counter': 'one measure in both bays: name(24), a, b numbers, unit(16), approx',
    'spotlight': 'lane + scene; the divider gives that lane the stage (no station)',
    'swap_lead': 'lane = who leads now; optional scenes a:{scene}, b:{scene}',
    'tie': 'photo finish at the line: label(28), a, b texts(22), a_gap, b_gap 0..1 = distance behind the line',
    'verdict': 'a:[1-3 conditions, 30], b:[1-3 conditions, 30], optional a_title, b_title(30)',
    '*': 'any beat: a:{scene}/b:{scene}, favour a|b|both, run:{"a": station label | "start" | "finish" | 0..1, "b": ...}, add_a/add_b:{meter: amount}. '
         'Story: lanes:{a:{name(18)},b:{name}}, meters:[{id,label(14),approx,auto:"steps"}] max 2, finish(6), invented:bool',
}
TRAITS = dict(stage='split', camera='pan', motion='race', opening='job card splits into two runners', transition='divider slide')

BW, BH, TX = 800, 500, 50          # design box of a working bay; TX = smallest text in it
KEYS = set(KINDS) - {'*'}
ICON = dict(write='doc', compile='gear', link='wrench', build='building', restart='server', save='db', wait='clock', gate='search', slot='warning',
            chain='truck', form='screen', scan='search', checks='tick', **{'pass': 'person'}, tiles='calendar')

def need(ok, msg):
    if not ok: raise ValueError('two_lane_race: ' + msg)

class Keys:
    """Value over time: (start, target, duration, ease). Later moves begin wherever the earlier one had got to."""
    def __init__(self, v): self.T, self.V, self.last = [], [], v; self.v0 = v
    def add(self, t, v, d=.9, ease=inout):
        s = self.at(t); self.T.append(t); self.V.append((s, v, d, ease)); self.last = v
    def at(self, t):
        i = bisect.bisect_right(self.T, t) - 1
        if i < 0: return self.v0
        s, v, d, e = self.V[i]; return lerp(s, v, seg(t, self.T[i], d, e))

class Bay:
    """Drawing context handed to a mechanism: origin at the bay centre, 800 x 500 design units."""
    def __init__(self, g, P, k, lane, small, wide=800): self.wide = wide; self.g, self.P, self.k, self.lane, self.small = g, P, k, lane, small
    def card(self, x, y, w, h, fill=None, r=16, a=1.0, stroke=None): self.g.rect(x, y, w, h, fill or self.P['panel'], stroke or self.P['pline'], 4, r, a)
    def label(self, s, x, y, w, col=None, lines=1, a=1.0, bold=True):
        """Text centred on (x, y) inside width w."""
        g = self.g; z = TX; L = g.wrap(s, z, w, bold)
        if len(L) > lines or max(g.width(l, z, bold) for l in L) > w + 2: raise ValueError(f'text too long for its place: {s!r}')
        for i, l in enumerate(L): g.text(l, x, y + z * .36 + (i - (len(L) - 1) / 2) * z * 1.16, z, col or self.P['pink'], bold, align='c', a=a)
    def badge(self, ok, x, y, r=38, p=1.0):
        if p <= 0: return
        g = self.g; g.push(); g.move(x, y); g.zoom(back(clamp(p))); g.circle(0, 0, r, '#1F8A5B' if ok else '#C93A0B', '#FFFFFF', 5); g.icon('tick' if ok else 'cross', 0, 0, r * 1.05, '#FFFFFF'); g.pop()

# ---------- the mechanisms ----------
def w_write(B, d, p, t):
    g, P = B.g, B.P; L = d.get('lines') or []; N = max(int(d.get('count', len(L))), len(L), 1); k = len(L); extra = N - k
    W = max(800, B.wide); X = -W / 2; tw = W - 160; B.card(X, -250, W, 500); g.rect(X, -250, 92, 500, P['psoft'], r=16); g.rect(X + 76, -248, 16, 496, P['psoft'])
    big = min(92, 440 / max(k, 1)) if not extra else min(74, 300 / max(k, 1)); thin = min(44, (450 - k * big) / extra) if extra else 0
    per = extra / max(k, 1); rows = []; done = 0
    for i in range(k):
        rows.append(L[i]); want = round(per * (i + 1)); rows += [None] * (want - done); done = want
    rows += [None] * (extra - done if not k else 0)
    tot = k * big + extra * thin; y = -tot / 2; head = p * len(rows); mx = max((len(l) for l in L), default=1); z = min(TX, tw / (mx * .602)); read = z * B.k >= B.small - .6
    for i, l in enumerate(rows):
        q = clamp(head - i); h = big if l else thin; cy = y + h / 2; now = 0 < q < 1
        if q > 0:
            if l:
                ind = (len(l) - len(l.lstrip())) * z * .602; n = math.ceil(q * len(l)); x = X + 116
                g.text(str(i + 1), X + 46, cy + 16, 46, P['pdim'], mono=True, align='c') if read and k == N else g.circle(X + 46, cy, 9, P['hi'])
                if read: g.text(l[:n], x, cy + z * .34, z, P['pink'], True, True)
                else: g.rect(x + ind, cy - 15, max(8, (tw * len(l.strip()) / mx) * q), 30, P['hi'], r=8)
                if now or (p >= 1 and i == len(rows) - 1 and math.sin(t * 7) > 0): g.rect(x + (len(l[:n]) * z * .602 if read else ind + tw * len(l.strip()) / mx * q) + 8, cy - 26, 8, 52, P['job'])
            else: g.rect(X + 150 + 40 * int(rnd(i, N) * 3), cy - thin * .24, (W * .3 + W * .32 * rnd(i, 'w')) * q, max(5, thin * .48), P['pline'], r=5)
        y += h

def w_compile(B, d, p, t):
    g, P = B.g, B.P; q = clamp(p * 1.15); a = t * 2.6 if q < 1 else 0
    B.card(-395, -180, 250, 300); g.push(); g.clip_rrect(-395, -180, 250, 300, 16)
    for i in range(6):
        k = clamp(q * 6 - i); g.rect(-365, -146 + i * 44, (190 - 60 * rnd(i, 3)), 20, mix(P['hi'], P['panel'], .75 * k), r=6)
    g.pop()
    for i in range(6):
        k = clamp(q * 6 - i)
        if 0 < k < 1: g.rect(lerp(-240, 210, k), -40 + 30 * math.sin(k * 9), 60, 22, P['job'], r=6)
    g.push(); g.move(-50, -78); g.rot(a); g.icon('gear', 0, 0, 170, P['ink'], fill=P['field']); g.pop()
    g.push(); g.move(56, 32); g.rot(-a - .2); g.icon('gear', 0, 0, 170, P['ink'], fill=P['field']); g.pop()
    g.rect(148, 118, 250, 12, P['ink'], r=6)
    for i in range(6):
        k = clamp(q * 6 - i - .7) if i < 5 else clamp((q - .97) * 34)
        if k > 0: x, y = 156 + (i % 2) * 120, 46 - (i // 2) * 76; g.rect(x, y - 60 * (1 - k), 112, 68, P['hi'], P['panel'], 4, 10, k); g.text('01', x + 56, y - 60 * (1 - k) + 50, TX, P['onhi'], True, True, 'c', k)
    B.label(d.get('in', 'source'), -270, 190, 270, P['ink']); B.label(d.get('out', 'class'), 273, 190, 260, P['ink'])

def w_link(B, d, p, t):
    g, P = B.g, B.P; q = inout(clamp(p * 1.5)); gap = lerp(150, 0, q); on = clamp((p - .66) * 6)
    B.card(-330, 60, 660, 150); g.rect(-90, 60, 60, 26, P['pink']); g.rect(30, 60, 60, 26, P['pink']); B.label(d['bottom'], 0, 150, 620)
    g.push(); g.move(0, -gap)
    g.rect(-82, 24, 44, 56, P['job'], r=6); g.rect(38, 24, 44, 56, P['job'], r=6)
    B.card(-330, -126, 660, 150, P['hi'], stroke=P['hi']); B.label(d['top'], 0, -51, 620, P['onhi']); g.pop()
    for i in range(6):
        k = clamp((p - .66) * 3)
        if 0 < k < 1: s = -1 if i < 3 else 1; y = 42 + (i % 3 - 1) * 30 * k * 2; g.line([(s * (345 + 60 * k), y), (s * (345 + 60 * k + 30 * (1 - k) + 6), y)], P['job'], 9)
    B.badge(True, 330, 60, 42, on)

def w_build(B, d, p, t):
    g, P = B.g, B.P; n = max(6, min(40, int(d.get('items', 24)))); C = 8 if n > 24 else 6; R = math.ceil(n / C); bw, bh = 660 / C, 330 / max(R, 3); mine = n // 2 + 1
    note = d.get('note'); by = 150 if note else 200; H = R * bh
    g.line([(-350, by - H - 26), (-350, by + 10), (350, by + 10), (350, by - H - 26)], P['ink'], 12)
    for i in range(n):
        k = clamp(p * 1.12 * (n + 4) / 5 - i / 5); r, c = i // C, i % C
        if k <= 0: continue
        e = k * k; x, y = -330 + c * bw, by - (r + 1) * bh; m = i == mine; y = lerp(max(-246, y - 200), y, e)
        g.rect(x + 4, y + 4, bw - 8, bh - 8, P['job'] if m else mix(P['hi'], P['field'], .12 + .3 * rnd(i)), r=8, a=clamp(k * 3))
        if m: g.icon('doc', x + bw / 2, y + bh / 2, min(bh, bw) * .62, '#1A1A1A', a=clamp(k * 3))
    if note: B.label(note, 0, 214, 760, P['ink'])

def w_restart(B, d, p, t):
    g, P = B.g, B.P; I = d.get('items') or ['', '', '']; n = len(I); h = min(150, 480 / n)
    for i, s in enumerate(I):
        q = clamp(p * (n + .6) - i * .8 ); y = -h * n / 2 + i * h; off = 0 < q < .95; up = q >= .95
        B.card(-390, y + 8, 780, h - 16, P['panel'] if up or q <= 0 else mix(P['panel'], P['pink'], .22))
        if s: B.label(s, -185, y + h / 2, 330)
        else: [g.rect(-350 + j * 46, y + h / 2 - 26, 24, 52, P['pline'], r=6) for j in range(6)]
        g.rect(10, y + h / 2 - 13, 270, 26, P['psoft'], r=13); g.rect(10, y + h / 2 - 13, 270 * (clamp(q / .95) if off else 1), 26, P['job'] if off else P['good'], r=13)
        g.circle(334, y + h / 2, 24, P['good'] if not off else mix(P['warn'], P['panel'], .5 + .5 * math.sin(t * 9)), P['pline'], 4)

def w_save(B, d, p, t):
    g, P = B.g, B.P; q = clamp(p * 2.2); e = inout(q); on = seg(p, .52, .22, inout)
    for i in range(2):
        r = clamp((p - .42 - i * .1) * 2.6)
        if 0 < r < 1: g.push(); g.move(-195, 90); g.zoom(1, .35); g.circle(0, 0, 130 + 120 * r, None, P['job'], 8, 1 - r); g.pop()
    g.icon('db', -195, 90, 270, P['ink'], fill=P['field2'])
    if q < 1: B.card(-335, lerp(-250, -40, e), 280, 130, P['hi'], a=1 - clamp((q - .8) * 5), stroke=P['hi']); B.label(d.get('what', 'script'), -195, lerp(-185, 25, e), 270, P['onhi'], a=1 - clamp((q - .8) * 5))
    else: B.badge(True, -72, 190, 40, clamp((p - .46) * 7))
    g.line([(-70, 60), (60, 60), (60, 10), (105, 10)], P['ink'], 10, clamp((p - .42) * 5)) if p > .42 else None
    g.rect(110, -62, 280, 144, mix(P['pline'], P['good'], on), P['ink'], 6, 72); g.circle(lerp(184, 316, on), 10, 56, '#FFFFFF', P['ink'], 5)
    B.label(d.get('state', 'Live') if on > .5 else 'Off', 250, 140, 280, P['ink'])

def w_wait(B, d, p, t):
    g, P = B.g, B.P; g.circle(0, -45, 190, P['panel'], P['ink'], 12); c = g.c; a = p * 2 * math.pi
    c.move_to(0, -45); c.arc(0, -45, 160, -math.pi / 2, -math.pi / 2 + max(a, .001)); c.close_path(); g._paint(P['job'], None, 0, .9)
    for i in range(12): s, k = math.sin(i * math.pi / 6), -math.cos(i * math.pi / 6); g.line([(s * 150, -45 + k * 150), (s * 172, -45 + k * 172)], P['pink'], 7)
    b = a * 12; g.line([(0, -45), (150 * math.sin(b), -45 - 150 * math.cos(b))], P['pink'], 8); g.line([(0, -45), (95 * math.sin(a), -45 - 95 * math.cos(a))], P['pink'], 14); g.circle(0, -45, 14, P['pink'])
    B.label(d.get('what', 'Waiting'), 0, 210, 780, P['ink'])

def w_gate(B, d, p, t):
    g, P = B.g, B.P; ok = d.get('outcome', 'caught') == 'caught'; y = 130; q = clamp(p * 1.45)
    if ok: x = lerp(-300, -195, inout(clamp(q * 1.6))) - 34 * pulse(q, .62, .3)
    else: x = lerp(-300, 165, inout(q))
    g.push(); g.move(0, -16); roll = (x + 300) if q < 1 else 0
    g.rect(-400, y, 800, 26, P['ink'], r=13)
    for i in range(9): g.push(); g.move(-360 + i * 90, y + 48); g.rot(roll / 24); g.circle(0, 0, 22, None, P['ink'], 6); g.line([(-14, 0), (14, 0)], P['ink'], 5); g.pop()
    hit = clamp((q - .62) * 5) if ok else 0; user = 0 if ok else clamp((q - .93) * 12)
    if not ok: g.icon('person', 340, 20, 180, P['ink'], fill=mix(P['field2'], P['warn'], user)); 
    g.rect(-18, -126, 36, 256, P['hi'] if ok else mix(P['ink'], P['field'], .55), r=8); g.rect(-66, -150, 132, 50, P['hi'] if ok else mix(P['ink'], P['field'], .55), r=14)
    if ok and .25 < q: g.poly([(-18, -20), (x + 130, y - 112), (x + 130, y - 8)], P['job'], a=.35 * (1 - hit * .5))
    g.circle(0, -125, 15, P['warn'] if hit else '#FFFFFF' if ok else P['field'])
    w = d.get('word', 'requird'); z = TX; ww = g.width(w, z, True, True) + 40
    g.push(); g.move(x, 0); B.card(130 - ww, y - 118, ww, 112); g.text(w, 150 - ww, y - 50, z, P['pink'], True, True)
    g.line([(150 - ww + i * 14, y - 30 + (6 if i % 2 else -2)) for i in range(int((ww - 40) / 14) + 1)], P['warn'], 6); g.pop()
    B.badge(True, 0, -10, 44, hit) if ok else B.badge(False, 340, -100, 42, user)
    g.pop(); r = d.get('result')
    if r: k = max(hit, user); B.label(r, 0, 228, 780, P['ink'], a=k)

def w_slot(B, d, p, t):
    g, P = B.g, B.P; base, mine = d.get('base', 'Product'), d.get('mine', 'Yours')
    if d.get('mode', 'choice') == 'clash':
        g.line([(-300, 20), (-300, 210), (300, 210), (300, 20)], P['ink'], 14); B.card(-276, 40, 552, 146); B.label(base, 0, 113, 520)
        q = clamp(p * 1.3); f = clamp(q * 2.2) ** 2; b = abs(math.sin(max(0, q * 2.2 - 1) * math.pi * 2)) * 46 * (1 - q); yy = lerp(-246, -114, f) - b
        g.push(); g.move(0, yy); g.rot(.05 * math.sin(q * 20) * (1 - q)); B.card(-276, 0, 552, 146, P['job'], stroke=P['job']); B.label(mine, 0, 73, 520, '#1A1A1A'); g.pop()
        B.badge(False, 300, 20, 46, clamp((q - .5) * 6)); return
    B.label(d.get('good', 'Extend'), -205, -215, 380, P['ink']); r = clamp((p - .42) * 2.2); B.label(d.get('bad', 'Replace'), 205, -215, 380, P['ink'], a=clamp(r * 4))
    g.line([(0, -240), (0, 235)], P['line'], 5, dash=[4, 16])
    q = back(clamp(p * 2.6)); B.card(-365, 60, 320, 130); B.label(base, -205, 125, 300); y = lerp(-240, -76, q); g.rect(-245, y + 124, 80, 28, P['job'], r=6); B.card(-365, y, 320, 130, P['job'], stroke=P['job']); B.label(mine, -205, y + 65, 300, '#1A1A1A'); B.badge(True, -52, 60, 42, clamp((p - .3) * 6))
    if r > 0:
        s = inout(clamp(r * 1.3)); g.push(); g.move(205 + 26 * s, lerp(125, 172, s)); g.rot(.16 * s); B.card(-160, -65, 320, 130, a=1 - .55 * s); B.label(base, 0, 0, 300, a=1 - .5 * s); g.pop()
        g.push(); g.move(205, lerp(-240, 0, s)); B.card(-160, -65, 320, 130, P['job'], stroke=P['job'], a=clamp(r * 4)); B.label(mine, 0, 0, 300, '#1A1A1A', a=clamp(r * 4)); g.pop(); B.badge(False, 358, 100, 42, clamp((r - .6) * 5))

def w_chain(B, d, p, t):
    g, P = B.g, B.P; I = d['items']; n = len(I); m = d.get('mine', n - 1); h = 480 / n; q = p * n
    for i, s in enumerate(I):
        y = -240 + i * h + h / 2; k = clamp(q - i); f = P['job'] if i == m else P['panel']
        if i < n - 1: g.line([(0, y + 58), (0, y + h - 62)], P['ink'], 12, clamp((q - i - .7) * 4), head=34) if q - i > .7 else None
        e = back(clamp(k * 2.5)); g.push(); g.move(0, y); g.zoom(lerp(.8, 1, e)); g.rect(-340, -58, 680, 116, f, P['ink'], 5, 58, a=clamp(k * 5)); B.label(s, 0, 0, 560, '#1A1A1A' if i == m else P['pink'], a=clamp(k * 5)); g.pop(); B.badge(True, 340, y, 36, clamp((k - .55) * 4))

def w_form(B, d, p, t):
    g, P = B.g, B.P; (f1, v1), (f2, v2) = d['if'], d['then']; a, b = clamp(p * 4), clamp((p - .5) * 5)
    B.card(-400, -230, 800, 460)
    for y, f, v, k, ok in ((-120, f1, v1, a, 1), (100, f2, v2, b, 0)):
        if g.width(f, TX, True) > 384: raise ValueError(f'form field too long: {f!r}')
        g.text(f, -360, y + 18, TX, P['pink'], True); w = 330
        g.rect(30, y - 56, w, 112, mix(P['panel'], P['job'], .28 * k), P['job'] if k > .3 else P['pline'], 4 + 4 * k, 14); B.label(v, 30 + w / 2, y, w - 16, P['pink'], a=k)
    s = clamp((p - .3) * 5); g.line([(195, -58), (195, 32)], P['job'], 12, s, head=36) if s > 0 else None

def w_scan(B, d, p, t):
    g, P = B.g, B.P; R = max(1, int(d.get('rows', 1000))); r = min(R, int(d.get('read', R))); C, L = 20, 9; N = C * L; share = r / R; hit = 131
    cells = max(1, round(N * share)); lo = 0 if share > .6 else max(0, min(N - cells, hit - cells // 2)); head = lo + cells * clamp(p * 1.15)
    for i in range(N):
        x, y = -396 + i % C * 40, -240 + i // C * 40; on = lo <= i < head; g.rect(x, y, 33, 33, P['job'] if i == hit and on else mix(P['hi'], P['field'], .25) if on else mix(P['line'], P['field'], .45), r=6)
    i = min(N - 1, int(head)); g.rect(-396 + i % C * 40 - 7, -240 + i // C * 40 - 7, 47, 47, None, P['job'], 7, 10)
    B.label(f"{int(r * clamp(p * 1.15)):,} {d.get('what', 'rows read')}", 0, 196, 780, P['ink'])

def w_checks(B, d, p, t):
    g, P = B.g, B.P; I = d['items']; n = len(I); h = min(150, 490 / n); y0 = -h * n / 2
    for i, s in enumerate(I):
        if g.width(s, TX, True) > 620: raise ValueError(f'checks item too long: {s!r}')
        k = clamp(p * (n + .5) - i); y = y0 + i * h + h / 2; B.card(-390, y - h / 2 + 8, 780, h - 16); g.text(s, -350, y + 18, TX, P['pink'], True)
        g.circle(330, y, 36, None, P['pline'], 5); B.badge(True, 330, y, 38, clamp(k * 1.8 - .8))
        if 0 < k < 1: g.rect(-390, y - h / 2 + 8, 780, h - 16, None, P['job'], 10, 16)

def w_pass(B, d, p, t):
    g, P = B.g, B.P; q = inout(clamp(p * 1.8)); ok = clamp((p - .42) * 6)
    g.icon('person', -270, 20, 230, P['ink'], fill=P['field2']); g.icon('person', 270, 20, 230, P['ink'], fill=P['field2'])
    B.label(d.get('from', 'Author'), -250, 200, 290, P['ink']); B.label(d.get('to', 'Reviewer'), 250, 200, 290, P['ink'])
    q = inout(clamp(p * 2.6)) - inout(clamp((p - .62) * 2.7)); x, y = lerp(-105, 105, q), -40 - 90 * math.sin(math.pi * q); g.icon('doc', x, y, 150, P['pink'], fill=P['panel']); B.badge(True, x + 52, y + 62, 38, ok)

def w_tiles(B, d, p, t):
    g, P = B.g, B.P; n, M = d['n'], max(d.get('max', d['n']), 1e-9); q = clamp(p * 1.15); ap = '~' if d.get('approx') else ''
    v = n * q; s = f'{v:,.0f}' if n == int(n) else f'{v:,.1f}'
    if n == int(n) and M <= 60:
        C = 10 if M > 24 else 8 if M > 10 else 5; R = math.ceil(M / C); h = min(280 / R, 720 / C)
        for i in range(int(M)):
            k = clamp(v - i); x, y = (i % C - C / 2) * h, 110 - (i // C) * h; g.rect(x + 5, y - h + 5, h - 10, h - 10, None, P['line'], 3, 10); e = back(k); k and g.rect(x + h / 2 - (h / 2 - 5) * e, y - h / 2 - (h / 2 - 5) * e, (h - 10) * e, (h - 10) * e, P['hi'], r=10)
    else: g.rect(-390, -40, 780, 130, mix(P['line'], P['field'], .5), r=16); g.rect(-390, -40, max(14, 780 * v / M), 130, P['hi'], r=16)
    g.text(ap + s, 0, 226, 104, P['ink'], True, align='r'); g.text(d.get('unit', ''), 24, 222, TX, P['ink'])

def w_signs(B, d, p, t):
    g, P = B.g, B.P; I = d['items']; n = len(I); s = -1 if B.lane == 'a' else 1; h = min(170, 490 / n); y0 = -h * n / 2 + (0 if n == 3 else -10)
    g.rect(-16 - s * 250, y0 - 6, 32, 256 - y0, mix(P['ink'], P['field'], .35), r=6)
    for i, x in enumerate(I):
        k = out3(clamp(p * 4 - i * .7)); y = y0 + i * h + h / 2; e = h / 2 - 10; sx = -s * 330 * (1 - k)
        if k > 0: g.poly([(q * s + sx, y + w) for q, w in ((-385, -e), (320, -e), (396, 0), (320, e), (-385, e))], P['panel'], P['hi'], 6, a=k); B.label(x, -s * 28 + sx, y, 680, lines=2, a=k)

def w_idle(B, d, p, t):
    g, P = B.g, B.P; g.rect(-250, -90, 500, 160, mix(P['ink'], P['field'], .12), r=80)
    for i in range(3): on = p * 3 > i; g.circle(-150 + i * 150, -10, 52, P['job'] if on else mix(P['ink'], P['field'], .45))
    g.rect(-14, 70, 28, 170, mix(P['ink'], P['field'], .12)); 

WORKS = {k[2:]: f for k, f in list(globals().items()) if k.startswith('w_')}

# ---------- film ----------
class Film:
    def __init__(self, story, st, size):
        self.S, self.st, (self.W, self.H) = story, st, size; self.V = self.H > self.W; self.total = story.get('total', story['beats'][-1]['t1'])
        need(isinstance(story.get('lanes'), dict) and {'a', 'b'} <= set(story['lanes']), 'story needs lanes {a:{name}, b:{name}}')
        self.names = {k: story['lanes'][k]['name'] for k in 'ab'}; [need(len(v) <= 18, f'lane name over 18 characters: {v!r}') for v in self.names.values()]
        self.M = story.get('meters', []); need(len(self.M) <= 2, 'at most 2 meters'); [need(len(m['label']) <= 14, f"meter label over 14 characters: {m['label']!r}") for m in self.M]
        self.fin = story.get('finish', 'Done'); need(len(self.fin) <= 6, 'finish over 6 characters'); self.small = 44 if self.V else 34
        self._palettes(); self._compile(); self._dry()

    def _palettes(self):
        s, gr = self.st, self.st['ground']; main, deep, soft, pop = s['main'], s['deep'], s['soft'], s['pop']
        lightP = dict(panel='#FFFFFF', pink='#17202B', pdim='#5C6673', pline='#C3C9D1', psoft='#EDF0F4', good='#2E9E6B', warn='#D9480F')
        darkP = dict(panel=mix(deep, '#FFFFFF', .12), pink='#F4F7FB', pdim='#B4C0CE', pline=mix(deep, '#FFFFFF', .42), psoft=mix(deep, '#FFFFFF', .22), good='#4CC38A', warn='#FF7A45')
        def lane(field, ink, hi, onhi, P): return dict(P, field=hx(field), field2=mix(field, ink, .14), ink=ink, dim=mix(ink, field, .22), line=mix(field, ink, .4), hi=hi, onhi=onhi, job=pop)
        strong = mix(main, deep, .32)
        self.P = {'paper': lambda: (lane(strong, '#FFFFFF', mix(main, '#FFFFFF', .62), deep, lightP), lane(s['bg'], '#16202C', main, '#FFFFFF', lightP)),
                  'tint': lambda: (lane(strong, '#FFFFFF', soft, deep, lightP), lane(soft, deep, main, '#FFFFFF', lightP)),
                  'night': lambda: (lane(mix(deep, main, .42), '#FFFFFF', mix(main, '#FFFFFF', .55), deep, darkP), lane(s['bg'], '#F4F7FB', mix(main, '#FFFFFF', .3), '#10151C', darkP)),
                  'blueprint': lambda: (lane(mix(deep, main, .5), '#FFFFFF', soft, deep, darkP), lane(deep, '#EAF2FF', mix(main, '#FFFFFF', .4), deep, darkP)),
                  'solid': lambda: (lane(mix(deep, main, .18), '#FFFFFF', mix(main, '#FFFFFF', .4), deep, lightP), lane(mix(main, deep, .18), '#FFFFFF', soft, deep, lightP))}[gr]()
        self.P = dict(zip('ab', self.P)); self.spine = '#FFFFFF' if gr == 'solid' else mix(deep, '#000000', .45 if gr != 'night' else .1); self.sink = deep if gr == 'solid' else '#FFFFFF'; self.job = pop

    def _scene(self, b, where):
        w = b.get('work'); need(w in WORKS and w not in ('signs', 'idle'), f'{where}: unknown work {w!r}, use one of {sorted(set(WORKS) - {"signs", "idle"})}')
        l = b.get('label', ''); need(0 < len(l) <= 30, f'{where}: label must have 1-30 characters: {l!r}')
        req = dict(link=('top', 'bottom'), chain=('items',), checks=('items',), form=('if', 'then'), tiles=('n',)).get(w, ()); [need(k in b, f'{where}: work {w} needs {k!r}') for k in req]
        if w == 'write': need(b.get('lines') or b.get('count'), f'{where}: write needs lines or count'); need(len(b.get('lines') or []) <= 5 and all(len(x) <= 30 for x in b.get('lines') or []), f'{where}: at most 5 code lines of 30 characters')
        if w in ('chain', 'checks', 'restart') and 'items' in b: need(1 <= len(b['items']) <= (4 if w == 'checks' else 3), f'{where}: wrong number of items')
        return b

    def _compile(self):
        B = self.S['beats']; need(B and B[0]['kind'] == 'start', 'the first beat must be a start')
        legs = []; steps = []                                    # first pass: stations of every leg, in rail order
        for i, b in enumerate(B):
            k, w = b.get('kind'), f'beat {i} ({b.get("kind")})'; need(k in KEYS, f'{w}: unknown kind, use one of {sorted(KEYS)}')
            if k == 'start': need(0 < len(b.get('job', '')) <= 30, f'{w}: job must have 1-30 characters'); legs.append({'a': [], 'b': [], 't': b['t0'], 'job': b['job']})
            if k in ('step', 'spotlight', 'swap_lead', 'obstacle'): need(b.get('lane') in (('a', 'b', 'both') if k == 'obstacle' else ('a', 'b')), f'{w}: lane must be a or b')
            if k in ('step', 'spotlight') or (k == 'obstacle' and b.get('work')): self._scene(b, w)
            if k == 'obstacle': need(b.get('work') or b.get('a') or b.get('b'), f'{w}: needs a scene')
            if k == 'step':
                L = legs[-1][b['lane']]
                for j, s in enumerate([b] + ([self._scene(b['next'], w)] if 'next' in b else [])):
                    st = dict(label=s['label'], icon=ICON[s['work']], scene=s, t=b['t0'] if not j else (b['t0'] + b['t1']) / 2, beat=i)
                    names = [x['label'] for x in L]; ref = s.get('before') or b.get('before'); need(not ref or ref in names, f'{w}: before={ref!r} is not a station of this lane')
                    L.insert(names.index(ref), st) if ref else L.append(st)
        for L in legs:
            for l in 'ab':
                for j, s in enumerate(L[l]): s['u'] = (j + 1) / len(L[l])
        self.legs = legs; o = 0
        for L in legs: L['o'] = o; L['len'] = max(1, max(len(L['a']), len(L['b'])) / 9); o += L['len'] + .14
        self.fav, self.scroll = Keys(0), Keys(0); self.pos = {'a': Keys(0), 'b': Keys(0)}; self.big = Keys(1); self.sc = {'a': [], 'b': []}; self.hurdles = []; self.met = {l: [Keys(0) for _ in self.M] for l in 'ab'}
        self.starts, self.ties = [], []; leg = -1; U = {'a': 0, 'b': 0}
        def show(l, t, scene, t1): self.sc[l].append((t, scene, t1))
        def go(l, u, t, d=1.1): U[l] = u; self.pos[l].add(t, legs[leg]['o'] + u * legs[leg]['len'], d)
        def target(l, v, w):
            if v == 'finish': return 1
            if v == 'start': return 0
            if isinstance(v, (int, float)): return clamp(v)
            for s in legs[leg][l]:
                if s['label'] == v: return s['u']
            raise ValueError(f'two_lane_race: {w}: no station {v!r} in lane {l}')
        for i, b in enumerate(B):
            t0, t1, k, L = b['t0'], b['t1'], b['kind'], b['t1'] - b['t0']; w = f'beat {i} ({k})'; ln = b.get('lane'); shown = set(); fav = {'a': .8, 'b': -.8}.get(ln, 0)
            if k == 'start':
                leg += 1; self.starts.append((t0, max(t0 + min(1.2, L * .5), t1 - 1.0) if L < 14 else t0 + 13, b)); te = self.starts[-1][1]; self.scroll.add(t0, legs[leg]['o'], 1.0); idle = dict(work='idle', label='On the start line')
                if leg == 0: self.big.add(te, 0, .8)
                for l in 'ab':
                    go(l, 0, t0, .9); show(l, te, idle, t1); shown.add(l)
                    for m, K in zip(self.M, self.met[l]): K.add(t0, 0, .5)
            if k == 'step':
                S = [s for s in legs[leg][ln] if s['beat'] == i]; S.sort(key=lambda s: s['t'])
                for s in S:
                    show(ln, s['t'], s['scene'], S[1]['t'] if len(S) > 1 and s is S[0] else t1)
                    if not b.get('plan') and ln not in b.get('run', {}): go(ln, s['u'], s['t'] + .3, min(1.6, max(.4, (t1 - s['t']) * .5)))
                    for m, K in zip(self.M, self.met[ln]):
                        if m.get('auto') == 'steps': K.add(s['t'] + .2, K.last + 1, .4)
                shown.add(ln)
            if k in ('spotlight', 'obstacle'):
                for l in ('ab' if ln == 'both' else ln):
                    if b.get('work'): show(l, t0, b, t1); shown.add(l)
                if k == 'spotlight': fav = {'a': 1, 'b': -1}[ln]
                else:
                    for l in ('ab' if ln == 'both' else ln):
                        n = len(legs[leg][l]) or 4; u = U[l] + .55 / n if U[l] < .999 else 1 - .45 / n; hu = legs[leg]['o'] + u * legs[leg]['len']; self.hurdles.append([l, hu, t0, t0 + L * .7 if b.get('clear') else None])
                        near = min(u, 1) - .16 / n; go(l, near, t0 + .35, .55); go(l, near - .2 / n, t0 + .95, .5)
            if k == 'counter':
                need(all(isinstance(b.get(x), (int, float)) for x in 'ab') and 0 < len(b.get('name', '')) <= 24, f'{w}: needs name and numbers a, b')
                for l in 'ab': show(l, t0, dict(work='tiles', label=b['name'], n=b[l], max=max(b['a'], b['b']), unit=b.get('unit', ''), approx=b.get('approx')), t1); shown.add(l)
            if k == 'swap_lead':
                fav = -fav * .0; o = 'b' if ln == 'a' else 'a'
                if 'run' not in b and U[ln] <= U[o]: hi, lo = U[o], U[ln]; hi, lo = (hi, lo) if hi - lo > .05 else (min(1, hi + .15), max(0, lo - .1)); go(ln, hi, t0 + L * .3, 1.2); go(o, lo, t0 + L * .3, 1.0)
            if k == 'tie': need(0 < len(b.get('label', '')) <= 28, f'{w}: label must have 1-28 characters'); self.ties.append((t0, t1, b)); [go(l, 1, t0, .8) for l in 'ab']
            if k == 'verdict':
                for l in 'ab':
                    need(isinstance(b.get(l), list) and 1 <= len(b[l]) <= 3, f'{w}: {l} needs 1-3 conditions'); show(l, t0, dict(work='signs', label=b.get(l + '_title', f'Choose {self.names[l]} when')[:36], items=b[l]), t1); shown.add(l)
                    if l not in b.get('run', {}): go(l, 1, t0, .9)
            else:
                for l in 'ab':
                    if isinstance(b.get(l), dict): show(l, t0, self._scene(b[l], w + ' ' + l), t1); shown.add(l)
            for l, v in b.get('run', {}).items():
                u = target(l, v, w); back_ = u < U[l]; ts = t0 + (min(1.0, L * .3) if not back_ else L * .55); d = min(1.6, max(.5, L * .5)); go(l, u, ts, d)
                for h in self.hurdles:
                    if h[0] == l and h[3] is None and legs[leg]['o'] + u * legs[leg]['len'] > h[1]: h[3] = ts + d * .3
                if l not in shown and 0 < u and not back_:       # the bay replays the step the runner is on
                    s = min(legs[leg][l], key=lambda s: abs(s['u'] - u), default=None)
                    if s and s['t'] < t0 and self.sc[l] and self.sc[l][-1][1] is not s['scene']: show(l, t0, s['scene'], t1)
            for l in 'ab':
                A = dict(b.get('add', {}) if l == ln else {}, **b.get('add_' + l, {}))
                for m, K in zip(self.M, self.met[l]):
                    if m['id'] in A: K.add(t0 + .3, K.last + A[m['id']], min(3.5, max(.4, L * .6)), lambda p: p)
                need(all(x in [m['id'] for m in self.M] for x in A), f'{w}: add names an unknown meter')
            if 'favour' in b: fav = {'a': 1, 'b': -1, 'both': 0}[b['favour']]
            self.fav.add(t0, fav, .9)
            f = max(U['a'], U['b']) if ln is None else U[ln if ln in 'ab' else 'a']; x = legs[leg]
            if k == 'step': f = max(s['u'] for s in legs[leg][ln] if s['beat'] == i)
            if x['len'] > 1 and k != 'start': self.scroll.add(t0 + .2, x['o'] + clamp(f * x['len'] - .6, 0, x['len'] - 1), 1.0)
        self.peak = [max([1e-9] + [v[1] for l in 'ab' for v in self.met[l][i].V]) for i in range(len(self.M))]
        self.scT = {l: [x[0] for x in self.sc[l]] for l in 'ab'}

    def _dry(self):
        g = G(self.W, self.H, .5)
        for i, b in enumerate(self.S['beats']):
            for q in (.3, .97):
                try: self.draw(g, lerp(b['t0'], b['t1'], q))
                except (ValueError, KeyError, TypeError) as e: raise ValueError(f'two_lane_race: beat {i} ({b["kind"]}): {e}') from e
        for m in self.M: need(g.width(m['label'], self.small) <= (360 if self.V else 265), f"meter label too wide: {m['label']!r}")

    # geometry: s = 0 (start) .. 1 (finish) along the visible spine; off < 0 is lane a
    def geo(self, t):
        f = self.fav.at(t); lean = clamp((self.pos['a'].at(t) - self.pos['b'].at(t)) * 1.2, -1, 1)
        return (980 + f * 34, lean * 15) if self.V else (960 + f * 250, lean * 26)
    def pt(self, q, s, off=0):
        c, lean = q
        if self.V: x = lerp(90, 915, s); return x, c + lean * (x - 540) / 540 + off
        y = lerp(935, 235, s); return c + lean * (540 - y) / 540 + off, y
    def bay(self, l, q):
        """(x, y, w, h) of a lane's free area."""
        c = q[0]
        if self.V: return (60, 150, 960, c - 88 - 150) if l == 'a' else (60, c + 100, 960, 1812 - c - 100)
        return (60, 112, c - 104 - 60, 880) if l == 'a' else (c + 104, 112, 1860 - c - 104, 880)

    def draw(self, g, t):
        q = self.geo(t); g.clear(self.P['b']['field']); W, H = self.W, self.H; c, lean = q
        A = [(0, 0), (W, 0), (W, c + lean), (0, c - lean)] if self.V else [(0, 0), (c + lean, 0), (c - lean, H), (0, H)]
        g.poly(A, self.P['a']['field']); sc = self.scroll.at(t); cover = max([seg(t, t0 if i else -1, .5) * (1 - seg(t, te, .7, inout)) for i, (t0, te, _) in enumerate(self.starts)])
        tie = max([0] + [seg(t, a, .4) * (1 - seg(t, b, .4)) for a, b, _ in self.ties])
        self._marks(g, q, sc)
        for l in 'ab': self._lane(g, l, q, t, max(cover, tie * .85))
        self._spine(g, q, sc, t, cover); self._job(g, q, sc, t)
        for a, b, d in self.ties:
            if a <= t < b + .4: self._photo(g, a, b, d, t)

    def _marks(self, g, q, sc):
        """Lane lines parallel to the track: they slide back as the race moves on to new ground."""
        for L in self.legs[1::2]:                                # every other stretch runs over darker ground
            for l, s in (('a', -1), ('b', 1)):
                (x0, y0), (x1, y1) = self.pt(q, clamp(L['o'] - .07 - sc, -1, 2)), self.pt(q, clamp(L['o'] + L['len'] + .07 - sc, -1, 2)); far = 3000 * s
                g.poly([(x0, y0), (x1, y1), (x1, y1 + far), (x0, y0 + far)] if self.V else [(x0, y0), (x1, y1), (x1 + far, y1), (x0 + far, y0)], self.P[l]['ink'], a=.07)
        for l, s in (('a', -1), ('b', 1)):
            P = self.P[l]; col = mix(P['field'], P['ink'], .075)
            for n in range(int(sc * 16) - 5, int(sc * 16) + 24):
                ln = 3000 if n % 4 == 0 else 46; a = self.pt(q, n / 16 - sc, s * 76); b = (a[0], a[1] + s * ln) if self.V else (a[0] + s * ln, a[1]); g.line([a, b], col if ln > 99 else mix(P['field'], P['ink'], .2), 3)

    def _lane(self, g, l, q, t, cover):
        P = self.P[l]; x, y, w, h = self.bay(l, q); V = self.V; big = self.big.at(t); name = self.names[l]; fz = 46
        z0 = min(130, (w - 10) / max(g.width(name, 100, True) / 100, .1)) if not V else min(112, 940 * 100 / g.width(name, 100, True)); z = lerp(fz, z0, big); nw = g.width(name, 100, True) * z / 100
        hx0 = x if V else x + w / 2 - nw / 2; bx, by = (x + w / 2 - nw / 2, y + (150 if not V else 190)); ny = y + 62
        if V and l == 'b': by = y + 500 if h > 600 else y + h * .7
        g.text(name, lerp(hx0, bx, big), lerp(ny, by, big), z, P['ink'], True)
        a = (1 - cover) * (1 - big)
        if a <= .01: return
        mh = (90 if V else 104) if self.M else 0; top = y + 150; bh = h - 150 - mh - (14 if V else 26); k = min(w / (BW + 12), bh / (BH + 10), 1.3); cx, cy = x + w / 2, top + bh / 2
        i = bisect.bisect_right(self.scT[l], t) - 1
        if i >= 0:
            t0, S, t1 = self.sc[l][i]
            if i and t - t0 < .3 and self.sc[l][i - 1][1]['work'] != 'idle':        # the finished step folds into the track
                e = inout(clamp((t - t0) / .3)); tx, ty = self.pt(q, clamp(self.pos[l].at(t) - self.scroll.at(t)), 0); self._work(g, l, i - 1, t0, lerp(cx, tx, e), lerp(cy, ty, e), k * lerp(1, .08, e), P, a * (1 - e), t)
            e = out3(clamp((t - t0 - .2) / .4)) if i else 1
            if e > 0:
                self._work(g, l, i, t, cx, cy, k * lerp(.86, 1, e), P, a * e, t); s = S['label']; z = 60
                while g.width(s, z, True) > w and z > self.small: z -= 1
                L = g.wrap(s, z, w + 1, True); need(len(L) == 1, f'label too long: {s!r}'); g.text(s, cx if not V else x, y + 130, z, P['ink'], True, align='c' if not V else 'l', a=a * e)
        for i, m in enumerate(self.M):
            v = self.met[l][i].at(t); mw = w / len(self.M); mx = x + i * mw; n = f"{m.get('approx', '') if v > 0 else ''}{v:,.0f}" + m.get('unit', '')
            by = y + h - (18 if V else 22); r = clamp(v / self.peak[i])
            if V: nw = g.text(n, mx, by - 8, 72, P['ink'], True, a=a); g.text(m['label'], mx + nw + 16, by - 10, 44, P['ink'], a=a)
            else: g.text(n, mx, by - 42, 72, P['ink'], True, a=a); g.text(m['label'], mx, by, 34, P['ink'], a=a); nw = g.width(n, 72, True)
            bx = mx if V else mx + nw + 18; bw = mw - 30 if V else mw - nw - 48; yy = by + 6 if V else by - 78
            g.rect(bx, yy, bw, 14, mix(P['field'], P['ink'], .2), r=7, a=a); g.rect(bx, yy, bw * r, 14, P['job'], r=7, a=a)

    def _work(self, g, l, i, t, cx, cy, k, P, a, now):
        t0, S, t1 = self.sc[l][i]; nxt = self.sc[l][i + 1][0] if i + 1 < len(self.sc[l]) else self.total; L = min(t1, nxt) - t0; b = clamp(L - 1.5, .55 * min(L, 1.6), 6.5); x = t - t0 - .2; p = clamp(x / b)
        P2 = b + 7.5                                             # a long beat runs the mechanism again
        if x > P2 and S['work'] not in ('signs', 'idle', 'write') and nxt - t0 > 14:
            m = x % P2; n = int(x / P2)
            if (n + 1) * P2 < nxt - t0 or m < P2: p = 1 - m / .5 if m < .5 else clamp((m - .5) / b)
        if S['work'] == 'gate' and p >= 1: now = t0
        if S['work'] == 'idle': p = clamp((t - t0) / max(.5, nxt - t0 - .5))        # the lights count down to this lane's first move
        fade = a < .99
        if fade: g.group()
        g.push(); g.move(cx, cy); g.zoom(k); WORKS[S['work']](Bay(g, P, k, l, self.small, min(1010, self.bay(l, self.geo(t))[2] / k)), S, p, now); g.pop()
        if fade: g.ungroup(a)

    def _spine(self, g, q, sc, t, cover):
        V = self.V; hw = 76; e0, e1 = self.pt(q, -.6), self.pt(q, 1.5); d = (0, hw) if V else (hw, 0)
        g.poly([(e0[0] - d[0], e0[1] - d[1]), (e1[0] - d[0], e1[1] - d[1]), (e1[0] + d[0], e1[1] + d[1]), (e0[0] + d[0], e0[1] + d[1])], self.spine)
        rail = mix(self.spine, self.sink, .3)
        for s in (-37, 37): g.line([self.pt(q, -.3, s), self.pt(q, 1.4, s)], rail, 6)
        for n in range(len(self.legs)):                          # chequered line at the end of every stretch
            s = self.legs[n]['o'] + self.legs[n]['len'] - sc
            if -.3 < s < 1.3:
                for i in range(8):
                    for j in range(2):
                        x, y = self.pt(q, s, 0); u = -76 + i * 19; v = 40 + j * 15; col = '#FFFFFF' if (i + j) % 2 else '#15181D'
                        g.rect(x + v, y + u, 15, 19, col) if V else g.rect(x + u, y - v - 15, 19, 15, col)
        x, y = self.pt(q, 1, 0); s = self.legs[max(0, sum(L['t'] <= t for L in self.legs) - 1)]; fs = s['o'] + s['len'] - sc
        if .9 < fs < 1.1 and not V: g.text(self.fin, x, self.pt(q, fs)[1] - 84, 44, self.sink, True, align='c')
        if .9 < fs < 1.1 and V: tx, ty = self.pt(q, fs); g.push(); g.move(tx + 98, ty + 4); g.rot(-math.pi / 2); g.text(self.fin, 0, 6, 44, self.sink, True, align='c'); g.pop()
        for l, off in (('a', -37), ('b', 37)):
            P = self.P[l]; w = self.pos[l].at(t); s0 = self.legs[max(0, sum(L['t'] <= t for L in self.legs) - 1)]['o']
            if w - s0 > .004: g.line([self.pt(q, s0 - sc, off), self.pt(q, w - sc, off)], self.job, 12)
            for L in self.legs:
                for x in L[l]:
                    s = L['o'] + x['u'] * L['len'] - sc
                    if not -.12 < s < 1.12 or t < L['t'] + .4: continue
                    X, Y = self.pt(q, s, off); k = back(clamp((t - x['t'] - .1) / .4)); passed = w >= L['o'] + x['u'] * L['len'] - .004
                    if t < x['t'] + .1: g.circle(X, Y, 10, self.spine, rail, 5); continue
                    g.circle(X, Y, 29 * k, self.job if passed else self.spine, self.job if passed else self.sink, 4); g.icon(x['icon'], X, Y, 29, '#1A1A1A' if passed else self.sink, clamp(k))
            for hl, u, ta, tc in self.hurdles:
                s = u - sc
                if hl != l or not -.05 < s < 1.05 or t < ta: continue
                fall = seg(t, tc, .5) if tc else 0
                if fall >= 1: continue
                X, Y = self.pt(q, s, off); g.push(); g.move(X, Y - (0 if V else 90 * (1 - out3(clamp((t - ta) / .35))))); g.rot((math.pi / 2 if V else 0) + fall * 1.4); g.push(); g.clip_rrect(-36, -11, 72, 22, 6); g.rect(-36, -11, 72, 22, '#FFFFFF', a=1 - fall)
                for j in range(-3, 4): g.poly([(j * 24, 11), (j * 24 + 12, 11), (j * 24 + 24, -11), (j * 24 + 12, -11)], '#C93A0B', a=1 - fall)
                g.pop(); g.pop()
        if cover < .98:
            lead = self.pos['a'].at(t) - self.pos['b'].at(t)
            for l, off in (('a', -37), ('b', 37)):
                X, Y = self.pt(q, self.pos[l].at(t) - sc, off); r = (34 + (4 if (lead if l == 'a' else -lead) > .02 else 0)) * (1 - cover); v = self.pos[l].at(t + .05) - self.pos[l].at(t - .05)
                for j in range(3):
                    if abs(v) > .004: X2, Y2 = self.pt(q, self.pos[l].at(t) - sc - (j + 1) * .035 * math.copysign(1, v), off); g.circle(X2, Y2, r * (.8 - .18 * j), self.job, a=.4 - .1 * j)
                g.circle(X, Y, r, self.job, '#FFFFFF' if self.spine != '#FFFFFF' else '#15181D', 6); g.icon(self.S.get('icon', 'doc'), X, Y, r, '#1A1A1A')

    def _job(self, g, q, sc, t):
        """The shared job: a card at the start, then a tag above the track while its two copies race."""
        V = self.V; i = max(0, sum(s[0] <= t for s in self.starts) - 1); t0, te, b = self.starts[i]; e = seg(t, te, .8, inout); o = (seg(t, t0, .5) if i else lerp(.92, 1, seg(t, 0, .6))); k = o * (1 - e)
        form = b.get('form'); z = 40 if not V else 46; tw = g.width(b['job'], z, True) + 64; px = 540 if V else clamp(q[0], tw / 2 + 40, self.W - tw / 2 - 40)
        cw, ch = (900, 610 if form else 190) if not V else (940, 660 if form else 230); cx, cy = (540, 980) if V else (960, 640 if form else 620)
        w, h = lerp(tw, cw, k), lerp(74, ch, k); x, y = lerp(px, cx, k), lerp(92 if V else 58, cy, k)
        if k > .02: g.shadow(x - w / 2, y - h / 2, w, h, 24, .25 * k)
        g.rect(x - w / 2, y - h / 2, w, h, '#FFFFFF', self.job, 5, lerp(37, 28, k)); zz = lerp(z, min(60, 60 * 800 / max(1, g.width(b['job'], 60, True))), k); g.text(b['job'], x, lerp(y + z * .36, y - h / 2 + 92 if form else y + 20, k), zz, '#17202B', True, align='c')
        if form and k > .5:
            P = dict(self.P['b'], panel='#FFFFFF', pink='#17202B', pline='#C3C9D1'); g.group(); g.push(); g.move(x, y + 62 * k); g.zoom(k); WORKS['form'](Bay(g, dict(P, pline='#FFFFFF' if False else P['pline']), 1, 'a', self.small), form, clamp((t - t0 - .4) / max(.6, (te - t0) * .95)), t); g.pop(); g.ungroup(clamp(k * 2 - 1))
        if 0 < e < 1 or (i == 0 and 0 < e < 1):                  # one job, two copies
            for l, off in (('a', -37), ('b', 37)): X, Y = self.pt(q, self.pos[l].at(t) - sc, off); g.circle(lerp(cx + off * 5, X, e), lerp(cy, Y, e), 34, self.job, '#FFFFFF', 6, a=clamp(e * 4))
        if self.S.get('invented') and not V: g.text('Invented data', self.W - 60, 74, 34, self.P['b']['ink'], align='r')
        if self.S.get('invented') and V: g.text('Invented data', 1020, 1868, 44, self.P['b']['ink'], align='r')

    def _photo(self, g, a, b, d, t):
        """Photo finish: a slit scans across and develops the picture of the line."""
        V = self.V; k = seg(t, a + .5, .4) * (1 - seg(t, b, .35)); 
        if k <= 0: return
        w, h = (960, 760) if V else (1300, 560); cx, cy = self.W / 2, 980 if V else 570; g.push(); g.move(cx, cy); g.zoom(lerp(.7, 1, k)); g.group(); x0, y0 = -w / 2, -h / 2
        g.shadow(x0, y0, w, h, 10, .3); g.rect(x0, y0, w, h, '#FFFFFF', r=10); fh = h - 150; g.rect(x0 + 24, y0 + 24, w - 48, fh, '#15181D'); p = clamp((t - a - .8) / max(.5, min(2.2, (b - a) * .45))); sx = x0 + 24 + (w - 48) * p
        g.push(); g.clip_rrect(x0 + 24, y0 + 24, (w - 48) * p + .1, fh)
        line = w * .34
        for i in range(26): g.rect(x0 + 24 + i * w / 26, y0 + 24, w / 52, fh, '#FFFFFF', a=.05)
        for i, l in enumerate('ab'):
            yy = y0 + 24 + fh * (.27 + .46 * i); gap = clamp(d.get(l + '_gap', 0)); X = line - 62 - gap * w * .36; z = 50
            for j in range(5): g.rect(X - 90 - j * 62, yy - 26 + j * 5, 44, 52 - j * 10, self.job, r=10, a=.4 - .07 * j)
            g.circle(X, yy, 60, self.job, '#FFFFFF', 7); g.icon(self.S.get('icon', 'doc'), X, yy, 62, '#1A1A1A'); s = d.get(l) or self.names[l]
            need(g.width(s, z, True) < X - 90 - x0 - 40 or gap < .5, f'photo text too long: {s!r}'); g.rect(x0 + 40, yy - 104, g.width(s, z, True) + 32, 62, '#15181D', a=.85); g.text(s, x0 + 56, yy - 56, z, '#FFFFFF', True)
        for j in range(int(fh / 20) + 1): g.rect(line, y0 + 24 + j * 20, 14, 20, '#FFFFFF' if j % 2 else '#C93A0B')
        g.pop()
        if p < 1: g.rect(sx - 5, y0 + 10, 10, fh + 28, self.job)
        g.text(d['label'], 0, y0 + h - 44, 64, '#17202B', True, align='c', a=clamp(p * 4 - 3)); g.ungroup(clamp(k * 1.5)); g.pop()

def make(story, style, size): return Film(story, style, size)
