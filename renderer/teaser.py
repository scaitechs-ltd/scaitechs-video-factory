#!/usr/bin/env python3
"""SCAITECHS teaser renderer (v1.0, 13 Dec 2026).

Turns episodes/<ep>/teaser/teaser.json (written by tools/make_teaser_script.py) into a 40-60 second
dynamic intro for social media, in three shapes:
  916  1080x1920 (LinkedIn mobile, Instagram Reels, TikTok, YouTube Shorts)
  11   1080x1080 (LinkedIn feed, Instagram feed, X)
  169  1920x1080 (LinkedIn desktop, X, YouTube)
Everything is drawn with cairo (shapes, text, logo) and piped to ffmpeg. Four layout/motion styles
(chosen from the episode name, so consecutive posts look different) on top of the episode's area theme.
Captions are burned in, large and centred, because LinkedIn and most feeds autoplay muted.

usage:
  python3 renderer/teaser.py episodes/evo_ep02 [--ratios 916,11,169] [--silent] [--to 12]
                             [--stills 1,9,30] [--still-dir out/stills] [--out-dir out]
"""
import argparse, json, math, os, re, subprocess, sys
import cairocffi as cairo

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(ROOT, "tools"))
import legal_notes  # noqa: E402  (data/legal_notes.json)
import render as R  # brand palette and area themes (render.C, render.THEMES)

FPS = 30
SIZES = {"916": (1080, 1920), "11": (1080, 1080), "169": (1920, 1080)}
FONT = "Inter"
STYLE_NAMES = ["slide", "pop", "hexgrid", "split"]
AUTHOR = "Flavio Negri · Director and Chief Architect, SCAITECHS LTD"
NOTES_S = 3.2   # seconds of the last card: the protection line alone, large enough for a phone (1 Jan 2027)
CONTACT = "scaitechs.com · info@scaitechs.com · +44 (0)20 4577 0568"


# ---------------------------------------------------------------- helpers
def rgb(h):
    if isinstance(h, tuple):
        return tuple(c / 255 for c in h[:3])
    h = h.lstrip("#"); return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))

def clamp(x, a=0.0, b=1.0):
    return a if x < a else b if x > b else x

def ease_out(x):
    x = clamp(x); return 1 - (1 - x) ** 3

def ease_back(x):
    x = clamp(x); c = 1.70158; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2

def ease_io(x):
    x = clamp(x); return 4 * x ** 3 if x < 0.5 else 1 - (-2 * x + 2) ** 3 / 2

def palette(theme):
    C = dict(R.C); C.update(R.THEMES.get(theme or "maximo", {})); return C

def theme_for(ep_dir, data):
    if data.get("theme"):
        return data["theme"]
    try:
        return json.load(open(os.path.join(ROOT, "tools", "themes.json")))["episodes"].get(os.path.basename(ep_dir), "maximo")
    except (OSError, ValueError, KeyError):
        return "maximo"


class Text:
    """cairo toy text with Inter; wrapping and measuring."""
    @staticmethod
    def set(cr, size, bold=True):
        cr.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
        cr.set_font_size(size)

    @staticmethod
    def wrap(cr, text, size, width, bold=True):
        Text.set(cr, size, bold)
        lines, cur = [], ""
        for w in text.split():
            t = (cur + " " + w).strip()
            if cr.text_extents(t)[4] <= width or not cur:
                cur = t
            else:
                lines.append(cur); cur = w
        if cur: lines.append(cur)
        return lines

    @staticmethod
    def fit(cr, text, size, width, max_lines, bold=True, min_size=20):
        while size > min_size:
            ls = Text.wrap(cr, text, size, width, bold)
            if len(ls) <= max_lines:
                return ls, size
            size *= 0.92
        return Text.wrap(cr, text, size, width, bold), size


# ---------------------------------------------------------------- timeline
def words(s):
    return len(re.sub(r"<[^>]+>", " ", s).split())

def ssml_paragraphs(path):
    t = open(path, encoding="utf-8").read()
    t = re.sub(r"<!--.*?-->", "", t, flags=re.S)
    paras = re.findall(r"<p\b[^>]*>(.*?)</p>", t, flags=re.S)   # v3: <p speaker="...">
    out = []
    for p in paras:
        p = re.sub(r'<sub\s+alias="[^"]*"\s*>(.*?)</sub>', r"\1", p)
        p = re.sub(r"<break[^>]*/>", " ", p)
        p = re.sub(r"<[^>]+>", "", p)
        out.append(re.sub(r"\s+", " ", p).replace("&amp;", "&").strip())
    return out

def audio_len(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                       capture_output=True, text=True)
    return float(r.stdout.strip())

def plan(data, paras, total=None):
    """Scenes in order: hook, title, points..., why, cta. Durations from words (2.55 words/s) plus a pause,
    scaled to the narration length when audio exists. Returns [(kind, payload, t0, t1, caption_text)]."""
    kinds = [("hook", data["hook"]), ("title", None)] + [("point", i) for i in range(len(data["points"]))] + \
            [("why", data["why"]), ("cta", None)]
    draft = [data["hook"], f'{data["series"]}: {data["title"]}.'] + [f'{p["title"]}. {p["line"]}' for p in data["points"]] + \
            [data["why"], "Watch the full video on scaitechs.com."]
    # 26 Dec 2026: new shorts and reels open on the problem and go straight on, without a title card ("opening": "problem")
    if data.get("opening") == "problem":
        kinds.pop(1); draft.pop(1)
    texts = paras if len(paras) == len(kinds) else draft
    est = [max(2.6, words(t) / 2.55 + 0.45) for t in texts]
    tail = 3.5 + NOTES_S
    est[-1] += tail  # closing card stays a little after the last word, then the notes card
    if total:
        lead = 0.3
        speech = sum(est) - tail
        k = (total - lead) / speech if speech else 1
        est = [e * k for e in est[:-1]] + [(est[-1] - tail) * k + tail]
        est[0] += lead
    out, t = [], 0.0
    for (kind, payload), txt, d in zip(kinds, texts, est):
        out.append((kind, payload, t, t + d, txt)); t += d
    return out

def caption_chunks(text, t0, t1, max_words=6):
    w = text.split()
    if not w: return []
    n = max(1, math.ceil(len(w) / max_words)); per = math.ceil(len(w) / n)
    chunks = [" ".join(w[i:i + per]) for i in range(0, len(w), per)]
    total = sum(len(c.split()) for c in chunks); t, out = t0, []
    span = (t1 - t0) * 0.96
    for c in chunks:
        d = span * len(c.split()) / total; out.append((t, t + d, c)); t += d
    return out


# ---------------------------------------------------------------- drawing
class Teaser:
    def __init__(self, ep_dir, ratio, data, theme):
        self.W, self.H = SIZES[ratio]; self.ratio = ratio
        self.u = min(self.W, self.H) / 1080
        self.data = data; self.C = palette(theme); self.theme = theme
        self.style = STYLE_NAMES[data.get("style", 0) % 4]
        self.logo = cairo.ImageSurface.create_from_png(os.path.join(ROOT, "assets", "brand", "logo_reversed.png"))
        self.surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, self.W, self.H)
        # content box: 9:16 keeps clear of the platform UI at top and bottom
        if ratio == "916":
            self.box = (90, 300, self.W - 90, 1340); self.cap_y = 1470
        elif ratio == "11":
            self.box = (80, 120, self.W - 80, 800); self.cap_y = 920
        else:
            self.box = (140, 160, self.W - 140, 820); self.cap_y = 900

    # background: gradient + parallax shapes, one of four motifs
    def background(self, cr, t, scene_t):
        W, H, C = self.W, self.H, self.C
        a, b = rgb(C["card_dark1"]), rgb(C["card_dark2"])
        ang = 0.6 + 0.25 * math.sin(t * 0.15)
        g = cairo.LinearGradient(0, 0, W * math.cos(ang), H * math.sin(ang) + H * 0.3)
        g.add_color_stop_rgb(0, *a); g.add_color_stop_rgb(1, *b)
        cr.set_source(g); cr.paint()
        acc = rgb(C["accent"]); u = self.u
        if self.style == "slide":      # diagonal stripes drifting at two speeds
            for layer, (sp, alpha, wd) in enumerate(((40, 0.07, 90), (95, 0.05, 40))):
                cr.save(); cr.translate(W / 2, H / 2); cr.rotate(-0.5); cr.translate(-W, -H)
                off = (t * sp) % (wd * 4)
                for i in range(-2, int(2 * (W + H) / (wd * 4)) + 3):
                    x = i * wd * 4 + off
                    cr.rectangle(x, 0, wd, 2 * (W + H));
                cr.set_source_rgba(1, 1, 1, alpha); cr.fill(); cr.restore()
        elif self.style == "pop":      # floating bubbles, three depths
            for i in range(26):
                depth = 0.4 + (i % 3) * 0.3
                x = (i * 173.3 % W) + math.sin(t * 0.4 * depth + i) * 30 * u
                y = (H - ((t * 40 * depth * u + i * 211) % (H + 300 * u))) + 150 * u
                r = (18 + (i * 37 % 60)) * u * depth
                cr.arc(x, y, r, 0, 2 * math.pi)
                cr.set_source_rgba(*acc, 0.10 * depth); cr.fill()
        elif self.style == "hexgrid":  # brand hexagon grid with a travelling pulse
            s = 70 * u; hh = s * math.sqrt(3)
            cx, cy = W * (0.5 + 0.35 * math.sin(t * 0.3)), H * (0.5 + 0.3 * math.cos(t * 0.23))
            cr.set_line_width(2 * u)
            for row in range(int(H / hh) + 2):
                for col in range(int(W / (s * 1.5)) + 2):
                    x = col * s * 1.5; y = row * hh + (hh / 2 if col % 2 else 0)
                    d = math.hypot(x - cx, y - cy) / (400 * u)
                    al = 0.05 + 0.20 * max(0.0, 1 - abs(d - (t * 0.8 % 3)))
                    self.hexagon(cr, x, y, s * 0.92)
                    cr.set_source_rgba(1, 1, 1, al); cr.stroke()
        else:                          # split: sweeping colour block and orbiting dots
            p = ease_io((scene_t % 4.0) / 4.0)
            cr.save(); cr.translate(W * (-0.3 + 0.2 * math.sin(t * 0.2)), 0); cr.rotate(0.18)
            cr.rectangle(0, -H, W * 0.45, H * 3); cr.set_source_rgba(*acc, 0.13); cr.fill(); cr.restore()
            for i in range(14):
                ang2 = t * (0.3 + i * 0.03) + i
                rr = (220 + i * 38) * u
                x = W * 0.78 + math.cos(ang2) * rr; y = H * 0.25 + math.sin(ang2) * rr * 0.6
                cr.arc(x, y, (5 + i % 4 * 3) * u, 0, 2 * math.pi); cr.set_source_rgba(1, 1, 1, 0.18); cr.fill()
        # soft vignette
        v = cairo.RadialGradient(W / 2, H / 2, min(W, H) * 0.3, W / 2, H / 2, max(W, H) * 0.8)
        v.add_color_stop_rgba(0, 0, 0, 0, 0); v.add_color_stop_rgba(1, 0, 0, 0, 0.35)
        cr.set_source(v); cr.paint()

    @staticmethod
    def hexagon(cr, x, y, r, rot=0.0):
        for k in range(6):
            a = rot + math.pi / 3 * k
            (cr.move_to if k == 0 else cr.line_to)(x + r * math.cos(a), y + r * math.sin(a))
        cr.close_path()

    def draw_logo(self, cr, x, y, h, alpha=1.0):
        s = h / self.logo.get_height()
        cr.save(); cr.translate(x, y); cr.scale(s, s)
        if self.C.get("logo_mono"):
            cr.set_source_rgba(1, 1, 1, alpha); cr.mask_surface(self.logo, 0, 0)
        else:
            cr.set_source_surface(self.logo, 0, 0); cr.paint_with_alpha(alpha)
        cr.restore()
        return self.logo.get_width() * s

    # kinetic text: words arrive one by one (style decides how)
    def kinetic(self, cr, lines, size, x, y, lt, bold=True, color=(1, 1, 1), align="left", stagger=0.07, maxw=None):
        Text.set(cr, size, bold)
        lh = size * 1.18; k = 0
        asc = cr.font_extents()[0]
        for li, ln in enumerate(lines):
            ws = ln.split(); widths = [cr.text_extents(w)[4] for w in ws]; space = cr.text_extents("a b")[4] - cr.text_extents("ab")[4]
            total = sum(widths) + space * (len(ws) - 1)
            cx = x if align == "left" else x + ((maxw or 0) - total) / 2
            for w, wd in zip(ws, widths):
                p = clamp((lt - k * stagger) / 0.45); k += 1
                if p <= 0:
                    cx += wd + space; continue
                yy = y + li * lh + asc
                cr.save()
                if self.style == "slide":
                    cr.translate(cx - (1 - ease_out(p)) * 80 * self.u, yy)
                elif self.style == "pop":
                    sc = ease_back(p); cr.translate(cx + wd / 2, yy - size * 0.35); cr.scale(sc, sc); cr.translate(-wd / 2, size * 0.35)
                elif self.style == "hexgrid":
                    cr.translate(cx, yy + (1 - ease_out(p)) * 50 * self.u)
                else:
                    cr.translate(cx, yy); cr.rotate((1 - ease_out(p)) * -0.25)
                cr.move_to(0, 0); cr.text_path(w)
                cr.set_source_rgba(*color, clamp(p * 1.6)); cr.fill(); cr.restore()
                cx += wd + space
        return len(lines) * lh

    def pill(self, cr, x, y, text, size, fg, bg, alpha=1.0):
        Text.set(cr, size, True); ext = cr.text_extents(text)
        w, h = ext[4] + size * 1.2, size * 1.7
        self.rrect(cr, x, y, w, h, h / 2); cr.set_source_rgba(*bg, alpha); cr.fill()
        cr.move_to(x + size * 0.6, y + h / 2 + size * 0.36); cr.set_source_rgba(*fg, alpha); cr.show_text(text)
        return w, h

    @staticmethod
    def rrect(cr, x, y, w, h, r):
        r = min(r, w / 2, h / 2)
        cr.new_sub_path(); cr.arc(x + w - r, y + r, r, -math.pi / 2, 0); cr.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
        cr.arc(x + r, y + h - r, r, math.pi / 2, math.pi); cr.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); cr.close_path()

    # generic animated icons (no third-party marks)
    def icon(self, cr, kind, cx, cy, r, p, t):
        acc = rgb(self.C["accent"]); cr.set_line_width(max(3, r * 0.09)); cr.set_line_cap(cairo.LINE_CAP_ROUND)
        cr.save(); cr.translate(cx, cy); sc = ease_back(p); cr.scale(sc, sc)
        cr.arc(0, 0, r, 0, 2 * math.pi); cr.set_source_rgba(1, 1, 1, 0.10); cr.fill()
        cr.set_source_rgb(*acc)
        if kind == 0:   # database cylinder
            w, h = r * 0.95, r * 1.1
            for k in range(3):
                cr.save(); cr.translate(0, -h / 2 + k * h / 2.2); cr.scale(1, 0.32); cr.arc(0, 0, w / 2, 0, 2 * math.pi); cr.restore(); cr.stroke()
            cr.move_to(-w / 2, -h / 2); cr.line_to(-w / 2, -h / 2 + 2 * h / 2.2); cr.move_to(w / 2, -h / 2); cr.line_to(w / 2, -h / 2 + 2 * h / 2.2); cr.stroke()
        elif kind == 1:  # gear turning
            cr.save(); cr.rotate(t * 1.2)
            for k in range(8):
                a = k * math.pi / 4; cr.move_to(math.cos(a) * r * 0.42, math.sin(a) * r * 0.42); cr.line_to(math.cos(a) * r * 0.62, math.sin(a) * r * 0.62)
            cr.stroke(); cr.arc(0, 0, r * 0.38, 0, 2 * math.pi); cr.stroke(); cr.arc(0, 0, r * 0.12, 0, 2 * math.pi); cr.fill(); cr.restore()
        elif kind == 2:  # bar chart growing
            for k, hgt in enumerate((0.45, 0.75, 0.6, 1.0)):
                g = ease_out(clamp(p * 1.5 - k * 0.15)); bh = r * 0.9 * hgt * g
                self.rrect(cr, -r * 0.55 + k * r * 0.3, r * 0.45 - bh, r * 0.2, bh, r * 0.05); cr.fill()
        elif kind == 3:  # check in a circle, drawn on
            cr.arc(0, 0, r * 0.55, -math.pi / 2, -math.pi / 2 + 2 * math.pi * ease_out(p)); cr.stroke()
            q = ease_out(clamp(p * 1.4 - 0.3)); cr.move_to(-r * 0.25, 0); cr.line_to(-r * 0.25 + r * 0.17 * min(1, q * 2), r * 0.17 * min(1, q * 2))
            if q > 0.5: cr.line_to(-r * 0.08 + r * 0.38 * (q - 0.5) * 2, r * 0.17 - r * 0.42 * (q - 0.5) * 2)
            cr.stroke()
        elif kind == 4:  # hierarchy / flow
            pts = [(0, -r * 0.45), (-r * 0.4, r * 0.05), (r * 0.4, r * 0.05), (-r * 0.4, r * 0.45), (r * 0.4, r * 0.45)]
            for a_, b_ in ((0, 1), (0, 2), (1, 3), (2, 4)):
                q = ease_out(clamp(p * 1.5 - 0.2)); (x1, y1), (x2, y2) = pts[a_], pts[b_]
                cr.move_to(x1, y1); cr.line_to(x1 + (x2 - x1) * q, y1 + (y2 - y1) * q); cr.stroke()
            for x, y in pts: cr.arc(x, y, r * 0.09, 0, 2 * math.pi); cr.fill()
        else:            # shield
            cr.move_to(0, -r * 0.55); cr.curve_to(r * 0.35, -r * 0.4, r * 0.5, -r * 0.4, r * 0.5, -r * 0.4)
            cr.curve_to(r * 0.5, r * 0.15, r * 0.25, r * 0.4, 0, r * 0.58); cr.curve_to(-r * 0.25, r * 0.4, -r * 0.5, r * 0.15, -r * 0.5, -r * 0.4)
            cr.curve_to(-r * 0.5, -r * 0.4, -r * 0.35, -r * 0.4, 0, -r * 0.55); cr.close_path(); cr.stroke()
        cr.restore()

    def header(self, cr, alpha):
        x0, y0, x1, _ = self.box; u = self.u
        lh = {"916": 58, "11": 46, "169": 56}[self.ratio] * u
        self.draw_logo(cr, x0, y0 - lh - 60 * u if self.ratio == "916" else 46 * u, lh, alpha)

    def progress(self, cr, t, total):
        W, H, u = self.W, self.H, self.u
        y = H - 10 * u if self.ratio != "916" else 1260 + 140
        y = H - 12 * u
        cr.rectangle(0, y, W, 12 * u); cr.set_source_rgba(1, 1, 1, 0.15); cr.fill()
        cr.rectangle(0, y, W * clamp(t / total), 12 * u); cr.set_source_rgb(*rgb(self.C["accent"])); cr.fill()

    def caption(self, cr, text, lt):
        if not text: return
        W, u = self.W, self.u
        size = 56 * u if self.ratio == "916" else (44 * u if self.ratio == "11" else 52 * u)
        maxw = W - (140 * u if self.ratio != "169" else 600 * u)
        lines, size = Text.fit(cr, text, size, maxw, 2)
        Text.set(cr, size, True)
        lh = size * 1.25; h = lh * len(lines) + size * 0.7
        wmax = max(cr.text_extents(l)[4] for l in lines) + size * 1.2
        a = clamp(lt / 0.12)
        self.rrect(cr, (W - wmax) / 2, self.cap_y, wmax, h, 18 * u)
        cr.set_source_rgba(0, 0, 0, 0.55 * a); cr.fill()
        for i, ln in enumerate(lines):
            tw = cr.text_extents(ln)[4]
            cr.move_to((W - tw) / 2, self.cap_y + size * 0.35 + lh * i + size * 0.95)
            cr.set_source_rgba(1, 1, 1, a); cr.show_text(ln)

    # ------------------------------------------------------------ scenes
    def scene(self, cr, kind, payload, lt, dur, t):
        x0, y0, x1, y1 = self.box; bw = x1 - x0; u = self.u; C = self.C; acc = rgb(C["accent"])
        out = clamp((dur - lt) / 0.35)  # fade out at the end of each scene
        cr.push_group()
        big = {"916": 104, "11": 82, "169": 100}[self.ratio] * u
        if kind == "hook":
            lines, size = Text.fit(cr, self.data["hook"], big * 1.05, bw, 5)
            hgt = len(lines) * size * 1.18
            yy = y0 + (y1 - y0 - hgt) / 2 - 40 * u
            # accent bar grows first
            cr.rectangle(x0, yy - 50 * u, 160 * u * ease_out(lt / 0.5), 12 * u); cr.set_source_rgb(*acc); cr.fill()
            self.kinetic(cr, lines, size, x0, yy, lt - 0.15)
        elif kind == "title":
            d = self.data
            lab = " · ".join(x for x in (d["series"], d["episode_label"]) if x)
            ls, sz = Text.fit(cr, lab.upper(), 30 * u, bw, 2)
            Text.set(cr, sz, True); yy = y0 + 60 * u
            for i, l in enumerate(ls):
                cr.move_to(x0 - (1 - ease_out(lt / 0.5)) * 60 * u, yy + i * sz * 1.3)
                cr.set_source_rgba(*rgb(C.get("kicker", C["accent"])), clamp(lt / 0.3)); cr.show_text(l)
            yy += len(ls) * sz * 1.3 + 40 * u
            lines, size = Text.fit(cr, d["title"], big * 0.92, bw, 5)
            hgt = self.kinetic(cr, lines, size, x0, yy, lt - 0.25, stagger=0.05)
            cr.rectangle(x0, yy + hgt + 30 * u, 220 * u * ease_out((lt - 0.6) / 0.6), 10 * u); cr.set_source_rgb(*acc); cr.fill()
        elif kind == "point":
            i = payload; p = self.data["points"][i]; n = len(self.data["points"])
            # counter 01 / 05 that counts up
            Text.set(cr, 150 * u, True)
            num = f"{min(i + 1, int(1 + ease_out(lt / 0.4) * (i + 1))):02d}"
            cr.move_to(x0, y0 + 150 * u); cr.set_source_rgba(*acc, clamp(lt / 0.25)); cr.show_text(num)
            numw = cr.text_extents(num)[4]
            Text.set(cr, 40 * u, False); cr.move_to(x0 + numw + 18 * u, y0 + 150 * u); cr.set_source_rgba(1, 1, 1, 0.7 * clamp(lt / 0.3)); cr.show_text(f"/ {n:02d}")
            # step dots
            for k in range(n):
                cx = x0 + 10 * u + k * 34 * u; cy = y0 + 200 * u
                cr.arc(cx, cy, 9 * u, 0, 2 * math.pi)
                cr.set_source_rgba(*(acc if k <= i else (1, 1, 1)), 1 if k <= i else 0.25); cr.fill()
            # icon on the right (or under the counter on narrow frames)
            if self.ratio == "916":      # tall frame: a big icon fills the lower part
                ir = 190 * u; icx, icy = (x0 + x1) / 2, y1 - ir - 10 * u
            elif self.ratio == "11":
                ir = 95 * u; icx, icy = x1 - ir, y0 + 110 * u
            else:
                ir = 170 * u; icx, icy = x1 - 230 * u, (y0 + y1) / 2 + 20 * u
            self.icon(cr, (i + self.data.get("style", 0)) % 6, icx, icy, ir, clamp(lt / 0.6), t)
            tw = bw if self.ratio != "169" else bw - 520 * u
            yy = y0 + 280 * u
            lines, size = Text.fit(cr, p["title"], big * 0.95, tw, 3)
            hgt = self.kinetic(cr, lines, size, x0, yy, lt - 0.2, stagger=0.06)
            yy += hgt + 30 * u
            sl, ss = Text.fit(cr, p["line"], {"916": 50, "11": 38, "169": 44}[self.ratio] * u, tw, 4, bold=False)
            Text.set(cr, ss, False)
            a = clamp((lt - 0.7) / 0.4)
            for k, l in enumerate(sl):
                cr.move_to(x0, yy + ss + k * ss * 1.32 + (1 - ease_out(a)) * 30 * u)
                cr.set_source_rgba(*rgb(C["on_dark_muted"]), a); cr.show_text(l)
        elif kind == "why":
            Text.set(cr, 34 * u, True)
            cr.move_to(x0, y0 + 80 * u); cr.set_source_rgba(*rgb(C.get("kicker", C["accent"])), clamp(lt / 0.3)); cr.show_text("WHY IT MATTERS")
            lines, size = Text.fit(cr, self.data["why"], big * 0.9, bw, 5)
            yy = y0 + 150 * u
            # quote panel sliding in
            hgt = len(lines) * size * 1.18 + 60 * u
            cr.rectangle(x0 - 30 * u, yy - 30 * u, 10 * u, hgt * ease_out(lt / 0.5)); cr.set_source_rgb(*acc); cr.fill()
            self.kinetic(cr, lines, size, x0, yy, lt - 0.2, stagger=0.05)
        else:  # cta and closing card
            d = self.data
            lh = (70 if self.ratio == "916" else 60) * u
            top = y0 + (220 * u if self.ratio == "916" else 20 * u)
            lw = self.draw_logo(cr, x0, top, lh, clamp(lt / 0.4))
            yy = top + lh + 90 * u
            k916 = 1.25 if self.ratio == "916" else 1.0
            lines, size = Text.fit(cr, d["cta"], big * 0.85, bw, 3)
            hgt = self.kinetic(cr, lines, size, x0, yy, lt - 0.2, stagger=0.06)
            yy += hgt + 30 * u
            ls, sz = Text.fit(cr, d["title"], 38 * u, bw, 3, bold=False); Text.set(cr, sz, False)
            for k, l in enumerate(ls):
                cr.move_to(x0, yy + sz + k * sz * 1.3); cr.set_source_rgba(*rgb(C["on_dark_muted"]), clamp((lt - 0.6) / 0.4)); cr.show_text(l)
            yy += len(ls) * sz * 1.3 + 50 * u
            cr.rectangle(x0, yy, bw * ease_out((lt - 0.8) / 0.8), 2 * u); cr.set_source_rgba(1, 1, 1, 0.35); cr.fill()
            yy += 40 * u
            for txt, sz, bold, col in ((AUTHOR, 32, True, (1, 1, 1)), (CONTACT, 27, False, rgb(C["on_dark_muted"])),
                                       (d["disclaimer"], 21, False, (1, 1, 1))):
                ls2, s2 = Text.fit(cr, txt, sz * u * k916, bw, 3, bold=bold); Text.set(cr, s2, bold)
                for l in ls2:
                    cr.move_to(x0, yy + s2); cr.set_source_rgba(*col, clamp((lt - 1.0) / 0.5) * (0.6 if sz == 21 else 1)); cr.show_text(l); yy += s2 * 1.35
                yy += 12 * u
        cr.pop_group_to_source(); cr.paint_with_alpha(out if kind != "cta" else 1.0)

    def notes_card(self, cr, lt):
        """The whole protection line on its own card, one sentence under the other."""
        cr.set_source_rgb(*rgb("#0B1023")); cr.paint(); u = self.u; W, H = self.W, self.H
        x = (90 if W < H else 130 if W == H else 260) * u; bw = W - 2 * x; size = (54 if W < H else 42 if W == H else 46) * u; parts = legal_notes.line2_short(self.data.get("lang", "en"))
        while True:
            Text.set(cr, size, False); rows = []
            for p in parts:
                cur = ""
                for w in p.split():
                    q = (cur + " " + w).strip()
                    if cur and cr.text_extents(q)[4] > bw: rows.append((cur, 0)); cur = w
                    else: cur = q
                rows.append((cur, 1))
            high = sum(size * (1.34 + .55 * e) for _, e in rows)
            if high < H * 0.62 or size < 30 * u: break
            size *= 0.95
        y = H * 0.22 if W < H else (H - high) / 2 + 40 * u; a = ease_out(lt / 0.35)
        self.draw_logo(cr, x, y - 130 * u, 60 * u, a); cr.set_source_rgba(1, 1, 1, a); Text.set(cr, size, False)
        for s, e in rows:
            y += size * 1.34; cr.move_to(x, y); cr.show_text(s); y += size * 0.55 * e

    def frame(self, t, timeline, caps, total):
        cr = cairo.Context(self.surf)
        if t >= total - NOTES_S:
            self.notes_card(cr, t - total + NOTES_S); self.surf.flush(); return self.surf
        cur = next((s for s in timeline if s[2] <= t < s[3]), timeline[-1])
        kind, payload, t0, t1, _ = cur
        self.background(cr, t, t - t0)
        if kind != "cta":
            self.header(cr, 1.0)
        self.scene(cr, kind, payload, t - t0, t1 - t0, t)
        c = next((c for c in caps if c[0] <= t < c[1]), None)
        if c and kind != "cta":
            self.caption(cr, c[2], t - c[0])
        self.progress(cr, t, total)
        self.surf.flush()
        return self.surf


# ---------------------------------------------------------------- output
def srt_time(t):
    ms = int(round(t * 1000)); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"

def write_srt(path, caps):
    with open(path, "w", encoding="utf-8") as f:
        for i, (a, b, txt) in enumerate(caps, 1):
            f.write(f"{i}\n{srt_time(a)} --> {srt_time(b)}\n{txt}\n\n")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("episode"); ap.add_argument("--ratios", default="916,11,169")
    ap.add_argument("--silent", action="store_true"); ap.add_argument("--to", type=float)
    ap.add_argument("--stills", default=""); ap.add_argument("--still-dir", default="out/stills")
    ap.add_argument("--out-dir", default="out")
    a = ap.parse_args()
    ep = a.episode.rstrip("/"); td = os.path.join(ep, "teaser")
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import house_style
    data = house_style.apply(json.load(open(os.path.join(td, "teaser.json"), encoding="utf-8")))
    tcfg = json.load(open(os.path.join(td, "episode.json"), encoding="utf-8"))
    theme = theme_for(ep, data)
    ssml = sorted(f for f in os.listdir(os.path.join(td, "ssml")) if f.endswith("_part1.ssml") and "v1.0" in f)
    paras = ssml_paragraphs(os.path.join(td, "ssml", ssml[-1])) if ssml else []
    mp3 = os.path.join(td, tcfg["parts"].replace("{n}", "1"))
    audio = None if a.silent or not os.path.exists(mp3) else mp3
    timeline = plan(data, paras, audio_len(audio) if audio else None)
    total = timeline[-1][3]
    caps = [c for s in timeline if s[0] != "cta" for c in caption_chunks(s[4], s[2], s[3])]
    end = min(total, a.to) if a.to else total
    os.makedirs(a.out_dir, exist_ok=True)
    print(f"{data['name']}: theme {theme}, style {STYLE_NAMES[data.get('style', 0) % 4]}, {total:.1f}s"
          f"{' (silent draft)' if not audio else ''}", flush=True)
    write_srt(os.path.join(a.out_dir, f"{data['name']}.srt"), caps)
    for ratio in a.ratios.split(","):
        tz = Teaser(ep, ratio, data, theme)
        if a.stills:
            os.makedirs(a.still_dir, exist_ok=True)
            for s in a.stills.split(","):
                tz.frame(float(s), timeline, caps, total).write_to_png(os.path.join(a.still_dir, f"{data['name']}_{ratio}_{float(s):05.1f}.png"))
            continue
        out = os.path.join(a.out_dir, f"{data['name']}_{ratio}.mp4")
        cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{tz.W}x{tz.H}",
               "-r", str(FPS), "-i", "-"]
        if audio:
            cmd += ["-i", audio, "-map", "0:v", "-map", "1:a", "-c:a", "aac", "-b:a", "160k", "-filter:a", "apad", "-t", f"{end:.3f}"]   # the last cards stay after the voice
        cmd += ["-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-movflags", "+faststart", out]
        ff = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        for k in range(int(end * FPS)):
            ff.stdin.write(bytes(tz.frame(k / FPS, timeline, caps, total).get_data()))
        ff.stdin.close(); ff.wait()
        if ff.returncode: raise SystemExit(f"ffmpeg failed for {out}")
        print(f"  {out}", flush=True)


if __name__ == "__main__":
    main()
