"""Procedural music bed and SFX (no downloads, no licences needed: generated here, CC0 by SCAITECHS LTD).

Slots for real tracks: if assets/music/bed_<theme>.wav (or .mp3) or assets/sfx/<name>.wav exists and is listed in
assets/manifest.csv with a free licence (Pixabay / Free Music Archive CC0 / YouTube Audio Library), it is used instead.
Mix: narration on top, the bed ducked under the narration with ffmpeg sidechaincompress, SFX at the director's cues."""
import os, subprocess
import numpy as np

SR = 48000
HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "..", "..", "assets")


def _env(n, a, r):
    e = np.ones(n); a = min(a, n); r = min(r, n - a)
    e[:a] = np.linspace(0, 1, a); e[n - r:] = np.linspace(1, 0, r)
    return e


def sfx(name, seed=1):
    rnd = np.random.default_rng(seed)
    if name in ("whoosh", "whoosh_s"):
        d = 0.55 if name == "whoosh" else 0.4; n = int(SR * d); t = np.arange(n) / SR
        x = rnd.standard_normal(n)
        # sweeping band-pass via two one-pole filters with moving cutoff
        f = 300 + 5000 * np.sin(np.pi * t / d) ** 2
        y = np.zeros(n); lp = 0; hp = 0; prev = 0
        for i in range(n):
            al = 1 - np.exp(-2 * np.pi * f[i] / SR); lp += al * (x[i] - lp)
            hp = 0.97 * (hp + lp - prev); prev = lp; y[i] = hp
        y *= np.sin(np.pi * t / d) ** 1.5
        return 0.5 * y / (np.abs(y).max() + 1e-9)
    if name == "tick":
        n = int(SR * 0.06); t = np.arange(n) / SR
        return 0.35 * np.sin(2 * np.pi * 2400 * t) * np.exp(-t * 90)
    if name == "pop":
        n = int(SR * 0.12); t = np.arange(n) / SR
        return 0.4 * np.sin(2 * np.pi * (500 + 900 * np.exp(-t * 40)) * t) * np.exp(-t * 30)
    if name == "hit":
        n = int(SR * 0.9); t = np.arange(n) / SR
        y = np.sin(2 * np.pi * 55 * t) * np.exp(-t * 5) + 0.25 * rnd.standard_normal(n) * np.exp(-t * 25)
        return 0.5 * y / np.abs(y).max()
    if name == "riser":
        n = int(SR * 1.2); t = np.arange(n) / SR
        y = np.sin(2 * np.pi * (200 + 600 * t ** 2) * t) * (t / 1.2) ** 2 * np.exp(-np.maximum(0, t - 1.1) * 30)
        return 0.25 * y
    return np.zeros(10)


def music_bed(dur, seed=7, bpm=96):
    """Soft synthwave-ish bed: pad chords (Dmaj7 - Bm7 - Gmaj7 - A6), pulse bass, light hats; 8-bar loop feel."""
    n = int(SR * dur); t = np.arange(n) / SR
    beat = 60 / bpm; bar = beat * 4
    chords = [[62, 66, 69, 73], [59, 62, 66, 69], [55, 59, 62, 66], [57, 61, 64, 66]]
    roots = [38, 35, 31, 33]
    out = np.zeros(n)
    hz = lambda m: 440 * 2 ** ((m - 69) / 12)
    nb = int(dur / bar) + 1
    for b in range(nb):
        c = chords[b % 4]; s = int(b * bar * SR); e = min(n, int((b + 1) * bar * SR) + int(0.4 * SR))
        if s >= n: break
        tt = np.arange(e - s) / SR
        env = np.minimum(1, tt / 0.6) * np.exp(-np.maximum(0, tt - bar) * 6)
        pad = sum(np.sin(2 * np.pi * hz(m) * tt + 0.3 * np.sin(2 * np.pi * 0.2 * tt)) + 0.3 * np.sin(2 * np.pi * hz(m) * 2.003 * tt) for m in c)
        out[s:e] += 0.05 * pad * env
        for q in range(8):   # eighth-note bass pulse
            qs = s + int(q * beat / 2 * SR); qe = min(n, qs + int(0.22 * SR))
            if qs >= n: break
            ttt = np.arange(qe - qs) / SR
            out[qs:qe] += 0.09 * np.sin(2 * np.pi * hz(roots[b % 4]) * ttt) * np.exp(-ttt * 14)
        for q in range(8):   # off-beat hats
            qs = s + int((q + 0.5) * beat / 2 * SR); qe = min(n, qs + int(0.04 * SR))
            if qs >= n or b < 2: break
            out[qs:qe] += 0.012 * np.random.default_rng(b * 8 + q).standard_normal(qe - qs) * np.exp(-np.arange(qe - qs) / SR * 120)
        # arpeggio pluck from bar 4 on
        if b >= 4:
            for q in range(8):
                qs = s + int(q * beat / 2 * SR); qe = min(n, qs + int(0.3 * SR))
                if qs >= n: break
                ttt = np.arange(qe - qs) / SR; m = c[(q * 3) % 4] + 12
                out[qs:qe] += 0.022 * np.sin(2 * np.pi * hz(m) * ttt) * np.exp(-ttt * 9)
    out *= _env(n, int(SR * 1.5), int(SR * 2.5))
    st = np.stack([out, np.roll(out, int(0.012 * SR))], 1)
    return st / (np.abs(st).max() + 1e-9) * 0.6


def write_wav(path, x):
    x = np.clip(x, -1, 1)
    if x.ndim == 1: x = np.stack([x, x], 1)
    pcm = (x * 32767).astype("<i2").tobytes()
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", str(SR), "-ac", "2", "-i", "-", path], input=pcm, check=True)


def build_mix(narration, cues, total, out, work, music_gain_db=-17):
    os.makedirs(work, exist_ok=True)
    bed_path = None
    for ext in ("wav", "mp3"):
        p = os.path.join(ASSETS, "music", f"bed_maximo.{ext}")
        if os.path.exists(p): bed_path = p
    if not bed_path:
        bed_path = os.path.join(work, "music_bed.wav"); write_wav(bed_path, music_bed(total))
    fx = np.zeros((int(SR * (total + 1)), 2)); cache = {}
    for c in cues:
        if c["name"] not in cache:
            p = os.path.join(ASSETS, "sfx", c["name"] + ".wav")
            if os.path.exists(p):   # licensed replacement listed in assets/manifest.csv
                raw = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"], capture_output=True).stdout
                cache[c["name"]] = np.frombuffer(raw, np.int16).astype(np.float64) / 32768
            else:
                cache[c["name"]] = sfx(c["name"])
        y = cache[c["name"]]; s = int(c["t"] * SR); e = min(len(fx), s + len(y))
        if s < len(fx): fx[s:e] += y[:e - s, None] * 0.55
    fx_path = os.path.join(work, "sfx.wav"); write_wav(fx_path, fx)
    flt = (f"[1:a]volume={music_gain_db}dB,atrim=0:{total}[m];[0:a]apad=whole_dur={total},asplit=2[n1][n2];"
           f"[m][n1]sidechaincompress=threshold=0.015:ratio=10:attack=15:release=450:makeup=1[md];"
           f"[2:a]volume=-6dB[fx];[n2][md][fx]amix=inputs=3:duration=longest:normalize=0,alimiter=limit=0.95[a]")
    subprocess.check_call(["ffmpeg", "-v", "error", "-y", "-i", narration, "-i", bed_path, "-i", fx_path, "-filter_complex", flt,
                           "-map", "[a]", "-t", str(total), "-ar", "48000", "-c:a", "pcm_s16le", out])
    return out
