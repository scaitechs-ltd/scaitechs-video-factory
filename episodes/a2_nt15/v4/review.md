# Review log: a2_nt15

Presenter: Mark (AI-generated). Output files: article.md, narration.md (generated from scenecues.md, word for word), scenecues.md (engine cue format, parsed with tools/mas92_v3_from_scenecues.load from origin/visual-v3-engine).

## Important: how the reviews were done
The brief asks for two independent reviews by separate sub-agents. **This runtime gave the sub-orchestrator no agent-spawning tool**, so no separate reviewer could be launched. Both review rounds below are a harsh self-review against the brief, the peer review (/home/claude/peer/ai92_nt_bsad.md) and the research dossier, plus an automated gate (_tools/check.py: engine parser, Visual Standard minimums, kinetic limits, family alternation, house-style lint, runtime at 150 wpm, % of version 1 kept by 6-word shingles). **An independent review is still owed before narration or rendering.**

## Cycle
1. Draft written from scratch (not edited from v1): structure, hook, hero diagram and scenarios are new.
2. Review 1 (self, harsh): Self-review found: 'go live' verb usages (reworded to Go-Live), runtime 10:10 then 11:34 (added stakeholder map, options photo, scoring rules).
3. Revision applied.
4. Review 2 (self + automated gate): Second pass: 12:08, all counts pass. Cost ratios explicitly labelled illustrative.
5. Addendum 22 Dec 01:40 applied: every scene tagged family=drawn|photo|slide, alternation enforced (longest run 2), >= 8 photo and >= 6 slide scenes, stock queries and drawn fallbacks on photo scenes, animated v1-style slide spec on slide scenes.

## What changed versus version 1
Retitled away from 'How our engagements start' (read as contract work) to a generic four-week scoping method. Hero: five-axis feasibility radar with three options overlaid. New: claims board, trace-every-date rule, UK GDPR controller/processor and minimisation (ICO), specific data request, four lenses, job walk, stakeholder 'who can stop it', SFG20 2026 figures (verified: 15%, ~1 in 10, 50%), profiling SQL, 20-record field sample, weighted scoring worked to 2.95, options incl. do-nothing, day-by-day plan, report contents.

## Final gate output
```
== a2_nt15: 50 scenes, 1740 spoken words, est runtime 12:08
  photo/broll/hook     6 (>= 6) PASS
  pip/presenter        5 (>= 2) PASS
  diagram builds       5 (>= 4) PASS
  charts/counters      6 (>= 3) PASS
  kinetic              6 (>= 6) PASS
  challenger           2 (>= 2) PASS
  layout kinds        17 (>= 8) PASS
  lower thirds         1 (>= 1) PASS
  same kind twice in a row: 0 PASS
  longest still estimate: 5.6s at S07 PASS
  families: photo 8 (>=8), slide 11 (>=6), drawn 19, untagged 0, longest run 2 (<=2)
  kinetic over 6.5 s: none; kinetic text over 6 words: none
  first scene: hook_burst PASS
  roadmap timeline in chapter 0x: True
  recap pip in last chapter: True; end card: True
  first spoken line: 'Week one. Someone senior says the data is mostly clean. By Friday of week two, a single re'
  lint issues: 0
  article: 2497 words; v1 paragraphs kept 1/58 = 2%
  narration lines kept from v1 1/46 = 2%
  RESULT: PASS
```

## Scores (1-5)
Order: accuracy / depth / hook and interest / improvement vs v1 / confidentiality / house style.
- Before (peer review 21 Dec): 4 / 3 / 3 / 1 / 5 / 5
- After (self-assessed, not independent): 4 / 5 / 4 / 5 / 5 / 5

## Version 1 kept
- Article: 1/58 paragraphs = 2% (target < 30%). Article length 2497 words by the checker (code and tables partly excluded).
- Narration: 1/46 lines = 2% (target < 30%). Estimated runtime 12:08 at 150 wpm incl. wipes and the 20 s end card (window 12:00-14:30; close to the floor, so a faster voice could fall under 12:00).

## Merge recommendation
Peer review recommends merging NT15 into NT24 (First 90 Days). Kept as a separate folder per the brief and differentiated as strictly pre-decision (weeks before award or commitment); it never repeats NT24's gates. Recommendation for Flavio: publish NT15 + NT24 as a two-part pair, or fold NT15's feasibility radar into NT24 as its opening if the catalogue is cut to ~12 NT items.

## For Flavio
- Challenger voice: placeholder "Challenger"; voice not chosen (your confirmation needed).
- "SQL SERVER Reporting Services" decision: not used in this episode.

