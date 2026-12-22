# Review log — A Power BI Technician Dashboard for MRI Evolution (evo_ep08)

**Presenter:** Mei (guest from the data and reporting area), as instructed; the guest role is explained in the first 30 seconds ("Ada has lent me her series for one episode") and Ada is named as returning next episode. Peer review suggested Ada; the coordinator's instruction (Mei) was followed.

**Process note:** no sub-agent tool was available in this session, so both reviews are adversarial self-reviews by the writing agent plus the automated lint (`_work/build.py --presenter Mei`), the visual-family check (`_work/family.py`, `_work/runs.py`) and the v1-overlap measure (`_work/v1kept.py`). Not truly independent; one fresh-eyes read is recommended before narration.

## Cycle
1. **Draft 1:** restructured as a build (peer brief: route → DAX → RLS as two users → phone layout); Power BI vs Agora Insights vs SSRS positioned honestly (research gap); hosted-service data-route caveat; worked values 75% / 60% shown as a validation table; the 90.24% vs 90.33% pair turned into a UTC time-zone story (42 jobs; 42,169 and 42,127 of 46,683).
2. **Review 1 (harsh):** v1 overlap **52%** — draft followed the v1 script almost line by line; only 1,351 words; two code panels back to back; 4 photos, 3 kinetic.
3. **Revision 1:** every narration line rewritten from scratch (fresh wording, same verified facts); added built-in test, staging responsibilities, breach-watch measure, people mapping for RLS, supervisor use of breach watch, maps tap; second code panel replaced by an animated chart.
4. **Review 2:** runtime ≈ 11:40 (short); fixed with two additions; family runs fixed by the addendum tool.
5. **Final.** Facts re-checked: refresh limits 8 / 48 per day (Microsoft Learn); RLS applies to Viewer role only; `TODAY()`/`NOW()` evaluate in UTC in the service; mobile layout rules.

## Lint (final)
Narration 1779 words ≈ 11:52 at 150 wpm, plus ~10 s end-card music (target 12:00–14:30; cap 15:00). Article 2558 words. Photo/B-roll scenes (photo family) 10, v1-style slide scenes 11, runs of 3+ same family: none. Kinetic 6, challengers 2, building diagrams 5, charts/counters 8, presenter/PiP 6, layout templates 19; same template back to back: []; longest estimated still [8.8, 'S23']; hook first, roadmap, 8 chapter wipes, recap, teaser and end card present; AI-presenter line after the hook; MRI non-affiliation line spoken. All cues parse with the engine's own loader (mas92_v3_from_scenecues.load). Visual addendum (22 Dec 01:40) applied: every scene tagged family=drawn|photo|slide with stock query and drawn fallback on photo scenes. gate_v3.py itself needs rendered shots.json (no rendering per brief), so the gate was not run; counts above are the cue-level equivalents.

## Scores (1–5)
| | Accuracy | Depth | Hook/interest | Improvement vs v1 | Confidentiality | House style |
|---|---|---|---|---|---|---|
| Before (peer review) | 5 | 5 | 2 | 3 | 4 | 3 |
| After (self-assessed) | 5 | 5 | 4 | 4 | 4 | 5 |

Confidentiality stays at 4: a Power BI technician dashboard on MRI Evolution data resembles past reporting work (peer review). Nothing identifying was added; all figures synthetic.

**v1 kept:** 18% of version-1 narration sentences survive in narration + article (target < 30%).

## Open points for Flavio
- Confirm you are happy with Mei guesting in Ada's series (peer review preferred Ada).
- Build the real on-screen Power BI walkthrough from the Azure demo DB if you want screen recordings instead of drawn mock-ups (peer brief).
- No merge recommended.

## Independent review (22 Dec 2026, separate agent)
See ../INDEPENDENT_REVIEW.md: added substance and scenes (speech now >= 12:45), distinct opening layout, fact and wording fixes. Originals in ../_backup_pre_review/evo_ep08/.
