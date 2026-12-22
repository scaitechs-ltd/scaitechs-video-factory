#!/usr/bin/env python3
"""Fill the v3 media library (assets/media/<topic>/ + assets/media/manifest.csv) from Pexels / Pixabay (22 Dec 2026).

  # every photo / B-roll query in one or more scene-cue scripts
  python3 tools/media_fetch.py --cues episodes/mas92_ep00/source/MAS92_Ep00_SceneCues_v3.1.md [--cues ...] [--per-query 2]
  # or explicit queries
  python3 tools/media_fetch.py --query "server room aisle blue" --query "operations room monitors" --topic datacentre
  # see what it would search, without any network call
  python3 tools/media_fetch.py --cues ... --dry-run

Keys come from the environment only: PEXELS_API_KEY and/or PIXABAY_API_KEY (both free). With neither set the tool
prints the queries and exits 0, so it is safe in CI. Nothing is paid.

Rules (Visual Standard v3, 3.4): Pexels or Pixabay only; licence and source URL recorded for every file; skip results
whose description / tags mention people or faces or brands and logos; landscape only; safe search on. Clips (B-roll)
with --video. Already-listed source URLs are not fetched twice. Placeholders (placeholder=yes) stay until a real file
covers the same tags; tools/gate_v3.py --final fails while a shot still uses one.
"""
import argparse, csv, io, json, os, re, sys, time, urllib.parse, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
MEDIA = os.path.normpath(os.path.join(HERE, "..", "assets", "media"))
MAN = os.path.join(MEDIA, "manifest.csv")
FIELDS = ["file", "source_url", "licence", "topic", "tags", "kind", "author", "placeholder", "notes"]
UA = "scaitechs-video-factory media_fetch/1.0"
PEOPLE = r"\b(man|men|woman|women|person|people|face|faces|portrait|girl|boy|child|children|kid|team|businessman|businesswoman|crowd|selfie|model|couple|worker|engineer|student|hands? holding)\b"
BRANDS = r"\b(logo|logos|brand|apple|google|microsoft|amazon|ibm|oracle|iphone|macbook|samsung|dell|cisco|hp|lenovo|trademark|sign)\b"
TOPICS = [("datacentre", r"server|data ?cent|\brack|storage|cloud|campus"), ("operations", r"operations|control room|monitor"),
          ("landscape", r"road|rail|track|fork|crossroad|horizon|landscape|aerial"), ("office", r"office|desk|report|calculat|paper|magnif|printout")]


def topic_for(q, forced=None):
    if forced: return forced
    for t, rx in TOPICS:
        if re.search(rx, q, re.I): return t
    return "general"


def queries_from_cues(path):
    from mas92_v3_from_scenecues import parse_cue
    out = []
    for ln in open(path, encoding="utf-8"):
        s = ln.strip()
        if not (s.startswith("[[") and s.endswith("]]")): continue
        d = parse_cue(s)
        if d.get("_kind") in ("photo", "broll", "hook_burst") or d.get("family") == "photo" or d.get("query"):
            q = d.get("query") or d.get("kw") or ""
            for part in [x.strip() for x in q.split(";") if x.strip()][:2]:
                out.append((part, "video" if d.get("_kind") == "broll" or d.get("broll") else "photo", d.get("id")))
    return out


def get_json(url, headers=None):
    req = urllib.request.Request(url, headers={"User-Agent": UA, **(headers or {})})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode("utf-8"))


def download(url, out, max_w=2560):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=120) as r:
        data = r.read()
    os.makedirs(os.path.dirname(out), exist_ok=True)
    if out.endswith(".jpg"):
        from PIL import Image
        im = Image.open(io.BytesIO(data)).convert("RGB")
        if im.width > max_w: im = im.resize((max_w, int(im.height * max_w / im.width)))
        im.save(out, quality=86)
    else:
        open(out, "wb").write(data)


def clean(text):
    return not re.search(PEOPLE, text or "", re.I) and not re.search(BRANDS, text or "", re.I)


def pexels(q, kind, key, n):
    if kind == "video":
        js = get_json("https://api.pexels.com/videos/search?" + urllib.parse.urlencode({"query": q, "per_page": 15, "orientation": "landscape"}), {"Authorization": key})
        for v in js.get("videos", []):
            files = sorted([f for f in v.get("video_files", []) if (f.get("width") or 0) >= 1280 and f.get("file_type") == "video/mp4"], key=lambda f: f["width"])
            if not files or not clean(v.get("url", "")): continue
            yield {"id": f"pexels_v{v['id']}", "url": v["url"], "dl": files[0]["link"], "author": (v.get("user") or {}).get("name", ""),
                   "licence": "Pexels License (free to use, no attribution required)", "desc": v.get("url", ""), "ext": "mp4"}
        return
    js = get_json("https://api.pexels.com/v1/search?" + urllib.parse.urlencode({"query": q, "per_page": 15, "orientation": "landscape"}), {"Authorization": key})
    for p in js.get("photos", []):
        if not clean(p.get("alt", "")) or not clean(p.get("url", "")): continue
        yield {"id": f"pexels_{p['id']}", "url": p["url"], "dl": p["src"].get("large2x") or p["src"]["original"], "author": p.get("photographer", ""),
               "licence": "Pexels License (free to use, no attribution required)", "desc": p.get("alt", ""), "ext": "jpg"}


def pixabay(q, kind, key, n):
    base = "https://pixabay.com/api/videos/?" if kind == "video" else "https://pixabay.com/api/?"
    params = {"key": key, "q": q[:100], "safesearch": "true", "per_page": 20}
    if kind != "video": params.update({"image_type": "photo", "orientation": "horizontal", "min_width": 1920})
    js = get_json(base + urllib.parse.urlencode(params))
    for h in js.get("hits", []):
        if not clean(h.get("tags", "")): continue
        if kind == "video":
            v = (h.get("videos") or {}).get("large") or (h.get("videos") or {}).get("medium") or {}
            if not v.get("url"): continue
            yield {"id": f"pixabay_v{h['id']}", "url": h["pageURL"], "dl": v["url"], "author": h.get("user", ""),
                   "licence": "Pixabay Content License", "desc": h.get("tags", ""), "ext": "mp4"}
        else:
            yield {"id": f"pixabay_{h['id']}", "url": h["pageURL"], "dl": h.get("largeImageURL"), "author": h.get("user", ""),
                   "licence": "Pixabay Content License", "desc": h.get("tags", ""), "ext": "jpg"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cues", action="append", default=[]); ap.add_argument("--query", action="append", default=[])
    ap.add_argument("--topic"); ap.add_argument("--per-query", type=int, default=2); ap.add_argument("--video", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    qs = []
    for c in a.cues: qs += queries_from_cues(c)
    qs += [(q, "video" if a.video else "photo", None) for q in a.query]
    seen = set(); qs = [x for x in qs if not (x[:2] in seen or seen.add(x[:2]))]
    keys = {"pexels": os.environ.get("PEXELS_API_KEY"), "pixabay": os.environ.get("PIXABAY_API_KEY")}
    print(f"{len(qs)} queries; sources with a key: {[k for k, v in keys.items() if v] or 'none'}")
    if a.dry_run or not any(keys.values()):
        for q, kind, sid in qs: print(f"  [{kind}] {q}  -> assets/media/{topic_for(q, a.topic)}/" + (f"  (cue {sid})" if sid else ""))
        if not any(keys.values()): print("no PEXELS_API_KEY / PIXABAY_API_KEY in the environment: nothing fetched")
        return 0
    rows = list(csv.DictReader(open(MAN, encoding="utf-8"))) if os.path.exists(MAN) else []
    have = {r["source_url"] for r in rows}
    added = 0
    for q, kind, sid in qs:
        got = 0
        for src, fn in (("pexels", pexels), ("pixabay", pixabay)):
            if not keys[src] or got >= a.per_query: continue
            try:
                for hit in fn(q, kind, keys[src], a.per_query):
                    if hit["url"] in have: continue
                    topic = topic_for(q, a.topic)
                    rel = f"{topic}/{hit['id']}.{hit['ext']}"
                    download(hit["dl"], os.path.join(MEDIA, rel))
                    tags = "; ".join([q] + [t.strip() for t in re.split(r",", hit["desc"]) if t.strip() and len(t) < 40][:6])
                    rows.append({"file": rel, "source_url": hit["url"], "licence": hit["licence"], "topic": topic, "tags": tags,
                                 "kind": "video" if hit["ext"] == "mp4" else "photo", "author": hit["author"], "placeholder": "no",
                                 "notes": f"fetched {time.strftime('%Y-%m-%d')} for '{q}'" + (f" (cue {sid})" if sid else "")})
                    have.add(hit["url"]); got += 1; added += 1
                    print(f"  + {rel}  ({hit['licence']}; {hit['url']})")
                    if got >= a.per_query: break
                    time.sleep(0.4)
            except Exception as e:   # one failing source never stops the run
                print(f"  ! {src} '{q}': {e}")
        if not got: print(f"  - nothing clean for '{q}'")
    with open(MAN, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, FIELDS); w.writeheader()
        for r in rows: w.writerow({k: r.get(k, "") for k in FIELDS})
    print(f"{added} file(s) added -> {MAN}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
