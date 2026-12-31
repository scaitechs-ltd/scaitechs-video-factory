"""Search in Pixabay: the class of tools/media_fill.py, but people are allowed (order of Flavio, 31 Dec 2026)."""
import collections, hashlib, json, os, re, time, urllib.error, urllib.parse, urllib.request
UA = "scaitechs-video-factory media_fill/1.0"
BRANDS = (r"\b(logo|logos|brand|brands|trademark|apple|google|microsoft|windows|amazon|ibm|oracle|iphone|ipad|macbook|imac|"
          r"samsung|dell|cisco|hp|lenovo|sony|nike|coca|facebook|instagram|twitter|youtube|tesla|bmw|audi|mercedes)\b")
def clean(text): return not re.search(BRANDS, text or "", re.I)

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

    def search_id(self, i):
        for a in range(5):
            self._throttle()
            try:
                with urllib.request.urlopen(urllib.request.Request('https://pixabay.com/api/videos/?' + urllib.parse.urlencode({'key': self.key, 'id': i}), headers={'User-Agent': UA}), timeout=30) as r: return json.loads(r.read())['hits'][0]
            except urllib.error.HTTPError as e:
                if e.code != 429 or a == 4: raise
                time.sleep(40)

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


