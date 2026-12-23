---
title: 24 Traps in a Maximo Migration, and How to Avoid Them
lead: Many problems in a migration to Maximo Application Suite 9.x do not begin on the night of the move. Small decisions, taken early and never checked, meet on the last weekend. Learn 24 common traps, the early sign of each one, and the first thing to do this week.
theme: maximo
photo: plant
---
## See All 24 Traps on One Page

A trap is a decision that looks normal when you take it. The cost comes later, and often in another team. So the best moment to look for a trap is long before the weekend of the move.

:::fig dio
{"file":"dio_traps_map.png","title":"Where Each Trap Can Be Seen First","alt":"Map of 24 traps in five groups and four phases. In the Measure phase: 1 nobody knows the size, 2 names not real use, 6 attachments forgotten, 7 matched by name only, 12 all history moves, 15 hidden SQL forgotten, 16 unused code converted, 17 seen as an upgrade only, 21 the date came first, 22 no access yet. In Prepare: 4 old server size copied, 9 date types mixed, 11 old mistakes copied, 13 two changes at once. In Rehearse: 3 tested without load, 5 test data too small, 8 only rows are counted, 10 empty is not nothing, 14 it ran so it is right, 19 restore never tried, 20 interfaces tested last, 23 green without proof. In Go live and run: 18 no owner at 3 a.m., 24 nobody can say stop.","note":"The phase shows where the early sign appears, not where the damage is done."}
:::

Ten of the 24 can be seen in the first phase, before anything is built. Eight more appear in a rehearsal. Only two wait until the end, and by then they are expensive.

This page helps you to decide. For a table of technical faults with cause and fix, use [issues, pitfalls and lessons learned](/insights-maximo-to-mas92-guide-05-pitfalls-lessons). All examples and numbers here are invented.

## Measure Before You Build

A new platform is easy to order and hard to change. Measure the old system first, then design.

| Trap | What goes wrong | Early sign | First step this week |
|---|---|---|---|
| **1. Nobody knows the size** | The target is built before the source is measured | Two people give two different sizes | Measure size, growth, the largest tables and attachments |
| **2. Names, not real use** | Licences follow user accounts, not the busiest hour | The licence list is an export of all accounts | Measure sign-ins for several weeks, with a month end |
| **3. Tested without load** | The platform is tested empty, then users and jobs arrive | "It works" was said with five users | Plan a load test with real volumes |
| **4. Old server size copied** | Old hardware is copied one to one into the cloud | The design has the same processors and memory as the old servers | Size from the workload, and add what the platform needs |
| **5. Test data too small** | Slow steps stay hidden in a small sample | Nobody has timed a full copy | Rehearse with a full copy, and note every time |
| **6. Attachments forgotten** | Documents and pictures can be larger than the database | The plan has one line for "files" | Count files and size, and plan to move them early |

### Look at the Busiest Hour, Not at the List

Imagine a system with 3,000 user accounts. In the last 90 days, 1,900 of them signed in. On a normal day the peak is 340 people at the same time. At month end it is 420.

:::fig graph
{"file":"dio_traps_users.png","title":"The Peak Is Not the Average Day","alt":"Line chart of people signed in at the same time, from 06:00 to 20:00. On a normal day the highest value is 340 at 10:00. At month end the highest value is 420 at 11:00, and the afternoon stays high for longer.","note":"Illustrative figures for a system with 3,000 accounts."}
:::

A decision based on 3,000 names, on 340 people or on 420 people gives three different contracts. IBM's documentation separates authorised users, who keep reserved AppPoints, from concurrent users, who use them while they are signed in. So you need both numbers: who must always get in, and how many are in at the busiest hour. Your own contract decides the rest.

Continue with [sizing AppPoints from your usage data](/insights-mas92-apppoints-sizing), [sizing every environment](/insights-mas92-environment-sizing) and [from users to nodes](/insights-mas92-sizing-users-to-nodes).

### A Small Sample Does Not Tell the Time

:::fig bars
{"title":"One Hour for 5% Is Not 20 Hours for All","alt":"Bar chart of hours. The test with 5 per cent of the data took 1 hour. The plan multiplied it by 20 and got 20 hours. The rehearsal with a full copy took 31 hours. The weekend has a window of 30 hours.","items":[["Test with 5% of the data",1,"1 h"],["Plan: 1 hour x 20",20,"20 h"],["Window for the weekend",30,"30 h"],["Rehearsal, full copy",31,"31 h",true]],"why":"Indexes, logs and long texts do not always grow in a straight line.","note":"Illustrative figures."}
:::

The plan said 20 hours, so everybody was calm. The full rehearsal needed 31, one hour more than the window. In fact the copy must end much earlier, because the comparison and the way back need hours too. A rehearsal finds this on a quiet Tuesday. Without it, you find it on Sunday.

## Move the Meaning, Not Only the Data

| Trap | What goes wrong | Early sign | First step this week |
|---|---|---|---|
| **7. Matched by name only** | Two columns share a name, and mean different things | The mapping has names but no definitions | Start from the metadata, then check the database |
| **8. Only rows are counted** | Every row arrives, and the data is still wrong | The test report shows only counts | Compare totals, dates, long texts and business results |
| **9. Date types mixed** | A date, a time and a date with a time are confused | Some times show 00:00 after a test load | Choose the type by meaning, not by the old type |
| **10. Empty is not nothing** | Empty text and a missing value behave differently in another database | A search returns fewer rows than before | Test both cases in searches and in conditions |
| **11. Old mistakes copied** | Ten years of errors arrive in the new system | "We will clean it later" | Clean at the source, with the business owners |
| **12. All history moves** | Everything is moved, because nobody decides | Nobody can name the owner of the old records | Agree what to move, what to archive and what to delete |

**Before you delete history, check the duty to keep it.** The owner of the records decides the period, with legal advice.

### Start From the Description of the Data

A standard upgrade works on a copy of your database and keeps the main tables. You need a mapping when you bring in data from another system, join two systems, or send data to one.

Maximo describes its own tables and columns. That description is the first source for a mapping, and the database is the second.

:::fig dio
{"file":"dio_traps_same_name.png","title":"Same Column Name, Different Meaning","alt":"Four columns that have the same name in a source and a target table. Status holds codes in the source and text in the target: map each value. Priority 1 is the most urgent in the source and 5 in the target: turn the scale round. Date is local time in the source and world time in the target: convert once, at one point. Cost is without tax in the source and with tax in the target: agree one definition.","note":"Invented example."}
:::

Without a definition, the load works and the result is wrong. The article on [one mapping specification](/insights-dq-mapping-single-source) shows how to keep names, meanings and rules in one place.

### Climb All Four Steps of Proof

:::fig dio
{"file":"dio_traps_four_levels.png","title":"Four Levels of Proof","alt":"Four rising steps. Step 1, rows: nothing is missing. Step 2, totals such as cost, hours and quantities: values did not change. Step 3, details such as dates, long texts and empty fields: meaning did not change. Step 4, business results such as open orders, stock value and due dates: people can trust the system."}
:::

In this invented test, the first line looks perfect.

| Check | Old system | New system | Result |
|---|---|---|---|
| Work orders, rows | 10,000 | 10,000 | Agrees |
| Total cost | 2,400,000 | 2,398,750 | 1,250 missing |
| Dates that agree | 10,000 | 9,960 | 40 to explain |
| Long texts at full length | 1,200 | 1,185 | 15 cut |
| Open orders on the Monday list | 640 | 652 | 12 too many |

Four checks out of five fail, and the count of rows shows none of it. [Reconciling a Maximo migration](/insights-maximo-migration-reconciliation) gives you the checks and the evidence pack.

:::tip
**Empty text is a known difference.** ORACLE's documentation says that the database currently treats a text of zero length as null. SQL SERVER keeps an empty text as a value of its own, and so does DB2, unless it runs with its ORACLE compatibility setting. A search for "is empty" can therefore find other rows after a change of database.
:::

For trap 11, IBM's Integrity Checker finds faults in the structure and the links of the database. It does not know that a cost or a date is wrong, so the business owners must check those. Run the tool in report mode first. IBM's own page for the 7.6 upgrade says not to use repair mode unless Maximo support asks for it.

## Change One Thing at a Time

| Trap | What goes wrong | Early sign | First step this week |
|---|---|---|---|
| **13. Two changes at once** | The upgrade and the new database arrive together | The plan has one weekend for both | Split them, so that each error has one cause |
| **14. It ran, so it is right** | Converted code gives no error, but another result | Progress is reported as "scripts that ran" | Compare results on the same data |
| **15. Hidden SQL forgotten** | Queries, conditions and reports hold SQL for one database | Only the reports were searched | Search every place where SQL is stored |
| **16. Unused code converted** | Old reports and scripts are converted at great cost | Nobody asked when a report last ran | Check the use first: retire, replace, then convert |

:::fig dio
{"file":"dio_traps_two_changes.png","title":"One Cause or Three","alt":"Two routes compared. In the first, the old system changes version and database in one weekend; when an error appears, the cause can be the version, the database or the data. In the second, only the database changes first, then a proof is made, then only the version changes, then a second proof is made before going live. If the first proof does not agree, there is only one cause to look for."}
:::

### Compare Your Four Routes

| Choice | Pros | Cons | Main risk, and the answer |
|---|---|---|---|
| Keep the database you have | One change, one set of tests | The licence cost of the database stays | The product no longer fits the plan. Check the supported versions first |
| Change the database first | You test it with an application that people know | Two projects, and two test rounds | The second project is delayed. Agree a budget for both |
| Upgrade first, change the database later | Users get the new version earlier | The new version must support the old database for a time | The second step never comes. Put a date and an owner on it |
| Do both in one weekend | One outage, one end date | Three possible causes for each error | The two moves are separate steps, and the upgrade itself keeps the same type of database. Ask IBM in writing before you plan this, rehearse in full at least twice, and set a stop rule |

No route is right for everybody. The third may be better when the end of support is near, and the first when you have no strong reason to change. For all four, ask each vendor which versions are supported together. [Choosing the upgrade path](/insights-mas92-upgrade-path) helps with the order of the steps.

### Do Not Convert What You Can Switch Off

:::fig dio
{"file":"dio_traps_retire.png","title":"Three Questions for Every Script and Report","alt":"Decision path. First question: was it used in the last 13 months? If not, retire it, keep the source and tell the owner. If yes, second question: can standard Maximo do it? If yes, replace it, configure and test. If not, third question: who will maintain it? With a named person, convert it and compare the results; with nobody, retire it. Note: 13 months include one year end; ask the owner about rarer jobs."}
:::

If nobody will maintain it, do not convert it yet. Ask its owner to name a person or to agree that it stops.

SQL can hide in saved queries, start centres, conditions, escalations, reports, interfaces and automation scripts. [Custom database objects](/insights-maximo-custom-database-objects) and [customisation discovery](/insights-mas92-customisation-discovery) show where to look.

## Prepare for a New Way to Run Maximo

| Trap | What goes wrong | Early sign | First step this week |
|---|---|---|---|
| **17. Seen as an upgrade only** | The plan changes the version, but not the way of working | The plan has no line for the platform team | Plan for OpenShift, sign-in, storage and updates |
| **18. No owner at 3 a.m.** | Nobody owns the new platform after go-live | Two teams say "the other team" | Name the owner and the support hours |
| **19. Restore never tried** | The backup is green, and nobody has restored it | Nobody can say how long a restore takes | Restore once, and measure the time |
| **20. Interfaces tested last** | Other systems still speak to the old one | The list of interfaces comes from memory | List every interface, and test with real messages |

:::fig dio
{"file":"dio_traps_platform.png","title":"What Is New Around Maximo","alt":"Architecture. Users in the office and on mobile devices reach Maximo Manage, which runs in a Red Hat OpenShift cluster together with sign-in and access, a licence service, updates and catalogue, and logs and alerts. Outside the cluster are the Maximo database, the files with attachments, and other systems such as finance, map and sensors. Each box needs an owner, a backup and support hours.","note":"Simplified. The database and the files can also run in other places, and IBM offers the suite as a service."}
:::

If IBM or a partner runs the suite for you, some of these boxes move to their side. The question stays the same: who owns each box, and what happens at night?

**A restore has several parts.** The database, the files and the cluster each have their own backup. For the cluster itself, Red Hat's documentation says that a restore needs an etcd backup from the same release, down to the last number. So a backup from before an update may not help you after it.

:::case
{"title":"The Backup That Was Green","what":"Invented example. Every backup had finished without an error for a year. On the day of a test, the restore stopped after two hours.","why":"The database was in the backup. The key that opens it was stored only on the old server.","fix":"The team now restores to an empty environment four times a year, writes down the time, and keeps the keys in two places."}
:::

## Give the Plan a Way to Say No

| Trap | What goes wrong | Early sign | First step this week |
|---|---|---|---|
| **21. The date came first** | A date is announced before the work is measured | The plan is drawn backwards from the date | Build the plan from the longest chain of work |
| **22. No access yet** | Work starts before accounts, copies and environments exist | People wait in the first week | Make access the first milestone, with an owner |
| **23. Green without proof** | Untested work is reported as finished | A green line has no link to a result | Accept green only with evidence |
| **24. Nobody can say stop** | There are no stop rules and no way back | The answer is "we will decide on the night" | Agree stop rules and a way back before the weekend |

### Let the Longest Chain Set the Date

:::fig timeline
{"title":"The Work Needs 27 Weeks, Not 20","alt":"Timeline of the longest chain of work, 27 weeks in total. Access and copies in weeks 1 to 3. Measure in weeks 4 to 6. Build the platform in weeks 7 to 12. First full rehearsal in weeks 13 to 16. Corrections in weeks 17 to 20. Second rehearsal in weeks 21 to 23. Load test in weeks 24 to 26. Cutover in week 27.","total":27,"items":[["Access and copies",1,3,"navy"],["Measure",4,6,"blue"],["Build the platform",7,12,"purple"],["First full rehearsal",13,16,"teal"],["Corrections",17,20,"coral"],["Second rehearsal",21,23,"teal"],["Load test",24,26,"yellow"],["Cutover",27,27,"red"]],"note":"Weeks. Illustrative figures, not a benchmark."}
:::

Imagine that somebody announced 20 weeks. The chain above needs 3 + 3 + 6 + 4 + 4 + 3 + 3 + 1 = 27. No status meeting can remove the missing seven. You can start some work in parallel, reduce the scope or move the date. What you cannot do safely is remove the second rehearsal.

Run a smaller load test as soon as the platform is built, too. A problem found in week 26 leaves no time to correct it.

### Agree the Stop Rules on a Quiet Day

:::fig dio
{"file":"dio_traps_stop_rules.png","title":"Three Moments to Say Stop","alt":"Flow of a cutover weekend. Start with the old system read-only, then copy and convert while noting every time. First question: in time? Then compare all four levels. Second question: does it agree? Third question: can users work? Three times yes leads to go live, signed by the owner. Any no leads to stop: go back to the old system, decided by one named person, by a way back that was rehearsed. Then find and correct one cause before the next weekend. Agree the latest hour to go back before the weekend."}
:::

A good stop rule has a number, a time and a name. "If the comparison is not complete by Sunday 14:00, the service owner decides to go back." Write it before the weekend, when nobody is tired. Decide also what happens after go-live. From the first new work order, going back means that new data is lost or must be entered again. [Execution and cutover](/insights-maximo-to-mas92-guide-03-execution-cutover) and [the promotion checklist](/insights-mas92-promotion-readiness) give you the details.

## Let AI Read, and Let People Decide

AI is useful for reading large amounts of text. It can look for SQL in scripts, group similar reports, suggest a first mapping and draft test cases. Use only a tool that your organisation has approved, and never give it real data without permission.

People must decide what a column means, what history may be deleted, whether a result is right, and whether to stop on Sunday. A tool that wrote the conversion must not be the only one that checks it.

## Score Your Own Project in One Hour

Take the [readiness workbook](/library/files/SCAITECHS_Migration_Traps_Readiness_v1.0.xlsx) into one meeting. For each trap, choose 0 (we do not know), 1 (we talked about it), 2 (we have a plan) or 3 (we have proof). The workbook adds the points for each group and shows the first step for the eight traps below. The diagrams on this page are also available as an [editable draw.io file](/library/files/SCAITECHS_Maximo_Migration_Traps_Diagrams_v1.0.drawio).

A low score early is good news, because you still have time. Start with these eight:

:::checklist
{"title":"The first eight to check","items":[["database","1: the size of the source is measured"],["users","2: the busiest hour is known"],["gauge","3: a load test is in the plan"],["search","7: every mapped column has a definition"],["scale","8: the comparison goes beyond rows"],["git-branch","13: each error can have one cause"],["calendar","21: the date comes from the work"],["shield-check","24: one person can say stop"]]}
:::

**Do one thing today.** Ask for the three numbers of trap 1: the size of the database, its growth in a year, and the size of the attachments. If nobody can answer by Friday, you have found your first trap.

## Sources

- [IBM Docs, AppPoints for customer-managed Maximo Application Suite](https://www.ibm.com/docs/en/SSRHPA_cd/appsuite/reference/app_points.html), read on 23 December 2026
- [IBM Support, Integrity Checker for the 7.6 upgrade](https://www.ibm.com/support/pages/node/1112751)
- [IBM, sizing guidance for Maximo Application Suite](https://ibm-mas.github.io/mas-performance/mas/sizing/guidance/)
- [IBM Docs, migrating to Maximo Application Suite (PDF)](https://www.ibm.com/docs/SSRHPA_cd/pdf/migrating-pdf.pdf)
- [ORACLE, SQL Language Reference, Nulls](https://docs.oracle.com/en/database/oracle/oracle-database/26/sqlrf/Nulls.html)
- [Red Hat, restoring to an earlier cluster state](https://docs.redhat.com/en/documentation/openshift_container_platform/5.0/administer-dr_restoring_cluster_state)
