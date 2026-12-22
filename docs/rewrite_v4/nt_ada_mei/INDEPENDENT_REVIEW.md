# Independent review: Ada (nt_07, 08, 10, 11, 13, 14, 22, 24) and Mei (nt_19, 20, 21, 23) rewrites

Reviewer: a separate agent with fresh eyes. It did not write these episodes. Date: 22 December 2026.
Read: BRIEF.md and its addendum, peer review `/home/claude/peer/ai92_nt_bsad.md`, research `/home/claude/research/ai_reporting_nt_bsad.md`, every narration in full, and src.txt, scenecues.md (pre-gate) and article.md (structure, openings, sources, inserted sections) for each episode.
Backups of every file before this pass: `_backup_pre_review/<key>/`. Fix scripts: `_tools/review_fix/`.

## Verdict

These are real rewrites, not polish. Version-1 paragraphs kept: 0–20% (tool `_tools/overlap.py`). Every episode opens on a number or a story. Spoken field lists are gone, and every episode has a worked synthetic example with arithmetic that checks out. Most published facts verified correctly (see below).

The weaknesses found and fixed in this pass:
1. Runtimes sat on the floor.
2. Articles were under target.
3. On-screen roadmaps contradicted the spoken ones.
4. An internal house-style note sat in a public article.
5. The AI presenter claimed first-person experience.
6. All 12 recaps used one identical sentence.

Still open: one structural sameness issue that needs a decision (see "Not fixed").

## Fixes applied (all 12 unless stated)

| # | Problem found | Fix |
|---|---|---|
| 1 | Runtime 12:00–12:08 incl. wipes and end card, on the 12:00 floor | About 90–100 words of new substance per episode, each with its own new scene. New runtimes are **12:38–12:46**, with speech alone at 12:13–12:22 |
| 2 | 10 of 12 articles under 2,500 words (2,307–2,498) | A new subsection with the same substance as the narration addition, plus verified sources. All articles are now **2,535–2,947** words |
| 3 | On-screen roadmap said "Six stops" while Ada said "Seven stops" (nt_10, nt_11, nt_13, nt_22) | Changed to "Seven stops" (seven steps in each) |
| 4 | nt_21 article line 9: internal "House-style note" in the public text | Removed. The SSRS naming decision stays open for Flavio (below) |
| 5 | AI presenter speaking as a person: "I counted" (nt_07), "first draft I see/I usually see" (nt_07, nt_08) | Changed to "a review counted" and "we see" (SCAITECHS voice). An AI-labelled presenter must not claim personal experience |
| 6 | All 12 closes opened "Four things to take away" | Recap openers varied per episode (11 changed; nt_22 kept) |
| 7 | nt_19: Cognos three-author limit cited only as "practitioners say" | Now also sourced to an IBM Community licensing explainer (Jan 2024): MAS-data-only, no more than 3 administrative users who create content. Hook wording, article opening and disclaimer updated |
| 8 | nt_24 hook: "only 15%…" with no attribution | Now attributed in speech to SFG20's 2026 survey |
| 9 | nt_13: mobile app unnamed | "MRI Evo GO" (formerly FSI GO, App Store) in narration and article, with source |
| 10 | Longest gap between visual events 11–12 s in nt_10, nt_14, nt_20, nt_21 (target 6 s) | Build steps added. Every episode is now ≤10.6 s (mean 3.8–5.0 s) |
| 11 | nt_08: new scene created a run of three drawn scenes | Architecture scene in chapter 3 set to family=slide. Pre-gate: 0 runs of three |

The substance added to each episode:
- **nt_07:** the People-application workflow delegate (from/to dates) as a second layer beside role fallbacks.
- **nt_08:** quote against invoice tolerance (the "second number").
- **nt_10:** a monthly export-and-compare of controlled lists, to catch unlogged drift.
- **nt_11:** testing escalations at the two UK clock changes.
- **nt_13:** a set-code naming convention that exposes duplicates (1,900 → 312 pairs, synthetic).
- **nt_14:** landlord gas safety's two-month early window, the case where **calendar** is right for a statutory test (HSE, 2018 amendment).
- **nt_19:** BIRT concurrency cap and the background queue. The property name and default are hedged as "check your release".
- **nt_20:** limits of the included Cognos: MAS data only, and joining other data needs full licences.
- **nt_21:** RLS doesn't apply to workspace Admin, Member or Contributor roles, and paginated security must filter on the built-in User ID, never on a parameter (Microsoft Learn).
- **nt_22:** the bid return table (hours by colour) that exposed a misread scope.
- **nt_23:** a rerunnable snapshot (delete then insert, definition version, alert on silence), with SQL for DB2, ORACLE and SQL SERVER. The article also adds: check KPI history before building.
- **nt_24:** TUPE employee liability information at least 28 days before transfer (Acas), and competences loaded as skills with expiry dates.

## Facts verified live (22 Dec 2026)

- **Power BI prices.** Pro is $14 and PPU $24 per user per month from 1 Apr 2025 (Microsoft Fabric Community announcement). The previous prices were $10 and $20 (The Register, 2 Apr 2025). nt_20's arithmetic is correct: 400 × $14 × 12 = $67,200, 440 × $14 × 60 = $369,600, and $5,000 / 14 ≈ 357.
- **Cognos in MAS.** The entitlement is limited to MAS data, and no more than 3 administrative users can create content. More administrators, or other data sources, need Cognos licences (IBM Community, "Cognos licensing clarified", 12 Jan 2024).
- **SFG20.**
  - "In 1990, BESA created SFG20" (sfg20.co.uk/who-are-sfg20; also what-is-sfg20).
  - "Over 700 updates made annually" and "over 1,500 schedules" (what-is-sfg20). The FAQ says over 2,000. nt_22 already quotes the range honestly.
  - Four criticality colours (FAQ).
  - MRI integration: "Your Facilities-iQ Professional subscription entitles you to integrate via its inclusive API" (sfg20.co.uk/products/software-integration/mri-software). nt_22's claim is correct. The research dossier's doubt is resolved.
- **SFG20 State of FM 2026** (Electrical Times, 21 Apr 2026): 15% fully accurate, 38% don't update or don't know, monthly updates 13%. nt_14 and nt_24 are correct. The headline's "less than 2 in 5" is not a figure in the article, so don't use it.
- **MRI mobile app.** The current App Store name is **MRI Evo GO**. Some regional store URLs still say fsi-go.
- **Gas safety.** The annual check can be done up to 2 months early and keep the original deadline (HSE FAQ, 2018 amendment). The narration says "since twenty eighteen", not a month.
- **TUPE.** Employee liability information is due at least 28 days before the transfer (Acas).
- **Power BI RLS.** It restricts Viewer only, not Admin, Member or Contributor (Microsoft Learn).
- **Unchanged and already sourced by the writers:**
  - SSRS 2022 is the last version, supported to 11 Jan 2033, and PBIRS comes with paid SQL Server 2025 editions without SA.
  - MRI acquired FSI on 16 Aug 2021, and it was renamed on 15 Jun 2022.
  - The HTML workflow designer arrived at 7.6.0.6.

## Scores (1–5)

"Before" is this reviewer's score of the files as received. "After" is the score once this pass's fixes were in.

| Episode | Accuracy | Depth | Hook | vs v1 | Confid. | House style | Avg before → after | v1 kept | Runtime now | Article words |
|---|---|---|---|---|---|---|---|---|---|---|
| nt_07 Maximo workflow | 4 | 5 | 4 | 5 | 4→5 | 4 | 4.2 → 4.5 | 0% | 12:42 | 2,947 |
| nt_08 MRI Concept workflow | 4 | 4 | 4 | 5 | 4→5 | 5 | 4.2 → 4.5 | 0% | 12:40 | 2,715 |
| nt_10 MRI Evo configuration | 4 | 4→5 | 4 | 4 | 5 | 3→5 | 4.0 → 4.5 | 20% | 12:46 | 2,669 |
| nt_11 MRI Evo automation | 4 | 5 | 5 | 5 | 5 | 3→5 | 4.3 → 4.8 | 0% | 12:46 | 2,656 |
| nt_13 Instruction sets | 4 | 5 | 5 | 5 | 5 | 3→5 | 4.3 → 4.8 | 0% | 12:45 | 2,575 |
| nt_14 PPM classes | 4→5 | 5 | 5 | 5 | 5 | 5 | 4.7 → 5.0 | 0% | 12:41 | 2,612 |
| nt_19 BIRT/Cognos/OpDash | 3→4 | 5 | 4 | 5 | 5 | 4 | 4.2 → 4.5 | 6% | 12:38 | 2,616 |
| nt_20 Cognos vs Power BI | 5 | 4→5 | 5 | 5 | 5 | 4 | 4.5 → 4.8 | 0% | 12:45 | 2,555 |
| nt_21 BIRT → Microsoft | 5 | 4→5 | 5 | 5 | 5 | 3→4 | 4.5 → 4.8 | 9% | 12:41 | 2,535 |
| nt_22 SFG20 | 4→5 | 4 | 5 | 4 | 5 | 3→5 | 4.2 → 4.7 | 20% | 12:38 | 2,629 |
| nt_23 Start Centers → Power BI | 4 | 4→5 | 5 | 5 | 5 | 5 | 4.5 → 4.8 | 0% | 12:40 | 2,645 |
| nt_24 First 90 days | 4→5 | 5 | 5 | 5 | 5 | 5 | 4.8 → 5.0 | 0% | 12:44 | 2,691 |
| **Average** | | | | | | | **4.37 → 4.71** | **4.6%** | | |

Evidence for the low marks before fixes:
- **House style 3:** the roadmap mismatch (nt_10, nt_11, nt_13, nt_22) and the internal note in a public article (nt_21).
- **Confidentiality 4:** the AI presenter's first-person experience claims (nt_07, nt_08).
- **Accuracy 3 (nt_19):** the hook rested on unsourced forum talk.
- **Depth:** a runtime on the floor, and articles under target.

Remaining 4s:
- **nt_10 and nt_22, v1 kept:** 20% of v1 paragraphs are kept, and 29% of v1 five-word phrases are reused.
- **nt_08, depth:** it measures from the outside because no MRI schema is public.
- **nt_19, accuracy:** the concurrency property default is hedged rather than documented.
- **nt_07, accuracy:** MCP workflow tools are sourced to partner write-ups only.

## Not fixed: needs a decision or a bigger pass

1. **One skeleton in all 12 videos.** Every episode runs the same sequence:
   - a photo hook, then a title slide;
   - an intro of presenter → timeline;
   - chapters that all open on a photo plate;
   - a close of pip → presenter → end card;
   - the same closing sentence ("Thanks for watching. The presenter and voice are AI-generated.").

   The heroes and hooks differ, but the rhythm is identical. That is the "same continuity" problem from the peer review and Flavio's addendum, at the series level. **Recommendation:** in half the episodes, open some chapters on a slide or a challenger card instead of a photo. Vary the intro (for example, roadmap as kinetic text in nt_19–23). Vary the sign-off line. That needs a src.txt restructure plus re-timing, which is outside a review pass.
2. **Merges the peer review recommended are still not done.**
   - **nt_08:** it still stands alone ("scrap or merge into NT11"). It is now differentiated by Concept legacy, quote/invoice control and outside-in measurement, but its overlap with nt_11 on escalations remains.
   - **nt_13 and nt_14:** these stay separate ("merge").
   - **nt_19, nt_20, nt_21 and nt_23:** the reporting cluster is differentiated now, but still four long videos where the peer proposed three short ones.

   Decision for Flavio.
3. **SSRS naming.** "SQL Server Reporting Services" (Microsoft's spelling) against the SQL SERVER caps rule: house-style decision for Flavio, still open (nt_19, nt_20, nt_21).
4. **The spoken word "Oracle"** in narration (nt_07, nt_08, nt_19, nt_20, nt_21, nt_24) is fine for TTS. On-screen text must render it ORACLE: confirm that the renderer's caption style does this.
5. **Speech alone is 12:13–12:22.** If the TTS voice runs faster than 150 wpm, the finished videos may land just under 12:30 incl. the end card. Check after the first recording.
6. **The engine gate (tools/gate_v3.py)** can only run after narration is recorded and rendered. Only the pre-gate was run here, and it passes on all 12.

## Files changed

For each of the 12 episodes, the files are under `/home/claude/rewrite/nt_ada_mei/<key>/`:
- `src.txt`
- `narration.md` and `scenecues.md`, rebuilt from src.txt
- `article.md`
- `review.md` (pointer to this file appended)

## Update 22 Dec 2026: "one skeleton in all 12 videos" (Not fixed #1) is now fixed

Each episode now has its own opening type (number reveal, race, decay, storm, chain reaction, failure replay, quiz, receipt, before/after, myth, direct question, mini-story), its own intro order and roadmap design, its own mix of chapter openers (photo, kinetic then photo, presenter PiP over photo, presenter then photo), its own chapter-card design, its own close, and for six episodes a running hero strip at chapter ends. Narration words are unchanged (narration.md byte-identical). The pre-gate passes on all 12. Worst pairwise similarity of the skeleton fell from 0.84 to 0.55, and of the full scene-type sequence from 0.67 to 0.56 (mean 0.51 to 0.39). Details: VARIETY.md. Tools: _tools/variety.py, variety_run.sh, variety_report.py, variety_search.py. Backup: _backup_pre_variety/.
Still open: the sign-off sentence "Thanks for watching. The presenter and voice are AI-generated." is narration, so it was left as is.
