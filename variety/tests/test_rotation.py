import json, random, unittest
from variety import director as D, rotation as R
from variety.styles import STYLES
def F(e, s, **k): return dict(dict(episode=e, style=s), **k)
class Rotation(unittest.TestCase):
    def has(self, L, part): self.assertTrue(any(part in x for x in L), L)
    def test_registry(self):
        self.assertEqual(set(STYLES), {'documentary', 'editorial', 'people', 'city', 'archive', 'map', 'big_words', 'drawn'})
        for k, v in STYLES.items(): self.assertEqual(v['module'], None if k == 'drawn' else 'v4_' + k); self.assertEqual(v['music'], (k + '_a', k + '_b'))
    def test_good_sequence(self): self.assertEqual(R.problems([F('a', 'documentary'), F('b', 'editorial'), F('c', 'map'), F('d', 'people'), F('e', 'documentary')]), [])
    def test_each_rule(self):
        self.has(R.problems([F('a', 'city'), F('b', 'people'), F('c', 'map'), F('d', 'city')]), 'd uses city again, only 3 after a'); self.has(R.problems([F('a', 'city'), F('b', 'map')]), 'both dark')
        self.assertEqual(R.problems([F('a', 'city'), F('b', 'drawn'), F('c', 'map')]), []); self.has(R.problems([F('a', 'city', music='x'), F('b', 'people', music='x')]), 'same music')
        self.has(R.problems([F('n', 'people'), F('n/short', 'city'), F('n/reel', 'people')]), 'same film and both use people'); self.has(R.problems([F('n', 'big_words')]), 'not for a long'); self.has(R.problems([F('n/reel', 'big_words', ceo=True)]), 'CEOs')
        self.has(R.problems([F('n', 'drawn', topic='A visit to a site')]), 'only for diagrams'); self.has(R.problems([F('n', 'neon')]), 'no style')
    def test_photos(self):
        T = ('city', 'people', 'map', 'archive'); S = [F(f'f{i}', T[i % 4], photos=['p' if i in (0, 20) else f'x{i}']) for i in range(22)]; self.has(R.problems(S), 'f20 shows the photo p again'); S[20]['photos'] = ['y']; S[21]['photos'] = ['p']; self.assertEqual(R.problems(S), [])
        self.has(R.problems([F('a', 'city', photos=['p', 'p'])]), 'used 2 times')
    def test_choose_never_breaks_a_rule(self):
        r = random.Random(1); H = []
        for i in range(120):
            c = R.choose(H, 'long', r.choice(('risk', 'cost', 'SQL tables', 'migration', 'data', '')), episode=f'f{i}'); self.assertEqual(c['breaches'], []); H.append(F(f'f{i}', c['style'], music=c['music']))
        self.assertEqual(R.problems(H), []); self.assertTrue({'documentary', 'editorial', 'people', 'city', 'archive', 'map'} <= {h['style'] for h in H})
    def test_choose_topic_kind_and_ceo(self):
        self.assertEqual(R.choose([], 'long', 'asset management and risk')['style'], 'documentary'); self.assertEqual(R.choose([], 'reel')['style'], 'big_words'); self.assertNotEqual(R.choose([], 'reel', ceo=True)['style'], 'big_words'); self.assertNotEqual(R.choose([], 'long', 'a visit')['style'], 'drawn')
        with self.assertRaises(ValueError): R.choose([], 'poster')
    def test_film_short_and_reel_differ(self):
        H = []
        for e, k in (('n', 'long'), ('n/short', 'short'), ('n/reel', 'reel')): H.append(F(e, R.choose(H, k, 'data', episode=e)['style']))
        self.assertEqual(len({h['style'] for h in H}), 3)
    def test_impossible_is_said(self): self.assertTrue(R.choose([F('z', 'documentary'), F('n', 'map'), F('b', 'city'), F('c', 'people')], 'short', 'visit', episode='z/short')['breaches'])
    def test_plan(self):
        p = json.load(open(R.PLAN, encoding='utf-8')); self.assertEqual(json.loads(json.dumps(R.build())), p); rows = {r['episode']: r for r in p['films'] + p['shorts']}; self.assertEqual(set(rows), set(D.episodes())); found = []
        for c in D.chains(D.episodes()): found += R.order_problems([rows[e] for e in c])
        found += R.own_problems(list(rows.values())); self.assertEqual(bool(found), not p['summary']['hard_rules_hold']); self.assertTrue(set(found) <= set(p['summary']['hard_rule_breaches']))
        old = {r['episode']: r['format'] for k in ('episodes', 'shorts') for r in D.readj(D.PLAN)[k]}; [self.assertEqual(r['format'], STYLES[r['style']]['module'] or old[e]) for e, r in rows.items()]
if __name__ == '__main__': unittest.main()
