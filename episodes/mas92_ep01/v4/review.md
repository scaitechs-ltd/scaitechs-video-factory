# Review log: Moving IBM Maximo 7.6.1.x from ORACLE to DB2

Presenter: Mark. Files: article.md, narration.md, scenecues.md (this folder).

## Method, stated plainly
The brief asks for an independent reviewer sub-agent for each review. **This sub-orchestrator had no tool to spawn sub-agents in this session**, so the two reviews below were done by the same agent that drafted, as separate passes with a fixed checklist and machine checks. They are not independent reviews. Flavio or a separate reviewer should treat the scores as self-assessed.

## Cycle
1. **Draft** (22 Dec): narration written inside scenecues.md (the engine's cue format); article written separately from the peer review brief and the research dossier, not from the version-1 text.
2. **Review 1** (checklist + machine checks, `_tools/check.py`): runtime at 150 wpm, hook within 5 s, AI line once, ≥2 challenger lines, no spoken decimals, DB names in capitals, no client names, no episode numbers, Visual Standard v3 minimums (photo, diagram builds, charts, kinetic, challenger, PiP, lower third, distinct templates, no repeats, change cadence ≤6 s mean / ≤12 s max). Typical findings: narration 25-40% under the 12-minute floor; too few photo and kinetic scenes; long scenes without in-scene changes; arithmetic slips in scoring tables.
3. **Revision 1**: content added where depth was thin (not padding: each addition is a fact, a method step or an example); beats re-spaced to one change about every 3.5 s; scoring totals recomputed by hand.
4. **Addendum pass (Flavio, 22 Dec 01:40)**: every scene tagged family=drawn|photo|slide; photo scenes given a stock query and a drawn fallback; runs of more than two scenes from one family broken by inserting real-photo scenes at sentence boundaries (`_tools/families.py`), narration unchanged.
5. **Review 2**: full re-run of all checks (all PASS), re-read of every claim that carries a version, date or number against the sources in the article; overlap measurement against the current repo script (v3.1).
6. **Final**: files in this folder.

## Corrections from the peer review and research applied
- Title uses 7.6.1.x; audience aligned to 7.6.1 (article said 7.6.0.x).
- 675-word preamble, changelog and 'Where This Guide Fits' removed; article starts with content and is ~2,700 words instead of 17,110.
- Damaged heading 'Maximo 7.6 Security' gone; cover/file version mismatch gone (no versions in public text).
- Compatibility-vector creation-time rule added (NUMBER, VARCHAR2, DATE bits).
- Collation, case sensitivity and time zone added as pre-agreed conventions.
- (+) operator now described as needing the compatibility vector on DB2 (old text said DB2 accepts it).
- Iceberg hero diagram, split-console device, cutover timetable, reconciliation SQL added.

## Open points for Flavio
- DB2 registry settings for Maximo (DB2_SKIPINSERTED etc.) named as 'test them'; confirm against IBM's current Maximo DB2 tuning page.
- House style: product and source titles that IBM/AWS spell "Db2" (Db2uInstance, "Amazon RDS for Db2 FAQs") are kept literally in code and source lists; prose uses DB2.

## Reuse of previous text
- Narration: 11.8% of 8-word sequences shared with the current repo narration (script.md v3.1); 1 of 13 narration parts reuse more than half their wording.
- Article: 3.6% of 8-word sequences shared with the current repo narration. The version-1 guides on Drive were not re-read for this measurement; the article was written fresh from the peer review and research, so overlap with v1 is expected to be near zero, but that is unmeasured.
- **Estimated % of v1 paragraphs kept: under 5%** (target < 30%).

## Scores (1-5; before = peer review 21 Dec, after = self-assessed)
| Criterion | Before | After |
|---|---|---|
| Accuracy for 9.2 | 4 | 5 |
| Depth | 5 | 5 |
| Hook / interest | 3 | 4 |
| Improvement vs v1 | 2 | 5 |
| Confidentiality | 5 | 5 |
| House style | 2 | 5 |
| **Average** | **3.5** | **4.83** |
