"""Shared frame furniture for the v3 engine: backgrounds with the episode motif, logo bug, chapter progress bar,
karaoke captions, lower thirds, presenter PiP name-card placeholder, tags, chapter wipes, camera punches."""
import math, os
import cairo
import numpy as np
from PIL import Image
from . import gfx
from .gfx import W, H, src, rgb, text, box, rrect_path, lingrad, radgrad, ein, lin, ease, out_cubic, out_back, clamp, lerp, font

HERE = os.path.dirname(os.path.abspath(__file__))
BRAND = os.path.join(HERE, "..", "..", "assets", "brand")
MARGIN = 120


def pil_to_surface(im):
    im = im.convert("RGBA"); a = np.asarray(im).astype(np.float32)
    al = a[..., 3:4] / 255.0
    bgra = np.empty(a.shape, np.uint8)
    bgra[..., 0] = (a[..., 2] * al[..., 0]).astype(np.uint8); bgra[..., 1] = (a[..., 1] * al[..., 0]).astype(np.uint8)
    bgra[..., 2] = (a[..., 0] * al[..., 0]).astype(np.uint8); bgra[..., 3] = a[..., 3].astype(np.uint8)
    h, w = bgra.shape[:2]
    stride = cairo.ImageSurface.format_stride_for_width(cairo.FORMAT_ARGB32, w)
    buf = np.zeros((h, stride // 4, 4), np.uint8); buf[:, :w] = bgra
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
    np.frombuffer(s.get_data(), np.uint8).reshape(h, stride)[:, :] = buf.reshape(h, stride)
    s.mark_dirty()
    return s


_LOGO = {}


def logo(kind, height):
    key = (kind, height)
    if key not in _LOGO:
        im = Image.open(os.path.join(BRAND, "logo_reversed.png" if kind == "dark" else "logo_header.png")).convert("RGBA")
        w = int(im.width * height / im.height)
        _LOGO[key] = pil_to_surface(im.resize((w, height), Image.LANCZOS))
    return _LOGO[key]


def paint_logo(cr, kind, x, y, height, a=1.0):
    s = logo(kind, height); cr.set_source_surface(s, x, y); cr.paint_with_alpha(a)
    return s.get_width()


# ---------------------------------------------------------------- motif backgrounds (cached surfaces, drifting)
_MOTIF = {}


def motif_surface(motif, mode):
    key = (motif, mode)
    if key in _MOTIF: return _MOTIF[key]
    mw, mh = W + 240, H + 240
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, mw, mh); cr = cairo.Context(s)
    col = "#5B8FE0" if mode == "dark" else "#1F5FBF"
    al = 0.16 if mode == "dark" else 0.07
    src(cr, col, al); cr.set_line_width(2)
    if motif == "dots":
        for y in range(0, mh, 40):
            for x in range(0, mw, 40): cr.arc(x + (20 if (y // 40) % 2 else 0), y, 2.6, 0, 2 * math.pi); cr.fill()
    elif motif == "diagonals":
        for x in range(-mh, mw, 46): cr.move_to(x, mh); cr.line_to(x + mh, 0)
        cr.stroke()
    elif motif == "hexgrid":
        r = 34; hx = r * math.sqrt(3)
        for j in range(0, int(mh / (1.5 * r)) + 2):
            for i in range(0, int(mw / hx) + 2):
                cx = i * hx + (hx / 2 if j % 2 else 0); cy = j * 1.5 * r
                for k in range(7):
                    a = math.pi / 6 + k * math.pi / 3
                    (cr.move_to if k == 0 else cr.line_to)(cx + r * math.cos(a), cy + r * math.sin(a))
                cr.stroke()
    elif motif == "waves":
        for j in range(0, mh, 34):
            cr.move_to(0, j)
            for x in range(0, mw + 20, 20): cr.line_to(x, j + 10 * math.sin(x / 70 + j / 50))
            cr.stroke()
    elif motif == "circuit":
        import random
        rnd = random.Random(4)
        for _ in range(140):
            x, y = rnd.randrange(0, mw, 40), rnd.randrange(0, mh, 40); cr.move_to(x, y)
            for _ in range(rnd.randint(2, 5)):
                if rnd.random() < 0.5: x += rnd.choice([-1, 1]) * 40 * rnd.randint(1, 4)
                else: y += rnd.choice([-1, 1]) * 40 * rnd.randint(1, 3)
                cr.line_to(x, y)
            cr.stroke(); cr.arc(x, y, 5, 0, 2 * math.pi); cr.fill()
    elif motif == "rings":
        for cx, cy in ((mw * 0.85, mh * 0.2), (mw * 0.1, mh * 0.9)):
            for r in range(60, 1400, 48): cr.arc(cx, cy, r, 0, 2 * math.pi); cr.stroke()
    elif motif == "chevrons":
        for j in range(0, mh, 60):
            for i in range(0, mw, 120):
                cr.move_to(i, j + 20); cr.line_to(i + 30, j); cr.line_to(i + 60, j + 20)
        cr.stroke()
    else:  # isogrid
        for x in range(-mh * 2, mw + mh, 56):
            cr.move_to(x, 0); cr.line_to(x + mh * 1.732, mh); cr.move_to(x, mh); cr.line_to(x + mh * 1.732, 0)
        cr.stroke()
    _MOTIF[key] = s
    return s


def background(cr, mode, t, motif, glow=(0.75, 0.25), accent=None):
    if mode == "dark":
        cr.set_source(lingrad(0, 0, W, H, [(0, "night"), (1, "night2")])); cr.paint()
        cr.set_source(radgrad(W * glow[0], H * glow[1], 20, W * 0.8, [(0, "blue", 0.55), (0.6, "deep", 0.15), (1, "night", 0)])); cr.paint()
    else:
        cr.set_source(lingrad(0, 0, 0, H, [(0, "paper"), (1, "paper2")])); cr.paint()
        cr.set_source(radgrad(W * glow[0], H * glow[1], 20, W * 0.7, [(0, "#FFFFFF", 0.9), (1, "#FFFFFF", 0)])); cr.paint()
    s = motif_surface(motif, mode)
    dx = -120 + 60 * math.sin(t * 0.05); dy = -120 + 60 * math.cos(t * 0.04)
    cr.set_source_surface(s, dx, dy); cr.paint()


def vignette(cr, a=0.55):
    cr.set_source(radgrad(W / 2, H / 2, H * 0.35, W * 0.75, [(0, "#000000", 0), (1, "#000000", a)])); cr.paint()


# ---------------------------------------------------------------- chrome
def logo_bug(cr, mode, a=1.0):
    k = "dark" if mode == "dark" else "light"
    paint_logo(cr, k, MARGIN, 40, 36, a * 0.9)


def tag(cr, x, y, label, color="amber", a=1.0, size=22, fill_a=0.14, align="left"):
    font(cr, "semi", size); w = cr.text_extents(label).x_advance + 36
    if align == "right": x -= w
    box(cr, x, y, w, size + 22, fill=color, r=(size + 22) / 2, a=a * fill_a)
    box(cr, x, y, w, size + 22, stroke=color, lw=2, r=(size + 22) / 2, a=a * 0.9)
    text(cr, x + 18, y + size + 5, label, "semi", size, color, a)
    return w


def progress(cr, t, chapters, total, style, mode, cur_idx, a=1.0):
    """Chapter progress indicator along the bottom: one segment per chapter, current chapter label chip."""
    if not chapters: return
    y = H - 22; x0, x1 = MARGIN, W - MARGIN
    on = "#FFFFFF" if mode == "dark" else "ink"
    n = len(chapters); gap = 8; segw = (x1 - x0 - gap * (n - 1)) / n
    for i, ch in enumerate(chapters):
        sx = x0 + i * (segw + gap)
        fr = clamp((t - ch["t0"]) / max(0.1, ch["t1"] - ch["t0"]))
        if style == "dots":
            cx = sx + segw / 2
            src(cr, on, a * 0.25); cr.arc(cx, y, 7, 0, 2 * math.pi); cr.fill()
            if fr > 0: src(cr, "cyan", a); cr.arc(cx, y, 3 + 4 * fr, 0, 2 * math.pi); cr.fill()
            if i < n - 1:
                src(cr, on, a * 0.18); cr.rectangle(cx + 12, y - 1.5, segw + gap - 24, 3); cr.fill()
                if fr >= 1: src(cr, "cyan", a * 0.8); cr.rectangle(cx + 12, y - 1.5, (segw + gap - 24), 3); cr.fill()
        else:
            hh = 6 if style == "segments" else 4
            box(cr, sx, y - hh / 2, segw, hh, fill=on, r=hh / 2, a=a * 0.22)
            if fr > 0: box(cr, sx, y - hh / 2, max(hh, segw * fr), hh, fill="cyan", r=hh / 2, a=a)
            if style == "ticks":
                src(cr, on, a * 0.5); cr.rectangle(sx, y - 9, 2, 18); cr.fill()
    if cur_idx is not None and 0 <= cur_idx < n:
        ch = chapters[cur_idx]
        lab = f"{ch['n']:02d}  {ch['short']}" if ch.get("n") else ch["short"]
        font(cr, "semi", 20); w = cr.text_extents(lab).x_advance
        sx = x0 + cur_idx * (segw + gap); sx = min(max(x0, sx), x1 - w - 30)
        box(cr, sx, y - 50, w + 30, 34, fill="ink" if mode != "dark" else "deep", r=17, a=a * 0.85)
        text(cr, sx + 15, y - 26, lab, "semi", 20, "#FFFFFF", a)


def captions(cr, t, sentences, mode, a=1.0, y=H - 92, maxw=1500):
    """Karaoke captions: the current sentence (split in chunks of <= 8 words), current word in cyan."""
    s = next((x for x in sentences if x["t0"] - 0.05 <= t < x["t1"] + 0.25), None)
    if not s: return
    ws = s["words"]
    chunks, cur = [], []
    for w in ws:
        cur.append(w)
        if len(cur) >= 8 or w[0][-1:] in ",;:": chunks.append(cur); cur = []
    if cur: chunks.append(cur)
    ch = next((c for c in chunks if c[0][1] - 0.05 <= t < c[-1][2] + 0.05), None) or (chunks[-1] if t >= chunks[-1][0][1] else chunks[0])
    words = [w[0] for w in ch]
    font(cr, "semi", 34); sp = cr.text_extents(" ").x_advance
    widths = [cr.text_extents(w).x_advance for w in words]; tot = sum(widths) + sp * (len(words) - 1)
    x = (W - tot) / 2
    box(cr, x - 26, y - 42, tot + 52, 58, fill="#06101F", r=14, a=a * 0.72)
    for w, wd, (_, w0, w1) in zip(words, widths, ch):
        col = "cyan" if w0 <= t < w1 + 0.08 else "#FFFFFF"
        text(cr, x, y, w, "semi", 34, col, a * (1.0 if t >= w0 - 0.02 else 0.55)); x += wd + sp


def lower_third(cr, t, t_in, t_out, title, sub, a=1.0, x=MARGIN, y=H - 250, accent="cyan"):
    k = ein(t, t_in, 0.45) * (1 - ein(t, t_out - 0.4, 0.4))
    if k <= 0.01: return
    font(cr, "bold", 38); w1 = cr.text_extents(title).x_advance
    font(cr, "medium", 24); w2 = cr.text_extents(sub).x_advance
    w = max(w1, w2) + 60
    cr.save(); cr.rectangle(x, y - 10, (w + 20) * k, 140); cr.clip()
    box(cr, x, y, w, 104, fill="#06101F", r=10, a=a * 0.86)
    src(cr, accent, a); cr.rectangle(x, y, 8, 104); cr.fill()
    text(cr, x + 32, y + 48, title, "bold", 38, "#FFFFFF", a)
    text(cr, x + 32, y + 84, sub, "medium", 24, "mute_d", a)
    cr.restore()


class Voice:
    """Narration loudness envelope (for the PiP waveform), 30 values per second."""
    def __init__(self, wav=None):
        self.env = None
        if wav and os.path.exists(wav):
            import subprocess
            raw = subprocess.run(["ffmpeg", "-v", "error", "-i", wav, "-ac", "1", "-ar", "6000", "-f", "s16le", "-"], capture_output=True).stdout
            x = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
            n = len(x) // 200
            e = np.sqrt((x[:n * 200].reshape(n, 200) ** 2).mean(1))
            self.env = e / (np.percentile(e, 98) + 1e-6)

    def at(self, t):
        if self.env is None: return 0.5 + 0.5 * math.sin(t * 9)
        i = int(t * 30)
        return float(np.clip(self.env[i] if 0 <= i < len(self.env) else 0, 0, 1))


def pip_card(cr, t, t_in, name, voice, a=1.0, x=None, y=None, w=420, h=150, t_out=None, label="AI presenter"):
    """Presenter PiP placeholder: animated name card (no face). Voice-reactive bars."""
    k = out_back(lin(t, t_in, 0.5)) * (1 - (ein(t, t_out - 0.35, 0.35) if t_out else 0))
    if k <= 0.01: return
    x = W - MARGIN - w if x is None else x; y = H - 150 - h if y is None else y
    cr.save(); cr.translate(x + w / 2, y + h / 2); cr.scale(k, k); cr.translate(-w / 2, -h / 2)
    gfx.shadow(cr, 0, 0, w, h, r=22, a=0.45)
    box(cr, 0, 0, w, h, fill="deep", r=22, a=a * 0.96); box(cr, 0, 0, w, h, stroke="cyan", lw=2, r=22, a=a * 0.6)
    cx, cy, R = 78, h / 2, 50
    cr.set_source(radgrad(cx, cy, 5, R, [(0, "blue_l"), (1, "blue")])); cr.arc(cx, cy, R, 0, 2 * math.pi); cr.fill()
    lv = voice.at(t)
    for i in range(9):
        ang = i / 9 * 2 * math.pi + t * 0.8
        rr = R + 6 + 14 * lv * (0.5 + 0.5 * math.sin(t * 11 + i * 1.7))
        src(cr, "cyan", a * 0.8); cr.set_line_width(4); cr.set_line_cap(cairo.LINE_CAP_ROUND)
        cr.move_to(cx + (R + 4) * math.cos(ang), cy + (R + 4) * math.sin(ang)); cr.line_to(cx + rr * math.cos(ang), cy + rr * math.sin(ang)); cr.stroke()
    # placeholder monogram (no face): microphone glyph
    src(cr, "#FFFFFF", a); rrect_path(cr, cx - 9, cy - 24, 18, 32, 9); cr.fill()
    cr.set_line_width(4); cr.arc(cx, cy - 2, 17, 0.15, math.pi - 0.15); cr.stroke(); cr.move_to(cx, cy + 15); cr.line_to(cx, cy + 25); cr.stroke()
    text(cr, 160, 64, name, "bold", 38, "#FFFFFF", a)
    text(cr, 160, 98, label, "medium", 22, "mute_d", a)
    tag(cr, 160, 108, "AI-generated", "cyan", a, size=16, fill_a=0.18)
    cr.restore()


# ---------------------------------------------------------------- chapter wipes (<= 0.8 s), four designs
def chapter_wipe(cr, t, tc, design, num, title, dur=0.7):
    """Overlay centred on tc (chapter start). Covers the cut, shows the chapter number and title."""
    u = (t - (tc - dur / 2)) / dur
    if u <= 0 or u >= 1: return
    cover = ease(clamp(u / 0.5)) if u < 0.5 else ease(clamp((1 - u) / 0.5))
    lab_a = clamp(1 - abs(u - 0.5) / 0.32)
    if design == "slab":
        x = -W + 2 * W * ease(u)
        src(cr, "blue"); cr.rectangle(x, 0, W, H); cr.fill()
        src(cr, "cyan"); cr.rectangle(x + W, 0, 26, H); cr.fill()
    elif design == "diagonal":
        off = lerp(-W * 1.6, W * 1.6, ease(u))
        cr.move_to(off - 400, 0); cr.line_to(off + W + 200, 0); cr.line_to(off + W - 300, H); cr.line_to(off - 900, H); cr.close_path()
        src(cr, "blue"); cr.fill()
    elif design == "iris":
        r = math.hypot(W, H) / 2 * cover * 1.05
        src(cr, "blue"); cr.arc(W / 2, H / 2, r, 0, 2 * math.pi); cr.fill()
        src(cr, "cyan", 0.9); cr.set_line_width(14); cr.arc(W / 2, H / 2, r, 0, 2 * math.pi); cr.stroke()
    else:  # shutter
        for i in range(4):
            k = ease(clamp(u * 2 - i * 0.12)) if u < 0.5 else ease(clamp((1 - u) * 2 - (3 - i) * 0.12))
            src(cr, "blue" if i % 2 == 0 else "deep"); cr.rectangle(0, i * H / 4, W * k, H / 4 + 1); cr.fill()
    if lab_a > 0:
        text(cr, W / 2, H / 2 - 30, num, "semi", 30, "cyan", lab_a, "center", track=6)
        sz = gfx.fit_size(cr, title, "display", 72, W - 300)
        text(cr, W / 2, H / 2 + 60, title, "display", sz, "#FFFFFF", lab_a, "center")
