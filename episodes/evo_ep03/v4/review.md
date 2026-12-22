# Review log — An Asset Register You Can Prove (evo_ep03)

**Process note:** no sub-agent tool was available in this session, so both reviews are adversarial self-reviews by the writing agent plus the automated lint (`_work/build.py`) and v1-overlap measure (`_work/v1kept.py`). Not truly independent; one fresh-eyes read is recommended before narration.

## Cycle
1. **Draft 1:** new hook (ghost AHU, moved here from the university case per peer brief), SFG20 State of FM 2026 statistics, four-property trust score with a sample walk, ghost-visit counter 112 → 0, IoT Hub link.
2. **Review 1 (harsh):** 1,388 words (≈9:15), under the floor; v1 overlap 28% (granularity questions, attribute matrix wording and the 412-row onboarding example were v1 verbatim); 3 photos; back-to-back matrices; onboarding arithmetic inconsistent (chart said 20 problems, narration 32).
3. **Revision 1:** new onboarding example (synthetic sports centre, 386 → 383 rows, issue table reconciled); all v1 sentences re-expressed; added fire-door/light-fitting decision table, barcode blocks, rolling verification, software-vs-spreadsheet accuracy (verified on Government Business copy of the SFG20 report, 22 Dec 2026), BS 8544 grades and the four criticality colours (verified on GOV.UK).
4. **Review 2:** kinetic scenes carrying 16–25 spoken words (over 6 s on screen); one cue had narration appended to the cue line (would have been read as speech); one kinetic scene had no words.
5. **Revision 2:** split long kinetic scenes into PiP/metric scenes, repaired the cue line, gave every kinetic card a short line of its own. Arithmetic: 34/40 = 85%; 112 × £85 = £9,520; 386 − 3 = 383.
6. **Final.**

## Lint (final)
Narration 1868 words ≈ 12:27 at 150 wpm, plus ~10 s end-card music (target 12:00–14:30; cap 15:00). Article 2601 words. Photo/B-roll scenes (photo family) 13, v1-style slide scenes 9, runs of 3+ same family: none. Kinetic 6, challengers 2, building diagrams 7, charts/counters 9, presenter/PiP 12, layout templates 19; same template back to back: []; longest estimated still [7.8, 'S14']; hook first, roadmap, 7 chapter wipes, recap, teaser and end card present; AI-presenter line after the hook; MRI non-affiliation line spoken. All cues parse with the engine's own loader (mas92_v3_from_scenecues.load). Visual addendum (22 Dec 01:40) applied: every scene tagged family=drawn|photo|slide with stock query and drawn fallback on photo scenes. gate_v3.py itself needs rendered shots.json (no rendering per brief), so the gate was not run; counts above are the cue-level equivalents.

## Scores (1–5)
| | Accuracy | Depth | Hook/interest | Improvement vs v1 | Confidentiality | House style |
|---|---|---|---|---|---|---|
| Before (peer review) | 4 | 4 | 2 | 3 | 5 | 4 |
| After (self-assessed) | 5 | 5 | 4 | 4 | 5 | 5 |

**v1 kept:** 3% of version-1 narration sentences survive in narration + article (target < 30%).

## Open points for Flavio
- The SFG20 ↔ Evolution integration is described from a public SFG20/MRI webinar page; which editions support it is phrased as "confirm with both companies".
- Replacement-at-point-of-work prompt depends on configuration and mobile set-up: phrased as "test it as a journey". Add your own Evolution tip if you have one.
- The 4-grade condition scale in v1 was replaced by the BS 8544 scale quoted by the government standard.
- No merge recommended.

## Independent review (22 Dec 2026, separate agent)
See ../INDEPENDENT_REVIEW.md: added substance and scenes (speech now >= 12:45), distinct opening layout, fact and wording fixes. Originals in ../_backup_pre_review/evo_ep03/.
