# Review log: Moving BIRT and Cognos Reports to DB2

Presenter: Mei. Files: article.md, narration.md, scenecues.md (this folder).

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
- Rebuilt for the series pipeline with presenter Mei (data and reporting), no Gemini legacy voice dependency.
- Front matter (Drive IDs, 'presenter Mei', change notes) removed from the article.
- BIRT stated as not deprecated; BIRT runtime update in Manage 9.1; Cognos Analytics 12 stand-alone from Manage 9.0 (IBM Docs).
- Suite-included Cognos scope added (community source, flagged).
- Hook 'labour cost down 7% overnight, nothing errored'; parity scoreboard and triage funnel visuals.
- Result-set diff method made concrete (frozen snapshot, EXCEPT both ways, evidence pack).

## Open points for Flavio
- Exact BIRT runtime version (4.16) not stated on screen; add it if Flavio wants after checking IBM's 9.1 page.
- Cognos-included entitlement terms come from a 2024 community post; confirm current terms.
- House style: product and source titles that IBM/AWS spell "Db2" (Db2uInstance, "Amazon RDS for Db2 FAQs") are kept literally in code and source lists; prose uses DB2.

## Reuse of previous text
- Narration: 9.3% of 8-word sequences shared with the current repo narration (script.md v3.1); 0 of 10 narration parts reuse more than half their wording.
- Article: 1.8% of 8-word sequences shared with the current repo narration. The version-1 guides on Drive were not re-read for this measurement; the article was written fresh from the peer review and research, so overlap with v1 is expected to be near zero, but that is unmeasured.
- **Estimated % of v1 paragraphs kept: under 5%** (target < 30%).

## Scores (1-5; before = peer review 21 Dec, after = self-assessed)
| Criterion | Before | After |
|---|---|---|
| Accuracy for 9.2 | 4 | 5 |
| Depth | 4 | 5 |
| Hook / interest | 4 | 4 |
| Improvement vs v1 | 4 | 4 |
| Confidentiality | 5 | 5 |
| House style | 4 | 5 |
| **Average** | **4.17** | **4.67** |
