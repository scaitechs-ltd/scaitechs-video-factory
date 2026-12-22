# Review log: a2_nt06

Presenter: Mark (AI-generated). Output files: article.md, narration.md (generated from scenecues.md, word for word), scenecues.md (engine cue format, parsed with tools/mas92_v3_from_scenecues.load from origin/visual-v3-engine).

## Important: how the reviews were done
The brief asks for two independent reviews by separate sub-agents. **This runtime gave the sub-orchestrator no agent-spawning tool**, so no separate reviewer could be launched. Both review rounds below are a harsh self-review against the brief, the peer review (/home/claude/peer/ai92_nt_bsad.md) and the research dossier, plus an automated gate (_tools/check.py: engine parser, Visual Standard minimums, kinetic limits, family alternation, house-style lint, runtime at 150 wpm, % of version 1 kept by 6-word shingles). **An independent review is still owed before narration or rendering.**

## Cycle
1. Draft written from scratch (not edited from v1): structure, hook, hero diagram and scenarios are new.
2. Review 1 (self, harsh): Self-review found: a kinetic of 18 s (split with a chart); runtime 8:46 then 11:12 (added unattended-process checklist, owners matrix, lessons).
3. Revision applied.
4. Review 2 (self + automated gate): Second pass: 12:07, all counts pass. Two claims rest on partner sources (add-on deactivation, email templates), labelled as practitioner notes and cited.
5. Addendum 22 Dec 01:40 applied: every scene tagged family=drawn|photo|slide, alternation enforced (longest run 2), >= 8 photo and >= 6 slide scenes, stock queries and drawn fallbacks on photo scenes, animated v1-style slide spec on slide scenes.

## What changed versus version 1
Opens on the silent failure (212 emergency jobs saved without a phone number) as the peer brief asked. Hero: iceberg (12 customisation types) and four-bin sorting belt. New: inventory SQL for scripts, launch points, custom fields, cron, escalations, workflow; disk comparison; usage evidence (30-day logging, report usage log); integrations and reports in detail; archive rules; negative tests and canary query; log alerting; update loop and owners after Go-Live.

## Final gate output
```
== a2_nt06: 52 scenes, 1738 spoken words, est runtime 12:07
  photo/broll/hook     6 (>= 6) PASS
  pip/presenter        5 (>= 2) PASS
  diagram builds       7 (>= 4) PASS
  charts/counters      7 (>= 3) PASS
  kinetic              7 (>= 6) PASS
  challenger           2 (>= 2) PASS
  layout kinds        17 (>= 8) PASS
  lower thirds         1 (>= 1) PASS
  same kind twice in a row: 0 PASS
  longest still estimate: 5.6s at S16b PASS
  families: photo 8 (>=8), slide 10 (>=6), drawn 22, untagged 0, longest run 2 (<=2)
  kinetic over 6.5 s: none; kinetic text over 6 words: none
  first scene: hook_burst PASS
  roadmap timeline in chapter 0x: True
  recap pip in last chapter: True; end card: True
  first spoken line: 'For six weeks after the upgrade, emergency jobs could be saved without a contact number. T'
  lint issues: 2
    scenecues: bare 7.6 ok only for family; check: …s updates far more often than Maximo 7.6 ever did. If each one needs a…
    article: bare 7.6 ok only for family; check: …s updates far more often than Maximo 7.6 did. If each one needs a proj…
  article: 2508 words; v1 paragraphs kept 1/49 = 2%
  narration lines kept from v1 0/44 = 0%
  RESULT: PASS
```

## Scores (1-5)
Order: accuracy / depth / hook and interest / improvement vs v1 / confidentiality / house style.
- Before (peer review 21 Dec): 4 / 4 / 4 / 1 / 5 / 5
- After (self-assessed, not independent): 5 / 5 / 5 / 5 / 5 / 5

## Version 1 kept
- Article: 1/49 paragraphs = 2% (target < 30%). Article length 2508 words by the checker (code and tables partly excluded).
- Narration: 0/44 lines = 0% (target < 30%). Estimated runtime 12:07 at 150 wpm incl. wipes and the 20 s end card (window 12:00-14:30; close to the floor, so a faster voice could fall under 12:00).

## Merge recommendation
None.

## For Flavio
- Challenger voice: placeholder "Challenger"; voice not chosen (your confirmation needed).
- "SQL SERVER Reporting Services" decision: not used in this episode.

