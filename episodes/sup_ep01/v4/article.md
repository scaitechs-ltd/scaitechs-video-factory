# What Good Level 1 to Level 3 Support Looks Like for IBM Maximo, Maximo Application Suite and MRI Evolution

*By Flavio Negri, Director and Chief Architect, SCAITECHS LTD. All examples are synthetic.*

A ticket costs about twenty-two dollars to handle at a service desk. The same ticket, passed to a vendor, costs about six hundred. Those are general IT support benchmarks from MetricNet, not prices for any CAFM or EAM service, but the ratio holds everywhere: every time a ticket changes hands, the cost goes up and the user waits longer. Good Level 1 to Level 3 support is the set of habits that sends each ticket to the right level the first time, with enough evidence that nobody has to ask again, and that turns each fix into something the service learns from.

This article follows one synthetic ticket through every level, shows what each level should have done, and ends with the measures and controls that keep a support service honest. It applies to IBM Maximo 7.6.1.x, Maximo Application Suite 9.2 and MRI Evolution alike; where the platforms differ, the difference is named.

## 1. The ticket that bounced

A synthetic regional airport runs its maintenance on a CAFM platform with a cost interface to finance. At quarter-end, finance reports that September's maintenance costs are 18 per cent below the platform's own figures. Nothing on any screen is red.

The ticket's journey:

| Step | Who handled it | What they did | Benchmark cost of the handling (US$) | Running total |
|---|---|---|---|---|
| 1 | Service desk | Logged "cost report wrong", sent to reporting | 22 | 22 |
| 2 | Reporting team | Checked the report: correct for the data it had. Sent back | 69 | 91 |
| 3 | Service desk | Asked the user again, sent to the application team | 22 | 113 |
| 4 | Application team | Checked the screens: fine. Suggested a vendor ticket | 69 | 182 |
| 5 | Vendor | Asked for logs and evidence the team did not have | 599 | 781 |
| 6 | Integration specialist | Found the cause in the finance interface on day 9 | 104 | 885 |

Benchmark costs per handling come from MetricNet's "economics of shift left" figures: about $22 at the service desk, $69 at desktop or Level 2 support, $104 at Level 3, $221 for field support and $599 at the vendor. HDI's write-up of the same research makes the key point: costs are additive. An escalated ticket pays for every level it touched.

Had the desk routed the ticket straight to the integration specialist with the right evidence, the cost would have been $22 + $104 = $126, about one seventh of $885, and the fix would have come more than a week sooner.

Nobody in the chain was careless. Each team checked its own component properly and found it working. The fault sat between the teams, in the interface, and nobody owned the space between them. That is the problem a support model exists to solve.

**What actually happened.** Finance closed several cost centres in mid-September. The next cost posting from the platform for one of those cost centres was rejected. The finance interface used a sequential outbound queue, so every posting behind the rejected one waited: eleven days before anyone noticed the shortfall, then nine more while the ticket bounced. The error had been visible all along in the platform's message reprocessing screen. No morning check looked at it.

## 2. Level 1: the first ten minutes

Everything later depends on what Level 1 captures in the first ten minutes.

### Impact, not description

| Weak ticket | Strong ticket |
|---|---|
| "Cost report is wrong." | "September maintenance costs in finance are 18% below the platform's own total; nothing has posted since 19 September. Board pack is due Friday. Finance closed some cost centres mid-September." |
| No record numbers | Three example work orders whose costs are missing in finance |
| "User says urgent" | Priority P2 with the reason: key deliverable failing on its due date |
| Routed to "reporting" | Routed to integration: data arrives in finance through an interface |

Three questions produce an impact statement every time: **who is affected, what can they not do, and by when does it matter?**

### The evidence pack

Collect once, attach to the ticket:

- record numbers (work orders, assets, tasks, purchase orders);
- the exact error, copied as text, not retyped;
- the time, site and the user's role;
- what changed recently: new sites, closed cost centres, new categories, releases, security changes.

The last item found the cause at the airport. "What changed recently?" is the cheapest diagnostic question in support.

### Classify by type, not only by priority

| Type | Route |
|---|---|
| Question ("how do I") | Knowledge article; resolve at Level 1 |
| Incident | Triage, priority, route by component |
| Data problem | Never fixed by hand at the desk; route by the process that wrote the data |
| Change request | Backlog with an owner, not the incident queue |

**The routing rule that beats all others:** if wrong data arrived through an interface or a load, the ticket goes to the integration specialist, not to whoever owns the screen where the data shows.

### Hand over a case file, not a phone number

Handovers are the weakest point in most support models. Three habits fix most of it:

1. One ticket reference for the life of the issue. No new tickets for the same problem.
2. A five-line summary at every handover: symptom; impact; evidence; what has been tried; what is being asked.
3. An owner the user can always see.

### How much should Level 1 resolve?

MetricNet's "percent resolved Level 1 capable" measures tickets resolved above Level 1 that Level 1 could have resolved. In its benchmark data (published by HDI in 2018) the average is 17.8 per cent, with a range from 2.7 to 35.1 per cent and a top quartile below 10.4 per cent. Desks with a strict single point of contact averaged 12.2 per cent; desks without one averaged 25.3 per cent. These are general IT figures and several years old, but the direction is clear: one front door roughly halves the waste.

The lever is a knowledge base written by the people who solve problems. A simple rule: **if the same question reaches Level 3 twice, the knowledge base has a gap.**

Doing all this costs a service desk about eight extra minutes a ticket. Set that against the nine days the airport ticket spent bouncing.

## 3. Level 2: reproduce, then change

Level 2 is where people who know how the application behaves take over.

| Area | IBM Maximo / Maximo Application Suite | MRI Evolution |
|---|---|---|
| Process flow | Workflow, escalations | Helpdesk and task flows |
| Organisation | Sites, organisations, security groups | Contracts and sites |
| Planning | Preventive maintenance generation, cron tasks | Schedules |
| Commitments | Service level agreements | Service levels |

### Three habits

**Reproduce before you change.** A change made in production "to see if it helps" is how one ticket becomes three. If the fault cannot be reproduced in test, write down what was tried; that is evidence too, pointing to production-only data, timing, or one user's settings.

**Fix through supported functions first.** Screens and configuration tools apply business rules and leave an audit trail. A direct database update is the exception and belongs to Level 3, under the controls in section 4.

**Know when to stop.** Agree hard escalation triggers in advance. A ticket goes up when:

- the data came from a load or an interface;
- nobody knows how many records are affected;
- the fix needs a script;
- it touches money, compliance or personal data.

Holding a ticket too long at Level 2 is one of the most expensive habits in support. Two of the airport ticket's nine days were exactly that.

### The test environment problem

Level 2 can only reproduce faults on a test system that looks like production. A test copy four months old cannot reproduce this month's problem. Agree a refresh cycle with the infrastructure team (monthly is a reasonable default for an active service), mask personal data in the copy, and record the copy date on the test system's login page so everybody knows how old it is.

## 4. Level 3: the cause, not the symptom

Level 3 finds root causes. They cluster in three places.

### Integration

Interfaces move work, assets, people and costs to and from finance, HR, stores and mobile systems.

- **Sequential queues** (in IBM Maximo's integration framework, for example) stop at the first message in error. Everything behind it waits. One red item is a big deal.
- **Continuous queues** keep processing, and errors pile up side by side, just as quietly.
- In IBM Maximo and Maximo Application Suite, messages in error are handled in the Message Reprocessing application. In MRI Evolution, check the import and export logs your release provides.

The tempting fix at the airport was to delete the stuck message to unblock the queue. That throws away a cost posting. The right fix:

1. Correct the one message (here, map the posting to the successor cost centre agreed with finance).
2. Reprocess it, and watch the backlog drain in order.
3. Reconcile totals per month between the platform and finance until the difference is zero.

| Month (synthetic, £k) | Platform | Finance before fix | Finance after drain |
|---|---|---|---|
| July | 612 | 612 | 612 |
| August | 598 | 598 | 598 |
| September | 641 | 526 | 641 |

The September gap of 115 is 18 per cent of 641, which is the shortfall finance reported. The cause explains the whole gap, so there is no second problem hiding.

### Database

Trace a bad record back to the process that created it, measure how far the damage spread, and only then correct. In IBM Maximo, electronic audit on the right objects and attributes records who or what changed a value and when; Bruno Portaluri's Maximo blog has a clear walk-through of setting it up. Check audit behaviour in your own release.

**Every correction to production data gets the same five controls, however urgent it feels:**

1. A written description of what is wrong, and who confirmed the correct values.
2. A tested, peer-reviewed script (or load) with a row-count check.
3. Approval from the service owner.
4. A backup of the affected rows.
5. A reconciliation afterwards that proves the fix did what it said, and nothing else.

### Reporting

A wrong figure may come from the query, a relationship, a parameter, a lookup or a refresh. Ask in order: did it refresh; is the row count plausible; does a direct count from the source match? Microsoft documents that Power BI deactivates a scheduled refresh after four consecutive failures (or at once for errors such as expired credentials) and emails the semantic model owner, and that you can add other recipients. Send those emails to a group mailbox someone reads; otherwise the report quietly shows old data.

### Two outputs, always

Level 3 delivers the fix and a short root cause note: symptom, cause, extent, fix, and a recommendation with an owner. At the airport the note found that finance closed cost centres with no check for open work orders. The recommendations were a closure check agreed with finance, and the queue's error count added to the daily health check. That note is what turns support from a cost into an improvement programme.

## 5. Priorities and the vendor line

### Priorities that mean something

| Priority | Definition | Example everyone recognises |
|---|---|---|
| P1 Critical | Service unusable for many users, or safety or compliance at immediate risk | Platform down; no work reaching engineers |
| P2 High | Key deliverable or process failing, no acceptable workaround | Month-end report wrong on its due date |
| P3 Medium | Limited impact, workaround exists | One site's screen slow |
| P4 Low | Cosmetic, questions, enhancements | Label misspelt |

Two rules. A priority may change as the impact becomes clear, with the reason written on the ticket. And "urgent" from a user is not a priority; it is a request to check the definition.

### What the vendor promises, and what it does not

- **MRI Evolution.** MRI's G-Cloud 15 service definition (January 2026) lists response targets of a live call for critical cases, 3 hours for serious and 6 hours for normal, and states that response time is not a resolution goal. Phone support runs 08:30 to 18:00 on weekdays, with cases logged at any time through the myMRI portal. Escalation runs from the helpdesk to a team leader, a support director and then the account manager. Build your own priorities and service levels around response, not fix, from the vendor.
- **IBM Maximo 7.6.1.x.** IBM ended regular base support on 30 September 2025. The one-year paid Extended Support that followed ended in September 2026. What remains is paid Sustained Support (up to five years from the end of base support), offered only to customers on 7.6.1.3 or later, current on subscription and support, with an upgrade roadmap. IBM's comparison of support levels shows that Sustained Support covers how-to questions, troubleshooting and access to existing fixes, but no new defect fixes and no new security fixes. So, on any 7.6.1.x release, assume no new vendor fixes: more Level 3 work lands on your own team, and the root cause note becomes your main defence against repeats. Confirm your own terms with IBM.

## 6. Measuring support that works

Ticket counts alone say very little. Four measures say a lot:

| Measure | Formula | Healthy trend |
|---|---|---|
| Repeat incidents | Incidents with a root cause already recorded in the period ÷ all incidents | Falling |
| Resolved at the first capable level | Tickets resolved above Level 1 that Level 1 could have resolved ÷ tickets resolved above Level 1 | Falling, towards 10% |
| Escalations returned | Escalations sent back for missing evidence ÷ escalations | Falling |
| Root cause actions completed | Actions closed on time ÷ actions due | Rising |

A falling number of repeat incidents is the clearest single sign that support is working.

### Worked example: what shift-left is worth

Say Levels 2 and 3 resolve 1,000 tickets a month, and 18 per cent of them (the benchmark average) could have been resolved at Level 1.

- Tickets that went too high: 1,000 × 18% = 180.
- Avoidable benchmark cost per ticket: $69 at the Level 2 rate. The desk's $22 is spent either way, because costs are additive.
- Monthly waste: 180 × $69 = $12,420, before counting the user's waiting time.

Bringing that 18 per cent down to the top-quartile 10 per cent would save 80 tickets × $69 = $5,520 a month. The mechanism is the knowledge loop: every root cause note becomes a knowledge article, the desk uses it, and the next ticket like it stops at Level 1.

### Copy-ready ticket templates

Paste these into your service desk tool as ticket templates, so the right habits are the easy ones.

**First line of every ticket (impact statement):**

```
[WHO] is affected: <users / sites / role>
[WHAT] they cannot do: <process or deliverable that is failing>
[BY WHEN] it matters: <date, time, event such as board pack or payroll>
[CHANGED] recently: <new sites, closed cost centres, new categories, releases, security changes, or "none known">
```

**Five-line handover summary (at every change of hands):**

```
Symptom:  <what the user sees, with record numbers>
Impact:   <who, what, by when; priority and the reason for it>
Evidence: <exact error text, time, site, role; attachments listed>
Tried:    <what has been checked or changed, by whom, with result>
Asking:   <the one thing the next level is asked to do>
```

**Data-fix control form (the five controls):**

```
1 Problem and correct values confirmed by: <name, role, date>
2 Script or load: <reference>  Tested on: <copy, date>  Peer reviewer: <name>  Expected rows: <n>
3 Approved by service owner: <name, date>
4 Backup of affected rows: <location, row count>
5 Reconciliation after the fix: <query or report, result, checked by>
```

### A test you can run this week

Pull the last ten tickets that reached Level 3. For each one, ask: could Level 1 have resolved it with the right article, or routed it correctly first time with the right evidence? The count is your baseline.

## Checklist

- Impact statement and evidence pack on every ticket (who, what, by when; records, exact error, time, site, role, recent changes).
- Tickets classified by type; data problems never fixed by hand at the desk.
- Routing rule: data from a process goes to the integration specialist.
- One ticket reference for life; five-line handover summary; visible owner.
- Test environment refreshed on an agreed cycle, with its copy date visible.
- Escalation triggers agreed in writing.
- Interface error lists and report refresh status on the daily health check.
- Five controls on every production data fix.
- A root cause note at the end of every Level 3 ticket, feeding the knowledge base.
- Vendor response targets and support status (including IBM Maximo 7.6.1.x: base and Extended Support both over; Sustained Support brings no new fixes) known and written into your own service levels.
- Four measures reported monthly.

## Downloadable template idea

**Support model starter kit (one workbook):** a ticket-type routing sheet (question, incident, data problem, change request, each with its route), the escalation-trigger card, the priority table with your own examples, the five-control data-fix form above, and a monthly tab that calculates the four measures and the shift-left value from ticket counts (tickets resolved above Level 1 × share that Level 1 could have resolved × cost of the extra handling).

## Diagrams for the illustrator

1. **Cost staircase (hero).** Five rungs labelled Service desk $22, Level 2 $69, Level 3 $104, Field $221, Vendor $599. A ticket card climbs; red return arrows show the bounces; a running total reaches $885. A second, green route jumps from rung one to the Level 3 rung and stops at $126.
2. **Sequential queue.** A single-file queue of cost postings; the first is red ("cost centre closed"); the rest are grey and frozen; a day counter reads 11 + 9.
3. **Reconciliation bars.** Paired bars for July to September, platform against finance; the September gap closes after the drain.
4. **Knowledge loop.** Level 3 fix → root cause note → knowledge article → service desk → next ticket stops at Level 1.

## Sources

- MetricNet figures as published by Giva, "Shift Left Analysis & How-To Guide" (posted 21 May 2021, updated 9 June 2026): https://www.givainc.com/blog/shift-left-analysis-how-to-guide-maximize-it-service-management-itsm-efficiency/
- HDI SupportWorld, Jeff Rumburg, "Metric of the Month: Percent Resolved Level 1 Capable" (February 2018, updated December 2018): https://www.thinkhdi.com/library/supportworld/2018/metric-of-month-percent-resolved-level-1-capable
- MRI Software, MRI Evolution G-Cloud 15 service definition (January 2026): https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/709203/231765895062207-service-definition-document-2026-01-27-1906.pdf
- IBM, "End of support for Maximo Asset Management 7.6.1.x" (support page node 6570953): https://www.ibm.com/support/pages/node/6570953
- IBM, comparison of Extended and Sustained Support (what each level includes): https://www.ibm.com/support/pages/node/7008619
- Microsoft Learn, "Configure scheduled refresh" and "Data refresh in Power BI": https://learn.microsoft.com/en-us/power-bi/connect-data/refresh-scheduled-refresh and https://learn.microsoft.com/en-us/power-bi/connect-data/refresh-data
- Bruno Portaluri, MaximoDev blog (electronic audit walk-through): https://maximodev.blogspot.com/

All web sources accessed 20 to 22 December 2026.

## Disclaimer

General information only, not professional advice. Every organisation, ticket, figure and timing in this article is synthetic. Benchmark figures are third-party general IT support figures and are not specific to any CAFM or EAM service. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice in this article, or for decisions based on it. Check vendor terms and behaviour against your own contracts, release and documentation. IBM Maximo and Maximo Application Suite are products of IBM; MRI Evolution is a product of MRI Software; Microsoft Power BI is a product of Microsoft. SCAITECHS LTD is independent and is not affiliated with or endorsed by MRI Software, IBM or Microsoft.
