# Review log — Planned Maintenance in MRI Evolution: Three Layers, One Control Total (evo_ep04)

**Process note:** no sub-agent tool was available in this session, so both reviews are adversarial self-reviews by the writing agent plus the automated lint (`_work/build.py`) and v1-overlap measure (`_work/v1kept.py`). Not truly independent; one fresh-eyes read is recommended before narration.

## Cycle
1. **Draft 1:** new hook (the 33-day gap, previously buried at 7:00); episode re-scoped to *mechanics* (layers, Evolution objects, fixed/shiftable, control total, load flattening) so it no longer overlaps the university case study, which now owns profiling, register bridge, quarterly stagger, pilot reconciliation and the compliance pack.
2. **Review 1 (harsh):**
   - **Peer-review arithmetic error fixed:** the v2 load-smoothing table went from 4,540 h to 4,565 h and planned January, March and April above the 95% ceiling (380 h). New table keeps 4,540 h, every month ≤ 380 h (Jan–Nov 380, Dec 360), moves shown line by line (Jan −310 = 70 + 80 + 8×20; Apr −140 = 7×20), 94.6% of capacity.
   - **Visits 21,800 → 17,900:** the 3,900 reduction is now split explicitly (2,000 duplicate/ghost + 1,900 habit) on screen and in the article.
   - 1,403 words (≈9:20); only 4 photos, 4 kinetic, 1 challenger; v1 overlap 21% with long verbatim runs (layer definitions, control total wording, the 372/310 example).
4. **Revision 1:** rewrote all retained sentences; added three-owner framing, readings-as-evidence, location tasks (second challenger), rule-wording table for fixed vs shiftable, drift chart, dormant-horizon pitfall, dormant hours check after re-phasing.
5. **Review 2:** two kinetic scenes over 6 s; one metric scene holding 28 s; runtime 11:43.
6. **Revision 2:** split scenes; added ~170 words of method (variant control, choosing moves by building/route, issued work does not move). Arithmetic re-checked: 4+24+260+52+60 = 400; 800 − 752 = 48 = 6×4×2; 372 − 310 = 62 = 20%; load table sums 4,540 both ways.
7. **Final.**

## Lint (final)
Narration 1806 words ≈ 12:02 at 150 wpm, plus ~10 s end-card music (target 12:00–14:30; cap 15:00). Article 2683 words. Photo/B-roll scenes (photo family) 12, v1-style slide scenes 12, runs of 3+ same family: none. Kinetic 6, challengers 2, building diagrams 7, charts/counters 11, presenter/PiP 10, layout templates 19; same template back to back: []; longest estimated still [8.1, 'S42']; hook first, roadmap, 7 chapter wipes, recap, teaser and end card present; AI-presenter line after the hook; MRI non-affiliation line spoken. All cues parse with the engine's own loader (mas92_v3_from_scenecues.load). Visual addendum (22 Dec 01:40) applied: every scene tagged family=drawn|photo|slide with stock query and drawn fallback on photo scenes. gate_v3.py itself needs rendered shots.json (no rendering per brief), so the gate was not run; counts above are the cue-level equivalents.

## Scores (1–5)
| | Accuracy | Depth | Hook/interest | Improvement vs v1 | Confidentiality | House style |
|---|---|---|---|---|---|---|
| Before (peer review) | 2 | 4 | 3 | 3 | 5 | 4 |
| After (self-assessed) | 5 | 5 | 4 | 4 | 5 | 5 |

**v1 kept:** 4% of version-1 narration sentences survive in narration + article (target < 30%).

## Merge recommendation for Flavio
The peer review proposed merging this episode with the university case study. Recommendation: **keep two episodes, now differentiated** — this one is the reusable mechanics (no university, no stagger-by-week, no compliance pack); the case study is the project (profiling, register waterfall, stagger, pilot, month-3 twist). If you prefer one video, use the case study as the spine and fold chapters 1, 4 and 5 of this episode into it (≈14 min).

## Open points for Flavio
- Evolution option names (shiftable, auto issue, dormant horizon as a contract setting) are described from v1 material based on MRI's public user guide; confirm wording on your current release.

## Independent review (22 Dec 2026, separate agent)
See ../INDEPENDENT_REVIEW.md: added substance and scenes (speech now >= 12:45), distinct opening layout, fact and wording fixes. Originals in ../_backup_pre_review/evo_ep04/.
