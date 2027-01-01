#!/usr/bin/env python3
"""SCAITECHS reel renderer (v1.1, 13 Dec 2026).

Turns episodes/<ep>/reel/reel.json (tools/make_reel_script.py) into a 2:40-3:00 vertical reel: hook, title card,
5-7 chapters each with its own animated visual (cards, flow, stat counter, checklist), why it matters, closing card.
Reuses the teaser drawing kit (renderer/teaser.py) and adds:
  - a chapter strip at the bottom of every frame (current chapter, n of N), as for the long videos;
  - a different transition per chapter (wipe, zoom, hexagon reveal, slide), so reels do not all look the same;
  - an optional AI presenter: if episodes/<ep>/reel/presenter.mp4 exists (talking-head clip of a synthetic,
    invented person, same length as the narration), it is shown in a round frame on the hook, title, why and
    closing scenes and in a small corner bubble elsewhere, always with an "AI presenter" label.
Shapes: 916 (1080x1920, default) and 169 (1920x1080).

usage: python3 renderer/reel.py episodes/mas92_ep01 [--ratios 916,169] [--silent] [--to 20]
                                [--stills 3,40,90] [--still-dir out/stills] [--out-dir out]
"""
import argparse, json, math, os, subprocess, sys
import cairocffi as cairo

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import teaser as TZ
from teaser import Text, rgb, clamp, ease_out, ease_back, ease_io, words, caption_chunks, write_srt, audio_len

FPS = TZ.FPS
SIZES = {"916": (1080, 1920), "169": (1920, 1080)}
TRANSITIONS = ["wipe", "zoom", "hex", "slide"]


def plan(data, paras, total=None):
    ch = data["chapters"]
    kinds = [("hook", None), ("title", None)] + [("chapter", i) for i in range(len(ch))] + [("why", None), ("cta", None)]
    draft = [data["hook"], f'{data["series"]}: {data["title"]}.'] + [f'{c["title"]}. {c["narration"]}' for c in ch] + \
            [data["why"], "The full video, with every step and diagram, is on scaitechs.com."]
    # 26 Dec 2026: new shorts and reels open on the problem and go straight on, without a title card ("opening": "problem")
    if data.get("opening") == "problem":
        kinds.pop(1); draft.pop(1)
    texts = paras if len(paras) == len(kinds) else draft
    est = [max(2.8, words(t) / 2.55 + 0.5) for t in texts]
    tail = 4.0 + TZ.NOTES_S
    est[-1] += tail
    if total:
        lead = 0.3; speech = sum(est) - tail; k = (total - lead) / speech
        est = [e * k for e in est[:-1]] + [(est[-1] - tail) * k + tail]; est[0] += lead
    out, t = [], 0.0
    for (kind, payload), txt, d in zip(kinds, texts, est):
        out.append((kind, payload, t, t + d, txt)); t += d
    return out


class Presenter:
    """Decodes reel/presenter.mp4 once into a small square BGRA buffer per frame (streamed, not held in memory)."""
    def __init__(self, path, size):
        self.size = size; self.proc = None; self.k = -1; self.surf = None
        if path and os.path.exists(path):
            self.proc = subprocess.Popen(
                ["ffmpeg", "-loglevel", "error", "-i", path, "-vf",
                 f"fps={FPS},crop=min(iw\\,ih):min(iw\\,ih),scale={size}:{size}",
                 "-f", "rawvideo", "-pix_fmt", "bgra", "-"], stdout=subprocess.PIPE)

    def at(self, k):
        if not self.proc:
            return None
        n = self.size * self.size * 4
        while self.k < k:
            buf = self.proc.stdout.read(n)
            if len(buf) < n:
                self.proc = None; return self.surf
            self.k += 1
            self.surf = cairo.ImageSurface.create_for_data(bytearray(buf), cairo.FORMAT_ARGB32, self.size, self.size)
        return self.surf


class Reel(TZ.Teaser):
    def __init__(self, ep_dir, ratio, data, theme):
        TZ.SIZES.setdefault(ratio, SIZES[ratio])
        super().__init__(ep_dir, ratio, data, theme)
        if ratio == "916":
            self.box = (90, 300, self.W - 90, 1330); self.cap_y = 1440
        pres = os.path.join(ep_dir, os.environ.get("REEL_SUBDIR", "reel"), "presenter.mp4")
        self.pres = Presenter(pres, 420 if ratio == "916" else 360)
        self.label = data.get("avatar", {}).get("label", "AI presenter")
        if ratio == "169" and self.pres.proc:   # keep text clear of the presenter column on wide frames
            x0, y0, x1, y1 = self.box; self.box = (x0, y0, x1 - 420 * self.u, y1)

    # ---------------------------------------------------------- chapter visuals
    def card(self, cr, x, y, w, h, title, body, p, hi):
        acc = rgb(self.C["accent"]); u = self.u
        cr.save(); cr.translate(0, (1 - ease_out(p)) * 60 * u)
        self.rrect(cr, x, y, w, h, 22 * u); cr.set_source_rgba(1, 1, 1, 0.10 + 0.08 * hi); cr.fill_preserve()
        cr.set_line_width(3 * u); cr.set_source_rgba(*acc, 0.35 + 0.65 * hi); cr.stroke()
        cr.rectangle(x, y + 18 * u, 8 * u, h - 36 * u); cr.set_source_rgba(*acc, ease_out(p)); cr.fill()
        ts = 46 * u if self.ratio == "916" else 34 * u
        tl, s1 = Text.fit(cr, title, ts, w - 60 * u, 2); Text.set(cr, s1, True)
        yy = y + 26 * u
        for l in tl:
            cr.move_to(x + 32 * u, yy + s1); cr.set_source_rgba(1, 1, 1, clamp(p * 1.5)); cr.show_text(l); yy += s1 * 1.2
        if body:
            bl, s2 = Text.fit(cr, body, ts * 0.72, w - 60 * u, 2, bold=False); Text.set(cr, s2, False)
            for l in bl:
                cr.move_to(x + 32 * u, yy + s2 + 6 * u); cr.set_source_rgba(*rgb(self.C["on_dark_muted"]), clamp(p * 1.5 - 0.3)); cr.show_text(l); yy += s2 * 1.25
        cr.restore()

    def visual(self, cr, v, x, y, w, h, lt, dur):
        u = self.u; acc = rgb(self.C["accent"])
        kind = v.get("type"); items = v.get("items", [])
        if kind == "stat":
            p = ease_out(lt / 1.2); val = v.get("value", "")
            num = "".join(ch for ch in val if ch.isdigit() or ch in ".,")
            try:
                f = float(num.replace(",", "")); shown = val.replace(num, (f"{f * p:.0f}" if f == int(f) else f"{f * p:.1f}"))
            except ValueError:
                shown = val
            cx, cy = x + w / 2, y + h * 0.42; r = min(w, h) * 0.36
            cr.set_line_width(22 * u); cr.arc(cx, cy, r, 0, 2 * math.pi); cr.set_source_rgba(1, 1, 1, 0.12); cr.stroke()
            cr.arc(cx, cy, r, -math.pi / 2, -math.pi / 2 + 2 * math.pi * p); cr.set_source_rgb(*acc); cr.stroke()
            ls, s = Text.fit(cr, shown, r * 0.75, r * 1.6, 1); Text.set(cr, s, True)
            tw = cr.text_extents(ls[0])[4]; cr.move_to(cx - tw / 2, cy + s * 0.35); cr.set_source_rgb(1, 1, 1); cr.show_text(ls[0])
            bl, s2 = Text.fit(cr, v.get("label", ""), 40 * u, w, 3, bold=False); Text.set(cr, s2, False)
            for k, l in enumerate(bl):
                tw = cr.text_extents(l)[4]; cr.move_to(cx - tw / 2, cy + r + 70 * u + k * s2 * 1.3)
                cr.set_source_rgba(*rgb(self.C["on_dark_muted"]), clamp((lt - 0.8) / 0.5)); cr.show_text(l)
            return
        n = max(1, len(items))
        step = max(0.5, min(dur * 0.6 / n, 2.2))        # items arrive across the first 60% of the chapter
        active = min(n - 1, int(lt / step)) if lt > 0 else 0
        if kind == "flow":
            vertical = self.ratio == "916"
            gap = 34 * u
            if vertical:
                bh = min(170 * u, (h - gap * (n - 1)) / n); bw_ = w
            else:
                bw_ = (w - gap * (n - 1)) / n; bh = h * 0.6
            for k, it in enumerate(items):
                p = clamp((lt - k * step) / 0.5)
                if p <= 0: continue
                bx = x if vertical else x + k * (bw_ + gap); by = y + k * (bh + gap) if vertical else y + h * 0.2
                self.card(cr, bx, by, bw_, bh, it["title"], it.get("body", ""), p, 1.0 if k == active else 0.0)
                if k < n - 1 and lt > (k + 1) * step - 0.2:
                    q = ease_out((lt - (k + 1) * step + 0.2) / 0.4); cr.set_source_rgb(*acc); cr.set_line_width(6 * u)
                    if vertical:
                        ax = bx + bw_ / 2; ay = by + bh + 4 * u
                        cr.move_to(ax, ay); cr.line_to(ax, ay + (gap - 8 * u) * q); cr.stroke()
                    else:
                        ay = by + bh / 2; ax = bx + bw_ + 4 * u
                        cr.move_to(ax, ay); cr.line_to(ax + (gap - 8 * u) * q, ay); cr.stroke()
            return
        # cards and checklist: a grid (2 columns on wide frames), the current item highlighted
        cols = 1 if self.ratio == "916" else 2
        rows = math.ceil(n / cols); gap = 26 * u
        ch = min(235 * u, (h - gap * (rows - 1)) / rows); cw = (w - gap * (cols - 1)) / cols
        for k, it in enumerate(items):
            p = clamp((lt - k * step) / 0.5)
            if p <= 0: continue
            cx = x + (k % cols) * (cw + gap); cy = y + (k // cols) * (ch + gap)
            title = ("✓  " if kind == "checklist" else "") + it["title"]
            self.card(cr, cx, cy, cw, ch, title, it.get("body", ""), p, 1.0 if k == active else 0.0)

    # ---------------------------------------------------------- transitions and chrome
    def transition(self, cr, kind, lt):
        """Paints an accent sweep over the first 0.55 s of a chapter; style rotates per chapter."""
        p = clamp(lt / 0.55)
        if p >= 1: return
        W, H = self.W, self.H; acc = rgb(self.C["accent"]); a = 1 - ease_io(p)
        if kind == "wipe":
            cr.rectangle(W * ease_io(p) * 1.1 - W * 0.1, 0, W * 0.25, H); cr.set_source_rgba(*acc, 0.85 * a); cr.fill()
        elif kind == "zoom":
            cr.arc(W / 2, H / 2, max(W, H) * ease_out(p), 0, 2 * math.pi); cr.set_line_width(80 * self.u)
            cr.set_source_rgba(*acc, 0.7 * a); cr.stroke()
        elif kind == "hex":
            self.hexagon(cr, W / 2, H / 2, max(W, H) * (0.1 + ease_out(p)), p); cr.set_line_width(60 * self.u)
            cr.set_source_rgba(*acc, 0.75 * a); cr.stroke()
        else:
            cr.rectangle(0, H * (1 - ease_io(p)) - H * 0.1, W, H * 0.12); cr.set_source_rgba(*acc, 0.8 * a); cr.fill()

    def chapter_strip(self, cr, idx, n, title):
        W, H, u = self.W, self.H, self.u
        y = H - 70 * u; h = 46 * u
        cr.rectangle(0, y - 8 * u, W, h + 16 * u); cr.set_source_rgba(0, 0, 0, 0.35); cr.fill()
        Text.set(cr, 24 * u, True)
        lab = f"CHAPTER {idx + 1} OF {n}" if idx is not None else "SCAITECHS LTD"
        cr.move_to(40 * u, y + h * 0.68); cr.set_source_rgb(*rgb(self.C.get("kicker", self.C["accent"]))); cr.show_text(lab)
        lw = cr.text_extents(lab)[4]
        if title:
            ls, s = Text.fit(cr, title, 24 * u, W - lw - 140 * u, 1, bold=False); Text.set(cr, s, False)
            cr.move_to(70 * u + lw, y + h * 0.68); cr.set_source_rgba(1, 1, 1, 0.9); cr.show_text(ls[0])
        for k in range(n):  # segment bar
            seg = (W - 80 * u) / n
            cr.rectangle(40 * u + k * seg, y - 14 * u, seg - 6 * u, 6 * u)
            cr.set_source_rgba(*(rgb(self.C["accent"]) if idx is not None and k <= idx else (1, 1, 1)),
                               1 if idx is not None and k <= idx else 0.25); cr.fill()

    def presenter(self, cr, k, big, lt, kind=""):
        s = self.pres.at(k)
        if s is None: return
        u = self.u; size = self.pres.size
        if self.ratio == "916":
            if kind == "cta":
                d = 300 * u; cx = self.W / 2; cy = 290 * u           # above the closing card
            else:
                d = 360 * u; cx = self.W / 2; cy = self.box[3] - d / 2  # under the text, above the captions
        else:
            d = 330 * u; cx = self.W - 90 * u - d / 2; cy = self.H / 2 + 40 * u
        a = clamp(lt / 0.4)
        cr.save(); cr.arc(cx, cy, d / 2, 0, 2 * math.pi); cr.clip()
        cr.translate(cx - d / 2, cy - d / 2); cr.scale(d / size, d / size); cr.set_source_surface(s, 0, 0); cr.paint_with_alpha(a)
        cr.restore()
        cr.arc(cx, cy, d / 2, 0, 2 * math.pi); cr.set_line_width(6 * u); cr.set_source_rgba(*rgb(self.C["accent"]), a); cr.stroke()
        Text.set(cr, 20 * u, True); lab = self.label if big else "AI presenter"
        tw = cr.text_extents(lab)[4]
        self.rrect(cr, cx - tw / 2 - 14 * u, cy + d / 2 + 8 * u, tw + 28 * u, 34 * u, 17 * u); cr.set_source_rgba(0, 0, 0, 0.6 * a); cr.fill()
        cr.move_to(cx - tw / 2, cy + d / 2 + 31 * u); cr.set_source_rgba(1, 1, 1, a); cr.show_text(lab)

    # ---------------------------------------------------------- scenes
    def scene(self, cr, kind, payload, lt, dur, t):
        if kind != "chapter":
            return super().scene(cr, "point" if kind == "never" else kind, payload, lt, dur, t)
        x0, y0, x1, y1 = self.box; bw = x1 - x0; u = self.u; acc = rgb(self.C["accent"])
        c = self.data["chapters"][payload]
        out = clamp((dur - lt) / 0.35)
        cr.push_group()
        Text.set(cr, 30 * u, True)
        cr.move_to(x0, y0 + 30 * u); cr.set_source_rgba(*rgb(self.C.get("kicker", self.C["accent"])), clamp(lt / 0.3))
        cr.show_text(f"{payload + 1:02d} / {len(self.data['chapters']):02d}")
        tw = bw - (240 * u if self.pres.proc or self.pres.surf else 0)
        lines, size = Text.fit(cr, c["title"], (92 if self.ratio == "916" else 80) * u, tw, 2)
        hgt = self.kinetic(cr, lines, size, x0, y0 + 60 * u, lt - 0.15, stagger=0.06)
        cr.rectangle(x0, y0 + 80 * u + hgt, 200 * u * ease_out((lt - 0.4) / 0.5), 10 * u); cr.set_source_rgb(*acc); cr.fill()
        vy = y0 + 130 * u + hgt
        if self.ratio == "916":
            self.visual(cr, c["visual"], x0, vy, bw, y1 - vy, lt - 0.6, dur)
        else:
            self.visual(cr, c["visual"], x0, vy, bw, y1 - vy, lt - 0.6, dur)
        cr.pop_group_to_source(); cr.paint_with_alpha(out)

    def frame(self, t, timeline, caps, total):
        cr = cairo.Context(self.surf)
        if t >= total - TZ.NOTES_S:
            self.notes_card(cr, t - total + TZ.NOTES_S); self.surf.flush(); return self.surf
        cur = next((s for s in timeline if s[2] <= t < s[3]), timeline[-1])
        kind, payload, t0, t1, _ = cur
        self.background(cr, t, t - t0)
        if kind != "cta":
            self.header(cr, 1.0)
        self.scene(cr, kind, payload, t - t0, t1 - t0, t)
        if kind == "chapter":
            self.transition(cr, TRANSITIONS[(payload + self.data.get("style", 0)) % 4], t - t0)
        k = int(t * FPS)
        if kind in self.data.get("avatar", {}).get("segments", []):
            self.presenter(cr, k, True, t - t0, kind)
        else:
            self.pres.at(k)  # keep the decoder in step
        c = next((c for c in caps if c[0] <= t < c[1]), None)
        if c and kind != "cta":
            self.caption(cr, c[2], t - c[0])
        n = len(self.data["chapters"])
        if kind != "cta":
            self.chapter_strip(cr, payload if kind == "chapter" else None, n,
                               self.data["chapters"][payload]["title"] if kind == "chapter" else self.data["title"])
        self.progress(cr, t, total)
        self.surf.flush()
        return self.surf


def build_timeline(ep, silent=False):
    """reel.json (house style applied), timeline, narration path, atempo and total length; shared with tools/avatar.py."""
    import house_style
    rd = os.path.join(ep, os.environ.get("REEL_SUBDIR", "reel"))   # REEL_SUBDIR=short: the 2-3 min short (v3 plans, 21 Dec 2026)
    data = house_style.apply(json.load(open(os.path.join(rd, "reel.json"), encoding="utf-8")))
    rcfg = json.load(open(os.path.join(rd, "episode.json"), encoding="utf-8"))
    ssml = sorted(f for f in os.listdir(os.path.join(rd, "ssml")) if f.endswith("_part1.ssml"))
    paras = TZ.ssml_paragraphs(os.path.join(rd, "ssml", ssml[-1])) if ssml else []
    mp3 = os.path.join(rd, rcfg["parts"].replace("{n}", "1"))
    audio = None if silent or not os.path.exists(mp3) else mp3
    alen = audio_len(audio) if audio else None
    atempo = None
    room = data.get("max_seconds", 179) - 4 - TZ.NOTES_S
    if alen and alen > room:      # hard cap: speed up slightly rather than overrun
        atempo = min(1.10, alen / room); alen /= atempo
    timeline = plan(data, paras, alen)
    return data, timeline, audio, atempo, timeline[-1][3]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("episode"); ap.add_argument("--ratios", default="916")
    ap.add_argument("--silent", action="store_true"); ap.add_argument("--to", type=float)
    ap.add_argument("--stills", default=""); ap.add_argument("--still-dir", default="out/stills")
    ap.add_argument("--out-dir", default="out")
    a = ap.parse_args()
    ep = a.episode.rstrip("/")
    import house_style
    data, timeline, audio, atempo, total = build_timeline(ep, a.silent)
    theme = TZ.theme_for(ep, data)
    caps = [c for s in timeline if s[0] != "cta" for c in caption_chunks(house_style.caps(s[4]), s[2], s[3])]
    end = min(total, a.to) if a.to else total
    os.makedirs(a.out_dir, exist_ok=True)
    print(f"{data['name']}: theme {theme}, {len(data['chapters'])} chapters, {total:.1f}s"
          f"{' (silent draft)' if not audio else ''}{f' atempo {atempo:.3f}' if atempo else ''}", flush=True)
    write_srt(os.path.join(a.out_dir, f"{data['name']}.srt"), caps)
    for ratio in a.ratios.split(","):
        rz = Reel(ep, ratio, data, theme)
        if a.stills:
            os.makedirs(a.still_dir, exist_ok=True)
            for s in a.stills.split(","):
                rz.frame(float(s), timeline, caps, total).write_to_png(os.path.join(a.still_dir, f"{data['name']}_{ratio}_{float(s):05.1f}.png"))
            continue
        out = os.path.join(a.out_dir, f"{data['name']}_{ratio}.mp4")
        cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{rz.W}x{rz.H}",
               "-r", str(FPS), "-i", "-"]
        if audio:
            cmd += ["-i", audio, "-map", "0:v", "-map", "1:a", "-c:a", "aac", "-b:a", "160k", "-t", f"{end:.3f}",
                    "-filter:a", (f"atempo={atempo:.4f}," if atempo else "") + "apad"]
        cmd += ["-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p", "-movflags", "+faststart", out]
        ff = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        for k in range(int(end * FPS)):
            ff.stdin.write(bytes(rz.frame(k / FPS, timeline, caps, total).get_data()))
        ff.stdin.close(); ff.wait()
        if ff.returncode: raise SystemExit(f"ffmpeg failed for {out}")
        print(f"  {out}", flush=True)


if __name__ == "__main__":
    main()
