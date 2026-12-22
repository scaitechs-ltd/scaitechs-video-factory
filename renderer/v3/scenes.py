"""Scene types of the v3 engine. Each scene: schedule() -> [(t, label)] of picture changes (used by the gate),
draw(cr, t) draws the whole frame content for time t (background included). Layout names are the templates the
gate counts; the director picks them so the same template never runs twice in a row."""
import math, re
import cairo
from . import gfx, kit
from .gfx import (W, H, src, rgb, text, para, box, shadow, rrect_path, lingrad, radgrad, arrow, check_mark, cross_mark, ring,
                  icon, icon_for, ein, lin, ease, out_cubic, out_back, out_expo, clamp, lerp, font, tw, wrap, fit_size, iso_block, iso_pt)
from .illustrations import Plate
from .media import KB


def media_plate(sc):
    """MediaPlate for the asset the director picked for this cue (photo family), else None."""
    f = sc.get("_media")
    if not f: return None
    from .media import Library, MediaPlate
    a = next((x for x in Library.get().assets if x.file == f), None)
    return MediaPlate(a, sc.get("_duo", 0.0)) if a else None

M = kit.MARGIN


def norm(w):
    return re.sub(r"[^a-z0-9]", "", w.lower())


def caps(s):
    s = s or ""
    for a, b in ((r"\bOracle\b", "ORACLE"), (r"\bSQL Server\b", "SQL SERVER"), (r"\bDb2\b", "DB2")):
        s = re.sub(a, b, s)
    return s.replace("->", "→")


def items_of(v):
    return [x.strip() for x in re.split(r";", v or "") if x.strip()]


TOKEN_COL = {"DB2": "blue", "ORACLE": "red", "SQL SERVER": "slate"}


class Ctx:
    def __init__(self, plan, ident, voice):
        self.plan, self.id, self.voice = plan, ident, voice
        self.words = [(norm(w[0]), w[1], w[2]) for s in plan["sentences"] for w in s["words"]]

    def find(self, phrase, t0, t1, default=None):
        """Start time of the first occurrence of phrase (by words) between t0 and t1."""
        ph = [norm(x) for x in phrase.split() if norm(x)]
        if not ph: return default
        for i, (w, a, b) in enumerate(self.words):
            if a < t0 - 0.2 or a > t1: continue
            if w.startswith(ph[0]) and all(i + k < len(self.words) and self.words[i + k][0].startswith(ph[k]) for k in range(len(ph))):
                return a
        return default


# ====================================================================== base
class Scene:
    layout = "base"; mode = "light"; captions = True; family = "drawn"

    def __init__(self, sc, ctx):
        self.sc, self.ctx, self.a, self.p = sc, ctx, sc.get("attrs", {}), sc.get("payload") or {}
        self.t0, self.t1 = sc["t0"], sc["t1"]
        self.d = max(0.5, self.t1 - self.t0)
        self.id = ctx.id; self.heading = caps(self.a.get("text", ""))
        self.steps = [s for s in sc.get("steps", []) if s.get("t") is not None]
        self.photo_bg = media_plate(sc) if sc.get("_photo_bg") else None
        if self.photo_bg: self.family = "photo"
        self.setup()

    def setup(self): pass

    def at(self, phrase, frac=0.3):
        return self.ctx.find(phrase, self.t0, self.t1, self.t0 + self.d * frac)

    def sched(self): return []

    def schedule(self):
        ev = [(self.t0, "cut")] + [(t, l) for t, l in self.sched() if self.t0 < t < self.t1]
        return sorted(ev)

    def bg(self, cr, t, glow=(0.78, 0.2)):
        if self.photo_bg:   # photo family: real photo behind a drawn card (challenger, presenter)
            self.photo_bg.paint(cr, t, clamp((t - self.t0) / self.d), KB[self.sc.get("_kb", "in")])
            src(cr, "night", 0.6); cr.paint(); kit.vignette(cr, 0.4)
            return
        kit.background(cr, self.mode, t, self.id["motif"], glow)

    def head(self, cr, t, s=None, y=182, size=60, color=None, kicker=None, a=1.0, x=M):
        s = s if s is not None else self.heading
        if not s: return
        k = ein(t, self.t0 + 0.05, 0.5)
        col = color or ("#FFFFFF" if self.mode == "dark" else "ink")
        if kicker:
            text(cr, x, y - size - 4, kicker.upper(), "semi", 24, "cyan" if self.mode == "dark" else "blue", a * k, track=3)
        size = fit_size(cr, s, "display", size, W - 2 * M)
        cr.save(); cr.rectangle(0, y - size - 10, W, size * 1.5); cr.clip()
        text(cr, x, y + (1 - k) * 40, s, "display", size, col, a * k)
        cr.restore()
        src(cr, "cyan", a * k); cr.rectangle(x, y + 22, 90 * ein(t, self.t0 + 0.25, 0.5), 6); cr.fill()

    def draw(self, cr, t):
        self.bg(cr, t)


# ====================================================================== hook (cold open, first 3 s)
class Hook(Scene):
    layout = "hook"; mode = "dark"; captions = False

    def setup(self):
        mp = media_plate(self.sc)
        self.plate = mp or Plate(self.a.get("broll", "road"), 1)
        if mp: self.family = "photo"
        self.phr = [x.strip() + "." for x in self.heading.split(".") if x.strip()] or [self.heading]
        self.tiles = self.ctx.plan.get("_shorts", [])[:10]

    def sched(self):
        return [(self.t0 + 0.1, "punch1"), (self.t0 + 0.9, "punch2"), (self.t0 + 2.0, "tiles"), (self.t0 + 3.3, "series")]

    def draw(self, cr, t):
        u = t - self.t0
        self.plate.paint(cr, t, clamp(u / self.d), (1.0, 1.22, 0, 40))
        cr.set_source(lingrad(0, 0, 0, H, [(0, "#000000", 0.25), (0.6, "#000000", 0.35), (1, "#000000", 0.8)])); cr.paint()
        style = self.id["title_seq"]
        for i, ph in enumerate(self.phr[:2]):
            ts = self.t0 + 0.1 + i * 0.8
            k = lin(t, ts, 0.45)
            if k <= 0: continue
            y = 380 + i * 150; size = 130
            if style == "punch":
                sc = lerp(1.5, 1.0, out_expo(k)); cr.save(); cr.translate(W / 2, y - 40); cr.scale(sc, sc)
                text(cr, 0, 40, ph, "hero", size, "#FFFFFF" if i == 0 else "cyan", clamp(k * 2), "center"); cr.restore()
            elif style == "slide":
                cr.save(); cr.rectangle(0, y - size, W, size * 1.3); cr.clip()
                text(cr, W / 2, y + (1 - out_cubic(k)) * size * 1.2, ph, "hero", size, "#FFFFFF" if i == 0 else "cyan", 1, "center"); cr.restore()
            elif style == "typewriter":
                n = int(len(ph) * clamp(k * 1.4))
                text(cr, W / 2 - tw(cr, ph, "hero", size) / 2, y, ph[:n], "hero", size, "#FFFFFF" if i == 0 else "cyan")
                if n < len(ph) and int(t * 6) % 2 == 0:
                    src(cr, "cyan"); cr.rectangle(W / 2 - tw(cr, ph, "hero", size) / 2 + tw(cr, ph[:n], "hero", size) + 6, y - size * 0.75, 10, size * 0.8); cr.fill()
            else:  # split
                off = (1 - out_cubic(k)) * 500 * (-1 if i == 0 else 1)
                text(cr, W / 2 + off, y, ph, "hero", size, "#FFFFFF" if i == 0 else "cyan", clamp(k * 2), "center")
        # ten tiles flick into a row
        n = len(self.tiles) or 10
        tw_ = (W - 2 * M - 9 * 16) / 10
        for i in range(n):
            k = out_back(lin(t, self.t0 + 2.0 + i * 0.07, 0.35))
            if k <= 0: continue
            x = M + i * (tw_ + 16); y = 700 + (1 - k) * 80
            box(cr, x, y, tw_, 96, fill="deep", r=12, a=0.85 * clamp(k)); box(cr, x, y, tw_, 96, stroke="cyan", lw=2, r=12, a=0.7 * clamp(k))
            lab = self.tiles[i] if i < len(self.tiles) else ""
            icon(cr, icon_for(lab), x + 34, y + 48, 34, "cyan", clamp(k))
            para(cr, x + 62, y + 42, lab, "semi", 18, "#FFFFFF", tw_ - 70, 1.15, clamp(k), maxlines=2)
        k = ein(t, self.t0 + 3.2, 0.5)
        series = self.ctx.plan.get("series") or ""
        text(cr, W / 2, 940, series.upper(), "semi", 28, "mute_d", k, "center", track=4)
        kit.vignette(cr, 0.35)


# ====================================================================== title slide
class Title(Scene):
    layout = "title"; mode = "dark"; captions = False

    def setup(self):
        if not self.ctx.plan.get("_has_roadmap"):
            self.layout = "title_roadmap"
            self.chs = [c for c in self.ctx.plan["_chapters"] if c["kind"] == "chapter"]

    def draw_roadmap(self, cr, t):
        x, y = 1100, 250
        text(cr, x, y, "WHAT YOU'LL GET", "semi", 26, "cyan", ein(t, self.t0 + 0.2, 0.4), track=4)
        step = min(0.18, (self.d - 1.0) / max(1, len(self.chs)))
        for i, c in enumerate(self.chs):
            k = out_cubic(lin(t, self.t0 + 0.4 + i * step, 0.35))
            if k <= 0: continue
            yy = y + 50 + i * 72
            src(cr, "cyan", k); cr.arc(x + 22 + (1 - k) * 60, yy + 4, 22, 0, 2 * math.pi); cr.fill()
            text(cr, x + 22 + (1 - k) * 60, yy + 13, str(i + 1), "bold", 24, "deep", k, "center")
            text(cr, x + 62 + (1 - k) * 60, yy + 15, c["title"], "semi", fit_size(cr, c["title"], "semi", 32, W - x - 62 - 60), "#FFFFFF", k)

    def sched(self):
        return [(self.t0 + 0.1, "kicker"), (self.t0 + 0.6, "title"), (self.t0 + 1.4, "subtitle"), (self.t0 + 2.2, "chip")]

    def draw(self, cr, t):
        self.bg(cr, t, (0.8, 0.5))
        u = t - self.t0
        if self.layout == "title_roadmap":
            self.draw_roadmap(cr, t); return self.draw_left(cr, t)
        # emblem: route ring with ten stations (episode identity accent)
        cx, cy, R = 1440, 540, 300
        k = ein(t, self.t0, 1.2)
        src(cr, "blue_l", 0.25); cr.set_line_width(2)
        for r in (R + 60, R + 120): cr.arc(cx, cy, r * k, 0, 2 * math.pi); cr.stroke()
        src(cr, self.id["accent2"], 0.9); cr.set_line_width(10); cr.set_line_cap(cairo.LINE_CAP_ROUND)
        cr.arc(cx, cy, R, -math.pi / 2, -math.pi / 2 + 2 * math.pi * ease(lin(t, self.t0 + 0.2, 2.2))); cr.stroke()
        for i in range(10):
            a = -math.pi / 2 + 2 * math.pi * i / 10; kk = out_back(lin(t, self.t0 + 0.3 + i * 0.18, 0.4))
            if kk <= 0: continue
            src(cr, "cyan"); cr.arc(cx + R * math.cos(a), cy + R * math.sin(a), 16 * kk, 0, 2 * math.pi); cr.fill()
        rem = max(0, self.ctx.plan["duration"] - t)
        kk = out_back(lin(t, self.t0 + 2.2, 0.5))
        if kk > 0:
            cr.save(); cr.translate(cx, cy); cr.scale(kk, kk)
            text(cr, 0, 30, f"{int(rem // 60)}:{int(rem % 60):02d}", "hero", 110, "#FFFFFF", 1, "center")
            text(cr, 0, 85, "MINUTES TO GO", "semi", 22, "mute_d", 1, "center", track=4); cr.restore()
        self.draw_left(cr, t)

    def draw_left(self, cr, t):
        kit.paint_logo(cr, "dark", M, 250, 64, ein(t, self.t0, 0.4))
        text(cr, M, 430, (self.a.get("series") or "").upper(), "semi", 28, "cyan", ein(t, self.t0 + 0.1, 0.4), track=4)
        y = 540
        last = y
        hs = 92 if self.layout == "title" else 72; hw = 980 if self.layout == "title" else 860
        for i, ln in enumerate(wrap(cr, self.heading, "hero", hs, hw)):
            k = lin(t, self.t0 + 0.6 + i * 0.15, 0.5)
            cr.save(); cr.rectangle(0, y - hs - 8 + i * hs * 1.13, W, hs * 1.36); cr.clip()
            text(cr, M, y + i * hs * 1.13 + (1 - out_cubic(k)) * 110, ln, "hero", hs, "#FFFFFF"); cr.restore()
            last = y + i * hs * 1.13
        src(cr, "cyan"); cr.rectangle(M, last + 40, 160 * ein(t, self.t0 + 1.2, 0.5), 8); cr.fill()
        para(cr, M, last + 110, self.a.get("subtitle", ""), "regular", 38 if self.layout == "title" else 32, "mute_d", hw, 1.25, ein(t, self.t0 + 1.4, 0.5))


# ====================================================================== roadmap ("what you'll get")
class Roadmap(Scene):
    layout = "roadmap"; mode = "light"

    def setup(self):
        self.items = items_of(self.a.get("steps")) or [c["short"] for c in self.ctx.plan["_chapters"] if c["kind"] == "chapter"]
        self.span = min(self.d - 0.8, 3.2)

    def sched(self):
        return [(self.t0 + 0.3 + i * self.span / len(self.items), f"m{i}") for i in range(0, len(self.items), 2)]

    def draw(self, cr, t):
        self.bg(cr, t)
        self.head(cr, t, "What you'll get", 170, 64, kicker="Roadmap · one takeaway per episode")
        n = len(self.items); x0, x1, y = M + 40, W - M - 40, 600
        k = ease(lin(t, self.t0 + 0.1, self.span + 0.3))
        src(cr, "line"); cr.set_line_width(8); cr.move_to(x0, y); cr.line_to(x1, y); cr.stroke()
        src(cr, "blue"); cr.move_to(x0, y); cr.line_to(lerp(x0, x1, k), y); cr.stroke()
        for i, it in enumerate(self.items):
            ts = self.t0 + 0.3 + i * self.span / n
            kk = out_back(lin(t, ts, 0.4))
            if kk <= 0: continue
            x = lerp(x0, x1, i / max(1, n - 1)); up = i % 2 == 0
            cr.save(); cr.translate(x, y); cr.scale(kk, kk)
            src(cr, "blue"); cr.arc(0, 0, 30, 0, 2 * math.pi); cr.fill()
            text(cr, 0, 11, str(i + 1), "bold", 30, "#FFFFFF", 1, "center"); cr.restore()
            a = clamp(kk)
            yy = y - 70 if up else y + 70
            src(cr, "blue", 0.4 * a); cr.set_line_width(2); cr.move_to(x, y + (-32 if up else 32)); cr.line_to(x, yy); cr.stroke()
            bw = 178; by = yy - 150 if up else yy
            box(cr, x - bw / 2, by, bw, 150, fill="#FFFFFF", stroke="line", r=14, a=a)
            icon(cr, icon_for(it), x, by + 42, 40, "blue", a)
            para(cr, x, by + 98, it, "semi", 24, "ink", bw - 16, 1.15, a, align="center", maxlines=2)


# ====================================================================== photo / B-roll chapter opener (Ken Burns)
class Photo(Scene):
    mode = "dark"; captions = True

    def setup(self):
        self.layout = self.sc.get("layout", "photo_full")
        brief = (self.a.get("photo") or self.a.get("broll") or "") + " " + (self.a.get("kw") or "")
        self.plate = Plate(brief, sum(map(ord, self.sc["id"])) % 3, self.sc["id"])
        m = re.findall(r"(\d{3})", self.a.get("motion", ""))
        z1 = int(m[1]) / 100 if len(m) >= 2 else 1.07
        pan = "pan" in self.a.get("motion", "") or "drift" in self.a.get("motion", "")
        self.move = (1.0, z1 + 0.04, 120 if pan else 30, 20)
        ch = self.ctx.plan["_chapter_of"](self.t0)
        _, self.ch = ch
        self.ch_idx = (self.ch or {}).get("n")
        self.lt = self.sc.get("carry", {}).get("lower_third")
        self.stage = self.ctx.plan.get("_stage", {}).get(self.sc.get("chapter"))
        mp = media_plate(self.sc)
        self.real = mp is not None
        if mp:
            self.plate = mp; self.family = "photo"; self.move = KB[self.sc.get("_kb", "in")]

    def sched(self):
        ev = [(self.t0 + 0.35, "card")]
        if self.stage: ev.append((self.t0 + 1.1, "route"))
        if self.lt: ev.append((self.t0 + 0.6, "lower_third"))
        ev += [(s["t"], "step") for s in self.steps]
        return ev

    def chapter_label(self):
        return (self.ch or {}).get("label", "")

    def parallax(self, u):
        """Overlaid text drifts against the photo's Ken Burns pan (and rises a little): depth without 3D."""
        _, _, dx, dy = self.move
        return clamp(-0.3 * dx * (u - 0.5), -40, 40), clamp(-0.3 * dy * (u - 0.5), -30, 30) - 16 * u

    def draw(self, cr, t):
        u = clamp((t - self.t0) / self.d); L = self.layout
        k = out_cubic(lin(t, self.t0 + 0.15, 0.6))
        title = self.heading
        px, py = self.parallax(u)
        if L in ("ph_lower", "ph_side"):
            self.plate.paint(cr, t, u, self.move)
            if L == "ph_side":
                cr.set_source(lingrad(0, 0, W * 0.62, 0, [(0, "night", 0.92), (0.7, "night", 0.55), (1, "night", 0)])); cr.paint()
                cr.save(); cr.translate(px, py)
                num = f"{self.ch_idx:02d}" if self.ch_idx else ""
                if num:
                    src(cr, "cyan", 0.5 * k); font(cr, "hero", 260); cr.move_to(M - 8 - (1 - k) * 80, 420); cr.text_path(num); cr.set_line_width(3); cr.stroke()
                text(cr, M, 520, self.chapter_label(), "semi", 26, "cyan", k, track=4)
                for i, ln in enumerate(wrap(cr, title, "display", 64, 740)[:4]):
                    kk = out_cubic(lin(t, self.t0 + 0.25 + i * 0.12, 0.5))
                    text(cr, M + (1 - kk) * -90, 610 + i * 76, ln, "display", 64, "#FFFFFF", kk)
                src(cr, "cyan"); cr.rectangle(M, 640 + min(3, len(wrap(cr, title, "display", 64, 740))) * 76 - 40, 140 * ein(t, self.t0 + 0.5, 0.5), 6); cr.fill()
                cr.restore()
            else:
                cr.set_source(lingrad(0, H * 0.5, 0, H, [(0, "#000000", 0), (1, "#000000", 0.7)])); cr.paint()
                cr.save(); cr.translate(px, py)
                bw = min(1500, tw(cr, title, "display", 56) + 120) * out_cubic(lin(t, self.t0 + 0.2, 0.5))
                cr.save(); cr.rectangle(M, 720, bw, 130); cr.clip()
                box(cr, M, 720, 1500, 124, fill="#06101F", r=10, a=0.86); src(cr, "cyan"); cr.rectangle(M, 720, 10, 124); cr.fill()
                text(cr, M + 44, 768, self.chapter_label(), "semi", 24, "cyan", 1, track=4)
                text(cr, M + 44, 826, title, "display", fit_size(cr, title, "display", 50, 1400), "#FFFFFF", 1)
                cr.restore(); cr.restore()
            if self.real: self.credit(cr, t)
            return self.overlays(cr, t)
        if L == "photo_split":
            src(cr, "night"); cr.paint()
            cr.save(); cr.move_to(W * 0.40, 0); cr.line_to(W, 0); cr.line_to(W, H); cr.line_to(W * 0.30, H); cr.close_path(); cr.clip()
            self.plate.paint(cr, t, u, self.move); cr.restore()
            src(cr, "cyan"); cr.set_line_width(8); cr.move_to(W * 0.40, 0); cr.line_to(W * 0.30, H); cr.stroke()
            num = f"{self.ch_idx:02d}" if self.ch_idx else "00"
            src(cr, "blue_l", 0.35 * k); font(cr, "hero", 300); cr.move_to(M - 10, 470); cr.text_path(num); cr.set_line_width(3); cr.stroke()
            text(cr, M, 560, self.chapter_label(), "semi", 26, "cyan", k, track=4)
            yy = 640
            for i, ln in enumerate(wrap(cr, title, "display", 58, 560)[:4]):
                text(cr, M + (1 - k) * -60, yy + i * 68, ln, "display", 58, "#FFFFFF", k)
        elif L == "photo_frame":
            kit.background(cr, "light", t, self.id["motif"])
            fx, fy, fw, fh = 760, 250, 1040, 600
            box(cr, fx + 36, fy + 36, fw, fh, fill=self.id["accent2"], r=26, a=0.9 * k)
            cr.save(); rrect_path(cr, fx, fy + (1 - k) * 60, fw, fh, 26); cr.clip()
            cr.translate(fx + fw / 2 - W / 2 * 0.6, fy + fh / 2 - H / 2 * 0.6 + (1 - k) * 60); cr.scale(0.6, 0.6)
            cr.translate(W / 2 - W / 2 / 0.6 * 0.6, 0) if False else None
            cr.save(); cr.translate(-(W - fw / 0.6) / 2, -(H - fh / 0.6) / 2); self.plate.paint(cr, t, u, self.move); cr.restore()
            cr.restore()
            text(cr, M, 360, self.chapter_label(), "semi", 26, "blue", k, track=4)
            for i, ln in enumerate(wrap(cr, title, "display", 60, 560)[:4]):
                text(cr, M, 440 + i * 72 + (1 - k) * 40, ln, "display", 60, "ink", k)
        elif L == "photo_band":
            self.plate.paint(cr, t, u, self.move); kit.vignette(cr, 0.5)
            bw = W * out_cubic(lin(t, self.t0 + 0.1, 0.5))
            src(cr, "deep", 0.82); cr.rectangle(0, 560, bw, 230); cr.fill()
            src(cr, "cyan"); cr.rectangle(0, 560, bw, 6); cr.fill()
            if self.ch_idx:
                src(cr, "cyan", k); cr.arc(M + 70, 675, 70 * k, 0, 2 * math.pi); cr.fill()
                text(cr, M + 70, 700, f"{self.ch_idx:02d}", "hero", 64, "deep", k, "center")
            sz = fit_size(cr, title, "display", 62, W - 2 * M - 220)
            text(cr, M + 180, 655, self.chapter_label(), "semi", 24, "cyan", k, track=4)
            text(cr, M + 180, 730, title, "display", sz, "#FFFFFF", k)
        else:  # photo_full
            self.plate.paint(cr, t, u, self.move)
            cr.set_source(lingrad(0, H * 0.35, 0, H, [(0, "#000000", 0), (1, "#000000", 0.85)])); cr.paint()
            text(cr, M, 690, self.chapter_label(), "semi", 26, "cyan", k, track=4)
            for i, ln in enumerate(wrap(cr, title, "display", 72, 1300)[:2]):
                cr.save(); cr.rectangle(0, 700 + i * 84, W, 100); cr.clip()
                text(cr, M + px, 775 + i * 84 + py + (1 - k) * 90, ln, "display", 72, "#FFFFFF"); cr.restore()
        self.overlays(cr, t)

    def credit(self, cr, t):
        if getattr(self.plate, "placeholder", False):
            kit.tag(cr, W - M, 112, "placeholder photo", "amber", 0.8, 18, align="right")

    def overlays(self, cr, t):
        if self.stage:
            self.route_bar(cr, t, self.stage)
        for s in self.steps:
            kk = ein(t, s["t"], 0.4)
            if kk > 0 and s.get("text"):
                kit.tag(cr, M, 230, caps(s["text"]), "cyan", kk, 26)
        if self.lt:
            name = self.ctx.plan.get("presenter_name", "Mark")
            kit.lower_third(cr, t, self.t0 + 0.6, self.t1 + 2.5, f"{name}", "AI presenter · SCAITECHS Academy · AI-generated", y=170, x=W - M - 560)

    def route_bar(self, cr, t, stage):
        k = ein(t, self.t0 + 0.9, 0.5)
        if k <= 0: return
        stages = self.ctx.plan.get("_stages", [])
        x0, x1, y = W - M - 860, W - M - 20, 110 if self.layout != "photo_band" else 440
        if self.layout == "photo_frame": y = 90
        box(cr, x0 - 30, y - 36, x1 - x0 + 70, 116, fill="#06101F", r=16, a=0.75 * k)
        src(cr, "#FFFFFF", 0.3 * k); cr.set_line_width(4); cr.move_to(x0, y); cr.line_to(x1, y); cr.stroke()
        for i, s in enumerate(stages):
            x = lerp(x0, x1, i / max(1, len(stages) - 1)); lit = i + 1 == stage
            pulse = 1 + 0.25 * math.sin(t * 6) if lit else 1
            src(cr, "cyan" if lit else ("blue_l" if i + 1 < stage else "slate"), k); cr.arc(x, y, (14 if lit else 9) * pulse, 0, 2 * math.pi); cr.fill()
            al = "center" if 0 < i < len(stages) - 1 else ("left" if i == 0 else "right")
            para(cr, x, y + 36, s, "semi" if lit else "medium", 18, "#FFFFFF" if lit else "mute_d", 220, 1.15, k, align=al, maxlines=2)


# ====================================================================== kinetic typography
class Kinetic(Scene):
    mode = "dark"; captions = False

    def setup(self):
        self.layout = self.sc.get("layout", "kt_center")
        self.words = self.heading.split()
        # sync each on-screen word to the same word in the narration, else spread over the first second
        self.wt = []
        last = self.t0 + 0.05
        for i, w in enumerate(self.words):
            tt = self.ctx.find(w, last, self.t1 - 0.3)
            if tt is None or tt - last > 0.9: tt = last + 0.22
            self.wt.append(max(last, tt - 0.05)); last = self.wt[-1] + 0.12
        mo = (self.a.get("motion") or "").lower()
        self.icon = "terminal" if "terminal" in mo else "folder" if "folder" in mo else "doc" if "report" in mo or "mask" in mo else \
            "layers" if "chips" in mo else "search" if "evidence" in mo else "database"
        if self.layout == "kt_plate":
            self.plate = Plate(self.sc.get("_plate_brief", "network"), 2)
        if self.layout == "ph_words":
            self.plate = media_plate(self.sc); self.family = "photo"
            self.move = KB[self.sc.get("_kb", "in")]

    def sched(self):
        return [(t, "word") for t in self.wt[::2]] + [(self.t0 + self.d * 0.6, "emphasis")] if self.d > 3 else [(t, "word") for t in self.wt[::2]]

    def draw(self, cr, t):
        L = self.layout
        if L == "kt_plate":
            self.plate.paint(cr, t, clamp((t - self.t0) / self.d), (1.12, 1.2, -80, 0))
            src(cr, "night", 0.72); cr.paint()
        elif L == "ph_words":
            self.plate.paint(cr, t, clamp((t - self.t0) / self.d), self.move)
            src(cr, "night", 0.5); cr.paint(); kit.vignette(cr, 0.6)
        elif L == "kt_block":
            kit.background(cr, "light", t, self.id["motif"])
            k = out_cubic(lin(t, self.t0, 0.45))
            src(cr, "blue"); cr.rectangle(0, 0, W * 0.38 * k, H); cr.fill()
            icon(cr, self.icon, W * 0.19 * k, H / 2, 260, "#FFFFFF", k, lw=10, t=t)
        else:
            self.bg(cr, t, (0.5, 0.5))
        dark = L != "kt_block"
        col = "#FFFFFF" if dark else "ink"
        emph = len(self.words) - 1
        if L in ("kt_stack",):
            size = 128 if len(self.words) <= 4 else 104; y = 300 if len(self.words) <= 3 else 250
            for i, (w, ts) in enumerate(zip(self.words, self.wt)):
                k = lin(t, ts, 0.35)
                if k <= 0: continue
                cr.save(); cr.rectangle(0, y + i * size * 1.02 - size, W, size * 1.15); cr.clip()
                text(cr, M, y + i * size * 1.02 + (1 - out_expo(k)) * size, w, "hero", size, "cyan" if i == emph else col)
                cr.restore()
            kk = ein(t, self.t0 + 0.2, 0.6)
            icon(cr, self.icon, W - 420, H / 2, 360 * (0.9 + 0.1 * kk), "blue_l", 0.55 * kk, lw=6, t=t)
            return
        # centred line(s), punch per word
        x0 = W * 0.38 + 90 if L == "kt_block" else M
        maxw = W - x0 - M
        size = 120
        while size > 60:
            lines = self._lines(cr, size, maxw)
            if len(lines) <= 3: break
            size -= 8
        lines = self._lines(cr, size, maxw)
        lh = size * 1.12; ytop = H / 2 - lh * len(lines) / 2 + size * 0.8
        idx = 0
        font(cr, "hero", size); sp = cr.text_extents(" ").x_advance
        for li, ln in enumerate(lines):
            lw_ = sum(tw(cr, w, "hero", size) for w in ln) + sp * (len(ln) - 1)
            x = (W - lw_) / 2 if L != "kt_block" else x0
            for w in ln:
                ts = self.wt[idx]; k = lin(t, ts, 0.3)
                ww = tw(cr, w, "hero", size)
                if k > 0:
                    sc = lerp(1.35, 1.0, out_expo(k))
                    cr.save(); cr.translate(x + ww / 2, ytop + li * lh); cr.scale(sc, sc)
                    text(cr, -ww / 2, 0, w, "hero", size, "cyan" if idx == emph else col, clamp(k * 2.5)); cr.restore()
                    if idx == emph:
                        ku = ein(t, ts + 0.25, 0.4)
                        src(cr, self.id["accent2"]); cr.rectangle(x, ytop + li * lh + 22, ww * ku, 12); cr.fill()
                x += ww + sp; idx += 1
        if L == "kt_center":
            kk = ein(t, self.t0, 0.5)
            icon(cr, self.icon, W / 2, ytop - size - 70, 96, "cyan", kk, lw=4, t=t)

    def _lines(self, cr, size, maxw):
        font(cr, "hero", size); sp = cr.text_extents(" ").x_advance
        lines, cur, cw = [], [], 0
        for w in self.words:
            ww = cr.text_extents(w).x_advance
            if cur and cw + sp + ww > maxw:
                lines.append(cur); cur, cw = [], 0
            cur.append(w); cw += (sp if cw else 0) + ww
        if cur: lines.append(cur)
        return lines


# ====================================================================== code panel (typewriter) / old->new swap table
class Code(Scene):
    mode = "light"

    def setup(self):
        self.code = (self.p.get("code") or "").rstrip("\n").split("\n")
        self.swap = sum("->" in l for l in self.code) >= 2
        self.layout = "code_swap" if self.swap else "code_editor"
        self.pip = bool(self.a.get("pip"))
        if self.swap:
            self.rows = []
            for l in self.code:
                if "->" in l:
                    a_, b_ = l.lstrip("# ").split("->", 1); self.rows.append((a_.strip(), b_.strip()))
            keys = ["restart", "capacity", "never"]
            self.rt = [self.ctx.find(k, self.t0, self.t1, self.t0 + 0.6 + i * self.d / 4) for i, k in enumerate(keys[:len(self.rows)])]
        else:
            self.lt = [self.t0 + 0.4 + i * 0.6 for i in range(len(self.code))]
            self.chips = [(c, self.ctx.find(c, self.t0, self.t1, self.t0 + self.d * (0.5 + 0.12 * i))) for i, c in enumerate(["queries", "conditions", "scripts"])]

    def sched(self):
        if self.swap:
            return [(x, "row") for x in self.rt] + [(x + 1.2, "new") for x in self.rt[:1]] + ([(self.t0 + 0.4, "pip")] if self.pip else [])
        return [(x, "line") for x in self.lt] + [(self.lt[-1] + 1.0, "highlight")] + [(c[1], "chip") for c in self.chips]

    def draw(self, cr, t):
        self.bg(cr, t)
        self.head(cr, t, kicker="Illustrative, confirm for your release")
        if self.swap: return self.draw_swap(cr, t)
        x, y, w, h = M, 300, 1150, max(300, 150 + 62 * len(self.code))
        k = out_cubic(lin(t, self.t0 + 0.1, 0.5))
        shadow(cr, x, y + (1 - k) * 60, w, h, r=18, a=0.4)
        box(cr, x, y + (1 - k) * 60, w, h, fill="#0A1424", r=18, a=k)
        box(cr, x, y + (1 - k) * 60, w, 56, fill="#16233A", r=18, a=k); src(cr, "#16233A", k); cr.rectangle(x, y + 30 + (1 - k) * 60, w, 26); cr.fill()
        for i, c in enumerate(("#F0716B", "#F5C04E", "#5BC777")): src(cr, c, k); cr.arc(x + 32 + i * 26, y + 28 + (1 - k) * 60, 8, 0, 2 * math.pi); cr.fill()
        text(cr, x + 120, y + 36, "saved_query.sql — stored as data", "medium", 20, "mute_d", k)
        hot = re.compile(r"\b(NVL|SYSDATE|DECODE|ROWNUM|TO_DATE)\b")
        for i, ln in enumerate(self.code):
            n = int(len(ln) * clamp((t - self.lt[i]) / 0.55))
            if n <= 0: continue
            yy = y + 120 + i * 62
            text(cr, x + 30, yy, f"{i + 1}", "mono", 26, "slate", 0.7)
            seg = ln[:n]; xx = x + 90
            col = "#7F93B5" if seg.strip().startswith("--") else "#E6EEF9"
            font(cr, "mono", 28)
            for m in re.finditer(r"\S+|\s+", seg):
                tok = m.group(0)
                is_hot = bool(hot.search(tok)) and not seg.strip().startswith("--")
                if is_hot:
                    kk = ein(t, self.lt[-1] + 1.0, 0.4); pulse = 0.5 + 0.5 * math.sin(t * 5)
                    tw_ = cr.text_extents(tok).x_advance
                    box(cr, xx - 6, yy - 30, tw_ + 12, 42, fill="amber", r=6, a=kk * (0.25 + 0.2 * pulse))
                    box(cr, xx - 6, yy - 30, tw_ + 12, 42, stroke="amber", lw=2, r=6, a=kk)
                text(cr, xx, yy, tok, "mono", 28, "amber" if is_hot else col)
                xx += cr.text_extents(tok).x_advance if tok.strip() else tw(cr, tok.replace(" ", "x"), "mono", 28)
            if n < len(ln) and int(t * 8) % 2: src(cr, "cyan"); cr.rectangle(xx + 2, yy - 26, 14, 32); cr.fill()
        # chips: where the SQL hides
        text(cr, 1360, 330, "WHERE IT HIDES", "semi", 24, "blue", ein(t, self.chips[0][1] - 0.3, 0.4), track=3)
        for i, (c, ts) in enumerate(self.chips):
            kk = out_back(lin(t, ts, 0.4))
            if kk <= 0: continue
            cr.save(); cr.translate(1360, 370 + i * 130); cr.scale(kk, kk)
            box(cr, 0, 0, 440, 100, fill="#FFFFFF", stroke="amber", lw=3, r=16)
            icon(cr, ["search", "gear", "terminal"][i], 56, 50, 44, "amber")
            text(cr, 104, 64, c.capitalize(), "bold", 36, "ink"); cr.restore()

    def draw_swap(self, cr, t):
        x0, x1, y0 = M, W / 2 + 40, 300
        text(cr, x0, y0 - 20, "OLD JOB", "semi", 24, "slate", ein(t, self.t0 + 0.2, 0.4), track=3)
        text(cr, x1, y0 - 20, "ON OPENSHIFT", "semi", 24, "blue", ein(t, self.t0 + 0.2, 0.4), track=3)
        for i, ((old, new), ts) in enumerate(zip(self.rows, self.rt)):
            y = y0 + 20 + i * 180
            k = out_cubic(lin(t, ts - 0.2, 0.4))
            if k <= 0: continue
            box(cr, x0 + (1 - k) * -80, y, 760, 120, fill="#FFFFFF", stroke="line", r=16, a=k)
            text(cr, x0 + 36 + (1 - k) * -80, y + 74, old.capitalize(), "semi", 34, "body", k)
            ks = ein(t, ts + 0.6, 0.35)
            src(cr, "red", ks); cr.set_line_width(5); cr.move_to(x0 + 30, y + 62); cr.line_to(x0 + 30 + 700 * ks, y + 62); cr.stroke()
            arrow(cr, x0 + 790, y + 60, x1 - 20, y + 60, "blue", 5, k, ein(t, ts + 0.4, 0.4))
            kn = out_back(lin(t, ts + 0.8, 0.45))
            if kn <= 0: continue
            never = new.lower().startswith("never")
            cr.save(); cr.translate(x1, y); cr.scale(1, kn)
            box(cr, 0, 0, 760, 120, fill="red" if never else "#0A1424", r=16, a=0.12 if never else 1)
            box(cr, 0, 0, 760, 120, stroke="red" if never else "green", lw=3, r=16)
            if never:
                text(cr, 36, 78, "NEVER", "hero", 48, "red"); cross_mark(cr, 690, 60, 50, "red", 1, ein(t, ts + 1.0, 0.4))
            else:
                text(cr, 36, 74, new, "mono", 28 if len(new) < 40 else 23, "#7CE3A4")
            cr.restore()
        if self.pip:
            kit.pip_card(cr, t, self.t0 + 0.4, self.ctx.plan.get("presenter_name", "Mark"), self.ctx.voice, y=60, x=W - M - 420)


# ====================================================================== charts
class Chart(Scene):
    mode = "light"

    def setup(self):
        self.groups = self.p.get("groups"); self.series = self.p.get("series")
        self.layout = "chart_duo" if self.groups and self.series else "chart_stack"
        if self.layout == "chart_duo":
            self.tg = self.ctx.find("compare", self.t0, self.t1, self.t0 + self.d * 0.5)
        else:
            self.names = ["bundle", "node", "zone"]
            self.tb = [self.ctx.find(n, self.t0, self.t1, self.t0 + 0.6 + i * 0.9) for i, n in enumerate(self.names)]
            self.tc = self.ctx.find("ceiling", self.t0, self.t1, self.t0 + self.d * 0.45)

    def sched(self):
        if self.layout == "chart_duo":
            return [(self.t0 + 0.5, "bars1"), (self.t0 + 1.6, "bars2"), (self.tg, "compare"), (self.tg + 1.0, "ticks")]
        return [(x, "bar") for x in self.tb] + [(self.tc, "ceiling")] + [(s["t"], "callout") for s in self.steps]

    def draw(self, cr, t):
        self.bg(cr, t)
        self.head(cr, t, kicker="Illustrative values")
        if self.layout == "chart_duo": return self.duo(cr, t)
        x0, y0, cw, ch_ = 260, 860, 1000, 520
        src(cr, "ink", 0.5); cr.set_line_width(3); cr.move_to(x0, y0 - ch_); cr.line_to(x0, y0); cr.line_to(x0 + cw, y0); cr.stroke()
        stacks = [[0.25, 0.2, 0.15], [0.3, 0.25, 0.2], [0.35, 0.3, 0.2]]
        cols = ["blue", "blue_l", self.id["accent2"]]
        for i, (nm, ts) in enumerate(zip(self.names, self.tb)):
            x = x0 + 100 + i * 300; yb = y0
            for j, f in enumerate(stacks[i]):
                k = out_cubic(lin(t, ts + j * 0.18, 0.5)); hh = ch_ * f * k
                box(cr, x, yb - hh, 180, hh, fill=cols[j], r=6, a=0.95); yb -= hh + (4 if k > 0 else 0)
            text(cr, x + 90, y0 + 50, "per " + nm, "bold", 32, "ink", ein(t, ts, 0.4), "center")
        k = out_cubic(lin(t, self.tc, 0.6))
        if k > 0:
            yc = lerp(y0 - ch_ - 120, y0 - ch_ * 0.83, k)
            src(cr, "red", k); cr.set_line_width(5); cr.set_dash([18, 12]); cr.move_to(x0, yc); cr.line_to(x0 + cw, yc); cr.stroke(); cr.set_dash([])
            kit.tag(cr, x0 + cw + 20, yc - 24, "Ceiling · year 3", "red", k, 26)
        for s in self.steps:
            kk = out_cubic(lin(t, s["t"], 0.5))
            if kk > 0 and s.get("text"):
                bx = 1360; by = 520
                box(cr, bx + (1 - kk) * 80, by, 440, 250, fill="#FFFFFF", stroke="red", lw=3, r=18, a=kk)
                icon(cr, "flag", bx + 50 + (1 - kk) * 80, by + 56, 44, "red", kk)
                para(cr, bx + 40 + (1 - kk) * 80, by + 130, caps(s["text"]), "semi", 30, "ink", 370, 1.2, kk)
        kit.tag(cr, x0, 230, "Record every ceiling", "blue", ein(t, self.t0 + 0.5, 0.4), 24)

    def duo(self, cr, t):
        sers = self.series; n = len(self.groups)
        pw = (W - 2 * M - 80) / n
        for g, gname in enumerate(self.groups):
            px = M + g * (pw + 80); py = 300
            ka = ein(t, self.t0 + 0.2 + g * 0.3, 0.5)
            box(cr, px, py, pw, 600, fill="#FFFFFF", stroke="line", r=22, a=ka)
            text(cr, px + 40, py + 64, gname, "bold", 34, "ink", ka)
            vmax = (max((s["values"][g] or 0) for s in sers) or 1) * 1.15
            for si, s in enumerate(sers):
                ts = self.t0 + 0.5 + g * 1.1 + si * 0.35
                k = out_cubic(lin(t, ts, 0.9))
                v = s["values"][g]; bh = 380 * v / vmax * k
                bx = px + 120 + si * 260; by = py + 540
                if si == 0:
                    box(cr, bx, by - bh, 170, bh, fill="red", r=8, a=0.08); box(cr, bx, by - bh, 170, bh, stroke="red", lw=4, r=8)
                else:
                    box(cr, bx, by - bh, 170, bh, fill="blue", r=8)
                if k > 0:
                    text(cr, bx + 85, by - bh - 18, f"{int(v * k):,}", "bold", 38, "ink", clamp(k * 3), "center")
                    text(cr, bx + 85, by + 40, s["name"], "semi", 24, "body", 1, "center")
            kk = out_back(lin(t, self.tg + 0.6 + g * 0.3, 0.45))
            if kk > 0:
                cr.save(); cr.translate(px + pw - 110, py + 170); cr.scale(kk, kk)
                src(cr, "green"); cr.arc(0, 0, 50, 0, 2 * math.pi); cr.fill(); check_mark(cr, 0, 2, 52, "#FFFFFF", 1, ein(t, self.tg + 0.8 + g * 0.3, 0.4)); cr.restore()
                text(cr, px + pw - 110, py + 255, "Totals match", "semi", 22, "green", clamp(kk), "center")


class Metric(Scene):
    layout = "metric_dots"; mode = "dark"

    def setup(self):
        self.cs = self.p.get("counters") or []
        self.tpeak = self.ctx.find("peak", self.t0, self.t1, self.t0 + 0.6)
        self.tnamed = self.ctx.find("named", self.t0, self.t1, self.t0 + self.d * 0.75)

    def sched(self):
        return [(self.t0 + 0.3, "named"), (self.tpeak + 0.2, "peak"), (self.tnamed, "grey"), (self.t0 + self.d * 0.45, "dots")]

    def draw(self, cr, t):
        self.bg(cr, t, (0.3, 0.3))
        self.head(cr, t)
        named = next((c for c in self.cs if "amed" in c.get("label", "")), {"value": 2015, "label": "Named users"})
        peak = next((c for c in self.cs if "eak" in c.get("label", "")), {"value": 500, "label": "Peak concurrent users"})
        # dot matrix: one dot per named user, the peak lights up
        cols, rows = 65, 31; gx, gy = 940, 280; step = 13.5
        kd = lin(t, self.t0 + 0.3, 1.0); kp = lin(t, self.tpeak + 0.2, 1.2)
        nn = int(named["value"]); pp = int(peak["value"])
        grey = ein(t, self.tnamed, 0.5)
        for i in range(min(nn, cols * rows)):
            if i / nn > kd: break
            x = gx + (i % cols) * step; y = gy + (i // cols) * step
            on = (i * 7919) % nn < pp * kp
            if on: src(cr, "cyan")
            else: src(cr, gfx.mix("blue_l", "slate", grey), 0.55)
            cr.arc(x, y, 4.2 if on else 3.4, 0, 2 * math.pi); cr.fill()
        ka = ein(t, self.t0 + 0.3, 0.4)
        v = int(nn * clamp(kd)); col = gfx.mix("#FFFFFF", "slate", grey)
        text(cr, M, 470, f"{v:,}", "hero", 140, col, ka)
        text(cr, M, 520, named.get("label", "Named users"), "semi", 30, col, ka)
        if grey > 0:
            src(cr, "red", grey); cr.set_line_width(8); cr.move_to(M - 10, 420); cr.line_to(M + (tw(cr, f"{nn:,}", "hero", 140) + 20) * grey, 420); cr.stroke()
            kit.tag(cr, M, 545, "not named licences", "red", grey, 22)
        kb = ein(t, self.tpeak + 0.2, 0.4)
        text(cr, M, 800, f"{int(pp * clamp(kp)):,}", "hero", 170, "cyan", kb)
        text(cr, M, 850, peak.get("label", "Peak concurrent users"), "semi", 34, "#FFFFFF", kb)
        kit.tag(cr, W - M, 760, "Synthetic medium estate", "amber", ein(t, self.t0 + 0.8, 0.4), 22, align="right")


# ====================================================================== architecture
class Arch(Scene):
    mode = "light"

    def setup(self):
        mo = self.a.get("motion", "")
        self.map = "one to one" in mo or "into bundles" in mo
        self.layout = "arch_map" if self.map else "arch_iso"
        if self.map:
            m = re.search(r"bundles ([\w ,]+?)(;|$)", mo)
            self.items = [x.strip() for x in re.split(r",| and ", m.group(1))] if m else ["ui", "cron", "mea", "report"]
            self.it = [self.t0 + 0.6 + i * 0.55 for i in range(len(self.items))]
            self.tx = self.ctx.find("blended", self.t0, self.t1, self.t0 + self.d * 0.7)
        else:
            m = re.search(r"as named: ([^;]+)", mo)
            self.items = [x.strip() for x in re.split(r",", m.group(1))] if m else ["storage", "high availability", "backups"]
            self.it = [self.ctx.find(x.split()[0], self.t0, self.t1, self.t0 + 1 + i) for i, x in enumerate(self.items)]
            self.top = self.ctx.find("operators", self.t0, self.t1, self.t0 + 0.4)
            self.tday = self.ctx.find("day one", self.t0, self.t1, self.it[-1] + 1)

    def sched(self):
        if self.map:
            return [(x, "map") for x in self.it] + [(self.tx, "crossed")]
        return [(self.top, "operator")] + [(x, "block") for x in self.it] + [(self.tday, "badge")] + [(s["t"], "callout") for s in self.steps]

    def draw(self, cr, t):
        self.bg(cr, t)
        self.head(cr, t)
        if self.map: return self.draw_map(cr, t)
        ox, oy = 720, 360
        sh = self.id["diagram"]["shape"]
        ka = ein(t, self.t0, 0.6)
        iso_block(cr, ox, oy, -60, -60, 520, 520, 24, "paper2", "#B8C4D8", "#9AA8C0", a=ka)
        k = out_back(lin(t, self.t0 + 0.3, 0.6))
        iso_block(cr, ox, oy, 120, 120, 200, 200, 150 * clamp(k), "blue_l", "blue", "deep", a=clamp(k * 2))
        px, py = iso_pt(ox, oy, 220, 220, 170)
        font(cr, "bold", 28); lw_ = cr.text_extents("Maximo Application Suite").x_advance
        box(cr, px - lw_ / 2 - 16, py - 62, lw_ + 32, 44, fill="#FFFFFF", r=22, a=0.92 * clamp(k * 2))   # label pill: readable over the loop
        text(cr, px, py - 30, "Maximo Application Suite", "bold", 28, "ink", clamp(k * 2), "center")
        # operator with reconcile loop
        ko = out_back(lin(t, self.top, 0.5))
        if ko > 0:
            cx, cy = iso_pt(ox, oy, 220, 220, 260)
            cr.save(); cr.translate(cx, cy - 30); cr.scale(ko, ko)
            box(cr, -150, -50, 300, 100, fill="deep", r=50 if sh in ("pill", "round") else 10, shape=sh)
            icon(cr, "gear", -100, 0, 54, "cyan", 1, t=t * 2)
            text(cr, 25, 12, "Operator", "bold", 34, "#FFFFFF", 1, "center"); cr.restore()
            src(cr, "cyan", 0.9 * ko); cr.set_line_width(6); ang = t * 2.4
            cr.save(); cr.translate(px, py + 20); cr.scale(1, 0.5)
            cr.arc(0, 0, 230, ang, ang + 4.6); cr.stroke(); cr.restore()
            ex, ey = px + 230 * math.cos(ang + 4.6), py + 20 + 115 * math.sin(ang + 4.6)
            src(cr, "cyan", ko); cr.arc(ex, ey, 12, 0, 2 * math.pi); cr.fill()
            text(cr, px - 250, py + 130, "reconcile loop", "semi", 24, "blue", ko, "right")
            box(cr, px - lw_ / 2 - 16, py - 62, lw_ + 32, 44, fill="#FFFFFF", r=22, a=0.92)
            text(cr, px, py - 30, "Maximo Application Suite", "bold", 28, "ink", 1, "center")
        # DB2 blocks snap in
        for i, (it, ts) in enumerate(zip(self.items, self.it)):
            kb = out_back(lin(t, ts, 0.45))
            if kb <= 0: continue
            bx, by = 1240, 380 + i * 170
            cr.save(); cr.translate(bx + (1 - clamp(kb)) * 200, by)
            box(cr, 0, 0, 520, 130, fill="#FFFFFF", stroke="blue", lw=3, r=18, shape=sh, a=clamp(kb))
            icon(cr, ["layers", "shield", "database"][i % 3], 70, 65, 60, "blue", clamp(kb))
            text(cr, 130, 58, "DB2", "semi", 24, "blue", clamp(kb), track=2)
            text(cr, 130, 100, it.capitalize(), "bold", 38, "ink", clamp(kb)); cr.restore()
            src(cr, "blue", 0.5 * clamp(kb)); cr.set_line_width(3); cr.set_dash([10, 8])
            sx, sy = iso_pt(ox, oy, 320, 220, 60); cr.move_to(sx, sy); cr.line_to(bx, by + 65); cr.stroke(); cr.set_dash([])
        kd = out_back(lin(t, self.tday, 0.5))
        if kd > 0:
            cr.save(); cr.translate(W - M - 60, 250); cr.rotate(0.12); cr.scale(kd, kd)
            src(cr, "amber"); cr.arc(0, 0, 80, 0, 2 * math.pi); cr.fill()
            text(cr, 0, -6, "DAY", "hero", 34, "#FFFFFF", 1, "center"); text(cr, 0, 32, "ONE", "hero", 34, "#FFFFFF", 1, "center"); cr.restore()
        for s in self.steps:   # callout sits under the diagram, clear of the operator label (fix, 22 Dec 2026)
            kk = ein(t, s["t"], 0.4)
            if kk > 0 and s.get("text"): kit.tag(cr, M, 860 + (1 - kk) * 30, caps(s["text"]), "blue", kk, 26)

    def draw_map(self, cr, t):
        n = len(self.items); sh = self.id["diagram"]["shape"]
        text(cr, M + 160, 300, "WORKLOADS", "semi", 24, "slate", ein(t, self.t0 + 0.3, 0.4), "center", track=3)
        text(cr, W - M - 260, 300, "SERVER BUNDLES", "semi", 24, "blue", ein(t, self.t0 + 0.3, 0.4), "center", track=3)
        for i, (it, ts) in enumerate(zip(self.items, self.it)):
            y = 340 + i * 125
            k = out_cubic(lin(t, ts - 0.3, 0.4))
            box(cr, M, y, 320, 96, fill="#FFFFFF", stroke="slate", lw=2, r=16, shape=sh, a=k)
            icon(cr, "users", M + 50, y + 48, 40, "body", k); text(cr, M + 96, y + 62, f"{it} workload", "semi", 30, "ink", k)
            conn = self.id["diagram"]["conn"]
            arrow(cr, M + 340, y + 48, W - M - 540, y + 48, "blue", 5, 1, ein(t, ts, 0.5), curve=40 if conn == "curved" else 0)
            kb = out_back(lin(t, ts + 0.4, 0.4))
            if kb > 0:
                cr.save(); cr.translate(W - M - 520, y); cr.scale(1, clamp(kb))
                box(cr, 0, 0, 520, 96, fill="deep", r=16, shape=sh)
                icon(cr, "server", 54, 48, 44, "cyan"); text(cr, 100, 62, f"{it} bundle", "bold", 32, "#FFFFFF")
                text(cr, 500, 62, "own baseline", "medium", 20, "mute_d", 1, "right"); cr.restore()
        kx = ein(t, self.tx - 0.4, 0.4)
        if kx > 0:
            y = 340 + n * 125 + 20
            box(cr, W / 2 - 220, y, 440, 80, fill="red", r=40, a=0.1 * kx); box(cr, W / 2 - 220, y, 440, 80, stroke="red", lw=3, r=40, a=kx)
            text(cr, W / 2, y + 52, "One blended number", "bold", 30, "red", kx, "center")
            cross_mark(cr, W / 2 + 260, y + 40, 50, "red", kx, ein(t, self.tx, 0.4))


# ====================================================================== migration path: morph hero / lanes
class Migration(Scene):
    mode = "light"

    def setup(self):
        self.stages = items_of(self.a.get("steps"))
        self.morph = len(self.stages) >= 3
        self.layout = "morph" if self.morph else "lanes"
        if self.morph:
            self.ts = [self.t0 + 0.3] + [s["t"] for s in self.steps][:len(self.stages) - 1]
            while len(self.ts) < len(self.stages): self.ts.append(self.ts[-1] + 2)
        else:
            self.froms = [caps(x) for x in items_of(self.a.get("from"))]
            self.to = caps(self.a.get("to", ""))
            self.tl = self.ctx.find("lowest", self.t0, self.t1, self.t0 + self.d * 0.6)

    def sched(self):
        if self.morph:
            return [(x, "stage") for x in self.ts] + [(x + 0.8, "label") for x in self.ts]
        return [(self.t0 + 0.4 + i * 0.5, "lane") for i in range(len(self.froms))] + [(self.tl, "badge")]

    def draw(self, cr, t):
        self.bg(cr, t, (0.5, 0.3))
        self.head(cr, t, kicker="The route")
        if not self.morph: return self.lanes(cr, t)
        st = sum(1 for x in self.ts if t >= x) - 1
        st = max(0, st)
        ox, oy = W / 2 - 40, 330
        # base
        ka = ein(t, self.t0, 0.5)
        iso_block(cr, ox, oy, -40, -40, 460, 460, 20, "paper2", "#B8C4D8", "#9AA8C0", a=ka)
        k2 = ease(lin(t, self.ts[1], 0.8)) if len(self.ts) > 1 else 0
        k3 = ease(lin(t, self.ts[2], 0.9)) if len(self.ts) > 2 else 0
        # database cylinder: ORACLE red -> DB2 blue
        dcol = gfx.mix("red", "blue", k2)
        cx, cy = iso_pt(ox, oy, 330, 90, 0)
        self.cylinder(cr, cx + 40, cy + 40, 110, 150, dcol, ka)
        lab = "ORACLE" if k2 < 0.5 else "DB2"
        flip = abs(1 - 2 * k2) if 0 < k2 < 1 else 1
        cr.save(); cr.translate(cx + 40, cy + 30); cr.scale(1, max(0.05, flip)); text(cr, 0, 12, lab, "hero", 34, "#FFFFFF", ka, "center"); cr.restore()
        # app server block -> cluster of pods
        if k3 < 1:
            a_ = (1 - k3) * ka
            iso_block(cr, ox, oy, 40, 200, 220, 160, 220 * (1 - 0.6 * k3), "#E9EFF8", "deep", "blue", a=a_)
            px, py = iso_pt(ox, oy, 150, 280, 240)
            text(cr, px, py - 10, "Maximo 7.6.1.2", "bold", 32, "ink", ka * clamp(1 - k3 * 2.5), "center")
        if k3 > 0:
            pods = [(20, 180), (130, 180), (240, 180), (20, 300), (130, 300), (240, 300)]
            for i, (x, y) in enumerate(pods):
                kp = out_back(clamp(k3 * 1.6 - i * 0.1))
                if kp <= 0: continue
                iso_block(cr, ox, oy, x, y, 90, 90, 90 * kp, "cyan", "blue", "deep", a=clamp(kp))
            px, py = iso_pt(ox, oy, 150, 260, 200)
            text(cr, px, py - 30, "Maximo Application Suite 9.2", "bold", 32, "ink", clamp(k3 * 2.5 - 1.2), "center")
            text(cr, px, py + 6, "on OpenShift", "medium", 24, "body", clamp(k3 * 2.5 - 1.2), "center")
            # cloud outline drawn around
            ccx, ccy = iso_pt(ox, oy, 190, 190, 0)
            cr.save(); cr.translate(ccx, ccy - 40); cr.scale(3.0, 1.75)
            src(cr, "blue", 0.6 * k3); cr.set_line_width(1.5); cr.set_dash([6, 4])
            cr.move_to(-160, 90); cr.curve_to(-250, 90, -250, -20, -170, -30); cr.curve_to(-160, -130, 10, -150, 40, -60)
            cr.curve_to(120, -110, 250, -60, 200, 20); cr.curve_to(270, 40, 250, 100, 170, 90); cr.close_path(); cr.stroke(); cr.set_dash([]); cr.restore()
            kit.tag(cr, W - M - 220, 260, "in the cloud", "blue", k3, 24)
        # route bar with travelling token
        y = 850; x0, x1 = M + 60, W - M - 60
        src(cr, "line"); cr.set_line_width(10); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.move_to(x0, y); cr.line_to(x1, y); cr.stroke()
        n = len(self.stages)
        prog = (st + ease(lin(t, self.ts[st], 0.8)) * 0) / max(1, n - 1)
        tok = lerp(x0, x1, min(1, (st + (ease(lin(t, self.ts[min(st + 1, n - 1)], 0.8)) if st + 1 < n else 0)) / max(1, n - 1)))
        tok = lerp(x0, x1, st / max(1, n - 1))
        src(cr, "blue"); cr.move_to(x0, y); cr.line_to(tok, y); cr.stroke()
        for i, s in enumerate(self.stages):
            x = lerp(x0, x1, i / max(1, n - 1)); lit = i <= st
            src(cr, "blue" if lit else "slate"); cr.arc(x, y, 16 if i == st else 11, 0, 2 * math.pi); cr.fill()
            text(cr, x, y - 34, caps(s), "semi" if i == st else "medium", 24, "ink" if lit else "slate", 1, "center" if 0 < i < n - 1 else ("left" if i == 0 else "right"))
        src(cr, "cyan"); cr.arc(tok, y, 9 + 3 * math.sin(t * 8), 0, 2 * math.pi); cr.fill()

    def cylinder(self, cr, cx, cy, rx, h, col, a):
        ry = rx * 0.32
        cr.save(); cr.translate(cx, cy - h)
        src(cr, col, a); cr.rectangle(-rx, 0, 2 * rx, h); cr.fill()
        cr.save(); cr.scale(1, ry / rx); cr.arc(0, h * rx / ry, rx, 0, math.pi); cr.restore(); cr.fill()
        cr.save(); cr.scale(1, ry / rx); cr.arc(0, 0, rx, 0, 2 * math.pi); cr.restore(); src(cr, gfx.mix(col, "#FFFFFF", 0.35), a); cr.fill()
        for k in (0.35, 0.7):
            cr.save(); cr.scale(1, ry / rx); cr.arc(0, h * k * rx / ry, rx, 0.15, math.pi - 0.15); cr.restore(); src(cr, "#FFFFFF", 0.35 * a); cr.set_line_width(3); cr.stroke()
        cr.restore()

    def lanes(self, cr, t):
        n = len(self.froms); x0 = M; xe = W - M - 520
        for i, f in enumerate(self.froms):
            y = 380 + i * 220; ts = self.t0 + 0.4 + i * 0.5
            k = out_back(lin(t, ts - 0.3, 0.4))
            col = TOKEN_COL.get(f, "slate")
            box(cr, x0, y, 380, 120, fill=col, r=60 if self.id["diagram"]["shape"] == "pill" else 18, a=clamp(k))
            icon(cr, "database", x0 + 60, y + 60, 54, "#FFFFFF", clamp(k)); text(cr, x0 + 110, y + 76, f, "hero", 40, "#FFFFFF", clamp(k))
            arrow(cr, x0 + 400, y + 60, xe - 20, 540, "blue", 8, 1, ein(t, ts, 0.7), curve=-60 if i == 0 else 60, head=26)
        k = out_back(lin(t, self.t0 + 0.9, 0.5))
        if k > 0:
            cr.save(); cr.translate(xe + 260, 540); cr.scale(k, k)
            box(cr, -260, -120, 520, 240, fill="#FFFFFF", r=30)
            box(cr, -260, -120, 520, 240, stroke="#FF9900", lw=4, r=30)
            icon(cr, "cloud", 0, -30, 90, "#FF9900")
            text(cr, 0, 70, self.to, "bold", 32, "ink", 1, "center"); cr.restore()
        kb = out_back(lin(t, self.tl, 0.4))
        if kb > 0:
            cr.save(); cr.translate(W / 2 - 40, 300); cr.scale(kb, kb); kit.tag(cr, -150, -30, "Lowest-risk path", "green", 1, 30, 0.2); cr.restore()


# ====================================================================== matrix
class Matrix(Scene):
    layout = "matrix"; mode = "light"

    def setup(self):
        self.cols = [caps(x) for x in (self.p.get("columns") or items_of(self.a.get("cols")))]
        self.rows = [r.get("row") for r in (self.p.get("rows") or [])] or items_of(self.a.get("rows"))
        self.vals = [[str(r.get(c, r.get(c.title(), ""))).lower() in ("yes", "true") for c in self.cols] for r in (self.p.get("rows") or [])]
        keys = ["supports", "change"]
        self.tr = [self.ctx.find(k, self.t0, self.t1, self.t0 + 0.5 + i * 2) for i, k in enumerate(keys[:len(self.rows)])]

    def sched(self):
        return [(self.t0 + 0.3, "grid")] + [(x, "row") for x in self.tr] + [(s["t"], "banner") for s in self.steps]

    def draw(self, cr, t):
        self.bg(cr, t)
        self.head(cr, t, size=54)
        x0, y0, lw_, cw, rh = M, 330, 620, 340, 150
        for j, c in enumerate(self.cols):
            k = out_back(lin(t, self.t0 + 0.3 + j * 0.12, 0.4))
            x = x0 + lw_ + j * cw
            cr.save(); cr.translate(x + cw / 2, y0); cr.scale(k, k)
            box(cr, -140, -50, 280, 90, fill=TOKEN_COL.get(c, "slate"), r=45)
            icon(cr, "database", -95, -5, 40, "#FFFFFF"); text(cr, 20, 8, c, "hero", 28 if len(c) > 6 else 34, "#FFFFFF", 1, "center"); cr.restore()
        for i, r in enumerate(self.rows):
            y = y0 + 80 + i * rh; ts = self.tr[i] if i < len(self.tr) else self.t0 + 2
            k = out_cubic(lin(t, ts - 0.25, 0.45))
            box(cr, x0, y, lw_ + cw * len(self.cols), rh - 20, fill="#FFFFFF", stroke="line", r=18, a=k)
            ln_ = wrap(cr, r, "bold", 32, lw_ - 50)
            para(cr, x0 + 30, y + (rh - 20) / 2 + 12 - (len(ln_) - 1) * 18, r, "bold", 32, "ink", lw_ - 50, 1.15, k)
            for j in range(len(self.cols)):
                kk = lin(t, ts + 0.2 + j * 0.2, 0.4)
                if kk <= 0: continue
                v = self.vals[i][j] if i < len(self.vals) else True
                cx = x0 + lw_ + j * cw + cw / 2; cy = y + (rh - 20) / 2
                src(cr, "green" if v else "red", 0.12); cr.arc(cx, cy, 44 * out_back(kk), 0, 2 * math.pi); cr.fill()
                (check_mark if v else cross_mark)(cr, cx, cy, 50, "green" if v else "red", 1, out_cubic(kk))
        for s in self.steps:
            k = out_cubic(lin(t, s["t"], 0.5))
            if k <= 0: continue
            y = 810
            box(cr, x0 + (1 - k) * -400, y, W - 2 * M, 100, fill="amber", r=20, a=0.16 * k)
            box(cr, x0 + (1 - k) * -400, y, W - 2 * M, 100, stroke="amber", lw=3, r=20, a=k)
            icon(cr, "warn", x0 + 60 + (1 - k) * -400, y + 50, 48, "amber", k)
            text(cr, x0 + 120 + (1 - k) * -400, y + 64, caps(s.get("text") or ""), "bold", 36, "ink", k)


# ====================================================================== pitfall -> fix flip card
class Pitfall(Scene):
    layout = "pitfall_flip"; mode = "dark"

    def setup(self):
        self.tf = self.ctx.find("won't", self.t0, self.t1, self.t0 + self.d * 0.4) + 1.6
        self.tf = min(self.tf, self.t0 + self.d * 0.62)

    def sched(self):
        return [(self.t0 + 0.2, "card"), (self.t0 + 1.4, "arrows"), (self.t0 + 2.4, "cross"), (self.tf, "flip")]

    def draw(self, cr, t):
        self.bg(cr, t, (0.2, 0.8))
        kf = ease(lin(t, self.tf, 0.6)); front = kf < 0.5; sx = abs(1 - 2 * kf)
        k = out_back(lin(t, self.t0 + 0.1, 0.5))
        cw, ch = 1100, 520; cx, cy = W / 2 - 200, H / 2 + 10
        cr.save(); cr.translate(cx, cy); cr.scale(max(0.02, sx) * k, k)
        shake = math.sin(t * 40) * 8 * (1 - lin(t, self.t0 + 0.6, 0.5)) if front else 0
        cr.translate(shake, 0)
        col = "red" if front else "blue"
        box(cr, -cw / 2, -ch / 2, cw, ch, fill="#FFFFFF", r=30)
        src(cr, col); cr.rectangle(-cw / 2, -ch / 2, 22, ch); cr.fill()
        if front:
            icon(cr, "warn", -cw / 2 + 120, -ch / 2 + 120, 110, "red", 1, lw=7)
            text(cr, -cw / 2 + 220, -ch / 2 + 110, "PITFALL", "semi", 30, "red", 1, track=5)
            para(cr, -cw / 2 + 80, -ch / 2 + 260, (lambda x: x[:1].upper() + x[1:])(self.heading.replace("Pitfall: ", "")), "display", 58, "ink", cw - 160, 1.15)
        else:
            icon(cr, "wrench", -cw / 2 + 120, -ch / 2 + 120, 110, "blue", 1, lw=7)
            text(cr, -cw / 2 + 220, -ch / 2 + 110, "FIX", "semi", 30, "blue", 1, track=5)
            para(cr, -cw / 2 + 80, -ch / 2 + 260, (lambda x: x[:1].upper() + x[1:])(caps(self.a.get("fix", "")).replace("Fix: ", "")), "display", 62, "ink", cw - 160, 1.15)
        cr.restore()
        # tool arrows to DB2 crossed out
        x0, y0 = W - M - 330, 300
        for i in range(3):
            ka = ein(t, self.t0 + 1.4 + i * 0.2, 0.5)
            arrow(cr, x0, y0 + i * 110, x0 + 220, 560, "#FF9900", 5, 0.9, ka, curve=30)
        kd = out_back(lin(t, self.t0 + 1.2, 0.4))
        if kd > 0:
            cr.save(); cr.translate(x0 + 260, 640); cr.scale(kd, kd); box(cr, -90, -60, 180, 120, fill="blue", r=60)
            text(cr, 0, 14, "DB2", "hero", 40, "#FFFFFF", 1, "center"); cr.restore()
        kx = ein(t, self.t0 + 2.4, 0.4)
        if kx > 0: cross_mark(cr, x0 + 110, 440, 150, "red", 1, kx, lw=18)
        text(cr, x0 + 110, 250, "Migration tools", "semi", 26, "mute_d", ein(t, self.t0 + 1.4, 0.4), "center")


# ====================================================================== split-screen comparison
class Compare(Scene):
    layout = "split_compare"; mode = "light"

    def setup(self):
        self.cols = [caps(x) for x in items_of(self.a.get("cols"))] or ["Option A", "Option B"]
        self.tc = [min(self.t0 + 0.5, self.ctx.find("database engine", self.t0, self.t1, self.t0 + 0.5)), self.ctx.find("where", self.t0, self.t1, self.t0 + 2)]
        self.rows = ["Own costs", "Own risks", "Score separately"]

    def sched(self):
        return [(x, "column") for x in self.tc] + [(self.tc[1] + 0.8, "rows"), (self.t1 - 1.6, "merge"), (self.t0 + 0.4, "pip")]

    def draw(self, cr, t):
        self.bg(cr, t)
        self.head(cr, t)
        cw = (W - 2 * M - 60) / 2
        for i, c in enumerate(self.cols[:2]):
            k = out_cubic(lin(t, self.tc[i] - 0.2, 0.5))
            if k <= 0: continue
            x = M + i * (cw + 60) + (1 - k) * (-300 if i == 0 else 300)
            box(cr, x, 260, cw, 470, fill="deep" if i == 0 else "blue", r=26, a=k)
            icon(cr, "database" if i == 0 else "cluster", x + 80, 340, 70, "cyan" if i == 0 else "#FFFFFF", k)
            text(cr, x + 140, 360, c, "display", 46, "#FFFFFF", k)
            for j, r in enumerate(self.rows):
                kr = out_back(lin(t, self.tc[1] + 0.8 + j * 0.25 + i * 0.1, 0.4))
                if kr <= 0: continue
                box(cr, x + 50, 430 + j * 95, cw - 100, 74, fill="#FFFFFF", r=37, a=0.14 * kr)
                icon(cr, ["calc", "warn", "chart"][j], x + 95, 467 + j * 95, 36, "#FFFFFF", clamp(kr))
                text(cr, x + 140, 480 + j * 95, r, "semi", 30, "#FFFFFF", clamp(kr))
        km = ein(t, self.t1 - 1.6, 0.6)
        if km > 0:
            for i in range(2):
                xs = M + i * (cw + 60) + cw / 2
                arrow(cr, xs, 740, W / 2, 850, "blue", 6, 1, km, head=0 if i == 0 else 22, curve=40 * (1 if i == 0 else -1))
            kk = out_back(lin(t, self.t1 - 1.0, 0.4))
            if kk > 0:
                cr.save(); cr.translate(W / 2, 880); cr.scale(kk, kk); box(cr, -150, -40, 300, 80, fill="cyan", r=40)
                text(cr, 0, 14, "Combine", "bold", 36, "deep", 1, "center"); cr.restore()
        kit.pip_card(cr, t, self.t0 + 0.4, self.ctx.plan.get("presenter_name", "Mark"), self.ctx.voice, y=40, x=W - M - 420)


# ====================================================================== checklist with progress ring
class Checklist(Scene):
    layout = "checklist"; mode = "light"

    def setup(self):
        self.items = items_of(self.a.get("items"))
        self.ti = [self.ctx.find(x.split()[0] if x.split()[0].lower() not in ("data", "stored") else x, self.t0, self.t1, self.t0 + 2 + i) for i, x in enumerate(self.items)]
        last = self.t0
        for i in range(len(self.ti)):
            self.ti[i] = max(self.ti[i], last + 0.3); last = self.ti[i]

    def sched(self):
        return [(self.t0 + 0.3, "badge")] + [(x, "tick") for x in self.ti]

    def draw(self, cr, t):
        self.bg(cr, t)
        self.head(cr, t)
        kb = out_back(lin(t, self.t0 + 0.3, 0.4))
        if kb > 0:
            cr.save(); cr.translate(W - M - 160, 150); cr.scale(kb, kb)
            box(cr, -150, -40, 300, 80, fill="ink", r=40); icon(cr, "lock", -100, 0, 40, "cyan"); text(cr, 20, 12, "Read-only", "bold", 32, "#FFFFFF", 1, "center"); cr.restore()
        done = 0
        for i, (it, ts) in enumerate(zip(self.items, self.ti)):
            y = 270 + i * 128
            k = out_cubic(lin(t, self.t0 + 0.4 + i * 0.12, 0.4))
            kt = lin(t, ts, 0.35)
            if kt >= 1: done += 1
            box(cr, M, y, 980, 104, fill="#FFFFFF" if kt < 1 else "green_bg" if False else "#FFFFFF", stroke="green" if kt > 0 else "line", lw=3 if kt > 0 else 2, r=20, a=k)
            src(cr, "green" if kt > 0 else "line", k); cr.arc(M + 60, y + 52, 30, 0, 2 * math.pi); cr.fill()
            if kt > 0: check_mark(cr, M + 60, y + 54, 34, "#FFFFFF", 1, out_cubic(kt))
            icon(cr, icon_for(it), M + 140, y + 52, 42, "blue", k)
            text(cr, M + 190, y + 66, it, "bold", 38, "ink" if kt > 0 else "body", k)
        prog = sum(clamp(lin(t, ts, 0.5)) for ts in self.ti) / max(1, len(self.items))
        cx, cy = 1520, 600
        ring(cr, cx, cy, 190, prog, "green", 30, ein(t, self.t0 + 0.3, 0.4), "slate", 0.25)
        text(cr, cx, cy + 10, f"{int(round(prog * 100))}%", "hero", 96, "ink", ein(t, self.t0 + 0.3, 0.4), "center")
        text(cr, cx, cy + 70, "inventory complete", "semi", 26, "body", ein(t, self.t0 + 0.3, 0.4), "center")


# ====================================================================== challenger card
class Challenger(Scene):
    layout = "challenger"; mode = "dark"; captions = False

    def setup(self):
        self.q = self.sc.get("text_spoken") or self.heading
        self.q = re.sub(r"^\S*CHALLENGER\]?:\s*", "", self.q)

    def sched(self):
        return [(self.t0 + 0.1, "avatar"), (self.t0 + 0.5, "bubble"), (self.t0 + self.d * 0.6, "emphasis")]

    def draw(self, cr, t):
        self.bg(cr, t, (0.85, 0.5))
        k = out_cubic(lin(t, self.t0 + 0.05, 0.5))
        ax, ay = W - M - 200 + (1 - k) * 400, 560
        src(cr, "amber", k); cr.arc(ax, ay, 130, 0, 2 * math.pi); cr.fill()
        src(cr, "deep", k); cr.arc(ax, ay, 112, 0, 2 * math.pi); cr.fill()
        text(cr, ax, ay + 50, "?", "hero", 150, "amber", k, "center")
        text(cr, ax, ay + 190, "VIEWER QUESTION", "semi", 24, "amber", k, "center", track=4)
        kb = out_back(lin(t, self.t0 + 0.4, 0.5))
        if kb <= 0: return
        bx, by, bw, bh = M, 330, 1260, 420
        cr.save(); cr.translate(bx + bw, by + bh / 2); cr.scale(kb, kb); cr.translate(-bw, -bh / 2)
        box(cr, 0, 0, bw, bh, fill="#FFFFFF", r=40)
        cr.move_to(bw - 10, bh * 0.55); cr.line_to(bw + 90, bh * 0.62); cr.line_to(bw - 10, bh * 0.75); cr.close_path(); src(cr, "#FFFFFF"); cr.fill()
        src(cr, "amber"); cr.rectangle(0, 40, 14, bh - 80); cr.fill()
        # words appear with the voice
        ws = self.q.split(); x, y = 70, 150; font(cr, "display", 64); sp = cr.text_extents(" ").x_advance
        last = self.t0 + 0.4
        for w in ws:
            ts = self.ctx.find(w, last, self.t1, last + 0.15); last = ts
            ww = cr.text_extents(w).x_advance
            if x + ww > bw - 60: x = 70; y += 84
            text(cr, x, y, w, "display", 64, "ink", clamp(lin(t, ts - 0.05, 0.2)))
            x += ww + sp
        cr.restore()


# ====================================================================== recap (key takeaways) + website card
class Recap(Scene):
    mode = "light"

    def setup(self):
        self.cards = self.ctx.plan.get("_takeaways", [])
        self.layout = self.sc.get("layout", "recap")
        self.hold = self.layout == "recap_site"
        if not self.hold:
            self.tpin = self.ctx.find("discovery", self.t0, self.t1, self.t0 + 1.2)
            self.troute = self.ctx.find("route", self.t0, self.t1, self.t0 + 2.4)
        else:
            self.tw = [self.ctx.find(k, self.t0, self.t1, self.t0 + 1 + i * 1.5) for i, k in enumerate(["guides", "checklists", "worked"])]

    def sched(self):
        if self.hold:
            return [(self.t0 + 0.3, "shrink"), (self.t0 + 0.9, "site")] + [(x, "chip") for x in self.tw] + [(self.t0 + 0.5, "pip")]
        return [(self.t0 + 0.1 + i * 0.12, "card") for i in range(0, len(self.cards), 3)] + [(self.tpin, "pin"), (self.troute, "route")]

    def grid(self, cr, t, scale=1.0, ox=0.0, a=1.0):
        n = len(self.cards); cols = 5; cw, ch = 312, 250; gap = 24
        x0 = (W - (cols * cw + (cols - 1) * gap)) / 2; y0 = 280
        cr.save(); cr.translate(ox, 0); cr.translate(x0, y0); cr.scale(scale, scale); cr.translate(-x0, -y0)
        tstart = self.t0 if not self.hold else self.t0 - 10
        rt = getattr(self, "troute", tstart + 3)
        for i, c in enumerate(self.cards):
            x = x0 + (i % cols) * (cw + gap); y = y0 + (i // cols) * (ch + gap)
            k = out_back(lin(t, tstart + 0.1 + i * 0.12, 0.4))
            if k <= 0: continue
            lit = (t - rt) * 4 >= i if not self.hold else True
            cr.save(); cr.translate(x + cw / 2, y + ch / 2); cr.scale(k, k); cr.translate(-cw / 2, -ch / 2)
            box(cr, 0, 0, cw, ch, fill="#FFFFFF", stroke="blue" if lit else "line", lw=3 if lit else 2, r=18, a=a)
            src(cr, "blue" if lit else "slate", a); cr.arc(42, 42, 24, 0, 2 * math.pi); cr.fill()
            text(cr, 42, 52, str(i + 1), "bold", 26, "#FFFFFF", a, "center")
            para(cr, 80, 50, c["short"], "bold", 22, "ink", cw - 96, 1.1, a, maxlines=2)
            para(cr, 24, 128, c["take"], "medium", 24, "body", cw - 44, 1.2, a, maxlines=4)
            cr.restore()
        if not self.hold:
            kp = out_back(lin(t, self.tpin, 0.5))
            disc = next((i for i, c in enumerate(self.cards) if "iscover" in c["short"]), n - 1)
            if kp > 0:
                x = x0 + (disc % cols) * (cw + gap) + cw / 2; y = y0 + (disc // cols) * (ch + gap) + ch + 100
                cr.save(); cr.translate(x, y - (1 - kp) * 120)
                box(cr, -110, -96, 220, 56, fill="amber", r=28); text(cr, 0, -58, "Start here", "bold", 28, "#FFFFFF", 1, "center")
                icon(cr, "pin", 0, -14, 48, "amber", 1, lw=4); cr.restore()
        cr.restore()

    def draw(self, cr, t):
        self.bg(cr, t)
        if not self.hold:
            self.head(cr, t, "Key takeaways", 170, 64, kicker="Recap · the whole series")
            self.grid(cr, t)
            kit.pip_card(cr, t, self.t0 + 0.5, self.ctx.plan.get("presenter_name", "Mark"), self.ctx.voice, y=40, x=W - M - 420)
            return
        k = ease(lin(t, self.t0, 0.7))
        self.head(cr, t, "Keep going", 170, 64, kicker="Recap · guides and worked examples")
        self.grid(cr, t, lerp(1.0, 0.6, k), 0.0, 1.0)
        ks = out_cubic(lin(t, self.t0 + 0.7, 0.6))
        if ks > 0:
            x, y = W - M - 600 + (1 - ks) * 300, 280
            shadow(cr, x, y, 600, 560, r=26, a=0.4)
            box(cr, x, y, 600, 560, fill="deep", r=26, a=ks)
            kit.paint_logo(cr, "dark", int(x + 40), int(y + 40), 46, ks)
            text(cr, x + 40, y + 160, "scaitechs.com", "display", 58, "#FFFFFF", ks)
            for i, (lab, ic) in enumerate((("Guides", "doc"), ("Checklists", "lock"), ("Worked examples", "calc"))):
                kc = out_back(lin(t, self.tw[i], 0.4))
                if kc <= 0: continue
                cr.save(); cr.translate(x + 40, y + 220 + i * 100); cr.scale(kc, kc)
                box(cr, 0, 0, 520, 80, fill="#FFFFFF", r=40, a=0.12); icon(cr, ic, 46, 40, 40, "cyan")
                text(cr, 90, 52, lab, "semi", 34, "#FFFFFF"); cr.restore()
        kit.pip_card(cr, t, self.t0 - 4, self.ctx.plan.get("presenter_name", "Mark"), self.ctx.voice, y=40, x=W - M - 420)


# ====================================================================== end card with next-episode teaser
class EndCard(Scene):
    layout = "endcard"; mode = "dark"; captions = False

    def sched(self):
        return [(self.t0 + 0.2, "thanks"), (self.t0 + 1.5, "teaser"), (self.t0 + 3.0, "author"), (self.t0 + 6.0, "disclaimer")]

    def draw(self, cr, t):
        self.bg(cr, t, (0.75, 0.6))
        k = lambda d: ein(t, self.t0 + d, 0.5)
        kit.paint_logo(cr, "dark", M, 90, 58, k(0))
        text(cr, M, 280, "Thanks for watching", "hero", 84, "#FFFFFF", k(0.2))
        src(cr, "cyan", k(0.4)); cr.rectangle(M, 315, 160 * k(0.4), 7); cr.fill()
        para(cr, M, 390, "The presenter and voice in this video are AI-generated.", "medium", 32, "mute_d", 900, 1.3, k(0.6))
        y = 520
        lines = [("Flavio Negri · Director and Chief Architect, SCAITECHS LTD", "semi", 30, "#FFFFFF"),
                 ("linkedin.com/in/flavionegri", "medium", 26, "cyan"),
                 ("scaitechs.com · info@scaitechs.com · +44 (0)20 4577 0568", "medium", 26, "mute_d")]
        for i, (s, f, sz, c) in enumerate(lines):
            text(cr, M, y + i * 50, s, f, sz, c, k(3.0 + i * 0.2))
        para(cr, M, 800, "Indicative information only. Examples are synthetic. Validate with vendor documentation and your own testing. "
             "SCAITECHS LTD accepts no responsibility for errors or for decisions based on this content.", "regular", 22, "mute_d", 940, 1.35, 0.8 * k(6.0))
        # next-episode teaser with a looping mini diagram
        kt = out_cubic(lin(t, self.t0 + 1.5, 0.6))
        if kt > 0:
            x, y, w, h = W - M - 620 + (1 - kt) * 200, 200, 620, 560
            shadow(cr, x, y, w, h, r=26, a=0.5)
            box(cr, x, y, w, h, fill="#FFFFFF", r=26, a=kt)
            text(cr, x + 40, y + 70, "NEXT IN THIS SERIES", "semi", 24, "blue", kt, track=4)
            para(cr, x + 40, y + 140, self.ctx.plan.get("next_title", ""), "display", 44, "ink", w - 80, 1.15, kt, maxlines=3)
            loop = (t - self.t0) % 4.0 / 4.0; kk = ease(clamp(loop * 2.2 - 0.4))
            col = gfx.mix("red", "blue", kk)
            cx, cy = x + w / 2, y + 430
            for dx, lab in ((-150, "ORACLE"), (150, "DB2")):
                c = "red" if dx < 0 else "blue"
                box(cr, cx + dx - 95, cy - 45, 190, 90, fill=c, r=45, a=kt * (0.35 if (dx < 0) == (kk > 0.5) else 1))
                text(cr, cx + dx, cy + 12, lab, "hero", 32, "#FFFFFF", kt, "center")
            arrow(cr, cx - 40, cy, cx + 40, cy, col, 6, kt, 1)


# ====================================================================== presenter (name-card placeholder, no face) with step cards
class Presenter(Scene):
    layout = "presenter_split"; mode = "dark"; captions = True

    def setup(self):
        brief = (self.a.get("photo") or "") + " " + (self.a.get("kw") or "")
        self.plate = Plate(brief, 2) if brief.strip() else None
        self.cards = [(caps(s["text"]), s["t"]) for s in self.steps if s.get("text")]
        if not self.cards and self.heading:
            self.cards = [(self.heading, self.t0 + 0.6)]
        self.layout = self.sc.get("layout") or "presenter_split"
        self.flip = self.layout == "presenter_right"

    def sched(self):
        return [(self.t0 + 0.2, "namecard"), (self.t0 + 0.5, "lower_third")] + [(t, "card") for _, t in self.cards]

    def draw(self, cr, t):
        self.bg(cr, t, (0.25, 0.5))
        px0 = 0 if self.flip else W * 0.46
        if self.plate:
            cr.save(); cr.rectangle(px0, 0, W * 0.54, H); cr.clip()
            self.plate.paint(cr, t, clamp((t - self.t0) / self.d), (1.1, 1.18, -140, 0), 0.55)
            src(cr, "night", 0.55); cr.rectangle(px0, 0, W * 0.54, H); cr.fill(); cr.restore()
        # big presenter name card (placeholder until a presenter image is approved)
        k = out_back(lin(t, self.t0 + 0.1, 0.6))
        cx, cy, R = (W - 430 if self.flip else 430), 470, 210
        cr.save(); cr.translate(cx, cy); cr.scale(k, k)
        cr.set_source(radgrad(0, 0, 10, R, [(0, "blue_l"), (1, "blue")])); cr.arc(0, 0, R, 0, 2 * math.pi); cr.fill()
        lv = self.ctx.voice.at(t)
        for i in range(36):
            ang = i / 36 * 2 * math.pi + t * 0.3
            rr = R + 14 + 46 * lv * (0.5 + 0.5 * math.sin(t * 9 + i * 1.3))
            src(cr, "cyan", 0.8); cr.set_line_width(6); cr.set_line_cap(cairo.LINE_CAP_ROUND)
            cr.move_to((R + 10) * math.cos(ang), (R + 10) * math.sin(ang)); cr.line_to(rr * math.cos(ang), rr * math.sin(ang)); cr.stroke()
        icon(cr, "users", 0, 0, 200, "#FFFFFF", 0.9, lw=8)
        cr.restore()
        kit.lower_third(cr, t, self.t0 + 0.5, self.t0 + 5.5, self.ctx.plan.get("presenter_name", "Mark"),
                        "AI presenter · SCAITECHS Academy · AI-generated", y=780, x=(W - M - 620 if self.flip else M))
        x = M if self.flip else 980; y = 250
        for i, (txt, ts) in enumerate(self.cards[-5:]):
            kk = out_cubic(lin(t, ts, 0.45))
            if kk <= 0: continue
            arrow_ = txt.startswith("→")
            col = "cyan" if i == len(self.cards[-5:]) - 1 else "#FFFFFF"
            box(cr, x + (1 - kk) * 120, y + i * 130, 800, 104, fill="deep", r=20, a=0.88 * kk)
            src(cr, "cyan", kk); cr.rectangle(x + (1 - kk) * 120, y + i * 130, 8, 104); cr.fill()
            sz = fit_size(cr, txt, "display", 44, 740)
            text(cr, x + 36 + (1 - kk) * 120, y + i * 130 + 68, txt, "display", sz, col, kk)


# ====================================================================== architecture: old blocks morph into new ones
class ArchMorph(Scene):
    layout = "arch_morph"; mode = "light"

    def setup(self):
        mo = self.a.get("motion", "")
        lists = re.findall(r"\(([^)]+)\)", mo)
        self.old = [x.strip() for x in lists[0].split(",")] if lists else []
        self.new = [x.strip() for x in lists[1].split(",")] if len(lists) > 1 else []
        n = max(len(self.old), len(self.new)); self.old += [""] * (n - len(self.old)); self.new += [""] * (n - len(self.new))
        st = [s["t"] for s in self.steps]
        self.tm = st[0] if st else self.t0 + self.d * 0.4
        self.tags = [(caps(s["text"]), s["t"]) for s in self.steps if s.get("text")]

    def sched(self):
        return [(self.t0 + 0.3 + i * 0.25, "old") for i in range(len(self.old))][::2] + \
               [(self.tm + i * 0.35, "morph") for i in range(len(self.new))][::2] + [(t, "tag") for _, t in self.tags]

    def draw(self, cr, t):
        self.bg(cr, t)
        self.head(cr, t)
        n = len(self.old); xl, xr, y0 = M + 40, W - M - 560, 340; bh = min(100, 500 / max(1, n) - 14)
        text(cr, xl, y0 - 24, "MAXIMO 7.6.1.2", "semi", 24, "slate", ein(t, self.t0 + 0.2, 0.4), track=3)
        text(cr, xr, y0 - 24, "MAXIMO APPLICATION SUITE 9.2", "semi", 24, "blue", ein(t, self.tm, 0.4), track=3)
        for i, (o, nw) in enumerate(zip(self.old, self.new)):
            y = y0 + i * (bh + 14)
            k = out_cubic(lin(t, self.t0 + 0.3 + i * 0.25, 0.4)) if o else 0.0
            if not o: k = out_cubic(lin(t, self.tm + i * 0.35 + 0.4, 0.4))
            m = ease(lin(t, self.tm + i * 0.35, 0.8))
            x = lerp(xl, xr, m)
            col = gfx.mix("#FFFFFF", "deep", m)
            box(cr, x, y, 560, bh, fill=col, stroke=gfx.mix("slate", "cyan", m), lw=2, r=16, a=k, shape=self.id["diagram"]["shape"])
            lab = o if m < 0.5 else nw
            aa = k * abs(1 - 2 * m) if 0 < m < 1 else k
            text(cr, x + 30, y + bh / 2 + 12, caps(lab), "bold", 32 if bh > 70 else 26, gfx.mix("ink", "#FFFFFF", m), aa)
        # DB2 fixed in the centre
        ka = out_back(lin(t, self.t0 + 0.2, 0.5))
        Migration.cylinder(self, cr, W / 2, 640, 120 * clamp(ka), 200, "blue", clamp(ka))
        text(cr, W / 2, 600, "DB2", "hero", 44, "#FFFFFF", clamp(ka), "center")
        text(cr, W / 2, 720, "same data", "semi", 26, "blue", clamp(ka), "center")
        for i, (txt, ts) in enumerate(self.tags):
            kk = ein(t, ts, 0.4)
            if kk > 0: kit.tag(cr, M, 230, txt, "amber", kk, 26)


# ====================================================================== risk heatmap
class Heatmap(Scene):
    layout = "heatmap"; mode = "light"

    def setup(self):
        self.risks = []
        for r in self.p.get("risks") or []:   # plain strings, or {pattern, cause} pairs, carry no grid position
            r = dict(r) if isinstance(r, dict) else {"label": str(r)}
            if not r.get("label"):
                parts = [str(v) for k, v in r.items() if k not in ("x", "y", "pulse") and v not in (None, "", True, False)]
                r["label"] = ": ".join(parts[:2]) or "Risk"
            self.risks.append(r)
        hl = self.p.get("highlight") or []
        for i in hl if isinstance(hl, list) else []:
            if isinstance(i, int) and 1 <= i <= len(self.risks): self.risks[i - 1]["pulse"] = True
        self.placed = bool(self.risks) and all(isinstance(r.get("x"), (int, float)) and isinstance(r.get("y"), (int, float)) for r in self.risks)
        self.tr = [self.t0 + 0.8 + i * min(0.7, (self.d - 1.5) / max(1, len(self.risks))) for i in range(len(self.risks))]

    def sched(self):
        return [(self.t0 + 0.3, "grid")] + [(x, "risk") for x in self.tr]

    def draw(self, cr, t):
        self.bg(cr, t)
        if not self.placed: return self.rlist(cr, t)
        self.head(cr, t, kicker="Illustrative")
        gx, gy, c = 260, 260, 124
        for i in range(5):
            for j in range(5):
                k = ein(t, self.t0 + 0.2 + (i + j) * 0.04, 0.3)
                sev = (i + 1) * (5 - j) / 25
                box(cr, gx + i * c, gy + j * c, c - 8, c - 8, fill=gfx.mix("green", "red", sev), r=10, a=0.18 + 0.5 * sev * k)
        text(cr, gx + 2.5 * c, gy + 5 * c + 44, "Impact", "semi", 28, "body", 1, "center")
        cr.save(); cr.translate(gx - 40, gy + 2.5 * c); cr.rotate(-math.pi / 2); text(cr, 0, 0, "Likelihood", "semi", 28, "body", 1, "center"); cr.restore()
        for r, ts in zip(self.risks, self.tr):
            k = out_back(lin(t, ts, 0.45))
            if k <= 0: continue
            x = gx + (r["x"] - 0.5) * c; y = gy + (5 - r["y"] + 0.5) * c - (1 - clamp(k)) * 120
            pulse = 1 + (0.2 * math.sin(t * 6) if r.get("pulse") else 0)
            src(cr, "red" if r.get("pulse") else "ink"); cr.arc(x, y, 20 * pulse * clamp(k), 0, 2 * math.pi); cr.fill()
            if r.get("pulse"):
                src(cr, "red", 0.3); cr.arc(x, y, 34 * pulse, 0, 2 * math.pi); cr.fill()
        y = 290
        for r, ts in zip(self.risks, self.tr):
            k = ein(t, ts, 0.4)
            if k <= 0: continue
            col = "red" if r.get("pulse") else "ink"
            src(cr, col, k); cr.arc(1020, y - 10, 12, 0, 2 * math.pi); cr.fill()
            para(cr, 1050, y, r["label"], "semi" if not r.get("pulse") else "bold", 32, col, 760, 1.15, k)
            y += 100


    def rlist(self, cr, t):
        """No likelihood/impact given: numbered cards, never invented positions on a grid."""
        self.head(cr, t)
        n = len(self.risks); cols = 1 if n <= 4 else 2; rows = max(1, math.ceil(n / cols))
        gap = 22; w = (W - 2 * M - (cols - 1) * 40) / cols; h = min(150, (690 - (rows - 1) * gap) / rows)
        y0 = 260 + max(0, (690 - rows * h - (rows - 1) * gap) / 2) * 0.4
        for i, (r, ts) in enumerate(zip(self.risks, self.tr)):
            k = ein(t, ts, 0.4)
            if k <= 0: continue
            hot = bool(r.get("pulse")); col = "red" if hot else "ink"
            x = M + (i // rows) * (w + 40) + (1 - k) * 60; y = y0 + (i % rows) * (h + gap)
            box(cr, x, y, w, h, fill="#FFFFFF", stroke="red" if hot else "line", r=18, a=k)
            src(cr, col, k); cr.arc(x + 58, y + h / 2, 28, 0, 2 * math.pi); cr.fill()
            text(cr, x + 58, y + h / 2 + 10, str(i + 1), "bold", 28, "#FFFFFF", k, "center")
            size = 34 if cols == 1 else 30
            tall = tw(cr, r["label"], "semi", size) > w - 140
            para(cr, x + 110, y + h / 2 + (11 if not tall else -9), r["label"], "semi", size, "ink", w - 140, 1.2, k)


# ====================================================================== generic counters (string values such as "5-8 months")
class Counters(Scene):
    layout = "metric_cards"; mode = "dark"

    def setup(self):
        self.cs = self.p.get("counters") or []
        self.tc = [self.t0 + 0.4 + i * 1.3 for i in range(len(self.cs))]

    def sched(self):
        return [(x, "counter") for x in self.tc] + [(self.t0 + self.d * 0.6, "bar")]

    def draw(self, cr, t):
        self.bg(cr, t, (0.5, 0.4))
        self.head(cr, t)
        n = max(1, len(self.cs)); cw = (W - 2 * M - 60 * (n - 1)) / n
        for i, (c, ts) in enumerate(zip(self.cs, self.tc)):
            k = out_back(lin(t, ts, 0.5)); kc = clamp(lin(t, ts, 1.0))
            if k <= 0: continue
            x = M + i * (cw + 60); y = 330
            box(cr, x, y, cw, 420, fill="deep", r=26, a=clamp(k)); box(cr, x, y, cw, 420, stroke="cyan", lw=2, r=26, a=0.6 * clamp(k))
            v = str(c.get("value", ""))
            nums = re.findall(r"\d+", v)
            shown = re.sub(r"\d+", lambda m: str(int(round(int(m.group(0)) * kc))), v) if nums else v
            text(cr, x + 50, y + 210, shown, "hero", 150, "cyan", clamp(k))
            text(cr, x + 50 + tw(cr, shown, "hero", 150) + 20, y + 210, str(c.get("unit", "")), "display", 54, "#FFFFFF", clamp(k))
            para(cr, x + 50, y + 300, c.get("label", ""), "semi", 34, "mute_d", cw - 100, 1.2, clamp(k))
        note = self.p.get("note")
        if note: kit.tag(cr, M, 800, note, "amber", ein(t, self.t0 + 1.0, 0.4), 24)


# ====================================================================== timeline inside a chapter (milestones on a line)
class Timeline(Roadmap):
    layout = "timeline"

    def draw(self, cr, t):
        self.bg(cr, t)
        self.head(cr, t, self.heading, 182, 60)
        n = len(self.items); x0, x1, y = M + 40, W - M - 40, 600
        k = ease(lin(t, self.t0 + 0.1, self.span + 0.3))
        src(cr, "line"); cr.set_line_width(8); cr.move_to(x0, y); cr.line_to(x1, y); cr.stroke()
        src(cr, "blue"); cr.move_to(x0, y); cr.line_to(lerp(x0, x1, k), y); cr.stroke()
        for i, it in enumerate(self.items):
            kk = out_back(lin(t, self.t0 + 0.3 + i * self.span / n, 0.4))
            if kk <= 0: continue
            x = lerp(x0, x1, i / max(1, n - 1))
            src(cr, "cyan"); cr.arc(x, y, 18 * kk, 0, 2 * math.pi); cr.fill()
            para(cr, x, y + (70 if i % 2 else -110), caps(it), "semi", 28, "ink", 300, 1.15, clamp(kk), align="center", maxlines=3)
