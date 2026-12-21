import json, os, sys, tempfile, types, unittest
from unittest import mock
import numpy as np
from variety import check as K, core

class Film:
    """A tiny test format: one label per beat, on a page that moves."""
    label, size, still = 'Work order', 40, False
    def __init__(self, s): self.s = s
    def draw(self, g, t):
        g.clear('#ffffff'); g.text(self.label, 200, 300, self.size); x = 0 if self.still else 200 * t % 1500; g.rect(x, 400, 300, 200, '#1F5FBF')
def words(s): return [(f'word{i}', i * 60 / s.get('wpm', 165), (i + 1) * 60 / s.get('wpm', 165)) for i in range(55)]

class Story(unittest.TestCase):
    def run_story(self, film=Film, **kw):
        m = types.ModuleType('variety.formats.zz_test'); m.make = lambda s, st, size: film(s)
        s = dict(id='t', title='Maximo 7.6.1.2 to DB2', format='zz_test', theme='maximo', beats=[{'on': f'word{i}', 'kind': 'k', 'label': 'Pump 7'} for i in (0, 15, 30, 45)]); s.update(kw)
        with tempfile.TemporaryDirectory() as d, mock.patch.dict(sys.modules, {m.__name__: m}), mock.patch('variety.story.words', words):
            p = os.path.join(d, 's.json'); open(p, 'w').write(json.dumps(s)); return K.story_problems(p)
    def has(self, problems, part): self.assertTrue(any(part in p for p in problems), problems)
    def test_good_story_passes(self): self.assertEqual(self.run_story(), [])
    def test_pace(self): self.has(self.run_story(wpm=130), '130 words per minute'); self.has(self.run_story(wpm=200), 'words per minute')
    def test_gap(self): self.has(self.run_story(beats=[{'on': 'word0', 'kind': 'k'}]), 'add a beat')
    def test_wording(self):
        for bad in ('Boxes appear one by one', 'Pump animates', 'Done (tick)', 'Moving from position two', 'A tidy process grows...'): self.has(self.run_story(beats=[{'on': f'word{i}', 'kind': 'k', 'items': [{'n': bad}]} for i in (0, 15, 30, 45)]), 'production note')
        self.has(self.run_story(title='MAS on Db2'), 'Maximo Application Suite'); self.has(self.run_story(title='MAS on Db2'), 'capitals'); self.has(self.run_story(title='Maximo 7.6 today'), '7.6'); self.has(self.run_story(title='With Flavio'), 'Flavio')
        for fine in ('Map animal shelters', 'Tick the box', 'Camera on the pump'): self.assertEqual(K.wording(fine), [])
    def test_unknown_format_and_words(self): self.has(self.run_story(format='nothing'), 'not available'); self.has(self.run_story(beats=[{'on': 'word0', 'kind': 'k'}, {'on': 'missing', 'kind': 'k'}]), 'not found')
    def test_drawn_text(self):
        self.has(self.run_story(type('S', (Film,), dict(size=24))), 'minimum 34'); self.has(self.run_story(type('L', (Film,), dict(label='one two three four five six seven eight'))), '8 words')
        self.assertEqual(self.run_story(type('I', (Film,), dict(size=24, label='Invented data'))), [])
        class Zoomed(Film):
            def draw(self, g, t): g.clear('#fff000'); g.push(); g.zoom(.5); g.text('Pump', 300, 300, 40); g.pop()
        self.has(self.run_story(Zoomed), '20 px')
        class Broken(Film):
            def draw(self, g, t): raise ValueError('text does not fit')
        self.has(self.run_story(Broken), 'cannot be drawn')
    def test_long_paragraph_counts_as_one_text(self):
        class P(Film):
            def draw(self, g, t): g.clear('#ffffff'); g.para('this is a whole sentence that is read aloud', 100, 100, 300, 40)
        self.has(self.run_story(P), '9 words')

def film(seed, moving=True, n=60, shift=0):
    R = np.random.default_rng(seed); boxes = R.integers(0, 120, (6, 4)); f = np.full((n, 180, 320, 3), 240, np.uint8)
    for i in range(n):
        for k, (x, y, w, h) in enumerate(boxes): x = int(2 * x + (i * 5 * moving if k == 0 else 0)) % 280; f[i, y:y + 15 + h // 4, x:x + 20 + w // 2] = 40 + 30 * k + shift
    return f
class Picture(unittest.TestCase):
    def test_still_time(self):
        self.assertEqual(K.still_share(film(1), '16:9'), 0); self.assertEqual(K.still_share(film(1, False), '16:9'), 1); half = np.concatenate([film(1), film(1, False)]); self.assertAlmostEqual(K.still_share(half, '16:9'), .5, delta=.03)
    def test_caption_band_is_not_change(self):
        f = film(1, False); f[::2, 165:] = 0; self.assertEqual(K.still_share(f, '16:9'), 1)
    def test_likeness(self):
        a, b, c = (K.fingerprint(x, '16:9') for x in (film(1), film(1, shift=8), film(2))); self.assertAlmostEqual(K.likeness(a, a), 1, 2); self.assertGreater(K.likeness(a, b), K.LIMITS['likeness']); self.assertLess(K.likeness(a, c), K.LIMITS['likeness'])
        self.assertTrue(K.picture_report(film(1), '16:9', 'new', {'old': a})['fail']); self.assertFalse(K.picture_report(film(1), '16:9', 'old', {'old': a})['fail'])
    def test_calibration_holds(self):
        P = K.load_prints(); old = [P[f'old:{e}'] for e in ('nt_07', 'nt_22', 'evo_ep03', 'evo_ep09', 'sup_ep03')]
        self.assertTrue(all(K.likeness(a, b) > K.LIMITS['likeness'] for i, a in enumerate(old) for b in old[:i])); self.assertGreater(K.likeness(P['mp4:reel_ep10'], P['mp4:reel_ep01']), K.LIMITS['likeness'])
if __name__ == '__main__': unittest.main()
