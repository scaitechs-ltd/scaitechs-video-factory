---
title: A Six-Week Hypercare Plan After Go-Live, Week by Week
lead: See what the first six weeks after an MRI Evolution Go-Live really look like. This worked example gives you the exit criteria, the daily checks, the team effort and the numbers. It also shows one hidden migration fault, and the query that finds it before users do.
theme: evolution
photo: plant
---
## Know What You Are Protecting

**Hypercare** is the period of extra support straight after a new system goes live. This example follows one estates team for six weeks. The organisation and all figures are invented for teaching.

| Item | Detail |
|---|---|
| Estate | 20 sites: 14 large and 6 small, staffed around the clock |
| Platform | MRI Evolution, with reports in Power BI |
| Migrated | 21,500 assets, 6,800 maintenance schedules, one year of task history |
| Users | 160 engineers, with a named super user in every large site |
| Interfaces | Finance, HR and a portal for specialist contractors; about 3,000 messages a day |
| Go-Live | Monday, the first working day of the month |

A Monday at the start of the month gives a full week of live running before the first weekend. It also gives almost a month of data before the first month-end.

For the decisions to take before this point, read [how to design hypercare before you need it](/insights-hypercare-after-go-live).

## Sign the Exit Criteria Three Weeks Before

:::fig quad
{"title":"Four Conditions to Leave Hypercare","alt":"Four exit criteria. No open P1 or P2 for 10 consecutive working days. Every interface at or under 0.5 percent errors on every working day for 10 consecutive working days. First month-end issued on working day 3 and reconciled across MRI Evolution, Power BI and finance. Support team ready: Level 1 resolves at least 65 percent for 2 consecutive weeks, with knowledge base and runbooks accepted in writing.","bg":"theme","items":[["shield-check","No serious issue","No open P1 or P2 for 10 working days in a row","blue"],["plug","Interfaces stable","Each at or under 0.5% errors, 10 working days in a row","teal"],["calendar-check","Month-end done","Issued on working day 3, reconciled three ways","purple"],["users","Support ready","Level 1 resolves 65% for 2 weeks; documents accepted","coral"]]}
:::

P1 and P2 are the two highest ticket priorities. Level 1 is the first support team a user reaches. Requests for improvements were out of scope, on a separate list with its own owner.

## Shape the Team to the Risk

| Role, in person-days | Weeks 1–2 | Weeks 3–4 | Weeks 5–6 | Total |
|---|---|---|---|---|
| Hypercare lead | 10 | 10 | 10 | 30 |
| Level 1 triage, two people | 20 | 20 | 0 | 40 |
| Functional lead | 10 | 10 | 5 | 25 |
| Technical and integration lead | 10 | 10 | 5 | 25 |
| Data migration lead | 10 | 5 | 0 | 15 |
| Reporting lead | 5 | 10 | 5 | 20 |
| Steady-state support lead | 5 | 5 | 10 | 20 |
| **Total** | **70** | **70** | **35** | **175** |

This is an illustration, not a quote or a benchmark. The shape matters more than the total:

- **The data migration lead stays full time for the first two weeks.** Questions about migrated data come fastest then. The person who wrote the mappings answers them in minutes.
- **The reporting lead peaks in weeks three and four**, when the month-end rehearsals happen.
- **The steady-state lead, who takes over later, is there from day one.**

## Check the System Twice a Day

The sites never close, so the plan had two checks.

| Check at 07:30 | Green | Red |
|---|---|---|
| Error rate of each interface | At or under 0.5% | Over 0.5%, or any error on a sequential queue |
| Scheduled jobs, including maintenance generation | All ran | Any failed or did not run |
| Record counts against the cut-over baseline | All movement explained | Any unexplained movement |
| Power BI scheduled refresh | Succeeded | Failed or disabled |
| New tickets | Within forecast | Above forecast, or any P1 |
| Contractor portal | Synced, no rejects | Any rejected task |

Within the interface tolerance, treat 0.1% to 0.5% as amber. Amber with a pattern is still a ticket. Every red became a ticket, so nobody had to make a judgement alone at 07:30.

Take the baseline counts the weekend before Go-Live, with the same queries that the check runs.

The second check is at 19:30, before the night shift. It covers interfaces, scheduled jobs and urgent tasks that wait for night engineers. It takes ten minutes.

:::warn
**Watch the Power BI refresh yourself.** Power BI switches off a scheduled refresh after four consecutive failures, and emails the owner of the semantic model. Here the owner was a project account, and nobody read its mailbox. Check the refresh history every morning. Move ownership to a monitored service account, enter the data source credentials again, and run one test refresh.
:::

## Spend Week One Answering Questions

:::fig steps
{"title":"One Day in Week One","alt":"Six moments on the first Thursday. 07:30 the check finds three leavers rejected by the HR feed. 09:00 a 15-minute stand-up for decisions only. 10:30 the fix is approved and the messages are processed again. 13:30 a drop-in session for the helpdesk. 16:30 the daily note. 17:00 the steady-state lead reviews the tickets.","items":[["scan-search","07:30 Check finds 3 rejects"],["users","09:00 Stand-up, 15 minutes"],["wrench","10:30 Fix approved, data resent"],["graduation-cap","13:30 Drop-in session"],["mail","16:30 Daily note"],["eye","17:00 Ticket review"]],"cols":3}
:::

The three rejects were leavers in the HR feed, with a wrong date format. The team raised a ticket before any user noticed.

The daily note fits on one screen: what was checked, what turned red, what was fixed, what is open and who owns it, when the next update comes and how to report an issue.

Week one brought 92 tickets, and 53 of them (58%) were “how do I” questions. This was expected. MRI’s standard approach is to train the trainers, and end-user training is outside the standard scope. Every repeated question became a knowledge article the same day, so the knowledge base grew from 14 to 29 articles.

:::tip
**Agree a standing rule for small data fixes.** Under 50 records, with supported tools, a test on a copy and a backup, the hypercare lead approves and reports at the next stand-up. At 50 or more, the service owner approves. Both need a reconciliation. Here the rule came on day three. Agree it before Go-Live.
:::

## Group Tickets by Cause in Week Two

| Cause | Tickets | Fix |
|---|---|---|
| Slow task searches | 11 | A filtered saved query replaced the unfiltered default, for everyone |
| Administrator rights left from testing | 2 | Rights removed from nine accounts the same day |
| Three tasks behind most “how do I” calls | 19 | Drop-in sessions focused on those three |
| Contractor portal rejects long descriptions | 6 | Recorded as a known issue |

New tickets fell to 58. The fall came from removing causes, not from closing tickets faster.

**The known issue.** The portal rejected task descriptions over 500 characters, about three a week. The workaround was for the helpdesk to shorten the text and add a note. The integration lead owned it, asked for a change to the portal and reviewed it monthly. Ask interface partners for their field limits during design.

## Compare Behaviour, Not Only Counts

Also in week two, engineers at five sites opened their task lists and found hundreds of jobs that nobody expected.

:::fig change
{"title":"Every Three Months Became Every Three Weeks","alt":"Before and after. In the old system the frequency field held the number 3 and the unit months was implied by the schedule type. In the new system the unit column was blank and the load set it to weeks. Visits each year for one schedule rose from 4 to about 17. The count check stayed correct: 6,800 schedules in and 6,800 loaded.","left":"Old system","right":"After the load","rows":[["calendar","Frequency: 3","calendar","Frequency: 3"],["clock","Unit: months, implied","triangle-alert","Unit: blank, set to weeks"],["wrench","4 visits a year","trending-up","About 17 visits a year"]],"base":{"icon":"circle-check","title":"The count was right: 6,800 in, 6,800 loaded","text":"Nobody had compared the next due dates."},"note":"Illustrative figures."}
:::

The fault affected 1,120 schedules at the five sites that had shared one old system. It created several hundred extra tasks in the first two weeks.

### The Query That Finds It

Compare each schedule’s next due date in the old system with the first date the new system generates. Run this read-only, on a staging copy that holds both:

```sql
-- SQL SERVER (illustrative staging tables)
SELECT m.schedule_ref,
       o.next_due        AS old_next_due,
       n.first_generated AS new_first_due,
       DATEDIFF(day, o.next_due, n.first_generated) AS diff_days
FROM   stage.schedule_map m
LEFT JOIN stage.old_schedule o ON o.schedule_ref = m.old_ref
LEFT JOIN stage.new_schedule n ON n.schedule_ref = m.new_ref
WHERE  ABS(DATEDIFF(day, o.next_due, n.first_generated)) > 7
   OR  o.next_due IS NULL
   OR  n.first_generated IS NULL   -- no date is the worst case
ORDER BY CASE WHEN o.next_due IS NULL OR n.first_generated IS NULL
              THEN 0 ELSE 1 END,
         ABS(DATEDIFF(day, o.next_due, n.first_generated)) DESC;
```

| Database | Difference in days |
|---|---|
| SQL SERVER | `DATEDIFF(day, o.next_due, n.first_generated)` |
| ORACLE | `n.first_generated - o.next_due` for DATE columns; use `CAST(... AS DATE)` for TIMESTAMP |
| DB2 | `DAYS(n.first_generated) - DAYS(o.next_due)` |

Run before Go-Live, it would have flagged all 1,120. Compare the frequency and its unit too. If your load copies the old next due date, the first date matches, and a wrong unit shows only at the second visit. A sample of 50 by hand takes an afternoon. The full set takes one query.

### How the Team Fixed It

1. Write one script that sets the unit to months for all 1,120 schedules, using a route that MRI Software supports.
2. Test it on a copy, and take a backup before the live run.
3. Get approval from the service owner, because this is far above 50 records.
4. Compare the unit and next due date of all 1,120 with the old system, and check a sample of 50 by hand.
5. Cancel only the extra tasks, with a recorded reason. Keep every visit that is really due, and confirm the task lists with the super users.

The cause went back to the design. The unit was optional in the import template, and the mapping specification never mentioned units. The test migration used a sample from another old system, where units were explicit. The reconciliation counted records but did not compare dates.

:::fig matrix
{"title":"Two Checks for Every Migrated Object","alt":"Count checks and behaviour checks for three objects. Planned maintenance: schedules migrated, and next due dates match. Costs: cost lines migrated, and open balances match. Service levels: open jobs migrated, and due times on open jobs match.","heads":["Count check","Behaviour check"],"rows":[{"icon":"calendar-check","label":"Planned maintenance","color":"blue","cells":["Schedules migrated","Next due dates match"]},{"icon":"table","label":"Costs","color":"teal","cells":["Cost lines migrated","Open balances match"]},{"icon":"timer","label":"Service levels","color":"purple","cells":["Open jobs migrated","Due times on open jobs match"]}]}
:::

A count that matches proves only that the records arrived.

## Rehearse the Month-End Before It Is Real

:::fig timeline
{"title":"Six Weeks, One Focus at a Time","alt":"Timeline of six weeks. Week 1 stabilise and answer questions. Week 2 remove causes. Week 3 rehearse the month-end. Week 4 fix and rehearse again. Week 5 the real month-end. Weeks 5 and 6 handover, with exit at the end of week 6.","total":6,"items":[["Stabilise",1,1,"coral"],["Remove causes",2,2,"yellow"],["Rehearse month-end",3,3,"blue"],["Fix, rehearse again",4,4,"sky"],["Real month-end",5,5,"purple"],["Handover and exit",5,6,"green"]],"note":"Unit: weeks."}
:::

**Week three.** The team ran the full Power BI pack on month-to-date data. It found two real faults. One small site was missing from the site breakdown, because a mapping was out of date. One cost measure counted tasks twice when they had two cost lines. Both were fixed and tested again by Friday.

**Week four.** The team ran the three-way reconciliation a second time: MRI Evolution, Power BI and finance. The steady-state lead began to follow every ticket.

**Week five.** The month had 30 days, so it closed on Tuesday, and working day 3 was Friday. Supervisors closed their approvals, the overnight extract ran and the final refresh followed. One late purchase order explained the only difference. The pack went out on time. After two rehearsals, the reconciliation took an hour, not a morning.

## Hand Over and Leave on Evidence

From week five, the steady-state team handled every new ticket under supervision and ran both daily checks. They rewrote two sections of the runbooks (step-by-step operating guides) in their own words.

:::fig bars
{"title":"New Tickets Fell Every Week","alt":"Bar chart of new tickets by week: week 1, 92; week 2, 58; week 3, 37; week 4, 26; week 5, 15; week 6, 8.","items":[["Week 1",92,"92",true],["Week 2",58,"58"],["Week 3",37,"37"],["Week 4",26,"26"],["Week 5",15,"15"],["Week 6",8,"8"]],"why":"No rise at month-end suggests that the rehearsals worked.","note":"Illustrative figures."}
:::

| Measure | Wk 1 | Wk 2 | Wk 3 | Wk 4 | Wk 5 | Wk 6 |
|---|---|---|---|---|---|---|
| Resolved at Level 1 | 45% | 53% | 60% | 64% | 68% | 71% |
| Interface errors, average day | 0.9% | 0.5% | 0.25% | 0.15% | 0.08% | 0.06% |
| Interface errors, worst day | 1.3% | 0.7% | 0.4% | 0.3% | 0.2% | 0.15% |
| Knowledge articles | 29 | 35 | 38 | 40 | 42 | 44 |

Level 1 improved as the knowledge base grew. This is the clearest sign that knowledge had moved from the project to the service.

The exit meeting was on Thursday of week six, and every criterion had proof:

- **No serious issue.** The last P2 closed on working day 19. Days 20 to 29 were clear.
- **Interfaces.** The worst day in weeks five and six was 0.2%.
- **Month-end.** Issued on working day 3 and reconciled, with one difference explained.
- **Support.** Level 1 reached 68% and 71%. The steady-state lead accepted 44 articles and 3 runbooks.

Hypercare closed on Friday, on condition that no new P1 or P2 arrived. None did.

:::checklist
{"title":"What goes in the exit pack","items":[["pencil","The signed exit table, with links to the evidence"],["bug","Known issues with impact, workaround, owner and review date"],["book-open","Runbooks: daily checks, interface reprocessing, month-end"],["scale","Cut-over baselines and the month-end reconciliation"],["git-branch","A log of every production change made in hypercare"],["lightbulb","The list of recommendations"],["user-cog","Proof that service accounts own datasets and jobs"]]}
:::

Every open issue was fixed, accepted with a workaround and an owner, or transferred with notes. A known issue without an owner and a review date is simply forgotten.

## Put Each Lesson Into a Template

| Lesson | Goes into |
|---|---|
| Compare due dates, open balances and due times, not just counts | Migration checklist |
| Agree the rule for small fixes before Go-Live | Hypercare plan |
| Service accounts own datasets and jobs from cut-over | Cut-over checklist |
| Ask partners for their field limits during design | Integration design checklist |
| Rehearse the month-end in week three | Hypercare plan |
| Remove administrator rights left from testing | Cut-over checklist |

Adapt the plan to your own calendar:

- **Sites open day and night:** two checks a day, and a night contact on the rota.
- **Schools and colleges:** treat the first week of term as week one, not the Go-Live date.
- **Leisure and visitor sites:** check before opening, for example at 06:00, so that inspections have synced.
- **Moving from IBM Maximo 7.6.1.x:** base support ended on 30 September 2025, and the one-year paid Extended Support ended in September 2026. Sustained Support brings no new fixes. Plan the read-only period and the end of the old support contract in the same timeline.

## Sources

Web sources were checked from 20 to 22 December 2026. Test any query against your own data and release.

- [MRI Evolution G-Cloud 15 service definition, January 2026 (PDF): training, import templates, early life support](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/709203/231765895062207-service-definition-document-2026-01-27-1906.pdf)
- [Microsoft Learn, configure scheduled refresh](https://learn.microsoft.com/en-us/power-bi/connect-data/refresh-scheduled-refresh)
- [Microsoft Learn, transition to support operations](https://learn.microsoft.com/en-za/Dynamics365/guidance/implementation-guide/transition-to-support-operations)
- [Panorama Consulting Group, ERP Hypercare Checklist, 2026](https://www.panorama-consulting.com/erp-hypercare-checklist/)
- [IBM, end of support for Maximo Asset Management 7.6.1.x](https://www.ibm.com/support/pages/node/6570953)
- [IBM, comparison of Extended and Sustained Support](https://www.ibm.com/support/pages/node/7008619)
