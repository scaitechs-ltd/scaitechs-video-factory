#!/usr/bin/env python3
"""Offline tests: subtitles wait while status/youtube_captions_pause.json says so and are added later; the daily notes run stops by itself.
Run: python3 -m pytest tests/test_youtube_captions_pause.py"""
import json, os, sys, time, types
import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(ROOT, "tools"), os.path.join(ROOT, "tests")]
import publish_long_v5 as lv  # noqa: E402
import translate_subtitles as ts  # noqa: E402
import youtube_meta as ym  # noqa: E402
import youtube_notes as yn  # noqa: E402
import youtube_upload as yu  # noqa: E402
import youtube_upload_direct as yd  # noqa: E402
from test_youtube_notes import A, B, both, video, world  # noqa: E402,F401

ON, OVER = "2999-01-01T00:00:00Z", "2020-01-01T00:00:00Z"


def put(root, rel, d):
    f = root / rel; f.parent.mkdir(parents=True, exist_ok=True); f.write_text(d if isinstance(d, str) else json.dumps(d))


@pytest.fixture
def repo(tmp_path, monkeypatch):
    for m in (yu, yd, lv, ts):
        monkeypatch.setattr(m, "ROOT", str(tmp_path))
    monkeypatch.setattr(yu, "STATE", str(tmp_path / "uploads" / "uploaded.json")); monkeypatch.setattr(ts, "OUT", str(tmp_path / "subtitles_i18n"))
    monkeypatch.delenv("GITHUB_STEP_SUMMARY", raising=False); yd.STOPPED.clear()
    for s in ("YT_CLIENT_ID", "YT_CLIENT_SECRET", "YT_REFRESH_TOKEN"):
        monkeypatch.setenv(s, "x")
    sent = []
    monkeypatch.setattr(yu, "access_token", lambda: "tok"); monkeypatch.setattr(yd, "captions", lambda tok, vid, path, lang, name: sent.append((vid, lang)))
    monkeypatch.setattr(yu, "upload_video", lambda *a, **k: {"id": "newvideo001", "status": {"privacyStatus": "public", "containsSyntheticMedia": True}})
    put(tmp_path, "v.mp4", "x"); put(tmp_path, "en.srt", "x"); put(tmp_path, "it.srt", "x")
    put(tmp_path, "academy/j/job.json", {"items": [{"name": n, "ai_label": True, "file": "v.mp4", "title": "T", "description": "D", "captions": [
        {"lang": "en-GB", "name": "E", "file": "en.srt"}, {"lang": "it", "name": "I", "file": "it.srt"}]} for n in ("ONE", "TWO")]})
    return tmp_path, sent


def pause(root, until, **k):
    put(root, "status/youtube_captions_pause.json", {"until": until, **k})


def rec():
    return json.load(open(yu.STATE))["uploaded"]


def test_pause_is_limited_and_never_an_error(repo):
    root, _ = repo; assert not yu.captions_paused()
    for bad in ("{", "[]", "{}", '{"until": 5}', '{"until": "tomorrow"}', '{"until": null}'):
        put(root, "status/youtube_captions_pause.json", bad); assert not yu.captions_paused()
    pause(root, OVER); assert not yu.captions_paused()
    pause(root, ON); assert yu.captions_paused()
    put(root, "status/youtube_notes_state.json", {"finished": "x"}); assert not yu.captions_paused()


def test_direct_waits_then_adds_each_language_once(repo):
    root, sent = repo; pause(root, ON); yd.main("academy/j/job.json")
    assert not sent and rec()["ONE"]["captions_waiting"] == ["en-GB", "it"] and rec()["ONE"]["captions"] is False
    assert yd.captions_waiting() == 0 and not sent
    pause(root, OVER); assert yd.captions_waiting() == 0
    assert sent == [("newvideo001", "en-GB"), ("newvideo001", "it")] * 2 and "captions_waiting" not in rec()["ONE"] and rec()["ONE"]["captions"] is True
    yd.captions_waiting(); yd.main("academy/j/job.json"); assert len(sent) == 4


def test_allowance_used_up_loses_nothing(repo, monkeypatch):
    root, sent = repo; n = [0]

    def some(tok, vid, path, lang, name):
        n[0] += 1
        if n[0] > 1:
            raise yu.StopForToday("quotaExceeded")
        sent.append(lang)
    monkeypatch.setattr(yd, "captions", some)
    with pytest.raises(SystemExit):
        yd.main("academy/j/job.json")
    assert rec()["ONE"]["captions_waiting"] == ["it"] and rec()["TWO"]["captions_waiting"] == ["en-GB", "it"]
    monkeypatch.setattr(yd, "captions", lambda tok, vid, path, lang, name: sent.append(lang)); yd.STOPPED.clear()
    assert yd.captions_waiting() == 0 and sent == ["en-GB", "it", "en-GB", "it"]


def test_catch_up_uploads_no_new_video(repo, monkeypatch):
    root, sent = repo; pause(root, OVER)
    put(root, "uploads/uploaded.json", {"uploaded": {"ONE": {"video_id": "v", "url": "u", "privacy_now": "public", "ai_label": True, "review": "direct upload, job academy/j/job.json", "captions": False, "captions_waiting": ["it"]}}})
    monkeypatch.setattr(yu, "upload_video", lambda *a, **k: pytest.fail("uploaded"))
    assert yd.captions_waiting() == 0 and sent == [("v", "it")] and list(rec()) == ["ONE"]


def test_episode_upload_keeps_its_subtitles(repo, monkeypatch):
    root, sent = repo; pause(root, ON)
    put(root, "reviews/review_X_v1.0.json", {"episode": "X", "version": "v1.0", "name": "X_v1.0", "verdict": "GREEN", "title": "T"}); put(root, "episodes/x/episode.json", {"name": "X_v1.0", "title": "T"})
    put(root, "episodes/x/youtube_description.txt", "D"); put(root, "made.srt", "words"); (root / "publish").mkdir()
    monkeypatch.setattr(yu, "fetch_mp4", lambda *a: ""); monkeypatch.setattr(yu, "captions_for", lambda n, f, d: str(root / "made.srt"))
    monkeypatch.setattr(yu, "upload_captions", lambda *a: pytest.fail("sent")); monkeypatch.setattr(sys, "argv", ["x", "--episodes", "x"]); yu.main()
    assert rec()["X_v1.0"]["captions_waiting"] == ["en-GB"] and (root / "publish/X_v1.0_captions_v1.srt").read_text() == "words"
    pause(root, OVER); assert yd.captions_waiting() == 0 and sent == [("newvideo001", "en-GB")] and rec()["X_v1.0"]["captions"] is True


def test_long_films_waiting_for_subtitles_take_no_place(repo, monkeypatch, capsys):
    root, _ = repo; done = dict(video_id="v", ai_label=True, playlist="p", replaced=["none"], captions=False)
    put(root, ".github/triggers/long_v5_publish.json", {"items": [{"name": "F1_v5.0", "key": "F1", "run": 1}, {"name": "F2_v5.0", "key": "F2", "run": 2}]})
    put(root, "uploads/web_uploaded.json", {"uploaded": {n: {"mp4_status": 201} for n in ("F1_v5.0", "F2_v5.0")}}); put(root, "uploads/uploaded.json", {"uploaded": {"F1_v5.0": done}})
    monkeypatch.setattr(lv, "youtube_places", lambda: 1)
    pause(root, ON); lv.pending(); assert capsys.readouterr().out.strip() == "F2:2"
    pause(root, OVER); lv.pending(); assert capsys.readouterr().out.strip() == "F1:1"


def test_translated_subtitles_wait(repo, monkeypatch, capsys):
    root, _ = repo; pause(root, ON); monkeypatch.setattr(ts, "inventory", lambda: [{"name": "a"}]); monkeypatch.setattr(ts.time, "gmtime", lambda *a: types.SimpleNamespace(tm_hour=6))
    monkeypatch.setattr(yu, "access_token", lambda: pytest.fail("signed in")); ts.youtube(); assert "paused" in capsys.readouterr().out


def test_old_subtitles_are_not_deleted_during_the_pause(repo, monkeypatch):
    root, _ = repo; pause(root, ON); monkeypatch.setattr(ym.requests, "delete", lambda *a, **k: pytest.fail("deleted"))
    with pytest.raises(RuntimeError):
        ym.replace_captions("v", "x")


def test_daily_notes_run_switch_limit_and_end(world):
    f = world(video(A), video(B)); assert yn.due()[0] == 0
    yn.save(yn.PAUSE, {"until": ON, "notes_a_day": 120}); assert yn.due()[0] == 120
    both("1"); assert yn.due()[0] == 119 and yu.captions_paused()
    both(); assert yn.due() == (0, "the list is finished") and not yu.captions_paused() and len(f.puts) == 2
    yn.save(yn.LIST, {"videos": [{"id": A, "channel": "en", "lang": "en", "kind": "voice"}]}); assert yn.due()[0] > 0
    yn.save(yn.STATE, {"units": {yn.day(): 120 * yn.UNITS}}); assert yn.due()[0] == 0


def test_daily_notes_run_stays_stopped_after_a_difference(world):
    f = world(video(A), video(B)); f.lose = "tags"; yn.save(yn.PAUSE, {"until": ON, "notes_a_day": 120})
    assert both() == 1 and yn.due()[0] == 0 and "stopped" in yn.due()[1]


def test_allowance_used_up_is_not_the_end(world):
    f = world(video(A)); f.fail = "quotaExceeded"; yn.save(yn.PAUSE, {"until": ON, "notes_a_day": 120}); both()
    assert "finished" not in yn.load(yn.STATE, {})


def test_italian_video_without_audio_language_is_held(world):
    v = video(A, desc="Prova."); del v["snippet"]["defaultLanguage"], v["snippet"]["defaultAudioLanguage"]
    f = world(v, lines=[{"id": A, "channel": "en", "lang": "it", "kind": "voice"}]); both(); assert not f.puts


def test_public_log_shows_no_address_when_the_line_breaks(world, monkeypatch, capsys):
    world(video(A, privacy="unlisted"))
    def broken(url, **k):
        raise yn.requests.ConnectionError("/youtube/v3/videos?id=" + A)
    monkeypatch.setattr(yn, "get", broken); assert yn.main(["check"]) == 1
    o = capsys.readouterr(); assert A not in o.out + o.err
