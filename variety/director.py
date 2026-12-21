#!/usr/bin/env python3
"""Gives every film its own look, and a new one at every edition. No AI, no network, same answer every time.

  python3 -m variety.director [--edition 1]     writes variety/plan.json and prints the distribution
  director.plan_for('evo_ep01', 2)              the look of one film at its own edition number

1. Topic first: only the two formats judged suitable in variety/fit.json are ever used.
2. Then variety: neighbours in a series never share format, ground or opening, and use is balanced over the whole list.
3. Edition N+1 changes format, ground and opening of the same film. With two formats per film, the format of edition N
   returns at N+2 (with another ground, and another opening where possible): a third look needs a third suitable format.
Films move to a new edition one by one, so a neighbour can still be on the previous edition: such clashes are avoided
where possible and counted honestly in the plan ("mixed_edition_clashes")."""
import argparse, functools, json, os, random, re, sys
from collections import Counter
from variety import core, story as S
ROOT = S.REPO; LIST = os.path.join(ROOT, '.github', 'triggers', 'azure_narrate_all.txt')
FIT, PLAN = (os.path.join(ROOT, 'variety', f) for f in ('fit.json', 'plan.json'))
A = dict(broken='something going wrong, already moving', number='one number that looks right and is not', result='the finished result for three seconds, then back to the start',
         choice='a choice on screen before any explanation', detail='an extreme close-up of one detail, then pull back', empty='an empty stage and one object arriving',
         fates='the same start with two different endings', deadline='a deadline already counting down')
# words per minute, longest good length in minutes, openings and story shapes that suit each format (starting points, untested)
FORMATS = {
    'follow_token':     (168, 6.5, 'detail broken result choice', ('journey', 'journey with one wrong turn', 'arrive first, then retrace')),
    'cutaway_machine':  (160, 6.5, 'detail result broken empty', ('take apart and put back', 'outside to inside', 'find the weak part')),
    'incident_clock':   (180, 6.0, 'deadline broken number choice', ('failure to cause', 'clue by clue', 'cause known, watch it unfold')),
    'two_lane_race':    (175, 6.0, 'fates choice number deadline', ('head to head', 'favourite loses its lead', 'same test, repeated')),
    'data_film':        (162, 6.0, 'number result empty choice', ('one chart that grows', 'surprise, then reason', 'total split into parts')),
    'build_from_blank': (165, 7.0, 'empty result number broken', ('build up', 'build, break, repair', 'result first, then rebuild')),
    'rules_board':      (166, 6.5, 'choice fates broken empty', ('goal, moves, strategy', 'bad game, then good game', 'one piece at a time')),
    'field_notebook':   (157, 6.5, 'detail number result broken', ('observe, compare, rule', 'collect, then sort', 'one specimen in depth')),
    'short_swipe_quiz': (165, 1.5, 'choice number fates broken', ('guess, then see', 'three quick rounds', 'easy, then a trap')),
    'short_one_take':   (178, 1.5, 'detail empty deadline result', ('straight through', 'problem, rule, proof', 'countdown')),
    'short_stack_fix':  (172, 1.5, 'broken number result fates', ('find the bad layer', 'build, collapse, rebuild', 'before and after')),
}
WPM = (155, 185)

def episodes():
    return [l.strip() for l in open(LIST, encoding='utf-8') if l.strip() and not l.startswith('#')]
def readj(p, d=None):
    try: return json.load(open(p, encoding='utf-8'))
    except (OSError, ValueError): return d

def chains(eps):
    """Viewing orders: [[episode, ...]]. Numbered notes exist as a2_nt## and nt_## and form one line as well as two."""
    groups = {}
    for e in eps:
        base, _, kind = e.partition('/'); m = re.match(r'(.*?)_?(?:ep|video)?(\d+)$', base); pre, n = m.group(1), int(m.group(2))
        keys = {pre} | ({'notes'} if pre in ('nt', 'a2_nt') else set())
        for k in keys: groups.setdefault((k, kind), []).append((n, e))
    return [[e for _, e in sorted(g)] for g in groups.values()]
def edges(eps):
    """(neighbours in a series, a film with its own short and reel)"""
    near = {tuple(sorted(p)) for c in chains(eps) for p in zip(c, c[1:])}; own = set(); S_ = set(eps)
    for e in eps:
        if '/' in e:
            b, k = e.split('/'); own |= {tuple(sorted((e, o))) for o in (b, f'{b}/reel', f'{b}/short') if o != e and o in S_}
    return near, own

def solve(nodes, values, unary, near, pair, keys, seed, tries=6, sweeps=40):
    """Small deterministic local search. pair(a, va, b, vb) and unary(n, v) are costs; keys(n, v) -> [(key, weight)]: each other
    film with the same key costs its weight (balance)."""
    R = random.Random(seed); adj = {n: [] for n in nodes}; best = None
    for a, b in near: adj[a].append(b); adj[b].append(a)
    def local(n, v, X, C): return unary(n, v) + sum(pair(n, v, m, X[m]) for m in adj[n] if m in X) + sum(w * C[k] for k, w in keys(n, v))
    for _ in range(tries):
        X, C, order = {}, Counter(), list(nodes)
        def put(n, d): [C.update({k: d}) for k, _ in keys(n, X[n])]
        for s in range(sweeps):
            R.shuffle(order); moved = False
            for n in order:
                if n in X: put(n, -1)
                old = X.pop(n, None); c = [(local(n, v, X, C), R.random(), v) for v in values(n)]; m = min(c); v = m[2]
                if old is not None and any(x[2] == old and x[0] <= m[0] + 1e-9 for x in c): v = old
                elif s < sweeps // 2 and R.random() < .12: v = R.choice(c)[2]
                X[n] = v; put(n, 1); moved |= v != old
            if not moved: break
        tot = 0; Y, C2 = {}, Counter()
        for n in nodes:
            tot += local(n, X[n], Y, C2); Y[n] = X[n]
            for k, _ in keys(n, X[n]): C2[k] += 1
        if best is None or tot < best[0] - 1e-9: best = (tot, X)
    return best[1]

HARD = 1000.0
@functools.lru_cache(None)
def contrast(theme, ground):
    st = core.style(theme, ground)
    def lum(c): return sum(k * (x / 12.92 if x <= .03928 else ((x + .055) / 1.055) ** 2.4) for k, x in zip((.2126, .7152, .0722), core.hx(c)))
    a, b = sorted((lum(st['ink']), lum(st['bg']))); return (b + .05) / (a + .05)

def theme_of(e):
    base = e.split('/')[0]; c = readj(os.path.join(ROOT, 'episodes', *e.split('/'), 'episode.json'), {}); d = readj(os.path.join(ROOT, 'tools', 'themes.json'), {}).get('episodes', {})
    return c.get('theme') or d.get(base) or 'maximo'

def looks(fit, themes, edition):
    """{episode: {format, ground, opening, shape}} for editions 1..edition, computed in order."""
    eps = sorted(fit); near, own = edges(eps); near_all = near | own; two = {e: [f['format'] for f in fit[e]['formats']] for e in eps}
    # formats: one choice (0/1) per film such that BOTH the choice and the swap are free of clashes, so every edition swaps
    def fpair(a, va, b, vb):
        p = tuple(sorted((a, b))); c = 0
        for k in (0, 1):
            c += HARD * (two[a][va ^ k] == two[b][vb ^ k])
            c += .8 * (two[a][va ^ k] == two[b][vb ^ k ^ 1])          # one film refreshed, its neighbour not yet
        return c
    X = solve(eps, lambda n: (0, 1), lambda n, v: 1.6 * v, near_all, fpair, lambda n, v: [((k, two[n][v ^ k]), .8 if k == 0 else .6) for k in (0, 1)], 'format', tries=60)
    out = []
    for ed in range(1, edition + 1):
        fmt = {e: two[e][X[e] ^ ((ed - 1) % 2)] for e in eps}; prev = out[-1] if out else {}; prev2 = out[-2] if len(out) > 1 else {}
        def later(field, wmix):
            """Costs shared by ground, opening and shape."""
            def un(n, v):
                return HARD * (bool(prev) and prev[n][field] == v) + 3.0 * (bool(prev2) and prev2[n][field] == v) + sum(wmix for a, b in near if prev and n in (a, b) and prev[b if a == n else a][field] == v)
            return un
        same = lambda a, va, b, vb: HARD * (va == vb)
        ug = later('ground', 6)
        G = solve(eps, lambda n: core.GROUNDS, lambda n, v: ug(n, v) + (25 if contrast(themes[n], v) < 4.5 else 0), near_all, same,
                  lambda n, v: [(v, .12), ((v, fmt[n]), 1.0), ((v, fmt[n], themes[n]), 1.0)], f'ground{ed}')
        uo = later('opening', 5)
        O = solve(eps, lambda n: FORMATS[fmt[n]][2].split(), lambda n, v: uo(n, v) + .25 * FORMATS[fmt[n]][2].split().index(v), near_all, same,
                  lambda n, v: [(v, .15), ((v, fmt[n]), .6), ((v, fmt[n], G[n]), 2.0)], f'opening{ed}')
        us = later('shape', 0)
        H = solve(eps, lambda n: FORMATS[fmt[n]][3], us, near_all, lambda a, va, b, vb: 0, lambda n, v: [((v, fmt[n]), .5), ((v, fmt[n], O[n]), 1.0)], f'shape{ed}')
        out.append({e: dict(format=fmt[e], ground=G[e], opening=O[e], shape=H[e]) for e in eps})
    return out

@functools.lru_cache(None)
def _looks(edition):
    fit = json.load(open(FIT, encoding='utf-8'))['episodes']; return fit, looks(fit, {e: theme_of(e) for e in fit}, edition)

def plan_for(episode, edition=1):
    """Look of one film: format, theme, ground, opening (plain words), shape, target_wpm, reasons, and any clash with a
    neighbour that variety/refresh_state.json says is on another edition."""
    edition = max(1, int(edition)); fit, L = _looks(edition)
    if episode not in fit: raise KeyError(f'{episode}: no editorial judgement in variety/fit.json; add two ranked formats first')
    l = L[-1][episode]; rank = next(i for i, f in enumerate(fit[episode]['formats']) if f['format'] == l['format']); w = FORMATS[l['format']][0]
    d = dict(episode=episode, edition=edition, format=l['format'], theme=theme_of(episode), ground=l['ground'], opening=A[l['opening']], opening_id=l['opening'], shape=l['shape'],
             target_wpm=int(core.clamp(w + round(8 * core.rnd('wpm', episode, edition) - 4), *WPM)), fit_rank=rank + 1, fit=fit[episode].get('fit', 'strong'), why=fit[episode]['formats'][rank]['why'],
             format_ready=os.path.exists(os.path.join(ROOT, 'variety', 'formats', l['format'] + '.py')))
    if fit[episode].get('wish'): d['wish'] = fit[episode]['wish']
    st = readj(os.path.join(ROOT, 'variety', 'refresh_state.json'), {}) or {}; clash = []
    for a, b in edges(sorted(fit))[0]:
        o = b if a == episode else a if b == episode else None; e2 = (st.get(o) or {}).get('edition') if o else None
        if e2 and e2 != edition:
            m = _looks(max(edition, e2))[1][e2 - 1][o]; clash += [f'{o} (edition {e2}): same {k}' for k in ('format', 'ground', 'opening') if m[k] == l[k]]
    row = next((x for k in ('episodes', 'shorts') for x in (readj(PLAN, {}) or {}).get(k, []) if x['episode'] == episode), {})
    if row.get('wpm_now'): d['speed'] = round(core.clamp(d['target_wpm'] / row['wpm_now'], 1.0, 1.35), 2)
    if clash: d['clash'] = sorted(clash)
    return d

def narration(e):
    """(words, seconds or None, still says a presenter name that must change). Newest version named by episode.json."""
    base = os.path.join(ROOT, 'episodes', *e.split('/')); c = readj(os.path.join(base, 'episode.json')); n, text, sec = 1, '', 0.0
    while True:
        m = os.path.join(base, c['parts'].format(n=n)); s = os.path.join(base, c.get('ssml_dir', 'ssml'), os.path.basename(m)[:-4] + '.ssml')
        if not os.path.exists(s): break
        text += ' ' + S.spoken(s); sec = sec + S.duration(m) if sec is not None and os.path.exists(m) else None; n += 1
    return c.get('title', ''), len(text.split()), sec, 'Flavio' in text

def length(words, wpm, limit):
    """How to reach a good length: keep, trim up to 35 %, or split by learning goal. Any cut changes the script: needs approval."""
    full = words / wpm
    if full <= limit: return dict(target_minutes=round(full, 1), parts=1, cut_percent=0, action='keep')
    cut = 1 - limit / full
    if cut <= .35: return dict(target_minutes=limit, parts=1, cut_percent=round(100 * cut), action='trim the script')
    return dict(target_minutes=round(full / 2, 1), parts=2, cut_percent=0, action='split into two films by learning goal')

def clashes(look, near): return [f'{a} / {b}: {k}' for a, b in sorted(near) for k in ('format', 'ground', 'opening') if look[a][k] == look[b][k]]

def report(edition, rows, fit, L):
    long = [r for r in rows if '/' not in r['episode']]; short = [r for r in rows if '/' in r['episode']]; near, own = edges(sorted(fit)); cur = L[-1]
    count = lambda R, k: dict(Counter(r[k] for r in R).most_common())
    n = sum(1 for f in FORMATS if not f.startswith('short_')); mean = len(long) / n
    first = Counter(v['formats'][0]['format'] for e, v in fit.items() if '/' not in e); either = Counter(f['format'] for e, v in fit.items() if '/' not in e for f in v['formats'])
    use = {f: [Counter(l[r['episode']]['format'] for r in long)[f] for l in _looks(max(2, edition))[1][:2]] for f in FORMATS if not f.startswith('short_')}
    wish = Counter(v['wish'] for v in fit.values() if v.get('wish'))
    nxt = _looks(edition + 1)[1]
    mixed = [f'{a} (new) / {b} (old): {k}' for p in near for a, b in (p, p[::-1]) for k in ('format', 'ground', 'opening') if nxt[edition][a][k] == nxt[edition - 1][b][k]]
    return dict(films=len(long), shorts=len(short), formats=count(long, 'format'), short_formats=count(short, 'format'), grounds=count(rows, 'ground'), openings=count(rows, 'opening_id'),
                first_choice_used=sum(r['fit_rank'] == 1 for r in rows), fair_fit_only=[e for e, v in fit.items() if v.get('fit') == 'fair'], neighbour_clashes=clashes(cur, near | own),
                mixed_edition_clashes=dict(count=len(mixed), of=6 * len(near), items=sorted(mixed), note='while one neighbour is on the next edition and the other is not yet'),
                too_often=[f'{f}: {u[0]} films in odd and {u[1]} in even editions (even share is {mean:.0f})' for f, u in use.items() if max(u) > 1.3 * mean],
                demand={f: dict(first_choice=first[f], suitable_for=either[f]) for f in use}, formats_needed_next=[dict(format=f, items=c) for f, c in wish.most_common()],
                script_says_flavio=[r['episode'] for r in rows if r['script_says_flavio']], actions=count(long, 'action'), format_not_built_yet=sorted({r['format'] for r in rows if not r['format_ready']}))

def build(edition=1):
    fit, L = _looks(edition); eps = episodes(); missing = [e for e in eps if e not in fit]
    if missing: raise SystemExit('no judgement in variety/fit.json for: ' + ', '.join(missing))
    rows = []
    for e in eps:
        p = plan_for(e, edition); title, words, sec, fl = narration(e); p.pop('clash', None)
        now = round(words * 60 / sec) if sec else None
        p.update(title=title, words=words, minutes_now=round(sec / 60, 1) if sec else None, wpm_now=now, speed=round(core.clamp(p['target_wpm'] / now, 1.0, 1.35), 2) if now else None, script_says_flavio=fl, **length(words, p['target_wpm'], FORMATS[p['format']][1]))
        p['reasons'] = [p.pop('why'), 'first choice for this topic' if p['fit_rank'] == 1 else 'second choice: used for variety or for this edition', f"{p['ground']} ground and this opening are used by no neighbour in the series"]; rows.append(p)
    fmts = fit
    return dict(edition=edition, note='Written by variety/director.py; do not edit by hand. target_* and speed are proposals: nothing is cut or recorded again without approval.',
                summary=report(edition, rows, fmts, L), episodes=[r for r in rows if '/' not in r['episode']], shorts=[r for r in rows if '/' in r['episode']])

def main():
    a = argparse.ArgumentParser(); a.add_argument('--edition', type=int, default=1); a.add_argument('--out', default=PLAN); a = a.parse_args()
    p = build(max(1, a.edition)); open(a.out, 'w', encoding='utf-8').write(json.dumps(p, indent=1, ensure_ascii=False) + '\n'); print(json.dumps(p['summary'], indent=1, ensure_ascii=False))
if __name__ == '__main__': main()
