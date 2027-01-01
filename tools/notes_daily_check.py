#!/usr/bin/env python3
"""Daily check of the AI notes and the protection line on everything that is public. v1.0, 1 January 2027. Reads only, no AI.

The sentences come from data/legal_notes.json through tools/legal_notes.py; none of them is written here.
  pages      every address in the site maps: see the functions under "PAGE CHECKS"
  downloads  every PDF, Excel, Word, PowerPoint and ZIP linked from those pages: see "FILE CHECKS". A file is read when it is new,
             when it changed (ETag, or length when there is no ETag), when the wording changed, and SAMPLE old ones in turn every day
  videos     presenter videos on the pages must be in data/presenter_videos.json: {"allowed": ["NAME.mp4"], "not_allowed": ["OLD.mp4"]}
             ("not_allowed" is optional: names that may not be on any page, whatever they look like). Names only, no video is opened
  youtube    status/youtube_notes_check.json as tools/youtube_notes.py wrote it; YouTube is not asked
Results: status/notes_check.json (totals and at most 200 exceptions) and status/notes_check_state.json (what each file looked like).
Exit code 1 = a real exception, or a check that could not run. A check that could not run is never "passed". Only the missing YouTube
file does not turn the job red, because that reading is started by hand: it is shown as NOT RUN with a warning.

A NEW MISTAKE BECOMES A NEW TEST in two steps, nothing else to change:
  1. here, one function under PAGE CHECKS or FILE CHECKS that yields one plain sentence for each fault it finds:
         @page_check("Short name of the mistake")
         def my_mistake(page):
             if "the wrong thing" in page.text: yield "what is wrong, in plain words"
  2. in tests/test_notes_daily_check.py, one wrong example under the same function name in BAD_PAGES (or BAD_FILES).
     The tests stop when a check has no wrong example, or does not catch it, or also complains about the good page.

usage: python3 tools/notes_daily_check.py [--base http://127.0.0.1:8000] [--root FOLDER] [--rate 10] [--minutes 11]
"""
import argparse, collections, concurrent.futures as cf, datetime, gzip, hashlib, html, io, json, os, re, sys, threading, time
import urllib.error, urllib.parse, urllib.request, zipfile
from html.parser import HTMLParser

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import legal_notes as ln  # noqa: E402

VERSION = "1"                     # raise it when a FILE CHECK changes: every file is then read again
SITE = "https://www.scaitechs.com"
STORAGE = "scaitechsvideos.blob.core.windows.net"
MAPS = ("sitemap.xml", "sitemap-en.xml", "sitemap-it.xml", "sitemap-es.xml", "sitemap-fr.xml", "video-sitemap.xml")
RESULT, STATE, LIST, YOUTUBE = "status/notes_check.json", "status/notes_check_state.json", "data/presenter_videos.json", "status/youtube_notes_check.json"
WORKERS, SAMPLE, LISTED, IN_A_ROW = 4, 20, 200, 25
MAX_FILE, MAX_BYTES, YOUTUBE_DAYS = 40_000_000, 400_000_000, 8
FILES = ("pdf", "xlsx", "xlsm", "docx", "pptx", "zip")
WAITS = (3, 10)                   # seconds before the second and the third try

flat = ln._flat
PAGE_CHECKS, FILE_CHECKS = {}, {}


def page_check(title):
    return lambda f: PAGE_CHECKS.setdefault(f.__name__, (title, f))[1]


def file_check(title):
    return lambda f: FILE_CHECKS.setdefault(f.__name__, (title, f))[1]


# ================================================================ reading a page
BLOCKS = {"body", "main", "section", "header", "footer", "article", "figure", "li", "a"}
CARDS = {"article", "figure"}                                     # a note in one card says nothing about the next card
INLINE = {"a", "span", "b", "i", "em", "strong", "small", "sup", "sub", "abbr", "u", "mark", "font"}
SILENT = {"script", "style", "template", "noscript"}               # nobody reads these
VOICE_WORD = {"en": r"\bvoice", "it": r"\bvoc[ei]\b", "es": r"\b(?:voz|voces)\b", "fr": r"\bvoix\b"}
FACE = re.compile(r"(?:^|/)(ada|mei|mark)-[^/]*$")                # ada-welcome-en-v3.mp4; ADA_R01 and the like are narrated slides without a face
VIDEO = re.compile(r"""[^"'()\s<>;,]*?/([^"'()\s<>;,/&]+\.mp4)\b""", re.I)


class Block:
    def __init__(self, tag, up, hidden=False):
        self.tag, self.up, self.hidden, self.parts = tag, up, hidden, []

    def pieces(self, skip=()):
        """the texts between two tags, one by one"""
        out, todo = [], [iter(self.parts)]
        while todo:
            for x in todo[-1]:
                if isinstance(x, str): out.append(x)
                elif x.tag not in skip and not x.hidden: todo.append(iter(x.parts)); break
            else: todo.pop()
        return out

    def text(self, skip=()): return flat("".join(self.pieces(skip)))


class Page(HTMLParser):
    """url, lang (from the address), says (from the page), raw, text, footers, players [(file, block, own note, opens in the page)], pictures [(file, block)], links"""
    def __init__(self, url, raw):
        super().__init__(convert_charrefs=True)
        self.url, self.raw = url, raw
        first = urllib.parse.urlsplit(url).path.split("/")[1]
        self.lang, self.says = first if first in ln.LANGS[1:] else "en", None
        self.top = self.now = Block("body", None); self.silent = None
        self.footers, self.players, self.pictures, self.links, self._video = [], [], [], [], None
        self.feed(raw); self.close()
        self.text = self.top.text()

    def handle_starttag(self, tag, attrs):
        a = {k: v or "" for k, v in attrs}
        if self.silent: return
        if tag in SILENT: self.silent = tag; return
        if tag == "html": self.says = a.get("lang", "")[:2].lower() or None
        if tag not in INLINE: self.now.parts.append(" ")
        if tag in BLOCKS:
            b = Block(tag, self.now, "hidden" in a or bool(re.search(r"display\s*:\s*none", a.get("style", "")))); self.now.parts.append(b); self.now = b
            if tag == "footer": self.footers.append(b)
        if tag == "video" and "controls" in a: self._video = [a.get("src", "") or a.get("data-src", ""), self.now]
        elif tag == "video": self._video = None                       # silent moving background
        elif tag == "source" and self._video and not self._video[0]: self._video[0] = a.get("src", "")
        elif tag in ("button", "a", "div") and re.search(r"\.mp4(?:$|\?)", a.get("data-src") or a.get("href") or ""):
            self.players.append(((a.get("data-src") or a["href"]).split("?")[0], self.now, a.get("data-note", ""), "data-play" in a))
        elif tag == "iframe" and re.search(r"youtube|vimeo", a.get("src", "")): self.players.append((a["src"], self.now, "", False))
        elif tag == "img" and FACE.search((a.get("src") or a.get("data-src") or "").split("?")[0]): self.pictures.append(((a.get("src") or a["data-src"]).split("?")[0], self.now))
        if tag == "a" and a.get("href"): self.links.append(a["href"])

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag in BLOCKS or tag in SILENT or tag == "video": self.handle_endtag(tag)

    def handle_endtag(self, tag):
        if self.silent:
            if tag == self.silent: self.silent = None
            return
        if tag == "video" and self._video: self.players.append((self._video[0].split("?")[0], self._video[1], "", False)); self._video = None
        if tag not in INLINE: self.now.parts.append(" ")
        if tag in BLOCKS:
            b = self.now
            while b and b.tag != tag: b = b.up
            if b and b.up: self.now = b.up

    def handle_data(self, d):
        if not self.silent: self.now.parts.append(d)


def near(block, found, wide=False):
    """The note stands in the card of the player, or in the text of its section outside the other cards (wide: anywhere on the page outside cards)."""
    b = block
    while b:
        if b.tag != "a" and found([b.text(skip=CARDS)] + b.pieces(skip=CARDS)): return True
        if b.tag in ("section", "header", "main", "body") and not wide: return False
        b = b.up
    return False


def says_voice(lang):
    """The voice note of this language, or an older sentence of this language with the same meaning."""
    def one(text):
        if flat(ln.line1("voice", lang)) in text or any(flat(ln.line1(k, lang)) in text for k in ("presenter", "presenter_m")): return True
        return bool(re.search(VOICE_WORD[lang], text)) and any(re.search(VOICE_WORD[lang], s) and ln.has_line1(s, "voice", lang) for s in ln._sentences(text))
    # piece by piece as well: "First Day: Do Not Touch<span>Reel, AI-generated voice</span>" is not a denial
    return lambda texts: one(texts[0]) or any(one(flat(t)) for t in texts[1:] if len(t) > 5)


def presenter_line(name, lang):
    return flat(ln.line1("presenter_m" if FACE.search(name)[1] == "mark" else "presenter", lang))


# ================================================================ PAGE CHECKS
@page_check("Language of the page")
def page_language(page):
    if page.says != page.lang: yield f"the page says its language is {page.says}, its address says {page.lang}"


@page_check("Protection line in the footer")
def footer_line(page):
    if not page.footers: yield "the page has no footer"; return
    n = " ".join(f.text() for f in page.footers if not f.hidden).count(flat(ln.line2(page.lang)))
    if n == 0: yield f"the protection line in {page.lang} is missing in the footer"
    if n > 1: yield f"the protection line is {n} times in the footer"


@page_check("Note in the wrong language")
def other_language(page):
    for l in ln.LANGS:
        if l != page.lang:
            for what, t in [("protection line", ln.line2(l))] + [("AI note", ln.line1(k, l)) for k in ln.KINDS]:
                if flat(t) in page.text: yield f"{what} in {l} on a page in {page.lang}"; break


@page_check("Copyright twice")
def copyright_twice(page):
    if sum(f.text().count("© scaitechs ltd") for f in page.footers) > 1: yield "the copyright is more than once in the footer"


@page_check("AI note at the player")
def player_note(page):
    seen = set()
    for name, block, own, popup in page.players:
        if (name, id(block.up)) in seen: continue
        seen.add((name, id(block.up)))
        if FACE.search(name):
            line = presenter_line(name, page.lang)
            if line != flat(own) and not near(block, lambda t: line in t[0]): yield f"presenter video without the presenter note: {os.path.basename(name)}"
        else:
            voice = says_voice(page.lang)
            if not (own and voice([flat(own)])) and not near(block, voice, wide=popup): yield f"player without the AI voice note: {os.path.basename(name)}"


@page_check("AI note at a presenter picture")
def picture_note(page):
    for name, block in page.pictures:
        b = block
        while b.up and b.tag not in ("a", "figure", "article", "li", "section"): b = b.up
        text = b.text()                                            # the cover of a presenter video may carry the presenter note instead
        if flat(ln.line1("image", page.lang)) not in text and presenter_line(name, page.lang) not in text: yield f"presenter picture without the AI image note: {os.path.basename(name)}"


# ================================================================ reading a file
WORDS = {"en": "the and with from that this which for are", "it": "il della che per con sono non gli una", "es": "el los las que para con una del por", "fr": "le les des que pour avec une est dans"}


def text_language(text):
    c = collections.Counter(re.findall(r"[a-zà-ÿ]+", text.lower()))
    n = sorted(((sum(c[w] for w in v.split()), k) for k, v in WORDS.items()), reverse=True)
    return n[0][1] if n[0][0] > 15 and n[0][0] > 1.3 * n[1][0] else None


class File:
    """name, kind, places {where the line must be: text}, text (all of it), lang (None: cannot be told)"""
    def __init__(self, name, data):
        self.name, self.kind, self.places = name, name.rsplit(".", 1)[-1].lower(), {}
        self.inside = []
        getattr(self, "read_" + {"xlsm": "xlsx"}.get(self.kind, self.kind))(data)
        m = re.search(r"[_.-](EN|IT|ES|FR)(?=[_.-])", os.path.basename(name))
        own = self.text
        for l in ln.LANGS: own = own.replace(flat(ln.line2(l)), " ")
        self.lang = m[1].lower() if m else text_language(own)

    def read_pdf(self, data):
        import pymupdf
        pymupdf.TOOLS.mupdf_display_errors(False)
        with pymupdf.open("pdf", data) as d:
            if d.needs_pass or not len(d): raise ValueError("locked or empty")
            t = [flat(p.get_text()) for p in d]
        self.text = " ".join(t); self.places = {"first page": t[0], **({"last page": t[-1]} if len(t) > 1 else {})}

    def parts(self, data, pattern):
        z = zipfile.ZipFile(io.BytesIO(data))
        if sum(i.file_size for i in z.infolist()) > 10 * MAX_FILE: raise ValueError("too large when unpacked")
        return {n: z.read(n).decode("utf-8") for n in z.namelist() if re.fullmatch(pattern, n)}

    def read_docx(self, data):
        p = self.parts(data, r"word/(?:document|footer\d*)\.xml")
        t = {n: flat(html.unescape(re.sub(r"<[^>]+>", "", re.sub(r"</w:p>|<w:(?:br|tab)\b[^>]*>", " ", s)))) for n, s in p.items()}
        self.text = t["word/document.xml"]; self.places = {"page footer": " ".join(s for n, s in t.items() if "footer" in n)}

    def read_pptx(self, data):
        p = self.parts(data, r"ppt/slides/slide\d+\.xml")
        t = {n: flat(html.unescape(re.sub(r"<[^>]+>", "", s.replace("</a:p>", " ")))) for n, s in p.items()}
        self.text = " ".join(t.values()); self.places = {os.path.basename(n)[:-4]: s for n, s in t.items()}

    def read_xlsx(self, data):
        p = self.parts(data, r"xl/(?:worksheets/[^/]+|sharedStrings)\.xml")
        words = lambda s: html.unescape("".join(re.findall(r"<t\b[^>/]*>([^<]*)</t>", s)))
        shared = [words(s) for s in re.findall(r"<si>(.*?)</si>|<si/>", p.pop("xl/sharedStrings.xml", ""), re.S)]
        sheets, foot = [], []
        for s in p.values():
            cells = []
            for a, v in re.findall(r"<c\b([^>]*?)(?<!/)>(.*?)</c>", s, re.S):
                i = re.search(r"<v>(\d+)</v>", v)
                cells.append(shared[int(i[1])] if 't="s"' in a and i else words(v) if "<is>" in v else "")
            sheets.append(flat(" ".join(c for c in cells if c)))
            for f in re.findall(r"<(?:odd|even|first)Footer\b[^>]*>(.*?)</", s, re.S):
                foot.append(flat(re.sub(r'&(?:"[^"]*"|K[0-9A-Fa-f]{6}|\d+|[A-Z])', " ", html.unescape(f).replace("&&", "\0")).replace("\0", "&")))
        self.text = " ".join(sheets); self.places = {"page footer or on a sheet": " | ".join(foot[:1] + sheets)}

    def read_zip(self, data):
        z = zipfile.ZipFile(io.BytesIO(data)); notes = [i for i in z.infolist() if i.filename.lower().endswith(".txt") and i.file_size < 1e6]
        if sum(i.file_size for i in z.infolist()) > 10 * MAX_FILE: raise ValueError("too large when unpacked")
        self.places = {"text file of the ZIP": " ".join(flat(z.read(i).decode("utf-8", "replace")) for i in notes)}
        self.inside = [File(i.filename, z.read(i)) for i in z.infolist() if i.filename.rsplit(".", 1)[-1].lower() in FILES[:-1]]
        self.text = " ".join([self.places["text file of the ZIP"]] + [f.text for f in self.inside])


# ================================================================ FILE CHECKS
@file_check("Protection line in a download")
def file_line(f):
    for where, text in f.places.items():
        got = [l for l in ln.LANGS if flat(ln.line2(l)) in text]
        if not got: yield f"the protection line is missing: {where}"
        elif f.lang and f.lang not in got: yield f"the protection line is in {got[0]}, the file is in {f.lang}: {where}"
        elif len(got) > 1: yield f"the protection line is in {len(got)} languages: {where}"
        elif f.kind in ("pdf", "docx", "pptx") and f.kind != "docx" and text.count(flat(ln.line2(got[0]))) > 1: yield f"the protection line is there more than once: {where}"
    for x in f.inside:
        for p in file_line(x): yield f"{x.name}: {p}"


# ================================================================ getting things, politely
class Away(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, new):
        if urllib.parse.urlsplit(new).netloc not in self.hosts: raise urllib.error.HTTPError(new, 599, "leaves the site", headers, fp)
        return super().redirect_request(req, fp, code, msg, headers, new)


class Web:
    def __init__(self, base, rate, seconds):
        self.base, self.gap, self.end = base.rstrip("/"), 1 / rate, time.monotonic() + seconds
        self.lock, self.next, self.bytes, self.asked, self.failed = threading.Lock(), 0.0, 0, 0, 0
        h = Away(); h.hosts = {urllib.parse.urlsplit(self.base).netloc, STORAGE}
        self.open = urllib.request.build_opener(h).open

    def stopped(self):
        return "the time of this run is over" if time.monotonic() > self.end else "the site stopped answering" if self.failed >= IN_A_ROW else ""

    def get(self, path, old=None, limit=MAX_FILE):
        """(status, key, body). status 304: not changed since old = {"etag", "length"}. Status 0: no answer, the reason is in key."""
        head = {"User-Agent": "Mozilla/5.0 (SCAITECHS notes check)", "Accept-Encoding": "gzip"}
        if old and old.get("etag"): head["If-None-Match"] = old["etag"]
        res = (0, self.stopped(), b"")
        for wait in (0,) + WAITS:
            if self.stopped(): return 0, self.stopped(), b""
            time.sleep(wait)
            with self.lock:
                t = max(self.next, time.monotonic()); self.next = t + self.gap; self.asked += 1
            time.sleep(max(0, t - time.monotonic()))
            try:
                with self.open(urllib.request.Request(self.base + path, headers=head), timeout=40) as r:
                    key = {"etag": r.headers.get("ETag") or "", "length": r.headers.get("Content-Length") or ""}
                    if old and (key["etag"] == old.get("etag") if key["etag"] else key["length"] and key["length"] == old.get("length")):
                        self.failed = 0; return 304, old, b""               # not read: the connection is closed here
                    body = r.read(limit + 1)
                    if len(body) > limit: raise ValueError("too large")
                    with self.lock: self.bytes += len(body); self.failed = 0
                    if r.headers.get("Content-Encoding") == "gzip": body = gzip.decompress(body)
                    return r.status, key, body
            except urllib.error.HTTPError as e:
                if e.code == 304 and old: self.failed = 0; return 304, old, b""
                res = (e.code, e.msg, b"")
                if e.code != 429 and e.code < 500 or e.code == 599: self.failed = 0; return res
            except Exception as e:
                res = (0, type(e).__name__, b"")
        with self.lock: self.failed += 1
        return res

    def each(self, jobs):
        """jobs: [(path, old)]; gives (path, answer) in small groups, so that files wait on disk of the sender and not in our memory"""
        with cf.ThreadPoolExecutor(WORKERS) as ex:
            for i in range(0, len(jobs), 40):
                yield from zip((p for p, _ in jobs[i:i + 40]), ex.map(lambda j: self.get(*j), jobs[i:i + 40]))


# ================================================================ the run
def load(path, default):
    try:
        with open(path, encoding="utf-8") as f: return json.load(f)
    except (OSError, ValueError): return default


class Run:
    def __init__(self, base, root, rate, minutes):
        self.web, self.root, self.found, self.parts = Web(base, rate, minutes * 60), root, [], {}
        self.links, self.videos, self.today = {}, {}, datetime.datetime.now(datetime.timezone.utc)
        self.state = load(self.at(STATE), {}); self.before = load(self.at(RESULT), {})
        if not isinstance(self.state, dict) or not isinstance(self.state.get("files"), dict): self.state = {"files": {}}

    def at(self, rel): return os.path.join(self.root, rel)

    def bad(self, part, rule, where, what): self.found.append({"part": part, "rule": rule, "where": where, "what": what})

    def part(self, name, fn):
        p = self.parts[name] = {"state": "not run", "total": 0, "checked": 0, "passed": 0}; n = len(self.found)
        try: fn(p)
        except Exception as e: p["why"] = f"{type(e).__name__}: {e}"[:200]
        if "why" in p: p["state"] = "not run"; self.bad(name, "Check could not run", name, p["why"])
        elif p["checked"] < p["total"]: p["state"] = "failed"; self.bad(name, "Not checked", name, f"{p['total'] - p['checked']} of {p['total']} could not be checked")
        else: p["state"] = "failed" if len(self.found) > n else "passed"
        p["exceptions"] = len(self.found) - n

    def judge(self, part, where, checks, thing):
        ok = True
        for title, f in checks.values():
            for what in dict.fromkeys(f(thing)): self.bad(part, title, where, what); ok = False
        return ok

    def note_videos(self, raw, where):
        for name in VIDEO.findall(raw): self.videos.setdefault(name, where)

    def pages(self, p):
        urls = {}
        for m in MAPS:
            code, why, body = self.web.get("/" + m)
            if code != 200: self.bad("pages", "Site map", "/" + m, f"does not open ({code or why})"); continue
            body = body.decode("utf-8", "replace"); self.note_videos(body, "/" + m); n = 0
            for u in re.findall(r"<loc>\s*(.*?)\s*</loc>", body):
                u = html.unescape(u)
                if u.startswith(SITE + "/"): urls[u[len(SITE):].split("#")[0]] = m; n += 1
                else: self.bad("pages", "Site map", "/" + m, f"address outside the site: {u[:120]}")
            if not n: self.bad("pages", "Site map", "/" + m, "has no pages")
        if not urls: raise RuntimeError("no site map could be read: the site does not answer")
        p["total"] = len(urls); last = (self.before.get("parts") or {}).get("pages", {}).get("total") or 0
        if len(urls) < 0.8 * last: self.bad("pages", "Site map", "/sitemap.xml", f"only {len(urls)} pages, {last} at the last check")
        p["by_language"] = {l: [0, 0] for l in ln.LANGS}
        for path, (code, why, body) in self.web.each([(u, None) for u in sorted(urls)]):
            if code != 200:
                if not self.web.stopped(): self.bad("pages", "Page does not open", path, f"answer {code or why}")
                continue
            raw = body.decode("utf-8", "replace"); page = Page(path, raw); ok = self.judge("pages", path, PAGE_CHECKS, page)
            p["checked"] += 1; p["passed"] += ok; c = p["by_language"][page.lang]; c[0] += ok; c[1] += 1
            self.note_videos(raw, path)
            for h in page.links:
                u = urllib.parse.urlsplit(urllib.parse.urljoin(SITE + path, h.strip()))
                if u.netloc in ("www.scaitechs.com", "scaitechs.com", STORAGE) and u.path.rsplit(".", 1)[-1].lower() in FILES:
                    self.links.setdefault(u.path if u.netloc != STORAGE else "//" + STORAGE + u.path, path)
        if self.web.stopped(): p["stopped"] = self.web.stopped()

    def downloads(self, p):
        if not self.parts["pages"]["checked"]: raise RuntimeError("no page could be read, so the downloads are not known")
        import pymupdf  # noqa: F401  (missing: the check could not run)
        old, new = self.state["files"], {}; self.state["files"] = new
        rule = hashlib.sha256((VERSION + "".join(ln.line2(l) for l in ln.LANGS)).encode()).hexdigest()[:12]
        known = sorted((u for u in self.links if old.get(u, {}).get("rule") == rule), key=lambda u: (old[u]["checked"], u)); again = set(known[:SAMPLE])
        p.update(total=len(self.links), read=0, unchanged=0, language_not_known=0)
        jobs = [(u, old[u] if u in known and u not in again else None) for u in sorted(self.links)]
        for u, (code, key, body) in self.web.each([j for j in jobs if not j[0].startswith("//")]):
            if code == 304: new[u] = old[u]; p["unchanged"] += 1
            elif code != 200:
                if u in old: new[u] = old[u]
                if not self.web.stopped(): self.bad("downloads", "Download does not open", u, f"answer {code or key} (on {self.links[u]})")
                continue
            else:
                f = File.__new__(File); faults = []
                try:
                    f.__init__(u, body)
                    for title, c in FILE_CHECKS.values(): faults += [[title, w] for w in dict.fromkeys(c(f))]
                    unknown = not f.lang
                except Exception as e: faults, unknown = [["Download cannot be read", f"{type(e).__name__}: {e}"[:160]]], False
                new[u] = {**key, "rule": rule, "checked": self.today.strftime("%Y-%m-%d"), "bad": faults, **({"language_not_known": True} if unknown else {})}; p["read"] += 1
            p["checked"] += 1; p["passed"] += not new[u]["bad"]; p["language_not_known"] += bool(new[u].get("language_not_known"))
            for title, w in new[u]["bad"]: self.bad("downloads", title, u, w)
            if self.web.bytes > MAX_BYTES: p["stopped"] = "traffic limit of one run reached, the rest is read in the next run"; break
        for u in old:
            if u in self.links and u not in new: new[u] = old[u]

    def presenter_videos(self, p):
        if not self.parts["pages"]["checked"]: raise RuntimeError("no page could be read, so the videos are not known")
        d = json.load(open(self.at(LIST), encoding="utf-8")) if os.path.exists(self.at(LIST)) else None
        if not d or not d.get("allowed"): raise RuntimeError(f"{LIST} with the labelled presenter videos is missing or empty")
        allowed, never = ({os.path.basename(n) for n in d.get(k) or []} for k in ("allowed", "not_allowed"))
        names = {n for n in self.videos if FACE.search(n) or n in never or n in allowed}
        if not names: raise RuntimeError("no presenter video found on the pages: this check has nothing to look at")
        p["total"] = p["checked"] = len(names)
        for n in sorted(names):
            if n in never or n not in allowed: self.bad("videos", "Presenter video without the label", n, f"not one of the labelled versions (on {self.videos[n]})")
            else: p["passed"] += 1

    def youtube(self, p):
        if not os.path.exists(self.at(YOUTUBE)):
            p["missing"] = f"{YOUTUBE} is not there yet: start the workflow youtube_notes.yml with check"; return
        d = json.load(open(self.at(YOUTUBE), encoding="utf-8")); p.update(read_at=d["read_at"], not_known=0)
        age = self.today - datetime.datetime.fromisoformat(d["read_at"].replace("Z", "+00:00"))
        if age.days > YOUTUBE_DAYS: self.bad("youtube", "Reading too old", YOUTUBE, f"{age.days} days old: start youtube_notes.yml with check")
        for ch in ln.LANGS:
            c = d["channels"].get(ch) or {}
            if not c.get("read") or not c.get("complete"): self.bad("youtube", "Channel not read", ch, c.get("reason") or "not read completely")
        p["total"] = p["checked"] = len(d["public"])
        # 1 Jan 2027: while the daily notes job works through its list, what is still to do is counted, not reported as a fault
        busy = self.notes_job_busy()
        for v in d["public"]:
            w = "https://youtu.be/" + v["id"]; n = len(self.found)
            if busy and v["kind"] != "not known" and (not v["line2"] or v["line1"] == "no"): p["still_to_do"] = p.get("still_to_do", 0) + 1; continue
            if not v["line2"]: self.bad("youtube", "Protection line in the description", w, "missing")
            if v["kind"] == "not known": p["not_known"] += 1
            elif v["kind"] != "none" and v["line1"] == "no": self.bad("youtube", "AI note in the description", w, "missing")
            p["passed"] += len(self.found) == n and v["kind"] != "not known"

    def notes_job_busy(self):
        """True only until the end date of the pause file, and only while the job has not finished its list. A damaged file means no."""
        try:
            until = json.load(open(self.at("status/youtube_captions_pause.json"), encoding="utf-8"))["until"]
            s = self.at("status/youtube_notes_state.json"); done = os.path.exists(s) and json.load(open(s, encoding="utf-8")).get("finished")
            return self.today < datetime.datetime.fromisoformat(until.replace("Z", "+00:00")) and not done
        except (OSError, ValueError, KeyError, TypeError, AttributeError): return False

    def finish(self):
        sig = lambda x: hashlib.sha256("|".join((x["part"], x["rule"], x["where"], re.sub(r"\d+ days| \(on .*", "", x["what"]))).encode()).hexdigest()[:10]
        seen = set(self.state.get("known") or []); groups = collections.OrderedDict()
        for x in self.found: x["new"] = sig(x) not in seen; groups.setdefault(x["rule"], []).append(x)
        for g in groups.values(): g.sort(key=lambda x: not x["new"])
        show, k = [], 0                                         # one of each kind in turn, so that one frequent fault does not hide the others
        while len(show) < min(LISTED, len(self.found)):
            show += [g[k] for g in groups.values() if k < len(g)]; k += 1
        missing = self.parts["youtube"].get("missing")
        res = {"_note": "Written by tools/notes_daily_check.py every day. Exceptions only; at most 200 are listed, new ones first.",
               "checked_at": self.today.strftime("%Y-%m-%dT%H:%M:%SZ"), "wording": ln.data().get("version") if self.wording else None, "ok": not self.found,
               "complete": not missing and all(p["state"] != "not run" for p in self.parts.values()),
               "exceptions": len(self.found), "new_exceptions": sum(x["new"] for x in self.found), "by_rule": {r: len(g) for r, g in groups.items()},
               "parts": self.parts, "requests": self.web.asked, "megabytes": round(self.web.bytes / 1e6, 1), "listed": show[:LISTED]}
        self.state["known"] = sorted({sig(x) for x in self.found})
        os.makedirs(self.at("status"), exist_ok=True)
        s = ",\n".join(f"{json.dumps(k)}: {json.dumps(v, ensure_ascii=False)}" for k, v in sorted(self.state["files"].items()))
        self.write(STATE, '{"_note": "Memory of tools/notes_daily_check.py: one line for each download.",\n"known": ' + json.dumps(self.state["known"]) + ',\n"files": {\n' + s + "\n}}\n")
        self.write(RESULT, json.dumps(res, indent=1, ensure_ascii=False) + "\n")
        return res

    def write(self, rel, text):
        with open(self.at(rel) + ".tmp", "w", encoding="utf-8") as f: f.write(text)
        os.replace(self.at(rel) + ".tmp", self.at(rel))

    def go(self):
        self.wording = False
        def words(p): ln.data(); self.wording = True; p.update(total=1, checked=1, passed=1)
        self.part("wording", words)
        def need(f):
            def g(p):
                if not self.wording: raise RuntimeError("the wording file cannot be read")
                f(p)
            return g
        for name, f in (("pages", self.pages), ("downloads", self.downloads), ("videos", self.presenter_videos), ("youtube", self.youtube)): self.part(name, need(f))
        if self.parts["youtube"].get("missing"): self.parts["youtube"]["state"] = "not run"
        return self.finish()


def summary(r):
    cell = lambda s: str(s).replace("|", "/").replace("\n", " ").replace("<", "‹").replace("`", "'")
    head = "All passed" if r["ok"] and r["complete"] else "No exceptions, but not everything could be checked" if r["ok"] else f"{r['exceptions']} exceptions, {r['new_exceptions']} of them new"
    out = ["### AI notes and protection line: " + head, "", "| Part | Result | Passed | Checked | Total |", "|---|---|---|---|---|"]
    out += [f"| {n} | {p['state'].upper() if p['state'] != 'passed' else 'passed'} | {p['passed']} | {p['checked']} | {p['total']} |" for n, p in r["parts"].items()]
    out += ["", f"{r['requests']} requests, {r['megabytes']} MB."]
    if r["parts"]["youtube"].get("missing"): out += ["", "YouTube NOT RUN: " + r["parts"]["youtube"]["missing"]]
    for rule, n in r["by_rule"].items():
        out += ["", f"**{rule}: {n}**"] + [f"- {'NEW ' if x['new'] else ''}{cell(x['where'])}: {cell(x['what'])}" for x in [x for x in r["listed"] if x["rule"] == rule][:5]]
    return out + (["", "The list is in status/notes_check.json."] if r["exceptions"] else [])


def main(argv=None):
    a = argparse.ArgumentParser(); a.add_argument("--base", default=SITE); a.add_argument("--root", default=ln.ROOT)
    a.add_argument("--rate", type=float, default=10); a.add_argument("--minutes", type=float, default=11); a = a.parse_args(argv)
    r = Run(a.base, a.root, a.rate, a.minutes).go(); out = summary(r)
    print("\n".join(out))
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as f: f.write("\n".join(out) + "\n")
    if r["parts"]["youtube"].get("missing"): print("::warning::YouTube descriptions NOT checked: " + r["parts"]["youtube"]["missing"])
    if not r["ok"]: print(f"::error::AI notes check: {r['exceptions']} exceptions, {r['new_exceptions']} new: " + "; ".join(f"{k}: {n}" for k, n in r["by_rule"].items()))
    return 0 if r["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
