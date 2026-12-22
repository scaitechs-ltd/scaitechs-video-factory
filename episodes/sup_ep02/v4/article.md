# Hypercare After a CAFM or EAM Go-Live: Design It Before You Need It

*By Flavio Negri, Director and Chief Architect, SCAITECHS LTD. All examples are synthetic.*

Week seven after Go-Live. The hypercare budget ran out on Friday, the build team moved to another project on Monday, three P2 incidents are still open, and in the steering meeting someone asks whether the organisation is out of hypercare. Nobody can answer, because nobody wrote down what "out" means.

Hypercare fails in the planning, not in the weeks themselves. This article covers what to decide, write down and sign before Go-Live: what hypercare is for, exit criteria that can be scored, cutover baselines, a morning health check with one consistent tolerance, decision rights, people and vendor terms, and five questions to ask before signing the plan. The worked six-week plan later in this series shows these decisions running week by week; this article is the design.

It applies to a move onto MRI Evolution, an upgrade from IBM Maximo 7.6.1.x to Maximo Application Suite 9.2, or any CAFM or EAM platform change.

## 1. What hypercare is for

Testing proves a system can work. Live running proves whether it does. In the first weeks:

- migrated data meets real workloads and real users;
- interfaces meet volumes and edge cases they never saw in testing;
- scheduled jobs (maintenance generation, escalations, overnight loads) meet real calendars, shifts and bank holidays;
- users find paths nobody scripted;
- reports built on test data meet a full month of live data.

Hypercare is the planned period of extra support that covers this window. Microsoft's Dynamics 365 implementation guide describes it as a short period after Go-Live with extra resources and attention. Panorama Consulting's 2026 hypercare checklist says most organisations run it for several weeks, and that stabilisation performance, not the calendar, is the better benchmark.

A practical rule: plan for four to eight weeks, and always include one full month-end, because that is when reports, finance interfaces and contract or board measures all run together.

### What hypercare is not

It is not an extension of the project, and it is not where enhancements cut from scope finally get built. Put deferred enhancements on a separate backlog with its own owner. Every hour spent on one during hypercare is an hour not spent on stability.

### Three phases, three owners

| Phase | What it is | Typical owner | Clock |
|---|---|---|---|
| Hypercare | Extra support, build team on hand, daily review | Hypercare lead (project side) | Ends on exit criteria |
| Warranty | Vendor or partner fixes defects in what they delivered | Vendor or partner | Contract terms, often longer |
| Steady state | Normal service and service levels | Support service owner | Ongoing |

Write the boundaries into the plan. Many disputes in week six are really disputes about which of these three a ticket belongs to.

### Entry criteria: is hypercare ready to start?

Hypercare needs its own entry criteria, checked at the Go-Live decision:

- exit criteria written and signed;
- cutover baselines defined and their queries tested;
- the morning health check rehearsed at least once in the final test cycle;
- rota, contact list and escalation routes published;
- known issues from testing listed, with workarounds, so they are not rediscovered as new tickets;
- super users named for every site or shift.

## 2. Exit criteria you can score

Microsoft's guide suggests deciding an end date and an action plan to meet exit criteria, and gives examples: no critical issues, key processes running efficiently, service levels met, and a support team able to resolve most issues without extra help. Panorama adds that exit criteria should be defined before Go-Live using measurable indicators such as transaction accuracy, support volume and backlog reduction.

Those are the right ideas, but "running efficiently" cannot be scored on a Thursday afternoon. Each criterion needs a number, a period and a source of evidence.

| # | Criterion | Measure | Evidence |
|---|---|---|---|
| 1 | No open P1 or P2 incidents | 10 consecutive working days | Ticket log |
| 2 | Interfaces within tolerance | Every interface at or under 0.5% errors, every working day, 10 consecutive working days | Health-check log |
| 3 | First month-end | Issued on time; totals reconciled between platform, reports and finance | Reconciliation pack |
| 4 | Support team ready | Level 1 resolves at least 65% of tickets for 2 consecutive weeks; runbooks and knowledge base accepted in writing by the steady-state lead | Ticket log; acceptance form |

The numbers are examples; set your own from your service. What matters is that they are numbers, and that the service owner signs them before Go-Live. That signature turns the exit meeting into a check of evidence rather than a negotiation.

### Worked example: scoring the interface criterion

Criterion 2 needs ten consecutive working days with every interface at or under 0.5 per cent. The health-check log records the worst interface each day:

| Day | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Worst error rate % | 0.4 | 0.3 | 0.3 | 0.2 | 0.2 | **0.6** | 0.2 | 0.1 | 0.1 | 0.1 | 0.05 | 0.05 | 0.04 | 0.03 |
| Consecutive days in tolerance | 1 | 2 | 3 | 4 | 5 | **0** | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |

Day 6 is red, so the count restarts. On day 14 it stands at 8: not met yet, and everyone can see that day 16 is the earliest it can be met. One red day resets the count; no arguments.

### Rules for a mixed result

| Result | Decision |
|---|---|
| All criteria met | Exit |
| One or two partly met | Exit with named conditions, owners and dates; or extend by one week with a new, specific end condition |
| Any criterion not met | Extend with a new end condition; inform the steering group |

What you must not do is exit and quietly ignore the "partly" lines.

A fixed end date is still useful for planning and resourcing. But exit on evidence. Panorama lists hypercare that stays in elevated mode too long as a risk in its own right: costs rise and accountability blurs. Scored criteria prevent both.

## 3. Cutover baselines

Without baselines, nobody can prove whether data has drifted. At cutover, capture counts and totals for every object that matters, by site or region where useful:

| Object | Count | Total (where relevant) |
|---|---|---|
| Sites and buildings | Number | |
| Locations and spaces | Number | |
| Assets | Number, active and inactive | |
| Active maintenance schedules | Number | Next-due dates in the next 30 days |
| Open work orders or tasks | Number, by status | |
| People and engineers | Number, active | |
| Stock lines | Number | Stock value |
| Open purchase orders | Number | Open value |

Store the queries with the baseline, and run them again on day one, so the queries themselves are proven before anyone relies on them.

### Copy-ready baseline queries (IBM Maximo and Maximo Application Suite, SQL SERVER)

Run read-only, ideally on a reporting replica, at cutover and again on day one. Status values depend on your synonym domains: check them against your own system before relying on the filters.

```sql
-- Assets by site and status
SELECT siteid, status, COUNT(*) AS assets FROM asset GROUP BY siteid, status;

-- Active PMs, and those falling due in the next 30 days
SELECT siteid, COUNT(*) AS active_pms,
       SUM(CASE WHEN nextdate < DATEADD(day, 30, GETDATE()) THEN 1 ELSE 0 END) AS due_30_days
FROM   pm WHERE status = 'ACTIVE' GROUP BY siteid;

-- Open work orders by site and status (excluding history and task rows)
SELECT siteid, status, COUNT(*) AS open_wos
FROM   workorder WHERE historyflag = 0 AND istask = 0 GROUP BY siteid, status;

-- Active people
SELECT COUNT(*) AS active_people FROM person WHERE status = 'ACTIVE';

-- Open purchase orders and value
SELECT siteid, COUNT(*) AS open_pos, SUM(totalcost) AS open_value
FROM   po WHERE historyflag = 0 GROUP BY siteid;
```

On ORACLE use `nextdate < SYSDATE + 30`; on DB2 use `nextdate < CURRENT TIMESTAMP + 30 DAYS`. For MRI Evolution, build the same counts from the reporting views or extracts your release provides; the objects are the same, only the table names differ. Save every result with the date, time and the exact query text.

### Worked example: baseline variance

Assets at cutover: 18,950. Assets on day 4: 18,890. Sixty fewer. Users logged 48 disposals, which explains 48. The other 12 are unexplained, so they become a ticket that day, while the trail is fresh. The rule is simple: **any movement nobody can explain is a ticket.** No percentage tolerance is needed for counts; a small unexplained change is often the first sign of a large problem.

## 4. The morning health check, with one tolerance

Decide before Go-Live which checks run every morning, before users arrive, who runs them, and what turns each line red.

### Health-check sheet

| Check | Green | Amber | Red | Who |
|---|---|---|---|---|
| Interface error rate (per interface) | Under 0.1% | 0.1% to 0.5% | Over 0.5%, or any error on a sequential queue | Technical lead |
| Scheduled jobs, including maintenance generation | All ran and succeeded | Ran late | Failed or did not run | Technical lead |
| Overnight loads and exception files | No exceptions | Exceptions with a known cause | Unknown exceptions or file missing | Data lead |
| Counts against baseline | All movement explained | | Any unexplained movement | Data lead |
| Report refreshes | All succeeded | One retry needed | Any failed or disabled | Reporting lead |
| New tickets against forecast | Within forecast | Above forecast | Any new P1 | Support lead |

### One interface tolerance, used everywhere

Interface error rate = messages in error ÷ messages processed × 100, per interface, per day.

Pick one tolerance and use it in the health check, the exit criteria and every report. In this article it is **0.5 per cent**. Worked example: an interface processes 4,000 messages and 12 go into error. 12 ÷ 4,000 × 100 = 0.3 per cent: amber, inside tolerance.

Two refinements:

- **Sequential queues.** Any error is red, whatever the rate, because one failed message holds up everything behind it.
- **Amber with a pattern is a ticket.** A synthetic logistics company saw 0.4 per cent errors on its parts interface on day three: amber. But every error came from one depot, where new bin codes did not match the mapping. Concentrated errors are a defect, even inside tolerance.

Name where each check is done. In IBM Maximo and Maximo Application Suite, messages in error are reviewed in the integration framework's Message Reprocessing application, and cron task history shows scheduled jobs. In MRI Evolution, use the import and export logs and job history your release provides.

### Reports fail quietly

Microsoft documents that Power BI deactivates a scheduled refresh after four consecutive failures, or straight away for errors such as expired credentials, and emails the semantic model owner. It also pauses scheduled refresh on a model when nobody has visited its reports for two months. At cutover, move dataset ownership to a monitored service account and add a group mailbox to the failure notifications.

### Stand-up, daily note and trends

- A fifteen-minute stand-up after the check, focused on decisions, not status.
- A daily note at the same time every day: what was checked, what turned red, what was fixed, what is still open, when the next update is, and how to raise an issue.
- Trends, not single days: open P1 and P2; the share of "how do I" tickets; Level 1 resolution; reopen rate; worst interface error rate against the same 0.5 per cent line. If open issues are not falling by the end of week two, something structural is wrong and it goes to the steering group.

### The first month-end, planned as an event

Put the first month-end into the plan with its own decisions: a rehearsal on month-to-date data about a week before; who reconciles platform, reports and finance; who stays on hand through the close window; and a small data health panel on each key report counting records with no target, unknown site or unknown category. The panel should read zero. The month-end worked example later in this series shows what happens when it does not exist.

## 5. Decision rights

At 08:00 on day two a data fix is ready. If you are deciding who approves it on day two, you are already late.

| Decision | Recommends | Decides |
|---|---|---|
| Pause an interface | Support lead | Service owner |
| Data fix under the agreed size | Analyst | Hypercare lead, reported at the next stand-up |
| Data fix above it | Hypercare lead | Service owner |
| Accept a known issue | Hypercare lead | Service owner |
| Extend hypercare | Hypercare lead | Steering group |

**A standing rule for small fixes.** Agree the size before Go-Live (for example, fewer than 50 records). Below it, with a tested script and a backup, the hypercare lead approves and reports at stand-up. Above it, the service owner decides. Both still need a reconciliation afterwards.

**A known issue** has four fields: impact, workaround, owner and review date. Without an owner and a date it is not a known issue; it is a forgotten one.

**An emergency change lane.** Use your normal change process with a faster lane, not a looser one: evidence, a test on a copy, approval by the named decider, a backup, and a log entry with a reconciliation. Make the lane quick enough that nobody is tempted to bypass it.

**Regulated settings.** At a synthetic laboratory, calibration due dates came out a week late after Go-Live because a tolerance setting had been migrated with the schedules. The correction needed quality assurance approval with before-and-after evidence, exactly like a validated change. Plan that route before Go-Live.

## 6. People and vendors

### The team follows the risk

| Role | Weeks 1 to 2 | Weeks 3 to 4 | Weeks 5 to 6 |
|---|---|---|---|
| Hypercare lead | Full time | Full time | Full time |
| Functional lead | Full time | Full time | Part time |
| Technical and integration lead | Full time | Full time | Part time |
| Data lead | Full time | Part time | On call |
| Reporting lead | Part time | Full time (month-end) | Part time |
| Steady-state support lead | Half time from day one | Half time | Full time |

The people who built the configuration and migrated the data must stay at least for the first fortnight, when migrated-data questions arrive fastest. Give each role a named deputy. Microsoft's guide warns that project and partner resources not planned for hypercare may be busy with the next phase; book them in writing.

### Vendor terms to check in writing

- **MRI Evolution.** MRI's G-Cloud 15 service definition (January 2026) offers new clients early life support for a defined period before handover to the wider support team; agree the length in your contract. End-user training is excluded from standard scope unless added by change control, and the approach is train-the-trainer. If nobody plans end-user training, week one fills with "how do I" tickets. The cheapest answer is a trained super user on every site or shift with a direct line to the hypercare team.
- **Leaving IBM Maximo 7.6.1.x.** IBM's regular base support ended on 30 September 2025, and the one-year paid Extended Support that followed ended in September 2026. Only paid Sustained Support remains (7.6.1.3 or later), and it brings no new defect or security fixes. Plan hypercare on the new platform, the old system going read-only, and the end of the old support contract as one timeline, so you are not paying for, or relying on, support that no longer matches the system in use.

## 7. Pitfalls and five questions

Panorama's checklist names the most common hypercare risks. Each has a fix that can be decided before Go-Live:

| Pitfall | Decide now |
|---|---|
| Unclear ownership of business processes | An owner per process in the decision-rights table |
| Every ticket marked critical | Priorities defined by business impact, with examples |
| Ticket volume and meetings mistaken for control | Trends and exit criteria, not counts |
| Slow data fixes | A standing rule and an emergency lane |
| Hypercare that drags on | Scored exit criteria and rules for a mixed result |

Before you sign the plan, ask:

1. Which month-end does it cover?
2. Who decides the exit?
3. Who approves a data fix at 08:00 on day two?
4. Which checks run every morning, and what turns each red?
5. On which day does the steady-state team start taking live tickets under supervision?

If any answer is "we'll work it out later", the plan is not ready.

## Downloadable template idea

**Hypercare design workbook:** tab 1, the exit scorecard (four criteria, evidence source, and a daily log that counts consecutive days in tolerance and resets on a red day automatically); tab 2, the health-check sheet with green, amber and red thresholds and an owner per line; tab 3, the baseline capture (object, query, cutover count, day-one count, difference, explained by); tab 4, the decision-rights table; tab 5, the known-issues register (impact, workaround, owner, review date); tab 6, the five questions to answer before signing.

## Diagrams for the illustrator

1. **The exit gate (hero).** Two gate posts with four lamps, one per exit criterion, each with its evidence source; the gate opens only when all four are green.
2. **Ten days in a row.** Daily bars for 14 working days against a 0.5% line; day 6 red; a counter that resets and climbs to 8.
3. **Three phases.** Hypercare, warranty and steady state as overlapping lanes with owners and end conditions.
4. **Effort follows the risk.** Stacked area chart: build team falling, steady-state team rising, crossing in week four; a reporting bump at month-end.

## Sources

- Microsoft Learn, Dynamics 365 Implementation Guide, "Transition to support operations": https://learn.microsoft.com/en-za/Dynamics365/guidance/implementation-guide/transition-to-support-operations
- Panorama Consulting Group, "ERP Hypercare Checklist" (20 March 2026, updated December 2026): https://www.panorama-consulting.com/erp-hypercare-checklist/
- MRI Software, MRI Evolution G-Cloud 15 service definition (January 2026): https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/709203/231765895062207-service-definition-document-2026-01-27-1906.pdf
- Microsoft Learn, "Configure scheduled refresh" and "Data refresh in Power BI": https://learn.microsoft.com/en-us/power-bi/connect-data/refresh-scheduled-refresh and https://learn.microsoft.com/en-us/power-bi/connect-data/refresh-data
- IBM, "End of support for Maximo Asset Management 7.6.1.x": https://www.ibm.com/support/pages/node/6570953
- IBM, comparison of Extended and Sustained Support: https://www.ibm.com/support/pages/node/7008619

All web sources accessed 20 to 22 December 2026.

## Disclaimer

General information only, not professional advice. Every organisation, figure and timing in this article is synthetic, and all thresholds are examples to adapt. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice in this article, or for decisions based on it. Check vendor terms against your own contract and documentation. IBM Maximo and Maximo Application Suite are products of IBM; MRI Evolution is a product of MRI Software; Microsoft Power BI and Dynamics 365 are products of Microsoft. SCAITECHS LTD is independent and is not affiliated with or endorsed by MRI Software, IBM or Microsoft.
