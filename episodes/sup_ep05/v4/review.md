# Review log: Worked Example — A Six-Week Hypercare Plan After an MRI Evolution Go-Live (sup_ep05)

Rewrite v4.0, 22 Dec 2026. Presenter: Ada. The peer review recommends merging this episode with the hypercare design episode.

**Process note:** no sub-agent tool was available. Both review passes were done here, backed by scripts. The scores are self-assessed.

## Merge recommendation for Flavio
This is the same recommendation as in sup_ep02/review.md. The episode boundaries stay as they are.
- This episode is the execution diary.
- The design episode covers the criteria, the tolerance and the decision rights.

Both use the same four exit criteria and the same 0.5% tolerance. If you want one video, use this episode as the spine and add the design episode's chapters on exit scoring and decision rights. The result would run about 14 minutes.

## What changed
- **Confidentiality.** v1 described an FM company moving a contract for 120 sites in four regions. That closely resembled past work. It is now the in-house estates team of a fictional private hospital group:
  - 14 hospitals and 6 clinics, staffed 24/7;
  - 21,500 assets, 6,800 schedules and 160 engineers;
  - two checks a day;
  - no contract, no regions, no "Organisation D".
- **Hook.** In week two, engineers at five hospitals find four times their usual planned work. This is the frequency-unit problem, now at second 0.
- **Frequency problem.** It is now plausible and teaches how the import template works: the template's unit column was left blank and defaulted to weeks. MRI's import-template route comes from G-Cloud 15. Five whys were added.
- **Numbers, all checked:**
  - Tickets per week: 92, 58, 37, 26, 15, 8.
  - Level 1 resolution rose from 45% to 71%.
  - The interface error rate is reported both as an average day and as the worst day, against the single 0.5% tolerance. The worst day is within tolerance from week 3.
  - The last P2 closed on day 19, and the exit came on day 29.
  - 53 of 92 tickets (58%) were "how do I" questions.
  - The effort table totals 175 person-days in both rows and columns.
- **Research used:**
  - MRI's train-the-trainer approach, with end-user training excluded (this explains the 58%).
  - Import templates.
  - The Power BI rule that switches off refresh after four failures.
  - Microsoft and Panorama exit criteria, applied through the design episode.

## Cycle
1. **Draft 1.**
2. **Review 1 found:**
   - The script was only 1,445 words.
   - There were too few photo and kinetic scenes.
   - Two kinetic scenes were too long.
   - The narration said "worst under a tenth" while the data showed 0.15%, a contradiction.
3. **Revision 1:**
   - Added: the Go-Live timing, super users, the KI-07 field-limit issue, the five whys, a rehearsed reconciliation, the evidence pack and the effort total, notes on adapting the plan, and a "try before Go-Live" action.
   - Fixed the interface wording.
   - Replaced back-to-back checklists with a lessons matrix.
4. **Review 2 found:**
   - The hook ran 8 s before the title.
   - Runtime sat at the floor.
   Both were fixed: the hook was shortened, and the HR-fix detail was added.
5. **Addendum applied:**
   - Visual families tagged: 9 photo, 18 slide, 23 drawn.
   - No more than two scenes in a row from one family.
   - Two photos added, and the presenter intro set over a photo plate.
6. **Final:**
   - Self-check: 15 of 15 pass.
   - Script: 1,783 words, about 12:18.
   - Article: 2,990 words.

## Scores (1–5)

| | Accuracy | Depth | Hook | Improvement vs v1 | Confidentiality | House style | Average |
|---|---|---|---|---|---|---|---|
| Before (peer review) | 5 | 4 | 3 | 3 | 4 | 3 | 3.67 |
| After (self-assessed) | 5 | 4 | 5 | 4 | 5 | 4 | 4.50 |

## v1 content kept
- 18 of 156 paragraphs (**11.5%**) at a similarity threshold of 0.75.
- 23.1% at a threshold of 0.6.

## Open for Flavio
- The runtime (about 12:18 at 150 wpm) is close to the floor. If the Ada voice reads faster than that, add about 60 words to the "adapting" section.
- Decide on the merge.
