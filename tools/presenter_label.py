#!/usr/bin/env python3
"""Puts the AI note on a finished video with an AI presenter (v1.1, 1 Jan 2027). No new presenter rendering: the note is laid on top.
  python3 tools/presenter_label.py IN.mp4 OUT.mp4 --lang en --layout ada169 [--sex f]
Line 1 (AI presenter and voice) is on screen from the first frame to the last one; line 2 (copyright, use, liability) is on the closing card.
Both sentences are read from data/legal_notes.json, never written here. Sound is copied as it is. A closing card shown for less than
HOLD seconds is held on its last picture (without sound) until it has been on screen that long. IN is never changed; an existing OUT is refused.
Needs ffmpeg, Pillow, numpy and the Inter font."""
import argparse, json, os, subprocess, sys, tempfile
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONTS = "/usr/share/fonts/opentype/inter/Inter-%s.otf"
HOLD = 5.0                          # seconds the finished closing card must stay on screen
BOX, EDGE = (9, 14, 26, 208), (27, 160, 227, 255)
# Where each note goes. Box = anchor (l/c/r + t/b), x, y of that corner, widest box, largest letter size, most lines, tallest box (if limited).
# Pixels of a picture whose short side is 1080; other sizes are scaled.
LAYOUTS = {
    "ada169": {"size": (1920, 1080), "main": ("lb", 40, 1050, 1240, 62, 2), "end1": ("cb", 960, 895, 1840, 46, 1), "end2": ("ct", 960, 14, 1880, 42, 3, 136)},
    "mei169": {"size": (1920, 1080), "main": ("lb", 30, 1056, 1240, 62, 2), "right": ("rb", 1890, 1056, 1240, 62, 2), "slide": ("lb", 30, 1078, 1660, 40, 1),
               "open": ("lb", 30, 1056, 1055, 62, 2),
               "pill": True, "solid": 252, "top": ("rt", 1900, 3, 712, 40, 2, 97), "topline": ("ct", 960, 6, 1880, 40, 1), "end1": ("cb", 960, 838, 1840, 46, 1), "end2": ("ct", 960, 14, 1880, 42, 3, 136)},
    "ada916": {"size": (1080, 1920), "main": ("ct", 540, 1462, 1000, 62, 2), "end1": ("ct", 540, 1570, 1000, 62, 2), "end2": ("cb", 540, 358, 1000, 42, 6)},
    "mei916": {"size": (1080, 1920), "main": ("ct", 540, 1462, 1000, 62, 2), "end1": ("ct", 540, 1570, 1000, 62, 2), "end2": ("cb", 540, 358, 1000, 42, 6)},
}


def run(cmd): return subprocess.run(cmd, check=True, capture_output=True).stdout


def probe(path):
    d = json.loads(run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,width,height,r_frame_rate,nb_frames,duration,color_space,color_range,color_primaries,color_transfer", "-of", "json", path]))
    s = {x["codec_type"]: x for x in d["streams"]}
    v = s["video"]; n, q = map(int, v["r_frame_rate"].split("/"))
    return v, n / q, int(v["nb_frames"]), "audio" in s


def frames(path, w, h, gray=True):
    """every picture, small and grey"""
    b = run(["ffmpeg", "-v", "error", "-i", path, "-an", "-vf", f"scale={w}:{h}:flags=area,format=gray", "-f", "rawvideo", "-"])
    return np.frombuffer(b, np.uint8).reshape(-1, h, w).astype(np.float32)


def wrap(text, font, width, lines, sentence):
    """sentence: two lines, break after the first sentence; otherwise fill the lines evenly"""
    if lines == 1: return [text] if font.getlength(text) <= width else None
    if sentence:
        i = text.index(". ") + 1
        out = [text[:i], text[i + 1:]]
        return out if max(map(font.getlength, out)) <= width else None
    def fill(w):
        out = [""]
        for word in text.split(" "):
            t = (out[-1] + " " + word).strip()
            if font.getlength(t) <= w: out[-1] = t
            else: out.append(word)
        return out
    if len(fill(width)) > lines or max(font.getlength(x) for x in fill(width)) > width: return None
    n, w = len(fill(width)), width
    while w > 50 and len(fill(w - 10)) == n and max(font.getlength(x) for x in fill(w - 10)) <= w - 10: w -= 10
    return fill(w)


def draw(text, spec, size, scale, path, weight, sentence, solid=None):
    anchor, x, y, maxw, pt, lines = spec[:6]; tall = spec[6] * scale if len(spec) > 6 else 1e9; gap = 1.24 if sentence else 1.16
    while True:
        f = ImageFont.truetype(FONTS % weight, round(pt * scale)); pad = round(.42 * pt * scale); bar = round(8 * scale)
        rows = wrap(text, f, maxw * scale - 2 * pad - bar, lines, sentence)
        if rows and round(gap * pt * scale) * len(rows) + round(1.1 * pad) <= tall: break
        pt -= 1
        if pt < 24: sys.exit(f"text does not fit: {text}")
    step = round(gap * pt * scale); w = round(max(map(f.getlength, rows))) + 2 * pad + bar; h = step * len(rows) + round(1.1 * pad)
    left = {"l": x * scale, "c": x * scale - w / 2, "r": x * scale - w}[anchor[0]]; top = y * scale - (h if anchor[1] == "b" else 0)
    left, top = round(left), round(top)
    big = Image.new("RGBA", (w, h)); d = ImageDraw.Draw(big)
    d.rounded_rectangle((0, 0, w - 1, h - 1), round(12 * scale), fill=BOX[:3] + (solid or BOX[3],))
    d.rectangle((0, round(12 * scale), bar - 1, h - round(12 * scale)), fill=EDGE)
    for k, r in enumerate(rows):
        d.text((bar + pad if anchor[0] != "c" else bar + (w - bar) / 2, round(.55 * pad) + step * (k + .5)), r, font=f, fill="white", anchor="lm" if anchor[0] != "c" else "mm")
    im = Image.new("RGBA", size); im.paste(big, (left, top)); im.save(path)
    cap = -f.getbbox("H", anchor="ls")[1]
    return {"box": [left, top, left + w, top + h], "lines": len(rows), "letter_px": round(pt * scale), "capital_px": cap, "capital_pct_of_short_side": round(100 * cap / min(size), 1)}


def closing_start(path, n, fps):
    """first picture of the closing card: going back from the last picture while the picture stays nearly the same"""
    f = frames(path, 96, 96); last = f[-3]
    k = len(f) - 1
    while k > 0 and np.abs(f[k - 1] - last).mean() < 5: k -= 1
    return k


def pill_sides(path, n):
    """films of Mei: the old small AI label stands bottom left or bottom right while she is on screen, and is missing on slides"""
    b = run(["ffmpeg", "-v", "error", "-i", path, "-an", "-vf", "scale=1920:1080,crop=1920:80:0:980,format=gray", "-f", "rawvideo", "-"])
    f = np.frombuffer(b, np.uint8).reshape(-1, 80, 1920)
    a = f[0].astype(np.float32)
    bright = a > 215                                   # letters of the label in the first picture (bottom right)
    cols = np.where(bright[:, 1350:].any(0))[0] + 1350; rows = np.where(bright[:, 1350:].any(1))[0]
    x0, x1, y0, y1 = cols.min(), cols.max() + 1, rows.min(), rows.max() + 1
    t = a[y0:y1, x0:x1]; t = t - t.mean(); nt = np.sqrt((t * t).sum())
    def score(c): c = c - c.mean((1, 2), keepdims=True); return (c * t).sum((1, 2)) / (np.sqrt((c * c).sum((1, 2))) * nt + 1e-3)
    some = f[::50].astype(np.float32); best = (0, 0)
    for x in range(20, 200): s = score(some[:, y0:y1, x:x + x1 - x0]).max(); best = max(best, (float(s), x))
    r, l = np.zeros(len(f)), np.zeros(len(f))
    for k in range(0, len(f), 500):
        c = f[k:k + 500].astype(np.float32); r[k:k + 500] = score(c[:, y0:y1, x0:x1]); l[k:k + 500] = score(c[:, y0:y1, best[1]:best[1] + x1 - x0])
    return ["right" if r[k] > .6 and r[k] >= l[k] else "left" if l[k] > .6 else "slide" for k in range(len(f))]


def plan(path, lay, n, fps, moves=None):
    """list of (note, first picture, last picture + 1)"""
    end = closing_start(path, n, fps); kind = ["main"] * n
    if lay.get("pill"):
        side = pill_sides(path, n)
        kind = [{"left": "main", "right": "right", "slide": "slide"}[s] for s in side]
        k = 0
        while k < n and side[k] == "right": kind[k] = "open"; k += 1    # opening: Mei's name card is bottom right, the note stays left of it
        runs, k = [], 0                                                # very short changes (cross-fades) keep the note before them
        while k < n:
            j = k
            while j < n and kind[j] == kind[k]: j += 1
            if runs and j - k < fps * .6: runs[-1][2] = j
            elif runs and runs[-1][0] == kind[k]: runs[-1][2] = j
            else: runs.append([kind[k], k, j])
            k = j
        out = [r for r in runs if r[1] < end - fps * .6]; out[-1][2] = end
        for name, a, b in moves or []:                                 # slides with words at the bottom: the note goes to free space at the top there
            a, b, new = round(a * fps), round(b * fps), []
            for k, x, y in out:
                for q, u, w in ((k, x, min(y, a)), (name, max(x, a), min(y, b)), (k, max(x, b), y)):
                    if w > u: new.append([q, u, w])
            out = new
        return [tuple(r) for r in out], end
    return [("main", 0, end)], end


def colour_check(src, dst, parts, facts, size, n, fps):
    """pictures of both films side by side, two seconds apart: outside the notes the colours must be the same"""
    w, h = (480, 270) if size[0] > size[1] else (270, 480); step = round(2 * fps)
    a, b = (np.frombuffer(run(["ffmpeg", "-v", "error", "-i", p, "-an", "-vf", f"select='not(mod(n,{step}))',scale={w}:{h}:flags=area,format=rgb24", "-fps_mode", "passthrough", "-f", "rawvideo", "-"]), np.uint8).reshape(-1, h, w, 3).astype(np.float32) for p in (src, dst))
    m = min(len(a), len(b)); k = w / size[0]; keep = np.ones((m, h, w), bool)
    for name, x, y in parts:
        l, t, r, u = (q * k for q in facts[name]["box"])
        for i in range(m):
            if x <= i * step < y: keep[i, max(0, int(t) - 4):int(u) + 5, max(0, int(l) - 4):int(r) + 5] = False
    d = (b[:m] - a[:m])[keep]
    got = {"pictures": m, "mean_difference_rgb": [round(float(x), 2) for x in np.abs(d).mean(0)], "shift_rgb": [round(float(x), 2) for x in d.mean(0)], "p999": round(float(np.percentile(np.abs(d), 99.9)), 1)}
    got["ok"] = max(got["mean_difference_rgb"]) < 1.5 and got["p999"] < 12
    return got


def label(src, dst, lang, sex, layout, crf=17, preset="medium", peak="6M", moves=None):
    if os.path.exists(dst): sys.exit(f"{dst} is already there; give a new version a new name")
    notes = json.load(open(f"{ROOT}/data/legal_notes.json", encoding="utf-8"))
    one, two = notes["line1"]["presenter_m" if sex == "m" else "presenter"][lang], notes["line2"][lang]
    lay = LAYOUTS[layout]; v, fps, n, audio = probe(src); size = (v["width"], v["height"]); scale = min(size) / 1080
    if abs(size[0] / size[1] - lay["size"][0] / lay["size"][1]) > .01: sys.exit(f"{src}: shape {size} does not fit layout {layout}")
    parts, end = plan(src, lay, n, fps, moves)
    shown = (n - end) / fps
    if shown < 1: sys.exit(f"{src}: no closing card found; look at the film")
    extra = max(0, round((HOLD - shown) * fps)); total = n + extra
    parts.append(("end1", end, total)); parts.append(("end2", end, total))
    matrix = "bt709" if v.get("color_space", "unknown") in ("bt709", "unknown") else "bt601"
    with tempfile.TemporaryDirectory() as t:
        names = list(dict.fromkeys(p[0] for p in parts)); facts = {}
        for k in names: facts[k] = draw(two if k == "end2" else one, lay[k], size, scale, f"{t}/{k}.png", "Medium" if k == "end2" else "SemiBold", k != "end2", lay.get("solid") if k in ("main", "right", "open") else None)   # solid: the old small label under it must not shine through
        cmd = ["ffmpeg", "-v", "error", "-n", "-i", src]; g = f"[0:v]tpad=stop_mode=clone:stop={extra}[v0]"
        for k in names: cmd += ["-i", f"{t}/{k}.png"]
        for i, k in enumerate(names):
            when = "+".join(f"between(n,{a},{b - 1})" for p, a, b in parts if p == k)
            # the film itself stays in YUV: never through RGB and back, that shifted the colours of films tagged BT.709 (found 1 Jan 2027)
            g += f";[{i + 1}:v]scale=out_color_matrix={matrix}:out_range=tv,format=yuva420p[n{i}];[v{i}][n{i}]overlay=0:0:enable='{when}':format=yuv420[v{i + 1}]"
        g += f";[v{len(names)}]format=yuv420p[out]"
        cmd += ["-filter_complex", g, "-map", "[out]"] + (["-map", "0:a", "-c:a", "copy"] if audio else [])
        cmd += ["-c:v", "libx264", "-preset", preset, "-crf", str(crf), "-maxrate", peak, "-bufsize", peak, "-profile:v", "high", "-pix_fmt", "yuv420p", "-fps_mode", "passthrough", "-map_metadata", "0", "-movflags", "+faststart"]
        for o, k in (("-colorspace", "color_space"), ("-color_range", "color_range"), ("-color_primaries", "color_primaries"), ("-color_trc", "color_transfer")):
            if v.get(k) and v[k] != "unknown": cmd += [o, v[k]]
        subprocess.run(cmd + [dst], check=True)
    v2, fps2, n2, audio2 = probe(dst)
    colour = colour_check(src, dst, parts, facts, size, n, fps)
    if not colour["ok"] or any(v.get(k) != v2.get(k) for k in ("color_space", "color_range", "color_primaries", "color_transfer")): sys.exit(f"{dst}: colours differ from the source: {colour}")
    if n2 != total or fps2 != fps or audio2 != audio: sys.exit(f"{dst}: check failed, {n2} pictures, expected {total}")
    return {"closing_card_from_s": round(end / fps, 2), "closing_card_shown_s": round((total - end) / fps, 2), "held_s": round(extra / fps, 2), "seconds_before": round(n / fps, 2), "seconds_after": round(total / fps, 2),
            "colour": colour, "notes": facts, "plan": [[p, round(a / fps, 2), round(b / fps, 2)] for p, a, b in parts]}


if __name__ == "__main__":
    a = argparse.ArgumentParser(); a.add_argument("src"); a.add_argument("dst"); a.add_argument("--lang", required=True, choices=["en", "it", "es", "fr"]); a.add_argument("--sex", default="f", choices=["f", "m"])
    a.add_argument("--layout", required=True, choices=list(LAYOUTS)); a.add_argument("--move", nargs=3, action="append", metavar=("PLACE", "FROM", "TO"), help="seconds in which the note stands in another place of the layout: top or topline (mei169)"); a.add_argument("--crf", type=int, default=17)
    o = a.parse_args(); print(json.dumps(label(o.src, o.dst, o.lang, o.sex, o.layout, o.crf, moves=[(k, float(x), float(y)) for k, x, y in o.move or []]), indent=1))
