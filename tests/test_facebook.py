#!/usr/bin/env python3
"""Offline tests of the Facebook tools with an invented Graph API. Run: python3 -m pytest tests/test_facebook.py"""
import copy, json, os, re, subprocess, sys, time
import pytest, requests

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import facebook_queue as fq  # noqa: E402
import facebook_reels as fr  # noqa: E402
import legal_notes as ln  # noqa: E402

TOKEN, PAGE = "SECRET-TOKEN-VALUE", "12345"


class Answer:
    def __init__(self, body, code=200, headers=None):
        self.body, self.status_code, self.headers = body, code, headers or {}

    def json(self):
        if self.body is None:
            raise ValueError("no json")
        return self.body


class Graph:
    """Remembers every call; fail = {part of the address or 'finish': answer or exception}."""
    def __init__(self, path):
        self.calls, self.public, self.fail, self.seen, self.path = [], [], {}, [], path
        self.me = {"id": PAGE, "name": "Scaitechs LTD"}

    def request(self, method, url, headers=None, **kw):
        assert TOKEN not in url and TOKEN not in json.dumps([kw.get("params"), kw.get("data")])
        assert headers["Authorization"] == f"OAuth {TOKEN}" and kw["allow_redirects"] is False
        data = kw.get("data") or {}
        step = "finish" if data.get("upload_phase") == "finish" else "start" if data.get("upload_phase") else "me" if url.endswith("/me") else \
            "transfer" if "rupload" in url else "videos" if url.endswith("/videos") else "feed" if url.endswith("/feed") else "status"
        self.calls.append(step)
        if step in ("finish", "videos", "feed"):
            self.seen.append(json.load(open(self.path)))         # the record as it is before the item goes public
        f = self.fail.get(step)
        if isinstance(f, list):
            f = f.pop(0) if f else None
        if isinstance(f, Exception):
            raise f
        if f:
            return f
        if step in ("finish", "videos", "feed"):
            self.public.append(data.get("description") or data.get("message"))
        return Answer({"me": self.me, "start": {"video_id": f"v{len(self.calls)}"}, "transfer": {"success": True}, "finish": {"success": True},
                       "videos": {"id": f"v{len(self.calls)}"}, "feed": {"id": "p1"},
                       "status": {"status": {"video_status": "ready", "publishing_phase": {"status": "complete"}}}}[step])


def error(code, status=400, message="no " + TOKEN):
    return Answer({"error": {"code": code, "message": message}}, status)


@pytest.fixture
def fb(tmp_path, monkeypatch):
    q = [{"id": f"C{n}", "type": "reel" if n % 2 else "video", "title": f"Title {n}", "text": f"Text {n}", "video": f"https://x/{n}.mp4"} for n in range(40)]
    links = [{"id": f"LINK_{n}", "type": "link", "title": f"L{n}", "text": f"Link {n}", "link": f"https://x/{n}"} for n in range(3)]
    for n, d in (("q", q), ("p", {}), ("l", links)):
        (tmp_path / f"{n}.json").write_text(json.dumps(d))
    g = Graph(tmp_path / "p.json")
    monkeypatch.setattr(requests, "request", g.request)
    monkeypatch.setattr(requests, "head", lambda u, **k: Answer(None, 200, {"Content-Type": "video/mp4"}))
    monkeypatch.setattr(time, "sleep", lambda s: None)
    monkeypatch.setenv("FB_PAGE_ID", PAGE); monkeypatch.setenv("FB_PAGE_TOKEN", TOKEN)
    monkeypatch.delenv("FB_LINKS_PER_MONTH", raising=False); monkeypatch.delenv("FB_RECORD_PUSH", raising=False)
    g.run = lambda *a: fr.main([str(tmp_path / "q.json"), str(tmp_path / "p.json"), "--links", str(tmp_path / "l.json"), *(a or ("--publish",))])
    g.record = lambda: json.load(open(tmp_path / "p.json"))
    g.write = lambda d: (tmp_path / "p.json").write_text(json.dumps(d))
    return g


def old(n, days=2, kind="reel"):
    return {f"OLD{i}": {"type": kind, "state": "complete", "at": int(time.time() - days * 86400)} for i in range(n)}


def test_waits_for_approval(fb, monkeypatch, capsys):
    monkeypatch.delenv("FB_PAGE_TOKEN")
    assert fb.run() == 0 and fb.calls == [] and "Waiting for the Facebook approval" in capsys.readouterr().out


def test_first_run_posts_one_then_ten_a_day(fb):
    assert fb.run() == 0 and len(fb.public) == 1
    fb.run()                                    # same day: 9 more, never above 10
    assert len(fb.public) == 10
    fb.run(); assert len(fb.public) == 10
    fb.write({k: {**v, "at": v["at"] - 86400} for k, v in fb.record().items()})
    fb.run(); assert len(fb.public) == 20
    assert len(set(fb.public)) == 20            # no item twice


def test_first_ever_unclear_answer_does_not_open_the_second_on_the_same_day(fb):
    fb.fail["videos"] = requests.Timeout()
    assert fb.run() == 1 and fb.run() == 0 and fb.record()["C0"]["state"] == "unknown" and fb.calls.count("videos") == 1


def test_rolling_cap_of_thirty(fb):
    now = 1_800_000_000 - 1_800_000_000 % 86400 + 3600                                        # 01:00 UTC
    fb.write({f"O{i}": {"type": "reel", "state": "complete", "at": now - 7200} for i in range(27)})
    assert fr.room(fr.Record(fb.path), 10, now) == 3


def test_record_is_written_before_and_after_each_item(fb):
    fb.write(old(1)); fb.run("--publish", "--count", "3")
    assert [d[f"C{n}"]["state"] for n, d in enumerate(fb.seen)] == ["sending"] * 3
    assert fb.seen[2]["C1"]["state"] == "complete" and [fb.record()[f"C{n}"]["state"] for n in range(3)] == ["complete"] * 3


@pytest.mark.parametrize("step", ["me", "start", "finish", "videos", "status"])
@pytest.mark.parametrize("code,status", [(190, 401), (200, 403), (10, 403), (368, 400), (4, 400), (32, 400), (613, 400)])
def test_stops_at_sign_in_and_limit_errors(fb, capsys, step, code, status):
    fb.write(old(1)); fb.fail[step] = error(code, status)
    assert fb.run() == 1 and fb.calls.count(step) == 1 and fb.calls[-1] == step        # failed, no second try, nothing after it
    assert TOKEN not in capsys.readouterr().out
    if step in ("finish", "videos"):
        assert ("C1" if step == "finish" else "C0") not in fb.record()                  # a clear no: it stays in the queue


@pytest.mark.parametrize("bad", [requests.ConnectionError("x"), Answer(None, 502), error(2, 500), Answer({}, 200)])
def test_unclear_answer_stops_and_is_never_sent_again(fb, bad):
    fb.write(old(1)); fb.fail["videos"] = [bad]
    assert fb.run() == 1 and fb.record()["C0"]["state"] == "unknown" and fb.calls[-1] == "videos"
    fb.run(); assert "Text 0" not in fb.public and "Text 1" in fb.public


def test_refused_video_is_left_and_two_end_the_run(fb):
    fb.write(old(1)); fb.fail["videos"] = [error(389), error(389)]
    assert fb.run() == 1 and fb.record()["C0"]["state"] == fb.record()["C2"]["state"] == "failed" and "C3" not in fb.record()


def test_processing_error_makes_the_run_fail(fb):
    fb.fail["status"] = Answer({"status": {"video_status": "error"}})
    assert fb.run() == 1 and fb.record()["C0"]["state"] == "error"


@pytest.mark.parametrize("me", [{"id": "999", "name": "Scaitechs LTD"}, {"id": PAGE, "name": "A Person"}, {}])
def test_other_token_is_refused(fb, me):
    fb.me = me
    assert fb.run() == 1 and fb.calls == ["me"] and fr.main(["--check-token"]) == 1


def test_right_token_check_only_reads(fb):
    assert fr.main(["--check-token"]) == 0 and fb.calls == ["me"]


def test_check_only_never_calls_facebook(fb):
    assert fb.run("--count", "3") == 0 and fb.calls == [] and fb.record() == {}


def test_dead_video_link_is_skipped_and_the_run_fails(fb, monkeypatch):
    fb.write(old(1)); monkeypatch.setattr(requests, "head", lambda u, **k: Answer(None, 404 if u.endswith("/0.mp4") else 200, {"Content-Type": "video/mp4"}))
    assert fb.run("--publish", "--count", "1") == 1 and fb.public == ["Text 1"] and "C0" not in fb.record()


def test_links_are_off_and_have_a_monthly_cap(fb, monkeypatch):
    fb.write(old(1)); fb.run(); assert "feed" not in fb.calls
    monkeypatch.setenv("FB_LINKS_PER_MONTH", "1")
    fb.write(old(1, 70)); fb.run(); assert fb.calls.count("feed") == 1
    fb.write({k: {**v, "at": v["at"] if k.startswith("LINK") else v["at"] - 40 * 86400} for k, v in fb.record().items()})
    fb.run(); assert fb.calls.count("feed") == 1


def test_never_a_link_first(fb, monkeypatch):
    monkeypatch.setenv("FB_LINKS_PER_MONTH", "5"); fb.run()
    assert len(fb.public) == 1 and "feed" not in fb.calls


def test_record_reaches_the_repository_before_publishing(tmp_path, fb, monkeypatch):
    git = lambda *a, **k: subprocess.run(["git", *a], check=True, capture_output=True, text=True, **k).stdout
    git("init", "-q", "--bare", "-b", "main", str(tmp_path / "far")); git("clone", "-q", str(tmp_path / "far"), str(tmp_path / "near"))
    near = tmp_path / "near"; monkeypatch.chdir(near)
    for k, v in (("user.name", "t"), ("user.email", "t@example.invalid")): git("config", k, v)
    (near / "p.json").write_text("{}"); git("add", "."); git("commit", "-qm", "a"); git("push", "-q", "origin", "HEAD:main")
    monkeypatch.setenv("FB_RECORD_PUSH", "1"); far = []
    real = fr.publish
    monkeypatch.setattr(fr, "publish", lambda *a: (far.append(json.loads(git("show", "main:p.json", cwd=tmp_path / "far"))), real(*a))[1])
    fb.path = near / "p.json"
    assert fr.main([str(tmp_path / "q.json"), "p.json", "--publish"]) == 0 and far[0]["C0"]["state"] == "sending"
    git("remote", "set-url", "origin", str(tmp_path / "gone"))
    (near / "p.json").write_text(json.dumps(old(1))); before = len(fb.public)
    assert fr.main([str(tmp_path / "q.json"), "p.json", "--publish"]) == 1 and len(fb.public) == before     # no record, no post


# ---------------- the queue ----------------
class NoDrawing:
    rows = {}
    def key(self, b): return None
    def title(self, b): return None


@pytest.fixture(scope="module")
def real():
    return fq.build(drawing=NoDrawing())


def fake(tmp_path, **change):
    """A small copy of the records."""
    url = lambda n, l="int": f"{fq.STORE}reels/{l}/{n}.mp4"
    rec = lambda n, l="int": {"mp4_status": 201, "url": url(n, l)}
    names = ["NW_001_60s_v4.0_Reel_v3.0_916", "NW_001_60s_v4.0_Reel_v3.0.1_916", "NW_374_60s_v4.0_Reel_v3.0_916", "NW_374_v4.0_Reel_v3.0_916", "TRAP_R01_60s_v4.0_Reel_v3.0_916", "ADA_R09_60s_v4.0_Reel_v3.0_916"]
    up = {n: rec(n) for n in names}; up["NW_001_60s_IT_v4.0_Reel_v3.0_916"] = rec("NW_001_60s_IT_v4.0_Reel_v3.0_916", "it")
    det = {n: {"title": "T " + n[:6], "page": fq.SITE + "insights-" + n[:6].lower(), "theme": "maximo", "description": "Words. See https://www.scaitechs.com/x now.\n\nThe voice in this video is AI-generated."} for n in names}
    det[names[4]]["not_before"] = "2999-01-01"
    files = {"uploads/reels_uploaded.json": {"uploaded": up}, "uploads/nw_clips_details.json": det, "uploads/ada_strategy_clips_details.json": {},
             "status/content_holds.json": {"holds": {"LIB_Ep374": {"base": "LIB_Ep374", "pages": []}}}, "data/presenter_videos.json": {"allowed": []},
             "web_storage/welcome.json": {"files": []}, "social/facebook_en_titles.json": {}, "social/facebook_en_blocked.json": json.load(open(f"{ROOT}/social/facebook_en_blocked.json")),
             "social/facebook_en_articles.json": {"insights-alone": {"title": "Alone", "theme": "other"}, "insights-nw_374": {"title": "Held", "theme": "other"}, "insights-java-vs-automation-scripts-maximo": {"title": "By hand", "theme": "other"}}, **change}
    for p, d in files.items():
        (tmp_path / p).parent.mkdir(parents=True, exist_ok=True); (tmp_path / p).write_text(json.dumps(d))
    return fq.build(str(tmp_path), drawing=NoDrawing())


def test_held_planned_blocked_and_other_languages_are_left_out(tmp_path):
    rows, links, out = fake(tmp_path)
    assert [r["id"] for r in rows] == ["NW_001_60s"] and rows[0]["video"].endswith("v3.0.1_916.mp4")      # newest version, one id
    assert {"NW_374_60s", "NW_374", "TRAP_R01_60s", "ADA_R09_60s"} == set(out) and [l["id"] for l in links] == ["LINK_insights-alone"]


def test_new_clip_joins_by_itself_and_a_correction_keeps_its_id(tmp_path):
    a = {r["id"] for r in fake(tmp_path)[0]}
    up = json.load(open(tmp_path / "uploads/reels_uploaded.json")); det = json.load(open(tmp_path / "uploads/nw_clips_details.json"))
    for n in ("NW_900_v4.0_Reel_v3.0_916", "NW_001_60s_v4.0_Reel_v3.0.2_916"):
        up["uploaded"][n] = {"mp4_status": 201, "url": f"{fq.STORE}reels/int/{n}.mp4"}; det[n] = copy.deepcopy(det["NW_001_60s_v4.0_Reel_v3.0_916"])
    b = {r["id"] for r in fake(tmp_path, **{"uploads/reels_uploaded.json": up, "uploads/nw_clips_details.json": det})[0]}
    assert b - a == {"NW_900"} and a <= b


def test_no_address_in_any_caption(real):
    for r in real[0]:
        assert not re.search(r"http|www|scaitechs\.com", r["text"] + r["title"], re.I) and not fq.LINK.search(r["text"] + " " + r["title"]), r["id"]


def test_every_caption_has_both_notes_once_and_is_english(real):
    for r in real[0]:
        kind = "presenter" if r["id"].startswith("PRESENTER") else ln.kind_from(r["text"])
        assert kind and ln.check(r["text"], "en", kind) == [], r["id"]
        assert "SCAITECHS website" in r["text"] and not re.search(r"\b(?:della|degli|sono|para|los|una|avec|dans|votre|les)\b", r["text"], re.I), (r["id"], r["text"])
    for l in real[1]:
        assert ln.check(l["text"], "en", None) == [] and ln.kind_from(l["text"]) is None


def test_real_queue_is_unique_and_in_the_owners_order(real):
    ids = [r["id"] for r in real[0]]; g = [fq.GROUPS.index(r["group"]) for r in real[0]]
    assert len(ids) == len(set(ids)) > 1800 and g == sorted(g) and len({r["text"] for r in real[0]}) == len(ids)
    assert all("/reels/int/" in r["video"] or "/reels/mas92/" in r["video"] or "/reels/evo/" in r["video"] or "/reels/sup/" in r["video"] or "/academy/shorts/en/" in r["video"] for r in real[0])


def test_hand_posted_links_are_not_in_the_list(real):
    blocked = json.load(open(f"{ROOT}/social/facebook_en_blocked.json"))["links"]
    assert len(blocked) == 8 and not {l["link"].split(".com/")[1] for l in real[1]} & set(blocked)
