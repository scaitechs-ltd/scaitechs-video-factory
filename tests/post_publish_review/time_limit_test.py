#!/usr/bin/env python3
"""A run must always end, and report-only must change nothing that is published (no network, no keys)."""
import json, os, sys, tempfile, time, types
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools"))
import post_publish_review as r
class R:
    def __init__(s, code, h=None, t=""): s.status_code, s.headers, s.text = code, h or {}, t
slept = []; rq = types.ModuleType("requests"); real = time.sleep
r.time = types.SimpleNamespace(time=time.time, sleep=lambda x: slept.append(x))
sys.modules["requests"] = rq
calls = []
rq.post = lambda *a, **k: (calls.append(1), R(429, {"Retry-After": "40000"}))[1]
g = r.Gemma("k"); g.models = ["m1", "m2"]
assert g.ask("A", "x", "i") is None and g.ask("B", "x", "i") is None
assert len(calls) == 2 and max(slept + [0]) <= r.MAX_WAIT, ("a used-up model is asked once", calls, slept)
rq.post = lambda *a, **k: R(503, {"Retry-After": "9999"}); g = r.Gemma("k"); g.models = ["m1"]; slept.clear()
assert g.ask("A", "x", "i") is None and max(slept) <= r.MAX_WAIT
writes = []; ym = types.ModuleType("youtube_meta"); ym.get = lambda ids: {}
ym.set_privacy = lambda *a: writes.append(a); ym.update_text = lambda *a, **k: writes.append(a); sys.modules["youtube_meta"] = ym
r.inventory = lambda *a: [{"key": k, "base": k, "name": k, "version": "v3", "kind": "long", "youtube_ids": ["V"], "legacy": False, "_paths": {}} for k in ("A", "B")]
r.gather = lambda i, live=None: {"title": "t"}
f = {"severity": "HIGH", "rule": "personal_email", "surface": "title", "source": "deterministic", "takedown": True}
r.review_once = lambda *a: ([], {}, {}, []); r.classify = lambda *a: ([dict(f)], True, [], True)
r.set_hold = lambda *a: writes.append(a); r.apply_writes = lambda *a: writes.append(a)
out = tempfile.mkdtemp(); sys.argv = ["x", "--live", "--report-only", "--no-ai", "--out", out]; r.main()
st = json.load(open(out + "/status/review_state.json"))
assert not writes and st["last_run"]["summary"]["private_risk"] == 2 and all(v["status"] == "needs-human" for v in st["items"].values())
r.STARTED = time.time() - 1e6; r.main(); st = json.load(open(out + "/status/review_state.json"))
assert st["last_run"]["summary"]["left_for_next_run"] == 2
print("time limit and report-only OK")
