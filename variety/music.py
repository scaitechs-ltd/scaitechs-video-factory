#!/usr/bin/env python3
"""Our own music, made by code with numpy only: no samples and no borrowed melodies, so there is no licence to ask for.

  python3 -m variety.music --list
  python3 -m variety.music --piece city_a --seconds 30 --out /tmp/x.wav

Two pieces for each style in variety/styles.py: '<style>_a' and '<style>_b'. A story asks for one with "music": "city_a".
Every piece is one circle of bars: notes and reverb that ring past its end sound at its beginning, so it repeats without a seam.
render(piece, seconds) -> float32 (n, 2), 48 kHz, soft start and end, peak -3 dBFS, the same samples on every run.
Nobody has judged these pieces by ear: the tests look at spectrum, level and envelope only."""
import argparse, functools, os, wave
import numpy as np
from variety import core

SR = 48000
PEAK_DB = -3.0
UNDER_VOICE_DB = -20.0       # loudness of the music compared with the loudness of the voice
ALONE_LUFS = -20.0           # loudness of a film that has music and no voice
FADE_IN, FADE_OUT = 1.2, 2.5
db = lambda v: 10 ** (v / 20)
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
def _rng(*k): return np.random.default_rng(int(core.rnd(*k) * 2 ** 32))
def _t(d): return np.arange(int(d * SR)) / SR
def _ends(y, a, r):
    """Raised-cosine start and end, so that no note begins or stops with a step."""
    n = len(y); a, r = (max(2, min(int(x * SR), n // 2)) for x in (a, r)); y = y.copy(); y[:a] *= .5 - .5 * np.cos(np.pi * np.arange(a) / a); y[-r:] *= .5 + .5 * np.cos(np.pi * np.arange(1, r + 1) / r); return y

# ---------- instruments: (midi note, seconds held) -> mono samples, about peak 1 ----------
_memo = functools.lru_cache(maxsize=600)
def _band(y, lo, hi):
    """Gentle band limits in the spectrum (second order slopes)."""
    f = np.maximum(np.fft.rfftfreq(len(y), 1 / SR), 1e-3); return np.fft.irfft(np.fft.rfft(y) / np.sqrt(1 + (lo / f) ** 4) / np.sqrt(1 + (f / hi) ** 4), len(y))
@_memo
def _string(m, d, damp, soft, key):
    """Karplus-Strong: a burst of noise, softened by the finger (1 / harmonic ** soft), runs round a loop that loses its high tones; then resampled to the exact pitch."""
    f = hz(m); N = max(8, int(SR / f - .5)); n = int((d + .5) * SR * 1.02) + 2 * N; r = _rng('string', m, key); h = np.arange(N // 2 + 1); b = np.fft.irfft(np.exp(2j * np.pi * r.random(len(h))) * (.35 + np.abs(np.sin(np.pi * h * .21))) / np.maximum(h, 1) ** soft * (h > 0), N); b /= np.abs(b).max(); y = np.zeros(n + N); y[1:N + 1] = b; y[0] = b[-1]; loss = 10 ** (-3 / (f * damp)); i = N + 1
    while i < len(y): j = min(i + N, len(y)); y[i:j] = loss * .5 * (y[i - N:j - N] + y[i - N - 1:j - N - 1]); i = j
    k = f * (N + .5) / SR; q = np.interp(np.arange(int((d + .5) * SR)) * k + 1, np.arange(len(y)), y); return _ends(q / (np.abs(q).max() + 1e-9), .002, .3)
def guitar(m, d): return _string(m, max(d, 1.2), 2.6, 1.4, 'g')
def pizz(m, d): return _string(m, .5, .55, 1.6, 'p')
def bass(m, d): return _string(m, max(d, .5), 2.2, 1.7, 'b')
@_memo
def piano(m, d):
    """Felt piano: slightly sharp partials that die at their own speed, and a soft hammer."""
    d = max(d, .6) + 1.4; t = _t(d); f = hz(m); y = np.zeros(len(t)); life = 1.9 * 2 ** ((60 - m) / 18)
    for h in range(1, 9):
        g = f * h * np.sqrt(1 + .0004 * h * h)
        if g > 9000: break
        y += np.exp(-.62 * (h - 1)) * (.75 * np.exp(-t * (1 + .55 * h) / life) + .25 * np.exp(-t * .4 / life)) * (np.sin(2 * np.pi * g * t) + .4 * np.sin(2 * np.pi * (g + .35) * t + h))
    y /= np.abs(y).max(); k = _band(_rng('hammer', m).standard_normal(len(t)), 150, 900) * np.exp(-t / .018); return _ends(y + .05 * k / np.abs(k).max(), .007, .5)
@_memo
def keys(m, d):
    """Warm electric keys: a sine bent by another sine, with a slow tremble."""
    d = max(d, .4) + .9; t = _t(d); f = hz(m); y = np.sin(2 * np.pi * f * t + (.9 * np.exp(-t / .5) + .12) * np.sin(2 * np.pi * f * t) + .25 * np.exp(-t / .08) * np.sin(2 * np.pi * 7 * f * t)) * np.exp(-t / 1.5) * (1 + .12 * np.sin(2 * np.pi * 4.6 * t)); return _ends(y, .006, .5)
@_memo
def pad(m, d, cut=900):
    """Detuned saws through a low-pass that opens slowly; made from sines, so nothing folds back."""
    d += 1.6; t = _t(d); f = hz(m); r = _rng('pad', m, cut); y = np.zeros(len(t))
    for det in (-.0035, 0, .0041):
        for h in range(1, 13):
            g = f * h * (1 + det)
            if g > cut * 5: break
            y += np.sin(2 * np.pi * g * t + 6.28 * r.random()) / h / (1 + (g / cut) ** 2)
    return _ends(y / np.abs(y).max() * (.85 + .15 * np.sin(2 * np.pi * .19 * t + m)), min(1.1, d * .3), min(1.6, d * .4))
@_memo
def strings(m, d, attack=.35):
    """A small bowed group: three players, each with a vibrato of their own that begins late, and some bow noise."""
    d += .7; t = _t(d); f = hz(m); r = _rng('bow', m); y = np.zeros(len(t))
    for _ in range(3):
        v = 5 + .9 * r.random(); ph = 2 * np.pi * f * (1 + .003 * (r.random() - .5)) * t + f * .0045 / v * np.sin(2 * np.pi * v * t + 6 * r.random()) * np.clip(t / .8, 0, 1) + 6.28 * r.random()
        for h in range(1, 12):
            g = f * h
            if g > 6500: break
            y += np.sin(h * ph) * h ** -1.15 * (1 + .9 * np.exp(-((g - 520) / 220) ** 2)) / (1 + (g / 2400) ** 2)
    y /= np.abs(y).max(); k = _band(r.standard_normal(len(t)), 900, 2600); return _ends(y + .02 * k / np.abs(k).max(), min(attack, d * .4), .65)
@_memo
def marimba(m, d):
    t = _t(1.5); f = hz(m); q = .5 * 2 ** ((60 - m) / 20); y = np.sin(2 * np.pi * f * t) * np.exp(-t / q) + .28 * np.sin(2 * np.pi * 3.93 * f * t) * np.exp(-t / q * 4) + (.08 * np.sin(2 * np.pi * 9.5 * f * t) * np.exp(-t / .02) if 9.5 * f < 16000 else 0); return _ends(y, .0025, .5)
@_memo
def synth(m, d, bright=2600):
    """Clean arpeggio tone: odd and a few even partials that close quickly."""
    d = max(d, .15) + .35; t = _t(d); f = hz(m); y = sum(a * np.sin(2 * np.pi * f * h * t) * np.exp(-t * (3 + 1.6 * h)) / (1 + (f * h / bright) ** 2) for h, a in ((1, 1), (2, .25), (3, .4), (4, .1), (5, .22), (7, .12)) if f * h < 14000); return _ends(y / np.abs(y).max(), .004, .2)
@_memo
def bell(m, d):
    t = _t(2.6); f = hz(m); y = sum(a * np.sin(2 * np.pi * f * h * t) * np.exp(-t / q) for h, a, q in ((1, 1, .9), (2.01, .4, .6), (3.02, .16, .3), (5.4, .06, .12))); return _ends(y / np.abs(y).max(), .005, .8)
@_memo
def low(m, d):
    """Round low tone with enough second and third partial to be heard on a telephone."""
    t = _t(d + .12); f = hz(m); return _ends(.75 * np.sin(2 * np.pi * f * t) + .3 * np.sin(4 * np.pi * f * t) + .14 * np.sin(6 * np.pi * f * t), .012, .12)
@_memo
def stab(m, d):
    """Short dark brass-like chord tone for the strong beats."""
    t = _t(d + .15); f = hz(m); y = sum(np.sin(2 * np.pi * f * h * t * k) / h * np.exp(-t * h * 1.3) for k in (1, 1.004) for h in range(1, 14) if f * h < 7000); return _ends(y / np.abs(y).max(), .006, .13)
@_memo
def kick(m, d): t = _t(.42); f = hz(m); y = np.sin(2 * np.pi * (f * t + 95 * .028 * (1 - np.exp(-t / .028)))) * np.exp(-t / .13); return _ends(y, .003, .15)
def _noise(name, d, lo, hi, q): t = _t(d); y = _band(_rng(name).standard_normal(len(t)), lo, hi) * np.exp(-t / q); return _ends(y / np.abs(y).max(), .0015, d / 3)
@_memo
def hat(m, d): return _noise('hat', .12, 6500, 12000, .022)
@_memo
def shaker(m, d): y = _noise('shaker', .16, 3800, 9000, .06); return _ends(y, .03, .06)
@_memo
def brush(m, d): return _noise('brush', .3, 900, 5000, .07)
@_memo
def clap(m, d):
    y = np.zeros(int(.4 * SR)); x = _noise('clap', .3, 700, 4200, .06)
    for k, a in ((0, .5), (.011, .6), (.024, 1)): i = int(k * SR); y[i:i + len(x)] += a * x
    return y / np.abs(y).max()
@_memo
def snare(m, d): t = _t(.3); return _ends(.6 * _noise('snare', .3, 900, 6500, .075) + .5 * np.sin(2 * np.pi * 185 * t) * np.exp(-t / .05), .002, .1)
@_memo
def iron(m, d):
    """A pipe struck far away."""
    t = _t(1.4); f = hz(m); y = sum(a * np.sin(2 * np.pi * f * h * t + h) * np.exp(-t / q) for h, a, q in ((1, .8, .3), (1.47, .6, .45), (2.09, .5, .25), (2.56, .35, .2), (3.9, .2, .1))); return _ends(y / np.abs(y).max(), .004, .5)
@_memo
def clock(m, d): t = _t(.09); f = hz(m); return _ends((np.sin(2 * np.pi * f * t) + .4 * np.sin(2 * np.pi * 2.7 * f * t)) * np.exp(-t / .012), .0015, .03)

# ---------- one circle of bars ----------
class Tape:
    def __init__(self, bpm, bars, beats): self.spb, self.beats, self.bars = 60 / bpm, beats, bars; self.n = int(round(bars * beats * self.spb * SR)); self.y = np.zeros((self.n, 2)); self.wet = np.zeros((self.n, 2)); self.k = 0
    def play(self, inst, m, bar, beat, length, gain=.5, pan=0.0, wet=.25, **kw):
        """Beats are counted from 0; what passes the end continues at the start. Tiny changes of time and force come from the note itself."""
        self.k += 1; x = inst(m, round(length * self.spb, 4), **kw); human = 0 if inst in (kick, low, synth, clap, snare, stab) else .008 * core.rnd('time', self.k); x = x * gain * (.88 + .24 * core.rnd('force', self.k))
        i = int(((bar * self.beats + beat) * self.spb + human) * SR); at = np.arange(i, i + len(x)) % self.n; a = (pan + 1) * np.pi / 4
        s = np.outer(x, (np.cos(a), np.sin(a))); np.add.at(self.y, at, s) if len(x) > self.n else self._add(self.y, i, s); self._add(self.wet, i, s * wet)
    def _add(self, y, i, s):
        i %= self.n
        while len(s): j = min(self.n - i, len(s)); y[i:i + j] += s[:j]; s = s[j:]; i = 0
    def chord(self, inst, notes, bar, beat, length, gain=.3, spread=.5, wet=.4, roll=0.0, **kw):
        for k, m in enumerate(notes): self.play(inst, m, bar, beat + k * roll, length, gain, spread * (2 * k / max(1, len(notes) - 1) - 1), wet, **kw)
    def finish(self, room=1.6, bright=3800):
        """Circular reverb (decaying noise, other noise left and right), low cut, gentle limiting, level."""
        t = _t(min(room * 1.4, self.n / SR * .9)); out = np.zeros_like(self.y)
        f = np.maximum(np.fft.rfftfreq(self.n, 1 / SR), 1e-3); cut = 1 / np.sqrt(1 + (32 / f) ** 6); cut[0] = 0
        for c in (0, 1):
            ir = np.zeros(self.n); ir[:len(t)] = _band(_rng('room', c).standard_normal(len(t)), 180, bright) * np.exp(-6.9 * t / room) * np.clip(t / .015, 0, 1); ir /= np.sqrt((ir ** 2).sum())
            out[:, c] = np.fft.irfft((np.fft.rfft(self.y[:, c]) + np.fft.rfft(self.wet[:, c]) * np.fft.rfft(ir)) * cut, self.n)
        out /= np.percentile(np.abs(out), 99.9) + 1e-9; out = np.tanh(out * .8); return (out * db(PEAK_DB) / np.abs(out).max()).astype(np.float32)

# ---------- the pieces: 16 or more bars each; in every one the parts enter and rest, so that it does not stand still ----------
def documentary_a(T):      # D minor, 72: low pulse in quavers, far iron
    C = [(38, (50, 57, 62, 65)), (34, (50, 58, 62, 65)), (31, (50, 55, 58, 65)), (33, (49, 57, 61, 64))]
    for b in range(16):
        r, c = C[b // 2 % 4]
        if b % 2 == 0: T.chord(pad, c, b, 0, 8, .2, .6, .5, cut=1000)
        for q in range(8): T.play(low, r, b, q / 2, .3, .42 if q % 4 == 0 else .22, 0, .08)
        if b % 2: T.play(iron, 62, b, 2.5, 1, .13, .5, .9)
        if b % 4 == 3: T.play(iron, 57, b, 3.25, 1, .1, -.6, .9)
        if 4 <= b < 14: T.play(kick, 33, b, 0, 1, .5, 0, .1)
def documentary_b(T):      # F minor, 58, five beats: dark strings, clock
    C = [(29, (48, 53, 56)), (25, (49, 53, 56)), (32, (48, 51, 56)), (27, (46, 51, 55))]
    for b in range(12):
        r, c = C[b % 4]; T.chord(strings, c, b, 0, 5, .2, .6, .5, attack=.9); T.play(strings, r + 12, b, 0, 5, .3, 0, .3, attack=.6); T.play(kick, 29, b, 0, 1, .55, 0, .5); T.play(kick, 29, b, 3, 1, .3, 0, .5)
        for q in range(10):
            if q not in (3, 7): T.play(clock, 84 if q % 5 else 79, b, q / 2, .1, .13, .35, .3)
        if b >= 4: T.play(piano, c[b % 3] + 24, b, 1.5, 2, .16, -.3, .8)
def editorial_a(T):        # F major, 76: broken chords, a slow top line
    C = [(41, (53, 57, 60, 64)), (38, (53, 57, 60, 62)), (34, (53, 58, 62, 65)), (36, (52, 55, 60, 62))]; top = [72, 69, 70, 67, 72, 74, 74, 76]
    for b in range(16):
        r, c = C[b % 4]; T.play(piano, r, b, 0, 4, .42, -.2, .3)
        for q, k in enumerate((0, 1, 2, 3, 2, 1, 2, 1)): T.play(piano, c[k], b, q / 2, .9, .22 + .05 * (q == 0), -.15 + .1 * k, .35)
        if b >= 4: T.play(piano, top[b % 8], b, 0, 2, .38, .25, .5); T.play(piano, top[b % 8] - (2 if b % 2 else 3), b, 2.5, 1.5, .26, .25, .5) if b % 4 != 3 and b % 8 != 2 else None
def editorial_b(T):        # A major, 96, three beats: a slow waltz with double bass and thin strings
    C = [(45, (61, 64, 68)), (42, (57, 61, 64)), (38, (57, 61, 66)), (40, (59, 62, 66))]
    for b in range(24):
        r, c = C[b % 4]; T.play(bass, r, b, 0, 2.5, .42, 0, .15); T.chord(piano, c, b, 1, 1, .2, .3, .4); T.chord(piano, c, b, 2, 1, .14, .3, .4)
        if b >= 8: T.play(strings, c[2] + 12, b, 0, 3, .13, .4, .7, attack=.6)
        if b % 4 == 2: T.play(piano, c[0] + 24, b, 1.5, 1.5, .18, -.4, .6)
def people_a(T):           # G major, 104: finger-picked guitar, keys behind it
    C = [(43, (55, 59, 62, 67)), (40, (55, 59, 64, 67)), (36, (55, 60, 64, 67)), (38, (54, 57, 62, 66))]
    for b in range(24):
        r, c = C[b // 2 % 4]
        for q, m in ((0, r), (2, r + (12 if r < 40 else 7))): T.play(guitar, m, b, q, 1.8, .42, -.1, .2)
        for q, k in ((.5, 1), (1, 3), (1.5, 2), (2.5, 1), (3, 3), (3.5, 2)): T.play(guitar, c[k], b, q, 1.2, .3, .2 * (k - 1.5), .25)
        if b % 2 == 0 and b >= 4: T.chord(keys, c[1:], b, 0, 7, .12, .5, .5)
        if b >= 8:
            for q in range(4): T.play(shaker, 0, b, q + .5, .1, .045, .4, .2)
def people_b(T):           # C with a flat seventh, 90: keys lead with a swing, guitar off the beat
    C = [(36, (55, 60, 64, 69)), (34, (53, 58, 62, 69)), (29, (53, 57, 60, 67)), (36, (55, 58, 64, 67))]
    for b in range(16):
        r, c = C[b % 4]; T.play(bass, r + (12 if r < 33 else 0), b, 0, 1.4, .45, 0, .1); T.play(bass, r + (12 if r < 33 else 0) + 7, b, 2.66, .8, .3, 0, .1)
        T.chord(keys, c, b, 0, 1.6, .2, .4, .35, roll=.02); T.chord(keys, c, b, 1.66, 1, .13, .4, .35)
        for q in (1, 3): T.chord(guitar, [m + 12 for m in c[:3]], b, q, .5, .1, .5, .3, roll=.03); T.play(brush, 0, b, q, .1, .09, -.2, .2)
        if b >= 4 and b % 2: T.play(keys, c[3] + 12, b, 2.66, 1, .2, .3, .5); T.play(keys, c[2] + 12, b, 3.66, 1, .17, .3, .5)
def city_a(T):             # E minor, 84: wide pads, a heartbeat of a kick
    C = [(40, (55, 59, 62, 66)), (36, (55, 59, 64, 67)), (43, (55, 59, 62, 69)), (38, (54, 57, 64, 66))]
    for b in range(16):
        r, c = C[b // 2 % 4]
        if b % 2 == 0: T.chord(pad, c, b, 0, 8, .2, .9, .6, cut=1300); T.play(pad, r, b, 0, 8, .3, 0, .2, cut=350)
        if b >= 4: T.play(kick, 38, b, 0, 1, .38, 0, .15); T.play(kick, 38, b, 2.5, 1, .24, 0, .15)
        if b >= 8:
            for q in (1, 3): T.play(hat, 0, b, q, .1, .05, .3, .4)
def city_b(T):             # A flat major, 110: bells over held tones, a line that runs in threes against four
    C = [(44, (60, 63, 67)), (41, (60, 63, 68)), (37, (56, 60, 65)), (39, (58, 63, 65))]
    for b in range(24):
        r, c = C[b // 2 % 4]
        if b % 2 == 0: T.chord(pad, c, b, 0, 8, .12, .8, .5, cut=800)
        for q in (0, 1.5, 3): T.play(low, r, b, q, .8, .3, 0, .1)
        for q in range(0, 8, 3): T.play(bell, c[(q // 3 + b) % 3] + 12, b, q / 2, 1, .2, -.5 + .5 * (q // 3), .7)
        if b >= 8: [T.play(shaker, 0, b, q / 2, .1, .03 + .02 * (q % 2), -.3, .2) for q in range(8)]
def archive_a(T):          # D major, 63: legato strings in four voices
    C = [(38, 57, 62, 66), (37, 57, 61, 64), (35, 54, 62, 66), (43, 55, 62, 71), (40, 55, 59, 67), (45, 57, 61, 64), (38, 57, 62, 69), (45, 55, 61, 64)]
    for b in range(16):
        for k, m in enumerate(C[b % 8]): T.play(strings, m, b, 0, 4, (.32, .2, .2, .26)[k], (-.1, -.6, .1, .6)[k], .5, attack=.5)
        if b >= 8: T.play(strings, C[b % 8][3] + 12, b, 2, 2, .1, .4, .7, attack=.6)
def archive_b(T):          # G minor, 100, three beats: plucked strings, a cello tune
    C = [(43, (55, 58, 62)), (39, (55, 58, 63)), (36, (55, 60, 63)), (38, (54, 57, 62))]; tune = [62, 63, 60, 57, 58, 55, 60, 62]
    for b in range(24):
        r, c = C[b % 4]; T.play(pizz, r, b, 0, 1, .5, 0, .3); [T.play(pizz, c[(k + q) % 3], b, q + k * .5, .5, .3, .3 * q, .35) for q, k in ((1, 0), (1, 1), (2, 0))]
        if b >= 4: T.play(strings, tune[b % 8], b, 0, 3, .22, -.3, .5, attack=.25)
        if b >= 12: T.chord(strings, c, b, 0, 3, .07, .7, .6, attack=.7)
def map_a(T):              # A minor, 120: sixteenths that climb and fall
    C = [(45, (57, 60, 64, 71)), (41, (57, 60, 65, 72)), (36, (55, 60, 64, 71)), (43, (55, 59, 62, 69))]
    for b in range(24):
        r, c = C[b // 2 % 4]; seq = list(c) + [c[1] + 12, c[3], c[2], c[1]]
        for q in range(16): T.play(synth, seq[q % 8] + 12 * (b % 8 > 3 and q % 8 == 4), b, q / 4, .2, .2 + .1 * (q % 4 == 0), .6 * np.sin(q * .8), .3)
        T.play(low, r, b, 0, 3.6, .3, 0, .1)
        if b >= 8: T.play(kick, 36, b, 0, 1, .32, 0, .1); T.play(kick, 36, b, 2, 1, .28, 0, .1)
def map_b(T):              # B dorian, 100, six quavers (three beats): rolling triplets, soft pad
    C = [(35, (59, 62, 66, 69)), (40, (59, 64, 68, 71)), (38, (57, 62, 66, 69)), (33, (57, 61, 64, 69))]
    for b in range(24):
        r, c = C[b // 2 % 4]
        for q, k in enumerate((0, 2, 1, 3, 2, 1)): T.play(synth, c[k] + 12, b, q / 2, .4, .24, (-.5, .5)[q % 2], .5, bright=1200)
        T.play(low, r + 12, b, 0, 1.2, .3, 0, .1); T.play(low, r + 12, b, 1.5, 1.2, .24, 0, .1)
        if b % 2 == 0: T.chord(pad, c[:3], b, 0, 6, .12, .7, .5, cut=700)
        if b >= 8: T.play(clock, 88, b, 0, .1, .1, .4, .4); T.play(clock, 83, b, 1.5, .1, .1, -.4, .4)
def big_words_a(T):        # C minor, 124: four on the floor; blocks can land on every beat
    R = [36, 36, 32, 34]
    for b in range(16):
        r = R[b // 2 % 4]
        for q in range(4): T.play(kick, 36, b, q, 1, .8, 0, .04); T.play(hat, 0, b, q + .5, .1, .16, .25, .1)
        for q in (1, 3): T.play(clap, 0, b, q, 1, .3, 0, .3)
        for q in (.5, .75, 1.5, 2.5, 2.75, 3.5): T.play(low, r, b, q, .18, .45, 0, .02)
        if b % 2 == 0: T.chord(stab, (r + 24, r + 31, r + 36), b, 0, .4, .2, .5, .4); T.chord(stab, (r + 24, r + 31, r + 36), b, 1.5, .25, .16, .5, .4)
def big_words_b(T):        # F sharp minor, 92: broken beat, heavy bass, room between the strokes
    for b in range(16):
        r = (30, 30, 33, 35)[b % 4] + 12
        for q in ((0, 1.75, 2.5) if b % 2 == 0 else (0, .75, 2.5, 3.25)): T.play(kick, 35, b, q, 1, .8, 0, .04)
        for q in (1, 3): T.play(snare, 0, b, q, 1, .5, 0, .25)
        for q in range(8): T.play(hat, 0, b, q / 2 + (.04 if q % 2 else 0), .1, .1 + .06 * (q % 2 == 0), -.3, .08)
        for q, l in ((0, 1.2), (1.75, .5), (2.5, 1)): T.play(low, r, b, q, l, .45, 0, .02)
        if b % 4 in (1, 3): T.chord(guitar, (r + 24, r + 27, r + 31), b, 3.5, .5, .16, .6, .5)
def drawn_a(T):            # C major, 112: marimba in two hands
    C = [(48, (64, 67, 72)), (45, (64, 69, 72)), (41, (65, 69, 72)), (43, (62, 67, 71))]
    for b in range(24):
        r, c = C[b % 4]; [T.play(marimba, r + 7 * (q == 2.5), b, q, 1, .42, -.3, .25) for q in (0, 2.5)]
        for q, k in ((0, 2), (.75, 1), (1.5, 0), (2, 1), (3, 2), (3.5, 1)): T.play(marimba, c[k], b, q, 1, .32, .3, .3)
        if b >= 8 and b % 2: T.play(marimba, c[2] + 12, b, 1, 1, .16, .5, .5)
def drawn_b(T):            # E flat major, 138, seven quavers (3.5 beats): marimba figure over plucked bass
    C = [(39, (63, 67, 70)), (36, (63, 67, 72)), (44, (63, 68, 72)), (46, (62, 65, 70))]
    for b in range(32):
        r, c = C[b // 2 % 4]
        for q, k in ((0, 0), (.5, 2), (1, 1), (2, 2), (2.5, 1), (3, 0)): T.play(marimba, c[k] + 12 * (b % 8 > 5), b, q, 1, .28, .25 - .25 * k, .3)
        T.play(pizz, r, b, 0, 1, .5, 0, .2); T.play(pizz, r + 7, b, 2, 1, .4, 0, .2)
        if b >= 16: T.play(shaker, 0, b, 1, .1, .06, .4, .2); T.play(shaker, 0, b, 3, .1, .06, .4, .2)

def _p(make, bpm, bars, beats, key, mood, room=1.6, bright=3800): return dict(make=make, bpm=bpm, bars=bars, beats=beats, key=key, mood=mood, room=room, bright=bright)
PIECES = {
    'documentary_a': _p(documentary_a, 72, 16, 4, 'D minor', 'low industrial pulse, far iron', 2.6, 2600),
    'documentary_b': _p(documentary_b, 58, 12, 5, 'F minor', 'dark strings and a clock', 3.0, 2400),
    'editorial_a':   _p(editorial_a, 76, 16, 4, 'F major', 'soft piano, broken chords', 1.8),
    'editorial_b':   _p(editorial_b, 96, 24, 3, 'A major', 'slow waltz, piano and double bass', 1.6),
    'people_a':      _p(people_a, 104, 24, 4, 'G major', 'picked guitar, keys behind', 1.1, 5000),
    'people_b':      _p(people_b, 90, 16, 4, 'C mixolydian', 'warm keys with a swing', 1.0, 4500),
    'city_a':        _p(city_a, 84, 16, 4, 'E minor', 'wide calm pads, soft kick', 2.8, 4500),
    'city_b':        _p(city_b, 110, 24, 4, 'A flat major', 'bells over held tones', 2.4, 5000),
    'archive_a':     _p(archive_a, 63, 16, 4, 'D major', 'legato strings', 2.2, 3200),
    'archive_b':     _p(archive_b, 100, 24, 3, 'G minor', 'plucked strings and a cello tune', 1.5, 3500),
    'map_a':         _p(map_a, 120, 24, 4, 'A minor', 'clean arpeggio in sixteenths', 1.3, 6000),
    'map_b':         _p(map_b, 108, 24, 3, 'B dorian', 'rolling triplets, soft pad', 1.9, 4000),
    'big_words_a':   _p(big_words_a, 124, 16, 4, 'C minor', 'strong straight beat', .7, 5000),
    'big_words_b':   _p(big_words_b, 92, 16, 4, 'F sharp minor', 'broken beat, heavy bass', .8, 4500),
    'drawn_a':       _p(drawn_a, 112, 24, 4, 'C major', 'light marimba, two hands', 1.0, 5000),
    'drawn_b':       _p(drawn_b, 138, 32, 3.5, 'E flat major', 'marimba in seven, plucked bass', .9, 5000),
}

@functools.lru_cache(maxsize=2)
def cycle(piece):
    """The whole circle once, (n, 2). Read only."""
    if piece not in PIECES: raise ValueError(f"unknown music {piece!r}; use one of {', '.join(PIECES)}")
    P = PIECES[piece]; T = Tape(P['bpm'], P['bars'], P['beats']); P['make'](T); y = T.finish(P['room'], P['bright']); y.flags.writeable = False; return y
def render(piece, seconds):
    if not seconds > 0: raise ValueError('seconds must be more than 0')
    c = cycle(piece); n = int(round(seconds * SR)); y = np.array(c[np.arange(n) % len(c)], np.float64)
    a, r = (max(1, min(int(x * SR), n // 4)) for x in (FADE_IN, FADE_OUT)); e = np.ones(n); e[:a] = .5 - .5 * np.cos(np.pi * np.arange(a) / a); e[n - r:] = .5 + .5 * np.cos(np.pi * np.arange(1, r + 1) / r); y *= e[:, None]
    return (y * db(PEAK_DB) / max(1e-9, np.abs(y).max())).astype(np.float32)
def loudness(y):
    """Integrated loudness in LUFS as in ITU-R BS.1770: K weighting, 0.4 s blocks, absolute and relative gate."""
    f = np.fft.rfftfreq(len(y), 1 / SR); z = np.exp(-2j * np.pi * f / SR); H = 1
    for b, a in (((1.53512485958697, -2.69169618940638, 1.19839281085285), (1, -1.69065929318241, .73248077421585)), ((1, -2, 1), (1, -1.99004745483398, .99007225036621))): H = H * (b[0] + b[1] * z + b[2] * z * z) / (a[0] + a[1] * z + a[2] * z * z)
    p = sum(np.fft.irfft(np.fft.rfft(y[:, c]) * H, len(y)) ** 2 for c in range(y.shape[1])); s = np.r_[0, np.cumsum(p)]; w = min(int(.4 * SR), len(p)); i = np.arange(0, len(p) - w + 1, max(1, w // 4)); q = (s[i + w] - s[i]) / w; lu = lambda v: -.691 + 10 * np.log10(v + 1e-12)
    q = q[lu(q) > -70]
    if not len(q): return -70.0
    return float(lu(q[lu(q) > lu(q.mean()) - 10].mean()))
def track(piece, seconds, wav_path, lufs=None):
    """Writes 16-bit stereo; with lufs, the piece is set to that loudness (never above -1 dBFS)."""
    y = render(piece, seconds)
    if lufs is not None: y = y * min(db(lufs - loudness(y)), db(-1) / np.abs(y).max())
    os.makedirs(os.path.dirname(os.path.abspath(wav_path)), exist_ok=True)
    with wave.open(wav_path, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(y, -1, 1) * 32767).round().astype('<i2').tobytes())
    return wav_path

def main():
    a = argparse.ArgumentParser(); a.add_argument('--list', action='store_true'); a.add_argument('--piece'); a.add_argument('--seconds', type=float, default=30); a.add_argument('--out'); a = a.parse_args()
    if a.list or not a.piece: return [print(f"{k:14s} {p['bpm']:4d} bpm  {p['beats']:>3} beats  {p['key']:13s} {p['mood']}") for k, p in PIECES.items()] and None
    if not a.out: raise SystemExit('give --out x.wav')
    print(track(a.piece, a.seconds, a.out))
if __name__ == '__main__': main()
