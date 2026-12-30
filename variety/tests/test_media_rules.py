"""The people rule in the two stock-media tools. No network: the model and the picture site are replaced."""
import csv, json, os, sys, tempfile, unittest
from unittest import mock
from variety import story as S
sys.path.insert(0, os.path.join(S.REPO, 'tools'))
import media_fill as M, media_vision_qc as Q
PX = 'Pixabay Content License'
def v(**k): return dict(dict(people='none', minors=False, uniform='none', logo=False, mood_ok=True, relevance=.9), **k)
def hit(i, tags='pump'): return dict(id=f'pixabay_{i}', page=f'https://example.org/{i}', dl=str(i), thumb='t', tags=tags, author='a', ext='jpg', kind='photo')
def cue(n, **k): return dict(dict(episode='nt_01', series='nt', cue=f'c{n}', kind='photo', queries=[f'q{n}'], want='photo', text='', override=False, negative=False), **k)
class Rule(unittest.TestCase):
    def test_people(self):
        for p in ('none', 'back', 'far', 'side'): self.assertTrue(Q.passes(v(people=p)), p)
        self.assertFalse(Q.passes(v(people='face'))); self.assertTrue(Q.passes(v(people='face'), licence=PX)); self.assertFalse(Q.passes(v(people='face'), licence='CC BY 4.0'))
        for p in ('face', 'side'): self.assertEqual(Q.reject_reason(v(people=p), licence=PX, negative=True), 'negative_cue')
        for p in ('none', 'back', 'far'): self.assertTrue(Q.passes(v(people=p), negative=True))
    def test_never(self):
        for k, x in (('minors', True), ('uniform', 'police'), ('uniform', 'military'), ('uniform', 'patient'), ('logo', True), ('mood_ok', False), ('relevance', .4)): self.assertFalse(Q.passes(v(**{k: x}), licence=PX), k)
        self.assertFalse(Q.passes(None))
    def test_answers(self):
        self.assertEqual(Q.read_answer(v(people='Back')), v(people='back')); self.assertFalse(Q.passes(Q.read_answer(dict(relevance=1)), licence=PX)); self.assertEqual(Q.read_answer(v(people='crowd'))['people'], 'face')
    def test_old_answers_are_not_used(self):
        import hashlib; self.assertNotEqual(Q.VisionQC.ck('a', 'Q'), hashlib.sha1(b'a|q').hexdigest()); self.assertEqual(Q.VisionQC.ck('a', 'Q'), Q.VisionQC.ck('a', 'q'))
    def test_prompt(self): [self.assertIn(f'- {k}:', Q.PROMPT) for k in M.VERDICT]
    def test_tags(self):
        for t in ('engineer, helmet, worker', 'woman, office, meeting', 'portrait, man'): self.assertTrue(M.clean(t), t); self.assertFalse(M.usable(t, None, .5, False)); self.assertTrue(M.usable(t, v(people='side'), .5, False))
        for t in ('children, school', 'patient, bed', 'police, car', 'military', 'apple, laptop'): self.assertFalse(M.clean(t), t)
        self.assertTrue(M.usable('pump, pipe', None, .5, True))
class FakeVision:
    """Answers from a table; whatever is missing stays unchecked."""
    table = {}
    def __init__(self, *a, **k): self.calls = self.failed_calls = 0; self.model = 'fake'; self.errors = []; self.seen = []
    def get(self, i, q): return self.table.get(i) if i in self.seen else None
    def check(self, items): self.seen += [x['id'] for x in items]; return 0
class Fill(unittest.TestCase):
    def run_fill(self, cues, hits, table, *args, prepare=None):
        with tempfile.TemporaryDirectory() as d:
            out = os.path.join(d, 'out'); prepare and prepare(out); FakeVision.table = table; env = dict(PIXABAY_API_KEY='x', GEMINI_API_KEY='x')
            with mock.patch.dict(os.environ, env), mock.patch.object(M, 'collect_cues', lambda: cues), mock.patch.object(M, 'hits_for', lambda px, q, k: hits.get(q, [])), mock.patch.object(M, 'fetch', lambda u, **k: b'x'), \
                 mock.patch.object(M, 'contact_sheets', lambda *a: []), mock.patch.object(Q, 'VisionQC', FakeVision), mock.patch('builtins.print'), mock.patch.object(sys, 'argv', ['x', '--out', out, '--cache', os.path.join(d, 'c'), *args]):
                self.assertEqual(M.main(), 0)
            rows = list(csv.DictReader(open(os.path.join(out, 'manifest.csv'), encoding='utf-8'))); self.assertEqual(list(rows[0]), M.FIELDS); return {r['cue']: r for r in rows}, json.load(open(os.path.join(out, 'summary.json')))
    def test_fill(self):
        r, s = self.run_fill([cue(1), cue(2, negative=True), cue(3), cue(4)], {'q1': [hit(1)], 'q2': [hit(2), hit(3)], 'q3': [hit(4)], 'q4': [hit(5, 'worker')]}, {'pixabay_1': v(people='face'), 'pixabay_2': v(people='face'), 'pixabay_3': v(people='back'), 'pixabay_4': v(minors=True)})
        self.assertEqual((r['c1']['file'], r['c1']['people']), ('media/pixabay_1.jpg', 'face')); self.assertEqual((r['c2']['file'], r['c2']['negative_cue']), ('media/pixabay_3.jpg', 'yes')); self.assertEqual(r['c3']['status'], 'fallback_drawn')
        self.assertEqual(r['c4']['status'], 'fallback_drawn'); self.assertEqual(s['ai_rejected_candidates'], dict(negative_cue=1, minors=1))       # c4: people, not seen by the check
    def test_qc_only_asks_old_rows_again(self):
        def prepare(out):
            os.makedirs(os.path.join(out, 'media')); old = ['file', 'source_url', 'licence', 'query', 'tags', 'episode', 'cue', 'series', 'kind', 'author', 'status', 'face', 'logo', 'relevance', 'ai_checked', 'reuse_global', 'note']
            with open(os.path.join(out, 'manifest.csv'), 'w', newline='') as f:
                w = csv.DictWriter(f, old); w.writeheader()
                for n in (1, 2): open(os.path.join(out, f'media/pixabay_{n}.jpg'), 'w').close(); w.writerow(dict(file=f'media/pixabay_{n}.jpg', licence=PX, query=f'q{n}', episode='nt_01', cue=f'c{n}', series='nt', kind='photo', status='matched', face='False', logo='False', relevance='0.9', ai_checked='yes'))
        r, s = self.run_fill([cue(1), cue(2)], {'q1': [hit(1)], 'q2': [hit(2), hit(3)]}, {'pixabay_1': v(people='side'), 'pixabay_2': v(logo=True), 'pixabay_3': v()}, '--qc-only', prepare=prepare)
        self.assertEqual((r['c1']['file'], r['c1']['people']), ('media/pixabay_1.jpg', 'side')); self.assertEqual(r['c2']['file'], 'media/pixabay_3.jpg'); self.assertEqual(s['qc_only']['rejected'], dict(logo=1))
    def test_dry_run(self):
        with mock.patch.object(M, 'collect_cues', lambda: [cue(1, negative=True)]), mock.patch.object(sys, 'argv', ['x', '--dry-run']), mock.patch('urllib.request.urlopen', side_effect=AssertionError), mock.patch('builtins.print') as p: self.assertEqual(M.main(), 0)
        self.assertTrue(any('no recognisable people' in str(c) for c in p.call_args_list))
if __name__ == '__main__': unittest.main()
