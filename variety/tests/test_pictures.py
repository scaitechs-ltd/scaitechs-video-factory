import json, os, sys, tempfile, types, unittest
from unittest import mock
from variety import check as K, pictures as P, story as S
def rec(i, **k): return dict(dict(id=i, file=i + '.jpg', kind='photo', people='none', place=False, title='A pump', licence='Pexels', px=[1920, 1280], sample_only=False), **k)
END = dict(kind='end', version='4.0', date='December 2026')
def reel(**k):
    lib = [rec('a', people='back'), rec('b', place=True), rec('c'), rec('d'), rec('v', kind='clip'), rec('w', file='w.mp4')]
    return lib, dict(dict(id='r', title='t', length='reel', size='9:16', beats=[dict(kind='list', photos=['a', 'b']), dict(kind='list', photos=['c', 'd']), dict(kind='list', clips=['v', 'w']), dict(END)]), **k)
class Pictures(unittest.TestCase):
    def has(self, L, part): self.assertTrue(any(part in x for x in L), L)
    def one(self, r, recent=(), drawn=None, **beat): return P.problems(dict(id='s', sample=True, length='reel', beats=[dict(dict(kind='title', photo=r['id']), **beat), dict(END)]), recent, [r], drawn)
    def test_good_reel(self): lib, s = reel(); self.assertEqual(P.problems(s, (), lib), [])
    def test_counts(self):
        lib, s = reel(length='long'); x = P.problems(s, (), lib); [self.has(x, y) for y in ('4 real pictures, a long film needs 14', '1 with people', '1 with a city', '2 moving clips, a long film needs 5')]; self.assertEqual(P.problems(dict(s, sample=True), (), lib), [])
    def test_ai_face_is_the_human_of_a_reel_only(self):
        lib, s = reel(); lib[0] = rec('a', kind='ai_people', people='face', licence='AI-generated'); s['beats'][0]['label'] = P.AI_LABEL; self.assertEqual(P.problems(s, (), lib), ['3 real pictures, a reel film needs 4'])
        self.has(P.problems(dict(s, length='short'), (), lib), '0 with people')
    def test_licence_and_size(self):
        for l in ('CC0', 'Public domain', 'Pexels', 'Pixabay', 'Unsplash'): self.assertEqual(self.one(rec('p', licence=l)), [], l)
        for l in ('CC BY-SA 4.0', 'CC BY-NC', 'Getty', 'AI-generated'): self.has(self.one(rec('p', licence=l)), 'licence')
        self.has(self.one(rec('p', licence=None)), 'no licence'); self.has(self.one(rec('p', px=[1920, 1079])), '1079 px'); r = rec('p', licence='CC BY 4.0', author='Jo Doe'); self.has(self.one(r), 'must be shown'); self.assertEqual(self.one(r, credit='Photo: Jo Doe, CC BY 4.0'), []); self.has(self.one(rec('p', licence='CC BY')), 'name of the author')
    def test_sample_only(self): lib, s = reel(); lib[0]['sample_only'] = True; self.has(P.problems(s, (), lib), 'samples only'); self.assertEqual(P.problems(dict(s, sample=True), (), lib), [])
    def test_people(self):
        for w in ('back', 'far', 'side'): self.assertEqual(self.one(rec('p', people=w), text='Testing with users'), [])
        self.has(self.one(rec('p', people='face')), 'without face_ok'); ok = rec('p', people='face', face_ok=True); self.assertEqual(self.one(ok, text='Training day'), [])
        for t in ('The upgrade failed', 'A costly mistake', 'Data breach', 'Cost overrun', 'Illness', 'Crime'): self.has(self.one(ok, text=t), 'recognisable person'); self.assertEqual(self.one(rec('p', people='back'), text=t), [])
        for t in ('Our engineers', 'Meet Anna', 'Anna Smith, Planner', 'Our client'): self.has(self.one(ok, text=t), 'must not be introduced')
        self.has(self.one(ok, name='Anna'), 'must not be introduced'); self.has(self.one(ok, text='An invented story'), 'invented story')
    def test_narration_counts_as_words(self): s = dict(id='s', sample=True, length='reel', words=[('failure', 1, 2)], beats=[dict(kind='title', photo='p', t0=0, t1=3), dict(END, t0=3, t1=5)]); self.has(P.problems(s, (), [rec('p', people='side')]), "'failure'")
    def test_never(self):
        for k in (dict(minors=True), dict(uniform='police'), dict(title='Children at school'), dict(title='Soldier with laptop')): self.has(self.one(rec('p', **k)), 'children, patients')
        self.has(self.one(rec('p', note='Train with a logo')), 'a brand'); self.has(self.one(rec('p', logo=True)), 'a brand'); self.has(self.one(rec('p', note='no logos, child in front')), 'children')
        for n in ('No logos.', 'no children, patients or logos', 'Logo blurred', 'Navy blue helmet'): self.assertEqual(self.one(rec('p', note=n)), [], n)
    def test_ai_label(self):
        r = rec('p', kind='ai_people', people='face', licence='AI-generated'); self.has(self.one(r), 'must be on screen'); self.assertEqual(self.one(r, label=P.AI_LABEL), []); self.has(self.one(r, label='AI people'), 'must be on screen')
        end = {'Version 4.0', 'December 2026'}; self.assertEqual(self.one(r, drawn={'all': end, 'end': end, 0: {P.AI_LABEL}}), []); self.has(self.one(r, drawn={'all': end, 'end': end, 0: set()}, label=P.AI_LABEL), 'must be on screen')
    def test_repeats(self):
        lib, s = reel(); s['beats'][2]['photo'] = 'a'; self.has(P.problems(s, (), lib), 'used 2 times'); lib, s = reel(); s['beats'][1]['photos'].append('a'); self.assertEqual(P.problems(s, (), lib), [])       # stays on screen
        r = rec('p', person='x1', people='back'); old = [dict(id='o', photos=['p'], date='2026-11-20')]; self.has(self.one(r, old), '1 films ago'); self.assertEqual(self.one(r, old + [dict(id=f'n{i}') for i in range(20)]), [])
        q = [rec(i, person='x1', people='back') for i in 'pqr']; s = dict(id='s', date='2026-12-30', sample=True, length='reel', beats=[dict(kind='title', photo='r'), dict(END)]); two = [dict(id='1', photos=['p'], date='2026-12-01'), dict(id='2', photos=['q'], date='2026-12-02')]
        self.has(P.problems(s, two, q), 'person x1'); two[0]['date'] = '2026-08-01'; self.assertEqual(P.problems(s, two, q), [])
    def test_end_card(self):
        e = lambda b, **k: P.end_problems(dict(beats=[b]), **k); self.assertEqual(e(END), []); self.assertEqual(e(dict(kind='end', version='4.0', month='May', year=2027)), []); self.has(e(dict(kind='list')), 'last beat'); self.has(e(dict(END, version='3.2')), '4.0'); self.has(e(dict(END, date='2026')), 'month'); self.has(e(END, drawn=dict(end={'Version 4.0'})), 'does not show')
    def test_unknown_picture(self): self.has(self.one(rec('p'), photo='zz'), 'zz is not in')

class Film:
    label, size = P.AI_LABEL, 24
    def __init__(self, s): self.s = s
    def draw(self, g, t):
        g.clear('#ffffff'); g.rect(200 * t % 900, 400, 300, 200, '#1F5FBF')
        if t < 4: g.text(self.label, 100, 300, self.size)
        else: g.text('Version 4.0', 100, 300, 60); g.text('December 2026', 100, 500, 60)
class Connected(unittest.TestCase):
    def run_story(self, film=Film, **kw):
        m = types.ModuleType('variety.formats.v4_test'); m.make = lambda s, st, size: film(s); L = [rec('p', kind='ai_people', people='side', licence='AI-generated', sample_only=True)]
        s = dict(id='t', title='Testing with users', format='v4_test', theme='maximo', size='9:16', length='reel', sample=True, total=8, beats=[dict(kind='title', at=0, photo='p'), dict(END, at=4)]); s.update(kw)
        with tempfile.TemporaryDirectory() as d, mock.patch.dict(sys.modules, {m.__name__: m}), mock.patch.object(P, 'load', lambda *a: L), mock.patch.object(P, 'recent_films', lambda *a: []):
            p = os.path.join(d, 's.json'); open(p, 'w').write(json.dumps(s)); return K.story_problems(p)
    def test_sample_without_audio_passes(self): self.assertEqual(self.run_story(), [])
    def test_real_film_does_not(self): x = self.run_story(sample=False); self.assertTrue(any('words per minute' in y for y in x) and any('samples only' in y for y in x) and any('real pictures' in y for y in x), x)
    def test_label_not_drawn(self): self.assertTrue(any('must be on screen' in x for x in self.run_story(type('N', (Film,), dict(label='Testing', size=60)))))
    def test_other_formats_are_left_alone(self):
        with mock.patch.object(P, 'problems', side_effect=AssertionError): self.assertTrue(self.run_story(format='zz_unknown'))
    def test_small_texts(self):
        for s in (P.AI_LABEL, 'www.scaitechs.com', 'Real photo', 'Photo: Jo Doe, Wikimedia Commons, licence CC BY 4.0', 'General information, not professional advice'):
            r = lambda q: K.judge_texts({s: dict(size=q, seen=2, small=2, cut=0, first=0, mono=False)}, '9:16')[0]; self.assertEqual(r(22), [], s); self.assertTrue(r(20), s)
        self.assertTrue(K.judge_texts({'Working': dict(size=24, seen=2, small=2, cut=0, first=0, mono=False)}, '9:16')[0])
    def test_timed(self):
        def go(**k): s = dict(dict(beats=[dict(at=0), dict(at=2.5)], total=6), **k); f = tempfile.NamedTemporaryFile('w', suffix='.json', delete=False); json.dump(s, f); f.close(); self.addCleanup(os.remove, f.name); return S.load(f.name)
        s = go(audio=[]); self.assertEqual([(b['t0'], b['t1']) for b in s['beats']], [(0, 2.5), (2.5, 6)]); self.assertEqual((s['total'], s['words'], s['audio']), (6, [], []))
        for bad in (dict(total=2), dict(total=None), dict(beats=[dict(at=3), dict(at=1)]), dict(beats=[dict(at=0), dict()])):
            with self.assertRaises(ValueError): go(**bad)
if __name__ == '__main__': unittest.main()
