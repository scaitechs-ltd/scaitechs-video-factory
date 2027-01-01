"""Wrapper: any v4 style, plus the kind 'figure' (a drawn figure of the article, uncovered from left to right)."""
import importlib, copy
import cairocffi as cairo, numpy as np
from variety.formats import v4_base as B
import re, math
from variety.core import clamp, out3, seg, lerp, inout, back, point_at
WORDS = [('warning', 'danger emergency risk stop wrong fault fail error problem late broken red lost trouble duplicate twice'), ('person', 'who person people owner user tester team she he director manager human somebody nobody asks yes sign supervisor technician planner'), ('clock', 'time minute hour late first when wait day night morning before after monday week month early'), ('db', 'data record table database rows load store total sum count copy migration'), ('screen', 'screen page tool system app browser dashboard view board report jira azure servicenow'), ('gear', 'automatic pipeline build run process engine code script program robot machine ai rule'), ('doc', 'document sheet list plan page strategy evidence requirement log text letter file report result workbook'), ('lock', 'access permission personal private secure security right rights closed'), ('search', 'find look check compare test sample question ask why what see cause'), ('tick', 'pass passed correct good ready go done right accept repaired'), ('cross', 'no not never without missing'), ('pump', 'pump asset equipment valve unit cooling'), ('phone', 'phone call radio alert message'), ('building', 'campus university site plant office company board'), ('calendar', 'date plan calendar year january december november schedule phase'), ('cloud', 'cloud service outside'), ('wrench', 'repair fix maintenance job change defect correct'), ('server', 'server platform environment')]
def icon_for(s, used=()):
    if re.search(r"\b(never|not|no|trap|wrong|nobody|cannot|can't|don't)\b", s.lower()): return next((i for i in ('warning', 'lens', 'person') if i not in used and i in {w for w, _ in WORDS}), 'warning')
    w = set(re.findall(r'[a-z]+', s.lower())); r = sorted(WORDS, key=lambda x: -len(w & set(x[1].split())) + (.5 if x[0] in used else 0)); return r[0][0] if w & set(r[0][1].split()) else [i for i, _ in WORDS if i not in used][len(s) % 8]
KINDS = {'figure': 'file, head', 'scene': 'clip, head'}
IT = {'General information, not professional advice': 'Informazioni generali, non una consulenza professionale', 'Invented examples.': 'Esempi inventati.', 'Example sites': 'Sedi di esempio', 'Map: Natural Earth': 'Mappa: Natural Earth'}
def italian(g):
    """the fixed words of the styles in Italian"""
    if getattr(g, 'it_', 0): return
    g.it_ = 1; f = lambda x: IT.get(x, 'Versione' + x[7:] if isinstance(x, str) and x.startswith('Version ') else x)
    g.tr_ = f
    for n in ('text', 'width'):
        o = getattr(g, n); setattr(g, n, (lambda o: lambda x, *a, **k: o(f(x), *a, **k))(o))

class Film:
    def __init__(s, story, st, size):
        s.W, s.H = size; q = copy.deepcopy(story); q['format'] = story['style']; s.fig = [b for b in story['beats'] if b['kind'] == 'figure']; m = importlib.import_module('variety.formats.' + story['style']); s.page = {}
        for b in q['beats']:
            if b['kind'] in ('figure', 'scene'):
                b.update(kind='title', head='\u00a0', sub=''); b.pop('file', 0); b.pop('photo', 0)
                if story['style'] == 'v4_map': b.update(places=[['London', -.1276, 51.5], ['Milan', 9.19, 45.46]], routes=[[0, 1]])
        s.inner = m.make(q, st, size); s.name = story['style']; s.beats = story['beats']; c = {}; s.seq = []
        for b in s.beats: c[b['kind']] = c.get(b['kind'], sum(map(ord, story['id'])) % 5) + 1; s.seq.append(c[b['kind']])
        s.it = story.get('lang') == 'it'; from variety import legal_source as L; e = 'Invented examples.'; s.voice_note = (IT[e] if s.it else e) + ' ' + L.voice(story.get('lang', 'en')) + '.'
        s.caps = story.get('captions', []); s.cap = {}; s.page = s.inner.PAGE; s.pic = {b['file']: cairo.ImageSurface.create_from_png(b['file']) for b in s.fig}
    def __getattr__(s, k): return getattr(s.__dict__['inner'], k)
    def draw(s, g, t):
        if s.it: italian(g)
        s.draw_(g, t); s.captions(g, t); tall = s.H > s.W
        if t >= s.beats[-1]['t0']: g.text(s.voice_note, s.W / 2, s.H - (36 if tall else 18), 30 if tall else 24, s.page['dim'], align='c')
    def draw_(s, g, t):
        B_ = s.beats; k = next((i for i, b in enumerate(B_) if b['t0'] <= t < b['t1']), len(B_) - 1); b = B_[k]; own = s.name != 'v4_big_words' and not b.get('photo')
        if b.get('mode') and b['kind'] in ('title', 'number'): return s.mixed(g, b, t - b['t0'], b['t1'] - b['t0'], s.seq[k])
        if own and b['kind'] == 'list' and (s.H > s.W or s.seq[k] % 5 != 4 or s.name in ('v4_archive', 'v4_city')): return s.lst(g, b, t - b['t0'], b['t1'] - b['t0'], s.seq[k] % (4 if s.name in ('v4_archive', 'v4_city') else 5))
        if own and b['kind'] == 'number' and (s.H > s.W or s.name == 'v4_city' or s.seq[k] % 3 != 2): return s.num(g, b, t - b['t0'], b['t1'] - b['t0'], s.seq[k] % 3 % 2)
        if own and b['kind'] == 'title': return s.ttl(g, b, t - b['t0'], b['t1'] - b['t0'], s.seq[k])
        if b['kind'] == 'scene': return s.scene(g, b, t - b['t0'], b['t1'] - b['t0'], s.seq[k])
        if b['kind'] != 'figure':
            pv = B_[k - 1] if k else None; same = pv is None or (s.name == 'v4_big_words' and pv['kind'] in ('title', 'number', 'list') and not pv.get('mode'))
            if same: return s.inner.draw(g, t)
            d = b['t1'] - b['t0']; turn = min(.75, d * .3); return s.inner.draw(g, b['t0'] + turn + (t - b['t0']) * (d - turn) / d)
        W, H, P = s.W, s.H, s.page; u = t - b['t0']; g.rect(0, 0, W, H, P['bg']); p = s.pic[b['file']]; iw, ih = p.get_width(), p.get_height(); tall = H > W
        top = 330 if tall else 190; bw, bh = W - 100, (H - 700 if tall else H - 290); k = min(bw / iw, bh / ih); w, h = iw * k, ih * k; x, y = (W - w) / 2, top + (bh - h) / 2; e = out3(clamp(u / min(2.6, (b['t1'] - b['t0']) * .6)))
        dd = max(.1, b['t1'] - b['t0'])
        if tall and iw > ih * 1.25: k = min(860 / ih, 2.3); w, h = iw * k, ih * k; q = clamp((u - .5) / max(.1, dd - 1.1)); q = q * q * (3 - 2 * q); x = 40 - q * max(0, w - W + 80); y = top + 60 + (bh - 120 - h) / 2
        else: q = 1 + .045 * clamp(u / dd); k *= q; w, h = iw * k, ih * k; x, y = (W - w) / 2, top + (bh - h) / 2
        if tall and iw > ih * 1.25:
            c = g.c; k0 = (W - 80) / iw; h0 = ih * k0; y0 = 330; c.save(); c.rectangle(40, y0, (W - 80) * e, h0); c.clip(); c.translate(40, y0); c.scale(k0, k0); c.set_source_surface(p, 0, 0); c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.restore()
            hb = 1520 - (y0 + h0 + 50); kk = min(hb / ih, 1500 / iw * 1.35); w, h = iw * kk, ih * kk; x = 40 - q * max(0, w - W + 80); y = y0 + h0 + 50; a = seg(u, .5, .7)
            if a > 0:
                c.save(); c.rectangle(40, y, W - 80, h); c.clip(); c.translate(x, y); c.scale(kk, kk); c.set_source_surface(p, 0, 0); c.get_source().set_filter(cairo.FILTER_BEST); c.paint_with_alpha(clamp(a)); c.restore()
                fx, fw = 40 - (x - 40) / w * (W - 80), (W - 80) / w * (W - 80); g.line([(fx, y0 + h0 + 14), (fx + fw, y0 + h0 + 14)], P['accent'], 8, a=clamp(a))
            e = 1; x = w = 0
        else:
            c = g.c; c.save(); c.rectangle(max(0, x), y, (min(W, x + w) - max(0, x)) * e if tall else w * e, h); c.clip(); c.translate(x, y); c.scale(k, k); c.set_source_surface(p, 0, 0); c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.restore()
        if 0 < e < 1: g.rect((max(0, x) + (min(W, x + w) - max(0, x)) * e if tall else x + w * e) - 3, y, 6, h, P['accent'])
        with B.face(g, P['head']): 
            size = 64 if tall else 60
            while g.width(b.get('head', ''), size, True) > W - 420 * (not tall) - 120: size -= 2
            g.text(b.get('head', ''), 60, 250 if tall else 118, size, P['ink'], True)
        B.logo(g, W - 60, 60 if not tall else 80, 46, P['dark'], 'r')
    # ---------- moving pictures of our own, in the colours and letters of the style ----------
    def page_(s, g, head, u):
        W, H, P = s.W, s.H, s.page; tall = H > W; g.rect(0, 0, W, H, P['bg']); B.logo(g, W - 60, 60 if not tall else 80, 46, P['dark'], 'r')
        for i in range(5): x = W * (.12 + .21 * i) + 30 * math.sin(u * .3 + i); y = H * (.95 if i % 2 else .02) + 20 * math.cos(u * .25 + i * 2); g.circle(x, y, 90 + 34 * i, None, P['accent'], 2, .16)
        with B.face(g, P['head']): h = g.para(head, 60, 150 if tall else 70, W - (120 if tall else 460), 84 if tall else 72, P['ink'], True, a=clamp(u * 3), max_lines=2, min_size=30)
        y = (150 if tall else 70) + h + 14; g.rect(60, y, 170 * out3(clamp(u / .8)), 7, P['accent']); return y + 40
    def lst(s, g, b, u, d, v):
        W, H, P = s.W, s.H, s.page; tall = H > W; top = s.page_(g, b['head'], u); I = b['items']; n = len(I); gap = min(.9, d * .6 / n); used = []; ic = []
        for x in I: q = icon_for(x, used); used.append(q); ic.append(q)
        bot = H - (330 if tall else 110); col = P['ink']; ac = P['accent']; soft = .13 if P['dark'] else .10
        with B.face(g, P['body']):
            for i, x in enumerate(I):
                p = out3(seg(u, .25 + i * gap, .7)); at = max(0, u - .25) / gap; live = i == (int(at) if at < n else int((u - .25 - n * gap) / 1.25) % n) 
                if p <= 0: continue
                if tall or v == 2:                                        # rows, one after the other, sliding in
                    h = (bot - top) / n; y = top + i * h; dx = (1 - p) * 260 * (1 if i % 2 else -1); g.rect(60 + dx, y + 10, W - 120, h - 24, ac if live else col, r=26, a=(.22 if live else soft) * p); g.icon(ic[i], 170 + dx, y + h / 2, min(120, h * .5), ac, p); g.para(x, 280 + dx, y + h / 2 - 44, W - 400, 58 if tall else 54, col, True, a=p, max_lines=2, min_size=26)
                elif v == 1:                                              # a road with a moving dot
                    X = [W * (.5 + i_) / n for i_ in range(n)]; Y = [lerp(top, bot, .42 + (.16 if i_ % 2 else -.10)) for i_ in range(n)]; pts = [(X[0] - 200, Y[0])]
                    for a_, c_ in zip(zip(X, Y), zip(X[1:], Y[1:])): pts += g.curve(a_, (a_[0] + 160, a_[1]), (c_[0] - 160, c_[1]), c_, 20)
                    if i == 0: g.line(pts, col, 6, a=.25); q = clamp(u / (.25 + n * gap)); g.line(pts, ac, 9, q); g.circle(*point_at(pts, q), 16, ac)
                    g.circle(X[i], Y[i], 104 * p, P['bg'], ac, 6); g.icon(ic[i], X[i], Y[i], 100, ac if live else col, p); g.para(x, X[i] - W / n * .44, Y[i] + 130, W / n * .88, 44, col, True, align='c', a=p, max_lines=3, min_size=26)
                elif v == 3:                                              # stairs
                    w = (W - 120) / n; hh = lerp(260, bot - top, (i + 1) / n) * p; g.rect(60 + i * w, bot - hh, w - 22, hh, ac if live else col, r=20, a=(.24 if live else soft)); g.icon(ic[i], 60 + i * w + w / 2 - 11, bot - hh + 90, 110, ac, p); g.para(x, 80 + i * w, bot - hh + 160, w - 62, 42, col, True, align='c', a=p, max_lines=3, min_size=24)
                else:                                                     # cards that turn up
                    w = (W - 120) / n; yy = top + (1 - p) * 160; h = (bot - top) * .92; g.rect(60 + i * w, yy, w - 26, h, col, r=28, a=soft); g.rect(60 + i * w, yy, w - 26, 12, ac, r=6, a=p); g.icon(ic[i], 47 + i * w + w / 2, yy + h * .36, 190, ac if live else col, p); g.para(x, 84 + i * w, yy + h * .64, w - 74, 48, col, True, align='c', a=p, max_lines=3, min_size=26)
    def num(s, g, b, u, d, v):
        W, H, P = s.W, s.H, s.page; tall = H > W; s.page_(g, '', u); p = out3(clamp(u / 1.3)); val = str(b['value']); m = re.fullmatch(r'([^\d]*)(\d[\d,]*)([^\d.:]*)', val)
        if m and int(m[2].replace(',', '')) >= 100000000: k = int(m[2].replace(',', '')); q = round(k * clamp(p * 1.6)); val = m[1] + (f'{q:,}' if ',' in m[2] else str(q)) + m[3]
        cx, cy = (W / 2, H * .40) if tall else (W * .30, H * .50); r = 350 if tall else 300; per = re.fullmatch(r'(\d+)%', str(b['value'])); f = min(1, int(per[1]) / 100) if per else 1
        if v == 0: g.circle(cx, cy, r, None, P['ink'], 26, .13); g.arc(cx, cy, r, -math.pi / 2, -math.pi / 2 + 2 * math.pi * f * p * .9999, P['accent'], 26); an = -math.pi / 2 + u * .9; g.circle(cx + r * math.cos(an), cy + r * math.sin(an), 24, P['bg'], P['accent'], 9)
        else:
            for i in range(12): a_ = i * math.pi / 6 + u * .35; g.line([(cx + (r - 20) * math.cos(a_), cy + (r - 20) * math.sin(a_)), (cx + (r + 34) * math.cos(a_), cy + (r + 34) * math.sin(a_))], P['accent'], 10, p, .8 if i / 12 <= p else .2)
        size = 300
        with B.face(g, P['head']):
            while g.width(str(b['value']), size, True) > r * 1.62: size -= 6
            g.text(val, cx, cy + size * .34, size, P['accent'], True, align='c')
        ic = icon_for(b['text']); X = 90 if tall else W * .54; w = W - 180 if tall else W * .42; y = H * .66 if tall else H * .52
        g.icon(ic, W / 2 if tall else X + 80, y - (30 if tall else 130), 150, P['ink'], seg(u, .5, .6))
        with B.face(g, P['body']): g.para(b['text'], X, y + 70 if tall else y - 10, w, 72 if tall else 66, P['ink'], True, align='c' if tall else 'l', a=clamp((u - .6) * 2), max_lines=3, min_size=34)
    def ttl(s, g, b, u, d, v):
        W, H, P = s.W, s.H, s.page; tall = H > W; head = b['head'].replace('*', ''); s.page_(g, '', u); a = icon_for(head); c = icon_for(b.get('sub', '') + ' x', (a,)); e = icon_for(b.get('sub', ''), (a, c))
        cx, cy, z = (W / 2, H * .27, 1.0) if tall else (W * .76, H * .52, 1.0)
        for i, (n_, rr, sz) in enumerate(((a, 0, 300), (c, 310, 130), (e, 310, 130))):
            an = u * .16 + i * math.pi * (1 if v % 2 else .9); x, y = cx + rr * z * math.cos(an), cy + rr * z * math.sin(an); q = seg(u, .1 + i * .3, .7)
            if i: g.line([(cx + 175 * math.cos(an), cy + 175 * math.sin(an)), (x - 75 * math.cos(an), y - 75 * math.sin(an))], P['accent'], 5, q, .7, [14, 12]); g.circle(x, y, 92 * q, P['bg'], P['accent'], 5)
            else: g.circle(cx, cy, (215 + 6 * math.sin(u * 1.4)) * q, P['accent'], a=.16)
            g.icon(n_, x, y, sz * (.62 if i else .8), P['ink'] if i else P['accent'], q)
        with B.face(g, P['head']): h = g.para(head, 60 if not tall else 80, H * (.50 if tall else .33), W * (.86 if tall else .52), 104, P['ink'], True, a=clamp(u * 2.5), max_lines=4, min_size=40)
        y = H * (.50 if tall else .33) + h + 20; g.rect(60 if not tall else 80, y, 200 * out3(clamp(u / 1)), 8, P['accent'])
        with B.face(g, P['body']): g.para(b.get('sub', ''), 60 if not tall else 80, y + 34, W * (.86 if tall else .5), 48, P['dim'], a=clamp((u - .5) * 2), max_lines=3, min_size=30)
    # ---------- moving clip over the whole picture, a few words on it ----------
    def frame(s, f, u):
        import cv2
        cap, fps, n, at = s.cap.get(f) or (None,) * 4
        if cap is None: cap = cv2.VideoCapture(f); fps = cap.get(5) or 25; n = int(cap.get(7)) or 1; at = -1; s.last = {}
        w = int(u * fps); w %= max(1, n - 1)
        if w != at:
            if not (at >= 0 and 0 < w - at < 12): cap.set(1, w); at = w - 1
            while at < w: ok, im = cap.read(); at += 1
            if ok: s.last[f] = im
        s.cap[f] = (cap, fps, n, at); return s.last.get(f)
    def paste(s, g, a, x, y):
        import cv2; b = cv2.cvtColor(a, cv2.COLOR_BGR2BGRA); ph, pw = a.shape[:2]; q = cairo.ImageSurface(cairo.FORMAT_RGB24, pw, ph, memoryview(b.reshape(-1)), pw * 4); c = g.c; c.save(); c.identity_matrix(); c.translate(x, y); c.set_source_surface(q, 0, 0); c.get_source().set_filter(cairo.FILTER_FAST); c.rectangle(0, 0, pw, ph); c.fill(); c.restore()
    def clip(s, g, f, u, box, grade=False, z0=1.05, fy=.5):
        import cv2; x, y, w, h = box; s.__dict__.setdefault('cap', {}); im = s.frame(f, u)
        if im is None: return
        pw, ph = max(2, int(w * g.pw / s.W)), max(2, int(h * g.ph / s.H)); ih, iw = im.shape[:2]; z = max(pw / iw, ph / ih) * z0; vw, vh = pw / z, ph / z; a = cv2.warpAffine(im, np.float32([[z, 0, -(iw - vw) / 2 * z], [0, z, -(ih - vh) * fy * z]]), (pw, ph), flags=cv2.INTER_LINEAR)
        if grade:
            if 'lut' not in s.__dict__: q = np.clip((np.arange(256) / 255 - .5) * 1.15 + .5, 0, 1)[:, None]; d, l = np.array([20, 11, 7]), np.array([232, 214, 201]); s.lut = np.clip((d + (l - d) * q) * .44, 0, 255).astype(np.uint8)[:, None, :]
            a = cv2.LUT(cv2.cvtColor(cv2.cvtColor(a, cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR), s.lut)
        s.paste(g, a, int(x * g.pw / s.W), int(y * g.ph / s.H))
    def mixed(s, g, b, u, d, v):
        W, H, P = s.W, s.H, s.page; tall = H > W; f, off = b['clip'], b.get('off', 0); e = out3(clamp(u / .8)); num = b['kind'] == 'number'; head = str(b['value'] if num else b['head']).replace('*', '').replace('\n', ' '); sub = b['text'] if num else b.get('sub', '')
        if b['mode'] == 'split':
            g.rect(0, 0, W, H, P['bg']); left = v % 2 == 0; box = (0, 0, W, H * .52 * e) if tall else ((W * .54, 0, W * .46, H) if left else (0, 0, W * .46, H)); s.clip(g, f, u + off, box, z0=1.02 + .04 * u / max(d, 1), fy=.10 if tall else .5)
            if not tall and e < 1: g.rect(W * .54 if left else W * .46 * e, 0, W * .46 * (1 - e), H, P['bg'])
            X, w, y, size = (80, W - 160, H * .555, 112) if tall else (96 if left else W * .52, W * .40, H * .30, 104); g.rect(X, y - 44, 170 * e, 10, P['accent']); col, dim = P['ink'], P['dim']; al = 'l'
        else:
            s.clip(g, f, u + off, (0, 0, W, H), True, 1.08 + .05 * u / max(d, 1)); g.rect(0, 0, W, H, P['accent'], a=.10); X, w = (80, W - 160) if tall else (W * .12, W * .76); size = (300 if tall else 330) if num else (128 if tall else 138); y = H * (.26 if num else .34) if tall else H * (.20 if num else .30); col, dim = '#FFFFFF', '#E3E9F2'; al = 'c'
            if False and num and re.fullmatch(r'[\d,]+', head): k = int(head.replace(',', '')); q = round(k * out3(clamp(u / 1.2))); head = f'{q:,}' if ',' in head else str(q)
        with B.face(g, P['head']):
            full = str(b['value'] if num else b['head']).replace('*', '').replace('\n', ' '); key = (b['t0'], w); Z = s.__dict__.setdefault('sizes', {})
            if key not in Z:
                while size > 48 and (max(g.width(l, size, True) for l in g.wrap(full, size, w, True, False)) > w or len(g.wrap(full, size, w, True, False)) > (4 if tall else 3)): size -= 4
                Z[key] = size
            size = Z[key]
            x = X + (w / 2 if al == 'c' else 0); h = g.para(head, X if al == 'l' else x - w / 2, y + (1 - e) * 40, w, size, (NUMCOL(P['accent']) if b['mode'] == 'tint' else P['accent']) if num else col, True, align=al, a=clamp(u * 3), lead=1.12, max_lines=4, min_size=40)
        if al == 'c' and not num: g.rect(W / 2 - 100 * e, y - 50, 200 * e, 10, P['accent'])
        with B.face(g, P['body']): g.para(sub, X, y + h + 26, w, 64 if num else 50, dim, num, align=al, a=clamp((u - .4) * 2.5), max_lines=3, min_size=30)
        if tall and b['mode'] == 'split': B.shade(g, 0, 0, W, 330, '#05080F', .92, 0)
        if not tall and b['mode'] == 'split' and v % 2 == 0: B.shade(g, W * .54, 0, W * .46, 240, '#05080F', .92, 0)
        B.logo(g, W - 60, 60 if not tall else 80, 46, b['mode'] == 'tint' or tall or (b['mode'] == 'split' and v % 2 == 0) or P['dark'], 'r')
    def scene(s, g, b, u, d, v):
        import cv2; W, H, P = s.W, s.H, s.page; tall = H > W; s.__dict__.setdefault('cap', {}); im = s.frame(b['clip'], u); g.rect(0, 0, W, H, '#0B1220')
        if im is not None:
            pw, ph = g.pw, g.ph; ih, iw = im.shape[:2]; z = max(pw / iw, ph / ih) * (1.04 + .05 * (u / max(d, 1) if v % 2 else 1 - u / max(d, 1))); vw, vh = pw / z, ph / z; fx = b.get('fx', .5); x0 = min(max(fx * iw - vw / 2, 0), iw - vw); y0 = (ih - vh) / 2
            s.paste(g, cv2.warpAffine(im, np.float32([[z, 0, -x0 * z], [0, z, -y0 * z]]), (pw, ph), flags=cv2.INTER_LINEAR), 0, 0)
        B.shade(g, 0, 0, W, 330 if tall else 240, '#05080F', .92, 0); B.shade(g, 0, H * (.40 if tall else .42), W, H * (.60 if tall else .58), '#05080F', 0, .86); e = out3(clamp(u / .7)); size = 128 if tall else 116; x = 70 if tall else 96; w = W - 2 * x if tall else W * .66
        with B.face(g, P['head']):
            while len(g.wrap(b['head'], size, w, True, False)) > 2: size -= 6
            n = len(g.wrap(b['head'], size, w, True, False)); y = H * (.68 if tall else .80) - n * size * 1.18 + (1 - e) * 60; g.rect(x, y - 34, 200 * e, 10, P['accent']); g.para(b['head'], x, y, w, size, '#FFFFFF', True, a=clamp(u * 3), lead=1.14, max_lines=3, min_size=40)
        B.logo(g, W - 60, 60 if not tall else 80, 46, True, 'r')
    def captions(s, g, t):
        c = next((c for c in s.caps if c[0] <= t < c[1]), None)
        if not c or t >= s.beats[-1]['t0']: return
        b = next((b for b in s.beats if b['t0'] <= t < b['t1']), s.beats[-1])
        if s.name == 'v4_big_words' and b['kind'] not in ('scene', 'figure') and not b.get('mode'): return      # the poster words are the caption
        W, H = s.W, s.H; size = 58
        while g.width(c[2], size, True) > W - 150: size -= 2
        w = g.width(c[2], size, True) + 60; y = H - 262; g.rect(W / 2 - w / 2, y - 66, w, 94, '#0B1220', r=22, a=.90); g.text(c[2], W / 2, y, size, '#FFFFFF', True, align='c')
def NUMCOL(c):
    r, g, b = (int(c[i:i + 2], 16) / 255 for i in (1, 3, 5)); return c if .3 * r + .59 * g + .11 * b > .5 else '#FFFFFF'
def make(story, st, size): return Film(story, st, size)
