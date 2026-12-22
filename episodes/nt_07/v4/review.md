# Review log: nt_07 (presenter Ada)

## Process, stated plainly

- The brief asks for draft → independent review by a separate sub-agent → revision → second independent review → final. **This sub-orchestrator had no tool to spawn sub-agents in this session**, so both review rounds were done by the same writer with fresh-eyes checklists and automated checks (pre-gate, v1 overlap, house-style lint, arithmetic). They are **not independent reviews**. An independent review is still owed before recording.

## Cycle

1. **Draft 1**: script written in the compact source (src.txt), expanded to scenecues.md and narration.md by tools/build.py; article written.
2. **Review 1 (self, checklist)**: runtime, pre-gate counts, kinetic length, back-to-back templates, v1 paragraph overlap, house style, facts against the peer review and research dossier, live checks of every kept price/date/version.
3. **Revision**: runtime raised into the 12:00–14:30 window; passages that echoed version 1 re-voiced; failing pre-gate items fixed; facts below corrected.
4. **Review 2 (self)**: Flavio's addendum (22 Dec 01:40) applied: every scene tagged family=drawn|photo|slide, photo scenes carry a stock query and a drawn fallback, no run of three scenes from one family, at least 8 photo and 6 slide scenes; lint rerun; article extended with worked example, Q&A and mistakes table.
5. **Final**: files in this folder.

## Corrections and changes applied

- Hook rebuilt as a cold open on a measured fault (6.5-day approval, one node), per peer brief 'thirty nodes... inbox nobody trusts'.
- Four read-only measurement queries given for DB2 with ORACLE and SQL SERVER variants (version 1 named them but gave no SQL in the video).
- Added the 9.2 MCP angle from research: non-interactive workflows as agent tools; destructive hint is client-enforced (partner source, 6 Nov 2026).
- Added the 7.6.0.6 applet-free designer fact (IBM Support page).
- Story chapter (one work order, six and a half days) replaces the list of node types.

## Merge / scrap recommendation for Flavio

Peer review: merge the angle with the Maximo-to-MRI workflow migration episode. Recommendation: keep separate (this one is design and measurement inside Maximo; the other is migration). The teaser links them.

## Measures

- Narration: 1739 spoken words, about 11:35.6 of speech, 12:00.4 with chapter wipes and the 20 s end card (cap 15:00).
- Article: about 2766 words including tables and code (target 2,500–5,000; tables count towards this figure).
- Pre-gate (scenecues.md, before recording): all rules pass. The engine gate tools/gate_v3.py needs recorded narration and a render, so it has not been run.
- Version 1 kept: v1 paragraphs: 10; kept (>=40% shingles): 0 = 0%; v1 5-gram reuse overall: 9%. (Compared with the version 1 video script in the repo, origin/main; Drive v1 articles were not re-read.)

## Scores (1–5; before = peer review 21 Dec 2026, after = self-assessed, not independent)

| Dimension | Before | After |
|---|---|---|
| Accuracy | 4 | 5 |
| Depth | 5 | 5 |
| Hook / interest | 3 | 4 |
| Improvement vs v1 | 2 | 5 |
| Confidentiality | 5 | 5 |
| House style | 5 | 5 |
| **Average** | **4.0** | **4.8** |

## Independent review (fresh-eyes reviewer, 22 Dec 2026)

Done by a separate reviewer agent that did not write this episode. Full findings, per-episode scores and evidence: `../INDEPENDENT_REVIEW.md`. Originals before this pass: `../_backup_pre_review/<episode>/`. Fix scripts: `../_tools/review_fix/` (patch_src.py, add_steps.py, patch_articles.py). narration.md and scenecues.md were rebuilt from src.txt with `_tools/build.py`; the pre-gate passes.

## Structural variety pass (22 Dec 2026)

This episode now has its own opening type, intro order, chapter-opener rhythm, chapter-card design and close (see ../VARIETY.md and the Structure line in scenecues.md). Cues only; narration words unchanged. Pre-gate passes. Backup: ../_backup_pre_variety/nt_07/.
