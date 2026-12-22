# Migrating BIRT Reports to Power BI and SQL Server Reporting Services: The Security You Lose Without Noticing: narration

Presenter: Mei (AI-generated presenter). Challenger: placeholder `[CHALLENGER]` voice. Read at about 150 words a minute.
Pronunciation: CAFM = "CAF-M"; SCAITECHS = "Sky Tecks"; DB2 = "D B two"; SQL SERVER = "sequel server"; PPM = "P P M"; BIRT = "birt".
Speakable numbers only; the same words appear in scenecues.md. Parts follow the old SSML split (about 2 minutes each).

## Part 1 (0:00.0 start, about 294 words, 118 s)

### 0. Hook

**MEI:** Yesterday, a supervisor's work report showed one site, the only one they manage. Today, after the migration to Microsoft, it shows all fourteen, including the contract they're not allowed to see. Nobody changed a single permission, and nobody noticed for three weeks. So here's how to move BIRT reports to Microsoft's tools without losing the security, the context, or the numbers on the way.

### 0B. What you'll get

**MEI:** I'm Mei, an AI-generated presenter for data and reporting. Seven stops. How the fourteen sites leaked. What to move and what to leave in BIRT. The four Microsoft destinations, and the news that changed them. An inventory before any rebuild. Security designed on purpose. Rebuilding the context users rely on. And proving the numbers before anyone switches off the old report.

### 1. How fourteen sites leaked

**MEI:** Here's the synthetic story. A contract team rebuilt a popular BIRT work report as a paginated report. Same layout, same columns, same totals on the test site. Everyone signed it off, and the old BIRT report was switched off the same week. What nobody noticed was where the old report's security had lived. In Maximo, a BIRT report run from a list receives the user's current query, and in the standard pattern its data inherits the user's site restrictions. The security came free with the context. The new report connected to the database with a service account, and a service account sees everything. In BIRT, security came free. In the new world, it doesn't. And testing missed it for a simple, very common reason. The tester had access to every site, so every site looked right. Nobody logged in as a supervisor with one site. That's the first rule of this episode: test every migrated report as at least two people, one with narrow access and one with wide.

## Part 2 (1:57.6 start, about 214 words, 86 s)

### 2. What to move, and what to keep

**MEI:** Teams move off BIRT for good reasons, and it's worth naming yours, because it decides what to move first: a company standard on Microsoft, new source systems, BIRT skills that are hard to hire, load on the live database, and the cost of retesting everything at every upgrade. But some reports are better where they are. A work pack printed from the planner's current list, with barcodes and signature boxes, is very hard to beat in BIRT, because the context and the security come with it. Move what benefits: trends, cross-site summaries, contractor packs and anything that joins Maximo with another system. Leave the record documents alone, at least for now. In our experience, the reports people fight hardest to keep in BIRT are exactly these, and they're usually right.

**[CHALLENGER]:** Isn't there a converter? BIRT design in, Microsoft report out?

**MEI:** Not one we'd trust with Maximo designs. Plan a rebuild guided by the original. That's better news than it sounds. A one-to-one conversion would carry every old problem across, from the query per row to the definition nobody signed. A rebuild lets you fix them once, on a model that every new report shares. And it forces the question each old report has avoided for years: who owns this, and what is it for?

## Part 3 (3:23.2 start, about 209 words, 84 s)

### 3. Four Microsoft targets

**MEI:** There are four places a BIRT report can land. Interactive Power BI reports, for dashboards and trends. Paginated reports in the Power BI service, for pixel-precise documents. SQL Server Reporting Services, on your own servers. And Power BI Report Server, also on premises, which hosts both interactive and paginated reports. Now the news. Microsoft says SQL Server Reporting Services twenty twenty-two is the last version, supported until the eleventh of January twenty thirty-three. From sequel server twenty twenty-five, Power BI Report Server becomes the default on-premises reporting tool, in Microsoft's words, available with all paid editions, including licences without Software Assurance. For twenty twenty-two and earlier, Report Server still needs Enterprise edition with Software Assurance. So the on-premises answer now depends on which sequel server version you're licensed for, and that's a question for your licensing team before it's a question for your report writers. Nothing stops working in twenty thirty-three by surprise, but a migration you start today should land somewhere with a future. And one piece of good news. Microsoft states that existing report definition files are fully compatible with Power BI Report Server. So if you rebuild BIRT as paginated reports today, they have somewhere to go after twenty thirty-three, on premises or in the service.

## Part 4 (4:46.8 start, about 230 words, 92 s)

### 4. Inventory before rebuild

**MEI:** Before you rebuild anything, read what you have. A BIRT design is an XML file, so it can be scanned. For each report, record its data sets and their SQL, its parameters, whether it uses scripted data sets, whether it runs a child query per row, which application launches it, and how often it ran last year. Usage tells you what to retire, and the design tells you what each rebuild will cost. A small script can read every design file in an afternoon and fill most of this table, which is far more reliable than asking people which reports they think they use. In a synthetic inventory of ninety custom reports, done during a move to Maximo Application Suite, thirty-one hadn't run in a year and were retired. Eighteen were record documents and stayed in BIRT. Twenty-six became paginated reports, and fifteen became interactive Power BI reports on a shared model. Score each one, so the plan has a cost before anyone starts building. Scripted data sets with logic in JavaScript are the most expensive to rebuild. Child queries per row and database-specific SQL are medium. A simple list on one object is cheap. And move the SQL out of the reports and into views on a replica, owned by the database team, so the new reports don't carry D B two or Oracle dialect into the Microsoft world.

## Part 5 (6:18.8 start, about 344 words, 138 s)

### 5. Security by design

**MEI:** Back to the fourteen sites. In the Microsoft world, security has to be designed. The cleanest way is to bring Maximo's own authorisations with the data. Extract, every night, which login may see which site, from Maximo's users, security groups and site authorisations, including groups that are authorised for all sites. Load it into a mapping table beside the data. Don't rebuild Maximo's security by hand in another tool, because two lists of who can see what will disagree within a month. Then every report filters through it: row-level security in Power BI models, and a filter on the signed-in user in paginated reports. One table, maintained by Maximo's own administration. So a supervisor who loses a site in Maximo loses it in every Microsoft report the next morning, with no second list to update and nobody to forget it. Check the mapping table itself every week: logins with no sites at all, and logins with every site, are the two rows worth reading. The query is short. Join users to their groups, groups to their site authorisations, and add every site for groups flagged as authorised for all sites.

**[CHALLENGER]:** Can't we just publish one report per site?

**MEI:** Then you maintain fourteen copies, and they drift. And you still haven't secured the regional managers, who need several sites but not all of them. Within a year, one site's copy has a fix the others don't, and the regional total no longer matches the sum of the sites. One report, one mapping table, tested as two people. Two more leaks to close while you're here. In Power BI, row-level security only filters people who view. Anyone with an admin, member or contributor role on the workspace can edit the model, so the filter doesn't apply to them. The supervisor you made a contributor to help with testing sees all fourteen sites again. Give readers the viewer role, or share through an app. And in paginated reports, filter on the built-in user ID, never on a parameter, because a parameter is something the user can change.

## Part 6 (8:36.4 start, about 253 words, 101 s)

### 6. Context, parameters and speed

**MEI:** Security isn't the only thing BIRT gave you for free. It also gave you context. A user stood on a record, or a filtered list, pressed a button, and got the right report. Users built habits on that, and they'll notice the day it disappears. You can rebuild most of it. For a single record, add a link from the Maximo record to the new report, passing the record's key as a parameter. For lists, translate the common filters into explicit parameters, such as site, status, date range and owner group, instead of a free-form where clause. It's less flexible, and that's healthy, because every parameter can now be tested, documented and secured. Ask the planners which five filters they use every week. In most teams, five parameters cover almost every real use, and the rest were never used at all. Free text is hard to test. Parameters are easy. And speed changes too. Because the new reports read views on a replica, the month-end crush leaves production alone. In a synthetic example, the slowest contractor pack went from about a minute and a half on the live database to seven seconds on the replica, and planners stopped complaining that saving a job took forever on the first working day. One trade-off to agree in writing. A replica or warehouse is minutes or hours behind production. That's fine for a monthly trend, and wrong for a pick list. Print the as-of time on every page, and agree the acceptable delay report by report.

## Part 7 (10:17.6 start, about 296 words, 118 s)

### 7. Prove the numbers

**MEI:** Finally, never switch off a BIRT report because the new one looks right. Prove it. Run the old and new reports with the same parameters, on the same day, against the same copy of the data. Compare the totals, then the row lists, record by record, because matching totals can hide offsetting errors: one missing work order and one counted twice look perfect in a total. Test as two people, narrow and wide. And have the report's business owner sign the comparison. Keep the signed comparison with the report, because the first time a number is challenged after cutover, it's the only thing that settles the argument quickly. Then cut over in waves, one audience at a time, starting with contractor packs, because they're the reports most likely to leak data across companies, and archive each BIRT original rather than deleting it, so it can come back if a number is questioned. Then set a date to retire the comparison itself. After two clean monthly runs side by side, the BIRT schedule is switched off, so nobody keeps reading the old report out of habit.

### 8. Close

**MEI:** Four things to carry into your migration plan. Keep record documents in BIRT, and move what benefits. Plan for twenty thirty-three: SQL Server Reporting Services twenty twenty-two is the last version, and Report Server comes with sequel server twenty twenty-five. Bring Maximo's site authorisations with the data. And reconcile record by record, as two people, before you switch anything off. The article on the Sky Tecks website has the inventory sheet, the security mapping query and the reconciliation checklist. Next, Start Centers, and why they can't tell you what the backlog was last Tuesday.

**MEI:** Thanks for watching. The presenter and voice are AI-generated. Test every migrated report as two different people.


**Total:** 1840 spoken words, about 12:16.0 of speech, 12:40.8 with chapter wipes and the 20 s end card (cap 15:00).
