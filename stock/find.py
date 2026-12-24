"""Free stock photos and clips for the AI series reels (Pixabay only). Looks for candidates and makes contact sheets for the choice.
Pictures are never stored openly in this public repository: the sheets are encrypted. candidates.json holds only addresses, authors and tags."""
import io, json, glob, os, re, sys, time, urllib.parse, urllib.request, concurrent.futures as F
from PIL import Image, ImageDraw
KEY = os.environ["PIXABAY_API_KEY"]; H = os.path.dirname(os.path.abspath(__file__)); UA = {"User-Agent": "scaitechs-video-factory stock/1.0"}
BAD = re.compile(r"\b(logo|brand|apple|google|microsoft|windows|amazon|ibm|oracle|iphone|ipad|macbook|imac|samsung|facebook|instagram|twitter|youtube|tesla|child|children|kid|kids|baby|boy|girl|toddler|teen|bikini|sexy|nude|lingerie|cigarette|smoking|weapon|gun|politician|president|flag|ai generated|cartoon|illustration|vector)\b", re.I)
last = [0.0]
def get(u):
    for a in range(5):
        time.sleep(max(0, last[0] + .75 - time.time())); last[0] = time.time()
        try: return json.load(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=40))
        except urllib.error.HTTPError as e:
            if e.code == 429: time.sleep(30); continue
            if e.code == 400: return {"hits": []}
            time.sleep(4)
        except Exception: time.sleep(4)
    return {"hits": []}
cache = {}
def search(q, kind):
    k = (q, kind)
    if k not in cache:
        p = dict(key=KEY, q=q[:100], safesearch="true", per_page=30, lang="en", order="popular")
        if kind == "photo": p.update(image_type="photo", min_width=1200, min_height=1200)
        o = []
        for h in get("https://pixabay.com/api/" + ("videos/" if kind == "video" else "") + "?" + urllib.parse.urlencode(p)).get("hits", []):
            if BAD.search(h.get("tags", "")) or h.get("isAiGenerated"): continue
            if kind == "photo": o.append(dict(id=h["id"], kind=kind, page=h["pageURL"], user=h["user"], tags=h["tags"], w=h["imageWidth"], h=h["imageHeight"], url=h["largeImageURL"], thumb=h["webformatURL"]))
            else:
                v = h["videos"]; b = v.get("medium") or v.get("small")
                if h.get("duration", 0) < 5: continue
                o.append(dict(id=h["id"], kind=kind, page=h["pageURL"], user=h["user"], tags=h["tags"], w=b["width"], h=b["height"], sec=h["duration"], url=b["url"], thumb=b.get("thumbnail") or v["small"].get("thumbnail")))
        cache[k] = o
    return cache[k]
def cands(q, kind, used, n=6):
    o = []; ws = q.split()
    for qq in dict.fromkeys([q, " ".join(ws[:4]), " ".join(ws[:3]), " ".join(ws[-3:]), " ".join(ws[:2])]):
        for kd in ([kind, "photo"] if kind == "video" else [kind]):
            for c in search(qq, kd):
                if c["id"] not in {x["id"] for x in o} and used.get(c["id"], 0) < 3: o.append(dict(c, q=qq))
                if len(o) >= n: break
            if len(o) >= n: break
        if len(o) >= n: break
    for c in o: used[c["id"]] = used.get(c["id"], 0) + 1
    return o
def thumb(c):
    try:
        im = Image.open(io.BytesIO(urllib.request.urlopen(urllib.request.Request(c["thumb"], headers=UA), timeout=40).read())).convert("RGB")
        w, h = im.size; r = 9 / 16
        im = im.crop(((w - h * r) / 2, 0, (w + h * r) / 2, h)) if w / h > r else im.crop((0, (h - w / r) / 2, w, (h + w / r) / 2))
        return im.resize((180, 320))
    except Exception: return Image.new("RGB", (180, 320), "#400")
if __name__ == "__main__":
    R = json.load(open(f"{H}/requests.json")); used = {}; out = {}
    old = json.load(open(f"{H}/candidates.json")) if os.path.exists(f"{H}/candidates.json") else {}
    os.makedirs("/tmp/sheets", exist_ok=True)
    for code, sc in R.items():
        out[code] = {}; rows = []
        for s in sc: cs = cands(s["query"], s["kind"], used); out[code][str(s["scene"])] = cs; rows.append((s, cs))
        im = Image.new("RGB", (6 * 186, len(rows) * 346), "#111"); d = ImageDraw.Draw(im)
        with F.ThreadPoolExecutor(8) as ex: T = list(ex.map(thumb, [c for _, cs in rows for c in cs]))
        i = 0
        for y, (s, cs) in enumerate(rows):
            d.text((4, y * 346 + 2), f'{code} scene {s["scene"]}: {s["query"]} ({s["kind"]})', fill="#fff")
            for x, c in enumerate(cs): im.paste(T[i], (x * 186, y * 346 + 18)); d.text((x * 186 + 4, y * 346 + 22), f'{x+1}{"v" if c["kind"]=="video" else ""}', fill="#ff0"); i += 1
        im.save(f"/tmp/sheets/{code}.jpg", quality=80); print(code, [len(v) for v in out[code].values()], flush=True)
    old.update(out); json.dump(old, open(f"{H}/candidates.json", "w"), indent=1)
