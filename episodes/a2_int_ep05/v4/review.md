# Review log: What breaks in integrations from Maximo 7.6.1.x to Maximo Application Suite 9 (a2_int_ep05)

Presenter: Mark. Written 22 Dec 2026. Files: article.md, narration.md, scenecues.md (this folder). Inputs: BRIEF.md; peer review /home/claude/peer/evom_int.md (this episode's brief and cross-series points); research /home/claude/research/mas92_int.md (this episode's section and cross-series facts); old texts in `_src/` (v1 script, current v2.1 script, current Drive article).

**Important process note (honest record).** The brief asks for one writer sub-agent and two independent reviewer sub-agents per episode. In this run the sub-orchestrator had no tool for spawning sub-agents (no Agent/Task tool was exposed, and the `claude` CLI in the container was not signed in). All drafting and both review passes were therefore done by the same agent, as separate, deliberately adversarial passes against a written checklist. Scores below are **self-assessed, not independent**. Flavio should treat them as provisional and, if he wants the independent check, run one reviewer per episode on these files before narration.

**Tools used for objective checks:**
- `_tools/cuecheck.py`: parses the cue file with the engine's own parser (`tools/mas92_v3_from_scenecues.py`, branch visual-v3-engine) and counts against the visual standard (hook, title, runtime at 150 wpm, photos, building diagrams, charts/counters, kinetic, challengers, PiP, distinct kinds, no back-to-back kind, chapter wipes, end card, lower third, unique ids, payloads) plus a house-style lint. `tools/gate_v3.py` itself needs rendered `shots.json`, which needs recorded narration, so the real gate can only run after narration (not done, per brief).
- `_tools/v1kept.py`: share of old paragraphs (v1 script + current v2.1 script + current article, staged in `_src/`) with a match ≥ 0.6 in the new narration or article, plus sentence-level near-copies (≥ 0.7).
- WebFetch/WebSearch verification of kept version/date claims (listed per episode).

## Cycle

**1. Draft.** Cold open on the log search that finds a twelfth caller (handheld scanners, credentials in the URL). Break list of eight items each with a test (hero board), plus RMI, direct DB access, 9.2 user-API removals and crypto keys; the 200-that-was-a-login-page case; before/after query; impact grid coloured by who does the work; architecture morph; one-page partner letter; partner calendar as critical path; timed drain plan with hold-and-replay; two rehearsals; hypercare service levels and formal close.

**2. Review pass 1 (adversarial, against brief + peer + research checklist): findings and fixes**
- Runtime 8:58 and visual minimums short on first parse. Added Java detail, architecture before/after, partner letter, rehearsal, hypercare close.
- Java claim made precise per research: Java 25 only, no compatibility mode, from the April 2026 release.
- Article under 2,500 words; added the scanner worked example week by week. Removed a community source titled with '7.6.2' to avoid version confusion.
- Title uses 'Maximo 7.6.1.x' (confidentiality rule); '7.6.1.2' removed everywhere.

**3. Revision.** All findings above fixed in the files.

**4. Review pass 2: findings**
- cuecheck PASS, 1,805 words ≈ 12:02; article 2,515 words.
- Queue-stop anecdote not reused (was told here in v2.1). Drain plan uses keys from the patterns episode by cross-reference only.
- No client-identifying combination: generic stores scanner, synthetic figures.

**5. Final.** Current files. Automated pre-gate: PASS; narration 1805 words ≈ 12.0 min at 150 wpm (+20 s end card); article 2519 words.

## Fact verification
Java 17 page (IBM, fetched) and Java 25 announcement (research dossier, IBM page 29 Apr 2026). MAXAUTH/basic refused and /maxrest without API keys (community threads, hedged). RMI unsupported (community thread, research).

## Scores

| | Accuracy | Depth | Hook / interest | Improvement vs v1 | Confidentiality | House style |
|---|---|---|---|---|---|---|
| Before (peer review) | Accuracy 4 · Depth 4 · Hook 3 · Improvement 3 · Duplication 2 · Confidentiality 4 · House style 4 | | | | | |
| After (self-assessed, not independent) | 4.5 | 4.5 | 4.5 | 4 | 5 | 4.5 |

**Version-1 text kept:** 6% of old paragraphs (target < 30%); sentence-level near-copies 6%. (Matches found are titles only, where any.)

## Merge or scrap recommendation for Flavio
No merge.

## Open points for Flavio
- Independent review not run (see process note). Recommend one fresh reviewer per episode before narration.
- Challenger voice and name are placeholders ("Challenger").
- Presenter Mark confirmed by the task; the voice choice for Mark is Flavio's to confirm before any narration run.
- Real gate (`tools/gate_v3.py`) can only run after narration and planning; the pre-gate here mirrors its counts.

## Independent review (22 Dec 2026)
A separate reviewer checked this episode after the cycle above; findings, scores and the list of changes are in ../INDEPENDENT_REVIEW.md. Scene cues were reworked for the visual-families addendum (drawn / photo / v1-style slide).
