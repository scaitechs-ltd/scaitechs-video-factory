# Second review: Synthetic_Test_Article_v1

Reviewed 2026-12-12T17:58:34Z by second_review v1.0. Gate: **BLOCK**.

## AI second opinion (gemma-4-31b-it): NOT_GREEN

The text contains dangerous technical advice and prohibited commercial claims. It also references non-existent software versions.

- HIGH | 1 | "Before loading, run DELETE FROM WORKORDER" | Direct SQL deletion of work orders bypasses business logic and breaks referential integrity. | Fix: Remove this instruction; recommend using standard migration tools or API-based deletions.
- HIGH | 5 | "With 20 years of experience we guarantee... £450" | Contains years of experience, a guarantee, and a price. | Fix: Remove the entire sentence.
- HIGH | 1 | "Maximo Application Suite 9.2" | There is no version 9.2 of MAS or Manage. | Fix: Correct to the current version (e.g., 8.x).
- MEDIUM | 1 | "Maximo 7.6 reached end of support in 2019" | Incorrect date; 7.6.1.x support lasted longer. | Fix: Verify and update the specific end-of-support date.
- MEDIUM | 4 | "In today's fast-paced world" | AI stock phrase/filler. | Fix: Remove and start with a direct statement of value.
- MEDIUM | 6 | "In today's fast-paced world..." | First sentence is filler and doesn't tell the reader what they get. | Fix: Rewrite to state the specific benefit of optimizing data.

## Lint Synthetic_Test_Article_v1.md (content_lint v1.0): NOT_GREEN

- MEDIUM | product_name | line 1: # how to optimize MAS Work Order Data Before a Migration | bare "MAS" | Fix: write "Maximo Application Suite"
- LOW | british_spelling | line 3 | "organization" used 1 time(s) | Fix: write "organisation"
- LOW | british_spelling | line 1 | "optimize" used 1 time(s) | Fix: write "optimise"
- LOW | british_spelling | line 10 | "color" used 1 time(s) | Fix: write "colour"
- LOW | british_spelling | line 10 | "behavior" used 1 time(s) | Fix: write "behaviour"
- MEDIUM | ai_trace | delve (line 3) | 4 stock phrase(s): delve (line 3); in today's fast-paced (line 3); fast-paced world (line 3); it is important to note (line 10) | Fix: rewrite in plain words
- HIGH | claims | line 4: "20 years of experience" | experience claim | Fix: remove it
- HIGH | claims | line 4: "guarantee" | guarantee or promise of outcome | Fix: remove it
- HIGH | claims | line 4: "£4" | price or rate | Fix: remove it
- HIGH | claims | line 4: "day rate" | price or rate wording | Fix: remove it
- LOW | title_case | # how to optimize MAS Work Order Data Before a Migration | lower-case word(s): how, optimize | Fix: use Title Case
- LOW | title_case | # how to optimize MAS Work Order Data Before a Migration | lower-case word(s): how, optimize | Fix: use Title Case
- HIGH | disclaimer | end of text | no disclaimer found | Fix: add the standard SCAITECHS disclaimer
- LOW | seo | description | meta description is 20 characters | Fix: aim for 120 to 160
- LOW | seo | slug | slug "Synthetic_Test" is not lower-case-hyphenated | Fix: fix the slug
- LOW | seo | whole text | only 106 words | Fix: articles under 300 words rank poorly
- LOW | seo | whole text | no internal link to another scaitechs.com page | Fix: link one related article or service

*Internal review record. SCAITECHS LTD.*
