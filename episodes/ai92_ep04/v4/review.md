# Review log: ai92_ep04 (Maximo AI Service: models, status, prerequisites, cost, cadence)

Prepared 22 Dec 2026 by the AI 9.2 sub-orchestrator. Outputs: article.md, narration.md (generated from scenecues.md, word for word), scenecues.md.

## Process note (read first)

The brief asks for one writer sub-agent per episode and separate, independent reviewer sub-agents. **This sub-orchestrator had no tool to spawn sub-agents**, so the whole series was written and reviewed in one agent. The cycle below was run, but the reviews are **not independent**. An independent harsh review (fresh model, no access to my reasoning) is still needed before narration. Scores marked "after" are my own assessment.

## Cycle log

1. **Draft 1**: narration written fresh against the peer brief (hook, beats, visuals) and research dossier section A; scene cues written directly in the v3 engine format (Ep00 v3.1 grammar: `## N. Title` sections, `[[Tnn kind | key=value]]` cues, `[[+ step]]` builds, `**SPEAKER:**` lines, YAML payloads).
2. **Review 1 (automated pre-gate + checklist)**: local checker `_tools/check.py` (mirrors gate_v3 minimums: photos, PiP, diagram builds ≥3 beats, charts, kinetic ≤6 words, challengers, layouts, lower thirds, whoosh/tick, back-to-back kinds, estimated longest still at 150 wpm) plus a manual pass against the brief's hard rules. Findings: draft too short (~70% of the 12:00 floor), too few photos and kinetic moments, several stills over 12 s, one cue-line parsing bug (text on the same line as a step cue).
3. **Revision 1**: new chapters added (not padding: each adds a new practical point), build steps inserted, counts met.
4. **Addendum (22 Dec 01:40)**: every scene tagged `family=drawn|photo|slide`; presenter and PiP moments moved onto real photos; roadmap rendered as an animated version-1-style box slide; photo cutaways inserted (each with one new spoken line) so no family runs more than two scenes; each photo has a stock query (`kw`) and a drawn `fallback`.
5. **Review 2**: re-ran the checker and family check; measured sentence overlap with the current repo script (6-word shingles, ≥50% match = kept); rephrased reused sentences (Ep02 and Ep05 had 39% and 30% before rewording); fact re-verification on IBM and spec pages (below).
6. **Final**: narration.md regenerated from the final scenecues.md.

## Final measurements

- Spoken words: 1782; estimated runtime 11:52 at 150 wpm + 20 s end card (+ about 6–8 s of chapter wipes). Within 12:00–14:30.
- Local pre-gate: all minimums met; longest estimated still ≤ 12.0 s; no family runs over two; photo scenes ≥ 12, slide scenes ≥ 7 (addendum minimums 8 and 6).
- **Real gate_v3.py not run**: it needs recorded narration audio (timings) — out of scope (no narration allowed). Run it after recording.
- **% of version-1 sentences kept: 3%** (target < 30%). Measured against the current repo script (v3.x, which is already a revision of v1). The v1 article on Drive was not compared (Drive not read in this pass), so the article figure is measured against the script too.

## Corrections applied (peer review + research)

- Granite -> gpt-oss-120b per IBM Docs for pcc, mcc, nl2oslc, fmea; Slate 125m for similarity (VERIFIED on IBM Docs page).
- insightsgenerator (Condition Insight) = feature channel: customer-managed preview on non-production, SaaS can use directly (VERIFIED).
- English-only (VERIFIED).
- OpenShift 4.16+ and 3 primary + 6 secondary nodes VERIFIED on IBM's 'Deploying Maximo AI Service' page (kept, with node sizes and totals).
- 9.2.6 VERIFIED (IBM Support, 7 Dec 2026).
- 1B tokens = 10 AppPoints VERIFIED (IBM MAS 9.1 licensing PDF), used with dated source and a worked month.
- New conflict flagged honestly: IBM Docs say AI Service AppPoints can't be tracked in licensing dashboards; a third party reports Actions > Check AppPoints in 9.2.
- Security fix level 9.2.3 / critical CVE marked as third-party report, verify on IBM bulletin.
- Script length issue (v3.2 was 12:09 with data-readiness overlap) solved by moving all data work to the pump episode.

## What is new versus v1

New: odometer/AppPoints hero, template-to-model cutaway, channel table, hosted vs self-managed decision, refresh trap with MAXPROPVALUE query, 20-asset evaluation routine, questions for IBM, one-paragraph business summary.

## Scores (1–5)

| | Accuracy | Depth | Hook/interest | Improvement vs v1 | Duplication (5 = none) | Confidentiality | House style |
|---|---|---|---|---|---|---|---|
| Before (peer review 21 Dec) | 5 | 4 | 2 | 3 | 2 | 5 | 5 |
| After (self-assessed, not independent) | 5 | 5 | 4 | 5 | 4 | 5 | 5 |

## Confidentiality and house style checks

- No client, end client or colleague names; scenarios are labelled composite or synthetic, in sectors and sizes not tied to past engagements.
- Presenter Ada only; "Flavio Negri" only in the byline and end card. Challenger is a generic `[CHALLENGER]` voice.
- DB2, ORACLE, SQL SERVER in capitals; "Maximo Application Suite" in full in titles; "Maximo 7.6" / "Maximo 7.6.1.x" (no 7.6.1.2); "Go-Live"; no episode numbers in public text; "Sky Tecks" written as spoken in narration.
- No MRI or MxLoader content in this episode, so no non-affiliation line or Bruno Portaluri credit is needed.

## Open points for Flavio

- Independent review still to do (see process note).
- TTS: narration writes DB2 / ORACLE / SQL SERVER in capitals for captions; confirm the Azure lexicon reads ORACLE as "Oracle" and SQL SERVER as "sequel server" (Ep00 spelled them out instead).
- Photo scenes need licence-safe stock picks (queries given); each has a drawn fallback.
- SQL is illustrative and labelled so; worth a run against the Azure demo database before publishing.

## Merge recommendation for Flavio (whole AI 9.2 series)

The peer review proposed 7 -> 4 episodes (Ep02+03, Ep04+05, Ep06+07). Per the brief I kept seven folders and removed the duplication by giving each episode a distinct job:

| Pair | Now | Recommendation |
|---|---|---|
| MCP server + governed pilot | Ep02 = architecture (protocol, identity, zones, hints, OWASP); Ep03 = operations runbook (red lines, RACI, gates, 30 tests, kill switch, evidence pack) | **Keep both** if the series stays long-form: overlap is now small (identity and audit join are mentioned in both, by design). If you want 4 episodes, merge into one 14-minute "MCP from design to pilot" using Ep02 chapters 2-6 + Ep03 chapters 4-7. |
| AI Service + pump data | Ep04 = platform (models, preview status, English-only, prerequisites, cost, cadence); Ep05 = hands-on SQL on Maximo 7.6 | **Keep both**: different audiences (architect/budget vs data analyst). |
| Reliability Strategies + PM rationalisation | Ep06 = product mechanics on one pump; Ep07 = estate programme and switch-over | **Keep both**, or merge only if you cap the series at 4; Ep07 depends on Ep06 vocabulary. |

My view: the strongest merge candidate is Ep02+Ep03 (same audience, same pilot). The other two pairs now serve different viewers and are better separate.

