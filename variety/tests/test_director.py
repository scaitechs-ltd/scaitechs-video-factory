import json, os, unittest
from collections import Counter
from variety import core, director as D
N = 6
class Director(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.fit, cls.L = D._looks(N); cls.near, cls.own = D.edges(sorted(cls.fit))
    def test_every_listed_film_has_two_known_formats(self):
        for e in D.episodes():
            f = [x['format'] for x in self.fit[e]['formats']]; self.assertEqual(len(set(f)), 2, e); self.assertTrue(all(x['why'] for x in self.fit[e]['formats']))
            self.assertTrue(all(x in D.FORMATS and x.startswith('short_') == ('/' in e) for x in f), e)
    def test_neighbours_never_share(self):
        self.assertIn(('a2_nt18', 'nt_19'), self.near); self.assertIn(('evo_ep07', 'evo_ep08'), self.near); self.assertIn(('a2_int_ep00', 'a2_int_video01'), self.near)
        for k, l in enumerate(self.L): self.assertEqual(D.clashes(l, self.near | self.own), [], f'edition {k + 1}')
    def test_next_edition_changes_everything(self):
        for a, b in zip(self.L, self.L[1:]):
            for e in a:
                for k in ('format', 'ground', 'opening'): self.assertNotEqual(a[e][k], b[e][k], e)
    def test_balanced(self):
        for l in self.L:
            c = Counter(v['format'] for e, v in l.items() if '/' not in e); self.assertEqual(len(c), 8); self.assertLessEqual(max(c.values()), 12)
            g = Counter(v['ground'] for v in l.values()); self.assertEqual(set(g), set(core.GROUNDS)); self.assertLessEqual(max(g.values()) - min(g.values()), 8)
    def test_same_answer_every_time(self):
        D._looks.cache_clear(); a = D.plan_for('evo_ep06', 2); D._looks.cache_clear(); self.assertEqual(a, D.plan_for('evo_ep06', 2))
        self.assertTrue({'format', 'theme', 'ground', 'opening'} <= set(a)); self.assertIn(a['theme'], core.THEMES); self.assertTrue(155 <= a['target_wpm'] <= 185)
    def test_white_text_only_on_readable_grounds(self):
        for e, v in self.L[0].items(): self.assertGreaterEqual(D.contrast(D.theme_of(e), v['ground']), 4.5, e)
    def test_length(self):
        self.assertEqual(D.length(900, 165, 6.5)['action'], 'keep'); self.assertEqual(D.length(1400, 165, 6.5)['parts'], 1); self.assertEqual(D.length(2000, 165, 6.5)['parts'], 2)
    def test_unknown_film(self):
        with self.assertRaises(KeyError): D.plan_for('nothing_here', 1)
    def test_plan_file(self):
        p = json.load(open(D.PLAN, encoding='utf-8')); self.assertEqual([r['episode'] for r in p['episodes'] + p['shorts']], [e for e in D.episodes() if '/' not in e] + [e for e in D.episodes() if '/' in e])
        for r in p['episodes']: self.assertEqual(r['format'], self.L[p['edition'] - 1][r['episode']]['format'])
if __name__ == '__main__': unittest.main()
