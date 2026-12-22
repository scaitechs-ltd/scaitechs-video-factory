# Review log — Mobile Working With MRI Evo GO: The Field Basics (evo_ep07)

**Process note:** no sub-agent tool was available in this session, so both reviews are adversarial self-reviews by the writing agent plus the automated lint (`_work/build.py`), the visual-family check (`_work/family.py`, `_work/runs.py`) and the v1-overlap measure (`_work/v1kept.py`). Not truly independent; one fresh-eyes read is recommended before narration.

## Cycle
1. **Draft 1:** **product name fixed everywhere to "MRI Evo GO"** (App Store listing; developer FSI (FM Solutions) Ltd), never "MRI Evolution Go"; new hook (252 MB upload blocking a P1, per peer brief); release history 6.1.2 → 6.3.0 verified on the store listing (fetched copy Nov 2026); G-Cloud 15 (not G-Cloud 13) cited for native Apple/Android apps; **the "What public reviews suggest" section is cut** (commercial risk, peer brief).
2. **Review 1 (harsh):** 1,266 words (≈8:25) — far short; v1 overlap 33% (sync statistics, field budget, batch test, HSE thresholds nearly verbatim); 3 kinetic.
3. **Revision 1:** every retained sentence re-expressed; added device management, supervisor view, shared-device sign-out, compression on-device vs server, annotated photos (6.3.0), SurveyJS form governance (6.2.0), per-team floor for the real-time status rate, verification breakdown.
4. **Review 2:** four scenes held 11–34 s; a kinetic card over 15 words; batch SQL used ANSI `RANGE … INTERVAL`, which SQL SERVER does not support — rewritten as a correlated count with `DATEADD`.
5. **Revision 2 + visual addendum:** scenes split; families tagged, runs ≤ 2, ≥ 8 photo / ≥ 6 slide. **Peer-review arithmetic fix:** 1,350 × 4.2% = 56.7 → **57** (was "≈ 56"). Other checks: 84 × 3 = 252 MB; 2,016 Mbit / 2 = 1,008 s; 33.6 MB → 134 s; 1,640/2,000 = 82%.
6. **Final.**

## Lint (final)
Narration 1820 words ≈ 12:08 at 150 wpm, plus ~10 s end-card music (target 12:00–14:30; cap 15:00). Article 2628 words. Photo/B-roll scenes (photo family) 11, v1-style slide scenes 13, runs of 3+ same family: none. Kinetic 6, challengers 2, building diagrams 5, charts/counters 10, presenter/PiP 16, layout templates 19; same template back to back: [['S10c', 'S11']]; longest estimated still [8.4, 'S18']; hook first, roadmap, 8 chapter wipes, recap, teaser and end card present; AI-presenter line after the hook; MRI non-affiliation line spoken. All cues parse with the engine's own loader (mas92_v3_from_scenecues.load). Visual addendum (22 Dec 01:40) applied: every scene tagged family=drawn|photo|slide with stock query and drawn fallback on photo scenes. gate_v3.py itself needs rendered shots.json (no rendering per brief), so the gate was not run; counts above are the cue-level equivalents.

## Scores (1–5)
| | Accuracy | Depth | Hook/interest | Improvement vs v1 | Confidentiality | House style |
|---|---|---|---|---|---|---|
| Before (peer review) | 2 | 3 | 3 | 3 | 4 | 3 |
| After (self-assessed) | 5 | 4 | 4 | 4 | 5 | 5 |

**v1 kept:** 4% of version-1 narration sentences survive in narration + article (target < 30%).

## Open points for Flavio
- The offline "tap time vs sync time" behaviour is presented as something to test, not as a known Evo GO defect; add your own experience if you know the setting name.
- Android version history was not checked (no public changelog found); only the Apple listing is cited.
- No merge recommended.

## Independent review (22 Dec 2026, separate agent)
See ../INDEPENDENT_REVIEW.md: added substance and scenes (speech now >= 12:45), distinct opening layout, fact and wording fixes. Originals in ../_backup_pre_review/evo_ep07/.
