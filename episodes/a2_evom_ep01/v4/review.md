# Review log — a2_evom_ep01: One million work orders, eighteen thousand move

**Method note (read first).** The brief asks for independent reviews by separate sub-agents. This sub-orchestrator had no agent-spawning tool in its session, so both review rounds were run by the same writer as deliberately adversarial passes against the peer review (`/home/claude/peer/evom_int.md`), the research dossier (`/home/claude/research/evo_sup_evom.md`) and mechanical checks (`_tools/cuecheck.py`, house-style grep, `_tools/v1kept.py`, fact checks on IBM/MRI/SFG20/ICO pages). Scores below are therefore **self-assessed, not independent**; an independent reviewer pass is still recommended before narration.

## Cycle

1. **Draft 1** written from scratch (new hook, new story, new structure); v2.1 script and v3.x article used only as fact sources.
2. **Review round 1 (findings against v1/v2.1 and draft 1):**
   - Title read-out and AI line opened the v2.1 video; no story.
   - MRI Evolution almost absent; no UK FM objects (SFG20, cost codes, fault codes, open calls).
   - Support position stated without the 7.6.1.2 eligibility gap.
   - Four one-line synthetic scenarios (university, museum, port, hospital) recycled elsewhere in the series.
   - Profiling SQL selected status via a DISTINCT join that can double rows.
3. **Revision 1:**
   - Cold open: odometer 1,000,000 → 18,000 plus the auditor's ten-second question.
   - One story told properly (museum trust: location tree drawn twice; role-first rule).
   - New section 'What MRI Evolution expects' (hosted SQL SERVER, import templates, 4D sprints, train-the-trainer, SSRS/Agora, v7 menus, SFG20 API) and a UK FM object table.
   - Explicit: IBM extended/sustained support needs 7.6.1.3+; 7.6.1.2 not eligible as it stands.
   - Port operator (no-DB-access) and hospital overdue-wave stories removed; 'no DB login' kept only as a fact.
   - FM profiling queries added (open SRs, failure class coverage, GL accounts used); DISTINCT-join caveat added.
4. **Review round 2 (findings on revision 1):**
   - Ep01 article said SFG20 load order is in 'section 4' of the mapping episode — wrong cross-reference (now section-free).
   - Narration first draft 9 min — expanded to 12.1 min with route-through-series chapter.
   - 22 Dec addendum applied: every scene tagged `family=drawn|photo|slide`, ≥8 photo/B-roll scenes with stock query and drawn fallback, ≥6 animated version-1-style slides, never more than 2 scenes in a row from one family.
5. **Final**: all fixes above applied; structural pre-gate passes (output below).

## Scores (1–5)

| Dimension | Before (peer review, v2.1/v3.x) | After (self-assessed) |
|---|---|---|
| Accuracy | 4 | 4 |
| Depth | 3 | 4 |
| Hook/interest | 2 | 4 |
| Improvement vs v1 | 2 | 5 |
| Confidentiality | 3 | 5 |
| House style | 4 | 4 |
| **Average** | **3.00** | **4.33** |

## Version-1 text kept

Sentences (≥8 words) with ≥0.6 similarity to any sentence of the v3.x article + v2.1 script: article **15%**, narration **8%** (target < 30%). Tool: `_tools/v1kept.py`.

## Facts

- Article: 2799 words. Narration: 1812 spoken words ≈ 12.1 min at 150 wpm + 20 s end card (cap 15:00).
- IBM support wording everywhere: base support ended 30 Sep 2025; extended (1 yr) and sustained (up to 5 yrs) only on 7.6.1.3 or later; 7.6.1.2 not eligible as it stands (IBM Support node 6570953, checked 22 Dec 2026).
- MRI non-affiliation line spoken once in the cold open; AI disclosure once; 'synthetic' spoken once, otherwise on-screen tags.

## Structural pre-gate (`_tools/cuecheck.py`, approximates tools/gate_v3.py, which needs rendered audio)

```
cues: 46  build steps: 21  kinds: architecture=2, broll=7, challenger=2, chapter_wipe=7, chart=1, code=1, counters=1, end_card=1, hook_burst=1, kinetic=6, metric=1, migration_path=1, photo=5, presenter=2, slide=6, timeline=2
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
cues per minute of narration: see narration; scenes with beats: 15
```

## Open points for Flavio

- `slide` is a new cue kind (version-1-style animated multi-box slide, per the 22 Dec addendum). The v3 engine (`renderer/v3/scenes.py`) has no `slide` class yet; it needs one (or a mapping to the old box/arrow renderer) before render.
- Photo scenes in the cold open carry `pip=true` (Mark name card over a photo); the engine must honour `pip` on Photo scenes for the gate's PiP count.
- Challenger name and voice: placeholder `CHALLENGER`.
- 'SQL Server Reporting Services' kept in Microsoft's own capitalisation (pending your decision).
- Real `gate_v3.py` run only possible after narration is recorded and rendered.

## Series-level dedup (story bank, one story per episode)

museum trust (location roles) · retail chain "DONE" (scope) · hotel group PLANT-01 (keys) · marina lakehouse (tooling; the only place the hosted no-DB-access target is discussed, as a design fact) · private hospital dry run (reconciliation bug) · leisure-centre Monday flood (day one) · cold-storage insurer + lapsed certificate (archive). The stopped sequential queue story is not used anywhere in this series. Synonym domains are explained in full only in the scope episode.
