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

v1.2 (15 Dec 2026), to stop the free Gemini quota being spent without results:
- fixed labels (By SCAITECHS, Published, N min read, Read the article ...) and reading times are written by rule, not by Gemini
- an article that failed the checks is repaired from its stored translation (1 call) at most once a day; after 3 failed
  repairs it is translated again from the start. Articles with no translation yet go first
- the Insights page cards are translated as short text lists and cached, instead of one 50,000-character answer
- each article belongs to one fixed lane, so two lanes never edit the same file (merge conflicts lost finished work)
- new check: headings, card titles and sentences left in English

v1.3 (15 Dec 2026): translation memory, no Gemini calls. Card titles, summaries, disclaimer and form texts left in English, and the
"illustrative scenario" note when a translation dropped it, are filled with wording that already passed for the same English text
(the Insights page cards and the other approved articles). Runs in --recheck every hour; an approved article is never downgraded.
"""
import argparse, collections, json, os, re, sys, time, zlib, html as H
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


LABELS = {  # fixed website labels: English pattern -> translation
    "it": {"by": "Da", "pub": "Pubblicato il", "rev": "Ultima revisione:", "min": "min di lettura", "read": "Leggi l'articolo", "all": "Tutti gli insights", "top": "Torna su"},
    "es": {"by": "Por", "pub": "Publicado el", "rev": "Última revisión:", "min": "min de lectura", "read": "Leer el artículo", "all": "Todos los insights", "top": "Volver arriba"},
    "fr": {"by": "Par", "pub": "Publié le", "rev": "Dernière révision :", "min": "min de lecture", "read": "Lire l'article", "all": "Tous les insights", "top": "Retour en haut"}}
EN_MONTHS = "January February March April May June July August September October November December".split()
MONTHS = {"it": "gennaio febbraio marzo aprile maggio giugno luglio agosto settembre ottobre novembre dicembre".split(),
          "es": "enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre".split(),
          "fr": "janvier février mars avril mai juin juillet août septembre octobre novembre décembre".split()}
RETRY_SECONDS = 20 * 3600
REPAIRS = 3


class Quota(Exception):
    pass


def localise(s, L):
    """Fixed labels and dates by rule. Only whole labels between tags are touched, never article sentences."""
    w = LABELS[L]
    s = re.sub(r">\s*By SCAITECHS\s*<", f">{w['by']} SCAITECHS<", s)
    s = re.sub(r">\s*Published:?\s*(?=<time)", f">{w['pub']} ", s)
    s = re.sub(r">\s*Last reviewed:?\s*(?=<time)", f">{w['rev']} ", s)
    s = re.sub(r">\s*(\d+) min read\s*<", rf">\1 {w['min']}<", s)
    s = re.sub(r">\s*Read the article\s*<", f">{w['read']}<", s)
    s = re.sub(r">\s*All insights\s*<", f">{w['all']}<", s)
    s = re.sub(r">\s*Back to top\s*<", f">{w['top']}<", s)
    def date(m):
        month = MONTHS[L][EN_MONTHS.index(m[3])]
        return f"{m[1]}{m[2]} de {month} de {m[4]}<" if L == "es" else f"{m[1]}{m[2]} {month} {m[4]}<"
    return re.sub(r"(<time[^>]*>)\s*(\d{1,2}) (%s) (\d{4})\s*<" % "|".join(EN_MONTHS), date, s)


def sync_labels(en_html, tr_html, L):
    """Author line and reading times come from the English page (they change there), in the target language."""
    tr_html = localise(tr_html, L)
    for pat in (r'<p class="ins-meta">.*?</p>', r'<small class="ins-rt">.*?</small>'):
        if "ins-rt" in pat and re.findall(r'href="([^"]*)"', en_html) != re.findall(r'href="([^"]*)"', tr_html):
            continue                                                           # other cards or another order: leave to the checks
        en = re.findall(pat, en_html, re.S)
        if en and len(en) == len(re.findall(pat, tr_html, re.S)):
            it = iter(en)
            tr_html = re.sub(pat, lambda m: localise(next(it), L), tr_html, flags=re.S)
    # breadcrumb left in English: it repeats the page heading
    crumb, h1 = r'(<div class="crumbs">.*?<span>)([^<]*)(</span></div>)', r"<h1[^>]*>([^<]*)</h1>"
    ce, he, ct, ht = re.search(crumb, en_html, re.S), re.search(h1, en_html), re.search(crumb, tr_html, re.S), re.search(h1, tr_html)
    if ce and he and ct and ht and ct[2] == ce[2] == he[1] and ht[1] != he[1]:
        tr_html = tr_html[:ct.start(2)] + ht[1] + tr_html[ct.end(2):]
    return fill_known(en_html, tr_html)


MEMORY = {}          # English text -> approved translation, filled by load_memory()
squash = lambda x: re.sub(r"\s+", " ", H.unescape(x)).strip()
CITED = ("GOV.UK", "legislation.gov.uk", "IBM", "MRI Software", "SFG20", "Model Context Protocol", "Building Safety Regulator,", "Talan,")


def pairs(en_html, tr_html):
    """(English, translated) texts of two pages with exactly the same tags in the same order, else nothing."""
    a, b = re.split(r"(<[^>]+>)", en_html), re.split(r"(<[^>]+>)", tr_html)
    # spaces between tags differ from page to page: compare tags only, and join the texts between two tags
    def flat(x):
        tags, texts = [], [""]
        for p in x:
            if p.startswith("<"):
                tags.append(re.match(r"</?[a-zA-Z0-9]*", p)[0]); texts.append("")
            else:
                texts[-1] += p
        return tags, [squash(t) for t in texts]
    (ta, xa), (tb, xb) = flat(a), flat(b)
    return list(zip(xa, xb)) if ta == tb else []


def load_memory(L):
    """Approved wording only: articles with status ok (most used version wins), then the Insights page cards."""
    out, votes = f"{ROOT}/web_i18n/{L}", collections.defaultdict(collections.Counter)
    used = 0
    for f in sorted(os.listdir(out)):
        d = json.load(open(f"{out}/{f}"))
        if d["slug"] == "_index" or d.get("status") != "ok":
            continue
        code, page = fetch(f"/{d['slug']}")
        if code != 200:
            continue
        got = pairs(main_of(page), d["html"]); used += bool(got)
        for en, tr in got:
            if len(en.split()) >= 2 and tr and en != tr and not en.startswith(CITED) and "http" not in en:
                votes[en][tr] += 1
    for en, c in votes.items():
        tr, n = c.most_common(1)[0]
        if len(en.split()) >= 5 or n >= 3:                                     # short labels only when several articles agree
            MEMORY[en] = tr
    cards = f"{out}/_index.json"
    if os.path.exists(cards):
        MEMORY.update({k: v for k, v in (json.load(open(cards)).get("strings") or {}).items() if k != v and len(k.split()) >= 2})
    print(f"{L}: translation memory {len(MEMORY)} texts from {used} approved articles and the Insights cards")


def fill_known(en_html, tr_html):
    """Whole texts still identical to the English are replaced by approved wording; nothing else is touched."""
    if not MEMORY:
        return tr_html
    english, parts, skip = {squash(t) for t in re.split(r"<[^>]+>", en_html)}, re.split(r"(<[^>]+>)", tr_html), False
    for i, p in enumerate(parts):
        if p.startswith("<"):
            t = p.lower()
            if re.match(r"<(pre|code|script|style)\b", t) or re.match(r'<a [^>]*href="https?://', t):
                skip = True
            elif re.match(r"</(pre|code|script|style|a)>", t):
                skip = False
            continue
        k = squash(p)
        if skip or k not in english or k not in MEMORY or k.startswith(CITED):
            continue
        end = "" if MEMORY[k].endswith("'") else p[len(p.rstrip()):]          # Italian "nell'" + link: no space
        parts[i] = p[:len(p) - len(p.lstrip())] + H.escape(MEMORY[k], quote=False) + end
    tr_html = "".join(parts)
    # the legal note that closes a scenario, when the translation dropped it: same text in every scenario
    note = r'<p class="ins-out">\s*<b>([^<]*)</b>([^<]*)</p>(\s*)(?=<div class="ins-share")'
    en, count = re.search(note, en_html), lambda x: x.count('<p class="ins-out">')
    if en and not re.search(note, tr_html) and count(en_html) == count(tr_html) + 1 and tr_html.count('<div class="ins-share"') == 1:
        head, body = MEMORY.get(squash(en[1])), MEMORY.get(squash(en[2]))
        if head and body:
            esc = lambda x: H.escape(x, quote=False)
            tr_html = tr_html.replace('<div class="ins-share"', f'<p class="ins-out"><b>{esc(head)}</b> {esc(body)}</p>{en[3]}<div class="ins-share"')
    return tr_html


def card_titles(s):
    return [re.sub(r"\s+", " ", H.unescape(t)).strip() for t in re.findall(r"<a [^>]*>(?:(?!</a>).)*?<b>([^<]+)</b>", s, re.S)]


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
            if r.status_code in (429, 500, 503):                     # still busy after retries: defer to the next hourly run, not a failure
                reasons.append(f"{model}: {r.status_code} busy after retries"); break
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
        t = H.unescape(re.sub(r"<[^>]+>", " | ", t))                       # a tag ends a number: table cells are not one number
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
    # whole headings, card titles or sentences identical to the English (source citations stay in English)
    def nodes(x):
        x = re.sub(r"<(pre|code|script|style)[^>]*>.*?</\1>", " ", x, flags=re.S)
        x = re.sub(r'<a [^>]*href="https?://[^>]*>.*?</a>', " ", x, flags=re.S)      # titles of outside sources
        return [re.sub(r"\s+", " ", H.unescape(t)).strip() for t in re.split(r"<[^>]+>", x)]
    small = r"\b(the|and|for|to|of|from|with|what|how|your|in|on|that|a|is|are|or)\b"
    english = set(nodes(en_html))
    cited = lambda t: "http" in t or t.startswith(CITED)
    same = [t for t in dict.fromkeys(nodes(tr_html)) if t in english and len(t.split()) >= 5 and not cited(t) and len(re.findall(small, t, re.I)) >= (1 if t in set(card_titles(en_html)) else 2)]
    if same:
        fails.append(f"texts left in English: {[t[:120] for t in same[:8]]}")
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


def correct(key, models, L, cur, fails, en_title, en_html, log, cycles):
    """Layer 4: feed the failed checks back, up to `cycles` times."""
    lang, cycle = LANG[L], 0
    while fails and cycle < cycles:
        cycle += 1
        log.append(f"layer 3 checks failed (cycle {cycle}): {fails}")
        p3 = (f"The {lang} translation below failed these automatic checks: {fails}. Correct it so every check passes, keeping the meaning faithful to the English. "
              f"If the English has a paragraph, heading or card the translation lacks, add it, translated. "
              f"{REGISTER[L]}\n{GLOSSARY}\nReturn verdict FIXED, the issues and the full corrected title, description and html.\n\n"
              f"ENGLISH HTML:\n{en_html}\n\n{lang.upper()} TITLE:\n{cur['title']}\n{lang.upper()} DESCRIPTION:\n{cur['description']}\n{lang.upper()} HTML:\n{cur['html']}")
        _, cur = gemini(key, models, p3, VSCHEMA)
        cur["html"] = sync_labels(en_html, cur["html"], L)
        fails = checks(en_html, cur["html"], en_title, cur["title"])
    return cur, fails


def now():
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())


def recent(d):
    """True when Gemini already worked on this item in the last RETRY_SECONDS."""
    import calendar
    t = d.get("last_attempt")
    return bool(t) and time.time() - calendar.timegm(time.strptime(t, "%Y-%m-%dT%H:%M:%SZ")) < RETRY_SECONDS


def repair_item(key, models, L, d, en_title, en_html):
    d["html"] = sync_labels(en_html, d["html"], L)
    log = d.setdefault("log", [])
    cur, fails = correct(key, models, L, d, checks(en_html, d["html"], en_title, d["title"]), en_title, en_html, log, 1)
    log.append("repair passed" if not fails else f"repair still failing: {fails}")
    d.update(title=cur["title"].strip(), description=cur["description"].strip(), html=cur["html"], checks=fails,
             status="ok" if not fails else "needs_attention", repairs=d.get("repairs", 0) + 1, translated_at=now())
    return d


LIST_SCHEMA = {"type": "ARRAY", "items": {"type": "STRING"}}


def translate_cards(key, models, L, cards, sig, old, save):
    """The Insights page cards: only the texts go to Gemini, in short lists; the HTML is put together here.
    Finished texts are kept in "strings", so a new card costs one short call, not the whole page."""
    lang = LANG[L]; memo = dict((old or {}).get("strings") or {}); log = []
    cards = localise(cards, L)
    fixed = {LABELS[L]["read"], LABELS[L]["all"], LABELS[L]["top"]}
    parts = re.split(r"(<[^>]+>)", cards)
    key_of = lambda x: re.sub(r"\s+", " ", H.unescape(x)).strip()
    need = lambda k: bool(re.search(r"[A-Za-z]{2}", k)) and k not in fixed and not k.endswith(LABELS[L]["min"])
    texts = [key_of(p) for p in parts if not p.startswith("<")]
    attrs = [key_of(m) for m in re.findall(r'(?:aria-label|title|alt)="([^"]+)"', cards)]
    todo = [k for k in dict.fromkeys(texts + attrs) if need(k) and k not in memo]

    def build(stopped=False):
        def put(p):
            k = key_of(p)
            if not need(k) or k not in memo:
                return p
            return p[:len(p) - len(p.lstrip())] + H.escape(memo[k], quote=False) + p[len(p.rstrip()):]
        out = "".join(p if p.startswith("<") else put(p) for p in parts)
        out = re.sub(r'(aria-label|title|alt)="([^"]+)"', lambda m: f'{m[1]}="{H.escape(memo.get(key_of(m[2]), H.unescape(m[2])))}"', out)
        fails = checks(cards, out, "Insights", "Insights")
        missing = sum(1 for k in dict.fromkeys(texts + attrs) if need(k) and k not in memo)
        if missing:
            fails.append(f"{missing} texts not translated yet")
        d = {"slug": "_index", "lang": L, "title": "Insights", "description": "", "html": out, "status": "ok" if not fails else "needs_attention",
             "checks": fails, "log": log, "validator_issues": [], "translated_at": now(), "source_sig": sig, "strings": memo}
        if not stopped:
            d["last_attempt"] = now()
        save(d); return d

    def good(en, tr):
        num = lambda x: sorted(re.findall(r"\d+", x))
        if en == tr.strip() and len(en.split()) >= 5 and re.search(r"\b(the|and|for|to|of|from|with|what|how|your|in|on|that|a|is|are)\b", en):
            return False                                                       # still English: ask again next time
        return bool(tr.strip()) and num(en) == num(tr) and all(n in tr for n in KEEP if n in en) and "<" not in tr and "—" not in tr

    try:
        for i in range(0, len(todo), 40):
            batch = todo[i:i + 40]
            ask = (f"Translate each text of this JSON list from British English into {lang}. They are titles and summaries of article cards on the website of "
                   f"SCAITECHS LTD, a UK IT consultancy. {REGISTER[L]}\n{GLOSSARY}\nReturn a JSON list of exactly {len(batch)} strings in the same order.\n\n")
            m, t = gemini(key, models, ask + json.dumps(batch, ensure_ascii=False), LIST_SCHEMA)
            if len(t) != len(batch):
                log.append(f"texts {i}: {len(t)} answers for {len(batch)}, skipped"); continue
            chk = (f"You are an independent senior {lang} technical editor. Each item has the English text and its {lang} translation. Correct every mistranslation, "
                   f"omission, wrong technical term or English left over. {REGISTER[L]}\n{GLOSSARY}\nReturn a JSON list of exactly {len(batch)} final {lang} strings in the same order.\n\n")
            m2, t2 = gemini(key, models, chk + json.dumps([{"en": a, "translation": b} for a, b in zip(batch, t)], ensure_ascii=False), LIST_SCHEMA)
            if len(t2) != len(batch):
                log.append(f"texts {i}: validation returned {len(t2)} for {len(batch)}, skipped"); continue
            kept = {a: b.strip() for a, b in zip(batch, t2) if good(a, b)}
            memo.update(kept); log.append(f"texts {i}-{i + len(batch) - 1}: {len(kept)} of {len(batch)} kept ({m}, {m2})")
    except Quota:
        build(stopped=True); raise
    return build()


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
    v["html"] = sync_labels(en_html, v["html"], L)
    cur, fails = correct(key, models, L, v, checks(en_html, v["html"], en_title, v["title"]), en_title, en_html, log, 2)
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
    mine = lambda slug: zlib.crc32(slug.encode()) % a.lanes == a.lane      # fixed lane per article
    if a.recheck:
        out = f"{ROOT}/web_i18n/{L}"; n_ok = 0
        left = ("General information only, not professional", "I agree to receive an email from", "Tell us where you are today")
        work = []
        for f in sorted(os.listdir(out)):
            d = json.load(open(f"{out}/{f}"))
            if d["slug"] != "_index" and mine(d["slug"]) and (d.get("status") != "ok" or any(x in d["html"] for x in left)):
                work.append((f, d))
        if work:
            load_memory(L)
        for f, d in work:
            code, page = fetch(f"/{d['slug']}")
            if code != 200:
                continue
            before = (d["html"], d.get("checks"), d.get("status"))
            was_ok = d.get("status") == "ok"
            d["html"] = sync_labels(main_of(page), d["html"], L)
            fails = checks(main_of(page), d["html"], "x", d["title"])
            if was_ok:                                                         # approved: only better wording, never downgraded
                if not fails and d["html"] != before[0]:
                    json.dump(d, open(f"{out}/{f}", "w"), ensure_ascii=False, indent=1); print(f"  {d['slug']}: English texts filled")
                continue
            d["checks"] = fails; d["status"] = "ok" if not fails else "needs_attention"; n_ok += not fails
            if before != (d["html"], d["checks"], d["status"]):               # unchanged files are left alone
                d["log"] = [x for x in d.get("log", []) if not x.startswith("recheck failing")] + ["recheck " + ("passed" if not fails else f"failing: {fails}")]
                json.dump(d, open(f"{out}/{f}", "w"), ensure_ascii=False, indent=1)
            print(f"  {d['slug']}: {d['status']} {fails if fails else ''}")
        print(f"{L}: recheck promoted {n_ok}"); return
    key = os.environ.get("GEMINI_API_KEY") or sys.exit("GEMINI_API_KEY secret is not set")
    models = [m for m in [os.environ.get("GEMINI_MODEL", "").strip()] if m] + DEFAULT_MODELS
    out = f"{ROOT}/web_i18n/{L}"; os.makedirs(out, exist_ok=True)
    _, idx = fetch("/insights")
    slugs = list(dict.fromkeys(re.findall(r'href="/(insights-[a-z0-9-]+|tips-[a-z0-9-]+)"', idx)))
    new, repair, waiting = [], [], 0
    for s in slugs:
        if not mine(s):
            continue
        f = f"{out}/{s}.json"
        old = json.load(open(f)) if os.path.exists(f) else None
        if old and old.get("status") == "ok":
            continue
        if old and recent(old):
            waiting += 1; continue
        code, _ = fetch(f"/{L}/{s}/")
        if code == 200:
            continue          # already translated by the earlier site releases
        (repair if old else new).append(s)
    todo = (new + repair)[: a.max]
    # the Insights page cards: re-translated whenever the English cards change
    cards = re.search(r'<section class="band" id="articles">.*?</section>', idx, re.S).group(0)
    sig = __import__("hashlib").sha256(re.sub(r"\s+", " ", cards).encode()).hexdigest()[:16]
    fi = f"{out}/_index.json"
    old_idx = json.load(open(fi)) if os.path.exists(fi) else {}
    need_index = a.lane == 0 and (old_idx.get("source_sig") != sig or (old_idx.get("status") != "ok" and not recent(old_idx)))
    print(f"{L}: {len(todo)} articles in this lane ({len(new)} new, {len(repair)} to repair, {waiting} tried today already), index {'yes' if need_index else 'up to date or tried today'}")
    done, errors = 0, 0
    def save(d):
        json.dump(d, open(f"{out}/{d['slug']}.json", "w"), ensure_ascii=False, indent=1)
    if todo and not MEMORY:
        load_memory(L)
    try:
        for s in todo:
            code, page = fetch(f"/{s}")
            if code != 200:
                print(f"  {s}: English page not reachable ({code})"); continue
            title = re.sub(r"\s*\|\s*SCAITECHS\s*$", "", H.unescape(re.search(r"<title>(.*?)</title>", page, re.S).group(1)))
            f = f"{out}/{s}.json"
            old = json.load(open(f)) if os.path.exists(f) else None
            try:
                if old and old.get("repairs", 0) < REPAIRS:
                    res = repair_item(key, models, L, old, title, main_of(page))
                else:
                    res = translate_item(key, models, L, s, title, meta(page, "description"), main_of(page), [])
            except RuntimeError as e:                                         # one bad answer must not stop the lane
                errors += 1; print(f"  {s}: error, next article ({str(e)[:200]})"); continue
            res["last_attempt"] = now()
            save(res); done += 1
            print(f"  {s}: {res['status']} {res['checks'] if res['checks'] else ''}")
        if need_index:
            try:
                res = translate_cards(key, models, L, cards, sig, old_idx, save); done += 1
                print(f"  _index: {res['status']} {res['checks'] if res['checks'] else ''}")
            except RuntimeError as e:
                errors += 1; print(f"  _index: error ({str(e)[:200]})")
    except Quota as e:
        print(f"Gemini free quota used up ({e}); {done} items done, the rest continue after the reset")
        sys.exit(QUOTA_EXIT if done == 0 else 0)
    if errors and not done:
        sys.exit(1)


if __name__ == "__main__":
    main()
