# Independent review: Moving to Maximo Application Suite 9.2 (rewrite, 22 Dec 2026)

Reviewer: separate agent, fresh eyes, not the author. Scope: all 11 folders (article.md, narration.md, scenecues.md), checked against BRIEF.md and its addendum, peer/mas92.md, research/mas92_int.md, the version-1 guides on Drive, and live vendor pages.
Originals are backed up in `_backup_pre_review/<episode>/`. All fixes below are already in the files. narration.md was regenerated from scenecues.md with `_tools/check.py --write`.

## Verdict
This is a real rewrite, not a polish. Version-1 reuse was measured against the actual Drive guides and is close to zero. Hooks, structure and visual variety are strong. The author's own reviews were **not independent**: review.md says so itself, because no sub-agent tool was available. The self-scores were also too generous on accuracy. An expert would have caught three DB2 dialect errors, and the 7.6.1 support story did not match IBM's own wording. All of these are fixed now. Four claims still rest on partner or community sources. They are listed at the end for Flavio.

## Facts verified against vendor sources (22 Dec 2026)
| Claim | What the source says | Status in the series |
|---|---|---|
| Maximo Application Suite 9.2 date | IBM's announcement page is dated **25 June 2026**. The page gives no separate GA date. | The series says "announced / arrived June 2026". OK |
| Java 25 for Manage | IBM support page: Java 25 only from the **April 2026** feature release, with no compatibility mode. Java 17 from Mar 2025 to Mar 2026. Java 8 compatibility mode (Java 11) before that. Actions: recompile, upgrade JARs (ant.jar), upgrade add-ons, test. | Correct in Ep00/03/10 |
| Maximo 7.6.1.x support | IBM (support pages 6570953 and 6573081): base support ended **30 Sept 2025**. Customers could buy **one year** of Extended Support (conditions: current S&S, 7.6.1.3 or later, an upgrade roadmap) and up to **five years** of Sustained Support. The lifecycle entry gives **30 Sept 2030** as the last date of any support. The research dossier's "3-year extension" and "April 2027 dual support" are **not** IBM's statements and do not appear in the series. | **Fixed.** Ep00 now says the one-year extension ended in September 2026. The article table now has IBM's wording and dates, and its sources are IBM pages, not a community post. |
| 8.10 / 8.11 | IBM: end of support **30 Apr 2026**; Extended/Sustained support to 30 Apr 2030 | Correct (Ep03) |
| User sync, MASUSERSYNC and the three user-API families removed in 9.2 | Not confirmable on public IBM pages: the 9.2 readme needs a login and the IBM Docs "what's new 9.2" fetch failed. The only source is an IBM Community blog (Dec 2026). | Kept, labelled as community-sourced in the Ep03 review. **Flavio to confirm in IBM Docs.** |
| DB2 11 to 12 licence gate / 30-day trial | No IBM source found. Partner blog only. | The narration already says "partners report … verify with IBM". **Flavio to confirm.** |
| Azure | Microsoft Learn, MAS on Azure: Dsv6/Das current generation; at least 2 workers per AZ; Core needs 13 vCPU; Event Hubs not supported as the Kafka endpoint; SQL Managed Instance supported; Azure SQL Database and Cosmos DB not supported; DB2 Warehouse on CP4D 5; Strimzi data likely lost in DR | All correct (Ep05/07/08) |
| AWS r6i classes | No r6i class is named anywhere in the series. RDS for DB2 lists r7i/m7i alongside r6i/m6i. Standard Edition is capped at r7i.8xlarge / r6i.4xlarge. | **Added**: an edition-cap warning (Ep06) and "start from the current generation" (Ep09) |
| RDS gp3 thresholds | AWS storage table: DB2 400 GiB (3,000 IOPS to 12,000 IOPS, 125 to 500 MiB/s); ORACLE 200 GiB; SQL SERVER none | Ep09 is exactly right |
| RDS for DB2 Multi-AZ | AWS FAQ: failover "as little as 60 seconds", per-core Marketplace licences | **Fixed** "about a minute" in Ep06 (narration and article) and Ep09 (article) |
| DMS into DB2 | AWS: target DB2 LUW only when the source is DB2 LUW or DB2 for z/OS | Correct (Ep06) |

## Expert-level errors found and fixed
1. **The plus-sign outer join "needs compatibility" (Ep01, Ep02, Ep10).** IBM's DB2 11.5 `DB2_COMPATIBILITY_VECTOR` page marks the outer-join bit as obsolete: the `(+)` operator is **always enabled**. NVL, DECODE, INSTR and TO_CHAR are built-in DB2 LUW functions (they appear in the built-in function list since 9.7). The scripts said these "fail" on DB2. The real trap is that they *run*, with DB2 semantics. Reworded throughout: Ep01 trap three and the function paragraph, the Ep01 article note, the Ep02 compatibility paragraph and bit-panel cue, and Ep10 "ORACLE-only" changed to "ORACLE-dialect".
2. **Ep02 story was technically wrong.** "The public saved query still used NVL" would not fail on DB2. It now uses `CONNECT BY` on the location hierarchy, which does fail on a standard Maximo DB2 database (narration, cue, article).
3. **Ep00 credential claim.** "An architect with sixteen years inside Maximo" overstates it: the 16 years cover EAM/CAFM, Maximo **and** MRI Evolution together. Now "an asset management architect with sixteen years in the field" (narration and lower third).
4. **Ep00 duplicate line.** "You can. Both orders are legitimate." was spoken twice. Fixed.
5. **Ep03 MAXAUTH.** The flat "not accepted" was softened in both narration and article to API keys as IBM's supported route, with "test what your release accepts". "Since Manage 9.1 … S3 or Azure Blob" is corrected: S3 attachments predate 9.1 (IBM lists 8.11/9.0); Azure Blob arrived in 9.1.
6. **Repeated photos.** 8 filler photo scenes in 6 episodes reused the same stock query and caption within one video. In Ep09 the same disk-platter shot appeared 4 lines apart. Each now has its own caption, query and fallback (`_tools/dedupe_photos.py`).

## Confidentiality
- **Water-utility examples removed.** The sector matches one of the owner's current Maximo Application Suite engagements (from memory), and v1's "Harbourline Water" was already on the banned list. Ep01 is now a port operator, Ep02 a regional bus company, and Ep07 a regional bus operator (narration, B-roll query, article worked example; "plant" interfaces changed to "depot"). Rail, hospital, transport, fleet, manufacturer and property examples carry no identifying combination.
- No client, colleague or contract names. "Flavio" appears only in article bylines. No episode numbers in public text.

## Runtime, order and visuals (after fixes)
| Folder (viewing order) | Runtime incl. 20 s card | Words | Photo / slide scenes | check.py |
|---|---|---|---|---|
| ep00 trailer | 4:02 (was 4:00) | 556 | 12 / 6 | PASS |
| ep10 Discovery | 12:55 | 1,888 | 13 / 11 | PASS |
| ep01 ORACLE→DB2 | 12:48 (was 12:28) | 1,869 | 11 / 13 | PASS |
| ep02 Reports (Mei) | 12:44 (was 12:26) | 1,859 | 12 / 12 | PASS |
| ep03 What 9.2 changes | 12:40 | 1,851 | 13 / 10 | PASS |
| ep04 OpenShift | 12:32 | 1,831 | 10 / 10 | PASS |
| ep07 Where it runs | 12:34 (was 12:26) | 1,835 | 14 / 7 | PASS |
| ep05 DB on Azure | 12:36 (was 12:28) | 1,841 | 12 / 8 | PASS |
| ep06 DB on AWS | 12:36 (was 12:21) | 1,839 | 9 / 9 | PASS (re-spaced 2 scenes) |
| ep08 Sizing | 12:33 (was 12:22) | 1,832 | 10 / 7 | PASS |
| ep09 Sizing on AWS | 12:38 (was 12:24) | 1,846 | 10 / 10 | PASS (re-spaced 2 scenes) |

All episodes are now at or above 12:30. Every addition is content, not padding: the LIKE/case trap, standby licensing, regional failover testing, zone and quota availability of the VM size, edition caps, and current-generation classes. Teasers chain correctly in the README order and the last episode hands over to the Integration series. Family alternation passes: never more than 2 scenes in a row from one family, and every long video has at least 8 photo and at least 6 slide scenes. **Not run:** `tools/gate_v3.py` needs rendered audio timings, so run it after narration.

## Version-1 overlap (measured against the real v1 guides on Drive)
Baselines: Guide01 v1.4, 02 v1.5, 03 v1.4, 04 v1.4, 05–07 v1.3, 08 v1.5, 09 v1.3, and Guide10 v2.1 for Discovery. Method: a v1 paragraph of 12 words or more counts as "kept" if at least 50% of its 8-word sequences reappear in the new article, narration or cues. Script: `/home/claude/review_scripts/overlap.py`.

| Ep | 01 | 02 | 03 | 04 | 05 | 06 | 07 | 08 | 09 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| v1 paragraphs kept | 0% | 0% | 0% | 0.4% | 0% | 0.6% | 0.8% | 0.4% | 0% | 0% |
| new-article 8-grams found in v1 | 0.0% | 0.7% | 0.7% | 0.7% | 0.6% | 1.2% | 0.8% | 0.6% | 0.4% | 0.1% |

Target < 30%: met by a wide margin. The rewrite is genuinely new.

## Scores (1–5, after fixes; accuracy before the fixes shown in brackets)
| Folder | Accuracy | Depth | Hook / interest | Improvement vs v1 | Confidentiality | House style | Evidence |
|---|---|---|---|---|---|---|---|
| ep00 | 5 (4) | 3 | 5 | 5 | 5 | 4 | 30 Sept 2025 cold open; support story now IBM-exact; trailer depth is limited by format |
| ep10 | 5 (4) | 5 | 5 | 5 | 5 | 5 | 41,000-line hook, six-query pack, three stories; dialect framing fixed |
| ep01 | 5 (3) | 5 | 5 | 5 | 5 (4) | 5 | packed-duration arithmetic correct (1 min = 100, 1 day = 1,000,000); `(+)`/NVL errors fixed |
| ep02 | 5 (3) | 5 | 5 | 5 | 5 (4) | 4 | three "lies"; the NVL story was wrong and is fixed; Cognos four layers |
| ep03 | 4 | 5 | 4 | 5 | 5 | 4 | Java 25 exact; identity removals and the DB2 12 gate still community/partner-sourced |
| ep04 | 4 | 4 | 5 | 5 | 5 | 5 | 2 a.m. reverted-fix hook; the 300% overcommit and "pod templates since 9.0" figures are not re-verified |
| ep07 | 5 | 4 | 5 | 5 | 5 (4) | 5 | responsibility line; arithmetic and sensitivity shown |
| ep05 | 5 | 5 | 5 | 5 | 5 | 5 | Microsoft list quoted precisely; zone-failure timeline |
| ep06 | 5 (4) | 5 | 5 | 5 | 5 | 5 | DMS trap verified; failover wording and edition cap fixed |
| ep08 | 4 | 5 | 4 | 5 | 5 | 5 | waterfall arithmetic re-checked: 8+4+1+6 = 19 pods; 73 cores; 6 nodes, 9 with zone loss. The IBM per-pod figures (50–75 users, request 1c/2 GB, limit 6c/10 GB, DB2W 6c/18 GB) are not re-verified |
| ep09 | 5 | 5 | 5 | 5 | 5 | 5 | gp3 table matches AWS exactly; quota arithmetic correct |
| **Average** | **4.8** | **4.6** | **4.8** | **5.0** | **5.0** | **4.8** | |

## Still needs Flavio (before publishing)
1. Confirm the 9.2 identity removals (Core→Manage user sync, MASUSERSYNC, user/workspace/role API families) in IBM Docs or the login-gated 9.2 readme. Ep03 and Ep10 rely on them.
2. Confirm the DB2 11→12 licence-flag / 30-day trial claim with IBM, or cut that sentence from Ep03.
3. Spot-check the IBM sizing figures in Ep04 and Ep08 against IBM's current capacity-planning page.
4. Decide on the peer-review merges (Ep03+Ep04, Ep05+Ep06, Ep08+Ep09). The folders are kept separate and the overlap was removed by differentiating them. I agree with keeping them separate: each one now stands on its own.
5. Run `gate_v3.py` after narration audio exists.
