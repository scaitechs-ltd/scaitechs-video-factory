#!/usr/bin/env python3
"""Offline tests of tools/youtube_notes.py with an invented YouTube. Run: python3 -m pytest tests/test_youtube_notes.py"""
import copy, json, os, sys
import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import legal_notes as ln  # noqa: E402
import youtube_notes as yn  # noqa: E402

EN = "How to plan the move with your team and the data for it.\n\nThe voice in this video is AI-generated. All examples are invented.\n\n#EAM #Shorts"
IT = "Come pianificare il passaggio con la squadra e i dati per il sistema, una guida.\n\n#EAM"
A, B, C = "aaaaaaaaaaa", "bbbbbbbbbbb", "ccccccccccc"


def video(vid, desc=EN, privacy="public", lang="en-GB", **status):
    return {"id": vid, "snippet": {"title": "Title " + vid[0], "description": desc, "categoryId": "28", "tags": ["x", "two words"], "channelId": yn.CHANNEL,
                                   "defaultLanguage": lang, "defaultAudioLanguage": lang},
            "status": {"privacyStatus": privacy, "embeddable": True, "license": "youtube", "publicStatsViewable": True, "selfDeclaredMadeForKids": False,
                       "uploadStatus": "processed", **status}}


class Answer:
    def __init__(self, body, code=200):
        self.body, self.status_code, self.text = body, code, json.dumps(body)

    def json(self):
        return copy.deepcopy(self.body)


class FakeYouTube:
    """Behaves like the documentation: what is not sent is cleared or reset; the setting is not shown on reading."""
    def __init__(self, *videos):
        self.v = {x["id"]: x for x in videos}; self.puts = []; self.fail = None; self.lose = None; self.synthetic = set()

    def get(self, url, params=None, **_):
        what = url.rsplit("/", 1)[1]
        if what == "channels":
            return Answer({"items": [{"id": yn.CHANNEL, "contentDetails": {"relatedPlaylists": {"uploads": "UU"}}}]})
        if what == "playlistItems":
            return Answer({"items": [{"contentDetails": {"videoId": i}} for i in self.v], "pageInfo": {"totalResults": len(self.v)}})
        return Answer({"items": [self.v[i] for i in params["id"].split(",") if i in self.v]})

    def put(self, url, params=None, json=None, **_):
        self.puts.append(json)
        if self.fail:
            return Answer({"error": {"errors": [{"reason": self.fail}]}}, 403)
        assert params["part"] == "snippet,status"
        v = self.v[json["id"]]; s, t = json["snippet"], json["status"]
        v["snippet"].update(title=s["title"], categoryId=s["categoryId"], description=s.get("description", ""), defaultAudioLanguage=s.get("defaultAudioLanguage", "en-US"))
        v["snippet"]["tags"] = s.get("tags", [])
        for k, d in (("embeddable", False), ("publicStatsViewable", False), ("license", "youtube")):
            v["status"][k] = t.get(k, d)
        if t.get("containsSyntheticMedia"):
            self.synthetic.add(json["id"])
        if self.lose:
            v["snippet"][self.lose] = []
        return Answer({**v, "status": {**v["status"], "containsSyntheticMedia": json["id"] in self.synthetic}})


@pytest.fixture
def world(tmp_path, monkeypatch):
    monkeypatch.setattr(yn.yu, "ROOT", str(tmp_path)); monkeypatch.setattr(yn, "WAIT", 0)
    monkeypatch.setattr(yn, "token", lambda ch: "tok" if ch == "en" else None); monkeypatch.delenv("GITHUB_STEP_SUMMARY", raising=False)
    (tmp_path / "uploads").mkdir(); yn.save("uploads/uploaded.json", {"uploaded": {}}); yn.yu.REPORT.clear()

    def make(*videos, lines=None):
        f = FakeYouTube(*videos); monkeypatch.setattr(yn.requests, "get", f.get); monkeypatch.setattr(yn.requests, "put", f.put)
        yn.save(yn.LIST, {"videos": lines or [{"id": v["id"], "channel": "en", "lang": "en", "kind": "voice"} for v in videos]}); return f
    return make


def both(n="50"):
    yn.main(["backup", "--confirm", "APPLY", "--max", n]); return yn.main(["apply", "--confirm", "APPLY", "--max", n])


def test_text_old_sentence_replaced_hashtags_last():
    t, _ = yn.compose(EN, "en", "voice")
    assert "The voice in this video" not in t and "All examples are invented." in t
    assert t.count(ln.line1("voice", "en")) == 1 and t.count(ln.line2("en")) == 1 and t.endswith("#EAM #Shorts")
    assert yn.compose(t, "en", "voice") == (t, [])


def test_text_presenter_in_other_words_stays_and_gets_the_note():
    old = "Hello to all.\n\nMei is an AI-generated presenter with an AI-generated voice. She is not a real person."
    t, c = yn.compose(old, "en", "presenter")
    assert t.startswith(old) and t.count(ln.line1("presenter", "en")) == 1 and c == ["AI note added", "protection line added"]


@pytest.mark.parametrize("lang", ln.LANGS)
def test_text_languages(lang):
    t, _ = yn.compose("Testo", lang, "presenter")
    assert ln.line1("presenter", lang) in t and ln.line2(lang) in t


def test_text_no_ai_gets_only_the_protection_line():
    t, _ = yn.compose("Plain text.", "en", "none")
    assert "AI-generated" not in t and ln.line2("en") in t
    with pytest.raises(yn.Hold):
        yn.compose(EN, "en", "none")


def test_text_too_long_or_forbidden_is_held():
    for bad in ("a" * 4950, "a < b"):
        with pytest.raises(yn.Hold):
            yn.compose(bad, "en", "voice")


def test_apply_keeps_everything_else_and_resumes(world):
    f = world(video(A), video(B)); before = copy.deepcopy(f.v)
    assert both("1") == 0 and len(f.puts) == 1
    s, was = f.v[A], before[A]
    for k in ("title", "categoryId", "tags", "defaultLanguage", "defaultAudioLanguage"):
        assert s["snippet"][k] == was["snippet"][k]
    assert s["status"] == was["status"] and A in f.synthetic and ln.line2("en") in s["snippet"]["description"]
    assert yn.load(yn.BACKUP, {})["videos"][A]["versions"][0]["description"] == EN
    assert both("1") == 0 and [x["id"] for x in f.puts] == [A, B]
    assert both() == 0 and len(f.puts) == 2


def test_needs_confirmation_and_list(world):
    f = world(video(A))
    with pytest.raises(SystemExit):
        yn.main(["apply", "--confirm", "yes"])
    os.remove(yn.p(yn.LIST))
    with pytest.raises(SystemExit):
        yn.main(["apply", "--confirm", "APPLY"])
    assert not f.puts


def test_no_backup_no_change(world):
    f = world(video(A)); yn.main(["apply", "--confirm", "APPLY"])
    assert not f.puts


def test_lost_field_stops_at_once(world):
    f = world(video(A), video(B)); f.lose = "tags"
    assert both() == 1 and len(f.puts) == 1


def test_three_errors_stop(world):
    f = world(*(video(x * 11) for x in "abcde")); f.fail = "forbidden"
    assert both() == 1 and len(f.puts) == 3


def test_allowance_used_up_stops_without_error(world):
    f = world(video(A), video(B)); f.fail = "quotaExceeded"
    assert both() == 0 and len(f.puts) == 1


def test_held_videos(world):
    no_licence = video(C); del no_licence["status"]["license"]
    f = world(video(A, privacy="private"), video(B, desc=IT), no_licence); both()
    assert not f.puts


def test_unlisted_is_changed_but_never_named(world, capsys):
    f = world(video(A, privacy="unlisted")); both()
    assert len(f.puts) == 1 and f.v[A]["status"]["privacyStatus"] == "unlisted"
    yn.main(["check"]); shown = capsys.readouterr().out
    for x in (yn.BACKUP, yn.STATE, yn.CHECK):
        assert A not in open(yn.p(x)).read()
    assert A not in shown and "Title a" not in shown


def test_check_changes_nothing(world):
    f = world(video(A), video(B, privacy="private")); os.remove(yn.p(yn.LIST))
    assert yn.main(["check"]) == 0 and not f.puts
    j = yn.load(yn.CHECK, {}); r = j["public"]
    assert len(r) == 1 and r[0]["line1"] == "older wording" and r[0]["line2"] is False and r[0]["setting"] == "not known"
    assert j["channels"]["en"]["counts"]["private"] == 1 and j["channels"]["it"]["read"] is False


def test_new_wording_is_applied_again(world, monkeypatch):
    f = world(video(A)); both(); d = copy.deepcopy(ln.data()); old = d["line2"]["en"]
    d["previous"] = {"line2": {"en": [old]}}; d["line2"]["en"] = old.replace("prohibited", "not allowed"); monkeypatch.setitem(ln._CACHE, ln.PATH, d)
    both(); t = f.v[A]["snippet"]["description"]
    assert len(f.puts) == 2 and "not allowed" in t and old not in t
