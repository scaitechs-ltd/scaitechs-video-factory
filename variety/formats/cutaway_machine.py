"""Cutaway Machine: a system built as a real object. Cased, opened, pulled apart into floating layers, parts taken out,
swapped, connected and closed again. Everything is a box in one 3D world, seen by an orbiting parallel camera."""
import bisect, math
from variety.core import G, clamp, lerp, out3, inout, seg, mix, hx, point_at, ICONS
from variety.story import norm

NAME = 'cutaway_machine'; TITLE = 'Cutaway Machine'; VERTICAL = False
_B = 'block = {"name": max 24 letters, "icon": core icon (optional), "w": width weight .3-3 (optional)}'
KINDS = {
 'assemble':  'Builds a machine in a new place of the world. name (max 32), layers: 1-5 of {"name": max 18, "blocks": 1-6 blocks}, TOP LAYER FIRST; casing: true closes it in a box that carries its name. ' + _B,
 'open':      'The casing comes off. note (optional)',
 'explode':   'Layers float apart. layer (optional): the one to bring forward; note (optional)',
 'highlight': 'Blocks light up one by one, each when its name is spoken. blocks: 1-8 names; tone: accent|good|warn; stay: true keeps the colour; note (optional)',
 'lift':      'One block comes out of its layer to the front. block; note; parts (optional): 2-6 names (max 14) that come out of it',
 'swap':      'Old block out, new block in, arrow between. block; to: a block; note (optional)',
 'add':       'A new layer or a new block slides in. EITHER layer (new name), blocks, above: existing layer; OR layer (existing), block: a block. note (optional)',
 'remove':    'A block leaves the machine. block; note (optional)',
 'connect':   'A line runs through the machine, block to block, with traffic on it. path: 2-6 block names; note (optional); stay: true keeps the line',
 'load':      'A block fills like a gauge. block; value 0-1; was 0-1 (optional); limit 0-1 (optional, over it turns to warning); show (optional, text instead of the percentage, max 12); note',
 'scale':     'Number of running copies of a block. block; count 1-6; was 1-6; of (name of a copy, max 8, default Pod); note (optional)',
 'close':     'Everything goes back, the casing shuts. name (optional): new name on the casing, max 32',
 'look':      'Whole machine again, camera moves round it. note (optional)',
}
for _k in KINDS: KINDS[_k] += '. Any beat: machine (optional name, goes back to an earlier machine), invented: true shows "Invented data". note = max 7 words, 44 letters'
TRAITS = dict(stage='isometric 3D object', camera='orbit', motion='assembly', opening='parts fall into place and get cased', transition='orbit to the next part')

D, SL, BH, INSET, GAPX = 230, 26, 118, 12, 8      # slab depth, slab thickness, block height, block inset, space between blocks
OUTW, WALL = 380, 14
YAW0 = math.radians(14); YAW1 = math.radians(22)

class Tr:
    """A value over time: a list of moves. Later moves start from wherever the value is."""
    __slots__ = ('v', 'k', 'ts')
    def __init__(s, v=0.0): s.v = v; s.k = []; s.ts = []
    def set(s, t, v, d=.7, ease=inout):
        a = s.at(t)
        while s.ts and s.ts[-1] >= t: s.ts.pop(); s.k.pop()
        s.ts.append(t); s.k.append((a, v, max(d, 1e-3), ease)); return s
    def at(s, t):
        i = bisect.bisect_right(s.ts, t) - 1
        if i < 0: return s.v
        a, b, d, e = s.k[i]; p = (t - s.ts[i]) / d
        return b if p >= 1 else a + (b - a) * e(p)

class Slot:
    def __init__(s, w=1.0, on=1.0): s.full = w; s.w = Tr(w * on)
class Block:
    def __init__(s, spec, layer, slot, shown=1.0):
        s.name, s.icon, s.layer, s.slot = spec['name'], spec.get('icon'), layer, slot
        s.ox, s.oy, s.oz, s.shr, s.a = Tr(), Tr(), Tr(), Tr(), Tr(shown)
        s.dim, s.old, s.new, s.lit, s.load, s.isload, s.mark = Tr(), Tr(), Tr(), Tr(), Tr(), Tr(), Tr()
        s.tone = []; s.limit = []; s.fit = None; s.gone = False
class Layer:
    def __init__(s, name, w): s.name, s.W = name, w; s.slots = []; s.blocks = []; s.on, s.gap, s.oy, s.oz, s.a = Tr(1.0), Tr(), Tr(), Tr(), Tr(1.0)
class Machine:
    def __init__(s, name, x, side): s.name, s.x, s.side = name, x, side; s.layers = []; s.cased = False; s.case = Tr(); s.W = 1100; s.names = []; s.born = 0; s.opened = False; s.nm = Tr(1.0)

def lum(c): r, g, b, _ = hx(c); return .3 * r + .59 * g + .11 * b
def words_ok(b, k, key, n=24, need=True):
    v = b.get(key)
    if v is None and not need: return None
    if not isinstance(v, str) or not v.strip(): raise ValueError(f"beat {k} ({b.get('kind')}): '{key}' is missing")
    if len(v) > n: raise ValueError(f"beat {k} ({b['kind']}): '{key}' is longer than {n} letters: {v!r}")
    return v

def make(story, style, size): return Film(story, style, size)

class Film:
    def __init__(F, story, style, size):
        if size[0] < size[1]: raise ValueError('cutaway_machine works on 16:9 only')
        F.s, F.W, F.H = style, *size; F.words = [(norm(w[0]), w[1]) for w in story.get('words', [])]
        F.palette(); F.M = []; F.plates = []; F.links = []; F.parts = []; F.arrows = []; F.inv = []
        F.cam = {k: Tr(v) for k, v in dict(x=0, y=0, z=0, ox=0, oy=0, zoom=.8, yaw=YAW0, pit=math.radians(25)).items()}
        F.m = None; F.cache = {}; F.ruler = G(64, 64)
        B = story['beats']
        if not B or B[0].get('kind') != 'assemble': raise ValueError("the first beat must be 'assemble'")
        for k, b in enumerate(B):
            if b.get('kind') not in KINDS: raise ValueError(f"beat {k}: unknown kind {b.get('kind')!r}; use one of {', '.join(KINDS)}")
            F.k, F.t0, F.t1 = k, b['t0'], max(b['t1'], b['t0'] + .4); F.L = F.t1 - F.t0; F.b = b
            if b.get('machine'):
                F.m = next((m for m in F.M if norm(b['machine']) in m.names), None)
                if not F.m: raise ValueError(f"beat {k}: no machine called {b['machine']!r} so far")
            note = words_ok(b, k, 'note', 44, False)
            if note and len(note.split()) > 7: raise ValueError(f'beat {k}: note has more than 7 words: {note!r}')
            focus = getattr(F, 'k_' + b['kind'])(b, F.t0, F.L)
            F.aim(b, k, **focus)
            if b.get('invented'):
                if F.inv and F.t0 - F.inv[-1][1] < .1: F.inv[-1][1] = F.t1
                else: F.inv.append([F.t0, F.t1])

    # ---------- colours ----------
    def palette(F):
        s = F.s; m, d, w, g = s['main'], s['deep'], '#FFFFFF', s['ground']
        if g == 'paper':       F.C = [m, mix(m, w, .28), mix(m, d, .45), mix(m, w, .4)]; F.slab = mix(d, w, .12); F.shell = m; F.grid = mix(s['bg'], s['line'], .55)
        elif g == 'tint':      F.C = [m, mix(m, w, .28), mix(m, d, .45), mix(m, w, .12)]; F.slab = mix(d, w, .1); F.shell = m; F.grid = mix(s['bg'], w, .6)
        elif g == 'night':     F.C = [mix(m, w, .12), mix(m, w, .38), mix(m, w, .24), mix(m, w, .55)]; F.slab = mix(d, w, .26); F.shell = mix(m, w, .1); F.grid = mix(s['bg'], w, .07)
        elif g == 'blueprint': F.C = [mix(m, w, .15), mix(m, w, .42), mix(m, w, .28), mix(m, w, .6)]; F.slab = mix(d, w, .3); F.shell = mix(m, w, .1); F.grid = mix(d, m, .4)
        else:                  F.C = [s['soft'], mix(m, w, .55), mix(m, w, .7), w]; F.slab = d; F.shell = s['soft']; F.grid = mix(m, w, .1)
        F.dark = g in ('night', 'blueprint', 'solid')
        F.ink = s['ink']; F.pink = mix(d, '#000000', .2) if lum(s['panel']) > .5 else '#F4F7FB'; F.pdim = mix(F.pink, s['panel'], .3)
        F.tone = dict(accent=s['pop'], good='#2E9E6B' if not F.dark else '#57C795', warn='#D9480F' if not F.dark else '#FF7A45')
        F.new = s['pop']; F.grey = mix('#8B929C', s['bg'], .15)
    def on(F, c): return '#FFFFFF' if lum(c) < .53 else mix(F.s['deep'], '#000000', .3)

    # ---------- look-ups ----------
    def block(F, name):
        if not F.m: raise ValueError('no machine')
        for l in F.m.layers:
            for b in l.blocks:
                if not b.gone and norm(b.name) == norm(str(name)): return b
        raise ValueError(f"beat {F.k} ({F.b['kind']}): no block called {name!r} in the machine now; it has: {', '.join(b.name for l in F.m.layers for b in l.blocks if not b.gone)}")
    def layer(F, name):
        for l in F.m.layers:
            if norm(l.name) == norm(str(name)): return l
        raise ValueError(f"beat {F.k} ({F.b['kind']}): no layer called {name!r}; it has: {', '.join(l.name for l in F.m.layers)}")
    def when(F, names, lead=.12):
        """Start time of each name: when it is spoken in this beat, or evenly spread."""
        W = [(w, t) for w, t in F.words if F.t0 - .05 <= t < F.t1]; n = len(names); out = []; last = F.t0
        for i, x in enumerate(names):
            keys = [q for q in norm(x).split() if len(q) > 3] or norm(x).split(); t = next((t for w, t in W if t >= last - .01 and any(w[:6] == q[:6] for q in keys)), None)
            if t is None: t = max(last + (.25 if i else 0), F.t0 + .15 + F.L * .7 * i / n)
            t = min(t, F.t1 - .5); out.append(max(F.t0, t - lead)); last = t
        return out
    def spec(F, x):
        if isinstance(x, str): x = dict(name=x)
        if not isinstance(x, dict) or not x.get('name'): raise ValueError(f"beat {F.k} ({F.b['kind']}): a block needs a name")
        if len(x['name']) > 24: raise ValueError(f"beat {F.k}: block name longer than 24 letters: {x['name']!r}")
        if x.get('icon') and x['icon'] not in ICONS: raise ValueError(f"beat {F.k}: unknown icon {x['icon']!r}")
        if not .3 <= x.get('w', 1) <= 3: raise ValueError(f"beat {F.k}: block weight must be .3-3")
        for l in F.m.layers:
            if any(not b.gone and norm(b.name) == norm(x['name']) for b in l.blocks): raise ValueError(f"beat {F.k}: two blocks called {x['name']!r} in one machine")
        return x
    def new_layer(F, m, name, blocks):
        if not name or len(name) > 18: raise ValueError(f'beat {F.k}: layer name must have 1-18 letters: {name!r}')
        if not 1 <= len(blocks or []) <= 6: raise ValueError(f'beat {F.k}: layer {name!r} needs 1-6 blocks')
        l = Layer(name, m.W); l.ci = m.nl; m.nl += 1; return l

    # ---------- geometry ----------
    def zs(F, m, t):
        """Bottom z of every layer; layers are listed top first."""
        z = 0; out = {}
        for i, l in enumerate(reversed(m.layers)):
            on = l.on.at(t); z += l.gap.at(t) * on * (i > 0); out[l] = z; z += (SL + BH) * on
        return out, z
    def slotx(F, l, t):
        ws = [s.w.at(t) for s in l.slots]; tot = sum(ws) or 1; x = INSET; out = {}; room = l.W - 2 * INSET
        for s, w in zip(l.slots, ws): q = room * w / tot; out[s] = (x + GAPX / 2, max(q - GAPX, 1)); x += q
        return out
    def box(F, b, t, Z=None, X=None):
        m = F.owner(b); Z = Z or F.zs(m, t)[0]; x, w = (X or F.slotx(b.layer, t))[b.slot]; k = b.shr.at(t); w2 = lerp(w, min(w, OUTW), k); cx = m.x + x + w / 2 + b.ox.at(t)
        y = b.oy.at(t) + b.layer.oy.at(t); z = Z[b.layer] + SL + b.oz.at(t) + b.layer.oz.at(t)
        return (cx - w2 / 2, y + INSET, z, cx + w2 / 2, y + D - INSET, z + BH)
    def owner(F, b): return b.m
    def proj(F, p, yaw, pit):
        x, y, z = p; s, c = math.sin(yaw), math.cos(yaw)
        return x * c - y * s, (x * s + y * c) * math.sin(pit) - z * math.cos(pit)

    # ---------- beats ----------
    def rest(F, t, keep=None):
        """Put back what an earlier beat took out."""
        for l in F.m.layers:
            for b in l.blocks:
                if b.gone or b is keep: continue
                if abs(b.oy.at(t)) > 1 or abs(b.ox.at(t)) > 1:
                    b.oy.set(t, 0, .8); b.ox.set(t, 0, .8); b.shr.set(t, 0, .8)
                if abs(b.oz.at(t)) > 1: b.oz.set(t, 0, .6)
        F.dim(t, None)
    def dim(F, t, but, v=.5):
        for l in F.m.layers:
            for b in l.blocks:
                q = 0 if but is None or b in but else v
                b.dim.set(t, q, .5)
    def uncase(F, t, d=.9):
        if not F.m.opened: F.m.case.set(t, 0, d); F.m.opened = True
    def spread(F, t, g=110, d=1.0, layer=None):
        F.uncase(t); n = len(F.m.layers); g = min(g, 215 / max(1, n - 1)); i0 = F.m.layers.index(layer) if layer else -9
        for i, l in enumerate(F.m.layers):   # the space under layer i
            l.gap.set(t + .06 * (n - i), (g + 34 if i in (i0, i0 - 1) else g * .6 if layer else g), d)
    def is_apart(F, t): return any(l.gap.at(t + 9) > 5 for l in F.m.layers[:-1])
    def plate(F, b, anchor, t=None, big=None, top=False):
        if b.get('note') or big: F.plates.append(dict(t0=t or F.t0 + .45, t1=F.t1, note=b.get('note', ''), anchor=anchor, big=big, m=F.m, top=top))

    def k_assemble(F, b, t, L):
        name = words_ok(b, F.k, 'name', 32); Ls = b.get('layers') or []
        if not 1 <= len(Ls) <= 5: raise ValueError(f'beat {F.k}: a machine has 1-5 layers')
        x = F.M[-1].x + F.M[-1].W + 1700 if F.M else 0; m = F.m = Machine(name, x, 1 if len(F.M) % 2 == 0 else -1); m.born = t; m.nl = 0; F.M.append(m)
        m.names = [norm(name)]; m.title = [(t, name)]; m.cased = bool(b.get('casing')); nb = max(len(l.get('blocks') or []) for l in Ls); m.W = max(1080, 285 * nb)
        D1 = clamp(L * .55, 1.0, 3.0); n = len(Ls)
        for i, q in enumerate(Ls):
            l = F.new_layer(m, q.get('name'), q.get('blocks')); m.layers.append(l); ti = t + D1 * (n - 1 - i) / n * .8
            first = F.k == 0
            l.oz.v = (110 if first else 150) * (n - i); l.a.v = 1.0 if first else 0.0; l.oz.set(ti, 0, D1 * .45); l.a.set(ti, 1, .3)
            for j, x in enumerate(q['blocks']):
                x = F.spec(x); s = Slot(x.get('w', 1)); l.slots.append(s); o = Block(x, l, s, l.a.v); o.m = m; l.blocks.append(o)
                o.oz.v = 18 + 26 * ((i + j) % 3); o.oz.set(ti + .1 + .07 * j, 0, D1 * .5); o.a.set(ti + .07 * j, 1, .3)
        m.opened = not m.cased
        if m.cased: m.case.set(t + min(D1 * 1.05, L * .6), 1, clamp(L * .25, .5, 1.0))
        return dict(whole=True, names=True)
    def k_open(F, b, t, L): F.rest(t); F.uncase(t); F.plate(b, F.top_anchor(), top=True); return dict(whole=True, names=True)
    def k_look(F, b, t, L): F.rest(t); F.plate(b, F.top_anchor(), top=True); return dict(whole=True, names=True)
    def k_explode(F, b, t, L):
        F.rest(t); l = F.layer(b['layer']) if b.get('layer') else None; F.spread(t, layer=l)
        if l: F.dim(t + .3, l.blocks)
        F.plate(b, F.layer_anchor(l) if l else F.top_anchor(), top=True); return dict(whole=True, names=True)
    def k_highlight(F, b, t, L):
        ns = b.get('blocks') or []; tone = b.get('tone', 'accent')
        if not 1 <= len(ns) <= 8 or tone not in F.tone: raise ValueError(f'beat {F.k}: highlight needs 1-8 blocks and tone accent|good|warn')
        F.uncase(t); F.rest(t); T = F.when(ns); X = [F.block(n) for n in ns]
        F.dim(t, X, .35)
        for o, ti in zip(X, T):
            o.tone.append((ti, tone)); o.lit.set(ti, 1, .3, out3); o.oz.set(ti, 34, .35, out3)
            if len(X) > 1 and ti + .8 < F.t1: o.oz.set(ti + .6, 12, .4)
            if not b.get('stay'): o.lit.set(F.t1, 0, .5)
            o.oz.set(F.t1, 0, .5)
        F.plate(b, F.anchor(X[-1]), max(t + .45, T[-1] + .2 if len(X) == 1 else t + .45), top=X[-1].layer is F.m.layers[0])
        same = len({id(o.layer) for o in X}) == 1
        if len(X) == 1 and b.get('note') and X[0].layer is not F.m.layers[0]:   # deep inside: slide it forward and go close
            o = X[0]; o.oy.set(max(t, T[0] - .2), 150, .7); return dict(items=[o])
        return dict(whole=True, names=True) if not same or not F.is_apart(t) else dict(items=X[0].layer.blocks, names=True)
    def out(F, o, t, d=.9, dx=0): o.oy.set(t, D + 130, d); o.shr.set(t, 1, d); o.ox.set(t, dx, d)
    def k_lift(F, b, t, L, names=None, was=0, end=None):
        o = F.block(b.get('block')); names = names or b.get('parts'); F.uncase(t); F.rest(t, o); d = min(.9, L * .4); F.out(o, t, d); F.dim(t, [o], .65)
        items = [o]; extra = []
        if names:
            if not 1 <= len(names) <= 6 or any(len(str(n)) > 14 for n in names): raise ValueError(f'beat {F.k}: 2-6 parts, max 14 letters each')
            T = [t + d * .6 + .1 * i if i < was else None for i in range(len(names))]; W = F.when(names, .55) if not was else [max(t + L * .4, t + 1) + .25 * i for i in range(len(names) - was)]
            for i in range(len(names)):
                if T[i] is None: T[i] = max(W[i - was], t + d * .7)
            F.parts.append(dict(o=o, names=names, T=T, t1=F.t1, end=end or {})); extra = [F.parts[-1]]
        F.plate(b, F.anchor(o)); return dict(items=items, parts=extra)
    def k_scale(F, b, t, L):
        n, w, of = b.get('count'), b.get('was', 1), b.get('of', 'Pod')
        if not (isinstance(n, int) and isinstance(w, int) and 1 <= n <= 6 and 1 <= w <= 6) or len(of) > 8: raise ValueError(f'beat {F.k}: scale needs count and was, 1-6')
        mx = max(n, w); return F.k_lift(b, t, L, [f'{of} {i + 1}' for i in range(mx)], was=min(w, mx), end={i: max(t + L * .4, t + 1.2) + .2 * (i - n) for i in range(n, mx)})
    def k_swap(F, b, t, L):
        o = F.block(b.get('block')); F.rest(t, o); F.uncase(t); q = F.spec(b.get('to')); n = Block(q, o.layer, o.slot, 0); n.m = F.m; o.layer.blocks.append(n)
        k = OUTW / 2 + 85; d = clamp(L * .26, .45, .9); F.out(o, t, d, -k); o.old.set(t + d * .6, 1, .6); F.dim(t, [o, n], .45)
        w0 = L * .2; n.oy.v = D + 130; n.shr.v = 1; n.ox.v = k + 520; n.oz.v = 160
        n.a.set(t + w0, 1, .35); n.ox.set(t + w0, k, d, out3); n.oz.set(t + w0, 0, d, out3); n.new.v = 1; F.arrows.append((t + w0 + d * .6, F.t1, o, n, t + max(L * .72, L - 1.3)))
        td = t + max(L * .72, L - 1.3); n.ox.set(td, 0, .8); n.oy.set(td + .1, 0, .9); n.shr.set(td + .1, 0, .9); o.a.set(td, 0, .5); o.oz.set(td, -90, .5); o.gone = True
        n.new.set(F.t1 + 2, 0, 1.5); n.mark.v = 1; F.plate(b, F.anchor(n)); return dict(items=[o, n], at=[t + w0 + d + .05, td - .02])
    def k_add(F, b, t, L):
        F.rest(t); F.uncase(t); lay = b.get('layer'); have = [l for l in F.m.layers if norm(l.name) == norm(str(lay))]
        if b.get('blocks'):
            if have: raise ValueError(f'beat {F.k}: layer {lay!r} exists already; use block to add one block')
            if len(F.m.layers) >= 5: raise ValueError(f'beat {F.k}: a machine has 5 layers at most')
            i = F.m.layers.index(F.layer(b['above'])) if b.get('above') else 0; l = F.new_layer(F.m, lay, b['blocks']); F.m.layers.insert(i, l)
            l.on.v = 0; l.on.set(t, 1, .8); l.oy.v = D + 420; l.oy.set(t + .35, 0, clamp(L * .3, .8, 1.3)); l.a.v = 0; l.a.set(t + .3, 1, .3)
            ap = F.is_apart(t)
            if ap: F.spread(t, d=.8)
            for x in b['blocks']: x = F.spec(x); s = Slot(x.get('w', 1)); l.slots.append(s); o = Block(x, l, s, 0); o.m = F.m; o.a.set(t + .3, 1, .3); o.new.v = 1; o.new.set(F.t1 + 2, 0, 1.5); o.mark.v = 1; l.blocks.append(o)
            F.plate(b, F.layer_anchor(l), t + min(1.3, L * .5), top=True); return dict(whole=True, names=True)
        l = F.layer(lay); x = F.spec(b.get('block'))
        if sum(s.w.at(t) > 0 for s in l.slots) >= 6: raise ValueError(f'beat {F.k}: layer {lay!r} is full (6 blocks)')
        s = Slot(x.get('w', 1), 0); s.w.set(t, s.full, .8); l.slots.insert(len(l.slots) if F.m.side > 0 else 0, s); o = Block(x, l, s, 0); o.m = F.m; o.new.v = 1; o.new.set(F.t1 + 2, 0, 1.5); o.mark.v = 1
        o.oy.v = D + 260; o.a.set(t + .1, 1, .3); o.oy.set(t + .5, 0, .9); l.blocks.append(o); F.plate(b, F.anchor(o), t + min(1.1, L * .5)); return dict(whole=True, names=True)
    def k_remove(F, b, t, L):
        o = F.block(b.get('block')); F.rest(t, o); F.uncase(t); F.out(o, t, .8); o.old.set(t + .3, 1, .5); F.dim(t, [o], .4); te = t + max(L * .7, L - 1); o.a.set(te, 0, .5); o.oz.set(te, -120, .5); o.gone = True
        if sum(not x.gone for x in o.layer.blocks): o.slot.w.set(te, 0, .7)
        F.plate(b, F.anchor(o)); F.plates and F.plates[-1]['t1'] == F.t1 and F.plates[-1].update(t1=te); return dict(whole=True, names=True)
    def k_connect(F, b, t, L):
        ns = b.get('path') or []
        if not 2 <= len(ns) <= 6: raise ValueError(f'beat {F.k}: connect needs a path of 2-6 blocks')
        X = [F.block(n) for n in ns]; F.rest(t)
        if not F.is_apart(t): F.spread(t)
        T = F.when(ns); F.dim(t, X, .4); e = 1e9 if b.get('stay') else F.t1; H = []
        for i in range(len(X) - 1):
            a = max(T[i], t + (.7 if i == 0 else 0), H[-1][1] if H else 0); z = max(a + .5, min(T[i + 1] + .15, F.t1 - .3)); H.append((a, z))
        ko = {}
        for o, ti in zip(X, T): o.tone.append((ti, 'accent')); o.lit.set(ti, 1, .3); o.lit.set(F.t1, 0, .4)
        lk = dict(X=X, H=H, t1=e, soft=F.t1); F.links.append(lk); F.plate(b, lambda f, tt: max(f.route(X[-2], X[-1], tt), key=lambda p: p[0] * X[0].m.side), H[-1][0]); return dict(whole=True, names=True)
    def k_load(F, b, t, L):
        o = F.block(b.get('block')); v, w, lim = b.get('value'), b.get('was', o.load.at(t)), b.get('limit')
        if not all(isinstance(q, (int, float)) and 0 <= q <= 1 for q in [v, w] + ([lim] if lim is not None else [])): raise ValueError(f'beat {F.k}: load value, was and limit are 0-1')
        words_ok(b, F.k, 'show', 12, False); F.uncase(t); F.rest(t, o); F.out(o, t, min(.9, L * .4)); F.dim(t, [o], .65); o.isload.set(t, 1, .5); o.limit.append((t, lim))
        o.load.set(t, w, .4); o.load.set(t + min(.8, L * .3), v, clamp(L * .45, .6, 4), lambda p: p * p * (3 - 2 * p)); F.plate(b, F.anchor(o), big=(o, b.get('show'))); return dict(items=[o])
    def k_close(F, b, t, L):
        F.rest(t); n = words_ok(b, F.k, 'name', 32, False); m = F.m
        for l in m.layers: l.gap.set(t + .25, 0, .9)
        if n: m.title.append((t, n)); m.names.append(norm(n))
        m.case.set(t + min(1.0, L * .4), 1, .9); m.opened = False; m.cased = True; return dict(whole=True, names=False, flip=True)

    # ---------- anchors (where a leader line points) ----------
    def anchor(F, o):
        def f(self, t):
            x0, y0, z0, x1, y1, z1 = self.box(o, t); return ((x1 - 14 if o.m.side > 0 else x0 + 14) if o.shr.at(t) > .5 else (x0 + x1) / 2, (y0 + y1) / 2, z1)
        return f
    def layer_anchor(F, l):
        m = F.m
        def f(self, t): Z = self.zs(m, t)[0]; return (m.x + (l.W if m.side > 0 else 0), D / 2 + l.oy.at(t), Z[l] + SL)
        return f
    def top_anchor(F):
        m = F.m
        def f(self, t): Z, h = self.zs(m, t); return (m.x + (m.W - 40 if m.side > 0 else 40), D / 2, h)
        return f

    # ---------- camera ----------
    def aim(F, b, k, whole=False, items=(), parts=(), names=False, flip=False, at=None):
        t0, t1, L, m = F.t0, F.t1, F.L, F.m; P = []
        for t in at or (min(t0 + max(1.6, L * .6), t1 - .01), t1 - .01):
            if whole:
                Z, h = F.zs(m, t); P += [(m.x + x, y, z) for x in (0, m.W) for y in (0, D) for z in (0, h + (10 if m.opened else 34))]
            for o in items: q = F.box(o, t); P += [(x, y, z) for x in (q[0], q[3]) for y in (q[1], q[4]) for z in (q[2], q[5])]
            for g in parts:
                for i in range(len(g['names'])): q = F.pbox(g, i, t, True)[0]; P += [(x, y, z) for x in (q[0], q[3]) for y in (q[1], q[4]) for z in (q[2], q[5])]
        s = m.side * (-1 if flip and m.cased else 1); odd = k % 2; yaw1 = s * (YAW1 if odd else YAW0) * (.8 if len(items) == 1 else 1); pit = math.radians(22 + 4 * ((k * 2) % 3) / 2 + (4 if items and not whole else 0))
        yaws = (yaw1,) if k == 0 or flip else (yaw1, clamp(F.cam['yaw'].at(t0), -YAW1, YAW1) if F.cam['yaw'].at(t0) * s > 0 else yaw1)
        look = [(min(p[i] for p in P) + max(p[i] for p in P)) / 2 for i in (0, 1, 2)]
        R = [F.proj((p[0] - look[0], p[1] - look[1], p[2] - look[2]), y, pit) for y in yaws for p in P]
        x0, x1, y0, y1 = min(r[0] for r in R), max(r[0] for r in R), min(r[1] for r in R), max(r[1] for r in R)
        wn = max([40] + [F.ruler.width(l.name, 38, True) for l in m.layers]) + 130 if names else 90; top = bool(F.plates and F.plates[-1]['top'] and F.plates[-1]['t1'] == t1 and b.get('note')); wp = 90 if top else 110 + F.plate_size(b.get('note') or '', b['kind'] == 'load')[1] if b.get('note') or b['kind'] == 'load' else 90
        l, r = (wn - 24, wp - 24) if m.side > 0 else (wp - 24, wn - 24); vw, vh = F.W - l - r, F.H - (vt := 120 if top else 70) - 105
        z = clamp(min(vw / (x1 - x0), vh / (y1 - y0)), .45, 1.35 if items else 1.5)
        if names and wp == 100: l, r = (l + 0, r)
        ox = (l + vw / 2 - F.W / 2) / z - (x0 + x1) / 2; oy = (vt + vh / 2 - F.H / 2) / z - (y0 + y1) / 2
        m.nm.set(t0, float(names), .4)
        far = k and abs(look[0] - F.cam['x'].at(t0)) > 1500; d = 0 if k == 0 else 1.7 if far else clamp(L * .4, .7, 1.25)
        for key, v in dict(x=look[0], y=look[1], z=look[2], ox=ox, oy=oy, zoom=z, pit=pit).items():
            if k: F.cam[key].set(t0, v, d); continue
            F.cam[key].v = {'zoom': z * (.86 - .035 * len(m.layers)), 'oy': oy + 34 * len(m.layers)}.get(key, v); F.cam[key].set(t0, v, clamp(L * .5, 1, 3))
        if k == 0: F.cam['yaw'].v = s * YAW1 * 1.15; yaw1 = s * YAW0
        F.cam['yaw'].set(t0, yaw1, clamp(L, 1.2, 14) if not (flip or far) else clamp(L - 1.2, 1.2, 6))

    # ---------- parts coming out of a lifted block ----------
    def pbox(F, g, i, t, final=False):
        o = g['o']; q = F.box(o, t); n = len(g['names']); w = 216 if max(len(str(x)) for x in g['names']) > 7 else 180; gap = 22; tot = n * w + (n - 1) * gap
        p = 1 if final else seg(t, g['T'][i], .75, inout) * (1 - seg(t, g['t1'], .5, inout)); c = (q[0] + q[3]) / 2; x = c - tot / 2 + i * (w + gap)
        x = lerp(c - w / 2, x, inout(clamp(p * 1.7))); dz = min(100, q[2]); y = lerp(q[1] + 20, q[4] + 60 + (100 - dz) * 2.2, p); ww = lerp(w * .8, w, p); h = lerp(80, 104, p)
        if i in g['end'] and not final: y += 160 * seg(t, g['end'][i], .7)
        z = q[2] + 6 - dz * clamp(p * 2 - 1.0); return (x, y, z, x + ww, y + 120, z + h), p

    # ---------- link path ----------
    def route(F, a, b, t):
        m = a.m; Z = F.zs(m, t)[0]; A, B = F.box(a, t), F.box(b, t); y = D - 6; xa, xb = (A[0] + A[3]) / 2, (B[0] + B[3]) / 2; Ls = m.layers; ia, ib = Ls.index(a.layer), Ls.index(b.layer)
        xa += 40 if ia > ib else -40 if ia < ib else 0; top = lambda i: Z[Ls[i]] + SL + BH; bot = lambda i: Z[Ls[i]]; g = lambda i: (max(l.gap.at(t) * l.on.at(t) for l in m.layers[:-1]) if len(m.layers) > 1 else 60) * .5
        side = m.x + (m.W + 46 if m.side > 0 else -46)
        if ia == ib: h = A[5] + 44; return [(xa, y, A[5]), (xa, y, h), (xb, y, h), (xb, y, B[5])]
        if ia < ib:   # going down
            h1, h2 = bot(ia) - g(ia), top(ib) + g(ib)
            if ib == ia + 1: h = (bot(ia) + top(ib)) / 2; return [(xa, y, bot(ia)), (xa, y, h), (xb, y, h), (xb, y, B[5])]
            return [(xa, y, bot(ia)), (xa, y, h1), (side, y, h1), (side, y, h2), (xb, y, h2), (xb, y, B[5])]
        if ia == ib + 1: h = (bot(ib) + top(ia)) / 2; return [(xa, y, A[5]), (xa, y, h), (xb, y, h), (xb, y, bot(ib))]
        h1, h2 = top(ia) + g(ia), bot(ib) - g(ib); return [(xa, y, A[5]), (xa, y, h1), (side, y, h1), (side, y, h2), (xb, y, h2), (xb, y, bot(ib))]

    # ---------- drawing ----------
    def draw(F, g, t):
        s = F.s; g.clear(s['bg']); C = {k: v.at(t) for k, v in F.cam.items()}; yaw, pit, zm = C['yaw'], C['pit'], C['zoom']
        sy, cy, sp, cp = math.sin(yaw), math.cos(yaw), math.sin(pit), math.cos(pit); lx, ly, lz = C['x'], C['y'], C['z']; ox, oy = C['ox'], C['oy']; hw, hh = F.W / 2, F.H / 2
        def P(x, y, z):
            x -= lx; y -= ly; z -= lz; return hw + (x * cy - y * sy + ox) * zm, hh + ((x * sy + y * cy) * sp - z * cp + oy) * zm
        F.P = P; F.ax = ((cy * zm, sy * sp * zm), (0, cp * zm), (-sy * zm, cy * sp * zm))
        # light is fixed to the camera, so faces change tone while the camera orbits
        fr = clamp((1 - (.5 * sy + .87 * cy)) * .55, 0, .4); sd = clamp((1 - (1 if sy >= 0 else -1) * (.87 * sy - .5 * cy)) * .42, .06, .46); F.sh = (fr, sd); F.sx = 1 if sy >= 0 else -1
        F.floor(g, P, zm)
        vis = [m for m in F.M if m.born <= t and P(m.x + m.W, D, 0)[0] > -600 and P(m.x, 0, 0)[0] < F.W + 600]
        for m in vis: F.machine(g, m, t, P)
        for m in vis: F.layer_names(g, m, t, P)
        for l in F.links: F.link(g, l, t, P) if l['X'][0].m in vis else None
        for a in F.arrows:
            if a[0] <= t < a[4] + .3: F.arrow(g, a, t, P)
        for p in F.plates:
            if p['t0'] <= t < p['t1'] + .25: F.draw_plate(g, p, t, P)
        for a, b in F.inv:
            if a <= t < b: q = min(seg(t, a, .4), 1 - seg(t, b - .3, .3)); g.rect(60, 56, g.width('Invented data', 34) + 36, 58, fill=s['bg'], stroke=s['line'], lw=2, r=8, a=q); g.text('Invented data', 78, 97, 34, s['ink'], a=q)
    def floor(F, g, P, zm):
        c = g.c; q = 260; X = round(F_x(P, F.W, F.H) / q); R = 11
        c.set_source_rgba(*hx(F.grid)); c.set_line_width(2.5)
        for i in range(X - R, X + R + 1): c.move_to(*P(i * q, -5 * q, 0)); c.line_to(*P(i * q, 7 * q, 0))
        for j in range(-5, 8): c.move_to(*P((X - R) * q, j * q, 0)); c.line_to(*P((X + R) * q, j * q, 0))
        c.stroke()
    def shadow(F, g, P, x0, y0, x1, y1, a, z=0):
        for k in (46, 28, 12): g.poly([P(x0 - k + 24, y0 - k + 20, z), P(x1 + k + 24, y0 - k + 20, z), P(x1 + k + 24, y1 + k + 20, z), P(x0 - k + 24, y1 + k + 20, z)], fill='#000000', a=a / 3)

    def machine(F, g, m, t, P):
        Z, H = F.zs(m, t); case = m.case.at(t); I = []; base = m.layers[-1].a.at(t); sh = .26 if not F.dark else .34
        F.shadow(g, P, m.x, 0, m.x + m.W, D, sh * base)
        for i, l in enumerate(m.layers):
            a = l.a.at(t)
            if a <= .01 or l.on.at(t) < .02: continue
            z = Z[l] + l.oz.at(t); y = l.oy.at(t); I.append(((m.x, y, z, m.x + l.W, y + D, z + SL), 's', l, a)); X = F.slotx(l, t)
            for b in l.blocks:
                a = b.a.at(t)
                if a <= .01: continue
                q = F.box(b, t, Z, X)
                if q[3] - q[0] < 4: continue
                I.append((q, 'b', b, a))
                if b.oy.at(t) > D * .7: F.shadow(g, P, q[0], q[1], q[3], q[4], sh * .6 * a)
        for gr in F.parts:
            if gr['o'].m is m and gr['T'][0] <= t < gr['t1'] + .5:
                for i, n in enumerate(gr['names']):
                    if t < gr['T'][i]: continue
                    q, p = F.pbox(gr, i, t); a = clamp(p * 4) * (1 - seg(t, gr['end'].get(i, 1e9), .7))
                    if a > .01: F.shadow(g, P, q[0], q[1], q[3], q[4], sh * .5 * a * p); I.append((q, 'p', (gr, i, n, p), a))
        if case > .01:
            k = 1 - case; a = clamp(case * 1.7); w = WALL; x0, x1, h = m.x - 6, m.x + m.W + 6, H + 12
            fw = (x0 - w, D + 6 + k * 420, 0, x1 + w, D + 6 + w + k * 420, h); I.append((fw, 'c', (m, 'front', Z, k), a))
            if F.sx > 0: I.append(((x1 + k * 420, -6, 0, x1 + w + k * 420, D + 6, h), 'c', (m, 'side', Z, k), a))
            else: I.append(((x0 - w - k * 420, -6, 0, x0 - k * 420, D + 6, h), 'c', (m, 'side', Z, k), a))
            I.append(((x0 - w, -6, h + k * 380, x1 + w, D + 6 + w, h + 18 + k * 380), 'c', (m, 'lid', Z, k), a))
        guides = max(l.gap.at(t) * l.on.at(t) for l in m.layers[:-1]) if len(m.layers) > 1 else 0
        shut = case > .995
        O = F.order(I, P); front = lambda j: I[j][0][1] >= D; O = [j for j in O if not front(j)] + [-1] + [j for j in O if front(j)]
        for j in O:
            if j < 0: F.guides(g, P, m, t, Z, guides * (not shut)); continue
            q, kind, o, a = I[j]
            if shut and kind != 'c': continue
            if kind == 's': F.solid(g, P, q, F.slab, a)
            elif kind == 'b': F.draw_block(g, P, q, o, a, t)
            elif kind == 'p': gr, i, n, p = o; c = mix(F.C[0], F.grey, seg(t, gr['end'].get(i, 1e9) - .5, .4)); F.solid(g, P, q, c, a); F.face(g, P, q, str(n), c, a * clamp(p * 3 - 2), 40, 190)
            else: F.casing(g, P, q, o, a, t)
    def guides(F, g, P, m, t, Z, guides):
        if guides > 6:
            L = m.layers; a = clamp(guides / 40) * .75
            for i in range(len(L) - 1):
                if L[i].oy.at(t) > 4 or L[i + 1].oy.at(t) > 4: continue
                for x in (m.x, m.x + m.W): g.line([P(x, D, Z[L[i]]), P(x, D, Z[L[i + 1]] + SL)], F.s['dim'], 3, a=a, dash=[4, 10])
    def order(F, I, P):
        n = len(I); sb = []
        for q, *_ in I:
            c = [P(x, y, z) for x in (q[0], q[3]) for y in (q[1], q[4]) for z in (q[2], q[5])]; sb.append((min(p[0] for p in c), min(p[1] for p in c), max(p[0] for p in c), max(p[1] for p in c)))
        E = [[] for _ in range(n)]; e = .5; sx = F.sx      # E[i] = drawn before i
        for i in range(n):
            A, a = I[i][0], sb[i]
            for j in range(i):
                b = sb[j]
                if a[0] >= b[2] or b[0] >= a[2] or a[1] >= b[3] or b[1] >= a[3]: continue
                B = I[j][0]; af = A[2] >= B[5] - e or A[1] >= B[4] - e or (A[0] >= B[3] - e if sx > 0 else A[3] <= B[0] + e); bf = B[2] >= A[5] - e or B[1] >= A[4] - e or (B[0] >= A[3] - e if sx > 0 else B[3] <= A[0] + e)
                if af and bf: continue
                if not af and not bf: af = A[1] + A[4] + A[2] >= B[1] + B[4] + B[2]
                (E[i] if af else E[j]).append(j if af else i)
        out, st = [], [0] * n
        def go(i):
            st[i] = 1
            for j in E[i]:
                if not st[j]: go(j)
            out.append(i)
        for i in sorted(range(n), key=lambda i: (I[i][0][2], I[i][0][1])):
            if not st[i]: go(i)
        return out

    def solid(F, g, P, q, c, a=1.0, top=None):
        x0, y0, z0, x1, y1, z1 = q; fr, sd = F.sh; xs = x1 if F.sx > 0 else x0; e = mix(c, '#FFFFFF', .5)
        A, B, C_, D_ = P(x0, y0, z1), P(x1, y0, z1), P(x1, y1, z1), P(x0, y1, z1); E, G_ = P(x0, y1, z0), P(x1, y1, z0); S0, S1 = P(xs, y0, z1), P(xs, y0, z0); S2, S3 = (G_, C_) if F.sx > 0 else (E, D_)
        side = mix(c, '#000000', sd); front = mix(c, '#000000', fr); tp = top or mix(c, '#FFFFFF', .3)
        g.poly([S0, S1, S2, S3], fill=side, stroke=side, lw=1.2, a=a); g.poly([D_, C_, G_, E], fill=front, stroke=front, lw=1.2, a=a); g.poly([A, B, C_, D_], fill=tp, stroke=tp, lw=1.2, a=a)
        g.line([D_, C_], e, 2.2, a=a * .9); g.line([C_, G_] if F.sx > 0 else [D_, E], e, 1.6, a=a * .55); return front
    def col(F, b, t):
        i = b.layer.ci; c = F.C[i % len(F.C)]; n = b.new.at(t)
        if n: c = mix(c, F.new, n)
        l = b.lit.at(t)
        if l:
            tn = 'accent'
            for a, x in b.tone:
                if a <= t: tn = x
            c = mix(c, F.tone[tn] if tn != 'accent' else mix(c, '#FFFFFF', .28), l)
        o = b.old.at(t)
        if o: c = mix(c, F.grey, o)
        return c
    def draw_block(F, g, P, q, b, a, t):
        c = F.col(b, t); d = b.dim.at(t); c1 = mix(c, F.s['bg'], d * .8) if d else c; il = b.isload.at(t); tp = None; x0, y0, z0, x1, y1, z1 = q
        if il > .01:
            v = b.load.at(t); lim = b.limit[-1][1]
            for a_, l_ in b.limit:
                if a_ <= t: lim = l_
            over = lim is not None and v >= lim; fc = F.tone['warn'] if over else F.new; e = mix(mix(c1, F.s['bg'], .55), F.s['deep'], .25); fc = mix(c1, fc, il * (1 - d * .8)); e = mix(c1, e, il); xm = lerp(x0, x1, clamp(v))
            seq = [((x0, y0, z0, xm, y1, z1), fc), ((xm, y0, z0, x1, y1, z1), e)]
            for qq, cc in (seq if F.sx > 0 else seq[::-1]):
                if qq[3] - qq[0] > .5: F.solid(g, P, qq, cc, a)
            if lim is not None:
                xl = lerp(x0, x1, lim); g.line([P(xl, y0, z1), P(xl, y1, z1), P(xl, y1, z0)], F.tone['warn'] if not over else F.ink, 6, a=a * il, dash=[14, 10])
            cc = fc if v > .5 else e
        else:
            mk = b.mark.at(t) * (1 - b.old.at(t)); tp = mix(mix(c1, '#FFFFFF', .3), mix(mix(F.new, '#FFFFFF', .2), F.s['bg'], d * .8), mk) if mk else None; F.solid(g, P, q, c1, a, tp); cc = c1
        if b.lit.at(t) > .02:
            g.poly([P(x0, y1, z1), P(x1, y1, z1), P(x1, y1, z0), P(x0, y1, z0)], stroke=F.ink, lw=5, a=a * b.lit.at(t))
        # name on the front, icon on the top
        if b.fit is None: b.fit = F.minw(b)
        F.face(g, P, q, b.name, cc, a * (1 - clamp((d - .3) * 2.1)), 52 if b.fit > 320 else 45, b.fit, strike=b.old.at(t))
        if b.icon and x1 - x0 > 120:
            (ax, ay), _, (bx, by) = F.ax; X, Y = P((x0 + x1) / 2, (y0 + y1) / 2, z1); g.push(); g.c.transform(g_matrix(ax, ay, bx, by, X, Y)); tc = tp or mix(c1, '#FFFFFF', .3); g.icon(b.icon, 0, 0, 84, mix(tc, F.on(tc), .85 * (1 - d * .5)), a=a); g.pop()
    def minw(F, b):
        """Narrowest width this block ever has while standing in its layer or outside it."""
        ts = {k for s in b.layer.slots for k in s.w.ts}; T = [0] + [k + 1 for k in ts]
        ws = [F.slotx(b.layer, t)[b.slot][1] for t in T]; ws = [w for w in ws if w > 60] or [200]; return min(min(ws), OUTW if b.shr.k or b.shr.v else 1e9)
    def face(F, g, P, q, s, c, a, size, w, strike=0):
        """Text painted on the front face."""
        key = (s, size, round(w))
        if key not in F.cache:
            z = size
            while True:
                L = g.wrap(s, z, w - 14, True); wd = max(g.width(l, z, True) for l in L)
                if (len(L) == 1 or len(L) == 2 and z <= 46) and wd <= w - 14: break
                z -= 1
                if z < 26: raise ValueError(f'block name too long for its width, shorten it: {s!r}')
            F.cache[key] = (L, z, wd)
        L, z, wd = F.cache[key]; (ax, ay), (_, vy), _ = F.ax; a *= clamp((z * vy - 24) / 6)
        if a <= .02: return
        x0, y0, z0, x1, y1, z1 = q; X, Y = P((x0 + x1) / 2, y1, (z0 + z1) / 2); col = F.on(c); g.push(); g.c.transform(g_matrix(ax, ay, 0, vy, X, Y)); n = len(L); ld = z * 1.04
        for i, l in enumerate(L):
            by = (i - (n - 1) / 2) * ld + z * .36; g.text(l, 0, by, z, col, True, align='c', a=a)
            if strike > .3: w_ = g.width(l, z, True) / 2 + 8; g.line([(-w_, by - z * .34), (w_, by - z * .34)], col, 5, p=clamp(strike * 1.6 - .6), a=a)
        g.pop()
    def casing(F, g, P, q, o, a, t):
        m, part, Z, k = o; c = F.shell; c = mix(c, '#FFFFFF', .12) if part == 'lid' else c; fc = F.solid(g, P, q, c, a); x0, y0, z0, x1, y1, z1 = q
        seam = mix(c, '#000000', .22)
        for l in m.layers[:-1]:
            z = Z[l]
            if part == 'front': g.line([P(x0, y1, z), P(x1, y1, z)], seam, 3, a=a * .7)
            elif part == 'side': xs = x1 if F.sx > 0 else x0; g.line([P(xs, y0, z), P(xs, y1, z)], seam, 3, a=a * .5)
        if part == 'front':
            n = m.title[0][1]
            for a_, x in m.title:
                if a_ <= t: n = x
            z = 150
            L = [n]
            while True:
                L = g.wrap(n, z, (x1 - x0) * .84, True)
                if len(L) <= 2 and max(g.width(l, z, True) for l in L) <= (x1 - x0) * .86 and len(L) * z * 1.1 < (z1 - z0) * .8: break
                z -= 4
                if z < 40: break
            (ax, ay), (_, vy), _ = F.ax; X, Y = P((x0 + x1) / 2, y1, (z0 + z1) / 2); g.push(); g.c.transform(g_matrix(ax, ay, 0, vy, X, Y))
            for i, l in enumerate(L): w = g.width(l, z, True); by = (i - (len(L) - 1) / 2) * z * 1.1; g.rect(-w / 2 - 30, by - z * .56, w + 60, z * 1.12, fill=fc, a=a); g.text(l, 0, by + z * .36, z, F.on(c), True, align='c', a=a)
            for x in (-1, 1):
                for y in (-1, 1): g.circle(x * ((x1 - x0) / 2 - 34), y * ((z1 - z0) / 2 - 34), 9, seam, a=a)
            g.pop()

    def layer_names(F, g, m, t, P):
        vis = (1 - clamp(m.case.at(t) * 2)) * m.nm.at(t); Z, H = F.zs(m, t); R = []
        if vis <= .02: return
        for l in m.layers:
            a = min(l.a.at(t), 1 - clamp(l.oy.at(t) / 60), 1 - clamp(l.oz.at(t) / 40)); x = m.x if m.side > 0 else m.x + l.W; yy = D if m.side * F.sx > 0 else 0
            f = clamp(abs(F.ax[2][0]) / (.12 * F.ax[1][1])); yy = lerp(D / 2, yy, f); R.append((l, a, P(x, yy, Z[l] + SL * .5)))
        k = m.side; X = (min if k > 0 else max)(r[2][0] for r in R) - 46 * k; last = None
        for l, a, (px, py) in sorted(R, key=lambda r: -r[2][1]):
            y = py if last is None else min(py, last - 50); last = y; w = g.width(l.name, 38, True); lo = X - w if k > 0 else X; hi = lo + w
            a *= vis * clamp((lo - 44) / 14) * clamp((F.W - 44 - hi) / 14) * clamp((y - 80) / 20) * clamp((F.H - 90 - y) / 20)
            if a <= .02: continue
            g.text(l.name, X, y + 13, 38, F.ink, True, align='r' if k > 0 else 'l', a=a); g.line([(X + 12 * k, y), (px - 14 * k, py)], F.s['dim'], 3, a=a); g.circle(px, py, 6, F.s['dim'], a=a)
    def link(F, g, l, t, P):
        if t < l['H'][0][0] or t > l['t1'] + .4: return
        fade = (1 - seg(t, l['t1'], .4)) * lerp(1, .55, seg(t, l['soft'], .5)); m = l['X'][0].m; fade *= 1 - clamp(m.case.at(t) * 3)
        if max(q.gap.at(t) for q in m.layers) < 30 and len(m.layers) > 1: fade *= 0
        if fade <= .01: return
        c = F.ink
        for (a, b), x, y in zip(l['H'], l['X'], l['X'][1:]):
            if t < a: continue
            Q = [P(*p) for p in F.route(x, y, t)]; p = seg(t, a, b - a, inout); g.line(Q, F.s['bg'], 16, p=p, a=fade * .85); g.line(Q, c, 8, p=p, a=fade, head=30 if p > .1 else 0); g.circle(*Q[0], 11, c, a=fade)
            if p >= 1:
                for i in range(3):
                    f = ((t - b) / 2.2 + i / 3) % 1
                    if f < (t - b) / 2.2 and f < .93: g.circle(*point_at(Q, f), 15, F.s['bg'], a=fade * clamp(f * 8)); g.circle(*point_at(Q, f), 11, F.new, a=fade * clamp(f * 8))
    def arrow(F, g, a, t, P):
        t0, _, o, n, te = a; A, B = F.box(o, t), F.box(n, t); y = (A[4] + A[1]) / 2; z = A[2] + BH * .5; p = seg(t, t0, .5) ; al = 1 - seg(t, te - .05, .25)
        x0, x1 = A[3] + 22, A[3] + 148; g.line([P(x0, y, z), P(x1, y, z)], F.ink, 12, p=p, a=al, head=40)
    def plate_size(F, note, big, top=False):
        if (note, big, top) not in F.cache:
            g = F.ruler; L = min((g.wrap(note, 42, w, True) for w in ((520, 620, 720) if top else (300, 350, 400, 450))), key=lambda L: (len(L) > 3, max(g.width(l, 42, True) for l in L) > (720 if top else 450), len(L) > (1 if top else 2), max(g.width(l, 42, True) for l in L))) if note else []
            F.cache[(note, big, top)] = L, max([330 if big else 150] + [g.width(l, 42, True) for l in L]) + 60
        return F.cache[(note, big, top)]
    def draw_plate(F, g, p, t, P):
        s = F.s; a = min(seg(t, p['t0'], .35), 1 - seg(t, p['t1'], .25)); big = p['big']; k = p['m'].side; val = None
        if big: o, show = big; val = show or f'{round(o.load.at(t) * 100)}%'
        L, W = F.plate_size(p['note'], bool(big), p['top']); h = 44 + len(L) * 52 + (112 if big else 0); q = P(*p['anchor'](F, t)); x = F.W - 60 - W if k > 0 else 60; y = clamp(q[1] - 40 - h * .5, 120, F.H - 130 - h)
        e = (x if k > 0 else x + W, clamp(q[1] - 30, y + 26, y + h - 26)); pr = seg(t, p['t0'], .45, inout); ex = q[0] + (46 if k > 0 else -46)
        x += (1 - a) * 24 * k; pts = [q, (ex, e[1]) if abs(ex - q[0]) < abs(e[0] - q[0]) else e, e]
        if p['top']:
            m = p['m']; Z, H = F.zs(m, t); c = P(m.x + (m.W if k > 0 else 0), 0, H + 40); y = clamp(c[1] - h - 34, 56, F.H - 130 - h); xe = clamp(q[0], x + 30, x + W - 30); pts = [q, (xe, q[1] - abs(xe - q[0]) * .3), (xe, y + h)]
        g.line(pts, F.s['bg'], 9, p=pr, a=a * .8); g.line(pts, F.ink, 4, p=pr, a=a); g.circle(*q, 9, F.ink, a=a); g.shadow(x, y, W, h, 10, a=.18 * a); g.rect(x, y, W, h, fill=s['panel'], stroke=mix(s['line'], s['panel'], .3), lw=2, r=10, a=a)
        yy = y + 22
        if big: g.text(val, x + 30, yy + 88, min(100, 100 * (W - 60) / max(1, g.width(val, 100, True))), F.pink, True, a=a); yy += 112
        for i, l in enumerate(L): g.text(l, x + 30, yy + 40 + i * 52, 42, F.pink, True, a=a)

def g_matrix(a, b, c, d, x, y):
    import cairocffi; return cairocffi.Matrix(a, b, c, d, x, y)
def F_x(P, W, H):
    """World x (at y=0, z=0) that sits in the middle of the frame, for the floor grid."""
    x0, x1 = P(0, 0, 0)[0], P(1000, 0, 0)[0]; return (W / 2 - x0) / max(1e-6, x1 - x0) * 1000
