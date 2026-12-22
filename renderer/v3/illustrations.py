"""Procedural, on-brand 'photo' and B-roll plates for the v3 engine.

Each photo/B-roll brief in a scene-cue file is matched by keywords to a drawn plate (no stock, no logos, no people).
A plate = static art drawn once into a surface 12% larger than the frame (room for Ken Burns), plus an optional
animated overlay (blinking LEDs, moving road marks, drifting light) drawn per frame in the same transform.

Real stock later: put a licensed file in assets/broll/<scene id>.jpg|mp4 and list it in assets/manifest.csv;
engine.Plate.load() prefers that file over the drawn plate (hook for Pexels / Pixabay, free key, not used now).
"""
import math, os, random
import cairo
from . import gfx
from .gfx import src, rgb, lingrad, radgrad, rrect_path, iso_block

PW, PH = int(gfx.W * 1.12), int(gfx.H * 1.12)


def _sky(cr, top, mid, bottom, horizon):
    cr.rectangle(0, 0, PW, PH); cr.set_source(lingrad(0, 0, 0, PH, [(0, top), (horizon / PH, mid), (1, bottom)])); cr.fill()


# ---------------------------------------------------------------- road / railway / fork
def road(cr, rnd, variant="road"):
    hz = PH * 0.46
    _sky(cr, "#06122A", "#1F5FBF", "#0B1726", hz)
    cr.set_source(radgrad(PW * 0.5, hz, 10, PW * 0.55, [(0, "#9FD8FF", 0.85), (0.25, "#5B8FE0", 0.35), (1, "#0B1726", 0)]))
    cr.rectangle(0, 0, PW, PH); cr.fill()
    # hills
    for k, (col, amp, base) in enumerate((("#0E2A55", 60, hz - 10), ("#0A1F40", 90, hz + 20))):
        cr.move_to(0, PH); cr.line_to(0, base)
        for x in range(0, PW + 40, 40):
            cr.line_to(x, base - amp * (0.5 + 0.5 * math.sin(x / (230 + k * 90) + k * 2)) * (0.6 + 0.4 * math.sin(x / 97)))
        cr.line_to(PW, PH); cr.close_path(); src(cr, col); cr.fill()
    # ground
    cr.rectangle(0, hz + 40, PW, PH); cr.set_source(lingrad(0, hz, 0, PH, [(0, "#0A1F40"), (1, "#050E1C")])); cr.fill()
    vx = PW * 0.5
    if variant == "fork":
        for side in (-1, 1):
            cr.move_to(vx - 120, PH); cr.curve_to(vx - 60, PH * 0.75, vx + side * 40, PH * 0.62, vx + side * 520, hz + 30)
            cr.line_to(vx + side * 560, hz + 34); cr.curve_to(vx + side * 90, PH * 0.64, vx + 60, PH * 0.75, vx + 120, PH); cr.close_path()
            src(cr, "#1A2C48"); cr.fill()
        cr.move_to(vx - 150, PH); cr.line_to(vx - 40, PH * 0.66); cr.line_to(vx + 40, PH * 0.66); cr.line_to(vx + 150, PH); cr.close_path(); src(cr, "#1A2C48"); cr.fill()
        return
    if variant == "rail":
        for xo in (-1, 1):
            cr.move_to(vx + xo * 4, hz + 40); cr.line_to(vx + xo * 380, PH); src(cr, "#9FB3D6", 0.9); cr.set_line_width(5); cr.stroke()
        for i in range(30):
            u = (i / 30) ** 2.2; y = hz + 40 + (PH - hz - 40) * u; hw = 6 + 420 * u
            cr.rectangle(vx - hw, y, hw * 2, 3 + 14 * u); src(cr, "#2A3B58"); cr.fill()
        return
    cr.move_to(vx - 6, hz + 40); cr.line_to(vx + 6, hz + 40); cr.line_to(vx + 620, PH); cr.line_to(vx - 620, PH); cr.close_path()
    cr.set_source(lingrad(0, hz, 0, PH, [(0, "#2A3B58"), (1, "#18263F")])); cr.fill()


def road_anim(cr, t, variant="road"):
    if variant != "road": return
    hz = PH * 0.46; vx = PW * 0.5
    for i in range(14):
        u = ((i + t * 1.3) / 14) % 1.0; u2 = min(1, u + 0.035)
        y1 = hz + 40 + (PH - hz - 40) * u ** 2.4; y2 = hz + 40 + (PH - hz - 40) * u2 ** 2.4
        w1 = 1 + 14 * u ** 2.4; w2 = 1 + 14 * u2 ** 2.4
        cr.move_to(vx - w1, y1); cr.line_to(vx + w1, y1); cr.line_to(vx + w2, y2); cr.line_to(vx - w2, y2); cr.close_path()
        src(cr, "#F5F7FA", 0.85); cr.fill()


# ---------------------------------------------------------------- data-centre aisle
def aisle(cr, rnd):
    cr.rectangle(0, 0, PW, PH); src(cr, "#040B18"); cr.fill()
    vx, vy = PW / 2, PH * 0.48
    for side in (-1, 1):
        for i in range(16):
            u0, u1 = (i / 16) ** 1.9, ((i + 0.92) / 16) ** 1.9
            x0 = vx + side * (60 + (PW / 2 - 60) * u0); x1 = vx + side * (60 + (PW / 2 - 60) * u1)
            h0 = 60 + PH * 0.85 * u0; h1 = 60 + PH * 0.85 * u1
            cr.move_to(x0, vy - h0 * 0.55); cr.line_to(x1, vy - h1 * 0.55); cr.line_to(x1, vy + h1 * 0.45); cr.line_to(x0, vy + h0 * 0.45); cr.close_path()
            src(cr, gfx.mix("#0E1C33", "#14294A", u0)); cr.fill_preserve(); src(cr, "#25406B", 0.7); cr.set_line_width(1 + 2 * u0); cr.stroke()
    cr.move_to(vx - 60, vy + 27); cr.line_to(vx + 60, vy + 27); cr.line_to(PW * 0.78, PH); cr.line_to(PW * 0.22, PH); cr.close_path()
    cr.set_source(lingrad(0, vy, 0, PH, [(0, "#0B1A30"), (1, "#16335F")])); cr.fill()
    for i in range(9):
        u = (i / 9) ** 2; y = vy + 27 + (PH - vy) * u
        cr.move_to(vx - 60 - (PW * 0.28) * u, y); cr.line_to(vx + 60 + (PW * 0.28) * u, y); src(cr, "#5B8FE0", 0.18); cr.set_line_width(2); cr.stroke()
    cr.set_source(radgrad(vx, vy, 5, 360, [(0, "#9FD8FF", 0.6), (1, "#0B1726", 0)])); cr.rectangle(0, 0, PW, PH); cr.fill()
    cr.rectangle(0, 0, PW, 70); cr.set_source(lingrad(0, 0, 0, 70, [(0, "#000000", 0.6), (1, "#000000", 0)])); cr.fill()


def aisle_leds(seed=3):
    rnd = random.Random(seed); vx, vy = PW / 2, PH * 0.48; leds = []
    for side in (-1, 1):
        for i in range(16):
            u0 = (i / 16) ** 1.9; u1 = ((i + 0.92) / 16) ** 1.9
            for _ in range(int(4 + 30 * u0)):
                u = u0 + (u1 - u0) * rnd.random(); x = vx + side * (60 + (PW / 2 - 60) * u); h = 60 + PH * 0.85 * u
                y = vy - h * 0.5 + h * 0.9 * rnd.random()
                leds.append((x, y, 1 + 3.5 * u, rnd.random() * 6, rnd.choice(["#13A3E6", "#5B8FE0", "#13A3E6", "#1E9A62", "#9FD8FF"])))
    return leds


def leds_anim(cr, t, leds):
    for x, y, r, ph, c in leds:
        b = 0.35 + 0.65 * (0.5 + 0.5 * math.sin(t * 3.1 + ph * 7)) ** 3
        src(cr, c, b); cr.arc(x, y, r, 0, 2 * math.pi); cr.fill()


# ---------------------------------------------------------------- server front panels close-up
def panels(cr, rnd):
    cr.rectangle(0, 0, PW, PH); src(cr, "#050C19"); cr.fill()
    rows = 9
    for r in range(rows):
        y = 40 + r * (PH - 80) / rows; h = (PH - 80) / rows - 14
        rrect_path(cr, 60, y, PW - 120, h, 8); cr.set_source(lingrad(0, y, 0, y + h, [(0, "#1B2C47"), (1, "#0F1B2F")])); cr.fill()
        for k in range(28):
            x = 110 + k * (PW - 300) / 28
            rrect_path(cr, x, y + h * 0.25, (PW - 300) / 28 - 10, h * 0.5, 3); src(cr, "#0A1424"); cr.fill()
    cr.rectangle(0, 0, PW, PH)
    cr.set_source(radgrad(PW * 0.45, PH * 0.5, 100, PW * 0.7, [(0, "#000000", 0), (1, "#000000", 0.75)])); cr.fill()


def panel_leds(seed=5):
    rnd = random.Random(seed); out = []; rows = 9
    for r in range(rows):
        y = 40 + r * (PH - 80) / rows; h = (PH - 80) / rows - 14
        for k in range(28):
            x = 110 + k * (PW - 300) / 28
            for j in range(2):
                out.append((x + 12 + j * 16, y + h * 0.5, 4, rnd.random() * 6, rnd.choice(["#13A3E6", "#13A3E6", "#5B8FE0", "#1E9A62", "#E0A100"])))
    return out


# ---------------------------------------------------------------- printed reports on a desk (top-down)
def reports(cr, rnd):
    cr.rectangle(0, 0, PW, PH); cr.set_source(lingrad(0, 0, PW, PH, [(0, "#1A2D4D"), (1, "#0E1B30")])); cr.fill()
    for i in range(5):
        cr.save(); cx, cy = PW * (0.2 + 0.16 * i), PH * (0.45 + 0.12 * math.sin(i * 1.7)); cr.translate(cx, cy); cr.rotate((rnd.random() - 0.5) * 0.5)
        gfx.shadow(cr, -260, -340, 520, 680, r=6, a=0.6)
        cr.rectangle(-260, -340, 520, 680); src(cr, "#F5F7FA"); cr.fill()
        cr.rectangle(-220, -300, 200, 18); src(cr, "#0B2361", 0.8); cr.fill()
        for k in range(6):
            hh = 40 + rnd.random() * 160; cr.rectangle(-200 + k * 62, -20 - hh, 40, hh); src(cr, "#1F5FBF" if k % 2 else "#5B8FE0"); cr.fill()
        cr.move_to(-210, -10); cr.line_to(200, -10); src(cr, "#8A99AD"); cr.set_line_width(2); cr.stroke()
        for k in range(8):
            cr.rectangle(-210, 30 + k * 32, 300 + rnd.random() * 100, 8); src(cr, "#8A99AD", 0.5); cr.fill()
        cr.restore()
    cr.rectangle(0, 0, PW, PH); cr.set_source(radgrad(PW * 0.5, PH * 0.45, 200, PW * 0.75, [(0, "#000000", 0), (1, "#000000", 0.55)])); cr.fill()


# ---------------------------------------------------------------- operations room (wall of monitors, no people)
def ops(cr, rnd):
    cr.rectangle(0, 0, PW, PH); cr.set_source(lingrad(0, 0, 0, PH, [(0, "#040A16"), (1, "#0A1628")])); cr.fill()
    for r in range(3):
        for c in range(6):
            x = 140 + c * (PW - 280) / 6; y = 90 + r * 230; w = (PW - 280) / 6 - 24; h = 200
            cr.rectangle(x - 6, y - 6, w + 12, h + 12); src(cr, "#1B2638"); cr.fill()
            cr.rectangle(x, y, w, h); cr.set_source(lingrad(x, y, x, y + h, [(0, "#0E3B7A"), (1, "#071E52")])); cr.fill()
            kind = (r * 6 + c) % 3
            src(cr, "#13A3E6", 0.9); cr.set_line_width(3)
            if kind == 0:
                cr.move_to(x + 14, y + h - 30)
                for k in range(12): cr.line_to(x + 14 + k * (w - 28) / 11, y + h - 40 - rnd.random() * (h - 80))
                cr.stroke()
            elif kind == 1:
                for k in range(6):
                    hh = 20 + rnd.random() * (h - 70); cr.rectangle(x + 18 + k * (w - 36) / 6, y + h - 22 - hh, (w - 36) / 6 - 8, hh); cr.fill()
            else:
                cr.arc(x + w / 2, y + h / 2, h * 0.32, -math.pi / 2, -math.pi / 2 + 2 * math.pi * rnd.random()); cr.set_line_width(10); cr.stroke()
    # desks silhouette
    for k in range(3):
        y = PH * (0.82 + k * 0.06); cr.rectangle(0, y, PW, 18 + k * 8); src(cr, "#02060E", 0.95); cr.fill()
    cr.rectangle(0, 0, PW, PH); cr.set_source(radgrad(PW / 2, PH * 0.35, 100, PW * 0.7, [(0, "#000000", 0), (1, "#000000", 0.6)])); cr.fill()


def ops_anim(cr, t):
    x = (t * 220) % (PW + 400) - 200
    cr.rectangle(x, 0, 160, PH * 0.8); cr.set_source(lingrad(x, 0, x + 160, 0, [(0, "#9FD8FF", 0), (0.5, "#9FD8FF", 0.07), (1, "#9FD8FF", 0)])); cr.fill()


# ---------------------------------------------------------------- aerial campus at dusk (isometric)
def aerial(cr, rnd):
    cr.rectangle(0, 0, PW, PH); cr.set_source(lingrad(0, 0, 0, PH, [(0, "#162D5A"), (0.5, "#0E2244"), (1, "#081428")])); cr.fill()
    ox, oy, k = PW * 0.47, PH * 0.22, 1.0
    for i in range(-6, 7):
        cr.move_to(*gfx.iso_pt(ox, oy, i * 120, -720, 0)); cr.line_to(*gfx.iso_pt(ox, oy, i * 120, 900, 0))
        cr.move_to(*gfx.iso_pt(ox, oy, -720, i * 120, 0)); cr.line_to(*gfx.iso_pt(ox, oy, 900, i * 120, 0))
    src(cr, "#5B8FE0", 0.12); cr.set_line_width(1.5); cr.stroke()
    blocks = [(0, 0, 340, 200, 70), (0, 260, 340, 200, 70), (420, 0, 200, 460, 90), (-260, 120, 180, 300, 50), (0, 520, 620, 130, 40), (-260, 520, 180, 200, 30)]
    for x, y, w, d, h in sorted(blocks, key=lambda b: b[0] + b[1]):
        iso_block(cr, ox, oy, x, y, w, d, h, "#C9D6EA", "#5B6F92", "#3C4F72", edge="#0B1726")
        for j in range(int(w / 60)):
            iso_block(cr, ox, oy, x + 20 + j * 60, y + 30, 36, 36, h + 18, "#8A99AD", "#4A5C7C", "#34445F")


def aerial_lights(seed=9):
    rnd = random.Random(seed)
    return [(PW * rnd.random(), PH * (0.35 + 0.6 * rnd.random()), 2 + rnd.random() * 2, rnd.random() * 6, rnd.choice(["#E0A100", "#9FD8FF", "#13A3E6"])) for _ in range(120)]


# ---------------------------------------------------------------- busy office (isometric desks with screens, no people)
def office(cr, rnd):
    cr.rectangle(0, 0, PW, PH); cr.set_source(lingrad(0, 0, 0, PH, [(0, "#E9EFF8"), (1, "#C9D6EA")])); cr.fill()
    ox, oy = PW * 0.5, PH * 0.05
    for r in range(5):
        for c in range(4):
            x, y = c * 210 - 120, r * 190 - 60
            iso_block(cr, ox, oy, x, y, 160, 80, 40, "#FFFFFF", "#B8C4D8", "#9AA8C0")
            iso_block(cr, ox, oy, x + 30, y + 10, 90, 8, 95, "#1B2638", "#1B2638", "#0B1726")
            p = [gfx.iso_pt(ox, oy, x + 34, y + 10, 50), gfx.iso_pt(ox, oy, x + 116, y + 10, 50), gfx.iso_pt(ox, oy, x + 116, y + 10, 130), gfx.iso_pt(ox, oy, x + 34, y + 10, 130)]
            cr.move_to(*p[0]); [cr.line_to(*q) for q in p[1:]]; cr.close_path(); src(cr, "#5B8FE0" if (r + c) % 2 else "#13A3E6", 0.85); cr.fill()
    cr.rectangle(0, 0, PW, PH); cr.set_source(radgrad(PW / 2, PH / 2, 300, PW * 0.7, [(0, "#0B1726", 0), (1, "#0B1726", 0.45)])); cr.fill()


# ---------------------------------------------------------------- calculator over printed tables (top-down)
def calc(cr, rnd):
    cr.rectangle(0, 0, PW, PH); src(cr, "#F1F4FA"); cr.fill()
    for i in range(0, PW, 64): cr.move_to(i, 0); cr.line_to(i, PH)
    for j in range(0, PH, 44): cr.move_to(0, j); cr.line_to(PW, j)
    src(cr, "#8A99AD", 0.35); cr.set_line_width(1.5); cr.stroke()
    for j in range(2, PH // 44 - 1):
        for i in range(1, PW // 64 - 1, 2):
            if rnd.random() < 0.55: cr.rectangle(i * 64 + 10, j * 44 + 16, 30 + rnd.random() * 60, 10); src(cr, "#3A4A68", 0.35); cr.fill()
    cr.save(); cr.translate(PW * 0.62, PH * 0.5); cr.rotate(-0.18)
    gfx.shadow(cr, -200, -300, 400, 600, r=36, a=0.8, spread=30, dy=24)
    rrect_path(cr, -200, -300, 400, 600, 36); cr.set_source(lingrad(0, -300, 0, 300, [(0, "#24375A"), (1, "#14243F")])); cr.fill()
    rrect_path(cr, -160, -260, 320, 120, 12); src(cr, "#9FD8FF", 0.9); cr.fill()
    for r in range(4):
        for c in range(4):
            rrect_path(cr, -160 + c * 82, -110 + r * 92, 70, 76, 14); src(cr, "#E0A100" if c == 3 else "#3C557F"); cr.fill()
    cr.restore()
    cr.save(); cr.translate(PW * 0.3, PH * 0.62); cr.rotate(0.55)
    cr.rectangle(-360, -14, 640, 28); src(cr, "#E0A100"); cr.fill(); cr.move_to(280, -14); cr.line_to(340, 0); cr.line_to(280, 14); cr.close_path(); src(cr, "#E8D2A6"); cr.fill()
    cr.restore()


# ---------------------------------------------------------------- magnifier over a code printout
def magnifier(cr, rnd):
    cr.rectangle(0, 0, PW, PH); src(cr, "#E9EFF8"); cr.fill()
    lines = []
    for j in range(26):
        x = 160 + rnd.choice([0, 0, 40, 80]); y = 70 + j * 44; segs = []
        for _ in range(rnd.randint(7, 14)):
            w = rnd.randint(40, 200); segs.append((x, w, rnd.choice(["#1F5FBF", "#3A4A68", "#C62828", "#1E9A62", "#3A4A68"]))); x += w + 18
        lines.append((y, segs))
    for y, segs in lines:
        for x, w, c in segs: rrect_path(cr, x, y, w, 14, 7); src(cr, c, 0.45); cr.fill()
    cx, cy, R = PW * 0.58, PH * 0.48, 270
    cr.save(); cr.arc(cx, cy, R, 0, 2 * math.pi); cr.clip()
    cr.rectangle(0, 0, PW, PH); src(cr, "#F5F7FA"); cr.fill()
    cr.translate(cx, cy); cr.scale(1.8, 1.8); cr.translate(-cx, -cy)
    for y, segs in lines:
        for x, w, c in segs: rrect_path(cr, x, y, w, 14, 7); src(cr, c, 0.8); cr.fill()
    cr.restore()
    cr.arc(cx, cy, R, 0, 2 * math.pi); src(cr, "#0B2361"); cr.set_line_width(30); cr.stroke()
    cr.move_to(cx + R * 0.74, cy + R * 0.74); cr.line_to(cx + R * 1.5, cy + R * 1.5); cr.set_line_width(60); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
    cr.rectangle(0, 0, PW, PH); cr.set_source(radgrad(cx, cy, 300, PW * 0.8, [(0, "#0B1726", 0), (1, "#0B1726", 0.5)])); cr.fill()


# ---------------------------------------------------------------- fallback: network constellation
def network(cr, rnd):
    cr.rectangle(0, 0, PW, PH); cr.set_source(radgrad(PW * 0.6, PH * 0.4, 50, PW * 0.8, [(0, "#14336A"), (1, "#060F20")])); cr.fill()
    pts = [(rnd.random() * PW, rnd.random() * PH) for _ in range(90)]
    for i, p in enumerate(pts):
        for q in pts[i + 1:]:
            d = math.dist(p, q)
            if d < 220: cr.move_to(*p); cr.line_to(*q); src(cr, "#5B8FE0", 0.35 * (1 - d / 220)); cr.set_line_width(1.5); cr.stroke()
    for p in pts: cr.arc(*p, 3 + rnd.random() * 3, 0, 2 * math.pi); src(cr, "#13A3E6", 0.9); cr.fill()


KINDS = [
    (("fork", "crossroad"), "fork"), (("railway", "tracks", "rail"), "rail"), (("road",), "road"),
    (("aisle", "corridor", "racks", "rack "), "aisle"), (("front panel", "close-up of server", "server lights", "storage array", "storage arrays"), "panels"),
    (("report", "printed"), "reports"), (("operations room", "control room", "monitors"), "ops"),
    (("aerial", "campus"), "aerial"), (("office",), "office"), (("calculator",), "calc"), (("magnif",), "magnifier"),
]
DRAW = {"road": lambda cr, r: road(cr, r, "road"), "rail": lambda cr, r: road(cr, r, "rail"), "fork": lambda cr, r: road(cr, r, "fork"),
        "aisle": aisle, "panels": panels, "reports": reports, "ops": ops, "aerial": aerial, "office": office, "calc": calc,
        "magnifier": magnifier, "network": network}


def kind_for(brief):
    s = (brief or "").lower()
    for keys, k in KINDS:
        if any(x in s for x in keys):
            return k
    return "network"


class Plate:
    """A drawn plate with Ken Burns. move: (z0, z1, dx, dy) zoom from z0 to z1 and pan by (dx,dy) px over the shot."""
    _cache = {}

    def __init__(self, brief, seed=1, scene_id=None):
        self.kind = kind_for(brief)
        real = [os.path.join(os.path.dirname(__file__), "..", "..", "assets", "broll", f"{scene_id}.{e}") for e in ("jpg", "png")] if scene_id else []
        real = next((p for p in real if os.path.exists(p)), None)
        if real:   # licensed still listed in assets/manifest.csv replaces the drawn plate
            from PIL import Image
            from .kit import pil_to_surface
            im = Image.open(real).convert("RGB"); r = max(PW / im.width, PH / im.height)
            im = im.resize((int(im.width * r) + 1, int(im.height * r) + 1)); l, t = (im.width - PW) // 2, (im.height - PH) // 2
            self.surf = pil_to_surface(im.crop((l, t, l + PW, t + PH))); self.leds = None; self.kind = "file"
            return
        key = (self.kind, seed % 3)
        if key not in Plate._cache:
            surf = cairo.ImageSurface(cairo.FORMAT_RGB24, PW, PH); cr = cairo.Context(surf)
            DRAW[self.kind](cr, random.Random(seed % 3 + 11))
            surf.flush(); Plate._cache[key] = surf
        self.surf = Plate._cache[key]
        self.leds = aisle_leds() if self.kind == "aisle" else panel_leds() if self.kind == "panels" else aerial_lights() if self.kind == "aerial" else None

    def paint(self, cr, t, u, move=(1.0, 1.06, 0, 0), a=1.0):
        """Paint at frame coordinates; u = 0..1 progress through the shot."""
        z0, z1, dx, dy = move
        z = gfx.lerp(z0, z1, u)
        cr.save()
        cr.translate(gfx.W / 2 + dx * (u - 0.5), gfx.H / 2 + dy * (u - 0.5)); cr.scale(z, z)
        cr.translate(-PW / 2, -PH / 2)
        cr.set_source_surface(self.surf, 0, 0); cr.get_source().set_filter(cairo.FILTER_BILINEAR)
        cr.paint_with_alpha(a)
        if self.kind in ("road",): road_anim(cr, t)
        elif self.leds: leds_anim(cr, t, self.leds)
        elif self.kind == "ops": ops_anim(cr, t)
        cr.restore()
