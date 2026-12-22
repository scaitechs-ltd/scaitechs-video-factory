# Review log — a2_evom_ep06: Predict day one

**Method note (read first).** The brief asks for independent reviews by separate sub-agents. This sub-orchestrator had no agent-spawning tool in its session, so both review rounds were run by the same writer as deliberately adversarial passes against the peer review (`/home/claude/peer/evom_int.md`), the research dossier (`/home/claude/research/evo_sup_evom.md`) and mechanical checks (`_tools/cuecheck.py`, house-style grep, `_tools/v1kept.py`, fact checks on IBM/MRI/SFG20/ICO pages). Scores below are therefore **self-assessed, not independent**; an independent reviewer pass is still recommended before narration.

## Cycle

1. **Draft 1** written from scratch (new hook, new story, new structure); v2.1 script and v3.x article used only as fact sources.
2. **Review round 1 (findings against v1/v2.1 and draft 1):**
   - Mostly repeats Ep01–05 (duplication score 1).
   - Overdue-flood story told in three episodes.
3. **Revision 1:**
   - Recast as 'Predict day one': six early-warning queries, each predicting one failure, each with an owner and a treatment.
   - Overdue flood told once, here, in full (leisure-centre chain, 3,400 tasks); reset / catch-up / retire with statutory evidence rule.
   - New: zombie help-desk calls query and close-out campaign; frequency-unit check against SFG20; day-one rehearsal script.
   - Everything already covered by scope/mapping/reconciliation removed.
4. **Review round 2 (findings on revision 1):**
   - Duplicate-building query relied on a serviceaddress join that many systems don't populate — simplified to role table + address shown.
   - Article 2,480 words — FAQ added.
   - 22 Dec addendum applied: every scene tagged `family=drawn|photo|slide`, ≥8 photo/B-roll scenes with stock query and drawn fallback, ≥6 animated version-1-style slides, never more than 2 scenes in a row from one family.
5. **Final**: all fixes above applied; structural pre-gate passes (output below).

## Scores (1–5)

| Dimension | Before (peer review, v2.1/v3.x) | After (self-assessed) |
|---|---|---|
| Accuracy | 4 | 4 |
| Depth | 3 | 4 |
| Hook/interest | 3 | 5 |
| Improvement vs v1 | 2 | 5 |
| Confidentiality | 3 | 5 |
| House style | 4 | 4 |
| **Average** | **3.17** | **4.50** |

## Version-1 text kept

Sentences (≥8 words) with ≥0.6 similarity to any sentence of the v3.x article + v2.1 script: article **9%**, narration **6%** (target < 30%). Tool: `_tools/v1kept.py`.

## Facts

- Article: 2570 words. Narration: 1815 spoken words ≈ 12.1 min at 150 wpm + 20 s end card (cap 15:00).
- IBM support wording everywhere: base support ended 30 Sep 2025; extended (1 yr) and sustained (up to 5 yrs) only on 7.6.1.3 or later; 7.6.1.2 not eligible as it stands (IBM Support node 6570953, checked 22 Dec 2026).
- MRI non-affiliation line spoken once in the cold open; AI disclosure once; 'synthetic' spoken once, otherwise on-screen tags.

## Structural pre-gate (`_tools/cuecheck.py`, approximates tools/gate_v3.py, which needs rendered audio)

```
cues: 46  build steps: 9  kinds: architecture=2, broll=3, challenger=2, chapter_wipe=7, chart=1, code=2, code_diff=1, comparison=1, counters=1, end_card=1, hook_burst=1, kinetic=6, metric=1, migration_path=1, photo=8, presenter=1, slide=6, timeline=1
PASS first cue is hook_burst
PASS photo/broll >= 6
PASS diagram builds (architecture/migration_path/timeline, >=3 beats) >= 4
PASS charts/metric/counters/checklist/heatmap >= 3
PASS kinetic >= 6
PASS challenger >= 2
PASS distinct kind/layout >= 8
PASS no same kind+layout twice in a row (chapter_wipe excluded)
PASS chapter wipes >= 3
PASS roadmap (timeline or title_slide)
PASS presenter/pip >= 2
PASS end_card
PASS lower third present
PASS whoosh + tick sfx
PASS ADDENDUM: every scene has family=
PASS ADDENDUM: photo scenes >= 8
PASS ADDENDUM: v1-style slides >= 6
PASS ADDENDUM: photo scenes have kw and fallback
PASS ADDENDUM: no family more than 2 in a row
PASS no 'Flavio' as presenter
cues per minute of narration: see narration; scenes with beats: 11
```

## Open points for Flavio

- `slide` is a new cue kind (version-1-style animated multi-box slide, per the 22 Dec addendum). The v3 engine (`renderer/v3/scenes.py`) has no `slide` class yet; it needs one (or a mapping to the old box/arrow renderer) before render.
- Photo scenes in the cold open carry `pip=true` (Mark name card over a photo); the engine must honour `pip` on Photo scenes for the gate's PiP count.
- Challenger name and voice: placeholder `CHALLENGER`.
- 'SQL Server Reporting Services' kept in Microsoft's own capitalisation (pending your decision).
- Real `gate_v3.py` run only possible after narration is recorded and rendered.

## Merge recommendation (for Flavio)

The peer review suggested merging this episode into the others (duplication score 1/5). I kept the episode boundary and removed the duplication instead: it is now "Predict day one", six early-warning queries with owners and treatments, and it is the only place the overdue-PPM flood story is told. Recommendation: **keep it as a standalone episode**. Separately, scaitechs.com still carries about 15 older articles on the same topics (e.g. locations to buildings, post-migration reconciliation, decommission access): pick these seven as canonical and redirect the older pages before publishing.
