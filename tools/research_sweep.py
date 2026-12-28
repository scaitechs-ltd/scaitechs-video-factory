#!/usr/bin/env python3
"""Research sweep: keep every SCAITECHS Academy topic up to date with grounded web research (v1.0, 21 Dec 2026).

  python3 tools/research_sweep.py --out <research dir> [--n 11] [--topic ID ...] [--dry-run]
  python3 tools/research_sweep.py --out <research dir> --engine perplexity      # second engine, optional
  python3 tools/research_sweep.py --out <research dir> --index-only              # rebuild INDEX.md

What one run does
  1. Picks the topics most overdue in data/research_topics.json (never-swept first, then oldest sweep; priority 2
     before priority 1 when equally due). --n topics per run (default 11): 77 topics -> a full cycle in about 7 days.
  2. For each topic, one Gemini request with the Google Search grounding tool. The prompt carries the topic title,
     keywords, the date of the last sweep and an excerpt of OUR current script (already public in this repository),
     and asks for: what is new or changed (versions, features, end-of-support dates, regulations), practitioner
     pitfalls from forums and communities, the strongest competitor videos/articles and the gap they leave, concrete
     facts with source URL and date, and suggested additions or corrections to our script, each rated HIGH/MED/LOW.
  3. Writes research/<topic>/<YYYY-MM-DD>.md (one dossier per topic per sweep) and rebuilds research/INDEX.md with
     the "changes that matter" (HIGH/MED findings not seen in an earlier sweep) at the top.
  4. Writes research/.last_run.json (topics, new HIGH count, tokens, cost) for the workflow's ntfy line.

Model and cost (Gemini API paid tier; prices in PRICES below, checked 21 Dec 2026 on ai.google.dev/pricing)
  The "best available" model is the first in RESEARCH_MODELS that the account lists AND whose projected monthly cost
  (pessimistic per-call estimate x topics per run x 30) stays under 80 % of RESEARCH_MONTHLY_CAP_USD (default 10 USD,
  about GBP 7.50, well under the GBP 20 Gemini budget). With the defaults that is gemini-3.5-flash-lite (about 0.02 USD a
  topic in practice, Google Search grounding inside the 5,000 free searches a month), so roughly 3-6 USD a month.
  Raise the cap (repository variable) to let a Pro model in: gemini-2.5-pro needs about 26 USD a month at 11 a day.
  Hard stops: RESEARCH_RUN_TOKEN_CAP tokens per run (default 250000), maxOutputTokens per call, and the month-to-date
  meter in research/state.json (a run that would pass the monthly cap stops before calling).

Public repository: dossiers hold public-source research and our own suggestions only. Every line written goes
through scrub(): a line matching the deny list (secret REVIEW_DENY_TERMS, one term or regex per line, the same list
tools/house_checks.py uses; or --deny FILE) or carrying an e-mail address or phone number is withheld, and only the
count of withheld lines is printed (never the line or the term).

Second engine (optional, paid, Flavio decides): --engine perplexity runs Perplexity Sonar on the topics of the last
Gemini run and appends its findings to the same dossiers. It does nothing unless PERPLEXITY_API_KEY is set.

--dry-run: no network at all; a fixed fake answer per topic proves the plumbing (selection, dossier, scrubber,
state, index, manifest). Standard library only.
"""
import argparse, hashlib, json, os, re, sys, time, urllib.error, urllib.request
from datetime import datetime, timezone, timedelta

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
TOPICS = os.path.join(ROOT, "data", "research_topics.json")
API = "https://generativelanguage.googleapis.com/v1beta"

# USD per 1M tokens (input, output incl. thinking), search cost per grounded prompt or per search query, and the
# per-call token estimate used for the projection. ai.google.dev/pricing, read 21 Dec 2026.
PRICES = {
    "gemini-3.1-pro-preview": {"in": 2.00, "out": 12.00, "search_per_query": 0.014},
    "gemini-2.5-pro":         {"in": 1.25, "out": 10.00, "search_per_prompt": 0.0},   # 1,500 grounded prompts/day free
    "gemini-3.8-flash":       {"in": 0.75, "out": 3.75, "search_per_query": 0.014,
                               "from_2027": {"in": 1.50, "out": 7.50}},
    "gemini-3.6-flash":       {"in": 0.75, "out": 3.75, "search_per_query": 0.014,
                               "from_2027": {"in": 1.50, "out": 7.50}},
    # 28 Dec 2026: replaces gemini-2.5-flash, which Google no longer offers to this account (HTTP 404). The first 5,000
    # searches a month are free, shared by all Gemini 3 models; after "free_queries" of our own the meter charges them.
    "gemini-3.5-flash-lite":  {"in": 0.30, "out": 2.50, "search_per_query": 0.014, "free_queries": 4000},
    "gemini-2.5-flash":       {"in": 0.30, "out": 2.50, "search_per_prompt": 0.0},   # 1,500 grounded prompts/day free
    "gemini-2.5-flash-lite":  {"in": 0.10, "out": 0.40, "search_per_prompt": 0.0},
}
EST_CALL = {"in": 14000, "out": 6000, "queries": 5}      # deliberately pessimistic
DEFAULT_MODELS = "gemini-3.1-pro-preview,gemini-2.5-pro,gemini-3.8-flash,gemini-3.6-flash,gemini-3.5-flash-lite"
PPLX_PRICES = {"sonar": {"in": 1.0, "out": 1.0, "per_request": 0.005}, "sonar-pro": {"in": 3.0, "out": 15.0, "per_request": 0.006}}
IMPACTS = ("HIGH", "MED", "LOW")


# ------------------------------------------------------------------------------------------------ small helpers
def now():
    return datetime.now(timezone.utc)


def today():
    return os.environ.get("RESEARCH_DATE") or now().strftime("%Y-%m-%d")


def month():
    return today()[:7]


def load_json(p, default):
    try:
        return json.load(open(p, encoding="utf-8"))
    except (OSError, ValueError):
        return default


def save_json(p, data):
    os.makedirs(os.path.dirname(p) or ".", exist_ok=True)
    tmp = p + ".tmp"
    json.dump(data, open(tmp, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    os.replace(tmp, p)


def fhash(text):
    t = re.sub(r"[^a-z0-9]+", " ", str(text).lower()).strip()[:140]
    return hashlib.sha256(t.encode()).hexdigest()[:12]


def impact(v):
    v = str(v or "").upper()
    return "HIGH" if v.startswith("H") else "MED" if v.startswith("M") else "LOW"


def md(s):
    """One line of model text made safe for a Markdown table cell / bullet."""
    return re.sub(r"\s+", " ", str(s or "")).replace("|", "\\|").strip()


# ------------------------------------------------------------------------------------------------ scrubber
EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
PHONE = re.compile(r"(?<![\w/.=-])\+?\(?\d[\d ()-]{8,}\d(?![\w/.-])")


def has_phone(line):
    """A phone-number-like run: 10-13 digits, starting with + or 0 or with a bracketed area code; dates excluded."""
    for m in PHONE.finditer(re.sub(r"https?://\S+", "", line)):
        s = m.group(0).strip()
        if re.search(r"(?:19|20)\d{2}-\d{2}", s):
            continue
        if 10 <= len(re.sub(r"\D", "", s)) <= 13 and (s[0] in "+0(" or "(" in s):
            return True
    return False


def load_deny(path=None):
    try:
        from house_checks import load_deny as hc_load   # same rules as the review pipeline
        return hc_load(path)
    except Exception:
        raw = os.environ.get("REVIEW_DENY_TERMS", "") + ("\n" + open(path).read() if path and os.path.exists(path) else "")
        out = []
        for line in raw.splitlines():
            line = line.strip()
            if line and not line.startswith("#"):
                try:
                    out.append(re.compile(line, re.I))
                except re.error:
                    out.append(re.compile(re.escape(line), re.I))
        return out


class Scrubber:
    def __init__(self, deny):
        self.deny, self.withheld = deny, 0

    def line_ok(self, line):
        if any(rx.search(line) for rx in self.deny):
            return False
        if EMAIL.search(line) and "://" not in line.split("@")[0][-12:]:
            return False
        if has_phone(line):
            return False
        return True

    def __call__(self, text):
        out = []
        for line in text.split("\n"):
            if self.line_ok(line):
                out.append(line)
            else:
                self.withheld += 1
                out.append("> _(one line withheld by the confidentiality filter)_")
        return "\n".join(out)


# ------------------------------------------------------------------------------------------------ topics and state
def load_topics(path):
    return load_json(path, {}).get("topics", [])


def pick(topics, state, n, only=None):
    if only:
        want = set(only)
        return [t for t in topics if t["id"] in want]
    st = state.setdefault("topics", {})

    def due(t):
        last = st.get(t["id"], {}).get("last_sweep", "")
        return (last, -int(t.get("priority", 1)), t["id"])
    return sorted(topics, key=due)[:n]


def script_excerpt(topic, limit=11000):
    """Narration text of our current script(s): the 'Narration' column of the scene table, else plain text."""
    chunks = []
    for rel in topic.get("paths", []):
        p = os.path.join(ROOT, rel)
        if not os.path.exists(p):
            continue
        text = open(p, encoding="utf-8").read()
        rows = [r for r in text.splitlines() if r.startswith("|") and not re.match(r"^\|\s*[-#]", r)]
        narr = []
        for r in rows:
            cells = [c.strip() for c in r.strip("|").split("|")]
            if len(cells) >= 6:
                narr.append(f"[{cells[1]}] {cells[5]}")
        body = "\n".join(narr) if len(narr) >= 3 else re.sub(r"<[^>]+>", " ", text)
        chunks.append(f"--- {rel} ---\n{body}")
    s = "\n\n".join(chunks)
    return (s[:limit] + "\n[...excerpt truncated...]") if len(s) > limit else s


# ------------------------------------------------------------------------------------------------ prompt
SCHEMA_HINT = """Return ONE JSON object in a ```json fenced block, nothing else, with these keys:
{
 "summary": "3-5 sentences: what a practitioner must know today that our script does not say, or 'No material change.'",
 "whats_new": [{"item": "...", "date": "YYYY-MM-DD or YYYY-MM", "source_url": "https://...", "impact": "HIGH|MED|LOW"}],
 "pitfalls": [{"item": "practitioner pitfall or recurring forum problem", "source_url": "https://...", "impact": "HIGH|MED|LOW"}],
 "competitors": [{"title": "...", "url": "https://...", "kind": "video|article|doc|course|forum", "date": "...", "gap": "what it covers that we do not, or what we do better"}],
 "facts": [{"fact": "concrete, checkable statement (version, date, limit, price, clause)", "source_url": "https://...", "source_date": "..."}],
 "script_gaps": [{"issue": "outdated / wrong / missing point in OUR script", "suggestion": "exact addition or correction", "impact": "HIGH|MED|LOW"}]
}
Impact: HIGH = our script is now wrong or misses something a viewer would act on (new version, end of support,
regulation, security issue, price/licensing change). MED = worth adding at the next revision. LOW = nice to have.
At most 6 items per list. Every item must come from a source you actually found in this search; give its URL and
date. Never invent URLs. Public sources only (vendor docs, release notes, IBM/MRI community, Reddit, Stack Overflow,
LinkedIn articles, YouTube, Redbooks, GOV.UK, HSE, standards bodies). Do not name any company as a customer or
client of anyone, and do not include personal data."""


def build_prompt(topic, last_sweep, excerpt):
    since = f"since {last_sweep}" if last_sweep else "in the last 12 months"
    return f"""You are the research desk of an independent UK consultancy that publishes practitioner videos and
articles on IBM Maximo / Maximo Application Suite, MRI Evolution CAFM, data migration and UK building-safety data.
Today is {today()}. Research the topic below with Google Search and report what has changed {since}.

TOPIC: {topic['title']}
SERIES: {topic.get('series_name', topic.get('series', ''))}
KEYWORDS: {', '.join(topic.get('keywords', []))}

Look for: (1) new or changed versions, fix packs, features, deprecations, end-of-support dates, licensing,
regulations or guidance; (2) practitioner pitfalls and recurring questions in forums and communities;
(3) the strongest competing videos and articles on this exact topic and the gap they leave; (4) concrete facts with
source URL and publication date; (5) additions or corrections for OUR current script, compared line by line with the
excerpt below.

{SCHEMA_HINT}

OUR CURRENT SCRIPT (narration excerpt, public):
{excerpt}
"""


# ------------------------------------------------------------------------------------------------ Gemini
def http_json(url, body=None, headers=None, timeout=300):
    req = urllib.request.Request(url, data=json.dumps(body).encode() if body is not None else None,
                                 method="POST" if body is not None else "GET", headers=headers or {})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read())


def price(model):
    p = dict(PRICES.get(model) or PRICES.get(re.sub(r"-(\d{3,}|latest|preview-[\w-]+)$", "", model), {}) or
             {"in": 2.0, "out": 12.0, "search_per_query": 0.014})        # unknown model: priced like the dearest
    if today() >= "2027-01-01" and "from_2027" in p:
        p.update(p["from_2027"])
    return p


def est_call_usd(model, used=0):
    p = price(model)
    q = EST_CALL["queries"] if used >= p.get("free_queries", 0) else 0
    return (EST_CALL["in"] * p["in"] + EST_CALL["out"] * p["out"]) / 1e6 + \
        q * p.get("search_per_query", 0) + p.get("search_per_prompt", 0)


def call_usd(model, usage, queries, used=0):
    p = price(model)
    queries = max(0, queries - max(0, p.get("free_queries", 0) - used))
    tin = usage.get("promptTokenCount", 0) + usage.get("toolUsePromptTokenCount", 0)
    tout = usage.get("candidatesTokenCount", 0) + usage.get("thoughtsTokenCount", 0)
    return (tin * p["in"] + tout * p["out"]) / 1e6 + queries * p.get("search_per_query", 0) + p.get("search_per_prompt", 0)


def list_models(key):
    names, url = set(), f"{API}/models?pageSize=200"
    while url:
        data = http_json(url, headers={"x-goog-api-key": key}, timeout=60)
        for m in data.get("models", []):
            if "generateContent" in m.get("supportedGenerationMethods", []):
                names.add(m["name"].split("/", 1)[1])
        tok = data.get("nextPageToken")
        url = f"{API}/models?pageSize=200&pageToken={tok}" if tok else None
    return names


def choose_model(key, n, cap, dry):
    forced = os.environ.get("RESEARCH_MODEL", "").strip()
    if forced:
        return forced, f"forced by RESEARCH_MODEL (projected {est_call_usd(forced) * n * 30:.2f} USD/month)"
    prefs = [m.strip() for m in os.environ.get("RESEARCH_MODELS", DEFAULT_MODELS).split(",") if m.strip()]
    avail = set(prefs) if dry else list_models(key)
    notes = []
    for m in prefs:
        proj = est_call_usd(m) * n * 30
        if m not in avail:
            notes.append(f"{m}: not on this account")
            continue
        if proj > cap * 0.8:
            notes.append(f"{m}: projected {proj:.2f} USD/month > 80% of cap {cap:.2f}")
            continue
        return m, f"projected {proj:.2f} USD/month at {n} topics/day; skipped: " + ("; ".join(notes) or "none")
    raise SystemExit("No Gemini model fits the monthly cap: " + "; ".join(notes))


def gemini(model, key, prompt, max_out):
    body = {"contents": [{"role": "user", "parts": [{"text": prompt}]}],
            "tools": [{"google_search": {}}],
            "generationConfig": {"temperature": 0.3, "maxOutputTokens": max_out}}
    if model.startswith("gemini-3"):
        body["generationConfig"]["thinkingConfig"] = {"thinkingLevel": "low"}
    elif model.startswith("gemini-2.5"):
        body["generationConfig"]["thinkingConfig"] = {"thinkingBudget": 1024 if "pro" in model else 512}
    url = f"{API}/models/{model}:generateContent"
    hdr = {"x-goog-api-key": key, "Content-Type": "application/json"}
    for attempt in range(4):
        try:
            return http_json(url, body, hdr, timeout=300)
        except urllib.error.HTTPError as e:
            msg = " ".join(e.read().decode(errors="replace").split())[:900]
            if e.code == 400 and "thinking" in msg.lower() and "thinkingConfig" in body["generationConfig"]:
                body["generationConfig"].pop("thinkingConfig"); continue
            if e.code in (429, 500, 502, 503, 504) and attempt < 3:
                print(f"    HTTP {e.code}, retry in {30 * (attempt + 1)}s", flush=True)
                time.sleep(30 * (attempt + 1)); continue
            raise RuntimeError(f"Gemini HTTP {e.code}: {msg}")
        except urllib.error.URLError as e:
            if attempt < 3:
                time.sleep(15); continue
            raise RuntimeError(f"Gemini network error: {e}")
    raise RuntimeError("Gemini: retries exhausted")


def parse_answer(resp):
    cand = (resp.get("candidates") or [{}])[0]
    text = "".join(p.get("text", "") for p in cand.get("content", {}).get("parts", []) if not p.get("thought"))
    gm = cand.get("groundingMetadata", {}) or {}
    sources = []
    for ch in gm.get("groundingChunks", []) or []:
        w = ch.get("web") or {}
        if w.get("uri"):
            sources.append({"title": w.get("title", ""), "uri": w["uri"]})
    queries = gm.get("webSearchQueries", []) or []
    data = None
    m = re.search(r"```(?:json)?\s*(\{.*\})\s*```", text, flags=re.S) or re.search(r"(\{.*\})", text, flags=re.S)
    if m:
        try:
            data = json.loads(m.group(1))
        except ValueError:
            data = None
    return data, text, sources, queries, resp.get("usageMetadata", {}) or {}, cand.get("finishReason", "")


def fake_response(topic):
    """Dry run: a fixed, obviously fake grounded answer (no network)."""
    d = {
        "summary": f"DRY RUN for '{topic['title']}'. No real research was done; this proves the plumbing.",
        "whats_new": [{"item": f"[fake] New fix pack relevant to {topic['id']}", "date": today()[:7],
                       "source_url": "https://example.com/release-notes", "impact": "HIGH"},
                      {"item": "[fake] Minor UI change", "date": today()[:7], "source_url": "https://example.com/ui", "impact": "LOW"}],
        "pitfalls": [{"item": "[fake] Practitioners report a recurring import error", "source_url": "https://example.com/forum/1", "impact": "MED"}],
        "competitors": [{"title": "[fake] Competitor video", "url": "https://example.com/video", "kind": "video",
                         "date": "2026-11", "gap": "covers setup only, no reconciliation"}],
        "facts": [{"fact": "[fake] Version X.Y released", "source_url": "https://example.com/x", "source_date": "2026-12-01"},
                  {"fact": "[fake] Contact sales at someone@example.com", "source_url": "https://example.com/c", "source_date": "2026-12-01"}],
        "script_gaps": [{"issue": "[fake] Script names the previous fix pack", "suggestion": "[fake] Name the new one", "impact": "HIGH"}],
    }
    if os.environ.get("RESEARCH_DRYRUN_DENY_PROBE"):
        d["pitfalls"].append({"item": f"[fake] mentions {os.environ['RESEARCH_DRYRUN_DENY_PROBE']}", "source_url": "https://example.com/p", "impact": "LOW"})
    return {"candidates": [{"content": {"parts": [{"text": "```json\n" + json.dumps(d) + "\n```"}]},
                            "finishReason": "STOP",
                            "groundingMetadata": {"webSearchQueries": [topic["title"]],
                                                  "groundingChunks": [{"web": {"uri": "https://example.com/src", "title": "example.com"}}]}}],
            "usageMetadata": {"promptTokenCount": 3000, "candidatesTokenCount": 900, "thoughtsTokenCount": 300}}


# ------------------------------------------------------------------------------------------------ Perplexity (optional)
def perplexity(prompt, key, model):
    body = {"model": model, "temperature": 0.2, "max_tokens": 2500,
            "messages": [{"role": "system", "content": "You are a careful technical research assistant. Cite sources."},
                         {"role": "user", "content": prompt}]}
    hdr = {"Authorization": f"Bearer {key}", "Content-Type": "application/json"}
    for attempt in range(3):
        try:
            return http_json("https://api.perplexity.ai/chat/completions", body, hdr, timeout=300)
        except urllib.error.HTTPError as e:
            msg = " ".join(e.read().decode(errors="replace").split())[:900]
            if e.code in (429, 500, 502, 503) and attempt < 2:
                time.sleep(30); continue
            raise RuntimeError(f"Perplexity HTTP {e.code}: {msg}")


# ------------------------------------------------------------------------------------------------ dossier
SECTIONS = [("whats_new", "What is new or changed", ("item", "date")),
            ("pitfalls", "Practitioner pitfalls (forums, communities)", ("item",)),
            ("script_gaps", "Suggested additions and corrections to our script", ("issue", "suggestion"))]


def findings(data):
    """Flat list of rated findings: (impact, kind, text, url)."""
    out = []
    for key, _, fields in SECTIONS:
        for it in (data or {}).get(key, []) or []:
            if not isinstance(it, dict):
                continue
            text = " - ".join(md(it.get(f)) for f in fields if it.get(f))
            out.append((impact(it.get("impact")), key, text, it.get("source_url") or it.get("url") or ""))
    return out


def render(topic, data, raw, sources, queries, meta, seen, engine_label):
    L = []
    new_items = []
    if engine_label == "gemini":
        L += [f"# {topic['title']}", "",
              f"Research dossier, {meta['date']}. Series: {topic.get('series_name', '')}. Topic id `{topic['id']}`.", "",
              f"Engine: {meta['model']} with Google Search grounding. Previous sweep: {meta.get('previous') or 'none'}. "
              f"Tokens: {meta['tokens']}. Estimated cost: {meta['usd']:.4f} USD.", "",
              "Our scripts compared: " + ", ".join(f"`{p}`" for p in topic.get("paths", [])), ""]
    else:
        L += ["", "---", "", f"## Second engine: {meta['model']}", "",
              f"Tokens: {meta['tokens']}. Estimated cost: {meta['usd']:.4f} USD.", ""]
    h = "##" if engine_label == "gemini" else "###"
    if data is None:
        L += [f"{h} Unstructured answer", "", "The engine did not return the JSON asked for; its text follows.", "", raw.strip()[:6000], ""]
    else:
        L += [f"{h} Summary", "", md(data.get("summary")) or "_none_", ""]
        rows = []
        for imp, kind, text, url in findings(data):
            is_new = fhash(text) not in seen
            if is_new:
                new_items.append({"impact": imp, "kind": kind, "text": text, "url": url, "hash": fhash(text)})
            if imp != "LOW":
                rows.append((IMPACTS.index(imp), imp, "NEW" if is_new else "seen", text, url))
        L += [f"{h} Changes that matter", ""]
        if rows:
            L += ["| Impact | Status | Finding | Source |", "|---|---|---|---|"]
            for _, imp, st, text, url in sorted(rows, key=lambda r: (r[0], r[2] != "NEW")):
                L.append(f"| {imp} | {st} | {text} | {url} |")
        else:
            L.append("No HIGH or MED findings.")
        L.append("")
        for key, label, fields in SECTIONS:
            items = data.get(key) or []
            L += [f"{h} {label}", ""]
            for it in items:
                if isinstance(it, dict):
                    txt = " - ".join(md(it.get(f)) for f in fields if it.get(f))
                    src = it.get("source_url") or ""
                    L.append(f"- **{impact(it.get('impact'))}** {txt}" + (f" ([source]({src}))" if src else ""))
            if not items:
                L.append("_none found_")
            L.append("")
        L += [f"{h} Competing videos and articles", ""]
        for c in data.get("competitors") or []:
            if isinstance(c, dict):
                L.append(f"- [{md(c.get('title')) or 'untitled'}]({c.get('url', '')}) ({md(c.get('kind'))}, {md(c.get('date'))}): "
                         f"{md(c.get('gap'))}")
        if not data.get("competitors"):
            L.append("_none found_")
        L += ["", f"{h} Facts with sources", ""]
        for f in data.get("facts") or []:
            if isinstance(f, dict):
                L.append(f"- {md(f.get('fact'))} ({md(f.get('source_date'))}, {f.get('source_url', '')})")
        if not data.get("facts"):
            L.append("_none found_")
        L.append("")
    if sources:
        L += [f"{h} Search grounding sources", ""] + [f"- [{md(s['title']) or s['uri']}]({s['uri']})" for s in sources[:20]] + [""]
    if queries:
        L += [f"{h} Searches the engine ran", ""] + [f"- {md(q)}" for q in queries[:12]] + [""]
    if engine_label == "gemini":
        L += ["---", "",
              "_Public-source research and our own suggestions only, written by an AI research engine. Verify every "
              "fact against its source before it goes into a script; nothing here is published as-is._", ""]
    return "\n".join(L), new_items


# ------------------------------------------------------------------------------------------------ index
def build_index(out, topics, state, scrub):
    st = state.get("topics", {})
    cutoff = (datetime.strptime(today(), "%Y-%m-%d") - timedelta(days=7)).strftime("%Y-%m-%d")
    recent = []
    for t in topics:
        for f in st.get(t["id"], {}).get("new_findings", []):
            if f.get("date", "") >= cutoff and f["impact"] in ("HIGH", "MED"):
                recent.append((IMPACTS.index(f["impact"]), f["date"], t, f))
    recent.sort(key=lambda r: r[1], reverse=True)      # newest first ...
    recent.sort(key=lambda r: r[0])                    # ... within HIGH, then MED
    more = max(0, len(recent) - 60)
    recent = recent[:60]
    swept = sum(1 for t in topics if st.get(t["id"], {}).get("last_sweep"))
    cost = state.get("cost", {}).get(month(), {})
    L = ["# Research index", "",
         f"Updated {today()}. {swept} of {len(topics)} topics swept at least once. "
         f"This month: {cost.get('calls', 0)} engine calls, about {cost.get('usd', 0):.2f} USD.", "",
         "Public-source research and our own suggestions only. HIGH = our script is now wrong or misses something a "
         "viewer would act on; MED = add at the next revision; LOW = nice to have (counted, not listed).", "",
         "## Changes that matter (new in the last 7 days)", ""]
    if recent:
        L += ["| Impact | Date | Topic | Finding | Source |", "|---|---|---|---|---|"]
        for _, d, t, f in recent:
            L.append(f"| {f['impact']} | {d} | [{md(t['title'])}]({t['id']}/{d}.md) | {f['text']} | {f.get('url', '')} |")
        if more:
            L.append(f"\n{more} more HIGH/MED finding(s) in the dossiers below.")
    else:
        L.append("Nothing new rated HIGH or MED.")
    L += ["", "## All topics", "", "| Series | Topic | Last sweep | Top impact | New HIGH / MED / LOW | Dossier |",
          "|---|---|---|---|---|---|"]
    for t in sorted(topics, key=lambda t: (t["series"], t["id"])):
        s = st.get(t["id"], {})
        last = s.get("last_sweep", "")
        c = s.get("last_counts", {})
        L.append(f"| {t['series']} | {md(t['title'])} | {last or 'not yet'} | {s.get('last_top', '-')} | "
                 f"{c.get('HIGH', 0)} / {c.get('MED', 0)} / {c.get('LOW', 0)} | "
                 + (f"[{last}]({t['id']}/{last}.md)" if last else "-") + " |")
    L.append("")
    open(os.path.join(out, "INDEX.md"), "w", encoding="utf-8").write(scrub("\n".join(L)))


# ------------------------------------------------------------------------------------------------ main
def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--out", default=os.path.join(ROOT, "research"), help="research folder (on the research-data branch)")
    ap.add_argument("--topics", default=TOPICS)
    ap.add_argument("--n", type=int, default=int(os.environ.get("RESEARCH_TOPICS_PER_RUN", "11")))
    ap.add_argument("--topic", action="append", help="sweep this topic id (repeatable); ignores rotation")
    ap.add_argument("--engine", choices=["gemini", "perplexity"], default="gemini")
    ap.add_argument("--dry-run", action="store_true", help="no network; fake answers")
    ap.add_argument("--deny", help="extra deny-list file (one term or regex per line)")
    ap.add_argument("--index-only", action="store_true")
    a = ap.parse_args()

    out = os.path.abspath(a.out)
    os.makedirs(out, exist_ok=True)
    topics = load_topics(a.topics)
    if not topics:
        raise SystemExit(f"no topics in {a.topics}")
    state_p = os.path.join(out, "state.json")
    state = load_json(state_p, {"topics": {}, "cost": {}})
    deny = load_deny(a.deny)
    scrub = Scrubber(deny)
    if not deny:
        print("NOTE: no deny list (secret REVIEW_DENY_TERMS not set): only e-mail/phone filtering applies.", flush=True)
    if a.index_only:
        build_index(out, topics, state, scrub)
        print("INDEX.md rebuilt"); return

    cap_env = "PERPLEXITY_MONTHLY_CAP_USD" if a.engine == "perplexity" else "RESEARCH_MONTHLY_CAP_USD"
    cap = float(os.environ.get(cap_env, "5" if a.engine == "perplexity" else "10"))
    run_cap = int(os.environ.get("RESEARCH_RUN_TOKEN_CAP", "250000"))
    max_out = int(os.environ.get("RESEARCH_MAX_OUTPUT_TOKENS", "6000"))
    mcost = state.setdefault("cost", {}).setdefault(month(), {"usd": 0.0, "calls": 0, "tokens": 0, "by_engine": {}})
    eng_cost = mcost.setdefault("by_engine", {}).setdefault(a.engine, 0.0)

    if a.engine == "perplexity":
        key = os.environ.get("PERPLEXITY_API_KEY", "")
        if not key and not a.dry_run:
            print("Perplexity skipped: PERPLEXITY_API_KEY not set."); return
        last = load_json(os.path.join(out, ".last_run.json"), {})
        chosen = [t for t in topics if t["id"] in set(a.topic or last.get("topics", []))]
        model = os.environ.get("PERPLEXITY_MODEL", "sonar")
        per_call = (EST_CALL["in"] * PPLX_PRICES.get(model, PPLX_PRICES["sonar-pro"])["in"] +
                    3000 * PPLX_PRICES.get(model, PPLX_PRICES["sonar-pro"])["out"]) / 1e6 + \
            PPLX_PRICES.get(model, PPLX_PRICES["sonar-pro"])["per_request"]
        why = f"{model}, about {per_call:.3f} USD a topic"
    else:
        key = os.environ.get("GEMINI_API_KEY", "")
        if not key and not a.dry_run:
            raise SystemExit("GEMINI_API_KEY not set (use --dry-run to test without it)")
        chosen = pick(topics, state, a.n, a.topic)
        model, why = choose_model(key, max(a.n, len(chosen)), cap, a.dry_run)
        per_call = est_call_usd(model, mcost.get("queries", 0))
    print(f"{a.engine}: {model} ({why}); month to date {mcost['usd']:.2f} USD of cap {cap:.2f} for {a.engine} "
          f"({eng_cost:.2f} spent); {len(chosen)} topics", flush=True)

    run = {"date": today(), "engine": a.engine, "model": model, "dry_run": a.dry_run, "topics": [], "new_high": 0,
           "new_med": 0, "tokens": 0, "usd": 0.0, "errors": [], "high_titles": []}
    for t in chosen:
        if run["tokens"] >= run_cap:
            print(f"  run token cap {run_cap} reached; {t['id']} left for the next run", flush=True); break
        if mcost["by_engine"].get(a.engine, 0.0) + per_call > cap:
            print(f"  monthly cap {cap:.2f} USD would be passed; stopping", flush=True); break
        ts = state["topics"].setdefault(t["id"], {})
        seen = set(ts.get("seen", []))
        prompt = build_prompt(t, ts.get("last_sweep"), script_excerpt(t))
        print(f"  {t['id']}: {t['title'][:70]}", flush=True)
        try:
            if a.engine == "gemini":
                resp = fake_response(t) if a.dry_run else gemini(model, key, prompt, max_out)
                data, raw, sources, queries, usage, finish = parse_answer(resp)
                tokens = sum(usage.get(k, 0) for k in ("promptTokenCount", "candidatesTokenCount", "thoughtsTokenCount", "toolUsePromptTokenCount"))
                usd = call_usd(model, usage, len(queries), mcost.get("queries", 0))
                mcost["queries"] = mcost.get("queries", 0) + len(queries)
            else:
                resp = fake_response(t) if a.dry_run else perplexity(prompt, key, model)
                if a.dry_run:
                    data, raw, sources, queries, _, finish = parse_answer(resp)
                    usage = {"prompt_tokens": 3000, "completion_tokens": 900}
                else:
                    raw = resp["choices"][0]["message"]["content"]
                    finish = resp["choices"][0].get("finish_reason", "")
                    m = re.search(r"```(?:json)?\s*(\{.*\})\s*```", raw, re.S) or re.search(r"(\{.*\})", raw, re.S)
                    try:
                        data = json.loads(m.group(1)) if m else None
                    except ValueError:
                        data = None
                    sources = [{"title": s.get("title", "") if isinstance(s, dict) else "", "uri": s.get("url", "") if isinstance(s, dict) else s}
                               for s in (resp.get("search_results") or resp.get("citations") or [])]
                    queries = []
                    usage = resp.get("usage", {})
                pp = PPLX_PRICES.get(model, PPLX_PRICES["sonar-pro"])
                tokens = usage.get("prompt_tokens", 0) + usage.get("completion_tokens", 0)
                usd = (usage.get("prompt_tokens", 0) * pp["in"] + usage.get("completion_tokens", 0) * pp["out"]) / 1e6 + pp["per_request"]
        except Exception as e:                                 # one topic failing never stops the run
            print(f"    failed: {str(e)[:900]}", flush=True)
            run["errors"].append(t["id"]); continue
        if a.dry_run:
            usd = 0.0
        meta = {"date": today(), "model": model, "previous": ts.get("last_sweep"), "tokens": tokens, "usd": usd}
        text, new_items = render(t, data, raw, sources, queries, meta, seen, a.engine)
        text = scrub(text)
        d = os.path.join(out, t["id"])
        os.makedirs(d, exist_ok=True)
        path = os.path.join(d, f"{today()}.md")
        if a.engine == "gemini":
            open(path, "w", encoding="utf-8").write(text)
        else:
            if not os.path.exists(path):
                open(path, "w", encoding="utf-8").write(f"# {t['title']}\n\nResearch dossier, {today()} (second engine only).\n")
            open(path, "a", encoding="utf-8").write(text)
        # state: findings stay "seen" for good, so a repeat is never flagged as new again
        new_items = [f for f in new_items if scrub.line_ok(f["text"])]
        ts["seen"] = sorted(seen | {f["hash"] for f in new_items})[-600:]
        counts = {k: sum(1 for f in new_items if f["impact"] == k) for k in IMPACTS}
        if a.engine == "gemini":
            ts["last_sweep"], ts["last_model"], ts["last_counts"] = today(), model, counts
            ts["last_finish"] = finish
        else:
            for k in IMPACTS:
                ts.setdefault("last_counts", {})[k] = ts.get("last_counts", {}).get(k, 0) + counts[k]
        allf = findings(data)
        ts["last_top"] = min((f[0] for f in allf), key=IMPACTS.index, default="-") if a.engine == "gemini" else ts.get("last_top", "-")
        keep = [f for f in ts.get("new_findings", []) if f.get("date", "") >= (now() - timedelta(days=60)).strftime("%Y-%m-%d")]
        ts["new_findings"] = keep + [{"date": today(), "engine": a.engine, **{k: f[k] for k in ("impact", "text", "url")}}
                                     for f in new_items if f["impact"] in ("HIGH", "MED")]
        run["topics"].append(t["id"]) if a.engine == "gemini" else None
        run["new_high"] += counts["HIGH"]; run["new_med"] += counts["MED"]
        if counts["HIGH"]:
            run["high_titles"].append(t["title"])
        run["tokens"] += tokens; run["usd"] += usd
        mcost["usd"] += usd; mcost["calls"] += 1; mcost["tokens"] += tokens
        mcost["by_engine"][a.engine] = mcost["by_engine"].get(a.engine, 0.0) + usd
        print(f"    {tokens} tokens, {usd:.4f} USD, new HIGH {counts['HIGH']} MED {counts['MED']} LOW {counts['LOW']}"
              + ("" if data is not None else " (unstructured answer)"), flush=True)
        save_json(state_p, state)
    save_json(state_p, state)
    build_index(out, topics, state, scrub)
    if a.engine == "gemini":
        save_json(os.path.join(out, ".last_run.json"), run)
    else:
        save_json(os.path.join(out, ".last_run_perplexity.json"), run)
    print(f"done: {len(run['topics']) if a.engine == 'gemini' else len(chosen)} topics, {run['tokens']} tokens, "
          f"about {run['usd']:.3f} USD this run, {mcost['usd']:.2f} USD this month; new HIGH {run['new_high']}, "
          f"MED {run['new_med']}; {len(run['errors'])} failed; {scrub.withheld} line(s) withheld by the filter", flush=True)
    gh = os.environ.get("GITHUB_OUTPUT")
    if gh:
        with open(gh, "a") as f:
            f.write(f"new_high={run['new_high']}\nnew_med={run['new_med']}\ntopics={len(run['topics'])}\n"
                    f"usd={run['usd']:.3f}\nmonth_usd={mcost['usd']:.2f}\nerrors={len(run['errors'])}\n")


if __name__ == "__main__":
    main()
