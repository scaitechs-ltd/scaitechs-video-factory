# Review log: Integration patterns that hold up in Maximo Application Suite 9 (a2_int_ep02)

Presenter: Mark. Written 22 Dec 2026. Files: article.md, narration.md, scenecues.md (this folder). Inputs: BRIEF.md; peer review /home/claude/peer/evom_int.md (this episode's brief and cross-series points); research /home/claude/research/mas92_int.md (this episode's section and cross-series facts); old texts in `_src/` (v1 script, current v2.1 script, current Drive article).

**Important process note (honest record).** The brief asks for one writer sub-agent and two independent reviewer sub-agents per episode. In this run the sub-orchestrator had no tool for spawning sub-agents (no Agent/Task tool was exposed, and the `claude` CLI in the container was not signed in). All drafting and both review passes were therefore done by the same agent, as separate, deliberately adversarial passes against a written checklist. Scores below are **self-assessed, not independent**. Flavio should treat them as provisional and, if he wants the independent check, run one reviewer per episode on these files before narration.

**Tools used for objective checks:**
- `_tools/cuecheck.py`: parses the cue file with the engine's own parser (`tools/mas92_v3_from_scenecues.py`, branch visual-v3-engine) and counts against the visual standard (hook, title, runtime at 150 wpm, photos, building diagrams, charts/counters, kinetic, challengers, PiP, distinct kinds, no back-to-back kind, chapter wipes, end card, lower third, unique ids, payloads) plus a house-style lint. `tools/gate_v3.py` itself needs rendered `shots.json`, which needs recorded narration, so the real gate can only run after narration (not done, per brief).
- `_tools/v1kept.py`: share of old paragraphs (v1 script + current v2.1 script + current article, staged in `_src/`) with a match ≥ 0.6 in the new narration or article, plus sentence-level near-copies (≥ 0.7).
- WebFetch/WebSearch verification of kept version/date claims (listed per episode).

## Cycle

**1. Draft.** Follows peer brief: two interfaces side by side (silent for years vs weekly ticket) through four injected failures (partner down, bad message, duplicate, order flip), each with a chart or code panel. Patterns mapped to Manage artefacts; Kafka's two jobs as two diagrams; retention-vs-lag race chart; Event Hubs and Strimzi DR facts from Microsoft Learn; event-filter noise reduction; interface B redesigned; one-hour monthly failure drill.

**2. Review pass 1 (adversarial, against brief + peer + research checklist): findings and fixes**
- Runtime 7:57 on first parse. Added artefact mapping, interface tables, failure drill, B redesign, order-check clock detail.
- Claimed in-cluster Kafka data is lost 'if the whole region fails'; Microsoft says 'likely lost during disaster recovery'. Corrected after fetching the page.
- Shared sentence with Video01 ('a retry without a key is just duplication'). Replaced.
- Hook said 'same kind of partner' though the partners differ (finance vs contractor). Changed to 'same tools'.
- Event-filter script semantics (evalresult = True skips) not verified on a live system: labelled illustrative, 'check variables and launch point for your release'.

**3. Revision.** All findings above fixed in the files.

**4. Review pass 2: findings**
- cuecheck PASS, 1,814 words ≈ 12:05.
- Queue-stop anecdote not reused (peer duplication point); Event Hubs not presented as an option (research point 5).
- Consistency with Video01 on sequential/continuous queues confirmed (same facts, different depth).

**5. Final.** Current files. Automated pre-gate: PASS; narration 1814 words ≈ 12.1 min at 150 wpm (+20 s end card); article 2514 words.

## Fact verification
Microsoft Learn MAS on Azure (updated 18 Aug 2026): Event Hubs not supported via Kafka endpoints; Strimzi data likely lost during DR (fetched). IBM Kafka page (fetched). IBM continuous queue technote (fetched).

## Scores

| | Accuracy | Depth | Hook / interest | Improvement vs v1 | Confidentiality | House style |
|---|---|---|---|---|---|---|
| Before (peer review) | Accuracy 4 · Depth 4 · Hook 2 · Improvement 2 · Duplication 2 · Confidentiality 5 · House style 4 | | | | | |
| After (self-assessed, not independent) | 4 | 4.5 | 4.5 | 4.5 | 5 | 4.5 |

**Version-1 text kept:** 0% of old paragraphs (target < 30%); sentence-level near-copies 0%. (Matches found are titles only, where any.)

## Merge or scrap recommendation for Flavio
No merge.

## Open points for Flavio
- Independent review not run (see process note). Recommend one fresh reviewer per episode before narration.
- Challenger voice and name are placeholders ("Challenger").
- Presenter Mark confirmed by the task; the voice choice for Mark is Flavio's to confirm before any narration run.
- Real gate (`tools/gate_v3.py`) can only run after narration and planning; the pre-gate here mirrors its counts.

## Independent review (22 Dec 2026)
A separate reviewer checked this episode after the cycle above; findings, scores and the list of changes are in ../INDEPENDENT_REVIEW.md. Scene cues were reworked for the visual-families addendum (drawn / photo / v1-style slide).
