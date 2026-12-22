# Review log — A Location Hierarchy in MRI Evolution That Survives Re-Tender (evo_ep02)

**Process note:** no sub-agent tool was available in this session, so both reviews are adversarial self-reviews by the writing agent plus the automated lint (`_work/build.py`) and v1-overlap measure (`_work/v1kept.py`). Not truly independent; one fresh-eyes read is recommended before narration.

## Cycle
1. **Draft 1:** new cold open (four ground floors, moved from 3:30 to 0:00 per peer brief), GovS 004 / FM Standard 002 as authority, coding standard built live, re-tender break as hero diagram.
2. **Review 1 (harsh):**
   - 1,474 words (≈9:50): under the 12:00 floor.
   - v1 overlap 28% before the article: the Science Block toilets call, car-park barrier, pool hall and the three tests were near-verbatim v1.
   - Only 4 photos; one kinetic card over 6 words; Uniclass and "spaces are not assets" missing (research gap).
   - Peer flag: "buildings must be associated with contracts", "location type makes a location bookable" were attributed to an uncited MRI user guide.
3. **Revision 1:** new worked examples (Library hand-dryer call; main-gate barrier recast; nursery replaces pool hall; wing/zone/department test table); Uniclass + ISO 19650 floor-code table verified on GOV.UK (19 Dec 2026 copy); acquisition/closure/refurbishment rules; trend chart for building-level calls; contract association reframed as "in the builds we've worked with … check on your release" and bookable-type claim softened to "depending on configuration".
4. **Review 2:** three scenes over 9 s without a change (S08, S27, S40); two kinetic cards over 6 words; example codes inconsistent between narration and payload (02-007 vs 01-012).
5. **Revision 2:** split scenes (pitfall card, PiP, trend chart), shortened kinetic text, aligned codes everywhere. Arithmetic: 1,960 − 214 = 1,746 ✔; 18% → 6% trend labelled synthetic.
6. **Final.**

## Lint (final)
Narration 1845 words ≈ 12:18 at 150 wpm, plus ~10 s end-card music (target 12:00–14:30; cap 15:00). Article 2697 words. Photo/B-roll scenes (photo family) 12, v1-style slide scenes 9, runs of 3+ same family: none. Kinetic 6, challengers 2, building diagrams 7, charts/counters 7, presenter/PiP 10, layout templates 19; same template back to back: []; longest estimated still [7.2, 'S28']; hook first, roadmap, 7 chapter wipes, recap, teaser and end card present; AI-presenter line after the hook; MRI non-affiliation line spoken. All cues parse with the engine's own loader (mas92_v3_from_scenecues.load). Visual addendum (22 Dec 01:40) applied: every scene tagged family=drawn|photo|slide with stock query and drawn fallback on photo scenes. gate_v3.py itself needs rendered shots.json (no rendering per brief), so the gate was not run; counts above are the cue-level equivalents.

## Scores (1–5)
| | Accuracy | Depth | Hook/interest | Improvement vs v1 | Confidentiality | House style |
|---|---|---|---|---|---|---|
| Before (peer review) | 4 | 4 | 2 | 3 | 5 | 4 |
| After (self-assessed) | 4 | 5 | 4 | 4 | 5 | 5 |

Accuracy stays 4 until Flavio confirms the two Evolution-behaviour claims below.

**v1 kept:** 5% of version-1 narration sentences survive (target < 30%).

## Open points for Flavio
- Confirm from your Evolution experience: (a) a building must be associated with a contract before work can be logged against it; (b) location type controls bookability. Both are phrased as "check on your release".
- Whether your releases support a level above site (regions) — phrased as "one to confirm".
- No merge recommended.

## Independent review (22 Dec 2026, separate agent)
See ../INDEPENDENT_REVIEW.md: added substance and scenes (speech now >= 12:45), distinct opening layout, fact and wording fixes. Originals in ../_backup_pre_review/evo_ep02/.
