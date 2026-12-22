# Review log — The Week After the MRI Evolution v7 Upgrade (evo_ep01)

**Process note (read first):** this session had no tool to spawn sub-agents, so the two "independent" reviews below were done by the same agent in a separate, deliberately adversarial pass, backed by an automated lint (`_work/build.py`: runtime, visual-standard counts, still-frame length, labels, banned names) and a v1-overlap measure (`_work/v1kept.py`). They are not truly independent. Recommend one fresh-eyes human or agent read before narration.

## Cycle
1. **Draft 1** (scene cues with narration, article).
2. **Review 1 (harsh):**
   - Narration only 1,098 words (≈7:20): far under the 12:00 floor in the brief. Chapters thin; no Agora Gateway/login, no mobile, no first-fortnight plan.
   - Only 3 photos/B-roll (need ≥6); two kinetic scenes back to back (S18→S20); eight scenes holding 9–22 s without a change.
   - Agora Assistant mentioned but not governed; IoT Hub placed inside the "definitions" chapter where it did not belong.
   - Retitled from "What Changes in MRI Evolution v7" per peer brief; v7 facts re-checked against MRI's blog (31 Mar 2026) — all claims match; no later public release notes found (search 22 Dec 2026).
3. **Revision 1:** added a sixth chapter (the first fortnight: floor walkers, surprise log, day-10 review, IoT pilot with five questions); SSRS execution-log method to find unused reports; bank-holiday calendar defect; Agora Gateway SSO and MRI Evo GO device tests; weekend count timeline; Customer Satisfaction definition; assistant governance. Added photos and beats; fixed back-to-back templates.
4. **Review 2:** runtime now ≈12:28 incl. end card; all counts pass; v1 overlap measured at 33% (journey list, baseline example, IoT pilot reused nearly verbatim) — over the 30% target.
5. **Revision 2:** rewrote the 20 retained sentences in narration and article; overlap now 16%. Arithmetic re-checked: 570/640 = 89.1%, 570/593 = 96.1%; 148 − 61 = 87 (70 + 9 + 8); 61/148 = 41.2%; surprise log 9+6+4+2+1+1 = 23.
6. **Final.**

## Lint (final)
Narration 1872 words ≈ 12:29 at 150 wpm, plus ~10 s end-card music (target 12:00–14:30; cap 15:00). Article 3013 words. Photo/B-roll scenes (photo family) 14, v1-style slide scenes 13, runs of 3+ same family: none. Kinetic 6, challengers 3, building diagrams 8, charts/counters 7, presenter/PiP 14, layout templates 19; same template back to back: []; longest estimated still [7.2, 'S28']; hook first, roadmap, 7 chapter wipes, recap, teaser and end card present; AI-presenter line after the hook; MRI non-affiliation line spoken. All cues parse with the engine's own loader (mas92_v3_from_scenecues.load). Visual addendum (22 Dec 01:40) applied: every scene tagged family=drawn|photo|slide with stock query and drawn fallback on photo scenes. gate_v3.py itself needs rendered shots.json (no rendering per brief), so the gate was not run; counts above are the cue-level equivalents.

## Scores (1–5)
| | Accuracy | Depth | Hook/interest | Improvement vs v1 | Confidentiality | House style |
|---|---|---|---|---|---|---|
| Before (peer review) | 4 | 3 | 2 | 2 | 5 | 3 |
| After (self-assessed) | 5 | 4 | 4 | 4 | 5 | 4 |

**v1 kept:** 16% of version-1 narration sentences (similarity ≥ 0.75) survive in narration + article (target < 30%).

## Open points for Flavio
- "SQL Server Reporting Services" kept as Microsoft's product name (house-style decision pending).
- Still no public v7 release notes; the episode says so and tells viewers to ask MRI. Consider adding one or two "where Evolution bites you" lines from your own v7 experience.
- Challenger voice not chosen; placeholder "Challenger".
- No merge recommended for this episode.

## Independent review (22 Dec 2026, separate agent)
See ../INDEPENDENT_REVIEW.md: added substance and scenes (speech now >= 12:45), distinct opening layout, fact and wording fixes. Originals in ../_backup_pre_review/evo_ep01/.
