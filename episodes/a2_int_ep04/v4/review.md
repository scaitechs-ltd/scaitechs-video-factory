# Review log: Lightweight integration governance for Maximo Application Suite 9 (a2_int_ep04)

Presenter: Mark. Written 22 Dec 2026. Files: article.md, narration.md, scenecues.md (this folder). Inputs: BRIEF.md; peer review /home/claude/peer/evom_int.md (this episode's brief and cross-series points); research /home/claude/research/mas92_int.md (this episode's section and cross-series facts); old texts in `_src/` (v1 script, current v2.1 script, current Drive article).

**Important process note (honest record).** The brief asks for one writer sub-agent and two independent reviewer sub-agents per episode. In this run the sub-orchestrator had no tool for spawning sub-agents (no Agent/Task tool was exposed, and the `claude` CLI in the container was not signed in). All drafting and both review passes were therefore done by the same agent, as separate, deliberately adversarial passes against a written checklist. Scores below are **self-assessed, not independent**. Flavio should treat them as provisional and, if he wants the independent check, run one reviewer per episode on these files before narration.

**Tools used for objective checks:**
- `_tools/cuecheck.py`: parses the cue file with the engine's own parser (`tools/mas92_v3_from_scenecues.py`, branch visual-v3-engine) and counts against the visual standard (hook, title, runtime at 150 wpm, photos, building diagrams, charts/counters, kinetic, challengers, PiP, distinct kinds, no back-to-back kind, chapter wipes, end card, lower third, unique ids, payloads) plus a house-style lint. `tools/gate_v3.py` itself needs rendered `shots.json`, which needs recorded narration, so the real gate can only run after narration (not done, per brief).
- `_tools/v1kept.py`: share of old paragraphs (v1 script + current v2.1 script + current article, staged in `_src/`) with a match ≥ 0.6 in the new narration or article, plus sentence-level near-copies (≥ 0.7).
- WebFetch/WebSearch verification of kept version/date claims (listed per episode).

## Cycle

**1. Draft.** Version 1's order (catalogue → eight field blocks → 16-heading spec → naming → versioning → monitoring → owners → board → start) is gone. New story-led order: discovery from configuration/traffic/people (20 → 34) → triage heat map and adopt/replace/retire → the 9.2 user-API removal as the catalogue's test (6 days vs 4 minutes) → fields derived from incident questions, one row built on screen → the status-meaning change that moved month-end by a fifth → the two missing owners (RACI) → measurable promises and silence alerts → the timed 30-minute board → conventions on one screen → row lifecycle → first 30 days.

**2. Review pass 1 (adversarial, against brief + peer + research checklist): findings and fixes**
- Runtime 8:50 and visual minimums short on first parse. Added measurable promises chapter, row lifecycle, scoring rule, follow-through on the removal notice.
- Risk of overlap with Ep05's log search: Ep04 keeps discovery at summary level (no grep on screen); Ep05 owns the log-search reveal.
- Removal of 9.2 user APIs is partner/community-sourced: hedged 'according to practitioner reports' and 'confirm for your build'.

**3. Revision.** All findings above fixed in the files.

**4. Review pass 2: findings**
- cuecheck PASS, 1,804 words ≈ 12:01.
- Section order re-checked against v1/v2.1 tables: no section in the same position; naming/versioning reduced to one on-screen table, as the peer brief asked.
- Sentence-level near-copies of old text: 3 of 110 (3%).

**5. Final.** Current files. Automated pre-gate: PASS; narration 1804 words ≈ 12.0 min at 150 wpm (+20 s end card); article 2551 words.

## Fact verification
Kafka lag/retention facts (IBM Docs, fetched). 9.2 user-API removals and MASUSERSYNC removal from research dossier (community blog, Dec 2026), hedged.

## Scores

| | Accuracy | Depth | Hook / interest | Improvement vs v1 | Confidentiality | House style |
|---|---|---|---|---|---|---|
| Before (peer review) | Accuracy 4 · Depth 3 · Hook 1 · Improvement 1 (v1 skeleton kept) · Duplication 3 · Confidentiality 5 · House style 4 | | | | | |
| After (self-assessed, not independent) | 4.5 | 4 | 4 | 5 | 5 | 4.5 |

**Version-1 text kept:** 0% of old paragraphs (target < 30%); sentence-level near-copies 3%. (Matches found are titles only, where any.)

## Merge or scrap recommendation for Flavio
Peer review suggested cutting to ~8 minutes. Kept at 12 minutes to meet the brief's 12:00–14:30 window; the material is new (discovery, triage, change-notice test). If Flavio prefers 8 minutes, cut chapters 'Conventions, on one screen' and 'Promises you can measure' (about 3.5 minutes) and keep them in the article.

## Open points for Flavio
- Independent review not run (see process note). Recommend one fresh reviewer per episode before narration.
- Challenger voice and name are placeholders ("Challenger").
- Presenter Mark confirmed by the task; the voice choice for Mark is Flavio's to confirm before any narration run.
- Real gate (`tools/gate_v3.py`) can only run after narration and planning; the pre-gate here mirrors its counts.

## Independent review (22 Dec 2026)
A separate reviewer checked this episode after the cycle above; findings, scores and the list of changes are in ../INDEPENDENT_REVIEW.md. Scene cues were reworked for the visual-families addendum (drawn / photo / v1-style slide).
