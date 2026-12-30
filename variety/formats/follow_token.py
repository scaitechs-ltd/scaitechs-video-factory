"""Follow the Token: one record, a paper ticket, rides a track through a world much larger than the screen.

The camera travels with it. Every stop is a different machine which changes the ticket for good: a value is rewritten,
a stamp lands, it is refused, sent round again, copied, compared, filed. The track fills behind it, the ticket collects
one punch mark per stop, and the small map (top right) shows where on the route we are.

Story level data:
  "token": {"id": "Work order 10482", "icon": "wrench", "fields": [["Site", "NORTH"], ...1 to 5...], "from": "Partner"}
Any text in the narration can trigger a step: wherever a field below is a list, an entry may carry "on": "exact words"."""
import math
from variety import core
from variety.core import clamp, lerp, seg, inout, out3, back, mix, hx, along, point_at
from variety.story import norm

NAME, TITLE, VERTICAL = 'follow_token', 'Follow the Token', False
KINDS = {
    'overview':  'camera pulls back over the route. spots: [{name of a stop, on}] up to 4, ringed one by one',
    'station':   'the ticket goes through a machine. name<=24, icon, note<=26, stamp<=12, tone good|warn|main, set {field: value<=10}, act_on',
    'gate':      'a barrier lifts when every check is ticked. name<=24, checks: 1-4 texts<=20 or {text, on}, stamp<=12',
    'queue':     'the ticket waits its turn. name<=24, ahead 1-4, stuck<=22 (reason: the first one blocks the line)',
    'transform': 'a print head rewrites fields. name<=24, set {field: value<=10} 1-3 fields, note<=26',
    'branch':    'the track divides. name<=24, options: 2-3 of {label<=18, items: up to 2 texts<=22, on}, take: index, go_on',
    'reject':    'refused and sent down to a holding bay. name<=18, icon, code<=5, reason<=22, to<=26, items: up to 4 texts<=16 or {text, on}, drop_on',
    'retry':     'laps of a loop. name<=18, tries: 1-4 of {result<=12, wait<=6 characters, length: number, on}, stop<=24 (the loop is barred) or ends open, stop_on',
    'person':    'a named role edits the ticket by hand. role<=22, field, to<=10, log<=20, others<=16 (people without the right), edit_on, log_on',
    'split':     'the ticket is copied. name<=24, parts: 2-3 labels<=14, twin: true keeps the copy travelling behind the ticket, act_on',
    'compare':   'key and value checked against the record held. name<=24, key: 1-2 field names or "id", field, held<=10, arrivals: 1-2 of {value<=10, verdict apply|ignore, note<=22, on}',
    'inspect':   'close-up of the ticket. look: 1-4 of {field or "id", note<=22, on}',
    'store':     'filed in the database. name<=24, cols: 1-2 field names, rows: up to 3 of [id, value, value], note<=26',
}
TRAITS = dict(stage='continuous world', camera='follow', motion='path', opening='route draws itself, then dive', transition='camera')

TW, HEAD, ROW, FOOT = 560, 96, 58, 84      # ticket geometry
PITCH, ROWP = 2100, 1720                   # distance between stops, and between the rows of the route
VIEWS = ('overview', 'inspect')

def lum(c): r, g, b, _ = hx(c); return .2126 * r ** 2.2 + .7152 * g ** 2.2 + .0722 * b ** 2.2
def on(c, a, b):
    """Whichever of a and b reads better on colour c."""
    k = lambda x: (max(lum(x), lum(c)) + .05) / (min(lum(x), lum(c)) + .05)
    return a if k(a) >= k(b) else b

class Pal:
    """Roles of this format, worked out from the engine style so that all five grounds hold."""
    def __init__(s, st):
        g = st['ground']; m, d = st['main'], st['deep']; dark = g in ('night', 'blueprint')
        s.bg, s.ink, s.dim, s.pop = st['bg'], st['ink'], st['dim'], st['pop']
        s.band = mix(s.bg, d if g == 'solid' else m, .16 if g == 'solid' else .07); s.pad = mix(s.bg, d if g == 'solid' else m, .32 if g == 'solid' else .15 if not dark else .2)
        s.rail = mix(s.bg, mix(m, '#FFFFFF', .5) if dark else '#FFFFFF' if g != 'paper' else m, .4 if dark else .34 if g == 'solid' else .8 if g == 'tint' else .26); s.tie = mix(s.rail, d if not dark else '#FFFFFF', .28)
        s.full = d if g == 'solid' else mix(m, '#FFFFFF', .18) if dark else m
        s.body = d if g == 'solid' else mix(m, d, .25) if dark else m; s.bodyd = mix(s.body, '#000000', .28)
        s.onbody = on(s.body, '#FFFFFF', d); s.softbody = mix(s.onbody, s.body, .22)
        s.panel = st['panel']; pl = lum(s.panel) > .4; s.pink = d if pl else st['ink']; s.pdim = mix(s.pink, s.panel, .32); s.pline = mix(s.pink, s.panel, .78)
        s.pgood, s.pwarn = ('#1F7F54', '#C53F0A') if pl else (st['good'], st['warn'])
        s.good, s.warn = st['good'], st['warn']; s.paper, s.deep, s.main = '#FFFFFF', d, m; s.ponpop = on(s.pop, d, '#FFFFFF')
        s.tgood, s.twarn = '#1F7F54', '#C53F0A'
    def tone(s, k): return {'good': s.tgood, 'warn': s.twarn}.get(k, s.main if lum(s.main) < .3 else s.deep)

class Stop:
    """One place on the route. Local x runs along the direction of travel (L mirrors it); text is never mirrored."""
    icon0 = 'gear'
    def __init__(s, F, b, i, cx, cy, d):
        s.F, s.b, s.i, s.cx, s.cy, s.d = F, b, i, cx, cy, d; s.name = b.get('name') or b.get('role') or ''; s.icon = b.get('icon', s.icon0)
        s.t0, s.t1, s.keys, s.ev, s.folds, s.z, s.view = b['t0'], b['t1'], [], [], [], .92, (0, -40); s.shots = []; s.u0 = 0
        s.track = [s.P(-620, 0), s.P(620, 0)]; s.base = None; s.A = s.E = 0; s.outside = None
        s.shape()
        s.track_len = s.length(s.track)
    def P(s, x, y): return (s.cx + s.d * x, s.cy + y)
    def L(s, x): return s.d * x
    @staticmethod
    def length(p): return sum(math.dist(p[k], p[k + 1]) for k in range(len(p) - 1))
    def ux(s, x): return clamp((x - (s.track[0][0] - s.cx) * s.d) / ((s.track[-1][0] - s.track[0][0]) * s.d))   # straight tracks only
    def shape(s): pass
    def plan(s): pass
    def go(s, t, u, d=1.0, ease=inout): s.keys.append((t, max(d, .05), u, ease)); s.ev.append(t + d)
    def u(s, t):
        v = s.u0
        for a, d, k, e in s.keys:
            if t < a: break
            v = lerp(v, k, e(clamp((t - a) / d)))
        return v
    def pos(s, t): return point_at(s.track, s.u(t))
    def fold(s, t):
        v = 0.0
        for a, k in s.folds: v = lerp(v, k, seg(t, a, .4, inout))
        return v
    def step(s, n, lo=None, hi=None, most=3.6):
        lo = s.A + .25 if lo is None else lo; hi = s.E if hi is None else hi; w = min(most, max(.12, (hi - lo - .9) / max(n, 1))); return [lo + w * k for k in range(n)]
    def times(s, items, lo=None, hi=None):
        T = s.step(len(items), lo, hi); out = []
        for k, it in enumerate(items):
            c = s.F.cue(s.b, it.get('on')) if isinstance(it, dict) else None
            t = min(max(c, s.A) if c is not None else T[k], max(s.A, s.E - .4)); out.append(max(t, out[-1] + .12) if out else t)
        s.ev += out; return out
    def at(s, key, default):
        c = s.F.cue(s.b, s.b.get(key)); v = default if c is None else min(max(c, s.A), max(s.A, s.E - .4)); s.ev.append(v); return v
    def pad(s, g):
        P = s.F.p; k = s.i % 3
        if k == 0: g.rect(-760, -520, 1520, 940, P.pad, r=60)
        elif k == 1: g.circle(0, -30, 560, P.pad); g.rect(-780, -210, 1560, 420, P.pad, r=210)
        else: g.poly([(-820, 340), (-560, -520), (820, -520), (560, 340)], P.pad)
    def back(s, g, t): pass
    def front(s, g, t): pass
    # shared drawing
    def sign(s, g, x, y, text, icon=None, size=50):
        P = s.F.p; w = g.width(core.house(text), size, True); k = 76 if icon else 0
        if icon: g.icon(icon, x - (w + k) / 2 + 28, y - 18, 56, P.ink)
        g.text(text, x - (w + k) / 2 + k, y, size, P.ink, True)
    def block(s, g, x, y, w, h, r=30, fill=None):
        P = s.F.p; g.shadow(x, y, w, h, r, a=.2); g.rect(x, y, w, h, fill or P.body, r=r)

class Origin(Stop):
    icon0 = 'person'
    def shape(s): s.track = [s.P(0, 0), s.P(420, 0)]; s.z = 1.0; s.view = (0, -30)
    def back(s, g, t):
        P = s.F.p
        g.circle(0, 0, 400, P.pad); g.circle(0, 0, 400, None, P.full, 14)
        if s.name: s.sign(g, 0, -278, s.name, size=48)

class Station(Stop):
    icon0 = 'server'
    def shape(s): s.track = [s.P(-545, 0), s.P(545, 0)]; s.view = (0, -50)
    def plan(s):
        a = s.at('act_on', s.A + .15); s.a = a; s.d_ = clamp((s.E - a) * .45, .4, 1.7); s.go(a, 1, s.d_)
        m = a + s.d_ * .62
        for k, v in (s.b.get('set') or {}).items(): s.F.change(k, v, a + s.d_ + .15, s)
        s.F.stamp(s.b.get('stamp'), s.b.get('tone', 'main'), a + s.d_ + .1, s); s.m = m
    def front(s, g, t):
        P = s.F.p; s.block(g, -230, -460, 460, 740, 36); g.rect(-230, 190, 460, 90, P.bodyd, r=36)
        g.icon(s.icon, 0, -320, 170, P.onbody); g.para(s.name, -205, -210, 410, 50, P.onbody, True, align='c', max_lines=2, min_size=40)
        g.circle(0, 60, 82, P.bodyd); q = seg(t, s.a + s.d_ * .15, s.d_ * .7, inout)
        if q > 0: g.arc(0, 60, 60, -math.pi / 2, -math.pi / 2 + 2 * math.pi * q, P.pop, 18)
        if q >= 1: g.icon('tick', 0, 60, 56, P.onbody, seg(t, s.a + s.d_ * .85, .3))
        if s.b.get('note'): g.text(s.b['note'], 0, 365, 44, P.ink, align='c', a=seg(t, s.a + s.d_, .4))

class Gate(Stop):
    icon0 = 'lock'
    def shape(s): s.track = [s.P(-350, 0), s.P(500, 0)]; s.view = (0, -100); s.C = [c if isinstance(c, dict) else {'text': c} for c in s.b['checks']]
    def plan(s):
        s.T = s.times(s.C, hi=s.E - .8); s.o = min(s.T[-1] + .55, max(s.T[-1] + .15, s.E - 1.4)); s.go(s.o + .25, 1, clamp(s.E - s.o - 1.2, .4, 1.1)); s.F.stamp(s.b.get('stamp'), 'good', s.keys[-1][0] + s.keys[-1][1], s)
    def front(s, g, t):
        P = s.F.p; n = len(s.C); two = n > 2; rows = 2 if two else 1; h = 104 + rows * 88 + 14; top = -258 - h
        x = s.L(75); up = seg(t, s.o, .5, inout); y1 = 260 - up * 500
        g.rect(x - 34, -270, 68, 560, P.bodyd, r=10); g.rect(x - 20, -270, 40, y1 + 270, P.warn if up < .5 else P.good, r=8)
        for k in range(5):
            yy = -200 + k * 100 - up * 500
            if yy > -262: g.poly([(x - 20, yy), (x + 20, yy - 34), (x + 20, yy + 4), (x - 20, yy + 38)], '#FFFFFF', a=.85)
        s.block(g, -620, top, 1240, h, 26); g.icon(s.icon, -560, top + 56, 54, P.onbody); g.text(s.name, -510, top + 74, 50, P.onbody, True)
        for k, c in enumerate(s.C):
            row, q = divmod(k, 2); cw = 1200 if n == 1 or (n == 3 and k == 2) else 600; bx = -600 + q * 600; by = top + 104 + row * 88; p = seg(t, s.T[k], .35, back); full = seg(t, s.T[k], .25)
            sz = 44
            while g.width(c['text'], sz, True) > cw - 100 and sz > 37: sz -= 1
            g.rect(bx + 6, by, cw - 12, 76, mix(P.bodyd, P.paper, full), r=14); g.circle(bx + 46, by + 38, 22, None, mix(P.softbody, P.tgood, full), 4)
            g.icon('tick', bx + 46, by + 38, 34, P.tgood, p); g.text(c['text'], bx + 80, by + 54, sz, mix(P.softbody, P.deep, full), True)

class Queue(Stop):
    icon0 = 'clock'
    def shape(s):
        s.n = int(s.b['ahead']); s.first = 120; s.wall = s.first + 215 * (s.n - 1) + 125
        s.end = s.wall - 320; s.track = [s.P(-300, 0), s.P(s.wall + 330, 0)]; s.view = ((s.wall + 220 - 620) / 2, -60); s.z = min(.92, 1760 / (s.wall + 220 + 640))
    def pad(s, g): w = s.wall + 900; g.rect(s.L(s.view[0]) - w / 2, -520, w, 940, s.F.p.pad, r=60)
    def plan(s):
        s.stuck = s.b.get('stuck'); s.T = s.step(s.n, s.A + .3, s.E - .3); s.ev += s.T
        if s.stuck: s.T = [s.A + .4]; s.F.stamp('Waiting', 'warn', s.A + 1.1, s)
        else:
            for k, a in enumerate(s.T): s.go(a + .15, s.ux(lerp(-300, s.end, (k + 1) / s.n)), .5)
    def front(s, g, t):
        P = s.F.p; done = 0 if s.stuck else sum(seg(t, a + .15, .5, inout) for a in s.T)
        for k in range(s.n):
            x = s.first + 215 * (k - 0) + (0 if s.stuck else 215 * done); i = s.n - 1 - k
            if x > s.wall + 60: continue
            bad = s.stuck and k == s.n - 1; X = s.L(x); g.shadow(X - 92, -125, 184, 250, 18, .12); g.rect(X - 92, -125, 184, 250, P.paper, r=18); g.rect(X - 92, -125, 184, 66, P.twarn if bad else mix(P.main, P.paper, .55), r=18)
            for q in range(3): g.rect(X - 66, -30 + q * 44, 132 - q * 26, 16, mix(P.main, P.paper, .75), r=8)
            if bad: g.circle(X, 40, 62, P.twarn, a=seg(t, s.T[0], .2)); g.icon('cross', X, 40, 62, P.paper, seg(t, s.T[0], .35, back))
        x0 = s.L(s.wall + 110); s.block(g, x0 - 110, -330, 220, 610, 30); g.icon(s.icon, x0, -220, 120, P.onbody); lit = P.warn if s.stuck and t > s.T[0] else P.good
        g.rect(x0 - 70, -120, 140, 250, P.bodyd, r=16); g.circle(x0, 200, 26, lit); mid = s.L(s.view[0]); s.sign(g, mid, -400, s.name)
        if s.stuck: g.text(s.stuck, s.L(s.wall - 20) , -165, 48, P.ink, True, align='r' if s.d > 0 else 'l', a=seg(t, s.T[0], .4))

class Transform(Stop):
    icon0 = 'gear'
    def shape(s): s.track = [s.P(-360, 0), s.P(700, 0)]; s.view = (60, -90)
    def plan(s):
        s.S = list(s.b['set'].items()); s.T = s.step(len(s.S), s.A + .35); s.ev += s.T; s.old = []
        for (k, v), a in zip(s.S, s.T): s.old.append(s.F.value(k, a)); s.F.change(k, v, a + .3, s)
    def front(s, g, t):
        P = s.F.p; k = max([0] + [i for i, a in enumerate(s.T) if t >= a - .3]); f, v = s.S[k]; a = s.T[k]; x0 = s.L(-360); ry = s.F.rowy(f)
        g.rect(x0 - 330, -390, 660, 44, P.body, r=22); down = seg(t, a - .3, .35, inout) * (1 - seg(t, a + .7, .4, inout)); hx_ = x0 + 150; y = lerp(-330, ry - 34, down)
        g.rect(hx_ - 16, -368, 32, y + 330, P.bodyd); g.rect(hx_ - 100, y - 44, 200, 60, P.body, r=12); g.rect(hx_ - 70, y + 14, 140, 14, P.pop, r=5)
        x = s.L(400); s.sign(g, x, -420, s.name, s.icon); p = seg(t, a, .4); q = seg(t, a + .35, .45, back); o = str(s.old[k])
        g.text(f, x, -320, 44, P.dim, align='c'); g.text(o, x, -232, 76, P.dim, mono=True, align='c'); w = g.width(o, 76, mono=True); g.line([(x - w / 2 - 12, -258), (x + w / 2 + 12, -258)], P.warn, 8, p)
        if q > 0: g.push(); g.move(x, -118); g.zoom(1, q); g.text(v, 0, 32, 100, P.ink, True, True, 'c'); g.pop()
        if s.b.get('note'): g.text(s.b['note'], x, 150, 44, P.ink, align='c', a=seg(t, a + .6, .4))

class Branch(Stop):
    icon0 = 'gear'
    def shape(s):
        s.O = s.b['options']; n = len(s.O); s.ys = [-265, 265] if n == 2 else [-420, 0, 420]; s.z = .85 if n == 2 else .7; s.view = (-20, 0) if n == 2 else (-20, 20)
        G = core.G.curve; s.lanes = [[s.P(-790, 0), s.P(-740, 0)] + G(None, s.P(-740, 0), s.P(-560, 0), s.P(-600, y), s.P(-420, y), 18) + [s.P(-210, y), s.P(990, y)] for y in s.ys]
        s.k = s.b.get('take', 0); s.track = s.lanes[s.k]; s.base = s.lanes
    def plan(s):
        s.T = s.times(s.O, hi=s.E - .8); s.g = s.at('go_on', min(max(s.T) + .5, max(s.A + .1, s.E - 1.7)))
        s.stopu = 1 - 1200 / s.length(s.track); s.go(s.g, s.stopu, clamp(s.E - s.g - 1, .4, 1.2))
    def pad(s, g): g.rect(-980, -600, 1940, 1180, s.F.p.pad, r=120)
    def front(s, g, t):
        P = s.F.p; n = len(s.O); h = 400 if n == 2 else 340
        for k, (o, y, a) in enumerate(zip(s.O, s.ys, s.T)):
            ch = seg(t, s.g, .5) if k == s.k else 0; it = o.get('items') or []; p = seg(t, a, .4); x0 = s.L(505) - 365
            g.shadow(x0, y - h / 2, 730, h, 30, .16); g.rect(x0, y - h / 2, 730, h, mix(P.panel, P.body, ch), r=30); c = mix(P.pink, P.onbody, ch); sz = 60; tot = 60 + 84 * len(it); yy = y - tot / 2 + 48
            g.text(o['label'], x0 + 50, yy, sz, c, True)
            for j, q in enumerate(it):
                e = seg(t, a + .25 + j * .35, .35); g.circle(x0 + 72, yy + 68 + j * 78, 10, mix(P.pop, P.onbody, ch * .0), a=e); g.text(q, x0 + 104, yy + 84 + j * 78, 50, c, a=e)
            if k != s.k and t > s.g: g.rect(x0, y - h / 2, 730, h, P.bg, r=30, a=.45 * seg(t, s.g, .6))
        if s.name and t < s.g + .3: g.push(); g.group(); s.sign(g, s.L(-640), 362 if n == 2 else 520, s.name, size=52); g.ungroup(1 - seg(t, s.g, .3)); g.pop()

class Reject(Stop):
    icon0 = 'server'
    def shape(s):
        s.I = [c if isinstance(c, dict) else {'text': c} for c in s.b.get('items') or []]; G = core.G.curve
        a, b_ = s.P(-420, 0), s.P(-50, 0); s.leg = [a, b_]; s.down = G(None, s.P(-230, 0), s.P(-420, 60), s.P(-420, 500), s.P(-380, 690), 24)
        s.track = [a, b_, s.P(-230, 0)] + s.down[1:] + [s.P(960, 690)]; s.base = [s.leg, s.down + [s.P(960, 690)]]
        Lt = s.length(s.track); s.u1 = 370 / Lt; s.u2 = 550 / Lt; s.u3 = 1 - 1340 / Lt; s.view = (100, -90); s.z = .92
    def plan(s):
        d = s.at('drop_on', s.A + max(.9, (s.E - s.A) * .3)); s.h = min(s.A + .35, d - .3); s.go(s.A, s.u1, max(.2, s.h - s.A), lambda p: p * p); s.go(s.h + .02, s.u2, .4, out3)
        s.F.stamp(s.b['code'], 'warn', s.h + .1, s); s.g = max(d, s.h + .5); s.go(s.g, s.u3, clamp(s.E - s.g - .6, .4, 1.0)); s.shots = [(s.g, (185, 640), .92, .9)]
        lo = s.A; s.T = s.times(s.I, s.g + .8) if s.I else []
    def pad(s, g): g.rect(-760, -520, 1520, 780, s.F.p.pad, r=60); g.rect(-760, 400, 1700, 590, s.F.p.pad, r=60)
    def front(s, g, t):
        P = s.F.p; hit = seg(t, s.h, .2); sh = 14 * math.sin((t - s.h) * 60) * (1 - seg(t, s.h, .4)) if t > s.h else 0; X = s.L(470) + sh
        s.block(g, X - 220, -460, 440, 700, 30); g.icon(s.icon, X, -345, 130, P.onbody); g.text(s.name, X, -218, 50, P.onbody, True, align='c')
        g.rect(X - 190, -185, 380, 240, mix(P.bodyd, P.twarn, hit), r=18); g.text(s.b['code'], X, -40, 118, '#FFFFFF', True, align='c', a=hit)
        if s.b.get('reason'): g.para(s.b['reason'], X - 200, 84, 400, 44, P.onbody, align='c', max_lines=2, min_size=38, a=hit)
        e = s.L(246); g.rect(e - 9, -230, 18, 460, P.warn, r=9)
        x0 = s.L(415) - 455; n = len(s.I); g.shadow(x0, 440, 910, 500, 30, .16); g.rect(x0, 440, 910, 500, P.panel, r=30); g.icon('db', x0 + 76, 512, 66, P.pink); g.text(s.b['to'], x0 + 132, 530, 50, P.pink, True)
        for k, (c, a) in enumerate(zip(s.I, s.T)):
            wide = n < 3; bw = 850 if wide else 416; bx = x0 + 30 + (0 if wide else (k % 2) * 434); by = 590 + (k if wide else k // 2) * 166; q = seg(t, a, .3)
            g.rect(bx, by, bw, 146, None, P.pline, 4, 18); 
            if q > 0: g.rect(bx, by + 146 * (1 - q), bw, 146 * q, P.body, r=18); g.text(c['text'], bx + bw / 2, by + 90, 46, P.onbody, True, align='c', a=seg(t, a + .12, .25))
        if not n: g.icon('clock', x0 + 455, 740, 180, P.pdim)

class Retry(Stop):
    icon0 = 'server'
    def shape(s):
        G = core.G.curve; s.R = s.b['tries']; a, c = s.P(-620, -270), s.P(360, -270); s.bar = s.b.get('stop'); lo = 290
        lap = [c] + G(None, s.P(520, -270), s.P(720, -270), s.P(720, lo), s.P(520, lo), 18) + G(None, s.P(-480, lo), s.P(-760, lo), s.P(-760, -270), s.P(-480, -270), 18) + [c]
        n = len(s.R); out = ([c] + G(None, s.P(620, -270), s.P(1010, -270), s.P(690, lo), s.P(1060, lo), 22) + [s.P(1240, lo)]) if s.bar else [c, s.P(1240, -270)]
        l0, l1, l2 = 980, s.length(lap), s.length(out); T = l0 + l1 * (n - 1) + l2; s.hits = [(l0 + l1 * k) / T for k in range(n)]
        s.track = [a] + [p for _ in range(n - 1) for p in lap] + out; s.base = [[a] + lap, out] ; s.view = (150, 0); s.z = .86
    def pad(s, g): g.rect(-860, -500, 2000, 1000, s.F.p.pad, r=240)
    def plan(s):
        n = len(s.R); s.folds = [(s.A - .55, 1)]; s.c = s.F.cue(s.b, s.b.get('stop_on')) if s.bar else None; hi = min(s.E, (s.c or 1e9) + .2); L = [float(r.get('length', k + 1)) for k, r in enumerate(s.R)]
        avail = max(.6, hi - s.A - (1.1 if s.bar and not s.c else .9)); w = [1.0] + [(1.0 + .55 * L[k] / max(L)) for k in range(n - 1)]; f = min(1.5, avail / sum(w)); t = s.A; s.T = []
        for k in range(n): t += w[k] * f; s.T.append(t); s.go(t - w[k] * f * (.86 if k else 1), s.hits[k], w[k] * f * (.84 if k else .9), lambda p: p * p * (3 - 2 * p))
        s.ev += s.T; s.x = max(s.T[-1] + .25, s.c or 0); s.ev.append(s.x); s.Lm = max(L); s.Ls = L
    def back(s, g, t):      # the score of the laps lies on the floor: the ticket may pass over it
        P = s.F.p; n = len(s.R)
        mx = s.L(-120); rh = min(124, 400 / n); fs = 62 if n < 4 else 54; y0 = 10 - rh * n / 2
        for k, r in enumerate(s.R):
            a = s.T[k]; q = seg(t, a, .3); y = y0 + rh * (k + .5); good = k == n - 1 and not s.bar
            if q <= 0: continue
            g.circle(mx - 500, y, 32, P.tgood if good else P.twarn, a=q); g.icon('tick' if good else 'cross', mx - 500, y, 32, '#FFFFFF', q); g.text(r['result'], mx - 440, y + fs * .36, fs, P.ink, True, a=q)
            if r.get('wait') and k < n - 1:
                e = s.T[k + 1] - .1; w = 90 + 270 * s.Ls[k] / s.Lm; g.rect(mx - 20, y - 24, w, 48, P.rail, r=24); g.rect(mx - 20, y - 24, max(48, w * seg(t, a + .1, e - a, core.linear)), 48, P.pop, r=24); g.text(r['wait'], mx - 20 + w + 24, y + 18, 52, P.ink)
    def front(s, g, t):
        P = s.F.p; n = len(s.R); ok = not s.bar and t > s.T[-1]; X = s.L(850); s.block(g, X - 190, -430, 380, 500, 30); g.icon(s.icon, X, -330, 130, P.onbody); g.para(s.name, X - 175, -240, 350, 50, P.onbody, True, align='c', max_lines=1, min_size=40)
        hit = max((k for k in range(n) if t >= s.T[k]), default=-1)
        g.rect(X - 160, -150, 320, 180, P.bodyd if hit < 0 else P.tgood if hit == n - 1 and not s.bar else P.twarn, r=18)
        if hit >= 0: g.icon('tick' if hit == n - 1 and not s.bar else 'cross', X, -60, 96, '#FFFFFF', seg(t, s.T[hit], .25, back))
        mx = s.L(-120)
        if s.bar and t >= s.x:
            q = seg(t, s.x, .35, back); g.push(); g.move(mx, 290); g.zoom(lerp(1.7, 1, q)); w = g.width(s.bar, 50, True) + 150; g.rect(-w / 2, -58, w, 116, P.twarn, r=58); g.circle(-w / 2 + 60, 0, 38, '#FFFFFF'); g.rect(-w / 2 + 36, -8, 48, 16, P.twarn); g.text(s.bar, -w / 2 + 116, 18, 50, '#FFFFFF', True); g.pop()

class Person(Stop):
    icon0 = 'person'
    def shape(s): s.track = [s.P(-380, 0), s.P(860, 0)]; s.view = (95, -40)
    def pad(s, g): g.rect(s.L(95) - 870, -520, 1740, 940, s.F.p.pad, r=60)
    def plan(s):
        s.e = s.at('edit_on', s.A + min(1.6, (s.E - s.A) * .35)); s.F.change(s.b['field'], s.b['to'], s.e + .45, s); s.lg = max(s.at('log_on', s.e + 1.2), s.e + .7)
    def front(s, g, t):
        P = s.F.p; x = s.L(330); p = seg(t, s.A - .1, .5, back); g.circle(x, -235, 205, P.body); g.icon('person', x, -225, 250, P.onbody, p); g.text(s.b['role'], x, 128, 50, P.ink, True, align='c')
        if s.b.get('others'):
            xo = s.L(720); q = seg(t, s.A + .5, .4)
            for k in (-1, 1): g.icon('person', xo + k * 66, -170, 130, P.dim, q)
            g.circle(xo, -300, 50, P.twarn, a=q); g.icon('lock', xo, -302, 52, '#FFFFFF', q); g.text(s.b['others'], xo, 128, 44, P.dim, align='c', a=q)
        ry = s.F.rowy(s.b['field']); a, b_ = (s.L(130), -235), (s.L(-380) + 278 * s.d, ry); q = seg(t, s.e - .15, .5, inout); f = 1 - seg(t, s.e + 1.6, .5)
        if q > 0 and f > 0: g.line(g.curve(a, (s.L(0), -235), (s.L(20), ry), b_), P.pop, 12, q, f, head=36)
        if s.b.get('log') and t > s.lg:
            q = seg(t, s.lg, .4, back); w = 560; g.push(); g.move(x + s.L(60), 250); g.zoom(1, max(q, .01)); g.shadow(-w / 2, -54, w, 108, 16, .14); g.rect(-w / 2, -54, w, 108, P.panel, r=16); g.icon('doc', -w / 2 + 60, 0, 62, P.pink); g.text(s.b['log'], -w / 2 + 112, 17, 44, P.pink, True); g.icon('tick', w / 2 - 50, 0, 44, P.pgood, seg(t, s.lg + .3, .3)); g.pop()

class Split(Stop):
    icon0 = 'doc'
    def shape(s):
        s.N = s.b['parts']; n = len(s.N); s.ys = [-258, 258] if n == 2 else [-270, 0, 270]; s.z = .86; s.view = (60, 0); G = core.G.curve
        s.lanes = [[s.P(-640, 0), s.P(-260, 0)] + G(None, s.P(-260, 0), s.P(0, 0), s.P(-60, y), s.P(200, y), 18) + [s.P(300, y), s.P(960, y)] for y in s.ys]; s.track = s.lanes[0]; s.base = s.lanes
    def pad(s, g): g.circle(s.L(-250), 0, 620, s.F.p.pad); g.rect(s.L(330) - 640, -620, 1280, 1240, s.F.p.pad, r=80)
    def plan(s):
        s.folds = [(s.A - .5, 1)]; s.a = s.at('act_on', s.A + .3); s.stopu = 1 - 660 / s.length(s.track); D = clamp(s.E - s.a - 1, .5, 1.3); s.go(s.a, s.stopu, D); s.D = D
        if len(s.N) == 2: s.folds.append((s.a + D * .75, 0))
        s.ev.append(s.a + D + .4)
    def twinpos(s, t, k): return point_at(s.lanes[k], s.u(min(t, s.F.leave(s) if s.F.stops else 1e9)))
    def copies(s, g, t):
        if t < s.a: return
        for k in range(len(s.N) - 1, 0, -1):
            if s.b.get('twin') and k == 1 and t > s.F.leave(s): continue
            q = s.twinpos(t, k); s.F.ticket(g, q[0], q[1], t, fold=s.fold(t))
    def front(s, g, t):
        P = s.F.p; x = s.L(-190); r = 6.28 * s.u(t) * 2; g.circle(x, 0, 150, P.body); g.push(); g.move(x, 0); g.rot(r); g.icon('gear', 0, 0, 190, P.onbody); g.pop(); s.sign(g, s.L(-360), -300, s.name, size=56)
        for k, y in enumerate(s.ys): g.text(s.N[k], s.L(620), y + 18 - 90, 56, P.ink, True, align='l' if s.d > 0 else 'r', a=seg(t, s.a + s.D, .4))

class Compare(Stop):
    icon0 = 'db'
    def shape(s): s.track = [s.P(-560, 0), s.P(1000, 0)]; s.view = (100, -40); s.z = .88; s.V = s.b['arrivals']
    def pad(s, g): g.rect(-900, -520, 1980, 960, s.F.p.pad, r=60)
    def plan(s):
        s.T = s.times(s.V, s.A + .7, s.E - .2); s.K = s.A + .1
        for k, (v, a) in enumerate(zip(s.V, s.T)):
            if v['verdict'] == 'apply' and k == 0: s.go(a + .55, .52, clamp(s.E - a - .8, .3, .8)); s.gone = a + .55
        s.last = s.T[-1]
        if len(s.V) == 1 and s.V[0]['verdict'] == 'ignore': s.F.stamp('Ignored', 'warn', s.T[0] + .3, s)
    def second(s, g, t):
        """The copy: waits behind, steps up, then drops into the tray when it changes nothing."""
        if len(s.V) < 2 or t > s.t1 + 3: return
        q = seg(t, s.T[0] + .7, min(.7, max(.2, (s.T[1] - s.T[0]) * .5)), inout); x0, y0 = s.P(-630, -58); x1, y1 = s.P(-560, 0); f = seg(t, s.T[1] + .55, .8, inout)
        if s.V[1]['verdict'] == 'apply': x1, y1 = lerp(x1, s.cx + s.L(300), f), y1; dy = 0
        else: dy = 0
        gone = seg(t, s.F.leave(s), .6) if s.V[1]['verdict'] != 'apply' else 0
        if gone < 1: s.F.ticket(g, lerp(x0, x1, q), lerp(y0, y1, q) + (70 * f if s.V[1]['verdict'] != 'apply' else 0), t, a=1 - gone, stamp=('Ignored', 'warn', s.T[1] + .3) if s.V[1]['verdict'] != 'apply' else None)
    def front(s, g, t):
        P = s.F.p; x0 = s.L(385) - 565; w = 1130; g.shadow(x0, -440, w, 800, 34, .18); g.rect(x0, -440, w, 800, P.panel, r=34); g.rect(x0, -440, w, 130, P.body, r=34); g.rect(x0, -370, w, 60, P.body); g.icon('db', x0 + 80, -374, 66, P.onbody); g.text(s.name, x0 + 136, -357, 50, P.onbody, True)
        m = x0 + w / 2; n = len(s.b['key']); cw = 500
        for k, f in enumerate(s.b['key']):
            q = seg(t, s.K + k * .25, .3); lab = s.F.tok.get('key', 'Number') if f == 'id' else f; X = m + (k - (n - 1) / 2) * (cw + 24) - cw / 2; g.rect(X, -274, cw, 84, mix(P.panel, P.pgood, .14 * q), P.pline, 3, 42); g.icon('tick', X + 50, -232, 40, P.pgood, q); g.text(f'{lab}: same', X + 92, -217, 44, P.pink)
        k = 1 if len(s.V) > 1 and t >= s.T[0] + 1.0 and t >= s.T[1] - .5 else 0; v = s.V[k]; a = s.T[k]; ap = v['verdict'] == 'apply'; held = s.b['held'] if k == 0 or s.V[0]['verdict'] != 'apply' else s.V[0]['value']; new = seg(t, a + .75, .35) if ap else 0
        g.text('Arriving', m - 310, -110, 44, P.pdim, align='c'); g.text('Held', m + 310, -110, 44, P.pdim, align='c')
        fs = 92
        while max(g.width(x, fs, True, True) for x in (v['value'], str(held))) > 440 and fs > 56: fs -= 2
        g.text(v['value'], m - 310, 10, fs, P.pink, True, True, 'c'); hv = held if new < .5 else v['value']; g.push(); g.move(m + 310, -22); g.zoom(1, abs(1 - 2 * new) if 0 < new < 1 else 1); g.text(hv, 0, 32, fs, P.pgood if new >= .5 else P.pink, True, True, 'c'); g.pop()
        q = seg(t, a, .35, back); col = P.pgood if ap else P.pwarn; g.circle(m, -28, 62, mix(P.pline, col, clamp(q)))
        if q > 0:
            c = on(col, '#FFFFFF', P.deep)
            if ap: g.line([(m - 18, -56), (m + 20, -28), (m - 18, 0)], c, 12)
            elif v['value'] != held: g.line([(m + 18, -56), (m - 20, -28), (m + 18, 0)], c, 12)
            else: [g.line([(m - 26, yy), (m + 26, yy)], c, 12) for yy in (-42, -14)]
            e = clamp(q); g.rect(x0 + 60, 120, w - 120, 150, col, r=24, a=e); g.icon('tick' if ap else 'cross', x0 + 140, 195, 64, c, e); g.text(v.get('note') or ('Newer: apply' if ap else 'Not newer: ignore'), x0 + 210, 217, 60, c, True, a=e)

class Store(Stop):
    icon0 = 'db'
    def shape(s): s.track = [s.P(-560, 0), s.P(1000, 0)]; s.view = (110, -40); s.z = .88; s.R = s.b.get('rows') or []; s.C = s.b.get('cols') or []
    def pad(s, g): g.circle(s.L(380), -20, 660, s.F.p.pad); g.rect(-960, -230, 1900, 460, s.F.p.pad, r=230)
    def plan(s): s.a = s.at('act_on', s.A + .4); s.ev += [s.a + .8]; s.F.stamp(s.b.get('stamp'), 'good', s.a + .9, s)
    def front(s, g, t):
        P = s.F.p; m = s.L(380); w = 1080; n = len(s.R) + 1; rh = 112; h = 130 + rh * n + 50; y0 = -h / 2 - 30; x0 = m - w / 2
        g._ell(m, y0 + h, w / 2, 62); g._paint(P.bodyd, None, 0, 1); g.rect(x0, y0, w, h, P.body); g._ell(m, y0, w / 2, 62); g._paint(mix(P.body, P.onbody, .22), None, 0, 1)
        g.icon(s.icon, x0 + 90, y0 + 112, 60, P.onbody); g.text(s.name, x0 + 146, y0 + 130, 50, P.onbody, True)
        cx = [x0 + 60, x0 + (620 if len(s.C) == 2 else 700), x0 + 850]
        for k, r in enumerate(s.R + [None]):
            y = y0 + 170 + rh * k; mine = r is None; q = seg(t, s.a + .45, .35, back) if mine else 1; g.rect(x0 + 36, y, w - 72, rh - 14, P.bodyd, r=16)
            if mine:
                f = seg(t, s.a, .6, inout)
                if 0 < f < 1: g.rect(lerp(s.L(-560) - 200, x0 + 36, f), lerp(-60, y, f), lerp(400, w - 72, f), rh - 14, P.pop, r=16)
                if f < 1: continue
                g.rect(x0 + 36, y, w - 72, rh - 14, P.pop, r=16); r = [s.F.tok['id']] + [s.F.value(c, t) for c in s.C]
            for X, v in zip(cx, r): g.text(v, X, y + 65, 46, P.ponpop if mine else P.softbody, mine)
        if s.b.get('note'): g.text(s.b['note'], m, y0 + h + 128, 52, P.ink, True, align='c', a=seg(t, s.a + 1, .4))

CLS = dict(station=Station, gate=Gate, queue=Queue, transform=Transform, branch=Branch, reject=Reject, retry=Retry, person=Person, split=Split, compare=Compare, store=Store)

# ---------- validation ----------
LIM = dict(station=dict(name=24, note=26, stamp=12), gate=dict(name=24, stamp=12), queue=dict(name=24, stuck=22), transform=dict(name=24, note=26), branch=dict(name=24), reject=dict(name=18, code=5, reason=22, to=26),
           retry=dict(name=18, stop=24), person=dict(role=22, to=10, log=20, others=16), split=dict(name=24), compare=dict(name=24, held=10), store=dict(name=24, note=26, stamp=12), inspect={}, overview={})
NEED = dict(station=['name'], gate=['name', 'checks'], queue=['name', 'ahead'], transform=['name', 'set'], branch=['options'], reject=['name', 'code', 'to'], retry=['name', 'tries'], person=['role', 'field', 'to'], split=['name', 'parts'],
            compare=['name', 'key', 'field', 'held', 'arrivals'], inspect=['look'], store=['name'], overview=[])
COUNT = dict(gate=('checks', 1, 4), transform=('set', 1, 3), branch=('options', 2, 3), retry=('tries', 1, 4), split=('parts', 2, 3), compare=('arrivals', 1, 2), inspect=('look', 1, 4), store=('rows', 0, 3), reject=('items', 0, 4), overview=('spots', 0, 4))

def validate(story):
    def bad(k, m): raise ValueError(f'follow_token beat {k}: {m}')
    T = story.get('token')
    if not T or not T.get('id') or not T.get('fields'): raise ValueError('follow_token needs story["token"] = {"id": ..., "fields": [[name, value], ...]}')
    if not 1 <= len(T['fields']) <= 5: raise ValueError('token.fields: 1 to 5 fields')
    if len(T['id']) > 18 or len(T.get('from', '')) > 20: raise ValueError('token: id up to 18 characters, from up to 20')
    names = [f[0] for f in T['fields']]
    for f, v in T['fields']:
        if len(f) > 10 or len(str(v)) > 10: raise ValueError(f'token field too long (10 characters each): {f}: {v}')
    if T.get('icon', 'doc') not in core.ICONS: raise ValueError(f'token: unknown icon {T["icon"]}')
    if not story.get('beats'): raise ValueError('follow_token: no beats')
    def ln(k, what, s, n):
        if len(str(s)) > n: bad(k, f'{what} is longer than {n} characters: {s!r}')
    def field(k, f, id_ok=False):
        if f not in names and not (id_ok and f == 'id'): bad(k, f'unknown field {f!r}; the token has {names}')
    for k, b in enumerate(story['beats']):
        K = b.get('kind')
        if K not in KINDS: bad(k, f'unknown kind {K!r}; use one of {", ".join(KINDS)}')
        for q in NEED[K]:
            if b.get(q) in (None, '', [], {}): bad(k, f'{K} needs "{q}"')
        for q, n in LIM[K].items():
            if b.get(q) is not None: ln(k, q, b[q], n)
        if b.get('icon') and b['icon'] not in core.ICONS: bad(k, f'unknown icon {b["icon"]!r}')
        if K in COUNT:
            q, lo, hi = COUNT[K]
            if not lo <= len(b.get(q) or []) <= hi: bad(k, f'{q}: {lo} to {hi} entries')
        for f, v in (b.get('set') or {}).items(): field(k, f); ln(k, f, v, 10)
        if K == 'queue' and not 1 <= int(b['ahead']) <= 4: bad(k, 'ahead: 1 to 4')
        txt = lambda c: c['text'] if isinstance(c, dict) else c
        for c in b.get('checks') or []: ln(k, 'check', txt(c), 20)
        if K == 'reject': [ln(k, 'item', txt(c), 16) for c in b.get('items') or []]
        if K == 'branch':
            for o in b['options']:
                ln(k, 'label', o['label'], 18); [ln(k, 'item', q, 22) for q in o.get('items') or []]
                if len(o.get('items') or []) > 2: bad(k, 'an option has at most 2 items')
            if not 0 <= b.get('take', 0) < len(b['options']): bad(k, 'take is not one of the options')
        if K == 'retry': [(ln(k, 'result', r['result'], 12), ln(k, 'wait', r.get('wait', ''), 6)) for r in b['tries']]
        if K == 'person': field(k, b['field'])
        if K == 'split': [ln(k, 'part', q, 14) for q in b['parts']]
        if K == 'compare':
            if not 1 <= len(b['key']) <= 2: bad(k, 'key: 1 or 2 fields')
            [field(k, f, True) for f in b['key']]; field(k, b['field'])
            for v in b['arrivals']:
                ln(k, 'value', v['value'], 10); ln(k, 'note', v.get('note', ''), 22)
                if v.get('verdict') not in ('apply', 'ignore'): bad(k, 'verdict must be apply or ignore')
        if K == 'inspect': [(field(k, l['field'], True), ln(k, 'note', l.get('note', ''), 22)) for l in b['look']]
        if K == 'store':
            if len(b.get('cols') or []) > 2: bad(k, 'cols: up to 2')
            [field(k, f) for f in b.get('cols') or []]
            for r in b.get('rows') or []:
                if len(r) != len(b.get('cols') or []) + 1: bad(k, 'each row needs the id and one value per column')

# ---------- the film ----------
class Film:
    def __init__(s, story, style, size):
        s.story, s.p, (s.W, s.H) = story, Pal(style), size; s.tok = T = story['token']; s.total = story.get('total') or story['beats'][-1]['t1']; s.names = [f[0] for f in T['fields']]
        s.h = HEAD + ROW * len(s.names) + FOOT; s.chg = {f: [(-9, str(v))] for f, v in T['fields']}; s.stamps = []; s.toks = [(n, w[1]) for w in story.get('words') or [] for n in norm(w[0]).split()]; s.stops = []
        B = story['beats']; R = [b for b in B if b['kind'] not in VIEWS]; n = len(R) + 1; cols = n if n <= 4 else min(7, max(4, math.ceil(math.sqrt(n * 1.5)))); s.cols = cols; S = []
        for i, b in enumerate([dict(kind='origin', name=T.get('from', ''), t0=0, t1=B[0]['t1'])] + R):
            r, c = divmod(i, cols); d = -1 if r % 2 else 1; x = (cols - 1 - c if r % 2 else c) * PITCH; y = r * ROWP + (-90, 90, 0)[(i * 2 + r) % 3]
            S.append((Origin if i == 0 else CLS[b['kind']])(s, b, i, x, y, d))
        s.nrows = (n - 1) // cols + 1
        # travel legs and their times
        S[0].A = 0; S[0].tr = 0; s.legs = [None]; prev = 0.0
        for i in range(1, n):
            a, q = S[i - 1], S[i]; p0, p3 = a.track[-1], q.track[0]; same = a.d == q.d; k = max(260, abs(p3[0] - p0[0]) * .5) if same else 900 + abs(p3[0] - p0[0]) * .3
            s.legs.append(core.G.curve(None, p0, (p0[0] + a.d * k, p0[1]), (p3[0] - q.d * k, p3[1]), p3, 36)); dur = q.t1 - q.t0; free = q.t0 - prev
            q.tr = q.t0 - min(.45, .12 * max(free, 0)); q.A = q.tr + clamp(dur * .4, .35, 1.45 if same else 1.7); q.E = q.t1 - min(.45, .12 * dur); prev = q.t0
        s.stops = S; s.first = B[0]['t0'] if B[0]['kind'] == 'overview' else None
        for q in S[1:]: q.plan()
        for f in s.chg: s.chg[f].sort(key=lambda e: e[0])
        # which beats look from where
        s.closes = []; s.shots = [(-9, .01, lambda t: s.frame(S[0]))]; s.looks = []; s.overs = []; cur = S[0]
        for b in B:
            if b['kind'] in VIEWS:
                near = next((q for q in S if q.tr >= b['t1'] - 1), None)
                if b['kind'] == 'overview':
                    for sp in b.get('spots') or []:
                        if not any(q.name == sp['name'] for q in S): raise ValueError(f'overview spot {sp["name"]!r}: no stop has this name')
                    s.overs.append((b, s.spread(b, b.get('spots') or []))); s.shots.append((b['t0'] - (.9 if b['t0'] < .1 else .1), .9 if b['t0'] < .1 else min(1.3, (b['t1'] - b['t0']) * .5), s.wide(cur, b)))
                else:
                    s.looks.append((b, s.spread(b, b['look']))); c = cur
                    s.shots.append((b['t0'] - .1, min(1.0, (b['t1'] - b['t0']) * .4), lambda t, b=b: (s.where(b['t0'] + .2)[0] + 255, s.where(b['t0'] + .2)[1] - 5 + 0 * t, min(1.6, 800 / s.h) * (1 + .03 * seg(t, b['t0'], b['t1'] - b['t0'], core.linear)))))
                continue
            q = cur = S[S.index(cur) + 1]; s.shots.append((q.tr, .8, lambda t, q=q: s.follow(q, t))); s.shots.append((max(q.tr + .1, q.A - .55), .9, lambda t, q=q: s.frame(q, t)))
            for a, v, z, d in q.shots: s.shots.append((a, d, lambda t, q=q, v=v, z=z, a=a: s.frame(q, t, v, z, a)))
            a = max([e for e in q.ev if e < q.t1] + [q.A]) + 1.6; close = True; home = q.shots[-1] if q.shots else None      # long holds: look closer, then wide again
            while q.t1 - a > 2.6:
                if close and not isinstance(q, (Compare, Retry)) and s.foldless(q):
                    e = min(q.t1 - .2, a + 4.6); f = max(((c[-1][0], f) for f, c in s.chg.items() if q.A <= c[-1][0] < a), default=(0, None))[1]; s.closes.append(({'t0': a + .55, 't1': e, 'look': [{'field': f}] if f else []}, [a + 1.0] if f else [])); s.shots.append((a, 1.3, lambda t, q=q, a=a: s.near(q, t, a)))
                else: s.shots.append((a, 1.3, (lambda t, q=q, a=a: s.frame(q, t, *(home[1:3] if home else (None, None)), a))))
                a += 4.6; close = not close
        s.shots.sort(key=lambda k: k[0]); s.mapdata()
        # twins: a copy that travels just behind the ticket
        s.twins = []
        for i, q in enumerate(S):
            if isinstance(q, Split) and q.b.get('twin'):
                e = next((r for r in S[i + 1:] if isinstance(r, (Compare, Split))), None); s.twins.append((s.leave(q), e.A if isinstance(e, Compare) and len(e.V) > 1 else (e.A if e else s.total + 9), q, e))
        s.ties = {}
    # ----- helpers used by the stops
    def cue(s, b, text):
        if not text: return None
        if not s.toks: return None
        q = norm(text).split(); T = s.toks
        for i in range(len(T) - len(q) + 1):
            if b['t0'] - .05 <= T[i][1] <= b['t1'] + .05 and all(T[i + j][0] == q[j] for j in range(len(q))): return T[i][1] - .1
        raise ValueError(f'words not spoken during this beat ({b.get("on")!r}): {text!r}')
    def spread(s, b, items):
        out = []; n = len(items); lo = b['t0'] + .7; w = min(3.5, max(.15, (b['t1'] - lo - 1) / max(n, 1)))
        for k, i in enumerate(items): c = s.cue(b, i.get('on')); out.append(c if c is not None else lo + w * k)
        return out
    def change(s, f, v, t, q): s.chg[f].append((t, str(v))); q.ev.append(t)
    def value(s, f, t):
        v = ''
        for a, x in sorted(s.chg[f], key=lambda e: e[0]):
            if a <= t: v = x
        return v
    def stamp(s, text, tone, t, q):
        if text: s.stamps.append((t, text, tone, q.i)); q.ev.append(t)
    def rowy(s, f): return -s.h / 2 + HEAD + ROW * (s.names.index(f) + .5) + 6 if f != 'id' else -s.h / 2 + HEAD / 2
    def leave(s, q): return s.stops[q.i + 1].tr if q.i + 1 < len(s.stops) else 1e9
    # ----- where things are
    def leg(s, t):
        """(index of the stop reached or being left, travel fraction 0..1 towards it)."""
        k = 0
        for q in s.stops:
            if q.tr <= t: k = q.i
            else: break
        q = s.stops[k]; return k, (1.0 if k == 0 else clamp((t - q.tr) / (q.A - q.tr)))
    def where(s, t):
        k, p = s.leg(t); q = s.stops[k]
        if p >= 1: return q.pos(t) if k else q.track[0]
        prev = s.stops[k - 1]; a = prev.pos(q.tr) if k > 1 else prev.track[0]; rest = along(prev.track[::-1], 1 - prev.u(q.tr))[::-1] if k > 1 else prev.track
        l1, l2 = prev.length(rest), Stop.length(s.legs[k]); d = inout(p) * (l1 + l2)
        return point_at(rest, d / l1) if d < l1 else point_at(s.legs[k], (d - l1) / l2)
    def frame(s, q, t=None, v=None, z=None, a=None):
        v = v or q.view; z = z or q.z; g = 0 if t is None else seg(t, a if a is not None else q.A, 7, core.linear); x, y = q.P(*v); return x, y, z * (1 + .025 * g)
    def follow(s, q, t):
        p = s.where(t); f = s.where(t + .3); return p[0] + (f[0] - p[0]) * .35, p[1] + (f[1] - p[1]) * .35, .74
    def near(s, q, t, a): x, y = s.where(t); return x + 200, y - 10, min(1.35, 830 / s.h) * (1 + .03 * seg(t, a, 6, core.linear))
    def foldless(s, q): return not q.folds or q.folds[-1][1] == 0
    def wide(s, cur, b):
        n = s.nrows; r = cur.i // s.cols; k = min(n, 4 if s.cols > 5 else 3); r0 = max(0, min(n - k, r - k // 2)); cols = min(s.cols, len(s.stops)); w = (cols - 1) * PITCH + 1300; z = min(1780 / (w if n == 1 else w + 900), 600 / ((k - 1) * ROWP + 180), .3)
        x, y = (cols - 1) * PITCH / 2, (r0 + (k - 1) / 2) * ROWP; return lambda t: (x, y + (65 if k > 2 else 25) / z, z * (1 + .03 * seg(t, b['t0'], 10, core.linear)))
    def cam(s, t):
        L = [q for q in s.shots if q[0] <= t][-4:]; v = L[0][2](t)
        for a, d, f in L[1:]:
            p = seg(t, a, d, inout); 
            if p <= 0: continue
            w = f(t); z = math.exp(lerp(math.log(v[2]), math.log(w[2]), p)); v = (lerp(v[0], w[0], p), lerp(v[1], w[1], p), z)
        return v
    # ----- drawing
    def rail(s, g, key, pts, z, reveal=1.0):
        P = s.p; w = 92 if z > .4 else lerp(150, 92, clamp((z - .12) / .28)); g.line(pts, P.rail, w, reveal)
        if z > .4 and reveal >= 1:
            if key not in s.ties:
                n = int(Stop.length(pts) // 130); s.ties[key] = []
                for k in range(n):
                    a, b = point_at(pts, (k + .5) / n), point_at(pts, min(1, (k + .5) / n + .004)); an = math.atan2(b[1] - a[1], b[0] - a[0]); s.ties[key].append((a[0], a[1], math.cos(an), math.sin(an)))
            c = g.c
            for x, y, cx, sy in s.ties[key]:
                for i, (u, v) in enumerate(((-12, -20), (10, 0), (-12, 20))): (c.line_to if i else c.move_to)(x + u * cx - v * sy, y + u * sy + v * cx)
            c.set_source_rgba(*hx(P.tie)); c.set_line_width(9); c.stroke()
        return w
    def ticket(s, g, x, y, t, fold=0.0, rot=0.0, a=1.0, lit=None, stamp=None, main=False):
        P = s.p; c = g.c; H = lerp(s.h, HEAD, fold); g.push(); g.move(x, y); g.rot(rot)
        if a < 1: g.group()
        x0, y0, y1, n = -TW / 2, -H / 2, H / 2, 16
        g.shadow(x0, y0, TW, H, 24, .26, 20, 12); ny = y0 + HEAD
        def outline():
            c.new_sub_path(); r = 24; pi = math.pi; c.arc(x0 + r, y0 + r, r, pi, 1.5 * pi); c.arc(-x0 - r, y0 + r, r, 1.5 * pi, 2 * pi)
            if fold < .9: c.arc_negative(-x0, ny, n, 1.5 * pi, .5 * pi)
            c.arc(-x0 - r, y1 - r, r, 0, .5 * pi); c.arc(x0 + r, y1 - r, r, .5 * pi, pi)
            if fold < .9: c.arc_negative(x0, ny, n, .5 * pi, 1.5 * pi)
            c.close_path()
        c.save(); outline(); c.clip(); g.rect(x0, y0, TW, H, P.paper); g.rect(x0, y0, TW, HEAD, P.pop); g.icon(s.tok.get('icon', 'doc'), x0 + 58, y0 + 48, 54, P.ponpop)
        sz = 46
        while g.width(s.tok['id'], sz, True) > TW - 126 and sz > 38: sz -= 1
        g.text(s.tok['id'], x0 + 104, y0 + 64, sz, P.ponpop, True)
        if lit and 'id' in lit: g.rect(x0 + 8, y0 + 8, TW - 16, HEAD - 16, None, P.ponpop, 7, 16, lit['id'])
        ta = 1 - clamp(fold * 1.6)
        if ta > 0:
            for k, f in enumerate(s.names):
                yy = y0 + HEAD + 6 + ROW * k; E = s.chg[f]; i = max(j for j, e in enumerate(E) if e[0] <= t); v = E[i][1]; d = t - E[i][0]; fl = clamp(d / .45) if i else 1; hot = clamp(1 - (d - 2.2) / .8) if i else 0
                L = (lit or {}).get(f, 0)
                if hot or L: g.rect(x0 + 14, yy + 3, TW - 28, ROW - 5, mix(P.paper, P.pop, .34 * max(hot, L)), r=10, a=ta)
                g.text(f, x0 + 32, yy + 43, 40, mix(P.deep, P.paper, .28), a=ta); g.push(); g.move(-x0 - 32, yy + 29); g.zoom(1, max(.03, abs(1 - 2 * fl)))
                g.text(E[i - 1][1] if fl < .5 else v, 0, 15, 40, P.deep, True, True, 'r', ta); g.pop()
                if k: g.line([(x0 + 30, yy), (-x0 - 30, yy)], mix(P.deep, P.paper, .86), 2, a=ta)
            yy = y0 + s.h - FOOT / 2 + 4; g.line([(x0 + 24, yy - 38), (-x0 - 24, yy - 38)], mix(P.deep, P.paper, .6), 3, a=ta, dash=[4, 12])
            done = [q for q in s.stops[1:] if q.A + .6 <= t and t >= (s.leave(q) + .1)][-5:]
            for k, q in enumerate(done): p = seg(t, s.leave(q) + .1, .35, back); X = x0 + 62 + k * 73; g.circle(X, yy, 28 * p, P.tone('main'), a=ta); g.icon(q.icon, X, yy, 30, '#FFFFFF', p, ta)
        c.restore()
        st = stamp and [(stamp[2], stamp[0], stamp[1])] or []
        if main:
            for a0, tx, tone, i in s.stamps:
                if a0 <= t < s.leave(s.stops[i]) + .7: st = [(a0, tx, tone)]
        for a0, tx, tone in st:
            if t < a0 or fold > .5: continue
            q = seg(t, a0, .22, inout); g.push(); g.move(TW / 2 - 130, H / 2 - 6); g.rot(-.12); g.zoom(lerp(2.1, 1, q)); w = g.width(core.house(tx), 56, True) + 56; col = P.tone(tone); g.rect(-w / 2, -46, w, 92, P.paper, col, 9, 14, q); g.text(tx, 0, 20, 56, col, True, align='c', a=q); g.pop()
        if a < 1: g.ungroup(a)
        g.pop()
    def mapdata(s):
        s.mini = []
        for i, q in enumerate(s.stops):
            for kind, p in (('leg', s.legs[i]), ('st', q.track if i else None)):
                if p: s.mini.append((i, kind, (p[::4] + [p[-1]]) if len(p) > 12 and not isinstance(q, Retry) else [p[0], p[-1]] if isinstance(q, Retry) and kind == 'st' else p))
        X = [q.cx for q in s.stops]; Y = [q.cy for q in s.stops]; s.mb = (min(X) - 900, max(X) + 1000 + (700 if s.nrows > 1 else 0), min(Y) - 500, max(Y) + 700)
    def hud(s, g, t, z, k, show):
        P = s.p; a = clamp((z - .34) / .2) * show
        if a <= 0: return
        x0, x1, y0, y1 = s.mb; m = min(260 / (x1 - x0), 150 / (y1 - y0)); w, h = (x1 - x0) * m, (y1 - y0) * m; q = s.stops[k]; f = s.leg(t)[1]; swap = k and s.stops[k - 1].d != q.d; d = s.stops[k - 1].d if swap and f < .5 else q.d; a *= max(clamp(1 - 6 * f), clamp(6 * f - 5)) if k and f < 1 else 1; bx, by = (60 if d > 0 else s.W - 60 - w - 36), 60; g.rect(bx, by, w + 36, h + 32, P.bg, r=18, a=.9 * a); g.rect(bx, by, w + 36, h + 32, None, P.rail, 3, 18, a)
        F = lambda p: (bx + 18 + (p[0] - x0) * m, by + 16 + (p[1] - y0) * m); T = s.where(t); tk = F(T)
        for i, kind, p in s.mini:
            full = i < k or (i == k and kind == 'leg' and s.leg(t)[1] >= 1); g.line([F(q) for q in p], P.full if full else P.rail, 8 if full else 6, a=a)
        for q in s.stops: X, Y = F((q.cx, q.cy)); g.circle(X, Y, 8, P.full if q.i <= k else P.rail, P.bg, 2, a)
        g.circle(*tk, 13, P.pop, P.bg, 3, a)
    def badge(s, g, q, z, a, t, k, p=1.0, ring=0.0):
        P = s.p; r = 46; done = q.i <= k; g.push(); g.move(q.cx, q.cy); g.zoom(1 / z * p); sp = PITCH * z - 24
        g.circle(0, 0, r + 9, P.bg, a=a); g.circle(0, 0, r, P.body if done else P.bg, P.body if done else P.rail, 5, a); g.icon(q.icon if q.i else s.tok.get('icon', 'doc'), 0, 0, 46, P.onbody if done else P.dim, a=a)
        if ring > 0: g.circle(0, 0, r + 16 + 12 * (1 - ring), None, P.pop, 9, a * ring)
        if q.name:
            L = g.wrap(q.name, 34, sp, True)[:2]
            lw = max(g.width(l, 34, True) for l in L); g.rect(-lw / 2 - 12, r + 14, lw + 24, 38 * len(L) + 8, P.band, r=12, a=.92 * a)
            for i, l in enumerate(L): g.text(l, 0, r + 46 + i * 38, 34, P.ink if done or ring else P.dim, True, align='c', a=a)
        g.pop()
    def draw(s, g, t):
        P = s.p; g.clear(P.bg); cx, cy, z = s.cam(t); k, p = s.leg(t); T = s.where(t); hw, hh = s.W / 2 / z, s.H / 2 / z; far = clamp((.44 - z) / .14); S = s.stops
        rev = 1.0 if s.first is None else clamp((t - .1) / min(2.2, (S[1].tr if len(S) > 1 else 3) * .7)); N = len(S); lim = rev * N
        see = [q for q in S if abs(q.cx - cx) < hw + 1250 and -hh - 1050 < q.cy - cy < hh + 650]
        g.push(); g.camera(cx, cy, z)
        for r in range(s.nrows):
            if abs(r * ROWP - cy) < hh + ROWP: g.rect(-1500, r * ROWP - 640, (s.cols - 1) * PITCH + 3000, 1300, P.band, r=650)
        if far < 1:
            if far > 0: g.group()
            for q in see: g.push(); g.move(q.cx, q.cy); q.pad(g); g.pop()
            if far > 0: g.ungroup(1 - far)
        # rails: empty ahead, filled behind the ticket
        for q in S:
            i = q.i
            if i + 1 < lim + 1:
                if i and (q in see or S[i - 1] in see): s.rail(g, ('l', i), s.legs[i], z, clamp(lim - i))
                if q in see or far: [s.rail(g, ('s', i, j), b, z, 1.0 if i < lim - .5 else 0.0) for j, b in enumerate(q.base or [q.track]) if i < lim - .5]
        fw = 52 if z > .4 else lerp(100, 52, clamp((z - .12) / .28))
        for q in S[:k + 1]:
            i = q.i
            if not (q in see or far or (i and S[i - 1] in see)): continue
            if i:
                if i < k or p >= 1: g.line(s.legs[i], P.full, fw); g.line(along(q.track, 1.0 if i < k and not (i == k - 1 and p < 1) else q.u(t)), P.full, fw)
            elif k > 0 and not (k == 1 and p < 1): g.line(q.track, P.full, fw)
        if p < 1:      # on the way: the rest of the last stop, then the leg, up to the ticket
            pr = S[k - 1]; u = pr.u(S[k].tr) if k > 1 else 0; rest = along(pr.track[::-1], 1 - u)[::-1]; l1, l2 = Stop.length(rest), Stop.length(s.legs[k]); d = inout(p) * (l1 + l2); g.line(along(pr.track, 1 if d >= l1 else u + (1 - u) * d / l1), P.full, fw)
            if d > l1: g.line(along(s.legs[k], (d - l1) / l2), P.full, fw)
        look = [(b, c, seg(t, b['t0'] - .05, .5) * (1 - seg(t, b['t1'] - .1, .4))) for b, c in s.looks + s.closes if b['t0'] - .05 <= t < b['t1'] + .4]
        lit = {}
        if look:
            b, c, q = look[-1]
            for l, a in zip(b['look'], c): lit[l['field']] = seg(t, a, .3) * q
        def others():
            for a, e, q, r in s.twins:
                if a <= t < e:
                    m = seg(t, a, .9, inout); x0, y0 = q.twinpos(a, 1); s.ticket(g, lerp(x0, T[0] - S[k].d * 70, m), lerp(y0, T[1] - 58, m), t, fold=fo, rot=ro)
            for q in see:
                if isinstance(q, Compare) and t >= q.A: q.second(g, t)
                if isinstance(q, Split): q.copies(g, t)
        def mine(): s.ticket(g, T[0], T[1], t, fold=fo, rot=ro, lit=lit, main=True)
        v = (s.where(t + .06)[0] - s.where(t - .06)[0]) / .12; ro = clamp(v / 2600, -1, 1) * .05; fo = max(S[k].fold(t), S[k - 1].fold(t) if False else 0)
        if S[k - 1].folds and k and p < 1: fo = max(fo, S[k - 1].fold(t) * (1 - seg(t, S[k].tr + (S[k].A - S[k].tr) * .45, .4, inout)))
        if far < 1:
            if far > 0: g.group()
            for q in see: g.push(); g.move(q.cx, q.cy); q.back(g, t); g.pop()
            top = look and look[-1][2] > 0
            others()
            if not top: mine()
            for q in see:
                if q.i == 0: continue
                g.push(); g.move(q.cx, q.cy); q.front(g, t); g.pop()
            if top: g.rect(cx - hw, cy - hh, 2 * hw, 2 * hh, P.bg, a=.95 * look[-1][2]); mine(); s.callouts(g, t, T, *look[-1])
            if far > 0: g.ungroup(1 - far)
        if far > 0:
            ov = next(((b, c) for b, c in s.overs[::-1] if b['t0'] - .2 <= t < b['t1'] + 1.2), (None, []))
            for q in S:
                if q.i > lim: continue
                r = 0
                if ov[0]:
                    for sp, a in zip(ov[0].get('spots') or [], ov[1]):
                        if sp['name'] == q.name: r = seg(t, a, .4)
                if abs(q.cy - cy) < hh: s.badge(g, q, z, far, t, k, seg(lim - q.i, 0, .8, back) if rev < 1 else 1, r)
            tx, ty = T
            if k or rev >= 1 or True:      # the ticket seen from high above, sitting on top of its stop
                q = S[k]; dy = -84 / z if p >= 1 else 0
                if p >= 1: tx, ty = q.cx, q.cy
                g.push(); g.move(tx, ty + dy); g.zoom(1 / z); g.poly([(0, 34), (-13, 16), (13, 16)], P.pop, a=far); g.rect(-34, -24, 68, 44, P.pop, r=9, a=far); [g.rect(-20, -12 + 12 * j, 40 - 14 * j, 6, P.ponpop, a=far, r=3) for j in range(2)]; g.pop()
            if ov[0] and k > 0 and t - ov[0]['t0'] > 1.6:      # recap: a light runs over the way so far
                m = ((t - ov[0]['t0'] - 1.6) / 4.5) % 1.3
                if m < 1:
                    pts = [x for q in S[:k + 1] for x in ((s.legs[q.i] or [])[::6] + [(q.cx, q.cy)])]; x, y = point_at(pts, inout(m)); g.circle(x, y, 17 / z, P.paper, P.pop, 7 / z, far)
        g.pop(); s.hud(g, t, z, k, 1 - (look[-1][2] if look else 0)); g.rect(44, 940, g.width('Invented data', 34) + 32, 54, P.bg, r=27, a=.88); g.text('Invented data', 60, 978, 34, P.dim)
    def callouts(s, g, t, T, b, c, q):
        P = s.p; x0 = T[0] + TW / 2; solo = len(b['look']) == 1
        for l, a in zip(b['look'], c):
            e = seg(t, a, .4) * q
            y = T[1] + s.rowy(l['field'])
            if e <= 0: continue
            g.circle(x0, y, 9, P.pop, a=e); g.line([(x0, y), (x0 + 52, y)], P.pop, 5, e)
            if l.get('note'): g.para(l['note'], x0 + 66, y - 22, 370, 36, P.ink, True, max_lines=1, min_size=26, a=e)
            E = [v for v in s.chg.get(l['field'], []) if v[0] <= t]
            if solo and len(E) > 1:      # this field was rewritten on the way: show what it said before
                o = E[-2][1]; yy = y - 58 if l.get('note') else y + 20; w = g.text(o, x0 + 68, yy, 56, P.dim, mono=True, a=e); g.line([(x0 + 60, yy - 20), (x0 + 76 + w, yy - 20)], P.warn, 7, seg(t, a + .5, .4))

def make(story, style, size):
    if size[1] > size[0]: raise ValueError('follow_token is made for 16:9 only')
    validate(story); return Film(story, style, size)
