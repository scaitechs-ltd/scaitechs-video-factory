#!/usr/bin/env python3
"""Website article translation for scaitechs.com, multi-layer (v1.0, 13 Dec 2026, Flavio).

usage: python3 tools/translate_articles.py <lang it|es|fr> [--max N] [--lane K --lanes N]
env:   GEMINI_API_KEY (secret), GEMINI_MODEL (optional)

Every English article on www.scaitechs.com/insights that has no translation yet goes through:
  layer 1  translation from the English source with the SCAITECHS IT glossary (Gemini)
  layer 2  independent validation against the English, returning corrected text and the issues found (Gemini, separate call)
  layer 3  automatic checks: same links, same numbers, same HTML structure, product names kept, no English left
  layer 4  if layer 3 fails, one more correction cycle with the failures fed back; still failing -> status "needs_attention"
The English article cards on the Insights page are translated the same way (item "_index").
Results: web_i18n/<lang>/<slug>.json. The website build publishes only items with status "ok".
"""
import argparse, collections, json, os, re, sys, time, html as H
import requests

API = "https://generativelanguage.googleapis.com"
# v1.1: models with their own free quotas first, so translation does not use up the quota the video reviews need
DEFAULT_MODELS = ["gemini-flash-lite-latest", "gemini-flash-latest"]
SITE = "https://www.scaitechs.com"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
QUOTA_EXIT = 4
LANG = {"it": "Italian (Italy)", "es": "Spanish (Spain)", "fr": "French (France)"}
REGISTER = {"it": "Address the reader with the formal plural 'voi' (e.g. 'potete', 'leggete'), as the rest of the Italian site does.",
            "es": "Address the reader as 'usted' (e.g. 'puede', 'lea'), as the rest of the Spanish site does.",
            "fr": "Address the reader as 'vous', as the rest of the French site does. Use French typography: a space before ':' ';' '?' '!'."}
KEEP = ["IBM Maximo", "Maximo Application Suite", "Maximo 7.6", "MRI Evolution", "MRI Software", "Microsoft Power BI", "Power BI",
        "Microsoft Azure", "Azure", "AWS", "Red Hat OpenShift", "OpenShift", "DB2", "ORACLE", "Oracle", "SQL Server", "BIRT", "Cognos",
        "MIF", "REST API", "MxLoader", "Kafka", "Snowflake", "dbt", "Azure Data Factory", "Microsoft Fabric", "Microsoft Entra ID",
        "CAFM", "EAM", "IWMS", "CMMS", "PPM", "SLA", "FM", "SCAITECHS"]
GLOSSARY = """Glossary and rules (follow strictly):
- Never translate or abbreviate product and company names: """ + ", ".join(KEEP) + """. Always write "Maximo Application Suite" in full, never "MAS".
- Database and server names stay in capitals where the English has them (DB2, ORACLE, SQL SERVER, POSTGRESQL).
- Keep in English, as UK practitioners use them: golden thread, Building Safety Act 2022, Building Safety Regulator, hypercare, go-live, cutover, helpdesk, dashboard, work order numbers, code, SQL, file names.
- Standard IT/FM terms: asset register (it: registro degli asset; es: registro de activos; fr: registre d'actifs); work order (it: ordine di lavoro; es: orden de trabajo; fr: bon de travail);
  planned preventive maintenance (it: manutenzione preventiva programmata; es: mantenimiento preventivo planificado; fr: maintenance préventive planifiée); root cause (it: causa radice; es: causa raíz; fr: cause racine);
  data migration (it: migrazione dei dati; es: migración de datos; fr: migration des données); reconciliation (it: riconciliazione; es: conciliación; fr: rapprochement); audit trail (it: audit trail; es: pista de auditoría; fr: piste d'audit).
- British spelling conventions do not apply in the target language; use the natural professional register of an IT consultancy.
- Keep every HTML tag, attribute, class, id and href exactly as in the source; translate only human-readable text and the values of alt, title and aria-label.
- Keep every number, date, percentage, currency amount and unit exactly. Do not add, drop, merge or reorder sentences, list items or table cells.
- No em dashes. Do not add notes or explanations."""

SCHEMA = {"type": "OBJECT", "properties": {"title": {"type": "STRING"}, "description": {"type": "STRING"}, "html": {"type": "STRING"}},
          "required": ["title", "description", "html"]}
VSCHEMA = {"type": "OBJECT", "properties": {
    "verdict": {"type": "STRING", "enum": ["PASS", "FIXED"]},
    "issues": {"type": "ARRAY", "items": {"type": "STRING"}},
    "title": {"type": "STRING"}, "description": {"type": "STRING"}, "html": {"type": "STRING"}},
    "required": ["verdict", "issues", "title", "description", "html"]}


class Quota(Exception):
    pass


def gemini(key, models, prompt, schema):
    body = {"contents": [{"role": "user", "parts": [{"text": prompt}]}],
            "generationConfig": {"responseMimeType": "application/json", "responseSchema": schema, "temperature": 0.2, "maxOutputTokens": 65000}}
    reasons, quota_only = [], True
    for model in models:
        for attempt in range(4):
            try:
                r = requests.post(f"{API}/v1beta/models/{model}:generateContent", params={"key": key}, json=body, timeout=900)
            except requests.RequestException as e:
                reasons.append(str(e)); quota_only = False; time.sleep(20); continue
            if r.status_code == 404:
                reasons.append(f"{model} not found"); break          # retired model: skip, not an error
            if r.status_code == 429 and "per day" in r.text.lower():
                reasons.append(f"{model}: daily quota used up"); break
            if r.status_code in (429, 500, 503) and attempt < 3:
                time.sleep(30 * (attempt + 1)); continue
            if r.status_code != 200:
                reasons.append(f"{model}: {r.status_code} {r.text[:200]}"); quota_only = False; break
            try:
                parts = r.json()["candidates"][0]["content"]["parts"]
                text = re.sub(r"^```(?:json)?|```$", "", "".join(p.get("text", "") for p in parts).strip()).strip()
                return model, json.loads(text)
            except Exception as e:
                reasons.append(f"{model}: unreadable answer ({e})"); quota_only = False; continue
    if quota_only and reasons:
        raise Quota("; ".join(reasons))
    raise RuntimeError("; ".join(reasons) or "no answer")


def fetch(path):
    r = requests.get(SITE + path, timeout=60, headers={"User-Agent": "scaitechs-translation-bot"})
    return r.status_code, r.text


def main_of(page):
    a = page.index("<main"); a = page.index(">", a) + 1
    return page[a:page.index("</main>")]


def meta(page, name):
    m = re.search(r'<meta (?:name|property)="%s" content="([^"]*)"' % re.escape(name), page)
    return H.unescape(m.group(1)) if m else ""


# ---------- layer 3: automatic checks ----------
def checks(en_html, tr_html, en_title, tr_title):
    fails = []
    hrefs = lambda s: collections.Counter(re.findall(r'href="([^"]*)"', s))
    if hrefs(en_html) != hrefs(tr_html):
        fails.append("links differ from the English")
    tags = lambda s: collections.Counter(t for t in re.findall(r"<([a-z0-9]+)[\s>]", s) if t in ("a", "h1", "h2", "h3", "h4", "p", "li", "ul", "ol", "table", "tr", "td", "th", "pre", "code", "figure", "svg"))
    te, tt = tags(en_html), tags(tr_html)
    if te != tt:
        diff = {k: (te.get(k, 0), tt.get(k, 0)) for k in set(te) | set(tt) if te.get(k, 0) != tt.get(k, 0)}
        fails.append(f"HTML structure differs (tag: english, translated): {diff}")
    text = lambda s: re.sub(r"<[^>]+>", " ", s)
    def nums(s):
        t = re.sub(r"<time[^>]*>.*?</time>", " ", s, flags=re.S)          # dates are written differently in each language
        t = text(t)
        t = re.sub(r"(?<=\d)[\s\u00a0\u202f.,'](?=\d{3}\b)", "", t)     # thousands separators: 9,000 / 9 000 / 9.000
        t = re.sub(r"(?<=\d),(?=\d)", ".", t)                             # decimal comma
        return collections.Counter(re.findall(r"\d+(?:\.\d+)?", t))
    ne, nt = nums(en_html), nums(tr_html)
    missing = [n for n in ne if nt.get(n, 0) < ne[n]]
    serious = [n for n in missing if not (n.isdigit() and int(n) <= 31)] or (missing if len(missing) > 1 else [])
    if serious:
        fails.append(f"numbers missing or changed: {missing[:15]}")
    left = [w for w in ("Published", "Last reviewed", "min read", "Read the article", "By SCAITECHS") if w in text(tr_html)]
    if left:
        fails.append(f"English labels left: {left}")
    for name in KEEP:
        if text(en_html).count(name) and not text(tr_html).count(name):
            fails.append(f"product name '{name}' lost")
    if "MAS " in text(tr_html) and "MAS " not in text(en_html):
        fails.append("'MAS' abbreviation introduced")
    # English left over: long runs of common English words
    stop = r"\b(the|and|with|which|that|this|from|your|you|when|what|before|after|into|should|would|every)\b"
    t_plain = re.sub(r"<(pre|code)[^>]*>.*?</\1>", " ", tr_html, flags=re.S)
    eng = len(re.findall(stop, text(t_plain), re.I)); words = max(1, len(text(t_plain).split()))
    if eng / words > 0.03:
        fails.append(f"English text left untranslated ({eng} common English words out of {words})")
    if "—" in tr_html and "—" not in en_html:
        fails.append("em dash introduced")
    if not tr_title.strip():
        fails.append("empty title")
    return fails


def translate_item(key, models, L, slug, en_title, en_desc, en_html, log):
    lang = LANG[L]
    p1 = (f"Translate this web article of SCAITECHS LTD, a UK IT consultancy, from British English into {lang}. {REGISTER[L]}\n{GLOSSARY}\n\n"
          f"Return JSON with the translated title, description and html.\n\nTITLE:\n{en_title}\n\nDESCRIPTION:\n{en_desc}\n\nHTML:\n{en_html}")
    m1, t = gemini(key, models, p1, SCHEMA)
    log.append(f"layer 1 translation by {m1}")
    p2 = (f"You are an independent senior {lang} technical editor and validator. Compare the {lang} translation with the English source, sentence by sentence. "
          f"Fix every mistranslation, omission, addition, wrong technical term, unnatural phrasing, register error and any English left untranslated. {REGISTER[L]}\n{GLOSSARY}\n"
          f"Return verdict PASS if nothing needed changing, otherwise FIXED; list the issues you fixed; return the full corrected title, description and html.\n\n"
          f"ENGLISH TITLE:\n{en_title}\nENGLISH DESCRIPTION:\n{en_desc}\nENGLISH HTML:\n{en_html}\n\n"
          f"{lang.upper()} TITLE:\n{t['title']}\n{lang.upper()} DESCRIPTION:\n{t['description']}\n{lang.upper()} HTML:\n{t['html']}")
    m2, v = gemini(key, models, p2, VSCHEMA)
    log.append(f"layer 2 validation by {m2}: {v['verdict']}, {len(v['issues'])} issues fixed")
    cur = v
    fails = checks(en_html, cur["html"], en_title, cur["title"])
    cycle = 0
    while fails and cycle < 2:
        cycle += 1
        log.append(f"layer 3 checks failed (cycle {cycle}): {fails}")
        p3 = (f"The {lang} translation below failed these automatic checks: {fails}. Correct it so every check passes, keeping the meaning faithful to the English. "
              f"{REGISTER[L]}\n{GLOSSARY}\nReturn verdict FIXED, the issues and the full corrected title, description and html.\n\n"
              f"ENGLISH HTML:\n{en_html}\n\n{lang.upper()} TITLE:\n{cur['title']}\n{lang.upper()} DESCRIPTION:\n{cur['description']}\n{lang.upper()} HTML:\n{cur['html']}")
        m3, cur = gemini(key, models, p3, VSCHEMA)
        fails = checks(en_html, cur["html"], en_title, cur["title"])
    log.append("layer 3 checks passed" if not fails else f"layer 3 still failing: {fails}")
    return {"slug": slug, "lang": L, "title": cur["title"].strip(), "description": cur["description"].strip(), "html": cur["html"],
            "status": "ok" if not fails else "needs_attention", "checks": fails, "log": log,
            "validator_issues": v.get("issues", []), "translated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("lang"); ap.add_argument("--max", type=int, default=100)
    ap.add_argument("--lane", type=int, default=0); ap.add_argument("--lanes", type=int, default=1)
    ap.add_argument("--recheck", action="store_true", help="re-run the automatic checks on stored results, no Gemini calls")
    a = ap.parse_args(); L = a.lang
    if a.recheck:
        out = f"{ROOT}/web_i18n/{L}"; n_ok = 0
        for f in sorted(os.listdir(out)):
            d = json.load(open(f"{out}/{f}"))
            if d.get("status") == "ok" or d["slug"] == "_index":
                continue
            code, page = fetch(f"/{d['slug']}")
            if code != 200:
                continue
            fails = checks(main_of(page), d["html"], "x", d["title"])
            d["checks"] = fails; d["status"] = "ok" if not fails else "needs_attention"
            d.setdefault("log", []).append("recheck " + ("passed" if not fails else f"failing: {fails}"))
            json.dump(d, open(f"{out}/{f}", "w"), ensure_ascii=False, indent=1); n_ok += not fails
            print(f"  {d['slug']}: {d['status']} {fails if fails else ''}")
        print(f"{L}: recheck promoted {n_ok}"); return
    key = os.environ.get("GEMINI_API_KEY") or sys.exit("GEMINI_API_KEY secret is not set")
    models = [m for m in [os.environ.get("GEMINI_MODEL", "").strip()] if m] + DEFAULT_MODELS
    out = f"{ROOT}/web_i18n/{L}"; os.makedirs(out, exist_ok=True)
    _, idx = fetch("/insights")
    slugs = list(dict.fromkeys(re.findall(r'href="/(insights-[a-z0-9-]+|tips-[a-z0-9-]+)"', idx)))
    todo = []
    for s in slugs:
        f = f"{out}/{s}.json"
        if os.path.exists(f) and json.load(open(f)).get("status") == "ok":
            continue
        code, _ = fetch(f"/{L}/{s}/")
        if code == 200:
            continue          # already translated by the earlier site releases
        todo.append(s)
    todo = [s for i, s in enumerate(todo) if i % a.lanes == a.lane][: a.max]
    # the Insights page cards: re-translated whenever the English cards change
    cards = re.search(r'<section class="band" id="articles">.*?</section>', idx, re.S).group(0)
    sig = __import__("hashlib").sha256(re.sub(r"\s+", " ", cards).encode()).hexdigest()[:16]
    fi = f"{out}/_index.json"
    need_index = a.lane == 0 and (not os.path.exists(fi) or json.load(open(fi)).get("source_sig") != sig or json.load(open(fi)).get("status") != "ok")
    print(f"{L}: {len(todo)} articles to translate in this lane, index {'yes' if need_index else 'up to date'}")
    done = 0
    try:
        if need_index:
            res = translate_item(key, models, L, "_index", "Insights", "", cards, [])
            res["source_sig"] = sig
            json.dump(res, open(fi, "w"), ensure_ascii=False, indent=1); done += 1
            print(f"  _index: {res['status']}")
        for s in todo:
            code, page = fetch(f"/{s}")
            if code != 200:
                print(f"  {s}: English page not reachable ({code})"); continue
            title = re.sub(r"\s*\|\s*SCAITECHS\s*$", "", H.unescape(re.search(r"<title>(.*?)</title>", page, re.S).group(1)))
            res = translate_item(key, models, L, s, title, meta(page, "description"), main_of(page), [])
            json.dump(res, open(f"{out}/{s}.json", "w"), ensure_ascii=False, indent=1); done += 1
            print(f"  {s}: {res['status']} {res['checks'] if res['checks'] else ''}")
    except Quota as e:
        print(f"Gemini free quota used up ({e}); {done} items done, the rest continue after the reset")
        sys.exit(QUOTA_EXIT if done == 0 else 0)


if __name__ == "__main__":
    main()
