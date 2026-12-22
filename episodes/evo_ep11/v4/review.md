# Review log — Moving Data Into MRI Evolution: Load Order Is the Migration (evo_ep11)

**Process note:** no sub-agent tool was available in this session, so both reviews are adversarial self-reviews by the writing agent plus the automated lint (`_work/build.py`), the visual-family check (`_work/family.py`, `_work/runs.py`) and the v1-overlap measure (`_work/v1kept.py`). Not truly independent; one fresh-eyes read is recommended before narration.

## Cycle
1. **Draft 1:** repositioned as the *method* (source-neutral), with a new hook (research: "where did this record come from? answer in 10 seconds"), load-order dependency graph as hero diagram (research gap), provenance stamping, versioned mapping specification, three-layer reconciliation; MRI's import-template route cited from G-Cloud 15 (research: replace the older G-Cloud 13 CSV/XML wording); SFG20 double-load pitfall (research). All arithmetic padding and "the video says" text from v2 removed (peer).
2. **Review 1 (harsh):** 1,111 words (≈7:25), well short; only 4 photos/3 kinetic; kinetic card over 6 words; overlapped the case study on head/tail mapping.
3. **Revision 1:** added scope signatures, template questions, profiling on a staging copy, hand-fix pitfall, one asset's journey, a new chapter "Four ways it goes wrong" (sourced from Buildings.com and Expansive FM failure lists), rehearsal timing, source read-only after cut-over, pointer to the Maximo series; head/tail kept to one paragraph with the numbers left to the case study.
4. **Review 2:** one scene held 49 s, later 40 s; fixed with a split and beats. Arithmetic: 3,050 + 15,210 + 140 = 18,400; rejects 62 + 41 + 25 + 12 = 140.
5. **Final.**

## Lint (final)
Narration 1782 words ≈ 11:53 at 150 wpm, plus ~10 s end-card music (target 12:00–14:30; cap 15:00). Article 2522 words. Photo/B-roll scenes (photo family) 12, v1-style slide scenes 10, runs of 3+ same family: none. Kinetic 6, challengers 2, building diagrams 5, charts/counters 7, presenter/PiP 12, layout templates 19; same template back to back: []; longest estimated still [8.9, 'S07']; hook first, roadmap, 7 chapter wipes, recap, teaser and end card present; AI-presenter line after the hook; MRI non-affiliation line spoken. All cues parse with the engine's own loader (mas92_v3_from_scenecues.load). Visual addendum (22 Dec 01:40) applied: every scene tagged family=drawn|photo|slide with stock query and drawn fallback on photo scenes. gate_v3.py itself needs rendered shots.json (no rendering per brief), so the gate was not run; counts above are the cue-level equivalents.

## Scores (1–5)
| | Accuracy | Depth | Hook/interest | Improvement vs v1 | Confidentiality | House style |
|---|---|---|---|---|---|---|
| Before (peer review) | 5 | 4 | 2 | 3 | 5 | 2 |
| After (self-assessed) | 5 | 4 | 4 | 4 | 5 | 5 |

**v1 kept:** 2% of version-1 narration sentences survive in narration + article (target < 30%).

## Merge recommendation for Flavio
The peer review recommended merging this episode into the 300-site case (or scrapping it). Boundaries were kept as instructed, and duplication removed by differentiation: this episode is now the **reusable method** (scope, dictionary, versioned mapping, load order, provenance, reconciliation layers, failure modes) with its own synthetic source; the case study is the **project under pressure** (312 sites, head/tail numbers, tiered surveys, rehearsal results, contract PPM test, first 90 days). **Recommendation:** publish both, method first; if you want a single video, use the case study as the spine and show this episode's eight steps as on-screen chapter markers (peer brief) — about 14 minutes. Also check overlap with the Maximo-to-Evolution series (load order and reconciliation appear there too); this episode points viewers to it rather than repeating it.

## Open points for Flavio
- "User-defined fields or a cross-reference table" for provenance: confirm which you prefer in Evolution from experience.

## Independent review (22 Dec 2026, separate agent)
See ../INDEPENDENT_REVIEW.md: added substance and scenes (speech now >= 12:45), distinct opening layout, fact and wording fixes. Originals in ../_backup_pre_review/evo_ep11/.
