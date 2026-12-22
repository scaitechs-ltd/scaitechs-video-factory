# Review log: a2_nt17

Presenter: Mark (AI-generated). Output files: article.md, narration.md (generated from scenecues.md, word for word), scenecues.md (engine cue format, parsed with tools/mas92_v3_from_scenecues.load from origin/visual-v3-engine).

## Important: how the reviews were done
The brief asks for two independent reviews by separate sub-agents. **This runtime gave the sub-orchestrator no agent-spawning tool**, so no separate reviewer could be launched. Both review rounds below are a harsh self-review against the brief, the peer review (/home/claude/peer/ai92_nt_bsad.md) and the research dossier, plus an automated gate (_tools/check.py: engine parser, Visual Standard minimums, kinetic limits, family alternation, house-style lint, runtime at 150 wpm, % of version 1 kept by 6-word shingles). **An independent review is still owed before narration or rendering.**

## Cycle
1. Draft written from scratch (not edited from v1): structure, hook, hero diagram and scenarios are new.
2. Review 1 (self, harsh): Self-review found: runtime 9:26 then 11:20 (added Excel mechanics chapter and handover); article short (padded with real content: minimum columns, tailoring).
3. Revision applied.
4. Review 2 (self + automated gate): Second pass: 12:06, all counts pass. Article ~2,470 words, at the lower edge of the target.
5. Addendum 22 Dec 01:40 applied: every scene tagged family=drawn|photo|slide, alternation enforced (longest run 2), >= 8 photo and >= 6 slide scenes, stock queries and drawn fallbacks on photo scenes, animated v1-style slide spec on slide scenes.

## What changed versus version 1
Rebuilt around one asset's journey (chiller CH-02 through eleven templates, board-game hero). New: six design rules with capture-vs-load worked example, minimum asset columns, dashboard formulas, data request letter, blocking readiness items, Excel mechanics (tables, lists, lookups, Power Query, protection, leading zeros and dates), tailoring once, rehearsal loads, same-total-different-register worked example, handover. MRI non-affiliation line spoken (MRI Evolution named once).

## Final gate output
```
== a2_nt17: 50 scenes, 1735 spoken words, est runtime 12:06
  photo/broll/hook     6 (>= 6) PASS
  pip/presenter        5 (>= 2) PASS
  diagram builds       6 (>= 4) PASS
  charts/counters      7 (>= 3) PASS
  kinetic              6 (>= 6) PASS
  challenger           2 (>= 2) PASS
  layout kinds        18 (>= 8) PASS
  lower thirds         1 (>= 1) PASS
  same kind twice in a row: 0 PASS
  longest still estimate: 7.0s at S09 PASS
  families: photo 9 (>=8), slide 10 (>=6), drawn 19, untagged 0, longest run 2 (<=2)
  kinetic over 6.5 s: none; kinetic text over 6 words: none
  first scene: hook_burst PASS
  roadmap timeline in chapter 0x: True
  recap pip in last chapter: True; end card: True
  first spoken line: "A chiller on a plant room wall. On day one of a new maintenance contract, it's a line in s"
  lint issues: 0
  article: 2142 words; v1 paragraphs kept 1/41 = 2%
  narration lines kept from v1 1/37 = 3%
  RESULT: PASS
```

## Scores (1-5)
Order: accuracy / depth / hook and interest / improvement vs v1 / confidentiality / house style.
- Before (peer review 21 Dec): 4 / 4 / 3 / 1 / 5 / 5
- After (self-assessed, not independent): 4 / 4 / 4 / 5 / 5 / 5

## Version 1 kept
- Article: 1/41 paragraphs = 2% (target < 30%). Article length 2142 words by the checker (code and tables partly excluded).
- Narration: 1/37 lines = 3% (target < 30%). Estimated runtime 12:06 at 150 wpm incl. wipes and the 20 s end card (window 12:00-14:30; close to the floor, so a faster voice could fall under 12:00).

## Merge recommendation
Peer review: turn NT17 into a downloadable lead magnet with a 60-second promo rather than a long video. Recommendation for Flavio: keep this rewrite as the long video only if NT15/NT24 stay separate; otherwise build the template pack as a free download and cut this to a 60-90 s promo using scenes S01, S25 and S37.

## For Flavio
- Challenger voice: placeholder "Challenger"; voice not chosen (your confirmation needed).
- "SQL SERVER Reporting Services" decision: not used in this episode.
- The actual template files (xlsx/docx) are not part of this rewrite.
