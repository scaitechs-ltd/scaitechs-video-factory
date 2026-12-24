---
title: The KPI Fell From 94% to 41%: Find Out Why Before the Board Meets
lead: A monthly figure collapses on the day the report is due, but every system works. Follow this invented case from the first call to the final fix. You will learn how to protect the deadline, prove the cause with read-only queries, and catch the next wrong number weeks earlier.
theme: powerbi
photo: plant
---
## A Healthy System Can Still Report a Wrong Number

Last month the measure “tasks completed within target” was 94.6%. Its normal range is 92% to 96%. Today it shows 41%. The board pack is due today, working day 2 (WD2). The board meets on WD3 at 10:00.

A property team looks after 180 sites in MRI Evolution, with helpdesk, reactive and planned tasks. Every night at 02:00, an extract fills a reporting database. Microsoft Power BI builds the monthly pack from it. The target hours for each task category come from a **lookup table** that the reporting team keeps by hand. A task counts as within target only after an area supervisor has approved it.

:::fig flow
{"title":"Where the Number Comes From","alt":"Architecture from left to right. MRI Evolution holds tasks and approvals. A nightly extract at 02:00 fills the reporting store, where a hand-kept lookup of target hours sits outside the platform. The Power BI model joins them and produces the monthly pack for the board. The hand-kept lookup is the weak point.","groups":[{"title":"MRI Evolution","icon":"wrench","color":"teal","items":[["clipboard-list","Tasks and categories"],["user-cog","Supervisor approvals"]]},{"title":"Reporting store","icon":"database","color":"navy","items":[["clock","Extract at 02:00"],["pencil","**Targets kept by hand**"]]},{"title":"Power BI","icon":"chart-column","color":"yellow","items":[["layers","Model and measures"],["file-text","Monthly board pack"]]}]}
:::

Reports like this are fragile. They join tasks, sites, categories and targets, and some of those live outside the platform. A change in any of them can break the result without an error message.

## Protect the Deadline While You Look

The ticket is **P2, not P1**. The platform works and sites are served normally. But a key deliverable is failing on its due date, and there is no acceptable workaround. Write that reason on the ticket.

:::fig columns
{"title":"Two Tracks From the First Hour","alt":"Two parallel tracks that meet at a decision point at 13:00. The deadline track: the head of property operations sends a holding message and says nothing about causes. The diagnosis track: support levels 1, 2 and 3 work on the cause without pressure to publish a guess.","cols":[{"title":"Deadline track","icon":"calendar","color":"yellow","fit":"Head of property operations","points":[["y","Send a holding message"],["n","No word about causes yet"],["-","Meet at 13:00"]]},{"title":"Diagnosis track","icon":"search","color":"blue","fit":"Support levels 1, 2 and 3","points":[["y","Work on the cause"],["n","No pressure to guess"],["-","Meet at 13:00"]]}]}
:::

The holding message has three sentences. One figure is being validated against the source system. The pack will follow this afternoon. The board does not need to do anything.

At 13:00 the service owner chooses: release a reconciled pack, or release it with the measure clearly marked as under review. This prevents the worst result, a rushed number at 11:00 that is corrected again at 16:00.

## Ask What Changed

Level 1 needs 35 minutes, and does not try to repair anything.

| Time | Action | Result |
|---|---|---|
| 08:40 | Rule out the obvious | The refresh finished at 02:14, so it did not fail |
| 08:50 | Collect evidence | Screenshot with filters, refresh history, last month's pack |
| 09:00 | Ask what changed | A new task category since the 1st: escape-route checks, three a week at every site |
| 09:15 | Route | To Level 2, with Level 3 (reporting) informed |

The next person reads the first line of the ticket and decides where to look.

:::fig change
{"title":"Put the Clue in the First Line","alt":"Comparison of a weak and a strong first line on a ticket. Weak: report shows wrong percentage. Strong: a new task category is live since the 1st; the KPI shows 41 per cent against a usual 92 to 96; the refresh was fine at 02:14; the pack is due today and the meeting is on working day 3 at 10:00.","left":"Weak","right":"Strong","rows":[["x","“Wrong percentage”","trending-down","41%, usually 92 to 96%"],["x","No recent change named","flag","New category since the 1st"],["x","Refresh not mentioned","circle-check","Refresh fine at 02:14"],["x","No deadline","calendar","Due today, board WD3 10:00"]]}
:::

Keep an evidence log with the ticket. It later becomes the appendix of the root cause note.

## A Missing Target Looked Like a Failure

Level 2 checks the platform. The new category is set up correctly, and most of its tasks finish well inside 24 hours. The platform is not the problem.

Level 3 opens the Power BI model. The new category is **not in the lookup**. Its tasks have no target, so the measure compares hours with a blank.

```
Within Target % =
DIVIDE (
    COUNTROWS ( FILTER ( Tasks,
        Tasks[HoursTaken] <= RELATED ( Targets[TargetHours] )
        && Tasks[Approved] ) ),
    COUNTROWS ( Tasks )
)
```

With no matching target, `RELATED` returns blank. In this comparison, blank behaves like zero. Each task that took longer than zero hours counts as late, and it stays in the total. In this way, 2,300 tasks became failures without any warning.

The safer version counts missing targets on their own. They never become a pass or a fail.

```
Tasks With Target =
    COUNTROWS ( FILTER ( Tasks, NOT ISBLANK ( RELATED ( Targets[TargetHours] ) ) ) )

Within Target =
    COUNTROWS ( FILTER ( Tasks,
        NOT ISBLANK ( RELATED ( Targets[TargetHours] ) )
        && Tasks[HoursTaken] <= RELATED ( Targets[TargetHours] )
        && Tasks[Approved] ) )

Within Target % = DIVIDE ( [Within Target], [Tasks With Target] )

Tasks With No Target =
    COALESCE (
        COUNTROWS ( FILTER ( Tasks, ISBLANK ( RELATED ( Targets[TargetHours] ) ) ) ),
        0
    )
```

:::tip
Blank handling depends on the expression and the data types. Test every measure with a category that has no target on purpose. The code here is illustrative.
:::

A successful refresh proves only that the data arrived. It does not prove that the logic still fits the data.

## Prove It With Read-Only Queries

Level 3 uses the nightly reporting copy, never the live platform. The diagnosis cannot make anything worse. The names below belong to an invented extract, so adapt them.

### Rebuild the Headline With Separate Counts

```sql
DECLARE @from date = '2026-10-01', @to date = '2026-11-01';  -- illustrative month
SELECT COUNT(*)                                                            AS completed,
       SUM(CASE WHEN g.target_hours IS NOT NULL AND t.is_approved = 1
                 AND t.hours_taken <= g.target_hours THEN 1 ELSE 0 END)    AS within_target,
       SUM(CASE WHEN g.target_hours IS NULL THEN 1 ELSE 0 END)             AS no_target,
       SUM(CASE WHEN t.is_approved = 0 THEN 1 ELSE 0 END)                  AS awaiting_approval
FROM   rpt.task_fact t
LEFT JOIN rpt.category_target g ON g.category_code = t.category_code
WHERE  t.completed_at >= @from
  AND  t.completed_at <  @to;
```

Result: 4,350 completed, 1,784 within target, 2,300 with no target, 146 waiting for approval.

:::warn
**Do not use BETWEEN with the last day of the month on a timestamp column.** `BETWEEN '2026-10-01' AND '2026-10-31'` stops at midnight at the start of the 31st. Use “on or after the first” and “before the first of the next month”.
:::

| Engine | Filter for one month |
|---|---|
| SQL SERVER | `completed_at >= @from AND completed_at < @to` with `date` or `datetime2` parameters |
| ORACLE | `completed_at >= DATE '2026-10-01' AND completed_at < ADD_MONTHS(DATE '2026-10-01', 1)` |
| DB2 | `completed_at >= DATE('2026-10-01') AND completed_at < DATE('2026-10-01') + 1 MONTH` |

### List the Categories With No Target

```sql
SELECT t.category_code, COUNT(*) AS tasks
FROM   rpt.task_fact t
WHERE  NOT EXISTS (SELECT 1 FROM rpt.category_target g
                   WHERE g.category_code = t.category_code
                     AND g.target_hours IS NOT NULL)
  AND  t.completed_at >= @from AND t.completed_at < @to
GROUP BY t.category_code
ORDER BY tasks DESC;
```

One row returns: `ESCAPE_ROUTE_CHECK`, 2,300 tasks. That fits the estate: 180 sites × 3 checks × about 4.3 weeks.

### Find the Completions Still Waiting

```sql
SELECT t.category_code, COUNT(*) AS awaiting, MIN(t.completed_at) AS first_completed
FROM   rpt.task_fact t
WHERE  t.is_approved = 0
  AND  t.completed_at >= @from AND t.completed_at < @to
GROUP BY t.category_code;
```

This finds a second, smaller cause. In the existing categories, 146 tasks finished on the last day of the month. Supervisors approved them between 08:00 and 10:00 on the due date, after the 02:00 extract.

## Explain Every Point of the Gap

:::fig bars
{"title":"Two Causes Explain the Whole Fall","alt":"Bar chart of the measure in four steps. Existing categories only: 94.1 per cent. After adding 2,300 tasks with no target, all counted as late: 44.4 per cent. After removing 146 completions not yet approved: 41.0 per cent. After the fix, with approvals complete: 94.1 per cent again.","items":[["Existing categories",94.1,"94.1%"],["Add 2,300 with no target",44.4,"44.4%",true],["Remove 146 not approved",41.0,"41.0%",true],["After the fix",94.1,"94.1%"]],"why":"If the steps do not reach 41.0%, a cause is still hidden.","note":"Illustrative figures."}
:::

| Step | Within target | Completed |
|---|---|---|
| Existing categories | 1,930 | 2,050 |
| With the new category, all late | 1,930 | 4,350 |
| Without 146 unapproved tasks | 1,784 | 4,350 |
| After the fix | 4,095 | 4,350 |

The new checks were healthy too: 2,165 of 2,300 were within target, also 94.1%. If the arithmetic does not close, a third problem remains, and the corrected pack will be wrong again.

## Reconcile First, Then Release

:::fig steps
{"title":"From Cause to Released Pack","alt":"Five steps. The head of property operations confirms the target in writing. The lookup is updated, the extract is run again to bring in the late approvals, and the model is refreshed on demand. Check A and B: a direct count from the reporting store, checked against the totals in MRI Evolution, equals the Power BI measure. Check C: existing categories have not moved. At 15:00 the pack is released with a short correction note. The written confirmation is marked as critical.","items":[["pencil","Confirm the target in writing"],["refresh-cw","Update lookup, re-run extract, refresh"],["git-compare","A and B: count matches measure"],["scale","C: nothing else moved"],["mail","Release at 15:00 with a note"]],"hot":0,"hotlabel":"authority first","cols":5,"bg":"blue"}
:::

Level 3 needs that written authority, because the lookup stands behind a board measure. The extract must run again before the model is refreshed. Without it, the 146 late approvals stay missing. Checks A and B prove that the model matches the reporting store.

Both would miss a stale or doubled extract, so also compare the completed and approved totals with MRI Evolution. Check C proves that the fix moved nothing else. The count of tasks with no target must be zero.

The note has five sentences: the figure is corrected; a new category was missing from the target table; it now has the agreed target; all figures match the source system; a new check prevents a repeat. It names no person and blames no system.

## Repair the Cause, Not Only the Number

Ask “why” five times. Tasks with no target were scored as late. The new category was not in the lookup. The lookup is kept by hand, outside the platform. The change checklist had no reporting step. Nothing on the report showed the missing targets.

| Action | Owner | Due |
|---|---|---|
| Add “update reporting lookups” to the checklist for new categories, sites and cost centres | Service owner | Next change board |
| Take targets from the platform where it can report them (confirm for your release) | Reporting lead | Next quarter |
| Close approvals by the end of WD1, then run the final refresh | Head of property operations | Next month-end |
| Send refresh failures to a group mailbox | Reporting lead | This week |
| Put a data health panel on page one | Reporting lead | Before next month-end |

Power BI sends refresh failures to the owner of the semantic model by default. It also emails when it switches off a schedule after four failures in a row. You can add other recipients. If nobody reads the owner's mailbox, all of this is lost.

## Put a Health Panel on Page One

:::fig quad
{"title":"Six Tiles That Catch the Next Error","alt":"Six health indicators for page one of the report. Tasks with no target should be zero and catch new categories. Tasks on an unknown site should be zero and catch new sites. Completions awaiting approval should be zero on the final refresh. Negative durations should be zero and catch time zone or entry errors. The last refresh should be within 24 hours. Rows should be within 20 per cent of last month and catch missing or duplicated loads.","items":[["target","No target: 0","New categories, missing lookups","coral"],["map-pin","Unknown site: 0","New sites, changed codes","blue"],["user-cog","Awaiting approval: 0","On the final refresh","yellow"],["timer","Negative time: 0","Time zone or entry errors","purple"],["refresh-cw","Refresh: under 24 hours","Failed or disabled refreshes","teal"],["files","Rows: within 20%","Missing or double loads","green"]]}
:::

If one tile is red, nobody sends the pack until someone has looked. Here, the first tile would have shown 1,140 by the 15th, two weeks before the deadline.

```sql
-- days 1 to 7 still check the month that has just closed
DECLARE @anchor date = DATEADD(day, -7, GETDATE());
DECLARE @from   date = DATEFROMPARTS(YEAR(@anchor), MONTH(@anchor), 1);
DECLARE @to     date = DATEADD(month, 1, @from);
SELECT
  SUM(CASE WHEN g.target_hours IS NULL THEN 1 ELSE 0 END)            AS no_target,
  SUM(CASE WHEN s.store_code   IS NULL THEN 1 ELSE 0 END)            AS unknown_store,
  SUM(CASE WHEN t.is_approved = 0 THEN 1 ELSE 0 END)                 AS awaiting_approval,
  SUM(CASE WHEN t.hours_taken < 0 THEN 1 ELSE 0 END)                 AS negative_duration,
  COUNT(*)                                                           AS rows_in_month
FROM   rpt.task_fact t
LEFT JOIN rpt.category_target g ON g.category_code = t.category_code
LEFT JOIN rpt.store_dim       s ON s.store_code    = t.store_code
WHERE  t.completed_at >= @from AND t.completed_at < @to;
```

Run it after every refresh (SQL SERVER). During the month, compare the rows with the **same day last month**, not with last month's total. Otherwise, every early run looks red. In the first seven days, the query covers the whole closed month, so compare it with the full month before.

### Register the Lookups You Cannot Remove

| Lookup | True values live in | Update when | Owner |
|---|---|---|---|
| Category target hours, for the KPI page | Service level agreement schedule | A category is new or changed | Reporting lead |
| Site to region, for the regional pages | Operations structure list | A site opens, closes or moves | Head of property operations |

Both are checked on the 25th of each month.

## Make Month-End Routine

| Day | Activity | Owner |
|---|---|---|
| 25th | Rehearse on the data so far; review the panel; compare lookups with the platform | Reporting lead |
| Last day | No reference data changes without the reporting lead | Service owner |
| WD1 | Approvals closed by 17:00 | Head of property operations |
| WD2 | Final refresh, panel, checks A, B and C, pack issued | Reporting lead and head of property operations |
| WD3 | Board meeting | Operations board |
| WD4 | Ten-minute review, runbook updated | Reporting lead |

In the next three months the pack was on time each month, with no corrections. Hand-kept lookups fell from four to two. The panel went red once, at the rehearsal, for a newly opened site. The board never saw it.

:::checklist
{"title":"Eight questions for any wrong number, in this order","items":[["refresh-cw","Did it refresh, and when?"],["files","Is the number of rows plausible?"],["scale","Do totals match a direct count from the source?"],["target","Does every reference value have a match?"],["flag","Did reference data change this month?"],["git-branch","Did the report or the model change?"],["clock","Are dates and time zones consistent?"],["lock","Is it wrong for everyone, or only for some users?"]]}
:::

Question four found this problem. Without an order, people often start at question six and read every measure in the model.

The same failure has other forms:

- A site is missing from a SQL Server Reporting Services report, because its code is not in a list inside a stored procedure.
- Response times seem to double after a clock change, because one date is in UTC and the other in local time.
- An extract run again by hand adds a second copy of the month. The rows tile catches it.

Read next: [exception dashboards](/insights-dq-exception-dashboards) and [good Level 1 to 3 support](/insights-good-level-1-to-3-support).

## Sources

- [Microsoft Learn, Data refresh in Power BI](https://learn.microsoft.com/en-us/power-bi/connect-data/refresh-data)
- [Microsoft Learn, Configure scheduled refresh](https://learn.microsoft.com/en-us/power-bi/connect-data/refresh-scheduled-refresh)
- [Microsoft Learn, DAX function reference](https://learn.microsoft.com/en-us/dax/)
- [MRI Evolution G-Cloud 15 service definition (January 2026)](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/709203/231765895062207-service-definition-document-2026-01-27-1906.pdf)
