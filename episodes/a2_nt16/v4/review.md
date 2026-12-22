# Review log: a2_nt16

Presenter: Mark (AI-generated). Output files: article.md, narration.md (generated from scenecues.md, word for word), scenecues.md (engine cue format, parsed with tools/mas92_v3_from_scenecues.load from origin/visual-v3-engine).

## Important: how the reviews were done
The brief asks for two independent reviews by separate sub-agents. **This runtime gave the sub-orchestrator no agent-spawning tool**, so no separate reviewer could be launched. Both review rounds below are a harsh self-review against the brief, the peer review (/home/claude/peer/ai92_nt_bsad.md) and the research dossier, plus an automated gate (_tools/check.py: engine parser, Visual Standard minimums, kinetic limits, family alternation, house-style lint, runtime at 150 wpm, % of version 1 kept by 6-word shingles). **An independent review is still owed before narration or rendering.**

## Cycle
1. Draft written from scratch (not edited from v1): structure, hook, hero diagram and scenarios are new.
2. Review 1 (self, harsh): Self-review found: runtime 9:42 (added default queries, hierarchy check, outcomes matrix); a 34 s kinetic (split into a findings matrix); a 7-word kinetic.
3. Revision applied.
4. Review 2 (self + automated gate): Second pass: 12:08, all counts pass. SQL is read-only and labelled.
5. Addendum 22 Dec 01:40 applied: every scene tagged family=drawn|photo|slide, alternation enforced (longest run 2), >= 8 photo and >= 6 slide scenes, stock queries and drawn fallbacks on photo scenes, animated v1-style slide spec on slide scenes.

## What changed versus version 1
Version 1.0 had never been revised; rewritten from zero as 'the database interview' (five questions, five tables, every answer a live result grid). New: catalogue joins for real sizes on DB2/ORACLE/SQL SERVER, pending-config check, custom-field fill-rate generator, metadata quality signals, synonym domains, reading a where clause with bind variables, queries owned by leavers, actions traced to callers, master-data ratios incl. PMs on decommissioned assets, workbook and ten-day plan, no-SQL alternatives (MxLoader credited to Bruno Portaluri). 'db2' lowercase fixed.

## Final gate output
```
== a2_nt16: 52 scenes, 1741 spoken words, est runtime 12:08
  photo/broll/hook     6 (>= 6) PASS
  pip/presenter        5 (>= 2) PASS
  diagram builds       5 (>= 4) PASS
  charts/counters      6 (>= 3) PASS
  kinetic              6 (>= 6) PASS
  challenger           2 (>= 2) PASS
  layout kinds        18 (>= 8) PASS
  lower thirds         1 (>= 1) PASS
  same kind twice in a row: 0 PASS
  longest still estimate: 4.9s at S15 PASS
  families: photo 8 (>=8), slide 10 (>=6), drawn 22, untagged 0, longest run 2 (<=2)
  kinetic over 6.5 s: none; kinetic text over 6 words: none
  first scene: hook_burst PASS
  roadmap timeline in chapter 0x: True
  recap pip in last chapter: True; end card: True
  first spoken line: "You've just inherited a Maximo. Ten years old, three support teams, documentation last upd"
  lint issues: 0
  article: 2285 words; v1 paragraphs kept 3/61 = 5%
  narration lines kept from v1 0/37 = 0%
  RESULT: PASS
```

## Scores (1-5)
Order: accuracy / depth / hook and interest / improvement vs v1 / confidentiality / house style.
- Before (peer review 21 Dec): 4 / 5 / 3 / 1 / 5 / 4
- After (self-assessed, not independent): 5 / 5 / 4 / 5 / 5 / 5

## Version 1 kept
- Article: 3/61 paragraphs = 5% (target < 30%). Article length 2285 words by the checker (code and tables partly excluded).
- Narration: 0/37 lines = 0% (target < 30%). Estimated runtime 12:08 at 150 wpm incl. wipes and the 20 s end card (window 12:00-14:30; close to the floor, so a faster voice could fall under 12:00).

## Merge recommendation
None. NT16 = read-only gathering; NT18 = loading. Cross-link.

## For Flavio
- Challenger voice: placeholder "Challenger"; voice not chosen (your confirmation needed).
- "SQL SERVER Reporting Services" decision: not used in this episode.

