---
title: MRI Evolution v7: What Changes, and How to Survive the First Fortnight
lead: Make the two weeks after your MRI Evolution v7 upgrade quiet. You will learn what MRI Software has announced, how to list what you really use, which journeys to test, and which counts tell you on Sunday whether Monday is safe.
theme: evolution
photo: plant
---
## Monday Morning Is the Real Test

Monday, 08:05. Forty calls wait in the helpdesk queue. The operator cannot find the call screen, because the menu moved over the weekend. Upstairs, the new dashboard reports 96% statutory compliance. The grid that planners have used for years says 89%. Nothing is broken, yet by lunchtime nobody trusts the new release.

Upgrades rarely fail at the weekend. They fail in the fortnight after it, one small surprise at a time. A saved filter behaves differently, or a Monday report never arrives. Five pieces of work remove most of these surprises.

:::fig steps
{"title":"Five Pieces of Work for a Quiet Upgrade","alt":"Five steps in order: list the configuration you really use, test journeys instead of screens, count before and after the upgrade, agree one definition for each measure, and plan the first fortnight of support.","items":[["clipboard-list","List what you use"],["route","Test whole journeys"],["git-compare","Count before and after"],["scale","Agree each definition"],["headphones","Plan the first fortnight"]],"cols":5}
:::

## What MRI Has Announced

MRI Software published its post on version 7 on 31 March 2026 and updated it in April. It calls the release a “connected ecosystem”.

:::fig quad
{"title":"Four Groups of Change in Version 7","alt":"Four groups of change. Look and navigation: new interface and menu, tutorials and in-app notices. Connected modules: energy management, footfall analytics and an IoT hub. Insight and AI: Agora Insights dashboards and Agora Assistant. Expanded modules: Reach Dashboard, Time Sheets and Customer Satisfaction.","items":[["monitor","Look and navigation","New interface and menu, tutorials, in-app notices","blue"],["network","Connected modules","Energy, footfall and an IoT hub for sensors","teal"],["lightbulb","Insight and AI","Agora Insights dashboards and Agora Assistant","purple"],["boxes","Expanded modules","Reach Dashboard, Time Sheets, Customer Satisfaction","coral"]]}
:::

MRI describes Agora Assistant as a helpdesk-style assistant. It answers user questions, helps with data insights and automates everyday tasks.

The announcement does not cover hosting, architecture, mobile app versions, upgrade steps or licensing. This has two consequences:

- **Starter packs are projects, not switches.** MRI offers the energy, footfall and IoT integrations through starter packs, arranged with your account manager. They need data mapping, thresholds and owners. Give them their own time and budget.
- **Plan from the release notes, not from marketing.** If a detail is missing for your exact edition, ask MRI in writing and keep the answer with the project file.

:::warn
**Screens can change between releases.** Training material from the test phase may not match what users see at Go-Live. Take the screenshots from the release you will run, in the week you train. Give the helpdesk a short “what moved” sheet.
:::

Each expanded module touches someone outside the CAFM team. Clients see the Reach Dashboard. Time Sheets feed payroll or cost allocation. Satisfaction scores end up in contract reviews. Give each one a business owner before you switch it on.

## List What You Use, Then Retire the Rest

Forgotten configuration causes most of the surprises. Before you write a test, list what your system contains, with one row for each object. A spreadsheet is enough.

| Column | What goes in it |
|---|---|
| Object ID | A stable identifier for your test cases |
| Type | Report, saved filter, grid layout, notification, workflow, integration, security rule, mobile set-up, portal page, lock or status setting |
| Owner | A named person, not a team |
| Used by | Role or client |
| Status | KEEP, RETIRE, REBUILD or TEST ONLY |
| Evidence | Usage data, or the decision of the owner |

Two kinds of object need special care:

- **Contract segregation.** Many service providers use contract settings to decide who sees which work. A change here can leak data between clients. It needs its own test.
- **Locks and statuses.** Locked SLA targets, tasks and PPM (planned maintenance) schedules protect your compliance evidence. If a lock disappears in the upgrade, nobody will notice before an auditor does. Record each lock and test it.

:::fig bars
{"title":"Most of the Saving Is in the Retire Column","alt":"Bars for 148 reports in one example estate. 70 are kept and tested as they are, 9 are rebuilt, 8 have low use and are tested once, and 61 have not run in twelve months and are retired.","items":[["Keep and test",70,"70"],["Rebuild",9,"9"],["Low use, test once",8,"8"],["Retire: no run in 12 months",61,"61",true]],"why":"Retiring 61 of 148 reports cuts the report tests by 41%.","note":"Illustrative figures."}
:::

### Find the Reports Nobody Opens

MRI lists consultancy on the SSRS reporting engine as part of its offer. SSRS is SQL Server Reporting Services. If your reports run there, and you can reach the report server database, its log records every run. If the log goes back far enough, this query shows what ran in the last year:

```sql
-- Illustrative: run against the SSRS ReportServer database, if hosting allows it
SELECT  c.Path,
        COUNT(e.TimeStart)       AS runs_12_months,
        MAX(e.TimeStart)         AS last_run
FROM    dbo.Catalog c
LEFT JOIN dbo.ExecutionLog3 e
       ON e.ItemPath = c.Path
      AND e.TimeStart >= DATEADD(month, -12, GETDATE())
WHERE   c.Type IN (2, 4)         -- 2 = report, 4 = linked report (it needs its base report: keep both)
GROUP BY c.Path
ORDER BY runs_12_months, c.Path;
```

:::warn
**Check how far back the log goes.** By default, SSRS keeps only 60 days of history. A server setting controls this, so extend it early. A report may look unused only because the log is short. On a hosted service you may have no access, so ask MRI for a usage extract and do not guess.
:::

Begin with everything that leaves the building: reports, scheduled exports, emails and interfaces. Clients and finance see those break first. Look also for reports that depend on an older report writer or a hand-built extract. Find them now, not at the first month-end.

## Test Journeys, Not Screens

A screen test shows that a page opens. A journey test shows that work moves from one person to the next. Seven journeys cover most of a typical operation:

1. **Reactive call to closure:** logging, priority, targets, dispatch, mobile completion.
2. **PPM cycle:** dormant tasks become issued tasks for the next period.
3. **Statutory compliance view:** the report your compliance lead signs.
4. **Portal request:** a client logs it and follows it to completion.
5. **Integration round trip:** one message out and one in, for each live interface.
6. **Asset replaced on site:** old asset closed, new asset created, PPM moved.
7. **Permissions:** a user on one contract sees only that contract.

Write each test so that someone who did not design it can run it. This is the first journey in detail:

| Action | Expected result |
|---|---|
| Log a priority 2 call at 19:40 on a weekday, at location ZZ-TEST-01-003 | Targets come from the out-of-hours calendar |
| Check the attend and complete targets | The same as in the current release |
| Push to mobile | Visible on the test device within the agreed time |
| Attend and record a temperature | Stored as data, not as free text |
| Complete with a photo, then close | Photo attached, status Closed |
| Compare the SLA result with the baseline run | Identical |

Give the test site a ZZ prefix. One filter then keeps test records out of every report.

:::case
{"title":"The Holiday That Went Missing","what":"In the first test cycle, a call logged on a bank holiday received a weekday target.","why":"Someone had rebuilt the out-of-hours calendar without the bank holidays.","fix":"Calendars joined the inventory. Every later cycle used a holiday date on purpose."}
:::

### Cover Permissions, Login and Mobile

**Permissions** need two named test users, one on contract A and one on contract B. Each must see only their own tasks, and shared buildings only as your rules allow.

**Login** may change too. MRI describes Agora Gateway, a central login page with single sign-on. If you adopt it with the upgrade, test it with a real user from every role. Include the person who logs in once a month.

**Mobile** needs an answer from MRI: which version of the MRI Evo GO app does your release support? Test on the devices engineers carry, including the oldest one. Download a day's work, go offline in a plant room, complete a job and watch it synchronise.

Run three cycles. The first finds problems, the second proves the fixes and the third proves the timing. Train the heaviest users first: operators need ten real call types on the new menu before Monday. A half-hour briefing is enough for managers.

## Count Before, Count After

Take the same counts just before and just after the upgrade. They do not have to match, but **every difference needs a reason and an owner**. An unexplained difference is a defect until someone proves otherwise.

| Count | Before | After | Reason for the difference |
|---|---|---|---|
| Open reactive tasks by status | 1,240 | 1,240 | None |
| Dormant PPM tasks, same 90 dates in both counts | 3,410 | 3,385 | A contract setting was saved again in the checks after the upgrade, which rebuilt 25 dormant records with dates beyond the 90 days |
| Active assets | 18,650 | 18,650 | None |
| Active locations | 5,230 | 5,230 | None |
| Live users | 412 | 409 | Three leavers disabled by an account review |
| Integration test messages received | 20 | 20 | None |

These are example figures. Include one count for each integration. Agree a small batch of test messages with the owner of the other system, clearly marked so that nobody acts on them. Send it each way before and after the upgrade, and count what arrives.

Do not count the last full day on Sunday: that day was the upgrade itself. A silent interface then shows as zero on Sunday, and not as a complaint on Wednesday. Write the count script during the first test cycle, and use the same script every time.

:::fig steps
{"title":"The Upgrade Weekend, Hour by Hour","alt":"Six steps over the upgrade weekend. Friday 18:00: freeze changes and run the first counts. Saturday: upgrade. Sunday 14:00: run the second counts. Sunday 16:00: every difference is explained or logged as a defect. Sunday 18:00: go or no-go decision. Monday 07:00: experienced users stand beside the helpdesk.","items":[["lock","Friday 18:00: freeze and count"],["server-cog","Saturday: upgrade"],["clipboard-list","Sunday 14:00: count again"],["search","Sunday 16:00: differences explained"],["flag","Sunday 18:00: go or no-go"],["headphones","Monday 07:00: help beside the desk"]],"hot":4,"hotlabel":"Decide with the counts"}
:::

### Write the No-Go Rules on Friday

Agree them before anyone is tired. On Sunday, roll back without debate if one of these is true:

:::checklist
{"title":"Roll back if","items":[["route","A journey fails and there is no workaround"],["scale","Nobody can explain a count difference by 16:00"],["key","Login fails for any role"],["plug","An integration count is zero"]]}
:::

:::warn
**A rollback is a plan only if you have timed it.** Agree with your host how it works, how long a restore takes and who decides. If a restore takes five hours, the 18:00 decision must allow for it. Confirm on Friday that the backup is complete. A restore also loses everything entered since that backup. Keep a separate list of the calls taken during the weekend, and enter them again afterwards. Freeze configuration changes for the fortnight before the upgrade, so you upgrade what you tested.
:::

## End the Dashboard Argument With One Definition

Back to the two compliance figures. In that month, 640 statutory tasks were due, 47 were suspended and 570 were completed on time.

:::fig columns
{"title":"Same Month, Two Correct Answers","alt":"Two ways to calculate compliance. The grid divides 570 completed tasks by all 640 due tasks and gives 89.1 percent. The dashboard leaves out 47 suspended tasks, divides 570 by 593 and gives 96.1 percent. Both sums are right but they answer different questions.","cols":[{"title":"Grid: 89.1%","icon":"table","color":"blue","fit":"570 ÷ 640","points":[["-","Counts everything that was due"],["-","Suspended tasks count as missed"]]},{"title":"Dashboard: 96.1%","icon":"gauge","color":"purple","fit":"570 ÷ 593","points":[["-","Leaves out 47 suspended tasks"],["-","Counts only work that could be done"]]}],"note":"Illustrative figures.","bg":"yellow"}
:::

The cure is a **measure dictionary**. For each measure, write the name, the exact calculation, what is included and left out, the data source and the owner. At a minimum, decide three things:

- “Attended on time” and “completed on time” are two different measures.
- Do suspended and dropped PPMs count, and what evidence does a suspension need?
- How is the Customer Satisfaction score calculated, and does an unanswered survey count as neutral or not at all?

### Ask Twenty Real Questions

Write down twenty questions that managers really ask, such as “How many statutory PPMs are overdue at site X?” Answer each one from the grid, from the dashboard, and from Agora Assistant if you have a licence.

In an example run, 14 questions agreed all three ways, 4 differed because of a filter and 2 because of a definition. The team made six fixes in a week, before anyone senior asked.

### Treat the Assistant Like a New Colleague

An assistant can only be as consistent as the records behind it. That is our inference. MRI has published little technical detail about Agora Assistant.

- Name an owner for its answers.
- Keep a log of the questions people ask.
- Review a sample every week for the first month.
- If it automates tasks, start with tasks you can undo.

## Support the First Fortnight

For days 1 to 3, put experienced users next to the helpdesk. Operators will not report a moved menu. They will only slow down. For days 1 to 10, log every surprise with its finder, owner and status. On day 10, review the log. The upgrade is finished when every surprise is closed or formally accepted.

:::fig bars
{"title":"Surprises Fall Fast When Someone Owns Them","alt":"Surprises logged each day after an example upgrade: 9 on day one, 6 on day two, 4 on day three, 2 on day four, 1 on day five, 1 on day six and none from day seven to day ten. The total is 23.","items":[["Day 1",9,"9",true],["Day 2",6,"6"],["Day 3",4,"4"],["Day 4",2,"2"],["Day 5",1,"1"],["Day 6",1,"1"],["Days 7 to 10",0,"0"]],"why":"All 23 were closed or accepted at the day-10 review.","note":"Illustrative figures.","bg":"green"}
:::

### Then Pilot One Connected Module

Switch on connected modules only after the fortnight, one at a time. Answer five questions first:

1. Where does the data attach in your location hierarchy and asset register?
2. Who owns the thresholds?
3. How many tasks could it create in a bad hour?
4. Who notices when a feed goes quiet?
5. For service providers: does work raised by a sensor count against contract response times?

:::case
{"title":"Seven Days of False Alarms","what":"A pilot put temperature sensors in twelve sites on default thresholds. A week later, alarms swamped the helpdesk.","why":"Cooling cabinets warmed up for a few minutes during each delivery.","fix":"A named threshold owner, a 20-minute delay before a reading counts, agreed with the food safety lead, and a weekly review of false alarms."}
:::

The sensors worked. A pilot exists to tune the rules.

## Prepare the Upgrade Workbook

One workbook with six tabs carries you from the inventory to the day-10 review.

| Tab | Columns |
|---|---|
| Inventory | Item, type, owner, runs in 12 months, status, test ID |
| Journeys | Journey, steps, expected result, test site, result of cycles 1 to 3, defect |
| Counts | A name, B Friday, C Sunday, D difference `=C2-B2`, E reason, F owner, G explained by 16:00 (Y or N) |
| No-go triggers | Trigger, threshold, who calls it, status at 18:00 |
| Surprise log | Date, found by, description, owner, date closed or accepted |
| Twenty questions | Question, grid, dashboard, assistant, agree, cause, fix |

Fill column G with N at the start, because a blank cell is not counted. Then add one cell to the cover sheet: `=COUNTIFS(Counts!G:G,"N")`. If it is not zero at 16:00 on Sunday, the go or no-go discussion starts there.

:::checklist
{"title":"Before you fix the upgrade date","items":[["book-open","Release notes read for your exact version and edition"],["package","Starter packs budgeted as separate projects"],["clipboard-list","Inventory complete, with owners and a retire list"],["lock","Contract segregation and locks covered by tests"],["route","Seven journeys written, three cycles planned"],["smartphone","App version confirmed on real devices"],["scale","Measure dictionary signed, twenty questions answered"],["git-compare","Count script rehearsed, no-go rules agreed"],["graduation-cap","Heavy users trained on the release they will use"],["headphones","Support beside the desk, log and day-10 review planned"]]}
:::

Next, check [the asset register and location hierarchy](/insights-mri-evolution-asset-register-locations) that new modules will depend on.

## Sources

- [MRI Software, MRI Evolution v7, 31 March 2026](https://www.mrisoftware.com/ae/blog/mri-evolution-v7-your-key-to-a-connected-ecosystem/)
- [MRI Software, MRI Evolution v7 webinar page](https://www.mrisoftware.com/ae/resources/mri-evolution-v7/)
- [MRI Evolution, G-Cloud 15 service definition, January 2026](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/709203/231765895062207-service-definition-document-2026-01-27-1906.pdf)
- [MRI Software, MRI Evolution product page](https://mrisoftware.com/products/evolution)
- [MRI Software, MRI Evolution Reach](https://www.mrisoftware.com/au/resources/mri-evolution-reach/)
- [Apple App Store, MRI Evo GO](https://apps.apple.com/gb/app/mri-evo-go/id619735661)
- [Microsoft Learn, report server execution log](https://learn.microsoft.com/en-us/sql/reporting-services/report-server/report-server-executionlog-and-the-executionlog3-view)
