#!/usr/bin/env bash
# Self-test of the post-publish auto-review (no keys, no network, nothing written to the repository):
# deterministic checks + transcript check + mocked Gemma passes on the Ep03 pilot (Flavio/Charon) and a Mei episode.
set -euo pipefail
cd "$(dirname "$0")/../.."
out=$(mktemp -d)
python3 tools/post_publish_review.py --folders mas92_ep03 mas92_ep02 --no-ai --out "$out/det" >/dev/null
python3 tools/post_publish_review.py --folders mas92_ep03 mas92_ep02 --mock-ai tests/post_publish_review/mock --out "$out/ai" >/dev/null
python3 - "$out" <<'PY'
import json, sys
o = sys.argv[1]
st = json.load(open(f"{o}/ai/status/review_state.json"))["items"]
log = [json.loads(l) for l in open(f"{o}/ai/status/review_log.jsonl")]
rev = {r["item"]: r for r in log if r["step"] == "review"}
assert rev["MAS92_Ep03"]["transcript"]["checked"] and rev["MAS92_Ep03"]["transcript"]["diff_words"] == 0, "pilot captions must match the approved script"
assert rev["MAS92_Ep03"]["ai"]["agreed"] == 1, "one agreed AI finding expected (Java level, unsure)"
assert st["MAS92_Ep03"]["verify"] == 1, "an uncertain fact must go to verification, not takedown"
assert rev["MAS92_Ep02"]["ai"]["agreed"] == 1 and st["MAS92_Ep02"]["status"] == "clean", "a quote that is not in the text must be ignored"
blob = open(f"{o}/ai/status/review_log.jsonl").read() + open(f"{o}/ai/reviews/postpub_MAS92_Ep02.json").read()
assert "07700" not in blob and "Jane" not in blob, "public records must not carry flagged text"
print("selftest OK:", {k: v["status"] for k, v in st.items()})
PY
rm -rf "$out"
