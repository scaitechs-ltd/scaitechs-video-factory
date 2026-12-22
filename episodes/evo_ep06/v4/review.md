# Review log — Helpdesk, Reactive Jobs and SLAs in MRI Evolution: Define the Clock (evo_ep06)

**Process note:** no sub-agent tool was available in this session, so both reviews are adversarial self-reviews by the writing agent plus the automated lint (`_work/build.py`), the visual-family check (`_work/family.py`, `_work/runs.py`) and the v1-overlap measure (`_work/v1kept.py`). Not truly independent; one fresh-eyes read is recommended before narration.

## Cycle
1. **Draft 1:** hook = Friday 22:40 leak with two managers' verdicts (peer brief); pause worked example rebuilt with explicit timestamps (32 h 30 elapsed − 27 h paused = 5 h 30; unapproved = 8 h 30 over); denominator 90.0% → 85.3%; first-time fix 86%.
2. **Review 1 (harsh):** 1,358 words (≈9:00); v1 overlap 33% (clock definitions, 412/371, escalation story nearly verbatim); bank-holiday example tied to a 2021 date ("Monday the fifth of April") in v1; v7 Agora Assistant and Customer Satisfaction missing (research).
3. **Revision 1:** all retained sentences re-expressed; Easter example made date-free and recalculated (due Monday 16:30, 11 days); Scotland calendar difference; public council SLA schedule as reference (paraphrased, cited); triage worked example (loss of cooling → P1); Agora Assistant governance; offline time stamping (MRI digital workforce page); pause approval rules; twenty-job hand check.
4. **Review 2:** one scene held 28 s; a kinetic card carried 19 words; council schedule's "core/non-core" had been mis-stated as "core hours/out of hours" — corrected to the category wording.
5. **Revision 2 + visual addendum:** scenes split; families tagged (photo/slide/drawn), runs ≤ 2, ≥ 8 photo and ≥ 6 slide scenes. Arithmetic: 371/412 = 90.0%; 371/435 = 85.3%; 860/1,000 = 86.0%; 50 h strips both ways; 4 h × 0.5/0.8 = 2:00/3:12.
6. **Final.**

## Lint (final)
Narration 1815 words ≈ 12:06 at 150 wpm, plus ~10 s end-card music (target 12:00–14:30; cap 15:00). Article 2581 words. Photo/B-roll scenes (photo family) 13, v1-style slide scenes 14, runs of 3+ same family: none. Kinetic 6, challengers 2, building diagrams 6, charts/counters 10, presenter/PiP 12, layout templates 19; same template back to back: []; longest estimated still [7.7, 'S23']; hook first, roadmap, 8 chapter wipes, recap, teaser and end card present; AI-presenter line after the hook; MRI non-affiliation line spoken. All cues parse with the engine's own loader (mas92_v3_from_scenecues.load). Visual addendum (22 Dec 01:40) applied: every scene tagged family=drawn|photo|slide with stock query and drawn fallback on photo scenes. gate_v3.py itself needs rendered shots.json (no rendering per brief), so the gate was not run; counts above are the cue-level equivalents.

## Scores (1–5)
| | Accuracy | Depth | Hook/interest | Improvement vs v1 | Confidentiality | House style |
|---|---|---|---|---|---|---|
| Before (peer review) | 5 | 4 | 3 | 3 | 5 | 4 |
| After (self-assessed) | 5 | 5 | 5 | 4 | 5 | 5 |

**v1 kept:** 4% of version-1 narration sentences survive in narration + article (target < 30%).

## Open points for Flavio
- The met-flag SQL is illustrative; in Evolution prefer the product's own SLA fields — add the field names you trust from experience.
- No merge recommended.

## Independent review (22 Dec 2026, separate agent)
See ../INDEPENDENT_REVIEW.md: added substance and scenes (speech now >= 12:45), distinct opening layout, fact and wording fixes. Originals in ../_backup_pre_review/evo_ep06/.
