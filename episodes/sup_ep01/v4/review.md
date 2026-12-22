# Review log: What Good Level 1 to Level 3 Support Looks Like (sup_ep01)

Rewrite v4.0, 22 Dec 2026. Presenter: Ada.

Inputs:
- SUP_Ep01_Article_v2.2_FINAL.md (Drive)
- episodes/sup_ep01/script.md (v3.2)
- /home/claude/peer/evo_sup.md
- /home/claude/research/evo_sup_evom.md

**Process note:** the brief asks for reviews by separate sub-agents. This sub-orchestrator had no tool to spawn them. Both review passes were therefore done here, as harsh full read-throughs of the narration and article, backed by scripts:
- `_tools/check.py`: cue structure, runtime, visual minimums, house-style and confidentiality lint.
- `_tools/family.py`: visual-family alternation.
- `_tools/v1kept.py`: share of v1 text kept.

The scores below are self-assessed until someone independent reviews them.

## Cycle

1. **Draft 1.** A new spine: one synthetic ticket followed through every level, with a running cost meter based on MetricNet benchmark costs per handling. The level-by-level lists from v1 were dropped.

2. **Review 1 found:**
   - 1,392 words (about 9:40), under the 12:00 floor.
   - Six kinetic scenes carried 18 to 35 spoken words.
   - Several scenes held for more than 12 s.
   - Missing content: handovers, data-fix controls, a worked shift-left example.
   - A date contradiction: "since 2 Sept" against "waited 11 days".

3. **Revision 1:**
   - Added: the case-file handover, ticket types, the supported-route rule, queue types, five data-fix controls, the vendor escalation route, the shift-left value ($8,460 a month) and a "try this week" step.
   - Split the long kinetic scenes.
   - Fixed the dates: rejected on 19 Sept, waited 11 days, then 9 more while the ticket bounced.

4. **Review 2 found:**
   - The narration said "second habit" after three habits had already been named.
   - "Eight days of bounce" contradicted the nine-day story.
   - The hook ran 8.4 s before the title slide.

   All three are fixed.

5. **Addendum (22 Dec 01:40) applied:**
   - Every cue is tagged drawn, photo or slide.
   - Four real-photo scenes were added, and the presenter intro sits over a real photo plate. Totals: 11 photo, 23 slide, 28 drawn.
   - No more than 2 scenes in a row come from the same family.
   - Every photo scene has a `query=` and a drawn `fallback=`.

6. **Final:**
   - Self-check passes 15 of 15; see `.selfcheck.txt`.
   - Narration: 1,860 words, about 12:48 including the end card.
   - Article: 3,030 words, not counting code.

## Required fixes
- **"What is new in version 2.1" opening:** removed. There is no changelog or version text anywhere.
- **Scenario 3:** removed. It duplicated the month-end episode.
- **Research data used:**
  - MetricNet cost per ticket by level: $22, $69, $104, $221 and $599.
  - HDI percent resolved Level 1 capable: average 17.8%, range 2.7 to 35.1%, top quartile below 10.4%.
  - Strict single point of contact: 12.2% against 25.3% without one.
  - MRI G-Cloud 15 response targets (live call, 3 h, 6 h) are response times, not resolution times, plus MRI's escalation path.
  - IBM: Maximo 7.6.1.x base support ended on 30 Sep 2025, and extended support requires 7.6.1.3 or later.
  - Power BI turns off a scheduled refresh after four failures.

  All of these were re-verified on 21–22 Dec 2026 and are cited in the article.
- **Credits and disclaimers:** Bruno Portaluri is credited. The MRI non-affiliation line is spoken and printed.

## Scores (1–5)

| | Accuracy | Depth | Hook | Improvement vs v1 | Confidentiality | House style | Average |
|---|---|---|---|---|---|---|---|
| Before (peer review) | 4 | 4 | 2 | 3 | 5 | 1 | 3.17 |
| After (self-assessed) | 5 | 4 | 5 | 5 | 5 | 4 | 4.67 |

## v1 text kept
- 10 of 192 paragraphs, or **5.2%**, at a similarity of 0.75 or more.
- 10.4% at a similarity of 0.6.

## Open for Flavio
- Are you happy with US-dollar IT benchmarks in a UK-facing episode? They are labelled with their source.
- The challenger voice has not been chosen yet.
- You could add one "where Evolution bites you" tip of your own.
