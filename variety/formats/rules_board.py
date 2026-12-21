"""Rules Board: the process is played as a board game seen at a slight angle.

One table, one or more boards on it. Tiles drop in and form the path, dockets hop along it and are counted, rule cards are
dealt to the top of the screen, gates let a docket pass or send it back, dead tiles leave and the path closes up.
make() turns the beats into keyframes (tile places, links, hops, camera); draw() only reads them."""
import bisect, math
from variety.core import G, clamp, lerp, inout, out3, back, seg, pulse, hx, mix, ICONS

NAME = 'rules_board'; TITLE = 'Rules of the Board'; VERTICAL = False
_T = ("tile = {label: up to 2 lines of about 10 characters, id?: when a label is used twice, type?: start|task|condition|stop|plain, "
      "icon?: a core icon, sub?: up to 6 characters shown instead of the icon, from?: id of the tile it branches from, line?: 'no' = rejected route}")
KINDS = {
    'lay': 'Tiles drop onto the board. tiles: 1-14 of ' + _T + '. after?: id, insert behind that tile. detour?: true = the new tiles become a loop leaving `after`. board?: name (max 26) = start a new board. piece?: label of a docket to stand on the first tile',
    'move': 'A docket hops tile by tile. piece: label (max 9), to: tile id, from?: tile id (starts there, move counter back to 0)',
    'card': 'Rule cards are dealt and flip. cards: 1-3 of {title: max 18, text?: max 44, items?: 1-3 of max 18, icon?, verdict?: yes|no}, at?: tile ids to raise',
    'gate': 'A barrier stands in front of tiles. at: 1-6 tile ids, open: true|false, card?: one card as above',
    'block': 'A docket is stopped and sent back. piece, at: tile it tries to enter, to: tile it is sent to, from?, card?',
    'mark': 'Groups of tiles rise one after the other and are numbered. groups: 1-3 of {tiles: ids, title: max 18, text?: max 44}',
    'shortcut': 'A raised bridge links two tiles; later moves use it. from, to: tile ids, card?',
    'remove': 'Tiles leave and the path closes up. tiles: ids, into?: {title: max 34} = tiles with a `sub` value fly into a table (max 8), relabel?: {id: new label}, read_by?: tile id that now reads the table, card?',
    'edit': 'One value in the table changes. row: label of the tile that went into it, value: max 7, piece?, from?, to?: a docket then runs the path',
    'score': 'Counter. label: max 9, value: whole number, from?: whole number',
    'recap': 'The camera rises over everything. cards: 1-3 as above',
}
TRAITS = dict(stage='tabletop', camera='tilt-pan-orbit', motion='drop|hop|flip|reflow', opening='first tiles drop on an empty table', transition='camera travel')

PX, PY, TW, TH, TZ = 304, 262, 270, 200, 20      # cell pitch, tile size, tile thickness
SQ, HZ = .74, .72                                # how flat the table looks, how tall upright things look
ZMIN, ZMAX = .85, 1.55
STRIP = (70, 1230); TABW = 1320; TOP, STRIPH = 58, 250
COLS = (7, 5, 6); YAW = (-.034, .05, -.06, .036)
TYPES = ('start', 'task', 'condition', 'stop', 'plain')

def lum(c):
    f = lambda v: v / 12.92 if v <= .03928 else ((v + .055) / 1.055) ** 2.4
    r, g, b = map(f, hx(c)[:3]); return .2126 * r + .7152 * g + .0722 * b
def ink_on(c, *opts):
    con = lambda o: (max(lum(o), lum(c)) + .05) / (min(lum(o), lum(c)) + .05)
    return max(opts, key=con)

class Tile:
    def __init__(s, i, d, b, t): s.id, s.d, s.b, s.birth, s.death, s.keys, s.labels = i, d, b, t, None, [], [(-1, d['label'])]; s.kind = d['type']; s.gates = []; s.gateoff = 1e9; s.marks = []; s.press = []
class Board:
    def __init__(s, n, name): s.n, s.name, s.main, s.detour, s.kids, s.short = n, name, [], {}, [], []; s.cols = COLS[n % 3]; s.brows = 1; s.ox = s.oy = 0; s.rects = []; s.edges = {}; s.used = {}; s.yaw = YAW[n % 4]
class Piece:
    def __init__(s, label): s.label, s.birth, s.death, s.hops, s.at = label, None, None, [], None

def make(story, style, size):
    if size[0] < size[1]: raise ValueError('rules_board is a 16:9 format')
    for _ in range(12):                          # boards ask for more room between rows only when they need it
        try:
            F = Film(story, style, size)
            if len(F.boards) > 3 and '_ext' not in story: story['_ext'] = [(min(q[1][1] for q in b.rects) - b.oy, max(q[1][3] for q in b.rects) - b.oy) for b in F.boards]; F = Film(story, style, size)
            return F
        except _Grow as g: story.setdefault('_brows', {}); story['_brows'][g.args[0]] = story['_brows'].get(g.args[0], 1) + 1
    raise ValueError('rules_board: too many branch tiles on one board, start a new board')
class _Grow(Exception): pass

class Film:
    def __init__(self, story, style, size):
        self.s, self.st, (self.W, self.H) = story, style, size; self.total = story['total']; S = style; m, d = S['main'], S['deep']; gr = S['ground']
        self.slab = {'paper': m, 'tint': m, 'night': mix(m, d, .3), 'blueprint': mix(d, m, .5), 'solid': mix(m, d, .58)}[gr]
        self.slab2 = mix(self.slab, '#000000', .38); self.track = mix(self.slab, '#FFFFFF', .62); self.dot = mix(self.slab, '#FFFFFF', .2)
        soft = mix(S['soft'], '#FFFFFF', .35)
        self.face = dict(start=S['pop'], task='#FFFFFF', plain='#FFFFFF', condition=mix(m, '#FFFFFF', .68), stop=mix(d, '#000000', .15))
        self.ink = {k: ink_on(v, '#FFFFFF', d) for k, v in self.face.items()}; self.soft = soft
        self.no = '#FFB199' if gr != 'blueprint' else '#FF9B7A'
        self.bad, self.ok = '#C2410C', '#1F7A50'; self.pcol = S['pop']; self.pink = ink_on(S['pop'], '#FFFFFF', d)
        self.m = G(8, 8); self.tiles, self.pieces, self.boards, self.links, self.cam, self.strip, self.counts, self.bridges = {}, {}, [], [], [], [], {}, []
        self.table = None; self.moves = []; self.nodes = []
        B = story['beats']
        if not B: raise ValueError('rules_board: no beats')
        for k, b in enumerate(B):
            if b.get('kind') not in KINDS: raise ValueError(f"beat {k}: unknown kind {b.get('kind')!r}; use one of {', '.join(KINDS)}")
            self.k, self.t0, self.t1 = k, b['t0'], max(b['t1'], b['t0'] + .8); self.dur = self.t1 - self.t0; self.b = b
            self.need(self.boards or b['kind'] in ('lay', 'card', 'score'), 'no tiles on the table yet: start with a lay beat')
            try: getattr(self, 'k_' + b['kind'])(b)
            except KeyError as e: raise ValueError(f"beat {k} ({b['kind']}): missing field or unknown tile {e}")
        self.finish()

    # ---------- reading the story ----------
    def need(self, ok, msg):
        if not ok: raise ValueError(f"beat {self.k} ({self.b['kind']}): {msg}")
    def fit(self, s, w, size, lines, bold=True):
        return len(self.m.wrap(s, size, w, bold)) <= lines and max(self.m.width(l, size, bold) for l in self.m.wrap(s, size, w, bold)) <= w
    def newboard(self, name):
        self.need(len(name) <= 26, 'board name is longer than 26 characters'); n = len(self.boards); b = Board(n, name)
        b.brows = self.s.get('_brows', {}).get(n, 1); self.boards.append(b)
        X = self.s.get('_ext')                             # boards stand three to a row, the next row runs back
        if n and not X: p = self.boards[n - 1]; b.ox = p.ox + (p.cols + 1.3) * PX; b.oy = p.oy + (.9 if n % 2 else -.9) * PY
        elif X: k = n // 3; b.ox = (n % 3 if k % 2 == 0 else 2 - n % 3) * 8.3 * PX; b.oy = sum(max(v[1] for v in X[i * 3:i * 3 + 3]) - min(v[0] for v in X[i * 3 + 3:i * 3 + 6]) + 3.4 * PY for i in range(k)) + (.35 * PY if n % 3 == 1 else 0)
        return b
    def layout(self, b):
        """Cell of every live tile of a board."""
        C, occ, base, y = {}, set(), [], 0; row = {q: i // b.cols for i, q in enumerate(b.main)}
        def root(q):
            while q not in row: q = self.tiles[q].d['from'] if self.tiles[q].d.get('from') else next(a for a, L in b.detour.items() if q in L)
            return row[q]
        up = {row[a] for a, L in b.detour.items() if L and a in row}; down = {root(q) for q in b.kids}
        for i in range(max(row.values()) + 1): y += 2 if i and i in up else 0; base.append(y); y += 1 + (b.brows if i in down else 0)
        for i, q in enumerate(b.main): c = i % b.cols; C[q] = (b.cols - 1 - c if row[q] % 2 else c, base[row[q]]); occ.add(C[q])
        for a, L in b.detour.items():
            if not L or a not in C: continue
            c, r = C[a]; w = math.ceil(len(L) / 2)
            if w > b.cols: raise ValueError(f'beat {self.k}: a detour on this board holds at most {2 * b.cols} tiles')
            right = 1 if row[a] % 2 == 0 else -1; lo = max(0, min(c - w // 2, b.cols - w)); hi = lo + w - 1
            if right > 0: cells = [(x, r - 1) for x in range(c, lo - 1, -1)] + [(x, r - 2) for x in range(lo, hi + 1)] + [(x, r - 1) for x in range(hi, c, -1)]
            else: cells = [(x, r - 1) for x in range(c, hi + 1)] + [(x, r - 2) for x in range(hi, lo - 1, -1)] + [(x, r - 1) for x in range(lo, c)]
            for q, cell in zip(L, cells): C[q] = cell; occ.add(cell)
        kids = sorted(b.kids, key=lambda q: self.tiles[q].d['from'] not in b.main)
        for q in kids:
            p = self.tiles[q].d['from']
            if p not in C: p = b.main[0]
            c, r = C[p]; y = base[root(q)]
            free = [(x, y + 1 + j) for j in range(b.brows) for x in range(b.cols) if (x, y + 1 + j) not in occ]
            if not free: raise _Grow(b.n)
            C[q] = min(free, key=lambda z: (abs(z[0] - c) + 1.2 * abs(z[1] - r), z[0])); occ.add(C[q])
        return C
    def edgeset(self, b):
        E = {}; seq = []
        for q in b.main: seq += [q] + b.detour.get(q, [])
        for a, c in zip(seq, seq[1:]): E[a, c] = 'yes'
        for q in b.kids:
            p = self.tiles[q].d['from']
            if self.tiles[p].death is None: E[p, q] = self.tiles[q].d.get('line', 'yes')
        return E
    def snap(self, b, t, tl=None):
        """Record places and links of the board's tiles from time t (tl: when each link appears)."""
        C = self.layout(b)
        for q, (c, r) in C.items():
            T = self.tiles[q]; p = (b.ox + c * PX, b.oy + r * PY)
            if not T.keys: T.keys.append((-9, *p))
            elif T.keys[-1][1:] != p: T.keys.append((t, *p))
            if b.used.get((c, r), (0, 0))[1] < t: b.used[c, r] = (t, 1e9)
        for c, (u, v) in list(b.used.items()):
            if v > 1e8 and c not in C.values(): b.used[c] = (u, t + 1.1)
        cs = [c for c, v in b.used.items() if v[1] > 1e8]; grow = not b.rects or len(cs) >= b.ncell; b.ncell = len(cs); r = (min(c[0] for c in cs), min(c[1] for c in cs), max(c[0] for c in cs), max(c[1] for c in cs))
        r = (b.ox + r[0] * PX - 186, b.oy + r[1] * PY - 142, b.ox + r[2] * PX + 186, b.oy + r[3] * PY + 142 + 66)
        if not b.rects or b.rects[-1][1] != r: b.rects.append((t + (-.25 if grow else 1.1) if b.rects else -9 if not b.n else t - 1.2, r))
        E = self.edgeset(b)
        for e in list(b.edges):
            if e not in E: b.edges.pop(e)['death'] = min([t] + [self.tiles[x].death[0] for x in e if self.tiles[x].death])
        for e, k in E.items():
            if e not in b.edges: b.edges[e] = dict(a=e[0], b=e[1], k=k, birth=max([(tl or {}).get(x, 0) for x in e] + [t + .4]), death=1e9, n=b.n); self.links.append(b.edges[e])
        self.nodes.append((t, sum(1 for q in self.tiles.values() if q.b is b and q.death is None)))
    def tile(self, i):
        if i not in self.tiles: raise ValueError(f"beat {self.k} ({self.b['kind']}): no tile {i!r} on the board; tiles: {', '.join(self.tiles)}")
        self.need(self.tiles[i].death is None, f'tile {i!r} was removed earlier'); return self.tiles[i]
    def route(self, a, z):
        if a == z: return [a]
        b = self.tiles[a].b; self.need(self.tiles[z].b is b, f'{a!r} and {z!r} are on different boards')
        E = list(b.edges) ; N = {}
        for x, y in b.short: N.setdefault(x, []).append(y)
        for x, y in E: N.setdefault(x, []).append(y)
        for both in (0, 1):
            if both:
                for x, y in E: N.setdefault(y, []).append(x)
            prev, q = {a: None}, [a]
            for x in q:
                for y in N.get(x, []):
                    if y not in prev: prev[y] = x; q.append(y)
            if z in prev:
                L = [z]
                while prev[L[-1]] is not None: L.append(prev[L[-1]])
                return L[::-1]
        raise ValueError(f'beat {self.k}: no way from {a!r} to {z!r}')
    # camera
    def want(self, ids, top, yaw=None, zmin=ZMIN, zmax=ZMAX, pad=1.0):
        P = [self.tiles[i].keys[-1][1:] for i in ids]; b = self.tiles[ids[0]].b; yaw = b.yaw if yaw is None else yaw; co, si = math.cos(yaw), math.sin(yaw); X, Y = [], []
        for x, y in P:
            for dx in (-150, 150):
                for dy, z in ((-105, 130), (125, 0)): X.append((x + dx) * co - (y + dy) * si); Y.append(((x + dx) * si + (y + dy) * co) * SQ - z * HZ)
        R = b.rects[-1][1]
        if R[3] - R[1] < 2.9 * PY and len(ids) > 1:                 # low boards are always seen in their full depth
            for y in (R[1], R[3] + 20): Y += [(x * si + y * co) * SQ for x, _ in P]
        y0, y1 = top, 975; z = min(1800 / (max(X) - min(X)), (y1 - y0) / (max(Y) - min(Y))) * pad; ok = z >= zmin * .97; z = clamp(z, zmin, zmax)
        u, v = (max(X) + min(X)) / 2, ((max(Y) + min(Y)) / 2 - ((y0 + y1) / 2 - 540) / z) / SQ
        return ok, (u * co + v * si, -u * si + v * co, z, yaw)
    def top(self): return 345 if any(c['t0'] < self.t1 - .1 and c['t1'] > self.t0 + .8 for c in self.strip) else 215
    def look(self, ids, t0=None, t1=None, whole=True, **k):
        """Show these tiles in order; the whole board when it fits, otherwise travel along them."""
        t0 = self.t0 if t0 is None else t0; t1 = self.t1 if t1 is None else t1; top = self.top(); ids = list(dict.fromkeys(ids))
        if whole:
            b = self.tiles[ids[0]].b; ok, c = self.want([q for q, T in self.tiles.items() if T.b is b and T.death is None], top, **k)
            if ok: return self.cam.append((t0, *c))
        G_, cur = [], []
        for i in ids:
            if cur and not self.want(cur + [i], top)[0]: G_.append(cur); cur = cur[-1:] + [i]
            else: cur.append(i)
        G_.append(cur)
        for j, g in enumerate(G_): self.cam.append((t0 + (t1 - t0) * .8 * j / len(G_), *self.want(g, top, **k)[1]))
    # cards at the top of the screen
    def deal(self, cards, spread=True, kind='card'):
        self.need(1 <= len(cards) <= 3, 'one to three cards'); n = len(cards); w = 540 if n == 1 else 470 if n == 2 else 372; gap = 22
        x0 = (STRIP[0] + STRIP[1]) / 2 - (n * w + (n - 1) * gap) / 2; self.clear(self.t0)
        for i, c in enumerate(cards):
            c = dict(c); self.need(self.fit(c['title'], w - 120, 42, 1), f"card title too long: {c['title']!r}")
            self.need(self.fit(c.get('text', ''), w - 56, 36, 3, False), f"card text too long: {c.get('text')!r}")
            for x in c.get('items', []): self.need(self.fit(x, w - 100, 36, 1, False), f'card item too long: {x!r}')
            self.need(len(c.get('items', [])) <= 3 and not (c.get('items') and c.get('text')), 'a card has text or up to three items')
            self.need(c.get('icon') in (None, *ICONS), f"unknown icon {c.get('icon')!r}")
            self.strip.append(dict(kind=kind, c=c, x=x0 + i * (w + gap), w=w, t0=self.t0 + (self.dur * .72 * i / n if spread else .22 * i) + .05, t1=1e9, d=self.dur / n if spread else self.dur))
    def clear(self, t):
        for c in self.strip:
            if c['t1'] > t: c['t1'] = max(t, c['t0'] + .5)
        if self.table and self.table['t1'] > t: self.table['t1'] = t
    def idle(self):
        """Cards stay for the beat after theirs, then make room."""
        for c in self.strip:
            if c['t1'] > 1e8 and c['kind'] != 'table' and c['k1'] < self.k: c['t1'] = self.t0
    def one(self, b):
        if b.get('card'): self.deal([b['card']])
        self.tag()
    def tag(self):
        for c in self.strip: c.setdefault('k1', self.k)
        for P in self.pieces.values():
            if P.at and P.death is None and self.tiles[P.at].kind == 'stop' and self.b.get('piece') != P.label: P.death = self.t0
        self.idle()
    # pieces
    def piece(self, b, start=None):
        n = b['piece']; self.need(len(str(n)) <= 9, 'docket label is longer than 9 characters'); P = self.pieces.get(n)
        f = b.get('from') or start
        if P is None or P.at is None or P.death or b.get('from'):
            f = f or self.tiles[self.boards[-1].main[0]].id; self.tile(f)
            for o in self.pieces.values():
                if o.label != n and o.at and o.death is None and (self.tiles[o.at].b is self.tiles[f].b): o.death = self.t0
            if P: P.death = P.death or self.t0; self.pieces[f'{n}#{len(self.pieces)}'] = P
            P = self.pieces[n] = Piece(str(n)); P.birth = self.t0 + .1; P.at = f; P.hops = [(self.t0, 0, f, f, 'in')]; self.moves.append((self.t0, 0)); self.hopn = 0; return P, .75
        for o in self.pieces.values():
            if o is not P and o.at and o.death is None and self.tiles[o.at].kind == 'stop': o.death = self.t0
        return P, .15
    def walk(self, P, R, t, d):
        for x, y in zip(R, R[1:]):
            P.hops.append((t, d, x, y, 'hop')); self.hopn = getattr(self, 'hopn', 0) + 1; self.moves.append((t + d, self.hopn)); self.tiles[y].press.append(t + d); t += d
        P.at = R[-1]; return t
    # ---------- kinds ----------
    def addtile(self, d, t):
        d = dict(d) if isinstance(d, dict) else {'label': d}; i = d.get('id', d['label']); self.need(i not in self.tiles, f'tile {i!r} exists already: give the new one its own "id"')
        d.setdefault('type', 'plain'); self.need(d['type'] in TYPES, f"tile type {d['type']!r}: use {', '.join(TYPES)}"); self.need(self.fit(d['label'], TW - 18, 40, 2), f"tile label too long: {d['label']!r}")
        self.need(d.get('icon') in (None, *ICONS), f"unknown icon {d.get('icon')!r}"); self.need(len(str(d.get('sub', ''))) <= 7, 'tile sub is longer than 7 characters')
        T = self.tiles[i] = Tile(i, d, self.boards[-1], t); return T
    def k_lay(self, b):
        L = b['tiles']; self.need(1 <= len(L) <= 14, 'one to fourteen tiles'); new = b.get('board') or not self.boards
        if new: self.newboard(b.get('board') or self.s.get('board', ''))
        B = self.boards[-1]; after = b.get('after'); shift = bool(after) and not b.get('detour'); lead = (.9 if new and B.n else .1) + (.5 if shift or b.get('detour') else 0)
        gap = min(.5, max(.1, (self.dur * .7 - lead) / len(L))); ids = []; tl = {}
        if after: self.tile(after)
        self.need(not b.get('detour') or after in B.main, '`detour` needs `after`: a tile on the main path'); ins = B.main.index(after) + 1 if after in B.main else len(B.main)
        for i, d in enumerate(L):
            T = self.addtile(d, self.t0 + lead + i * gap); ids.append(T.id); tl[T.id] = T.birth + .4; T.press.append(T.birth + .42)
            if T.d.get('from'):
                self.tile(T.d['from']); self.need(self.tiles[T.d['from']].b is B, 'a branch must start on the same board'); B.kids.append(T.id)
            elif b.get('detour'): B.detour.setdefault(after, []).append(T.id)
            else: B.main.insert(ins, T.id); ins += 1
        self.need(B.main, 'a board starts with a tile that has no `from`'); self.snap(B, self.t0 + .1, tl); self.tag()
        if b.get('piece'): P, _ = self.piece(dict(piece=b['piece'], **{'from': ids[0]})); P.birth = self.t0 + lead + .55
        near = [B.main[0]] if len(self.tiles) <= 3 else [T for T in [self.tiles[ids[0]].d.get('from') or after or (B.main[max(0, B.main.index(ids[0]) - 1)] if ids[0] in B.main else B.main[0])]]
        self.look(near + ids)
    def k_move(self, b):
        self.tag(); P, w = self.piece(b); self.tile(b['to']); R = self.route(P.at, b['to']); d = clamp((self.dur - w - 1.0) / max(1, len(R) - 1), .24, .62)
        self.walk(P, R, self.t0 + w, d); self.look(R)
    def k_card(self, b):
        self.deal(b['cards']); self.tag(); at = b.get('at', [])
        for q in at: self.tile(q).marks.append((self.t0 + .3, self.t1, 0))
        ids = at or [q for q, T in self.tiles.items() if T.b is self.boards[-1] and T.death is None][-4:] if self.boards else []
        if ids: self.look(ids)
        else: self.cam.append((self.t0, 0, 0, 1, YAW[0]))
    def k_gate(self, b):
        self.one(b); n = len(b['at']); self.need(1 <= n <= 6, 'one to six tiles')
        for i, q in enumerate(b['at']): self.tile(q).gates.append((self.t0 + .2 + min(.6, self.dur * .6 / n) * i, bool(b['open']))); self.need(any(e[1] == q for e in self.tiles[q].b.edges), f'no path leads to {q!r}: a gate needs one')
        self.look(b['at'])
    def k_block(self, b):
        self.one(b); P, w = self.piece(b); a = self.tile(b['at']); self.tile(b['to']); R = self.route(P.at, b['at']); self.need(len(R) > 1, 'the docket already stands on `at`')
        Q = self.route(R[-2], b['to']); n = len(R) + len(Q); d = clamp((self.dur - w - 1.6) / n, .24, .55); t = self.walk(P, R[:-1], self.t0 + w, d) + .1
        a.gates.append((t - .1, False)); a.gateoff = self.t1; P.hops.append((t, .7, R[-2], R[-1], 'bump')); self.walk(P, Q, t + .95, d); self.look([R[-2], R[-1]] + Q, whole=False)
    def k_mark(self, b):
        g = b['groups']; self.deal([dict(title=x['title'], text=x.get('text', '')) for x in g]); self.tag(); n = len(g); self.need(all(x['tiles'] for x in g), 'a group needs tiles')
        for j, x in enumerate(g):
            for i, q in enumerate(x['tiles']): self.tile(q).marks.append((self.t0 + self.dur * .72 * j / n + .25 + i * min(.3, self.dur / n * .5 / len(x['tiles'])), self.t0 + self.dur * (j + 1) / n if j < n - 1 else self.t1, i + 1))
        self.look([q for x in g for q in x['tiles']])
    def k_shortcut(self, b):
        self.one(b); B = self.tile(b['from']).b; self.tile(b['to']); self.need(self.tiles[b['to']].b is B, 'both tiles must be on one board'); B.short.append((b['from'], b['to'])); self.bridges.append((self.t0 + .3, b['from'], b['to'])); self.look([b['from'], b['to']])
    def k_remove(self, b):
        L = b['tiles']; [self.tile(q) for q in L]; B = self.tile(L[0]).b; into = b.get('into'); rows = [q for q in L if self.tiles[q].d.get('sub')] if into else []
        self.need(all(self.tiles[q].b is B for q in L), 'all tiles must be on one board')
        if into:
            self.need(rows, '`into` needs tiles that have a `sub` value'); self.need(len(rows) <= 8, 'the table holds up to eight values'); self.clear(self.t0); self.need(self.fit(into['title'], 1000, 40, 1), 'table title too long')
            self.table = dict(kind='table', title=into['title'], t0=self.t0 + .05, t1=1e9, rows=[[self.tiles[q].labels[-1][1], [(-1, str(self.tiles[q].d['sub']))]] for q in rows], arr=[], k1=self.k, read=None); self.strip.append(self.table)
        self.one(b); wait = min(1.0, self.dur * .22) if into else .35; gap = min(.22, self.dur * .4 / len(L));
        E = [e for e in B.edges]; near = [x for e in E if e[0] in L or e[1] in L for x in e if x not in L]
        for i, q in enumerate(L):
            T = self.tiles[q]; T.death = (self.t0 + wait + gap * i, rows.index(q) if q in rows else -1)
            if q in rows: self.table['arr'].append((T.death[0] + .75, rows.index(q)))
            for p in [T.id]:
                if q in B.main: j = B.main.index(q); D = B.detour.pop(q, []); B.main.pop(j); (B.detour.setdefault(B.main[j - 1], []).extend(D) if D and j else None)
                for D in B.detour.values():
                    if q in D: D.remove(q)
                if q in B.kids: B.kids.remove(q)
        self.need(B.main, 'the path cannot lose every tile'); gone = self.t0 + wait + gap * len(L)
        for q in list(B.kids):
            f = self.tiles[q].d['from']
            if self.tiles[f].death: self.need(False, f'{q!r} branches from {f!r}: remove it too')
        B.short = [s for s in B.short if s[0] not in L and s[1] not in L]; self.bridges = [(*s[:3], *( [gone] if (s[1] in L or s[2] in L) and len(s) < 4 else s[3:])) for s in self.bridges]
        for P in self.pieces.values():
            if P.at in L and P.death is None: P.hops.append((self.t0 + .1, .4, P.at, (near or B.main)[0], 'hop')); P.at = (near or B.main)[0]
        if into: self.look(L, self.t0, gone, whole=False)
        self.snap(B, gone + .15); self.nodes[-1] = (gone, self.nodes[-1][1])
        for q, l in (b.get('relabel') or {}).items(): self.need(self.fit(l, TW - 18, 40, 2), f'tile label too long: {l!r}'); self.tile(q).labels.append((gone + .5, l))
        if b.get('read_by'): self.tile(b['read_by']); self.need(self.table is not None and self.table['t1'] > 1e8, '`read_by` needs a table'); self.table['read'] = (max(gone + .8, self.t0 + self.dur * .6), b['read_by'])
        self.look(B.main if into else near or B.main, gone if into else self.t0)
    def k_edit(self, b):
        self.need(self.table is not None and self.table['t1'] > 1e8, 'there is no table on screen'); self.tag(); self.need(len(str(b['value'])) <= 7, 'value is longer than 7 characters')
        for r in self.table['rows']:
            if r[0] == b['row']: r[1].append((self.t0 + min(.5, self.dur * .2), str(b['value']))); break
        else: self.need(False, f"no table row {b['row']!r}")
        if b.get('to'):
            P, w = self.piece(b); self.tile(b['to']); R = self.route(P.at, b['to']); self.walk(P, R, self.t0 + max(w, min(1.3, self.dur * .4)), clamp(self.dur * .4 / max(1, len(R) - 1), .24, .62))
            self.look(R)
    def k_score(self, b):
        self.tag(); self.need(self.fit(b['label'], 190, 34, 1, False), 'counter label too long'); v = b['value']; self.need(isinstance(v, int) and isinstance(b.get('from', 0), int), 'whole numbers only'); L = self.counts.setdefault(b['label'], [])
        if 'from' in b or not L: L.append((self.t0, b.get('from', 0)))
        L.append((self.t0 + .4, v))
    def k_recap(self, b):
        self.deal(b['cards']); self.tag()
        if not self.boards: raise ValueError('recap needs a board')
        self.cam.append((self.t0, *self.want([q for q, T in self.tiles.items() if T.death is None], 345, yaw=0 if len(self.boards) > 1 else -self.boards[-1].yaw, zmin=.1, zmax=1.1)[1]))
    # ---------- keyframes ready for drawing ----------
    def finish(self):
        self.cam.sort(key=lambda c: c[0]); C = []
        for c in self.cam:
            if C and math.dist(c[1:3], C[-1][1:3]) < 12 and abs(c[3] - C[-1][3]) < .02: continue
            C.append(c)
        self.cam = C or [(0, 0, 0, 1, YAW[0])]; self.deck = any(c['kind'] == 'card' for c in self.strip); self.nodes.sort(key=lambda x: x[0]); self.moves.sort(key=lambda x: x[0])
        C = {}
        if self.s.get('tile_word'): C[self.s['tile_word']] = (self.nodes, 0)
        if any(P.hops for P in self.pieces.values()): C[self.s.get('move_word', 'Moves')] = (self.moves, next((h[0] for h in sorted(h for P in self.pieces.values() for h in P.hops if h[4] == 'hop')), 1e9) - .4)
        for k, v in self.counts.items(): C[k] = (v, v[0][0])
        self.counters = [(k, v, s) for k, (v, s) in C.items() if v and s < 1e8]

    def camera(self, t):
        x = self.cam[0][1:]
        for i, c in enumerate(self.cam[1:], 1):
            if t < c[0]: break
            q = c[1:]; D = math.dist(q[:2], self.cam[i - 1][1:3]); d = 1.1 if D < 900 else 1.7; p = seg(t, c[0], d, inout); dip = 1 - .28 * math.sin(math.pi * p) * clamp((D - 900) / 1500)
            x = tuple(lerp(a, b, p) for a, b in zip(x, q))
            if p < 1: x = (x[0], x[1], x[2] * dip, x[3])
        return x
    def P(self, x, y, z=0):
        u, v = x - self.cx, y - self.cy; return self.W / 2 + self.Z * (u * self.co - v * self.si), self.H / 2 + self.Z * ((u * self.si + v * self.co) * SQ - z * HZ)
    def tpos(self, T, t):
        x, y, up = T.keys[0][1], T.keys[0][2], 0
        for k in T.keys[1:]:
            if t < k[0]: break
            p = seg(t, k[0], .8, inout); x, y = lerp(x, k[1], p), lerp(y, k[2], p); up = 46 * math.sin(math.pi * p)
        return x, y, up
    def plane(self, g, x, y, z=0, sx=1, sy=1):
        X, Y = self.P(x, y, z); g.push(); import cairocffi as c; Z = self.Z
        g.c.transform(c.Matrix(Z * self.co * sx, Z * self.si * SQ * sx, -Z * self.si * sy, Z * self.co * SQ * sy, X, Y))
    def shape(self, g, kind, w=TW, h=TH, fill=None, stroke=None, lw=4, a=1.0):
        if kind == 'condition': k = 44; w, h = w / 2, h / 2; g.poly([(-w + k, -h), (w - k, -h), (w, -h + k), (w, h - k), (w - k, h), (-w + k, h), (-w, h - k), (-w, -h + k)], fill, stroke, lw, a)
        else: g.rect(-w / 2, -h / 2, w, h, fill, stroke, lw, 74 if kind in ('start', 'stop') else 20, a)
    def glyph(self, g, T, y, col):
        d = T.d
        if d.get('sub'): g.text(d['sub'], 0, y + 20, 52, col, True, align='c'); return
        if d.get('icon'): g.icon(d['icon'], 0, y, 62, col); return
        if T.kind == 'start': g.poly([(-20, y - 27), (30, y), (-20, y + 27)], col)
        elif T.kind == 'stop': g.rect(-23, y - 23, 46, 46, col, r=6)
        elif T.kind == 'condition':
            g.line([(-46, y), (-12, y)], col, 8); g.line([(-12, y), (16, y - 24), (42, y - 24)], col, 8, head=22); g.line([(-12, y), (16, y + 20), (42, y + 20)], col, 8, head=22)
        elif T.kind == 'task': g.icon('person', 0, y - 4, 62, col)
        else: g.rect(-30, y - 6, 60, 12, col, r=6)
    def lab(self, T, t):
        l = T.labels[0][1]; f = 1.0
        for a, n in T.labels[1:]:
            if t >= a: q = clamp((t - a) / .5); f = abs(math.cos(math.pi * q)); l = n if q > .5 else l
        return l, f
    def draw_tile(self, g, T, t, X=None):
        x, y, up = self.tpos(T, t); fall = clamp((t - T.birth) / .42)
        if fall <= 0: return
        z = up + 620 * (1 - fall ** 2 if fall < 1 else 0); a = clamp(fall * 3); lb, f = self.lab(T, t); mk = 0; num = 0
        for t0, t1, n in T.marks:
            q = seg(t, t0, .35, back) * (1 - seg(t, t1, .3)); mk = max(mk, q); num = n if t0 <= t < t1 + .15 else num
        dip = sum(-7 * pulse(t, p, .22) for p in T.press if p <= t < p + .22); z += 40 * mk + dip; face, ink = self.face[T.kind], self.ink[T.kind]; side = mix(face, self.st['deep'], .45 if T.kind != 'stop' else 0)
        if T.kind == 'stop': side = '#000000'
        # shadow
        s = clamp(z / 400); self.plane(g, x + 8 + z * .10, y + 12 + z * .12); self.shape(g, T.kind, TW + 14 + 40 * s, TH + 14 + 40 * s, '#000000', a=.26 * (1 - .75 * s) * a); g.pop()
        dy = 0
        if T.death and t >= T.death[0]:
            p = seg(t, T.death[0], .75, inout)
            if p >= 1: return
            z += 130 * math.sin(math.pi * min(p, .5)) if T.death[1] < 0 else 0
        self.body(g, T, x, y, z, a, f, lb, face, ink, side, mk, num, t)
    def body(self, g, T, x, y, z, a, f, lb, face, ink, side, mk, num, t):
        if a < 1: g.group()
        for k in (0, 7, 14): self.plane(g, x, y, z + k, 1, f); self.shape(g, T.kind, fill=side); g.pop()
        self.plane(g, x, y, z + TZ, 1, f); self.shape(g, T.kind, fill=face, stroke=self.st['pop'] if mk > .3 else mix(face, '#FFFFFF' if T.kind == 'stop' else self.st['deep'], .22), lw=9 if mk > .3 else 3)
        self.glyph(g, T, -44, ink); v = clamp((self.Z * 40 - 30) / 3.5); X, Y = self.P(x, y, z); v *= clamp((min(X, self.W - X) - 118 * self.Z) / 40) * clamp((self.H - 24 - Y - 66 * self.Z) / 20)
        if v > 0:
            L = g.wrap(lb, 40, TW - 18, True)
            for i, l in enumerate(L): g.text(l, 0, (44 if len(L) == 1 else 28) + i * 43, 40, ink, True, align='c', a=v)
        g.pop()
        if num and mk > .3:
            X, Y = self.P(x + TW / 2 - 14, y - TH / 2 + 14, z + TZ); g.circle(X, Y, 31 * mk, self.st['pop'], self.st['deep'], 3); g.text(str(num), X, Y + 13, 36, self.pink, True, align='c')
        if a < 1: g.ungroup(a)
    def draw_fly(self, g, T, t):
        """A tile that leaves: into the table, or up and off the board."""
        p = clamp((t - T.death[0]) / .75)
        if not 0 <= p < 1: return
        x, y, _ = self.tpos(T, T.death[0]); X, Y = self.P(x, y, TZ); e = inout(p); face, ink = self.face[T.kind], self.ink[T.kind]
        if T.death[1] >= 0: cx, cy, w = self.cell(T.death[1]); X1, Y1, s1, a = cx, cy, .5, 1
        else: X1, Y1, s1, a = X, Y - 200, .75, 1 - e
        s = lerp(self.Z, s1, e); g.push(); g.move(lerp(X, X1, e), lerp(Y, Y1, e) - 60 * math.sin(math.pi * e)); g.rot(math.atan2(self.si, self.co) * (1 - e)); g.zoom(s, s * lerp(SQ, 1, e)); self.shape(g, T.kind, fill='#000000', a=.2 * a)
        self.shape(g, T.kind, fill=face, stroke=self.st['deep'], lw=4, a=a)
        if T.death[1] >= 0 or e < .3:
            if T.d.get('sub'): g.text(T.d['sub'], 0, 18, 70, ink, True, align='c', a=a)
        g.pop()
    def link_pts(self, A, B, b):
        (x0, y0), (x1, y1) = A, B
        if abs(x0 - x1) < 30 and abs(y0 - y1) > PY * 1.4:       # row change: walk round the outside
            s = 1 if x0 > b.ox + (b.cols - 1) * PX / 2 else -1; k = x0 + s * 160; return [(x0, y0), (k, y0), (k, y1), (x1, y1)]
        if abs(x0 - x1) < 30 or abs(y0 - y1) < 30: return [A, B]
        return [A, (x1, y0), B]
    def draw_board(self, g, b, t):
        t0 = b.rects[0][0]
        if t < t0: return
        r = b.rects[0][1]
        for a, q in b.rects[1:]: p = seg(t, a, .6, inout); r = tuple(lerp(x, y, p) for x, y in zip(r, q))
        p = seg(t, t0, .8); x0, y0, x1, y1 = r; w, h = x1 - x0, y1 - y0; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; P0 = self.P(cx, cy)
        if P0[0] + self.Z * w * .6 < 0 or P0[0] - self.Z * w * .6 > self.W: return
        z = -26 + (1 - p) * -200
        if p < 1: g.group()
        self.plane(g, cx, cy, -40); g.rect(-w / 2 - 170, -h / 2 - 150, w + 340, h + 300, mix(self.st['bg'], self.st['main'] if self.st['ground'] != 'solid' else self.st['deep'], .1 if self.st['ground'] in ('paper', 'tint') else .2), r=120); g.pop()
        self.plane(g, cx + 16, cy + 26, z - 26); g.rect(-w / 2 - 10, -h / 2, w + 20, h + 16, '#000000', r=44, a=.22); g.pop()
        for k in (0, 9, 18): self.plane(g, cx, cy, z + k - 4); g.rect(-w / 2, -h / 2, w, h, self.slab2, r=36); g.pop()
        self.plane(g, cx, cy, 0 if p >= 1 else z + 26); g.rect(-w / 2, -h / 2, w, h, self.slab, r=36); g.rect(-w / 2 + 14, -h / 2 + 14, w - 28, h - 28, None, self.dot, 4, 26)
        if self.Z * 46 > 33 and b.name: X, Y = self.P(x0 + 60, y1 - 34); g.text(b.name, -w / 2 + 60, h / 2 - 34, 46, '#FFFFFF', True, a=clamp((t - t0) / .5) * clamp((X - 24) / 40) * clamp((self.W - X - g.width(b.name, 46, True) * self.Z) / 40) * clamp((self.H - Y - 14) / 20))
        for (c, rr), (u, v) in b.used.items():                 # places wait for their tile
            if u <= t < v:
                X, Y = b.ox + c * PX - cx, b.oy + rr * PY - cy; g.c.set_dash([14, 16]); g.rect(X - TW / 2 + 8, Y - TH / 2 + 8, TW - 16, TH - 16, None, self.dot, 5, 20); g.c.set_dash([])
        g.pop()
        if p < 1: g.ungroup(p)
    def draw_link(self, g, e, t, pos):
        p = seg(t, e['birth'], .45); a = 1 - seg(t, e['death'], .25)
        if p <= 0 or a <= 0: return
        A, B = pos[e['a']], pos[e['b']]; pts = [self.P(*q) for q in self.link_pts(A[:2], B[:2], self.boards[e['n']])]; no = e['k'] == 'no'
        g.line(pts, self.no if no else self.track, 13 * self.Z, p, a, dash=[20 * self.Z, 22 * self.Z] if no else None)
        (x0, y0), (x1, y1) = pts[-2], pts[-1]                   # chevron at the edge of the tile it leads to
        if p >= 1:
            wd = self.link_pts(A[:2], B[:2], self.boards[e['n']]); ux, uy = wd[-1][0] - wd[-2][0], wd[-1][1] - wd[-2][1]; n = math.hypot(ux, uy) or 1; ux, uy = ux / n, uy / n; back_ = (TW / 2 if abs(ux) > abs(uy) else TH / 2) + 14; q = (wd[-1][0] - ux * back_, wd[-1][1] - uy * back_)
            g.poly([self.P(q[0] + ux * 12, q[1] + uy * 12), self.P(q[0] - ux * 14 - uy * 22, q[1] - uy * 14 + ux * 22), self.P(q[0] - ux * 14 + uy * 22, q[1] - uy * 14 - ux * 22)], self.no if no else self.track, a=a)
    def draw_gate(self, g, T, t, pos):
        if not T.gates or t < T.gates[0][0] or T.death and t > T.death[0] or t > T.gateoff + .3: return
        e = next((e for e in self.links if e['b'] == T.id and e['death'] > t), None)
        if not e: return
        w = self.link_pts(pos[e['a']][:2], pos[T.id][:2], self.boards[e['n']]); (x0, y0), (x1, y1) = w[-2:]; n = math.hypot(x1 - x0, y1 - y0) or 1; ux, uy = (x1 - x0) / n, (y1 - y0) / n
        k = (TW / 2 if abs(ux) > abs(uy) else TH / 2) + 21; mx, my = x1 - ux * k, y1 - uy * k; vx, vy = -uy, ux; up = seg(t, T.gates[0][0], .35, back) * (1 - seg(t, T.gateoff, .3)); op = 0.0; o = False
        for a, v in T.gates:
            if a <= t: o = v; op = lerp(op, float(v), seg(t, a + .1, .5, inout))
        flat = abs(ux) > abs(uy); my -= 46 if flat else 0; vx, vy = self.co, -self.si     # the fence faces the viewer and leaves the labels free
        h = (100 if flat else 62) * up; r = 62 if flat else 84; A, B = (mx - vx * r, my - vy * r), (mx + vx * r, my + vy * r); col = self.ok if o else self.bad; Z = self.Z; dk = self.st['deep']; lo, hi = (30, 88) if flat else (14, 54); md = (lo + hi) / 2
        def post(q): g.line([self.P(*q), self.P(*q, h)], dk, 17 * Z); g.circle(*self.P(*q, h), 13 * Z, '#FFFFFF', dk, 4 * Z)
        def W(k, z): an = op * 1.25; L = 2 * r * k; return self.P(A[0] + (vx * math.cos(an) - self.si * math.sin(an)) * L, A[1] + (vy * math.cos(an) - self.co * math.sin(an)) * L, z * up)
        post(A); g.poly([W(0, lo), W(1, lo), W(1, hi), W(0, hi)], col, dk, 5 * Z); g.line([W(.08, md), W(.92, md)], '#FFFFFF', 7 * Z, dash=[16 * Z, 20 * Z]); post(B)
        X, Y = W(.5, md); q = 1 if flat else .8; g.circle(X, Y, 30 * up * Z * q, '#FFFFFF', col, 6 * Z); g.icon('tick' if o else 'cross', X, Y, 32 * up * Z * q, col)
    def draw_piece(self, g, P, t, pos, shift=0):
        a = clamp((t - P.birth) / .2) * (1 - seg(t, P.death, .3) if P.death else 1)
        if a <= 0: return
        H = P.hops[0]
        for h in P.hops:
            if h[0] <= t: H = h
        A, B = pos[H[2]], pos[H[3]]; p = clamp((t - H[0]) / H[1]) if H[1] else 1; tilt = 0; z = 0; sq = 0; land = H[0] + H[1]
        if H[4] == 'hop': q = p * p * (3 - 2 * p); z = 105 * 4 * p * (1 - p); tilt = .16 * math.sin(2 * math.pi * p) * (1 if B[0] >= A[0] else -1); sq = pulse(t, land, .2)
        elif H[4] == 'bump': q = .34 * (seg(t, H[0], .2) - seg(t, H[0] + .22, .4)); tilt = -.4 * pulse(t, H[0] + .18, .5)
        else: q = 0; f = clamp((t - P.birth) / .4); z = 520 * (1 - f * f); sq = pulse(t, P.birth + .4, .2)
        x, y, h = lerp(A[0], B[0], q), lerp(A[1], B[1], q), lerp(A[2], B[2], q); X, Y = self.P(x + shift, y - 40, h + TZ + z); S = self.P(x + shift, y - 40, h + TZ); Z = self.Z; col = self.pcol
        w = max(120, g.width(P.label, 42, True) + 40)
        if a < 1: g.group()
        g._ell(S[0] + 10 * Z, S[1] + 6 * Z, w * .5 * Z, 22 * Z); g._paint('#000000', None, 0, .3 * (1 - z / 700))
        g.push(); g.move(X, Y); g.rot(tilt); g.zoom(Z * (1 + .07 * sq), Z * (1 - .12 * sq)); dk = mix(col, self.st['deep'], .55)
        for k in (8, 4, 0): g._ell(0, k, w * .42, 17); g._paint(mix(self.st['deep'], '#FFFFFF', 0 if k else .18), None, 0, 1)
        g.rect(-w / 2 + 9, -87, w, 80, dk, r=16); g.rect(-w / 2, -92, w, 82, col, '#FFFFFF', 4, 16); g.text(P.label, 0, -36, 42, self.pink, True, align='c'); g.pop()
        if a < 1: g.ungroup(a)
    def draw_bridge(self, g, b, t, pos):
        p = seg(t, b[0], .8, inout); a = 1 - (seg(t, b[3], .3) if len(b) > 3 else 0)
        if p <= 0 or a <= 0: return
        A, B = pos[b[1]], pos[b[2]]; H = 90 + .12 * math.dist(A[:2], B[:2]); pts = [self.P(lerp(A[0], B[0], k / 24), lerp(A[1], B[1], k / 24) - 92, TZ + H * math.sin(math.pi * k / 24)) for k in range(25)]
        g.line(pts, self.st['deep'], 30 * self.Z, p, a); g.line(pts, self.pcol, 20 * self.Z, p, a, head=44 * self.Z if p >= 1 else 0)
    # ---------- screen-fixed objects ----------
    def panel(self, g, x, y, w, h, a=1, fill='#FFFFFF'):
        g.rect(x + 6, y + 10, w, h, '#000000', r=22, a=.2 * a); g.rect(x, y, w, h, fill, mix(self.st['main'], self.st['deep'], .3), 4, 22, a)
    def draw_card(self, g, c, t):
        if t < c['t0'] or t > c['t1'] + .35: return
        p = seg(t, c['t0'], .75, inout); q = seg(t, c['t1'], .35, lambda v: v * v); w, d = c['w'], c['c']; S = self.st; X = lerp(1320, c['x'] + w / 2, p); Y = TOP + STRIPH / 2 - 330 * q - 40 * math.sin(math.pi * p); turn = math.cos(math.pi * p); deep = S['deep']
        g.push(); g.move(X, Y); g.rot(.12 * math.sin(math.pi * p)); g.zoom(max(.03, abs(turn)) * lerp(.35, 1, p), lerp(.7, 1, p)); h = STRIPH
        if turn > 0: self.panel(g, -w / 2, -h / 2, w, h, fill=S['main']); g.rect(-w / 2 + 22, -h / 2 + 22, w - 44, h - 44, None, S['soft'], 5, 12); g.poly([(0, -50), (60, 0), (0, 50), (-60, 0)], S['pop']); g.pop(); return
        self.panel(g, -w / 2, -h / 2, w, h); v = d.get('verdict'); col = self.ok if v == 'yes' else self.bad if v == 'no' else S['main']; g.c.save(); g.clip_rrect(-w / 2 + 2, -h / 2 + 2, w - 4, h - 4, 20); g.rect(-w / 2, -h / 2, w, 72, col); g.c.restore()
        g.text(d['title'], -w / 2 + 28, -h / 2 + 51, 42, ink_on(col, '#FFFFFF', deep), True)
        if v:
            k = seg(t, c['t0'] + .85, .3, back); ic = ink_on(col, '#FFFFFF', deep); g.icon('tick' if v == 'yes' else 'cross', w / 2 - 44, -h / 2 + 37, 42, ic, k)
        elif d.get('icon'): g.icon(d['icon'], w / 2 - 46, -h / 2 + 37, 46, ink_on(col, '#FFFFFF', deep))
        L = d.get('items')
        if L:
            for i, x in enumerate(L):
                k = seg(t, c['t0'] + .9 + i * min(1.4, max(.3, (c['d'] - 2.2) / len(L))), .35)
                if k > 0: y = -h / 2 + 104 + i * 53; g.icon('tick', -w / 2 + 48, y, 30, S['main'], k); g.text(x, -w / 2 + 80 + 20 * (1 - k), y + 13, 36, deep, a=k)
        elif d.get('text'):
            z = next((z for z in (50, 44, 40) if len(g.wrap(d['text'], z, w - 56)) <= 2 and max(g.width(l, z) for l in g.wrap(d['text'], z, w - 56)) <= w - 56), 36); L = g.wrap(d['text'], z, w - 56)
            for i, l in enumerate(L): g.text(l, -w / 2 + 28, -h / 2 + 72 + (h - 72) / 2 + z * .36 + (i - (len(L) - 1) / 2) * z * 1.26, z, deep)
        g.pop()
    def cell(self, i):
        n = len(self.table['rows']) if self.table else 1; cols = n if n <= 4 else math.ceil(n / 2); w = (TABW - 40) / cols; rows = 1 if n <= 4 else 2
        return STRIP[0] + 20 + w * (i % cols + .5), TOP + 72 + (STRIPH - 84) * (i // cols + .5) / rows, w
    def draw_table(self, g, T, t):
        if t < T['t0'] or t > T['t1'] + .35: return
        p = seg(t, T['t0'], .5, back); q = seg(t, T['t1'], .35, lambda v: v * v); S = self.st; g.push(); g.move(0, -340 * (1 - p) - 340 * q); x, w = STRIP[0], TABW
        self.panel(g, x, TOP, w, STRIPH); g.c.save(); g.clip_rrect(x + 2, TOP + 2, w - 4, STRIPH - 4, 20); g.rect(x, TOP, w, 64, S['main']); g.c.restore(); g.text(T['title'], x + 28, TOP + 47, 42, ink_on(S['main'], '#FFFFFF', S['deep']), True)
        cur, self.table = self.table, T
        for i, (k, vs) in enumerate(T['rows']):
            X, Y, cw = self.cell(i); here = next((a for a, j in T['arr'] if j == i), 0); g.rect(X - cw / 2 + 6, Y - 34, cw - 12, 68, self.soft, None, 0, 10)
            if t < here: continue
            v = vs[0][1]; hot = 0; f = 1
            for a, n in vs[1:]:
                if t >= a: z = clamp((t - a) / .5); f = abs(math.cos(math.pi * z)); v = n if z > .5 else v; hot = 1
            if hot: g.rect(X - cw / 2 + 6, Y - 34, cw - 12, 68, S['pop'], S['deep'], 4, 10)
            c = self.pink if hot else S['deep']; n = len(T['rows']); g.text(k, X - cw / 2 + 20, Y + 13, 36, c)
            g.push(); g.move(X + cw / 2 - 20, Y); g.zoom(1, max(f, .03)); g.text(v, 0, 13, 38, c, True, align='r'); g.pop()
        self.table = cur; g.pop()
    def draw_read(self, g, T, t, pos):
        if not T.get('read') or t < T['read'][0] or t > T['t1']: return
        p = seg(t, T['read'][0], .8, inout); x, y, u = pos[T['read'][1]]; X, Y = self.P(x, y - TH / 2, TZ + u); x0 = clamp(X, STRIP[0] + 60, STRIP[1] - 60); k = (Y - TOP - STRIPH) * .5; pts = g.curve((x0, TOP + STRIPH + 4), (x0, TOP + STRIPH + k), (X, Y - k), (X, Y - 26))
        g.line(pts, self.st['deep'], 20, p * .84); g.line(pts, self.st['pop'], 11, p, head=34)
    def draw_counters(self, g, t):
        L = [c for c in self.counters if t >= c[2]][-2:] if len([c for c in self.counters if t >= c[2]]) <= 2 else [c for c in self.counters if t >= c[2]][:1] + [c for c in self.counters if t >= c[2]][-1:]
        S = self.st; w = 212; dk = mix(S['deep'], '#000000', .25)
        for i, (name, K, s) in enumerate(reversed(L)):
            x = 1860 - (i + 1) * w - i * 16; a = seg(t, s, .35); v0 = v = K[0][1]; ts = -9; tt = [k[0] for k in K]; j = bisect.bisect_right(tt, t) - 1
            if j >= 0:
                v = K[j][1]; ts = K[j][0]; v0 = K[j - 1][1] if j else v
            d = .25 if abs(v - v0) <= 1 else .9; p = seg(t, ts, d); cur = lerp(v0, v, p); n = int(math.floor(cur + 1e-6)); fr = cur - n
            g.push(); g.move(0, -240 * (1 - a)); g.rect(x + 5, TOP + 8, w, 148, '#000000', r=20, a=.22); g.rect(x, TOP, w, 148, dk, mix(S['main'], '#FFFFFF', .45), 4, 20); g.c.save(); g.c.rectangle(x + 6, TOP + 8, w - 12, 88); g.c.clip()
            for val, off in ((n, 0), (n + 1, 1)):
                if off == 0 or fr > .001: g.text(f'{val:,}', x + w / 2, TOP + 83 + (off - fr) * 90, 80 if val < 1000 else 60, '#FFFFFF', True, align='c')
            g.c.restore(); g.text(name, x + w / 2, TOP + 134, 34, '#E8EDF4', align='c'); g.pop()
    # ---------- one frame ----------
    def draw(self, g, t):
        S = self.st; g.clear(S['bg']); self.cx, self.cy, self.Z, y = self.camera(t); self.co, self.si = math.cos(y), math.sin(y)
        for b in self.boards: self.draw_board(g, b, t)
        live = []; pos = {}
        for q, T in self.tiles.items():
            x, y, u = self.tpos(T, t); mk = max([seg(t, a, .35) * (1 - seg(t, z, .3)) for a, z, n in T.marks if a <= t < z + .3], default=0); pos[q] = (x, y, u + 40 * mk)
            X, Y = self.P(x, y)
            if T.birth <= t and not (T.death and t >= T.death[0]) and -260 < X < self.W + 260 and -200 < Y < self.H + 300: live.append((round((x * self.si + y * self.co) / 40) + (30 if t < T.birth + .42 else 0), x, T))
        for e in self.links:
            if e['birth'] <= t < e['death'] + .3: self.draw_link(g, e, t, pos)
        live.sort(key=lambda v: v[:2]); PC = [P for P in self.pieces.values() if P.birth is not None and P.birth <= t and not (P.death and t > P.death + .3)]; D = [(v[0], 0, v[1], 't', v[2]) for v in live]
        for i, P in enumerate(PC):
            H = max((h for h in P.hops if h[0] <= t), key=lambda h: h[0], default=P.hops[0]); y = max(pos[H[2]], pos[H[3]], key=lambda q: q[1]) if t < H[0] + H[1] else pos[H[3]]; D.append((round((y[0] * self.si + y[1] * self.co) / 40), 2, i, 'p', P))
        for v in live:
            if v[2].gates: D.append((v[0], 1, v[1], 'g', v[2]))
        for b in self.bridges: D.append((min(round((q[0] * self.si + q[1] * self.co) / 40) for q in (pos[b[1]], pos[b[2]])), 1.5, 0, 'b', b))
        for v in sorted(D, key=lambda v: v[:3]):
            if v[3] == 't': self.draw_tile(g, v[4], t)
            elif v[3] == 'g': self.draw_gate(g, v[4], t, pos)
            elif v[3] == 'b': self.draw_bridge(g, v[4], t, pos)
            else: self.draw_piece(g, v[4], t, pos)
        if self.Z < .8 and len(self.boards) > 1:                # seen from far: the boards carry their names
            a = clamp((.8 - self.Z) / .12)
            for b in self.boards:
                if t >= b.rects[0][0] and b.name:
                    r = b.rects[0][1]
                    for q in b.rects: r = q[1] if t >= q[0] else r
                    X, Y = self.P((r[0] + r[2]) / 2, r[3]); w = g.width(b.name, 36, True) + 44; g.rect(X - w / 2, Y + 14, w, 58, '#FFFFFF', S['deep'], 3, 14, a); g.text(b.name, X, Y + 55, 36, S['deep'], True, align='c', a=a)
        if self.deck and any(c['kind'] == 'card' and c['t0'] - 1.2 < t < c['t1'] + .5 for c in self.strip):
            q = min(max(seg(t, c['t0'] - 1.2, .4) for c in self.strip if c['kind'] == 'card'), 1)
            for k in range(4): g.rect(1262 + k * 3, TOP + 40 - k * 5 - 330 * (1 - q), 116, 160, S['main'], S['soft'], 3, 14)
            y = TOP + 105 - 330 * (1 - q); g.poly([(1329, y - 34), (1369, y), (1329, y + 34), (1289, y)], S['pop'])
        for c in self.strip: (self.draw_table if c['kind'] == 'table' else self.draw_card)(g, c, t)
        for T in self.tiles.values():
            if T.death and T.death[0] <= t < T.death[0] + .75: self.draw_fly(g, T, t)
        for c in self.strip:
            if c['kind'] == 'table': self.draw_read(g, c, t, pos)
        self.draw_counters(g, t)
        if self.s.get('invented'): w = g.width('Invented data', 34); g.rect(1848 - w - 14, TOP + 160, w + 26, 46, S['bg'], r=12, a=.92); g.text('Invented data', 1848, TOP + 195, 34, S['ink'], align='r')
