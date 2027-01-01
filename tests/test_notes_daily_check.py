#!/usr/bin/env python3
"""Tests of tools/notes_daily_check.py with a small web site on this machine. Run: python3 -m pytest -q tests/test_notes_daily_check.py

A new mistake of the quality register: write the check in tools/notes_daily_check.py, then put one wrong example here, under the name
of the function, in BAD_PAGES or BAD_FILES. test_every_check_has_a_wrong_example stops when the example is forgotten."""
import contextlib, gzip, hashlib, html, http.server, io, json, os, re, shutil, sys, threading, zipfile
import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import legal_notes as ln  # noqa: E402
import notes_daily_check as nc  # noqa: E402

nc.WAITS = (0, 0)
S = nc.SITE
V = "https://scaitechsvideos.blob.core.windows.net/videos"
NEW, OLD = "ada-welcome-en-v9.mp4", "ada-welcome-en-v3.mp4"


def player(name="int/FILM_v1.0.mp4", note="", tag="figure"):
    return f'<{tag}><video controls poster="/p.jpg"><source src="{V}/{name}" type="video/mp4"></video><p>A title: do not touch?<span>{note}</span></p></{tag}>'


def page(lang="en", says=None, foot=None, main=None):
    main = main if main is not None else (player(note=ln.line1("voice", lang)) + player(f"academy/x/{NEW}", ln.line1("presenter", lang)) +
        f'<a class="ap-card" href="/x"><img src="/videos/academy/x/ada-welcome-poster.jpg?v=2"><span>{ln.line1("image", lang)}</span></a>')
    foot = f"<p>{html.escape(ln.line2(lang))}</p>" if foot is None else foot
    return (f'<!doctype html><html lang="{says or lang}"><head><title>T</title></head><body><main><section><video autoplay muted><source src="/media/hero.mp4"></video>'
            f'{main}</section></main><footer><div>{foot}</div></footer></body></html>')


L2 = {l: f"<p>{ln.line2(l)}</p>" for l in ln.LANGS}
# function name: [(language of the address, wrong page)]
BAD_PAGES = {
    "page_language": [("it", page("it", says="en"))],
    "footer_line": [("en", page(foot="<p>© SCAITECHS LTD. Views are our own.</p>")),                     # without the line
                    ("it", page("it", foot=L2["en"])),                                                     # in the wrong language
                    ("fr", page("fr", foot=L2["fr"] * 2)),                                                 # twice
                    ("en", page(foot=L2["en"].replace("not responsible", "responsible"))),                 # other words
                    ("en", page(foot=f"<!-- {L2['en']} --><script>{L2['en']}</script><div hidden>x</div>")),  # there, but nobody can read it
                    ("en", page(foot="", main=L2["en"])),                                                  # not in the footer
                    ("en", "<html lang='en'><body>Nothing</body></html>")],
    "other_language": [("es", page("es", foot=L2["es"] + L2["en"])), ("it", page("it", main=player(note=ln.line1("voice", "en") + " " + ln.line1("voice", "it"))))],
    "copyright_twice": [("en", page(foot="<p>© SCAITECHS LTD. Views are our own.</p>" + L2["en"]))],
    "player_note": [("en", page(main=player())),
                    ("it", page("it", main=player(note="The voice in this video is AI-generated."))),       # older sentence, wrong language
                    ("en", page(main=player(note=ln.line1("voice", "en")) + player("int/B.mp4"))),          # only the card next to it has one
                    ("en", page(main=player(f"academy/x/{NEW}", ln.line1("voice", "en")))),                 # a presenter needs the presenter note
                    ("en", page(main=f'<a data-play="reel" href="{V}/academy/s/mei-a-en-v2.mp4" data-note="{ln.line1("voice", "en")}">x</a>')),
                    ("en", page(main=f'<button data-src="{V}/int/C.mp4">Play</button>'))],
    "picture_note": [("en", page(main='<a class="ap-card"><img src="/videos/academy/x/mei-welcome-poster.jpg?v=2"><b>Mei</b></a>'))],
}


def pdf(*texts):
    import pymupdf
    d = pymupdf.open()
    for t in texts:
        p = d.new_page(); w = pymupdf.TextWriter(p.rect); assert not w.fill_textbox((40, 40, 550, 800), t, font=pymupdf.Font("helv"), fontsize=9); w.write_text(p)
    return d.tobytes()


def package(**parts):
    b = io.BytesIO()
    with zipfile.ZipFile(b, "w") as z:
        for n, t in parts.items(): z.writestr(n.replace("__", "/") + (".txt" if n == "LEGAL_NOTE" else ".xml"), t)
    return b.getvalue()


BODY = "The plan of the work and the data that you need for it. " * 8
IT = "Il piano del lavoro e i dati che servono per la squadra, con una guida della parte. " * 8


def xlsx(foot="", cell="A plan"):
    f = html.escape(foot.replace("&", "&&"))
    return package(xl__sharedStrings=f"<sst><si><t>{html.escape(cell)}</t></si></sst>",
                   xl__worksheets__sheet1=f'<worksheet><sheetData><row r="1"><c r="A1" t="s"><v>0</v></c></row></sheetData><headerFooter><oddFooter>&amp;C&amp;6{f}\n&amp;10Page &amp;P</oddFooter></headerFooter></worksheet>')


def docx(foot, body=BODY):
    return package(word__document=f"<w:document><w:p><w:t>{body}</w:t></w:p></w:document>", word__footer1=f"<w:ftr><w:p><w:t>{html.escape(foot)}</w:t></w:p></w:ftr>")


def two_rows(lang): a = ln.line2(lang).split(" "); return " ".join(a[:20]) + "\n" + " ".join(a[20:])


GOOD_FILES = {"a_v1.0.pdf": pdf(BODY + ln.line2("en"), BODY, BODY + two_rows("en")), "b_IT_v1.0.pdf": pdf(ln.line2("it")), "c.xlsx": xlsx(two_rows("en")),
              "d.xlsx": xlsx(cell=ln.line2("en")), "e.docx": docx(ln.line2("fr"), "x"), "f.zip": package(LEGAL_NOTE=ln.line2("en"))}
BAD_FILES = {"file_line": {"a.pdf": pdf(ln.line2("en"), BODY), "b.pdf": pdf(BODY, ln.line2("en")), "c_IT_v1.pdf": pdf(ln.line2("en")), "d.pdf": pdf(IT + ln.line2("en")),
                           "e.pdf": pdf(ln.line2("en") + "\n" + ln.line2("en")), "f.xlsx": xlsx("Page"), "g.docx": docx("Page 1"), "h.docx": docx("", ln.line2("en")),
                           "i.zip": package(x="1")}}


# ---------------- the checks one by one
def faults(lang, raw, name): return list(nc.PAGE_CHECKS[name][1](nc.Page("/x" if lang == "en" else f"/{lang}/x/", raw)))


def test_every_check_has_a_wrong_example():
    assert set(BAD_PAGES) == set(nc.PAGE_CHECKS) and set(BAD_FILES) == set(nc.FILE_CHECKS)


@pytest.mark.parametrize("name,i", [(n, i) for n, e in BAD_PAGES.items() for i in range(len(e))])
def test_wrong_page_is_caught(name, i): assert faults(*BAD_PAGES[name][i], name)


@pytest.mark.parametrize("name", sorted(nc.PAGE_CHECKS))
@pytest.mark.parametrize("lang", ln.LANGS)
def test_good_page_is_left_alone(name, lang): assert not faults(lang, page(lang), name)


def test_notes_that_are_enough():
    voice = ln.line1("voice", "en")
    for main in (f"<p>{voice}</p>" + player(tag="div"), player(note="Reel, AI-generated voice"), player(note="Film. The voice is AI-generated."),
                 f'<p>{voice}</p></section><section><article><a data-play="film" href="{V}/int/A.mp4">x</a></article>',
                 f'<a data-play="reel" href="{V}/academy/s/mei-a-en-v2.mp4" data-note="{ln.line1("presenter", "en")}">x</a>', player("reels/ADA_R02_60s.mp4", voice)):
        assert not faults("en", page(main=main), "player_note"), main
    assert not faults("it", page("it", main=player("academy/x/mark-a-it-v1.mp4", ln.line1("presenter_m", "it"))), "player_note")
    assert faults("it", page("it", main=player("academy/x/mark-a-it-v1.mp4", ln.line1("presenter", "it"))), "player_note")


@pytest.mark.parametrize("name,i", [(n, i) for n, e in BAD_FILES.items() for i in e])
def test_wrong_file_is_caught(name, i): assert list(nc.FILE_CHECKS[name][1](nc.File(i, BAD_FILES[name][i])))


@pytest.mark.parametrize("i", sorted(GOOD_FILES))
def test_good_file_is_left_alone(i):
    for _, f in nc.FILE_CHECKS.values(): assert not list(f(nc.File(i, GOOD_FILES[i])))


# ---------------- the whole run against a web site on this machine
class World:
    def __init__(self, root):
        self.root, self.pages, self.files, self.asked, self.broken, self.etag = root, {}, {}, [], set(), True
        for l in ln.LANGS: self.pages["/" if l == "en" else f"/{l}/"] = page(l)
        self.files = {"/library/" + n: d for n, d in GOOD_FILES.items()}
        self.pages["/files"] = page(main="".join(f'<a href="{u}">get</a>' for u in self.files) + '<a href="https://example.org/x.pdf">other</a>')
        os.makedirs(root / "data"); self.put(nc.LIST, {"allowed": [NEW]})
        self.youtube(line2=True)

    def put(self, rel, d): os.makedirs((self.root / rel).parent, exist_ok=True); (self.root / rel).write_text(json.dumps(d), encoding="utf-8")

    def youtube(self, **v):
        now = nc.datetime.datetime.now(nc.datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        self.put(nc.YOUTUBE, {"read_at": now, "channels": {l: {"read": True, "complete": True} for l in ln.LANGS},
                              "public": [{"id": "aaaaaaaaaaa", "kind": "voice", "line1": "yes", "line2": True, **v}]})

    def answer(self, path, head):
        if path in self.broken: return 500, b"", {}
        if path.endswith(".xml"):
            l = path[9:11] if path.startswith("/sitemap-") else ""
            urls = [u for u in self.pages if not l or nc.Page(u, "").lang == l]
            return 200, ("<urlset>" + "".join(f"<url><loc>{S}{u}</loc></url>" for u in urls) + "</urlset>").encode(), {}
        if path in self.pages: return 200, gzip.compress(self.pages[path].encode()), {"Content-Encoding": "gzip"}
        if path in self.files:
            d = self.files[path]; tag = f'"{hashlib.md5(d).hexdigest()}"'
            if self.etag and head.get("If-None-Match") == tag: return 304, b"", {"ETag": tag}
            return 200, d, {"ETag": tag} if self.etag else {}
        return 404, b"", {}

    def run(self, *more):
        self.asked = []
        rc = nc.main(["--base", self.base, "--root", str(self.root), "--rate", "2000", *more])
        return rc, json.load(open(self.root / nc.RESULT, encoding="utf-8"))

    def asked_files(self): return [(p, c) for p, c in self.asked if p.startswith("/library/")]


@contextlib.contextmanager
def site(w):
    class H(http.server.BaseHTTPRequestHandler):
        def do_GET(self):
            code, body, head = w.answer(self.path, self.headers); w.asked.append((self.path, code)); self.send_response(code)
            for k, v in head.items(): self.send_header(k, v)
            if code != 304: self.send_header("Content-Length", str(len(body)))
            self.end_headers(); self.wfile.write(body)

        def log_message(self, *a): pass
    s = http.server.ThreadingHTTPServer(("127.0.0.1", 0), H); threading.Thread(target=s.serve_forever, daemon=True).start()
    w.base = f"http://127.0.0.1:{s.server_port}"
    try: yield w
    finally: s.shutdown(); s.server_close()


@pytest.fixture
def world(tmp_path):
    with site(World(tmp_path)) as w: yield w


def test_all_good(world):
    rc, r = world.run()
    assert rc == 0 and r["ok"] and r["complete"] and not r["listed"], r
    assert r["parts"]["pages"]["passed"] == 5 and r["parts"]["downloads"]["read"] == len(GOOD_FILES) and r["parts"]["videos"]["passed"] == 1


@pytest.mark.parametrize("foot,lang", [("", "en"), (L2["en"], "it"), (L2["es"] * 2, "es")])
def test_wrong_footer_stops_the_run(world, foot, lang):
    u = "/" if lang == "en" else f"/{lang}/"; world.pages[u] = page(lang, foot=foot); rc, r = world.run()
    assert rc == 1 and any(x["where"] == u and "footer" in x["what"] for x in r["listed"]) and r["parts"]["pages"]["passed"] == 4


def test_unreachable_site_is_never_passed(world):
    world.base = "http://127.0.0.1:1"; rc, r = world.run()
    assert rc == 1 and not r["ok"] and not r["complete"]
    assert all(r["parts"][k]["state"] == "not run" and not r["parts"][k]["passed"] for k in ("pages", "downloads", "videos"))


def test_site_that_stops_in_the_middle(world, monkeypatch):
    monkeypatch.setattr(nc, "IN_A_ROW", 3); more = {f"/p{i}" for i in range(300)}; world.pages.update({u: page() for u in more}); world.broken = set(world.pages); rc, r = world.run()
    assert rc == 1 and r["parts"]["pages"]["state"] == "failed" and r["by_rule"]["Not checked"] and len(world.asked) < 200


def test_one_page_or_map_that_does_not_open(world):
    world.broken = {"/it/", "/sitemap-fr.xml"}; rc, r = world.run()
    assert rc == 1 and {"/it/", "/sitemap-fr.xml"} <= {x["where"] for x in r["listed"]}


def test_time_is_over(world):
    rc, r = world.run("--minutes", "0"); assert rc == 1 and r["parts"]["pages"]["passed"] == 0


def test_site_maps_that_shrink(world):
    world.pages.update({f"/p{i}": page() for i in range(20)}); assert world.run()[0] == 0
    for i in range(20): del world.pages[f"/p{i}"]
    rc, r = world.run(); assert rc == 1 and "Site map" in r["by_rule"]


def test_unchanged_files_are_not_read_again(world, monkeypatch):
    monkeypatch.setattr(nc, "SAMPLE", 2); world.run(); rc, r = world.run(); p = r["parts"]["downloads"]
    assert rc == 0 and p["read"] == 2 and p["unchanged"] == len(GOOD_FILES) - 2 and sum(c == 304 for _, c in world.asked_files()) == p["unchanged"]
    world.etag = False; monkeypatch.setattr(nc, "SAMPLE", 0); os.remove(world.root / nc.STATE); world.run(); s = json.load(open(world.root / nc.STATE)); assert all(not v["etag"] for v in s["files"].values())
    assert world.run()[1]["parts"]["downloads"]["read"] == 0                     # the length decides when there is no ETag


def test_changed_file_is_read_and_a_wrong_one_stays_wrong(world, monkeypatch):
    monkeypatch.setattr(nc, "SAMPLE", 0); world.run(); world.files["/library/c.xlsx"] = BAD_FILES["file_line"]["f.xlsx"]
    rc, r = world.run(); assert rc == 1 and r["parts"]["downloads"]["read"] == 1 and r["new_exceptions"] == 1
    rc, r = world.run(); assert rc == 1 and r["parts"]["downloads"]["read"] == 0 and r["exceptions"] == 1 and r["new_exceptions"] == 0


def test_new_wording_reads_everything_again(world, monkeypatch):
    world.run(); d = json.loads(json.dumps(ln.data())); d["line2"]["en"] = d["line2"]["en"].replace("prohibited", "not allowed"); monkeypatch.setitem(ln._CACHE, ln.PATH, d)
    rc, r = world.run(); assert rc == 1 and r["parts"]["downloads"]["read"] == len(GOOD_FILES) and "/files" in {x["where"] for x in r["listed"]}


def test_file_that_is_missing_or_damaged(world):
    world.files["/library/a_v1.0.pdf"] = b"%PDF-damaged"; world.files["/library/c.xlsx"] = b"PK"; del world.files["/library/e.docx"]; rc, r = world.run()
    assert rc == 1 and {x["where"] for x in r["listed"] if x["part"] == "downloads"} >= {"/library/a_v1.0.pdf", "/library/c.xlsx", "/library/e.docx"}


def test_damaged_memory_reads_everything_again(world):
    world.run(); (world.root / nc.STATE).write_text("{broken"); assert world.run()[1]["parts"]["downloads"]["read"] == len(GOOD_FILES)


def test_presenter_video_without_label(world):
    world.pages["/"] = page(main=player(f"academy/x/{OLD}", ln.line1("presenter", "en"))); rc, r = world.run()
    assert rc == 1 and [x["where"] for x in r["listed"]] == [OLD]


def test_old_name_of_any_shape(world):
    world.put(nc.LIST, {"allowed": [NEW], "not_allowed": ["FILM_v1.0.mp4"]}); rc, r = world.run(); assert rc == 1 and r["listed"][0]["where"] == "FILM_v1.0.mp4"


def test_youtube_list_in_progress_is_no_fault(world):
    world.youtube(line2=False, line1="no"); P, S = "status/youtube_captions_pause.json", "status/youtube_notes_state.json"
    world.put(P, {"until": "2999-01-01T00:00:00Z"}); rc, r = world.run(); assert rc == 0 and r["parts"]["youtube"]["still_to_do"] == 1 and r["parts"]["youtube"]["passed"] == 0
    world.put(S, {"finished": True}); rc, r = world.run(); assert rc == 1                       # finished, and still missing = a fault
    world.put(S, {}); world.put(P, {"until": "2026-01-01T00:00:00Z"}); rc, r = world.run(); assert rc == 1   # the date is over


def test_no_list_of_labelled_videos(world):
    os.remove(world.root / nc.LIST); rc, r = world.run(); assert rc == 1 and r["parts"]["videos"]["state"] == "not run"


def test_youtube(world, capsys):
    world.youtube(line2=False, line1="no"); rc, r = world.run(); assert rc == 1 and len(r["listed"]) == 2
    world.youtube(kind="not known", line1="no"); rc, r = world.run(); assert rc == 0 and r["parts"]["youtube"]["not_known"] == 1 and r["parts"]["youtube"]["passed"] == 0
    d = json.load(open(world.root / nc.YOUTUBE)); d["read_at"] = "2026-01-01T00:00:00Z"; d["channels"]["fr"] = {"read": False, "reason": "no sign-in"}; world.put(nc.YOUTUBE, d)
    rc, r = world.run(); assert rc == 1 and {"Reading too old", "Channel not read"} == set(r["by_rule"])
    os.remove(world.root / nc.YOUTUBE); capsys.readouterr(); rc, r = world.run()
    assert rc == 0 and r["parts"]["youtube"]["state"] == "not run" and not r["complete"] and "::warning::YouTube" in capsys.readouterr().out


def test_wording_file_broken(world, monkeypatch):
    monkeypatch.setattr(ln, "PATH", str(world.root / "none.json")); rc, r = world.run(); assert rc == 1 and all(p["state"] == "not run" for p in r["parts"].values())


def test_a_check_that_breaks_is_not_passed(world, monkeypatch):
    def broken(page): raise KeyError("x")
    monkeypatch.setitem(nc.PAGE_CHECKS, "broken", ("Broken", broken)); rc, r = world.run(); assert rc == 1 and r["parts"]["pages"]["state"] == "not run"


def test_at_most_200_listed_and_every_kind_shown(world):
    world.pages.update({f"/p{i}": page(foot="") for i in range(250)}); world.pages["/it/"] = page("it", says="en"); rc, r = world.run()
    assert r["exceptions"] == 251 and len(r["listed"]) == 200 and "Language of the page" in {x["rule"] for x in r["listed"]}


def test_redirect_to_another_site_is_not_followed(world):
    real = world.answer; world.answer = lambda p, h: (302, b"", {"Location": "http://example.org/"}) if p == "/it/" else real(p, h)
    rc, r = world.run(); assert rc == 1 and any(x["where"] == "/it/" and "599" in x["what"] for x in r["listed"])


if __name__ == "__main__":
    sys.exit(pytest.main(["-q", __file__]))
