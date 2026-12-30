#!/usr/bin/env python3
"""Gemini vision check for stock-media candidates (used by media_fill.py, 22 Dec 2026).

For each candidate (small thumbnail + the cue's search query) Gemini answers:
  people    - none / back / far / side / face: how recognisable the people are
  minors    - a child or teenager is visible
  uniform   - none / police / military / patient
  logo      - a brand logo, trademark or readable product/company name is visible (also on helmets, jackets, trains)
  mood_ok   - nobody looks hurt, afraid, ill, humiliated or at risk
  relevance - 0..1, how well the picture fits the query
passes() then applies the people rule of visual v4 (30 Dec 2026, see variety/pictures.py): people at work are welcome; a
visible face only when the licence of the source allows it, and nobody recognisable next to a negative cue.
Several candidates go into one request (batch) to keep the call count low; calls are hard-capped
(GEMINI_MAX_CALLS, default 600) and cached on disk by (image id, query). Uses the cheapest capable
vision model (gemini-flash-lite-latest, then gemini-2.5-flash-lite, then gemini-flash-latest).
"""
import base64, concurrent.futures as cf, hashlib, io, json, os, random, re, subprocess, tempfile, threading, time, urllib.error, urllib.request

API = "https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent?key={k}"
MODELS = [m for m in os.environ.get("GEMINI_VISION_MODELS", "gemini-flash-lite-latest,gemini-2.5-flash-lite,gemini-flash-latest").split(",") if m]
UA = "scaitechs-video-factory media_vision_qc/1.0"

PROMPT = """You check stock pictures for a corporate training video. People at work are welcome; children, patients, police, military and brands are not.
For EACH numbered image below, answer:
- people: one word for the MOST recognisable person in the picture. "none" = nobody, or only hands; "back" = seen from behind, or a dark silhouette; "far" = too small or blurred for facial features; "side" = working, talking or walking, seen from the side, face turned away or only partly visible; "face" = a face that could identify a person. When in doubt between two, choose the more recognisable one.
- minors: true if anybody could be under 18.
- uniform: "police", "military", "patient" (a person being treated or in hospital clothes) or "none". Helmets, overalls and high-visibility jackets are "none".
- logo: true if a brand logo, trademark, or readable company/product name is visible, also on a helmet, jacket, badge, train or aircraft (generic words, numbers or code on screens do not count).
- mood_ok: false if anybody looks hurt, ill, afraid, angry, humiliated or in danger, or if the picture is suggestive; otherwise true.
- relevance: number 0 to 1, how well the picture illustrates the search query given for that image (1 = clearly shows the subject; 0.5 = loosely related; 0 = unrelated).
Return ONLY a JSON array, one object per image: [{"i": <number>, "people": string, "minors": bool, "uniform": string, "logo": bool, "mood_ok": bool, "relevance": number}]"""
RULES = "people-v4"   # part of the cache key: change it whenever the questions change, so that old answers are not used again
PEOPLE = ("none", "back", "far", "side", "face")
UNIFORMS = ("none", "police", "military", "patient")


def read_answer(a):
    """One answer of the model as a verdict. Anything missing or unknown counts as the stricter case."""
    people, uniform = str(a.get("people", "")).strip().lower(), str(a.get("uniform", "")).strip().lower()
    return {"people": people if people in PEOPLE else "face", "minors": a.get("minors") is not False,
            "uniform": uniform if uniform in UNIFORMS else "unknown", "logo": a.get("logo") is not False,
            "mood_ok": a.get("mood_ok") is True,
            "relevance": round(max(0.0, min(1.0, float(a.get("relevance", 0)))), 2)}


class VisionQC:
    def __init__(self, key, cache_dir, max_calls=600, batch=8, workers=4, budget_s=2400, tries=4, backoff="linear"):
        # backoff="exp" (qc_only mode): 429/500/503 retried up to `tries` times, waiting 4, 8, 16, 32 s (+ Retry-After)
        self.key, self.max_calls, self.batch, self.workers = key, max_calls, batch, workers
        self.tries, self.backoff = tries, backoff
        self.deadline = time.time() + budget_s
        self.calls = self.failed_calls = 0
        self.model = None
        self.lock = threading.Lock()
        self.errors = []
        self.cache_path = os.path.join(cache_dir, "vision_cache.json")
        os.makedirs(cache_dir, exist_ok=True)
        try: self.cache = json.load(open(self.cache_path, encoding="utf-8"))
        except Exception: self.cache = {}

    @staticmethod
    def ck(img_id, query):
        return hashlib.sha1(f"{RULES}|{img_id}|{(query or '').lower()}".encode()).hexdigest()

    def get(self, img_id, query):
        return self.cache.get(self.ck(img_id, query))

    def save(self):
        with self.lock:
            json.dump(self.cache, open(self.cache_path, "w", encoding="utf-8"))

    def _thumb(self, url, path=None):
        from PIL import Image
        if url:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=30) as r:
                data = r.read()
        elif path and path.lower().endswith((".mp4", ".mov", ".webm")):   # local video: frame at 1 s
            with tempfile.TemporaryDirectory() as td:
                fr = os.path.join(td, "f.jpg")
                subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", "1", "-i", path, "-frames:v", "1", fr], check=False)
                data = open(fr, "rb").read()
        else:
            data = open(path, "rb").read()
        im = Image.open(io.BytesIO(data)).convert("RGB"); im.thumbnail((384, 384))
        b = io.BytesIO(); im.save(b, "JPEG", quality=80)
        return base64.b64encode(b.getvalue()).decode()

    def _take_call(self):
        with self.lock:
            if self.calls >= self.max_calls or time.time() > self.deadline: return False
            self.calls += 1; return True

    def _ask(self, parts):
        body = {"contents": [{"parts": parts}],
                "generationConfig": {"temperature": 0, "responseMimeType": "application/json", "maxOutputTokens": 2048,
                                     "mediaResolution": "MEDIA_RESOLUTION_LOW"}}
        models = [self.model] if self.model else MODELS
        last = None
        for m in models:
            for attempt in range(self.tries):
                try:
                    req = urllib.request.Request(API.format(m=m, k=self.key), data=json.dumps(body).encode(),
                                                 headers={"Content-Type": "application/json", "User-Agent": UA})
                    with urllib.request.urlopen(req, timeout=90) as r:
                        js = json.loads(r.read().decode())
                    txt = "".join(p.get("text", "") for p in js["candidates"][0]["content"]["parts"])
                    txt = re.sub(r"^```(json)?|```$", "", txt.strip()).strip()
                    self.model = m
                    return json.loads(txt)
                except urllib.error.HTTPError as e:
                    last = f"{m}: HTTP {e.code}"
                    if e.code in (429, 500, 503):
                        if attempt + 1 >= self.tries: break
                        if self.backoff == "exp":
                            try: ra = float(e.headers.get("Retry-After") or 0)
                            except Exception: ra = 0
                            time.sleep(min(90, max(ra, 4 * 2 ** attempt)) + random.random())
                        else:
                            time.sleep(8 * (attempt + 1))
                        continue
                    if e.code == 400 and "mediaResolution" in body["generationConfig"]:
                        body["generationConfig"].pop("mediaResolution"); continue
                    break  # 404 etc: next model
                except Exception as e:
                    last = f"{m}: {e}"; time.sleep(3 * (attempt + 1))
        raise RuntimeError(last)

    def _run_batch(self, items):
        parts, idx = [{"text": PROMPT}], []
        for it in items:
            try:
                try:
                    b64 = self._thumb(it.get("thumb"), it.get("path"))
                except Exception:
                    if not (it.get("thumb") and it.get("path")): raise
                    b64 = self._thumb(None, it["path"])   # thumbnail URL gone: use the downloaded file
            except Exception as e:
                continue
            n = len(idx) + 1
            parts.append({"text": f"Image {n}: search query = \"{it['query']}\""})
            parts.append({"inline_data": {"mime_type": "image/jpeg", "data": b64}})
            idx.append(it)
        if not idx or not self._take_call(): return
        try:
            ans = self._ask(parts)
        except Exception as e:
            with self.lock: self.failed_calls += 1; self.errors.append(str(e)[:200])
            return
        if isinstance(ans, dict): ans = ans.get("results") or ans.get("images") or [ans]
        for a in ans if isinstance(ans, list) else []:
            try:
                n = int(a.get("i")) - 1
                it = idx[n]
                if n < 0: continue
                v = read_answer(a)
            except Exception:
                continue
            with self.lock: self.cache[self.ck(it["id"], it["query"])] = v

    def check(self, items):
        """items: [{'id','thumb','query'}]; fills the cache. Returns the number of items still unchecked."""
        todo, seen = [], set()
        for it in items:
            k = self.ck(it["id"], it["query"])
            if k in self.cache or k in seen or not (it.get("thumb") or it.get("path")): continue
            seen.add(k); todo.append(it)
        batches = [todo[i:i + self.batch] for i in range(0, len(todo), self.batch)]
        with cf.ThreadPoolExecutor(self.workers) as ex:
            list(ex.map(self._run_batch, batches))
        self.save()
        return sum(1 for it in todo if self.ck(it["id"], it["query"]) not in self.cache)


def face_licence(licence):
    """Sources whose own licence allows recognisable people in ordinary, not offensive use. A CC licence says nothing about the
    person in the picture, so it is not enough here: such a picture needs a human decision (face_ok in the picture library)."""
    return bool(re.match(r"(pixabay|pexels|unsplash)\b", (licence or "").strip(), re.I))


def reject_reason(v, min_rel=0.5, licence="", negative=False):
    """'' = accepted, otherwise the first rule the picture breaks. negative: the cue is about a mistake, failure, breach..."""
    if not v: return "unchecked"
    if v["minors"]: return "minors"
    if v["uniform"] != "none": return "uniform"
    if v["logo"]: return "logo"
    if v["people"] == "face" and not face_licence(licence): return "face_licence"
    if v["people"] in ("face", "side") and negative: return "negative_cue"
    if not v["mood_ok"]: return "mood"
    return "relevance" if v["relevance"] < min_rel else ""


def passes(v, min_rel=0.5, licence="", negative=False):
    return reject_reason(v, min_rel, licence, negative) == ""
