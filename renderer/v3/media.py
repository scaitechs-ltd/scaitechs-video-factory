"""Media library for the v3 engine "photo" family (22 Dec 2026).

assets/media/manifest.csv lists every real photo / B-roll clip the engine may use:
    file,source_url,licence,topic,tags,kind,author,placeholder,notes
  file         path under assets/media/ (e.g. datacentre/aisle_blue_01.jpg)
  tags         ';'-separated search words (server room; aisle; blue lights)
  kind         photo | video
  placeholder  yes for procedural stand-ins (tools/media_placeholders.py): never publish with these

Library.best(query) picks the asset whose tags best match the cue's query (or kw / photo brief); None if nothing
matches well enough, and the scene then falls back to its drawn illustration.
MediaPlate has the same paint(cr, t, u, move, a) interface as illustrations.Plate, so any scene can use either.
Ken Burns directions, duotone in the area colour and B-roll clips (decoded on the fly with ffmpeg) live here.
"""
import csv, hashlib, math, os, re, subprocess
import numpy as np
import cairo
from . import gfx

HERE = os.path.dirname(os.path.abspath(__file__))
MEDIA = os.path.normpath(os.path.join(HERE, "..", "..", "assets", "media"))
MANIFEST = os.path.join(MEDIA, "manifest.csv")
FIELDS = ["file", "source_url", "licence", "topic", "tags", "kind", "author", "placeholder", "notes"]
PW, PH = 2304, 1296          # plate size (1.2x frame) so Ken Burns never shows an edge
STOP = {"a", "an", "the", "of", "on", "in", "with", "and", "or", "no", "not", "to", "at", "by", "from", "full", "bleed",
        "slow", "close", "up", "view", "seen", "above", "shot", "logos", "logo", "faces", "identifiable", "people", "only",
        "plates", "vehicles", "drone", "push", "dolly", "drift", "shallow", "focus", "busy", "glowing", "blinking", "unreadable",
        "blurred", "numbers", "hands", "peak", "hour", "night", "dusk", "dawn", "small", "large"}
SYN = {"datacentre": "data centre", "datacenter": "data centre", "center": "centre", "servers": "server", "racks": "rack",
       "monitors": "monitor", "screens": "screen", "reports": "report", "charts": "chart", "tracks": "track", "lights": "light",
       "arrays": "array", "rooms": "room", "roads": "road", "tables": "table", "printouts": "printout", "offices": "office"}


def words(s):
    out = []
    for w in re.findall(r"[a-z0-9]+", (s or "").lower()):
        w = SYN.get(w, w)
        if w not in STOP and len(w) > 2: out.append(w)
    return out


def phrases(s):
    """'server room aisle blue; data centre corridor' -> word sets per phrase."""
    return [set(words(p)) for p in re.split(r"[;,]", s or "") if words(p)]


class Asset:
    def __init__(self, row):
        self.row = row
        self.file = row["file"]; self.path = os.path.join(MEDIA, self.file)
        self.kind = (row.get("kind") or "photo").strip() or "photo"
        self.tags = [t.strip().lower() for t in (row.get("tags") or "").split(";") if t.strip()]
        self.tagwords = set(w for t in self.tags for w in words(t)) | set(words(row.get("topic", "")))
        self.placeholder = (row.get("placeholder") or "").strip().lower() in ("yes", "y", "true", "1")

    def score(self, query):
        """Phrase-level tag match: whole tag phrases count more than loose words."""
        q = set(words(query)); qp = [p for p in phrases(query)]
        if not q: return 0.0
        s = 0.0
        for t in self.tags:
            tw = set(words(t))
            if tw and tw <= q: s += 1.0 + 0.3 * len(tw)        # the whole tag is in the query
        s += 0.4 * len(q & self.tagwords)
        for p in qp:
            if p and p <= self.tagwords: s += 0.8             # a whole query phrase is covered by the tags
        return s


class Library:
    _inst = None

    def __init__(self, manifest=MANIFEST):
        self.assets = []
        if os.path.exists(manifest):
            for r in csv.DictReader(open(manifest, encoding="utf-8")):
                a = Asset(r)
                if os.path.exists(a.path): self.assets.append(a)
        self.uses = {}

    @classmethod
    def get(cls):
        if cls._inst is None: cls._inst = Library()
        return cls._inst

    def best(self, query, kind=None, min_score=1.2, reuse_penalty=0.9, max_uses=2):
        best, bs = None, 0.0
        for a in self.assets:
            if kind and a.kind != kind: continue
            u = self.uses.get(a.file, 0)
            if u >= max_uses: continue
            s = a.score(query) - reuse_penalty * u
            if s > bs: best, bs = a, s
        if best is None or bs < min_score: return None
        self.uses[best.file] = self.uses.get(best.file, 0) + 1
        return best


# ------------------------------------------------------------------ image handling
def _cover(im, w, h):
    r = max(w / im.width, h / im.height)
    im = im.resize((max(w, int(im.width * r + 0.5)), max(h, int(im.height * r + 0.5))))
    l, t = (im.width - w) // 2, (im.height - h) // 2
    return im.crop((l, t, l + w, t + h))


def duotone_lut(shadow="night", mid="blue", high="#E8F3FD"):
    s, m, h = (np.array(gfx.rgb(c)[:3]) * 255 for c in (shadow, mid, high))
    x = np.linspace(0, 1, 256)[:, None]
    lo = s + (m - s) * np.clip(x / 0.55, 0, 1); hi = m + (h - m) * np.clip((x - 0.55) / 0.45, 0, 1)
    return np.where(x < 0.55, lo, hi).astype(np.uint8)


def to_surface(arr_rgb):
    """HxWx3 uint8 -> cairo RGB24 surface (BGRX in memory)."""
    h, w = arr_rgb.shape[:2]
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, w, h)
    st = surf.get_stride()
    buf = np.ndarray((h, st // 4, 4), np.uint8, buffer=surf.get_data())
    buf[:, :w, 0] = arr_rgb[..., 2]; buf[:, :w, 1] = arr_rgb[..., 1]; buf[:, :w, 2] = arr_rgb[..., 0]; buf[:, :w, 3] = 255
    surf.mark_dirty()
    return surf


def apply_duotone(arr, lut, amount=1.0):
    lum = ((arr[..., 0].astype(np.uint16) * 77 + arr[..., 1].astype(np.uint16) * 150 + arr[..., 2].astype(np.uint16) * 29) >> 8).astype(np.uint8)
    d = lut[lum]
    if amount >= 0.999: return d
    return (arr.astype(np.float32) * (1 - amount) + d.astype(np.float32) * amount).astype(np.uint8)


# Ken Burns directions (z0, z1, dx, dy) in plate pixels over the shot; the director rotates them so consecutive photos differ
KB = {
    "in":        (1.00, 1.10, 0, 0),
    "out":       (1.12, 1.00, 0, 0),
    "pan_l":     (1.06, 1.08, 260, 0),
    "pan_r":     (1.06, 1.08, -260, 0),
    "tilt_u":    (1.06, 1.09, 0, 150),
    "tilt_d":    (1.08, 1.06, 0, -150),
    "diag_in":   (1.00, 1.11, 180, 90),
    "diag_out":  (1.12, 1.02, -180, -80),
}
KB_ORDER = ["in", "pan_l", "out", "tilt_u", "pan_r", "diag_in", "tilt_d", "diag_out"]


class MediaPlate:
    """A real photo or B-roll clip, Ken Burns-able, optional duotone (area colour)."""
    _cache = {}

    def __init__(self, asset, duotone=0.0):
        self.asset = asset; self.kind = asset.kind; self.duo = duotone
        self.file = asset.file; self.placeholder = asset.placeholder
        if self.kind == "photo":
            key = (asset.path, round(duotone, 2), gfx.P.get("blue"))
            if key not in MediaPlate._cache:
                from PIL import Image
                arr = np.asarray(_cover(Image.open(asset.path).convert("RGB"), PW, PH))
                if duotone > 0: arr = apply_duotone(arr, duotone_lut(), duotone)
                MediaPlate._cache[key] = to_surface(np.ascontiguousarray(arr))
            self.surf = MediaPlate._cache[key]
            self.w, self.h = PW, PH
        else:
            self.clip = ClipReader(asset.path, duotone)
            self.w, self.h = self.clip.w, self.clip.h

    def frame_surface(self, t_local):
        return self.surf if self.kind == "photo" else self.clip.at(t_local)

    def paint(self, cr, t, u, move=(1.0, 1.06, 0, 0), a=1.0, t_local=None):
        z0, z1, dx, dy = move
        u2 = u
        z = gfx.lerp(z0, z1, u2)
        surf = self.frame_surface(t_local if t_local is not None else t)
        sw, sh = self.w, self.h
        # photo plates are 1.2x the frame (spare margin for pans); clips are frame-sized, so only zoom gives margin
        sc = z * (0.93 if self.kind == "photo" else max(gfx.W / sw, gfx.H / sh))
        # keep the pan inside the plate: limit by the spare margin at this zoom
        spare_x = max(0.0, (sw * sc - gfx.W) / 2); spare_y = max(0.0, (sh * sc - gfx.H) / 2)
        ox = gfx.clamp(dx * (u2 - 0.5), -spare_x, spare_x); oy = gfx.clamp(dy * (u2 - 0.5), -spare_y, spare_y)
        cr.save()
        cr.translate(gfx.W / 2 + ox, gfx.H / 2 + oy); cr.scale(sc, sc); cr.translate(-sw / 2, -sh / 2)
        cr.set_source_surface(surf, 0, 0); cr.get_source().set_filter(cairo.FILTER_BILINEAR)
        cr.paint_with_alpha(a)
        cr.restore()


class ClipReader:
    """Sequential frame reader for a B-roll clip (loops). Restarts ffmpeg only when time jumps."""
    def __init__(self, path, duotone=0.0, w=1920, h=1080, fps=30):
        self.path, self.w, self.h, self.fps = path, w, h, fps
        self.lut = duotone_lut() if duotone > 0 else None; self.duo = duotone
        self.proc = None; self.next_i = None; self.last = None; self.last_i = None
        try:
            self.dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path]).strip())
        except Exception:
            self.dur = 10.0

    def _start(self, i):
        if self.proc: self.proc.kill(); self.proc.wait()
        ss = (i / self.fps) % max(0.1, self.dur)
        self.proc = subprocess.Popen(["ffmpeg", "-v", "error", "-stream_loop", "-1", "-ss", f"{ss:.3f}", "-i", self.path,
                                      "-vf", f"scale={self.w}:{self.h}:force_original_aspect_ratio=increase,crop={self.w}:{self.h},fps={self.fps}",
                                      "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        self.next_i = i

    def at(self, t_local):
        i = max(0, int(t_local * self.fps))
        if i == self.last_i: return self.last
        if self.proc is None or self.next_i is None or i < self.next_i or i > self.next_i + 45:
            self._start(i)
        n = self.w * self.h * 3; raw = None
        while self.next_i <= i:
            raw = self.proc.stdout.read(n); self.next_i += 1
            if len(raw) < n: self._start(i); raw = self.proc.stdout.read(n); self.next_i = i + 1; break
        arr = np.frombuffer(raw, np.uint8).reshape(self.h, self.w, 3)
        if self.lut is not None: arr = apply_duotone(arr, self.lut, self.duo)
        self.last = to_surface(np.ascontiguousarray(arr)); self.last_i = i
        return self.last


def kb_for(index, scene_id=""):
    k = (index + int(hashlib.md5(scene_id.encode()).hexdigest()[:2], 16) % 3) % len(KB_ORDER)
    return KB_ORDER[k]
