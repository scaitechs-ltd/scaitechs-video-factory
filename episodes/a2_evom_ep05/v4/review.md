# Review log — a2_evom_ep05: Ten thousand in, ten thousand out, four hundred wrong

**Method note (read first).** The brief asks for independent reviews by separate sub-agents. This sub-orchestrator had no agent-spawning tool in its session, so both review rounds were run by the same writer as deliberately adversarial passes against the peer review (`/home/claude/peer/evom_int.md`), the research dossier (`/home/claude/research/evo_sup_evom.md`) and mechanical checks (`_tools/cuecheck.py`, house-style grep, `_tools/v1kept.py`, fact checks on IBM/MRI/SFG20/ICO pages). Scores below are therefore **self-assessed, not independent**; an independent reviewer pass is still recommended before narration.

## Cycle

1. **Draft 1** written from scratch (new hook, new story, new structure); v2.1 script and v3.x article used only as fact sources.
2. **Review round 1 (findings against v1/v2.1 and draft 1):**
   - CROSS APPLY status lookup silently drops work orders and POs with no synonym row; ledger total taken from the same view hides it.
   - 'What is new in version 3.0' table and change log in the public article.
   - No FM checks (calls, cost codes, SFG20, fault codes).
3. **Revision 1:**
   - OUTER APPLY + UNMAPPED-STATUS bucket tested first; Gate A (unmapped = 0) and Gate B (raw table count = bucketed count); E1 gets an 'unmapped' term; PO query admits NULL explicitly; DB2/ORACLE lateral translations.
   - Hook rebuilt around that exact bug (200 dropped + 200 duplicates = balanced counts).
   - FM-01..04 checks: open help-desk calls (logged date), cost codes, SFG20 coverage, fault codes; 37-pence rounding case.
   - Version tables, change logs and front matter removed.
4. **Review round 2 (findings on revision 1):**
   - Fingerprint line claimed duplicates differ by created date — wrong; rewritten (two rows per key).
   - Teaser kinetic pointed at the archive episode instead of 'Predict day one' — fixed.
   - Article 32% similar to v3 by sentence (reference tables kept deliberately) — above the 30% target; narration 12%.
   - 22 Dec addendum applied: every scene tagged `family=drawn|photo|slide`, ≥8 photo/B-roll scenes with stock query and drawn fallback, ≥6 animated version-1-style slides, never more than 2 scenes in a row from one family.
5. **Final**: all fixes above applied; structural pre-gate passes (output below).

## Scores (1–5)

| Dimension | Before (peer review, v2.1/v3.x) | After (self-assessed) |
|---|---|---|
| Accuracy | 3 | 5 |
| Depth | 4 | 5 |
| Hook/interest | 3 | 4 |
| Improvement vs v1 | 3 | 4 |
| Confidentiality | 4 | 5 |
| House style | 3 | 4 |
| **Average** | **3.33** | **4.50** |

## Version-1 text kept

Sentences (≥8 words) with ≥0.6 similarity to any sentence of the v3.x article + v2.1 script: article **32%**, narration **12%** (target < 30%). Tool: `_tools/v1kept.py`.

## Facts

- Article: 3678 words. Narration: 1838 spoken words ≈ 12.3 min at 150 wpm + 20 s end card (cap 15:00).
- IBM support wording everywhere: base support ended 30 Sep 2025; extended (1 yr) and sustained (up to 5 yrs) only on 7.6.1.3 or later; 7.6.1.2 not eligible as it stands (IBM Support node 6570953, checked 22 Dec 2026).
- MRI non-affiliation line spoken once in the cold open; AI disclosure once; 'synthetic' spoken once, otherwise on-screen tags.

## Structural pre-gate (`_tools/cuecheck.py`, approximates tools/gate_v3.py, which needs rendered audio)

```
cues: 47  build steps: 15  kinds: architecture=3, broll=6, challenger=2, chapter_wipe=7, chart=2, code=1, code_diff=1, counters=1, end_card=1, hook_burst=1, kinetic=6, metric=1, migration_path=1, photo=6, presenter=1, slide=6, timeline=1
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
