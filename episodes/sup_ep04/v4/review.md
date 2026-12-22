# Review log: Worked example, escalating a data corruption issue in IBM Maximo 7.6.1.x (sup_ep04)

Rewrite v4.0, 22 Dec 2026. Presenter: Ada. The peer review rated this episode **publishable**: keep the substance, improve the visuals and the hook.

**Process note:** no sub-agent tool was available, so both review passes were done here, backed by scripts. The scores are self-assessed.

## What was kept and what changed

**Substance kept:**
- Route, don't fix: "who or what made the change?"
- Priority raised from P4 to P2, with the reason written down.
- Containment decided by the service owner, using three questions and safe mode.
- The B07 to B007 partial match.
- The extent, from A_ASSET audit plus a restored backup: 1,940 records updated, 612 moved, 38 properties (21 lost assets, 17 gained them), 147 work orders, 0 started.
- Confirmation from the data owner.
- The application route, using MxLoader (credited to Bruno Portaluri).
- Reconciliation: 140 of 140.
- The planner notice.
- The five whys.
- The safe-load design, with a 20-move threshold.
- The follow-up three months later.

**Generalised for confidentiality:** the property services company is now a fictional heritage trust with 140 historic properties. The title says "Maximo 7.6.1.x", and "Organisation C" is gone.

**Visuals and hook:**
- An odometer goes from 5 to 612 within the first 3 seconds.
- The hero diagram is an estate map: 38 pins and arrows.
- Other visuals: the priority flip, a containment grid, code showing the fragile and robust match, the correction-package stack, and a threshold chart.

**Research correction:** below Maximo 7.6.1.3, a site is not eligible for IBM's paid extended or sustained support (checked on IBM's page on 22 Dec). This is now stated in the article and spoken in the video.

## Cycle

1. **Draft 1.**
2. **Review 1 findings:**
   - only 1,419 words;
   - only 3 photos;
   - two kinetic scenes too long;
   - two photo scenes back to back.
3. **Revision 1 added:**
   - why location matters at heritage sites;
   - the in-application query;
   - the decision log;
   - why testing missed the problem;
   - the second query and a caveat on move history;
   - cancel-and-regenerate, and the correction package;
   - the format-change agreement;
   - a day-by-day timeline;
   - a "try this week" action.
4. **Review 2 findings:**
   - A build-step cue was embedded mid-sentence, so the narration would have read it aloud. Fixed.
   - "Correcting a real move back" was illogical. It now reads "putting a real move back is corruption too".
   - An ambiguous "silent one" line was reworded.
5. **Addendum applied.** Families are tagged: 9 photo, 18 slide and 24 drawn scenes, with no more than 2 in a row from the same family. Two photos were added, and the presenter intro sits over a photo plate.
6. **Final.**
   - Self-check: 15 of 15 pass.
   - Narration: 1,806 words, about 12:27.
   - Article: 2,710 words, excluding code.

## Scores (1–5)

| | Accuracy | Depth | Hook | Improvement vs v1 | Confidentiality | House style | Average |
|---|---|---|---|---|---|---|---|
| Before (peer review) | 5 | 5 | 4 | 4 | 4 | 3 | 4.17 |
| After (self-assessed) | 5 | 5 | 5 | 4 | 5 | 4 | 4.67 |

## v1 content kept
- 18 of 154 paragraphs kept (**11.7%**) at a 0.75 similarity threshold.
- 22.1% at a 0.6 threshold.

## Open for Flavio
- Confirm the A_ASSET column names (EAUDITUSERNAME, EAUDITTIMESTAMP) against your 7.6.1.x experience.
- The ORACLE and DB2 literals in the article are standard syntax, but they were not run.
