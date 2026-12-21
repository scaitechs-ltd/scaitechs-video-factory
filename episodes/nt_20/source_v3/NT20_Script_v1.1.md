---
clearance: public
title: Cognos vs Power BI long-video script v1.1
version: v1.1
supersedes: NT20_Cognos_vs_Power_BI_Script_v1.0.md | 15rq7QhkZt_5INlsO8X6DRc7sb6OQH5z0
presenter: Mei (Area 3, data, analytics and reporting)
author: Flavio Negri
date: 2026-12-21
review: "Peer review P4 (facts vs IBM and Microsoft documentation accessed 21 December 2026; house style; video quality). Presenter is Mei. All scenarios synthetic."
---

# Cognos vs Power BI: Choosing a Reporting Platform for Maximo and CAFM

**Series:** SCAITECHS Academy, Reporting and Analytics track (no topic numbers in public text)
**Source:** Article v1.0, "Cognos vs Power BI" (sections 2 to 15)
**Target length:** about 10 to 11 min (scene plan v3.1 estimate at 145 words a minute; the factory's word timestamps decide; hard cap 15 min). Chapter starts below are the original plan; the scene plan v3.1 est stamps replace them.
**Voice:** Mei, Gemini Aoede (Gemini Flash TTS, free tier), no background noise. Same voice over slides when no presenter is on screen.
**Theme:** IBM Maximo blue. Chapter bar at the bottom of every frame.
**Presenter:** Mei, the Academy's AI presenter for data, analytics and reporting (AI-generated, labelled as AI on screen). Challenger placeholders ([FRENCH CHALLENGER] / [SPANISH CHALLENGER]) ask the questions marked CHALLENGER.
**Presenter slots** are marked [MEI ON SCREEN]. They are rendered with free placeholders until the HeyGen clips are approved (gate G2).

## Pronunciation and text rules for this script

| Write / show | Say | Note |
|---|---|---|
| SCAITECHS | "Sky Tecks" (final S) | Never the first words of the narration. |
| IBM Cognos Analytics | "I B M Cog-noss Analytics" | Full name on first mention. |
| Microsoft Power BI | "Microsoft Power B I" | Full name on first mention. |
| DAX | "dax" | |
| CAFM | "caff-em" | |
| EAM | "E A M" | |
| DB2 | "D B two" | Capitals on screen. |
| ORACLE / SQL SERVER | "Oracle" / "sequel server" | Capitals on screen. |
| RDL | "R D L" | |
| F64 | "F sixty-four" | |
| USERELATIONSHIP | "use relationship" | |
| Maximo Application Suite | "Maximo Application Suite" | Never "MAS" in titles or narration. |

## Chapter plan

| # | Chapter (chapter bar label) | Start | Length |
|---|---|---|---|
| 0 | Title and series banner | 0:00 | 0:12 |
| 1 | The question behind the question | 0:12 | 1:05 |
| 2 | Two platforms in brief | 1:17 | 1:35 |
| 3 | Getting to the EAM data | 2:52 | 1:35 |
| 4 | One dashboard, two builds | 4:27 | 2:20 |
| 5 | The PDF problem | 6:47 | 1:10 |
| 6 | Cost and licensing, honestly | 7:57 | 1:20 |
| 7 | Three synthetic scenarios | 9:17 | 1:35 |
| 8 | Decision checklist | 10:52 | 1:35 |
| 9 | Close and end card | 12:27 | 0:43 |
| | **Total** | | **13:10** |

---

## 0. Title and series banner (0:00 to 0:12)

**ON SCREEN:** House-style title slide. Series banner: "Reporting and Analytics" (no topic number). Title: "Cognos vs Power BI: Choosing a Reporting Platform for Maximo and CAFM". Board in the London room shows the SCAITECHS logo and the topic title.

**NARRATION:** Reporting and analytics. Cognos versus Power B I: choosing a reporting platform for Maximo and caff-em.

---

## 1. The question behind the question (0:12 to 1:17)

**[MEI ON SCREEN]** Mei standing close to her desk, tablet in hand; camera zooms from full body to close-up; AI presenter label in the corner.

**MEI:** I'm Mei, the Academy's AI presenter for data, analytics and reporting. When a maintenance team asks "Cognos or Power B I?", it's rarely asking about charts. Both draw a bar chart. Both filter by site. Both export to P D F.

**ON SCREEN:** Five question cards: "Where does the data live?", "Who owns the model?", "How do reports reach people?", "Five-year cost?", "Which skills can we hire?"

**NARRATION:** The real questions are where the data lives, who builds and owns the model, how reports reach hundreds of people, what licences cost over five years, and which skills you can hire and keep.

**NARRATION:** For Maximo there's a twist. I B M positions Cog-noss Analytics as the enterprise reporting companion to Maximo. Microsoft Power B I is usually already in the building, because finance, H R and the board use it with Microsoft three six five. Maintenance teams sit between the two.

**CHALLENGER:** So which one wins?

**MEI:** It depends on four things we can actually measure. Let's go through them.

---

## 2. Two platforms in brief (1:17 to 2:52)

**ON SCREEN:** Left panel "IBM Cognos Analytics": authored reports, dashboards and stories, packages and data modules, bursting, on premises or cloud.

**NARRATION:** Cognos brings authored reports with precise layout, dashboards and stories, a governed model through packages or data modules, and mature scheduling and bursting. It runs on premises, in containers, or as I B M's cloud service. From Maximo Manage nine point oh, I B M documents that you can use your own licence of Cognos Analytics twelve.

**ON SCREEN:** Right panel "Microsoft Power BI": Desktop, service, paginated reports in Report Builder, Report Server, gateway.

**NARRATION:** Power B I brings Desktop for models and interactive reports, the service for sharing and security, paginated reports for print-ready output, Report Server for on-premises hosting, and a gateway to reach databases inside your network.

**ON SCREEN:** Licence strip: "Pro", "Premium Per User", "Fabric capacity". Small note: "Free viewers: F64 or P1 and above (Microsoft guidance). Confirm for your agreement."

**NARRATION:** Power B I is licensed per user, with Pro or Premium Per User, or per capacity through Microsoft Fabric. Microsoft's guidance says free-licence users can view content only on F sixty-four or P one capacity and above. Check that against your own agreement.

**CHALLENGER:** And AI features? Everyone's asking.

**NARRATION:** Both now offer AI assistance: an assistant in recent Cognos releases, and Copilot in Power B I, with capacity and tenant settings. Treat both as accelerators on a good model, never as a substitute for one.

---

## 3. Getting to the EAM data (2:52 to 4:27)

**ON SCREEN:** Diagram: EAM database (DB2, ORACLE, SQL SERVER) → reporting replica → warehouse → both tools. A red "X" on a direct arrow from both tools to production.

**NARRATION:** Maximo and most caff-em systems keep their data in D B two, Oracle or sequel server. Both tools can query that directly. Neither should, at scale. Every dashboard click on a live transactional schema is a query your users pay for.

**NARRATION:** Power B I offers import, where data is copied into an in-memory model and refreshed on a schedule, and direct query, where every visual queries the source. For E A M, import from a replica or a warehouse is the safe default.

**ON SCREEN:** Star schema animates: Fact Work Order in the centre; Dim Asset, Dim Location, Dim Date, Dim Vendor around it; Fact WO Status Change beside it.

**NARRATION:** And whichever tool you choose, don't mirror the E A M schema. A Maximo work order carries well over a hundred attributes, with status history, labour and costs in other tables. Present a star: a work order fact, a status change fact, and dimensions for asset, location, date and vendor.

**ON SCREEN:** Code card: synthetic reporting view with status flags and rolled-up cost.

**NARRATION:** A thin reporting view, owned by the database team, protects both tools from schema detail. And remember that status values can be synonyms. Map them in the view, or a site using its own "complete" status quietly drops out.

**CHALLENGER:** What about backlog last month? The view only shows today.

**NARRATION:** Exactly. Current status can't tell you what was open at the end of last month. Build a nightly snapshot table, or a status change fact from the status history, and print the "as of" time on every page. Many disputes about numbers turn out to be disputes about refresh time.

---

## 4. One dashboard, two builds (4:27 to 6:47)

**ON SCREEN:** Requirement card, synthetic: "Monthly facilities dashboard: PPM compliance, reactive response, backlog, by region and contractor. Contractor PDFs."

**NARRATION:** Let's build one synthetic dashboard both ways. Planned maintenance compliance, reactive response and backlog, by region and contractor, with a monthly P D F for every contractor.

**ON SCREEN:** Definitions table: PPM due, PPM on time, compliance percentage, reactive attended in target, backlog.

**NARRATION:** First, definitions, written down and signed off before any tool opens. What counts as due. What counts as on time. Whether cancelled work is excluded. Everything after that just implements them.

**ON SCREEN:** DAX panel: `PPM Due` with `USERELATIONSHIP` highlighted; `PPM Compliance %` with `DIVIDE`.

**NARRATION:** In Power B I, each definition becomes a dax measure. Look at use relationship. A work order has several dates: reported, target and actual finish. Only one can drive the date table at a time, so every measure must say which date it means.

**ON SCREEN:** DAX panel: row-level security filter using `USERPRINCIPALNAME()` against a synthetic vendor mapping table.

**NARRATION:** Row-level security limits each contractor to their own rows. The contractor P D Fs come from a paginated report on the same model, with a vendor parameter and a subscription.

**ON SCREEN:** Cognos panel: the same flags as calculations; `total(...) / nullif(total(...), 0)`; burst icon.

**NARRATION:** In Cognos, the same definitions become calculations in a data module. Data security restricts contractor users. And the P D Fs come from an authored report burst by vendor, which Cognos treats as a first-class feature.

**CHALLENGER:** What if the two builds give different numbers?

**MEI:** Then check the definition, not the tool. Which date drove the month? Were cancelled jobs excluded? Were child tasks counted? In our experience the tool is almost never the cause.

**ON SCREEN:** Synthetic reconciliation table: region, month, PPM due, on time, compliance, backlog.

**NARRATION:** And reconcile at the lowest grain, work order by work order, not just the headline percentage. Two wrong numbers can easily average out to the right one.

---

## 5. The PDF problem (6:47 to 7:57)

**ON SCREEN:** Pile of documents: contractor packs, statutory inspection summaries, asset registers. Counter: "200 PDFs a month".

**NARRATION:** E A M reporting has a long tail of documents that must be printed, emailed or archived. This is where the two platforms differ most in practice.

**NARRATION:** Cognos treats scheduled, burst, paginated output as a core feature. Power B I splits the world: interactive reports in Desktop, paginated reports in Report Builder. Both are delivered by subscriptions, and some subscription features depend on your licence or capacity.

**ON SCREEN:** Rule card: "If more than a third of your estate is 'PDF to a list', weigh it heavily."

**NARRATION:** Count it. If more than a third of your current estate is a P D F to a distribution list, give that a heavy weight in the decision. And if you're moving from Cognos to Power B I, plan those reports as paginated reports from day one, not as an afterthought when the first contractor asks where their pack went.

---

## 6. Cost and licensing, honestly (7:57 to 9:17)

**ON SCREEN:** Five-year cost table: authors, viewers, hosting, gateway, skills, existing entitlement.

**NARRATION:** Never compare list prices alone. Build a five-year view: authors, viewers, hosting, connectivity, skills, and what you already own.

**ON SCREEN:** Two surprise cards: "'Power BI is free with E5'... until 400 frontline viewers need capacity" and "'Cognos is included'... but not the roles you planned".

**NARRATION:** Two surprises come up again and again. An organisation counts Power B I as free because its Microsoft licences include Pro, then finds that four hundred frontline viewers without Pro need capacity. Another counts Cognos as included with Maximo, then finds the included roles don't cover the authoring it planned.

**CHALLENGER:** And skills?

**NARRATION:** Power B I skills are broad and easy to hire. Cognos skills are specialist and established. If losing one key person would stop your reporting, that's a cost line too.

**NARRATION:** One more thing about migration. There's no faithful one-click converter between the two. Plan a rebuild: model first, then reports, then reconciliation, and move one audience at a time, so nobody ever sees two versions of the same number.

---

## 7. Three synthetic scenarios (9:17 to 10:52)

**ON SCREEN:** Scenario card: "A housing association on Microsoft 365: standardise on Power BI."

**NARRATION:** A synthetic housing association runs a caff-em system for repairs and Maximo for plant. Everyone uses Microsoft three six five, and finance runs Microsoft Dynamics three six five. It standardises on Power B I, builds one model from a nightly warehouse, rebuilds eleven surviving Cognos reports, and switches Cognos off after two months in parallel.

**ON SCREEN:** Scenario card: "An airport with hundreds of bursted PDFs: keep Cognos for distribution."

**NARRATION:** A synthetic airport sends several hundred burst P D Fs a month to contractors, committees and insurers, and has a strong Cognos team. It keeps Cognos for distribution, allows Power B I for executive dashboards on the same warehouse, and enforces one metric dictionary.

**ON SCREEN:** Scenario card: "A pharmaceutical site: validation and evidence decide."

**NARRATION:** A synthetic pharmaceutical site needs maintenance compliance evidence that auditors trust. Its compliance reports become controlled paginated outputs, validated once and archived on every run. Analysis moves to Power B I on a validated warehouse. Here validation decides, not visuals.

---

## 8. Decision checklist (10:52 to 12:27)

**[MEI ON SCREEN]** Mei at the table, tablet raised, presenting the list; slides return full screen after two lines.

**MEI:** Here's the checklist we'd want signed before choosing.

**ON SCREEN:** Checklist ticks one by one.

**NARRATION:** A metric dictionary, owned and signed off. A star schema for E A M data. A replica or warehouse, so production stays quiet. The interactive versus P D F split, counted. Security designed for personal data, contractor rates and sensitive locations. Licences confirmed in writing over five years. A proof of concept on your own data, with your hardest definition. Reconciliation at the lowest grain. And if two platforms run in parallel, an end date.

**CHALLENGER:** And if we really can't decide?

**MEI:** Build the warehouse and the dictionary first. Both tools can sit on top, and the decision becomes reversible. That's the part that lasts.

---

## 9. Close and end card (12:27 to 13:10)

**ON SCREEN:** Summary slide with three takeaways: "Decide on data, people and distribution", "Model once, on a warehouse", "Reconcile at the lowest grain".

**NARRATION:** Decide on data, people and distribution, not demos. Model once, on a warehouse. Reconcile at the lowest grain. The full article, with every dax and Cognos example, is on the Sky Tecks website. Next in the track: migrating Burt reports to Power B I and sequel server reporting services.

**ON SCREEN:** End card: "Flavio Negri, Director and Chief Architect, SCAITECHS LTD", info@scaitechs.com, UK landline, pointers to "BIRT vs Cognos in Maximo" and "Migrating BIRT Reports to Power BI and SQL Server Reporting Services" (titles only). Disclaimer: "Indicative information only. Examples are synthetic. Validate with vendor documentation and your own testing. SCAITECHS LTD accepts no responsibility for errors or for decisions based on this content. IBM Maximo, Maximo Application Suite and IBM Cognos Analytics are IBM products; Eclipse BIRT is an Eclipse Foundation project; Microsoft Power BI and SQL Server Reporting Services are Microsoft products; SCAITECHS LTD is independent of these vendors." AI presenter notice: "Mei is an AI-generated presenter. The voice is synthetic."

**NARRATION:** Thanks for watching. The presenter and voice in this video are AI-generated. Examples are synthetic; always validate with the vendor's documentation and your own testing.

---

## Short (2 to 3 minutes) cut plan

Chapters 1 (Mei opening and the five question cards), 4 (use relationship and Mei's "check the definition" answer), 6 (the two licensing surprises) and the three takeaways from chapter 9. Presenter only in the opening line and the definitions answer.

## Reel (40 to 60 seconds) cut plan

Mei on screen throughout: "Cognos or Power BI? It's rarely about charts." Then the two licensing surprise cards in two lines, then "Build the warehouse and the dictionary first." End card with the article link.

## CHANGES (peer review P4, 2026-12-21)
- Presenter changed to Mei: header, voice (Gemini Aoede), slots [MEI ON SCREEN], speaker label MEI, end-card AI notice; self-introduction now "I'm Mei, the Academy's AI presenter for data, analytics and reporting."
- Topic number removed from the spoken title line, the series banner and the end-card pointers (titles only)
- House style: "and finance runs Dynamics." -> "and finance runs Microsoft Dynamics three six five."
- End-card disclaimer: vendor ownership and independence line added
- Code windows labelled "Illustrative, confirm for your release" in the scene plan v3.1
