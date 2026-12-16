#!/usr/bin/env python3
"""Second, independent AI reviewer for NEW SCAITECHS content (v1.0, 12 Dec 2026).

Adds a second opinion next to the Gemini gate, never instead of it:
  - engine 1: Gemma (Google's open-weights model family, a different model from Gemini) on the Gemini API,
    with the GEMINI_API_KEY already held as a repository secret: no new account, no new key, free tier;
  - fallback: gemini-flash-lite-latest with the same prompt (marked as fallback in the result).
Its focus differs from the Gemini reviewer on purpose: fact-checking, internal consistency, plain English
and AI traces, plus SEO/metadata. It runs together with tools/content_lint.js (deterministic, no AI).

usage: python3 tools/second_review.py <file> [<file> ...] --kind video_script|article|youtube_description|linkedin
       [--name <content name>] [--out reviews]
Writes reviews/second_<name>.json and .md. The log shows verdicts and counts only, never the draft text.
Gates: PASS, PASS_LINT_ONLY, FIX (MEDIUM findings), VERIFY (AI says a fact is wrong: Claude checks the source),
BLOCK (any lint HIGH, or AI HIGH on confidentiality or claims).
Exit code 0 even when NOT_GREEN (the verdict is data); 1 only when no engine answered.
Provided as internal tooling without warranty. SCAITECHS LTD.
"""
import argparse, datetime, json, os, re, subprocess, sys, time
import requests

API = "https://generativelanguage.googleapis.com/v1beta"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VERSION = "second_review v1.1"
FALLBACK = ["gemini-flash-lite-latest", "gemini-2.5-flash-lite"]

PROMPT = """You are the second, independent reviewer for SCAITECHS LTD, a UK IT consultancy, checking a {kind} before it is
published (website scaitechs.com, YouTube, LinkedIn). Another reviewer already checks house style; you focus on:

1. Fact check: every technical statement about IBM Maximo, Maximo Application Suite, MRI Evolution, Red Hat OpenShift,
   DB2, ORACLE, SQL SERVER (house style: database names in capitals on screen; do not flag), SQL Server, Oracle, Azure, AWS, Power BI, BIRT and standards must be correct and current. Flag anything wrong,
   outdated, overstated or unverifiable, and say what a reader should check.
2. Internal consistency: numbers, names, steps and claims that contradict each other inside the text.
3. Confidentiality: no client, end-client, agency, umbrella or colleague names; no description of a specific
   contract or engagement; no dates tied to a client. Public vendors and standards bodies may be named.
4. Plain English and human tone: no AI traces (stock phrases, filler, hype, chatbot phrasing), no needless jargon.
5. Claims: no prices, guarantees, certification claims or years-of-experience claims.
6. Search and metadata: a clear, specific title; the first sentences say what the reader gets.

Today is {today}. Your training data may be older than the latest releases: never report a product, version or
feature as non-existent only because you do not know it (for example Maximo Application Suite 9.x releases); if you are
unsure, report it as MEDIUM with the fix "verify against the vendor documentation".

Severity: HIGH = wrong or dangerous technical content, confidentiality breach, legal exposure. MEDIUM = misleading,
outdated or unclear statement, clear AI tone. LOW = cosmetic.
Answer in exactly this format and nothing else:
VERDICT: GREEN or VERDICT: NOT_GREEN   (GREEN only with no HIGH and no MEDIUM issue)
SUMMARY: two plain sentences.
ISSUES:
SEVERITY || criterion number || exact location (heading or quote under 15 words) || problem || concrete fix
(one issue per line; write NONE if there are none; never invent problems; never praise)

---- TEXT START ({name}) ----
{text}
---- TEXT END ----
"""


def log(*a):
    print(*a, flush=True)


def pick_models(key):
    """Gemma models first (largest instruction-tuned), then the Gemini fallback."""
    try:
        r = requests.get(f"{API}/models", params={"pageSize": 200}, headers={"x-goog-api-key": key}, timeout=60)
        r.raise_for_status()
        names = [m["name"].split("/", 1)[1] for m in r.json().get("models", [])
                 if "generateContent" in m.get("supportedGenerationMethods", [])]
    except Exception as e:
        log(f"::warning::model list failed ({type(e).__name__}); using defaults")
        names = []

    def size(n):
        m = re.search(r"(\d+)b", n)
        return int(m.group(1)) if m else 0
    gemma = sorted([n for n in names if n.startswith("gemma") and n.endswith("-it")],
                   key=lambda n: (re.search(r"gemma-(\d+)", n) and int(re.search(r"gemma-(\d+)", n).group(1)) or 0, size(n)),
                   reverse=True)
    if not names:
        gemma = ["gemma-3-27b-it"]
    return gemma[:2] + FALLBACK


def call(key, model, prompt):
    body = {"contents": [{"role": "user", "parts": [{"text": prompt}]}], "generationConfig": {"temperature": 0.1}}
    for attempt in range(4):
        r = requests.post(f"{API}/models/{model}:generateContent", json=body,
                          headers={"x-goog-api-key": key}, timeout=300)
        if r.status_code in (429, 500, 502, 503, 504):
            wait = int(r.headers.get("Retry-After", 0) or 0) or 20 * (attempt + 1)
            log(f"{model}: HTTP {r.status_code}, retry in {wait}s")
            time.sleep(wait)
            continue
        if r.status_code != 200:
            raise RuntimeError(f"{model}: HTTP {r.status_code}")
        parts = ((r.json().get("candidates") or [{}])[0].get("content") or {}).get("parts") or []
        text = "".join(p.get("text", "") for p in parts if not p.get("thought"))
        if not text.strip():
            raise RuntimeError(f"{model}: empty answer")
        return text
    raise RuntimeError(f"{model}: still rate limited")


def parse(text):
    v = re.search(r"VERDICT:\s*(NOT[_ ]GREEN|GREEN)", text, re.I)
    verdict = v.group(1).upper().replace(" ", "_") if v else "UNCLEAR"
    s = re.search(r"SUMMARY:\s*(.+?)(?:\n\s*ISSUES:|\Z)", text, re.S | re.I)
    issues = []
    for line in text.splitlines():
        if "||" not in line:
            continue
        p = [x.strip(" -*`") for x in line.split("||")]
        if len(p) >= 5 and p[0].upper() in ("HIGH", "MEDIUM", "LOW"):
            issues.append({"severity": p[0].upper(), "criterion": p[1], "location": p[2], "problem": p[3],
                           "fix": " || ".join(p[4:])})
    # the verdict follows the issues, whatever the model wrote on the first line
    if verdict != "UNCLEAR":
        blocking = any(i["severity"] in ("HIGH", "MEDIUM") for i in issues)
        verdict = "NOT_GREEN" if blocking or (verdict == "NOT_GREEN" and not issues) else "GREEN"
    return verdict, (s.group(1).strip() if s else ""), issues


def lint(path, kind):
    out = subprocess.run(["node", os.path.join(ROOT, "tools", "content_lint.js"), path, "--kind", kind, "--json", "/tmp/_lint.json"],
                         capture_output=True, text=True)
    if out.returncode != 0 or not os.path.exists("/tmp/_lint.json"):
        return {"engine": "content_lint", "verdict": "UNCLEAR", "issues": [], "error": "lint did not run"}
    return json.load(open("/tmp/_lint.json", encoding="utf-8"))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="+")
    ap.add_argument("--kind", default="article")
    ap.add_argument("--name", default="")
    ap.add_argument("--out", default=os.path.join(ROOT, "reviews"))
    ap.add_argument("--no-ai", action="store_true", help="lint only")
    a = ap.parse_args()
    name = a.name or os.path.splitext(os.path.basename(a.files[0]))[0]
    text = "\n\n".join(open(f, encoding="utf-8").read() for f in a.files)
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    lints = [dict(lint(f, a.kind if i == 0 or a.kind != "video_script" else "youtube_description"), file=os.path.basename(f))
             for i, f in enumerate(a.files)]
    ai = {"engine": None, "verdict": "SKIPPED", "summary": "", "issues": []}
    key = os.environ.get("GEMINI_API_KEY", "")
    if not a.no_ai:
        if not key:
            ai["verdict"], ai["error"] = "UNCLEAR", "GEMINI_API_KEY not set"
        else:
            prompt = PROMPT.format(today=datetime.date.today().isoformat(), kind=a.kind.replace("_", " "), name=name, text=text[:120000])
            for model in pick_models(key):
                try:
                    raw = call(key, model, prompt)
                    v, s, iss = parse(raw)
                    ai = {"engine": model, "fallback": not model.startswith("gemma"), "verdict": v, "summary": s, "issues": iss}
                    if v != "UNCLEAR":
                        break
                except Exception as e:
                    log(f"::warning::{e}")
                    ai["error"] = str(e)

    lint_high = sum(1 for l in lints for i in l.get("issues", []) if i["severity"] == "HIGH")
    # AI HIGH findings block only for confidentiality (3) and claims (5); an AI HIGH on facts (1, 2) is routed to
    # VERIFY (Claude checks the vendor source, Perplexity if needed) because a model can be older than the release it judges
    ai_high = sum(1 for i in ai["issues"] if i["severity"] == "HIGH" and re.match(r"\s*[345]", str(i["criterion"])))
    ai_verify = sum(1 for i in ai["issues"] if i["severity"] == "HIGH" and not re.match(r"\s*[345]", str(i["criterion"])))
    # gate contribution: blocks on any HIGH from either; MEDIUM findings go to the fix loop but do not block on their own
    gate = "BLOCK" if (lint_high or ai_high) else ("FIX" if any(l.get("verdict") == "NOT_GREEN" for l in lints) or ai["verdict"] == "NOT_GREEN" else "PASS")
    if gate != "BLOCK" and ai_verify:
        gate = "VERIFY"
    if ai["verdict"] == "UNCLEAR" and not a.no_ai and gate == "PASS":
        gate = "PASS_LINT_ONLY"
    res = {"schema": "scaitechs.second_review/1", "version": VERSION, "name": name, "kind": a.kind,
           "files": [os.path.basename(f) for f in a.files], "reviewed_at": now, "gate": gate,
           "lint": lints, "ai": ai}
    os.makedirs(a.out, exist_ok=True)
    base = os.path.join(a.out, f"second_{name}")
    json.dump(res, open(base + ".json", "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    md = [f"# Second review: {name}", "", f"Reviewed {now} by {VERSION}. Gate: **{gate}**.", "",
          f"## AI second opinion ({ai.get('engine') or 'none'}{', fallback' if ai.get('fallback') else ''}): {ai['verdict']}", "",
          ai.get("summary", ""), ""]
    md += [f"- {i['severity']} | {i['criterion']} | {i['location']} | {i['problem']} | Fix: {i['fix']}" for i in ai["issues"]] or ["- none"]
    for l in lints:
        md += ["", f"## Lint {l.get('file')} ({l.get('engine')}): {l.get('verdict')}", ""]
        md += [f"- {i['severity']} | {i['rule']} | {i['location']} | {i['detail']} | Fix: {i['fix']}" for i in l.get("issues", [])] or ["- none"]
    md += ["", "*Internal review record. SCAITECHS LTD.*", ""]
    open(base + ".md", "w", encoding="utf-8").write("\n".join(md))
    log(f"{name}: gate {gate}; AI {ai.get('engine')} {ai['verdict']} ({len(ai['issues'])} issues, {ai_high} high); "
        f"lint {[l.get('verdict') for l in lints]} ({lint_high} high)")
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8").write(
            f"- **{name}**: gate {gate}; AI {ai.get('engine')} {ai['verdict']}; lint {[l.get('verdict') for l in lints]}\n")
    return 0 if (ai.get("engine") or a.no_ai) else 1


if __name__ == "__main__":
    sys.exit(main())
