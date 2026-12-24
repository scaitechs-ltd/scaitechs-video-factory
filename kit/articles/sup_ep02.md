---
title: Hypercare After a CAFM or EAM Go-Live: Design It Before You Need It
lead: Plan the weeks after go-live so that you know when they end, who decides and what to check each morning. You get exit criteria that you can score, baseline queries, a daily health check and five questions to ask before you sign the plan.
theme: other
photo: plant
---
## Hypercare Fails in the Planning

Picture week seven after go-live. The budget ran out on Friday. The build team moved to another project on Monday. Three high-priority (P2) incidents are still open. Is hypercare over? Nobody can answer, because nobody wrote down what "over" means.

Hypercare is a planned period of extra support after go-live. Testing proves that a system can work. Live running proves whether it does. In the first weeks, five things happen for the first time:

- migrated data meets real work and real users;
- interfaces meet volumes and cases that testing never showed;
- scheduled jobs meet real calendars, shifts and bank holidays;
- users find paths that nobody scripted;
- reports built on test data meet a full month of live data.

This design works for a move to MRI Evolution, for an upgrade from IBM Maximo 7.6.1.x to Maximo Application Suite 9.2, and for any other facilities (CAFM) or asset (EAM) platform.

:::tip
**Plan for four to eight weeks, and include one full month-end.** That is when reports, finance interfaces and contract measures all run together. Start the planning at least four weeks before cutover.
:::

## Separate Hypercare, Warranty and Normal Service

:::fig columns
{"title":"Three Phases, Three Owners","alt":"Three phases compared. Hypercare is extra support with the build team on hand, owned by the hypercare lead on the project side, and it ends when the exit criteria are met. Warranty means the vendor or partner fixes defects in what they delivered, under contract terms that often last longer. Steady state is normal service with normal service levels, owned by the support service owner, and it is ongoing.","cols":[{"title":"Hypercare","icon":"activity","color":"coral","fit":"Owner: hypercare lead","points":[["-","Extra support, daily review"],["-","Build team on hand"],["-","Ends on exit criteria"]]},{"title":"Warranty","icon":"shield-check","color":"purple","fit":"Owner: vendor or partner","points":[["-","Fixes defects in what they delivered"],["-","Contract terms, often longer"]]},{"title":"Steady state","icon":"headphones","color":"green","fit":"Owner: support service owner","points":[["-","Normal service and service levels"],["-","Ongoing"]]}]}
:::

Write these boundaries into the plan. Many disputes in week six are really about which phase a ticket belongs to.

:::warn
**Hypercare is not extra project time.** Keep enhancements that were cut from scope in a separate backlog, with its own owner. Every hour spent on one is an hour not spent on stability.
:::

### Check That Hypercare Is Ready to Start

:::checklist
{"title":"Confirm these at the go-live decision","items":[["pencil","Exit criteria written and signed"],["database","Baselines defined, and their queries tested"],["activity","Morning health check rehearsed at least once"],["calendar","Rota, contacts and escalation routes published"],["list-checks","Known issues from testing listed, with workarounds"],["users","A super user named for every site or shift"],["message-circle","Users told how to raise an issue, in one place"]]}
:::

## Write Exit Criteria That You Can Score

"Running efficiently" is a good aim, but nobody can score it on a Thursday afternoon. Each criterion needs a number, a period and a source of evidence. Below, P1 means a critical incident and P2 a high-priority one.

:::fig quad
{"title":"The Exit Gate: Four Criteria, All Green","alt":"Four example exit criteria. First, no open P1 or P2 incidents for 10 working days in a row, proven by the ticket log. Second, every interface at or under 0.5 percent errors for 10 working days in a row, proven by the health-check log. Third, the first month-end issued on time and reconciled between platform, reports and finance. Fourth, Level 1 resolves at least 65 percent of tickets for two weeks in a row and the steady-state lead accepts the runbooks and knowledge base in writing.","bg":"navy","items":[["triangle-alert","Incidents","No open P1 or P2 for 10 working days","coral"],["plug","Interfaces","Each at or under 0.5% errors, 10 working days","blue"],["calendar-check","First month-end","On time, and reconciled with finance","yellow"],["headphones","Support team","Level 1 closes 65% for 2 weeks","green"]],"note":"Example numbers. Set your own from your service."}
:::

The evidence comes from the ticket log, the health-check log and the reconciliation pack. For the support team, the steady-state lead must also accept the runbooks and the knowledge base in writing.

The service owner signs the numbers before go-live. The exit meeting is then a check of evidence, not a negotiation.

### One Red Day Restarts the Count

Take the interface criterion: ten working days in a row at or under 0.5 per cent. This invented log records the worst interface each day. Days 1 to 5 were fine, at 0.4, 0.3, 0.3, 0.2 and 0.2 per cent. Then came day 6.

:::fig bars
{"title":"Worst Interface Error Rate, Days 6 to 14","alt":"Bar chart of the worst interface error rate from day 6 to day 14. Day 6 is red at 0.6 percent, above the 0.5 percent limit, so the count of good days returns to zero. Day 7 is 0.2, days 8, 9 and 10 are 0.1, days 11 and 12 are 0.05, day 13 is 0.04 and day 14 is 0.03 percent. On day 14 the count stands at 8.","items":[["Day 6, count 0",0.6,"0.6%",true],["Day 7, count 1",0.2,"0.2%",false],["Day 8, count 2",0.1,"0.1%",false],["Day 9, count 3",0.1,"0.1%",false],["Day 10, count 4",0.1,"0.1%",false],["Day 11, count 5",0.05,"0.05%",false],["Day 12, count 6",0.05,"0.05%",false],["Day 13, count 7",0.04,"0.04%",false],["Day 14, count 8",0.03,"0.03%",false]],"why":"Limit 0.5%. The earliest possible exit on this criterion is day 16.","note":"Illustrative figures."}
:::

### Agree the Rules for a Mixed Result

| Result | Decision |
|---|---|
| All criteria met | Exit |
| One or two partly met | Exit with named conditions, owners and dates, or extend by one week with a new end condition |
| Any criterion not met | Extend with a new end condition, and inform the steering group |

Never exit and quietly ignore the "partly" lines. A fixed end date still helps you to plan people and budget, but exit on evidence. Hypercare that lasts too long is a risk too: costs rise, and nobody is sure who is responsible.

## Count Everything at Cutover

Without a baseline, nobody can prove whether data has drifted. At cutover, record counts and totals for every object that matters, by site where useful:

| Object | Count | Total |
|---|---|---|
| Sites, buildings, locations, spaces | Number | |
| Assets | Active and inactive | |
| Maintenance schedules | Active | Overdue, or due in 30 days |
| Open work orders or tasks | By status | |
| People and engineers | Active | |
| Stock lines | Number | Stock value |
| Purchase orders not in history | Number | Full order value, by currency |

Run the same queries again on day one. This proves the queries themselves before anyone relies on them.

These work on Maximo and Maximo Application Suite with SQL SERVER. Use a read-only account, ideally on a reporting copy. Status values depend on your own domains, so check them first.

```sql
-- Assets by site and status
SELECT siteid, status, COUNT(*) AS assets FROM asset GROUP BY siteid, status;

-- Active PMs, and those overdue or falling due in the next 30 days
SELECT siteid, COUNT(*) AS active_pms,
       SUM(CASE WHEN nextdate < DATEADD(day, 30, GETDATE())
                THEN 1 ELSE 0 END) AS due_30_days
FROM   pm WHERE status = 'ACTIVE' GROUP BY siteid;

-- Work orders not in history, by site and status (no task rows; completed but not closed work is included)
SELECT siteid, status, COUNT(*) AS open_wos
FROM   workorder WHERE historyflag = 0 AND istask = 0
GROUP BY siteid, status;

-- Active people
SELECT COUNT(*) AS active_people FROM person WHERE status = 'ACTIVE';

-- Purchase orders not in history: full order value, by currency
SELECT siteid, currencycode, COUNT(*) AS open_pos, SUM(totalcost) AS open_value
FROM   po WHERE historyflag = 0 GROUP BY siteid, currencycode;
```

On ORACLE, use `nextdate < SYSDATE + 30`. On DB2, use `nextdate < CURRENT TIMESTAMP + 30 DAYS`. For MRI Evolution, build the same counts from the reporting views or extracts of your release. Save every result with the date, the time and the exact query text.

:::case
{"title":"Sixty Assets Fewer on Day Four","what":"The baseline was 18,950 active assets. On day four the count was 18,890.","why":"Users had logged 48 disposals. The other 12 had no explanation.","fix":"The 12 became a ticket the same day, while the trail was fresh. The rule: any movement that nobody can explain is a ticket."}
:::

Counts need no percentage tolerance. A small unexplained change is often the first sign of a large problem. Look for duplicates, orphan records and unexpected statuses too.

## Run One Health Check Every Morning

Run it before users arrive. Decide before go-live who runs each line, and what turns it red.

| Check | Green | Amber | Red | Who |
|---|---|---|---|---|
| Interface errors | Under 0.1% | 0.1% to 0.5% | Over 0.5%, or any error on a sequential queue | Technical lead |
| Scheduled jobs | All succeeded | Ran late | Failed or did not run | Technical lead |
| Overnight loads | No exceptions | Known cause | Unknown cause, or file missing | Data lead |
| Counts against baseline | All explained | | Any unexplained | Data lead |
| Report refreshes | All succeeded | One retry | Failed or disabled | Reporting lead |
| New tickets | Within forecast | Above forecast | Any new P1 | Support lead |

### Use One Tolerance Everywhere

The error rate is messages in error ÷ messages processed × 100, for each interface, each day. If 12 of 4,000 messages fail, the rate is 0.3 per cent: amber, and inside tolerance. Use the same limit in the health check, the exit criteria and every report.

Two cases need more care:

- **Sequential queues.** Any error is red, because one failed message holds up everything behind it.
- **Amber with a pattern.** In an invented example, one parts interface showed 0.4 per cent errors, all from one depot. Its new bin codes did not match the mapping. Errors in one place are a defect, even inside tolerance.

In Maximo and the suite, look in the Message Reprocessing application and the cron task history. In MRI Evolution, use the import and export logs and the job history of your release.

:::warn
**Reports fail quietly.** Power BI switches off a scheduled refresh after four failures in a row, or at once for errors such as expired credentials. It also pauses the refresh when nobody has visited the reports for two months. At cutover, move ownership to a monitored service account, enter the data source credentials again, and run one test refresh. Send failure notices to a group mailbox.
:::

### Meet for Fifteen Minutes, Then Write One Note

The stand-up follows the check and is for decisions, not status. Send a daily note at the same time every day: what was checked, what turned red, what was fixed, what is open, when the next update comes, and how to raise an issue.

Watch trends, not single days: open P1 and P2 incidents, “how do I” questions, Level 1 resolution, reopened tickets and the worst error rate. Group tickets by cause, not by symptom. If open issues are not falling by the end of week two, something structural is wrong. Take it to the steering group.

### Plan the First Month-End as an Event

:::fig steps
{"title":"A Month-End Without Surprises","alt":"Four steps for the first month-end: rehearse about one week before on month-to-date data; put a data health panel on each key report that should read zero; reconcile the platform, the reports and finance; and keep named people on hand through the close window.","items":[["play","Rehearse a week before, on month-to-date data"],["gauge","Add a data health panel that reads zero"],["scale","Reconcile platform, reports and finance"],["users","Keep named people on hand until close"]],"cols":4,"hot":1,"hotlabel":"Shows bad data early"}
:::

The health panel counts records with no target, an unknown site or an unknown category. See what happens without it in [a month-end report failure](/insights-scenario-month-end-report-failure).

## Decide Who Decides Before Day Two

At 08:00 on day two, a data fix is ready. If you only now ask who approves it, you are already late.

| Decision | Proposes | Decides |
|---|---|---|
| Pause an interface | Support lead | Service owner |
| Data fix under the agreed size | Analyst | Hypercare lead, reported at the next stand-up |
| Data fix above it | Hypercare lead | Service owner |
| Accept a known issue | Hypercare lead | Service owner |
| Extend hypercare | Hypercare lead | Steering group |

Agree the size before go-live, for example fewer than 50 records. Make each fix in the application or with its supported import tools. Direct SQL skips the business rules, so use it only with the vendor's agreement. Small or large, every fix follows the same lane:

:::fig chain
{"title":"The Emergency Lane: Faster, Not Looser","alt":"A chain of five boxes for an emergency change: evidence of what is wrong, a test on a copy, approval by the named decider, a backup of the affected records, and a log entry with a reconciliation. The approval box is highlighted. If the lane is quick, people use it; if it is slow, they are tempted to bypass it.","items":[["scan-search","Evidence","what is wrong"],["layers-2","Test","on a copy"],["user","Approval","by the named decider"],["archive","Backup","affected records"],["scale","Log","with a reconciliation"]],"key":2,"good":"**Quick lane.** People use it.","bad":"**Slow lane.** People are tempted to bypass it."}
:::

**A known issue** has four fields: impact, workaround, owner and review date. Without an owner and a date, it is a forgotten issue.

**Regulated settings** need their own route. In an invented laboratory, calibration dates came out a week late, because a tolerance setting had moved with the schedules. Quality assurance had to approve the fix, with evidence from before and after. Plan that route early.

## Let the Team Follow the Risk

| Role | Weeks 1 to 2 | Weeks 3 to 4 | Weeks 5 to 6 |
|---|---|---|---|
| Hypercare lead | Full time | Full time | Full time |
| Functional lead | Full time | Full time | Part time |
| Technical and integration lead | Full time | Full time | Part time |
| Data lead | Full time | Part time | On call |
| Reporting lead | Part time | Full time (month-end) | Part time |
| Steady-state support lead | Half time | Half time | Full time |

Keep the people who built the configuration and moved the data for at least the first two weeks. Questions about migrated data arrive fastest then. Give each role a named deputy. Book people in writing, or the next project phase may take them.

Before the end, close every open issue, accept it as a known issue, or transfer it with full notes. Update the runbooks and diagrams to match what went live. Let the support team handle live tickets under supervision. [Good Level 1 to Level 3 support](/insights-good-level-1-to-3-support) shows the next stage.

### Check the Vendor Terms in Writing

**MRI Evolution.** MRI's G-Cloud 15 service definition (January 2026) offers new clients early life support for a defined period. Agree its length in your contract. End-user training is outside the standard scope unless you add it by change control, because MRI trains your trainers. Without training, week one fills with “how do I” tickets. The cheapest answer is a trained super user on every site or shift.

**Leaving Maximo 7.6.1.x.** Base support ended on 30 September 2025, and the paid year of Extended Support ended in September 2026. Sustained Support is still possible for 7.6.1.3 or later, with a current subscription and an upgrade roadmap, but it brings no new defect or security fixes. Dual support under a suite licence ends on 30 April 2027.

If you traded perpetual licences for the suite, your right to use 7.6 ends that day too. Ask IBM in writing what that means for a read-only copy. Put hypercare, the old system's read-only date and its end of support on one plan.

## Ask Five Questions Before You Sign

:::fig hub
{"title":"Five Questions the Plan Must Answer","alt":"The hypercare plan is in the centre, with five questions around it: which month-end does it cover; who decides the exit; who approves a data fix at 08:00 on day two; which checks run every morning and what turns each red; and on which day the steady-state team starts to take live tickets under supervision.","center":["clipboard-check","Your hypercare plan"],"items":[["calendar","Which month-end?","the plan must cover one"],["flag","Who decides the exit?","and on what evidence"],["user-cog","Who approves a data fix?","at 08:00 on day two"],["activity","Which checks each morning?","and what turns each red"],["headphones","When does support start?","live tickets, under supervision"]]}
:::

If any answer is “later”, the plan is not ready. Also prevent processes without an owner, tickets all marked critical, meetings mistaken for control, and slow data fixes. See also [the six-week plan](/insights-scenario-hypercare-plan).

## Sources

- [Microsoft Learn, Dynamics 365 guide: transition to support operations](https://learn.microsoft.com/en-za/Dynamics365/guidance/implementation-guide/transition-to-support-operations)
- [Panorama Consulting Group, ERP hypercare checklist (2026)](https://www.panorama-consulting.com/erp-hypercare-checklist/)
- [MRI Software, MRI Evolution G-Cloud 15 service definition (January 2026)](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/709203/231765895062207-service-definition-document-2026-01-27-1906.pdf)
- Microsoft Learn, Power BI: [configure scheduled refresh](https://learn.microsoft.com/en-us/power-bi/connect-data/refresh-scheduled-refresh) and [data refresh](https://learn.microsoft.com/en-us/power-bi/connect-data/refresh-data)
- [IBM, end of support for Maximo Asset Management 7.6.1.x](https://www.ibm.com/support/pages/node/6570953)
- [IBM, dual support ending 30 April 2027](https://www.ibm.com/support/pages/node/7274656)
- [IBM, comparison of Extended and Sustained Support](https://www.ibm.com/support/pages/node/7008619)
