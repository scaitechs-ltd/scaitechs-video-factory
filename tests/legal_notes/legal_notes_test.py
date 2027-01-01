#!/usr/bin/env python3
"""Tests of tools/legal_notes.py and of the places that use it. No network, nothing written to the repository.
python3 tests/legal_notes/legal_notes_test.py"""
import json, os, sys, types, unittest
from unittest import mock
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import legal_notes as L
import linkedin, youtube_upload as yu, youtube_meta as ym

OLD = {"en": "The voice in this video is AI-generated.", "it": "La voce in questo video è generata con l'intelligenza artificiale.",
       "es": "La voz de este vídeo está generada por inteligencia artificial.", "fr": "La voix de cette vidéo est générée par intelligence artificielle."}


class Notes(unittest.TestCase):
    def test_every_language_and_kind(self):
        for l in L.LANGS:
            for k in L.KINDS + (None,):
                t = L.description_with_notes("Text one.\n\n#Shorts #Maximo", l, k)
                self.assertEqual(L.check(t, l, k), [])
                self.assertEqual(t.count(L.line2(l)), 1)
                self.assertEqual(t.count(L.line1(k, l)) if k else 0, 1 if k else 0)
                self.assertTrue(t.endswith("#Shorts #Maximo"))
                self.assertEqual(L.description_with_notes(t, l, k), t)            # a second pass changes nothing

    def test_no_ai_note_without_ai(self):
        t = L.description_with_notes("A real photo.", "en", None)
        for k in L.KINDS: self.assertNotIn(L.line1(k, "en"), t)

    def test_older_sentence_is_replaced(self):
        for l, s in OLD.items():
            t = L.description_with_notes("Text. " + s, l, "voice")
            self.assertNotIn(s, t); self.assertEqual(t.count(L.line1("voice", l)), 1); self.assertIn(L.line2(l), t)
            self.assertEqual(L.description_with_notes(t, l, "voice"), t)

    def test_denial_question_and_subject_are_not_a_note(self):
        for s in ("No AI-generated voice is used here.", "An AI voice agent for the help desk.", "Synthetic example.",
                  "In questo video nessuna voce è generata con AI.", "The voice is not AI-generated."):
            self.assertFalse(L.has_line1(s, "voice"), s)

    def test_presenter_needs_the_whole_statement(self):
        s = "Mei is an AI-generated presenter with an AI-generated voice, not linked to any real person."
        self.assertEqual(L.kind_from(s), "presenter"); self.assertIn(L.line1("presenter", "en"), L.description_with_notes(s, "en", "presenter"))
        self.assertEqual(L.kind_from("Mark is an AI-generated presenter."), "presenter_m")
        self.assertEqual(L.kind_from("The presenter voices are AI-generated."), "voice")
        for l in L.LANGS:
            for k in ("presenter", "voice"): self.assertIsNotNone(L.kind_from(L.line1(k, l)))

    def test_copyright_once(self):
        for c in ("© SCAITECHS LTD", "(c) 2026 SCAITECHS LTD", "© SCAITECHS LTD."):
            t = L.description_with_notes("Music: X. " + c, "en", None)
            self.assertEqual(t.lower().count("© scaitechs ltd") + t.lower().count("(c) 2026"), 1); self.assertIn("Music: X.", t)

    def test_stops(self):
        for a in (("x", "de", "voice"), ("x", "", "voice"), ("x", "en", "robot"), ("x" * 4990, "en", "voice"), ("è" * 2450, "it", "voice")):
            self.assertRaises(L.NotesError, L.description_with_notes, *a)
        with mock.patch.object(L, "PATH", "/nowhere.json"): self.assertRaises(L.NotesError, L.line2, "en")

    def test_wrong_language_is_found(self):
        self.assertTrue(any("protection line is in en" in x for x in L.check("Testo. " + L.line2("en") + " " + L.line2("it"), "it", None)))

    def test_new_words_replace_old_ones(self):
        d = json.loads(json.dumps(L.data())); old = d["line2"]["en"]; d["line2"]["en"] = "New sentence. © SCAITECHS LTD"; d["previous"] = {"line2": {"en": [old]}}
        with mock.patch.dict(L._CACHE, {L.PATH: d}):
            t = L.description_with_notes("Text.\n\n" + old, "en", None); self.assertNotIn(old, t); self.assertEqual(t.count("New sentence."), 1)

    def test_prepared_descriptions(self):
        d = json.load(open(os.path.join(ROOT, "uploads", "nw_clips_details.json"), encoding="utf-8")); self.assertGreater(len(d), 1000)
        for k, r in d.items():
            t, ai = L.for_upload(r["description"]); self.assertTrue(ai); self.assertEqual((t.count(L.line2("en")), t.count(L.line1("voice", "en")), t.count(OLD["en"])), (1, 1, 0), k)
            self.assertEqual(L.for_upload(t)[0], t, k); self.assertLess(len(t), 5000)


class Uploads(unittest.TestCase):
    def send(self, desc, lang="en-GB", **k):
        sent = {}
        def post(url, **q): sent.update(q.get("json") or {}); return types.SimpleNamespace(status_code=200, headers={"Location": "x"})
        with mock.patch.object(yu.requests, "post", post), mock.patch.object(yu.requests, "put", lambda *a, **q: types.SimpleNamespace(status_code=200, json=lambda: {"id": "1"})):
            yu.upload_video("t", os.path.abspath(__file__), "T", desc, [], "private", lang, **k)
        return sent

    def test_notes_and_label_by_default(self):
        b = self.send("Testo.", "it"); self.assertIn(L.line2("it"), b["snippet"]["description"]); self.assertIn(L.line1("voice", "it"), b["snippet"]["description"])
        self.assertIs(b["status"]["containsSyntheticMedia"], True)

    def test_real_voice(self):
        b = self.send("My own voice.", ai_label=False); self.assertNotIn("containsSyntheticMedia", b["status"])
        self.assertNotIn(L.line1("voice", "en"), b["snippet"]["description"]); self.assertIn(L.line2("en"), b["snippet"]["description"])

    def test_nothing_sent_when_it_stops(self):
        for a in (dict(desc="x", lang="de"), dict(desc="x" * 5000), dict(desc="Mei is an AI-generated presenter.", ai_label=False)):
            with mock.patch.object(yu.requests, "post", side_effect=AssertionError("sent")):
                self.assertRaises(RuntimeError, yu.upload_video, "t", __file__, "T", a["desc"], [], "private", a.get("lang", "en-GB"), a.get("ai_label"))

    def test_correction_keeps_the_notes(self):
        sent = {}; old = {"items": [{"snippet": {"title": "a", "description": OLD["en"], "categoryId": "28", "defaultLanguage": "en-GB"}}]}
        with mock.patch.object(ym, "_h", lambda: {}), mock.patch.object(ym.requests, "get", lambda *a, **k: types.SimpleNamespace(status_code=200, json=lambda: old)), \
             mock.patch.object(ym.requests, "put", lambda *a, **k: sent.update(k["json"]) or types.SimpleNamespace(status_code=200)):
            ym.update_text("v", None, "Corrected text.")
        self.assertEqual(L.check(sent["snippet"]["description"], "en", "voice"), [])

    def test_linkedin(self):
        a = linkedin.noted("Read the article: https://www.scaitechs.com/insights-x\n\nGeneral information only, not professional advice.")
        v = linkedin.noted("Hook.\n\n" + linkedin.FULL_LINE + "https://www.scaitechs.com/videos/x")
        self.assertNotIn(L.line1("voice", "en"), a); self.assertIn(L.line1("voice", "en"), v); self.assertTrue(all(L.line2("en") in t for t in (a, v)))
        for q in json.load(open(linkedin.QUEUE)): self.assertLessEqual(len(linkedin.noted(q["text"])), 3000, q["id"])


if __name__ == "__main__":
    unittest.main()
