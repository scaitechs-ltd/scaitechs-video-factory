#!/usr/bin/env python3
"""SCAITECHS video engine v3 (Visual Standard v3, 22 Dec 2026).

  python3 -m renderer.v3.engine --plan work/ep00_plan.json --out out/ep00_v3.mp4 [--from 0 --to 60] [--jobs 2]
      [--height 1080|720] [--shots episodes/<ep>/v3/shots.json] [--stills 5,30,60]

plan.json comes from tools/cues_v3_plan.py. Frames are drawn with cairo (immediate mode, 1920x1080 design space),
piped as raw BGRA to ffmpeg (H.264 -preset veryfast), rendered in time chunks on --jobs processes, then joined and
muxed with the narration + ducked music bed + SFX mix."""
import argparse, json, math, os, subprocess, sys, time
from multiprocessing import Pool
import cairo

if __package__ in (None, ""):
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
    __package__ = "v3"
from . import gfx, kit, director, audio  # noqa: E402
from . import scenes as S  # noqa: E402

FPS = 30
XF = 0.28
H_PIP = 760   # cross-dissolve between scenes inside a chapter (s)


class Film:
    def __init__(self, plan_path):
        self.plan = json.load(open(plan_path, encoding="utf-8"))
        self.voice = kit.Voice(self.plan.get("audio"))
        self.ident, self.objs, self.chapters, self.sfx, self.ctx = director.direct(self.plan, self.voice)
        self.total = self.plan["duration"] + director.TAIL
        self.wipes = [(c["t0"], i, c) for i, c in enumerate(self.chapters) if c["t0"] > 1.0]
        self.bar = [c for c in self.chapters if c["kind"] != "intro"]
        self.sentences = self.plan["sentences"]

    def scene_at(self, t):
        for i, o in enumerate(self.objs):
            if o.t0 <= t < o.t1: return i
        return len(self.objs) - 1 if t >= self.objs[-1].t0 else 0

    def draw_scene(self, cr, o, t):
        # camera accents: a gentle punch-in at each accent time, plus a slow drift through the scene
        z = 1.0 + 0.012 * math.sin((t - o.t0) * 0.35)
        for a in getattr(o, "accents", []):
            z += 0.03 * gfx.ease(gfx.lin(t, a, 0.45))
        if o.layout in ("hook", "endcard", "title", "title_roadmap"): z = 1.0
        cr.save()
        if abs(z - 1) > 1e-4:
            cr.translate(gfx.W / 2, gfx.H / 2); cr.scale(z, z); cr.translate(-gfx.W / 2, -gfx.H / 2)
        o.draw(cr, t)
        cr.restore()

    def frame(self, surf, cr, t, tmp, k=1.0):
        i = self.scene_at(t); o = self.objs[i]
        self.draw_scene(cr, o, t)
        # dissolve from the previous scene (not at chapter starts: the wipe covers those)
        if i > 0 and t - o.t0 < XF and not any(abs(o.t0 - w[0]) < 0.05 for w in self.wipes):
            p = self.objs[i - 1]
            tcr = cairo.Context(tmp); tcr.scale(k, k); tcr.set_source_rgb(0, 0, 0); tcr.paint(); self.draw_scene(tcr, p, t)
            cr.set_source_surface(tmp, 0, 0); cr.paint_with_alpha(1 - gfx.ease((t - o.t0) / XF))
        mode = o.mode
        if o.layout not in ("hook", "title", "title_roadmap", "endcard"):
            _, cc = self.plan["_chapter_of"](t)
            ci = self.bar.index(cc) if cc in self.bar else None
            if o.layout not in ("photo_split",): kit.logo_bug(cr, mode if o.layout != "photo_frame" else "light")
            kit.progress(cr, t, self.bar, self.total, self.ident["progress"], "dark" if mode == "dark" or o.layout.startswith("photo_") else "light",
                         ci)
            if o.captions: kit.captions(cr, t, self.sentences, mode)
            if o.sc["attrs"].get("pip") and o.layout not in ("recap", "recap_site", "split_compare", "code_swap", "presenter_split", "presenter_right"):
                kit.pip_card(cr, t, o.t0 + 0.3, self.plan.get("presenter_name", "Mark"), self.voice, y=H_PIP, t_out=o.t1 + 0.3)
        for tc, idx, c in self.wipes:
            if abs(t - tc) < 0.4:
                kit.chapter_wipe(cr, t, tc, self.ident["chapter_card"], c["label"], c["title"] if c["kind"] != "close" else "Recap and next steps")
        surf.flush()


def render_range(args):
    plan_path, a, b, out, height = args
    film = Film(plan_path)
    W, H = gfx.W, gfx.H
    ow, oh = (1280, 720) if height == 720 else (W, H)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, ow, oh); cr = cairo.Context(surf)
    tmp = cairo.ImageSurface(cairo.FORMAT_ARGB32, ow, oh)
    k = ow / W
    cr.scale(k, k)
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{ow}x{oh}", "-r", str(FPS), "-i", "-",
           "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-maxrate", "2400k", "-bufsize", "4800k", "-pix_fmt", "yuv420p",
           "-threads", "1", "-g", "60", out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    f0, f1 = int(round(a * FPS)), int(round(b * FPS))
    t_start = time.time()
    for f in range(f0, f1):
        t = f / FPS
        cr.save(); cr.set_source_rgb(0, 0, 0); cr.paint(); cr.restore()
        film.frame(surf, cr, t, tmp, k)
        p.stdin.write(surf.get_data())
        if (f - f0) % 300 == 0:
            print(f"[{os.path.basename(out)}] {t:.1f}s  {(f - f0) / max(1e-3, time.time() - t_start):.1f} fps", flush=True)
    p.stdin.close(); p.wait()
    return out


def stills(plan_path, times, outdir, height=720):
    os.makedirs(outdir, exist_ok=True)
    film = Film(plan_path); W, H = gfx.W, gfx.H
    ow, oh = (1280, 720) if height == 720 else (W, H)
    out = []
    for t in times:
        surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, ow, oh); cr = cairo.Context(surf); cr.scale(ow / W, ow / W)
        tmp = cairo.ImageSurface(cairo.FORMAT_ARGB32, ow, oh)
        film.frame(surf, cr, t, tmp, ow / W)
        p = os.path.join(outdir, f"still_{t:07.2f}.png"); surf.write_to_png(p); out.append(p)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--plan", required=True); ap.add_argument("--out", required=True)
    ap.add_argument("--from", dest="t_from", type=float, default=0.0); ap.add_argument("--to", dest="t_to", type=float, default=None)
    ap.add_argument("--jobs", type=int, default=2); ap.add_argument("--chunk", type=float, default=30.0)
    ap.add_argument("--height", type=int, default=1080); ap.add_argument("--shots", default=None)
    ap.add_argument("--stills", default=None); ap.add_argument("--work", default=None)
    a = ap.parse_args()
    film = Film(a.plan)
    if a.shots:
        os.makedirs(os.path.dirname(os.path.abspath(a.shots)), exist_ok=True)
        json.dump(director.shots_json(film.plan, film.ident, film.objs, film.chapters, film.sfx), open(a.shots, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
        print("shots ->", a.shots)
    if a.stills:
        for p in stills(a.plan, [float(x) for x in a.stills.split(",")], a.out, a.height): print(p)
        return
    work = a.work or (os.path.splitext(a.out)[0] + "_work"); os.makedirs(work, exist_ok=True)
    t_to = min(a.t_to or film.total, film.total)
    cuts = []; t = a.t_from
    while t < t_to - 1e-6:
        cuts.append((t, min(t_to, t + a.chunk))); t += a.chunk
    jobs = [(a.plan, x, y, os.path.join(work, f"chunk_{i:03d}.mp4"), a.height) for i, (x, y) in enumerate(cuts)]
    t0 = time.time()
    with Pool(a.jobs) as pool:
        parts = pool.map(render_range, jobs, chunksize=1)
    print(f"video chunks done in {time.time() - t0:.0f}s")
    lst = os.path.join(work, "chunks.txt"); open(lst, "w").write("".join(f"file '{os.path.abspath(p)}'\n" for p in parts))
    vid = os.path.join(work, "video.mp4")
    subprocess.check_call(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", vid])
    mix = os.path.join(work, "mix.wav")
    audio.build_mix(film.plan["audio"], film.sfx, film.total, mix, work)
    subprocess.check_call(["ffmpeg", "-v", "error", "-y", "-i", vid, "-ss", str(a.t_from), "-t", str(t_to - a.t_from), "-i", mix,
                           "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", a.out])
    print("->", a.out, f"{os.path.getsize(a.out) / 1e6:.1f} MB")


if __name__ == "__main__":
    main()
