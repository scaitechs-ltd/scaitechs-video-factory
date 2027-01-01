"""Styled wide PDF for a SCAITECHS article (the master for its video: one idea per page = one scene).

v1.0, 14 Dec 2026 (autopilot). Usage:
    python tools/article_pdf.py spec.json out.pdf
spec.json:
  {"code": "E01", "title": "...", "subtitle": "...", "version": "1.0", "date": "14 December 2026",
   "theme": "maximo|mri|powerbi|oracle", "pages": [
      {"title": "...", "points": ["...", "..."], "takeaway": "...",
       "diagram": "<mermaid source>", "caption": "...", "image": "path.png", "credit": "...", "image_source": "photo|drawn|AI"}],
   "lang": "en|it|es|fr"}
Every page carries the protection line of data/legal_notes.json in the footer. A page with an image must say image_source;
"AI" writes the AI image note under the picture.
Diagrams are rendered with mmdc (Mermaid CLI). Pages are 16:9 (338.7 x 190.5 mm), British English text as given.
No content lives in this tool: drafts stay private until published.
"""
import json, os, subprocess, sys, tempfile, textwrap
from reportlab.lib.colors import HexColor
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import legal_notes  # noqa: E402  (data/legal_notes.json)

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
W, H = 338.7 * mm, 190.5 * mm
PAL = {
    "maximo": {"bg": "#F1F6FD", "navy": "#0B2361", "ink": "#23355D", "accent": "#13A3E6", "panel": "#FFFFFF"},
    "mri": {"bg": "#F0F7F3", "navy": "#0B3B27", "ink": "#1F3A2D", "accent": "#2DB87A", "panel": "#FFFFFF"},
    "powerbi": {"bg": "#FBF8EE", "navy": "#5A4300", "ink": "#4A3A12", "accent": "#E8B800", "panel": "#FFFDF6"},
    "oracle": {"bg": "#FDF3F3", "navy": "#5C0F12", "ink": "#3F1E20", "accent": "#C74634", "panel": "#FFFFFF"},
}


def mermaid_png(src, workdir, idx, accent):
    mmd = os.path.join(workdir, f"d{idx}.mmd")
    png = os.path.join(workdir, f"d{idx}.png")
    # Long left-to-right chains render as a thin strip with tiny text on a half-width panel: turn them top-down.
    if src.lstrip().startswith(("flowchart LR", "graph LR")) and src.count("-->") > 3:
        src = src.replace("flowchart LR", "flowchart TD", 1).replace("graph LR", "graph TD", 1)
    open(mmd, "w").write(src)
    cfg = os.path.join(workdir, "cfg.json")
    json.dump({"theme": "base", "themeVariables": {"primaryColor": "#FFFFFF", "primaryBorderColor": accent,
                                                    "lineColor": "#3A4A68", "fontFamily": "Helvetica", "fontSize": "22px"}},
              open(cfg, "w"))
    r = subprocess.run(["mmdc", "-i", mmd, "-o", png, "-c", cfg, "-b", "transparent", "-w", "900", "-s", "3"],
                       capture_output=True, text=True, timeout=180)
    if r.returncode != 0 or not os.path.exists(png):
        print(f"diagram {idx} failed: {r.stderr[-300:]}", file=sys.stderr)
        return None
    return png


def wrap(c, text, font, size, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if c.stringWidth(t, font, size) <= width:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur:
        lines.append(cur)
    return lines


def chrome(c, P, spec, n, total):
    c.setFillColor(HexColor(P["bg"])); c.rect(0, 0, W, H, stroke=0, fill=1)
    c.setFillColor(HexColor(P["navy"])); c.rect(0, H - 14 * mm, W, 14 * mm, stroke=0, fill=1)
    logo = os.path.join(ROOT, "assets", "brand", "logo_reversed.png")
    if os.path.exists(logo):
        c.drawImage(ImageReader(logo), 10 * mm, H - 11.5 * mm, width=48 * mm, height=9 * mm, mask="auto")
    c.setFillColor(HexColor("#FFFFFF")); c.setFont("Helvetica", 9)
    c.drawRightString(W - 10 * mm, H - 8.5 * mm, f"{spec['code']} | {spec['title']}")
    c.setFillColor(HexColor(P["ink"])); c.setFont("Helvetica", 8)
    c.drawString(10 * mm, 6 * mm, f"Version {spec['version']} - last updated {spec['date']} | www.scaitechs.com")
    note_line(c, spec, 10 * mm, 2.4 * mm, W - 20 * mm, 8)
    c.drawRightString(W - 10 * mm, 6 * mm, f"{n} / {total}")
    c.setFillColor(HexColor(P["accent"])); c.rect(10 * mm, 10 * mm, W - 20 * mm, 0.6 * mm, stroke=0, fill=1)


def note_line(c, spec, x, y, width, size):
    """Protection line, whole, never cut: smaller only down to 7 points, then on more lines upwards."""
    t = legal_notes.line2(spec.get("lang", "en"))
    while c.stringWidth(t, "Helvetica", size) > width and size > 7:
        size -= 0.25
    c.setFont("Helvetica", size); L = wrap(c, t, "Helvetica", size, width)
    for i, line in enumerate(L):
        c.drawString(x, y + (len(L) - 1 - i) * size * 1.25, line)


def cover(c, P, spec, total):
    c.setFillColor(HexColor(P["navy"])); c.rect(0, 0, W, H, stroke=0, fill=1)
    c.setFillColor(HexColor(P["accent"])); c.rect(0, 0, 8 * mm, H, stroke=0, fill=1)
    logo = os.path.join(ROOT, "assets", "brand", "logo_reversed.png")
    if os.path.exists(logo):
        c.drawImage(ImageReader(logo), 22 * mm, H - 34 * mm, width=96 * mm, height=18 * mm, mask="auto")
    c.setFillColor(HexColor("#FFFFFF")); c.setFont("Helvetica-Bold", 30)
    y = H - 70 * mm
    for line in wrap(c, spec["title"], "Helvetica-Bold", 30, W - 60 * mm):
        c.drawString(22 * mm, y, line); y -= 13 * mm
    c.setFont("Helvetica", 15); c.setFillColor(HexColor("#D3E1FA"))
    for line in wrap(c, spec.get("subtitle", ""), "Helvetica", 15, W - 60 * mm):
        c.drawString(22 * mm, y - 2 * mm, line); y -= 8 * mm
    c.setFont("Helvetica", 11)
    c.drawString(22 * mm, 22 * mm, f"By the SCAITECHS LTD architecture team | {spec['code']} | Version {spec['version']} - last updated {spec['date']}")
    note_line(c, spec, 22 * mm, 12 * mm, W - 40 * mm, 10)
    c.showPage()


def page(c, P, spec, pg, n, total, workdir):
    chrome(c, P, spec, n, total)
    left = 16 * mm
    has_vis = bool(pg.get("_png"))
    text_w = (W * 0.46) if has_vis else (W - 32 * mm)
    c.setFillColor(HexColor(P["navy"])); c.setFont("Helvetica-Bold", 22)
    y = H - 30 * mm
    for line in wrap(c, pg["title"], "Helvetica-Bold", 22, text_w):
        c.drawString(left, y, line); y -= 9.5 * mm
    y -= 3 * mm
    fs = 14 if has_vis else 19  # text-only pages: larger type so the page is not half empty
    lh = fs * 0.46 * mm
    c.setFont("Helvetica", fs); c.setFillColor(HexColor(P["ink"]))
    if not has_vis:
        y -= 6 * mm
    for pt in pg.get("points", [])[:5]:
        c.setFillColor(HexColor(P["accent"])); c.circle(left + 1.6 * mm, y + 1.6 * mm, 1.3 * mm, stroke=0, fill=1)
        c.setFillColor(HexColor(P["ink"]))
        for i, line in enumerate(wrap(c, pt, "Helvetica", fs, text_w - 8 * mm)):
            c.drawString(left + 6 * mm, y, line); y -= lh
        y -= 2.6 * mm if has_vis else 5 * mm
    if pg.get("takeaway"):
        box_h = 16 * mm
        c.setFillColor(HexColor(P["navy"])); c.roundRect(left, 15 * mm, text_w, box_h, 3 * mm, stroke=0, fill=1)
        c.setFillColor(HexColor("#FFFFFF")); c.setFont("Helvetica-Bold", 12)
        lines = wrap(c, "Takeaway: " + pg["takeaway"], "Helvetica-Bold", 12, text_w - 10 * mm)[:2]
        ty = 15 * mm + box_h - 6.5 * mm
        for line in lines:
            c.drawString(left + 5 * mm, ty, line); ty -= 5.5 * mm
    if has_vis:
        img = ImageReader(pg["_png"]); iw, ih = img.getSize()
        bx, by, bw, bh = W * 0.52, 18 * mm, W * 0.44, H - 40 * mm
        c.setFillColor(HexColor(P["panel"])); c.roundRect(bx, by, bw, bh, 3 * mm, stroke=0, fill=1)
        s = min((bw - 8 * mm) / iw, (bh - 14 * mm) / ih)
        dw, dh = iw * s, ih * s
        c.drawImage(img, bx + (bw - dw) / 2, by + 9 * mm + (bh - 14 * mm - dh) / 2, width=dw, height=dh, mask="auto")
        cap = pg.get("caption") or pg.get("credit") or ""
        if pg.get("image") and pg.get("_png") == pg["image"]:
            src = str(pg.get("image_source", "")).lower()
            if src not in ("photo", "drawn", "ai"):
                raise SystemExit(f"page {pg['title']!r}: say image_source photo, drawn or AI")
            if src == "ai":
                cap = (legal_notes.line1("image", spec.get("lang", "en")) + " " + cap[:100]).strip()
        if cap:
            c.setFont("Helvetica-Oblique", 8.5); c.setFillColor(HexColor(P["ink"]))
            c.drawCentredString(bx + bw / 2, by + 3.5 * mm, cap[:150])
    c.showPage()


def main(spec_path, out):
    spec = json.load(open(spec_path))
    P = PAL.get(spec.get("theme", "maximo"), PAL["maximo"])
    pages = spec["pages"]
    with tempfile.TemporaryDirectory() as wd:
        for i, pg in enumerate(pages):
            if pg.get("diagram"):
                pg["_png"] = mermaid_png(pg["diagram"], wd, i, P["accent"])
            elif pg.get("image") and os.path.exists(pg["image"]):
                pg["_png"] = pg["image"]
        c = canvas.Canvas(out, pagesize=(W, H))
        c.setTitle(f"{spec['code']} {spec['title']} v{spec['version']}"); c.setAuthor("SCAITECHS LTD")
        total = len(pages) + 1
        cover(c, P, spec, total)
        for i, pg in enumerate(pages):
            page(c, P, spec, pg, i + 2, total, wd)
        c.save()
    print(f"wrote {out} ({total} pages)")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
