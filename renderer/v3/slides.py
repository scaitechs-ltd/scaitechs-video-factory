"""Scene family "slide": the version-1 house look (white header bar, panel card, multi-box diagrams with highlights,
table rows, check lists, code windows), animated: staggered entrances, sliding / scaling boxes, a moving highlight,
connector arrows drawing in, counters (22 Dec 2026).

One class, Slide, picks its layout from the cue kind and its data:
  sl_flow     boxes in a row joined by arrows that draw in; highlight ring travels with the narration
  sl_grid     many short items (timeline) in a 2-row grid with numbered badges
  sl_stack    operator / platform / three blocks stack (architecture), or workloads -> bundles (map)
  sl_table    matrix / comparison: navy header, rows slide in, ticks and crosses pop, highlight band moves
  sl_check    check list with ticks on the spoken word, counter n/N and progress ring
  sl_code     code window (traffic lights) typing in, moving line highlight; or before -> after rows
  sl_bars     counters counting up + bars growing (metric / chart), ceiling line for limits
  sl_point    key-point card (kinetic) or pitfall -> fix boxes
  sl_recap    numbered takeaways (last chapter)
"""
import math, re
import cairo
from . import gfx, kit
from .gfx import (W, H, src, text, para, box, shadow, arrow, check_mark, cross_mark, ring, icon, icon_for, lin, ease, out_cubic,
                  out_back, out_expo, clamp, lerp, font, tw, wrap, fit_size, mix)

M = kit.MARGIN
PANEL = (80, 214, 1840, 912)
HEADER_H = 92


def caps(s):
    s = s or ""
    for a, b in ((r"\bOracle\b", "ORACLE"), (r"\bSQL Server\b", "SQL SERVER"), (r"\bDb2\b", "DB2")):
        s = re.sub(a, b, s)
    return s.replace("->", "→")


def items_of(v):
    return [x.strip() for x in re.split(r";", v or "") if x.strip()]


def V1():
    P = gfx.P
    return {"bg": mix("paper", "#E8F1FC", 0.5), "navy": P["ink"], "ink": P["ink"], "body": P["body"], "accent": P["cyan"],
            "line": P["line"], "red": "#D93F45", "red_bg": "#FDECEC", "amber": "#C77A00", "amber_bg": "#FFF3DA",
            "green": "#1E9A62", "green_bg": "#E6F6EE", "blue_bg": mix("paper2", "#FFFFFF", 0.2), "blue": P["blue"]}


class Slide:
    """Mixin-free scene: same interface as scenes.Scene (setup/sched/schedule/draw)."""
    mode = "light"; captions = True; family = "slide"

    def __init__(self, sc, ctx):
        from .scenes import Scene  # noqa: F401 (same contract)
        self.sc, self.ctx, self.a, self.p = sc, ctx, sc.get("attrs", {}), sc.get("payload") or {}
        self.t0, self.t1 = sc["t0"], sc["t1"]; self.d = max(0.5, self.t1 - self.t0)
        self.id = ctx.id; self.heading = caps(self.a.get("text", ""))
        self.steps = [s for s in sc.get("steps", []) if s.get("t") is not None]
        self.c = V1()
        self.kind = sc["kind"]
        self.build()
        if sc.get("layout_alt") and self.layout == sc["layout_alt"]:
            self.layout += "_b"

    # ---------------------------------------------------------------- timing helpers
    def at(self, phrase, default):
        return self.ctx.find(phrase, self.t0, self.t1, default)

    def spread(self, labels, start=0.5, maxstep=0.75, end_frac=0.7):
        """Entrance time per item: the spoken word when the narration names it, else evenly spread."""
        n = max(1, len(labels)); step = min(maxstep, max(0.18, (self.d * end_frac - start) / n))
        out, last = [], self.t0 + start - 0.05
        for i, lab in enumerate(labels):
            dflt = self.t0 + start + i * step
            key = next((w for w in re.findall(r"[A-Za-z0-9]+", lab or "") if len(w) > 3 and w.lower() not in ("maximo", "application", "suite")), None)
            tt = self.ctx.find(key, last + 0.05, self.t1 - 0.4, None) if key else None
            if tt is None or tt > dflt + 3.0: tt = dflt
            tt = max(tt, last + 0.15); out.append(tt); last = tt
        return out

    def sched(self):
        return [(x, "item") for x in getattr(self, "ti", [])] + [(s["t"], "step") for s in self.steps]

    def schedule(self):
        ev = [(self.t0, "cut"), (self.t0 + 0.25, "panel")] + [(t, l) for t, l in self.sched() if self.t0 < t < self.t1]
        return sorted(ev)

    # ---------------------------------------------------------------- data
    def build(self):
        k, a, p = self.kind, self.a, self.p
        mo = (a.get("motion") or "").lower()
        self.icons = []
        self.merge = None
        if k == "slide":   # rewrite cues: `[[XX slide | layout=v1_* ...]]` (22 Dec 2026)
            lay = (a.get("layout") or "v1_boxes").split()[0].strip(",")
            k = {"v1_checklist": "checklist", "v1_comparison": "pair", "v1_counters": "metric", "v1_matrix": "matrix",
                 "v1_pitfall": "pitfall"}.get(lay, "boxes")
            self.kind = k
        if k == "counters": k = self.kind = "metric"
        if k == "pair":
            self.layout = "sl_pair"
            self.pair = [tuple(x.strip() for x in (a.get(side) or "").partition(":")[::2]) for side in ("left", "right")]
            self.ti = self.spread([x[0] for x in self.pair], 0.5, 1.6, 0.7)
            return
        if k == "boxes":
            st = items_of(a.get("boxes") or a.get("rows") or a.get("steps") or a.get("items") or p.get("boxes") and ";".join(map(str, p["boxes"])))
            if not st:   # no list in the cue: split a heading like "Extract, cleanse, template, validate"
                parts = [x.strip() for x in re.split(r",|;| then ", self.heading) if x.strip()]
                st = [x[:1].upper() + x[1:] for x in parts] if len(parts) >= 2 else []
            if not st:   # nothing to list: key-point card of the heading
                self.kind = "kinetic"; return self.build()
            self.items = st
            long_ = any(":" in x for x in st) or sum(len(x) for x in st) / len(st) > 30
            self.layout = "sl_rows" if long_ else ("sl_grid" if len(st) > 6 else "sl_flow")
            self.ti = self.spread([x.split(":")[0] for x in st], 0.5, 1.0 if len(st) <= 6 else 0.5, 0.8)
            return
        if k in ("pip", "presenter") and not self.sc.get("_recap"):
            k = "kinetic"; self.kind = "kinetic"
            if not self.heading: self.heading = caps(a.get("main", ""))[:90]
        if k in ("matrix", "comparison", "risk_heatmap"):
            self.layout = "sl_table"
            cols = [str(x) for x in (p.get("columns") or items_of(a.get("cols")))]
            rows = []
            for r in p.get("rows") or []:
                if isinstance(r, dict):
                    lab = str(r.get("row") or next(iter(r.values())))
                    rows.append([lab] + [str(r.get(c, "")) for c in cols])
                elif isinstance(r, list):
                    rows.append([str(x) for x in r])
            if not rows:
                for r in items_of(a.get("rows")):
                    lab, _, rest = r.partition(":")
                    cells = [x.strip() for x in re.split(r"/|->|→", rest)] if rest else []
                    rows.append([lab.strip()] + (cells + [""] * len(cols))[:len(cols)])
                if k == "comparison" and "->" in (a.get("rows") or ""):
                    self.merge = (a.get("rows").split("->")[-1]).strip()
            self.cols, self.rows = cols, rows
            self.ti = self.spread([r[0] for r in rows], 0.6, 1.2)

        elif k == "checklist":
            self.layout = "sl_check"; self.items = items_of(a.get("items")) or [str(x) for x in p.get("items", [])]
            self.ti = self.spread(self.items, 0.6, 1.4, 0.85)
        elif k in ("code", "code_diff"):
            self.layout = "sl_code"
            self.code = (p.get("code") or "").rstrip("\n").split("\n")
            self.swap = [l for l in self.code if "->" in l]
            if len(self.swap) >= 2:
                self.rows = [tuple(x.strip() for x in l.lstrip("# ").split("->", 1)) for l in self.swap]
                self.ti = self.spread([r[0] for r in self.rows], 0.6, 1.5, 0.8)
            else:
                self.swap = []
                self.ti = [self.t0 + 0.6 + i * 0.7 for i in range(len(self.code))]
            self.hl_words = [w for w in ("NVL", "SYSDATE", "ROWNUM", "DECODE", "never") if any(w in l for l in self.code)]
        elif k in ("chart", "metric"):
            self.layout = "sl_bars"
            bars = []
            for c in p.get("counters") or []:
                bars.append((str(c.get("label", "")), num(c.get("value", 0)), str(c.get("colour", "blue"))))
            if p.get("series") and p.get("groups"):
                for gi, g in enumerate(p["groups"]):
                    for s in p["series"]:
                        v = s["values"][gi] if gi < len(s.get("values", [])) else 0
                        bars.append((f"{g} · {s['name']}", num(v), "blue" if "new" in s["name"].lower() or "migrat" in s["name"].lower() else "slate"))
            self.ceiling = None
            if not bars:
                labs = re.findall(r"\(([^)]*)\)", a.get("motion", ""))
                labs = [x.strip() for x in (labs[0].split(",") if labs else ["bundle", "node", "zone"])]
                bars = [(f"Per {l}", v, "blue") for l, v in zip(labs, (62, 48, 81))]
                self.ceiling = "year 3" if "year" in mo else "ceiling"
            self.bars = bars
            self.ti = self.spread([b[0] for b in bars], 0.6, 1.0, 0.7)
        elif k in ("pitfall",):
            fix = caps(a.get("fix", "")).replace("Fix:", "").strip()
            if not fix:
                m = re.search(r"flips to (?:a |the |blue )?['\"‘“]([^'\"’”]+)", a.get("motion", ""))
                fix = m.group(1) if m else (self.steps[0].get("text") if self.steps and self.steps[0].get("text") else "Fix it at the source")
            self.layout = "sl_point"; self.pit = (self.heading.replace("Pitfall:", "").strip(), fix)
            self.ti = [self.t0 + 0.4, self.at("fix", self.t0 + self.d * 0.55) or self.t0 + self.d * 0.55]
        elif k == "kinetic":
            self.layout = "sl_point"; self.pit = None
            self.words = self.heading.split()
            self.ti, last = [], self.t0 + 0.2
            for w in self.words:
                tt = self.ctx.find(w, last, self.t1 - 0.3)
                if tt is None or tt - last > 0.9: tt = last + 0.2
                self.ti.append(max(last, tt - 0.05)); last = self.ti[-1] + 0.1
        elif k in ("pip", "presenter") and self.ctx.plan.get("_takeaways"):
            self.layout = "sl_recap"
            self.items = [f"{x['short']}: {x['take']}" if x.get("take") else x["short"] for x in self.ctx.plan["_takeaways"]]
            self.ti = [self.t0 + 0.5 + i * min(0.35, (self.d - 1.2) / max(1, len(self.items))) for i in range(len(self.items))]
        elif k == "architecture":
            self.layout = "sl_stack"
            if "one to one" in mo or "into bundles" in mo:
                m = re.search(r"bundles ([\w ,]+?)(;|$)", mo)
                self.items = [x.strip() for x in re.split(r",| and ", m.group(1))] if m else ["ui", "cron", "mea", "report"]
                self.map = True
                self.ti = self.spread([x for x in self.items], 0.6, 0.7)
                self.tx = self.at("blended", self.t0 + self.d * 0.75)
            else:
                m = re.search(r"as named: ([^;]+)", mo)
                self.items = [x.strip() for x in re.split(r",", m.group(1))] if m else ["storage", "high availability", "backups"]
                self.map = False
                self.top = self.at("operators", self.t0 + 0.5)
                self.ti = self.spread(self.items, 1.2, 1.4, 0.8)
        else:   # migration_path, timeline, anything with steps / stages
            st = [str(x) for x in (p.get("stages") or [])] or items_of(a.get("steps"))
            if not st:
                fr, to = items_of(a.get("from")), items_of(a.get("to"))
                st = fr + to
            if not st: st = [self.heading]
            self.items = st
            self.layout = "sl_grid" if len(st) > 6 else "sl_flow"
            self.ti = self.spread(st, 0.5, 0.9 if len(st) <= 6 else 0.32, 0.75)
            if self.kind == "migration_path" and self.a.get("from") and ";" in self.a.get("from", "") and not p.get("stages"):
                self.lanes = True

    # ---------------------------------------------------------------- chrome
    def chrome(self, cr, t):
        c = self.c
        src(cr, c["bg"]); cr.paint()
        # soft drifting light so the background is never frozen
        g = gfx.radgrad(W * (0.7 + 0.08 * math.sin(t * 0.21)), H * (0.4 + 0.06 * math.cos(t * 0.17)), 20, W * 0.6, [(0, "#FFFFFF", 0.7), (1, "#FFFFFF", 0)])
        cr.set_source(g); cr.paint()
        kh = out_cubic(lin(t, self.t0 - 0.05, 0.35))
        y = -HEADER_H * (1 - kh)
        src(cr, "#FFFFFF"); cr.rectangle(0, y, W, HEADER_H); cr.fill()
        src(cr, c["accent"]); cr.rectangle(0, y + HEADER_H, W * kh, 4); cr.fill()
        kit.paint_logo(cr, "light", 82, y + 22, 48, kh)
        series = self.ctx.plan.get("series") or ""
        text(cr, W - 82, y + 58, series, "medium", 26, c["ink"], kh, "right")
        # title, slides in from the left under a mask
        k = out_cubic(lin(t, self.t0 + 0.08, 0.45))
        cr.save(); cr.rectangle(0, 110, W, 90); cr.clip()
        sz = fit_size(cr, self.heading, "bold", 52, W - 2 * 80 - 40)
        text(cr, 80 - (1 - k) * 200, 178, self.heading, "bold", sz, c["navy"], k)
        cr.restore()
        # panel card scales in
        kp = out_back(lin(t, self.t0 + 0.1, 0.5), 1.2)
        x0, y0, x1, y1 = PANEL
        cr.save(); cr.translate((x0 + x1) / 2, (y0 + y1) / 2); s = 0.94 + 0.06 * clamp(kp); cr.scale(s, s); cr.translate(-(x0 + x1) / 2, -(y0 + y1) / 2)
        shadow(cr, x0, y0, x1 - x0, y1 - y0, r=20, a=0.18 * clamp(kp * 1.5))
        box(cr, x0, y0, x1 - x0, y1 - y0, fill=mix("#FFFFFF", c["bg"], 0.35), stroke=c["line"], lw=2, r=20, a=clamp(kp * 1.5))
        cr.restore()

    def node(self, cr, x, y, w, h, title, body=None, style="node", a=1.0, tsize=30, bsize=22, align="center", badge=None):
        c = self.c
        fills = {"node": ("#FFFFFF", c["navy"]), "red": (c["red_bg"], c["red"]), "green": (c["green_bg"], c["green"]),
                 "amber": (c["amber_bg"], c["amber"]), "blue": (c["blue_bg"], c["accent"]), "navy": (c["navy"], c["navy"]),
                 "grey": ("#EEF1F6", "#B8C2D3")}
        fill, border = fills.get(style, fills["node"])
        box(cr, x, y, w, h, fill=fill, r=14, a=a); box(cr, x, y, w, h, stroke=border, lw=2.4, r=14, a=a)
        tcol = "#FFFFFF" if style == "navy" else (c["red"] if style == "red" else c["navy"])
        bcol = "#DCE6FA" if style == "navy" else c["body"]
        tl = wrap(cr, title, "bold", tsize, w - 40)[:3]
        bl = wrap(cr, body, "regular", bsize, w - 40)[:3] if body else []
        tot = len(tl) * tsize * 1.2 + (10 if bl else 0) + len(bl) * bsize * 1.35
        yy = y + (h - tot) / 2 + tsize * 0.95
        for ln in tl:
            xx = x + w / 2 if align == "center" else x + 24
            text(cr, xx, yy, ln, "bold", tsize, tcol, a, "center" if align == "center" else "left"); yy += tsize * 1.2
        yy += 10 - tsize * 0.2 + bsize * 0.2
        for ln in bl:
            xx = x + w / 2 if align == "center" else x + 24
            text(cr, xx, yy, ln, "regular", bsize, bcol, a, "center" if align == "center" else "left"); yy += bsize * 1.35
        if badge is not None:
            src(cr, c["accent"], a); cr.arc(x + 4, y + 4, 22, 0, 2 * math.pi); cr.fill()
            text(cr, x + 4, y + 13, str(badge), "bold", 24, "#FFFFFF", a, "center")

    def current(self, t, times):
        i = -1
        for k, x in enumerate(times):
            if t >= x: i = k
        return i

    def hl_pos(self, t, times, pos):
        """Interpolated highlight position: glides from item to item (0.35 s) when the next one is named."""
        i = self.current(t, times)
        if i < 0: return None
        if i == 0: return pos[0]
        k = out_cubic(lin(t, times[i], 0.35))
        return tuple(lerp(a, b, k) for a, b in zip(pos[i - 1], pos[i]))

    def float_y(self, t, i, ent):
        return 3.0 * math.sin(t * 1.4 + i * 1.1) * clamp((t - ent - 0.5) / 0.5)

    # ---------------------------------------------------------------- draw
    def draw(self, cr, t):
        self.chrome(cr, t)
        name = self.layout[:-2] if self.layout.endswith("_b") else self.layout
        getattr(self, "d_" + name[3:])(cr, t)
        for s in self.steps:
            kk = out_back(lin(t, s["t"], 0.45))
            if kk > 0 and s.get("text"):
                cr.save(); cr.translate(0, (1 - clamp(kk)) * 40)
                kit.tag(cr, PANEL[0] + 40, PANEL[3] - 76, caps(s["text"]), "amber", clamp(kk), 26); cr.restore()

    def d_rows(self, cr, t):
        """Version-1 rows: 'Title: body' boxes slide in one by one, highlight bar moves to the one being named."""
        x0, y0, x1, y1 = PANEL; c = self.c
        n = len(self.items); rh = min(112, (y1 - y0 - 80) / n - 12)
        cur = self.current(t, self.ti)
        for i, (it, ts) in enumerate(zip(self.items, self.ti)):
            k = out_cubic(lin(t, ts, 0.45)); y = y0 + 40 + i * (rh + 12)
            if k <= 0: continue
            ti_, _, body = it.partition(":")
            x = x0 + 60 + (1 - k) * (160 if i % 2 else -160)
            box(cr, x, y, x1 - x0 - 120, rh, fill=c["blue_bg"] if i == cur else "#FFFFFF", stroke=c["line"], lw=2, r=12, a=k)
            src(cr, c["accent"], k); cr.arc(x + 46, y + rh / 2, min(24, rh / 2 - 6), 0, 2 * math.pi); cr.fill()
            text(cr, x + 46, y + rh / 2 + 9, str(i + 1), "bold", 24, "#FFFFFF", k, "center")
            tsz = 30 if rh > 80 else 26
            if body.strip():
                w1 = min(560, tw(cr, ti_, "bold", tsz) + 20)
                text(cr, x + 96, y + rh / 2 + 10, caps(ti_.strip()), "bold", fit_size(cr, caps(ti_.strip()), "bold", tsz, 540), c["navy"], k)
                para(cr, x + 110 + w1, y + rh / 2 + 9, caps(body.strip()), "regular", tsz - 4, c["body"], x1 - x0 - 300 - w1, 1.15, k, maxlines=2)
            else:
                para(cr, x + 96, y + rh / 2 + 10, caps(it), "bold", tsz, c["navy"], x1 - x0 - 260, 1.15, k, maxlines=2)
        if cur >= 0:
            ky = lerp(y0 + 40 + max(0, cur - 1) * (rh + 12), y0 + 40 + cur * (rh + 12), out_cubic(lin(t, self.ti[cur], 0.35)))
            src(cr, c["accent"]); cr.rectangle(x0 + 44, ky + 8, 8, rh - 16); cr.fill()

    def d_pair(self, cr, t):
        """Version-1 comparison: two boxes slide in from both sides, a 'vs' chip pops between them."""
        x0, y0, x1, y1 = PANEL; c = self.c
        bw, bh = 700, 420; cy = (y0 + y1) / 2
        for i, ((head, body), ts) in enumerate(zip(self.pair, self.ti)):
            k = out_back(lin(t, ts, 0.55))
            if k <= 0: continue
            x = (x0 + 110 if i == 0 else x1 - 110 - bw) + (1 - clamp(k)) * (-300 if i == 0 else 300)
            self.node(cr, x, cy - bh / 2 + self.float_y(t, i, ts), bw, bh, caps(head), caps(body), "grey" if i == 0 else "blue", clamp(k), 44, 30)
        kv = out_back(lin(t, self.ti[-1] - 0.2, 0.4))
        if kv > 0:
            src(cr, c["navy"], clamp(kv)); cr.arc((x0 + x1) / 2, cy, 54 * clamp(kv), 0, 2 * math.pi); cr.fill()
            text(cr, (x0 + x1) / 2, cy + 12, "vs", "bold", 34, "#FFFFFF", clamp(kv), "center")
        cur = self.current(t, self.ti)
        if cur >= 0:
            x = x0 + 110 if cur == 0 else x1 - 110 - bw
            box(cr, x - 12, cy - bh / 2 - 12, bw + 24, bh + 24, stroke=c["accent"], lw=6, r=20, a=0.6 + 0.4 * math.sin(t * 5))

    def d_lanes(self, cr, t):
        """Several sources -> one target (fan-in), arrows draw in as each source is named."""
        x0, y0, x1, y1 = PANEL; c = self.c
        fr, to = items_of(self.a.get("from")), items_of(self.a.get("to")) or [self.heading]
        n = len(fr); bh = 150; gap = 50; top = (y0 + y1) / 2 - (n * bh + (n - 1) * gap) / 2
        tx, tw_, th = x1 - 560, 460, 220; ty = (y0 + y1) / 2 - th / 2
        kt = out_back(lin(t, self.ti[-1] if len(self.ti) > n else self.t0 + 1.2, 0.5))
        for i, (it, ts) in enumerate(zip(fr, self.ti)):
            k = out_cubic(lin(t, ts, 0.45)); y = top + i * (bh + gap)
            self.node(cr, x0 + 100 - (1 - k) * 140, y + self.float_y(t, i, ts), 460, bh, caps(it), "same engine", "node", k, 34)
            arrow(cr, x0 + 580, y + bh / 2, tx - 20, ty + th / 2 + (i - (n - 1) / 2) * 40, c["accent"], 5, 1, ein_(t, ts + 0.3, 0.5), head=20)
        if kt > 0:
            cr.save(); cr.translate(tx + tw_ / 2, ty + th / 2); cr.scale(clamp(kt), clamp(kt))
            self.node(cr, -tw_ / 2, -th / 2, tw_, th, caps(to[0]), "lowest risk", "navy", 1, 36, 24); cr.restore()
            box(cr, tx - 12, ty - 12, tw_ + 24, th + 24, stroke=c["accent"], lw=6, r=20, a=(0.6 + 0.4 * math.sin(t * 5)) * clamp(kt))

    def d_flow(self, cr, t):
        if getattr(self, "lanes", False): return self.d_lanes(cr, t)
        n = len(self.items); x0, y0, x1, y1 = PANEL
        gap = 90; bw = min(420, (x1 - x0 - 120 - gap * (n - 1)) / n); bh = 230
        tot = n * bw + (n - 1) * gap; sx = (x0 + x1 - tot) / 2; by = (y0 + y1) / 2 - bh / 2 - 10
        alt = self.layout.endswith("_b")
        pos = []
        for i, (it, ts) in enumerate(zip(self.items, self.ti)):
            x = sx + i * (bw + gap); y = by + (60 if alt and i % 2 else (-60 if alt else 0))
            pos.append((x, y))
            k = out_back(lin(t, ts, 0.5))
            if k <= 0: continue
            fy = self.float_y(t, i, ts)
            last = i == n - 1
            style = "navy" if last else ("blue" if i == self.current(t, self.ti) else "node")
            cr.save(); cr.translate(x + bw / 2, y + bh / 2 + (1 - clamp(k)) * 80 + fy); cr.scale(0.8 + 0.2 * k, 0.8 + 0.2 * k)
            self.node(cr, -bw / 2, -bh / 2, bw, bh, caps(it), None, style, clamp(k * 1.4), tsize=fit_size(cr, max(caps(it).split(), key=len), "bold", 32, bw - 50), badge=i + 1)
            cr.restore()
            if i:
                px, py = pos[i - 1]
                arrow(cr, px + bw + 12, py + bh / 2, x - 12, y + bh / 2, self.c["navy"], 4, 1, ein_(t, ts - 0.25, 0.4), head=18)
        p = self.hl_pos(t, self.ti, pos)
        if p:
            pulse = 0.65 + 0.35 * math.sin(t * 5)
            box(cr, p[0] - 12, p[1] - 12 + self.float_y(t, 0, self.ti[0]), bw + 24, bh + 24, stroke=self.c["accent"], lw=6, r=20, a=pulse)
        # counter chip
        i = self.current(t, self.ti)
        if i >= 0:
            lab = f"Step {i + 1} of {n}"
            kit.tag(cr, x1 - 60, y0 + 34, lab, "blue", ein_(t, self.ti[0], 0.3), 24, align="right")

    def d_grid(self, cr, t):
        n = len(self.items); x0, y0, x1, y1 = PANEL
        cols = (n + 1) // 2; gx = 26; bw = (x1 - x0 - 120 - gx * (cols - 1)) / cols; bh = 210
        pos = []
        for i, (it, ts) in enumerate(zip(self.items, self.ti)):
            r, cidx = divmod(i, cols)
            x = x0 + 60 + cidx * (bw + gx); y = y0 + 90 + r * (bh + 80)
            pos.append((x, y))
            k = out_back(lin(t, ts, 0.4))
            if k <= 0: continue
            dx = (1 - clamp(k)) * (-120 if r == 0 else 120)
            self.node(cr, x + dx, y + self.float_y(t, i, ts), bw, bh, caps(it), None, "blue" if i == self.current(t, self.ti) else "node", clamp(k * 1.3),
                      tsize=26, badge=i + 1)
        # line that draws under both rows (timeline)
        for r in range(2):
            yl = y0 + 90 + r * (bh + 80) + bh + 30
            seg = [p for j, p in enumerate(pos) if j // cols == r]
            if not seg: continue
            kk = clamp((t - self.ti[r * cols]) / max(0.3, (self.ti[min(len(self.ti) - 1, r * cols + cols - 1)] - self.ti[r * cols]) + 0.3))
            src(cr, self.c["line"]); cr.set_line_width(6); cr.move_to(seg[0][0], yl); cr.line_to(seg[-1][0] + bw, yl); cr.stroke()
            src(cr, self.c["accent"]); cr.move_to(seg[0][0], yl); cr.line_to(lerp(seg[0][0], seg[-1][0] + bw, kk), yl); cr.stroke()
        p = self.hl_pos(t, self.ti, pos)
        if p: box(cr, p[0] - 8, p[1] - 8, bw + 16, bh + 16, stroke=self.c["accent"], lw=5, r=18, a=0.6 + 0.4 * math.sin(t * 5))

    def d_stack(self, cr, t):
        x0, y0, x1, y1 = PANEL; c = self.c
        if self.map:
            n = len(self.items)
            for i, (it, ts) in enumerate(zip(self.items, self.ti)):
                y = y0 + 70 + i * 125
                k = out_cubic(lin(t, ts - 0.2, 0.4))
                self.node(cr, x0 + 80 - (1 - k) * 100, y, 420, 100, f"{it} workload", None, "node", k, 30)
                arrow(cr, x0 + 520, y + 50, x1 - 560, y + 50, c["accent"], 5, 1, ein_(t, ts, 0.45), head=20)
                kb = out_back(lin(t, ts + 0.35, 0.4))
                if kb > 0:
                    cr.save(); cr.translate(x1 - 540, y + 50); cr.scale(clamp(kb), clamp(kb))
                    self.node(cr, 0, -50, 460, 100, f"{it} bundle", "own baseline", "navy", 1, 30, 20); cr.restore()
            kx = ein_(t, self.tx - 0.3, 0.4)
            if kx > 0:
                y = y0 + 70 + n * 125 + 10
                self.node(cr, (x0 + x1) / 2 - 260, y, 520, 80, "One blended number", None, "red", kx, 28)
                cross_mark(cr, (x0 + x1) / 2 + 300, y + 40, 46, "red", kx, ein_(t, self.tx, 0.4))
            return
        cx = (x0 + x1) / 2
        ko = out_back(lin(t, self.top, 0.5))
        if ko > 0:
            cr.save(); cr.translate(cx, y0 + 120); cr.scale(clamp(ko), clamp(ko))
            self.node(cr, -260, -60, 520, 120, "Operator", "reconciles the suite, all the time", "navy", 1, 36, 22)
            icon(cr, "gear", -215, 0, 52, "cyan", 1, t=t * 2); cr.restore()
        km = out_cubic(lin(t, self.t0 + 0.4, 0.5))
        self.node(cr, cx - 420, y0 + 250 + (1 - km) * 60, 840, 110, "Maximo Application Suite", None, "blue", km, 34)
        a2 = ein_(t, self.top + 0.2, 0.5)
        if a2 > 0:
            arrow(cr, cx, y0 + 182, cx, y0 + 244, c["navy"], 4, 1, a2, head=16)
            # reconcile loop: a dot circling the operator -> suite pair
            ang = t * 2.2
            src(cr, c["accent"], a2); cr.arc(cx + 470 * math.cos(ang) * 0.95, y0 + 210 + 90 * math.sin(ang), 9, 0, 2 * math.pi); cr.fill()
        n = len(self.items); bw = 400; gap = 50; sx = cx - (n * bw + (n - 1) * gap) / 2
        for i, (it, ts) in enumerate(zip(self.items, self.ti)):
            k = out_back(lin(t, ts, 0.45))
            if k <= 0: continue
            x = sx + i * (bw + gap); y = y0 + 470
            cr.save(); cr.translate(x + bw / 2, y + 90 - (1 - clamp(k)) * 160); cr.scale(clamp(k), clamp(k))
            self.node(cr, -bw / 2, -90, bw, 180, it.capitalize(), "DB2", "node", 1, 34, 24)
            cr.restore()
            arrow(cr, cx, y0 + 362, x + bw / 2, y - 6, c["navy"], 3, 0.7, ein_(t, ts, 0.4), head=14)
        p = self.hl_pos(t, self.ti, [(sx + i * (bw + gap), y0 + 470) for i in range(n)])
        if p: box(cr, p[0] - 10, p[1] - 10, bw + 20, 200, stroke=c["accent"], lw=6, r=20, a=0.6 + 0.4 * math.sin(t * 5))

    def d_table(self, cr, t):
        x0, y0, x1, y1 = PANEL; c = self.c
        ncol = len(self.cols); lw = 600 if ncol >= 3 else 560
        cw = (x1 - x0 - 120 - lw) / max(1, ncol); rh = 120 if len(self.rows) <= 3 else 92
        X = x0 + 60; Y = y0 + 60
        kh = out_cubic(lin(t, self.t0 + 0.3, 0.4))
        cr.save(); cr.rectangle(X, Y, (x1 - x0 - 120) * kh, 90); cr.clip()
        box(cr, X, Y, x1 - x0 - 120, 86, fill=c["navy"], r=12)
        for j, col in enumerate(self.cols):
            text(cr, X + lw + j * cw + cw / 2, Y + 56, caps(col), "bold", fit_size(cr, caps(col), "bold", 30, cw - 30), "#FFFFFF", 1, "center")
        cr.restore()
        cur = self.current(t, self.ti)
        for i, (row, ts) in enumerate(zip(self.rows, self.ti)):
            k = out_cubic(lin(t, ts - 0.1, 0.45))
            if k <= 0: continue
            y = Y + 106 + i * (rh + 16); dx = (1 - k) * 300
            fill = c["blue_bg"] if i == cur else "#FFFFFF"
            box(cr, X + dx, y, x1 - x0 - 120, rh, fill=fill, stroke=c["line"], lw=2, r=12, a=k)
            para(cr, X + 28 + dx, y + rh / 2 + 10 - (14 if len(wrap(cr, row[0], "bold", 28, lw - 50)) > 1 else 0), caps(row[0]), "bold", 28, c["navy"], lw - 50, 1.15, k, maxlines=2)
            for j, cell in enumerate(row[1:ncol + 1]):
                cx = X + lw + j * cw + cw / 2 + dx; cy = y + rh / 2
                kc = out_back(lin(t, ts + 0.15 + j * 0.12, 0.35))
                if kc <= 0: continue
                v = str(cell).strip().lower()
                if v in ("yes", "true", "y", "✓"):
                    check_mark(cr, cx, cy, 34 * clamp(kc), "green", clamp(kc))
                elif v in ("no", "false", "n", "✗"):
                    cross_mark(cr, cx, cy, 30 * clamp(kc), "red", clamp(kc))
                else:
                    text(cr, cx, cy + 10, caps(cell), "semi", fit_size(cr, caps(cell), "semi", 28, cw - 30), c["body"], clamp(kc), "center")
        # moving highlight bar on the left edge of the current row
        if cur >= 0:
            ky = lerp(Y + 106 + max(0, cur - 1) * (rh + 16), Y + 106 + cur * (rh + 16), out_cubic(lin(t, self.ti[cur], 0.35)))
            src(cr, c["accent"]); cr.rectangle(X - 14, ky + 10, 8, rh - 20); cr.fill()
        if self.merge:
            km = ein_(t, self.at("combine", self.t0 + self.d * 0.7), 0.5)
            if km > 0:
                yb = Y + 106 + len(self.rows) * (rh + 16) + 10
                for j in range(ncol):
                    arrow(cr, X + lw + j * cw + cw / 2, yb, X + lw + (ncol - 1) * cw / 2 + cw / 2, yb + 70, c["accent"], 4, km, km, head=14)
                kit.tag(cr, X + lw + ncol * cw / 2 + 40, yb + 50, caps(self.merge), "blue", km, 26)

    def d_check(self, cr, t):
        x0, y0, x1, y1 = PANEL; c = self.c
        n = len(self.items); rh = min(110, (y1 - y0 - 120) / max(1, n) - 14)
        done = self.current(t, self.ti) + 1
        for i, (it, ts) in enumerate(zip(self.items, self.ti)):
            k = out_cubic(lin(t, self.t0 + 0.4 + i * 0.12, 0.4))
            y = y0 + 60 + i * (rh + 14); x = x0 + 70 - (1 - k) * 120
            on = t >= ts
            box(cr, x, y + self.float_y(t, i, ts) * 0.5, 1000, rh, fill=c["green_bg"] if on else "#FFFFFF", stroke=c["green"] if on else c["line"], lw=2, r=14, a=k)
            box(cr, x + 26, y + rh / 2 - 24, 48, 48, fill="#FFFFFF", stroke=c["green"] if on else "#B8C2D3", lw=3, r=10, a=k)
            if on: check_mark(cr, x + 50, y + rh / 2, 30, "green", 1, ein_(t, ts, 0.3))
            text(cr, x + 100, y + rh / 2 + 12, caps(it), "bold" if on else "semi", 34, c["navy"] if on else c["body"], k)
        # counter + ring
        cx, cy = x1 - 330, (y0 + y1) / 2
        kr = out_back(lin(t, self.t0 + 0.3, 0.5))
        if kr > 0:
            cr.save(); cr.translate(cx, cy); cr.scale(clamp(kr), clamp(kr))
            ring(cr, 0, 0, 190, done / max(1, n), c["green"], 22, 1, "#B8C2D3", 0.5)
            text(cr, 0, 30, f"{done}/{n}", "hero", 110, c["navy"], 1, "center")
            text(cr, 0, 90, "CHECKED", "semi", 24, c["body"], 1, "center", track=4)
            cr.restore()
        if "read-only" in (self.a.get("motion") or ""):
            kit.tag(cr, x1 - 520, y0 + 40, "READ-ONLY", "amber", ein_(t, self.t0 + 0.6, 0.3), 24)

    def d_code(self, cr, t):
        x0, y0, x1, y1 = PANEL; c = self.c
        if self.swap:
            hw = (x1 - x0 - 200) / 2
            text(cr, x0 + 60 + hw / 2, y0 + 70, "BEFORE", "semi", 26, c["red"], ein_(t, self.t0 + 0.3, 0.3), "center", track=4)
            text(cr, x1 - 60 - hw / 2, y0 + 70, "NOW", "semi", 26, c["green"], ein_(t, self.t0 + 0.3, 0.3), "center", track=4)
            cur = self.current(t, self.ti)
            for i, ((a_, b_), ts) in enumerate(zip(self.rows, self.ti)):
                y = y0 + 110 + i * 170
                k = out_cubic(lin(t, ts - 0.2, 0.4))
                if k <= 0: continue
                never = b_.strip().lower().startswith("never")
                self.node(cr, x0 + 60 - (1 - k) * 120, y, hw, 130, a_.capitalize(), None, "grey", k, 30)
                kk = out_back(lin(t, ts + 0.5, 0.45))
                arrow(cr, x0 + 70 + hw, y + 65, x1 - 70 - hw, y + 65, c["navy"], 4, 1, ein_(t, ts + 0.2, 0.35), head=16)
                if kk > 0:
                    cr.save(); cr.translate(x1 - 60 - hw / 2, y + 65); cr.scale(clamp(kk), clamp(kk))
                    if never:
                        self.node(cr, -hw / 2, -65, hw, 130, "Never", "edit inside a pod", "red", 1, 34, 22)
                    else:
                        box(cr, -hw / 2, -65, hw, 130, fill="#0E1A2E", r=14)
                        text(cr, -hw / 2 + 30, 10, "$ " + b_, "mono", fit_size(cr, "$ " + b_, "mono", 26, hw - 60), "#7CE3A1", 1)
                    cr.restore()
                if i == cur:
                    box(cr, x0 + 48, y - 12, x1 - x0 - 96, 154, stroke=c["accent"], lw=4, r=18, a=0.5 + 0.4 * math.sin(t * 5))
            return
        wx, ww = x0 + 60, x1 - x0 - 120
        wh = min(y1 - y0 - 100, 200 + 70 * len(self.code)); wy = (y0 + y1) / 2 - wh / 2 - 30
        k = out_back(lin(t, self.t0 + 0.25, 0.5))
        cr.save(); cr.translate(wx + ww / 2, wy + wh / 2); s = 0.85 + 0.15 * clamp(k); cr.scale(s, s); cr.translate(-ww / 2, -wh / 2)
        shadow(cr, 0, 0, ww, wh, r=14, a=0.2)
        box(cr, 0, 0, ww, wh, fill="#FFFFFF", stroke="#C9D3E3", lw=2, r=14)
        box(cr, 0, 0, ww, 54, fill="#E9EEF6", r=14); src(cr, "#E9EEF6"); cr.rectangle(0, 30, ww, 24); cr.fill()
        for i, col in enumerate(("#F0716B", "#F5C04E", "#5BC777")):
            src(cr, col); cr.arc(30 + i * 26, 27, 8, 0, 2 * math.pi); cr.fill()
        text(cr, 120, 36, "saved_query.sql  ·  illustrative", "semi", 20, c["ink"])
        y = 120; cur = self.current(t, self.ti)
        for i, (ln, ts) in enumerate(zip(self.code, self.ti)):
            n = int(len(ln) * clamp((t - ts) / 0.9))
            if n <= 0: continue
            if i == cur or (cur == len(self.code) - 1 and i == cur):
                box(cr, 20, y - 40, ww - 40, 56, fill=c["blue_bg"], r=8)
            text(cr, 40, y, f"{i + 1:>2}", "mono", 26, "#9AA8C0")
            sz = fit_size(cr, ln, "mono", 30, ww - 160)
            text(cr, 110, y, ln[:n], "mono", sz, c["navy"])
            # highlight ORACLE-only tokens once typed
            for w in self.hl_words:
                j = ln.find(w)
                if 0 <= j and j + len(w) <= n:
                    font(cr, "mono", sz); xo = cr.text_extents(ln[:j]).x_advance; wl = cr.text_extents(w).x_advance
                    kk = ein_(t, ts + 0.9, 0.3)
                    box(cr, 110 + xo - 4, y - sz, wl + 8, sz * 1.3, fill="amber", r=6, a=0.28 * kk)
                    src(cr, c["amber"], kk); cr.rectangle(110 + xo, y + 8, wl * kk, 4); cr.fill()
            if n < len(ln) and int(t * 4) % 2 == 0:
                font(cr, "mono", sz); src(cr, c["accent"]); cr.rectangle(110 + cr.text_extents(ln[:n]).x_advance + 2, y - sz, 4, sz * 1.1); cr.fill()
            y += 70
        cr.restore()
        chips = [w for w in ("queries", "conditions", "scripts")]
        for j, ch in enumerate(chips):
            tt = self.at(ch, None)
            if tt is None: continue
            kk = out_back(lin(t, tt, 0.4))
            if kk > 0: kit.tag(cr, wx + 40 + j * 260, wy + wh + 30 + (1 - clamp(kk)) * 30, ch, "blue", clamp(kk), 26)

    def d_bars(self, cr, t):
        x0, y0, x1, y1 = PANEL; c = self.c
        n = len(self.bars); vmax = max(1.0, max(b[1] for b in self.bars))
        rh = min(140, (y1 - y0 - 140) / max(1, n) - 20)
        lw = 560
        cur = self.current(t, self.ti)
        for i, ((lab, v, col), ts) in enumerate(zip(self.bars, self.ti)):
            y = y0 + 70 + i * (rh + 20)
            k = out_cubic(lin(t, ts - 0.2, 0.4))
            if k <= 0: continue
            colr = {"slate": "#8A99AD", "red": c["red"], "green": c["green"], "amber": c["amber"]}.get(col, c["blue"])
            self.node(cr, x0 + 60 - (1 - k) * 100, y, lw, rh, caps(lab), None, "blue" if i == cur else "node", k, 26, align="left")
            kb = ease(lin(t, ts, 1.1))
            bw = (x1 - x0 - lw - 340) * (v / vmax) * kb
            bx = x0 + 60 + lw + 40
            box(cr, bx, y + rh * 0.2, max(8, bw), rh * 0.6, fill=colr, r=10, a=k)
            if self.ceiling is None:
                val = v * kb
                s = f"{int(round(val)):,}"
                text(cr, bx + bw + 24, y + rh / 2 + 18, s, "hero", 52, c["navy"], k)
        if self.ceiling:
            kc = ein_(t, self.ti[-1] + 0.8, 0.5)
            if kc > 0:
                xc = x0 + 60 + lw + 40 + (x1 - x0 - lw - 340) * 0.9
                yb = y0 + 50 - (1 - kc) * 80
                src(cr, c["red"], kc); cr.set_line_width(5); cr.set_dash([16, 10]); cr.move_to(xc, yb); cr.line_to(xc, y0 + 70 + n * (rh + 20)); cr.stroke(); cr.set_dash([])
                kit.tag(cr, xc + 16, yb + 10, f"ceiling · {self.ceiling}", "red", kc, 24)
            kit.tag(cr, x1 - 60, y1 - 70, "illustrative", "blue", ein_(t, self.t0 + 0.5, 0.3), 22, align="right")
        elif "synthetic" in (self.a.get("motion") or "") or self.kind == "metric":
            kit.tag(cr, x1 - 60, y1 - 70, "synthetic example", "blue", ein_(t, self.t0 + 0.5, 0.3), 22, align="right")
        if cur >= 0:
            p = self.hl_pos(t, self.ti, [(x0 + 60, y0 + 70 + i * (rh + 20)) for i in range(n)])
            box(cr, p[0] - 10, p[1] - 10, x1 - x0 - 100, rh + 20, stroke=c["accent"], lw=4, r=16, a=0.45 + 0.35 * math.sin(t * 5))

    def d_point(self, cr, t):
        x0, y0, x1, y1 = PANEL; c = self.c
        if self.pit:
            p, f = self.pit; tp, tf = self.ti
            k1 = out_back(lin(t, tp, 0.5))
            sh = 6 * math.sin(t * 40) * (1 - clamp((t - tp - 0.5) / 0.4)) if t > tp + 0.5 else 0
            if k1 > 0:
                cr.save(); cr.translate(x0 + 120 + 360 + sh, (y0 + y1) / 2); cr.scale(clamp(k1), clamp(k1))
                self.node(cr, -360, -170, 720, 340, "Pitfall", p, "red", 1, 44, 32)
                icon(cr, "warn", -300, -110, 54, "red", 1); cr.restore()
            arrow(cr, x0 + 860, (y0 + y1) / 2, x1 - 860 + 60, (y0 + y1) / 2, c["navy"], 6, 1, ein_(t, tf - 0.3, 0.4), head=24)
            k2 = out_back(lin(t, tf, 0.5))
            if k2 > 0:
                cr.save(); cr.translate(x1 - 120 - 360, (y0 + y1) / 2); cr.scale(clamp(k2), clamp(k2))
                self.node(cr, -360, -170, 720, 340, "Fix", f, "green", 1, 44, 32)
                check_mark(cr, -300, -110, 40, "green", 1); cr.restore()
            return
        # key point card: words stagger in, highlighter sweeps under the last word
        kc = out_back(lin(t, self.t0 + 0.1, 0.5))
        cw, ch = 1400, 420; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        cr.save(); cr.translate(cx, cy); cr.scale(0.9 + 0.1 * clamp(kc), 0.9 + 0.1 * clamp(kc))
        box(cr, -cw / 2, -ch / 2, cw, ch, fill=c["navy"], r=24, a=clamp(kc))
        src(cr, c["accent"], clamp(kc)); cr.rectangle(-cw / 2, -ch / 2 + 40, 12, ch - 80); cr.fill()
        text(cr, -cw / 2 + 70, -ch / 2 + 70, "KEY POINT", "semi", 24, c["accent"], clamp(kc), track=5)
        size = 92
        while size > 50 and len(wrap(cr, " ".join(self.words), "bold", size, cw - 160)) > 2: size -= 6
        lines = wrap(cr, " ".join(self.words), "bold", size, cw - 160)
        font(cr, "bold", size); sp = cr.text_extents(" ").x_advance
        idx = 0; ytop = -((len(lines) - 1) * size * 1.15) / 2 + size * 0.45
        for li, ln in enumerate(lines):
            x = -cw / 2 + 80
            for w in ln.split():
                ts = self.ti[min(idx, len(self.ti) - 1)]; k = out_cubic(lin(t, ts, 0.3)); ww = tw(cr, w, "bold", size)
                last = idx == len(self.words) - 1
                if last and k > 0:
                    kh = ein_(t, ts + 0.2, 0.45)
                    box(cr, x - 6, ytop + li * size * 1.15 - size * 0.45, (ww + 12) * kh, size * 0.62, fill=c["accent"], r=8, a=0.55)
                text(cr, x, ytop + li * size * 1.15 + (1 - k) * 40, w, "bold", size, "#FFFFFF", k)
                x += ww + sp; idx += 1
        cr.restore()

    def d_recap(self, cr, t):
        x0, y0, x1, y1 = PANEL; c = self.c
        n = len(self.items); cols = 2 if n > 5 else 1; per = (n + cols - 1) // cols
        cw = (x1 - x0 - 120 - 30 * (cols - 1)) / cols; rh = min(110, (y1 - y0 - 80) / per - 12)
        for i, (it, ts) in enumerate(zip(self.items, self.ti)):
            col, r = divmod(i, per)
            x = x0 + 60 + col * (cw + 30); y = y0 + 40 + r * (rh + 12)
            k = out_cubic(lin(t, ts, 0.4))
            if k <= 0: continue
            box(cr, x + (1 - k) * 80, y, cw, rh, fill="#FFFFFF", stroke=c["line"], lw=2, r=12, a=k)
            src(cr, c["accent"], k); cr.arc(x + 44 + (1 - k) * 80, y + rh / 2, 24, 0, 2 * math.pi); cr.fill()
            text(cr, x + 44 + (1 - k) * 80, y + rh / 2 + 9, str(i + 1), "bold", 24, "#FFFFFF", k, "center")
            para(cr, x + 90 + (1 - k) * 80, y + rh / 2 - 2, caps(it), "semi", 24, c["navy"], cw - 120, 1.15, k, maxlines=2)


def num(v):
    try: return float(str(v).replace(",", ""))
    except (TypeError, ValueError): return 0.0


def ein_(t, t0, d):
    return out_cubic(lin(t, t0, d))
