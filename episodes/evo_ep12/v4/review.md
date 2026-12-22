# Review log — Case Study: 300 Sites Into MRI Evolution in Twelve Weeks (evo_ep12)

**Process note:** no sub-agent tool was available in this session, so both reviews are adversarial self-reviews by the writing agent plus the automated lint (`_work/build.py`), the visual-family check (`_work/family.py`, `_work/runs.py`) and the v1-overlap measure (`_work/v1kept.py`). Not truly independent; one fresh-eyes read is recommended before narration.

## Cycle
1. **Draft 1:** hook per peer brief (312 sites, 41,000 rows, 2,700 descriptions, twelve weeks); Pareto head/tail; 30-site sample; two rehearsals; balance 9,800 + 30,950 + 250 = 41,000; contract PPM test; first 90 days; "illustrative extensions" cut (peer); the "0.92F = 88" derivation turned into a plain statement (per 100 listed rows, ~88 real, ~96 on site).
2. **Review 1 (harsh):** 1,469 words; v1 overlap 24% in narration alone (the case was publishable, so draft 1 leaned on v1 phrasing); only 4 photos; non-affiliation kinetic card carried 18 words; named fictional companies from v1 ("DEMO FM Services", "DEMO Retail Group") dropped for neutral descriptions.
3. **Revision 1:** every retained sentence re-expressed; added certificate handling, lookup-table fix for 3,900 site names, workshop format, keyword coverage (~94%), rehearsal timing (11 h), refrigeration counts (64 vs 52), certificate naming, helpdesk first-week log. Rejects rehearsal 2 set to 28 (peer: "< 31"). Teaser now points to the Support and Hypercare series (last episode of this series).
4. **Review 2:** two scenes held 20 s; a teaser photo sat next to the non-affiliation photo; fixed.
5. **Final.** Arithmetic: 312 − 7 − 5 = 300; 9,800 + 30,950 + 250 = 41,000; 118 + 84 + 48 = 250; 88/0.92 = 95.7.

## Lint (final)
Narration 1797 words ≈ 11:59 at 150 wpm, plus ~10 s end-card music (target 12:00–14:30; cap 15:00). Article 2537 words. Photo/B-roll scenes (photo family) 12, v1-style slide scenes 9, runs of 3+ same family: none. Kinetic 6, challengers 2, building diagrams 4, charts/counters 12, presenter/PiP 10, layout templates 18; same template back to back: []; longest estimated still [7.8, 'S32']; hook first, roadmap, 8 chapter wipes, recap, teaser and end card present; AI-presenter line after the hook; MRI non-affiliation line spoken. All cues parse with the engine's own loader (mas92_v3_from_scenecues.load). Visual addendum (22 Dec 01:40) applied: every scene tagged family=drawn|photo|slide with stock query and drawn fallback on photo scenes. gate_v3.py itself needs rendered shots.json (no rendering per brief), so the gate was not run; counts above are the cue-level equivalents.

## Scores (1–5)
| | Accuracy | Depth | Hook/interest | Improvement vs v1 | Confidentiality | House style |
|---|---|---|---|---|---|---|
| Before (peer review) | 5 | 5 | 4 | 3 | 4 | 2 |
| After (self-assessed) | 5 | 5 | 5 | 4 | 4 | 5 |

Confidentiality stays at 4: an FM provider onboarding a large estate onto MRI Evolution resembles past migration work (peer review). The retail sector framing is generic and nothing identifying was added; consider whether you want the sector changed.

**v1 kept:** 6% of version-1 narration sentences survive in narration + article (target < 30%).

## Merge recommendation for Flavio
See the method episode's review: keep both (method → case); if merged, this case is the spine with the eight method steps as on-screen markers.

## Independent review (22 Dec 2026, separate agent)
See ../INDEPENDENT_REVIEW.md: added substance and scenes (speech now >= 12:45), distinct opening layout, fact and wording fixes. Originals in ../_backup_pre_review/evo_ep12/.
