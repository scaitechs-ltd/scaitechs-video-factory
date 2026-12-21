"""Incident Clock: a thriller-like reconstruction on one long horizontal timeline.

The border between past and future IS the clock's colon: hours stand on the coloured past, minutes on the blank future,
and the border eats the future as the clock runs. Facts fall down the border onto people lanes, a health trace is drawn
live, a fuse burns towards the next deadline. A rewind pulls the border back: what happened stays ahead as a ghost while
a different decision is played over it."""
import bisect, math, re
from variety.story import norm
from variety.core import G, clamp, lerp, seg, out3, inout, back, mix, hx

NAME = 'incident_clock'; TITLE = 'Incident Clock'; VERTICAL = False
KINDS = {
    '(story fields)': 'lanes: 2-5 names (max 17 chars); owner: lane that has the work first; case: name of the incident (max 34 chars); '
                      'trace: {label (max 34 chars), unit, normal: [low, high], start, min?, max?} (needed if any beat is a metric); '
                      'runs: names of the runs in order of appearance (max 26 chars each); days: {"-14": "Two weeks earlier"} optional; invented: false hides "Invented data"',
    '(times)':  '"HH:MM", or "D-14 09:00" / "D+1 10:00" for other days. A beat without "at" is placed between its neighbours',
    'event':    'a fact falls on a lane: at, lane, label (max 7 words, 40 chars), icon? (core.ICONS), tone? good|warn, until? (time: a work bar grows to it), proof? (1-3 lines, max 28 chars each, printed top right one after the other; a line may be {text, on: narration words} to appear with them)',
    'handover': 'work moves between lanes: at, from?, to, label (max 40 chars), keep? true = only a message is passed, ownership stays, icon?, proof?',
    'metric':   'the health trace moves to a value: at, value (number), label? (max 30 chars)',
    'deadline': 'a flag in the future with a live countdown and a burning fuse: at? (now), due (time), label (max 26 chars), outcome? met|missed (shown when the clock passes it)',
    'rewind':   'the clock runs back: to (time), run? (name of the run to play; an existing name resumes that run). The run just left stays as a ghost',
    'compare':  'two runs as bars on the same time scale: from? (time), a and b: {run, to (time), text (max 18 chars), marks? [times]}',
    'cause':    'a link runs from the symptom back to its cause: when (time of the cause), lane, label (max 40 chars), at? (now), since? (time of the symptom)',
    'resolve':  'the clock stops: at, label (max 26 chars), lane?, value? (trace returns to it), since? (start of the incident; the duration is shown)',
}
TRAITS = dict(stage='timeline', camera='pan', motion='clock-driven path', opening='running clock, trace falls', transition='time runs or rewinds')

W, H = 1920, 1080
SIDE = 330                # sticky column with the names
TOP = 372                 # top of the trace
FLOOR = 972
ICON = {'event': 'warning', 'handover': 'doc', 'cause': 'search', 'resolve': 'tick'}

def lum(c):
    f = lambda v: v / 12.92 if v <= .03928 else ((v + .055) / 1.055) ** 2.4
    r, g, b = map(f, hx(c)[:3]); return .2126 * r + .7152 * g + .0722 * b
def contrast(a, b): x, y = sorted((lum(a), lum(b))); return (y + .05) / (x + .05)
def toward(c, to, against, need):
    """c moved towards 'to' until it reads against the given colour."""
    for i in range(21):
        m = mix(c, to, i / 20)
        if contrast(m, against) >= need: return m
    return hx(to)

def minutes(s, who=''):
    m = re.fullmatch(r'(?:D([+-]\d+)\s+)?(\d{1,2}):(\d\d)', str(s).strip())
    if not m or int(m[2]) > 23 or int(m[3]) > 59: raise ValueError(f'incident_clock: {who} bad time {s!r}, use "HH:MM" or "D-2 HH:MM"')
    return int(m[1] or 0) * 1440 + int(m[2]) * 60 + int(m[3])
def hhmm(m): m = int(math.floor(m)) % 1440; return f'{m // 60:02d}:{m % 60:02d}'
def span(m):
    m = int(max(0, math.floor(m)))
    if m >= 2880: return f'{m // 1440} days'
    return f'{m // 60} h {m % 60:02d} min' if m >= 60 else f'{m} min'


class It:
    """One thing on the timeline."""
    def __init__(s, **k): s.lane = None; s.label = ''; s.lw = 0; s.icon = None; s.tone = None; s.until = None; s.outcome = None; s.__dict__.update(k)


class Film:
    def __init__(self, story, st):
        self.s, self.st = story, st; B = story['beats']; self.B = B; self.total = story['total']; self.m = G(W, H, .05)
        bad = lambda k, msg: (_ for _ in ()).throw(ValueError(f'incident_clock: beat {k} ({B[k]["kind"]}): {msg}'))
        def txt(k, v, n, name='label', need=True):
            v = '' if v is None else str(v)
            if need and not v: bad(k, f'"{name}" is missing')
            if len(v) > n: bad(k, f'"{name}" is longer than {n} characters: {v!r}')
            return v
        lanes = story.get('lanes')
        if not isinstance(lanes, list) or not 2 <= len(lanes) <= 5: raise ValueError('incident_clock: story needs "lanes": 2 to 5 names')
        for l in lanes:
            if len(l) > 17: raise ValueError(f'incident_clock: lane name longer than 17 characters: {l!r}')
        self.lanes = lanes; self.n = len(lanes); LI = {l: i for i, l in enumerate(lanes)}
        def lane(k, v):
            if v not in LI: bad(k, f'unknown lane {v!r}; lanes are {lanes}')
            return LI[v]
        self.owner0 = LI.get(story.get('owner', lanes[0]))
        if self.owner0 is None: raise ValueError('incident_clock: "owner" is not one of the lanes')
        self.case = str(story.get('case', ''))[:34]
        self.days = {int(k): v for k, v in story.get('days', {}).items()}
        for k, b in enumerate(B):
            if b['kind'] not in KINDS or b['kind'][0] == '(': raise ValueError(f'incident_clock: beat {k}: unknown kind {b["kind"]!r}; use {[x for x in KINDS if x[0] != "("]}')
        # ---- clock time of every beat
        now = [None] * len(B)
        for k, b in enumerate(B):
            key = 'to' if b['kind'] == 'rewind' else 'at'
            if b.get(key) is not None: now[k] = minutes(b[key], f'beat {k}')
            elif b['kind'] == 'rewind': bad(k, '"to" is missing')
        if now[0] is None: now[0] = next((x for x in now if x is not None), 540)
        for k in range(1, len(B)):
            if now[k] is None:
                if B[k]['kind'] in ('compare', 'cause'): now[k] = now[k - 1]; continue
                j = next((j for j in range(k, len(B)) if now[j] is not None or B[j]['kind'] == 'rewind'), None)
                if j is None or B[j]['kind'] == 'rewind' or now[j] <= now[k - 1]: now[k] = now[k - 1] + 6
                else: now[k] = now[k - 1] + max(1, (now[j] - now[k - 1]) // (j - k + 1))
            elif B[k]['kind'] != 'rewind' and now[k] < now[k - 1]: bad(k, f'the clock would run back from {hhmm(now[k - 1])} to {hhmm(now[k])}; use a "rewind"')
        self.now = now
        # ---- trace
        tr = story.get('trace'); has = any(b['kind'] == 'metric' for b in B)
        if has and not tr: raise ValueError('incident_clock: story needs "trace" because it has metric beats')
        self.tr = tr
        if tr:
            if len(tr.get('label', '')) > 34 or not tr.get('label'): raise ValueError('incident_clock: trace "label" is missing or longer than 34 characters')
            nb = tr.get('normal'); vals = [b['value'] for b in B if isinstance(b.get('value'), (int, float))]
            self.v0 = tr.get('start', sum(nb) / 2 if nb else vals[0] if vals else 0); allv = vals + [self.v0] + list(nb or [])
            lo, hi = tr.get('min', min(allv)), tr.get('max', max(allv)); pad = (hi - lo or 1) * .1
            self.vmin, self.vmax = lo - pad, hi + pad; self.normal = nb; self.unit = tr.get('unit', '')
        # ---- items and runs
        names = list(story.get('runs', [])); 
        for r in names:
            if len(r) > 26: raise ValueError(f'incident_clock: run name longer than 26 characters: {r!r}')
        self.runs = [names[0] if names else 'First run']; self.parent = [None]; self.I = []; cur = 0; self.cur = []; self.links = []
        for k, b in enumerate(B):
            K = b['kind']; ta = b['t0']; it = None
            if K == 'event': it = It(lane=lane(k, b.get('lane')), label=txt(k, b.get('label'), 40), tone=b.get('tone'), until=minutes(b['until'], f'beat {k}') if b.get('until') else None)
            elif K == 'handover':
                own = b.get('from'); it = It(lane=lane(k, b.get('to')), src=None if own is None else lane(k, own), label=txt(k, b.get('label'), 40), keep=bool(b.get('keep')))
            elif K == 'metric':
                if not isinstance(b.get('value'), (int, float)): bad(k, '"value" must be a number')
                it = It(label=txt(k, b.get('label'), 30, need=False), value=b['value'])
            elif K == 'deadline':
                due = minutes(b.get('due', ''), f'beat {k}')
                if due <= now[k]: bad(k, '"due" must be later than the clock')
                it = It(label=txt(k, b.get('label'), 26), due=due, outcome=b.get('outcome'))
            elif K == 'resolve':
                it = It(label=txt(k, b.get('label'), 26), lane=lane(k, b['lane']) if b.get('lane') else None, value=b.get('value'), since=minutes(b['since'], f'beat {k}') if b.get('since') else None, tone='good')
            elif K == 'cause':
                w = minutes(b.get('when', ''), f'beat {k}')
                if w >= now[k]: bad(k, '"when" must be earlier than the clock')
                it = It(label=txt(k, b.get('label'), 40), lane=lane(k, b.get('lane')), tone='warn', at=w, since=minutes(b['since'], f'beat {k}') if b.get('since') else None)
            elif K == 'rewind':
                if k == 0: bad(k, 'a film cannot start with a rewind')
                nm = b.get('run')
                if nm in self.runs: new = self.runs.index(nm)
                else:
                    new = len(self.runs); self.runs.append(txt(k, nm, 26, 'run', False) or (names[new] if new < len(names) else f'Run {new + 1}')); self.parent.append((cur, now[k]))
                b['_run'] = new; b['_from'] = cur; cur = new
            elif K == 'compare':
                for q in 'ab':
                    d = b.get(q)
                    if not isinstance(d, dict) or not d.get('to'): bad(k, f'"{q}" needs run, to and text')
                    txt(k, d.get('run'), 26, q + '.run'); txt(k, d.get('text'), 18, q + '.text')
            if it:
                ic = b.get('icon') or ('tick' if b.get('tone') == 'good' else 'phone' if K == 'handover' and b.get('keep') else 'gear' if K == 'event' and b.get('until') else 'search' if K == 'event' and b.get('tone') != 'warn' else ICON.get(K))
                it.kind, it.k, it.run, it.ta, it.icon = K, k, cur, ta, ic
                if not hasattr(it, 'at'): it.at = now[k]
                self.I.append(it)
            pr = b.get('proof', [])
            if len(pr) > 3: bad(k, 'at most 3 "proof" lines')
            b['_proof'] = [[txt(k, q['text'] if isinstance(q, dict) else q, 28, 'proof line'), self.when(b, q.get('on')) if isinstance(q, dict) else None] for q in pr]
            self.cur.append(cur)
        self.metrics_owner()
        self.xmap()
        # ---- when the clock arrives at each beat, and its x keys
        self.keys = []; prev = 0.0
        for k, b in enumerate(B):
            d = b['t1'] - b['t0']; x = self.X(now[k])
            if b['kind'] == 'rewind': a0 = b['t0']; a1 = a0 + min(1.7, d * .55)
            else: a0 = max(prev, b['t0'] - .8); a1 = max(a0 + .25, b['t0'] + .2)
            if k == 0: a0, a1 = -.6, 1.5
            hold = x
            nx = B[k + 1] if k + 1 < len(B) else None
            if b['kind'] == 'resolve' or (nx and nx['kind'] == 'resolve' and now[k + 1] == now[k]): pass
            elif nx is None: hold = self.X(now[k] + 5)
            elif nx['kind'] == 'rewind': hold = x + (60 if b['kind'] != 'compare' else 0)
            elif now[k + 1] > now[k]: hold = x + min(.4 * (self.X(now[k + 1]) - x), 130)
            end = max(a1, (b['t1'] - .8) if nx and nx['kind'] != 'rewind' else b['t1'])
            self.keys.append((a0, a1, x, end, hold)); prev = end; b['_a0'], b['_a1'] = a0, a1
        for b in B:
            n = len(b['_proof']); d = max(.5, (b['t1'] - b['_a1'] - 1.6) / max(1, n)); lo = b['_a1'] + .1
            for i, q in enumerate(b['_proof']): q[1] = lo = max(lo, q[1] if q[1] is not None else b['_a1'] + .1 + i * d); lo += .35
        for it in self.I: it.ta = self.keys[it.k][1]; it.tb = self.keys[it.k][0]
        self.x_start = self.X(now[0]) - 330
        self.palette(); self.ticks()
        self._cam = [self.target(k) for k in range(len(B))]

    # ---------- preparation ----------
    def when(self, b, on):
        """Second at which these words are spoken inside the beat, or None."""
        W_ = [(n, w[1]) for w in self.s.get('words', []) if b['t0'] - .01 <= w[1] < b['t1'] for n in norm(w[0]).split()]; q = norm(on or '').split()
        for i in range(len(W_) - len(q) + 1):
            if q and all(W_[i + j][0] == q[j] for j in range(len(q))): return W_[i][1]
        if q: raise ValueError(f'incident_clock: proof words not spoken in this beat: {on!r}')
    def metrics_owner(self):
        """Ownership after every handover, run by run."""
        for it in self.I:
            if it.kind == 'handover' and it.src is None:
                own = self.owner0
                for o in self.I:
                    if o is it: break
                    if o.kind == 'handover' and not o.keep and self.inline(o, it.run) : own = o.lane
                it.src = own
            if it.kind == 'handover' and it.src == it.lane: raise ValueError(f'incident_clock: beat {it.k}: handover to the lane that already has it ({self.lanes[it.lane]!r}); set "from"')
    def inline(self, it, run):
        """Is this item part of the story of that run?"""
        lim = float('inf')
        while True:
            if it.run == run: return it.at <= lim
            if self.parent[run] is None: return False
            run, r = self.parent[run]; lim = min(lim, r)
    def xmap(self):
        """Clock minutes -> world x: true to scale where possible, stretched for labels, long gaps cut (and marked)."""
        K = set(self.now)
        for it in self.I:
            K.add(it.at)
            if it.kind == 'deadline': K.add(it.due)
            if it.until: K.add(it.until)
            it.lw = self.m.width(it.label, 40 if it.kind == 'deadline' else 36, True) if it.label else 0
        for b in self.B:
            if b['kind'] == 'compare':
                for q in 'ab': K.add(minutes(b[q]['to'])); [K.add(minutes(z)) for z in b[q].get('marks', [])]
                if b.get('from'): K.add(minutes(b['from']))
        K = sorted(K); self.T = K; xs = [0.0]; last = {}
        def bands(it):
            if it.kind in ('event', 'resolve', 'cause') and it.lane is not None: return [it.lane]
            if it.kind == 'handover': return list(range(min(it.src, it.lane), max(it.src, it.lane) + 1))
            if it.kind == 'metric': return ['trace']
            return []
        at = {}
        for it in self.I: at.setdefault(it.at, []).append((it, bands(it)))
        dues = {it.due: it for it in self.I if it.kind == 'deadline'}
        for i, k in enumerate(K):
            if i:
                g = k - K[i - 1]; x = xs[-1] + max(150, min(760, 2.7 * g))
                for it, bb in at.get(k, []):
                    for q in bb: x = max(x, last.get(q, -1e9))
                if k in dues: x = max(x, last.get('due', -1e9))
                xs.append(x)
            for it, bb in at.get(k, []):
                q = it.lane if it.kind != 'metric' else 'trace'
                if bb: last[q] = max(last.get(q, -1e9), xs[-1] + (it.lw + 50 if it.lw else 0) + 60)
            if k in dues: last['due'] = xs[-1] + max(dues[k].lw, 200) + 90
        self.xs = xs
    def X(self, m):
        T, xs = self.T, self.xs
        if m <= T[0]: return xs[0] + (m - T[0]) * 2.7
        if m >= T[-1]: return xs[-1] + (m - T[-1]) * 2.7
        i = bisect.bisect_right(T, m) - 1; return lerp(xs[i], xs[i + 1], (m - T[i]) / (T[i + 1] - T[i]))
    def M(self, x):
        T, xs = self.T, self.xs
        if x <= xs[0]: return T[0] + (x - xs[0]) / 2.7
        if x >= xs[-1]: return T[-1] + (x - xs[-1]) / 2.7
        i = bisect.bisect_right(xs, x) - 1; return lerp(T[i], T[i + 1], (x - xs[i]) / (xs[i + 1] - xs[i]))
    def ticks(self):
        """Times along the axis at least 190 px apart, plus the marks where a long gap was cut."""
        T = [self.T[0] - 720] + self.T + [self.T[-1] + 720]; out = []; lastx = -1e9; self.cuts = []
        for a, b in zip(T, T[1:]):
            xa, xb = self.X(a), self.X(b); p = (xb - xa) / (b - a)
            if b - a >= 300 and p < 1.6 and a >= self.T[0] and b <= self.T[-1]:
                self.cuts.append(((xa + xb) / 2, f'{round((b - a) / 1440)} day{"s" * (round((b - a) / 1440) > 1)}' if b - a >= 1200 else f'{round((b - a) / 60)} hours')); self.cutw = 150; continue
            step = next((s for s in (5, 15, 30, 60, 120, 240, 720, 1440) if s * p >= 190), 1440); m = math.ceil(a / step) * step
            while m < b:
                x = self.X(m)
                if x - lastx >= 150 and all(abs(x - c[0]) > 210 for c in self.cuts): out.append((x, hhmm(m))); lastx = x
                m += step
        self.tk = out
    def palette(self):
        s = self.st; T = s; gd = s['ground']; w = '#FFFFFF'
        L = {'paper': s['main'], 'tint': s['main'], 'night': mix(s['main'], s['deep'], .45), 'blueprint': mix(s['main'], s['deep'], .12), 'solid': mix(s['main'], s['deep'], .72)}[gd]
        L = toward(L, s['deep'], w, 5.4); R = hx(s['bg']); ink = hx(s['ink'])
        if gd == 'solid' and contrast(R, w) < 4.5: ink = toward(s['deep'], '#000000', R, 5)
        rwarn = toward('#D9480F', ink, R, 3.4); rgood = toward('#1F7A52', ink, R, 3.4)
        pop = toward(s['pop'], ink, R, 2.1)
        self.L = dict(bg=L, ink=hx(w), dim=mix(L, w, .78), rail=mix(L, w, .3), band=mix(L, w, .17), cut=mix(L, '#000000', .38), trace=hx(w), disc=hx(w), icon=L, warn=hx('#C23B0A'), good=hx('#1B7048'), pop=toward(s['pop'], w, L, 2.4), bar=mix(L, w, .38), route=toward(s['pop'], w, L, 2.4), ghost=mix(L, w, .55))
        self.R = dict(bg=R, ink=ink, dim=mix(R, ink, .74), rail=mix(R, ink, .22), band=mix(R, ink, .07), cut=mix(R, ink, .12), trace=ink, disc=ink, icon=R, warn=rwarn, good=rgood, pop=pop, bar=mix(R, ink, .3), route=pop, ghost=mix(R, ink, .5), big=toward(s['main'], ink, R, 4) if gd != 'solid' else ink)
        self.slip = hx('#FFFFFF'); self.sink = hx(s['deep']); self.sdim = mix(s['deep'], '#FFFFFF', .35)

    # ---------- camera ----------
    def target(self, k):
        """Camera for beat k: (function of px -> world x at screen centre, zoom, focus: 0 trace .. 1 lanes)."""
        b = self.B[k]; K = b['kind']; x = self.keys[k][2]; fr = (.45, .54, .40, .50)[k % 4]; z = (1.0, 1.08, 1.0, 1.04)[(k * 7 // 3) % 4]
        fo = {'metric': 0.0, 'event': .75, 'handover': 1.0, 'deadline': .35, 'rewind': .1, 'compare': .85, 'cause': .6, 'resolve': .35}[K]
        if not self.tr: fo = 1.0
        if b.get('proof'): fr = .42
        follow = lambda px, fr=fr, z=z: px + (.5 - fr) * W / z
        if K == 'deadline':
            due = self.X(minutes(b['due'])); fr = .42; z = clamp(.36 * W / max(1, due - x), .42, 1.05); return lambda px: follow(px, fr, z), z, fo
        if K == 'rewind':
            back_ = self.keys[k - 1][4] - x; z = clamp(.5 * W / max(1, back_), .5, 1.0); fr = .42; return lambda px: follow(px, fr, z), z, fo
        if K == 'cause':
            xc = self.X(minutes(b['when'])); z = clamp((.80 - .25) * W / max(1, x - xc), .55, 1.0); cx = xc + (.5 - .25) * W / z; return lambda px: cx, z, fo
        if K == 'compare':
            x0 = self.cmp0(k); x1 = max(self.X(minutes(b[q]['to'])) for q in 'ab'); l = 480 if x > x1 - 50 else 720
            z = clamp((W - 150 - l) / max(1, x1 - x0), .2, 1.15); z = min(z, max(.2, (1490 - l) / max(1, x - x0))); cx = x0 + (W / 2 - l) / z; return lambda px: cx, z, fo
        if K == 'resolve': z = 1.0; fr = .46
        return (lambda px: follow(px, fr, z)), z, fo
    def cmp0(self, k):
        b = self.B[k]
        if b.get('from'): return self.X(minutes(b['from']))
        r = [self.now[j] for j in range(k) if self.B[j]['kind'] == 'rewind']; return self.X(r[-1] if r else self.now[0])
    def beat(self, t):
        k = 0
        while k + 1 < len(self.B) and t >= self.B[k + 1]['_a0']: k += 1
        return k
    def cam(self, t, k, px):
        c = None
        for j in range(max(0, k - 3), k + 1):
            f, z, fo = self._cam[j]; v = (f(px) - px, math.log(z), fo)
            if c is None: c = v
            else:
                a = self.B[j]['_a0']; p = seg(t, a, 1.7 if self.B[j]['kind'] in ('compare', 'cause', 'rewind') or self.B[j - 1]['kind'] in ('compare', 'cause') else 1.25, inout); c = tuple(lerp(c[i], v[i], p) for i in range(3))
        return px + c[0], math.exp(c[1]), c[2]
    def clock(self, t, k):
        a0, a1, x, e, hold = self.keys[k]; x0 = self.keys[k - 1][4] if k else self.x_start
        if t < a1: return lerp(x0, x, seg(t, a0, a1 - a0, inout if self.B[k]['kind'] == 'rewind' or k == 0 else lambda p: p * p * (3 - 2 * p)))
        return lerp(x, hold, clamp((t - a1) / max(.01, e - a1)))

    # ---------- trace ----------
    def pts(self, run, t):
        return sorted(((it.x, it.value) for it in self.I if it.kind in ('metric', 'resolve') and it.value is not None and self.inline(it, run) and t >= it.tb), key=lambda q: q[0])
    def val(self, P, x):
        v = self.v0; 
        for xp, q in P:
            if x <= xp - 110: break
            v = lerp(v, q, inout(clamp((x - xp + 110) / 110)))
        return v
    def wig(self, x): return (math.sin(x * .061) + .7 * math.sin(x * .143 + 1.3) + .5 * math.sin(x * .317 + 4)) / 2.2

    # ---------- drawing ----------
    def draw(self, g, t):
        for it in self.I:
            if not hasattr(it, 'x'): it.x = self.X(it.at)
        k = self.beat(t); b = self.B[k]; px = self.clock(t, k); now = self.M(px + 1e-6); cx, z, fo = self.cam(t, k, px)
        S = lambda x: (x - cx) * z + W / 2
        run, gh = 0, None
        for j in range(k + 1):
            q = self.B[j]
            if q['kind'] == 'rewind':
                fwd = self.keys[j][2] > self.keys[j - 1][4]
                if t >= q['_a0']: gh = q['_from']
                if t >= (q['_a0'] if fwd else q['_a1']): run = q['_run']
        bot = lerp(604, 470, fo) if self.tr else 330; ax = bot + 40; lt = ax + 66; pitch = (FLOOR - lt) / self.n
        E = dict(t=t, k=k, b=b, px=px, now=now, S=S, z=z, run=run, gh=gh, bot=bot, ax=ax, lt=lt, pitch=pitch, rail=lambda i: lt + pitch * (i + 1) - 26, sp=S(px),
                 cmp=self.fade(t, 'compare'), owner=self.owner_at(run, px, t))
        g.clear(self.R['bg']); sp = E['sp']; g.rect(0, 0, sp, H, self.L['bg'])
        for P, x0, x1, past in ((self.L, 0, min(W, sp), True), (self.R, max(0, sp), W, False)):
            if x1 - x0 < 1: continue
            g.push(); g.c.rectangle(x0, 0, x1 - x0, H); g.c.clip(); self.world(g, E, P, past, x0, x1); g.pop()
        self.fuse(g, E); self.tip(g, E); self.sticky(g, E); self.digits(g, E); self.corner(g, E); self.slips(g, E)
    def fade(self, t, kind):
        a = 0
        for j, b in enumerate(self.B):
            if b['kind'] == kind and b['_a0'] - .1 <= t: a = max(a, seg(t, b['_a0'], .6) * (1 - seg(t, b['t1'] - .3, .5) if j + 1 < len(self.B) else 1))
        return a
    def owner_at(self, run, px, t):
        o = self.owner0
        for it in self.I:
            if it.kind == 'handover' and not it.keep and it.x <= px + .5 and t >= it.ta and self.inline(it, run): o = it.lane
        return o
    def world(self, g, E, P, past, x0, x1):
        t, S, z, px, run, gh = E['t'], E['S'], E['z'], E['px'], E['run'], E['gh']; sp = E['sp']; la = 1 - E['cmp']; rail = E['rail']
        w0, w1 = E['px'] + (x0 - sp) / z, E['px'] + (x1 - sp) / z       # visible world range of this side
        # axis
        ax = E['ax']; g.line([(x0, ax), (x1, ax)], P['rail'], 4)
        for i, (x, lab) in enumerate(self.tk):
            if not w0 - 200 < x < w1 + 200: continue
            keep = 1 if i % 8 == 0 else 2 if i % 4 == 0 else 4 if i % 2 == 0 else 8
            a = clamp((1200 / keep * z - 100) / 40) if keep > 1 else 1
            g.line([(S(x), ax - 9), (S(x), ax + 9)], P['dim'], 4, a=a); a *= clamp((S(x) - SIDE - 60) / 30) * clamp((W - 60 - S(x)) / 30); g.text(lab, S(x), ax + 46, 34, P['dim'], align='c', a=a)
        for x, lab in self.cuts:
            if w0 - 300 < x < w1 + 300:
                X = S(x); g.rect(X - 26, ax - 6, 52, 12, P['bg']); [g.line([(X + d - 6, ax + 13), (X + d + 6, ax - 13)], P['ink'], 5) for d in (-22, 22)]; g.text(lab, X, ax + 46, 34, P['ink'], True, align='c', a=clamp((X - SIDE - 90) / 30) * clamp((W - 90 - X) / 30))
        # lanes
        for i in range(self.n): g.line([(x0, rail(i)), (x1, rail(i))], P['rail'], 3, a=la)
        if self.tr: self.trace(g, E, P, past, w0, w1)
        for it in self.I:                                              # flags lie under every label
            if it.kind == 'deadline' and t >= it.ta - .02:
                if self.inline(it, run) and it.at <= E['now'] + 1: self.flag(g, E, P, it, False)
                elif gh is not None and self.inline(it, gh) and not self.inline(it, run) and not past: self.flag(g, E, P, it, True)
        # ghost first, then the run being played
        if gh is not None and gh != run or gh is not None and not past: self.items(g, E, P, past, gh, True, w0, w1, la)
        self.items(g, E, P, past, run, False, w0, w1, la)
        self.links_(g, E, P, la)
        if E['cmp'] > 0: self.compare(g, E, P)
    def items(self, g, E, P, past, run, ghost, w0, w1, la):
        t, S, px, rail, z = E['t'], E['S'], E['px'], E['rail'], E['z']
        # route of the work
        own = self.owner0; segs = []; xs = self.x_start - 3000; hs = [i for i in self.I if i.kind == 'handover' and self.inline(i, run) and t >= i.ta]; hs.sort(key=lambda i: (i.x, i.k)); lim = px
        if ghost: R = [i.x for i in self.I if i.run == run]; lim = max(R + [px]) if not past else px
        for h in hs:
            if h.keep or (h.x > lim + .5): continue
            segs.append((xs, h.x, own)); own = h.lane; xs = h.x
        segs.append((xs, lim, own)); col = P['ghost'] if ghost else P['route']; lw = 6 if ghost else 13; dash = (2, 16) if ghost else None
        if not (ghost and past):
            for a, b, l in segs:
                if b > w0 - 60 and a < w1 + 60:
                    X0, X1 = max(S(a), -80), min(S(b), W + 80)
                    if ghost: X0 = max(X0, S(px))
                    if X1 > X0: g.line([(X0, rail(l)), (X1, rail(l))], col, lw, a=la * (1 if not ghost else .8), dash=dash)
        near = []
        for it in sorted((i for i in self.I if t >= i.ta - .02 and self.inline(i, run)), key=lambda i: i.k):
            right = max(it.x, self.X(it.until) if it.until else 0, it.due_x if it.kind == 'deadline' else 0) if it.kind != 'deadline' else self.X(it.due)
            if right < w0 - 900 or it.x > w1 + 300 and it.kind != 'deadline': continue
            if ghost and it.x <= px + 1 and it.kind != 'deadline' and (past or self.inline(it, E['run'])): continue
            if ghost and it.kind == 'deadline' and self.inline(it, E['run']): continue
            if not ghost and it.x > px + 1 and it.kind != 'deadline': continue
            near.append(it)
        for it in near:
            a = la; p = seg(t, it.ta, .5); X = S(it.x)
            if it.kind == 'deadline': continue
            if it.kind == 'metric' or it.lane is None: self.mlabel(g, E, P, it, ghost, near); continue
            Y = rail(it.lane); col = P['ghost'] if ghost else P['disc']
            if it.until and not ghost:
                end = min(px, self.X(it.until))
                if S(end) - X > 2: g.rect(X, Y - 12, S(end) - X, 24, P['bar'], r=12, a=a)
                if not past:
                    X1 = S(self.X(it.until)); xs_ = max(X, S(px)); 
                    if X1 > xs_: g.line([(xs_, Y), (X1 - 6, Y)], P['ghost'], 5, a=a * p, dash=(14, 12))
            if it.kind == 'handover':
                Y0 = rail(it.src); q = seg(t, it.ta - .05, .7, inout); s = 1 if Y > Y0 else -1
                if it.keep or ghost: g.line([(X, Y0), (X, Y - s * 34)], P['ink'] if not ghost else P['ghost'], 5, p=q, a=a, dash=(5, 13))
                else: g.line([(X, Y0), (X, Y)], P['route'], 13, p=q, a=a)
                g.circle(X, Y0, 11, P['route'] if not ghost else P['ghost'], a=a); yy = lerp(Y0, Y, q); r = 24
            else:
                q = seg(t, it.ta - .12, .5, lambda v: v * v); yy = lerp(E['ax'], Y, q); r = 24
                if t < it.ta + 2 and not ghost: u = seg(t, it.ta + .36, 1.1); g.circle(X, Y, 24 + 46 * u, None, P['ink'], 5 * (1 - u) + .1, a=a * (1 - u) * (u > 0))
            tone = {'warn': P['warn'], 'good': P['good']}.get(it.tone)
            if ghost: g.circle(X, yy, 18, P['bg'], P['ghost'], 4, a=a)
            else: g.circle(X, yy, r + 4, P['bg'], a=a); g.circle(X, yy, r, (tone if not past else P['disc']) or P['disc'], a=a); g.icon(it.icon, X, yy, 27, (P['icon'] if not tone else tone if past else P['bg']), a=a)
            # label: gives way to newer neighbours when the camera is far out or the lanes are tight
            al = clamp((E['pitch'] - 48) / 10) if it is not near[-1] else 1
            for o in near:
                if o is not it and o.lane is not None and o.x > it.x and (o.lane == it.lane or o.kind == 'handover' and min(o.src, o.lane) <= it.lane <= max(o.src, o.lane)): al = min(al, clamp((S(o.x) - 34 - (X + 38 + it.lw)) / 24 + 1))
            al *= seg(t, it.ta + .1, .45); 
            if ghost: al *= .95 * (not any(o.lane == it.lane and -30 < S(o.x) - X < it.lw + 80 or o.lane == it.lane and 0 <= X - S(o.x) < o.lw + 60 for o in self.I if o.kind != 'deadline' and o.lane is not None and t >= o.ta and self.inline(o, E['run']) and o.x <= px + 1))
            lx = X + 38
            if lx < SIDE + 60:
                room = (min(S(self.X(it.until)), W) if it.until else X) - it.lw - 10; lx = max(lx, min(SIDE + 60, room)); al *= clamp((lx - SIDE - 25) / 30)
                for o in near:
                    if o.kind == 'handover' and min(o.src, o.lane) <= it.lane <= max(o.src, o.lane): al *= clamp(max(lx - S(o.x) - 20, S(o.x) - 20 - lx - it.lw) / 24)
            if ghost: al *= clamp((X - E['sp']) / 30 + 1)
            if ghost or lx < E['sp'] - 60 or E['sp'] > .6 * W: al *= clamp((W - 50 - lx - it.lw) / 30)
            g.text(it.label, lx, Y - 21, 36, P['ink'] if not ghost else P['dim'], not ghost, a=a * al)
    def flag(self, g, E, P, it, ghost):
        t, S = E['t'], E['S']; p = seg(t, it.ta, .7); xd = self.X(it.due); X = S(xd); done = E['px'] >= xd; off = X > W - 70
        if off or X < SIDE - 40: return
        la = (1 - E['cmp']) * clamp((X - SIDE + 40) / 60)
        col = P['ghost'] if ghost else P['pop'] if not done else P['ink']; bot = E['ax']
        g.line([(X, 262), (X, bot)], col, 5, p=p, a=1 - .75 * E['cmp'], dash=None if not ghost else (4, 14)); lw = max(it.lw, 200); left = X + 26 + lw > W - 50; tx = X - 26 if left else X + 26; al = 'r' if left else 'l'
        g.poly([(X, 262), (X + (-18 if left else 18), 272), (X, 284)], fill=col, a=p)
        g.text(it.label, tx, 296, 40, P['ink'] if not ghost else P['dim'], True, align=al, a=p * la)
        out = {'met': 'met', 'missed': 'missed'}.get(it.outcome) if done and it.run == E['run'] else None
        g.text(hhmm(it.due) + (f', {out}' if out else ''), tx, 338, 36, P['dim'], align=al, a=p * la)
    def mlabel(self, g, E, P, it, ghost, near):
        if not it.label: return
        S = E['S']; X = S(it.x); y = self.Y(E, it.value if it.value is not None else self.val(self.pts(it.run, E['t']), it.x)); a = seg(E['t'], it.ta + .1, .4) if not ghost else .9
        nx = min([S(o.x) - 110 * E['z'] for o in near if o is not it and o.kind in ('metric', 'resolve') and o.value is not None and o.x > it.x] + [W])
        g.circle(X, y, 11 if not ghost else 8, P['trace'] if not ghost else P['ghost'], a=1)
        if ghost:
            lx = X + 24; a *= clamp((W - 50 - lx - it.lw) / 30) * clamp((X - E['sp'] - 250) / 30); y0 = y + 52 if y < E['bot'] - 70 else y - 26
        else:
            y0 = y + 52 if y < TOP + 40 else y - 26
            lim = min(nx, E['sp']); lx = max(X + 24, min(SIDE + 60, lim - it.lw - 14)); a *= clamp((lim - lx - it.lw) / 30) * clamp((lx - SIDE - 25) / 30)
        y0 = clamp(y0, TOP - 4, E['bot'] + 6); b = self.B[E['k']]
        if b['kind'] == 'cause': a *= 1 - seg(E['t'], b['_a0'], .4)
        if b['kind'] == 'rewind': a *= max(1 - seg(E['t'], b['_a0'], .3), seg(E['t'], b['_a1'] + .3, .4))
        for o in near:
            if o.kind == 'deadline' and not ghost: xd = S(self.X(o.due)); a *= clamp(max(lx - xd - 12, xd - 12 - lx - it.lw) / 24)
        if ghost and a > 0: g.rect(lx - 8, y0 - 32, it.lw + 10, 42, P['bg'], a=a * .92)
        g.text(it.label, lx, y0, 36, P['ink'] if not ghost else P['dim'], not ghost, a=a)
    def Y(self, E, v): return lerp(E['bot'], TOP, clamp((v - self.vmin) / (self.vmax - self.vmin), -.05, 1.05))
    def trace(self, g, E, P, past, w0, w1):
        t, S, z, px, run, gh = E['t'], E['S'], E['z'], E['px'], E['run'], E['gh']; Y = lambda v: self.Y(E, v); amp = (self.vmax - self.vmin) * .012
        if self.normal: g.rect(S(w0), Y(self.normal[1]), S(w1) - S(w0), max(6, Y(self.normal[0]) - Y(self.normal[1])), P['band'])
        st = 7 / z
        def path(P_, a, b):
            n = max(2, int((b - a) / st)); q = [p for p in P_ if a - 200 < p[0] < b + 200]; before = [p for p in P_ if p[0] <= a - 200][-1:]; q = before + q; a0 = math.floor(a / st) * st
            return [(S(x), Y(self.val(q, x) + amp * self.wig(x))) for x in [a] + [a0 + st * i for i in range(1, n + 1)] + [b] if a <= x <= b]
        if gh is not None and gh != run or gh is not None and not past:
            G_ = self.pts(gh, t); end = max([i.x for i in self.I if self.inline(i, gh) and i.ta <= t and i.kind != 'deadline'] + [0]) + 70; R0 = max(w0, self.keys[max(j for j in range(E['k'] + 1) if self.B[j]['kind'] == 'rewind')][2])
            if not past: R0 = max(R0, px)
            if min(w1, end) - R0 > 10: g.line(path(G_, R0, min(w1, end)), P['ghost'], 6, dash=(3, 14))
        if not past: return
        b = min(px, w1); L = path(self.pts(run, t), w0, b)
        if self.normal:
            for edge, over in ((self.normal[0], False), (self.normal[1], True)):
                ye = Y(edge); q = [(x, min(y, ye) if over else max(y, ye)) for x, y in L]
                if any(abs(y - ye) > 5 for _, y in q): g.poly([(q[0][0], ye)] + q + [(q[-1][0], ye)], fill=P['cut'])
        g.line(L, P['trace'], 7)
    def links_(self, g, E, P, la):
        t, S = E['t'], E['S']
        for it in self.I:
            if it.kind != 'cause' or t < it.ta or not self.inline(it, E['run']): continue
            a = clamp(1 - (t - self.B[it.k]['t1']) / 1.0) if it.k + 1 < len(self.B) else 1
            if a <= 0: continue
            if it.since is not None: xs = self.X(it.since)
            else:
                m = [i.x for i in self.I if i.kind == 'metric' and self.inline(i, it.run) and i.x > it.x and i.k < it.k]; xs = m[-1] if m else E['px']
            y0 = self.Y(E, self.val(self.pts(E['run'], t), xs)) if self.tr else E['ax']; X0, X1 = S(xs), S(it.x); yt = 330
            pts = g.curve((X0, y0), (X0, yt - 60), (X1, yt - 60), (X1, E['ax'] - 26), 36)
            g.line(pts, P['pop'], 9, p=seg(t, it.ta + .2, 1.3, inout), a=a, head=34); g.circle(X0, y0, 15, P['pop'], a=a)
    def compare(self, g, E, P):
        k = max(j for j in range(E['k'] + 1) if self.B[j]['kind'] == 'compare'); b = self.B[k]; t, S, a = E['t'], E['S'], E['cmp']; x0 = self.cmp0(k); h = (FLOOR - E['lt']) / 2
        for i, q in enumerate('ab'):
            d = b[q]; xe = self.X(minutes(d['to'])); pr = seg(t, b['_a0'] + .5, 2.0, inout); XM = max(self.X(minutes(b[r]['to'])) for r in 'ab'); e = min(xe, lerp(x0, XM, pr)); y = E['lt'] + h * i + 14; bh = h - 34; X0, X1 = S(x0), S(e)
            col = P['ink'] if i == 0 else P['pop']; tc = P['bg'] if i == 0 else toward(self.st['deep'], '#000000', P['pop'], 4.5)
            g.rect(X0, y, X1 - X0, bh, col, r=10, a=a)
            for z_ in d.get('marks', []):
                xm = self.X(minutes(z_)); u = seg(t, b['_a0'] + .5 + 2.0 * clamp((xm - x0) / max(1, XM - x0)), .4, back)
                if u > 0 and xm <= e + 2: g.line([(S(xm), y - 6), (S(xm), y + bh + 6)], P['bg'], 12, a=a * u); g.circle(S(xm) - 44, y + bh / 2, 27 * u, tc, a=a); g.icon('doc', S(xm) - 44, y + bh / 2, 28, col, a=a * u)
            ed = sorted([X0 - (0 if d.get('marks') else 20)] + [v for z_ in d.get('marks', []) for v in (S(self.X(minutes(z_))) - 80, S(self.X(minutes(z_))))] + [S(xe)]); tw = g.width(d['text'], 46, True); gaps = [(ed[i + 1] - ed[i], ed[i]) for i in range(0, len(ed) - 1, 2)]; gw, gx = max(gaps)
            if gw < tw + 40: gx, gw = S(XM) + 30 - 26, tw + 60; tc = P['ink']                      # no room inside: next to the bar
            g.text(d['text'], gx + (32 if d.get('marks') else 50), y + bh / 2 + 16, 46, tc, True, a=a * clamp((X1 - gx - tw - 50) / 40) if gx < X1 else a * seg(t, b['_a0'] + 2.4, .4))
    # ---------- things that sit on the border or on the screen ----------
    def fuse(self, g, E):
        d = self.next_due(E)
        if not d: return
        X = min(E['S'](self.X(d.due)), W - 60); p = seg(E['t'], d.ta, .8); sp = max(E['sp'], 0)
        if X - sp < 4: return
        g.line([(sp, E['ax']), (lerp(sp, X, p), E['ax'])], self.R['pop'], 14)
        if E['S'](self.X(d.due)) > W - 60: g.poly([(W - 60, E['ax'] - 22), (W - 30, E['ax']), (W - 60, E['ax'] + 22)], fill=self.R['pop'], a=p)
        f = 1 + .25 * math.sin(E['t'] * 21) * math.sin(E['t'] * 13); g.circle(sp, E['ax'], 17 * f, self.R['pop']); g.circle(sp, E['ax'], 8, '#FFFFFF')
    def next_due(self, E):
        c = [i for i in self.I if i.kind == 'deadline' and E['t'] >= i.ta and self.inline(i, E['run']) and self.X(i.due) > E['px'] + 1 and i.at <= E['now'] + 1]
        return min(c, key=lambda i: i.due) if c else None
    def tip(self, g, E):
        sp = E['sp']
        if not 0 < sp < W: return
        if E['cmp'] < 1:                                                   # the work itself, pushing into the future
            y = E['rail'](E['owner']); it = next((i for i in reversed(self.I) if i.kind == 'handover' and not i.keep and i.ta <= E['t'] and self.inline(i, E['run'])), None)
            if it and it.lane == E['owner']: y = lerp(E['rail'](it.src), y, seg(E['t'], it.ta - .05, .7, inout))
            g.poly([(sp, y - 17), (sp + 14, y - 17), (sp + 36, y), (sp + 14, y + 17), (sp, y + 17)], fill=self.R['route'], a=1 - E['cmp'])
        if not self.tr: return
        v = self.val(self.pts(E['run'], E['t']), E['px']); y = self.Y(E, v); tgt = [q for q in self.pts(E['run'], E['t']) if q[0] <= E['px'] + 111]
        dec = 1 if any(isinstance(q[1], float) and q[1] % 1 for q in tgt[-1:]) else 0; s = f'{v:.{dec}f}{self.unit if len(self.unit) < 2 else " " + self.unit}'
        ok = not self.normal or self.normal[0] - .5 <= v <= self.normal[1] + .5; big = lerp(66, 48, clamp((604 - E['bot']) / 134)); w = g.width(s, big, True) + 44; h = big * 1.36; ty = clamp(y - h / 2, TOP - 14, E['bot'] + 20 - h)
        g.rect(sp + 20, ty, w, h, '#1F7A52' if ok else '#D9480F', self.R['bg'], 6, 12); g.text(s, sp + 20 + w / 2, ty + h / 2 + big * .36, big, '#FFFFFF', True, align='c'); g.circle(sp, y, 15, '#FFFFFF', '#1F7A52' if ok else '#D9480F', 8)
        m = [i for i in self.I if i.kind == 'metric' and i.label and E['t'] >= i.ta - .1 and i.x <= E['px'] + 1 and self.inline(i, E['run'])]
        if m:
            i = max(m, key=lambda q: (q.x, q.k)); lx = sp + 20 + w + 22; a = seg(E['t'], i.ta, .4) * (1 - seg(E['t'], self.B[i.k]['t1'] - .7, .4)) * (E['k'] <= i.k + 1) * clamp((E['S'](i.x) + 24 + i.lw - sp) / 30 + 1)
            if a > 0: g.rect(lx - 10, ty + h / 2 - 28, i.lw + 20, 56, self.R['bg'], a=a); g.text(i.label, lx, ty + h / 2 + 13, 36, self.R['ink'], True, a=a)
    def sticky(self, g, E):
        P, ca = self.L, E['cmp']; bg = P['bg']; g.rect(0, 250, SIDE, H - 250, bg)
        for i in range(6): g.rect(SIDE + i * 8, 250, 8, H - 250, bg, a=1 - (i + 1) / 7)
        x = 60; w = SIDE - x + 10
        if self.tr:
            L = g.wrap(self.tr['label'], 34, w, True)
            for i, l in enumerate(L[:3]): g.text(l, x, 372 + i * 40, 34, P['ink'], True)
            if self.normal: g.text(f'usual {self.normal[0]:g}–{self.normal[1]:g}{self.unit if len(self.unit) < 2 else ""}', x, 372 + len(L[:3]) * 40 + 4, 34, P['dim'])
        if self.s.get('invented', True): g.text('Invented data', x, E['ax'] + 46, 34, P['dim'], italic=True)
        for i, l in enumerate(self.lanes):
            y = E['rail'](i); on = i == E['owner']; sz = 34
            while sz > 28 and g.width(l, sz, True) > w - 6: sz -= 1
            if on: g.rect(x - 18, y - 27, g.width(l, sz, True) + 36, 54, P['ink'], r=27, a=1 - ca)
            g.text(l, x, y + 12, sz, P['bg'] if on else P['ink'], True, a=1 - ca)
        if ca > 0:
            b = self.B[max(j for j in range(E['k'] + 1) if self.B[j]['kind'] == 'compare')]; h = (FLOOR - E['lt']) / 2
            for i, q in enumerate('ab'):
                L = g.wrap(b[q]['run'], 38, w + 20, True); y = E['lt'] + h * i + 14 + (h - 34) / 2 - (len(L) - 1) * 23 + 13
                for j, l in enumerate(L): g.text(l, x, y + j * 46, 38, P['ink'], True, a=ca)
    def digits(self, g, E):
        sp = E['sp']; c = clamp(sp, 700, W - 400); m = E['now']; mm = m % 1440; u = m % 10; ur = inout(clamp((u % 1 - .88) / .12))
        roll9 = ur if int(u) == 9 else 0; ten = int(mm % 60) // 10; tr_ = roll9 if ten == 5 else 0; ho = int(mm // 60); hr = tr_; h2 = hr if ho % 10 == 9 or ho == 23 else 0
        D = [(-218, ho // 10, h2, ((ho + 1) % 24) // 10), (-80, ho % 10, hr, ((ho + 1) % 24) % 10), (96, ten, roll9, (ten + 1) % 6), (234, int(u), ur, (int(u) + 1) % 10)]
        stop = 1 if self.B[E['k']]['kind'] == 'resolve' and E['t'] > self.B[E['k']]['_a1'] else 0
        for P, x0, x1, big in ((self.L, 0, sp, self.L['ink']), (self.R, sp, W, self.R['big'])):
            x0, x1 = clamp(x0, 0, W), clamp(x1, 0, W)
            if x1 <= x0: continue
            g.push(); g.c.rectangle(x0, 44, x1 - x0, 198); g.c.clip(); n = len(g.texts)
            for dx, a, r, b in D:
                X = c + dx - 8; g.text(str(a), X, 226 - r * 196, 226, big, True, align='c')
                if r > 0: g.text(str(b), X, 226 + (1 - r) * 196, 226, big, True, align='c')
            del g.texts[n:]; g.pop()
        for y in (112, 186):
            for P, x0, x1 in ((self.L, 0, sp), (self.R, sp, W)):
                if x1 - x0 > 0: g.push(); g.c.rectangle(x0, 0, x1 - x0, 300); g.c.clip(); g.circle(c, y, 15, P['ink'] if P is self.L else P['big']); g.pop()
    def corner(self, g, E):
        """Top left: which run and which day. Top right: the countdown. Middle: rewind chevrons."""
        t, k = E['t'], E['k']; P = self.L; rew = [j for j in range(k + 1) if self.B[j]['kind'] == 'rewind']; w = 300
        sw = [(-9, self.case)] + [(self.B[j]['_a0'] + .3, self.runs[self.B[j]['_run']]) for j in rew]; a = seg(t, sw[-1][0], .5)
        for s, al in ((sw[-2][1] if len(sw) > 1 else '', 1 - clamp(a * 2)), (sw[-1][1], clamp(a * 2 - 1) if len(sw) > 1 else 1)):
            if s and al > 0:
                for i, l in enumerate(g.wrap(s, 40, w, True)[:3]): g.text(l, 60, 96 + i * 48, 40, P['ink'], True, a=al)
        d = math.floor(E['now'] / 1440); lab = self.days.get(d) or ('' if d == 0 else f'{-d} day{"s" * (d < -1)} earlier' if d < 0 else 'Next day' if d == 1 else f'{d} days later')
        g.text(lab, 60, 240, 36, P['dim'])
        b = self.B[k]; nd = self.next_due(E)
        if nd: 
            busy = max([self.slip_a(t, j) for j in range(max(0, k - 1), k + 1)]); a = (1 - busy) * seg(t, nd.ta + .2, .5); x = W - 60; X0 = max(E['sp'], 700) + 390
            if X0 < 1480: s = span(nd.due - math.floor(E['now'])); g.text(s, x, 158, 84 if g.width(s, 84, True) < x - X0 else 60, self.R['ink'], True, align='r', a=a); g.text(f'until {nd.label[0].lower() + nd.label[1:] if nd.label[1:2].islower() else nd.label}', x, 210, 36, self.R['dim'], align='r', a=a)
        if b['kind'] == 'rewind' and t < b['_a1'] + .3:
            u = seg(t, b['_a0'], .3) * (1 - seg(t, b['_a1'], .3)); y = (TOP + E['bot']) / 2
            for i in range(3): X = E['sp'] - 90 - i * 84 - 40 * math.sin(t * 9 - i); g.line([(X, y - 52), (X - 46, y), (X, y + 52)], P['ink'], 20, a=u * (1 - .28 * i))
    def slip_a(self, t, j):
        b = self.B[j]
        if not (b.get('proof') or b['kind'] == 'resolve'): return 0
        last = j + 1 >= len(self.B); return seg(t, b['_a1'], .5) * (1 if last else 1 - seg(t, b['t1'] - .75, .4))
    def slips(self, g, E):
        """Evidence printed from the top edge, on the empty future."""
        t = E['t']
        for j in range(max(0, E['k'] - 1), E['k'] + 1):
            b = self.B[j]; a = self.slip_a(t, j)
            if a <= 0: continue
            x = max(clamp(E['sp'], 700, W - 400) + 400, 1130); w = W - 60 - x
            if w < 420: x = W - 60 - 560; w = 560
            if b.get('proof'):
                L = b['_proof']; sz = 46
                while max(g.width(q, sz, mono=True) for q, _ in L) > w - 60 and sz > 30: sz -= 1
                lh = 72; vis = sum(seg(t, q[1], .4) for q in L); yb = (20 + lh * vis) * a * clamp(vis * 4)
                if yb < 1: continue
                g.shadow(x, -20, w, yb + 20, 10, a=.2 * a); g.push(); g.c.rectangle(x, 0, w, yb); g.c.clip(); g.rect(x, -20, w, yb + 20, self.slip, r=10)
                for i, (q, ts) in enumerate(L):
                    g.text(q, x + 30, 68 + lh * i, sz, self.sink, mono=True, a=seg(t, ts, .3))
                    if i: g.line([(x + 30, 20 + lh * i), (x + w - 30, 20 + lh * i)], self.sdim, 2, a=.35)
                g.pop()
            else:
                it = next(i for i in self.I if i.k == j); h = 206 if it.since is not None else 120; yb = h * a; g.shadow(x, -20, w, yb + 20, 10, a=.2 * a); g.rect(x, -20, w, yb + 20, '#1F7A52', r=10); g.push(); g.c.rectangle(x, 0, w, yb); g.c.clip()
                sz = 44
                while g.width(it.label, sz, True) > w - 130 and sz > 34: sz -= 1
                g.text(it.label, x + 96, 84, sz, '#FFFFFF', True); g.icon('tick', x + 52, 70, 42, '#FFFFFF')
                if it.since is not None: g.text(span(it.at - it.since), x + 30, 172, 70, '#FFFFFF', True)
                g.pop()

def make(story, style, size):
    if size[0] < size[1]: raise ValueError('incident_clock is made for 16:9 only')
    f = Film(story, style)
    for it in f.I: it.x = f.X(it.at); it.due_x = f.X(it.due) if it.kind == 'deadline' else 0
    return f
