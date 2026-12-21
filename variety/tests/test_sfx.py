import wave
import numpy as np, pytest
from variety import sfx as X

def story(**k):
    B = [dict(t0=5.0 * i, t1=5.0 * i + 5) for i in range(12)]
    for i, n in zip(range(1, 12, 2), X.MAKERS): B[i]['sfx'] = n
    return dict(dict(id='t', beats=B, total=60.0, words=[('w', 5.0 * i + 1, 5.0 * i + 4) for i in range(12)]), **k)
def read(p): 
    with wave.open(p) as w: assert (w.getframerate(), w.getnchannels()) == (48000, 1); return np.frombuffer(w.readframes(w.getnframes()), '<i2') / 32768
db = lambda v: 20 * np.log10(v + 1e-12)

@pytest.mark.parametrize('name', list(X.MAKERS))
def test_each_sound_is_clean(name):
    for k in range(4):
        y, lead = X.MAKERS[name]((k, name)); assert abs(np.abs(y).max() - 1) < 1e-6 and abs(y[0]) < .01 and abs(y[-1]) < .01 and 0 <= lead < len(y) / X.SR < 1.6 and abs(y.mean()) < .01
    assert not np.array_equal(X.MAKERS[name](('a',))[0], X.MAKERS[name](('b',))[0])

def test_silence_is_none(tmp_path):
    s = story(); [b.pop('sfx', 0) for b in s['beats']]; assert X.track(s, str(tmp_path / 'a.wav')) is None

def test_levels_and_repeatable(tmp_path):
    a, b = (read(X.track(story(), str(tmp_path / n))) for n in ('a.wav', 'b.wav')); assert np.array_equal(a, b) and len(a) == 60 * 48000
    assert -31 < db(np.abs(a).max()) <= X.PEAK + .1

def test_ducked_under_speech(tmp_path):
    f = lambda w: db(np.abs(read(X.track(story(words=w), str(tmp_path / 'a.wav')))).max()); assert f([('w', 59.8, 59.9)]) - f([('w', 0, 60)]) == pytest.approx(6, abs=.3)

def test_never_two_beats_in_a_row_nor_too_close():
    s = story(); [b.update(sfx='tick') for b in s['beats']]; assert len(X.chosen(s)) == 6
    s = story(); [b.update(t0=i * 1.0) for i, b in enumerate(s['beats'])]; t = [h[0] for h in X.chosen(s)]; assert min(np.diff(t)) >= X.MIN_GAP

def test_unknown_names_raise(tmp_path):
    s = story(); s['beats'][1]['sfx'] = 'boing'
    with pytest.raises(ValueError): X.chosen(s)
    with pytest.raises(ValueError): X.track(story(bed='techno'), str(tmp_path / 'a.wav'))

@pytest.mark.parametrize('kind', ['calm', 'pulse'])
def test_bed(kind, tmp_path):
    q = lambda i: read(X.track(dict(story(id=i, bed=kind), beats=[dict(t0=0, t1=60)], words=[('w', 20, 40)]), str(tmp_path / 'a.wav'))); a = q('one'); r = lambda x: db(np.sqrt(np.mean(x ** 2)))
    assert -48 < r(a) < -43 and r(a[8 * 48000:18 * 48000]) > r(a[22 * 48000:38 * 48000]) and abs(a[0]) < 1e-3 and abs(a[-1]) < 1e-3
    assert np.abs(np.diff(a)).max() < .002 and not np.array_equal(a, q('two'))
