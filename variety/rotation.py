#!/usr/bin/env python3
"""Which of the eight looks (variety/styles.py) a film gets, so that films stop looking alike. No AI, no network, same answer every time.

  python3 -m variety.rotation                   writes variety/style_plan.json for every film and short, prints the summary
  rotation.choose(history, 'long', topic)       look for the next film, given the films already out (oldest first)
  rotation.problems(sequence)                   every broken hard rule, in plain sentences; empty = pass

A film in a history or sequence is a dict: episode ('nt_19' or 'nt_19/short'), style, and where known kind, music, photos, topic, ceo.
Hard rules   1 not one of the last three styles of the same channel or series        2 light and dark alternate ('drawn' fits either)
             3 a long film, its short and its reel have three different styles       4 never the same music twice in a row
             5 a photo once in a film, and not again in the next 20 films            6 a style only for its kinds, 'big_words' never for CEOs,
                                                                                       'drawn' only for diagrams, code and tables
Preference   pictures-first and drawings-first alternate; the style suits the topic; the styles are used about equally often."""
import argparse, json, os, re
from collections import Counter
from variety import director as D
from variety.styles import STYLES
PLAN = os.path.join(D.ROOT, 'variety', 'style_plan.json'); KINDS = ('long', 'short', 'reel'); LAST, PHOTO_GAP = 3, 20
DRAWN = re.compile(r'\b(diagrams?|code|coding|scripts?|sql|quer(y|ies)|tables?|java|workflows?|layers?|nodes?|mapping|dialect|hierarchy|schema|metadata)\b', re.I)

# ---------- one film, two films ----------
def film_of(r): return r.get('film') or r.get('episode', '?').split('/')[0]
def kind_of(r): return r.get('kind') or (r.get('episode', '').split('/') + ['long'])[1]
def score(style, topic):
    """How many of the words in best_for the topic contains (start of a word is enough: 'migration' also finds 'migrations')."""
    return sum(bool(re.search(r'\b' + re.escape(w), topic, re.I)) for w in STYLES[style]['best_for'])
def same_tone(a, b): x, y = STYLES[a]['tone'], STYLES[b]['tone']; return x == y != 'either'
def unfit(style, kind, topic='', ceo=False):
    """Why this film may not have this style: '' = it may."""
    s = STYLES[style]
    if kind not in s['kinds']: return f"{style} is not for a {kind}, only for: {', '.join(s['kinds'])}"
    if ceo and not s['ceo']: return f'{style} is never for a film for CEOs'
    if style == 'drawn' and not DRAWN.search(topic): return 'drawn is only for diagrams, code and tables'
    return ''

# ---------- checking ----------
def film_problems(r):
    """Rules about one film alone. The topic is only judged when it is known."""
    out = []; n = r.get('episode', '?'); s = r.get('style')
    if s and s not in STYLES: out.append(f'{n}: there is no style called {s}')
    elif s:
        x = unfit(s, kind_of(r), r['topic'] if r.get('topic') else 'diagram', r.get('ceo', False)); out += [f'{n}: {x}'] if x else []
        if r.get('music') and r['music'] not in STYLES[s]['music']: out.append(f"{n}: the music {r['music']} does not belong to {s}")
    return out + [f'{n}: the photo {p} is used {k} times in the same film' for p, k in Counter(r.get('photos') or ()).items() if k > 1]

def own_problems(rows):
    """A long film, its short and its reel."""
    return [f"{a['episode']} and {b['episode']} are the same film and both use {a['style']}" for i, b in enumerate(rows) for a in rows[:i]
            if film_of(a) == film_of(b) and kind_of(a) != kind_of(b) and a.get('style') and a['style'] == b.get('style')]

def order_problems(rows):
    """Rules about the order inside one channel or series, oldest first."""
    out = []
    for i, r in enumerate(rows):
        n = r.get('episode', '?'); s = r.get('style')
        for j in range(max(0, i - LAST), i):
            a = rows[j]
            if s and a.get('style') == s: out.append(f"{n} uses {s} again, only {i - j} after {a.get('episode', '?')}: at least {LAST} other films must come between")
        if i:
            a = rows[i - 1]
            if s in STYLES and a.get('style') in STYLES and same_tone(a['style'], s): out.append(f"{a.get('episode', '?')} and {n} follow each other and are both {STYLES[s]['tone']}")
            if r.get('music') and r['music'] == a.get('music'): out.append(f"{a.get('episode', '?')} and {n} follow each other with the same music, {r['music']}")
        for j in range(max(0, i - PHOTO_GAP), i):
            out += [f"{n} shows the photo {p} again, {i - j} after {rows[j].get('episode', '?')}: {PHOTO_GAP} films must come between" for p in sorted(set(r.get('photos') or ()) & set(rows[j].get('photos') or ()))]
    return out

def problems(sequence):
    """Every broken hard rule in one channel or series, films in the order they come out."""
    rows = list(sequence); return [x for r in rows for x in film_problems(r)] + own_problems(rows) + order_problems(rows)

# ---------- choosing the next film ----------
def next_music(style, history):
    """The two pieces of a style take turns, and never the piece of the film just before."""
    a, b = STYLES[style]['music']; used = [h.get('music') for h in history]; last = next((m for m in reversed(used) if m in (a, b)), b)
    return b if last == a else a

def choose(history, kind, topic='', ceo=False, episode=None):
    """dict(style, module, music, why, breaches) for the next film. history: films of the same channel or series, oldest first.
    Give episode ('nt_19/short') so that the short and the reel differ from their long film. When no style can keep every hard rule,
    the one that breaks fewest is returned and 'breaches' says which."""
    if kind not in KINDS: raise ValueError(f'kind must be one of {", ".join(KINDS)}, not {kind!r}')
    H = list(history); n = Counter(h.get('style') for h in H); best = None
    for i, s in enumerate(STYLES):
        r = dict(episode=episode or 'the next film', film=film_of(dict(episode=episode)) if episode else 'the next film', kind=kind, style=s, music=next_music(s, H), topic=topic or 'not given', ceo=ceo)
        new = set(problems(H)); br = [x for x in problems(H + [r]) if x not in new]; same = bool(H) and H[-1].get('style') in STYLES and STYLES[H[-1]['style']]['lead'] == STYLES[s]['lead']
        cost = (len(br), 2 * same - 3 * score(s, f'{topic} {kind}') + n[s] * .5, i)
        if best is None or cost < best[0]: best = (cost, r, br)
    _, r, br = best; s = r['style']; words = [w for w in STYLES[s]['best_for'] if re.search(r'\b' + re.escape(w), topic, re.I)]
    return dict(style=s, module=STYLES[s]['module'], music=r['music'], why='suits the topic: ' + ', '.join(words) if words else 'chosen for variety', breaches=br)

# ---------- the plan ----------
def solve(rows, chains):
    """{episode: style} for all films together, with the local search of variety/director.py."""
    gap, own = {}, set()
    for c in chains:
        for i, b in enumerate(c):
            for d in range(1, LAST + 1):
                if i >= d: k = tuple(sorted((c[i - d], b))); gap[k] = min(d, gap.get(k, 9))
    E = sorted(rows)
    own = {(a, b) for i, b in enumerate(E) for a in E[:i] if film_of(rows[a]) == film_of(rows[b])}; allowed = {e: [s for s in STYLES if not unfit(s, r['kind'], r['topic'], r['ceo'])] for e, r in rows.items()}
    def pair(a, x, b, y):
        k = tuple(sorted((a, b))); d = gap.get(k, 9); return D.HARD * (x == y) + (d == 1) * (D.HARD * same_tone(x, y) + .8 * (STYLES[x]['lead'] == STYLES[y]['lead']))
    def unary(e, s): return 1.5 * (max(score(v, rows[e]['topic']) for v in allowed[e]) - score(s, rows[e]['topic']))
    near = set(gap) | own; parts, todo, X, n = [], set(E), {}, Counter()
    while todo:                                                            # series that touch each other are solved together, the rest one by one
        g, new = set(), {min(todo)}
        while new: g |= new; new = {x for p in near for x in p if set(p) & new} - g
        parts.append(sorted(g)); todo -= g
    for g in sorted(parts, key=lambda g: (-len(g), g)):
        N = {p for p in near if p[0] in g}; best = None
        for k in range(60):                                                # the best of ten tries; more only while a hard rule is broken
            Y = D.solve(g, lambda e: allowed[e], lambda e, s: unary(e, s) + .15 * n[rows[e]['kind'], s], sorted(N), pair, lambda e, s: [((rows[e]['kind'], s), .15)], f'style{k}', tries=4)
            cost = sum(pair(a, Y[a], b, Y[b]) for a, b in sorted(N)) + sum(unary(e, Y[e]) for e in g)
            if best is None or cost < best[0] - 1e-9: best = (cost, Y)
            if k >= 9 and best[0] < D.HARD: break
        X.update(best[1]); n.update((rows[e]['kind'], s) for e, s in best[1].items())
    return X

def build():
    eps = D.episodes(); fit = D.readj(D.FIT)['episodes']; old = {r['episode']: r for k in ('episodes', 'shorts') for r in D.readj(D.PLAN)[k]}; rows = {}
    for e in eps:
        title = old[e]['title']; rows[e] = dict(episode=e, title=title, kind=kind_of(dict(episode=e)), topic=' '.join(([] if '/' not in e else [e.split('/')[1]]) + [title] + [f['why'] for f in fit[e]['formats']]), ceo=bool(re.search(r'\b(CEO|board members?|executives?)\b', title)))
    chains = sorted(D.chains(eps), key=lambda c: (kind_of(dict(episode=c[0])) != 'long', -len(c), c[0])); chains = [c for i, c in enumerate(chains) if c not in chains[:i]]
    X = solve(rows, chains); order, done = [], []
    for c in chains: order += [e for e in c if e not in order]
    for e in order:
        s = X[e]; r = rows[e]; r.update(style=s, format=STYLES[s]['module'] or old[e]['format'], tone=STYLES[s]['tone'], lead=STYLES[s]['lead'], music=next_music(s, done), topic_words=[w for w in STYLES[s]['best_for'] if re.search(r'\b' + re.escape(w), r['topic'], re.I)]); done.append(r)
    broken = [x for e in order for x in film_problems(rows[e])] + own_problems(done)
    for c in chains: broken += [x for x in order_problems([rows[e] for e in c]) if x not in broken]
    pairs = {p for c in chains for p in zip(c, c[1:])}; same = sorted(p for p in pairs if rows[p[0]]['lead'] == rows[p[1]]['lead']); show = ('episode', 'title', 'kind', 'style', 'format', 'tone', 'lead', 'music', 'topic_words')
    out = [{k: rows[e][k] for k in show} for e in order]
    return dict(note='Written by variety/rotation.py; do not edit by hand. Order: series by series, as in variety/director.py. Style drawn keeps the format of variety/plan.json.',
                summary=dict(films=sum(r['kind'] == 'long' for r in out), shorts_and_reels=sum(r['kind'] != 'long' for r in out), hard_rules_hold=not broken, hard_rule_breaches=broken,
                             styles={k: dict(Counter(r['style'] for r in out if r['kind'] == k).most_common()) for k in KINDS},
                             preference_missed=dict(same_lead_twice_in_a_row=len(same), of=len(pairs), items=[f'{a} / {b}' for a, b in same]), no_topic_word=[r['episode'] for r in out if not r['topic_words']],
                             for_ceos=[e for e in order if rows[e]['ceo']],
                             not_checked=['The order in which different series come out on one channel is not known here: call rotation.choose with the real history before each film.',
                                          'Photos: this plan names none. They are checked per story by variety/pictures.py.',
                                          'A film counts as made for CEOs only when its title says so.']),
                series=chains, films=[r for r in out if r['kind'] == 'long'], shorts=[r for r in out if r['kind'] != 'long'])

def main():
    a = argparse.ArgumentParser(description=__doc__.split('\n')[0]); a.add_argument('--out', default=PLAN); a = a.parse_args()
    p = build(); open(a.out, 'w', encoding='utf-8').write(json.dumps(p, indent=1, ensure_ascii=False) + '\n'); print(json.dumps(p['summary'], indent=1, ensure_ascii=False))
if __name__ == '__main__': main()
