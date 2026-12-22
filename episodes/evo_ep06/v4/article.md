# Helpdesk, Reactive Jobs and SLAs in MRI Evolution: Define the Clock

*By Flavio Negri, SCAITECHS LTD*

Friday, 22:40. Water is coming through an office ceiling. The call is logged as priority 2: attend within 4 hours, fix within 24, clock running around the clock. An engineer attends at 01:10 and makes it safe. The source is a burst pipe in the flat above, and nobody can get in until Sunday morning. The leak is fixed at 07:10 on Sunday.

On Monday, two managers look at the same job. Manager A says the fix target was breached by 8 hours 30 minutes. Manager B says it was met with 18 hours 30 to spare. Both are reading the system correctly. They are using different clocks, because nobody wrote the clock down.

This guide shows how to set up reactive work and service levels in MRI Evolution so that the caller gets speed and the contract gets proof: timestamps, triage, the clock, pauses, escalation, the reporting denominator, and three warnings from the field. All examples are synthetic.

## 1. Timestamps, not statuses

Every reactive job passes through the same steps, and service levels are measured between their timestamps:

| Step | Who records it | Typical SLA use |
|---|---|---|
| Logged | System | Start of both clocks |
| Triaged | Helpdesk | Priority and targets set |
| Dispatched | System / planner | — |
| **Attended** | **Engineer, on site** | End of attend clock |
| **Made safe** | **Engineer, on site** | Interim target (where used) |
| **Fixed** | **Engineer, on site** | End of fix clock |
| Closed | System / supervisor | Administrative |
| Feedback | Requester | Customer satisfaction |

The system stamps logging, dispatch and closure itself. **Attended, made safe and fixed exist only if a person on site taps them at the moment they happen.** An engineer who attends at 09:00 and types the arrival at 17:00 has turned a measurement into an estimate, and every chart downstream repeats it.

MRI describes real-time SLA monitoring and automatic escalation for business-critical calls. Both depend on those taps. A basement plant room with no signal is not an excuse: MRI's mobile material describes offline working with date and time stamped on the device and synchronised when the connection returns. Those three taps are what you train, audit and discuss in toolbox talks.

## 2. Triage in under two minutes

Triage is the most valuable two minutes in reactive work. The operator:

1. picks the **location** from the hierarchy (never types it);
2. links the **asset** if the caller can identify it, so its breakdown history grows;
3. chooses the **problem type** from a controlled list;
4. records a **contact** for updates.

### Priority from a matrix, not a guess

Each problem type carries a default priority, and the criticality of the location moves it up or down.

| Problem type | Care home ward | Office | Store room |
|---|---|---|---|
| Loss of heating | P1 | P2 | P4 |
| Water leak | P1 | P2 | P3 |
| Lift fault | P1 | P2 | P3 |
| Loss of cooling (data room flagged high criticality) | — | P1 | — |

**Worked example.** A caller says the server room is getting hot. Location: data room 01-014. Problem type: loss of cooling (default P2). The room is flagged high criticality, so the job becomes P1 automatically and nobody has to decide under pressure.

### How many problem types?

Usually around thirty: a list people can hold in their heads beats an exhaustive one nobody uses. Review it twice a year against real calls and watch the share logged as "Other". If it rises above about 3%, a new type is hiding in the free text; read those calls and add it.

Some contracts are strict: one public sector FM contract schedule we have read counts a wrongly assigned priority as a performance failure in its own right. Triage is the first measured step, not admin.

### An assistant at the front door

MRI Evolution v7 introduces Agora Assistant, which MRI positions as an intelligent, helpdesk-style assistant. If it suggests problem types or priorities, hold it to the same controlled list and matrix, and review a weekly sample of its suggestions against what an experienced operator would have chosen.

## 3. Define the clock

A service level is a promise, and a promise needs a clock. Per priority, one page answers four questions:

1. How fast must someone **attend**?
2. How fast must it be **fixed**?
3. Which **hours** count: all of them, or office hours, and with which holidays removed?
4. When may the clock **pause**, who pauses it, and who approves?

| Priority | Attend | Fix | Clock hours | Pauses allowed |
|---|---|---|---|---|
| P1 emergency | 2 h | 6 h | 24/7 | None |
| P2 urgent | 4 h | 24 h | 24/7 | Access, approved |
| P3 routine | 1 working day | 5 working days | Mon–Fri 08:00–18:00 | Access, parts, approved |
| P4 planned | 5 working days | 20 working days | Mon–Fri 08:00–18:00 | Approved |

*Synthetic example.* For a public reference point, one council's published FM service schedule sets its top priority at 2 hours to attend (3 hours for the non-core category), 6 hours to rectify, and 1 hour to release a person trapped in a lift.

Both sides sign the page before anyone touches configuration. Then **lock the targets** in Evolution so nobody can quietly extend them job by job. Changes to the page go through the same two signatures and apply from the first day of a month, to new calls only.

Add one line people usually leave off: **on an office-hours clock, a call logged at 19:00 starts counting at 08:00 the next morning.**

### Worked calculation: five working days

A P3 fix target of five working days on an 08:00–18:00 clock is 50 counted hours. The call is logged on a Thursday at 16:30.

| Day | Counted hours | Running total |
|---|---|---|
| Thursday (from 16:30) | 1.5 | 1.5 |
| Friday | 10 | 11.5 |
| Saturday, Sunday | 0 | 11.5 |
| Monday | 10 | 21.5 |
| Tuesday | 10 | 31.5 |
| Wednesday | 10 | 41.5 |
| Thursday (to 16:30) | 8.5 | **50** |

Due: the following Thursday at 16:30.

### The same job before Easter

Logged at 16:30 on the Thursday before Good Friday (England and Wales calendar):

| Day | Counted hours | Running total |
|---|---|---|
| Thursday | 1.5 | 1.5 |
| Good Friday | 0 (bank holiday) | 1.5 |
| Saturday, Sunday | 0 | 1.5 |
| Easter Monday | 0 (bank holiday) | 1.5 |
| Tuesday–Friday | 4 × 10 | 41.5 |
| Saturday, Sunday | 0 | 41.5 |
| Monday (to 16:30) | 8.5 | **50** |

Due: the Monday after Easter week at 16:30, eleven days after the call. A calendar without the holidays would show a breach on a job the contract says was on time.

Which calendar? Easter Monday is a bank holiday in England, Wales and Northern Ireland but not in Scotland. Hold one calendar per jurisdiction and name someone to update them every year.

## 4. Pauses, and the Friday leak

| Event | Time |
|---|---|
| Logged | Friday 22:40 |
| Attended, made safe | Saturday 01:10 (2 h 30: attend target met) |
| Paused: no access to flat above (approved 10 minutes later by duty supervisor) | Saturday 02:30 |
| Resumed: access obtained | Sunday 05:30 |
| Fixed | Sunday 07:10 |

- Elapsed: Friday 22:40 → Sunday 07:10 = **32 h 30**
- Paused: Saturday 02:30 → Sunday 05:30 = **27 h 00**
- Clock time: 32 h 30 − 27 h 00 = **5 h 30** against a 24-hour target

**Which manager is right?** It depends on one field. If the contract allows access pauses and this pause was approved by the named person with a reason, the job **met** its target. If nobody approved it, Manager A is right: 32 h 30 against 24 h is a breach by 8 h 30.

### Pause rules

- Keep the reasons short: *no access*, *awaiting parts*, *awaiting client decision*.
- Engineers may **request** a pause; only a named supervisor **approves** it, within an hour, or the clock keeps running.
- Every pause records the reason, the approver and both timestamps on the job.

## 5. Escalate on the same clock

Escalation exists to warn someone senior while there is still time to act. A common pattern alerts a supervisor at 50% and a manager at 80% of the target: for a 4-hour attend, 2 h 00 and 3 h 12.

**Synthetic example: Monday 08:01.** A team switched escalation on for routine jobs. At one minute past eight on Monday, 140 emails arrived at once. The alerts had been timed in elapsed hours, weekend included, while the targets ran on office hours: two clocks for the same jobs. Once the alerts used the working calendar, the flood stopped. The test pack gained two awkward cases: a Thursday-afternoon call and one logged on the eve of a bank holiday.

Send alerts to named people. A shared mailbox reads them to nobody. Emergencies go to the duty manager's phone; routine alerts go to the supervisor who owns the contract.

## 6. The denominator

Routine jobs closed this month: 412. Inside target: 371.

- Closed-jobs basis: 371 ÷ 412 = **90.0%**
- Meanwhile 23 jobs are still open and already past target. Target basis: 371 ÷ (412 + 23) = 371 ÷ 435 = **85.3%**

Neither number is a calculation error; the contract must say which it means. We recommend the **target basis**: a breach is reported in the month it happens, not in the month someone finally closes the job. Otherwise the worst jobs hide in next month's figures, or never appear.

### First-time fix

| | Jobs |
|---|---|
| Completed | 1,000 |
| Needed a second visit | 96 |
| Same fault returned within 14 days | 44 |
| **Fixed first time** | **860 (86.0%)** |

A returning fault can only be detected if the job is linked to the asset. Without the link, the 44 repeats look like new jobs and the score looks better than it is.

### Duplicates

Duplicates distort the figure from the other side. When three people report the same fault and two of the jobs are closed as duplicates within minutes, those two count as fixed inside target. **Synthetic example:** 19 of the month's 412 routine jobs were duplicates closed that way. Excluding them: (371 − 19) ÷ (412 − 19) = 352 ÷ 393 = 89.6%, not 90.0%. Give duplicates their own closure code, linked to the original job, exclude that code from every service-level calculation, and track the duplicate rate per building: a high rate means a visible problem that nobody has told occupants is in hand.

### One met flag

Calculate met or breached in exactly one place and have every screen read it: helpdesk views, Evolution dashboards, the client portal and any Power BI layer. An illustrative shape:

```sql
CASE
  WHEN fixed_at IS NOT NULL
       AND clock_minutes(logged_at, fixed_at, calendar_id, approved_pauses) <= fix_target_minutes
    THEN 'Met'
  WHEN fixed_at IS NULL
       AND clock_minutes(logged_at, CURRENT_TIMESTAMP, calendar_id, approved_pauses) > fix_target_minutes
    THEN 'Breached (open)'
  WHEN fixed_at IS NULL THEN 'Open, in target'
  ELSE 'Breached'
END AS met_flag
```

`clock_minutes` stands for whatever calculation your platform uses for working-calendar time; in Evolution, use the product's own SLA fields where they exist rather than recalculating.

**Before every monthly meeting**, pick twenty jobs at random from a plain export, work out the clock by hand, and compare. If even one disagrees with the system, find out why before the slide goes anywhere.

## 7. Three warnings

1. **Priority inflation.** A synthetic college saw urgent calls double in six months with no change in the estate; on-time performance for urgent work slid from 94% to 79%. When everything is urgent, nothing is. Cure: a monthly review of urgent calls against the matrix.
2. **Unapproved pauses.** A provider reported 97%; the client's audit found 88%. The gap was 61 jobs where the clock had been stopped for access with no approval.
3. **Late status updates.** Statuses entered from the van at the end of the day turn every SLA report into fiction.

All three share a cure: write the rule down, review it monthly, and talk it through internally before any figure reaches a client. When a definition changes, switch it on the first day of a reporting month so no figure mixes two sets of rules. If you use MRI Evolution v7's expanded Customer Satisfaction module, define its score the same way, including whether an unanswered survey counts.

## Rolling it out in four weeks

| Week | Work |
|---|---|
| 1 | Draft the one-page clock with the client; agree problem types and the priority matrix; list pause reasons and approvers |
| 2 | Configure calendars (one per jurisdiction), targets and locks; set escalation on the same calendars; name recipients |
| 3 | Test pack: a call on a Thursday afternoon, on the eve of a bank holiday, out of hours on an office-hours clock, an approved and an unapproved pause, a returning fault on a linked asset; train helpdesk and engineers on the three taps |
| 4 | Parallel-run reports on both denominators for one month; hand-check twenty jobs; switch on from the first day of the next reporting month |

## SLA checklist

- [ ] Attended, made safe and fixed tapped on site; offline behaviour tested
- [ ] Location from hierarchy; asset linked; ~30 problem types; "Other" < 3%
- [ ] Priority matrix (problem type × location criticality)
- [ ] One-page clock signed by both sides: targets, hours, holidays per jurisdiction, out-of-hours rule, pauses
- [ ] Targets locked; changes from the first of a month, new calls only
- [ ] Pause reasons short; approval by a named supervisor within an hour
- [ ] Escalation on the same working calendar; named recipients
- [ ] One met flag on the target basis, used everywhere
- [ ] Twenty-job hand check before every monthly report
- [ ] Agora Assistant suggestions (if used) sampled weekly

## Template you can build in ten minutes: the one-page clock and the twenty-job check

| Section | Content |
|---|---|
| Per priority | Attend target, fix target, clock (24/7 or office hours, with times), calendar name |
| Calendars | Nation (England and Wales, Scotland, Northern Ireland), holiday dates for the next two years, owner who updates them |
| Pauses | Allowed reasons (no access, parts, client decision), who requests, who approves, approval deadline (1 hour) |
| Basis | Target basis or closure basis; duplicates excluded by closure code |
| Change rule | Two signatures; effective from the first of a month; new calls only |
| Twenty-job check | Job, logged, fixed, approved pause minutes, hand-calculated clock minutes, system flag, agree (Y/N) |

For the hand check, Excel's `NETWORKDAYS.INTL` with a holiday range does the day counting; add the part-days at each end by hand for the first few jobs, so the team understands the clock before it trusts a formula.

## Related guides in this series

- Before this: *Case Study: A University Moves Its Planned Maintenance Into MRI Evolution*
- Next: *Mobile Working With MRI Evo GO: The Field Basics*
- See also: *Client Portals With MRI Evolution Reach: Design for Trust*

## Diagrams for the illustrator

1. **The leak timeline.** Friday 22:40 to Sunday 07:10 with a stopwatch that greys out during the 27-hour pause; counters for elapsed (32:30), paused (27:00) and clock (5:30).
2. **Two verdict stamps.** MET and BREACHED on the same job card, with the approval field highlighted as the deciding item.
3. **Priority matrix.** Problem types against location criticality, coloured P1–P4.
4. **Working-hours strips.** Two two-week strips (normal week and Easter week) with counted hours shaded and the due marker.
5. **Denominator bars.** 90.0% and 85.3% side by side, with the 23 open-late jobs sliding into the second denominator.

## Sources

- MRI Evolution G-Cloud 15 service definition (January 2026): SLA control, real-time escalation, mobile: https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/709203/231765895062207-service-definition-document-2026-01-27-1906.pdf
- MRI Software, "MRI Evolution v7 – Your key to a connected ecosystem" (Agora Assistant, Customer Satisfaction), 31 March 2026: https://www.mrisoftware.com/ae/blog/mri-evolution-v7-your-key-to-a-connected-ecosystem/
- MRI Software, Evolution digital workforce (offline working with time stamping): https://www.mrisoftware.com/products/evolution/digital-workforce/
- Kent County Council, FM contract Appendix A, SLA and indicative scenarios (public document): https://democracy.kent.gov.uk/documents/s126498/Appendix%20A%20-%20SLA%20and%20Indicative%20Scenarios.pdf
- GOV.UK, UK bank holidays: https://www.gov.uk/bank-holidays

## Disclaimer

This article is general information, not contractual or legal advice. All organisations, jobs and figures are synthetic except where a public source is cited. Validate every rule against your contract, MRI Software's documentation and your own testing. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice, or for decisions based on this content. MRI Evolution is a product of MRI Software; SCAITECHS LTD is independent and not affiliated with MRI Software.
