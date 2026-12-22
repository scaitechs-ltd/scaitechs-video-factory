# Independent review: Support and Hypercare rewrite (sup_ep01 to sup_ep05)

Reviewer: independent sub-agent, fresh eyes, 22 Dec 2026. I did not write these files.
Standards: /home/claude/rewrite/BRIEF.md including the 01:40 addendum. Compared against /home/claude/peer/evo_sup.md and /home/claude/research/evo_sup_evom.md.
Originals backed up to `_backup_pre_review/<episode>/` (article.md, narration.md, scenecues.md). I edited `scenecues.md` and `article.md`, then rebuilt `narration.md` and `.selfcheck.txt` with `_tools/check.py`, so narration and cues stay in sync. My one-off script is `_tools/review/fix_common.py`.

## Verdict

This is a real rewrite, not more polishing. Every episode now has:
- a cold-open hook;
- one synthetic case carried through the whole episode;
- arithmetic that closes;
- no changelog or "what is new" text;
- the peer-review fixes applied: SUP01 scenario 3 removed, one 0.5% interface tolerance in SUP02, the SUP02/SUP05 split into design and execution, the generalised settings, and IBM 7.6.1.3 eligibility.

I found two factual or logic errors, one overstated hook, one timeline error, and several production-quality issues. All are fixed below. After the fixes all five are publishable, subject to the items for Flavio at the end.

## Scores (1 to 5): before my fixes → after

| Ep | Accuracy | Depth | Hook | Δ v1 | Confidentiality | House style | Avg after |
|---|---|---|---|---|---|---|---|
| sup_ep01 L1–L3 support | 4 → 5 | 4 | 4 | 4 | 5 | 4 | 4.33 |
| sup_ep02 Hypercare design | 5 | 4 | 4 | 4 | 5 | 4 | 4.33 |
| sup_ep03 Month-end KPI | 5 | 5 | 5 | 3 | 4 | 4 | 4.33 |
| sup_ep04 Data corruption | 3 → 5 | 5 | 4 → 5 | 3 | 5 | 4 | 4.50 |
| sup_ep05 Six-week plan | 3 → 5 | 4 | 3 → 4 | 4 | 4 | 4 | 4.33 |

The authors self-scored 4.67. My scores are lower for these reasons:
- **Δ v1 is 3 for Ep03 and Ep04.** They keep v1's signature numbers (94 → 41 per cent; five records → 612). The settings and treatment are new, but a returning viewer will recognise the story in 10 seconds. The peer review's first complaint was exactly this.
- **House style is 4 everywhere.** The Power BI "four failures in a row" fact is told in all five episodes. Binge viewers will notice.
- **Narration is only just above the floor.** Ep02 to Ep04 run 1,811 to 1,828 words, which is 12:04 to 12:11 of speech. A TTS voice faster than 150 wpm would take them under 12:00.

## Verification (web, 22 Dec 2026)

- **MetricNet cost per ticket:**
  - $22 service desk, $69 desktop and $104 level 3 are confirmed in HDI SupportWorld 2019 ("ROI of support, part 1").
  - $221 field and $599 vendor are confirmed via Giva's reproduction of MetricNet's "economics of shift left" table.
  - The $91 additive escalation is confirmed by HDI 2018.
  - The narration rounds $221 to "two hundred and twenty". That is fine.
- **Percent resolved level-1 capable:** average 17.8%, range 2.7–35.1%, top quartile under 10.4%. Strict SPOC 12.2% against 25.3% without. All confirmed by HDI 2018.
- **IBM Maximo 7.6.1.x:** base support ended 30 Sep 2025; Extended Support is one year and Sustained Support up to five years; you must be on 7.6.1.3 or later, current on S&S, with an upgrade roadmap. Confirmed on IBM node 6570953.
- **MRI G-Cloud 15:**
  - Response targets: Critical = live call, Serious = 3 h, Normal = 6 h. These are estimates and not resolution times.
  - Phone support 08:30–18:00, myMRI portal 24/7.
  - Escalation runs helpdesk → team leader → director → account manager.
  - Early life support is "for a defined period", with no length given.
  - End-user training is excluded unless added by change control; the approach is train-the-trainer.
  - All confirmed. Ep02's "defined period, so get the length in writing" is accurate.
- **Hypercare exit criteria** (Microsoft D365 guide; Panorama 2026): these match the research pack. Not re-fetched.
- **Power BI:** a scheduled refresh is disabled after four consecutive failures, and refresh pauses after two months with no visits. Standard Microsoft Learn facts, as cited.
- **Arithmetic re-checked line by line.** All of these are correct:
  - Ep01: 885 / 126 / 7×; 115 ÷ 641 = 17.9%; 180 × $47 = $8,460; 80 × $47 = $3,760.
  - Ep02: day-6 reset → 8 on day 14 → day 16 at the earliest; 12 ÷ 4,000 = 0.3%; 18,950 − 18,890 = 60 = 48 + 12.
  - Ep03: 94.1 / 44.4 / 41.0 / 94.1; 2,165 ÷ 2,300; 180 × 3 × 4.3 ≈ 2,300; panel 76 a day × 15 ≈ 1,140.
  - Ep04: 21 + 17 = 38; 612 of 1,940; 147.
  - Ep05: person-days 70 + 70 + 35 = 175, with every row and column summing; 52 ÷ 3 ≈ 17; P2 closed on day 19 → days 20–29 = 10 working days before the Thursday of week 6; L1 68% and 71% ≥ 65%.

## Defects found and fixed

1. **Ep04: the root-cause mechanism did not work as written (accuracy).**
   - The text said B07 became **B007** and that a `LIKE '%' + ref + '%'` partial match then hit another property. '%B007%' cannot match B07 or the B070 shown on the mock screen.
   - Fixed: the survey system **dropped** a leading zero (B07 → B7). '%B7%' matches B70–B79 but never B07, and the first row wins.
   - Normalising both sides makes B7 and B07 the same key. The article now says this change would have been absorbed, and that anything normalisation cannot absorb goes to the exception file.
   - Changed in the narration, the cues (S22, S23, S26, P02 fallback, S09 mock history now `B07-GF-PLANT -> B70-1F-STORE`) and the article (§4, KB note).
2. **Ep05: month-end in the wrong week (accuracy).**
   - Go-Live is Monday the 1st, so the month closes early in week 5, not week 4. The article and narration put the real month-end and WD3 in week 4.
   - Fixed: week 4 is now a deliberate fixes and second dry-run week, in which the steady-state lead starts shadowing. The real month-end is early in week 5, with WD3 on the Friday of week 5.
   - "Five working days" after the rehearsal is now "more than a week".
   - The heading is now "Weeks three to five". The ticket table's "no month-end bump" now holds, because week 5 shows 15 tickets.
3. **Ep05: the hook overstated the problem.**
   - "Four times their usual planned work" was wrong. Only the 1,120 affected schedules ran about 4.3× too often, not all planned work at five hospitals.
   - New hook: "…open their task lists and find hundreds of jobs nobody planned". The S01 card is "Hundreds of jobs. Nobody planned them." The counter climbs past 500, consistent with "several hundred extra in a fortnight".
4. **Ep05: narration under the floor.**
   - It was 1,783 words, or 11:53 of speech.
   - Added real content: the week-two cause grouping (11 + 19 + 6 tickets = 3 causes, matching the article table), the "6,800 in, 6,800 loaded" count, and the week-4/week-5 split.
   - Now 1,853 words: about 12:21 of speech, 12:46 with the end card.
5. **Ep01: the quarter and month figures didn't agree.**
   - "Quarter-three maintenance costs are 18% below" is wrong. The 115 gap is 18% of **September** (641), but only about 6% of the quarter (1,851).
   - "18% lower than forecast" conflicted with "18% below the platform's own totals".
   - Fixed: September is 18% below the platform's figures, and nothing has posted since the 19th (narration S06, S15 and article §1–2).
   - Also fixed "the cheapest minute" to "the cheapest eight minutes".
6. **Ep02: extra margin.** Ep02 sat at 1,805 words. Added the explicit "day sixteen at the earliest" consequence and "say fifty" for the standing rule. Now 1,828 words.
7. **All episodes: stock sources.** Flavio chose **Pexels + Pixabay (free)**, but 37 cue lines still allowed Unsplash. All now read "Pexels or Pixabay".
8. **All episodes: photo fallbacks.**
   - 36 photo fallbacks just repeated the caption (for example `fallback="drawn illustration: Level one decides the cost"`), which gives the illustrator nothing to draw.
   - Each now asks for a drawn v3 line illustration of the photo's own subject, with slow parallax and the caption kept.

After the fixes, the self-check passes 15 of 15 for every episode. No run of more than two scenes comes from the same visual family. Photo, slide and drawn counts:

| Ep | Photo | Slide | Drawn |
|---|---|---|---|
| Ep01 | 11 | 23 | 28 |
| Ep02 | 10 | 18 | 26 |
| Ep03 | 11 | 20 | 23 |
| Ep04 | 9 | 18 | 24 |
| Ep05 | 9 | 18 | 23 |

## Runtime (narration words at 150 wpm, plus 20 s end card)

| Ep | Words | Speech | With end card |
|---|---|---|---|
| sup_ep01 | 1,864 | 12:26 | 12:49 |
| sup_ep02 | 1,828 | 12:11 | 12:36 |
| sup_ep03 | 1,811 | 12:04 | 12:29 |
| sup_ep04 | 1,817 | 12:07 | 12:31 |
| sup_ep05 | 1,853 | 12:21 | 12:46 |

Articles run 2,956 to 3,112 words, inside the 2,500–5,000 target.

## Scene cues against the visual standard

- Every episode has its own hero diagram and opening:
  - Ep01: cost staircase with a running meter.
  - Ep02: exit gate with four lamps.
  - Ep03: the 94 → 41 → 94 waterfall.
  - Ep04: estate map and odometer 5 → 612.
  - Ep05: six-week dashboard with a calendar strip.
- Families alternate correctly. Slide-family scenes all carry the animated v1-style slide note.
- Remaining weakness (not fixed): several kinetic and photo captions are generic ("Level one decides the cost"). They are acceptable, but the strongest scenes are the data builds.

## Confidentiality

- **No client, colleague, programme or real-date references.** I grepped for every client, programme and internal report name in the owner's history (list kept privately, not in this public repo).
- **Ep04:** a heritage trust on Maximo with a condition-survey feed. Low resemblance.
- **Ep05:** a private hospital group's in-house estates team (14 hospitals and 6 clinics). It is no longer an FM provider moving a contract. Low to medium resemblance: an MRI Evolution migration plus a frequency-unit mapping defect is still a migration-practitioner story.
- **Ep03:** a retail property team. The core pattern is still Power BI on MRI Evolution data with a hand-kept target lookup, which the peer review flagged as close to past reporting work. Low to medium resemblance. Not identifiable as written.
- Do not add more distinctive details to either episode.

## Items for Flavio

1. **The same v1 numbers in Ep03 and Ep04.** 94 → 41 per cent and 5 → 612 are kept, inside new settings. Keep them, since they are the strongest hooks and the peer review rated both episodes publishable? Or change the numbers so returning viewers see something new?
2. **US-dollar MetricNet benchmarks in Ep01.** They are labelled and dated (2018–19), but they are US IT figures. Are you OK using them for a UK audience?
3. **Repetition across the series.** The Power BI "four failures" fact appears in all five episodes. Suggest keeping it in Ep03 and Ep05 only. I didn't cut it, because cutting would push Ep02 under 12:00.
4. **Length.** The peer review recommends 7–9 minutes for retention; the brief requires 12:00–14:30. The narrations are built to the brief. You decide.
5. **Naming.** "SQL Server Reporting Services" is kept as Microsoft's product name in the Ep03 article, still pending your decision.
6. **Challenger voice.** Still a placeholder. No voice has been chosen.
7. **Optional insider tip.** A "where Evolution bites you" tip of your own would lift Ep02 and Ep05 further.
