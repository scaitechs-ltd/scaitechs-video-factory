"""Original sound effects and a very quiet bed, made with numpy only (no samples, no melodies).

A beat may carry   "sfx": "whoosh"   or   "sfx": {"name": "keys", "at": 0.4, "gain": -3}
    at = seconds after the beat starts, gain = dB on top of the normal level (0 to -12)
The story may carry   "bed": "calm" | "pulse" | "none"   (default none)

    whoosh  something travels        tick   an item is ticked or counted     thud  something lands
    page    a sheet turns            keys   somebody types                   chime a check passes
    error   a check fails            rise   leads INTO the beat (0.9 s before it)

track(story, out_wav) -> out_wav, or None when the story asks for no sound. The file is 48 kHz mono, as long as the film
(story["total"]), and is meant to be added to the untouched narration before the final loudness step: levels are set
from the measured loudness of that narration, so that after -14 LUFS an effect peaks near -26 dBFS in a pause and about
6 dB lower under speech. Never two beats in a row and never closer than MIN_GAP: see chosen(). Every variation
(pitch, length, noise) comes from core.rnd, so a render is repeatable and two films do not share the same set."""
import math, os, wave
import numpy as np
from variety import core

SR = 48000
PEAK, DUCK, BED_RMS, BED_DUCK, VOICE = -26.0, -6.0, -45.0, -3.0, -14.0      # dBFS / dB / dBFS / dB / LUFS after mastering
MIN_GAP = 3.0

def _rng(*k): return np.random.default_rng(int(core.rnd(*k) * 2 ** 32))
def _t(d): return np.arange(int(d * SR)) / SR
def _env(n, a, r):
    """1 with raised-cosine ends of a and r seconds: nothing starts or stops with a step."""
    e = np.ones(n, np.float32); a, r = (max(2, min(int(x * SR), n // 2)) for x in (a, r)); e[:a] = .5 - .5 * np.cos(np.pi * np.arange(a) / a); e[-r:] *= .5 + .5 * np.cos(np.pi * np.arange(1, r + 1) / r); return e
def _noise(d, centre, width, seed, floor=0.0):
    """Noise through a moving band: centre(p) in Hz for p = 0..1, width in octaves (bell shaped)."""
    N, H = 1024, 256; n = int(d * SR); r = np.random.default_rng(seed); x = r.standard_normal(n + 2 * N); y = np.zeros(n + 2 * N); w = np.sqrt(np.hanning(N + 1)[:N]); f = np.maximum(np.fft.rfftfreq(N, 1 / SR), 20)
    for i in range(0, n + N, H):
        c = centre(min(1, max(0, (i - N / 2) / max(n, 1)))); y[i:i + N] += w * np.fft.irfft(np.fft.rfft(x[i:i + N] * w) * np.exp(-.5 * (np.log2(f / c) / width) ** 2), N)
    return y[N:N + n]
def _unit(y): return y / max(1e-9, np.abs(y).max())

# Each maker returns (samples with peak 1, seconds from its start to the moment that belongs on the beat).
def whoosh(k):
    d = .5 + .2 * core.rnd(k, 'd'); hi = 1500 + 900 * core.rnd(k, 'f'); y = _noise(d, lambda p: 320 + hi * math.sin(math.pi * p ** .8) ** 2, .55, _rng(k, 'n')); p = _t(d) / d
    return _unit(y * np.sin(np.pi * p ** .75) ** 2 * _env(len(y), .02, .05)), d * .4
def tick(k):
    t = _t(.07); f = 1500 + 500 * core.rnd(k, 'f'); y = np.sin(2 * np.pi * f * t) * np.exp(-t / .009) + .35 * np.sin(2 * np.pi * f * 2.42 * t) * np.exp(-t / .004); return _unit(y * _env(len(t), .0015, .02)), .001
def thud(k):
    t = _t(.32); f0 = 92 + 20 * core.rnd(k, 'f'); ph = 2 * np.pi * (f0 * t + 70 * .03 * (1 - np.exp(-t / .03))); y = np.sin(ph) * np.exp(-t / .075) + .45 * np.sin(2 * ph) * np.exp(-t / .05) + .12 * _unit(_noise(.32, lambda p: 420, .7, _rng(k, 'n'))) * np.exp(-t / .02)
    return _unit(y * _env(len(t), .004, .08)), .006
def page(k):
    d = .38 + .1 * core.rnd(k, 'd'); y = _noise(d, lambda p: 1700 + 2300 * p, .7, _rng(k, 'n')); p = _t(d) / d; r = _rng(k, 'flutter'); q = np.interp(p, np.linspace(0, 1, 22), .55 + .45 * r.random(22))
    return _unit(y * q * (np.exp(-((p - .3) / .16) ** 2) + .75 * np.exp(-((p - .72) / .1) ** 2)) * _env(len(y), .02, .06)), d * .3
def keys(k):
    r = _rng(k, 'n'); n = int(r.integers(4, 7)); at = np.cumsum(np.r_[.004, r.uniform(.075, .15, n - 1)]); y = np.zeros(int((at[-1] + .12) * SR)); t = _t(.06)
    for i, a in enumerate(at):
        s = int(a * SR); hit = .7 * _unit(_noise(.06, lambda p: 1500 + 500 * r.random(), .6, _rng(k, i))) * np.exp(-t / .008) + .5 * np.sin(2 * np.pi * (260 + 60 * r.random()) * t) * np.exp(-t / .014); y[s:s + len(t)] += hit * _env(len(t), .002, .02) * r.uniform(.6, 1)
    return _unit(y), .004
def chime(k):
    t = _t(1.3); f = 494 * 2 ** (core.rnd(k, 'f') * .5); y = sum(a * np.sin(2 * np.pi * f * m * t) * np.exp(-t / q) for m, a, q in ((1, 1, .34), (1.5, .55, .28), (2.76, .16, .12), (4.1, .06, .06))); return _unit(y * _env(len(t), .006, .35)), .006
def error(k):
    f = 176 + 30 * core.rnd(k, 'f'); y = np.zeros(int(.5 * SR)); t = _t(.19)
    for i, m in enumerate((1, .9)):
        s = int(i * .17 * SR); y[s:s + len(t)] += (np.sin(2 * np.pi * f * m * t) + .4 * np.sin(4 * np.pi * f * m * t) + .15 * np.sin(6 * np.pi * f * m * t)) * _env(len(t), .012, .09)
    return _unit(y * _env(len(y), .002, .02)), .012
def rise(k):
    d = 1.0; t = _t(d); p = t / d; f0 = 170 + 50 * core.rnd(k, 'f'); y = _unit(_noise(d, lambda q: 350 + 2100 * q * q, .5, _rng(k, 'n'))) + .35 * np.sin(2 * np.pi * f0 * (t + .5 * t * t)); return _unit(y * p ** 2 * _env(len(y), .05, .1)), .9
MAKERS = dict(whoosh=whoosh, tick=tick, thud=thud, page=page, keys=keys, chime=chime, error=error, rise=rise)
TRIM = dict(whoosh=-2, tick=-1, thud=0, page=-3, keys=-3, chime=-3, error=-6, rise=-4)      # dB: long or bright sounds seem louder than their peak

# ---------- placing ----------
def chosen(story):
    """[(time, name, gain dB, key)]: the sounds that will be heard. Later ones too close to an earlier one are dropped."""
    out = []; last_i = last_t = -99.0
    for i, b in enumerate(story['beats']):
        x = b.get('sfx')
        if not x or x == 'none': continue
        x = {'name': x} if isinstance(x, str) else x
        if x.get('name') not in MAKERS: raise ValueError(f"beat {i}: unknown sfx {x.get('name')!r}; use one of {', '.join(MAKERS)}")
        t = b['t0'] + float(x.get('at', 0)); g = min(0.0, max(-12.0, float(x.get('gain', 0))))
        if t >= story['total'] - .2 or i == last_i + 1 or t - last_t < MIN_GAP: continue
        out.append((t, x['name'], g, (story.get('id', ''), i, x['name']))); last_i, last_t = i, t
    return out

def speech(story, n):
    """0..1 per sample: 1 while somebody speaks, with 0.12 s soft edges (starts to fall before the word does)."""
    r = 200; m = np.zeros(n * r // SR + 2, np.float32); W = story.get('words') or []
    for _, a, b in W: m[int(a * r):int(math.ceil(b * r))] = 1
    m = np.convolve(np.pad(m, 24, 'edge'), np.hanning(49) / np.hanning(49).sum(), 'valid') if len(W) else m + 1
    return lambda i, j: np.interp(np.arange(i, j) * r / SR, np.arange(len(m)), m).astype(np.float32)

def bed(kind, story, n):
    """Slow open chords. No tune: each chord is a root, its fifth and two neighbours from one scale, in random order."""
    k = story.get('id') or story.get('title', ''); root = 98 * 2 ** (core.rnd(k, 'root') * 7 // 1 / 12); scale = (0, 2, 5, 7, 9) if core.rnd(k, 'mode') < .5 else (0, 3, 5, 7, 10)
    y = np.zeros(n, np.float32); step = 7 + 4 * core.rnd(k, 'step'); over = 3.0; i = 0; r = _rng(k, 'bed'); T = n / SR; deg = 0
    while i * step < T:
        a = int(i * step * SR); m = min(n - a, int((step + over) * SR)); t = np.arange(m, dtype=np.float32) / SR; c = np.zeros(m, np.float32)
        deg = scale[int(r.integers(0, len(scale)))] if i % 3 else 0
        for s, amp in ((deg, 1), (deg + 7, .6), (12 + scale[int(r.integers(0, 5))], .45), (12 + scale[int(r.integers(0, 5))], .3)):
            f = root * 2 ** (s / 12)
            for det in (-.35, .3): c += amp * np.sin(2 * np.pi * (f + det) * t + r.random() * 6.28).astype(np.float32); c += .12 * amp * np.sin(2 * np.pi * (2 * f + det) * t).astype(np.float32)
        y[a:a + m] += c * _env(m, over, over) if m > 10 else 0; i += 1
    y /= max(1e-9, float(np.sqrt(np.mean(y ** 2))))
    if kind == 'pulse':
        beat = 60 / (66 + 24 * core.rnd(k, 'bpm')); hits = 3 + int(core.rnd(k, 'hits') * 3); rot = int(core.rnd(k, 'rot') * 8); pat = [((j + rot) * hits) % 8 < hits for j in range(8)]; t = _t(.34); z = np.zeros(n + len(t), np.float32); j = 0
        while j * beat / 2 < T:
            if pat[j % 8] and r.random() > .12: f = root * (2 if j % 8 else 1) * (1.5 if j % 16 == 11 else 1); s = int(j * beat / 2 * SR); z[s:s + len(t)] += ((np.sin(2 * np.pi * f * t) + .25 * np.sin(4 * np.pi * f * t)) * np.exp(-t / .09) * _env(len(t), .012, .1) * r.uniform(.6, 1)).astype(np.float32)
            j += 1
        z = z[:n]; y = .6 * y + .8 * z / max(1e-9, float(np.sqrt(np.mean(z ** 2)))); y /= max(1e-9, float(np.sqrt(np.mean(y ** 2))))
    return y * _env(n, min(2.5, T / 4), min(3.5, T / 4))

def track(story, out_wav):
    hits = chosen(story); kind = story.get('bed') or 'none'
    if kind not in ('calm', 'pulse', 'none'): raise ValueError(f'unknown bed {kind!r}; use calm, pulse or none')
    if not hits and kind == 'none': return None
    n = int(round(story['total'] * SR)); y = np.zeros(n, np.float32); S = speech(story, n); db = lambda x: 10 ** (x / 20)
    if kind != 'none': y += db(BED_RMS) * bed(kind, story, n) * db(BED_DUCK * S(0, n))
    for t, name, g, k in hits:
        x, lead = MAKERS[name](k); a = int((t - lead) * SR); x = x[max(0, -a):]; a = max(0, a); x = x[:n - a]
        if len(x) < 100: continue
        if a == 0 or a + len(x) == n: x = x * _env(len(x), .003, .01)       # cut at an edge of the film
        y[a:a + len(x)] += (x * db(PEAK + TRIM[name] + g)).astype(np.float32) * db(DUCK * S(a, a + len(x)))
    try:
        from variety import align; level = align.voice_lufs(story)
    except (ImportError, KeyError, IndexError, OSError): level = VOICE      # no narration to measure (tests)
    y *= db(level - VOICE)                                                  # mastering will lift the mix by the same amount
    os.makedirs(os.path.dirname(os.path.abspath(out_wav)), exist_ok=True)
    with wave.open(out_wav, 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(y, -1, 1) * 32767).round().astype('<i2').tobytes())
    return out_wav
