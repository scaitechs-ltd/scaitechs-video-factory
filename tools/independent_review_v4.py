#!/usr/bin/env python3
"""Independent review of the v4 scripts and articles (22 Dec 2026). Reads episodes/*/v4 from SRC, writes OUT/<episode>.json.
Pass A: Gemini with Google Search (facts against live sources, and the writer's own open points).
Pass B: another model, no search (arithmetic, contradictions, confidentiality, claims, narration against article).
Never changes content. The log shows verdicts and counts only."""
import concurrent.futures as cf, datetime, glob, json, os, re, sys, threading, time
import requests

API = "https://generativelanguage.googleapis.com/v1beta"
KEY = os.environ["GEMINI_API_KEY"]; SRC, OUT = sys.argv[1], sys.argv[2]
ONLY = set(sys.argv[3:])
A_MODELS = ["gemini-flash-latest", "gemini-3.5-flash", "gemini-3.5-flash-lite"]
B_MODELS = ["gemma-4-31b-it", "gemma-3-27b-it", "gemini-flash-lite-latest", "gemini-3.5-flash-lite"]
dead, lock = set(), threading.Lock()

COMMON = """You are an independent reviewer. You did not write this. It is a narrated training video script and its article from
SCAITECHS LTD, a UK IT consultancy, about to be published. Today is {today}. Your training data may be older than recent
releases: never call a product, version or date wrong only because you do not know it.
House style, never report: database names in capitals; the AI presenter line; British spelling; [CHALLENGER] labels.
Severity: HIGH = factually wrong, dangerous advice, wrong arithmetic that changes the message, client or colleague named, legal
exposure. MEDIUM = misleading, outdated, overstated, or a specific number/date/licence claim with no support. LOW = cosmetic.
Never invent problems. Report only what you would stake your name on.
Answer with one JSON object only, no other text:
{{"verdict":"GREEN" or "NOT_GREEN","issues":[{{"severity":"HIGH|MEDIUM|LOW","where":"narration|article|both","quote":"exact words copied from the text, under 25 words","problem":"...","fix":"exact replacement wording","source":"URL or empty"}}],"checked":["claims you confirmed, short"]}}
GREEN only when there is no HIGH and no MEDIUM issue.
"""
A = COMMON + """Your job: FACT CHECK with Google Search. Check every version, date, support deadline, licence rule, price, limit, table or
column name, command, standard and vendor claim against official sources (IBM, MRI Software, Microsoft, Oracle, Red Hat, AWS, SFG20,
GOV.UK) first. Also settle each of the writer's open points listed below.
"""
B = COMMON + """Your job, without search: (1) redo every calculation and total; (2) contradictions inside the narration, inside the article and
between them; (3) SQL or steps that would not do what the text says; (4) any client, end client, agency or colleague named, or a
real engagement described as such; (5) guarantees, certifications, affiliation with a vendor; (6) worked examples not clearly
illustrative; (7) unverifiable statistics presented as fact.
"""


def ask(models, prompt, search):
    last = "no model answered"
    for m in models:
        for s in ([True, False] if search else [False]):
            if (m, s) in dead: continue
            for n in range(6):
                body = {"contents": [{"role": "user", "parts": [{"text": prompt}]}], "generationConfig": {"temperature": 0.1, "maxOutputTokens": 16000}}
                if s: body["tools"] = [{"google_search": {}}]
                try:
                    r = requests.post(f"{API}/models/{m}:generateContent", headers={"x-goog-api-key": KEY}, json=body, timeout=300)
                except requests.RequestException as e:
                    last = type(e).__name__; time.sleep(10); continue
                if r.status_code == 200:
                    c = (r.json().get("candidates") or [{}])[0]
                    t = "".join(p.get("text", "") for p in c.get("content", {}).get("parts", []) if not p.get("thought"))
                    g = c.get("groundingMetadata", {})
                    k = re.search(r"\{.*\}", t, re.S)
                    try:
                        d = json.loads(k.group(0), strict=False); assert d["verdict"] in ("GREEN", "NOT_GREEN") and isinstance(d["issues"], list)
                    except Exception:
                        last = "unreadable answer"; continue
                    d["model"], d["searches"] = m, len(g.get("webSearchQueries", []))
                    d["sources"] = [x["web"].get("title", "") for x in g.get("groundingChunks", []) if "web" in x][:20]
                    if any(i.get("severity") in ("HIGH", "MEDIUM") for i in d["issues"]): d["verdict"] = "NOT_GREEN"
                    return d
                last = f"HTTP {r.status_code}"
                if r.status_code in (400, 403, 404):
                    with lock: dead.add((m, s))
                    print(f"{m} search={s}: {last}, not used again", flush=True); break
                if r.status_code == 429 and re.search(r"PerDay", r.text):
                    with lock: dead.add((m, s))
                    print(f"{m} search={s}: daily limit reached", flush=True); break
                time.sleep(min(60, 12 * (n + 1)))
    return {"verdict": "NO_ANSWER", "issues": [], "error": last}


def one(d):
    e = d.split("/")[-2]; rd = lambda f: open(f"{d}/{f}", encoding="utf-8").read()
    today = datetime.date.today().isoformat(); nar, art, rev = rd("narration.md"), rd("article.md"), rd("review.md")
    op = re.search(r"(?ims)^#+[^\n]*(open point|unresolved|verify)[^\n]*\n(.*?)(?=^#|\Z)", rev)
    body = f"\n---- NARRATION ({e}) ----\n{nar}\n---- ARTICLE ({e}) ----\n{art}\n---- END ----\n"
    a = ask(A_MODELS, A.format(today=today) + "WRITER'S OPEN POINTS:\n" + (op.group(2) if op else "none") + body, True)
    b = ask(B_MODELS, B.format(today=today) + body, False)
    json.dump({"episode": e, "facts": a, "consistency": b}, open(f"{OUT}/{e}.json", "w"), indent=1, ensure_ascii=False)
    n = lambda x: "/".join(str(sum(i.get("severity") == s for i in x["issues"])) for s in ("HIGH", "MEDIUM", "LOW"))
    print(f"{e}: facts {a['verdict']} {n(a)} ({a.get('model', a.get('error'))}, {a.get('searches', 0)} searches); consistency {b['verdict']} {n(b)} ({b.get('model', b.get('error'))})", flush=True)


os.makedirs(OUT, exist_ok=True)
ds = [d for d in sorted(glob.glob(f"{SRC}/episodes/*/v4")) if not ONLY or d.split("/")[-2] in ONLY]
with cf.ThreadPoolExecutor(5) as ex: list(ex.map(one, ds))
print("done", len(ds))
