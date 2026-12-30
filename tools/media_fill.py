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
  * hits whose tags mention children, patients, police, military, brands or logos are rejected
  * people at work are welcome (visual v4, 30 Dec 2026): the AI check says how recognisable they are; a visible face needs a
    source licence that allows it, and no recognisable person goes next to a cue about a mistake, failure, breach, cost
    overrun, illness or crime. A picture the AI check has not seen is used only when its tags mention no people
  * Pexels is skipped when PEXELS_API_KEY is absent (Pexels API key issuance is paused)
  * Pixabay limits: <= 90 API requests per rolling 60 s (limit is 100), X-RateLimit-Remaining honoured, 429 retried;
    API answers cached for 24 h (Pixabay requires caching) and identical queries asked once; files downloaded, never
    hot-linked
"""
import argparse, collections, csv, glob, hashlib, io, json, os, re, subprocess, sys, time, urllib.error, urllib.parse, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, ".."))
sys.path.insert(0, HERE); sys.path.append(ROOT)
from mas92_v3_from_scenecues import parse_cue  # noqa: E402
from media_vision_qc import passes, reject_reason  # noqa: E402
from variety.pictures import NEGATIVE  # noqa: E402

UA = "scaitechs-video-factory media_fill/1.0"
# Used only for pictures the AI check has not seen: people in them cannot be judged from the tags alone.
PEOPLE = (r"\b(man|men|woman|women|person|people|persons|face|faces|facial|portrait|selfie|girl|girls|boy|boys|child|children|"
          r"kid|kids|baby|lady|ladies|guy|guys|male|female|adult|human|humans|team|businessman|businesswoman|businesspeople|"
          r"crowd|model|couple|family|worker|workers|engineer|student|smile|smiling|beard|eyes|eye|lips|head|hair|body|"
          r"doctor|nurse|teacher|athlete|player|bride|groom|mother|father|senior|young|elderly|technician|technicians|"
          r"surveyor|surveyors|operator|operators|analyst|analysts|engineers|waiter|waitress|staff|employee|employees|"
          r"supervisor|manager|managers|developer|developers|administrator|mechanic|mechanics|silhouette|boss|colleague|"
          r"colleagues|office worker|consultant|programmer|businessmen|businesswomen|hand shake|handshake|meeting|"
          r"teamwork|worker's|portraits|kids|toddler|teen|teenager)\b")
# Never wanted, whatever the AI check says.
BANNED = (r"\b(child|children|childhood|kid|kids|baby|babies|toddler|toddlers|teen|teens|teenager|teenagers|boy|boys|girl|girls|"
          r"patient|patients|police|policeman|policemen|policewoman|cop|cops|military|soldier|soldiers|army|troops)\b")
BRANDS = (r"\b(logo|logos|brand|brands|trademark|apple|google|microsoft|windows|amazon|ibm|oracle|iphone|ipad|macbook|imac|"
          r"samsung|dell|cisco|hp|lenovo|sony|nike|coca|facebook|instagram|twitter|youtube|tesla|bmw|audi|mercedes)\b")
LICENCE = "Pixabay Content License (https://pixabay.com/service/license-summary/)"
SERIES = [("a2_nt", "nt_mark"), ("nt_", "nt_ada_mei"), ("mas92_", "mas92"), ("a2_int_", "integration"),
          ("a2_evom_", "evom"), ("evo_", "evo"), ("sup_", "sup"), ("ai92_", "ai92")]
FIELDS = ["file", "source_url", "licence", "query", "tags", "episode", "cue", "series", "kind", "author", "status",
          "people", "minors", "uniform", "logo", "mood_ok", "relevance", "negative_cue", "ai_checked", "reuse_global", "note"]
VERDICT = ["people", "minors", "uniform", "logo", "mood_ok", "relevance"]   # columns filled by the AI check
PLANT_ROOM = [("plant rooms", "boiler room pipes"), ("plant room", "boiler room pipes"), ("plantroom", "mechanical room hvac")]


def series_of(ep):
    for p, s in SERIES:
        if ep.startswith(p): return s
    return "other"


def clean(text):
    """Tag filter: only what is never wanted."""
    return not re.search(BANNED, text or "", re.I) and not re.search(BRANDS, text or "", re.I)


def usable(tags, v, min_rel, negative):
    """The whole rule for one candidate: the AI verdict decides; without one, only pictures whose tags mention no people."""
    if v: return passes(v, min_rel, LICENCE, negative)
    return clean(tags) and not re.search(PEOPLE, tags or "", re.I)


def verdict_columns(v):
    return {k: v[k] if v else "" for k in VERDICT}


def _fix_query(q):
    q = re.sub(r"\b(no faces?|hands only|back view|faceless|no people)\b", " ", q, flags=re.I)
    for a, b in PLANT_ROOM: q = re.sub(a, b, q, flags=re.I)
    return re.sub(r"\s+", " ", q).strip(" ,")


def collect_cues():
    ov_path = os.path.join(ROOT, "data", "media_queries_override.json")
    overrides = json.load(open(ov_path, encoding="utf-8")) if os.path.exists(ov_path) else {}
    out = []
    for path in sorted(glob.glob(os.path.join(ROOT, "episodes", "*", "v4", "scenecues.md"))):
        ep = path.split(os.sep)[-3]
        for ln in open(path, encoding="utf-8"):
            s = ln.strip()
            if not (s.startswith("[[") and s.endswith("]]")): continue
            d = parse_cue(s)
            if (d.get("family") or "").strip() != "photo": continue
            cid = d.get("id") or "?"
            raw = []
            for f in ("query", "kw", "photo_kw", "stock"):
                v = (d.get(f) or "").strip().strip('"')
                if f == "stock" and v and v.lower() == (d.get("text") or "").strip().strip('"').lower(): continue  # copy of on-screen text
                raw += [x.strip() for x in v.split(";") if x.strip()]
            ov = overrides.get(f"{ep}/{cid}")
            if ov: raw = [x.strip() for x in ov.split(";") if x.strip()] + raw
            qs = []
            for q in raw:
                q = _fix_query(q)
                if q and q.lower() not in [x.lower() for x in qs]: qs.append(q)
            video = d.get("_kind") == "broll" or (d.get("_kind") == "hook_burst" and bool(d.get("broll")))
            out.append({"episode": ep, "series": series_of(ep), "cue": cid, "kind": d.get("_kind"),
                        "queries": qs[:3], "want": "video" if video else "photo", "text": d.get("text", ""),
                        "override": bool(ov), "negative": bool(NEGATIVE.search(" ".join(str(v) for v in d.values()) + " " + " ".join(qs)))})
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
            thumb = pick.get("thumbnail") or (vs.get("small") or {}).get("thumbnail") or (vs.get("tiny") or {}).get("thumbnail") or ""
            out.append({"id": f"pixabay_v{h['id']}", "page": h["pageURL"], "dl": pick["url"], "thumb": thumb,
                        "tags": h.get("tags", ""), "author": h.get("user", ""), "ext": "mp4", "kind": "video"})
        else:
            if not h.get("largeImageURL"): continue
            out.append({"id": f"pixabay_{h['id']}", "page": h["pageURL"], "dl": h["largeImageURL"], "thumb": h.get("webformatURL") or h.get("previewURL", ""),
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
            if r["status"] == "matched":
                if r.get("ai_checked") == "yes":
                    bad = r.get("minors") in (True, "True") or r.get("logo") in (True, "True") or r.get("uniform") not in ("none", "", None)
                    col = (190, 40, 40) if bad else ((40, 150, 70) if float(r["relevance"] or 0) >= 0.7 else (200, 140, 0))
                    lbl = f"AI {r.get('people') or '?'} rel {float(r['relevance'] or 0):.1f}"
                else:
                    col, lbl = (110, 110, 110), "AI unchecked"
                dr.rectangle([x + tw - 132, y + 4, x + tw - 4, y + 22], fill=col); dr.text((x + tw - 128, y + 5), lbl, fill="white", font=font)
                if str(r.get("reuse_global") or "0") not in ("0", ""):
                    dr.rectangle([x + 4, y + th - 22, x + 80, y + th - 4], fill=(120, 60, 160)); dr.text((x + 8, y + th - 21), f"REUSE x{r['reuse_global']}", fill="white", font=font)
            dr.text((x, y + th + 3), f"{r['episode']} {r['cue']}"[:44], fill=(245, 247, 250), font=bold)
            dr.text((x, y + th + 22), (r["query"] or "(no query)")[:44], fill=(180, 190, 205), font=font)
        p = os.path.join(sheet_dir, f"contact_{series}.jpg"); sheet.save(p, quality=82); made.append(p)
    return made


def qc_only(a, cues, px, vq, MIN_REL):
    """Finish the AI image check on a previous media-library (already extracted into --out): check only matched rows with
    ai_checked=no or checked under the old rule (no people column), replace rejects (see media_vision_qc.reject_reason) with the next candidate in the usual order
    (checked too), keep every other row and file as they are, then rewrite manifest, summary and contact sheets."""
    man = os.path.join(a.out, "manifest.csv")
    rows = list(csv.DictReader(open(man, encoding="utf-8")))
    prev_summary = {}
    try: prev_summary = json.load(open(os.path.join(a.out, "summary.json"), encoding="utf-8"))
    except Exception: pass
    for r in rows:
        if r.get("ai_checked") == "yes" and not r.get("people"): r["ai_checked"] = "no"   # answered under the old rule: ask again
    cue_ix = {(c["episode"], c["cue"]): i for i, c in enumerate(cues)}

    def negative(r):
        ci = cue_ix.get((r["episode"], r["cue"]))
        return cues[ci]["negative"] if ci is not None else bool(NEGATIVE.search(r["query"] or ""))
    pools, cand = {}, {}

    def pool(q, kind):
        k = (q.lower(), kind)
        if k not in pools: pools[k] = hits_for(px, q, kind)
        return pools[k]

    def attempts_of(c):
        out = []
        for q in c["queries"]:
            short = " ".join(q.split()[:3])
            for kind in (["video", "photo"] if c["want"] == "video" else ["photo"]):
                out.append((q, kind))
                if short.lower() != q.lower(): out.append((short, kind))
        return out

    def candidates(ci, n):
        c = cues[ci]
        st = cand.setdefault(ci, {"list": [], "ids": set(), "att": attempts_of(c), "pos": 0})
        while len(st["list"]) < n and st["pos"] < len(st["att"]):
            q, kind = st["att"][st["pos"]]; st["pos"] += 1
            for h in pool(q, kind):
                if h["id"] not in st["ids"]: st["ids"].add(h["id"]); st["list"].append((h, q))
        return st["list"][:n]

    def rid(r): return os.path.splitext(os.path.basename(r["file"]))[0]

    # 1) AI-check the unchecked matched rows (thumbnail URL from the cached Pixabay answer, else the downloaded file)
    todo = [r for r in rows if r["status"] == "matched" and r.get("ai_checked") != "yes"]
    items = []
    for r in todo:
        thumb = ""
        ci = cue_ix.get((r["episode"], r["cue"]))
        if ci is not None:
            for h, q in candidates(ci, 24):
                if h["id"] == rid(r): thumb = h["thumb"]; break
        items.append({"id": rid(r), "thumb": thumb, "path": os.path.join(a.out, r["file"]), "query": r["query"]})
    left = vq.check(items)
    print(f"qc_only: {len(todo)} unchecked matched rows; {vq.calls} Gemini calls, {left} still unchecked", flush=True)
    rej, rejected_rows, checked_now = collections.Counter(), [], 0
    for r in todo:
        v = vq.get(rid(r), r["query"])
        if not v: continue
        checked_now += 1
        r.update({**verdict_columns(v), "negative_cue": "yes" if negative(r) else "no", "ai_checked": "yes"})
        why = reject_reason(v, MIN_REL, r.get("licence") or LICENCE, negative(r))
        if why:
            rej[why] += 1; r["note"] = why
            rejected_rows.append(r)
    print(f"qc_only: {checked_now} checked, rejected {dict(rej)}", flush=True)

    # 2) replace rejects: next candidate never used in the same episode, unused anywhere preferred, AI-checked passes first
    ep_used, glob_used = collections.defaultdict(set), collections.Counter()
    for r in rows:
        if r["status"] == "matched" and id(r) not in {id(x) for x in rejected_rows}:
            ep_used[r["episode"]].add(rid(r)); glob_used[rid(r)] += 1
    bad_ids = {rid(r) for r in rejected_rows}
    failed, dl_errors, repl_rej, replaced, fell_back = set(), [], collections.Counter(), 0, 0
    pending = []
    for r in rejected_rows:
        ci = cue_ix.get((r["episode"], r["cue"]))
        old = {k: r[k] for k in ("file", "source_url", "tags", "author", "note")}
        r.update({"file": "", "source_url": "", "licence": "", "tags": "", "author": "", "status": "fallback_drawn",
                  **verdict_columns(None), "ai_checked": "", "reuse_global": "",
                  "note": f"AI check rejected {old['file']} ({old['note']}); "
                          "no accepted replacement"})
        if ci is not None: pending.append((ci, r))
    for lo, hi in [(0, 4), (4, 12), (12, 24)]:
        if not pending: break
        vq.check([{"id": h["id"], "thumb": h["thumb"], "query": q} for ci, r in pending for h, q in candidates(ci, hi)[lo:hi]
                  if h["id"] not in bad_ids])
        still = []
        for ci, r in pending:
            lst = [(h, q) for h, q in candidates(ci, hi) if h["id"] not in failed and h["id"] not in bad_ids
                   and h["id"] not in ep_used[r["episode"]] and usable(h["tags"], vq.get(h["id"], q), MIN_REL, negative(r))]
            checked = [x for x in lst if vq.get(x[0]["id"], x[1])]
            last_round = hi == 24
            pool_ = checked or (lst if last_round else [])
            best = None
            for h, q in pool_:
                if best is None or glob_used[h["id"]] < glob_used[best[0]["id"]]: best = (h, q)
                if glob_used[h["id"]] == 0: break
            if best is None or (glob_used[best[0]["id"]] > 0 and not last_round):
                still.append((ci, r)); continue
            h, q = best
            rel = f"media/{h['id']}.{h['ext']}"
            if not os.path.exists(os.path.join(a.out, rel)):
                try:
                    open(os.path.join(a.out, rel), "wb").write(fetch(h["dl"]))
                except Exception as e:
                    dl_errors.append(f"{h['page']}: {e}"); failed.add(h["id"]); still.append((ci, r)); continue
            v = vq.get(h["id"], q); c = cues[ci]
            r.update({"file": rel, "source_url": h["page"], "licence": LICENCE, "tags": h["tags"], "kind": h["kind"],
                      "author": h["author"], "status": "matched", "query": q, "reuse_global": glob_used[h["id"]],
                      **verdict_columns(v), "negative_cue": "yes" if negative(r) else "no",
                      "ai_checked": "yes" if v else "no",
                      "note": "replaced after AI check" +
                              ("; video wanted, photo used" if c["want"] == "video" and h["kind"] == "photo" else "")})
            ep_used[r["episode"]].add(h["id"]); glob_used[h["id"]] += 1; replaced += 1
        pending = still
    fell_back = sum(1 for r in rejected_rows if r["status"] != "matched")
    for ci, r in [(cue_ix.get((r["episode"], r["cue"])), r) for r in rejected_rows]:
        for h, q in cand.get(ci, {}).get("list", []) if ci is not None else []:
            v = vq.get(h["id"], q)
            if v and not passes(v, MIN_REL, LICENCE, negative(r)) and h["id"] not in bad_ids:
                repl_rej[reject_reason(v, MIN_REL, LICENCE, negative(r))] += 1
    # drop files no row uses any more (rejected pictures)
    used = {r["file"] for r in rows if r["status"] == "matched"}
    removed = 0
    for f in glob.glob(os.path.join(a.out, "media", "*")):
        rel = "media/" + os.path.basename(f)
        if rel not in used and not f.endswith(".thumb.jpg"): os.remove(f); removed += 1

    with open(man, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, FIELDS, extrasaction="ignore"); w.writeheader(); w.writerows(rows)
    sheets = contact_sheets(rows, a.out, a.sheets)
    m = sum(r["status"] == "matched" for r in rows)
    files_used = collections.Counter(r["file"] for r in rows if r["status"] == "matched")
    summ = dict(prev_summary)
    summ.update({"cues": len(rows), "matched": m, "fallback_drawn": len(rows) - m,
                 "matched_video": sum(r["status"] == "matched" and r["kind"] == "video" for r in rows),
                 "files": len(used), "unique_files_used": len(files_used),
                 "cross_cue_reuses": sum(n - 1 for n in files_used.values()),
                 "same_episode_duplicates": sum(n - 1 for n in collections.Counter((r["episode"], r["file"]) for r in rows
                                                                                 if r["status"] == "matched").values() if n > 1),
                 "matched_ai_checked": sum(r["status"] == "matched" and r["ai_checked"] == "yes" for r in rows),
                 "matched_unchecked": sum(r["status"] == "matched" and r["ai_checked"] != "yes" for r in rows),
                 "per_series": {s: {"cues": sum(r["series"] == s for r in rows),
                                    "matched": sum(r["series"] == s and r["status"] == "matched" for r in rows)}
                                for s in sorted({r["series"] for r in rows})},
                 "contact_sheets": [os.path.basename(p) for p in sheets],
                 "qc_only": {"source_run": os.environ.get("QC_SOURCE_RUN", ""), "previously_unchecked": len(todo),
                             "checked_now": checked_now, "still_unchecked": len(todo) - checked_now,
                             "rejected": dict(rej), "replaced": replaced, "fell_back_to_drawn": fell_back,
                             "replacement_candidates_rejected": dict(repl_rej), "files_removed": removed,
                             "gemini_calls": vq.calls, "gemini_failed_calls": vq.failed_calls, "gemini_model": vq.model,
                             "gemini_errors": vq.errors[:10], "download_errors": dl_errors[:20]}})
    json.dump(summ, open(os.path.join(a.out, "summary.json"), "w"), indent=2)
    print(json.dumps(summ["qc_only"], indent=2)); print(f"matched {m}, matched_unchecked {summ['matched_unchecked']}")
    sp = os.environ.get("GITHUB_STEP_SUMMARY")
    if sp:
        q = summ["qc_only"]
        with open(sp, "a") as f:
            f.write(f"## Media AI check (qc_only, source run {q['source_run']})\n\n{q['previously_unchecked']} unchecked rows: "
                    f"**{q['checked_now']} checked**, rejected {q['rejected']}, {q['replaced']} replaced, "
                    f"{q['fell_back_to_drawn']} fall back to drawn, **{summ['matched_unchecked']} matched rows still unchecked**. "
                    f"{q['gemini_calls']} Gemini calls ({q['gemini_model']}), {q['gemini_failed_calls']} failed.\n")
    return 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="media_library"); ap.add_argument("--sheets", default="media_contact_sheets")
    ap.add_argument("--cache", default=".media_cache"); ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--qc-only", action="store_true",
                    help="--out already holds a previous media-library artifact: AI-check only its 'unchecked' rows, replace rejects")
    a = ap.parse_args()
    cues = collect_cues()
    key = os.environ.get("PIXABAY_API_KEY", "").strip()
    print(f"{len(cues)} photo-family cues in {len({c['episode'] for c in cues})} episodes; "
          f"Pixabay key: {'yes' if key else 'no'}; Pexels key: {'yes' if os.environ.get('PEXELS_API_KEY') else 'no (skipped: Pexels API issuance paused)'}")
    if a.dry_run or not key:
        for c in cues: print(f"  {c['episode']} {c['cue']} [{c['want']}] {' / '.join(c['queries']) or '(no query -> drawn)'}{' (negative: no recognisable people)' if c['negative'] else ''}")
        if not key: print("::warning::PIXABAY_API_KEY not set: nothing fetched")
        return 0 if a.dry_run else 1
    px = Pixabay(key, os.path.join(a.cache, "api"))
    os.makedirs(os.path.join(a.out, "media"), exist_ok=True)
    gkey = os.environ.get("GEMINI_API_KEY", "").strip()
    vq = None
    if gkey:
        from media_vision_qc import VisionQC
        vq = VisionQC(gkey, os.path.join(a.cache, "vision"), max_calls=int(os.environ.get("GEMINI_MAX_CALLS", "600")),
                      batch=int(os.environ.get("GEMINI_BATCH", "12")), workers=int(os.environ.get("GEMINI_WORKERS", "4")),
                      budget_s=int(os.environ.get("GEMINI_BUDGET_S", "1800")),
                      tries=int(os.environ.get("GEMINI_TRIES", "4")), backoff=os.environ.get("GEMINI_BACKOFF", "linear"))
    else:
        print("::warning::GEMINI_API_KEY not set: AI image check skipped (tag filter only, so no pictures with people)")
    MIN_REL = float(os.environ.get("MIN_RELEVANCE", "0.5"))
    if a.qc_only:
        if not vq: print("::error::qc_only needs GEMINI_API_KEY"); return 1
        return qc_only(a, cues, px, vq, MIN_REL)
    pools, downloaded, rows, dl_errors = {}, {}, [], []

    def pool(q, kind):
        k = (q.lower(), kind)
        if k not in pools: pools[k] = hits_for(px, q, kind)
        return pools[k]

    def attempts_of(c):
        out = []
        for q in c["queries"]:
            short = " ".join(q.split()[:3])
            for kind in (["video", "photo"] if c["want"] == "video" else ["photo"]):
                out.append((q, kind))
                if short.lower() != q.lower(): out.append((short, kind))
        return out

    # candidate lists: (hit, query) in preference order, unique by file id; grown lazily
    cand = {}
    def candidates(ci, n):
        c = cues[ci]
        st = cand.setdefault(ci, {"list": [], "ids": set(), "att": attempts_of(c), "pos": 0})
        while len(st["list"]) < n and st["pos"] < len(st["att"]):
            q, kind = st["att"][st["pos"]]; st["pos"] += 1
            for h in pool(q, kind):
                if h["id"] not in st["ids"]: st["ids"].add(h["id"]); st["list"].append((h, q))
        return st["list"][:n]

    def verdict(h, q):
        return vq.get(h["id"], q) if vq else None

    def ok(h, q, negative):
        if downloaded.get("_fail_" + h["id"]): return False
        return usable(h["tags"], verdict(h, q), MIN_REL, negative)   # unchecked (no key/cap/budget/error): tags without people only

    def select():
        """Pick per cue in order: never a file already used in the same episode; prefer files unused anywhere,
        otherwise the least-used acceptable file. Returns choices and the cues that lacked a fresh pick."""
        ep_used, glob_used, choice, short = collections.defaultdict(set), collections.Counter(), {}, []
        for ci, c in enumerate(cues):
            best = None
            lst = [(h, q) for h, q in cand.get(ci, {}).get("list", []) if ok(h, q, c["negative"]) and h["id"] not in ep_used[c["episode"]]]
            checked = [x for x in lst if verdict(*x)] if vq else lst
            for h, q in (checked or lst):   # AI-checked passes first; unchecked only when no checked candidate is left
                if best is None or glob_used[h["id"]] < glob_used[best[0]["id"]]: best = (h, q)
                if glob_used[h["id"]] == 0: break
            if best is None or glob_used[best[0]["id"]] > 0 or (vq and not checked): short.append(ci)
            if best:
                choice[ci] = (best[0], best[1], glob_used[best[0]["id"]])
                ep_used[c["episode"]].add(best[0]["id"]); glob_used[best[0]["id"]] += 1
        return choice, short

    def vision(cis, lo, hi):
        if not vq: return
        items = [{"id": h["id"], "thumb": h["thumb"], "query": q} for ci in cis for h, q in candidates(ci, hi)[lo:hi]]
        left = vq.check(items)
        print(f"  vision check: {len(items)} candidates, {vq.calls} Gemini calls so far, {left} unchecked", flush=True)

    rounds = [(0, 4), (4, 12), (12, 24)]
    for i in range(len(cues)):
        candidates(i, rounds[0][1])
        if (i + 1) % 100 == 0: print(f"  {i + 1}/{len(cues)} cues searched; {px.requests} API requests", flush=True)
    vision(range(len(cues)), *rounds[0])
    choice, short = select()
    for lo, hi in rounds[1:]:
        if not short: break
        print(f"  {len(short)} cues without a fresh accepted file: widening to {hi} candidates", flush=True)
        for ci in short: candidates(ci, hi)
        vision(short, lo, hi)
        choice, short = select()
        # downloads happen after selection; files that fail to download are excluded and selection re-run
    for _ in range(3):
        failed = False
        for ci, (h, q, reuse) in choice.items():
            if h["id"] in downloaded: continue
            rel = f"media/{h['id']}.{h['ext']}"
            try:
                data = fetch(h["dl"]); open(os.path.join(a.out, rel), "wb").write(data); downloaded[h["id"]] = rel
            except Exception as e:
                dl_errors.append(f"{h['page']}: {e}"); downloaded["_fail_" + h["id"]] = True; failed = True
        if not failed: break
        choice, short = select()

    rej = collections.Counter()
    for ci, c in enumerate(cues):
        for h, q in cand.get(ci, {}).get("list", []):
            v = verdict(h, q)
            if v:
                why = reject_reason(v, MIN_REL, LICENCE, c["negative"])
                if why: rej[why] += 1
        hit = choice.get(ci)
        row = {"query": c["queries"][0] if c["queries"] else "", "episode": c["episode"], "cue": c["cue"], "series": c["series"],
               "licence": "", "file": "", "source_url": "", "tags": "", "kind": c["want"], "author": "", "status": "fallback_drawn",
               **verdict_columns(None), "negative_cue": "yes" if c["negative"] else "no", "ai_checked": "", "reuse_global": "", "note": ""}
        if not c["queries"]: row["note"] = "no query in cue"
        elif not hit: row["note"] = "no accepted hit (tag filter, AI check of people, logo, mood and relevance, same-episode duplicate or no results)"
        if hit and hit[0]["id"] in downloaded:
            h, q, reuse = hit; v = verdict(h, q)
            row.update({"file": downloaded[h["id"]], "source_url": h["page"], "licence": LICENCE, "tags": h["tags"], "kind": h["kind"],
                        "author": h["author"], "status": "matched", "query": q, "reuse_global": reuse,
                        **verdict_columns(v), "ai_checked": "yes" if v else "no",
                        "note": "video wanted, photo used" if c["want"] == "video" and h["kind"] == "photo" else ""})
        rows.append(row)
    files_used = collections.Counter(r["file"] for r in rows if r["status"] == "matched")
    ep_dups = sum(n - 1 for n in collections.Counter((r["episode"], r["file"]) for r in rows if r["status"] == "matched").values() if n > 1)

    with open(os.path.join(a.out, "manifest.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, FIELDS); w.writeheader(); w.writerows(rows)
    sheets = contact_sheets(rows, a.out, a.sheets)
    m = sum(r["status"] == "matched" for r in rows)
    summ = {"cues": len(rows), "matched": m, "fallback_drawn": len(rows) - m,
            "matched_video": sum(r["status"] == "matched" and r["kind"] == "video" for r in rows),
            "video_wanted": sum(c["want"] == "video" for c in cues), "no_query": sum(not c["queries"] for c in cues),
            "files": len([k for k in downloaded if not k.startswith("_fail_")]), "api_requests": px.requests,
            "cache_hits": px.cache_hits,
            "unique_files_used": len(files_used), "cross_cue_reuses": sum(n - 1 for n in files_used.values()),
            "same_episode_duplicates": ep_dups,
            "ai_rejected_candidates": dict(rej), "gemini_calls": vq.calls if vq else 0,
            "gemini_failed_calls": vq.failed_calls if vq else 0, "gemini_model": vq.model if vq else None,
            "gemini_errors": (vq.errors[:10] if vq else []),
            "matched_ai_checked": sum(r["ai_checked"] == "yes" for r in rows),
            "matched_unchecked": sum(r["status"] == "matched" and r["ai_checked"] == "no" for r in rows),
            "api_errors": px.errors[:50], "download_errors": dl_errors[:50],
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
                    f"AI check: {summ['gemini_calls']} Gemini calls ({summ['gemini_model']}), rejected candidates {summ['ai_rejected_candidates']}; "
                    f"{summ['unique_files_used']} unique files, {summ['cross_cue_reuses']} cross-cue reuses, {ep_dups} same-episode duplicates.\n\n"
                    "| Series | Cues | Matched |\n|---|---|---|\n" +
                    "".join(f"| {s} | {v['cues']} | {v['matched']} |\n" for s, v in summ["per_series"].items()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
