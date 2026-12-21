#!/usr/bin/env python3
"""SCAITECHS explainer video renderer (v1).

Data-driven: a JSON spec describes sections, scenes, elements and timed steps.
Narration/caption text comes from the episode script (markdown table), timings
from a timings JSON (estimated or measured from the narration audio).

Usage:
  python3 render.py --spec specs/video01_v3.json --timings timings/video01_v3_est.json \
      --sections 00,01,07 --out out.mp4 [--audio narration.wav] [--stills 12.0,40.5]
"""
import argparse, json, math, os, re, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import house_style
W, H, FPS = 1920, 1080, 30

# ---------------------------------------------------------------- brand
C = {
    "bg": "#F1F6FD", "white": "#FFFFFF", "navy": "#0B2361", "ink": "#23355D",
    "body": "#3A4A68", "muted": "#7A879F", "line": "#DCE4F0", "accent": "#13A3E6",
    "accent_dark": "#0F7FC0", "node_border": "#2E3D5C", "caption_bg": "#23355D",
    "red": "#D93F45", "red_bg": "#FDECEC", "amber": "#C77A00", "amber_bg": "#FFF3DA",
    "green": "#1E9A62", "green_bg": "#E6F6EE", "blue_bg": "#E8F3FD", "grey_bg": "#EEF1F6",
    "card_dark1": "#071E52", "card_dark2": "#1447A3",
}
C.update({"on_dark_muted": "#D3E1FA", "on_dark_link": "#13A3E6", "panel": "#F8FBFF", "on_dark_rule": (80, 110, 170)})

# Area colour themes (13 Dec 2026, Flavio). Set "theme" in episode.json; the main subject decides it:
#   maximo  IBM Maximo / Maximo Application Suite (default, the original blue)
#   mri     anything about MRI Evolution / MRI Concept, even when Maximo is mentioned  -> dark green
#   powerbi Microsoft Power BI as the main subject, even with MRI or Maximo            -> dark yellow
#   oracle  Oracle as the main subject                                                -> red (Oracle red)
#   java    Java as the main subject                                                  -> light purple
#   devops  Azure DevOps, Jira and delivery tooling                                   -> light green
THEMES = {
    "maximo": {},
    "mri": {"bg": "#F0F7F3", "navy": "#0B3B27", "ink": "#1F3A2D", "accent": "#2DB87A", "accent_dark": "#1E8A57",
            "node_border": "#2C4A3B", "caption_bg": "#123F2C", "blue_bg": "#E4F4EA", "line": "#D3E7DB",
            "card_dark1": "#052A1A", "card_dark2": "#13704A", "on_dark_muted": "#CDEBDA", "on_dark_link": "#5FD89E",
            "panel": "#F7FCF9", "on_dark_rule": (70, 140, 105)},
    "powerbi": {"bg": "#FBF8EE", "navy": "#5A4300", "ink": "#4A3A12", "accent": "#E8B800", "accent_dark": "#B38900",
                "node_border": "#5C4A1E", "caption_bg": "#5A4300", "blue_bg": "#FFF5D4", "line": "#EEE2BC",
                "card_dark1": "#3F2F00", "card_dark2": "#9C7600", "on_dark_muted": "#F5E6B3", "on_dark_link": "#FFD43B",
                "panel": "#FFFDF6", "on_dark_rule": (170, 140, 60)},
    "oracle": {"bg": "#FBF2F1", "navy": "#7A1A10", "ink": "#4A2420", "accent": "#F0806C", "accent_dark": "#C74634",
               "node_border": "#5C2E28", "caption_bg": "#7A1A10", "blue_bg": "#FCE9E6", "line": "#F0D9D5",
               "card_dark1": "#5C120A", "card_dark2": "#C74634", "on_dark_muted": "#F8D6CF", "on_dark_link": "#FFB2A3",
               "panel": "#FFF9F8", "on_dark_rule": (190, 110, 100)},
    "java": {"bg": "#F6F2FD", "navy": "#4B3380", "ink": "#3A2E55", "accent": "#A98BE6", "accent_dark": "#7E5CC9",
             "node_border": "#4A3D66", "caption_bg": "#4B3380", "blue_bg": "#EFE8FC", "line": "#E2D9F3",
             "card_dark1": "#5A3E98", "card_dark2": "#A385E0", "kicker": "#FFFFFF", "logo_mono": True, "on_dark_muted": "#F1EBFF", "on_dark_link": "#FFFFFF",
             "panel": "#FCFAFF", "on_dark_rule": (205, 190, 240)},
    "devops": {"bg": "#F3FAEC", "navy": "#2F6B1E", "ink": "#2C4220", "accent": "#8CCB4F", "accent_dark": "#5E9E2A",
               "node_border": "#3D5A2C", "caption_bg": "#2F6B1E", "blue_bg": "#EAF6DD", "line": "#DCEBCB",
               "card_dark1": "#3B8420", "card_dark2": "#86C653", "kicker": "#FFFFFF", "logo_mono": True, "on_dark_muted": "#F0FAE6", "on_dark_link": "#FFFFFF",
               "panel": "#FBFEF7", "on_dark_rule": (190, 230, 160)},
}
THEME = "maximo"

def apply_theme(name):
    """Switch the brand palette to an area theme (unknown names keep the default blue)."""
    global THEME
    THEME = name if name in THEMES else "maximo"
    C.update(THEMES[THEME])
    AUTHOR_BLOCK[1] = (AUTHOR_BLOCK[1][0], AUTHOR_BLOCK[1][1], C["on_dark_link"])
    AUTHOR_BLOCK[2] = (AUTHOR_BLOCK[2][0], AUTHOR_BLOCK[2][1], C["on_dark_muted"])

FONT_DIR = os.environ.get("INTER_FONT_DIR", "/usr/share/fonts/opentype/inter")
_fonts = {}
def font(weight, size):
    key = (weight, int(size))
    if key not in _fonts:
        path = os.path.join(FONT_DIR, f"Inter-{weight}.otf")
        if not os.path.exists(path):
            path = "/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf" % ("-Bold" if weight in ("Bold", "SemiBold", "ExtraBold", "Black") else "")
        _fonts[key] = ImageFont.truetype(path, int(size))
    return _fonts[key]

def hexrgb(h, a=255):
    h = h.lstrip("#"); return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)

def ease(x):
    x = max(0.0, min(1.0, x))
    return 4 * x * x * x if x < 0.5 else 1 - (-2 * x + 2) ** 3 / 2

def wrap(text, fnt, maxw):
    if "\n" in text:
        return [l for part in text.split("\n") for l in wrap(part, fnt, maxw)]
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if fnt.getlength(t) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def rrect(draw, box, r, fill=None, outline=None, width=1):
    draw.rounded_rectangle(box, radius=r, fill=fill, outline=outline, width=width)

# ---------------------------------------------------------------- script / captions
def parse_script(path):
    """Return {section_id: narration_text} from the script's markdown table."""
    out = {}
    for line in open(path, encoding="utf-8"):
        if not line.startswith("|"): continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 7 and re.fullmatch(r"\d\d", cells[0]):
            out[cells[0]] = house_style.caps(cells[5])
    return out

KEEP = r"Maximo Application Suite \d[\d.]*|Message Reprocessing|Message Tracking|Migration Manager|IBM MQ|Maximo Manage \d[\d.]*\d|Maximo \d[\d.]*\d|Grafana k6|Apache JMeter|API keys?|REST API"
def split_captions(text, maxlen=60):
    """Sentences -> one-line caption chunks of <= maxlen chars, broken at natural points.
    Product names and versions (KEEP) are never split across two captions."""
    text = re.sub(KEEP, lambda m: m.group(0).replace(" ", "\u2063"), text)
    return [c.replace("\u2063", " ") for c in _split_captions(text, maxlen)]

def _split_captions(text, maxlen):
    sents = re.split(r"(?<=[.!?])\s+", text.strip())
    caps = []
    for s in sents:
        if len(s) <= maxlen:
            caps.append(s); continue
        # break at commas/colons/semicolons first, then by words
        parts = re.split(r"(?<=[,;:])\s+", s)
        buf = ""
        for p in parts:
            cand = (buf + " " + p).strip()
            if len(cand) <= maxlen:
                buf = cand; continue
            if buf: caps.append(buf); buf = ""
            if len(p) <= maxlen:
                buf = p; continue
            words, cur = p.split(), ""
            # balanced word split
            n = math.ceil(len(p) / maxlen)
            target = len(p) / n
            for w in words:
                if cur and len(cur) + 1 + len(w) > min(maxlen, target + 12):
                    caps.append(cur); cur = w
                else:
                    cur = (cur + " " + w).strip()
            buf = cur
        if buf: caps.append(buf)
    fixed = []
    for c in caps:
        w = c.split(" ", 1)
        if fixed and len(w) > 1 and (re.fullmatch(r"[\d.,:;]+", w[0]) or w[0] in ("9:", "and", "or", "a", "the")) and len(fixed[-1]) + len(w[0]) + 1 <= maxlen:
            fixed[-1] = fixed[-1] + " " + w[0]; c = w[1]
        fixed.append(c)
    return fixed

def caption_track(text, t0, dur):
    """Caption chunks timed proportionally by word count (+ sentence-end weight)."""
    caps = split_captions(text)
    weights = [len(c.split()) + (1.2 if c.endswith((".", "?", "!")) else 0.4) for c in caps]
    tot = sum(weights); t = t0; track = []
    for c, w in zip(caps, weights):
        d = dur * w / tot; track.append((t, t + d, c)); t += d
    return track

class Anchors:
    """Maps a phrase in the narration to a time, by proportional word position."""
    def __init__(self, text, t0, dur):
        self.text, self.t0, self.dur = text, t0, dur
        self.words = text.split()
        self.lower = text.lower()
    def __call__(self, a):
        if isinstance(a, (int, float)): return self.t0 + float(a)
        if a in (None, "start"): return self.t0
        if a == "end": return self.t0 + self.dur
        m = re.fullmatch(r"([+-]?\d+(\.\d+)?)s", str(a))
        if m: return self.t0 + float(m.group(1))
        off = 0.0
        m = re.fullmatch(r"(.*?)\s*([+-]\d+(\.\d+)?)s", str(a))
        if m: a, off = m.group(1), float(m.group(2))
        if a in ("", "start"): return self.t0 + off
        if a == "end": return self.t0 + self.dur + off
        i = self.lower.find(a.lower())
        if i < 0: raise ValueError(f"anchor phrase not found: {a!r}")
        widx = len(self.text[:i].split())
        return self.t0 + self.dur * widx / max(1, len(self.words)) + off

# ---------------------------------------------------------------- element painters (world units)
K = 1.6   # world image pixels per world unit (supersampling for zoom)

def paint_box(e):
    w, h = e["w"], e["h"]; s = K
    style = e.get("style", "node")
    im = Image.new("RGBA", (int(w * s) + 4, int(h * s) + 4), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    fills = {"node": (C["white"], C["node_border"]), "red": (C["red_bg"], C["red"]), "green": (C["green_bg"], C["green"]),
             "grey": (C["grey_bg"], "#B8C2D3"), "amber": (C["amber_bg"], C["amber"]), "blue": (C["blue_bg"], C["accent"]),
             "dashed": (C["white"], "#9AA8C0"), "navy": (C["navy"], C["navy"])}
    fill, border = fills.get(style, fills["node"])
    rrect(d, (2, 2, w * s, h * s), 14 * s, fill=fill, outline=None if style == "dashed" else border, width=int(2.2 * s))
    if style == "dashed":
        dash, gap = 14 * s, 9 * s; x = 2
        while x < w * s:
            d.line((x, 2, min(x + dash, w * s), 2), fill=border, width=int(2.2 * s))
            d.line((x, h * s, min(x + dash, w * s), h * s), fill=border, width=int(2.2 * s)); x += dash + gap
        y = 2
        while y < h * s:
            d.line((2, y, 2, min(y + dash, h * s)), fill=border, width=int(2.2 * s))
            d.line((w * s, y, w * s, min(y + dash, h * s)), fill=border, width=int(2.2 * s)); y += dash + gap
    pad = e.get("pad", 22) * s
    tf = font("Bold", e.get("title_size", 24) * s); bf = font("Regular", e.get("body_size", 18) * s)
    tcol = "#FFFFFF" if style == "navy" else (C["red"] if style == "red" else C["navy"])
    bcol = "#DCE6FA" if style == "navy" else C["body"]
    tl = wrap(e.get("title", ""), tf, w * s - 2 * pad) if e.get("title") else []
    bl = wrap(e.get("body", ""), bf, w * s - 2 * pad) if e.get("body") else []
    lh_t, lh_b = tf.size * 1.22, bf.size * 1.38
    total = len(tl) * lh_t + (10 * s if tl and bl else 0) + len(bl) * lh_b
    align = e.get("align", "center")
    y = (h * s - total) / 2 if e.get("valign", "middle") == "middle" else pad
    for ln in tl:
        x = (w * s - tf.getlength(ln)) / 2 if align == "center" else pad
        d.text((x, y), ln, font=tf, fill=tcol); y += lh_t
    if tl and bl: y += 10 * s
    for ln in bl:
        x = (w * s - bf.getlength(ln)) / 2 if align == "center" else pad
        d.text((x, y), ln, font=bf, fill=bcol); y += lh_b
    return im

def paint_card(e):
    """Route card: kicker, heading, pros (blue) and cons (amber) bullet lists."""
    w, h, s = e["w"], e["h"], K
    im = Image.new("RGBA", (int(w * s) + 4, int(h * s) + 4), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    rrect(d, (2, 2, w * s, h * s), 16 * s, fill=C["white"], outline=C["line"], width=int(2 * s))
    top = e.get("top", C["accent"])
    d.rounded_rectangle((2, 2, w * s, 12 * s), radius=6 * s, fill=top)
    d.rectangle((2, 8 * s, w * s, 12 * s), fill=top)
    pad = 30 * s; y = 34 * s
    d.text((pad, y), e.get("kicker", "").upper(), font=font("SemiBold", 19 * s), fill=top); y += 32 * s
    d.text((pad, y), e.get("heading", ""), font=font("Bold", 40 * s), fill=C["navy"]); y += 70 * s
    bf = font("Regular", 25 * s)
    for label, items, col, bg in (("Pros", e.get("pros", []), C["accent_dark"], C["blue_bg"]),
                                   ("Cons", e.get("cons", []), C["amber"], C["amber_bg"])):
        if not items: continue
        lf = font("SemiBold", 20 * s); lw = lf.getlength(label) + 30 * s
        rrect(d, (pad, y, pad + lw, y + 36 * s), 18 * s, fill=bg)
        d.text((pad + 15 * s, y + 6 * s), label, font=lf, fill=col); y += 52 * s
        for it in items:
            lines = wrap(it, bf, w * s - 2 * pad - 26 * s)
            d.ellipse((pad + 2 * s, y + 12 * s, pad + 13 * s, y + 23 * s), fill=col)
            for ln in lines:
                d.text((pad + 28 * s, y), ln, font=bf, fill=C["body"]); y += 34 * s
            y += 8 * s
        y += 18 * s
    return im

def paint_row(e):
    """Comparison table row: label + N cells."""
    w, h, s = e["w"], e["h"], K
    im = Image.new("RGBA", (int(w * s) + 4, int(h * s) + 4), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    header = e.get("header", False)
    rrect(d, (2, 2, w * s, h * s), 12 * s, fill=C["navy"] if header else C["white"], outline=None if header else C["line"], width=int(2 * s))
    cols = e["cols"]; x = 0
    for i, (cw, txt) in enumerate(zip(e["widths"], cols)):
        f = font("Bold" if header or i == 0 else "Regular", e.get("size", 24 if header else 22) * (1.05 if header else 1) * s)
        col = "#FFFFFF" if header else (C["navy"] if i == 0 else C["body"])
        lines = wrap(txt, f, cw * s - 40 * s)
        lh = f.size * 1.3; y = (h * s - lh * len(lines)) / 2
        for ln in lines:
            d.text((x * s + 28 * s, y), ln, font=f, fill=col); y += lh
        x += cw
    return im

def paint_text(e):
    s = K; f = font(e.get("weight", "SemiBold"), e.get("size", 24) * s)
    lines = wrap(e["text"], f, e.get("w", 2000) * s)
    lh = f.size * 1.3
    im = Image.new("RGBA", (int(max(f.getlength(l) for l in lines)) + 6, int(lh * len(lines)) + 6), (0, 0, 0, 0))
    d = ImageDraw.Draw(im); y = 0
    for ln in lines:
        d.text((0, y), ln, font=f, fill=e.get("color", C["navy"])); y += lh
    return im

def paint_arrow(e):
    """Arrow from (x1,y1) to (x2,y2) in world units; stored as image with offset."""
    s = K; x1, y1, x2, y2 = e["x1"], e["y1"], e["x2"], e["y2"]
    minx, miny = min(x1, x2) - 16, min(y1, y2) - 16
    w, h = abs(x2 - x1) + 32, abs(y2 - y1) + 32
    im = Image.new("RGBA", (int(w * s), int(h * s)), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    p1 = ((x1 - minx) * s, (y1 - miny) * s); p2 = ((x2 - minx) * s, (y2 - miny) * s)
    col = e.get("color", "#41516F")
    ang = math.atan2(p2[1] - p1[1], p2[0] - p1[0]); hl = 16 * s
    pe = (p2[0] - hl * 0.8 * math.cos(ang), p2[1] - hl * 0.8 * math.sin(ang))
    if e.get("dashed"):
        L = math.dist(p1, pe); n = int(L / (14 * s))
        for i in range(0, n, 2):
            a, b = i / n, min(1, (i + 1) / n)
            d.line((p1[0] + (pe[0] - p1[0]) * a, p1[1] + (pe[1] - p1[1]) * a, p1[0] + (pe[0] - p1[0]) * b, p1[1] + (pe[1] - p1[1]) * b), fill=col, width=int(3 * s))
    else:
        d.line((p1, pe), fill=col, width=int(3 * s))
    d.polygon([p2, (p2[0] - hl * math.cos(ang - 0.45), p2[1] - hl * math.sin(ang - 0.45)),
               (p2[0] - hl * math.cos(ang + 0.45), p2[1] - hl * math.sin(ang + 0.45))], fill=col)
    e["_x"], e["_y"] = minx, miny
    return im

def paint_window(e):
    """Synthetic app/browser window frame (mock-up, no real product UI)."""
    w, h, s = e["w"], e["h"], K
    im = Image.new("RGBA", (int(w * s) + 4, int(h * s) + 4), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    rrect(d, (2, 2, w * s, h * s), 14 * s, fill=C["white"], outline="#C9D3E3", width=int(2 * s))
    d.rounded_rectangle((2, 2, w * s, 52 * s), radius=14 * s, fill="#E9EEF6")
    d.rectangle((2, 30 * s, w * s, 52 * s), fill="#E9EEF6")
    for i, c in enumerate(("#F0716B", "#F5C04E", "#5BC777")):
        d.ellipse(((22 + i * 24) * s, 19 * s, (36 + i * 24) * s, 33 * s), fill=c)
    d.text((110 * s, 14 * s), e.get("title", ""), font=font("SemiBold", 19 * s), fill=C["ink"])
    return im

PAINTERS = {"box": paint_box, "card": paint_card, "row": paint_row, "text": paint_text, "arrow": paint_arrow, "window": paint_window}

# dynamic elements are drawn per frame directly onto the world layer
def draw_counter(d, e, val, op):
    s = K; f = font("Bold", e.get("size", 40) * s)
    txt = e.get("label", "") + f"{int(round(val))}"
    d.text((e["x"] * s, e["y"] * s), txt, font=f, fill=hexrgb(e.get("color", C["red"]), int(255 * op)))

def draw_spinner(d, e, t, op):
    s = K; cx, cy, r = e["x"] * s, e["y"] * s, e.get("r", 22) * s
    for i in range(12):
        a = 2 * math.pi * i / 12 + t * 6
        alpha = int(255 * op * (0.15 + 0.85 * ((i / 12 + t * 0.95) % 1)))
        d.line((cx + math.cos(a) * r * 0.55, cy + math.sin(a) * r * 0.55, cx + math.cos(a) * r, cy + math.sin(a) * r),
               fill=hexrgb(C["accent"], alpha), width=int(4 * s))

# ---------------------------------------------------------------- chrome (screen pixels)
class Chrome:
    def __init__(self, series_label):
        self.series = series_label
        self.logo = Image.open(os.path.join(HERE, "..", "assets", "brand", "logo_header.png"))
        self.logo_rev = Image.open(os.path.join(HERE, "..", "assets", "brand", "logo_reversed.png")).convert("RGBA")
        if C.get("logo_mono"):   # light themes: an all-white logo keeps the blue half readable
            white = Image.new("RGBA", self.logo_rev.size, (255, 255, 255, 255)); white.putalpha(self.logo_rev.getchannel("A"))
            self.logo_rev = white
        self.cache = {}
    def base(self, kind, title=None):
        key = (kind, title)
        if key in self.cache: return self.cache[key]
        im = Image.new("RGB", (W, H), C["bg"]); d = ImageDraw.Draw(im)
        d.rectangle((0, 0, W, 92), fill=C["white"]); d.rectangle((0, 92, W, 96), fill=C["accent"])
        lh = 50; lw = int(self.logo.width * lh / self.logo.height)
        lg = self.logo.resize((lw, lh), Image.LANCZOS); im.paste(lg, (82, 21), lg)
        f = font("Medium", 26); d.text((W - 82 - f.getlength(self.series), 30), self.series, font=f, fill=C["ink"])
        if kind == "full":
            if title: d.text((80, 128), title, font=font("Bold", 52), fill=C["navy"])
            panel = PANEL_FULL
        else:
            panel = PANEL_PLAIN
        # panel card with soft shadow
        sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(sh)
        sd.rounded_rectangle((panel[0], panel[1] + 6, panel[2], panel[3] + 6), radius=20, fill=(20, 40, 90, 34))
        sh = sh.filter(ImageFilter.GaussianBlur(12)); im.paste(sh, (0, 0), sh)
        d = ImageDraw.Draw(im)
        d.rounded_rectangle(panel, radius=20, fill=C["panel"], outline=C["line"], width=2)
        self.cache[key] = im
        return im
    def dark(self, title, subtitle, kicker=None, show_logo=True, layout="title"):
        key = ("dark", title, subtitle, kicker, layout)
        if key in self.cache: return self.cache[key]
        im = Image.new("RGB", (W, H)); px = im.load()
        a, b = hexrgb(C["card_dark1"]), hexrgb(C["card_dark2"])
        # radial-ish gradient (computed on a small canvas, then upscaled)
        sm = Image.new("RGB", (192, 108)); sp = sm.load()
        for y in range(108):
            for x in range(192):
                dd = math.hypot((x - 120) / 120, (y - 60) / 80); t = max(0, min(1, 1 - dd * 0.85))
                sp[x, y] = tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))
        im = sm.resize((W, H), Image.BICUBIC); d = ImageDraw.Draw(im)
        if layout == "endscreen":
            # everything inside the top-left area; right and lower areas stay clear for YouTube end-screen elements
            lh = 54; lw = int(self.logo_rev.width * lh / self.logo_rev.height)
            lg = self.logo_rev.resize((lw, lh), Image.LANCZOS); im.paste(lg, (110, 90), lg)
            y = 200
            for ln in wrap(title, font("Bold", 58), 820):
                d.text((110, y), ln, font=font("Bold", 58), fill="#FFFFFF"); y += 70
            y += 12; d.rectangle((110, y, 210, y + 5), fill=C["accent"]); y += 28
            for ln in wrap(subtitle or "", font("Regular", 30), 820):
                d.text((110, y), ln, font=font("Regular", 30), fill=C["on_dark_muted"]); y += 42
            if kicker:
                y += 22; d.text((110, y), "NEXT IN THIS SERIES", font=font("SemiBold", 22), fill=C.get("kicker", C["accent"])); y += 34
                for ln in wrap(kicker, font("SemiBold", 30), 820):
                    d.text((110, y), ln, font=font("SemiBold", 30), fill="#FFFFFF"); y += 40
            y += 26; d.line((110, y, 930, y), fill=C["on_dark_rule"], width=2); y += 28
            for txt, fn, col in AUTHOR_BLOCK:
                d.text((110, y), txt, font=font(*fn), fill=col); y += fn[1] + 14
            self.cache[key] = im
            return im
        if show_logo:
            lh = 64; lw = int(self.logo_rev.width * lh / self.logo_rev.height)
            lg = self.logo_rev.resize((lw, lh), Image.LANCZOS); im.paste(lg, (130, 300), lg)
        y = 420
        if kicker:
            d.text((130, y), kicker, font=font("SemiBold", 28), fill=C.get("kicker", C["accent"])); y += 56
        for ln in wrap(title, font("Bold", 76), 1300):
            d.text((130, y), ln, font=font("Bold", 76), fill="#FFFFFF"); y += 92
        y += 18; d.rectangle((130, y, 250, y + 6), fill=C["accent"]); y += 34
        for ln in wrap(subtitle or "", font("Regular", 36), 1300):
            d.text((130, y), ln, font=font("Regular", 36), fill=C["on_dark_muted"]); y += 50
        self.cache[key] = im
        return im

AUTHOR_BLOCK = [
    ("Flavio Negri \u00b7 Director and Chief Architect, SCAITECHS LTD", ("SemiBold", 30), "#FFFFFF"),
    ("linkedin.com/in/flavionegri", ("Medium", 26), "#13A3E6"),
    ("scaitechs.com \u00b7 info@scaitechs.com \u00b7 +44 (0)20 4577 0568", ("Medium", 26), "#D3E1FA"),
]
PANEL_FULL = (80, 214, 1840, 912)     # x0, y0, x1, y1 on screen
PANEL_PLAIN = (80, 132, 1840, 912)

CHAPTERS = []   # (t0, t1, label, index, count) filled by build(); sections with "chapter": null show no bar
def draw_chapter(im, t):
    """Current chapter strip at the bottom of every frame (below the caption), with a progress row."""
    cur = next((c for c in CHAPTERS if c[0] <= t < c[1]), None)
    if not cur or not cur[2]: return
    t0, t1, label, idx, n = cur
    d = ImageDraw.Draw(im); y0 = H - 44
    d.rectangle((0, y0, W, H), fill=C["navy"])
    f = font("SemiBold", 22); d.text((82, y0 + 10), f"Chapter {idx} of {n}  \u00b7  {label}", font=f, fill="#FFFFFF")
    # progress: one segment per chapter, current one filled proportionally
    sx, sw, gap = W - 82 - 18 * n - 4 * (n - 1), 18, 4
    for k in range(1, n + 1):
        x = sx + (k - 1) * (sw + gap)
        col = C["accent"] if k < idx else C["on_dark_rule"]
        d.rounded_rectangle((x, y0 + 18, x + sw, y0 + 26), radius=3, fill=col)
        if k == idx:
            fr = max(0.0, min(1.0, (t - t0) / max(0.1, t1 - t0)))
            d.rounded_rectangle((x, y0 + 18, x + max(3, sw * fr), y0 + 26), radius=3, fill=C["accent"])

def draw_caption(im, text):
    if not text: return
    d = ImageDraw.Draw(im); f = font("SemiBold", 42)
    tw = f.getlength(text); bw = tw + 64; x0 = (W - bw) / 2; y0 = 940
    d.rounded_rectangle((x0, y0, x0 + bw, y0 + 84), radius=12, fill=C["caption_bg"])
    d.text((x0 + 32, y0 + 17), text, font=f, fill="#FFFFFF")

# ---------------------------------------------------------------- scene runtime
class Track:
    """Piecewise eased value: list of (t_start, t_end, v_from, v_to)."""
    def __init__(self, v0): self.v0, self.segs = v0, []
    def to(self, t, v, dur):
        cur = self.at(t); self.segs.append((t, t + dur, cur, v)); self.segs.sort(key=lambda s: s[0])
    def at(self, t):
        v = self.v0
        for a, b, f, to in self.segs:
            if t < a: break
            v = to if t >= b else f + (to - f) * ease((t - a) / (b - a))
        return v

class Scene:
    def __init__(self, spec, anchors, t0, t1, chrome):
        self.spec, self.A, self.t0, self.t1, self.chrome = spec, anchors, t0, t1, chrome
        self.kind = spec.get("chrome", "full")
        self.els = {e["id"]: dict(e) for e in spec.get("elements", [])}
        self.order = [e["id"] for e in spec.get("elements", [])]
        self.op = {i: Track(self.els[i].get("opacity", 1.0)) for i in self.order}
        self.cnt = {}
        panel = PANEL_FULL if self.kind == "full" else PANEL_PLAIN
        self.pw, self.ph = panel[2] - panel[0], panel[3] - panel[1]
        self.world = spec.get("world", [self.pw, self.ph])
        self.cam = {k: Track(v) for k, v in zip(("cx", "cy", "z"), self.view_full())}
        self.hl = None  # highlight frame tracks
        self.imgs = {}
        for i in self.order:
            e = self.els[i]
            if e["type"] in PAINTERS:
                self.imgs[i] = PAINTERS[e["type"]](e)
        self.groups = {}
        for i in self.order:
            for g in self.els[i].get("groups", []): self.groups.setdefault(g, []).append(i)
        for st in spec.get("steps", []): self.apply(st)
        self._cache_key, self._cache_img = None, None

    def bbox(self, i):
        e = self.els[i]
        if e["type"] == "arrow": return (min(e["x1"], e["x2"]), min(e["y1"], e["y2"]), max(e["x1"], e["x2"]), max(e["y1"], e["y2"]))
        if e["type"] == "text":
            im = self.imgs[i]; return (e["x"], e["y"], e["x"] + im.width / K, e["y"] + im.height / K)
        return (e["x"], e["y"], e["x"] + e["w"], e["y"] + e["h"])

    def view_full(self):
        ww, wh = self.world
        z = min(self.pw / ww, self.ph / wh)
        return (ww / 2, wh / 2, z)

    def view_fit(self, ids, padx=None, pady=40, maxz=1.8, clamp=True):
        bs = [self.bbox(i) for i in ids]
        x0, y0 = min(b[0] for b in bs), min(b[1] for b in bs)
        x1, y1 = max(b[2] for b in bs), max(b[3] for b in bs)
        padx = self.spec.get("fit_pad", 28) if padx is None else padx
        w, h = x1 - x0 + 2 * padx, y1 - y0 + 2 * pady
        z = min(self.pw / w, self.ph / h, maxz)
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        # clamp inside the world
        vw, vh = self.pw / z, self.ph / z; ww, wh = self.world
        # clamp only along an axis where the viewport is smaller than the world;
        # otherwise keep the fitted content centred (nothing can be cropped)
        if clamp and vw < ww: cx = min(max(cx, vw / 2), ww - vw / 2)
        if clamp and vh < wh: cy = min(max(cy, vh / 2), wh - vh / 2)
        return (cx, cy, z)

    def apply(self, st):
        t = self.A(st["at"]); op = st["op"]; dur = st.get("dur", 0.5)
        if op == "fade":
            for i in st["ids"]: self.op[i].to(t, st.get("to", 1.0), dur)
        elif op == "spotlight":
            dim = st.get("dim", 0.48)
            members = self.groups.get(st["group"], []) if "group" in st else []
            on = st["ids"] if "ids" in st else [st["id"]]
            for i in members: self.op[i].to(t, 1.0 if i in on else dim, dur)
            if st.get("frame", True):
                b = [self.bbox(i) for i in on]
                box = (min(x[0] for x in b), min(x[1] for x in b), max(x[2] for x in b), max(x[3] for x in b))
                if self.hl is None:
                    self.hl = [Track(v) for v in box]; self.hlop = Track(0.0)
                for tr, v in zip(self.hl, box): tr.to(t, v, st.get("move", 0.7))
                self.hlop.to(t, 1.0, 0.35)
        elif op == "undim":
            for i in self.groups.get(st["group"], []): self.op[i].to(t, 1.0, dur)
            if self.hl: self.hlop.to(t, 0.0, 0.35)
        elif op == "frame_off":
            if self.hl: self.hlop.to(t, 0.0, 0.35)
        elif op == "camera":
            v = self.view_full() if st.get("fit") == "full" else self.view_fit(st["fit"], padx=st.get("padx"), pady=st.get("pady", 40), maxz=st.get("maxz", 1.8), clamp=st.get("clamp", True))
            if "cy" in st: v = (v[0], st["cy"], v[2])
            for k, val in zip(("cx", "cy", "z"), v): self.cam[k].to(t, val, st.get("dur", 1.4))
        elif op == "counter":
            self.cnt[st["id"]] = (t, st.get("dur", 6.0), st.get("from", 0), st["to"])

    def world_layer(self, t):
        """Composite elements (cached while static) at world resolution."""
        state = tuple(round(self.op[i].at(t), 3) for i in self.order)
        dyn = [i for i in self.order if self.els[i]["type"] in ("counter", "spinner") and self.op[i].at(t) > 0.01]
        key = state
        if key != self._cache_key:
            ww, wh = self.world
            base = Image.new("RGBA", (int(ww * K), int(wh * K)), (0, 0, 0, 0))
            for i in self.order:
                e = self.els[i]; o = self.op[i].at(t)
                if o <= 0.01 or i not in self.imgs: continue
                im = self.imgs[i]
                if o < 0.999:
                    im = im.copy(); a = im.getchannel("A").point(lambda v, o=o: int(v * o)); im.putalpha(a)
                x = e.get("_x", e.get("x", 0)); y = e.get("_y", e.get("y", 0))
                base.alpha_composite(im, (int(x * K), int(y * K)))
            self._cache_key, self._cache_img = key, base
        img = self._cache_img
        if dyn or self.hl:
            img = img.copy(); d = ImageDraw.Draw(img)
            if self.hl and self.hlop.at(t) > 0.01:
                bx = [tr.at(t) for tr in self.hl]; g = 12
                d.rounded_rectangle(((bx[0] - g) * K, (bx[1] - g) * K, (bx[2] + g) * K, (bx[3] + g) * K), radius=22 * K,
                                    outline=hexrgb(C["accent"], int(255 * self.hlop.at(t))), width=int(7 * K))
            for i in dyn:
                e = self.els[i]; o = self.op[i].at(t)
                if e["type"] == "counter":
                    v = e.get("value", 0)
                    if i in self.cnt:
                        a, dur, f, to = self.cnt[i]; v = f + (to - f) * max(0, min(1, (t - a) / dur)) if t >= a else f
                    draw_counter(d, e, v, o)
                else:
                    draw_spinner(d, e, t, o)
        return img

    def base_frame(self):
        if self.kind == "dark":
            s = self.spec
            return self.chrome.dark(s.get("title", ""), s.get("subtitle", ""), s.get("kicker"), layout=s.get("layout", "title"))
        return self.chrome.base(self.kind, self.spec.get("title"))

    def frame(self, t):
        if self.kind == "dark":
            s = self.spec
            return self.chrome.dark(s.get("title", ""), s.get("subtitle", ""), s.get("kicker"), layout=s.get("layout", "title")).copy()
        im = self.chrome.base(self.kind, self.spec.get("title")).copy()
        panel = PANEL_FULL if self.kind == "full" else PANEL_PLAIN
        wl = self.world_layer(t)
        cx, cy, z = self.cam["cx"].at(t), self.cam["cy"].at(t), self.cam["z"].at(t)
        vw, vh = self.pw / z, self.ph / z
        box = ((cx - vw / 2) * K, (cy - vh / 2) * K, (cx + vw / 2) * K, (cy + vh / 2) * K)
        view = wl.transform((self.pw, self.ph), Image.EXTENT, box, Image.BILINEAR if z * 1.0 < K * 0.9 else Image.BICUBIC)
        # soft fade at panel edges so moving content never shows a hard cut
        ww, wh = self.world
        # how far the content extends beyond the current view (0 = everything visible)
        fx = max(0.0, min(1.0, ((cx + vw / 2 < ww) + (cx - vw / 2 > 0)) and (ww - vw) / (0.04 * ww) if ww > vw else 0.0))
        fy = max(0.0, min(1.0, (wh - vh) / (0.04 * wh))) if wh > vh else 0.0
        im.paste(view, (panel[0], panel[1]), _edge_mask(self.pw, self.ph, view, 8 + (EDGE_X - 8) * fx, 6 + (EDGE_Y - 6) * fy))
        return im

_mask_cache = {}
EDGE_X, EDGE_Y = 120, 36   # max soft-fade widths (px) at left/right and top/bottom of the panel
def _edge_mask(w, h, view, ex=EDGE_X, ey=EDGE_Y):
    """Soft fade at the panel edges. Wide (ex) only while content extends beyond the view, so panned boxes
    fade out instead of being sliced; near zero when the whole diagram is in view, so static content
    placed near the panel edge is never dimmed."""
    ex, ey = max(2, int(ex) // 4 * 4), max(2, int(ey) // 4 * 4)
    key = (w, h, ex, ey)
    if key not in _mask_cache:
        import numpy as np
        fx = np.clip(np.minimum(np.arange(w), np.arange(w)[::-1]) / ex, 0, 1)
        fy = np.clip(np.minimum(np.arange(h), np.arange(h)[::-1]) / ey, 0, 1)
        fx = fx * fx * (3 - 2 * fx); fy = fy * fy * (3 - 2 * fy)
        _mask_cache[key] = Image.fromarray((np.outer(fy, fx) * 255).astype("uint8"), "L")
    from PIL import ImageChops
    return ImageChops.multiply(view.getchannel("A"), _mask_cache[key])

# ---------------------------------------------------------------- build timeline
def build(spec_path, timings_path, sections, script_override=None):
    spec = house_style.apply(json.load(open(spec_path, encoding="utf-8")))
    base = os.path.dirname(os.path.abspath(spec_path))
    try:
        ep_cfg = json.load(open(os.path.join(base, "episode.json"), encoding="utf-8"))
    except (OSError, ValueError):
        ep_cfg = {}
    try:
        central = json.load(open(os.path.join(HERE, "..", "tools", "themes.json"), encoding="utf-8"))["episodes"]
    except (OSError, ValueError, KeyError):
        central = {}
    apply_theme(os.environ.get("SCAITECHS_THEME") or spec.get("theme") or ep_cfg.get("theme")
                or central.get(os.path.basename(base)) or "maximo")
    script = script_override or os.path.normpath(os.path.join(base, spec["script"]))
    narr = parse_script(script)
    timings = json.load(open(timings_path, encoding="utf-8"))
    chrome = Chrome(spec.get("series_label", ""))
    t, scenes, caps = 0.0, [], []
    labels = [sec.get("chapter") for sec in spec["sections"]]
    order = [l for i, l in enumerate(labels) if l and l not in labels[:i]]
    CHAPTERS.clear()
    for sec in spec["sections"]:
        if sections and sec["id"] not in sections: continue
        dur = float(timings.get(sec["id"], sec.get("hold", 0)))
        lab = sec.get("chapter")
        CHAPTERS.append((t, t + dur, lab, order.index(lab) + 1 if lab else 0, len(order)))
        text = sec["narration"] if "narration" in sec else narr[sec["id"]]
        A = Anchors(text, t, dur)
        for sc in sec["scenes"]:
            a, b = A(sc.get("start", "start")), A(sc.get("end", "end"))
            scenes.append(Scene(sc, A, a, b, chrome))
        if text.strip(): caps += caption_track(text, t, dur)
        t += dur
    return scenes, caps, t

def compose(scenes, t, xfade=0.6):
    """Frame at time t. Scene changes dip through the next scene's empty chrome
    (no double exposure): content fades out, then the new content fades in."""
    cur = [s for s in scenes if s.t0 <= t < s.t1] or [scenes[-1]]
    sc = cur[0]
    nxt = [s for s in scenes if abs(s.t0 - sc.t1) < 1e-6 and s is not sc]
    # v3 scene plans (21 Dec 2026): a scene that runs on into the next speaker turn is a copy with "join_prev": no dip
    if nxt and nxt[0].spec.get("join_prev"): nxt = []
    if nxt and t > sc.t1 - xfade / 2:
        a = (t - (sc.t1 - xfade / 2)) / (xfade / 2)
        return Image.blend(sc.frame(t), nxt[0].base_frame().convert("RGB"), ease(a))
    prv = [s for s in scenes if abs(s.t1 - sc.t0) < 1e-6 and s is not sc]
    if prv and sc.spec.get("join_prev"): prv = []
    if prv and t < sc.t0 + xfade / 2:
        a = (t - sc.t0) / (xfade / 2)
        return Image.blend(sc.base_frame().convert("RGB"), sc.frame(t), ease(a))
    return sc.frame(t)

def write_srt(caps, path):
    def ts(x):
        ms = int(round(x * 1000)); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); s_, ms = divmod(ms, 1000)
        return f"{h:02d}:{m:02d}:{s_:02d},{ms:03d}"
    with open(path, "w", encoding="utf-8") as f:
        for n, (a, b, c) in enumerate(caps, 1):
            f.write(f"{n}\n{ts(a)} --> {ts(b)}\n{c}\n\n")

def render(scenes, caps, total, out, audio=None, stills=None, still_dir=None, xfade=0.4, t_from=0.0, t_to=None):
    t_to = total if t_to is None else min(t_to, total)
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"]
    if audio: cmd += ["-i", audio, "-af", "apad", "-c:a", "aac", "-b:a", "192k"]
    f0, f1 = int(round(t_from * FPS)), int(round(t_to * FPS))
    cmd += ["-t", f"{(f1 - f0) / FPS:.3f}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-movflags", "+faststart", out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    n = f1; stills = sorted(stills or []); si = 0
    for f in range(f0, f1):
        t = f / FPS
        im = compose(scenes, t)
        cap = next((c for a, b, c in caps if a <= t < b), None)
        draw_caption(im, cap); draw_chapter(im, t)
        p.stdin.write(im.convert("RGB").tobytes())
        while si < len(stills) and t >= stills[si]:
            im.save(os.path.join(still_dir, f"still_{stills[si]:07.2f}.png")); si += 1
        if f % 300 == 0: print(f"frame {f}/{n}", file=sys.stderr, flush=True)
    p.stdin.close(); p.wait()
    if p.returncode: raise SystemExit("ffmpeg failed")

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--spec", required=True); ap.add_argument("--timings", required=True)
    ap.add_argument("--sections", default=""); ap.add_argument("--out", required=True)
    ap.add_argument("--audio"); ap.add_argument("--script")
    ap.add_argument("--stills", default=""); ap.add_argument("--still-dir", default=".")
    ap.add_argument("--only-stills", action="store_true")
    ap.add_argument("--srt", help="also write the caption track as SRT")
    ap.add_argument("--from", dest="t_from", type=float, default=0.0, help="render only from this time (s)")
    ap.add_argument("--to", dest="t_to", type=float, help="render only up to this time (s)")
    ap.add_argument("--total", action="store_true", help="print total duration and exit")
    a = ap.parse_args()
    secs = [s for s in a.sections.split(",") if s]
    scenes, caps, total = build(a.spec, a.timings, secs, a.script)
    if a.srt: write_srt(caps, a.srt)
    if a.total: print(f"{total:.3f}"); sys.exit()
    stills = [float(x) for x in a.stills.split(",") if x]
    if a.only_stills:
        for t in stills:
            im = compose(scenes, t)
            draw_caption(im, next((c for x, y, c in caps if x <= t < y), None)); draw_chapter(im, t)
            im.save(os.path.join(a.still_dir, f"still_{t:07.2f}.png"))
        print(f"total {total:.1f}s"); sys.exit()
    render(scenes, caps, total, a.out, a.audio, stills, a.still_dir, t_from=a.t_from, t_to=a.t_to)
    print(f"done {a.out} ({total:.1f}s)")
