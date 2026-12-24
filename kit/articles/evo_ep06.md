---
title: Helpdesk, Reactive Jobs and SLAs in MRI Evolution: Define the Clock
lead: Give callers a fast answer and give the contract figures that both sides accept. This guide shows how to set priorities, define the service clock, control pauses and report one compliance figure from MRI Evolution that survives an audit.
theme: evolution
photo: plant
---
## Two Managers, One Job, Two Answers

Friday, 22:40. Water comes through an office ceiling. The call is logged as priority 2: attend within 4 hours, fix within 24 hours, with the clock running day and night. An engineer makes it safe, but the burst pipe is in the flat above. Nobody can get in until Sunday morning.

On Monday, manager A says the job missed its target by 8 hours 30 minutes. Manager B says it met the target with 18 hours 30 minutes to spare. Both read the system correctly. They use different clocks, because nobody wrote the clock down.

| Event | Time |
|---|---|
| Logged | Friday 22:40 |
| Attended and made safe | Saturday 01:10 |
| Clock paused: no access to the flat above | Saturday 02:30 |
| Clock resumed: access obtained | Sunday 05:30 |
| Fixed | Sunday 07:10 |

:::fig bars
{"title":"One Leak, Two Ways to Count It","alt":"Three horizontal bars for the same job. Elapsed time from call to fix is 32 hours 30 minutes. The pause for no access is 27 hours. The clock time that remains is 5 hours 30 minutes. The fix target is 24 hours.","items":[["Elapsed time",32.5,"32 h 30",true],["Paused, no access",27,"27 h 00"],["Clock time",5.5,"5 h 30"]],"why":"The fix target is 24 hours. The approval of the pause decides the result.","note":"Illustrative figures."}
:::

One field decides who is right. Suppose the contract allows access pauses, and the named person approved this one with a reason. Then the job met its target. Without that approval, manager A is right.

## Record Every Step When It Happens

A service level agreement (SLA) is a promise about time. You measure it between timestamps, so each step of a reactive job needs its own.

:::fig steps
{"title":"The Timestamps of a Reactive Job","alt":"Eight steps in order. Logged: both clocks start. Triaged: priority and targets are set. Dispatched to an engineer. Attended: the attend clock ends; this is the first of three taps on site. Made safe: interim target where used. Fixed: the fix clock ends. Closed: administrative. Feedback from the requester.","items":[["phone","Logged: both clocks start"],["filter","Triaged: priority and targets set"],["truck","Dispatched"],["map-pin","Attended: attend clock ends"],["shield-check","Made safe: interim target"],["wrench","Fixed: fix clock ends"],["archive","Closed: administrative"],["star","Feedback: satisfaction"]],"hot":3,"hotlabel":"First tap on site"}
:::

The system stamps logging, dispatch and closure itself. Attended, made safe and fixed exist only if the engineer on site taps them at that moment. An engineer who arrives at 09:00 and types it at 17:00 turns a measurement into an estimate. Every chart then repeats the error.

MRI describes real-time SLA monitoring and automatic escalation for business-critical calls. Both depend on those three taps. A basement with no signal is no excuse. MRI's mobile material describes offline work: the device stamps the date and time, then synchronises when the connection returns. Train the taps, audit them and discuss them in team talks.

Good evidence also includes photographs before and after, a completion code with notes, and a sign-off by the site contact where the contract needs it.

## Triage in Under Two Minutes

Triage means deciding what the problem is, where it is and how urgent it is. These are the most valuable two minutes in reactive work. The operator does four things:

1. Pick the **location** from the hierarchy, and never type it.
2. Link the **asset** if the caller can identify it, so its breakdown history grows.
3. Choose the **problem type** from a controlled list.
4. Record a **contact** for updates.

### Take the Priority From a Matrix

Each problem type has a default priority. The criticality of the location then moves it up or down. A danger to people is always P1, whatever the location.

:::fig matrix
{"title":"Problem Type Meets Location","alt":"A priority matrix with three locations. Loss of heating is P1 in a care ward, P2 in an office and P3 in a store room. A water leak is P1 in a care ward, P2 in an office and P3 in a store room. A lift fault is P1 in a care ward, P2 in an office and P3 in a store room.","heads":["Care ward","Office","Store room"],"rows":[{"icon":"thermometer","label":"Loss of heating","color":"coral","cells":["**P1**","P2","P3"]},{"icon":"droplets","label":"Water leak","color":"blue","cells":["**P1**","P2","P3"]},{"icon":"arrow-up","label":"Lift fault","color":"purple","cells":["**P1**","P2","P3"]}],"note":"Illustrative priorities."}
:::

For example, a caller says that the server room is getting hot. Loss of cooling is P2 by default. The room is flagged as highly critical, so the job becomes P1 automatically. Nobody has to decide under pressure.

### Keep the List Short

About thirty problem types usually work: people can remember a short list. Review it twice a year against real calls, and watch the share logged as “Other”. Above about 3%, a new type is hiding in the free text. Read those calls and add it.

:::warn
**Triage can be a contract measure in itself.** One public sector FM contract schedule counts a wrong priority as a performance failure in its own right.
:::

MRI Evolution v7 introduces Agora Assistant, which MRI presents as an intelligent, helpdesk-style assistant. If it suggests problem types or priorities, hold it to the same list and matrix. Each week, compare a sample of its suggestions with the choice of an experienced operator.

## Write the Clock on One Page

For each priority, one page answers four questions. How fast must someone attend? How fast must they fix it? Which hours count? When may the clock pause, and who approves the pause?

| Priority | Attend | Fix | Clock hours | Pauses allowed |
|---|---|---|---|---|
| P1 emergency | 2 h | 6 h | 24/7 | None |
| P2 urgent | 4 h | 24 h | 24/7 | Access, approved |
| P3 routine | 1 working day | 5 working days | Mon to Fri, 08:00 to 18:00 | Access or parts, approved |
| P4 planned | 5 working days | 20 working days | Mon to Fri, 08:00 to 18:00 | Approved |

These values are an example. For a public reference, one council's published schedule sets its top priority at 2 hours to attend (3 hours for the non-core category) and 6 hours to rectify. It allows 1 hour to release a person trapped in a lift.

Both sides sign the page before anyone configures the system. Then **lock the targets** in Evolution, so nobody can quietly extend them on one job. A later change needs the same two signatures. It starts on the first day of a month and applies only to new calls.

:::tip
**Add the line most people forget.** On an office-hours clock, a call logged at 19:00 starts to count at 08:00 on the next working day.
:::

### Count Five Working Days by Hand

A P3 fix target of five working days, from 08:00 to 18:00, is 50 counted hours. The call is logged on a Thursday at 16:30.

| Day | Normal week | Week of Good Friday |
|---|---|---|
| Thursday, from 16:30 | 1.5 h | 1.5 h |
| Friday | 10 h | 0 (holiday) |
| Saturday and Sunday | 0 | 0 |
| Monday | 10 h | 0 (holiday) |
| Tuesday and Wednesday | 20 h | 20 h |
| Thursday | 8.5 h, **due at 16:30** | 10 h |
| Friday | | 10 h |
| Saturday and Sunday | | 0 |
| Monday | | 8.5 h, **due at 16:30** |

In the Easter example, the job is due eleven days after the call. A calendar without the holidays would show a breach on a job that the contract calls on time.

:::warn
**Hold one calendar for each jurisdiction.** Easter Monday is a bank holiday in England, Wales and Northern Ireland, but not in Scotland. Name one person who updates the calendars every year.
:::

## Control Who Stops the Clock

Keep the pause reasons few: no access, awaiting parts, awaiting client decision. An engineer may request a pause. Only a named supervisor approves it.

:::fig chain
{"title":"A Pause That Counts","alt":"A chain of four boxes: the engineer requests a pause with a reason, the named supervisor approves within one hour, the clock stops, counted from the time of the request, and the clock resumes with a second timestamp. With approval the pause is taken off the clock time. Without approval the clock keeps running.","items":[["wrench","Request","engineer gives a reason"],["user-cog","Approve","named supervisor, within an hour"],["hourglass","Stop","from the request time"],["play","Resume","second timestamp"]],"key":1,"good":"**Approved.** The pause comes off the clock.","bad":"**Not approved.** The clock keeps running."}
:::

Each job keeps the reason, the approver and both timestamps.

## Escalate on the Same Clock

An escalation warns someone senior while there is still time to act. A common pattern alerts a supervisor at 50% of the target and a manager at 80%. For a 4-hour attend target, that is 2 h 00 and 3 h 12.

:::case
{"title":"140 Emails at 08:01 on Monday","what":"A team switched on escalation for routine jobs. On Monday morning, 140 alerts arrived at once.","why":"The alerts counted every hour, weekend included. The targets counted office hours only.","fix":"The alerts now use the working calendar. The tests gained a Thursday-afternoon call and a call on the eve of a bank holiday."}
:::

Send alerts to named people, because nobody owns a shared mailbox. Emergencies go to the duty manager's phone. Routine alerts go to the supervisor of the contract.

## Agree What You Divide By

A team closed 412 routine jobs this month, 371 of them inside target. Another 23 jobs are still open and already late. The contract must say which basis it uses.

:::fig bars
{"title":"The Same Month on Three Bases","alt":"Three bars for one month. On closed jobs only, 371 of 412 gives 90.0 percent. With 19 duplicates removed, 352 of 393 gives 89.6 percent. On the target basis, which adds 23 open late jobs, 371 of 435 gives 85.3 percent.","items":[["Closed jobs, 371 of 412",90.0,"90.0%"],["Without duplicates, 352 of 393",89.6,"89.6%"],["Target basis, 371 of 435",85.3,"85.3%",true]],"why":"The target basis adds the 23 jobs that are open and already late. In this example, all 435 jobs fell due this month.","note":"Illustrative figures.","bg":"blue"}
:::

We recommend the **target basis**. It reports a breach in the month it happens, not in the month someone closes the job. Otherwise the worst jobs hide in next month's figures, or never appear.

**Duplicates flatter the figure.** Three people report one fault, and two of the jobs are closed within minutes as “fixed inside target”. In this month, 19 of the 412 closed jobs were such duplicates. Give duplicates their own closure code, link them to the first job and leave them out of every SLA calculation.

Track the duplicate rate for each building too. A high rate shows a visible problem, and that nobody has told the occupants it is in hand.

**First-time fix needs the asset link.** Of 1,000 completed jobs, 96 needed a second visit and 44 had the same fault again within 14 days. That leaves 860, or 86.0%. Without the asset link, the 44 repeats look like new jobs and the score looks too good.

## Calculate “Met” in One Place

Every screen must read the same flag: helpdesk views, Evolution dashboards, the client portal and Power BI. This is an illustrative shape:

```sql
CASE
  WHEN fix_target_minutes IS NULL THEN 'Check: no target'
  WHEN fixed_at IS NOT NULL
       AND clock_minutes(logged_at, fixed_at, calendar_id, approved_pauses)
           <= fix_target_minutes
    THEN 'Met'
  WHEN fixed_at IS NULL
       AND clock_minutes(logged_at, CURRENT_TIMESTAMP, calendar_id, approved_pauses)
           > fix_target_minutes
    THEN 'Breached (open)'
  WHEN fixed_at IS NULL THEN 'Open, in target'
  ELSE 'Breached'
END AS met_flag
```

Here `clock_minutes` stands for the working-calendar calculation of your platform. Where Evolution has its own SLA fields, use them and do not recalculate.

:::tip
**Check twenty jobs by hand before every monthly meeting.** Pick them at random from a plain export and work out the clock. If even one differs from the system, find out why before you show the figure.
:::

For the hand check, `NETWORKDAYS.INTL` in Excel counts the days with a holiday range. Add the part-days at each end by hand for the first few jobs. The team then understands the clock before it trusts a formula.

## Watch for Three Habits That Break the Figures

:::fig quad
{"title":"Three Ways to Lose Trust in an SLA","alt":"Three warnings. Priority inflation: urgent calls doubled in six months and on-time work fell from 94 to 79 percent. Unapproved pauses: a provider reported 97 percent and the audit found 88 percent, a gap of 61 jobs. Late updates: statuses typed at the end of the day are fiction.","items":[["trending-up","Priority inflation","Urgent calls doubled. On-time work fell from 94% to 79%.","coral"],["hourglass","Unapproved pauses","Reported 97%, audited 88%. The gap was 61 jobs.","purple"],["clock","Late updates","Statuses typed from the van at day's end.","navy"]],"note":"Illustrative figures.","bg":"yellow"}
:::

The cure is the same: write the rule down, review it monthly, and discuss it inside the team before a figure reaches a client. For priorities, compare the urgent calls with the matrix.

Change a definition only on the first day of a reporting month, so no figure mixes two rules. Version 7 also has an expanded Customer Satisfaction module. If you use it, define its score the same way, and say whether an unanswered survey counts.

## Roll It Out in Four Weeks

:::fig steps
{"title":"Four Weeks to a Clock You Can Defend","alt":"Four weekly steps. Week one: agree the clock page, problem types, matrix, pause reasons and approvers. Week two: configure calendars, targets, locks and escalation. Week three: run the test pack and train people on the three taps. Week four: begin a parallel run of both reporting bases and check twenty jobs by hand.","items":[["pencil","Agree the clock page and matrix"],["settings","Configure calendars, targets, locks, alerts"],["scan-search","Test hard cases, train the taps"],["git-compare","Compare both bases, check twenty jobs"]],"cols":4,"bg":"green"}
:::

The parallel run of both bases lasts one month. Go live on the first day of the next reporting month. In week three, test these cases:

- a call on a Thursday afternoon
- a call on the eve of a bank holiday
- a call out of hours on an office-hours clock
- one approved pause and one unapproved pause
- a returning fault on a linked asset

:::checklist
{"title":"Before you report the first figure","items":[["map-pin","Three taps made on site, and offline work tested"],["list-checks","About thirty problem types, with “Other” below 3%"],["file-text","One-page clock signed: targets, hours, holidays, pauses"],["lock","Targets locked, and changes for new calls only"],["user-cog","Pauses approved by a named supervisor within an hour"],["bell","Escalation on the same calendar, to named people"],["target","One met flag, on the target basis, used everywhere"],["search","Twenty jobs checked by hand each month"],["message-circle","Agora Assistant suggestions, if used, sampled weekly"]]}
:::

The next step is what clients see: [client portals with MRI Evolution Reach](/insights-mri-evolution-reach-client-portals). For planned work, read [three layers and one control total](/insights-mri-evolution-ppm-schedules).

## Sources

- [MRI Evolution, G-Cloud 15 service definition, January 2026](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/709203/231765895062207-service-definition-document-2026-01-27-1906.pdf)
- [MRI Software, MRI Evolution v7, 31 March 2026](https://www.mrisoftware.com/ae/blog/mri-evolution-v7-your-key-to-a-connected-ecosystem/)
- [MRI Software, Evolution digital workforce](https://www.mrisoftware.com/products/evolution/digital-workforce/)
- [MRI Software, MRI Evolution product page](https://mrisoftware.com/products/evolution)
- [MRI Software, software for service providers](https://www.mrisoftware.com/uk/facilities-management-software-for-service-providers/)
- A public sector FM contract, published SLA appendix with example scenarios
- [GOV.UK, UK bank holidays](https://www.gov.uk/bank-holidays)
