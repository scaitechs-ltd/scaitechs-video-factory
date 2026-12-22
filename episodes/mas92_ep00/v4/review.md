# Review log: Maximo 7.6.1.x to Maximo Application Suite 9.2: The Route in Four Minutes (series trailer)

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
- Presenter line 'I'm Flavio, an AI-generated presenter' replaced by Mark; author's 16 years used as a byline line, not as a synthetic presenter.
- Order contradiction removed: discovery is now the first stop and the metro map lights in viewing order.
- Captions now take written forms (DB2, 7.6.1); pronunciation moves to the SSML layer.
- Second challenger line fixed: the weak repeat is replaced by a real sponsor question ('Can't we just upgrade now and move the database later?') with an evidence-based answer.
- Length cut to a trailer: about 3:40 narration plus end card (was a ten-takeaway list).
- Why-now added: 30 Sep 2025 end of base support (verified), 9.2 announced 25 Jun 2026 (verified), Java 25 only from April 2026 (verified).
- Stakes added: three silent failures (missing technicians, escalation, frozen screens) instead of eleven one-line takeaways.
- Article: no front matter, no Drive IDs, public disclaimer without 'internal use only'.

## Open points for Flavio
- Extended-support end date deliberately not stated (sources conflict: Sept 2026 for some 7.6.1 products, a partner says April 2027). Flavio to decide whether to quote one.
- Article is a series guide (~2,700 words) rather than a deep technical guide.
- House style: product and source titles that IBM/AWS spell "Db2" (Db2uInstance, "Amazon RDS for Db2 FAQs") are kept literally in code and source lists; prose uses DB2.

## Reuse of previous text
- Narration: 0.0% of 8-word sequences shared with the current repo narration (script.md v3.1); 0 of 12 narration parts reuse more than half their wording.
- Article: 0.2% of 8-word sequences shared with the current repo narration. The version-1 guides on Drive were not re-read for this measurement; the article was written fresh from the peer review and research, so overlap with v1 is expected to be near zero, but that is unmeasured.
- **Estimated % of v1 paragraphs kept: under 5%** (target < 30%).

## Scores (1-5; before = peer review 21 Dec, after = self-assessed)
| Criterion | Before | After |
|---|---|---|
| Accuracy for 9.2 | 4 | 4 |
| Depth | 2 | 3 |
| Hook / interest | 2 | 4 |
| Improvement vs v1 | 2 | 5 |
| Confidentiality | 4 | 5 |
| House style | 3 | 5 |
| **Average** | **2.83** | **4.33** |
