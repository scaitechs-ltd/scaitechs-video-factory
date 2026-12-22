# Independent review: Maximo to MRI Evolution migration series (a2_evom_ep01–ep07)

Reviewer: independent sub-agent, fresh eyes, 22 Dec 2026. Standard: BRIEF.md with the 22 Dec ADDENDUM; compared with peer/evom_int.md and research/evo_sup_evom.md.
Originals backed up to `_backup_pre_review/<episode>/` (article.md, narration.md, scenecues.md). All fixes were made in place. narration.md is still generated from scenecues.md with `_tools/narr.py`, so the two files cannot drift apart.

## 1. Confidentiality (top check)

| Risk found | Where | Fix |
|---|---|---|
| The exact release "7.6.1.2" was repeated as the source (recap cards, kinetic text "7.6.1.2: not eligible", timeline branch, risk row "Source support gap on 7.6.1.2"). Put next to a hosted MRI target, SQL SERVER SQL and an archive with Power BI history, this repeats the identifying combination the peer review flagged. | Ep01, Ep04, Ep07 articles, cues and narration | Every 7.6.1.2 reference outside SQL-compatibility context removed. Support is now described as "7.6.1.3 or later required for Extended Support". Source-link labels now read "Maximo 7.6.1". Only the IBM docs URL path still contains 7.6.1.2; that is IBM's own 7.6.1 doc set. |
| A "client portal" plus "brief the client" / "the client is looking at the portal" cast the migrating organisation as a service provider with clients. That is the outsourced-FM-provider triad the brief says to drop. | Ep06 article and cues | Reworded to a customer self-service portal, centre managers and the board. "Account lead" is now "Customer-service lead". |
| Ep03 narration said "promised the client". | Ep03 cues | Now "promised building users". |
| "Lakehouse (e.g. Databricks)" and "Azure staging" in the tool scorecard. A named lakehouse product for archive and history, next to the rest of the series, is a needless specific. | Ep04 | Generalised to "Lakehouse" and "cloud-hosted staging". |
| Checked and clean | all | No client, end-client, colleague, contract code, site code, go-live date or "sequence lookup" / delta-extract pattern. Synthetic sectors: museum, retail, hotel, marina, hospital, leisure, cold storage, science park. Phasing examples are by function, building type or building group, never by contract. |

Residual (for Flavio): all SQL is in SQL SERVER dialect, and the series says target discovery runs through templates and exports. Each is generic on its own (MRI Evolution itself runs on SQL Server). Together with the author's public profile, they still say "has done this". Flavio has allowed a high-level description of that experience.

## 2. Facts verified on the web (22 Dec 2026)

- **IBM support (node 6570953, modified 4 Jun 2024):** base support for 7.6.1.x ended 30 Sep 2025. IBM offered one year of Extended Support plus up to five years of Sustained Support. The eligibility conditions (7.6.1.3 or later, current S&S, unable to upgrade, upgrade roadmap) sit in the Extended section. The page does **not** say they apply to Sustained, and it gives **no calendar end date**.
- An IBM Community notice gives Extended Support's end as **30 Sep 2026**. endoflife.ai gives Sustained Support's completion as **30 Sep 2030** (usage help and known defects, no new fixes).
- **Errors corrected.**
  - (a) All three episodes spoke of Extended Support in the present tense ("you can buy a year…"). It ended three months ago.
  - (b) Ep01 and Ep07 said both Extended and Sustained Support require 7.6.1.3. IBM ties that condition to Extended only.
  - (c) "Up to September 2030" was attributed to IBM. It now cites the public tracker, with "IBM gives no date, confirm with IBM".
  - Now: "7.6.1.2 (below 7.6.1.3) was not eligible for Extended Support" is true but moot, and the practical message is "no new fixes during dual running". Sources added: the IBM Community notice and endoflife.ai.
- **MRI Evolution (G-Cloud 15 definition):** confirmed SQL Server, cloud SaaS, prod and test in separate subscriptions, extract → cleanse → import templates → MRI uploads and validates, 4D Framework sprints, train-the-trainer with end-user training excluded, SSRS plus Dashboard tool, AES-256 TDE, annual CREST penetration tests. G-Cloud 15 does **not** mention web services; Ep04 now attributes them to the older G-Cloud 13 listing.
- **MRI v7 blog (31 Mar 2026, modified 22 Apr):** confirmed the navigation menu, What's New, Agora Assistant, Agora Insights and the integrations.
- **SFG20 webinar page:** confirmed the real-time API that creates classifications pre-mapped to SFG20 codes, which generate PPM templates.

## 3. SQL read as a DBA (defects fixed)

| Ep | Defect | Fix |
|---|---|---|
| 05 | `CONCAT_WS` skips NULL arguments **and their separators**. Two different records (no priority + fault F1 vs priority F1 + no fault) got the same fingerprint, so the content check was blind exactly where it mattered. VARCHAR and NVARCHAR of the same text also hash differently. | `COALESCE` on every field, an explanation paragraph, a cast-to-NVARCHAR note, and the translation table corrected. Narration explains it (new content). |
| 05 | The PO outstanding query excluded `'COMP'`, which is not a POSTATUS value, and claimed the REVISIONNUM join "keeps superseded revisions out". It doesn't: status and history flag do. | `COMP` removed. Sentence corrected, with a note to check internal values. |
| 05 | Rule IDs contradicted Ep02. Ep05 used EXC-WO-01 for history and EXC-WO-02 for completed status, but in Ep02 EXC-WO-02 is "tasks follow parent". | The ledger rows are now EXC-WO-01 broken down by reason. Spoken "rule two" is now "work-order rule one" (Ep01, Ep05). |
| 05/02 | `TOP 1` ordered only by level, so non-deterministic if a level holds two rows. | Tie-break on `synonymdomainid`, plus a note that a plain LEFT JOIN would double-count a label defined at two levels. |
| 05 | Checked and correct: OUTER APPLY + `UNMAPPED-STATUS` tested first; second CROSS APPLY scalar safe; Gate B counts the raw table vs the view (LEFT JOIN + COALESCE catches a whole missing site); `NULL NOT IN` handled; E1–E4 worked arithmetic. | — |
| 02 | The SR row in the predicate table was an *inclusion* predicate in a table of *exclusion* predicates (a reader copying it would exclude the open calls). | Rewritten as an exclusion predicate (`RESOLVED`, `CLOSED` or history). Narration adds "write every predicate the same direction". |
| 02 | The hash check only proved the register wasn't edited, not that the approved predicate ran. | Article and narration now say the pipeline must execute the predicate from the register (`sp_executesql`). |
| 02 | Exclusion key PK allows one record under two rules, so G5 "count of keys = count excluded" double-counts. | G5 is now distinct keys = ledger excluded count. |
| 02 | EXC-AS-03 = 18,400 *and* 37 re-included, which conflicted with Ep01's net 18,400. | Gross 18,437, net 18,400. |
| 03 | The key table put service requests at site level (`SITEID|TICKETID`). A TICKET is keyed by class + ticket ID. The PO key lacked REVISIONNUM. | SR: `SR|TICKETID`. PO: `SITEID|PONUM|REVISIONNUM`. PM added. Narration updated. |
| 03 | The PM/job-plan query filtered `pm.status = 'ACTIVE'` on the *display label*, breaking the series' own first rule. The job-plan join had no orgid or revision (row multiplication). The failure-code join had no orgid. | Status is checked on `MAXVALUE` via EXISTS (cannot multiply rows). The job-plan join uses `orgid` + `pluscrevnum = pm.pluscjprevnum`. orgid added to the failure-code join. |
| 06 | Same label-based `pm.status = 'ACTIVE'` (article and on-screen payload). | Same EXISTS fix in both. Narration explains it. |
| 04 | The parity check missed a NULL description on one side (`<>` with NULL is unknown). | `COALESCE(..., N'')` comparison. Narration adds "an empty description is a difference". |
| 07 | `v_wo_bucket` filters `ISTASK = 0`, so archiving the full WORKORDER table through it tagged **every task** `NOT-CLASSIFIED` and E5 could never close. | The text now requires `v_wo_bucket_final` to include tasks, taking the parent's bucket. Narration explains the trap. |
| 07 | The E5 query compared one manifest *file* row to the whole table (the PK allows several files per table) and never tested `NOT-CLASSIFIED`. | The manifest is summed per table, with LEFT JOIN, not-classified count and a NULL guard. |
| 07 | The history+current report matched assets on bare `ASSETNUM`, which pulls in other sites' sprinklers, and output bare numbers while the MRI side output `SITEID|ASSETNUM`. That is the article's own pitfall 5. | EXISTS on siteid + assetnum. Both refs built as `SITEID|...`. |
| 07 | The on-screen escalation condition used ORACLE `sysdate` in a SQL SERVER series. | `DATEADD(day, 60, GETDATE())`. |
| 01 | A comment claimed a problem-code check that the query doesn't do. | Comment corrected. |
| all | Every article SQL block parses with sqlglot (T-SQL). The rest was checked by reading: the LOCANCESTOR deepest-building query, recursive CTE, ASSETSPEC pivot, FAILURELIST hierarchy, zombie-call WORKLOG join, character and spreadsheet patterns, LONGDESCRIPTION.LDKEY join, the freeze, escalation and catalogue queries, the DOCLINKS/DOCINFO manifest, and the scorecard and cost arithmetic. All are sound. | — |

## 4. Scene cues (engine parse defects: would have broken rendering)

- **27 cues had a missing separator** (`src="…" id=S03`). The engine parser (`parse_cue`, split on ` | key=`) would have lost the scene id and corrupted `src`. Fixed.
- **42 slide cues used the key `v1_style=`.** The parser's key pattern `[a-z_]+=` cannot match a digit, so the whole style text was glued into `layout=` and the layout was unrecognisable. Renamed to `slide_style=`.
- **Ep01: cue residue** (`" | motion="plate flips in"]]`) **would have been spoken by TTS.** Removed.
- **Pacing.** Pacing was 7–10 s per visual change (cues + build steps + beats). The approved Ep00 runs about 4 s, and the standard says ≤6 s typical. 244 build steps were added at sentence boundaries, with motions by scene kind (crop/caption change for photo, highlight-to-next-box for slides, clause highlight for code, phrase punch for kinetic). Pacing is now **5.5–6.7 s** (Ep06 6.7 and Ep07 6.3 are the slowest).
- All 7 pass `_tools/cuecheck.py`:
  - family alternation ≤2 in a row;
  - ≥8 photo, ≥6 slide;
  - kw plus fallback on every photo;
  - ≥6 kinetic, ≥2 challengers, chapter wipes, lower third, recap, end card.
- YAML payloads parse.
- `tools/gate_v3.py` itself was not run: it needs rendered audio.

## 5. Ep05 version-1 reuse, and narration length

- Ep05 article: v1 reuse cut from **32% to 8%** (11/142 sentences, `_tools/v1kept.py`) by rewriting 29 sentences and table cells in new words. No reference table was removed; the manifest table now points at the section 5 fingerprint fields.
- All other articles: 10–22% (Ep07 22% is the highest).
- Narrations: 8% or less, except Ep05 at 12%.
- Narration lengths now, at 150 wpm, plus a 20 s end card (all under 14:30). New lines are substance, not padding: GL-usage numbers, PO revision and SR keys, the no-building exception list, predicate direction, executing from the register, NULL separators, the zombie-call breakdown, task bucketing, and the support-clock reality.

| Episode | Before | After |
|---|---|---|
| Ep01 | 12.1 | 12.7 |
| Ep02 | 12.0 | 12.6 |
| Ep03 | 12.0 | 12.7 |
| Ep04 | 12.1 | 12.8 |
| Ep05 | 12.3 | 12.7 |
| Ep06 | 12.1 | 12.7 |
| Ep07 | 12.0 | 12.8 |

## 6. Scores after this review (1–5)

| Ep | Accuracy | Depth | Hook | vs v1 | Confidentiality | House style |
|---|---|---|---|---|---|---|
| 01 | 5 | 4 | 5 | 5 | 5 | 5 |
| 02 | 5 | 5 | 5 | 4 | 5 | 5 |
| 03 | 5 | 4 | 4 | 4 | 5 | 5 |
| 04 | 5 | 4 | 5 | 5 | 5 | 5 |
| 05 | 5 | 5 | 5 | 4 | 5 | 5 |
| 06 | 5 | 4 | 5 | 5 | 4 (portal/SLA story still FM-provider-flavoured; acceptable) | 5 |
| 07 | 5 | 5 | 5 | 4 | 5 | 5 |

Before this review, Accuracy would have been 3–4 across the board: the CONCAT_WS, E5, task-bucket and SR-key bugs plus the expired-support tense.

## 7. Open points for Flavio

1. Confirm the support wording. "Extended ended 30 Sep 2026" comes from an IBM Community notice and "Sustained to Sep 2030" from a third-party tracker. IBM's own page gives no dates.
2. Residual identifiability (section 1): SQL SERVER-only SQL plus hosted target plus archive. Acceptable under the "high-level experience" rule, but this is his call.
3. Pending house-style decision: "SQL Server Reporting Services" wording (Ep01, Ep07).
4. The auto-added build steps use generic motions. The illustrator may refine them per scene. Re-run `tools/gate_v3.py` after narration audio exists.
