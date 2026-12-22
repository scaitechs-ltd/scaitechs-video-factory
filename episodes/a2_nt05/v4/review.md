# Review log: a2_nt05

Presenter: Mark (AI-generated). Output files: article.md, narration.md (generated from scenecues.md, word for word), scenecues.md (engine cue format, parsed with tools/mas92_v3_from_scenecues.load from origin/visual-v3-engine).

## Important: how the reviews were done
The brief asks for two independent reviews by separate sub-agents. **This runtime gave the sub-orchestrator no agent-spawning tool**, so no separate reviewer could be launched. Both review rounds below are a harsh self-review against the brief, the peer review (/home/claude/peer/ai92_nt_bsad.md) and the research dossier, plus an automated gate (_tools/check.py: engine parser, Visual Standard minimums, kinetic limits, family alternation, house-style lint, runtime at 150 wpm, % of version 1 kept by 6-word shingles). **An independent review is still owed before narration or rendering.**

## Cycle
1. Draft written from scratch (not edited from v1): structure, hook, hero diagram and scenarios are new.
2. Review 1 (self, harsh): Self-review found: two code scenes back to back; a 7.6 s kinetic; runtime 9:01 (added the 'Where Java still wins' chapter, class-inventory query, JavaScript warning).
3. Revision applied.
4. Review 2 (self + automated gate): Second pass: 12:21, all counts pass. Code is illustrative and labelled.
5. Addendum 22 Dec 01:40 applied: every scene tagged family=drawn|photo|slide, alternation enforced (longest run 2), >= 8 photo and >= 6 slide scenes, stock queries and drawn fallbacks on photo scenes, animated v1-style slide spec on slide scenes.

## What changed versus version 1
Version 1 was ~99.6% identical to v1.0; rewritten from zero around the split-screen race. Same rule written both ways (Java field class vs 3-line Jython), IBM's Java 25 timeline and actions (node 7270573), Rhino-to-Nashorn warning (IBM), 'where Java still wins', folklore vs facts on performance with a worked list-tab fix, seven-question design review, governance, register, class inventory SQL, conversion mapping, synthetic 40-class waterfall.

## Final gate output
```
== a2_nt05: 51 scenes, 1777 spoken words, est runtime 12:21
  photo/broll/hook     6 (>= 6) PASS
  pip/presenter        6 (>= 2) PASS
  diagram builds       5 (>= 4) PASS
  charts/counters      7 (>= 3) PASS
  kinetic              7 (>= 6) PASS
  challenger           2 (>= 2) PASS
  layout kinds        18 (>= 8) PASS
  lower thirds         1 (>= 1) PASS
  same kind twice in a row: 0 PASS
  longest still estimate: 5.0s at S19 PASS
  families: photo 11 (>=8), slide 9 (>=6), drawn 20, untagged 0, longest run 2 (<=2)
  kinetic over 6.5 s: none; kinetic text over 6 words: none
  first scene: hook_burst PASS
  roadmap timeline in chapter 0x: True
  recap pip in last chapter: True; end card: True
  first spoken line: "One business rule: priority one jobs need a failure code. Written in Java, it's about fort"
  lint issues: 1
    scenecues: bare 7.6 ok only for family; check: …a customisation archive"]] In Maximo 7.6 you copied the classes and re…
  article: 2551 words; v1 paragraphs kept 1/58 = 2%
  narration lines kept from v1 0/40 = 0%
  RESULT: PASS
```

## Scores (1-5)
Order: accuracy / depth / hook and interest / improvement vs v1 / confidentiality / house style.
- Before (peer review 21 Dec): 4 / 5 / 3 / 1 / 5 / 5
- After (self-assessed, not independent): 5 / 5 / 5 / 5 / 5 / 5

## Version 1 kept
- Article: 1/58 paragraphs = 2% (target < 30%). Article length 2551 words by the checker (code and tables partly excluded).
- Narration: 0/40 lines = 0% (target < 30%). Estimated runtime 12:21 at 150 wpm incl. wipes and the 20 s end card (window 12:00-14:30; close to the floor, so a faster voice could fall under 12:00).

## Merge recommendation
None. NT05 = design choice; NT06 = upgrade lifecycle. Cross-link.

## For Flavio
- Challenger voice: placeholder "Challenger"; voice not chosen (your confirmation needed).
- "SQL SERVER Reporting Services" decision: not used in this episode.

