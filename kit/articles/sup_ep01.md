---
title: What Good Level 1 to Level 3 Support Looks Like
lead: Send each support ticket to the right level the first time, with evidence that nobody has to ask for again. You get routing rules, escalation triggers, ready-made ticket templates and four measures, for IBM Maximo 7.6.1.x, Maximo Application Suite 9.2 and MRI Evolution.
theme: other
photo: plant
---
## Every Extra Handover Costs Money and Time

Support has three levels. Level 1 is the service desk. Level 2 knows how the application behaves. Level 3 finds root causes in integrations, databases and reports. Behind them stands the vendor.

:::fig bars
{"title":"Cost of Handling One Ticket, by Level","alt":"Bar chart of benchmark cost for one ticket at each level, in US dollars: service desk 22, Level 2 support 69, Level 3 support 104, field support 221, vendor 599. Costs add up when a ticket passes through several levels.","items":[["Service desk",22,"$22",false],["Level 2",69,"$69",false],["Level 3",104,"$104",false],["Field support",221,"$221",false],["Vendor",599,"$599",true]],"why":"Costs add up: a ticket pays for every level it touches.","note":"General IT support benchmarks from MetricNet, not prices for a CAFM or EAM service."}
:::

The figures come from general IT support. For facilities systems (CAFM) and asset systems (EAM), the lesson is the same: each change of hands costs more and makes the user wait longer.

## Follow One Ticket That Bounced

This example is invented. A large site runs its maintenance on a platform that sends costs to finance. At quarter-end, finance reports that September's maintenance costs are 18 per cent below the platform's own figure. No screen shows an error.

| Step | Who | What they did | Cost (US$) | Total |
|---|---|---|---|---|
| 1 | Service desk | Logged "cost report wrong", sent it to reporting | 22 | 22 |
| 2 | Reporting | Report correct for its data. Sent it back | 69 | 91 |
| 3 | Service desk | Asked the user again, sent it to the application team | 22 | 113 |
| 4 | Application team | Screens fine. Suggested a vendor ticket | 69 | 182 |
| 5 | Vendor | Asked for logs the team did not have | 599 | 781 |
| 6 | Integration specialist | Found the cause in the interface on day 9 | 104 | 885 |

With good evidence, the desk could have sent the ticket straight to the integration specialist. The cost would have been $22 + $104 = **$126**, about one seventh of $885. The fix would have come more than a week sooner.

Nobody was careless. Each team checked its own part and found it working. The fault was in the interface between the teams, and nobody owned that space.

:::case
{"title":"Eleven Quiet Days, Then Nine Loud Ones","what":"Finance closed several cost centres in mid-September. The platform's next posting to one of them was rejected.","why":"The outbound queue was sequential, so every later posting waited. It took eleven days to notice the gap, and nine more while the ticket bounced.","fix":"The error was visible all along in the message reprocessing screen. That screen is now part of the morning check."}
:::

## Level 1: Make the First Ten Minutes Count

Everything later depends on what Level 1 records in the first ten minutes. A description is not enough. Write the **impact**: who is affected, what can they not do, and by when does it matter?

:::fig change
{"title":"The Same Problem as a Weak and a Strong Ticket","alt":"Four pairs compare a weak ticket with a strong one. The text cost report is wrong becomes September costs are 18 percent low in finance, with nothing posted since 19 September. No record numbers becomes three example work orders. User says urgent becomes P2 with a reason: the board pack is due Friday. Routed to reporting becomes routed to integration.","left":"Weak ticket","right":"Strong ticket","rows":[["message-circle","“Cost report is wrong”","target","“September costs 18% low in finance, no posting since the 19th”"],["x","No record numbers","list-checks","Three example work orders"],["bell","“User says urgent”","flag","P2: the board pack is due Friday"],["chart-column","Sent to reporting","plug","Sent to integration"]]}
:::

Collect the evidence once and attach it to the ticket:

:::checklist
{"title":"The evidence pack","items":[["key","Record numbers: work orders, assets, tasks, purchase orders"],["triangle-alert","The exact error, copied as text and not retyped"],["clock","The time, the site and the user's role"],["refresh-cw","What changed recently: sites, cost centres, categories, releases, security"]]}
:::

“What changed recently?” is the cheapest question in support. In the example, it would have pointed straight to the cause.

### Sort by Type Before Priority

| Type | Route |
|---|---|
| Question ("how do I?") | Knowledge article, closed at Level 1 |
| Incident | Set the priority, then route by component |
| Data problem | Route by the process that wrote the data |
| Change request | A backlog with an owner, not the incident queue |

:::warn
**Never fix a data problem by hand at the desk.** If wrong data came through an interface or a load, send the ticket to the integration specialist, not to the owner of the screen that shows it.
:::

### Hand Over a Case File

Handovers are the weakest point in most support models. Three habits help. Keep one ticket reference for the life of the issue. Write a five-line summary at every handover. Show the user an owner at all times, and say when they will next hear.

### Close More at the First Level

How many tickets go higher than they need to? HDI published MetricNet's benchmark in 2018. On average, Level 1 could have resolved 17.8 per cent of the tickets that were resolved above it. The range was 2.7 to 35.1 per cent, and the best quarter of desks stayed below 10.4 per cent.

Desks with a strict single point of contact averaged 12.2 per cent. Desks without one averaged 25.3 per cent. These are general IT figures and several years old, but the direction is clear: one front door roughly halves the waste.

The tool for this is a knowledge base, written by the people who solve problems. If the same question reaches Level 3 twice, the knowledge base has a gap. All of this costs the desk about eight extra minutes a ticket. Compare that with nine days of bouncing.

## Level 2: Reproduce the Fault, Then Change

Level 2 people know how the application behaves. Their field looks different on each platform:

| Area | Maximo and the suite | MRI Evolution |
|---|---|---|
| Process flow | Workflow, escalations | Helpdesk and task flows |
| Organisation | Sites, organisations, security groups | Contracts and sites |
| Planning | Preventive maintenance, cron tasks | Schedules |
| Commitments | Service level agreements | Service levels |

**Reproduce before you change.** A change made in production “to see if it helps” turns one ticket into three. If you cannot reproduce the fault in test, write down what you tried. That is evidence too. It points to production-only data, to timing, or to one user's settings.

**Use supported functions first.** Screens and configuration tools apply the business rules, and they can leave an audit trail where auditing is switched on. A direct database update is the last resort, and it belongs to Level 3. It skips the business rules and can put your support at risk, so check with the vendor first, and test it on a copy.

**Know when to stop.** Holding a ticket too long is one of the most expensive habits in support. In the example, it used two of the nine days. Agree the triggers in writing, in advance.

:::fig quad
{"title":"Four Triggers That Send a Ticket to Level 3","alt":"Four hard escalation triggers from Level 2 to Level 3: the data came from a load or an interface; nobody knows how many records are affected; the fix needs a script; the ticket touches money, compliance or personal data.","bg":"theme","items":[["plug","Data from outside","It came from a load or an interface","blue"],["message-circle-question-mark","Unknown extent","Nobody knows how many records","purple"],["file-code","Script needed","Screens cannot fix it","coral"],["shield","Sensitive area","Money, compliance or personal data","red"]]}
:::

:::tip
**Keep the test system fresh.** A copy that is four months old cannot reproduce this month's problem. Monthly is a reasonable default for an active service. Before you start the refreshed system, switch off its live interfaces, emails and scheduled jobs, so that it cannot send real postings.

Mask personal data, and show the copy date on the login page.
:::

## Level 3: Fix the Cause, Not the Symptom

Root causes cluster in three places: integration, database and reporting.

### Integration: Repair the Message, Keep the Queue

An interface sends messages through a queue. A **sequential** queue, as in Maximo's integration framework, stops at the first message in error, and everything behind it waits. One red item is a big problem. A **continuous** queue keeps going, and its errors pile up just as quietly.

In Maximo and Maximo Application Suite, use the Message Reprocessing application. In MRI Evolution, check the import and export logs that your release provides.

:::warn
Do not delete the stuck message to free the queue. In the example, that would throw away a cost posting. Reprocess with care, so that finance does not receive the same posting twice.
:::

:::fig steps
{"title":"The Right Way to Clear a Stuck Queue","alt":"Four steps: correct the one message in error, here by mapping it to the new cost centre agreed with finance; reprocess it; watch the backlog drain in order; and reconcile monthly totals between the platform and finance until the difference is zero.","items":[["pencil","Correct the one message"],["play","Reprocess it"],["list-checks","Watch the backlog drain in order"],["scale","Reconcile until the difference is zero"]],"cols":4}
:::

Reconciliation proves the fix. These invented figures are in thousands of pounds:

| Month | Platform | Finance before | Finance after |
|---|---|---|---|
| July | 612 | 612 | 612 |
| August | 598 | 598 | 598 |
| September | 641 | 526 | 641 |

The September gap of 115 is 18 per cent of 641, exactly what finance reported. The cause explains the whole gap, so no second problem is hiding.

### Database: Five Controls on Every Correction

Trace the bad record back to the process that created it. Measure how far the damage spread. Only then correct it. In Maximo, electronic audit records who or what changed a value, and when. You must switch it on for the right objects and attributes before the problem happens. It does not see earlier changes, or changes made directly in the database with SQL.

Bruno Portaluri's MaximoDev blog explains the setup clearly. Check how audit behaves in your release.

:::checklist
{"title":"Five controls, however urgent it feels","items":[["file-text","A written description, and who confirmed the correct values"],["scan-search","A tested, peer-reviewed script or load with a row-count check"],["circle-check","Approval from the service owner"],["archive","A backup of the affected rows"],["scale","A reconciliation that proves the fix did this and nothing else"]]}
:::

### Reporting: Ask Three Questions in Order

A wrong figure can come from a query, a relationship, a parameter, a lookup or a refresh. Ask in this order. Did it refresh? Is the row count plausible? Does a direct count from the source match?

Power BI switches off a scheduled refresh after four failures in a row, or at once for errors such as expired credentials. It then emails the owner of the semantic model (the data behind the report). You can add other recipients, so use a group mailbox that someone reads. Otherwise, the report quietly shows old data.

### Always Deliver a Fix and a Note

The root cause note is short: symptom, cause, extent, fix, and a recommendation with an owner. In the example, finance had closed cost centres without checking for open work orders. The note recommended a closure check, and a daily check of the queue's error count.

:::fig chain
{"title":"The Loop That Stops the Next Ticket","alt":"A loop of four boxes: a Level 3 fix produces a root cause note, the note becomes a knowledge article, and the service desk uses the article so that the next ticket like it stops at Level 1.","items":[["wrench","Level 3 fix","the cause is solved"],["file-text","Root cause note","short, with an owner"],["book-open","Knowledge article","in plain words"],["headphones","Service desk","closes the next one"]],"key":1,"loop":"The next ticket like it stops at Level 1"}
:::

## Priorities Need Examples Everyone Recognises

| Priority | Definition | Example |
|---|---|---|
| P1 Critical | Unusable for many users, or safety or compliance at immediate risk | No work reaches engineers |
| P2 High | Key deliverable or process fails, no acceptable workaround | Month-end report wrong on its due date |
| P3 Medium | Limited impact, workaround exists | One site's screen is slow |
| P4 Low | Cosmetic faults, questions, enhancements | A misspelt label |

A priority may change when the impact becomes clear. Write the reason on the ticket. “Urgent” from a user is not a priority. It is a request to check the definition.

## Know What the Vendor Really Promises

**MRI Evolution.** The G-Cloud 15 service definition (January 2026) gives response targets: a live call for critical cases, 3 hours for serious and 6 hours for normal. It states that response time is not a resolution goal. Phone support runs from 08:30 to 18:00 on weekdays, and the myMRI portal takes cases at any time. Escalation goes from the helpdesk to a team leader, a support director and then the account manager.

**IBM Maximo 7.6.1.x.** The main support periods are over:

:::fig matrix
{"title":"Support for Maximo 7.6.1.x at a Glance","alt":"Three support stages for Maximo 7.6.1.x compared. Base support ended on 30 September 2025. Extended Support, one paid year, ended in September 2026. Sustained Support is paid and can run up to five years from the end of base support; it gives how-to help, troubleshooting and existing fixes, but no new defect fixes and no new security fixes.","heads":["Base support","Extended Support","Sustained Support"],"rows":[{"icon":"calendar","label":"Status","color":"blue","cells":["Ended 30 September 2025","Ended September 2026","Up to five years from the end of base support"]},{"icon":"key","label":"Terms","color":"purple","cells":["Regular support","Paid, one year","Paid, with conditions"]},{"icon":"wrench","label":"New fixes today","color":"coral","cells":["No","No","No new defect or security fixes"]}]}
:::

IBM offers Sustained Support only to customers on 7.6.1.3 or later who are current on subscription and support and have an upgrade roadmap. It covers how-to questions, troubleshooting and access to existing fixes.

:::warn
On any 7.6.1.x release, **assume no new vendor fixes.** More Level 3 work falls on your own team, and the root cause note is your main defence against repeats. Confirm your own terms with IBM.
:::

With either vendor, plan your own service levels around the vendor's response, not its fix.

## Four Measures Show Whether Support Works

Ticket counts alone say very little. Report these four every month:

| Measure | Formula | Healthy trend |
|---|---|---|
| Repeat incidents | Incidents with a root cause already recorded in the period ÷ all incidents | Falling |
| Resolved too high | Tickets Level 1 could have resolved ÷ tickets resolved above Level 1 | Falling, towards 10% |
| Escalations returned | Sent back for missing evidence ÷ escalations | Falling |
| Root cause actions | Closed on time ÷ due | Rising |

A falling number of repeat incidents is the clearest single sign of good support.

### Calculate What You Can Save

Say that Levels 2 and 3 resolve 1,000 tickets a month, and Level 1 could have resolved 18 per cent of them. That is 180 tickets. Each one adds a Level 2 handling cost of $69 that was not needed. The desk's $22 is spent either way, because costs add up.

The waste is 180 × $69 = **$12,420 a month**, before you count waiting time. Reducing the share to 10 per cent saves 80 × $69 = **$5,520 a month**.

## Copy These Three Templates

Paste them into your service desk tool, so that the right habits are the easy ones.

Impact statement, at the top of every ticket:

```
[WHO] is affected: <users / sites / role>
[WHAT] they cannot do: <process or deliverable that is failing>
[BY WHEN] it matters: <date, time, event such as board pack or payroll>
[CHANGED] recently: <new sites, closed cost centres, new categories,
                     releases, security changes, or "none known">
```

Five-line summary, at every handover:

```
Symptom:  <what the user sees, with record numbers>
Impact:   <who, what, by when; priority and the reason for it>
Evidence: <exact error text, time, site, role; attachments listed>
Tried:    <what has been checked or changed, by whom, with result>
Asking:   <the one thing the next level is asked to do>
```

Control form, for every data fix:

```
1 Problem and correct values confirmed by: <name, role, date>
2 Script or load: <reference>  Tested on: <copy, date>
  Peer reviewer: <name>  Expected rows: <n>
3 Approved by service owner: <name, date>
4 Backup of affected rows: <location, row count>
5 Reconciliation after the fix: <query or report, result, checked by>
```

## Start With Your Last Ten Tickets

Take the last ten tickets that reached Level 3. For each one, ask two questions. Could Level 1 have closed it with the right article? Could Level 1 have routed it correctly the first time, with the right evidence? The count is your baseline.

:::checklist
{"items":[["target","Impact statement and evidence pack on every ticket"],["route","Routing by ticket type, and escalation triggers in writing"],["user","One reference, one five-line summary, one visible owner"],["calendar-check","Test system refreshed on an agreed cycle"],["activity","Interface errors and report refreshes in the daily health check"],["shield-check","Five controls on every production data fix"],["file-text","A root cause note after every Level 3 ticket"],["chart-line","Vendor terms in your service levels, four measures every month"]]}
:::

## Sources

Web sources were checked from 20 to 22 December 2026.

- [Giva, shift left analysis and how-to guide (MetricNet cost figures)](https://www.givainc.com/blog/shift-left-analysis-how-to-guide-maximize-it-service-management-itsm-efficiency/)
- [HDI SupportWorld, Jeff Rumburg, percent resolved Level 1 capable (2018)](https://www.thinkhdi.com/library/supportworld/2018/metric-of-month-percent-resolved-level-1-capable)
- [MRI Software, MRI Evolution G-Cloud 15 service definition (January 2026)](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/709203/231765895062207-service-definition-document-2026-01-27-1906.pdf)
- [IBM, end of support for Maximo Asset Management 7.6.1.x](https://www.ibm.com/support/pages/node/6570953)
- [IBM, comparison of Extended and Sustained Support](https://www.ibm.com/support/pages/node/7008619)
- [Microsoft Learn, configure scheduled refresh](https://learn.microsoft.com/en-us/power-bi/connect-data/refresh-scheduled-refresh)
- [Microsoft Learn, data refresh in Power BI](https://learn.microsoft.com/en-us/power-bi/connect-data/refresh-data)
- [Bruno Portaluri, MaximoDev blog](https://maximodev.blogspot.com/)
