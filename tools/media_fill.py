#!/usr/bin/env python3
"""Fill the v4 stock-media library from Pixabay for every photo-family cue in episodes/*/v4/scenecues.md (22 Dec 2026).

  PIXABAY_API_KEY=... python3 tools/media_fill.py --out media_library --sheets media_contact_sheets --cache .media_cache
  python3 tools/media_fill.py --dry-run            # list cues and queries, no network

Media is NEVER committed to git (public repo): the workflow media_fill.yml uploads --out as the Actions artifact
`media-library` (files + manifest.csv) and --sheets as `media-contact-sheets` (one JPG per series).

Rules (Visual Standard v3, 3.4, plus the 22 Dec addendum):
  * only cues tagged family=photo; query = query= or the first kw= part (second kw part and a 3-word shortening are
    retries); a cue without any query falls back to its drawn plate
  * 'broll' cues (and hook bursts with a broll= description) prefer Pixabay videos, then photos; all others use photos
  * hits whose tags mention people, faces, bodies, brands or logos are rejected (no identifiable faces, no logos)
  * Pexels is skipped when PEXELS_API_KEY is absent (Pexels API key issuance is paused)
  * Pixabay limits: <= 90 API requests per rolling 60 s (limit is 100), X-RateLimit-Remaining honoured, 429 retried;
    API answers cached for 24 h (Pixabay requires caching) and identical queries asked once; files downloaded, never
    hot-linked
"""
import argparse, collections, csv, glob, hashlib, io, json, os, re, subprocess, sys, time, urllib.error, urllib.parse, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, ".."))
sys.path.insert(0, HERE)
from mas92_v3_from_scenecues import parse_cue  # noqa: E402

UA = "scaitechs-video-factory media_fill/1.0"
PEOPLE = (r"\b(man|men|woman|women|person|people|persons|face|faces|facial|portrait|selfie|girl|girls|boy|boys|child|children|"
          r"kid|kids|baby|lady|ladies|guy|guys|male|female|adult|human|humans|team|businessman|businesswoman|businesspeople|"
          r"crowd|model|couple|family|worker|workers|engineer|student|smile|smiling|beard|eyes|eye|lips|head|hair|body|"
          r"doctor|nurse|teacher|athlete|player|bride|groom|mother|father|senior|young|elderly)\b")
BRANDS = (r"\b(logo|logos|brand|brands|trademark|apple|google|microsoft|windows|amazon|ibm|oracle|iphone|ipad|macbook|imac|"
          r"samsung|dell|cisco|hp|lenovo|sony|nike|coca|facebook|instagram|twitter|youtube|tesla|bmw|audi|mercedes)\b")
LICENCE = "Pixabay Content License (https://pixabay.com/service/license-summary/)"
SERIES = [("a2_nt", "nt_mark"), ("nt_", "nt_ada_mei"), ("mas92_", "mas92"), ("a2_int_", "integration"),
          ("a2_evom_", "evom"), ("evo_", "evo"), ("sup_", "sup"), ("ai92_", "ai92")]
FIELDS = ["file", "source_url", "licence", "query", "tags", "episode", "cue", "series", "kind", "author", "status", "note"]


def series_of(ep):
    for p, s in SERIES:
        if ep.startswith(p): return s
    return "other"


def clean(text):
    return not re.search(PEOPLE, text or "", re.I) and not re.search(BRANDS, text or "", re.I)


def collect_cues():
    out = []
    for path in sorted(glob.glob(os.path.join(ROOT, "episodes", "*", "v4", "scenecues.md"))):
        ep = path.split(os.sep)[-3]
        for ln in open(path, encoding="utf-8"):
            s = ln.strip()
            if not (s.startswith("[[") and s.endswith("]]")): continue
            d = parse_cue(s)
            if (d.get("family") or "").strip() != "photo": continue
            raw = [x.strip() for x in (d.get("query") or "").split(";") if x.strip()] + \
                  [x.strip() for x in (d.get("kw") or "").split(";") if x.strip()]
            qs = []
            for q in raw:
                if q.lower() not in [x.lower() for x in qs]: qs.append(q)
            video = d.get("_kind") == "broll" or (d.get("_kind") == "hook_burst" and bool(d.get("broll")))
            out.append({"episode": ep, "series": series_of(ep), "cue": d.get("id") or "?", "kind": d.get("_kind"),
                        "queries": qs[:2], "want": "video" if video else "photo", "text": d.get("text", "")})
    return out


class Pixabay:
    def __init__(self, key, cache_dir):
        self.key, self.cache = key, cache_dir
        self.stamps = collections.deque()
        self.requests = self.cache_hits = 0
        self.errors = []
        os.makedirs(cache_dir, exist_ok=True)

    def _throttle(self):
        while True:
            now = time.time()
            while self.stamps and now - self.stamps[0] > 61: self.stamps.popleft()
            if len(self.stamps) < 90: break
            time.sleep(61 - (now - self.stamps[0]) + 0.2)
        self.stamps.append(time.time())

    def search(self, q, kind):
        params = {"q": q[:100], "safesearch": "true", "per_page": 30, "lang": "en"}
        if kind == "photo": params.update({"image_type": "photo", "orientation": "horizontal", "min_width": 1280})
        base = "https://pixabay.com/api/videos/" if kind == "video" else "https://pixabay.com/api/"
        ck = hashlib.sha1(json.dumps([base, sorted(params.items())]).encode()).hexdigest()
        cp = os.path.join(self.cache, ck + ".json")
        if os.path.exists(cp) and time.time() - os.path.getmtime(cp) < 24 * 3600:
            self.cache_hits += 1
            return json.load(open(cp, encoding="utf-8"))
        url = base + "?" + urllib.parse.urlencode({"key": self.key, **params})
        last = "rate limited"
        for attempt in range(4):
            self._throttle(); self.requests += 1
            try:
                with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=30) as r:
                    js = json.loads(r.read().decode("utf-8"))
                    rem = r.headers.get("X-RateLimit-Remaining"); reset = r.headers.get("X-RateLimit-Reset")
                    if rem is not None and int(rem) < 3: time.sleep(float(reset or 60) + 1)
                json.dump(js, open(cp, "w", encoding="utf-8"))
                return js
            except urllib.error.HTTPError as e:
                if e.code == 429: last = "HTTP 429"; time.sleep(65); continue
                self.errors.append(f"HTTP {e.code} for '{q}' ({kind})"); return {"hits": []}
            except Exception as e:  # network hiccup
                time.sleep(5 * (attempt + 1)); last = e
        self.errors.append(f"gave up on '{q}' ({kind}): {last}")
        return {"hits": []}


def hits_for(px, q, kind):
    out = []
    for h in px.search(q, kind).get("hits", []):
        if not clean(h.get("tags", "")): continue
        if kind == "video":
            vs = h.get("videos") or {}
            pick = None
            for size in ("medium", "small", "large"):
                v = vs.get(size) or {}
                if v.get("url") and (v.get("size") or 0) <= 60_000_000: pick = v; break
            if not pick: continue
            out.append({"id": f"pixabay_v{h['id']}", "page": h["pageURL"], "dl": pick["url"], "thumb": pick.get("thumbnail") or "",
                        "tags": h.get("tags", ""), "author": h.get("user", ""), "ext": "mp4", "kind": "video"})
        else:
            if not h.get("largeImageURL"): continue
            out.append({"id": f"pixabay_{h['id']}", "page": h["pageURL"], "dl": h["largeImageURL"], "thumb": h.get("webformatURL", ""),
                        "tags": h.get("tags", ""), "author": h.get("user", ""), "ext": "jpg", "kind": "photo"})
    return out


def fetch(url, timeout=180):
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=timeout) as r:
        return r.read()


def thumb_of(path, kind):
    from PIL import Image
    if kind == "video":
        tmp = path + ".thumb.jpg"
        if not os.path.exists(tmp):
            subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", "1", "-i", path, "-frames:v", "1", tmp], check=False)
        if not os.path.exists(tmp): return None
        path = tmp
    try:
        im = Image.open(path).convert("RGB"); im.thumbnail((320, 180)); return im
    except Exception:
        return None


def contact_sheets(rows, out_dir, sheet_dir):
    from PIL import Image, ImageDraw, ImageFont
    os.makedirs(sheet_dir, exist_ok=True)
    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 13)
        bold = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 14)
    except Exception:
        font = bold = ImageFont.load_default()
    by = collections.OrderedDict()
    for r in rows: by.setdefault(r["series"], []).append(r)
    made = []
    for series, rs in by.items():
        cols, tw, th, lab = 6, 320, 180, 44
        n = len(rs); nrows = (n + cols - 1) // cols
        sheet = Image.new("RGB", (cols * (tw + 8) + 8, 40 + nrows * (th + lab + 8) + 8), (11, 23, 38))
        dr = ImageDraw.Draw(sheet)
        matched = sum(1 for r in rs if r["status"] == "matched")
        dr.text((10, 10), f"{series}: {n} photo cues, {matched} matched, {n - matched} fall back to drawn plates", fill=(245, 247, 250), font=bold)
        for i, r in enumerate(rs):
            x = 8 + (i % cols) * (tw + 8); y = 40 + (i // cols) * (th + lab + 8)
            im = thumb_of(os.path.join(out_dir, r["file"]), r["kind"]) if r["status"] == "matched" else None
            if im:
                sheet.paste(im, (x + (tw - im.width) // 2, y + (th - im.height) // 2))
            else:
                dr.rectangle([x, y, x + tw, y + th], fill=(60, 66, 76))
                dr.text((x + 10, y + th // 2 - 8), "FALLBACK: drawn plate", fill=(224, 161, 0), font=bold)
            if r["kind"] == "video" and r["status"] == "matched":
                dr.rectangle([x + 4, y + 4, x + 52, y + 22], fill=(31, 95, 191)); dr.text((x + 8, y + 5), "VIDEO", fill="white", font=font)
            dr.text((x, y + th + 3), f"{r['episode']} {r['cue']}"[:44], fill=(245, 247, 250), font=bold)
            dr.text((x, y + th + 22), (r["query"] or "(no query)")[:44], fill=(180, 190, 205), font=font)
        p = os.path.join(sheet_dir, f"contact_{series}.jpg"); sheet.save(p, quality=82); made.append(p)
    return made


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="media_library"); ap.add_argument("--sheets", default="media_contact_sheets")
    ap.add_argument("--cache", default=".media_cache"); ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    cues = collect_cues()
    key = os.environ.get("PIXABAY_API_KEY", "").strip()
    print(f"{len(cues)} photo-family cues in {len({c['episode'] for c in cues})} episodes; "
          f"Pixabay key: {'yes' if key else 'no'}; Pexels key: {'yes' if os.environ.get('PEXELS_API_KEY') else 'no (skipped: Pexels API issuance paused)'}")
    if a.dry_run or not key:
        for c in cues: print(f"  {c['episode']} {c['cue']} [{c['want']}] {' / '.join(c['queries']) or '(no query -> drawn)'}")
        if not key: print("::warning::PIXABAY_API_KEY not set: nothing fetched")
        return 0 if a.dry_run else 1
    px = Pixabay(key, os.path.join(a.cache, "api"))
    os.makedirs(os.path.join(a.out, "media"), exist_ok=True)
    pools, used = {}, collections.Counter()
    downloaded, rows, dl_errors = {}, [], []

    def pool(q, kind):
        k = (q.lower(), kind)
        if k not in pools: pools[k] = hits_for(px, q, kind)
        return pools[k]

    for i, c in enumerate(cues):
        attempts = []
        for q in c["queries"]:
            short = " ".join(q.split()[:3])
            kinds = ["video", "photo"] if c["want"] == "video" else ["photo"]
            for kind in kinds:
                attempts.append((q, kind))
                if short.lower() != q.lower(): attempts.append((short, kind))
        hit, used_q = None, c["queries"][0] if c["queries"] else ""
        for q, kind in attempts:
            p = pool(q, kind)
            if not p: continue
            k = (q.lower(), kind)
            for j in range(len(p)):   # cues sharing a query get different files where possible
                cand = p[(used[k] + j) % len(p)]
                if cand["id"] in downloaded or not downloaded.get("_fail_" + cand["id"]):
                    hit = cand; used[k] += 1; break
            if hit: used_q = q; break
        row = {"query": used_q, "episode": c["episode"], "cue": c["cue"], "series": c["series"], "licence": "", "file": "",
               "source_url": "", "tags": "", "kind": c["want"], "author": "", "status": "fallback_drawn", "note": ""}
        if not c["queries"]: row["note"] = "no query in cue"
        elif not hit: row["note"] = "no clean Pixabay hit (people/brand filter or no results)"
        if hit:
            rel = f"media/{hit['id']}.{hit['ext']}"
            if hit["id"] not in downloaded:
                try:
                    data = fetch(hit["dl"])
                    open(os.path.join(a.out, rel), "wb").write(data); downloaded[hit["id"]] = rel
                except Exception as e:
                    dl_errors.append(f"{hit['page']}: {e}"); downloaded["_fail_" + hit["id"]] = True; hit = None
                    row["note"] = f"download failed: {e}"
            if hit:
                row.update({"file": rel, "source_url": hit["page"], "licence": LICENCE, "tags": hit["tags"], "kind": hit["kind"],
                            "author": hit["author"], "status": "matched",
                            "note": "video wanted, photo used" if c["want"] == "video" and hit["kind"] == "photo" else ""})
        rows.append(row)
        if (i + 1) % 50 == 0: print(f"  {i + 1}/{len(cues)} cues; {px.requests} API requests, {px.cache_hits} cache hits", flush=True)

    with open(os.path.join(a.out, "manifest.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, FIELDS); w.writeheader(); w.writerows(rows)
    sheets = contact_sheets(rows, a.out, a.sheets)
    m = sum(r["status"] == "matched" for r in rows)
    summ = {"cues": len(rows), "matched": m, "fallback_drawn": len(rows) - m,
            "matched_video": sum(r["status"] == "matched" and r["kind"] == "video" for r in rows),
            "video_wanted": sum(c["want"] == "video" for c in cues), "no_query": sum(not c["queries"] for c in cues),
            "files": len([k for k in downloaded if not k.startswith("_fail_")]), "api_requests": px.requests,
            "cache_hits": px.cache_hits, "api_errors": px.errors[:50], "download_errors": dl_errors[:50],
            "per_series": {s: {"cues": sum(r["series"] == s for r in rows), "matched": sum(r["series"] == s and r["status"] == "matched" for r in rows)}
                           for s in sorted({r["series"] for r in rows})},
            "contact_sheets": [os.path.basename(p) for p in sheets]}
    json.dump(summ, open(os.path.join(a.out, "summary.json"), "w"), indent=2)
    print(json.dumps(summ, indent=2))
    sp = os.environ.get("GITHUB_STEP_SUMMARY")
    if sp:
        with open(sp, "a") as f:
            f.write(f"## Media fill\n\n{summ['cues']} photo cues: **{m} matched** ({summ['matched_video']} video), "
                    f"**{summ['fallback_drawn']} fall back to drawn** ({summ['no_query']} without a query). "
                    f"{summ['files']} files, {px.requests} API requests, {len(px.errors)} API errors, {len(dl_errors)} download errors.\n\n"
                    "| Series | Cues | Matched |\n|---|---|---|\n" +
                    "".join(f"| {s} | {v['cues']} | {v['matched']} |\n" for s, v in summ["per_series"].items()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
