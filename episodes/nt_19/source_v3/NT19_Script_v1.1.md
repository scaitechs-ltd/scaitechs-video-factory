---
clearance: public
title: BIRT vs Cognos in Maximo long-video script v1.1
version: v1.1
supersedes: NT19_BIRT_vs_Cognos_in_Maximo_Script_v1.0.md | 1SwFbFCVBrsjdNDgQp1JFhLtZqjEpzf4H
presenter: Mei (Area 3, data, analytics and reporting)
author: Flavio Negri
date: 2026-12-21
review: "Peer review P4 (facts vs IBM and Microsoft documentation accessed 21 December 2026; house style; video quality). Presenter is Mei. All scenarios synthetic."
---

# BIRT vs Cognos in Maximo: Which Report Belongs Where

**Series:** SCAITECHS Academy, Reporting and Analytics track (no topic numbers in public text)
**Source:** Article v1.0, "BIRT vs Cognos in Maximo" (sections 3 to 14)
**Target length:** about 10 to 11 min (scene plan v3.1 estimate at 145 words a minute; the factory's word timestamps decide; hard cap 15 min). Chapter starts below are the original plan; the scene plan v3.1 est stamps replace them.
**Voice:** Mei, Gemini Aoede (Gemini Flash TTS, free tier), no background noise. Same voice over slides when no presenter is on screen.
**Theme:** IBM Maximo blue. Chapter bar at the bottom of every frame.
**Presenter:** Mei, the Academy's AI presenter for data, analytics and reporting (AI-generated, labelled as AI on screen). Challenger placeholders ([FRENCH CHALLENGER] / [SPANISH CHALLENGER]) ask the questions marked CHALLENGER.
**Presenter slots** are marked [MEI ON SCREEN]. They are rendered with free placeholders until the HeyGen clips are approved (gate G2).

## Pronunciation and text rules for this script

| Write / show | Say | Note |
|---|---|---|
| SCAITECHS | "Sky Tecks" (final S) | Never the first words of the narration. |
| BIRT | "burt" | Capitals on screen. |
| IBM Cognos Analytics | "I B M Cog-noss Analytics" | Full name on first mention, "Cognos" after. |
| DB2 | "D B two" | Always capitals on screen. |
| ORACLE | "Oracle" | Capitals on screen. |
| SQL | "sequel" | |
| .rptdesign | "report design file" | |
| params["where"] | "the where parameter" | |
| PM | "P M" or "planned maintenance" | |
| Maximo Application Suite | "Maximo Application Suite" | Never "MAS" in titles or narration. |
| Maximo Manage 9.0 | "Maximo Manage nine point oh" | |

## Chapter plan

| # | Chapter (chapter bar label) | Start | Length |
|---|---|---|---|
| 0 | Title and series banner | 0:00 | 0:12 |
| 1 | The meeting everyone has | 0:12 | 1:05 |
| 2 | BIRT: the report inside Maximo | 1:17 | 1:55 |
| 3 | Cognos: the platform beside Maximo | 3:12 | 1:35 |
| 4 | Side by side | 4:47 | 1:25 |
| 5 | One requirement, two designs | 6:12 | 2:00 |
| 6 | Pitfalls and hybrid patterns | 8:12 | 1:40 |
| 7 | Three synthetic scenarios | 9:52 | 1:25 |
| 8 | The decision checklist | 11:17 | 0:55 |
| 9 | Close and end card | 12:12 | 0:38 |
| | **Total** | | **12:50** |

---

## 0. Title and series banner (0:00 to 0:12)

**ON SCREEN:** House-style title slide. Series banner: "Reporting and Analytics" (no topic number). Title: "BIRT vs Cognos in Maximo: Which Report Belongs Where". Board in the London room shows the SCAITECHS logo and the topic title.

**NARRATION:** Reporting and analytics. Burt versus Cognos in Maximo: which report belongs where.

---

## 1. The meeting everyone has (0:12 to 1:17)

**[MEI ON SCREEN]** Mei standing close to her desk, tablet in hand; camera zooms from full body to close-up; AI presenter label in the corner.

**MEI:** I'm Mei, the Academy's AI presenter for data, analytics and reporting. Every Maximo programme has this meeting. Someone wants a proper dashboard. Someone else says Maximo already ships with hundreds of reports. And a third person remembers the company bought Cognos years ago, and nobody uses it.

**ON SCREEN:** Whiteboard animation: "BIRT or Cognos?" written, then crossed out and replaced with "Which job?"

**NARRATION:** The honest answer is that the two tools were never meant to compete. Burt is the operational engine inside Maximo. It prints the work pack a planner needs at seven in the morning. I B M Cog-noss Analytics is an enterprise B I platform beside Maximo. It serves managers and analysts who want months of history across sites and contractors.

**NARRATION:** Trouble starts when one tool is forced to do the other's job. Burt reports grow into forty-page dashboards that slow the database at month end. Or Cognos is installed and used only to rebuild lists that Burt already printed better.

**CHALLENGER:** So it's not about which tool is better?

**MEI:** No. It's about which job you're doing. Let's look at how each one actually runs.

---

## 2. BIRT: the report inside Maximo (1:17 to 3:12)

**ON SCREEN:** Animated request flow: user list in Work Order Tracking → Run Reports → BIRT engine → database → PDF.

**NARRATION:** Burt reports are report design files, registered in the Report Administration application and attached to applications like Work Order Tracking or Purchase Orders. Maximo seven point six used the Burt four point three point one designer. IBM documents a four point eight environment for Maximo Manage. Check the level for your release.

**ON SCREEN:** Code card, simplified open script with `params["where"]` highlighted.

**NARRATION:** Here's what makes Burt feel native. When a user runs a report from a list, Maximo passes the current query as the where parameter. The report's scripted data set adds it to its own SQL. So the report shows exactly what the user filtered, with their site and security restrictions.

**ON SCREEN:** Warning card, red border: "Runs on the live transactional database, inside the application server."

**NARRATION:** And here's the catch. A Burt report usually runs synchronously against the live database, in the same server that serves your users. A bad report affects everyone.

**ON SCREEN:** Diagram: one master query, then fifty small child queries firing one after another.

**NARRATION:** The most common problem is the child query per row. Fifty work orders, fifty extra queries for their tasks. Five thousand work orders, five thousand queries. The fix is one query for all the children of the current list, joined in the layout.

**CHALLENGER:** So what is Burt genuinely best at?

**NARRATION:** Operational documents. Work packs, permits, pick lists with bins and barcodes, purchase orders, labels. Pixel-precise printing, tied to a record or a list, with no extra platform to run.

**ON SCREEN:** List tab in Work Order Tracking; "Create Report" opens a simple query based report wizard.

**NARRATION:** Maximo also lets authorised users build query based reports straight from a list, on report object structures. They're handy for quick self-service lists. But they're deliberately simple, with limited grouping and formatting, and they run on the same live database. Useful, not a dashboard.

---

## 3. Cognos: the platform beside Maximo (3:12 to 4:47)

**ON SCREEN:** Diagram: Maximo Report Object Structures → integration adapter → Cognos packages → reports, dashboards, scheduled bursts.

**NARRATION:** Cognos doesn't run inside Maximo. It reads data through a published model. In the classic route, report object structures defined in Maximo are published to Cognos as packages. Newer versions add data modules, which let a modeller assemble a model from tables, files and packages.

**ON SCREEN:** Callout: "Maximo Manage 9.0 onwards: your own Cognos Analytics 12 licence (IBM documentation). Confirm for your release."

**NARRATION:** With Maximo Manage, IBM documents Cognos on Cloud Pak for Data and as a stand-alone server. From Maximo Manage nine point oh, IBM states you can use your own licence of Cognos Analytics twelve. Confirm your own entitlement in writing before assuming anything.

**ON SCREEN:** Four tiles light up: "Governed definitions", "Bursting", "Dashboards", "Cross-source data".

**NARRATION:** Cognos shines at governed, reusable definitions, scheduling and bursting, dashboards with drill-down, and mixing Maximo with finance or telemetry data. It can also run against a replica, away from production.

**NARRATION:** The costs are real too. Another platform to patch and upgrade. A content store database. Modelling skills. And it doesn't automatically know the user's current Maximo list.

**CHALLENGER:** Can't business users just build their own reports in Cognos?

**NARRATION:** They can, on a governed model. Without one, self-service produces fast answers that are wrong in a dozen different ways. A good package or data module takes time, and it needs a named owner who keeps it in step with every Maximo upgrade.

---

## 4. Side by side (4:47 to 6:12)

**ON SCREEN:** Comparison table animates row by row: purpose, where it runs, data source, user context, security, audience, self-service, printing, bursting, performance risk.

**NARRATION:** Side by side, the pattern is clear. Burt is operational, embedded, context-aware and runs on live data. Cognos is analytical, separate, governed and can be isolated from production.

**ON SCREEN:** Second table: "Who is asking?" Planner, storeman, maintenance manager, finance, contract manager, executive, each with a BIRT or Cognos badge.

**NARRATION:** Another way to decide is to ask who is asking. The planner wants tomorrow's work packs: Burt. The storeman wants a pick list with bins: Burt. The maintenance manager wants an eighteen-month backlog trend: Cognos. The contract manager wants every contractor to receive their own monthly pack: Cognos bursting.

**CHALLENGER:** What about security? Doesn't Burt just inherit everything?

**NARRATION:** In standard patterns it inherits site restrictions. But a report can still select a field the application hides. And in Cognos, security must be designed. Treat every scheduled burst as a data distribution decision. Names, phone numbers and addresses travel further in an email attachment than they ever did on screen, so your data protection officer should be able to explain every burst.

---

## 5. One requirement, two designs (6:12 to 8:12)

**ON SCREEN:** Requirement card: "PPM completion by site and month: due, on time, late, still open." Synthetic.

**NARRATION:** Let's take one synthetic requirement and build it both ways. Planned maintenance completion, by site and month: due, on time, late and still open.

**ON SCREEN:** Code panel: aggregate SQL with CASE expressions for on time, late and still open; `YEAR()` and `MONTH()` highlighted with a note "ORACLE: EXTRACT".

**NARRATION:** In Burt, it's one aggregate query, with case expressions for each bucket, parameterised by site and dates. Notice the year and month functions. They work on D B two and SQL Server, but Oracle needs extract. Burt SQL is database-specific unless you plan for it.

**NARRATION:** For one site and twelve months, it runs in seconds. Then the business asks for all sites, three years, by asset class and contractor, with drill-through. Nested data sets appear, the report runs at nine on the first working day, and users notice.

**ON SCREEN:** Cognos model diagram: work order table with calculated flags, relationships to site, asset class and vendor; then a dashboard and a burst icon.

**NARRATION:** In Cognos, you model it once. Flags for on time, late and open. Relationships to site, asset class and vendor. Then a dashboard, and a scheduled report burst by contractor. The effort is front-loaded, and new views are cheap.

**ON SCREEN:** Definitions table: due date choice, completed definition, cancelled PMs, tolerance window, child tasks.

**CHALLENGER:** Which version gives the right answer?

**MEI:** Neither, until you agree the definitions. Is "due" the target completion date or the scheduled finish? Are cancelled PMs excluded? Is there a grace window? Most Burt-versus-Cognos arguments are really undocumented-definition arguments.

---

## 6. Pitfalls and hybrid patterns (8:12 to 9:52)

**ON SCREEN:** Five pitfall cards flip over one by one.

**NARRATION:** Five pitfalls we see again and again. The Burt dashboard: twelve charts, twelve queries, on live data. The empty Cognos: licensed, installed, with no modeller and no owner. Definitions buried in SQL, so "on time" means three things. Database-specific SQL that breaks quietly after a move to D B two. And two truths: Burt and Cognos showing different backlog numbers.

**[MEI ON SCREEN]** Mei seated at the meeting table; board with logo and topic title in focus behind her.

**MEI:** Mature estates usually end up with both tools and clear ownership. Burt for the record. B I for the trend.

**ON SCREEN:** Hybrid diagram: dashboard tile "Late PMs: 37" → drill-through list → link to each work order in Maximo. Reporting replica beneath both tools.

**NARRATION:** A dashboard tile says thirty-seven late P Ms. A drill-through lists the thirty-seven, each linked back to the record in Maximo. Both tools read from a reporting replica, so production stays quiet. Agree the latency: five minutes old is fine for a trend, rarely for a pick list.

**NARRATION:** When the questions span years and several systems, go one step further. A simple warehouse, loaded nightly, with work orders, assets, locations, dates and vendors, is cheaper than tuning ever more complex reports on the live schema. And the same model can serve another B I tool later, if your strategy moves to Microsoft Power B I.

---

## 7. Three synthetic scenarios (9:52 to 11:17)

**ON SCREEN:** Scenario card: "A water utility: work packs and permits in BIRT; five-year failure trends in Cognos with telemetry."

**NARRATION:** A synthetic water utility keeps work packs and permits in Burt, tuned and portable. Its asset strategy team builds five-year failure trends in Cognos on a replica, joined to telemetry alarms. The split follows the audience.

**ON SCREEN:** Scenario card: "A university: 310 reports registered, 40 used."

**NARRATION:** A synthetic university finds that forty of three hundred and ten registered reports account for almost every run. It retires a hundred and eighty, fixes the forty, and builds one dashboard with a named owner. The tool was never the bottleneck.

**ON SCREEN:** Scenario card: "A manufacturer moving to Maximo Application Suite: keep, replace, retire."

**NARRATION:** A synthetic manufacturer moving to Maximo Application Suite classifies ninety custom reports: keep, replace or retire. An upgrade is the cheapest moment to rationalise, because every report must be tested anyway. Its old Cognos reports are rebuilt on data modules over a reporting copy, and the release-specific integration steps are confirmed in the first rehearsal, not on go-live weekend.

---

## 8. The decision checklist (11:17 to 12:12)

**[MEI ON SCREEN]** Mei at the table, tablet raised, presenting the list; slides return full screen after two lines.

**MEI:** Here's the decision in seven questions.

**ON SCREEN:** Checklist ticks one by one.

**NARRATION:** Is it a document tied to a record or a list? Burt. Must it be printed precisely? Burt, or a paginated tool. Is it a trend or a comparison? B I. Does it join other systems? B I. Is it distributed to many recipients? Cognos bursting. Does it load production? Move it to a replica. And is there a named owner? If not, fix that first.

---

## 9. Close and end card (12:12 to 12:50)

**ON SCREEN:** Summary slide with three takeaways: "BIRT for the record", "BI for the trend", "Definitions before tools".

**NARRATION:** Burt for the record. B I for the trend. Definitions before tools. The full article, with the SQL and comparison tables, is on the Sky Tecks website. Next in the track: Cognos versus Power B I.

**ON SCREEN:** End card: "Flavio Negri, Director and Chief Architect, SCAITECHS LTD", info@scaitechs.com, UK landline, pointers to "Cognos vs Power BI" and "Migrating BIRT Reports to Power BI and SQL Server Reporting Services" (titles only). Disclaimer: "Indicative information only. Examples are synthetic. Validate with vendor documentation and your own testing. SCAITECHS LTD accepts no responsibility for errors or for decisions based on this content. IBM Maximo, Maximo Application Suite and IBM Cognos Analytics are IBM products; Eclipse BIRT is an Eclipse Foundation project; Microsoft Power BI and SQL Server Reporting Services are Microsoft products; SCAITECHS LTD is independent of these vendors." AI presenter notice: "Mei is an AI-generated presenter. The voice is synthetic."

**NARRATION:** Thanks for watching. The presenter and voice in this video are AI-generated. Examples are synthetic; always validate with the vendor's documentation and your own testing.

---

## Short (2 to 3 minutes) cut plan

Chapters 1 (first 30 s), 2 (live-database warning and child query per row), 5 (definitions table and Mei's answer) and the three takeaways from chapter 9. Presenter only in the opening line and the definitions answer.

## Reel (40 to 60 seconds) cut plan

Mei on screen throughout: "BIRT and Cognos were never meant to compete." Then the "who is asking?" table in three fast rows (planner, manager, contract manager), then "Definitions before tools." End card with the article link.

## CHANGES (peer review P4, 2026-12-21)
- Presenter changed to Mei: header, voice (Gemini Aoede), slots [MEI ON SCREEN], speaker label MEI, end-card AI notice; self-introduction now "I'm Mei, the Academy's AI presenter for data, analytics and reporting."
- Topic number removed from the spoken title line, the series banner and the end-card pointers (titles only)
- House style: "if your strategy moves to Power B I." -> "if your strategy moves to Microsoft Power B I."
- End-card disclaimer: vendor ownership and independence line added
- Code windows labelled "Illustrative, confirm for your release" in the scene plan v3.1
