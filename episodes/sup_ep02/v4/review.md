# Review log: Hypercare After a CAFM or EAM Go-Live (sup_ep02)

Rewrite v4.0, 22 Dec 2026. Presenter: Ada.

Inputs:
- SUP_Ep02_Article_v2.2_FINAL.md (Drive)
- episodes/sup_ep02/script.md (v3.2)
- the peer review
- the research pack

**Process note:** this sub-orchestrator had no sub-agent tool. Both review passes were done here, backed by `_tools/check.py`, `_tools/family.py` and `_tools/v1kept.py`. The scores are self-assessed.

## Merge recommendation for Flavio
The peer review recommends merging this episode with the six-week plan. The episode boundaries are kept, and the duplication is removed by splitting the work between the two:
- **This episode** is the design: what to decide and sign before Go-Live.
  - Exit criteria, with a scoring rule.
  - Baselines.
  - A morning check with one tolerance.
  - Decision rights and the standing fix rule.
  - People and vendor terms.
- **The six-week episode** is the execution diary. It refers back to "the design episode" and uses the same four criteria and the same 0.5% tolerance.

If you prefer a single video: use the six-week episode as the spine and insert this episode's exit-scoring and decision-rights chapters. That runs to about 14 minutes.

## Cycle
1. **Draft 1.** A new hook: in week 7, nobody can say whether hypercare is over. The housing-association and rail-depot scenarios from v1 were dropped. New examples: a logistics depot ("amber with a pattern") and a laboratory (regulated approval route).

2. **Review 1 found:**
   - 1,162 words (about 8:10).
   - Only 4 photo scenes and 5 kinetic scenes.
   - No worked example of exit scoring.
   - A vague baseline rule.

3. **Revision 1 added:**
   - three phases and entry criteria;
   - "ten days in a row", where one red day resets the count;
   - a baseline variance example (18,950 assets at cutover against 18,890; 12 unexplained become a ticket);
   - stand-up, daily note and five trends;
   - a known-issue definition and an emergency change lane;
   - the first month-end as a planned event;
   - roles and deputies, and super users;
   - Panorama's pitfalls mapped to fixes.

4. **Review 2 found:**
   - "Under 0.5%" in the narration against "at or under 0.5%" in the article.
   - "Otherwise they drift" had no referent.
   - The hook ran 9 s.

   All are fixed.

5. **Addendum applied:**
   - Families tagged: 10 photo, 18 slide, 26 drawn.
   - No more than 2 in a row from one family.
   - Two photos added, and the presenter intro is over a photo plate.
   - Every photo has a query and a fallback.

6. **Final:**
   - Self-check passes 15 of 15.
   - Narration: 1,805 words, about 12:26.
   - Article: 2,980 words.

## Required fixes
- **"What is new in version 2.1" opening:** removed.
- **One consistent interface error limit.** v1 used three different figures: under 1%, 0.5% and under 0.2%. There is now a single figure: **0.5% of messages, per interface, per day**, used in the health check, the exit criterion and the trend chart.
  - Green: under 0.1%.
  - Amber: 0.1 to 0.5%.
  - Red: over 0.5%, or any error on a sequential queue.
  - Exit: 10 consecutive working days with no red day.
  - Baseline counts use a separate rule (any unexplained movement is a ticket), so there is no second percentage.
- **Ep02 and Ep05 differentiated:** see the merge recommendation above.
- **Research data used, all re-verified on 21–22 Dec:**
  - Microsoft's Dynamics 365 implementation guide: example exit criteria, setting an end date, partner availability.
  - Panorama 2026: hypercare lasts several weeks, measurable exit criteria set before Go-Live, common pitfalls.
  - MRI G-Cloud 15: early life support for a defined period, end-user training excluded by default, train-the-trainer.
  - Power BI: refresh turned off after four failures, and paused after two months without visits.
  - IBM: end of support for Maximo 7.6.1.x.

## Scores (1–5)

| | Accuracy | Depth | Hook | Improvement vs v1 | Confidentiality | House style | Average |
|---|---|---|---|---|---|---|---|
| Before (peer review) | 3 | 4 | 2 | 3 | 5 | 1 | 3.00 |
| After (self-assessed) | 5 | 4 | 4 | 5 | 5 | 4 | 4.50 |

## v1 text kept
- 7 of 180 paragraphs, or **3.9%**, at a similarity of 0.75 or more.
- 10.0% at a similarity of 0.6.

## Open for Flavio
- Approve the 0.5% tolerance and the 65% Level 1 exit figure. Both are examples.
- Decide on the merge.
