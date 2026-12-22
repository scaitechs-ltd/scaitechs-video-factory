"""Cairo drawing kit for the v3 engine (Visual Standard v3, 21 Dec 2026).

Everything is drawn in a 1920x1080 design space; the engine scales the context for 720p output.
Immediate mode: every frame is drawn from scratch as a function of time, so any property can animate.
Heavy static art (illustrations) is drawn once into an ImageSurface and painted with a transform.
No logos of other companies, no faces: icons are generic line drawings.
"""
import math
import cairo

W, H = 1920, 1080

# ---------------------------------------------------------------- palette (MAS92 / Maximo blue house theme)
PALETTES = {
    "maximo": {
        "night": "#0B1726", "night2": "#10233D", "deep": "#071E52", "blue": "#1F5FBF", "blue_l": "#5B8FE0",
        "cyan": "#13A3E6", "paper": "#F5F7FA", "paper2": "#E9EFF8", "ink": "#0B2361", "body": "#3A4A68",
        "slate": "#8A99AD", "line": "#DCE4F0", "red": "#C62828", "amber": "#E0A100", "green": "#1E9A62",
        "white": "#FFFFFF", "mute_d": "#9FB3D6",
    },
    "mri": {"night": "#06170F", "night2": "#0C2A1C", "deep": "#052A1A", "blue": "#1E8A57", "blue_l": "#5FD89E",
            "cyan": "#2DB87A", "paper": "#F3F8F5", "paper2": "#E2F0E8", "ink": "#0B3B27", "body": "#2F4A3C",
            "slate": "#8AA597", "line": "#D3E7DB", "red": "#C62828", "amber": "#E0A100", "green": "#1E9A62",
            "white": "#FFFFFF", "mute_d": "#A8D5BD"},
}
P = dict(PALETTES["maximo"])


def set_palette(name, accent_shift=None):
    P.clear(); P.update(PALETTES.get(name, PALETTES["maximo"]))
    if accent_shift:
        P.update(accent_shift)


def rgb(c, a=1.0):
    if isinstance(c, tuple):
        return c if len(c) == 4 else (*c, a)
    c = P.get(c, c).lstrip("#")
    return (int(c[0:2], 16) / 255, int(c[2:4], 16) / 255, int(c[4:6], 16) / 255, a)


def mix(c1, c2, t):
    a, b = rgb(c1), rgb(c2)
    return tuple(a[i] + (b[i] - a[i]) * t for i in range(4))


def src(cr, c, a=1.0):
    r, g, b, aa = rgb(c)
    cr.set_source_rgba(r, g, b, aa * a)


# ---------------------------------------------------------------- easing
def clamp(x, a=0.0, b=1.0):
    return a if x < a else b if x > b else x


def lin(t, t0, d):
    return clamp((t - t0) / d) if d > 0 else (1.0 if t >= t0 else 0.0)


def ease(x):
    x = clamp(x)
    return 4 * x * x * x if x < 0.5 else 1 - (-2 * x + 2) ** 3 / 2


def out_cubic(x):
    x = clamp(x); return 1 - (1 - x) ** 3


def out_back(x, s=1.70158):
    x = clamp(x); x -= 1
    return x * x * ((s + 1) * x + s) + 1


def out_expo(x):
    x = clamp(x); return 1.0 if x >= 1 else 1 - 2 ** (-10 * x)


def ein(t, t0, d=0.5, fn=out_cubic):
    return fn(lin(t, t0, d))


def lerp(a, b, x):
    return a + (b - a) * x


# ---------------------------------------------------------------- text
B = cairo.FONT_WEIGHT_BOLD
FONTS = {
    "hero": ("Inter Display ExtraBold", 0), "display": ("Inter Display", B), "title": ("Inter Display SemiBold", 0),
    "bold": ("Inter", B), "semi": ("Inter SemiBold", 0), "medium": ("Inter Medium", 0), "regular": ("Inter", 0),
    "light": ("Inter Display Light", 0), "mono": ("DejaVu Sans Mono", 0), "monob": ("DejaVu Sans Mono", B),
}


def font(cr, kind, size):
    fam, wt = FONTS.get(kind, (kind, 0))
    cr.select_font_face(fam, cairo.FONT_SLANT_NORMAL, wt or cairo.FONT_WEIGHT_NORMAL)
    cr.set_font_size(size)


def tw(cr, s, kind=None, size=None):
    if kind: font(cr, kind, size)
    return cr.text_extents(s).x_advance


def text(cr, x, y, s, kind="regular", size=32, color="ink", a=1.0, align="left", track=0.0):
    """Baseline-anchored text. align left|center|right. Returns advance width."""
    font(cr, kind, size)
    w = cr.text_extents(s).x_advance + track * max(0, len(s) - 1)
    if align == "center": x -= w / 2
    elif align == "right": x -= w
    src(cr, color, a)
    if track:
        cx = x
        for ch in s:
            cr.move_to(cx, y); cr.show_text(ch); cx += cr.text_extents(ch).x_advance + track
    else:
        cr.move_to(x, y); cr.show_text(s)
    cr.new_path()   # show_text leaves a current point; a later arc() would otherwise draw a stray line from it
    return w


def wrap(cr, s, kind, size, maxw):
    font(cr, kind, size)
    out = []
    for para in str(s).split("\n"):
        cur = ""
        for w in para.split():
            t = (cur + " " + w).strip()
            if cr.text_extents(t).x_advance <= maxw or not cur:
                cur = t
            else:
                out.append(cur); cur = w
        if cur: out.append(cur)
    return out


def para(cr, x, y, s, kind, size, color, maxw, lh=1.25, a=1.0, align="left", maxlines=None):
    lines = wrap(cr, s, kind, size, maxw)
    if maxlines: lines = lines[:maxlines]
    for i, ln in enumerate(lines):
        text(cr, x, y + i * size * lh, ln, kind, size, color, a, align)
    return len(lines) * size * lh


def fit_size(cr, s, kind, size, maxw, minsize=18):
    while size > minsize and tw(cr, s, kind, size) > maxw:
        size -= 2
    return size


# ---------------------------------------------------------------- shapes
def rrect_path(cr, x, y, w, h, r):
    r = max(0, min(r, w / 2, h / 2))
    cr.new_sub_path()
    cr.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    cr.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    cr.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    cr.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
    cr.close_path()


def chamfer_path(cr, x, y, w, h, c):
    cr.move_to(x + c, y); cr.line_to(x + w, y); cr.line_to(x + w, y + h - c)
    cr.line_to(x + w - c, y + h); cr.line_to(x, y + h); cr.line_to(x, y + c); cr.close_path()


def shape_path(cr, shape, x, y, w, h, r=18):
    if shape == "pill": rrect_path(cr, x, y, w, h, h / 2)
    elif shape == "chamfer": chamfer_path(cr, x, y, w, h, min(28, h / 3))
    elif shape == "square": rrect_path(cr, x, y, w, h, 4)
    else: rrect_path(cr, x, y, w, h, r)


def box(cr, x, y, w, h, fill=None, stroke=None, lw=2, r=18, a=1.0, shape="round"):
    shape_path(cr, shape, x, y, w, h, r)
    if fill is not None:
        src(cr, fill, a)
        if stroke is not None: cr.fill_preserve()
        else: cr.fill()
    if stroke is not None:
        src(cr, stroke, a); cr.set_line_width(lw); cr.stroke()


def shadow(cr, x, y, w, h, r=18, a=0.35, spread=18, dy=10, shape="round"):
    """Cheap soft shadow: stacked translucent rounded rects."""
    n = 6
    for i in range(n, 0, -1):
        k = i / n
        shape_path(cr, shape, x - spread * k * 0.5, y - spread * k * 0.5 + dy, w + spread * k, h + spread * k, r + spread * k)
        cr.set_source_rgba(0.01, 0.04, 0.12, a / n * (1.2 - k))
        cr.fill()


def lingrad(x0, y0, x1, y1, stops):
    g = cairo.LinearGradient(x0, y0, x1, y1)
    for off, c, *al in stops:
        r, gg, b, aa = rgb(c); g.add_color_stop_rgba(off, r, gg, b, aa * (al[0] if al else 1))
    return g


def radgrad(cx, cy, r0, r1, stops):
    g = cairo.RadialGradient(cx, cy, r0, cx, cy, r1)
    for off, c, *al in stops:
        r, gg, b, aa = rgb(c); g.add_color_stop_rgba(off, r, gg, b, aa * (al[0] if al else 1))
    return g


def arrow(cr, x1, y1, x2, y2, color="blue", lw=5, a=1.0, prog=1.0, head=20, dash=None, curve=0.0):
    """Arrow drawn progressively (prog 0..1). curve>0 bends it (quadratic)."""
    if prog <= 0.001: return
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    nx, ny = -(y2 - y1), (x2 - x1)
    L = math.hypot(nx, ny) or 1
    cx, cy = mx + nx / L * curve, my + ny / L * curve
    pts = []
    N = 40
    for i in range(int(N * prog) + 1):
        u = i / N
        pts.append(((1 - u) ** 2 * x1 + 2 * (1 - u) * u * cx + u * u * x2, (1 - u) ** 2 * y1 + 2 * (1 - u) * u * cy + u * u * y2))
    u = prog
    pts.append(((1 - u) ** 2 * x1 + 2 * (1 - u) * u * cx + u * u * x2, (1 - u) ** 2 * y1 + 2 * (1 - u) * u * cy + u * u * y2))
    src(cr, color, a); cr.set_line_width(lw); cr.set_line_cap(cairo.LINE_CAP_ROUND)
    if dash: cr.set_dash(dash)
    ex, ey = pts[-1]; px, py = pts[-2] if len(pts) > 1 else (x1, y1)
    ang = math.atan2(ey - py, ex - px)
    cr.move_to(*pts[0])
    for p in pts[1:-1]: cr.line_to(*p)
    cr.line_to(ex - math.cos(ang) * head * 0.6, ey - math.sin(ang) * head * 0.6)
    cr.stroke(); cr.set_dash([])
    if head:
        cr.move_to(ex, ey)
        cr.line_to(ex - head * math.cos(ang - 0.42), ey - head * math.sin(ang - 0.42))
        cr.line_to(ex - head * math.cos(ang + 0.42), ey - head * math.sin(ang + 0.42))
        cr.close_path(); cr.fill()


def check_mark(cr, cx, cy, s, color="green", a=1.0, prog=1.0, lw=None):
    pts = [(cx - s * 0.45, cy), (cx - s * 0.12, cy + s * 0.33), (cx + s * 0.5, cy - s * 0.38)]
    src(cr, color, a); cr.set_line_width(lw or s * 0.16); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.set_line_join(cairo.LINE_JOIN_ROUND)
    seg1 = math.dist(pts[0], pts[1]); seg2 = math.dist(pts[1], pts[2]); L = (seg1 + seg2) * prog
    cr.move_to(*pts[0])
    if L <= seg1:
        u = L / seg1; cr.line_to(lerp(pts[0][0], pts[1][0], u), lerp(pts[0][1], pts[1][1], u))
    else:
        cr.line_to(*pts[1]); u = (L - seg1) / seg2; cr.line_to(lerp(pts[1][0], pts[2][0], u), lerp(pts[1][1], pts[2][1], u))
    cr.stroke()


def cross_mark(cr, cx, cy, s, color="red", a=1.0, prog=1.0, lw=None):
    src(cr, color, a); cr.set_line_width(lw or s * 0.16); cr.set_line_cap(cairo.LINE_CAP_ROUND)
    p1 = clamp(prog * 2); p2 = clamp(prog * 2 - 1)
    cr.move_to(cx - s / 2, cy - s / 2); cr.line_to(cx - s / 2 + s * p1, cy - s / 2 + s * p1); cr.stroke()
    if p2 > 0:
        cr.move_to(cx + s / 2, cy - s / 2); cr.line_to(cx + s / 2 - s * p2, cy - s / 2 + s * p2); cr.stroke()


def ring(cr, cx, cy, r, prog, color="cyan", lw=10, a=1.0, bg="white", bga=0.15):
    cr.set_line_width(lw); cr.set_line_cap(cairo.LINE_CAP_ROUND)
    cr.new_path(); src(cr, bg, a * bga); cr.arc(cx, cy, r, 0, 2 * math.pi); cr.stroke()
    if prog > 0:
        cr.new_path(); src(cr, color, a); cr.arc(cx, cy, r, -math.pi / 2, -math.pi / 2 + 2 * math.pi * clamp(prog)); cr.stroke()


# ---------------------------------------------------------------- icons (generic line icons, Lucide-like, 2px at 24 -> scaled)
def icon(cr, name, cx, cy, s, color="white", a=1.0, lw=None, t=0.0):
    """Generic line icons drawn in a 24-unit box centred at (cx,cy), size s px."""
    cr.save(); cr.translate(cx - s / 2, cy - s / 2); k = s / 24.0; cr.scale(k, k)
    src(cr, color, a); cr.set_line_width(lw / k if lw else 2.0); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.set_line_join(cairo.LINE_JOIN_ROUND)
    f = ICONS.get(name)
    if f: f(cr, t)
    cr.restore()


def _stroke(cr): cr.stroke()


def _database(cr, t):
    cr.save(); cr.translate(12, 5); cr.scale(1, 0.33); cr.arc(0, 0, 8, 0, 2 * math.pi); cr.restore(); cr.stroke()
    for yy in (12, 19):
        cr.save(); cr.translate(12, yy); cr.scale(1, 0.33); cr.arc(0, 0, 8, 0, math.pi); cr.restore(); cr.stroke()
    cr.move_to(4, 5); cr.line_to(4, 19); cr.move_to(20, 5); cr.line_to(20, 19); cr.stroke()


def _server(cr, t):
    for y0 in (3, 13):
        rrect_path(cr, 3, y0, 18, 8, 2); cr.stroke()
        cr.arc(7, y0 + 4, 0.9, 0, 2 * math.pi); cr.fill()
        cr.move_to(11, y0 + 4); cr.line_to(17, y0 + 4); cr.stroke()


def _cloud(cr, t):
    cr.move_to(7, 19); cr.curve_to(2.5, 19, 2, 12.5, 6.5, 12)
    cr.curve_to(7, 6, 15.5, 4.5, 17, 10.5); cr.curve_to(22, 10.5, 23, 19, 17.5, 19); cr.close_path(); cr.stroke()


def _cluster(cr, t):   # generic hexagon cluster (container platform), no vendor mark
    for (x, y) in ((12, 7), (7, 15.5), (17, 15.5)):
        cr.save(); cr.translate(x, y)
        for i in range(7):
            a = math.pi / 6 + i * math.pi / 3
            (cr.move_to if i == 0 else cr.line_to)(4.2 * math.cos(a), 4.2 * math.sin(a))
        cr.restore(); cr.stroke()


def _gear(cr, t):
    cr.save(); cr.translate(12, 12); cr.rotate(t)
    for i in range(8):
        a = i * math.pi / 4
        cr.move_to(7 * math.cos(a), 7 * math.sin(a)); cr.line_to(9.5 * math.cos(a), 9.5 * math.sin(a))
    cr.stroke(); cr.arc(0, 0, 6.5, 0, 2 * math.pi); cr.stroke(); cr.arc(0, 0, 2.5, 0, 2 * math.pi); cr.stroke(); cr.restore()


def _doc(cr, t):
    cr.move_to(6, 2); cr.line_to(14, 2); cr.line_to(19, 7); cr.line_to(19, 22); cr.line_to(6, 22); cr.close_path(); cr.stroke()
    cr.move_to(14, 2); cr.line_to(14, 7); cr.line_to(19, 7); cr.stroke()
    for y in (12, 15, 18): cr.move_to(9, y); cr.line_to(16, y)
    cr.stroke()


def _chart(cr, t):
    cr.move_to(3, 3); cr.line_to(3, 21); cr.line_to(21, 21); cr.stroke()
    for x, h in ((7, 6), (12, 11), (17, 15)):
        cr.move_to(x, 18); cr.line_to(x, 18 - h); cr.stroke()


def _shield(cr, t):
    cr.move_to(12, 2); cr.line_to(20, 5); cr.line_to(20, 11); cr.curve_to(20, 16, 16.5, 20, 12, 22)
    cr.curve_to(7.5, 20, 4, 16, 4, 11); cr.line_to(4, 5); cr.close_path(); cr.stroke()


def _lock(cr, t):
    rrect_path(cr, 4, 11, 16, 11, 2); cr.stroke(); cr.arc(12, 11, 5, math.pi, 2 * math.pi); cr.stroke()
    cr.move_to(7, 11); cr.line_to(7, 11); cr.move_to(12, 15); cr.line_to(12, 18); cr.stroke()


def _search(cr, t):
    cr.arc(10.5, 10.5, 7, 0, 2 * math.pi); cr.stroke(); cr.move_to(15.5, 15.5); cr.line_to(21, 21); cr.stroke()


def _warn(cr, t):
    cr.move_to(12, 3); cr.line_to(22, 20); cr.line_to(2, 20); cr.close_path(); cr.stroke()
    cr.move_to(12, 9); cr.line_to(12, 14); cr.stroke(); cr.arc(12, 17, 0.9, 0, 2 * math.pi); cr.fill()


def _terminal(cr, t):
    rrect_path(cr, 2, 4, 20, 16, 2); cr.stroke(); cr.move_to(6, 9); cr.line_to(9, 12); cr.line_to(6, 15); cr.stroke()
    cr.move_to(11, 15); cr.line_to(16, 15); cr.stroke()


def _wrench(cr, t):
    cr.move_to(14.7, 6.3); cr.arc_negative(17.5, 6.5, 3.6, math.pi * 0.95, math.pi * 0.55)
    cr.move_to(14.7, 6.3); cr.line_to(4, 17); cr.line_to(7, 20); cr.line_to(17.7, 9.3); cr.stroke()


def _folder(cr, t):
    cr.move_to(2, 6); cr.line_to(9, 6); cr.line_to(11, 8.5); cr.line_to(22, 8.5); cr.line_to(22, 20); cr.line_to(2, 20); cr.close_path(); cr.stroke()


def _users(cr, t):
    cr.arc(9, 8, 4, 0, 2 * math.pi); cr.stroke(); cr.arc(9, 22, 7.5, math.pi, 2 * math.pi); cr.stroke()
    cr.arc(17, 9, 3, -1.2, 1.8); cr.stroke(); cr.arc(18, 21, 5, math.pi * 1.25, 2 * math.pi); cr.stroke()


def _route(cr, t):
    cr.arc(5, 19, 2.5, 0, 2 * math.pi); cr.stroke(); cr.arc(19, 5, 2.5, 0, 2 * math.pi); cr.stroke()
    cr.move_to(7.5, 19); cr.line_to(15, 19); cr.curve_to(19, 19, 19, 12, 15, 12); cr.line_to(9, 12)
    cr.curve_to(5, 12, 5, 5, 9, 5); cr.line_to(16.5, 5); cr.stroke()


def _clock(cr, t):
    cr.arc(12, 12, 9.5, 0, 2 * math.pi); cr.stroke(); cr.move_to(12, 12); cr.line_to(12, 7); cr.move_to(12, 12); cr.line_to(15.5, 14); cr.stroke()


def _layers(cr, t):
    for dy in (0, 5, 10):
        cr.move_to(12, 3 + dy); cr.line_to(21, 7.5 + dy); cr.line_to(12, 12 + dy); cr.line_to(3, 7.5 + dy); cr.close_path(); cr.stroke()


def _calc(cr, t):
    rrect_path(cr, 5, 2, 14, 20, 2); cr.stroke(); rrect_path(cr, 8, 5, 8, 4, 1); cr.stroke()
    for x in (9, 12, 15):
        for y in (13, 17): cr.arc(x, y, 0.9, 0, 2 * math.pi); cr.fill()


def _flag(cr, t):
    cr.move_to(5, 22); cr.line_to(5, 3); cr.curve_to(10, 1, 13, 6, 19, 4); cr.line_to(19, 14); cr.curve_to(13, 16, 10, 11, 5, 13); cr.stroke()


def _pin(cr, t):
    cr.move_to(12, 22); cr.curve_to(5, 14, 5, 10, 5, 9); cr.arc(12, 9, 7, math.pi, 2 * math.pi); cr.curve_to(19, 10, 19, 14, 12, 22); cr.stroke()
    cr.arc(12, 9, 2.5, 0, 2 * math.pi); cr.stroke()


def _globe(cr, t):
    cr.arc(12, 12, 9.5, 0, 2 * math.pi); cr.stroke(); cr.move_to(2.5, 12); cr.line_to(21.5, 12); cr.stroke()
    cr.save(); cr.translate(12, 12); cr.scale(0.45, 1); cr.arc(0, 0, 9.5, 0, 2 * math.pi); cr.restore(); cr.stroke()


ICONS = {"database": _database, "server": _server, "cloud": _cloud, "cluster": _cluster, "gear": _gear, "doc": _doc,
         "chart": _chart, "shield": _shield, "lock": _lock, "search": _search, "warn": _warn, "terminal": _terminal,
         "wrench": _wrench, "folder": _folder, "users": _users, "route": _route, "clock": _clock, "layers": _layers,
         "calc": _calc, "flag": _flag, "pin": _pin, "globe": _globe}


def icon_for(label):
    s = (label or "").lower()
    for keys, name in ((("db2", "oracle", "sql", "database", "data"), "database"), (("openshift", "cluster", "pod", "operator"), "cluster"),
                       (("cloud", "azure", "aws"), "cloud"), (("report", "birt", "cognos"), "doc"), (("backup", "high availability", "ha"), "shield"),
                       (("storage",), "layers"), (("server", "bundle", "node"), "server"), (("size", "sizing", "capacity", "concurren"), "chart"),
                       (("discover", "inventory"), "search"), (("platform", "route"), "route"), (("integration",), "globe"),
                       (("custom",), "wrench"), (("volume",), "layers"), (("team",), "users")):
        if any(k in s for k in keys):
            return name
    return "gear"


# ---------------------------------------------------------------- isometric helpers
ISO = (math.cos(math.radians(30)), math.sin(math.radians(30)))


def iso_pt(ox, oy, x, y, z, k=1.0):
    return (ox + (x - y) * ISO[0] * k, oy + (x + y) * ISO[1] * k - z * k)


def iso_block(cr, ox, oy, x, y, w, d, h, top, left, right, k=1.0, a=1.0, edge=None):
    """Isometric box with origin at grid (x,y), footprint w x d, height h."""
    P_ = lambda X, Y, Z: iso_pt(ox, oy, X, Y, Z, k)
    faces = [
        ([P_(x, y + d, 0), P_(x + w, y + d, 0), P_(x + w, y + d, h), P_(x, y + d, h)], left),
        ([P_(x + w, y, 0), P_(x + w, y + d, 0), P_(x + w, y + d, h), P_(x + w, y, h)], right),
        ([P_(x, y, h), P_(x + w, y, h), P_(x + w, y + d, h), P_(x, y + d, h)], top),
    ]
    for pts, c in faces:
        cr.move_to(*pts[0])
        for p in pts[1:]: cr.line_to(*p)
        cr.close_path(); src(cr, c, a)
        if edge: cr.fill_preserve(); src(cr, edge, a * 0.6); cr.set_line_width(1.2); cr.stroke()
        else: cr.fill()
