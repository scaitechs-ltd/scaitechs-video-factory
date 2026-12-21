"""Build From Blank: an empty editor becomes a working result.

The stage is two full-bleed fields that share a moving seam: the code field and the live output field.
Code is a set of tokens, not a picture: when it changes, the surviving tokens slide to their new place, removed ones are
struck out, new ones are typed. Every run crosses the seam, and wires follow lanes between the lines, never over the text.
Each new file is somewhere else (the view travels, the output changes side); 'wall' pulls back to everything built so far."""
import difflib, math, re
import cairocffi as cairo
from variety import core
from variety.core import clamp, lerp, seg, inout, out3, mix, hx, rnd

NAME = 'build_from_blank'; TITLE = 'Build From Blank'
_COMMON = ("Every kind also takes: file (str <=28: opens a new file, or returns to an earlier one), rename (str: new label for the open file), "
           "lang (sql|python|json|dax|shell|js|vb), view (code|both|output: who gets the room), side (left|right: where the output is, from a new file on), "
           "result (see 'output'), links [{line, token?, to}] with to = row:N | col:NAME | cell:N,NAME | input:N | node:N | field:LABEL | item:N | all (N from 1; max 3)")
KINDS = {
    'type':   'code [str] (each <=56 characters): lines typed at the end of the file. ' + _COMMON,
    'insert': 'after int (0 = top), code [str]: the lines below slide down, then the new ones are typed',
    'edit':   'lines {"3": "new text"} or code [str] = the whole file: tokens that survive travel, the rest is struck out or typed',
    'delete': 'lines [int]: struck out, then the gap closes',
    'move':   'line int, to int: one line is lifted out and dropped at its new number',
    'run':    'result: a scan runs down the code, crosses the seam and fills the output',
    'error':  'line int, token str, text str (<=60), detail str (<=48, optional), inputs (optional): underline in the code, output turns to the error colour',
    'fix':    'like edit (lines or code) and/or result: the error clears and the output recovers',
    'focus':  'line int, token str, note str (<=60): the line opens and the token drops into the gap, enlarged',
    'explain': 'notes [{line, to?, text (<=60)}] or line + note: lines open one after another to show a margin note',
    'output': 'result {type: table (cols, rows, group?, mark? [[row, col name]]) | plan (nodes [{op, on?, level}], uses? [str]) | meter (items [{label, from, to, unit?, to_label?}]) '
              '| bars (items [[label, number]], unit?) | app (title, fields [[label, value]], button?) | log (lines [str]) | message (text, tone ok|error, detail?); '
              'all: inputs? [[name, value]], status? str, real? bool (true = not invented)}',
    'wall':   'arrows [[file, file]] optional: pull back to all files built so far',
}
TRAITS = dict(stage='editor', camera='pan', motion='token morph', opening='empty editor with a waiting caret', transition='seam resize',
              pacing='run-and-see', text='mono code')

# ------------------------------------------------------------------ code: tokens
KW = {
    'sql': 'select from where and or not in is null join left right inner outer full on group by order having insert into values update set delete create table view index as case when then else end union all distinct exists between like with over partition fetch first rows only limit top desc asc cross apply merge using alter add primary key references foreign constraint default grant to declare begin commit rollback',
    'python': 'def return import from as if elif else for while in not and or is None True False class try except finally raise with lambda yield pass break continue global assert async await',
    'js': 'var let const function return if else for while new typeof null true false this in of try catch finally throw class import from export default',
    'dax': 'var return evaluate define measure in not true false order by asc desc',
    'json': 'true false null', 'shell': 'if then else fi for do done while in case esac function export set sudo',
    'vb': 'nothing true false and or not andalso orelse is mod'}
KW = {k: set(v.split()) for k, v in KW.items()}
_COM = {'sql': r'--.*', 'python': r'#.*', 'js': r'//.*', 'dax': r'//.*|--.*', 'json': r'(?!)', 'shell': r'(?:(?<=\s)|^)#.*', 'vb': r"(?!)"}
_STR = {'sql': r"'(?:[^']|'')*'?", 'vb': r'"[^"]*"?', 'json': r'"(?:[^"\\]|\\.)*"?'}
_PAR = {'sql': r'[@:]\w+|\?', 'dax': r'\[[^\]]*\]?', 'shell': r'\$\{?\w+\}?', 'vb': r'(?:Fields|Parameters)!\w+(?:\.Value)?'}
_RX = {}
def tokens(line, lang):
    """[(col, text, class)] split into words, so that single words can travel. Classes: kw str num com par fn key op id."""
    if lang not in _RX:
        _RX[lang] = re.compile('|'.join((f"(?P<com>{_COM[lang]})", f"(?P<str>{_STR.get(lang, chr(34) + '[^' + chr(34) + ']*' + chr(34) + '?|' + chr(39) + '[^' + chr(39) + ']*' + chr(39) + '?')})",
                                         f"(?P<par>{_PAR.get(lang, '(?!)')})", r"(?P<num>\b\d+(?:\.\d+)?\b)", r"(?P<word>[A-Za-z_]\w*)", r"(?P<flag>(?<=\s)--?[A-Za-z][\w-]*)", r"(?P<op>[^\w\s])")))
    out = []; first = True
    for m in _RX[lang].finditer(line):
        k, s = m.lastgroup, m.group(); rest = line[m.end():]
        if k == 'word':
            low = s if lang in ('python', 'js', 'shell') else s.lower()
            k = 'kw' if low in KW[lang] else 'fn' if rest.lstrip().startswith('(') or (lang == 'shell' and first) else 'id'
        elif k == 'flag': k = 'kw' if lang == 'shell' else 'op'
        elif k == 'str' and lang == 'json' and rest.lstrip().startswith(':'): k = 'key'
        first = False
        for q in (re.finditer(r'\w+|[^\w\s]', s) if k in ('com', 'str', 'key') else [None]):
            out.append((m.start() + (q.start() if q else 0), q.group() if q else s, k))
    return out

def runs(toks):
    """Neighbouring tokens of one class joined: far fewer text calls for code that stands still."""
    out = []
    for c, s, k in toks:
        if out and out[-1][2] == k and c - (out[-1][0] + len(out[-1][1])) <= 1: q = out[-1]; out[-1] = (q[0], q[1] + ' ' * (c - q[0] - len(q[1])) + s, k)
        else: out.append((c, s, k))
    return out

class Change:
    """What happens between two versions of a file: lines that only slide, tokens that travel, tokens removed, tokens typed."""
    def __init__(self, A, B, la, lb, perm=None):
        self.A, self.B = A, B; self.TA = [tokens(l, la) for l in A]; self.TB = [tokens(l, lb) for l in B]
        self.rows, self.travel, self.gone, self.new = [], [], [], []
        if A == B and la == lb and not perm: self.rows = [(i, i) for i in range(len(A))]; self.kind = 'same'; return
        self.kind = 'change'
        if perm: self.rows = perm; self.kind = 'move'; return
        ra, rb = set(range(len(A))), set(range(len(B)))
        if la == lb:
            for a, b, n in difflib.SequenceMatcher(None, A, B, False).get_matching_blocks():
                for k in range(n): self.rows.append((a + k, b + k)); ra.discard(a + k); rb.discard(b + k)
        pa = [(r, *q) for r in sorted(ra) for q in self.TA[r]]; pb = [(r, *q) for r in sorted(rb) for q in self.TB[r]]; ua, ub = set(), set()
        for a, b, n in difflib.SequenceMatcher(None, [q[2].lower() for q in pa], [q[2].lower() for q in pb], False).get_matching_blocks():
            for k in range(n): self.travel.append((pa[a + k], pb[b + k])); ua.add(a + k); ub.add(b + k)
        self.gone = [q for i, q in enumerate(pa) if i not in ua]; add = [q for i, q in enumerate(pb) if i not in ub]
        by = {}
        for q in add: by.setdefault(q[0], []).append(q)
        self.new = sorted(by.items())
    @property
    def touched(self): return sorted({b[0] for a, b in self.travel if a[2:] != b[2:] or a[1] != b[1]} | {r for r, _ in self.new}) if self.kind == 'change' else []

# ------------------------------------------------------------------ colour
def lum(c):
    f = lambda v: v / 12.92 if v <= .03928 else ((v + .055) / 1.055) ** 2.4
    r, g, b = (f(v) for v in hx(c)[:3]); return .2126 * r + .7152 * g + .0722 * b
def contrast(a, b): x, y = sorted((lum(a), lum(b)), reverse=True); return (x + .05) / (y + .05)
def readable(col, bg, need=4.5):
    """The same hue, moved towards black or white until it can be read on bg."""
    end = '#FFFFFF' if lum(bg) < .2 else '#000000'
    for k in range(21):
        c = mix(col, end, k / 20)
        if contrast(c, bg) >= need: return c
    return hx(end)
def palette(s):
    g, m, d = s['ground'], s['main'], s['deep']; W = '#FFFFFF'
    code, out, card = {'paper': (s['bg'], m, W), 'night': (s['bg'], mix(d, m, .5), mix(d, '#000000', .3)), 'tint': (W, mix(s['soft'], m, .38), W),
                       'blueprint': (s['bg'], mix(d, m, .42), s['bg']), 'solid': (d, m, W)}[g]
    dark = lum(code) < .2; ink = '#F4F7FB' if dark else '#16202C'; warn, good = ('#FF7A45', '#4CC38A') if dark else ('#D9480F', '#2E9E6B')
    P = dict(code=hx(code), out=hx(out), card=hx(card), ink=hx(ink), cink=hx('#F4F7FB' if lum(card) < .2 else d), err=hx('#A8330A'), dark=dark, cd=lum(card) < .2)
    P['cdim'] = readable(mix(P['cink'], P['card'], .35), P['card']); P['num'] = mix(P['ink'], P['code'], .5); P['warn'] = readable(warn, code, 3.5)
    P['syn'] = dict(kw=readable(mix(m, W, .25) if dark else m, code, 4.8), str=readable(good, code, 4.8), num=readable(warn, code, 4.8), com=readable(mix(ink, code, .4), code, 4.6),
                    par=readable(s['pop'], code, 4.8), fn=readable(mix(m, ink, .45), code, 6), key=readable(m, code, 4.8), op=mix(ink, code, .25), id=P['ink'])
    P['band'] = mix(code, m, .24 if dark else .16); P['draw'] = mix(code, m, .36 if dark else .24); P['pop'] = hx(s['pop']); P['main'] = hx(m)
    P['wire'] = readable(s['pop'], code, 3); P['good'] = readable('#2E9E6B', card, 3.5); P['cwarn'] = readable('#D9480F', card, 4.5); P['mark'] = mix(card, s['pop'], .28)
    P['bar'] = readable(m, card, 2.2) if contrast(m, card) < 2.2 else hx(m)
    return P
def ink_on(c, deep): return hx('#FFFFFF') if contrast('#FFFFFF', c) >= 4.2 or contrast('#FFFFFF', c) > contrast(deep, c) else hx(deep)

# ------------------------------------------------------------------ output: every result becomes keyed elements, so any two results can morph
MONO_W = .602; TOP, BOT = 150, 880      # vertical room of the output content
_M = core.G(8, 8)
_FO = cairo.FontOptions(); _FO.set_hint_metrics(cairo.HINT_METRICS_OFF); _M.c.set_font_options(_FO)     # true advances: no drift between caret, wires and code
def tw(s, size, bold=False, mono=False): return _M.width(core.house(str(s)), size, bold, mono)
def fmt(v): return f'{v:,}' if isinstance(v, int) else str(v)

class Result:
    PAD = 92
    def __init__(self, d, where):
        self.d, self.t = d, d.get('type'); bad = lambda m: ValueError(f'{where}: {m}')
        if self.t not in ('table', 'plan', 'meter', 'bars', 'app', 'log', 'message'): raise bad(f'unknown result type {self.t!r}')
        self.inputs = d.get('inputs') or []
        if len(self.inputs) > 3: raise bad('at most 3 inputs')
        need = max([tw(n, 34, True, True) + tw(v, 34, False, True) + 90 for n, v in self.inputs], default=0); t = self.t
        try:
            if t == 'table':
                C, R = d['cols'], d['rows']
                if len(R) > 9 or not 1 <= len(C) <= 5: raise bad('a table takes 1-5 columns and at most 9 rows')
                if any(len(r) != len(C) for r in R): raise bad('every row needs one value per column')
                self.g = C.index(d['group']) if d.get('group') else None; self.cols = [c for i, c in enumerate(C) if i != self.g]; seen = {}; self.keys = []
                for r in R: k = str(r[1 if self.g == 0 and len(r) > 1 else 0]); seen[k] = seen.get(k, 0) + 1; self.keys.append(f'{k}#{seen[k]}')
                self.cw = [max(tw(c, 34, True), *[tw(fmt(r[i]), 34) for r in R], 40) + 44 for i, c in enumerate(C) if i != self.g]
                need = max(need, sum(self.cw)); self.groups = len({str(r[self.g]) for r in R}) if self.g is not None else 0
            elif t == 'plan':
                if not 1 <= len(d['nodes']) <= 7: raise bad('a plan takes 1-7 nodes')
                need = max(need, max(n.get('level', 0) * 50 + tw(n['op'], 36, True) + (tw(n['on'], 34) + 22 if n.get('on') else 0) + 48 for n in d['nodes'])); u = d.get('uses') or []
                if len(u) > 3: raise bad('at most 3 uses')
                need = max(need, sum(tw(x, 34, True) + 58 for x in u) - 16)
            elif t == 'meter':
                if not 1 <= len(d['items']) <= 3: raise bad('a meter takes 1-3 items')
                need = max(need, 470, *[tw(q['label'], 38, True) for q in d['items']], *[tw(self.after(q), 80, True) for q in d['items']])
            elif t == 'bars':
                if not 1 <= len(d['items']) <= 7: raise bad('bars take 1-7 items')
                need = max(need, max(tw(a, 34) for a, _ in d['items']) + 330)
            elif t == 'app':
                if not 1 <= len(d['fields']) <= 6: raise bad('an app screen takes 1-6 fields')
                need = max(need, tw(d['title'], 38, True) + 60, *[tw(a, 34) + tw(fmt(b), 34, True) + 110 for a, b in d['fields']])
            elif t == 'log':
                if len(d['lines']) > 10 or max(map(len, d['lines'])) > 40: raise bad('a log takes 10 lines of 40 characters')
                need = max(need, max(tw(l, 30, False, True) for l in d['lines']) + 48)
            else:
                if len(d['text']) > 60 or len(d.get('detail') or '') > 48: raise bad('message text <=60 and detail <=48 characters')
                need = max(need, 430)
        except KeyError as e: raise bad(f'the {t} result needs {e}')
        if d.get('status'): need = max(need, tw(d['status'], 34, True) + 40 + tw('Invented data', 34))
        self.need = need + 2 * self.PAD; self.err = t == 'message' and d.get('tone') == 'error'; self.bad = self.err or (t == 'log' and any(re.match(r'(?i)error|fail', l) for l in d['lines']))
        if self.need > 1330: raise bad(f'the output is too wide ({int(self.need)} px): fewer columns or shorter words')
    @staticmethod
    def after(q): return q.get('to_label') or (fmt(q['to']) + (' ' + q['unit'] if q.get('unit') else ''))
    def elements(self, x, w, P, on, foot=None):
        """{key: dict(k=text|rect|line|dots|icon, x, y, w, h, ...)}, {target name: (x, y, w, h)}"""
        d, t, E, T = self.d, self.t, {}, {}; x0 = x + self.PAD; W = w - 2 * self.PAD; y = TOP; n = [0]
        def add(key, k, **a): n[0] += 1; E[key] = dict(k=k, ord=a.pop('ord', n[0]), **a)
        def text(key, s, x, y, size, col, **a): add(key, 'text', s=str(s), x=x, y=y, size=size, col=col, **a)
        body = self.height(W); inp = len(self.inputs) * 78 + (34 if self.inputs else 0); y = max(TOP, (TOP + BOT) / 2 - (body + inp) / 2)
        nw = max([tw(a, 34, True, True) for a, _ in self.inputs], default=0)
        for i, (a, v) in enumerate(self.inputs):
            bw = tw(v, 34, False, True) + 44; text(('inl', i), a, x0, y + 43, 34, on, bold=True, mono=True, ord=i)
            add(('inb', v), 'rect', x=x0 + nw + 26, y=y, w=bw, h=62, fill=P['card'], r=31, ord=i); text(('inv', v), v, x0 + nw + 48, y + 43, 34, P['cink'], mono=True, ord=i)
            T[f'input:{i + 1}'] = (x0 - 12, y - 4, nw + 38 + bw + 12, 70); y += 78
        if self.inputs: y += 34
        T['all'] = (x0 - 10, y - 8, W + 20, body + 16)
        if t == 'table':
            R, C = d['rows'], d['cols']; nl = len(R) + 1 + self.groups; rh = self.rh(W); size = clamp(min(rh * .56, 34 * W / sum(self.cw)), 34, 42); k = W / sum(self.cw); X = [x0]
            for c in self.cw: X.append(X[-1] + c * k)
            add('head', 'rect', x=x0, y=y, w=W, h=rh, fill=P['cink'] if not P['cd'] else P['main'], r=10, ord=0); hc = ink_on(P['cink'] if not P['cd'] else P['main'], '#000000')
            for i, c in enumerate(self.cols): text(('h', c), c, X[i] + 22, y + rh / 2 + size * .36, size, hc, bold=True, ord=0); T[f'col:{c}'] = (X[i] + 4, y, X[i + 1] - X[i] - 8, rh * nl)
            y += rh; mark = {(int(a), str(b)) for a, b in d.get('mark') or []}; last = None; o = 0
            order = sorted(range(len(R)), key=lambda i: [str(r[self.g]) for r in R].index(str(R[i][self.g]))) if self.g is not None else range(len(R))
            for z, i in enumerate(order):
                r, key = R[i], self.keys[i]
                if self.g is not None:
                    if str(r[self.g]) != last:
                        last = str(r[self.g]); o += 1; add(('g', last), 'rect', x=x0, y=y + 4, w=W, h=rh - 4, fill=P['draw'] if P['cd'] else mix(P['card'], P['main'], .3), r=8, ord=o); gy = y; y += rh
                        T[f'group:{last}'] = (x0, gy, W, rh)
                    text(('c', key, C[self.g]), r[self.g], x0 + 22, gy + rh / 2 + size * .36, size, P['cink'], bold=True, ord=o, top=1)
                o += 1; add(('r', key), 'rect', x=x0, y=y + 2, w=W, h=rh - 3, fill=P['card'], r=6, ord=o); T[f'row:{i + 1}'] = (x0, y + 2, W, rh - 3)
                for j, c in enumerate(self.cols):
                    v = r[C.index(c)]
                    if (i + 1, c) in mark: add(('m', key, c), 'rect', x=X[j] + 8, y=y + 7, w=X[j + 1] - X[j] - 16, h=rh - 13, fill=P['mark'], r=8, ord=o)
                    text(('c', key, c), fmt(v), X[j] + 22, y + rh / 2 + size * .36, size, P['cink'], ord=o, top=1); T[f'cell:{i + 1},{c}'] = (X[j] + 6, y + 5, X[j + 1] - X[j] - 12, rh - 9)
                y += rh
            if not R: text('none', 'No rows', x0 + W / 2, y + 74, 44, on, bold=True, align='c')
        elif t == 'plan':
            hh = self.ph(); par = {}
            for i, q in enumerate(d['nodes']):
                l = q.get('level', 0); nx = x0 + l * 50; bw = tw(q['op'], 36, True) + (tw(q['on'], 34) + 22 if q.get('on') else 0) + 48; cy = y + hh / 2 - 6
                if l and l - 1 in par: px, py = par[l - 1]; add(('pl', i), 'line', x=px, y=py, w=nx - px, h=cy - py, ord=i * 2)
                add(('pn', q['op'], q.get('on')), 'rect', x=nx, y=y, w=bw, h=hh - 14, fill=P['card'], r=12, ord=i * 2 + 1); text(('pt', q['op'], q.get('on')), q['op'], nx + 24, cy + 12, 36, P['cink'], bold=True, ord=i * 2 + 1)
                if q.get('on'): text(('po', q['op'], q['on']), q['on'], nx + 46 + tw(q['op'], 36, True), cy + 12, 34, P['cdim'], ord=i * 2 + 1)
                par[l] = (nx + 24, y + hh - 14); T[f'node:{i + 1}'] = (nx, y, bw, hh - 14); y += hh
            y += 22; ux = x0
            for i, u in enumerate(d.get('uses') or []):
                bw = tw(u, 34, True) + 42; f = P['cink'] if i and not P['cd'] else P['main'] if i else P['card']; add(('ub', i), 'rect', x=ux, y=y, w=bw, h=62, fill=f, r=31, ord=8 + i * 5); text(('ut', i), u, ux + bw / 2, y + 43, 34, ink_on(f, '#000000'), bold=True, align='c', ord=8 + i * 5); ux += bw + 16
        elif t == 'meter':
            hh = body / len(d['items'])
            for i, q in enumerate(d['items']):
                text(('ml', q['label']), q['label'], x0, y + 40, 38, on, bold=True, ord=i); add(('mm', q['label']), 'meter', x=x0, y=y + 64, w=W, h=hh - 112, q=q, col=on, idx=i, ord=i); T[f'item:{i + 1}'] = (x0 - 10, y - 6, W + 20, hh - 30); y += hh
        elif t == 'bars':
            hh = min(104, 700 / len(d['items'])); lw = max(tw(a, 34) for a, _ in d['items']) + 24; mx = max(max(v for _, v in d['items']), 1e-9); vw = max(tw(fmt(v) + (d.get('unit') or ''), 36, True) for _, v in d['items']) + 20
            for i, (a, v) in enumerate(d['items']):
                bw = max(6, (W - lw - vw) * v / mx); text(('bl', a), a, x0, y + hh / 2 + 12, 34, on, ord=i); add(('bb', a), 'rect', x=x0 + lw, y=y + hh * .16, w=bw, h=hh * .68, fill=P['card'], r=8, ord=i, grow=1)
                text(('bv', a), fmt(v) + (d.get('unit') or ''), x0 + lw + bw + 14, y + hh / 2 + 13, 36, on, bold=True, ord=i); T[f'item:{i + 1}'] = (x0 - 10, y + 4, W + 20, hh - 8); y += hh
        elif t == 'app':
            n_ = len(d['fields']); add('af', 'rect', x=x0, y=y, w=W, h=body, fill=P['card'], r=26, ord=0); f = P['cink'] if not P['cd'] else P['main']; add('ab', 'rect', x=x0, y=y, w=W, h=84, fill=f, r=26, ord=0); add('ab2', 'rect', x=x0, y=y + 50, w=W, h=34, fill=f, r=0, ord=0)
            text(('at', d['title']), d['title'], x0 + 30, y + 56, 38, ink_on(f, '#000000'), bold=True, ord=0); y += 100
            for i, (a, v) in enumerate(d['fields']):
                text(('al', a), a, x0 + 30, y + 52, 34, P['cdim'], ord=i + 1); text(('av', a), fmt(v), x0 + W - 30, y + 52, 34, P['cink'], bold=True, align='r', ord=i + 1); T[f'field:{a}'] = (x0 + 14, y + 6, W - 28, 68)
                if i < n_ - 1: add(('ar', a), 'rect', x=x0 + 30, y=y + 79, w=W - 60, h=2, fill=mix(P['card'], P['cink'], .18), ord=i + 1)
                y += 80
            if d.get('button'): bw = tw(d['button'], 36, True) + 70; add('bt', 'rect', x=x0 + W - 30 - bw, y=y + 12, w=bw, h=72, fill=P['bar'], r=36, ord=n_ + 1); text('btx', d['button'], x0 + W - 30 - bw / 2, y + 61, 36, ink_on(P['bar'], '#000000'), bold=True, align='c', ord=n_ + 1); T['field:' + d['button']] = (x0 + W - 34 - bw, y + 8, bw + 8, 80)
        elif t == 'log':
            size = clamp((W - 48) / max(map(len, d['lines'])) / MONO_W, 30, 38); add('lb', 'rect', x=x0, y=y, w=W, h=body, fill=P['card'], r=16, ord=0); y += 24
            for i, l in enumerate(d['lines']): text(('lg', i), l, x0 + 24, y + size, size, P['cwarn'] if re.match(r'(?i)error|fail', l) else P['cink'], mono=True, ord=i * 3); T[f'row:{i + 1}'] = (x0 + 10, y - 4, W - 20, size * 1.5); y += size * 1.5
        else:
            add('ic', 'icon', x=x0 + 46, y=y + 46, w=78, h=78, name='cross' if self.err else 'tick', col=on, ord=0); y += 122
            for i, l in enumerate(_M.wrap(d['text'], 50, W, True)): text(('ms', i), l, x0, y + 48, 50, on, bold=True, ord=1 + i); y += 64
            for i, l in enumerate(_M.wrap(d['detail'], 36, W) if d.get('detail') else []): text(('md', i), l, x0, y + 50, 36, on, ord=3 + i); y += 48
        fy = 940
        if d.get('status'): text('st', d['status'], x0, fy, 34, on, bold=True, ord=12)
        if not d.get('real') and foot: text('inv', 'Invented data', x0 + W, fy, 34, mix(on, P['out'] if not self.err else P['err'], .22), align='r', ord=12)
        return E, T
    def rh(self, W): return clamp((730 - len(self.inputs) * 78 - (34 if self.inputs else 0)) / (len(self.d['rows']) + 1 + self.groups), 52, 82)
    def ph(self): return clamp((730 - len(self.inputs) * 78 - 120) / len(self.d['nodes']), 66, 96)
    def height(self, W):
        d, t = self.d, self.t
        if t == 'table': return self.rh(W) * (len(d['rows']) + 1 + self.groups) + (0 if d['rows'] else 90)
        if t == 'plan': return self.ph() * len(d['nodes']) + (84 if d.get('uses') else 0)
        if t == 'meter': return min(700 - len(self.inputs) * 90, 340 * len(d['items']))
        if t == 'bars': return min(104, 700 / len(d['items'])) * len(d['items'])
        if t == 'app': return 112 + 80 * len(d['fields']) + (96 if d.get('button') else 0)
        if t == 'log': return 48 + clamp((W - 48) / max(map(len, d['lines'])) / MONO_W, 30, 38) * 1.5 * len(d['lines'])
        return 122 + 64 * len(_M.wrap(d['text'], 50, W, True)) + (48 * len(_M.wrap(d['detail'], 36, W)) + 14 if d.get('detail') else 0)

# ------------------------------------------------------------------ the film
CTOP, CBOT = 146, 972; LEAD = 1.55; NOTE = 38; SLIT = 130     # SLIT: the output field while it has nothing to show
class Beat: pass

def make(story, style, size):
    if size[0] < size[1]: raise ValueError('build_from_blank is 16:9 only')
    return Film(story, style, size)

class Film:
    def __init__(self, story, style, size):
        self.W, self.H = size; self.s = style; self.P = palette(style); self.total = story['total']; self.B = []; files, order = {}, []; cur = None; res = None; err = None; view = 'code'
        for i, b in enumerate(story['beats']):
            q = Beat(); k = b.get('kind'); w = f"beat {i} ({k}, {b.get('on', '')[:30]!r})"; bad = lambda m, w=w: ValueError(f'{w}: {m}')
            if k not in KINDS: raise bad('unknown kind; use ' + ', '.join(KINDS))
            q.k, q.t0, q.t1 = k, b['t0'], b['t1']; q.D = max(.3, q.t1 - q.t0); q.prevfile = cur; q.b = b
            f = b.get('file') or cur or 'untitled'; q.newfile = f != cur
            if len(f) > 28: raise bad('file name over 28 characters')
            if f not in files: files[f] = dict(lines=[], lang=b.get('lang', 'sql'), side=b.get('side') or ('right' if len(order) % 2 == 0 else 'left'), idx=len(order), label=f); order.append(f)
            F = files[f]; cur = f; old = list(F['lines']); lo = F['lang']; F['lang'] = b.get('lang', lo); F['side'] = b.get('side', F['side']); perm = None; q.label0 = F['label']; F['label'] = q.label = b.get('rename', F['label'])
            if F['lang'] not in KW: raise bad('lang must be one of ' + ', '.join(KW))
            def num(v, lo=1, hi=None, bad=bad):
                try: v = int(v)
                except (TypeError, ValueError): raise bad(f'line number expected, not {v!r}')
                hi = len(old) if hi is None else hi
                if not lo <= v <= hi: raise bad(f'line {v} does not exist (the file has {len(old)} lines)')
                return v
            new = list(old)
            if k == 'type':
                if not b.get('code'): raise bad('needs code')
                new += self.lines(b['code'], bad)
            elif k == 'insert':
                if not b.get('code'): raise bad('needs code')
                a = num(b.get('after', len(old)), 0); new[a:a] = self.lines(b['code'], bad)
            elif k in ('edit', 'fix'):
                if b.get('code') is not None: new = self.lines(b['code'], bad)
                elif b.get('lines'):
                    for n, s in b['lines'].items(): new[num(n) - 1] = self.lines([s], bad)[0]
                elif k == 'edit': raise bad('needs lines or code')
                elif not b.get('result'): raise bad('needs lines, code or result')
            elif k == 'delete': gone = {num(n) - 1 for n in (b.get('lines') or [None])}; new = [l for j, l in enumerate(old) if j not in gone]
            elif k == 'move':
                a, z = num(b.get('line')) - 1, num(b.get('to')) - 1; ids = list(range(len(old))); ids.insert(z, ids.pop(a)); new = [old[j] for j in ids]; perm = [(j, n) for n, j in enumerate(ids)]; q.lift = a
            if any(len(l) > 56 for l in new): raise bad('a code line is over 56 characters: ' + max(new, key=len))
            q.ch = Change(old, new, lo, F['lang'], perm); q.lang = F['lang']; F['lines'] = new; q.lines = new; q.file = f; q.fi = F['idx']; changed = q.ch.kind != 'same'
            if b.get('view') not in (None, 'code', 'both', 'output'): raise bad('view must be code, both or output')
            q.res0 = res
            if q.newfile: res = None; err = None
            r = b.get('result')
            if k in ('run', 'output') and not r: raise bad('needs result')
            if k == 'error':
                if not b.get('text'): raise bad('needs text')
                r = dict(type='message', tone='error', text=b['text'], detail=b.get('detail'), inputs=b.get('inputs'), real=b.get('real', False)); err = (num(b.get('line')) - 1, b.get('token')); self.col(new, err[0], err[1], bad)
            elif r or (changed and err and k != 'move'): err = None
            if r: res = Result(r, w)
            elif changed and res and res.err: res = None
            q.res, q.err, q.fresh = res, err, bool(r); q.stale = bool(res) and not r and (changed or (i and self.B[-1].stale and not q.newfile))
            # notes: one line after another opens
            N = b.get('notes') or ([dict(line=b.get('line'), to=b.get('to') if k == 'explain' else None, text=b.get('note'), token=b.get('token') if k == 'focus' else None)] if k in ('focus', 'explain') else [])
            q.notes = []
            for j, z in enumerate(N):
                if not z.get('text'): raise bad('a note needs text')
                if len(z['text']) > 60: raise bad('note over 60 characters: ' + z['text'])
                a = num(z.get('line'), hi=len(new)) - 1; e = num(z.get('to') or a + 1, hi=len(new)) - 1
                if k == 'focus': self.col(new, a, z.get('token') or '', bad)
                q.notes.append((q.t0 + q.D * j / len(N), q.t0 + q.D * (j + 1) / len(N), a, max(a, e), z['text'], z.get('token')))
            q.links = []
            for l in (b.get('links') or [])[:3]: ln = num(l.get('line'), hi=len(new)) - 1; q.links.append((ln, *self.col(new, ln, l.get('token'), bad), l.get('to', 'all')))
            q.view = b.get('view') or {'run': 'both', 'output': 'output', 'error': 'both', 'fix': 'both', 'focus': 'code', 'explain': 'code'}.get(k, 'code'); q.side = F['side']; q.wall = k == 'wall'
            q.files = [(n, files[n]['label'], list(files[n]['lines']), files[n]['lang']) for n in order]; q.arrows = [(order.index(a), order.index(z)) for a, z in b.get('arrows') or [] if a in order and z in order]
            self.time(q, changed); self.layout(q, bad); self.B.append(q)
            if q.links and q.res:      # every link must exist
                T = q.res.elements(0, max(q.res.need, 900), self.P, self.P['ink'])[1]
                for l in q.links:
                    if l[3] not in T: raise bad(f'link target {l[3]!r} not found; there are: ' + ', '.join(T))
    @staticmethod
    def lines(c, bad):
        c = c.split('\n') if isinstance(c, str) else list(c); c = [str(x).rstrip().replace('\t', '    ') for x in c]
        if max(map(len, c), default=0) > 56: raise bad('a code line is over 56 characters: ' + max(c, key=len))
        return c
    @staticmethod
    def col(L, row, tok, bad):
        if not tok: s = L[row]; a = len(s) - len(s.lstrip()); return a, max(1, len(s) - a)
        a = L[row].find(tok)
        if a < 0: raise bad(f'{tok!r} is not in line {row + 1}: {L[row]!r}')
        return a, len(tok)
    def time(self, q, changed):
        """Moments inside the beat: struck out, slide, typing, output."""
        q.d = min(.8, q.D * .6); t = q.t0 + (min(.6, q.D * .3) if q.newfile else 0); c = q.ch; q.tg = t; q.tm = t + (min(.35, q.D * .12) if c.gone else 0); q.dm = min(.75, q.D * .3); q.ty = q.tm + (q.dm * .8 if c.gone or c.travel or c.rows else .15); q.rows_t = {}
        n = len(c.new); q.te = q.ty if changed else q.t0
        if n:
            room = max(.3, min(q.t1 - q.ty - min(1.3, q.D * .3) - (min(1.2, q.D * .25) if q.fresh else 0), n * 1.7)); step = room / n
            for j, (r, P) in enumerate(c.new): L = sum(len(p[2]) for p in P); q.rows_t[r] = (q.ty + j * step, max(.12, min(step * .92, L / 26))); q.te = max(q.te, sum(q.rows_t[r]))
        elif changed: q.te = q.tm + q.dm
        q.to = (q.te + .15 if changed else q.t0 + min(.55, q.D * .25)) if q.fresh else q.t0; q.to = min(q.to, q.t1 - min(.9, q.D * .5)); q.dl = min(.8, q.D * .28); q.tl = q.to + min(.5, q.D * .1) if q.fresh else q.te + .1
    def layout(self, q, bad):
        W = self.W; m = max([len(l) for l in q.lines] + [14]); gut = 3.2; needc = 150 + (m + gut) * MONO_W * 30
        if q.res:
            want = {'code': .36, 'both': .47, 'output': .6}[q.view] * W; hi = W - needc
            if q.res.need > hi:
                if q.fresh: raise bad(f'a {m}-character code line and this output ({int(q.res.need)} px) do not fit side by side: shorten one')
                q.ow = SLIT
            else: q.ow = clamp(want, q.res.need, hi)
        else: q.ow = SLIT
        q.cw = W - q.ow; dh = max([self.noteh(n, q.cw) for n in q.notes], default=0); cap = 84 if q.ow == SLIT else 58; n = max(len(q.lines), 1)
        q.size = clamp(min((q.cw - 150) / ((m + gut) * MONO_W), (CBOT - CTOP - dh) / (n * LEAD)), 30, cap); q.foc = q.notes[0][2] if q.notes else q.links[0][0] if q.links else q.err[0] if q.err else (q.ch.touched or [len(q.lines) - 1])[-1]
    def noteh(self, n, cw): return (104 if n[5] else 26) + 50 * len(_M.wrap(n[4], NOTE, cw - 320)) + 30

    # ---- drawing
    def at(self, t):
        lo = 0
        for i, q in enumerate(self.B):
            if t >= q.t0: lo = i
        return lo
    def draw(self, g, t):
        t = clamp(t, 0, self.total); i = self.at(t); q = self.B[i]; p = self.B[i - 1] if i else q; P = self.P; k = seg(t, q.t0, q.d, inout) if i else 1.0
        wall = lerp(float(p.wall), float(q.wall), k); g.clear(P['code']); g.c.set_font_options(_FO)
        if wall < .999:
            # seam: the output keeps its side until it is closed
            side = q.side
            if p.side != q.side and k < 1: ow = p.ow * (1 - k * 2) if k < .5 else q.ow * (k * 2 - 1); side = p.side if k < .5 else q.side
            else: ow = lerp(p.ow, q.ow, k)
            cx = 0 if side == 'right' else ow; cw = self.W - ow
            g.push(); g.c.rectangle(cx, 0, cw, self.H); g.c.clip()
            if q.newfile and i and k < 1 and not p.wall: self.code(g, p, p, t, 1.0, cx, cw, -k * self.H, i - 1); geo = self.code(g, q, q, t, 1.0, cx, cw, (1 - k) * self.H, i)
            else: geo = self.code(g, q, p if i and not p.wall else q, t, k, cx, cw, 0, i)
            g.pop()
            if ow > 2: self.output(g, q, t, side, ow, geo, k, p)
        if wall > .001: self.wall(g, q if q.wall else p, t, wall, k)
    def rowy(self, q, r, y0, lead, gaps): return y0 + (r + .5) * lead + sum(h for a, h in gaps if r > a)
    def code(self, g, q, p, t, k, cx, cw, oy, i):
        P = self.P; c = q.ch; same = p is not q and p.file == q.file; S = lerp(p.size, q.size, k) if same else q.size; lead = S * LEAD; cu = S * MONO_W
        gaps = []; notes = []
        for n in q.notes:
            a = min(.45, (n[1] - n[0]) * .3); v = seg(t, n[0] + (.1 if n is q.notes[0] else 0), a, inout) * (1 - (seg(t, n[1] - a, a, inout) if n is not q.notes[-1] else 0)); h = self.noteh(n, q.cw)
            if v > 0: gaps.append((n[3], h * v)); notes.append((n, v, h))
        if same and p.notes: n = p.notes[-1]; v = 1 - k; h = self.noteh(n, p.cw); (gaps.append((min(n[3], len(q.lines)), h * v)), notes.append((n, v, h))) if v > 0 and c.kind == 'same' else None
        n0, n1 = len(c.A), len(q.lines); mp = seg(t, q.tm, q.dm, inout); rows = lerp(max(n0, 1), max(n1, 1), mp) if n0 else max(n1, 1); block = rows * lead + sum(h for _, h in gaps)
        mid = (CTOP + CBOT) / 2 + 8; y0 = mid - block / 2
        if block > CBOT - CTOP:      # long file: keep the active line in view
            f = lerp(min(p.foc, n0), q.foc, k) if same else q.foc
            y0 = clamp(mid - (f + .5) * lead, CBOT - block, CTOP)
        y0 += oy; X = cx + 72 + 3.2 * cu; ys = lambda r: self.rowy(q, r, y0, lead, gaps); syn = P['syn']; vis = lambda y: CTOP - lead < y - oy + lead and y - oy < CBOT + lead * .2; base = S * .35
        geo = dict(ys=ys, X=X, cu=cu, S=S, cx=cx, cw=cw, lead=lead); edge = lambda y: clamp((y - oy - CTOP + lead * .55) / (lead * .5)) * clamp((CBOT + lead * .35 - y + oy) / (lead * .5)) if block > CBOT - CTOP + 1 else 1.0
        g.rect(cx, oy, X - .45 * cu - cx, self.H, P['band'], a=.75)
        # name of the file
        lab = q.label0 if t < q.tm else q.label; g.text(lab[:max(0, math.ceil(len(lab) * clamp((t - q.tm) / .5)))] if q.label != q.label0 and t >= q.tm else lab, X, 96 + oy, 36, syn['com'], bold=True)
        if not n0 and not n1: self.caret(g, X, ys(0), S, t); return geo
        # bands on what changed, then on what is explained
        done = clamp((t - q.tm) / .4)
        for r in c.touched if len(c.touched) <= max(2, n1 * .5) else (): g.rect(cx, ys(r) - lead / 2, cw, lead, P['band'], a=clamp((t - q.rows_t.get(r, (q.tm, 0))[0]) / .25))
        dim = 1.0; lit = set()
        if notes:
            n, v, h = notes[0] if len(notes) == 1 else max(notes, key=lambda z: z[1]); dim = 1 - .62 * v; lit = set(range(n[2], n[3] + 1))
            for r in lit: g.rect(cx, ys(r) - lead / 2, cw, lead, P['band'], a=v)
        elif q.err and q.k == 'error': dim = 1 - .45 * k; lit = {q.err[0]}
        al = lambda r: (1.0 if round(r) in lit else dim) * edge(ys(r))
        def put(s, x, r, kls, a=1.0, bold=None): g.text(s, x, ys(r) + base, S, kls if isinstance(kls, tuple) else syn[kls], kls in ('kw', 'par') if bold is None else bold, True, a=a * al(r))
        scan = q.k == 'run' and q.t0 <= t < q.to + .25
        if scan: z = clamp((t - q.t0) / max(.2, q.to - q.t0)) * n1; g.rect(cx, ys(0) - lead / 2, cw, z * lead, P['band'], a=.8 * (1 - clamp((t - q.to) / .25))); g.rect(cx, ys(0) - lead / 2 + z * lead - 3, cw, 6, P['wire'], a=1 - clamp((t - q.to) / .25))
        for r in range(max(n0, n1) if t < q.tm + q.dm else n1):
            if vis(ys(r)): put(str(r + 1), X - 1.2 * cu - (len(str(r + 1))) * cu, r, P['num'], a=1.0 if r < min(n0, n1) and r not in q.rows_t else (max(clamp((t - q.rows_t[r][0]) / .2) if r in q.rows_t else done, float(r < n0 or (t >= q.tm + q.dm and any(b[0] == r for _, b in c.travel))))) if r < n1 else 1 - mp, bold=False)
        car = None
        if t >= q.te and c.kind != 'move' or c.kind == 'same':
            for r, T in enumerate(c.TB):
                if vis(ys(r)):
                    for col, s, kl in runs(T): put(s, X + col * cu, r, kl)
            r = q.foc if c.kind != 'same' else n1 - 1; car = (r, len(q.lines[r])) if q.lines and not notes and q.k not in ('run', 'error', 'output') else None
        else:
            up = c.kind == 'move'
            for a, b in c.rows:
                r = lerp(a, b, mp); L = math.sin(math.pi * mp) if up and a == q.lift else 0
                if L: g.shadow(X - 20, ys(r) - lead * .5, len(c.A[a]) * cu + 40, lead, 12, a=.2 * L); g.rect(X - 20, ys(r) - lead * .5, len(c.A[a]) * cu + 40, lead, P['draw'], r=12, a=min(1, L * 3))
                if vis(ys(r)):
                    for col, s, kl in runs(c.TA[a] if mp < .5 else c.TB[b]): put(s, X + col * cu + L * cu * 1.5, r, kl)
            if up and 0 < mp < 1:      # lifted line on top
                a, b = next(z for z in c.rows if z[0] == q.lift); r = lerp(a, b, mp); L = math.sin(math.pi * mp); g.rect(X - 20, ys(r) - lead * .5, len(c.A[a]) * cu + 40, lead, P['draw'], r=12, a=min(1, L * 3))
                for col, s, kl in runs(c.TA[a]): put(s, X + col * cu + L * cu * 1.5, r, kl)
            if c.new and not n0: car = (0, 0)
            sp = clamp((t - q.tg) / .3); go = 1 - clamp((t - q.tm) / .25); G = {}
            for r, col, s, kl in c.gone:
                put(s, X + col * cu, r, kl, a=go); z = G.setdefault(r, [col, col]); z[0] = min(z[0], col); z[1] = max(z[1], col + len(s))
                g.line([(X + col * cu, ys(r)), (X + (col + len(s)) * cu, ys(r))], P['warn'], 4, p=sp, a=go)
            for j, (a, b) in enumerate(c.travel):
                m = seg(t, q.tm + .12 * (j % 7) / 7 * q.dm, q.dm * .88, inout) if a[:2] != b[:2] else mp; r = lerp(a[0], b[0], m); put(b[2] if m > .5 else a[2], X + lerp(a[1], b[1], m) * cu, r, mix(syn[a[3]], syn[b[3]], m), bold=(b if m > .5 else a)[3] in ('kw', 'par'))
            for r, T in c.new:
                ts, d = q.rows_t[r]; L = sum(len(z[2]) for z in T); left = L * clamp((t - ts) / d)
                for _, col, s, kl in T:
                    n = min(len(s), math.ceil(left - 1e-9))
                    if n <= 0: break
                    put(s[:n], X + col * cu, r, kl); left -= len(s); car = (r, col + n)
        if q.err and same or q.err: self.squiggle(g, q, t, geo)
        for n, v, h in notes: self.note(g, q, n, v, h, geo, t)
        if car: self.caret(g, X + car[1] * cu + 3, ys(car[0]), S, t, t < q.te and car[1])
        return geo
    def caret(self, g, x, y, S, t, solid=False):
        if solid or t % 1.06 < .6: g.rect(x, y - S * .58, max(5, S * .13), S * 1.16, self.P['wire'], r=2)
    def squiggle(self, g, q, t, geo):
        r, tok = q.err; a, n = self.col(q.lines, r, tok, ValueError); x0 = geo['X'] + a * geo['cu']; w = n * geo['cu']; y = geo['ys'](r) + geo['S'] * .56; p = seg(t, q.t0 + .1, .5) if q.k == 'error' else 1
        N = max(6, int(w / 8)); g.line([(x0 + w * j / N, y + (4 if j % 2 else -3)) for j in range(N + 1)], self.P['warn'], 5, p=p)
    def note(self, g, q, n, v, h, geo, t):
        """The drawer that opens under a line; with a token, the token itself drops in, enlarged."""
        P = self.P; _, _, a, b, s, tok = n; y = geo['ys'](b) + geo['lead'] / 2; H = h * v; cx, cw = geo['cx'], geo['cw']
        g.push(); g.c.rectangle(cx, y, cw, max(H, .1)); g.c.clip(); g.rect(cx, y, cw, H + 1, P['draw']); x = geo['X']; yy = y + 26; ink = P['ink']; e = clamp(v * 1.6 - .6)
        if tok: yy += 84
        g.para(s, x, yy, cw - 320, NOTE, ink, max_lines=3, a=e); g.pop()
        L = q.lines[b]; col, ln = self.col(q.lines, a, tok, ValueError) if tok else (len(L) - len(L.lstrip()), 2); tx = geo['X'] + (col + min(ln, 2) / 2) * geo['cu']
        g.poly([(tx - 16, y + 1), (tx + 16, y + 1), (tx, y - 15 * v)], P['draw'])
        if a != b: x0 = geo['X'] - .7 * geo['cu']; g.line([(x0, geo['ys'](a) - geo['lead'] * .36), (x0, geo['ys'](b) + geo['lead'] * .36)], P['wire'], 6, p=v)
        if tok:
            u = v; sz = lerp(geo['S'], min(76, (cw - 320) / (len(tok) * MONO_W)), u); X0 = geo['X'] + col * geo['cu']; Y0 = geo['ys'](a) + geo['S'] * .35; kl = next((z[2] for z in tokens(q.lines[a], q.lang) if z[0] >= col), 'id')
            if u > .02: g.text(tok, lerp(X0, x, u), lerp(Y0, y + 90, u), sz, P['syn'][kl], True, True)
    # ---- output
    def output(self, g, q, t, side, ow, geo, k, p):
        P = self.P; x = self.W - ow if side == 'right' else 0; po = seg(t, q.to, .5, inout) if q.fresh else 1.0; R1 = q.res; R0 = q.res0 if not q.newfile else None
        if not q.res: R1 = R0 = q.res0; po = 1.0
        e0, e1 = float(bool(R0 and R0.err)), float(bool(R1 and R1.err)); er = lerp(e0, e1, po) if q.fresh else e1; F = mix(P['out'], P['err'], er)
        shake = 14 * math.sin(38 * (t - q.to)) * (1 - clamp((t - q.to) / .4)) if q.k == 'error' and t >= q.to else 0
        g.rect(x if side == 'right' else -80, -80, ow + 80, self.H + 160, F, r=0); g.rect(x - 5 if side == 'right' else ow - 5, 0, 10, self.H, mix(F, '#000000', .28))
        g.push(); g.c.rectangle(x, 0, ow, self.H); g.c.clip(); g.move(shake, 0); deep = self.s['deep']; on = ink_on(F, deep)
        if q.ow == SLIT and (p.ow == SLIT or k >= 1) or not (R1 or R0): g.pop(); return self.knob(g, q, t, x if side == 'right' else ow, F, ow)
        w = max(ow, (R1 or R0).need); x_ = x if side == 'right' else ow - w; A = B = {}; T = {}
        if R0 and po < 1 or (R0 and R0 is R1): A, _ = R0.elements(x_ if R0 is R1 else (x if side == 'right' else ow - max(ow, R0.need)), max(ow, R0.need), P, ink_on(P['err'] if R0.err else P['out'], deep), True)
        if R1: B, T = R1.elements(x_, w, P, ink_on(P['err'] if R1.err else P['out'], deep), True)
        dimv = (1 - .5 * (clamp((t - q.t0) / .4) if not p.stale else 1)) if q.stale and not q.links else 1.0
        if R0 is R1: A = {}; first = True
        same = R0 is R1 or not q.fresh; dm = dimv; dimv = 1.0
        if dm < 1: g.group()
        for key, e in A.items():
            if key not in B: self.el(g, e, 1 - clamp((t - q.to) / .3), 1, dimv, t, q, F)
        items = list(B.items()); n = max([e['ord'] for _, e in items] + [1]); st = min(.07, max(.0, (q.t1 - q.to - .9)) / n)
        for top in (0, 1):
            for key, e in items:
                if e.get('top', 0) != top: continue
                if same: self.el(g, e, 1, 1, dimv, t, q if q.fresh else None, F)
                elif key in A and e['k'] == A[key]['k']:
                    a = A[key]; m = seg(t, q.to + st * e['ord'] * .5, .55, inout); z = dict(e, **{f: lerp(a[f], e[f], m) for f in ('x', 'y', 'w', 'h', 'size') if f in e and f in a})
                    if key[0] in ('inv', 'inb') and a['y'] > e['y'] + 9: z['x'] += 190 * math.sin(math.pi * m)      # two values that swap pass each other
                    if e['k'] == 'text' and a['s'] != e['s']: self.el(g, dict(z, s=a['s'], col=a['col'], align=a.get('align', 'l')), 1 - clamp(m * 2), 1, 1, t, q, F); self.el(g, z, clamp(m * 2 - 1), 1, 1, t, q, F)
                    else:
                        for f in ('fill', 'col'):
                            if f in e and f in a: z[f] = mix(a[f], e[f], m)
                        self.el(g, z, 1, 1, 1, t, q, F)
                else: m = seg(t, q.to + (min(.26, q.D * .1) if A else 0) + st * e['ord'], .45); self.el(g, e, clamp(m * 1.4), m, 1, t, q, F)
        if dm < 1: g.ungroup(dm)
        for j, l in enumerate(q.links):      # what the change touched
            if l[3] in T:
                v = seg(t, q.tl + q.dl * .95 + j * .2, .35)
                if v > 0: a = T[l[3]]; gr = 5 + (1 - v) * 16; g.rect(a[0] - gr, a[1] - gr, a[2] + 2 * gr, a[3] + 2 * gr, None, self.wire_on(F), 7, 14, v)
        g.pop()
        for j, l in enumerate(q.links):
            if l[3] in T: self.link(g, q, t, j, l, T[l[3]], geo, side, x if side == 'right' else ow, F)
        self.knob(g, q, t, x if side == 'right' else ow, F, ow)
    def wire_on(self, F): return max((self.P['pop'], hx('#FFFFFF'), hx(self.s['deep'])), key=lambda c: min(contrast(c, F), 3) + (.01 if c == self.P['pop'] else 0))
    def el(self, g, e, a, m, dim, t, q, F):
        if a <= 0: return
        a *= dim; k = e['k']; P = self.P
        if k == 'rect':
            w = e['w'] * (m if e.get('grow') else 1); g.rect(e['x'], e['y'] + (1 - m) * 14, w, e['h'], e['fill'], r=e.get('r', 0), a=a)
        elif k == 'text': g.text(e['s'], e['x'], e['y'] + (1 - m) * 14, e['size'], e['col'], e.get('bold', False), e.get('mono', False), e.get('align', 'l'), a)
        elif k == 'line': g.line([(e['x'], e['y']), (e['x'], e['y'] + e['h']), (e['x'] + e['w'], e['y'] + e['h'])], ink_on(F, self.s['deep']), 5, p=m, a=a)
        elif k == 'icon': g.icon(e['name'], e['x'], e['y'], e['w'], e['col'], m, a)
        elif k == 'meter':
            z = e['q']; n = len(q.res.d['items']) if q and q.res.t == 'meter' else 1; ts = q.to + .5 + e['idx'] * (q.t1 - q.to) / n if q else -9; u = seg(t, ts + .35, min(1.4, (q.t1 - q.to) / n * .6) if q else 1, inout) if q and q.fresh else 1.0; self.meter(g, z, e, u, a)
    def meter(self, g, z, e, u, a):
        x, y, w, h, on = e['x'], e['y'], e['w'], e['h'], e['col']; f, to = z['from'], z['to']; unit = ' ' + z['unit'] if z.get('unit') else ''; v = lerp(f, to, u); s = Result.after(z) if u >= 1 else (f'{int(round(v)):,}' if max(f, to) >= 10 else f'{v:.1f}') + unit
        g.text(s, x, y + 78, 84, on, True, a=a); y += 108; h = max(40, h - 108)
        if z.get('unit') or f > 400 or f != int(f) or to != int(to) or to > f:
            mx = max(f, to); g.rect(x, y, w * f / mx, min(56, h), mix(on, self.P['out'], .72), r=10, a=a); g.rect(x, y, max(10, w * v / mx), min(56, h), self.P['card'], r=10, a=a); return
        n = int(f); c = 1      # one dot per unit; the surplus runs into the survivors
        while (w / c) * math.ceil(n / c) > h: c += 1
        d = min(w / c, 46); W = d * c
        for i in range(n):
            px, py = x + d * (i % c + .5), y + d * (i // c + .5)
            if i >= to and to > 0:
                j = i % int(to); tx, ty = x + d * (j % c + .5), y + d * (j // c + .5); m = inout(clamp(u * 1.5 - .5 * (i / n)))
                if m >= 1: continue
                px, py = lerp(px, tx, m), lerp(py, ty, m)
            elif i >= to: px, py = px, py
            r = d * .34
            if i < to: r = lerp(r, max(r, min(34, h * .4)), u) if to == 1 else r; px += (r - d * .34) if to == 1 else 0; py += (r - d * .34) if to == 1 else 0
            g.circle(px, py, r, self.P['card'], a=a * (1 if to or u < 1 else 0))
    def link(self, g, q, t, j, l, T, geo, side, sx, F):
        """From the token, under its line to the seam, along the seam, then level with the target: no text is crossed."""
        r, col, n, to = l; p = seg(t, q.tl + j * .2, q.dl, inout)
        if p <= 0: return
        cu, y = geo['cu'], clamp(geo['ys'](r) + geo['S'] * .58, CTOP, CBOT); x0, x1 = geo['X'] + col * cu, geo['X'] + (col + n) * cu; R = side == 'right'; lane = sx + (30 + 16 * j) * (1 if R else -1)
        if to.startswith('col:'): e = [(lane, T[1] - 26 - 10 * j), (T[0] + T[2] / 2, T[1] - 26 - 10 * j), (T[0] + T[2] / 2, T[1] - 6)]
        elif to.startswith('cell:'): e = [(lane, T[1] + T[3] + 5), (T[0] + T[2] / 2, T[1] + T[3] + 5)]      # between two rows
        else: ty = T[1] + (T[3] / 2 if T[3] < 200 else 40); e = [(lane, ty), (T[0] - 6 if R else T[0] + T[2] + 6, ty)]
        pts = ([(x0, y), (x1, y)] if R else [(x1, y), (x0, y)]) + [(lane, y)] + e; full = core.along(pts, p); c0, c1 = self.P['wire'], self.wire_on(F)
        for clip, c in (((geo['cx'], geo['cw']), c0), ((sx, 1920) if R else (0, sx), c1)): g.push(); g.c.rectangle(clip[0], 0, clip[1], self.H); g.c.clip(); g.line(full, c, 7); (p < 1) and g.circle(*full[-1], 15, c); g.pop()
    def knob(self, g, q, t, x, F, ow):
        a = clamp(ow / SLIT); y = 905; c = ink_on(F, self.s['deep']); run = q.k == 'run' and t < q.to + .3; g.circle(x, y, 38 * a, self.P['card']); g.circle(x, y, 38 * a, None, mix(F, '#000000', .28), 5)
        ic = self.P['cink']
        if run: v = clamp((t - q.t0) / max(.2, q.to - q.t0)); g.arc(x, y, 26, -math.pi / 2, -math.pi / 2 + 2 * math.pi * v, self.P['good'], 8)
        if q.res and q.res.bad and t >= q.to: g.icon('cross', x, y, 34 * a, self.P['cwarn'])
        elif q.stale and not q.links: [g.circle(x + d, y, 5 * a, ic) for d in (-14, 0, 14)]
        elif not run and q.k != 'run' and (q.fresh and t >= q.to or q.links and q.res and t > q.tl) or (q.k == 'run' and not run): g.icon('tick', x, y, 36 * a, self.P['good'])
        else: g.poly([(x - 9 * a, y - 14 * a), (x + 15 * a, y), (x - 9 * a, y + 14 * a)], ic)
    # ---- all files
    def wall(self, g, q, t, v, k):
        P = self.P; F = q.files; n = len(F); C = min(n, 1 if n == 1 else 2 if n <= 4 else 3 if n <= 9 else 4 if n <= 16 else 6); Rn = math.ceil(n / C); sw, sh = (self.W - 160) / C, (900 - 60) / Rn; f = P['out']; on = ink_on(f, self.s['deep'])
        g.rect(0, 0, self.W, self.H, f, a=clamp(v * 2.5)); S = []
        for i in range(n): w, h = sw - 60, sh - 110; S.append((80 + (i % C) * sw + 30, 70 + (i // C) * sh + 74, w, h))
        for i, (name, lab, L, lang) in sorted(enumerate(F), key=lambda z: z[1][0] == q.file):
            x, y, w, h = S[i]; cur = name == q.file; u = v if cur else 1
            if cur: x, y, w, h = lerp(0, x, u), lerp(0, y, u), lerp(self.W, w, u), lerp(self.H, h, u)
            a = clamp(v * 2 - .2) if not cur else clamp(v * 3)
            size = 36
            while tw(lab, size, True) > S[i][2] and size > 34: size -= 1
            while tw(lab, size, True) > S[i][2] and len(lab) > 4: lab = lab[:-2].rstrip('…') + '…'
            g.text(lab, x, y - 22, size, on, True, a=clamp(v * 3 - 2)); g.rect(x, y, w, h, P['code'], r=18 * v, a=a); m = max([len(l) for l in L] + [20]); lh = min(h / (len(L) + 1.4), 44); cu = (w - 56) / m; cu = min(cu, 20)
            for r, l in enumerate(L):
                for col, s, kl in runs(tokens(l, lang)): g.rect(x + 28 + col * cu, y + lh * (r + .95), len(s) * cu, lh * .42, P['syn'][kl], r=lh * .2, a=a * clamp(v * 3 - 1.6 - .04 * r))
        c = self.wire_on(f)
        for j, (a, b) in enumerate(q.arrows):
            p = seg(t, q.t0 + q.d + .2 + j * .5, .6, inout) if q.wall else 1; A, B = S[a], S[b]
            if p <= 0 or a == b: continue
            if a // C == b // C: z = 1 if b > a else -1; y = A[1] + A[3] * .5; e = [(A[0] + (A[2] if z > 0 else 0), y), (B[0] + (0 if z > 0 else B[2]) - 14 * z, y)]; e = e if abs(a - b) == 1 else [(A[0] + A[2] / 2, A[1] + A[3]), (A[0] + A[2] / 2, A[1] + A[3] + 20), (B[0] + B[2] / 2, A[1] + A[3] + 20), (B[0] + B[2] / 2, B[1] + B[3] + 8)]
            else: xa, xb = A[0] + A[2] * .86, B[0] + B[2] * (.86 - .07 * (j % 3)); gx = B[0] + B[2] + 30; y1 = A[1] + A[3] + 18; y2 = B[1] - 92; e = [(xa, A[1] + A[3]), (xa, y1)] + ([(gx, y1), (gx, y2)] if abs(y1 - y2) > 4 else []) + [(xb, y2), (xb, B[1] - 12)]
            g.line(e, c, 8, p=p, a=v, head=24)
