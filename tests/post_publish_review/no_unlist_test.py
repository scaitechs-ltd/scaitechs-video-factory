#!/usr/bin/env python3
"""The auto-review must never change a YouTube video's visibility on a new finding (no network, no keys)."""
import json, os, sys, tempfile, types
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools"))
calls = []
ym = types.ModuleType("youtube_meta")
ym.get = lambda ids: {}
ym.set_privacy = lambda vid, p: calls.append((vid, p))
sys.modules["youtube_meta"] = ym
import post_publish_review as r
finding = {"severity": "HIGH", "rule": "ai_privacy", "surface": "title", "source": "ai_agreed", "takedown": True}
high = [True]
r.review_once = lambda *a: ([], {}, {}, [])
r.classify = lambda *a: ([dict(finding)], True, [], True) if high[0] else ([], False, [], False)
r.fix_text_surface = lambda *a: ("t", [], ["x"])
r.apply_writes = lambda *a: None
def cycle(out, legacy):
    item = {"key": "T1", "base": "T1", "name": "T1_v1", "version": "v1", "kind": "long", "youtube_ids": ["NEW"], "legacy": legacy, "_paths": {}}
    r.inventory = lambda *a: [dict(item)]
    def g(i, live=None):
        i["privacy_by_id"] = {"NEW": "public"}; return {"title": "t" if high[0] else "u"}
    r.gather = g
    sys.argv = ["x", "--live", "--apply", "--no-ai", "--out", out]
    r.main()
for legacy in (False, True):
    high[0] = True
    out = tempfile.mkdtemp(); os.makedirs(out + "/status")
    old = {"base": "OLD", "youtube": ["OLDID"], "prior_privacy": {"OLDID": "public"}, "since": "x", "reason": "auto-review"}
    json.dump({"holds": {"OLD": old}}, open(out + "/status/content_holds.json", "w"))
    cycle(out, legacy)
    h = json.load(open(out + "/status/content_holds.json"))["holds"]
    assert h["T1"]["youtube_unlisted"] is False and h["OLD"] == old
    assert json.load(open(out + "/academy/auto-review/privacy.json"))["videos"] == ["OLDID"], "new finding must not enter the unlist file"
    assert "NOT changed" in open(out + "/status/review_sheet_rows.tsv").read()
    if not legacy:
        high[0] = False; cycle(out, legacy)
        assert "T1" not in json.load(open(out + "/status/content_holds.json"))["holds"], "a clean item loses its website notice"
    assert calls == [], f"YouTube visibility was changed: {calls}"
print("no-unlist OK")
