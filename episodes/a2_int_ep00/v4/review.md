# Review log: Maximo Application Suite 9 Integration: the series in four minutes (trailer) (a2_int_ep00)

Presenter: Mark. Written 22 Dec 2026. Files: article.md, narration.md, scenecues.md (this folder). Inputs: BRIEF.md; peer review /home/claude/peer/evom_int.md (this episode's brief and cross-series points); research /home/claude/research/mas92_int.md (this episode's section and cross-series facts); old texts in `_src/` (v1 script, current v2.1 script, current Drive article).

**Important process note (honest record).** The brief asks for one writer sub-agent and two independent reviewer sub-agents per episode. In this run the sub-orchestrator had no tool for spawning sub-agents (no Agent/Task tool was exposed, and the `claude` CLI in the container was not signed in). All drafting and both review passes were therefore done by the same agent, as separate, deliberately adversarial passes against a written checklist. Scores below are **self-assessed, not independent**. Flavio should treat them as provisional and, if he wants the independent check, run one reviewer per episode on these files before narration.

**Tools used for objective checks:**
- `_tools/cuecheck.py`: parses the cue file with the engine's own parser (`tools/mas92_v3_from_scenecues.py`, branch visual-v3-engine) and counts against the visual standard (hook, title, runtime at 150 wpm, photos, building diagrams, charts/counters, kinetic, challengers, PiP, distinct kinds, no back-to-back kind, chapter wipes, end card, lower third, unique ids, payloads) plus a house-style lint. `tools/gate_v3.py` itself needs rendered `shots.json`, which needs recorded narration, so the real gate can only run after narration (not done, per brief).
- `_tools/v1kept.py`: share of old paragraphs (v1 script + current v2.1 script + current article, staged in `_src/`) with a match ≥ 0.6 in the new narration or article, plus sentence-level near-copies (≥ 0.7).
- WebFetch/WebSearch verification of kept version/date claims (listed per episode).

## Cycle

**1. Draft.** Story-led cold open (green dashboard vs rising queue), five-doors hero diagram including the 9.2 MCP server, teaser frame per episode instead of a list, five-answers checklist, partner-calendar challenger. Article rebuilt as a field guide: what changes table, five doors, day-one inventory SQL and log searches, four monitoring signals incl. Kafka retention, five answers, series map.

**2. Review pass 1 (adversarial, against brief + peer + research checklist): findings and fixes**
- Timeline error: queue stopped Friday 21:12 although Manage went live Saturday. Fixed: Saturday 21:12, team left 18:00, everywhere (hook, counter, article).
- 'Rebuilt for Java 25' stated for the whole MAS 9 family; true only from the April 2026 release (9.2 cycle). Qualified in narration; article table cites IBM's Java 25 announcement.
- Article said logs showed 34 callers; Ep04 says configuration 20 + traffic 11 + people 3. Made consistent.
- Visual minimums failed on first parse (3 photos, 3 diagrams, 3 kinetic). Added partner-lanes migration path, 3 photos, 3 kinetic moments.
- Lowercase 'go-live' (2). Fixed to Go-Live.

**3. Revision.** All findings above fixed in the files.

**4. Review pass 2: findings**
- Re-ran cuecheck (short-format rules): PASS, 643 words ≈ 4:17 (+20 s end card).
- Checked no other episode retells the stopped-queue story: Video01, Ep02 and Ep05 no longer use it (Ep02's bad-message switch is a test, not the anecdote).
- One challenger card only (trailer rule, as accepted for the MAS92 trailer).

**5. Final.** Current files. Automated pre-gate: PASS; narration 643 words ≈ 4.3 min at 150 wpm (+20 s end card); article 2622 words.

## Fact verification
Kafka retention behaviour (IBM Docs), bulk 200 behaviour (IBM REST docs), continuous queue from Manage 8.7 (IBM technote, mod. 24 Jun 2026), MxLoader 8.6 Oct 2026 (bportaluri.com change log). Java 25 from April 2026 and 9.2 user-API removals taken from the research dossier (IBM page and community blog); the user-API removal is hedged as 'reported' and 'confirm for your build'.

## Scores

| | Accuracy | Depth | Hook / interest | Improvement vs v1 | Confidentiality | House style |
|---|---|---|---|---|---|---|
| Before (peer review) | Accuracy 4 · Depth n/a · Hook 4 · Improvement vs v1 3 · Duplication 2 · Confidentiality 5 · House style 4 (peer review 21 Dec) | | | | | |
| After (self-assessed, not independent) | 4.5 | 4 | 5 | 4 | 5 | 4.5 |

**Version-1 text kept:** 8% of old paragraphs (target < 30%); sentence-level near-copies 2%. (Matches found are titles only, where any.)

## Merge or scrap recommendation for Flavio
No merge. Peer review rated it the best hook; the stopped-queue story now lives only here.

## Open points for Flavio
- Independent review not run (see process note). Recommend one fresh reviewer per episode before narration.
- Challenger voice and name are placeholders ("Challenger").
- Presenter Mark confirmed by the task; the voice choice for Mark is Flavio's to confirm before any narration run.
- Real gate (`tools/gate_v3.py`) can only run after narration and planning; the pre-gate here mirrors its counts.

## Independent review (22 Dec 2026)
A separate reviewer checked this episode after the cycle above; findings, scores and the list of changes are in ../INDEPENDENT_REVIEW.md. Scene cues were reworked for the visual-families addendum (drawn / photo / v1-style slide).
