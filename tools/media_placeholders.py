#!/usr/bin/env python3
"""Procedural PLACEHOLDER photos (and one B-roll clip) for the v3 "photo" family, for local testing only (22 Dec 2026).

  python3 tools/media_placeholders.py [--clip]

Writes assets/media/<topic>/ph_*.jpg and adds rows to assets/media/manifest.csv with placeholder=yes and
licence "placeholder (procedural, SCAITECHS)". They are blurred, photo-like stand-ins (no people, no logos) carrying a
small PLACEHOLDER mark; tools/gate_v3.py --final fails while any shot still uses one. Replace them with licensed
Pexels/Pixabay media via tools/media_fetch.py.
"""
import argparse, csv, math, os, random, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
MEDIA = os.path.join(HERE, "..", "assets", "media")
MAN = os.path.join(MEDIA, "manifest.csv")
FIELDS = ["file", "source_url", "licence", "topic", "tags", "kind", "author", "placeholder", "notes"]
W, H = 2304, 1296
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def grad(top, bottom, h=H, w=W):
    t = np.linspace(0, 1, h)[:, None, None]
    a = np.array(top, np.float32); b = np.array(bottom, np.float32)
    return np.broadcast_to(a + (b - a) * t, (h, w, 3)).copy()


def bokeh(im, rnd, n, cols, rmin, rmax, area=(0, 0, W, H), alpha=(0.25, 0.8), blur=6):
    layer = Image.new("RGB", (W, H), (0, 0, 0)); d = ImageDraw.Draw(layer)
    x0, y0, x1, y1 = area
    for _ in range(n):
        r = rnd.uniform(rmin, rmax); x = rnd.uniform(x0, x1); y = rnd.uniform(y0, y1)
        c = rnd.choice(cols); a = rnd.uniform(*alpha)
        d.ellipse((x - r, y - r, x + r, y + r), fill=tuple(int(v * a) for v in c))
    layer = layer.filter(ImageFilter.GaussianBlur(blur))
    return Image.fromarray(np.clip(np.asarray(im, np.float32) + np.asarray(layer, np.float32), 0, 255).astype(np.uint8))


def vignette(im, k=0.55):
    y, x = np.mgrid[0:H, 0:W]; r = np.hypot((x - W / 2) / (W / 2), (y - H / 2) / (H / 2))
    m = 1 - k * np.clip(r - 0.35, 0, 1) ** 1.4
    return Image.fromarray((np.asarray(im, np.float32) * m[..., None]).clip(0, 255).astype(np.uint8))


def grain(im, rnd, s=6):
    n = np.random.default_rng(rnd.randint(0, 10 ** 6)).normal(0, s, (H, W, 1))
    return Image.fromarray((np.asarray(im, np.float32) + n).clip(0, 255).astype(np.uint8))


def mark(im):
    d = ImageDraw.Draw(im); f = ImageFont.truetype(FONT, 26)
    d.text((W - 330, H - 60), "PLACEHOLDER", font=f, fill=(255, 255, 255, 120))
    return im


# ------------------------------------------------------------------ scenes
def aisle(rnd):
    im = Image.fromarray(grad((8, 14, 30), (4, 8, 16)).astype(np.uint8)); d = ImageDraw.Draw(im)
    vx, vy = W / 2, H * 0.46
    for side in (-1, 1):
        for k in range(14):
            f0, f1 = 1 - k / 14, 1 - (k + 1) / 14
            xa, xb = vx + side * (W * 0.62) * f0, vx + side * (W * 0.62) * f1
            ya0, ya1 = vy - H * 0.62 * f0, vy + H * 0.55 * f0
            yb0, yb1 = vy - H * 0.62 * f1, vy + H * 0.55 * f1
            shade = 22 + 6 * (k % 2)
            d.polygon([(xa, ya0), (xb, yb0), (xb, yb1), (xa, ya1)], fill=(shade, shade + 4, shade + 12))
            d.line([(xa, ya0), (xa, ya1)], fill=(40, 52, 75), width=3)
    d.polygon([(vx - 60, vy), (vx + 60, vy), (W, H), (0, H)], fill=(18, 24, 38))
    for k in range(10):   # ceiling light strips
        f = 1 - k / 10; y = vy - H * 0.6 * f
        d.line([(vx - 120 * f, y), (vx + 120 * f, y)], fill=(170, 200, 240), width=max(1, int(10 * f)))
    im = im.filter(ImageFilter.GaussianBlur(2))
    cols = [(40, 140, 255), (30, 200, 255), (60, 255, 160), (90, 120, 255)]
    for side in (-1, 1):
        im = bokeh(im, rnd, 260, cols, 2, 9, (vx + side * 80 if side > 0 else 0, H * 0.15, W if side > 0 else vx - 80, H * 0.85), blur=2)
    return vignette(im, 0.7)


def panels(rnd):
    im = Image.fromarray(grad((18, 22, 30), (10, 12, 18)).astype(np.uint8)); d = ImageDraw.Draw(im)
    for r in range(9):
        for c in range(6):
            x, y = 80 + c * 370, 60 + r * 135
            d.rectangle((x, y, x + 340, y + 112), fill=(34, 38, 48), outline=(60, 66, 80), width=3)
            for s in range(14): d.line((x + 20 + s * 22, y + 20, x + 20 + s * 22, y + 92), fill=(24, 26, 34), width=8)
    im = im.filter(ImageFilter.GaussianBlur(1.5))
    im = bokeh(im, rnd, 420, [(30, 150, 255), (40, 220, 255), (70, 255, 140)], 3, 10, blur=3, alpha=(0.5, 1))
    # shallow focus: blur grows to the edges
    far = im.filter(ImageFilter.GaussianBlur(14))
    y, x = np.mgrid[0:H, 0:W]; m = np.clip(np.abs(x - W * 0.45) / (W * 0.5), 0, 1)[..., None] ** 1.5
    im = Image.fromarray((np.asarray(im) * (1 - m) + np.asarray(far) * m).astype(np.uint8))
    return vignette(im, 0.6)


def storage(rnd):
    im = Image.fromarray(grad((6, 10, 22), (2, 4, 10)).astype(np.uint8))
    for row in range(5):
        y = 180 + row * 230
        im = bokeh(im, rnd, 90, [(20, 120, 255), (20, 200, 255)], 6, 22, (0, y - 30, W, y + 30), blur=8, alpha=(0.4, 1))
    im = bokeh(im, rnd, 40, [(80, 140, 255)], 40, 110, blur=30, alpha=(0.1, 0.3))
    return vignette(im, 0.6)


def ops(rnd):
    im = Image.fromarray(grad((10, 14, 26), (4, 6, 12)).astype(np.uint8)); d = ImageDraw.Draw(im)
    for r in range(3):
        for c in range(6):
            x, y = 150 + c * 340, 130 + r * 220
            col = rnd.choice([(20, 70, 140), (16, 90, 120), (30, 60, 110)])
            d.rectangle((x, y, x + 310, y + 190), fill=col)
            for k in range(6):
                h = rnd.uniform(20, 150); d.rectangle((x + 20 + k * 46, y + 175 - h, x + 50 + k * 46, y + 175), fill=(40, 170, 230))
            d.line([(x + 15, y + 40 + rnd.uniform(0, 60)) if i == 0 else (x + 15 + i * 56, y + 40 + rnd.uniform(0, 80)) for i in range(6)], fill=(120, 230, 255), width=4)
    d.rectangle((0, H * 0.74, W, H), fill=(8, 10, 16))
    for k in range(5):   # desk silhouettes, no people
        d.rounded_rectangle((100 + k * 450, H * 0.70, 480 + k * 450, H * 0.76), 12, fill=(14, 18, 28))
    im = im.filter(ImageFilter.GaussianBlur(6))
    im = bokeh(im, rnd, 60, [(60, 160, 255), (255, 170, 60)], 8, 30, (0, H * 0.6, W, H), blur=10)
    return vignette(im, 0.6)


def road(rnd, rail=False):
    sky = grad((40, 60, 110), (250, 170, 110), int(H * 0.5))
    ground = grad((70, 80, 60), (30, 36, 28), H - int(H * 0.5))
    im = Image.fromarray(np.concatenate([sky, ground]).astype(np.uint8)); d = ImageDraw.Draw(im)
    hy = H * 0.5; vx = W * 0.5
    d.ellipse((vx - 120, hy - 140, vx + 120, hy + 100), fill=(255, 220, 170))
    if rail:
        d.polygon([(vx - 8, hy), (vx + 8, hy), (W * 0.78, H), (W * 0.22, H)], fill=(80, 70, 62))
        for k in range(40):
            f = (k / 40) ** 2; y = hy + (H - hy) * f; hw = (W * 0.28) * f
            d.line((vx - hw, y, vx + hw, y), fill=(50, 40, 34), width=max(1, int(18 * f)))
        for s in (-1, 1):
            d.line((vx + s * 3, hy, vx + s * W * 0.17, H), fill=(200, 190, 180), width=8)
    else:
        d.polygon([(vx - 10, hy), (vx + 10, hy), (W * 0.85, H), (W * 0.15, H)], fill=(48, 50, 56))
        for k in range(14):
            f0, f1 = (k / 14) ** 2, ((k + 0.5) / 14) ** 2
            d.polygon([(vx - 2 - 10 * f0, hy + (H - hy) * f0), (vx + 2 + 10 * f0, hy + (H - hy) * f0),
                       (vx + 2 + 10 * f1, hy + (H - hy) * f1), (vx - 2 - 10 * f1, hy + (H - hy) * f1)], fill=(230, 220, 190))
    im = im.filter(ImageFilter.GaussianBlur(2.5))
    im = bokeh(im, rnd, 30, [(255, 220, 160)], 10, 40, (0, 0, W, hy), blur=20, alpha=(0.05, 0.2))
    return vignette(im, 0.5)


def aerial(rnd):
    im = Image.fromarray(grad((30, 30, 50), (12, 14, 22)).astype(np.uint8)); d = ImageDraw.Draw(im)
    for _ in range(26):
        x, y = rnd.uniform(0, W), rnd.uniform(0, H); w, h = rnd.uniform(160, 420), rnd.uniform(90, 220)
        d.rectangle((x, y, x + w, y + h), fill=(rnd.randint(60, 90),) * 3, outline=(110, 110, 120), width=3)
        for k in range(int(w // 40)): d.rectangle((x + 12 + k * 40, y + 12, x + 32 + k * 40, y + h - 12), fill=(80, 84, 92))
    for k in range(6): d.line((0, 200 + k * 210, W, 140 + k * 220), fill=(50, 50, 58), width=22)
    im = im.filter(ImageFilter.GaussianBlur(2))
    im = bokeh(im, rnd, 300, [(255, 200, 120), (255, 240, 200), (120, 180, 255)], 2, 6, blur=2, alpha=(0.5, 1))
    return vignette(im, 0.65)


def office(rnd):
    im = Image.fromarray(grad((220, 228, 238), (150, 160, 175)).astype(np.uint8)); d = ImageDraw.Draw(im)
    for k in range(5): d.rectangle((k * 480 + 40, 0, k * 480 + 400, H * 0.55), fill=(240, 246, 252))
    for k in range(7):
        x = 60 + k * 330; d.rectangle((x, H * 0.48, x + 260, H * 0.66), fill=(40, 50, 70))
        d.rectangle((x + 12, H * 0.49, x + 248, H * 0.645), fill=rnd.choice([(80, 130, 200), (120, 160, 210), (60, 110, 170)]))
    d.rectangle((0, H * 0.68, W, H), fill=(120, 110, 100))
    im = im.filter(ImageFilter.GaussianBlur(16))
    im = bokeh(im, rnd, 50, [(255, 255, 240)], 20, 60, (0, 0, W, H * 0.5), blur=18, alpha=(0.1, 0.35))
    return vignette(im, 0.35)


def desk(rnd, what):
    im = Image.fromarray(grad((120, 88, 60), (90, 64, 44)).astype(np.uint8)); d = ImageDraw.Draw(im)
    for k in range(0, H, 9): d.line((0, k, W, k + rnd.uniform(-6, 6)), fill=(105 + rnd.randint(-8, 8), 76, 52), width=4)
    pages = 4 if what == "reports" else 2
    for p in range(pages):
        cx, cy = rnd.uniform(W * 0.25, W * 0.75), rnd.uniform(H * 0.3, H * 0.7); ang = rnd.uniform(-0.35, 0.35)
        page = Image.new("RGBA", (760, 1000), (246, 246, 240, 255)); pd = ImageDraw.Draw(page)
        for r in range(22): pd.line((60, 80 + r * 40, 60 + rnd.uniform(300, 640), 80 + r * 40), fill=(150, 150, 160), width=8)
        if what == "reports":
            for b in range(6):
                hh = rnd.uniform(80, 300); pd.rectangle((90 + b * 100, 950 - hh, 160 + b * 100, 950), fill=(40, 100, 190))
        page = page.rotate(math.degrees(ang), expand=True, resample=Image.BICUBIC)
        im.paste(page, (int(cx - page.width / 2), int(cy - page.height / 2)), page)
    d = ImageDraw.Draw(im)
    if what == "calc":
        x, y = W * 0.62, H * 0.42
        d.rounded_rectangle((x, y, x + 420, y + 600), 30, fill=(40, 42, 48))
        d.rectangle((x + 40, y + 40, x + 380, y + 140), fill=(160, 180, 150))
        for r in range(5):
            for c in range(4): d.rounded_rectangle((x + 40 + c * 88, y + 180 + r * 82, x + 110 + c * 88, y + 240 + r * 82), 10, fill=(90, 94, 104))
        d.line((W * 0.2, H * 0.85, W * 0.5, H * 0.62), fill=(240, 190, 40), width=26)
    if what == "magnifier":
        cx, cy, r = W * 0.5, H * 0.48, 300
        d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=(30, 30, 34), width=34)
        d.line((cx + r * 0.7, cy + r * 0.7, cx + r * 1.6, cy + r * 1.5), fill=(30, 30, 34), width=60)
    sharp = im
    blur = im.filter(ImageFilter.GaussianBlur(10))
    y, x = np.mgrid[0:H, 0:W]; m = np.clip(np.abs(y - H * 0.5) / (H * 0.5), 0, 1)[..., None] ** 1.2
    im = Image.fromarray((np.asarray(sharp) * (1 - m) + np.asarray(blur) * m).astype(np.uint8))
    return vignette(im, 0.45)


SET = [
    ("datacentre/ph_server_aisle.jpg", "datacentre", aisle, "server room; server room aisle; data centre corridor; racks; blue light; server"),
    ("datacentre/ph_server_panels.jpg", "datacentre", panels, "server light; server front panel; storage array; blinking light; server"),
    ("datacentre/ph_storage_glow.jpg", "datacentre", storage, "storage array; storage array light; data centre storage; blue light"),
    ("datacentre/ph_campus_aerial.jpg", "datacentre", aerial, "data centre aerial; cloud campus; aerial; campus"),
    ("operations/ph_ops_room.jpg", "operations", ops, "operations room; control room; monitor; operations"),
    ("landscape/ph_road_dawn.jpg", "landscape", lambda r: road(r, False), "road; straight road; empty road; road aerial; road fork; crossroads"),
    ("landscape/ph_railway.jpg", "landscape", lambda r: road(r, True), "railway; railway line; track; straight track; horizon"),
    ("office/ph_office.jpg", "office", office, "office; busy office; office screen; screen"),
    ("office/ph_reports_desk.jpg", "office", lambda r: desk(r, "reports"), "printed report; report; chart; business report; report paper"),
    ("office/ph_calculator_desk.jpg", "office", lambda r: desk(r, "calc"), "calculator; pencil; calculating desk; table; magnifier; printout"),
]


def write_manifest(rows):
    old = []
    if os.path.exists(MAN):
        old = [r for r in csv.DictReader(open(MAN, encoding="utf-8")) if r["file"] not in {x["file"] for x in rows}]
    with open(MAN, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, FIELDS); w.writeheader()
        for r in old + rows: w.writerow({k: r.get(k, "") for k in FIELDS})


def make_clip(rnd, path, secs=6, fps=30, w=1280, h=720):
    """Placeholder B-roll clip: server-rack LEDs blinking, slow push (procedural)."""
    base = np.asarray(panels(rnd).resize((w, h)), np.float32)
    leds = [(rnd.uniform(0, w), rnd.uniform(0, h), rnd.uniform(0.5, 3), rnd.uniform(0, 6)) for _ in range(160)]
    yy, xx = np.mgrid[0:h, 0:w]
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w}x{h}", "-r", str(fps), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "26", "-pix_fmt", "yuv420p", path], stdin=subprocess.PIPE)
    for f in range(secs * fps):
        t = f / fps; fr = base.copy()
        glow = np.zeros((h, w), np.float32)
        for x, y, sp, ph in leds:
            on = 0.5 + 0.5 * math.sin(t * sp * 3 + ph)
            if on < 0.3: continue
            x0, x1, y0, y1 = int(max(0, x - 8)), int(min(w, x + 8)), int(max(0, y - 8)), int(min(h, y + 8))
            glow[y0:y1, x0:x1] += on * np.exp(-((xx[y0:y1, x0:x1] - x) ** 2 + (yy[y0:y1, x0:x1] - y) ** 2) / 18)
        fr += glow[..., None] * np.array([40, 160, 255], np.float32)
        p.stdin.write(fr.clip(0, 255).astype(np.uint8).tobytes())
    p.stdin.close(); p.wait()


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--clip", action="store_true"); a = ap.parse_args()
    rows = []
    for i, (fn, topic, fnc, tags) in enumerate(SET):
        rnd = random.Random(100 + i)
        out = os.path.join(MEDIA, fn); os.makedirs(os.path.dirname(out), exist_ok=True)
        im = mark(grain(fnc(rnd), rnd, 4))
        im.save(out, quality=80)
        rows.append({"file": fn, "source_url": "procedural (tools/media_placeholders.py)", "licence": "placeholder (procedural, SCAITECHS) - do not publish",
                     "topic": topic, "tags": tags, "kind": "photo", "author": "SCAITECHS (generated)", "placeholder": "yes",
                     "notes": "PLACEHOLDER: replace with a licensed Pexels/Pixabay photo via tools/media_fetch.py"})
        print(out)
    if a.clip:
        fn = "datacentre/ph_clip_server_leds.mp4"; out = os.path.join(MEDIA, fn)
        make_clip(random.Random(7), out)
        rows.append({"file": fn, "source_url": "procedural (tools/media_placeholders.py)", "licence": "placeholder (procedural, SCAITECHS) - do not publish",
                     "topic": "datacentre", "tags": "server light; blinking light; server front panel; server", "kind": "video",
                     "author": "SCAITECHS (generated)", "placeholder": "yes", "notes": "PLACEHOLDER B-roll clip"})
        print(out)
    write_manifest(rows)
    print("manifest ->", os.path.normpath(MAN))


if __name__ == "__main__":
    main()
