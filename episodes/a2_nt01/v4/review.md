# Review log: a2_nt01

Presenter: Mark (AI-generated). Output files: article.md, narration.md (generated from scenecues.md, word for word), scenecues.md (engine cue format, parsed with tools/mas92_v3_from_scenecues.load from origin/visual-v3-engine).

## Important: how the reviews were done
The brief asks for two independent reviews by separate sub-agents. **This runtime gave the sub-orchestrator no agent-spawning tool**, so no separate reviewer could be launched. Both review rounds below are a harsh self-review against the brief, the peer review (/home/claude/peer/ai92_nt_bsad.md) and the research dossier, plus an automated gate (_tools/check.py: engine parser, Visual Standard minimums, kinetic limits, family alternation, house-style lint, runtime at 150 wpm, % of version 1 kept by 6-word shingles). **An independent review is still owed before narration or rendering.**

## Cycle
1. Draft written from scratch (not edited from v1): structure, hook, hero diagram and scenarios are new.
2. Review 1 (self, harsh): Self-review found: kinetic scenes carrying 15-25 s of speech (split); runtime 9:07 then 11:42 (expanded with the cutover chapter and real content, not padding); 'today' in narration would age (now dated 'late December 2026').
3. Revision applied.
4. Review 2 (self + automated gate): Second pass: runtime 12:41, all Visual Standard counts pass; family tagging applied (addendum). Remaining risk: extended-support eligibility is quoted from IBM's 2022 EOS page (modified 2024); IBM may have changed terms since.
5. Addendum 22 Dec 01:40 applied: every scene tagged family=drawn|photo|slide, alternation enforced (longest run 2), >= 8 photo and >= 6 slide scenes, stock queries and drawn fallbacks on photo scenes, animated v1-style slide spec on slide scenes.

## What changed versus version 1
Hub framing dropped from the video and the article. New hook (Monday mismatch: which move lost 35 work orders?). New hero: seven-gate departure board (was nine gates in prose). Added the 30 Apr 2027 end of dual support (IBM node 7274656) and the calendar collision (46-week plan vs ~4 months left), the DB2_COMPATIBILITY_VECTOR create-time trap, empty string vs NULL, sequences, a cutover weekend hour by hour, four-layer reconciliation with SQL, Java 25 and encryption keys in step two.

## Final gate output
```
== a2_nt01: 55 scenes, 1826 spoken words, est runtime 12:41
  photo/broll/hook     6 (>= 6) PASS
  pip/presenter        5 (>= 2) PASS
  diagram builds       7 (>= 4) PASS
  charts/counters      7 (>= 3) PASS
  kinetic              8 (>= 6) PASS
  challenger           2 (>= 2) PASS
  layout kinds        18 (>= 8) PASS
  lower thirds         1 (>= 1) PASS
  same kind twice in a row: 0 PASS
  longest still estimate: 5.3s at S39 PASS
  families: photo 8 (>=8), slide 13 (>=6), drawn 23, untagged 0, longest run 2 (<=2)
  kinetic over 6.5 s: none; kinetic text over 6 words: none
  first scene: hook_burst PASS
  roadmap timeline in chapter 0x: True
  recap pip in last chapter: True; end card: True
  first spoken line: 'Monday morning. Open work orders: eighteen thousand four hundred and twelve on Friday, eig'
  lint issues: 0
  article: 3173 words; v1 paragraphs kept 2/63 = 3%
  narration lines kept from v1 1/50 = 2%
  RESULT: PASS
```

## Scores (1-5)
Order: accuracy / depth / hook and interest / improvement vs v1 / confidentiality / house style.
- Before (peer review 21 Dec): 4 / 4 / 1 / 1 / 5 / 5
- After (self-assessed, not independent): 5 / 5 / 4 / 5 / 5 / 5

## Version 1 kept
- Article: 2/63 paragraphs = 3% (target < 30%). Article length 3173 words by the checker (code and tables partly excluded).
- Narration: 1/50 lines = 2% (target < 30%). Estimated runtime 12:41 at 150 wpm incl. wipes and the 20 s end card (window 12:00-14:30; close to the floor, so a faster voice could fall under 12:00).

## Merge recommendation
None. Keep as the programme-level view; the technical ORACLE to DB2 deep dive stays in the MAS92 series (cross-link both ways).

## For Flavio
- Challenger voice: placeholder "Challenger"; voice not chosen (your confirmation needed).
- "SQL SERVER Reporting Services" decision: not used in this episode.
- Confirm Flavio accepts the honest 'this plan doesn't fit before 30 Apr 2027' message on screen.
