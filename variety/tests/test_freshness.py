import datetime, unittest
from variety import freshness as F
D = datetime.date(2026, 12, 29)
class T(unittest.TestCase):
    def test_rules(self):
        st = {'a': dict(look_at='2026-12-20', edition=1), 'b': dict(look_at='2026-12-10', edition=2), 'c': dict(look_at='2026-12-20', edition=1), 'd': dict(look_at='2026-12-20', edition=1)}
        fd = {'a': [('HIGH', '2026-12-25', 'x')], 'c': [('MED', '2026-12-25', 'y')], 'd': [('HIGH', '2026-12-01', 'old')]}
        r = {x['episode']: x for x in F.queue(['a', 'b', 'c', 'd', 'e', 'bsad_ep01'], st, fd, D)}
        self.assertEqual({k: v['action'] for k, v in r.items()}, dict(a='CONTENT', b='LOOK', c='LIGHT', d='NONE', e='LOOK'))
        self.assertEqual((r['b']['edition'], r['c']['edition'], r['e']['edition']), (3, 1, 1))
    def test_limit(self): self.assertEqual(sum(x['this_run'] for x in F.queue([f'e{i}' for i in range(40)], {}, {}, D, 10)), 10)
if __name__ == '__main__': unittest.main()
