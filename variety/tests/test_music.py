"""Numbers only: these tests cannot say whether the music is pleasant. Nobody has listened to it here."""
import os, subprocess, sys, wave
import numpy as np, pytest
from variety import music as M, render as R, styles
IDS = list(M.PIECES); db = lambda v: 20 * np.log10(v + 1e-12)

@pytest.fixture(scope='module')
def tracks(): return {k: M.render(k, 40) for k in IDS}
def spectrum(y):
    """Share of the power in third-octave bands, in dB, without the mean."""
    p = np.abs(np.fft.rfft(y.mean(1))) ** 2; f = np.fft.rfftfreq(len(y), 1 / M.SR); e = 40 * 2 ** (np.arange(28) / 3); s = np.array([p[(f >= a) & (f < b)].sum() for a, b in zip(e, e[1:])]); return np.maximum(10 * np.log10(s / s.sum() + 1e-12), -50)

def test_two_pieces_for_every_style():
    assert len(IDS) == 16 and sorted(IDS) == sorted(m for s in styles.STYLES.values() for m in s['music']) == sorted(f'{s}_{x}' for s in styles.STYLES for x in 'ab')
@pytest.mark.parametrize('k', IDS)
def test_clean_signal(tracks, k):
    y = tracks[k]; assert y.shape == (40 * M.SR, 2) and y.dtype == np.float32 and np.isfinite(y).all()
    assert -3.1 < db(np.abs(y).max()) < -2.9 and np.abs(y.mean(0)).max() < .002 and np.abs(y[[0, -1]]).max() < 1e-3
    c = M.cycle(k); inside = np.abs(np.diff(c, axis=0)).max(); assert np.abs(c[0] - c[-1]).max() <= inside and inside < .45          # the seam is no worse than the music
    q = [db(np.sqrt((x ** 2).mean())) for x in np.array_split(c, 8)]; assert max(q) - min(q) < 9 and min(q) > -30                   # no hole, no sudden loud part
@pytest.mark.parametrize('name', 'guitar pizz bass piano keys pad strings marimba synth bell low stab kick iron'.split())
def test_no_clicks_in_an_instrument(name):
    """A click is a bend of the curve within one sample; the noise drums are left out, they are nothing but bends."""
    for m in (38, 43, 50, 57, 64, 69):
        y = getattr(M, name)(m, 1.0); assert np.abs(np.diff(y, 2)).max() < .13 and abs(y[0]) < 1e-3 and abs(y[-1]) < 1e-3, m
@pytest.mark.parametrize('k', IDS)
def test_no_clicks(k): assert np.abs(np.diff(M.cycle(k).mean(1), 2)).max() < (.35 if k.startswith('big_words') else .15)
def test_all_different(tracks):
    P = M.PIECES; assert len({p['bpm'] for p in P.values()}) == 16 and len({(p['key'], p['beats']) for p in P.values()}) == 16
    S = {k: spectrum(y) for k, y in tracks.items()}
    for i, a in enumerate(IDS):
        for b in IDS[i + 1:]: assert np.abs(S[a] - S[b]).mean() > 2, (a, b)
def test_same_every_time():
    a = M.render('drawn_a', 5); M.cycle.cache_clear(); assert np.array_equal(a, M.render('drawn_a', 5))
    code = "import hashlib; from variety import music as M; print(hashlib.md5(M.render('drawn_a', 5).tobytes()).hexdigest())"; import hashlib
    assert subprocess.check_output([sys.executable, '-c', code], cwd=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), text=True).strip() == hashlib.md5(a.tobytes()).hexdigest()
@pytest.mark.parametrize('sec', [.5, 3, 130.25])
def test_any_length(sec): assert len(M.render('drawn_b', sec)) == round(sec * M.SR)
def test_unknown_piece():
    with pytest.raises(ValueError): M.render('nothing', 3)
def test_track_level(tmp_path):
    p = M.track('map_a', 12, str(tmp_path / 'x.wav'), lufs=-34)
    with wave.open(p) as w: assert (w.getframerate(), w.getnchannels(), w.getnframes()) == (48000, 2, 12 * 48000); y = np.frombuffer(w.readframes(w.getnframes()), '<i2').reshape(-1, 2) / 32768
    assert M.loudness(y) == pytest.approx(-34, abs=.3)

def test_film_sound(tmp_path, monkeypatch):
    base = str(tmp_path / 'f'); B = [dict(t0=0., t1=6.)]; s = dict(id='t', beats=B, total=6.0, words=[], audio=[])
    assert R.sound(s, base, 0, 6) == ([], '', [])
    def mixed(s):
        more, graph, tmp = R.sound(s, base, 0, 6); out = str(tmp_path / 'o.wav'); subprocess.check_call(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', 'color=s=16x16:d=6'] + more + ['-filter_complex', graph, '-map', '[a]', out])
        with wave.open(out) as w: return more, graph, w.getnframes() / w.getframerate(), np.frombuffer(w.readframes(w.getnframes()), '<i2').reshape(-1, w.getnchannels()) / 32768
    more, graph, sec, y = mixed(dict(s, music='big_words_a')); assert len(more) == 2 and 'concat' not in graph and sec == pytest.approx(6, abs=.05) and -24 < M.loudness(y) < -17
    voice = M.track('people_a', 6, str(tmp_path / 'voice.wav')); from variety import align; monkeypatch.setattr(align, 'voice_lufs', lambda s: -18.0)
    more, graph, sec, y = mixed(dict(s, audio=[dict(mp3=voice)], music='city_a')); assert len(more) == 4 and 'amix=inputs=2:duration=first' in graph and sec == pytest.approx(6, abs=.05)
    with wave.open(base + '.music.wav') as w: assert M.loudness(np.frombuffer(w.readframes(w.getnframes()), '<i2').reshape(-1, 2) / 32768) == pytest.approx(-18 + M.UNDER_VOICE_DB, abs=.3)
