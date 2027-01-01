#!/usr/bin/env python3
"""SCAITECHS article drafter, Gemini fallback (v1.0, 14 Dec 2026, autopilot).

Fallback for the Zapier "SCAITECHS Article Drafter" when Zapier is over its task limit or AI by Zapier fails.
Draft (Gemini + Google Search grounding) -> peer review -> one revision if NOT_GREEN -> trim if over 2,600 words.
Output JSON has the same keys as the Zapier drafter (article, pdf_pages, diagrams, images, sources, review, ...),
so tools/draft_to_spec.py accepts it unchanged.

PRIVACY: the repository is public. The workflow encrypts the output with age to the public key in
tools/drafts_age_recipient.txt before committing it, so only the holder of the private key (kept in the private
Drive Handover folder) can read a draft. Never commit the plain JSON.

usage: python3 tools/article_draft_gemini.py queue/<CODE>.json out.json
env:   GEMINI_API_KEY, GEMINI_MODEL (optional)
"""
import json, os, re, sys, time
import requests

API = "https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent"
MODELS = [m for m in [os.environ.get("GEMINI_MODEL", "").strip()] if m] + [
    "gemini-flash-latest", "gemini-flash-lite-latest"]
DEAD = set()  # v1.3: models whose daily quota is used up are skipped for the rest of the run
GEMMA = []  # filled by add_gemma(): Gemma models have their own (larger) free quota, no search tool


def add_gemma(key):
    """Append the largest available Gemma instruction models (names change, so ask the API)."""
    try:
        r = requests.get("https://generativelanguage.googleapis.com/v1beta/models", params={"pageSize": 200, "key": key}, timeout=60)
        names = [m["name"].split("/", 1)[1] for m in r.json().get("models", [])
                 if "generateContent" in m.get("supportedGenerationMethods", [])]
    except Exception:
        names = []
    size = lambda n: int((re.search(r"(\d+)b", n) or [0, 0])[1])
    gen = lambda n: int((re.search(r"gemma-(\d+)", n) or [0, 0])[1])
    g = sorted([n for n in names if n.startswith("gemma") and n.endswith("-it")], key=lambda n: (gen(n), size(n)), reverse=True)
    print("Gemma models available:", g[:4], file=sys.stderr)
    MODELS.extend(g[:2])
MAX_WORDS, MIN_WORDS = 2600, 1500

FORMAT = (
    "HOUSE FORMAT (follow exactly): Markdown. Line 1 '# <Title in Title Case>'. Line 3 '*By the SCAITECHS LTD architecture team*'. "
    "Then '*Version <version> - last updated <date>*' exactly as given. Opening 2-3 paragraphs stating the problem in the reader's words. "
    "Then 7-10 '## ' sections in Title Case with short paragraphs, '**Bold lead-in.**' paragraphs, numbered lists or bullets where parallel. "
    "Narratable prose: read aloud, so no tables, no code longer than 3 lines, spell out acronyms on first use, product names in full "
    "(IBM Maximo Application Suite 9.2, IBM Db2, Microsoft Power BI). Introduce Artificial Intelligence (AI) once in the opening; every "
    "technique, risk and best practice carries a sentence starting exactly 'With AI:' saying how current AI strengthens it and the guardrail "
    "(human review, no client data in public models, validate against real results). A '## Bringing It Together' closing section. Then '---', "
    "then this disclaimer in italics: '*General information only, not professional advice. SCAITECHS LTD accepts no responsibility for errors, "
    "omissions or decisions made on the basis of this content. Product names belong to their owners (for example IBM Maximo and Maximo Application "
    "Suite are products of IBM). SCAITECHS LTD is independent and not affiliated with these vendors.*' then "
    "'**Talk to us:** www.scaitechs.com | info@scaitechs.com | support@scaitechs.com'. HARD LENGTH LIMIT 1,800-2,600 words. "
    "British English. No emoji, no hype, no prices.")
RULES = (
    "Use ONLY free public sources; never invent sources, version numbers, features or quotes; if unsure say so generally. "
    "Never name or hint at any specific client, employer, project or customer; use synthetic scenarios. Do not repeat what scaitechs.com covers "
    "at overview level (MAS 9.2 upgrade path, BIRT and Cognos migration overview, Oracle to Db2 on Azure overview, BIRT SQL datasets and Power BI "
    "overview, star schema, Power BI date table). Go deeper and practical.")


def words(t):
    return len(re.findall(r"\S+", t or ""))


def call(prompt, key, schema=None, search=False, temp=0.4):
    body = {"contents": [{"role": "user", "parts": [{"text": prompt}]}],
            "generationConfig": {"temperature": temp, "maxOutputTokens": 16384}}
    if search:
        body["tools"] = [{"google_search": {}}]
    elif schema:
        body["generationConfig"].update(responseMimeType="application/json", responseSchema=schema)
    errs = []
    for m in MODELS:
        if m in DEAD:
            continue
        b = json.loads(json.dumps(body))
        if m.startswith("gemma"):
            b.pop("tools", None)
            for k in ("responseMimeType", "responseSchema"):
                b["generationConfig"].pop(k, None)
            b["generationConfig"]["maxOutputTokens"] = 8192
        for attempt in range(4):
            try:
                r = requests.post(API.format(m=m), params={"key": key}, json=b, timeout=600)
            except requests.RequestException as e:
                errs.append(f"{m}: {e}"); time.sleep(20 * (attempt + 1)); continue
            if r.status_code == 429:
                msg = r.text[:600]
                print(f"429 from {m} (attempt {attempt}): {msg[:160]}", file=sys.stderr)
                if "tools" in b:                              # search grounding may have its own quota: retry without it
                    b.pop("tools"); continue
                if "PerDay" in r.text:                        # v1.3: daily quota gone: never retry this model in this run
                    DEAD.add(m); errs.append(f"{m}: daily quota")
                    print(f"{m}: daily quota used up", file=sys.stderr); break
                if attempt == 0:     # maybe a per-minute limit: one back-off, then next model
                    time.sleep(65); continue
                errs.append(f"{m}: quota"); break
            if r.status_code == 404:
                errs.append(f"{m}: not found"); break
            if r.status_code >= 500:
                errs.append(f"{m}: {r.status_code}"); time.sleep(30 * (attempt + 1)); continue
            if r.status_code >= 400:
                errs.append(f"{m}: {r.status_code} {r.text[:200]}"); break
            j = r.json()
            cand = (j.get("candidates") or [{}])[0]
            text = "".join(p.get("text", "") for p in cand.get("content", {}).get("parts", []))
            meta = cand.get("groundingMetadata") or {}
            if text.strip():
                return m, text, meta
            errs.append(f"{m}: empty answer"); time.sleep(10)
    raise RuntimeError("Gemini gave no answer: " + "; ".join(errs))


def section(text, name, nxt):
    m = re.search(r"=====\s*" + name + r"\s*=====\s*(.*?)(?=\n=====\s*(?:" + "|".join(nxt) + r")\s*=====|\Z)", text, re.S)
    return m.group(1).strip() if m else ""


def main():
    job = json.load(open(sys.argv[1]))
    out_path = sys.argv[2]
    key = os.environ["GEMINI_API_KEY"]
    add_gemma(key)
    version, date = job.get("version") or "1.0", job.get("date") or time.strftime("%d %B %Y")
    names = ["ARTICLE", "PDF PAGES", "DIAGRAMS", "IMAGES", "SOURCES"]
    prompt = (
        "You are a senior IBM Maximo / MAS 9.2 reporting, integration and data architect writing for SCAITECHS LTD. Research with Google "
        f"Search first, then write. {RULES} {FORMAT} Use version '{version}' and date '{date}'.\n\nCODE: {job['code']}\nTITLE: {job['title']}\n"
        f"BRIEF: {job['brief']}\nNOTES: {job.get('notes', '')}\n\nAnswer in exactly five sections, each starting with a line '===== NAME =====' "
        "in this order: ARTICLE (the full article); PDF PAGES (12-18 numbered pages '1. **Page 1: <title>**' then 3-5 '- ' bullets and "
        "'- **Takeaway:** <line>', one idea per wide page, consistent with the article); DIAGRAMS (3-5 Mermaid diagrams, each '### Diagram N — Page P', "
        "'**Caption:** <line>', then a ```mermaid block, prefer 'flowchart LR'); IMAGES (3-6 freely licensed images from Wikimedia Commons, Unsplash "
        "or Pexels: page URL, licence, what it shows, PDF page; no people, no logos); SOURCES (markdown list of every source used: title, publisher, URL).")
    model, text, meta = call(prompt, key, search=True)
    d = {n: section(text, n, [x for x in names if x != n]) for n in names}
    article = d["ARTICLE"]
    if words(article) < MIN_WORDS or "PLACEHOLDER" in article.upper():
        model, text, meta = call(prompt + "\n\nYour previous answer was incomplete. Write the FULL article this time.", key, search=True)
        d = {n: section(text, n, [x for x in names if x != n]) for n in names}
        article = d["ARTICLE"]
    if words(article) < MIN_WORDS:
        raise SystemExit(f"Draft too short ({words(article)} words) after retry")
    grounded = [c.get("web", {}).get("uri", "") for c in meta.get("groundingChunks", []) if c.get("web")]
    if grounded:
        d["SOURCES"] += "\n\nSearch results used by the model (Google Search grounding redirect links):\n" + "\n".join("- " + u for u in grounded[:15])

    review_schema = {"type": "OBJECT", "properties": {
        "verdict": {"type": "STRING", "enum": ["GREEN", "NOT_GREEN"]},
        "issues": {"type": "STRING"}}, "required": ["verdict", "issues"]}
    rprompt = (
        "You are a panel of strict peer reviewers for a SCAITECHS LTD technical article: (1) accuracy for IBM Maximo 7.6 / MAS 9.2, Eclipse BIRT, "
        "IBM Db2, Oracle, SQL Server, Microsoft Power BI, SSRS and FM/CAFM practice; (2) house format, the 2,600-word limit, British English; "
        "(3) safety, security, confidentiality: no client, employer or customer named or implied, no unsafe advice, no secrets; (4) narration and "
        "pronunciation risks; (5) every technique has a practical 'With AI:' line with a guardrail; (6) the PDF outline agrees with the article. "
        "Flag unsupported claims. Severity HIGH = wrong, confidential, unsafe or legally risky; MEDIUM = misleading or weak; LOW = style. "
        "verdict GREEN only if no HIGH and at most 3 MEDIUM. issues = markdown list '[SEVERITY] reviewer - quoted passage - problem - fix'.\n\n"
        f"HOUSE RULES: {FORMAT} {RULES}\n\nWORDS: {words(article)}\n\nARTICLE:\n{article}\n\nPDF PAGES:\n{d['PDF PAGES']}\n\nSOURCES:\n{d['SOURCES']}")
    _, rtext, _ = call(rprompt, key, schema=review_schema, temp=0.1)
    try:
        r = json.loads(rtext)
    except ValueError:
        r = {"verdict": "NOT_GREEN", "issues": rtext}
    revised, changes = False, ""
    if r.get("verdict") != "GREEN" or words(article) > MAX_WORDS:
        fprompt = (
            f"Revise the article and the PDF outline to fix every HIGH and MEDIUM issue below, and bring the article to 2,300-2,550 words "
            f"(it has {words(article)}). Keep the house format, the version line exactly, and everything not flagged. {FORMAT} {RULES}\n"
            "Answer with three sections, each starting '===== NAME =====': ARTICLE, PDF PAGES, CHANGES (bullet list).\n\n"
            f"REVIEW:\n{r.get('issues', '')}\n\nARTICLE:\n{article}\n\nPDF PAGES:\n{d['PDF PAGES']}")
        _, ftext, _ = call(fprompt, key, temp=0.2)
        fa = section(ftext, "ARTICLE", ["PDF PAGES", "CHANGES"])
        if words(fa) >= MIN_WORDS:
            article, revised = fa, True
            d["PDF PAGES"] = section(ftext, "PDF PAGES", ["CHANGES"]) or d["PDF PAGES"]
            changes = section(ftext, "CHANGES", ["ARTICLE"])
    import legal_notes
    article = legal_notes.description_with_notes(article, "en", None, limit=None, hashtags_last=False)   # protection line of data/legal_notes.json
    out = {"code": job["code"], "title": job["title"], "version": version, "date": date, "model": model,
           "verdict": r.get("verdict"), "revised": revised, "words": words(article), "article": article,
           "pdf_pages": d["PDF PAGES"], "diagrams": d["DIAGRAMS"], "images": d["IMAGES"], "sources": d["SOURCES"],
           "review": r.get("issues", ""), "changes": changes, "worker": "github-actions/gemini",
           "grounded": bool(grounded),
           "warning": "" if grounded else "NOT GROUNDED: drafted without web search; every fact and source must be verified before use"}
    json.dump(out, open(out_path, "w"), indent=1, ensure_ascii=False)
    print(f"{job['code']}: {out['words']} words, review {out['verdict']}, revised {revised}, model {model}")


if __name__ == "__main__":
    main()
