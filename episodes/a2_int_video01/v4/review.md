# Review log: MIF, REST API or MxLoader in Maximo Application Suite 9: who waits? (a2_int_video01)

Presenter: Mark. Written 22 Dec 2026. Files: article.md, narration.md, scenecues.md (this folder). Inputs: BRIEF.md; peer review /home/claude/peer/evom_int.md (this episode's brief and cross-series points); research /home/claude/research/mas92_int.md (this episode's section and cross-series facts); old texts in `_src/` (v1 script, current v2.1 script, current Drive article).

**Important process note (honest record).** The brief asks for one writer sub-agent and two independent reviewer sub-agents per episode. In this run the sub-orchestrator had no tool for spawning sub-agents (no Agent/Task tool was exposed, and the `claude` CLI in the container was not signed in). All drafting and both review passes were therefore done by the same agent, as separate, deliberately adversarial passes against a written checklist. Scores below are **self-assessed, not independent**. Flavio should treat them as provisional and, if he wants the independent check, run one reviewer per episode on these files before narration.

**Tools used for objective checks:**
- `_tools/cuecheck.py`: parses the cue file with the engine's own parser (`tools/mas92_v3_from_scenecues.py`, branch visual-v3-engine) and counts against the visual standard (hook, title, runtime at 150 wpm, photos, building diagrams, charts/counters, kinetic, challengers, PiP, distinct kinds, no back-to-back kind, chapter wipes, end card, lower third, unique ids, payloads) plus a house-style lint. `tools/gate_v3.py` itself needs rendered `shots.json`, which needs recorded narration, so the real gate can only run after narration (not done, per brief).
- `_tools/v1kept.py`: share of old paragraphs (v1 script + current v2.1 script + current article, staged in `_src/`) with a match ≥ 0.6 in the new narration or article, plus sentence-level near-copies (≥ 0.7).
- WebFetch/WebSearch verification of kept version/date claims (listed per episode).

## Cycle

**1. Draft.** Cold open on the bulk 200 with three failed items, told in full (300 meter readings, 30 nights, 90 missing). Four-question decision tree with a five-interface worked matrix; six traps each with request/response panels and a test (bulk 200, duplicate after timeout, PATCH vs MERGE, reads that break, async import, queues/Kafka); outbound publish vs invoke; MxLoader on MAS 9 credited to Bruno Portaluri with API key, object-structure authorisation (BMXAA9301E reported) and copy-don't-edit rule; six-test plan.

**2. Review pass 1 (adversarial, against brief + peer + research checklist): findings and fixes**
- Runtime only 7:44 on first parse; brief needs 12:00–14:30. Added worked matrix, read-query chapter, outbound chapter, tests chapter, MxLoader set-up steps.
- Two PiP scenes back to back across the recap wipe. Recap changed to presenter/recap layout.
- Teaser line promised the next episode is 'built around' Kafka retention; Ep02 is built around four failure injections. Reworded.
- Status filter on stored values (peer point): narration and article now say to filter on the internal values your site uses (synonym domain).
- Upsert/create-or-update behaviour not verified for every release: article says to test it before relying on it.

**3. Revision.** All findings above fixed in the files.

**4. Review pass 2: findings**
- cuecheck PASS, 1,824 words ≈ 12:09.
- Duplication check against Ep02: idempotency kept here for inbound creates (caller side); Ep02 covers outbound and resubmission, and its kinetic line was changed so no sentence is shared.
- MxLoader credit: on-screen lower third, spoken twice, end card pointer and article section.

**5. Final.** Current files. Automated pre-gate: PASS; narration 1824 words ≈ 12.2 min at 150 wpm (+20 s end card); article 2970 words.

## Fact verification
Bulk: HTTP 200 with per-item _responsedata, allornothing header (IBM REST docs, fetched). MxLoader 8.6 (29 Oct 2026) REST default, 8.5 (5 Jan 2026) binary files (change log, fetched). Kafka not deleted on processing, cron tasks, mxe.kafka.messagesize, 2.8.x clients (IBM Docs, fetched). Outbound continuous queue from 8.7 (IBM technote, fetched). BMXAA9301E and /maxrest API-key behaviour are community-sourced and hedged.

## Scores

| | Accuracy | Depth | Hook / interest | Improvement vs v1 | Confidentiality | House style |
|---|---|---|---|---|---|---|
| Before (peer review) | Accuracy 4 · Depth 4 · Hook 3 · Improvement 3 · Duplication 3 · Confidentiality 5 · House style 4 | | | | | |
| After (self-assessed, not independent) | 4.5 | 4.5 | 4.5 | 4 | 5 | 4.5 |

**Version-1 text kept:** 6% of old paragraphs (target < 30%); sentence-level near-copies 2%. (Matches found are titles only, where any.)

## Merge or scrap recommendation for Flavio
No merge. The 'weekly MxLoader sheet is an interface' point stays here only.

## Open points for Flavio
- Independent review not run (see process note). Recommend one fresh reviewer per episode before narration.
- Challenger voice and name are placeholders ("Challenger").
- Presenter Mark confirmed by the task; the voice choice for Mark is Flavio's to confirm before any narration run.
- Real gate (`tools/gate_v3.py`) can only run after narration and planning; the pre-gate here mirrors its counts.

## Independent review (22 Dec 2026)
A separate reviewer checked this episode after the cycle above; findings, scores and the list of changes are in ../INDEPENDENT_REVIEW.md. Scene cues were reworked for the visual-families addendum (drawn / photo / v1-style slide).
