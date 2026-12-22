# Independent review: Mark's topic guides (a2_nt01, 02, 05, 06, 09, 15, 16, 17, 18)

Reviewer: separate sub-agent with fresh eyes, 22 Dec 2026. I did not write these files. Standards: BRIEF.md including the 01:40 addendum, peer review ai92_nt_bsad.md (and evom_int.md for NT09), research dossiers.
Originals are backed up in `_backup_pre_review/<key>/` (article.md, narration.md, scenecues.md). Edit scripts are in `_tools/review_edits/`. Every narration.md was regenerated from scenecues.md with `_tools/check.py --write-narration`.

**Important context:** Mark's own review.md files say that **no independent reviewer was launched** (no agent tool was available), so both of his cycles were self-reviews. This file is the first truly independent review.

## Verdict

This is a real rewrite, not polishing. v1 kept: 2–11% of article paragraphs and 0–2% of narration lines. The hooks open on a concrete failure, and no title is read out. Every video has its own hero, synthetic numbers that add up, and SQL or procedures you could actually use. The main weaknesses I found:
- runtimes sitting on the 12:00 floor;
- two internal inconsistencies (NT09, NT17);
- one wrong Excel example (NT18);
- one sentence spoken twice (NT16);
- photo sources set to Unsplash, although Flavio chose Pexels + Pixabay;
- three articles under 2,500 words (NT16, NT17, NT18) and one just under (NT15).

All of these are fixed.

## Facts verified live (22 Dec 2026)

| Claim | Result | Source |
|---|---|---|
| Maximo 7.6.1.x end of support: announced 12 Apr 2022, base support ended 30 Sep 2025. Extended support needs 7.6.1.3 or later, current S&S and an upgrade roadmap | Correct (NT01) | ibm.com/support/pages/node/6570953 |
| MxLoader: 8.5 (Jan 2026, binary and text files) and 8.6 (Oct 2026, saved queries); "more than a decade" (first release May 2014) | Correct (NT18) | bportaluri.com home page post list |
| MxLoader API-key setup: service REST, authentication API, key as the password; the shortcut that requests a key on Test Connection | Correct (NT18) | bportaluri.com/2021/10/api-key-authentication-mxloader.html |
| MAS 9: `mxe.int.enableosauth`=1 by default; BMXAA9301E on custom or copied object structures; MXAPI structures work | Correct (NT18) | IBM Community "MxLoader with MAS 9" (Mar 2025) |
| Office blocks internet macros (mark of the web); fix is Properties → Unblock (Windows only) | Correct; added to NT18 | learn.microsoft.com, internet-macros-blocked |
| MRI acquired FSI in Aug 2021 | Correct (NT09) | mrisoftware.com press release |
| SFG20 State of FM 2026: 15% fully accurate, nearly 1 in 10 with no register, 50% use spreadsheets, nearly 200 respondents, Electrical Times 21 Apr 2026 | Correct (NT15, NT17) | electricaltimes.co.uk |
| Manage Java timeline (Java 11 in Java 8 mode, then 17, then 25 only from Apr 2026) | Correct per the dossier (IBM page, modified 29 Apr 2026). NT05's narration said "Java 8 compatibility mode" | Fixed wording |

Credit to Bruno Portaluri is present in the NT18 title, roadmap, close and sources, and in NT16 and NT17 where MxLoader appears.

## Fixes made

| Episode | Fix |
|---|---|
| All | `src="Pexels or Unsplash"` (34 cues) changed to **"Pexels or Pixabay"**, per Flavio's choice. The header note has been updated to match |
| NT02 | +66 words of substance: list every system that connects to the **database**, taken from a month of the database's login records (not from memory) |
| NT05 | Java timeline wording corrected. +60 words: three guard-rail questions for every script review |
| NT06 | +70 words: measure the update loop with three numbers, reported quarterly. MRI non-affiliation line added to the teaser, which names MRI Evolution |
| NT09 | **Inconsistency:** 1,200 active assignments at cutover vs 1,240 in the reconciliation, now 1,240 throughout. Metric label "templates nobody opens" changed to "emails nobody reads" (to match the narration). "Who approved what in twenty twenty-five" changed to "years later" (it added a date). A photo keyword of a museum gallery hall changed to an audit clipboard (a recognisable gallery interior is an identification risk). +70 words on rebuilding notification recipients from evidence |
| NT15 | +70 words: how to write a finding (check, number, date, meaning), on a new slide scene S26b. Article: claims-board table added |
| NT16 | **Same sentence spoken twice**: "Counts and structures, not names" was in the narration and again in the kinetic scene. The narration now ends "keep personal data out." +75 words: open work on decommissioned assets, and the newest row in custom tables (new slide scene S34c). Article: 3 new SQL checks and a worked findings-line table |
| NT17 | **Count errors:** the cue "Three control templates" now says **Five** (five are listed). The recap said "three control templates", now "five … and one chiller that touched eleven of them". The hook "follow it through all eleven" is now "the eleven templates it touches" (the kit has 17 items). +75 words on statutory evidence states, on a new photo scene S31b. Article: Power Query capture-to-load in 7 steps, naming and change control, evidence states with a formula, lessons from the example |
| NT18 | **Wrong example:** the Excel trap row "1E10 → 10000000000" was backwards. It is now "123456789012 → 1.23457E+11, digits beyond 15 lost". "IBM Support" relabelled as IBM announcement. +80 words of narration: unblocking a macro file from the internet, and suite-level object structure permissions. Article: workstation prerequisites, a troubleshooting table, a rollback plan, and 2 new sources |

New and lengthened scenes were re-beated to about 4.4 s per visual event (S26/S26b NT15, S34b/S34c NT16, S31/S31b NT17).

## Gate after fixes (check.py: engine parser, visual minimums, families, lint)

| Episode | Runtime @150 wpm (before → after) | Article words (before → after) | Families photo/slide, longest run | Result |
|---|---|---|---|---|
| NT01 | 12:41 → 12:41 | 3,173 | 8 / 13, 2 | PASS |
| NT02 | 12:08 → 12:34 | 2,581 | 8 / 11, 2 | PASS |
| NT05 | 12:21 → 12:46 | 2,551 | 11 / 9, 2 | PASS |
| NT06 | 12:07 → 12:39 | 2,508 | 8 / 10, 2 | PASS |
| NT09 | 12:12 → 12:42 | 2,519 | 8 / 9, 2 | PASS |
| NT15 | 12:08 → 12:34 | 2,497 → 2,624 | 8 / 12, 2 | PASS |
| NT16 | 12:08 → 12:35 | 2,285 → 2,597 | 8 / 11, 2 | PASS |
| NT17 | 12:06 → 12:36 | 2,142 → 2,622 | 10 / 10, 2 | PASS |
| NT18 | 12:04 → 12:35 | 2,134 → 2,697 | 10 / 11, 2 | PASS |

Lint hits that remain are all "Maximo 7.6" used for the 7.6.x family, which the rule allows. Runtime margin: everything now stays at or above 12:00 up to about 155 wpm. If the chosen voice runs at about 160 wpm, the shortest episodes (12:34) would land near 11:50, so check after the first TTS render.

## Scene cues: visual standard and family alternation

- All 9 cue files pass the minimum counts.
- Photo and slide minimums are met. No more than 2 scenes in a row come from one family, and no layout kind repeats back to back.
- Every photo scene has a stock query and a drawn fallback, and every slide scene has the animated v1-style spec.
- Each episode has its own hero and opening: the gate board (NT01), the empty-string split (NT02), the stopwatch split (NT05), the iceberg/canary (NT06), the intent card (NT09), the claims board/radar (NT15), the blueprint/five tables (NT16), the board-game chiller (NT17) and the Wednesday 16:40 clock (NT18).
- **Not run:** `tools/gate_v3.py`. It needs `v3/shots.json`, which only the engine writes at render. Run it at first render.
- Weakness: several photo prompts are generic office or server shots. NT18 and NT16 would gain most from real screen recordings (Excel plus Manage, a SQL console), as the peer review asked.

## NT09 museum scenario

- **Plausible:** a multi-site museum and gallery group runs a CAFM/EAM estate, purchase-requisition thresholds of £5k and £25k, a 23-node workflow with value bands merged but never removed, and roles that resolve to people on leave. The volumes (1,240 in-flight assignments, about 4,800 emails a week) are high for a single museum but credible for a group, and nothing is presented as fact.
- **Not identifying:** no location, size, year or named system date. After my fixes the timeline phrase and the gallery photo are both gone. Sector plus Maximo → MRI Evolution stays generic.
- Residual advice: keep it "invented" and never give it a city or a visitor number.

## Scores (1–5): accuracy / depth / hook and interest / improvement vs v1 / confidentiality / house style

| Episode | Peer (21 Dec, v1) | Mark self-score | Independent, after fixes | Evidence |
|---|---|---|---|---|
| NT01 Two moves (ORACLE→DB2→9.2) | 4/4/1/1/5/5 | 5/5/4/5/5/5 | **5/5/4/5/5/5** | EOS facts verified. 46-week sum adds up. Honest "doesn't fit before 30 Apr 2027". Hook strong but numeric-heavy in the first 5 s |
| NT02 SQL SERVER→ORACLE | 4/5/3/1/5/4 | — | **5/5/5/5/5/5** | Empty-string/NULL and concatenation semantics correct. 42-week sum adds up. Best hook of the set |
| NT05 Java vs scripts | 4/5/3/1/5/5 | — | **5/5/4/5/5/5** | Java wording fixed. The 7-question rubric worked through a real example. The 40/22/11/3/4 class split adds up |
| NT06 Customisations through upgrades | 4/4/4/1/5/5 | — | **5/5/5/5/5/5** | Silent-failure hook. 61+27+48+94=230. Negative tests and canaries are a genuine practitioner insight |
| NT09 Workflows by intent | 4/5/4/1/4/5 | — | **5/5/4/5/5/5** (was 4/5/4/5/4/5 before fixes) | In-flight inconsistency and date fixed. Intent card is excellent. MRI claims hedged to the public G-Cloud listing |
| NT15 First meeting to feasibility | 4/3/3/1/5/5 | — | **5/4/4/5/5/5** | Concrete scoring and claims board. Still the weakest "story"; overlaps NT24 |
| NT16 Maximo metadata | 4/5/3/1/5/4 | — | **5/5/4/5/5/5** | Real SQL (catalogue row estimates, MAXOBJECTCFG pending changes). Duplicate sentence fixed |
| NT17 Mobilisation toolkit | 4/4/3/1/5/5 | — | **5/4/4/5/5/5** (accuracy was 4 before the count fixes) | Board-game hero works. Totals-hide-movement twist (4,800 = 4,800) is a strong teaching moment |
| NT18 MxLoader | 5/5/4/1/5/5 | — | **5/5/5/5/5/5** | Every MxLoader/MAS 9 claim verified. Bruno Portaluri credited throughout. Troubleshooting and rollback now in the article |

**Average, independent: 4.9.** Peer v1 average: 3.6.

## Merge recommendations (for Flavio)

These are unchanged from the peer review and still valid. The rewrites reduce the duplication but don't remove it:
- **NT15 + NT17 → NT24** (first 90 days). If they are kept separate, publish NT17 as a downloadable template pack with a short promo, as the peer review recommended.
- NT01 and NT02 share the two-step skeleton (gates, month-end proof, Java 25, encryption keys). They now differ in hook and traps; keep both, cross-linked.
- NT05 and NT06 both explain the Java 25 timeline. Consider cutting it to one line in NT06 and pointing to NT05.

## Still open / needs Flavio

- Challenger voice: placeholder only; no voice chosen. **Your confirmation is needed** before any narration run.
- `gate_v3.py` at first render. Re-check runtimes after the first TTS pass (risk if the voice runs at about 160 wpm or faster).
- The "SQL SERVER Reporting Services" caps decision is not used in these nine episodes.
- The peer review asked for one real screen per minute (Manage, a SQL console, Excel). The cues still rely on drawn and stock imagery; NT16 and NT18 are the best candidates for screen recordings from the Azure demo databases.
