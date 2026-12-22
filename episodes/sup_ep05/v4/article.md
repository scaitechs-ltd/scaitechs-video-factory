# Worked Example: A Six-Week Hypercare Plan After an MRI Evolution Go-Live

*By Flavio Negri, Director and Chief Architect, SCAITECHS LTD. Every organisation, person and figure is synthetic.*

In week two after Go-Live, engineers at five hospitals opened their task lists and found hundreds of maintenance jobs nobody expected: quarterly checks were arriving every three weeks. The migrated data had passed every check before Go-Live: every schedule was there, and the counts matched to the last record. What nobody had compared was when each schedule would next fall due.

This article is the execution diary of one synthetic hypercare, week by week, with numbers. The companion article, "Hypercare After a CAFM or EAM Go-Live: Design It Before You Need It", covers what to decide and sign beforehand; this one shows those decisions running. The two use the same four exit criteria and the same 0.5 per cent interface tolerance.

## The setting

| Item | Detail (synthetic) |
|---|---|
| Organisation | In-house estates team of a fictional private hospital group |
| Estate | 14 hospitals and 6 clinics, staffed around the clock |
| Platform | MRI Evolution; reporting in Microsoft Power BI |
| Migrated | 21,500 assets; 6,800 planned maintenance schedules; one year of task history; 160 engineers |
| Interfaces | Finance (orders and costs), HR (engineers, starters and leavers), specialist contractor portal (lifts, medical gases, water hygiene); about 3,000 messages a day in total |
| Training | Train-the-trainer; a named super user in every hospital |
| Go-Live | Monday, first working day of the month |

Going live on a Monday at the start of a month gave a full week of live running before the first weekend, and almost a month of live data before the first month-end.

## Exit criteria, signed three weeks before Go-Live

| # | Criterion | Measure |
|---|---|---|
| 1 | No open P1 or P2 | 10 consecutive working days |
| 2 | Interfaces within tolerance | Every interface at or under 0.5% errors, every working day, for 10 consecutive working days |
| 3 | First month-end | Issued on working day 3 (WD3); reconciled across MRI Evolution, Power BI and finance |
| 4 | Support team ready | Level 1 resolves at least 65% for 2 consecutive weeks; knowledge base and runbooks accepted in writing |

Deferred enhancements were out of scope, on a separate backlog with its own owner.

## The team, and how it changed

| Role | Weeks 1 to 2 | Weeks 3 to 4 | Weeks 5 to 6 | Person-days |
|---|---|---|---|---|
| Hypercare lead | 10 | 10 | 10 | 30 |
| Level 1 triage (two people) | 20 | 20 | 0 | 40 |
| Functional lead | 10 | 10 | 5 | 25 |
| Technical and integration lead | 10 | 10 | 5 | 25 |
| Data migration lead | 10 | 5 | 0 | 15 |
| Reporting lead | 5 | 10 | 5 | 20 |
| Steady-state support lead | 5 | 5 | 10 | 20 |
| **Total** | **70** | **70** | **35** | **175** |

An illustrative budget, not a quote or benchmark. The shape matters more than the total: the reporting lead peaks in weeks three and four, when the rehearsal and the second dry run do the heavy work, so the real month-end in week five needs only part of their time; the build team ramps down after it; the steady-state lead is there from day one at half time and full time for the last fortnight. The data migration lead stayed for the first fortnight because migrated-data questions arrive fastest then, and only the person who wrote the mappings can answer them in minutes.

## Two checks a day

Hospitals do not stop at five, so the plan had two checks.

### 07:30, before day staff arrive

| Check | Green | Red |
|---|---|---|
| Interface error rate, per interface | At or under 0.5% (under 0.1% green, 0.1% to 0.5% amber, as in the design article; amber with a pattern is still a ticket) | Over 0.5%, or any error on a sequential queue |
| Scheduled jobs, including maintenance generation | All ran | Any failed or did not run |
| Counts against the cutover baseline | All movement explained | Any unexplained movement |
| Power BI scheduled refresh | Succeeded | Failed or disabled |
| New tickets against forecast | Within forecast | Above forecast, or any P1 |
| Contractor portal sync | Synced, no rejects | Any rejected task |

Every red became a ticket. Written thresholds meant nobody had to make a judgement call alone at 07:30. The baseline counts were captured the weekend before Go-Live with the same queries the check runs.

### 19:30, before the night shift

Interfaces, scheduled jobs, and any urgent task waiting for night-shift engineers. Ten minutes, run by the technical lead's deputy.

### The refresh nobody watched

Power BI deactivates a scheduled refresh after four consecutive failures and emails the semantic model owner. Here the owner was a project account whose mailbox nobody read. The team checked refresh history directly every morning, and moving dataset ownership to a monitored service account became a handover action.

## A day in week one

Thursday, day four:

| Time | What happened |
|---|---|
| 07:30 | Check: three leavers rejected by the HR feed (date format). Ticket raised before any user noticed |
| 09:00 | Stand-up, 15 minutes, decisions only |
| 10:30 | Mapping fix approved and applied; the three messages reprocessed |
| 13:30 | Drop-in session for the helpdesk team |
| 16:30 | Daily note issued |
| 17:00 | Steady-state lead reviews the day's tickets |

**The daily note** fits on one screen: what was checked; what turned red; what was fixed; what is still open, with owners; when the next update is; how to raise an issue.

**Week one in numbers:** 92 tickets, of which 53 (58 per cent) were "how do I" questions. MRI's standard approach is train-the-trainer with end-user training outside the standard scope, so this was expected and planned for. The knowledge base grew from 14 articles to 29 because every repeated question became an article the same day. The super users answered most questions on the spot and sent the rest in as clean tickets.

### The standing approval rule

On day three the service owner agreed: data fixes under 50 records, with a tested script and a backup, may be approved by the hypercare lead and reported at the next stand-up; 50 records or more go to the service owner. Both still need a reconciliation. It moved control to where the risk is, and stopped three-record fixes waiting a day for a signature. The design article says to agree this before Go-Live; here it took until day three, which became a lesson.

## Week two: causes, not tickets

The team stopped working tickets one at a time and grouped them by cause:

| Cause | Tickets | Fix |
|---|---|---|
| Slow task searches | 11 | An unfiltered default query replaced by a filtered saved query, for everyone at once |
| Administrator rights left over from testing | 2 (found in a security review) | Rights removed from nine accounts the same day |
| Three tasks causing most "how do I" calls | 19 | Drop-in sessions refocused on those three tasks |
| Contractor portal rejecting long descriptions | 6 | Known issue KI-07 (below) |

New tickets fell to 58 for the week. The fall came from removing causes, not from closing tickets faster.

**Known issue KI-07.** The contractor portal rejected task descriptions over 500 characters, about three tasks a week. Workaround: the helpdesk shortens the text and adds a note. Owner: integration lead. A portal change was requested; review monthly. Lesson: ask interface partners for their field limits during design.

## The frequency problem

Then the engineers at five hospitals called about their task lists.

**What happened.** In the legacy system those five hospitals had used, the frequency field held a number, and the unit (months) was implied by the schedule type. The MRI Evolution import template has a separate unit column. For those schedules it was left blank, and the load defaulted it to weeks. Every three months became every three weeks.

| Measure | Value |
|---|---|
| Schedules affected | 1,120 |
| Hospitals | 5 |
| Visits a year per schedule | 4 became about 17 (52 ÷ 3) |
| Effect | Several hundred extra tasks in the first fortnight |

**Why the cutover reconciliation missed it.** It counted schedules, and the count was right: 6,800 in, 6,800 loaded. It never compared next-due dates.

### The behaviour check

Take each migrated schedule, compare its next-due date in the old system with the first due date the new system generates, and flag any difference of more than a few days. Run on a staging copy that holds both, read-only:

```sql
-- SQL SERVER (illustrative staging tables)
SELECT m.schedule_ref,
       o.next_due        AS old_next_due,
       n.first_generated AS new_first_due,
       DATEDIFF(day, o.next_due, n.first_generated) AS diff_days
FROM   stage.schedule_map m
JOIN   stage.old_schedule o ON o.schedule_ref = m.old_ref
JOIN   stage.new_schedule n ON n.schedule_ref = m.new_ref
WHERE  ABS(DATEDIFF(day, o.next_due, n.first_generated)) > 7
ORDER BY ABS(DATEDIFF(day, o.next_due, n.first_generated)) DESC;
```

| Engine | Difference in days |
|---|---|
| SQL SERVER | `DATEDIFF(day, o.next_due, n.first_generated)` |
| ORACLE | `n.first_generated - o.next_due` (DATE columns; use `CAST(... AS DATE)` for TIMESTAMP) |
| DB2 | `DAYS(n.first_generated) - DAYS(o.next_due)` |

Run before Go-Live, this would have flagged all 1,120 schedules. Comparing a sample of 50 takes an afternoon; the full set takes a query.

### The fix

1. One scripted correction for all 1,120 schedules (unit set to months).
2. Tested on a copy.
3. Approved by the service owner (well over the 50-record threshold).
4. Next-due dates checked against the old system for a sample of 50.
5. The extra tasks cancelled with a recorded reason, and the engineers' task lists confirmed with the super users.

### Five whys, short version

The schedules generated four times too often because the unit defaulted to weeks; the unit was blank because the template column was optional; the mapping specification never mentioned units; the test migration used a sample from a different legacy system, where units were explicit; and the reconciliation counted records without comparing dates.

### Reconcile behaviour, not just counts

| Object | Count check | Behaviour check |
|---|---|---|
| Planned maintenance | Schedules migrated | Next-due dates match |
| Costs | Cost lines migrated | Open balances match |
| Service levels | Open jobs migrated | Due times on open jobs match |

A count that matches only proves that the records arrived.

## Weeks three to five: rehearse, then close

**Week three: rehearsal.** The full Power BI estates pack, run on month-to-date data. It found two real problems: one clinic missing from the hospital breakdown (a site-to-hospital mapping not updated), and a cost measure that double-counted tasks with two cost lines. Both were fixed and re-tested by Friday. The team also rehearsed the three-way reconciliation itself. A rehearsal in week three gives more than a week to fix structural problems calmly; without it, they surface on WD3 with everyone waiting.

**Week four: fixes and a second dry run.** A deliberately quiet week: the rehearsal fixes were closed, the three-way reconciliation was run a second time, and the steady-state lead began shadowing every ticket.

**Week five: the real month-end.** With Go-Live on Monday the 1st of a 30-day month, the month closed on the Tuesday of week five and WD3 fell on the Friday.

- Final refresh after the overnight extract, once supervisors had closed approvals.
- Data health panel green.
- Task counts and costs reconciled three ways: MRI Evolution, Power BI and finance. One late purchase order explained the only difference.
- The pack went out on WD3, the Friday of week five. Because the reconciliation had been rehearsed twice, it took an hour, not a morning.

## Weeks five and six: handover and exit

From week five, the steady-state team handled every new ticket under supervision and ran both daily checks. They reviewed the runbooks and rewrote two sections in their own words.

### Six weeks in numbers

| Measure | Wk 1 | Wk 2 | Wk 3 | Wk 4 | Wk 5 | Wk 6 |
|---|---|---|---|---|---|---|
| New tickets | 92 | 58 | 37 | 26 | 15 | 8 |
| Resolved at Level 1 | 45% | 53% | 60% | 64% | 68% | 71% |
| Interface error rate, average day | 0.9% | 0.5% | 0.25% | 0.15% | 0.08% | 0.06% |
| Interface error rate, worst day | 1.3% | 0.7% | 0.4% | 0.3% | 0.2% | 0.15% |
| Knowledge articles | 29 | 35 | 38 | 40 | 42 | 44 |

New tickets fell steadily with no month-end bump, which suggests the rehearsal worked. Level 1 resolution rose with the knowledge base: the clearest sign that knowledge was moving from the build team into the service. The worst interface day was inside the 0.5 per cent tolerance from week three onwards.

### The exit meeting, Thursday of week six

| Criterion | Evidence | Met |
|---|---|---|
| No open P1 or P2 for 10 working days | Last P2 closed on day 19; days 20 to 29 clear by the Thursday of week 6 | Yes |
| Interfaces within 0.5% for 10 working days | Worst day in weeks 5 and 6 was 0.2%; no red day since week 2 | Yes |
| First month-end issued and reconciled | Issued WD3; three-way reconciliation, one difference explained | Yes |
| Support team ready | Level 1 at 68% and 71% in weeks 5 and 6; 44 articles and 3 runbooks accepted by the steady-state lead | Yes |

Exit was confirmed on the Thursday, and hypercare closed on Friday afternoon, provided no new P1 or P2 arrived. None did.

### The exit evidence pack

- The signed exit table, with links to the evidence above.
- Known issues, each with impact, workaround, owner and review date (KI-07 included).
- Runbooks: daily checks, interface reprocessing, month-end.
- Cutover baselines and the month-end reconciliation pack.
- A change log of every production change made in hypercare.
- The recommendations backlog.
- Confirmation that Power BI datasets and scheduled jobs are owned by monitored service accounts.

Every open issue was fixed, accepted with a workaround and an owner, or transferred with notes. A known issue without an owner and a review date is a problem that has been forgotten politely.

## Six lessons, each with a destination

| # | Lesson | Came from | Goes into |
|---|---|---|---|
| 1 | Reconcile behaviour (next-due dates, open balances, due times), not just counts | Frequency problem | Migration checklist |
| 2 | Agree the standing fix rule before Go-Live | Week one, day three | Hypercare plan template |
| 3 | Monitored service accounts own datasets and jobs from cutover | Refresh owner mailbox | Cutover checklist |
| 4 | Ask interface partners for their field limits during design | KI-07 | Integration design checklist |
| 5 | Rehearse month-end on month-to-date data in week three | Missing clinic, double count | Hypercare plan template |
| 6 | Remove administrator rights left from testing before Go-Live | Week-two security review | Cutover checklist |

None of these lessons is new. The value is in writing them into templates, so the next Go-Live starts with them instead of rediscovering them.

## Adapting the plan

Know your organisation's own clock and make the plan follow it:

- **24/7 estates (as here):** two checks a day, and a night-shift contact on the rota.
- **Schools and colleges:** treat the first week of term, not the Go-Live date, as week one.
- **Leisure and visitor sites:** run the morning check before opening, for example at 06:00, so inspections have synced before the gates open.
- **Moving from IBM Maximo 7.6.1.x:** IBM's base support ended on 30 September 2025 and the one-year paid Extended Support ended in September 2026; Sustained Support brings no new fixes. Plan the old system's read-only period and the end of its support contract as part of the same timeline.

## Checklist

- Exit criteria signed before Go-Live; same tolerance in the check, the criteria and the reports.
- Team shaped to the risk; data lead kept for the first fortnight; steady-state lead from day one.
- Morning check with written green and red; evening check where the business runs 24/7.
- Daily note and a 15-minute stand-up focused on decisions.
- Standing rule for small fixes agreed before Go-Live.
- Week two: group tickets by cause.
- Behaviour checks on migrated data before and after Go-Live.
- Month-end rehearsal in week three; three-way reconciliation rehearsed.
- Exit on evidence, with an evidence pack and owned known issues.

## Downloadable template idea

**Six-week hypercare workbook:** the effort budget by role and fortnight (totals calculate); a weekly metrics tab with the five series from "Six weeks in numbers" that draws the trend charts and marks the 0.5% line; the day-in-week-one timetable; the behaviour-check query with a results tab that flags differences over seven days; the known-issues register; and the exit evidence pack as a checklist with a link column for each item.

## Diagrams for the illustrator

1. **Six-week dashboard (hero).** Four small line charts (tickets, Level 1 resolution, worst-day interface error rate with the 0.5% line, knowledge articles) drawing week by week towards an exit gate whose four lamps turn green.
2. **Every three months became every three weeks.** The number 3 stays; the unit flips from months to weeks; a calendar fills with four times the visits.
3. **A day in week one.** A clock face with six stops from 07:30 to 17:00.
4. **Count versus behaviour.** Two panels: "6,800 = 6,800" with a green tick; next-due dates drifting apart in red.

## Sources

- MRI Software, MRI Evolution G-Cloud 15 service definition (January 2026: train-the-trainer, end-user training outside standard scope, import templates, early life support): https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/709203/231765895062207-service-definition-document-2026-01-27-1906.pdf
- Microsoft Learn, "Configure scheduled refresh" (four consecutive failures): https://learn.microsoft.com/en-us/power-bi/connect-data/refresh-scheduled-refresh
- Microsoft Learn, Dynamics 365 Implementation Guide, "Transition to support operations" (exit criteria examples): https://learn.microsoft.com/en-za/Dynamics365/guidance/implementation-guide/transition-to-support-operations
- Panorama Consulting Group, "ERP Hypercare Checklist" (2026): https://www.panorama-consulting.com/erp-hypercare-checklist/
- IBM, "End of support for Maximo Asset Management 7.6.1.x": https://www.ibm.com/support/pages/node/6570953
- IBM, comparison of Extended and Sustained Support: https://www.ibm.com/support/pages/node/7008619

All web sources accessed 20 to 22 December 2026.

## Disclaimer

General information only, not professional advice. Every organisation, hospital, person, ticket and figure in this article is synthetic, and the effort figures are illustrative, not a quote or benchmark. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice in this article, or for decisions based on it. Test any query against your own data and release. MRI Evolution is a product of MRI Software; Microsoft Power BI and SQL SERVER are products of Microsoft; ORACLE is a product of Oracle; IBM Maximo and DB2 are products of IBM. SCAITECHS LTD is independent and is not affiliated with or endorsed by MRI Software, Microsoft, Oracle or IBM.
