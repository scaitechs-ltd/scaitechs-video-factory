# Review log: a2_nt02

Presenter: Mark (AI-generated). Output files: article.md, narration.md (generated from scenecues.md, word for word), scenecues.md (engine cue format, parsed with tools/mas92_v3_from_scenecues.load from origin/visual-v3-engine).

## Important: how the reviews were done
The brief asks for two independent reviews by separate sub-agents. **This runtime gave the sub-orchestrator no agent-spawning tool**, so no separate reviewer could be launched. Both review rounds below are a harsh self-review against the brief, the peer review (/home/claude/peer/ai92_nt_bsad.md) and the research dossier, plus an automated gate (_tools/check.py: engine parser, Visual Standard minimums, kinetic limits, family alternation, house-style lint, runtime at 150 wpm, % of version 1 kept by 6-word shingles). **An independent review is still owed before narration or rendering.**

## Cycle
1. Draft written from scratch (not edited from v1): structure, hook, hero diagram and scenarios are new.
2. Review 1 (self, harsh): Self-review found: runtime 7:58 (expanded with 'Moving the data' chapter and worked translations); a kinetic scene of 11.6 s (split into kinetic + pitfall).
3. Revision applied.
4. Review 2 (self + automated gate): Second pass: 12:08, all counts pass. Residual risk: SECURITYRESTRICT/WFCONDITION column names given with a 'confirm on your release' note; the 9.2 'session settings' point comes from a partner watch-list and is hedged.
5. Addendum 22 Dec 01:40 applied: every scene tagged family=drawn|photo|slide, alternation enforced (longest run 2), >= 8 photo and >= 6 slide scenes, stock queries and drawn fallbacks on photo scenes, animated v1-style slide spec on slide scenes.

## What changed versus version 1
Hook per peer brief (empty string = NULL). Hero: twin consoles running the same SQL. New content: honest 'should you move at all' test, concatenation-with-NULL twist, case and sort order, date arithmetic worked example, where SQL hides (table/column map), Unicode and character length semantics, attachments on disk, mxe.db properties, sequence reset, six-layer reconciliation, Start Centers tested as real users.

## Final gate output
```
== a2_nt02: 53 scenes, 1742 spoken words, est runtime 12:08
  photo/broll/hook     6 (>= 6) PASS
  pip/presenter        5 (>= 2) PASS
  diagram builds       6 (>= 4) PASS
  charts/counters      6 (>= 3) PASS
  kinetic              6 (>= 6) PASS
  challenger           2 (>= 2) PASS
  layout kinds        18 (>= 8) PASS
  lower thirds         1 (>= 1) PASS
  same kind twice in a row: 0 PASS
  longest still estimate: 5.6s at S23e PASS
  families: photo 8 (>=8), slide 11 (>=6), drawn 22, untagged 0, longest run 2 (<=2)
  kinetic over 6.5 s: none; kinetic text over 6 words: none
  first scene: hook_burst PASS
  roadmap timeline in chapter 0x: True
  recap pip in last chapter: True; end card: True
  first spoken line: 'On SQL SERVER, an empty string is a value. On ORACLE, an empty string is nothing at all. I'
  lint issues: 0
  article: 2581 words; v1 paragraphs kept 3/60 = 5%
  narration lines kept from v1 0/42 = 0%
  RESULT: PASS
```

## Scores (1-5)
Order: accuracy / depth / hook and interest / improvement vs v1 / confidentiality / house style.
- Before (peer review 21 Dec): 4 / 5 / 3 / 1 / 5 / 4
- After (self-assessed, not independent): 5 / 5 / 4 / 5 / 5 / 5

## Version 1 kept
- Article: 3/60 paragraphs = 5% (target < 30%). Article length 2581 words by the checker (code and tables partly excluded).
- Narration: 0/42 lines = 0% (target < 30%). Estimated runtime 12:08 at 150 wpm incl. wipes and the 20 s end card (window 12:00-14:30; close to the floor, so a faster voice could fall under 12:00).

## Merge recommendation
None.

## For Flavio
- Challenger voice: placeholder "Challenger"; voice not chosen (your confirmation needed).
- "SQL SERVER Reporting Services" decision: not used in this episode.
- House-style: 'ORACLE Database' appears only inside a source title (product name).
