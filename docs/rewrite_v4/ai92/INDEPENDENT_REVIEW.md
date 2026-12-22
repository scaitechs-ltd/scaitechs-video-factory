# Independent review: AI 9.2 series rewrite (7 episodes)

Reviewer: separate agent with fresh eyes. I did not write these files. Reviewed 22 Dec 2026, about 02:00 CET.
Standards used: `/home/claude/rewrite/BRIEF.md` (including the 01:40 addendum), `/home/claude/peer/ai92_nt_bsad.md` and `/home/claude/research/ai_reporting_nt_bsad.md`.
Originals were backed up to `ai92/_backup_pre_review/<episode>/` before I edited anything. My helper scripts are in `ai92/_review_tools/` (`overlap.py`, `apply.py`).

## Verdict

This is a real rewrite, not a polish. The hooks come from the peer brief. The practical material is new: security SQL, the audit join, the DB2 timestamp trap, token arithmetic, duty/standby and the waterfall. Every episode now has its own visual identity.

The writer's self-review missed six things, all fixed below:
1. Four episodes were **under the 12:00 spoken floor**.
2. Two claims were credited to the wrong IBM source, or rested on a third-party source when an IBM source exists.
3. One claim was stated as fact although IBM Docs contradict it.
4. Four engine rule breaks: back-to-back same-kind scenes in three episodes, and one episode below the diagram-build minimum.
5. One cue had narration on the same line as the cue, which is a parse bug.
6. One chart payload that did not add up.

## 1. Fact verification (web, 22 Dec 2026)

| Claim | Status | Source |
|---|---|---|
| gpt-oss-120b for pcc/mcc/fmea/nl2oslc; Granite 3.2 8B Instruct users must move | **Verified.** The page gives no per-template model table, only the migration instruction. The Ep04 table header is softened to match. | IBM Docs, Maximo AI Service (c_ctr_ai_integrattion_manage) |
| Similarity = Slate 125m embeddings | Verified | same |
| Condition Insight (`insightsgenerator`) is a feature-channel **preview**: non-production on customer-managed, usable on SaaS | **Verified** | same |
| English-only inference and training | Verified | same |
| One tenant ID per environment; no mixing of SaaS and on-prem; AppPoints only on the same deployment model; the three `mxe.int.aibroker*` properties; MariaDB removal | Verified | same |
| "AI Service AppPoint usage cannot be tracked in the licensing dashboards" | Verified (IBM). The third-party "Actions > Check AppPoints" **conflicts** with it. | IBM Docs vs TheMaximoGuys |
| 1 billion content tokens/month = 10 AppPoints; highest month counts; AI Service install = 10 AppPoints | **Verified** | IBM MAS 9.1 licensing PDF |
| AI Service 9.2.0 (25 Jun 2026), 9.2.4 (29 Oct 2026), 9.2.6 (7 Dec 2026) | **Verified** | IBM Support nodes (920 page, 7293006, 7296474) |
| 9.2.3 as the security fix level | **Now verified on IBM.** Bulletin node 7290833 (5 Oct 2026): CVE-2026-90920, code injection, CVSS 9.8, plus bundled Tomcat/Netty/glibc CVEs. Fixed in 9.1.19 / 9.2.3+. No workaround. | IBM Security Bulletin |
| OpenShift 4.16+; 3 primary nodes (8 vCPU / 32 GB) + 6 secondary nodes (4 vCPU / 32 GB) | **Verified** (the research had flagged it as unconfirmed) | IBM Docs, Deploying Maximo AI Service |
| MCP revision 2026-07-28: stateless, no sessions or initialise, `server/discover`, Dynamic Client Registration deprecated, credentials keyed by issuer | **Verified, and a final release** (not an RC) | modelcontextprotocol.io changelog and blog |
| Assistant write actions (change WO status, create follow-up WO, create SR) through the MCP server | **Verified, but in IBM's Think article (12 Aug 2026), not in the 25 Jun announcement.** Ep01 and Ep02 had credited the announcement. Fixed. | IBM Think perspective |
| Condition Insight announced 5 Dec 2025; 9.2 announcement 25 Jun 2026 adds inspections and reliability strategies; no outcome figures | Verified | IBM announcements |
| OWASP Top 10 for Agentic Applications (Dec 2025) | Verified (9 Dec 2025) | genai.owasp.org |
| RS lab: 119 failure modes, 10 mitigation activities, RPN bands, 4 security groups, 0 AppPoints | Verified against the lab blog | IBM Community (Chihaoui, Nov 2026) |
| "IBM Docs place JP/PM generation from mitigation activities in Manage 9.3" | **Unverifiable by me.** The IBM pages I could reach don't state it, and one failed to load. It is now attributed to the lab write-up as "not independently confirmed" in both the article and the narration. | — |
| gpt-oss on SaaS Jan 2026; Granite deprecated 25 Nov 2025; mobile online only; inventory/PR/PO off by default | Third-party only; already labelled as third party | TheMaximoGuys |

## 2. Fixes applied

| Episode | Fix |
|---|---|
| Ep01 | Write actions now credited to the IBM Think article. The "Check AppPoints" fact is restated as a documented conflict with IBM Docs in the article and narration (with new step cues so no still exceeds 12 s). The security-bulletin line now cites IBM directly. IBM Think and Bulletin 7290833 added to sources. |
| Ep02 | The "From IBM (announcement)" line is corrected to announcement + Think article. Think source and the MCP final-release blog added. |
| Ep03 | 25 reused sentences rewritten (v1 reuse **20% → 2%**). Runtime **11:58 → 12:37**. S41 is now an animated v1-style slide, which removes the photo→photo back-to-back. S30 is re-stepped, so the longest still went from 14.4 s to 12 s or less. |
| Ep04 | The bulletin is now IBM-verified in narration, article table and ribbon payload. The model-table header is softened. 40M → 42M is made consistent with the article. Runtime **11:52 → 12:06**. A `appoints` typo in the decision record is fixed. |
| Ep06 | The 9.3 claim is attributed and flagged. S14c becomes a building diagram (diagram builds **3 → 4**, and the photo→photo is gone). A text-on-cue-line parse bug is fixed. Runtime **11:51 → 12:08**. |
| Ep07 | 22 reused sentences rewritten (v1 reuse **21% → 3%**). Runtime **11:44 → 12:20**. S20c becomes a floor-plan diagram and S32e an animated v1-style slide, which removes two photo→photo pairs and one drawn run of 3. Step cues added in S30, S34 and S36. The waterfall payload now sums correctly (3,120 − 870 − 470 = 1,780; the old payload summed to 1,310). |
| All changed | `narration.md` regenerated from `scenecues.md` with `_tools/check.py --export`. Ep02 and Ep05 are unchanged (an Ep02 re-export is byte-identical). |

## 3. Measurements after fixes

| Ep | Spoken words | Spoken runtime at 150 wpm | +20 s end card | v1 sentences kept* | Photo / slide / drawn | Family runs > 2 | Back-to-back same kind | Diagram builds | Longest still |
|---|---|---|---|---|---|---|---|---|---|
| 01 | 1,826 | 12:10 | 12:30 | 10% | 14 / 11 / 28 | 0 | 0 | 6 | ≤12 s |
| 02 | 1,905 | 12:42 | 13:02 | 7% | 13 / 11 / 25 | 0 | 0 | 5 | 12 s |
| 03 | 1,893 | 12:37 | 12:57 | **2%** | 13 / 10 / 26 | 0 | 0 | 5 | ≤12 s |
| 04 | 1,815 | 12:06 | 12:26 | 3% | 13 / 10 / 22 | 0 | 0 | 4 | 12 s |
| 05 | 1,844 | 12:17 | 12:37 | 8% | 12 / 7 / 25 | 0 | 0 | 4 | 12 s |
| 06 | 1,820 | 12:08 | 12:28 | 10% | 11 / 8 / 22 | 0 | 0 | 4 | 12 s |
| 07 | 1,851 | 12:20 | 12:40 | **3%** | 11 / 8 / 23 | 0 | 0 | 6 | ≤12 s |

*How "kept" is measured: a spoken sentence counts as kept when ≥50% of its 6-word shingles appear in the repo script in `_src/` (v3.x). The only kept lines left are the AI-disclosure line, the series name and the hook. Articles against the repo script: 1–8%. Cross-episode text overlap: 1–2% for every pair.

**Still open (not fixable without new audio or a wider rewrite):**
- The mean time between visual changes is 6.5–7 s in every episode, against a "≤6 s typical" target.
- Ep04 and Ep06 sit close to the 12:00 floor. A slow TTS voice is fine; a fast one could dip under.
- The real `tools/gate_v3.py` was **not run**, because it needs narration audio.
- The v1 comparison is against the repo script, not the v1 Drive articles.

## 4. Scores (1–5) with evidence

| Ep | Accuracy | Depth | Hook / interest | Improvement vs v1 | Confidentiality | House style | Evidence |
|---|---|---|---|---|---|---|---|
| 01 Agentic assistant | 4 → **5** | 5 | 5 | 4 | 5 | 5 | The "63 approvals" hook lands in 5 s. Security SQL and the workflow-bypass insight are new. The source misattribution and the AppPoints conflict are fixed. |
| 02 MCP server | 4 → **5** | 5 | 4 | 4 | 5 | 5 | The 2026-07-28 protocol changes are accurate and current. Seven-zone map; "hints are not controls". The announcement misattribution is fixed. |
| 03 Governed pilot | 5 | 4 | 4 | 3 → **4** | 5 | 5 | Strong rehearsal failures (planted line, "open" drift, the 4-second approver). It was 20% reused and under the runtime floor; both fixed. |
| 04 AI Service | 4 → **5** | 5 | 4 | 5 | 5 | 5 | Every number is now IBM-sourced. The 9-node / 48 vCPU / 288 GB sum is correct, and so is 0.42 B → 4.2 AppPoints. |
| 05 Pump data | 5 | 5 | 5 | 4 | 5 | 5 | The best episode. METERREADING vs MEASUREMENT, and the DB2 timestamp-duration trap explained correctly. No changes needed. |
| 06 Reliability Strategies | 4 | 4 | 4 | 4 | 5 | 5 | The lab numbers check out. The 9.3 claim is second-hand and now labelled so. The duty/standby arithmetic is clear. |
| 07 PM rationalisation | 4 → **5** | 4 | 4 | 3 → **4** | 5 | 5 | The waterfall payload is fixed. It was 21% reused and under the runtime floor; both fixed. The compliance line is handled responsibly. |

Confidentiality: no clients, colleagues or dates against clients. All scenarios are labelled synthetic or composite (water utility, transport operator, healthcare estate).

House style:
- DB2 / ORACLE / SQL SERVER are in caps.
- "Go-Live", "Maximo 7.6.1.x" and "Maximo Application Suite" are written correctly.
- No episode numbers; "Sky Tecks" is spoken.
- "Flavio" appears only in the byline.
- The lint flags Ep04's "Granite" mention, but it is correct in context: it names the previous model.

## 5. Merge recommendation

**Keep all seven episodes, and do not merge Ep02 and Ep03.** The peer review proposed the merge when Ep03 was "a scenario of the same thing". After the rewrite:
- Ep02 is the design: protocol, identity, zones, hints.
- Ep03 is the run: red lines, a sign-off matrix (who signs what), gates, 30 tests, kill switch, evidence pack.
- Text overlap between them is 2%.
- Each one meets the runtime and visual minimums on its own.
- They suit different viewers on different days: architects for Ep02, project and safety leads for Ep03.

Merging them would cut about half of each and produce one rushed 14-minute episode. Publish them back to back with the existing "Last time / Next" bridges.

If Flavio still wants a shorter series, Ep02+Ep03 is the only merge worth doing. Ep04/05 and Ep06/07 now serve different audiences: platform and budget against hands-on data, and one asset against a whole estate.

## 6. Needs Flavio's decision

1. **Presenter.** All seven episodes use Ada. The brief maps architecture and migration to Mark, and data and reporting to Mei. Ep02/Ep03 could be Mark and Ep05 Mei. I changed nothing: this needs his explicit choice.
2. **"SQL Server Reporting Services" caps rule.** Not used in this series, so nothing to decide here.
3. **Third-party-only facts.** Six facts rest only on a third party, all labelled: mobile online-only, default objects, the gpt-oss SaaS date, the Granite deprecation date, Check AppPoints, and the Manage 9.3 statement. Recheck them on the publish date.
4. **Run `gate_v3.py` after narration is recorded.** Check the TTS lexicon for "gpt-oss one-twenty-b", DB2, ORACLE and SQL SERVER.
