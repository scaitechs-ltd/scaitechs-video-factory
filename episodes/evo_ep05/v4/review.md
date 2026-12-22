# Review log — Case Study: A University Moves Its Planned Maintenance Into MRI Evolution (evo_ep05)

**Process note:** no sub-agent tool was available in this session, so both reviews are adversarial self-reviews by the writing agent plus the automated lint (`_work/build.py`) and v1-overlap measure (`_work/v1kept.py`). Not truly independent; one fresh-eyes read is recommended before narration.

## Cycle
1. **Draft 1:** hook = fume cupboard due 10 March / tested 2 April (peer brief); waterfall 6,800 → 4,950 as hero visual; stagger with an explained peak; pilot reconciliation; month-3 twist; MRI train-the-trainer default and 4D sprints from G-Cloud 15.
2. **Review 1 (harsh):**
   - **Peer-review fix — register bridge:** every step now on screen and in the article table (−1,050 −380 −120 +210 −510); the old table showed only two of five steps.
   - **Peer-review fix — 12% peak unexplained:** now explained: 57 residence jobs pinned to the Easter vacation week on top of ~130 balanced jobs = 187 = 12.0%; other weeks 124–125; all weeks sum to 1,560.
   - **Logic error found in v1 and in draft 1:** the claim that floating dates make a 14-month regime "drift past the legal maximum" was wrong (each late test breaches by its own lateness under either setting). Rewritten: floating gives zero slack and drifts the anniversary out of the vacation; the case uses a fixed 12-month cycle inside a 14-month maximum. Now consistent with the mechanics episode's rule (maximum interval → protect the interval).
   - Pilot reasons in v1 did not sum to +4 when given counts; now +8 −6 +2 = +4.
   - 1,558 words; v1 overlap 27%; 4 photos.
3. **Revision 1:** reworded all case sentences; added the red-fill script (openpyxl), survey, training cascade, committee pack, academic heatmap.
4. **Review 2:** one scene held 26 s; a kinetic card carried 19 words; two photos back to back; article stagger pseudo-code contradicted the 187 peak (pinned jobs first would have been balanced away).
5. **Revision 2:** split scenes, swapped a photo for a cascade timeline, fixed the algorithm (balance movable buildings, then add pinned jobs). Arithmetic: 484/1,560 = 31.0%; 1,560/12 = 130; 187/1,560 = 12.0%; 608/640 = 95.0%; 22 = 14 + 8.
6. **Final.**

## Lint (final)
Narration 1804 words ≈ 12:02 at 150 wpm, plus ~10 s end-card music (target 12:00–14:30; cap 15:00). Article 2568 words. Photo/B-roll scenes (photo family) 12, v1-style slide scenes 12, runs of 3+ same family: none. Kinetic 6, challengers 2, building diagrams 7, charts/counters 12, presenter/PiP 8, layout templates 19; same template back to back: []; longest estimated still [6.6, 'S26']; hook first, roadmap, 8 chapter wipes, recap, teaser and end card present; AI-presenter line after the hook; MRI non-affiliation line spoken. All cues parse with the engine's own loader (mas92_v3_from_scenecues.load). Visual addendum (22 Dec 01:40) applied: every scene tagged family=drawn|photo|slide with stock query and drawn fallback on photo scenes. gate_v3.py itself needs rendered shots.json (no rendering per brief), so the gate was not run; counts above are the cue-level equivalents.

## Scores (1–5)
| | Accuracy | Depth | Hook/interest | Improvement vs v1 | Confidentiality | House style |
|---|---|---|---|---|---|---|
| Before (peer review) | 3 | 5 | 3 | 3 | 5 | 4 |
| After (self-assessed) | 5 | 5 | 4 | 4 | 5 | 5 |

**v1 kept:** 6% of version-1 narration sentences survive in narration + article (target < 30%).

## Merge recommendation for Flavio
See the mechanics episode: keep both, now differentiated (mechanics vs project). If merged, this case study is the spine.

## Open points for Flavio
- The 14-month fume cupboard maximum is a teaching example; confirm the wording you want (thorough examination intervals for LEV are set by regulation and guidance, and competent persons decide).
- Power BI compliance pack is referenced as "our next-but-one story" (the technician dashboard episode); adjust if the playlist order changes.

## Independent review (22 Dec 2026, separate agent)
See ../INDEPENDENT_REVIEW.md: added substance and scenes (speech now >= 12:45), distinct opening layout, fact and wording fixes. Originals in ../_backup_pre_review/evo_ep05/.
