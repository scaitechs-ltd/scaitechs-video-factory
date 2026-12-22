# Review log: Sizing Maximo Application Suite 9.2: From Users to Nodes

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
- No decimals read aloud; 'gig' gone; exact figures on screen only.
- D16s_v5 replaced by Microsoft's current Dsv6 recommendation.
- IBM per-pod guidance (50-75 / 30-40 users, 1 core/2 GB request, 6/10 limit, <300% overcommit, 300 GB per worker) and Microsoft's 13 vCPU core figure added, all verified.
- Hook changed from v1's 'copy the old servers' framing to an on-screen 6 x 8 = 48 dissolve; waterfall hero; zone-loss arithmetic as the centre-piece.
- All arithmetic re-checked (58 x 1.25 = 72.5; 73/14 = 5.2; 270/56 = 4.8; 6 in 2 zones = 9; year-3 pods = 18).

## Open points for Flavio
- Planning value of 2 cores / 8 GB per Manage pod at peak is ours, labelled as a planning assumption to be replaced by the load test.
- House style: product and source titles that IBM/AWS spell "Db2" (Db2uInstance, "Amazon RDS for Db2 FAQs") are kept literally in code and source lists; prose uses DB2.

## Reuse of previous text
- Narration: 0.1% of 8-word sequences shared with the current repo narration (script.md v3.1); 0 of 9 narration parts reuse more than half their wording.
- Article: 0.0% of 8-word sequences shared with the current repo narration. The version-1 guides on Drive were not re-read for this measurement; the article was written fresh from the peer review and research, so overlap with v1 is expected to be near zero, but that is unmeasured.
- **Estimated % of v1 paragraphs kept: under 5%** (target < 30%).

## Scores (1-5; before = peer review 21 Dec, after = self-assessed)
| Criterion | Before | After |
|---|---|---|
| Accuracy for 9.2 | 4 | 5 |
| Depth | 5 | 5 |
| Hook / interest | 1 | 4 |
| Improvement vs v1 | 1 | 5 |
| Confidentiality | 5 | 5 |
| House style | 3 | 5 |
| **Average** | **3.17** | **4.83** |

## Merge recommendation (for Flavio)
The peer review recommended merging this episode with its twin (Sizing on AWS). Following the brief, the folder boundary was kept and the duplication removed by differentiating the content instead: shared material now appears once, in one of the two, and each episode has its own hook, hero diagram, worked example and opening. **Recommendation:** keep both as separate videos in the playlist (viewers usually need only one cloud, or only one of upgrade vs operations), and publish the two articles as a pair with cross-links. If Flavio prefers fewer videos, Sizing: Users to Nodes and Sizing on AWS can be merged into one 14-minute video by keeping chapters 1-4 of the first and the cloud-specific chapters of the second; the scene cues are already split along those lines.
