# Review log: a2_nt18

Presenter: Mark (AI-generated). Output files: article.md, narration.md (generated from scenecues.md, word for word), scenecues.md (engine cue format, parsed with tools/mas92_v3_from_scenecues.load from origin/visual-v3-engine).

## Important: how the reviews were done
The brief asks for two independent reviews by separate sub-agents. **This runtime gave the sub-orchestrator no agent-spawning tool**, so no separate reviewer could be launched. Both review rounds below are a harsh self-review against the brief, the peer review (/home/claude/peer/ai92_nt_bsad.md) and the research dossier, plus an automated gate (_tools/check.py: engine parser, Visual Standard minimums, kinetic limits, family alternation, house-style lint, runtime at 150 wpm, % of version 1 kept by 6-word shingles). **An independent review is still owed before narration or rendering.**

## Cycle
1. Draft written from scratch (not edited from v1): structure, hook, hero diagram and scenarios are new.
2. Review 1 (self, harsh): Self-review found: field-list narration (peer complaint) replaced by one record going wrong and being fixed; runtime 10:45 (added preparation, evidence folder); a pip-pip repeat in the close.
3. Revision applied.
4. Review 2 (self + automated gate): Second pass: 12:04, all counts pass. The 8.6 date is from the post URL only; the auto-request-key shortcut is from the author's 2021 post and hedged.
5. Addendum 22 Dec 01:40 applied: every scene tagged family=drawn|photo|slide, alternation enforced (longest run 2), >= 8 photo and >= 6 slide scenes, stock queries and drawn fallbacks on photo scenes, animated v1-style slide spec on slide scenes.

## What changed versus version 1
Kept the '4,000 assets by Friday' hook; rebuilt around a simulated live sheet. Bruno Portaluri credited by name in narration (0B, close), on screen and on the end card. Maximo Application Suite 9 API-key requirement made central: dedicated integration user, least-privilege group, expiring key, REST service, BMXAA9301E authorisation-name fix, mxe.int.enableosauth, /maxrest caveat, key hygiene. New: AddChange vs Sync child behaviour, location hierarchy worked load, batch-size timings, side-effects table, three-way reconciliation, Wednesday-to-Friday timeline, beyond-loading uses, when not to use it. Versions 8.5 (Jan 2026) and 8.6 (Oct 2026) from the author's blog listing.

## Final gate output
```
== a2_nt18: 53 scenes, 1730 spoken words, est runtime 12:04
  photo/broll/hook     6 (>= 6) PASS
  pip/presenter        5 (>= 2) PASS
  diagram builds       9 (>= 4) PASS
  charts/counters      5 (>= 3) PASS
  kinetic              6 (>= 6) PASS
  challenger           2 (>= 2) PASS
  layout kinds        18 (>= 8) PASS
  lower thirds         1 (>= 1) PASS
  same kind twice in a row: 0 PASS
  longest still estimate: 4.8s at S31b PASS
  families: photo 10 (>=8), slide 11 (>=6), drawn 20, untagged 0, longest run 2 (<=2)
  kinetic over 6.5 s: none; kinetic text over 6 words: none
  first scene: hook_burst PASS
  roadmap timeline in chapter 0x: True
  recap pip in last chapter: True; end card: True
  first spoken line: "Wednesday, twenty to five. An email: the new site's four thousand assets need to be in Max"
  lint issues: 1
    scenecues: bare 7.6 ok only for family; check: … password to API key" | from="Maximo 7.6 style: user and password" | t…
  article: 2134 words; v1 paragraphs kept 3/45 = 7%
  narration lines kept from v1 0/36 = 0%
  RESULT: PASS
```

## Scores (1-5)
Order: accuracy / depth / hook and interest / improvement vs v1 / confidentiality / house style.
- Before (peer review 21 Dec): 5 / 5 / 4 / 1 / 5 / 5
- After (self-assessed, not independent): 5 / 5 / 5 / 5 / 5 / 5

## Version 1 kept
- Article: 3/45 paragraphs = 7% (target < 30%). Article length 2134 words by the checker (code and tables partly excluded).
- Narration: 0/36 lines = 0% (target < 30%). Estimated runtime 12:04 at 150 wpm incl. wipes and the 20 s end card (window 12:00-14:30; close to the floor, so a faster voice could fall under 12:00).

## Merge recommendation
None.

## For Flavio
- Challenger voice: placeholder "Challenger"; voice not chosen (your confirmation needed).
- "SQL SERVER Reporting Services" decision: not used in this episode.
- Re-check the current MxLoader version on bportaluri.com on the publish date.
