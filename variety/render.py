#!/usr/bin/env python3
"""Render a story.   python3 -m variety.render variety/stories/x.json --out out/x.mp4 [--scale .5] [--from 0 --to 20] [--jobs 2]
Stills for checking:  python3 -m variety.render x.json --stills 1,5,9 --out out/x      (one contact sheet PNG)"""
import argparse, importlib, json, os, subprocess, sys
import numpy as np
from variety import core, story as S
SIZES = {'16:9': (1920, 1080), '9:16': (1080, 1920)}

def build(path):
    s = S.load(path); m = importlib.import_module('variety.formats.' + s['format'])
    st, size = core.style(s['theme'], s.get('ground', 'paper')), SIZES[s.get('size', '16:9')]; F = m.make(s, st, size)
    if s.get('closing'):                                                 # style 'drawn': the older formats get the logo and the v4 last picture
        from variety.formats.v4_base import Closing
        F = Closing(F, s, st, size)
    from variety.formats.v4_base import Notes
    F = Notes(F, s, st, size)                                            # the last 3 seconds of every film
    return s, F

def sound(s, base, start, end):
    """(ffmpeg inputs, filter graph ending in [a], files to delete): voice, effects and music of a story, whichever it has; ([], '', []) for a silent film."""
    cmd = []; k = len(s['audio']); graph = []; parts = []; tmp = []
    for x in s['audio']: cmd += ['-i', os.path.join(S.REPO, x['mp3'])]
    if k: graph.append(''.join(f'[{i + 1}:a]' for i in range(k)) + f"concat=n={k}:v=0:a=1,atempo={s.get('speed', 1.0)},aresample=48000[v]"); parts.append('[v]')
    try:
        from variety import sfx as X; sfx = X.track(s, base + '.sfx.wav')
    except ImportError: sfx = None
    if sfx: tmp.append(sfx); cmd += ['-i', sfx]; parts.append(f'[{k + len(tmp)}:a]')
    if s.get('music'):
        from variety import align, music as M
        tmp.append(M.track(s['music'], s['total'], base + '.music.wav', lufs=align.voice_lufs(s) + M.UNDER_VOICE_DB if k else M.ALONE_LUFS)); cmd += ['-i', tmp[-1]]; parts.append(f'[{k + len(tmp)}:a]')
    if not parts: return [], '', []
    m = parts[0]
    if len(parts) > 1: graph.append(''.join(parts) + f"amix=inputs={len(parts)}:duration={'first' if k else 'longest'}:normalize=0[m]"); m = '[m]'
    level = -14 if k else -20                                            # a film without a voice is quieter (music.ALONE_LUFS)
    graph.append(f"{m}apad,atrim={start}:{end},asetpts=PTS-STARTPTS,loudnorm=I={level}:TP=-1.5:LRA=9,aresample=48000[a]"); return cmd, ';'.join(graph), tmp

def main():
    a = argparse.ArgumentParser(); a.add_argument('story'); a.add_argument('--out', required=True); a.add_argument('--scale', type=float, default=1.0)
    a.add_argument('--from', dest='f', type=float); a.add_argument('--to', type=float); a.add_argument('--fps', type=int, default=30)
    a.add_argument('--jobs', type=int, default=os.cpu_count()); a.add_argument('--stills'); a.add_argument('--chunk', action='store_true'); a = a.parse_args()
    s, F = build(a.story); W, H = SIZES[s.get('size', '16:9')]; end = min(a.to or s['total'], s['total'])
    a.f = getattr(F, 'T0', 0.0) or 0.0 if a.f is None else a.f
    if a.stills:
        import cv2
        ims = []
        g = core.G(W, H, a.scale if a.scale < 1 else .4)
        for t in map(float, a.stills.split(',')): F.draw(g, t); im = g.bgr(); cv2.putText(im, f'{t:.1f}s', (8, 20), 0, .6, (0, 0, 255), 2); ims.append(im)
        n = 3 if W > H else 5; ims += [np.zeros_like(ims[0])] * (-len(ims) % n)
        cv2.imwrite(a.out + '.png', np.vstack([np.hstack(ims[i:i + n]) for i in range(0, len(ims), n)])); return print(a.out + '.png')
    if s.get('music') and not a.chunk:
        from variety import music
        if s['music'] not in music.PIECES: sys.exit(f"unknown music {s['music']!r}: see python3 -m variety.music --list")
    if a.chunk:
        g = core.G(W, H, a.scale); i0, i1 = round(a.f * a.fps), round(end * a.fps)
        p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{g.pw}x{g.ph}', '-r', str(a.fps), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p', '-threads', '1', a.out], stdin=subprocess.PIPE)
        for i in range(i0, i1): F.draw(g, i / a.fps); p.stdin.write(g.bgr().tobytes())
        p.stdin.close(); sys.exit(p.wait())
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True); n = max(1, a.jobs); base = a.out[:-4]; L = end - a.f; C = []; P = []
    for i in range(n):
        x0, x1 = (round((a.f + L * k / n) * a.fps) / a.fps for k in (i, i + 1)); C.append(f'{base}.c{i}.mp4')
        P.append(subprocess.Popen([sys.executable, '-m', 'variety.render', a.story, '--chunk', '--out', C[-1], '--from', f'{x0:.5f}', '--to', f'{x1:.5f}', '--scale', str(a.scale), '--fps', str(a.fps)], cwd=S.REPO))
    if any([p.wait() for p in P]): sys.exit('a chunk failed')
    open(base + '.txt', 'w').write(''.join(f"file '{os.path.abspath(c)}'\n" for c in C))
    cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', base + '.txt']
    more, graph, tmp = sound(s, base, a.f, end); cmd += more
    if graph: cmd += ['-filter_complex', graph, '-map', '0:v', '-map', '[a]', '-c:a', 'aac', '-b:a', '160k']
    cmd += ['-c:v', 'copy', '-movflags', '+faststart', '-shortest', a.out]
    subprocess.check_call(cmd); [os.remove(c) for c in C + [base + '.txt'] + tmp]; print(a.out, f'{L:.1f}s')
if __name__ == '__main__': main()
