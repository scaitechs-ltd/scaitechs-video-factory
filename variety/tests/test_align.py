"""Timing against a made-up recording whose true word times are known (tone bursts), plus one real narration part."""
import os, random, wave
import numpy as np, pytest
from variety import align as A, story as S

SCRIPT = '''<speak><voice name="x"><!-- a comment --><mstts:silence type="Leading-exact" value="400ms"/>
<p>Every asset has a home, and every home has an owner. <break time="350ms"/> The <sub alias="M R I">MRI</sub>'s table keeps the parent key. Nobody
checks it, until a report fails on <phoneme alphabet="ipa" ph="x">Monday</phoneme>.</p><break time="600ms"/><p>So test the hierarchy first: count the rows, compare the
totals and ask who signs. Then load 1,250 records in small batches.</p></voice></speak>'''

@pytest.fixture
def made(tmp_path, monkeypatch):
    monkeypatch.setattr(A, 'CACHE', str(tmp_path / 'cache')); r = random.Random(4); sr = 48000; parts = []; truth = []; T = 0.0
    for part in range(2):
        s = tmp_path / f'{part}.ssml'; s.write_text(SCRIPT, encoding='utf-8'); tok = A.tokens(str(s)); x = [np.zeros(int(.3 * sr))]; t = .3
        for i, k in enumerate(tok):
            d = .13 * k['len'] * r.uniform(.8, 1.2); n = int(d * sr); q = np.arange(n) / sr; x.append(.3 * np.sin(2 * np.pi * 180 * q)); truth.append((k['w'], T + t, T + t + n / sr)); t += n / sr
            p = .9 if k['gap'] > .5 else .7 if k['after'] == A.SENT else .25 if k['after'] in (A.COMMA, A.COLON) else 0
            n = int(p * sr); x.append(np.zeros(n)); t += n / sr
        x = np.concatenate(x); f = tmp_path / f'{part}.wav'
        with wave.open(str(f), 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((x * 32767).astype('<i2').tobytes())
        parts.append(dict(mp3=str(f), ssml=str(s))); T += len(x) / sr
    return dict(audio=parts, speed=1.2), truth, T

def test_words_are_the_spoken_words(made):
    st, _, _ = made; assert [w for w, _, _ in A.words(st)] == 2 * S.spoken(st['audio'][0]['ssml']).split()

def test_known_times(made):
    st, truth, T = made; w = A.words(st); e = [abs(a - x / 1.2) for (_, a, _), (_, x, _) in zip(w, truth)]
    assert np.median(e) < .06 and max(e) < .25
    after = [i + 1 for i, (x, _, _) in enumerate(truth[:-1]) if x[-1] in '.,:' and truth[i + 1][1] - truth[i][2] > .1]
    assert after and max(e[i] for i in after) < .02                       # after a pause the word is exact
    assert abs(w[-1][2] - T / 1.2) < .01 and all(a <= b for _, a, b in w) and all(p[2] <= q[1] + 1e-6 for p, q in zip(w, w[1:]))

def test_trimmed_audio_matches_words(made, tmp_path):
    st, _, T = made; st = dict(st, trim_pauses=True); w = A.words(st); f = A.prepare(st, str(tmp_path / 'v.wav')); x = A.pcm(f, A.SR); d = len(x) / A.SR
    assert abs(d - w[-1][2]) < .03 and d < T / 1.2 - .5
    P = A.pauses(x); assert max(b - a for a, b in P) < .78
    for p, q in zip(w, w[1:]):
        if q[1] - p[2] > .12: assert min(abs(b - q[1]) for _, b in P) < .03

def test_untrimmed_keeps_length(made, tmp_path):
    st, _, T = made; f = A.prepare(st, str(tmp_path / 'v.wav')); assert abs(len(A.pcm(f, A.SR)) / A.SR - T / 1.2) < .03

def test_syllables():
    assert [A.syllables(w) for w in ('asset', 'maintenance', 'API', 'table', '42', 'work.')] == [2, 3, 3, 2, 3, 1]

EP = 'episodes/evo_ep07/{}/EVO_Ep07_Narration_v3.2_part2.{}'
@pytest.mark.skipif(not os.path.exists(os.path.join(S.REPO, EP.format('audio', 'mp3'))), reason='narration not here')
def test_real_part(tmp_path, monkeypatch):
    monkeypatch.setattr(A, 'CACHE', str(tmp_path)); r = A.analyse(EP.format('audio', 'mp3'), EP.format('ssml', 'ssml')); W = r['words']
    ends = [i for i in range(len(W) - 1) if W[i][0][-1] in '.?']; assert len(ends) > 15 and all(W[i + 1][1] - W[i][2] > .2 for i in ends)
    assert A.analyse(EP.format('audio', 'mp3'), EP.format('ssml', 'ssml')) == r      # from the cache
