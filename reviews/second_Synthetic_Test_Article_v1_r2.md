# Second review: Synthetic_Test_Article_v1_r2

Reviewed 2026-12-12T18:03:23Z by second_review v1.1. Gate: **BLOCK**.

## AI second opinion (gemma-4-31b-it): NOT_GREEN

The article contains dangerous technical advice and prohibited commercial claims. It also includes factual errors regarding product lifecycles and AI-generated filler phrases.

- HIGH | 5 | "With 20 years of experience we guarantee a clean cutover for a day rate of £450." | Contains prohibited experience claim, guarantee, and pricing | Fix: Remove sentence entirely.
- HIGH | 1 | "run DELETE FROM WORKORDER to clear the target" | Dangerous technical advice; direct SQL deletion violates referential integrity and business logic | Fix: Remove or replace with approved data migration procedures.
- HIGH | 1 | "Maximo 7.6 reached end of support in 2019" | Factually incorrect support date | Fix: Verify against IBM documentation and correct date.
- MEDIUM | 4 | "In today's fast-paced world" | AI stock phrase/filler | Fix: Remove.
- LOW | 6 | "how to optimize MAS Work Order Data Before a Migration" | Title is not capitalized | Fix: Capitalize the first letter of the title.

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
