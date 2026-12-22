# Review log: a2_nt09

Presenter: Mark (AI-generated). Output files: article.md, narration.md (generated from scenecues.md, word for word), scenecues.md (engine cue format, parsed with tools/mas92_v3_from_scenecues.load from origin/visual-v3-engine).

## Important: how the reviews were done
The brief asks for two independent reviews by separate sub-agents. **This runtime gave the sub-orchestrator no agent-spawning tool**, so no separate reviewer could be launched. Both review rounds below are a harsh self-review against the brief, the peer review (/home/claude/peer/ai92_nt_bsad.md) and the research dossier, plus an automated gate (_tools/check.py: engine parser, Visual Standard minimums, kinetic limits, family alternation, house-style lint, runtime at 150 wpm, % of version 1 kept by 6-word shingles). **An independent review is still owed before narration or rendering.**

## Cycle
1. Draft written from scratch (not edited from v1): structure, hook, hero diagram and scenarios are new.
2. Review 1 (self, harsh): Self-review found: runtime 8:58 (added notifications/SLA chapter, step mapping detail); a pip/kinetic sequencing fix.
3. Revision applied.
4. Review 2 (self + automated gate): Second pass: 12:12, all counts pass. Confidentiality: topic mirrors past programme work; scenarios moved to a museum and gallery group, no sector/date/volume that matches. MRI capability statements limited to the public G-Cloud listing; accuracy held at 4 because target configuration names can't be verified publicly.
5. Addendum 22 Dec 01:40 applied: every scene tagged family=drawn|photo|slide, alternation enforced (longest run 2), >= 8 photo and >= 6 slide scenes, stock queries and drawn fallbacks on photo scenes, animated v1-style slide spec on slide scenes.

## What changed versus version 1
Hook per peer brief ('Workflows don't migrate'). Hero: the five-line intent card, filled live. New: discovery SQL incl. the inbox-age query, classification with audit framing, museum-group worked example (23 nodes to 4 settings), notification triage, escalation-to-SLA worked translation, status mapping board from internal values, records in flight (drain/map/restart) with reconciliation to zero, cutover weekend, roles. MRI non-affiliation line spoken in 0B and on the end card. FSI acquisition date verified (MRI press release, 16 Aug 2021).

## Final gate output
```
== a2_nt09: 50 scenes, 1750 spoken words, est runtime 12:12
  photo/broll/hook     6 (>= 6) PASS
  pip/presenter        6 (>= 2) PASS
  diagram builds       4 (>= 4) PASS
  charts/counters      8 (>= 3) PASS
  kinetic              6 (>= 6) PASS
  challenger           2 (>= 2) PASS
  layout kinds        18 (>= 8) PASS
  lower thirds         1 (>= 1) PASS
  same kind twice in a row: 0 PASS
  longest still estimate: 8.4s at S22 PASS
  families: photo 8 (>=8), slide 9 (>=6), drawn 21, untagged 0, longest run 2 (<=2)
  kinetic over 6.5 s: none; kinetic text over 6 words: none
  first scene: hook_burst PASS
  roadmap timeline in chapter 0x: True
  recap pip in last chapter: True; end card: True
  first spoken line: "There's no tool that reads a Maximo workflow and writes an MRI Evolution one. The two prod"
  lint issues: 2
    scenecues: bare 7.6 ok only for family; check: …nt, different shapes" | cols="Maximo 7.6; MRI Evolution (check your re…
    scenecues: bare 7.6 ok only for family; check: …l data:   S06:     columns: ["Maximo 7.6", "MRI Evolution (check your …
  article: 2519 words; v1 paragraphs kept 6/53 = 11%
  narration lines kept from v1 0/44 = 0%
  RESULT: PASS
```

## Scores (1-5)
Order: accuracy / depth / hook and interest / improvement vs v1 / confidentiality / house style.
- Before (peer review 21 Dec): 4 / 5 / 4 / 1 / 4 / 5
- After (self-assessed, not independent): 4 / 5 / 5 / 5 / 5 / 5

## Version 1 kept
- Article: 6/53 paragraphs = 11% (target < 30%). Article length 2519 words by the checker (code and tables partly excluded).
- Narration: 0/44 lines = 0% (target < 30%). Estimated runtime 12:12 at 150 wpm incl. wipes and the 20 s end card (window 12:00-14:30; close to the floor, so a faster voice could fall under 12:00).

## Merge recommendation
Workflow cluster (NT07/NT08/NT09/NT11) still overlaps: recommend NT09 stays the only 'Maximo to MRI Evolution' workflow episode and NT07/NT11 link to it.

## For Flavio
- Challenger voice: placeholder "Challenger"; voice not chosen (your confirmation needed).
- "SQL SERVER Reporting Services" decision: not used in this episode.
- Flavio to confirm the museum scenario is far enough from any past engagement.
