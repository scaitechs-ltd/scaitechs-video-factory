#!/usr/bin/env python3
"""Post-publish auto-review loop (v1.0, 21 Dec 2026) - Flavio's standing instruction of 21 Dec 2026 12:53 CET:
"for each new video added or updated - an automatic deep peer review using any possible free tool and AI like Gemini
... then put the content off line again and amend it fixing it and automatically republishing it just on auto-pilot".

One cycle, per published item (a video with its YouTube title/description/captions, narration, short/reel, LinkedIn
queue text and website article):
  1. deterministic checks   tools/house_checks.py on every public surface (no AI, no key)
  2. transcript check       captions (SRT) vs the approved narration in script.md, word level
  3. AI review, two passes  Gemma (open-weights) on the Gemini API with GEMINI_API_KEY. Gemma has its own free
                            quota, separate from the Gemini TTS models the narration queue needs; no Gemini text or
                            TTS model is ever called here. Pass A = technical accuracy for the IT / EAM sector; pass B =
                            risk, privacy, legal, appropriateness and consistency. Different prompts, and a different
                            Gemma size where two are offered. ONLY findings both passes agree on are acted on;
                            single-pass findings are logged as "unconfirmed".
  4. decide                 HIGH -> YouTube is NOT touched since 22 Dec 2026 (Flavio: no video is unlisted without his
                            yes; the finding is recorded for the YouTube runner); website -> 'being updated'
                            notice + noindex (status/content_holds.json, applied by the website build), LinkedIn queue
                            item paused (same holds file). MEDIUM / LOW -> no takedown, fixed in this or the next cycle.
  5. fix                    minimal corrections only for the flagged text: deterministic fixers first, then a Gemma
                            minimal rewrite of the flagged sentence with guards (no new numbers, product names or claims,
                            length within limits, re-checked). Narration problems: the SSML part is corrected and the
                            episode goes back into the narration queue, which re-records only the changed part.
  6. re-check and republish all checks again; if clean, the hold is lifted (videos unlisted before 22 Dec 2026 go back
                            to their previous privacy). Not fixable with confidence after 2 attempts -> stays offline, "needs-human".
Records: status/review_state.json (per item), status/review_log.jsonl (append only), status/review_sheet_rows.tsv
(rows only, no header, tab-separated in the '4 Shared log' column order When | Chat | Flavio asked |
What was done | Result or next step: paste under the last row, then empty the file; no Sheets credential exists here),
reviews/postpub_<item>.json. The repository is PUBLIC: records carry rule ids, locations and hashes, never the
flagged text, the deny-list terms or the AI's free-text explanations.

usage: python3 tools/post_publish_review.py [--mode trigger|sweep] [--items MAS92_Ep03 ...] [--folders mas92_ep03 ...]
          [--live] [--apply] [--mock-ai DIR] [--no-ai] [--out DIR] [--max-ai-items N]
  --live    talk to YouTube (read the live title/description, set privacy, update text/captions) and fetch the
            live website article. Without it nothing outside this repository is touched.
  --apply   write fixes into the repository (descriptions, captions, SSML, LinkedIn queue, holds). Without it
            the cycle is a dry run: decisions and records only, written under --out.
Provided as internal tooling without warranty. SCAITECHS LTD.
"""
import argparse, datetime as dt, difflib, glob, hashlib, html as htmlmod, json, os, re, sys, time
import xml.dom.minidom

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import house_checks as hc  # noqa: E402

VERSION = "post_publish_review v1.3"
API = "https://generativelanguage.googleapis.com/v1beta"
MAX_ATTEMPTS = 2
YT_AUTO_UNLIST = False   # Flavio, 22 Dec 2026: this review never changes a video's visibility by itself
AI_STALE_DAYS = 7
REMAKE_MAJOR = 3                       # v3.x = the Academy remake; older versions are "legacy" (see takedown scope)
TAKEDOWN_CATS = {"privacy", "confidentiality", "inappropriate", "legal"}
ALWAYS_TAKEDOWN_RULES = {"personal_email", "personal_phone", "uk_ni_number", "drive_link", "drive_id",
                         "confidential_term", "current_contract", "inappropriate"}       # golden rule: act at once
# legacy items (first published and not updated since the cut-over) are taken offline only for these
LEGACY_TAKEDOWN_RULES = {"personal_email", "personal_phone", "uk_ni_number", "drive_link", "drive_id", "confidential_term", "current_contract"}
LEGAL_RULES = {"disclaimer_missing", "ai_notice_missing", "mri_line_missing"}
MAX_TAKEDOWNS = int(os.environ.get("REVIEW_MAX_TAKEDOWNS", "3"))
# 23 Dec 2026: a run always ends. No single wait is longer than MAX_WAIT seconds, no new item starts after RUN_MINUTES, and
# the AI passes stop for the rest of the run when the free allowance is used up. What was done is always recorded.
MAX_WAIT = int(os.environ.get("REVIEW_MAX_WAIT", "90"))
RUN_MINUTES = float(os.environ.get("REVIEW_RUN_MINUTES", "40"))
STARTED = time.time()
# the checks without AI cover every item in every run; the AI passes get their own share of the time and stop after two failures in a row
AI_MINUTES = float(os.environ.get("REVIEW_AI_MINUTES", "20"))
MAX_LIVE_EDITS = int(os.environ.get("REVIEW_MAX_EDITS", "10"))     # text edits to live items per run (blast radius)
# legacy = first published, and not updated, on/after this time; legacy items are reviewed and logged only (default, no
# repository variable needed). Only a HIGH privacy/confidentiality finding takes a legacy item offline (needs-human).
CUTOVER = os.environ.get("REVIEW_CUTOVER", "2026-12-21T00:00:00Z")  # circuit breaker for non-privacy takedowns per run
SITE = "https://www.scaitechs.com"


def now():
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def load(p, default):
    try:
        return json.load(open(p, encoding="utf-8"))
    except Exception:
        return default


def save(p, obj):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as fh:
        json.dump(obj, fh, indent=1, ensure_ascii=False)
        fh.write("\n")


def sha(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()[:16]


def vkey(v):
    return tuple(int(x) for x in re.findall(r"\d+", v)) or (0,)


def split_name(name):
    m = re.match(r"^(.*?)_(v\d+(?:\.\d+)*)$", name)
    return (m.group(1), m.group(2)) if m else (name, "v0")


def say(*a):
    print(*a, flush=True)


# ------------------------------------------------------------------ inventory
def episode_folders():
    out = {}
    for p in glob.glob(os.path.join(ROOT, "episodes", "*", "episode.json")):
        e = load(p, {})
        if e.get("name"):
            out[split_name(e["name"])[0]] = (os.path.basename(os.path.dirname(p)), e)
    return out


def yt_id(url):
    m = re.search(r"(?:youtu\.be/|v=|shorts/)([A-Za-z0-9_-]{11})", url or "")
    return m.group(1) if m else ""


def inventory(only_bases=None, only_folders=None):
    """Published items: one per base name (latest current version), from status/pipeline.json and the upload ledgers."""
    eps = episode_folders()
    pipe = load(os.path.join(ROOT, "status", "pipeline.json"), {}).get("episodes", {})
    up = load(os.path.join(ROOT, "uploads", "uploaded.json"), {}).get("uploaded", {})
    items = {}
    for name, v in pipe.items():
        if "superseded" in (v.get("next") or ""):
            continue
        if not (v.get("youtube") or v.get("website_storage")):
            continue
        base, ver = split_name(name.split("_Reel_")[0].split("_Short_")[0])
        kind = "reel" if "_Reel_" in name else "short" if "_Short_" in name else "long"
        key = base if kind == "long" else f"{base}/{kind}"
        it = items.setdefault(key, {"key": key, "base": base, "kind": kind, "versions": {}})
        it["versions"][name] = {"version": ver, "youtube": yt_id(v.get("youtube")), "web": v.get("website_storage", ""),
                                "title": v.get("title", "")}
    for name, v in up.items():
        if name in pipe or not v.get("video_id"):
            continue
        base, ver = split_name(name)
        it = items.setdefault(base, {"key": base, "base": base, "kind": "long", "versions": {}})
        it["versions"][name] = {"version": ver, "youtube": v["video_id"], "web": "", "title": v.get("title", "")}
    when = {v.get("video_id"): v.get("uploaded_at", "") for v in up.values() if v.get("video_id")}
    for v in load(os.path.join(ROOT, "status", "youtube_channel.json"), {}).get("public", []):
        when.setdefault(v.get("id"), v.get("published", ""))
    out = []
    for key, it in items.items():
        latest = max(it["versions"], key=lambda n: vkey(it["versions"][n]["version"]))
        it["name"] = latest
        it["version"] = it["versions"][latest]["version"]
        it["youtube_ids"] = sorted({v["youtube"] for v in it["versions"].values() if v["youtube"]})
        it["youtube"] = it["versions"][latest]["youtube"]
        it["title"] = it["versions"][latest]["title"]
        it["folder"] = eps.get(it["base"], ("", {}))[0]
        t = when.get(it["youtube"], "")
        it["legacy"] = (t < CUTOVER) if t else vkey(it["version"])[0] < REMAKE_MAJOR
        out.append(it)
    # candidates by folder (e.g. a v3 episode just published, or a dry run of an episode not yet uploaded)
    for f in only_folders or []:
        e = load(os.path.join(ROOT, "episodes", f, "episode.json"), {})
        if not e.get("name"):
            continue
        base, ver = split_name(e["name"])
        hit = next((i for i in out if i["key"] == base), None)
        if hit:
            ids = [v["youtube"] for n, v in hit["versions"].items() if n == e["name"] and v["youtube"]]
            hit.update({"name": e["name"], "version": ver, "folder": f, "title": e.get("title", hit["title"]), "candidate": True,
                        "youtube_ids": ids, "youtube": ids[0] if ids else "", "legacy": False})
        else:
            out.append({"key": base, "base": base, "kind": "long", "name": e["name"], "version": ver, "folder": f,
                        "title": e.get("title", ""), "youtube": "", "youtube_ids": [], "versions": {}, "candidate": True, "legacy": False})
    if only_bases or only_folders:
        want = set(only_bases or []) | {split_name(load(os.path.join(ROOT, "episodes", f, "episode.json"), {}).get("name", ""))[0]
                                        for f in (only_folders or [])}
        out = [i for i in out if i["base"] in want or i["key"] in want]
    return sorted(out, key=lambda i: i["key"])


# ------------------------------------------------------------------ surfaces
def latest_file(pattern, rx):
    c = glob.glob(os.path.join(ROOT, pattern))
    return max(c, key=lambda p: vkey(re.search(rx, p).group(1)) if re.search(rx, p) else (0,)) if c else ""


def md_section(md, heading):
    m = re.search(r"(?ms)^##\s+" + re.escape(heading) + r"\s*\n(.*?)(?=^##\s|\Z)", md)
    return m.group(1).strip() if m else ""


def narration_from_script(path):
    """Approved narration (written forms) from script.md: the column headed 'Narration'."""
    if not os.path.exists(path):
        return []
    rows, col = [], None
    for line in open(path, encoding="utf-8"):
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if col is None:
            col = next((i for i, c in enumerate(cells) if c.lower().startswith("narration")), None)
            continue
        if set("".join(cells)) <= set("-: ") or col >= len(cells):
            continue
        rows.append((cells[0], cells[col]))
    return rows


def srt_plain(raw):
    out = []
    for block in re.split(r"\n\s*\n", raw.replace("\r\n", "\n")):
        out.append(" ".join(l for l in block.strip().split("\n") if l.strip() and not re.fullmatch(r"\d+", l.strip()) and "-->" not in l))
    return " ".join(out)


def srt_text(path):
    if not path or not os.path.exists(path):
        return ""
    out = []
    for block in re.split(r"\n\s*\n", open(path, encoding="utf-8").read().replace("\r\n", "\n")):
        lines = [l for l in block.strip().split("\n") if l.strip()]
        lines = [l for l in lines if not re.fullmatch(r"\d+", l.strip()) and "-->" not in l]
        out.append(" ".join(lines))
    return " ".join(out)


def text_values(obj, keys=("title", "hook", "narration", "text", "caption", "cta", "line", "question", "answer")):
    out = []
    if isinstance(obj, dict):
        for k, v in obj.items():
            if isinstance(v, str) and k in keys:
                out.append(v)
            elif isinstance(v, (dict, list)):
                out += text_values(v, keys)
    elif isinstance(obj, list):
        for v in obj:
            out += text_values(v, keys)
    return out


LINKEDIN_KEY = lambda lid: (lambda m: f"{m.group(1).upper()}_Ep{int(m.group(2)):02d}" if m else "")(re.match(r"^(MAS92|AI92|EVO|EVOM|BSAD|SUP)-ep(\d+)$", lid)) \
    or {"INT-ep2": "Episode02", "INT-ep3": "Episode03", "INT-ep4": "Episode04", "INT-ep5": "Episode05"}.get(lid, "")


def gather(item, live=None):
    """{surface: text} for one item, plus paths used. Live mode prefers what is actually public."""
    s, paths = {}, {}
    f = item.get("folder")
    d = os.path.join(ROOT, "episodes", f) if f else ""
    name, base = item["name"], item["base"]
    s["title"] = item.get("title") or (load(os.path.join(d, "episode.json"), {}).get("title", "") if d else "")
    # description: live YouTube > a description file for exactly this version > the publishing pack of the version in
    # the folder > the newest older description of the same video (legacy items)
    same_version = bool(d) and load(os.path.join(d, "episode.json"), {}).get("name") == name
    desc = latest_file(f"publish/{name}_YouTube_Description_v*.txt", r"_Description_(v[\d.]+)\.txt")
    if not desc and d and os.path.exists(os.path.join(d, "youtube_description.txt")) and same_version:
        desc = os.path.join(d, "youtube_description.txt")
    pack = latest_file(f"episodes/{f}/source*/*_Publish_v*.md", r"_Publish_(v[\d.]+)\.md") if (d and same_version) else ""
    if not desc and not pack:
        desc = latest_file(f"publish/{base}_v*_YouTube_Description_v*.txt", r"_(v[\d.]+)_YouTube")
    if desc:
        s["description"] = open(desc, encoding="utf-8").read(); paths["description"] = desc
    elif pack:
        md = open(pack, encoding="utf-8").read()
        s["description"] = md_section(md, "YouTube description"); paths["description_pack"] = pack
        lk = "\n\n".join(x for x in (md_section(md, "LinkedIn post: personal profile (Flavio Negri)"),
                                    md_section(md, "LinkedIn post: company page (SCAITECHS LTD)")) if x)
        if lk:
            s["linkedin"] = lk
    if live and item.get("youtube") and item["youtube"] in live.get("yt", {}):
        v = live["yt"][item["youtube"]]
        s["title"], s["description"] = v["title"], v["description"]; paths["description"] = "youtube:" + item["youtube"]
    if live:
        item["privacy_by_id"] = {vid: live["yt"].get(vid, {}).get("privacy", "unknown") for vid in item.get("youtube_ids", [])}
    item["same_version"] = same_version
    if d and item["kind"] == "long":
        rows = [] if not same_version else narration_from_script(os.path.join(d, "script.md"))
        if rows:
            s["narration"] = "\n".join(r[1] for r in rows); paths["narration"] = os.path.join(d, "script.md")
            item["_rows"] = rows
        ver = item["version"]
        ss = sorted(glob.glob(os.path.join(d, "ssml", f"*_{ver}_part*.ssml"))) if same_version else []
        if ss:
            s["ssml"] = "\n".join(open(p, encoding="utf-8").read() for p in ss); paths["ssml"] = ss
        srt = os.path.join(d, f"{name}.srt")
        if not os.path.exists(srt):
            srt = latest_file(f"publish/{name}_captions_v*.srt", r"_captions_(v\d+)") or os.path.join(ROOT, "publish", f"{name}.srt")
        if os.path.exists(srt):
            s["captions"] = open(srt, encoding="utf-8").read(); paths["captions"] = srt
        for cut in (("short", "reel") if same_version else ()):
            rj = os.path.join(d, cut, "reel.json")
            if os.path.exists(rj):
                s[cut] = "\n".join(text_values(load(rj, {}))); paths[cut] = rj
    # LinkedIn queue text for this base
    q = load(os.path.join(ROOT, "data", "linkedin_queue.json"), [])
    done = load(os.path.join(ROOT, "status", "linkedin_posted.json"), {})
    gone = set(done.get("posted", {})) | set(done.get("skipped", {}))       # posted items cannot be edited from here
    lk = [x for x in q if LINKEDIN_KEY(x.get("id", "")) == base and x.get("id") not in gone]
    if lk:
        s["linkedin"] = (s.get("linkedin", "") + "\n\n" + "\n\n".join(x.get("text", "") for x in lk)).strip()
        item["linkedin_ids"] = [x["id"] for x in lk]
    # live website article linked from the description
    if live is not None and live.get("web", True):
        for u in re.findall(r"https://(?:www\.)?scaitechs\.com/[^\s)\"'>]+", s.get("description", "")):
            if re.search(r"/(?:videos/?|terms|privacy|contact)?$", u) or "sub_confirmation" in u:
                continue
            u = u.split("#")[0]
            if re.search(r"/(?:(?:it|es|fr)/)?(?:videos|academy)?/?$", u):      # an index page is not the article of this video
                continue
            txt = fetch_page_text(u)
            if txt:
                s["article"] = txt; paths["article"] = u.replace("https://www.scaitechs.com", "").replace("https://scaitechs.com", "")
                break
    item["_paths"] = paths
    return {k: v for k, v in s.items() if v and v.strip()}


def fetch_page_text(url):
    try:
        import requests
        r = requests.get(url, timeout=30, headers={"User-Agent": "scaitechs-video-factory review"})
        if r.status_code != 200:
            return ""
        m = re.search(r"(?s)<main[^>]*>(.*?)</main>", r.text)
        body = m.group(1) if m else r.text
        body = re.sub(r"(?s)<script.*?</script>|<style.*?</style>", " ", body)
        return htmlmod.unescape(re.sub(r"[ \t]+", " ", re.sub(r"<[^>]+>", " ", body))).strip()
    except Exception:
        return ""


# ------------------------------------------------------------------ transcript check
def norm_words(t):
    t = t.lower().replace("’", "'")
    return re.findall(r"[a-z0-9]+(?:['.][a-z0-9]+)*", t)


def transcript_check(item, surf):
    """Captions vs the approved narration of the SAME version. Returns (findings, stats)."""
    if "captions" not in surf or "narration" not in surf:
        return [], {"checked": False, "why": "captions or approved narration missing"}
    cap_path = item["_paths"].get("captions", "")
    if item["name"] not in os.path.basename(cap_path):
        return [], {"checked": False, "why": "captions belong to another version than the approved script"}
    a, b = norm_words(surf["narration"]), norm_words(srt_text(cap_path))
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    changed = [op for op in sm.get_opcodes() if op[0] != "equal"]
    diff_words = sum(max(i2 - i1, j2 - j1) for _, i1, i2, j1, j2 in changed)
    ratio = diff_words / max(len(a), 1)
    out = []
    for tag, i1, i2, j1, j2 in changed[:20]:
        out.append({"rule": "transcript_mismatch", "severity": "HIGH" if ratio >= 0.10 else "MEDIUM" if (i2 - i1 + j2 - j1) >= 3 else "LOW",
                    "surface": "captions", "loc": f"script word {i1}", "hash": hc.h(" ".join(b[j1:j2]) or tag), "fix": "captions must match the approved narration"})
    return out, {"checked": True, "words_script": len(a), "words_captions": len(b), "diff_words": diff_words, "ratio": round(ratio, 4)}


# ------------------------------------------------------------------ AI (Gemma only)
PROMPT_COMMON = """Today is {today}. Your training data may be older than the newest releases (for example Maximo Application Suite 9.1
and 9.2, Java 25 support, newer OpenShift or DB2 versions). Never report something as wrong only because you do not know it:
then use confidence "unsure". Examples in the text are declared synthetic; invented company names in examples are allowed.
House style you must NOT flag: DB2, ORACLE and SQL SERVER written in capitals; "Maximo 7.6" for the 7.6.x family; British spelling.
Each surface is marked "=== SURFACE: <name> ===". Quote at most 15 consecutive words EXACTLY as they appear in the text.
Answer with a JSON array only (no prose), [] if there is nothing to report. Each element:
{{"severity":"HIGH|MEDIUM|LOW","category":"<one of: {cats}>","surface":"<surface name>","quote":"<exact words>",
"problem":"<one sentence>","fix":"<smallest correction, same meaning>","confidence":"certain|likely|unsure"}}
Never invent problems and never praise. HIGH only for content that is wrong in a way that could mislead or harm a reader,
or that is a privacy, confidentiality, legal or appropriateness problem.

{bundle}"""

PROMPT_A = """You are pass A of a two-reviewer panel: a senior enterprise-asset-management and platform architect (IBM Maximo 7.6,
Maximo Application Suite 9.x incl. 9.2, Maximo Manage, DB2, ORACLE, SQL SERVER, Red Hat OpenShift, Azure, AWS, MRI Evolution,
BIRT, Cognos, Power BI). Review this published SCAITECHS LTD training video package for:
- technical accuracy: wrong, outdated, overstated or dangerous statements (e.g. advice that risks data loss or security);
- consistency: numbers, versions, steps or names that differ between the narration, captions, title, description, short,
  reel, LinkedIn text and article;
- narration that is wrong or inappropriate for a professional IT audience.
""" + PROMPT_COMMON

PROMPT_B = """You are pass B of a two-reviewer panel: a risk, privacy and publishing-compliance reviewer for a UK IT consultancy
(SCAITECHS LTD) that publishes training videos about enterprise software. Review this published package for:
- privacy: personal data of any real person (emails, phone numbers, addresses, IDs) other than the company's own contact lines;
- confidentiality: names of real client organisations, end clients, agencies or colleagues, descriptions of a specific
  current contract or engagement, dates tied to a client, internal file names, document ids or job codes;
- legal: missing or wrong disclaimer, missing notice that the presenter/voice is AI-generated, vendor affiliation implied
  (SCAITECHS is independent of IBM, MRI Software, Microsoft, Red Hat, AWS), prices, guarantees, certification claims;
- inappropriate: unprofessional, offensive, discriminatory or misleading wording; episode numbers in public text;
- consistency between the surfaces, and technical statements that are plainly wrong.
""" + PROMPT_COMMON

CATS = "accuracy, consistency, privacy, confidentiality, legal, inappropriate, claims, style"

PROMPT_FIX = """You correct ONE flagged passage of a published SCAITECHS LTD training text. Make the smallest change that removes the
problem. Keep the meaning, tone, British spelling and house style (DB2, ORACLE, SQL SERVER in capitals). Never add a new fact,
number, product, version, claim or name. If removing words is enough, remove them. If you cannot fix it with confidence,
answer {{"replace": null}}.
Problem: {problem}
Suggested direction: {fix}
Passage (exact text to replace):
<<<{passage}>>>
Answer JSON only: {{"replace": "<new passage>"}}"""


class Gemma:
    def __init__(self, key, mock_dir=None):
        self.key, self.mock_dir, self.models, self.calls, self.errors = key, mock_dir, None, 0, []
        self._last = 0.0
        self.spent = set()   # models whose daily allowance is used up

    def available(self):
        return bool(self.mock_dir) or bool(self.key)

    def pick(self):
        if self.models is not None:
            return self.models
        import requests
        names = []
        try:
            r = requests.get(f"{API}/models", params={"pageSize": 200}, headers={"x-goog-api-key": self.key}, timeout=60)
            r.raise_for_status()
            names = [m["name"].split("/", 1)[1] for m in r.json().get("models", [])
                     if "generateContent" in m.get("supportedGenerationMethods", [])]
        except Exception as e:
            self.errors.append(f"model list: {type(e).__name__}")
        size = lambda n: (int((re.search(r"gemma-(\d+)", n) or [0, 0])[1]), int((re.search(r"(\d+)b", n) or [0, 0])[1]))
        gemma = sorted([n for n in names if n.startswith("gemma") and n.endswith("-it")], key=size, reverse=True)
        self.models = gemma or ["gemma-3-27b-it", "gemma-3-12b-it"]
        return self.models

    def _call(self, model, prompt):
        import requests
        if time.time() - STARTED > AI_MINUTES * 60 or model in self.spent:
            raise RuntimeError(f"{model}: time or free allowance used up for this run")
        # Gemma free tier: about 15,000 input tokens a minute; pace calls by size (4 characters ~ 1 token)
        need = 60.0 * (len(prompt) / 4) / 14000
        wait = self._last + need - time.time()
        if wait > 0:
            time.sleep(wait)
        body = {"contents": [{"role": "user", "parts": [{"text": prompt}]}], "generationConfig": {"temperature": 0.1}}
        for attempt in range(2):
            r = requests.post(f"{API}/models/{model}:generateContent", json=body, headers={"x-goog-api-key": self.key}, timeout=(20, 120))
            self._last = time.time()
            if r.status_code in (429, 500, 502, 503, 504):
                ra = str(r.headers.get("Retry-After") or "")
                asked = int(ra) if ra.isdigit() else 0
                if r.status_code == 429 and (asked > MAX_WAIT or "PerDay" in r.text.replace(" ", "")):
                    self.spent.add(model)
                    raise RuntimeError(f"{model}: daily allowance used up")
                time.sleep(min(asked or 30 * (attempt + 1), MAX_WAIT)); continue
            if r.status_code != 200:
                raise RuntimeError(f"{model}: HTTP {r.status_code}")
            parts = ((r.json().get("candidates") or [{}])[0].get("content") or {}).get("parts") or []
            self.calls += 1
            return "".join(p.get("text", "") for p in parts if not p.get("thought"))
        raise RuntimeError(f"{model}: still rate limited")

    def ask(self, which, prompt, item_key):
        """which: 'A', 'B' or 'fix'. Returns raw text, or None when no Gemma model answered."""
        if self.mock_dir:
            for cand in (f"{item_key.replace('/', '_')}.{which}.json", f"default.{which}.json"):
                p = os.path.join(self.mock_dir, cand)
                if os.path.exists(p):
                    self.calls += 1
                    return open(p, encoding="utf-8").read()
            return "[]" if which != "fix" else '{"replace": null}'
        models = self.pick()
        order = models if which != "B" else (models[1:2] + models[:1] + models[2:])   # pass B on a different Gemma size
        for m in order[:3]:
            try:
                return self._call(m, prompt)
            except Exception as e:
                self.errors.append(str(e)[:120])
        return None


def parse_json(text, want=list):
    if text is None:
        return None
    t = re.sub(r"^```(?:json)?|```$", "", text.strip(), flags=re.M).strip()
    rx = r"\[.*\]" if want is list else r"\{.*\}"
    m = re.search(rx, t, re.S)
    try:
        v = json.loads(m.group(0) if m else t)
        return v if isinstance(v, want) else None
    except Exception:
        return None


def bundle(surf, limit=44000):
    order = ["title", "description", "narration", "short", "reel", "linkedin", "article"]   # captions = narration (checked by diff)
    if "narration" not in surf and "captions" in surf:
        order.insert(2, "captions")                     # legacy video: the captions are the only record of what is said
    out, used = [], 0
    for k in order:
        if k in surf:
            t = surf[k] if k != "captions" else srt_plain(surf[k])
            t = t[: max(0, min(len(surf[k]), limit - used))]
            used += len(t)
            out.append(f"=== SURFACE: {k} ===\n{t}")
    return "\n\n".join(out)


def toks(s):
    return set(norm_words(s))


def same_spot(a, b):
    if a.get("surface") and b.get("surface") and a["surface"] != b["surface"] and {a["surface"], b["surface"]} - {"narration", "captions"}:
        return False
    qa, qb = (a.get("quote") or "").strip().lower(), (b.get("quote") or "").strip().lower()
    if not qa or not qb:
        return False
    if qa in qb or qb in qa:
        return True
    ta, tb = toks(qa), toks(qb)
    return len(ta & tb) / max(len(ta | tb), 1) >= 0.5


SEV = {"LOW": 1, "MEDIUM": 2, "HIGH": 3}


def agree(fa, fb, surf):
    """Findings both passes report (same surface, overlapping quote that really occurs in the text)."""
    agreed, used_b = [], set()
    for x in fa:
        for j, y in enumerate(fb):
            if j in used_b or not same_spot(x, y):
                continue
            q = x["quote"] if len(x.get("quote", "")) >= len(y.get("quote", "")) else y["quote"]
            surface = x.get("surface") or y.get("surface")
            text = surf.get(surface, "")
            if q and q not in text:
                q = next((c["quote"] for c in (x, y) if c.get("quote") and c["quote"] in text), q)
            sev = min(SEV.get(str(x.get("severity")).upper(), 1), SEV.get(str(y.get("severity")).upper(), 1))
            cat = x.get("category") if x.get("category") == y.get("category") else (x.get("category") if x.get("category") in TAKEDOWN_CATS else y.get("category"))
            certain = x.get("confidence") == "certain" and y.get("confidence") == "certain"
            agreed.append({"severity": {1: "LOW", 2: "MEDIUM", 3: "HIGH"}[sev], "category": cat, "surface": surface, "quote": q,
                           "in_text": bool(q and q in text), "problem": x.get("problem", ""), "fix": x.get("fix") or y.get("fix", ""),
                           "certain": certain})
            used_b.add(j)
            break
    return agreed


def ai_review(ai, item, surf):
    if not ai or not ai.available():
        return {"ran": False, "why": "no Gemma key"}, [], 0
    today = dt.date.today().isoformat()
    b = bundle(surf)
    ra = ai.ask("A", PROMPT_A.format(today=today, cats=CATS, bundle=b), item["key"])
    rb = ai.ask("B", PROMPT_B.format(today=today, cats=CATS, bundle=b), item["key"])
    fa, fb = parse_json(ra), parse_json(rb)
    if fa is None or fb is None:
        return {"ran": False, "why": "a Gemma pass gave no usable answer", "errors": ai.errors[-3:]}, [], 0
    fa = [x for x in fa if isinstance(x, dict)]
    fb = [x for x in fb if isinstance(x, dict)]
    agreed = agree(fa, fb, surf)
    unconfirmed = len(fa) + len(fb) - 2 * len(agreed)
    return {"ran": True, "pass_a": len(fa), "pass_b": len(fb), "agreed": len(agreed), "unconfirmed": unconfirmed}, agreed, unconfirmed


# ------------------------------------------------------------------ decision
def classify(item, det, ai_agreed):
    """Return (actions list, takedown bool, verify list). Each action: dict with severity/category/source."""
    legacy = item.get("legacy", False)
    acts, verify, takedown, priv = [], [], False, False
    for f in det:
        a = dict(f, source="deterministic")
        if f["severity"] == "HIGH":
            if f["rule"] in ALWAYS_TAKEDOWN_RULES:
                # golden rule: privacy / confidentiality is taken offline at once, legacy items included
                a["takedown"] = (not legacy) or f["rule"] in LEGACY_TAKEDOWN_RULES
                priv = priv or a["takedown"]
            else:
                a["takedown"] = not legacy        # legacy items: review and log only
        acts.append(a)
    for f in ai_agreed:
        if not f.get("in_text"):
            continue          # both passes quoted words that are not in the text: treated as a hallucination, logged only
        a = {"rule": "ai_" + str(f.get("category")), "severity": f["severity"], "surface": f.get("surface"),
             "loc": "quote", "hash": hc.h(f.get("quote") or ""), "fix": "", "source": "ai_agreed", "_ai": f}
        cat = f.get("category")
        if f["severity"] == "HIGH":
            if cat in ("privacy", "confidentiality"):
                a["takedown"] = True; priv = True
            elif cat == "inappropriate":
                a["takedown"] = not legacy; priv = priv or not legacy
            elif cat == "legal":
                a["takedown"] = not legacy
            elif cat == "accuracy" and f.get("certain") and f.get("in_text"):
                a["takedown"] = True
            else:   # accuracy not certain, consistency, claims, style: never a takedown on AI word alone
                a["severity"] = "MEDIUM"; a["needs_verify"] = cat == "accuracy"
                if cat == "accuracy":
                    verify.append(a)
        acts.append(a)
    takedown = any(a.get("takedown") for a in acts)
    return acts, takedown, verify, priv


# ------------------------------------------------------------------ fixes
def guard_ok(old, new, deny):
    if new is None or not new.strip():
        return False
    if not (0.4 <= len(new) / max(len(old), 1) <= 1.6) and len(old) > 30:
        return False
    nums_old, nums_new = set(re.findall(r"\d+(?:[.,]\d+)*", old)), set(re.findall(r"\d+(?:[.,]\d+)*", new))
    if nums_new - nums_old:
        return False                                   # no new numbers / versions
    starters = {"The", "This", "That", "These", "It", "A", "An", "In", "On", "For", "Use", "We", "You", "Our", "If", "When", "Then", "And", "But"}
    words_old = set(re.findall(r"[A-Za-z][A-Za-z0-9]*", old))
    if {w for w in re.findall(r"[A-Za-z][A-Za-z0-9]*", new) if re.search(r"[A-Z]", w) and w not in words_old and w not in starters}:
        return False                                   # no new names, products or acronyms
    if any(rx.search(new) for rx in deny):
        return False
    if re.search(r"\b(guarantee|certified|always works|100%)\b", new, re.I) and not re.search(r"\b(guarantee|certified|always works|100%)\b", old, re.I):
        return False
    return True


def sentence_around(text, quote):
    i = text.find(quote)
    if i < 0:
        return None
    a = max(text.rfind(". ", 0, i), text.rfind("\n", 0, i))
    b_candidates = [x for x in (text.find(". ", i + len(quote)), text.find("\n", i + len(quote))) if x >= 0]
    b = min(b_candidates) + 1 if b_candidates else len(text)
    return text[a + 1 if a >= 0 else 0:b].strip()


def line_at(text, loc):
    m = re.match(r"line (\d+)", loc or "")
    if not m:
        return None
    lines = text.split("\n")
    n = int(m.group(1)) - 1
    return lines[n] if 0 <= n < len(lines) else None


def fix_text_surface(ai, item, surface, text, acts, deny):
    """Deterministic fixes, then Gemma minimal rewrites for the rest. Returns (new_text, fixed, unfixed)."""
    mine = [a for a in acts if a.get("surface") == surface]
    new, fixed = hc.fix_text(text, surface, [a for a in mine if a["source"] == "deterministic"])
    unfixed = []
    for a in mine:
        if a["source"] == "deterministic" and a["rule"] in fixed:
            continue
        if a["source"] == "deterministic" and a["severity"] == "LOW":
            continue
        if a["source"] == "deterministic":
            passage = line_at(new, a.get("loc"))
            problem = {"confidential_term": "names a real organisation or person that must not appear in public content",
                       "personal_phone": "contains a personal phone number", "uk_ni_number": "contains a personal ID number",
                       "current_contract": "hints at current contract work", "inappropriate": "contains inappropriate wording",
                       "episode_number": "contains an episode number", "retired_name": "uses a retired presenter name",
                       "bare_7_6": "a bare version number without the product name"}.get(a["rule"], a["rule"])
            direction = "use a generic sector term or remove the words" if a["rule"] != "bare_7_6" else 'write "Maximo 7.6"'
        else:
            q = a["_ai"].get("quote") or ""
            if q and q in text and q not in new:
                fixed.append(a["rule"]); continue      # the flagged words were already changed by an earlier fix
            passage = sentence_around(new, q) if q and q in new else None
            problem, direction = a["_ai"].get("problem", ""), a["_ai"].get("fix", "")
        if not passage or not ai or not ai.available():
            unfixed.append(a["rule"]); continue
        ans = parse_json(ai.ask("fix", PROMPT_FIX.format(problem=problem, fix=direction, passage=passage), item["key"]), dict) or {}
        rep = ans.get("replace")
        if guard_ok(passage, rep, deny) and passage in new:
            new = new.replace(passage, rep, 1); fixed.append(a["rule"])
        else:
            unfixed.append(a["rule"])
    return new, sorted(set(fixed)), unfixed


def bump_file(path, rx_ver):
    m = re.search(rx_ver, path)
    if not m:
        return path
    v = m.group(1)
    nv = re.sub(r"(\d+)$", lambda k: str(int(k.group(1)) + 1), v)
    return path[:m.start(1)] + nv + path[m.end(1):]


def narration_fix(ai, item, acts, deny, apply):
    """Correct the SSML part(s) that carry a flagged narration passage, and the script.md row; queue re-narration.
    Returns (changed_parts, unfixed)."""
    paths = item["_paths"].get("ssml") or []
    narr = [a for a in acts if a.get("surface") in ("narration", "ssml", "captions") and a["severity"] in ("HIGH", "MEDIUM")
            and a["rule"] not in ("transcript_mismatch",)]
    if not narr:
        return [], []
    if not item.get("same_version"):
        # the published video is an older version than the one now in the folder (e.g. v1.5 live, v3.1 being remade):
        # its narration is superseded by the remake, so it is not re-recorded here
        return [], ["superseded_narration"]
    texts = {p: open(p, encoding="utf-8").read() for p in paths}
    changed, unfixed, script_edits = set(), [], {}
    for a in narr:
        if a["source"] == "deterministic" and a["rule"] == "brand_spoken":
            for p, t in texts.items():
                nt, fx = hc.fix_text(t, "ssml", [a])
                if fx and nt != t and valid_xml(nt):
                    texts[p] = nt; changed.add(p)
            continue
        q = (a.get("_ai") or {}).get("quote", "")
        if not q or not ai or not ai.available():
            unfixed.append(a["rule"]); continue
        # the written quote rarely appears verbatim in SSML (numbers are spelled out); find the part by word overlap
        best, score = None, 0
        for p, t in texts.items():
            sc = len(toks(q) & toks(re.sub(r"<[^>]+>", " ", t)))
            if sc > score:
                best, score = p, sc
        if not best:
            unfixed.append(a["rule"]); continue
        plain_sent = None
        for sent in re.split(r"(?<=[.?!])\s+", re.sub(r"<[^>]+>", " ", texts[best])):
            if len(toks(q) & toks(sent)) >= max(2, int(0.6 * len(toks(q)))):
                plain_sent = sent.strip(); break
        if not plain_sent or plain_sent not in texts[best]:
            unfixed.append(a["rule"]); continue
        ans = parse_json(ai.ask("fix", PROMPT_FIX.format(problem=a["_ai"].get("problem", ""), fix=a["_ai"].get("fix", ""), passage=plain_sent),
                                item["key"]), dict) or {}
        rep = ans.get("replace")
        if guard_ok(plain_sent, rep, deny):
            nt = texts[best].replace(plain_sent, htmlmod.escape(rep, quote=False), 1)
            if valid_xml(nt):
                texts[best] = nt; changed.add(best)
                # captions come from the script's narration column: same edit there when the written form is identical
                sp = item["_paths"].get("narration")
                if sp:
                    st_ = script_edits.setdefault(sp, open(sp, encoding="utf-8").read())
                    if plain_sent in st_:
                        script_edits[sp] = st_.replace(plain_sent, rep, 1)
                    else:
                        unfixed.append("captions_written_form")   # spoken and written forms differ: a person aligns script.md
                continue
        unfixed.append(a["rule"])
    if apply:
        for p in changed:
            open(p, "w", encoding="utf-8").write(texts[p])
        for p, t in script_edits.items():
            open(p, "w", encoding="utf-8").write(t)
        if changed and not queue_renarration(item):
            unfixed.append("narration_queue_missing")   # the shared narration queue is not on this branch yet
    return sorted(os.path.relpath(p, ROOT) for p in changed), unfixed


def valid_xml(t):
    try:
        xml.dom.minidom.parseString(t.encode("utf-8")); return True
    except Exception:
        return False


def queue_renarration(item):
    q = os.path.join(ROOT, ".github", "triggers", "narration_queue.txt")
    if not os.path.exists(q):
        return False
    lines = open(q, encoding="utf-8").read()
    if not re.search(rf"(?m)^{re.escape(item['folder'])}\b", lines):
        with open(q, "a", encoding="utf-8") as fh:
            fh.write(f"{item['folder']}        # post-publish auto-review fix {dt.date.today().isoformat()}: only the corrected part is re-recorded\n")
    return True


# ------------------------------------------------------------------ holds (website + LinkedIn) and YouTube privacy
HOLDS = os.path.join("status", "content_holds.json")
PRIVACY = os.path.join("academy", "auto-review", "privacy.json")


def restore_youtube(item, prior, live, log):
    """Put each held video back to the privacy it had before the takedown; never guess."""
    if not live:
        return
    import youtube_meta as ym
    for vid in item.get("youtube_ids", []):
        p = (prior or {}).get(vid, "unknown") if isinstance(prior, dict) else "unknown"
        if p not in ("public", "unlisted", "private"):
            log(item, "republish", f"YouTube {vid} left unlisted: its earlier privacy is unknown")
            continue
        try:
            ym.set_privacy(vid, p)
        except Exception as e:
            log(item, "republish", f"YouTube {vid} failed: {type(e).__name__}")


YT_NEXT = "YOUTUBE RUNNER: check this video now; only a real leak makes it private, then alert Flavio"


def set_hold(out, item, on, prior_privacy):
    """prior_privacy: {video id: privacy before the takedown} ('unknown' when it could not be read)."""
    p = os.path.join(out, HOLDS)
    h = load(p, {"_note": "Items taken offline by the post-publish auto-review (tools/post_publish_review.py). The website build "
                          "(scaitechs-website tools/apply_holds.py) shows a 'being updated' notice with noindex for every page "
                          "carrying these videos or listed pages; tools/linkedin.py does not post held LinkedIn items. Reason codes only.",
                 "holds": {}})
    if on:
        cur = h["holds"].get(item["key"], {})
        h["holds"][item["key"]] = {"since": cur.get("since") or now(), "base": item["base"], "youtube": item.get("youtube_ids", []),
                                   "prior_privacy": cur.get("prior_privacy") or prior_privacy or {},
                                   "pages": [item["_paths"]["article"]] if item["_paths"].get("article") else [],
                                   "linkedin": item.get("linkedin_ids", []), "reason": "auto-review",
                                   "youtube_unlisted": cur.get("youtube_unlisted", True) if cur else YT_AUTO_UNLIST}
    else:
        h["holds"].pop(item["key"], None)
    save(p, h)
    ids = sorted({v for x in h["holds"].values() if x.get("youtube_unlisted", True) for v in x.get("youtube", [])})
    save(os.path.join(out, PRIVACY), {"note": "Written by the post-publish auto-review: videos held offline (unlisted, never deleted). "
                                              "The review job sets privacy itself; this file is the record (youtube_privacy.yml applies it "
                                              "again if a person pushes it to main).", "privacy": "unlisted", "videos": ids})
    return h["holds"].get(item["key"], {})


# ------------------------------------------------------------------ main cycle
def review_once(item, surf, deny, ai, ai_due):
    legacy = item.get("legacy", False)
    det = []
    for k, t in surf.items():
        det += hc.check(t, k, deny, legacy)
    if not item.get("youtube_ids"):      # not on YouTube: the description on file is an old draft that nobody can read
        det = [f for f in det if not (f.get("surface") == "description" and f.get("rule") in LEGAL_RULES)]
    tdiff, tstats = transcript_check(item, surf)
    det += tdiff
    ai_info, agreed, _ = ai_review(ai, item, surf) if ai_due else ({"ran": False, "why": "content unchanged since last AI review"}, [], 0)
    return det, tstats, ai_info, agreed


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", default="trigger", choices=["trigger", "sweep"])
    ap.add_argument("--items", nargs="*", default=[])
    ap.add_argument("--folders", nargs="*", default=[])
    ap.add_argument("--live", action="store_true")
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--report-only", action="store_true", help="read the live items and record findings; change nothing that is published")
    ap.add_argument("--mock-ai")
    ap.add_argument("--no-ai", action="store_true")
    ap.add_argument("--force-ai", action="store_true")
    ap.add_argument("--deny")
    ap.add_argument("--out", default=ROOT)
    ap.add_argument("--max-ai-items", type=int, default=int(os.environ.get("REVIEW_MAX_AI_ITEMS", "12")))
    a = ap.parse_args()
    if a.report_only and a.apply:
        sys.exit("--report-only and --apply exclude each other")
    if a.live and not (a.apply or a.report_only):
        sys.exit("--live needs --apply (a live cycle must keep its records)")
    out = a.out
    deny = hc.load_deny(a.deny)
    ai = None if a.no_ai else Gemma(os.environ.get("GEMINI_API_KEY", ""), a.mock_ai)
    state_p, log_p, rows_p = (os.path.join(out, "status", n) for n in ("review_state.json", "review_log.jsonl", "review_sheet_rows.tsv"))
    state = load(state_p, {"_note": "Per-item status of the post-publish auto-review: reviewing / clean / fixed / offline-fixing / "
                                    "republished / needs-human. Written by tools/post_publish_review.py.", "items": {}})
    items = inventory(a.items, a.folders)
    live = None
    if a.live:
        import youtube_meta as ym
        try:
            live = {"yt": ym.get(sorted({v for i in items for v in i.get("youtube_ids", [])})), "web": True}
        except Exception as e:
            say(f"::warning::YouTube read failed ({type(e).__name__}); this cycle reviews the repository copies")
            live = {"yt": {}, "web": True}
    log_rows, sheet_rows, takedowns, ai_items, edits_done = [], [], 0, 0, 0
    summary = {"items": 0, "clean": 0, "fixed": 0, "offline": 0, "republished": 0, "needs_human": 0, "ai_calls": 0}
    if not deny:
        say("::notice::private deny list (secret REVIEW_DENY_TERMS) not set: confidentiality relies on the AI pass and the website gate")

    def log(item, step, result, **kw):
        row = {"at": now(), "item": item["key"], "version": item["version"], "step": step, "result": result}
        row.update(kw)
        log_rows.append(row)

    # least recently reviewed first, so that a run cut short by the time limit never leaves the same items out twice
    # (items whose AI review was tried longest ago come first, because only the first ones get an AI pass)
    seen = lambda i, k: str(state["items"].get(i["key"], {}).get(k) or "")
    items = sorted(items, key=lambda i: (seen(i, "ai_try_at"), seen(i, "reviewed_at") or seen(i, "updated_at")))
    ai_fails = 0
    for item in items:
        if time.time() - STARTED > RUN_MINUTES * 60:
            summary["left_for_next_run"] = len(items) - items.index(item)
            say(f"::notice::time limit: {summary['left_for_next_run']} items wait for the next run")
            break
        surf = gather(item, live)
        if not surf:
            continue
        summary["items"] += 1
        st = state["items"].setdefault(item["key"], {"attempts": 0})
        chash = sha(json.dumps(surf, sort_keys=True))
        stale = (not st.get("last_ai_at")) or (dt.datetime.now(dt.timezone.utc) - dt.datetime.fromisoformat(st["last_ai_at"].replace("Z", "+00:00"))).days >= AI_STALE_DAYS
        changed = st.get("content_hash") != chash
        ai_changed = st.get("ai_hash", st.get("content_hash")) != chash   # text not yet seen by the AI, also when an earlier run had no time for it
        if st.get("status") == "needs-human" and not changed and not a.report_only:
            log(item, "skip", "needs-human, unchanged"); continue
        ai_due = bool(ai) and (a.force_ai or ai_changed or stale or st.get("status") in ("offline-fixing",)) and ai_items < a.max_ai_items and ai_fails < 2 and time.time() - STARTED < AI_MINUTES * 60
        if ai_due:
            ai_items += 1
            st["ai_try_at"] = now()
        elif "ai_hash" not in st:
            st["ai_hash"] = st.get("content_hash", "")   # what the AI saw last, before this run changes content_hash
        st["status"] = "reviewing"
        st["reviewed_at"] = now()
        det, tstats, ai_info, agreed = review_once(item, surf, deny, ai, ai_due)
        if ai_info.get("ran"):
            st["last_ai_at"] = now(); st["ai_hash"] = chash; ai_fails = 0
        elif ai_due:
            ai_fails += 1; st.setdefault("ai_hash", "")
        acts, takedown, verify, priv = classify(item, det, agreed)
        counts = {}
        for x in acts:
            counts[f"{x['severity']}"] = counts.get(x["severity"], 0) + 1
        log(item, "review", "findings" if acts else "clean", counts=counts, ai=ai_info, transcript=tstats,
            rules=sorted({f"{x['severity']}:{x['rule']}:{x.get('surface')}" for x in acts}))
        if a.report_only:
            st.update(status="needs-human" if takedown else ("logged" if acts else "clean"), why="report only: HIGH finding, nothing changed" if takedown else "",
                      version=item["version"], content_hash=chash, updated_at=now(), verify=len(verify), counts=counts)
            summary["clean"] += 0 if acts else 1
            summary["needs_human"] += 1 if takedown else 0
            summary["private_risk"] = summary.get("private_risk", 0) + (1 if takedown and priv else 0)
            save(os.path.join(out, "reviews", f"postpub_{item['key'].replace('/', '_')}.json"),
                 {"schema": "scaitechs.postpub_review/1", "version": VERSION, "item": item["key"], "name": item["name"], "reviewed_at": now(),
                  "status": st["status"], "report_only": True, "transcript": tstats, "ai": ai_info,
                  "findings": [{k: v for k, v in x.items() if not k.startswith("_")} for x in acts]})
            continue
        # ---- takedown
        was_held = item["key"] in load(os.path.join(out, HOLDS), {"holds": {}})["holds"]
        taken_now = False
        if takedown and not was_held:
            if not priv and takedowns >= MAX_TAKEDOWNS:
                st.update(status="needs-human", why="circuit breaker: too many takedowns in one run; nothing taken down")
                log(item, "takedown", "deferred (circuit breaker)")
                sheet_rows.append([item["key"], "Auto-review found a HIGH issue", "Not taken offline: more than "
                                   f"{MAX_TAKEDOWNS} takedowns in one run (circuit breaker)", "Orchestrator to check the rule"])
                continue
            takedowns += 1
            taken_now = True
            prior = item.get("privacy_by_id") or {v: "unknown" for v in item.get("youtube_ids", [])}
            if a.apply:
                set_hold(out, item, True, prior)
            if a.live:
                import youtube_meta as ym
                if not YT_AUTO_UNLIST:
                    log(item, "takedown", "YouTube visibility not changed (needs a person or the YouTube runner)")
                for vid in item.get("youtube_ids", []) if YT_AUTO_UNLIST else []:
                    if prior.get(vid) != "public":
                        # already unlisted/private: leave it (unlisting a private video would make it MORE visible);
                        # unknown: not changed, flagged for a person
                        if prior.get(vid) == "unknown":
                            log(item, "takedown", f"YouTube {vid}: privacy could not be read, not changed")
                            st["why"] = "YouTube privacy unreadable during takedown"
                        continue
                    try:
                        ym.set_privacy(vid, "unlisted")
                    except Exception as e:
                        log(item, "takedown", f"YouTube {vid} failed: {type(e).__name__}")
            log(item, "takedown", "done" if a.apply else "would take offline", youtube=item.get("youtube_ids", []),
                website="hold" if a.apply else "would hold", linkedin=item.get("linkedin_ids", []))
            if not item.get("legacy"):
                sheet_rows.append([item["key"], "Auto-review: HIGH issue" + (" (privacy/confidentiality)" if priv else ""),
                                   "Website notice + noindex, LinkedIn paused. YouTube NOT changed", "Fixing the text automatically. " + YT_NEXT])
            summary["offline"] += 1
        # ---- fix (HIGH and MEDIUM; LOW stays logged)
        # uncertain AI fact findings are for a person to verify, never auto-edited
        fixable = [x for x in acts if x["severity"] in ("HIGH", "MEDIUM") and not x.get("needs_verify")]
        if item.get("legacy"):
            # Flavio's mandate covers NEW or UPDATED items only: legacy items are reviewed and logged, never edited.
            # A privacy/confidentiality HIGH has already taken them offline above; a person decides the fix.
            if taken_now or was_held:
                st.update(status="needs-human", why="legacy item taken offline for a privacy/confidentiality finding; "
                          "no automatic edits on legacy items")
                summary["needs_human"] += 1
                unl = load(os.path.join(out, HOLDS), {"holds": {}})["holds"].get(item["key"], {}).get("youtube_unlisted", YT_AUTO_UNLIST)
                sheet_rows.append([item["key"], "Auto-review: privacy/confidentiality finding on an older video",
                                   "Kept offline (no automatic edits on older videos)" if unl else
                                   "Website notice on. YouTube NOT changed (no automatic edits on older videos)",
                                   "Needs a decision: fix or keep unlisted" if unl else YT_NEXT])
            else:
                st.update(status="logged" if acts else "clean", why="legacy item: review and log only" if acts else "")
                summary["clean"] += 0 if acts else 1
                summary["logged"] = summary.get("logged", 0) + (1 if acts else 0)
            st.update(version=item["version"], content_hash=sha(json.dumps(surf, sort_keys=True)), updated_at=now(),
                      verify=len(verify), counts=counts, legacy=True)
            save(os.path.join(out, "reviews", f"postpub_{item['key'].replace('/', '_')}.json"),
                 {"schema": "scaitechs.postpub_review/1", "version": VERSION, "item": item["key"], "name": item["name"],
                  "reviewed_at": now(), "status": st["status"], "legacy": True, "transcript": tstats, "ai": ai_info,
                  "findings": [{k: v for k, v in x.items() if not k.startswith("_")} for x in acts]})
            continue
        if fixable and not (taken_now or was_held) and edits_done >= MAX_LIVE_EDITS:
            log(item, "fix", "deferred to the next cycle (edit limit per run)")
            st.update(status="needs-fix-next-cycle", why="edit limit per run reached", updated_at=now())
            continue
        st.setdefault("attempts", 0)
        fixed_all, unfixed_all, narr_parts, writes = [], [], [], {}
        if fixable:
            st["attempts"] += 1 if (taken_now or was_held) else 0
            for surface in ("title", "description", "linkedin"):
                if surface not in surf or not any(x.get("surface") == surface for x in fixable):
                    continue
                new, fixed, unfixed = fix_text_surface(ai, item, surface, surf[surface], fixable, deny)
                fixed_all += [f"{surface}:{r}" for r in fixed]; unfixed_all += [f"{surface}:{r}" for r in unfixed]
                if new != surf[surface]:
                    writes[surface] = new
            if "captions" in surf and any(x.get("surface") == "captions" and x["rule"] in ("db2_case",) for x in fixable):
                new, fixed = hc.fix_text(surf["captions"], "captions", [x for x in fixable if x.get("surface") == "captions" and x["source"] == "deterministic"])
                if new != surf["captions"]:
                    writes["captions"] = new; fixed_all += [f"captions:{r}" for r in fixed]
            narr_parts, nun = narration_fix(ai, item, fixable, deny, a.apply)
            unfixed_all += [f"narration:{r}" for r in nun]
            # surfaces we cannot change from here
            for x in fixable:
                if x.get("surface") == "article":
                    unfixed_all.append("article:" + x["rule"])
                if x.get("surface") in ("short", "reel"):
                    unfixed_all.append(f"{x['surface']}:{x['rule']}")
            # ---- write the fixes
            if writes or narr_parts:
                edits_done += 1
            if a.apply:
                apply_writes(item, surf, writes, a.live, log)
            log(item, "fix", "applied" if a.apply else "would apply", fixed=sorted(set(fixed_all)), unfixed=sorted(set(unfixed_all)),
                narration_parts=narr_parts)
            # ---- re-check the fixed text (deterministic + both AI passes on the changed package)
            surf2 = dict(surf, **writes)
            det2, _, ai2, agreed2 = review_once(item, surf2, deny, ai, bool(ai) and bool(writes))
            acts2, take2, _, _ = classify(item, [d for d in det2 if not (d["rule"] == "transcript_mismatch" and "captions" in writes)], agreed2)
            remaining_high = [x for x in acts2 if x["severity"] == "HIGH"]
            if not ai2.get("ran"):     # AI not re-run: its unfixed HIGH findings still stand
                done_rules = {f.split(":", 1)[1] for f in fixed_all}
                remaining_high += [x for x in acts if x["source"] == "ai_agreed" and x["severity"] == "HIGH" and x["rule"] not in done_rules]
            high_rules = {x["rule"] for x in fixable if x["severity"] == "HIGH"}
            pending_narr = bool(narr_parts) or (st.get("pending_narration") == item["name"])
            if narr_parts:
                st["pending_narration"] = item["name"]
            blocking_unfixed = [u for u in unfixed_all if u.split(":", 1)[1] in high_rules | ALWAYS_TAKEDOWN_RULES | LEGAL_RULES]
            if not remaining_high and not pending_narr and not blocking_unfixed:
                if taken_now or was_held:
                    if a.apply:
                        h = load(os.path.join(out, HOLDS), {"holds": {}})["holds"].get(item["key"], {})
                        set_hold(out, item, False, None)
                        if h.get("youtube_unlisted", True):
                            restore_youtube(item, h.get("prior_privacy"), a.live, log)
                    st.update(status="republished", attempts=0, why="")
                    log(item, "republish", "done" if a.apply else "would republish")
                    sheet_rows.append([item["key"], "Auto-review fix passed every check", "Website notice removed", "Done"])
                    summary["republished"] += 1
                else:
                    st.update(status="fixed" if writes else "clean", why="")
                    summary["fixed" if writes else "clean"] += 1
            else:
                why = ("narration part(s) corrected and queued for re-recording; a corrected video needs a new upload"
                       if pending_narr else "fix not confirmed: " + ", ".join(sorted(set(unfixed_all))[:6] or [x["rule"] for x in remaining_high][:6]))
                if (taken_now or was_held) and (st["attempts"] >= MAX_ATTEMPTS or pending_narr and st["attempts"] >= MAX_ATTEMPTS):
                    st.update(status="needs-human", why=why)
                    summary["needs_human"] += 1
                    sheet_rows.append([item["key"], "Auto-review could not fix with confidence after 2 attempts",
                                       "Kept offline", "Needs a decision: " + why[:120]])
                elif taken_now or was_held:
                    st.update(status="offline-fixing", why=why)
                else:
                    st.update(status="fixed" if writes else "needs-fix-next-cycle", why=why)
                    if writes:
                        summary["fixed"] += 1
        elif st.get("pending_narration") == item["name"] and was_held:
            # the text is clean now, but the video file still carries the old narration: it stays offline until the
            # corrected version (new name, re-recorded part) is uploaded; YouTube cannot replace a video's audio in place
            st.update(status="needs-human", why="corrected narration queued/recorded; the corrected video must be uploaded as a new version")
            log(item, "republish", "held: video still has the old narration")
            summary["needs_human"] += 1
        else:
            st.pop("pending_narration", None)
            st.update(status="clean", why="")
            summary["clean"] += 1
            if was_held:   # an earlier fix landed outside this job (e.g. by a person): lift the hold
                if a.apply:
                    h = load(os.path.join(out, HOLDS), {"holds": {}})["holds"].get(item["key"], {})
                    set_hold(out, item, False, None)
                    if h.get("youtube_unlisted", True):
                        restore_youtube(item, h.get("prior_privacy"), a.live, log)
                st["status"] = "republished"; summary["republished"] += 1
                log(item, "republish", "done" if a.apply else "would republish")
        st.update(version=item["version"], content_hash=sha(json.dumps(dict(surf, **(writes if fixable else {})), sort_keys=True)),
                  updated_at=now(), verify=len(verify), counts=counts)
        if verify:
            sheet_rows.append([item["key"], "Auto-review: both AI passes question a technical fact",
                               "No takedown (model may predate the release)", "Check against the vendor documentation"])
        save(os.path.join(out, "reviews", f"postpub_{item['key'].replace('/', '_')}.json"),
             {"schema": "scaitechs.postpub_review/1", "version": VERSION, "item": item["key"], "name": item["name"], "reviewed_at": now(),
              "status": st["status"], "transcript": tstats, "ai": ai_info,
              "findings": [{k: v for k, v in x.items() if not k.startswith("_")} for x in acts]})
    summary["ai_items_tried"] = ai_items; summary["ai_not_answered"] = ai_fails
    summary["ai_calls"] = ai.calls if ai else 0
    state["updated_at"] = now()
    state["last_run"] = {"mode": a.mode, "live": a.live, "apply": a.apply, "summary": summary,
                         "deny_list": bool(deny), "ai_errors": (ai.errors[-3:] if ai else [])}
    save(state_p, state)
    os.makedirs(os.path.dirname(log_p), exist_ok=True)
    with open(log_p, "a", encoding="utf-8") as fh:
        for r in log_rows:
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")
    if sheet_rows:
        # rows ONLY (no header), tab-separated in the tab's own column order: When | Chat | Flavio asked | What was done |
        # Result or next step. Paste straight under the last row of '4 Shared log', then empty this file.
        clean = lambda x: re.sub(r"[\t\r\n]+", " ", str(x)).strip()
        when = dt.datetime.now(dt.timezone.utc).strftime("%d %b %H:%M UTC")
        with open(rows_p, "a", encoding="utf-8") as fh:
            for k, did, res, nxt in sheet_rows:
                fh.write("\t".join(clean(c) for c in (when, "Auto-review (GitHub)", f"Auto-pilot review of {k}", f"{did}. {res}", nxt)) + "\n")
    say(json.dumps(summary))
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as fh:
            fh.write("## Post-publish auto-review\n\n" + "\n".join(f"- {k}: {v}" for k, v in summary.items()) + "\n")
    return 0


def apply_writes(item, surf, writes, live, log):
    paths = item["_paths"]
    if "description" in writes or "title" in writes:
        src = paths.get("description", "")
        if src and not src.startswith("youtube:") and "description" in writes:
            dst = bump_file(src, r"_Description_(v[\d.]+)\.txt$") if re.search(r"_Description_v[\d.]+\.txt$", src) \
                else os.path.join(ROOT, "publish", f"{item['name']}_YouTube_Description_v1.txt")
            open(dst, "w", encoding="utf-8").write(writes["description"])
        elif "description" in writes:   # first description file for this version (the publishing pack stays as it came from Drive)
            n = 1
            while os.path.exists(os.path.join(ROOT, "publish", f"{item['name']}_YouTube_Description_v{n}.txt")):
                n += 1
            open(os.path.join(ROOT, "publish", f"{item['name']}_YouTube_Description_v{n}.txt"), "w", encoding="utf-8").write(writes["description"])
        if live and item.get("youtube"):
            import youtube_meta as ym
            try:
                ym.update_text(item["youtube"], writes.get("title"), writes.get("description"))
            except Exception as e:
                log(item, "fix", f"YouTube text update failed: {type(e).__name__}")
    if "captions" in writes:
        src = paths["captions"]
        dst = os.path.join(ROOT, "publish", f"{item['name']}_captions_autoreview.srt")
        open(dst, "w", encoding="utf-8").write(writes["captions"])
        if live and item.get("youtube"):
            import youtube_meta as ym
            try:
                ym.replace_captions(item["youtube"], dst)
            except Exception as e:
                log(item, "fix", f"YouTube captions update failed: {type(e).__name__}")
    if "linkedin" in writes and item.get("linkedin_ids"):
        qp = os.path.join(ROOT, "data", "linkedin_queue.json")
        q = load(qp, [])
        for x in q:
            if x.get("id") in item["linkedin_ids"]:
                nt, _ = hc.fix_text(x.get("text", ""), "linkedin", hc.check(x.get("text", ""), "linkedin"))
                x["text"] = nt
        save(qp, q)


if __name__ == "__main__":
    sys.exit(main())
