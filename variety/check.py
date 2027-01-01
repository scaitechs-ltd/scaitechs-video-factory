#!/usr/bin/env python3
"""Gate before a film is shown to anyone. Exit code 1 on any failure.

  python3 -m variety.check --story variety/stories/x.json [--video out/x.mp4] [--remember] [--json]
  check.story_problems(path) -> list of plain sentences, empty = pass (used by variety/storyboard.py)

Story: the format accepts it, pace, gaps between beats, wording, size and length of every text drawn.
Picture: time without visible change, and likeness to every earlier film in variety/fingerprints.json. Without --video the
film is drawn at small size instead. --remember adds the film to fingerprints.json once it passes.
LIMITS were calibrated on 22 Dec 2026: see CALIBRATION below."""
import argparse, json, math, os, re, subprocess, sys
import numpy as np
CLOSING = 4.0          # seconds of the last picture added to a drawn film (variety/formats/v4_base.py)
from variety import core, pictures, story as S
from variety.render import SIZES, build
ROOT = S.REPO; PRINTS = os.path.join(ROOT, 'variety', 'fingerprints.json')
LIMITS = dict(wpm=(155, 185), gap_fail=10.0, gap_warn=7.0, min_text={'16:9': 34, '9:16': 44}, max_words=7, still_seconds=6.0, still_share=.10, likeness=.76)
CALIBRATION = '''Measured 22 Dec 2026 with this file (90 s of each old film drawn by renderer/render.py, whole MP4s, whole demos).
Likeness   old films with one box: 0.87-0.93 with each other (nt_07, nt_22, evo_ep03, evo_ep09, sup_ep03); two real published reels
           (MP4): 0.90; the same new demo with only another ground: 0.85-1.00 -> all must fail.
           mas92_ep02 has a richer old layout: 0.49-0.53 with the other five. New demos in different formats: 0.26-0.53, the two
           shorts 0.65; new demos against old films: at most 0.47 -> must pass. Limit 0.76 is the middle of 0.65 and 0.87.
Stillness  old films: 40-82 % of the time in stretches of 6 s without change; old reels, welcome films and new demos: 0 %. Limit 10 %.
Not measured yet: two different episodes in the SAME format (no pair existed). The two halves of one demo score 0.49-0.77, a short
quiz 0.87, so the limit may be too strict for shorts of one format: look again when the first such pair is rendered.'''

# ---------- wording ----------
NOTES = re.compile(r'\b(appears?|shown|revealed) one (by|after) (one|another)\b|\banimat(e|es|ed|ing|ion|ions)\b|\((tick|cross|icon|arrow|pause)\)|\bmov(es?|ing) from position\b|\bfad(es?|ing) (in|out)\b'
                   r'|\bslid(es?|ing) (in|out)\b|\bzoom(s|ing)? (in|out)\b|\bcamera (moves|pans|zooms|follows)\b|\bcut to\b|\bon[- ]screen:|\bvoice-?over\b|\bb-?roll\b|\bplaceholder\b|\btodo\b|\blorem ipsum\b|\[[A-Z][A-Z ]{3,}\]|(\.\.\.|\u2026)$', re.I)
SMALL_OK = re.compile(r'\b(invented|synthetic|illustrative)\b|^Acted scene, AI-generated people$|^www\.scaitechs\.com$|^Real photo\b|^Photo:|^General information, not professional advice$', re.I)
SKIP = {'on', 'photo', 'photos', 'clip', 'clips', 'kind', 'icon', 'tone', 't0', 't1', 'mp3', 'ssml'}

def strings(x):
    if isinstance(x, str): yield x
    elif isinstance(x, dict):
        for k, v in x.items():
            if k not in SKIP: yield from strings(v)
    elif isinstance(x, (list, tuple)):
        for v in x: yield from strings(v)

def wording(text, title=False):
    out = []
    if NOTES.search(text): out.append('reads like a production note')
    if re.search(r'\bFlavio\b', text): out.append('names Flavio')
    if re.search(r'\bMAS\b', text): out.append('says MAS: write Maximo Application Suite')
    if re.search(r'\b(Db2|db2)\b', text): out.append('DB2 must be in capitals')
    if title and re.search(r'\b7\.6\b(?!\.\d)', text): out.append('says 7.6: write the full version, for example 7.6.1.2')
    return out

# ---------- texts drawn ----------
class Spy:
    """While active, records every text any core.G draws: real size on the 1080 stage, box, and whether it is whole."""
    def __init__(self, g): self.g, self.now = g, []
    def __enter__(self):
        spy = self; self.t0, self.p0 = core.G.text, core.G.para; self.inside = 0
        def note(G_, s, x, y, size, w, bold, mono, align, a):
            if a <= .5 or not s.strip(): return
            xx, yx, xy, yy, x0, y0 = G_.c.get_matrix().as_tuple(); k = math.hypot(xy, yy) / G_.scale; x -= w / 2 if align == 'c' else w if align == 'r' else 0
            pts = [((xx * u + xy * v + x0) / G_.scale, (yx * u + yy * v + y0) / G_.scale) for u, v in ((x, y - size * .72), (x + w, y - size * .72), (x + w, y + size * .2), (x, y + size * .2))]
            X, Y = [p[0] for p in pts], [p[1] for p in pts]; spy.now.append(dict(s=s, size=size * k, mono=mono, box=(min(X), min(Y), max(X), max(Y)), main=G_ is spy.g))
        def text(G_, s, x, y, size=40, col='#000000', bold=False, mono=False, align='l', a=1.0, italic=False):
            w = spy.t0(G_, s, x, y, size, col, bold, mono, align, a, italic)
            if not spy.inside: note(G_, core.house(str(s)), x, y, size, w, bold, mono, align, a)
            return w
        def para(G_, s, x, y, width, size=40, col='#000000', bold=False, mono=False, align='l', a=1.0, lead=1.28, max_lines=None, min_size=24, reveal=1.0):
            spy.inside += 1
            try: h = spy.p0(G_, s, x, y, width, size, col, bold, mono, align, a, lead, max_lines, min_size, reveal)
            finally: spy.inside -= 1
            while size > min_size:                                     # same shrinking as core.G.para
                L = G_.wrap(s, size, width, bold, mono)
                if (not max_lines or len(L) <= max_lines) and max((G_.width(l, size, bold, mono) for l in L), default=0) <= width + 1: break
                size -= 1
            if reveal > .99: note(G_, core.house(str(s)).replace('\n', ' '), x, y + h - size * (lead - .95), size, width, bold, mono, 'l', a)
            return h
        core.G.text, core.G.para = text, para; return self
    def __exit__(self, *a): core.G.text, core.G.para = self.t0, self.p0

def texts(F, size, total, step=1.0, scale=.25, start=0.0):
    """{text: dict(size=largest real size, seen=seconds, small=seconds under the minimum, cut=seconds partly outside, first)}; errors"""
    g = core.G(*SIZES[size], scale=scale); W, H = SIZES[size]; out, bad = {}, []; low = LIMITS['min_text'][size]
    with Spy(g) as spy:
        for t in np.arange(start + min(.5, (total - start) / 2), total, step):
            spy.now = []
            try: F.draw(g, float(t))
            except Exception as e: bad.append(f'cannot be drawn at {t:.1f} s: {type(e).__name__}: {str(e)[:160]}'); break
            for q in {(n['s'], n['mono']): n for n in sorted(spy.now, key=lambda n: n['size'])}.values():
                x0, y0, x1, y1 = q['box']
                if q['main'] and (x1 < 0 or y1 < 0 or x0 > W or y0 > H): continue
                r = out.setdefault(q['s'], dict(size=0, seen=0, small=0, cut=0, first=float(t), mono=q['mono'])); r['size'] = max(r['size'], q['size']); r['seen'] += step; r['small'] += step * (q['size'] < low - .5)
                r['cut'] += step * (q['main'] and (x0 < -2 or y0 < -2 or x1 > W + 2 or y1 > H + 2))
    return out, bad

def judge_texts(T, size, notes=''):
    fail, warn = [], []; low = LIMITS['min_text'][size]
    for s, r in T.items():
        if notes and s in notes: continue                                # lines of the notes card: fixed words
        q = f'{s[:60]!r} (first at {r["first"]:.0f} s)'; least = 22 if SMALL_OK.search(s) else low; n = len(re.findall(r'[A-Za-z0-9]\S*', s))
        if r['size'] < least - .5: fail.append(f'text {q} is at most {r["size"]:.0f} px, minimum {least}')
        elif r['small'] > .5 * r['seen'] and least == low: warn.append(f'text {q} is under {low} px for {r["small"]:.0f} of {r["seen"]:.0f} s')
        if n > LIMITS['max_words'] and not r['mono'] and not s.startswith('Photo:'): fail.append(f'text {q} has {n} words, maximum {LIMITS["max_words"]}')
        if r['cut'] >= 2: warn.append(f'text {q} crosses the edge of the picture for {r["cut"]:.0f} s')
        w = [x for x in wording(s) if 'capitals' not in x or not r['mono']]; fail += [f'text {q} {x}' for x in w]
    return fail, warn

# ---------- story ----------
def on_screen(F, s, T):
    """What pictures.problems wants to know: all texts, those of the end card, and those in the middle of every beat with a picture."""
    size = s.get('size', '16:9'); g = core.G(*SIZES[size], scale=.25); out = dict(all=set(T), end=set()); W, H = SIZES[size]
    def at(t):
        with Spy(g) as spy: F.draw(g, float(t)); return {n['s'] for n in spy.now if n['box'][2] > 0 and n['box'][3] > 0 and n['box'][0] < W and n['box'][1] < H}
    for k, b in enumerate(s['beats']):
        if pictures.shown(b): out[k] = at((b['t0'] + b['t1']) / 2)
    b = s['beats'][-1]; out['end'] = at(b['t0'] + .8 * (b['t1'] - b['t0'])); out['all'] |= out['end']; return out
def start(s): return s['beats'][0]['t0']        # above 0 when a short skips the spoken introduction ("start_on")
def pace(s):
    n = sum(1 for w in s['words'] if re.search(r'\w', w[0]) and w[1] >= start(s) - .01); d = s['total'] - start(s) - (CLOSING if s.get('closing') else 0) - s.get('notes_s', 0); return 60 * n / d if d > 0 else 0
def story_report(path, draw=True):
    """dict(fail=[...], warn=[...], info={...}, story, film)"""
    fail, warn, info, bad = [], [], {}, []; r = dict(fail=fail, warn=warn, info=info, story=None, film=None)
    try: s = r['story'] = S.load(path)
    except Exception as e: fail.append(f'story cannot be read: {str(e)[:300]}'); return r
    try: s, r['film'] = build(path); r['story'] = s
    except ModuleNotFoundError as e: fail.append(f'format {s.get("format")!r} is not available: {e}')
    except Exception as e: fail.append(f'the format refuses the story: {str(e)[:300]}')
    wpm = info['wpm'] = round(pace(s)); lo, hi = LIMITS['wpm']
    if not lo <= wpm <= hi and not (s.get('sample') and not s.get('audio')):
        x = f'narration runs at {wpm} words per minute, wanted {lo}-{hi}: use speed {s.get("speed", 1) * (165 / wpm if wpm else 1):.2f}'; (warn if s.get('stop_on') else fail).append(x + (' (an extract: checked on the full film)' if s.get('stop_on') else ''))
    gaps = [(b['t1'] - b['t0'], b) for b in s['beats']]; info['longest_gap'] = round(max(g for g, _ in gaps), 1)
    fail += [f'beat {b.get("on", "")!r} lasts {g:.1f} s, maximum {LIMITS["gap_fail"]:.0f}: add a beat' for g, b in gaps if g > LIMITS['gap_fail']]
    warn += [f'beat {b.get("on", "")!r} lasts {g:.1f} s' for g, b in gaps if LIMITS['gap_warn'] < g <= LIMITS['gap_fail']]
    fail += [f'title {x}' for x in wording(s.get('title', ''), True)]
    fail += [f'beat {b.get("on", "")!r}: {t[:60]!r} {x}' for b in s['beats'] for t in strings(b) for x in wording(t)]
    if any('flavio' in w[0].lower() and w[1] >= start(s) - .01 for w in s['words']): fail.append('the narration says the name Flavio: this part must be recorded again (beats cannot fix it)')
    if s.get('style') == 'drawn':
        c = s.get('closing') or {}
        if c.get('version') != '4.0' or not pictures.MONTH.search(str(c.get('date', ''))): fail.append('a drawn film needs "closing": {"version": "4.0", "date": "December 2026"}')
    if draw and r['film']:
        T, bad = texts(r['film'], s.get('size', '16:9'), s['total'], start=start(s)); f, w = judge_texts(T, s.get('size', '16:9'), s.get('notes_text', '')); fail += bad + [x for x in f if x not in fail]; warn += w; info['texts'] = len(T)
    if str(s.get('format', '')).startswith('v4_'):
        seen = on_screen(r['film'], s, T) if draw and r['film'] and not bad else None; fail += [x for x in pictures.problems(s, pictures.recent_films(), drawn=seen) if x not in fail]
    return r
def story_problems(path): return story_report(path)['fail']

# ---------- pictures ----------
FPS = 2; SMALL = {'16:9': (320, 180), '9:16': (180, 320)}
def video_frames(path, start=0, seconds=None):
    w, h = map(int, subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height', '-of', 'csv=p=0:s=x', path]).decode().strip().rstrip('x').split('x')[:2])
    size = '16:9' if w > h else '9:16'; W, H = SMALL[size]; cut = ['-t', str(seconds)] if seconds else []
    raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-ss', str(start)] + cut + ['-i', path, '-an', '-vf', f'fps={FPS},scale={W}:{H}:flags=area', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'])
    a = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3); return size, a
def film_frames(F, size, total, start=0.0):
    import cv2
    g = core.G(*SIZES[size], scale=.25); out = []
    for t in np.arange(start, total, 1 / FPS): F.draw(g, float(t)); out.append(cv2.resize(g.bgr(), SMALL[size], interpolation=cv2.INTER_AREA))
    return size, np.array(out)

def _grey(a, size):
    g = a.astype(np.float32) @ np.array([.114, .587, .299], np.float32); H = g.shape[1]
    return g[:, :int(H * (.87 if size == '16:9' else .80))]          # captions, player bar and app buttons do not count as change
def changed(a, b): return float((np.abs(a - b) > 14).mean())
def still_share(frames, size, seconds=None, eps=.0015):
    """Share of the film spent in stretches of 6 s or longer in which nothing visible changes (0.15 % of the picture)."""
    n = round((seconds or LIMITS['still_seconds']) * FPS); g = _grey(frames, size)
    if len(g) <= n: return 0.0
    step = [changed(g[i], g[i + 1]) for i in range(len(g) - 1)]; still = np.zeros(len(g) - 1, bool)
    for i in range(len(g) - n):
        if max(step[i:i + n]) < eps and changed(g[i], g[i + n]) < eps: still[i:i + n] = True
    return float(still.mean())

def fingerprint(frames, size):
    """Small description: where the edges are in 16 frames, the tones and hues, and where and how the picture moves."""
    import cv2
    g = _grey(frames, size); cells = (16, 8) if size == '16:9' else (9, 14); K = 16; pick = [int((k + .5) * len(g) / K) for k in range(K)]; E = []
    for i in pick:
        m = np.hypot(cv2.Sobel(g[i], cv2.CV_32F, 1, 0), cv2.Sobel(g[i], cv2.CV_32F, 0, 1)); v = np.sqrt(cv2.resize(np.minimum(m, 300), cells, interpolation=cv2.INTER_AREA)); v = v / (v.max() + 1e-6); E.append((v * 255).round().astype(int).ravel().tolist())
    hsv = np.array([cv2.cvtColor(frames[i], cv2.COLOR_BGR2HSV) for i in pick]); tone = np.histogram(hsv[..., 2], 8, (0, 256))[0] / hsv[..., 2].size; hue = np.histogram(hsv[..., 0], 12, (0, 180), weights=hsv[..., 1] / 255.)[0] / hsv[..., 2].size
    d = np.abs(g[1:] - g[:-1]) if len(g) > 1 else np.zeros((1,) + g.shape[1:], np.float32); mv = cv2.resize(d.mean(0), (8, 5) if size == '16:9' else (5, 8), interpolation=cv2.INTER_AREA); amount = (d > 14).mean((1, 2)); bins = np.histogram(amount, [0, .0015, .01, .04, .15, 1.01])[0] / len(amount)
    r = lambda a: [round(float(x), 4) for x in np.ravel(a)]
    return dict(size=size, edges=E, colour=r(tone) + r(hue), motion_where=r(mv / (mv.max() + 1e-6)), motion_much=r(bins))

def _corr(A, B):
    A = A - A.mean(1, keepdims=True); B = B - B.mean(1, keepdims=True); return (A / (np.linalg.norm(A, axis=1, keepdims=True) + 1e-9)) @ (B / (np.linalg.norm(B, axis=1, keepdims=True) + 1e-9)).T
def likeness(a, b):
    """0 = nothing in common, 1 = same film. Layout counts most; the section colour is shared by design, so colour counts little."""
    if a['size'] != b['size']: return 0.0
    C = _corr(np.array(a['edges'], float), np.array(b['edges'], float)); lay = (C.max(1).mean() + C.max(0).mean()) / 2
    x, y = np.array(a['colour']), np.array(b['colour']); col = 1 - np.abs(x - y).sum() / (x.sum() + y.sum() + 1e-9)
    where = _corr(np.array([a['motion_where']]), np.array([b['motion_where']]))[0, 0]; much = 1 - np.abs(np.array(a['motion_much']) - np.array(b['motion_much'])).sum() / 2
    return float(np.clip(.60 * max(lay, 0) + .10 * col + .15 * max(where, 0) + .15 * much, 0, 1))

def load_prints(path=PRINTS):
    try: return json.load(open(path, encoding='utf-8'))
    except (OSError, ValueError): return {}
def picture_report(frames, size, name, prints=None):
    fail, info = [], {}; prints = load_prints() if prints is None else prints; q = info['still_share'] = round(still_share(frames, size), 3); fp = fingerprint(frames, size)
    if q > LIMITS['still_share']: fail.append(f'{q:.0%} of the film is still for 6 s or longer, maximum {LIMITS["still_share"]:.0%}')
    near = sorted(((likeness(fp, v), k) for k, v in prints.items() if k != name), reverse=True)[:3]; info['most_alike'] = [(k, round(x, 2)) for x, k in near]
    fail += [f'looks like {k}: likeness {x:.2f}, maximum {LIMITS["likeness"]:.2f}' for x, k in near if x > LIMITS['likeness']]
    return dict(fail=fail, info=info, print=fp)

def main():
    a = argparse.ArgumentParser(); a.add_argument('--story'); a.add_argument('--video'); a.add_argument('--name'); a.add_argument('--remember', action='store_true'); a.add_argument('--json', action='store_true'); a = a.parse_args()
    if not (a.story or a.video): sys.exit('give --story, --video or both')
    r = story_report(a.story) if a.story else dict(fail=[], warn=[], info={}, story=None, film=None); s = r['story']; name = a.name or (s or {}).get('id') or os.path.splitext(os.path.basename(a.video or ''))[0]; got = None; p = None
    try:
        if a.video: got = video_frames(a.video)
        elif r['film'] and not any('cannot be drawn' in x for x in r['fail']): got = film_frames(r['film'], s.get('size', '16:9'), s['total'], start(s))
        if got is not None and not len(got[1]): raise ValueError('no pictures in the file')
        if got: p = picture_report(got[1], got[0], name); r['fail'] += p['fail']; r['info'].update(p['info'])
    except Exception as e: r['fail'].append(f'pictures cannot be checked: {str(e)[:200]}')
    if a.video and s and got and abs(len(got[1]) / FPS - (s['total'] - start(s))) > 2: r['fail'].append(f'video lasts {len(got[1]) / FPS:.0f} s, the story {s["total"] - start(s):.0f} s')
    if a.remember and p and not r['fail']: P = load_prints(); P[name] = p['print']; open(PRINTS, 'w', encoding='utf-8').write(json.dumps(P, separators=(',', ':')) + '\n')
    if a.json: print(json.dumps(dict(name=name, ok=not r['fail'], fail=r['fail'], warn=r['warn'], info=r['info']), indent=1, ensure_ascii=False))
    else: print(f"{'FAIL' if r['fail'] else 'PASS'} {name} {r['info']}"); [print('  FAIL', x) for x in r['fail']]; [print('  note', x) for x in r['warn']]
    sys.exit(bool(r['fail']))
if __name__ == '__main__': main()
