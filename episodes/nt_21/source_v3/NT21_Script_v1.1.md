---
clearance: public
title: Migrating BIRT Reports to Power BI and SQL Server Reporting Services long-video script v1.1
version: v1.1
supersedes: NT21_Migrating_BIRT_to_Power_BI_and_SSRS_Script_v1.0.md | 1YWwl83FHhtcwmXvCDZWSGnWwD3FvLv4u
presenter: Mei (Area 3, data, analytics and reporting)
author: Flavio Negri
date: 2026-12-21
review: "Peer review P4 (facts vs IBM and Microsoft documentation accessed 21 December 2026; house style; video quality). Presenter is Mei. All scenarios synthetic."
---

# Migrating BIRT Reports to Power BI and SQL Server Reporting Services

**Series:** SCAITECHS Academy, Reporting and Analytics track (no topic numbers in public text)
**Source:** Article v1.0, "Migrating BIRT Reports to Power BI and SSRS" (sections 2 to 14)
**Target length:** about 10 to 11 min (scene plan v3.1 estimate at 145 words a minute; the factory's word timestamps decide; hard cap 15 min). Chapter starts below are the original plan; the scene plan v3.1 est stamps replace them.
**Voice:** Mei, Gemini Aoede (Gemini Flash TTS, free tier), no background noise. Same voice over slides when no presenter is on screen.
**Theme:** IBM Maximo blue with Microsoft accent on target slides. Chapter bar at the bottom of every frame.
**Presenter:** Mei, the Academy's AI presenter for data, analytics and reporting (AI-generated, labelled as AI on screen). Challenger placeholders ([FRENCH CHALLENGER] / [SPANISH CHALLENGER]) ask the questions marked CHALLENGER.
**Presenter slots** are marked [MEI ON SCREEN]. They are rendered with free placeholders until the HeyGen clips are approved (gate G2).

## Pronunciation and text rules for this script

| Write / show | Say | Note |
|---|---|---|
| SCAITECHS | "Sky Tecks" (final S) | Never the first words of the narration. |
| BIRT | "burt" | Capitals on screen. |
| SQL Server Reporting Services | "sequel server reporting services" | Full name on screen; "S S R S" in narration only after first full mention. |
| Power BI Report Server | "Power B I Report Server" | |
| RDL | "R D L" | |
| PBIX | "P B I X" | |
| DB2 | "D B two" | Capitals on screen. |
| IIF | "I I F" | |
| COALESCE | "co-a-LESS" | |
| params["where"] | "the where parameter" | |
| REPORTUSAGELOG | "report usage log" | |
| Maximo Application Suite | "Maximo Application Suite" | Never "MAS" in titles or narration. |

## Chapter plan

| # | Chapter (chapter bar label) | Start | Length |
|---|---|---|---|
| 0 | Title and series banner | 0:00 | 0:12 |
| 1 | Why move, and what not to move | 0:12 | 1:10 |
| 2 | Four Microsoft targets | 1:22 | 1:45 |
| 3 | What you lose: the where clause and security | 3:07 | 1:45 |
| 4 | Inventory and classify | 4:52 | 1:35 |
| 5 | Translating data sets and expressions | 6:27 | 2:05 |
| 6 | Reconcile, deploy, switch off | 8:32 | 1:45 |
| 7 | Three synthetic scenarios | 10:17 | 1:25 |
| 8 | Migration checklist | 11:42 | 0:55 |
| 9 | Close and end card | 12:37 | 0:43 |
| | **Total** | | **13:20** |

---

## 0. Title and series banner (0:00 to 0:12)

**ON SCREEN:** House-style title slide. Series banner: "Reporting and Analytics" (no topic number). Title: "Migrating BIRT Reports to Power BI and SQL Server Reporting Services". Board in the London room shows the SCAITECHS logo and the topic title.

**NARRATION:** Reporting and analytics. Migrating Burt reports to Power B I and sequel server reporting services.

---

## 1. Why move, and what not to move (0:12 to 1:22)

**[MEI ON SCREEN]** Mei standing close to her desk, tablet in hand; camera zooms from full body to close-up; AI presenter label in the corner.

**MEI:** I'm Mei, the Academy's AI presenter for data, analytics and reporting. Burt reports inside Maximo work. So why move them? Usually for five reasons: a Microsoft corporate standard, new or changing source systems, scarce Burt skills, load on the live database, and the cost of retesting everything at every upgrade.

**ON SCREEN:** Five reason icons; then one icon stays highlighted: "Operational documents".

**NARRATION:** But there are good reasons not to move some reports. A work pack printed from the user's current list, with barcodes and signatures, is very hard to beat in Burt. A good migration moves what benefits, and leaves the rest alone.

**CHALLENGER:** Isn't there a converter? Burt file in, Microsoft report out?

**MEI:** Not one that converts Maximo report designs with fidelity, as far as we know. Plan a rebuild guided by the original. And that's good news, because a straight conversion would keep every old problem.

---

## 2. Four Microsoft targets (1:22 to 3:07)

**ON SCREEN:** Four target cards: "Power BI interactive report", "Paginated report in the Power BI service", "SQL Server Reporting Services", "Power BI Report Server".

**NARRATION:** There are four destinations. Microsoft Power B I interactive reports, for dashboards and trends. Paginated reports in the Power B I service, for pixel-precise documents. Sequel server reporting services on premises. And Power B I Report Server, which hosts both kinds on premises.

**ON SCREEN:** Timeline: "SSRS 2022: last version", "Support to 11 January 2033", "SQL Server 2025: Power BI Report Server is the on-premises reporting product". Source line: Microsoft Learn, Reporting Services consolidation FAQ.

**NARRATION:** Now the part you must plan around. Microsoft says S S R S twenty twenty-two is the last version, supported until the eleventh of January twenty thirty-three. From sequel server twenty twenty-five, Power B I Report Server becomes the default on-premises reporting product, and existing R D L reports are stated to be fully compatible.

**NARRATION:** So the practical rule is simple. Write your reports as R D L, which runs on both servers and, with some limits, in the Power B I service. And if you need a new on-premises server, plan for Power B I Report Server rather than a new S S R S estate.

**CHALLENGER:** What limits in the Power B I service?

**ON SCREEN:** List card: "Not yet supported in the service: shared data sources (.rds), shared datasets (.rsd), linked reports, custom fonts, custom assemblies."

**NARRATION:** Microsoft lists shared data sources, shared datasets, linked reports, custom fonts and custom assemblies as not yet supported. Custom fonts matter more than you'd think, because many Burt reports print barcodes with a font. Check the current list when you plan.

**NARRATION:** Licensing matters too. Microsoft's guidance says you can create paginated reports without a paid licence, but publishing to shared workspaces needs Pro or Premium Per User, and free viewers need F sixty-four or P one capacity and above. Confirm it for your own agreement before you promise anyone a date.

---

## 3. What you lose: the where clause and security (3:07 to 4:52)

**ON SCREEN:** Maximo list with a query applied; arrow labelled "params[\"where\"]" into a BIRT report; the same arrow broken in front of an RDL report.

**NARRATION:** The biggest functional loss is the where parameter. In Maximo, a Burt list report inherits the user's current query. A Microsoft report knows nothing about that list.

**NARRATION:** So for each report, decide how the selection arrives. Parameters for the common filters: site, status, dates, crew. A list of identifiers passed in a web address, for "print what I'm looking at". Or keep the report in Burt.

**ON SCREEN:** Warning card, red border: "Service account = every site, for every user."

**NARRATION:** The second loss is quieter, and more dangerous. Burt data sets in standard patterns inherit site restrictions from the Maximo session. An R D L report usually connects with a service account. Unless you design otherwise, every user sees every site.

**ON SCREEN:** Code panel: dataset query joining a synthetic `security_user_site` table on `@UserLogin`, mapped to `=User!UserID`.

**NARRATION:** Fix it with row-level security in a Power B I semantic model, or with a user-to-site mapping table joined in every dataset, or, at the simplest, with separate folders per audience. Then test it as each role, not as an administrator.

**CHALLENGER:** And personal data? Work orders are full of names and phone numbers.

**NARRATION:** Then every subscription is a data distribution decision. Decide which columns a report really needs, and leave the rest in Maximo.

---

## 4. Inventory and classify (4:52 to 6:27)

**ON SCREEN:** SQL panel: report register query, then usage query on REPORTUSAGELOG with runs, distinct users and last run. Note: "Column names vary by release. Check first."

**NARRATION:** Never migrate a report nobody runs. Maximo keeps a register of reports and, where logging is on, a report usage log. Count runs, distinct users and the last run date over twelve months, and join to the register to find reports with no runs at all.

**ON SCREEN:** Synthetic inventory table: work pack 18,400 runs, compliance by site 640, asset register 48, an old labour report with zero.

**NARRATION:** In most estates we see, a small fraction of reports accounts for most of the runs. Add an owner, a purpose and an audience to each one by hand.

**ON SCREEN:** Classification table: operational document, formatted list, distribution pack, analytical, extract, unused, each with a target.

**NARRATION:** Then classify. Operational documents stay in Burt, or become paginated reports with web-address parameters. Formatted lists and distribution packs become paginated reports. Analytical reports become Power B I interactive reports on a semantic model. Extracts often turn out to be "I just export it to Excel", and many of those can retire.

**CHALLENGER:** Who decides the classification?

**MEI:** The report owner, with you. Agree it before you write a single query, and the whole plan stops being an argument.

---

## 5. Translating data sets and expressions (6:27 to 8:32)

**ON SCREEN:** Side-by-side code: left, BIRT open script concatenating `params["where"]`; right, RDL dataset with `@Site`, `@Status`, `@DateFrom`, `@DateTo`.

**NARRATION:** A Burt data set usually builds sequel as a string and glues on the where clause. In R D L, replace the string with declared parameters. They protect against injection and let the database reuse plans. For D B two or Oracle through some providers, parameters are positional question marks, mapped in order. Test that early.

**ON SCREEN:** Diagram: 200 child queries collapsing into one joined dataset; run time drops from 14 minutes to under one (synthetic).

**NARRATION:** Collapse per-row child queries into one joined dataset, then group in the table. In a synthetic asset register, two hundred small queries became one, and fourteen minutes became under one, on a reporting replica instead of production.

**ON SCREEN:** Expression table: BIRT JavaScript → RDL expression → DAX, for on-time flag, day difference, name concatenation, null handling.

**NARRATION:** Computed columns translate to R D L expressions, or to dax if the report becomes interactive. Two traps. Date difference in R D L counts boundaries crossed, which may not match the old function. Test across midnight and month ends.

**ON SCREEN:** Warning card: `=IIF(due = 0, 0, ontime / due)` with a red cross; "Both branches are evaluated."

**NARRATION:** And I I F evaluates both branches. A percentage guarded by I I F can still divide by zero. Guard the denominator too, or calculate the ratio in sequel.

**ON SCREEN:** Layout checklist: page size and margins, header and footer with "data as of", repeated column headers, PDF and Excel export.

**NARRATION:** Then the layout. Set page size and margins first, or blank pages appear in every P D F. Put the parameters used and the "data as of" time in the header. Repeat column headers on every page. And test the Excel export separately, because it often needs different grouping to be usable.

**CHALLENGER:** Where should the business logic live, then?

**NARRATION:** In the data layer, not in report expressions. Status synonyms, null handling, time zones and task filters belong in a reporting view, tested once and reused by every report.

---

## 6. Reconcile, deploy, switch off (8:32 to 10:17)

**ON SCREEN:** Reconciliation query: keys only in BIRT output versus keys only in new output.

**NARRATION:** A report that opens isn't a report that's right. Run old and new against the same frozen data, export both, and compare keys: work order by work order, not just totals.

**ON SCREEN:** Differences table: fewer rows → status synonym; rows shift months → time zone; names missing → NULL concatenation; totals higher → child tasks; percentages differ → averages of averages.

**NARRATION:** Nearly every difference comes from five causes. A status synonym missed. A time zone or date boundary. Names lost to null concatenation, which on D B two turns the whole name null. Child tasks counted twice. Or averages of averages. Explain each one, and get the owner's sign-off.

**[MEI ON SCREEN]** Mei seated at the meeting table; board with logo and topic title in focus behind her.

**MEI:** And here's the step teams skip. A migrated report is finished only when the old one is switched off.

**NARRATION:** Agree a parallel window, one or two cycles. Label both versions. Watch usage of the old one; if people still run it in week three, something's missing. Then deregister the Burt report, archive the design with sample outputs, and keep a register of what replaced what. When someone asks for the old report six months later, the answer takes ten seconds instead of a meeting.

---

## 7. Three synthetic scenarios (10:17 to 11:42)

**ON SCREEN:** Scenario card: "A rail depot: 75 reports, 22 used."

**NARRATION:** A synthetic rail depot finds twenty-two of seventy-five custom reports in regular use. Work packs stay in Burt. Eight trend reports become one Power B I report. Nine lists become paginated reports. Three retire.

**ON SCREEN:** Scenario card: "A hospital estates team: RDL on Power BI Report Server, not a new SSRS."

**NARRATION:** A synthetic hospital estates team must stay on premises. It rebuilds thirty reports as R D L, but hosts them on Power B I Report Server instead of adding to its old server. The consolidation changed the server, not the format.

**ON SCREEN:** Scenario card: "A logistics group leaving Maximo: migrate to the warehouse, not the old schema."

**NARRATION:** A synthetic logistics group is leaving Maximo over eighteen months. It builds a warehouse with common dimensions and rebuilds fifteen reports on it. Point new reports at the old schema, and you migrate twice.

---

## 8. Migration checklist (11:42 to 12:37)

**[MEI ON SCREEN]** Mei at the table, tablet raised, presenting the list; slides return full screen after two lines.

**MEI:** Here's the checklist for every wave.

**ON SCREEN:** Checklist ticks one by one.

**NARRATION:** Usage extracted and owners named. Every report classified. Target server and licences confirmed. A replica or warehouse in place. Selection method decided. Security tested per role. Synonyms, nulls, dates and time zones handled in the data layer. Child queries collapsed. Layout checked for page size, fonts and exports. Reconciled at the lowest grain. Source control for every report. And the old one switched off.

---

## 9. Close and end card (12:37 to 13:20)

**ON SCREEN:** Summary slide with three takeaways: "Rebuild, don't convert", "Design the selection and the security", "Switch the old one off".

**NARRATION:** Rebuild, don't convert. Design the selection and the security, because Microsoft won't inherit them from Maximo. And switch the old report off. The full article, with every query and expression, is on the Sky Tecks website.

**ON SCREEN:** End card: "Flavio Negri, Director and Chief Architect, SCAITECHS LTD", info@scaitechs.com, UK landline, pointers to "BIRT vs Cognos in Maximo" and "Cognos vs Power BI" (titles only). Disclaimer: "Indicative information only. Examples are synthetic. Validate with vendor documentation and your own testing. SCAITECHS LTD accepts no responsibility for errors or for decisions based on this content. IBM Maximo, Maximo Application Suite and IBM Cognos Analytics are IBM products; Eclipse BIRT is an Eclipse Foundation project; Microsoft Power BI and SQL Server Reporting Services are Microsoft products; SCAITECHS LTD is independent of these vendors." AI presenter notice: "Mei is an AI-generated presenter. The voice is synthetic."

**NARRATION:** Thanks for watching. The presenter and voice in this video are AI-generated. Examples are synthetic; always validate with the vendor's documentation and your own testing.

---

## Short (2 to 3 minutes) cut plan

Chapters 1 (Mei opening and the converter question), 2 (consolidation timeline), 3 (service account warning) and the three takeaways from chapter 9. Presenter only in the opening line and the converter answer.

## Reel (40 to 60 seconds) cut plan

Mei on screen throughout: "There's no faithful converter. Rebuild, don't convert." Then the service-account warning card in two lines, then "A migrated report is finished only when the old one is switched off." End card with the article link.

## CHANGES (peer review P4, 2026-12-21)
- Presenter changed to Mei: header, voice (Gemini Aoede), slots [MEI ON SCREEN], speaker label MEI, end-card AI notice; self-introduction now "I'm Mei, the Academy's AI presenter for data, analytics and reporting."
- Topic number removed from the spoken title line, the series banner and the end-card pointers (titles only)
- House style: "Power B I interactive reports, for dashboards and trends." -> "Microsoft Power B I interactive reports, for dashboards and trends."
- End-card disclaimer: vendor ownership and independence line added
- Code windows labelled "Illustrative, confirm for your release" in the scene plan v3.1
