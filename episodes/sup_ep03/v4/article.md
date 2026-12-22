# Worked Example: A Month-End KPI Failure in MRI Evolution and Microsoft Power BI

*By Flavio Negri, Director and Chief Architect, SCAITECHS LTD. Every organisation, person and figure is synthetic.*

Forty-one per cent. Last month the same measure read 94.6 per cent, and its usual range is 92 to 96. The pack is due to the operations board today, the board meets at ten tomorrow morning, and every screen in the CAFM platform is working.

This worked example follows one month-end KPI failure from the first call to the root cause actions: how support protected the deadline, how Level 1 found the clue in thirty-five minutes, how Level 3 proved two causes with read-only queries, why the arithmetic matters, how the corrected figure was reconciled before release, and what changed so it would not happen again. The SQL works on SQL SERVER, ORACLE and DB2 reporting stores with small changes, which are shown.

## The setting

| Item | Detail (synthetic) |
|---|---|
| Organisation | In-house property team of a fictional retail group |
| Estate | 180 stores |
| Platform | MRI Evolution: helpdesk, reactive and planned tasks |
| Reporting | Nightly extract at 02:00 to a reporting store; Microsoft Power BI semantic model; monthly property performance pack |
| Audience | Operations board: pack due on working day 2 (WD2), board meeting WD3 at 10:00 |
| Headline measure | Tasks completed within target (per cent) |
| Target source | A lookup of task category to target hours, kept by hand by the reporting team |
| Approval rule | A completion counts as within target only once an area supervisor has approved it |

Month-end is when the system is judged by people who never log in. Reports like this one are fragile by design: they join tasks, stores, categories and targets; some lookups live outside the platform; and they run against a fixed date. A change anywhere upstream can break them without a single error message.

## 1. Protect the deadline

**Priority.** P2, not P1. The platform works and stores are being looked after normally, but a key deliverable is failing on its due date with no acceptable workaround. The reason is written on the ticket.

**Two tracks from the first hour.**

| Deadline track | Diagnosis track |
|---|---|
| Head of property operations sends a holding message | Level 1, 2 and 3 work on the cause |
| Nothing about causes; none is known yet | No pressure to publish a guess |
| Both tracks meet at the 13:00 decision point | |

The holding message, three sentences: one figure in the pack is being validated against the source system; the pack will follow this afternoon; nothing is needed from the board.

**The 13:00 decision.** The service owner chooses between releasing a reconciled pack, or releasing it with the measure clearly marked as under review. The decision point exists to prevent the worst outcome: a rushed number at 11:00 that has to be corrected again at 16:00. A calm holding message before anyone notices shows that the team checks its own work. A second correction in the same week does the damage.

## 2. Level 1: thirty-five useful minutes

| Time | Move | Result |
|---|---|---|
| 08:40 | Rule out the obvious | Refresh history shows a scheduled refresh completed at 02:14. Not a refresh failure |
| 08:50 | Collect evidence | Screenshot of the measure with filters visible; refresh history entry; last month's issued pack (94.6%) |
| 09:00 | Ask what changed | Escape-route checks moved from paper into MRI Evolution on the 1st, as a new task category: three checks a week in every store |
| 09:15 | Route | To Level 2, with Level 3 (reporting) alerted; the new category in the first line |

Level 1 did not try to fix anything. It ruled out, collected, asked and routed.

**Weak and strong first lines.**

- Weak: "Report shows wrong percentage."
- Strong: "New task category live from the 1st (escape-route checks). KPI 41% against usual 92 to 96%. Refresh OK at 02:14. Pack due to the board today (WD2); meeting WD3 10:00."

The next person reads the first line and decides where to look. The evidence log travels with the ticket and later becomes the appendix of the root cause note.

## 3. The missing target

**Level 2** checked the platform first. The new category was configured correctly; tasks were raised and completed; most were finished well inside 24 hours. The platform was not the problem.

**Level 3** opened the semantic model. Each task's target came from the hand-kept lookup of categories and target hours. The new category was not in it. Its tasks had no target, and the measure compared hours taken with a blank.

### The fragile pattern

Illustrative DAX, not production code:

```
Within Target % =
DIVIDE (
    COUNTROWS ( FILTER ( Tasks,
        Tasks[HoursTaken] <= RELATED ( Targets[TargetHours] )
        && Tasks[Approved] ) ),
    COUNTROWS ( Tasks )
)
```

When a task has no matching target, `RELATED` returns blank. In this comparison the blank behaves like zero, so any task that took longer than zero hours counts as late, and it stays in the denominator. Two thousand three hundred tasks silently became failures.

### The robust pattern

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
    COUNTROWS ( FILTER ( Tasks, ISBLANK ( RELATED ( Targets[TargetHours] ) ) ) )
```

A missing target stays visible as its own count and never turns silently into a pass or a fail. Blank handling depends on the expression and data types, so test every measure with a category that deliberately has no target.

The refresh had succeeded. A refresh proves that the data arrived, like a delivery on time; it does not prove that the logic still fits what arrived.

## 4. Read-only proof

Level 3 confirmed the cause with three read-only queries against the nightly reporting copy, never against the live platform, so the diagnosis could not make anything worse. Table and column names belong to an invented reporting extract; adapt them to yours.

### Query 1: rebuild the headline with separate counts (SQL SERVER)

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

Result: completed 4,350; within target 1,784; no target 2,300; awaiting approval 146.

The date filter is half-open: on or after the first of the month, and before the first of the next. A task completed at 23:59:59 on the last day is never lost, whatever the column's precision. The same filter on other engines:

| Engine | Half-open month filter |
|---|---|
| SQL SERVER | `completed_at >= @from AND completed_at < @to` with `date` or `datetime2` parameters |
| ORACLE | `completed_at >= DATE '2026-10-01' AND completed_at < ADD_MONTHS(DATE '2026-10-01', 1)` |
| DB2 | `completed_at >= DATE('2026-10-01') AND completed_at < DATE('2026-10-01') + 1 MONTH` |

Avoid `BETWEEN '2026-10-01' AND '2026-10-31'` on a timestamp column: it stops at midnight at the start of the 31st.

### Query 2: categories with no target

```sql
SELECT t.category_code, COUNT(*) AS tasks
FROM   rpt.task_fact t
WHERE  NOT EXISTS (SELECT 1 FROM rpt.category_target g
                   WHERE g.category_code = t.category_code)
  AND  t.completed_at >= @from AND t.completed_at < @to
GROUP BY t.category_code
ORDER BY tasks DESC;
```

Result: one row, `ESCAPE_ROUTE_CHECK`, 2,300 tasks. That matches the estate: 180 stores × 3 checks a week × about 4.3 weeks ≈ 2,300.

### Query 3: completions awaiting approval at extract time

```sql
SELECT t.category_code, COUNT(*) AS awaiting, MIN(t.completed_at) AS first_completed
FROM   rpt.task_fact t
WHERE  t.is_approved = 0
  AND  t.completed_at >= @from AND t.completed_at < @to
GROUP BY t.category_code;
```

Result: 146 completions in the existing categories, all finished on the last day of the month. The audit trail in the platform showed supervisors approving them between 08:00 and 10:00 on the due date, after the 02:00 extract. This is a second, smaller cause.

## 5. Why 94 became 41

A cause should explain the whole gap, not just its direction.

| Step | Within target | Completed | Measure |
|---|---|---|---|
| Existing categories only | 1,930 | 2,050 | 94.1% |
| Add 2,300 new-category tasks, all scored as late | 1,930 | 4,350 | 44.4% |
| Remove 146 completions not yet approved at extract time | 1,784 | 4,350 | 41.0% |
| After the lookup fix, with approvals complete | 4,095 | 4,350 | 94.1% |

Checks: 1,930 ÷ 2,050 = 0.9415; 1,930 ÷ 4,350 = 0.4437; 1,930 − 146 = 1,784; 1,784 ÷ 4,350 = 0.4101; 4,095 ÷ 4,350 = 0.9414. The new checks themselves were healthy: 4,095 − 1,930 = 2,165 of 2,300 within target, also 94.1 per cent.

If the numbers had not closed, a third problem would still be hiding and the corrected pack would be wrong again. Here, two causes explain every point of the gap.

## 6. Reconcile, then release

1. **Authority.** The head of property operations confirmed the target for escape-route checks in writing. That gave Level 3 the authority to change a lookup behind a board measure.
2. **Fix.** The lookup was updated, the extract was re-run to bring in the 146 late approvals, and the model was then refreshed on demand. The measure read 94.1 per cent (4,095 of 4,350).
3. **Three checks before release.**
   - A: a direct count from the reporting store with the corrected lookup.
   - B: the Power BI measure after the refresh.
   - C: existing categories compared with their usual behaviour.
   A and B matched exactly; C showed nothing else had moved; the no-target count was zero. A and B prove the model matches the source; C proves the fix moved nothing it should not have.
4. **Release at 15:00 with a five-sentence correction note:** the figure has been corrected; a new task category had not yet been added to the report's target table; the category now has the agreed target; all figures have been reconciled with the source system; a check has been added so this cannot recur unnoticed. The note names no person and blames no system.

## 7. Root cause and the health panel

### Five whys, short version

1. Why was the KPI wrong? Tasks with no target were scored as late.
2. Why no target? The new category was not in the lookup.
3. Why not? The lookup is kept by hand, outside the platform.
4. Why was it not updated? The change checklist for new categories had no reporting step.
5. Why did nobody notice for a month? Nothing on the report showed tasks without a target.

### Actions, each with an owner

| Action | Owner | Due |
|---|---|---|
| Add "update reporting lookups" to the change checklist for new categories, stores and cost centres | Service owner | Next change board |
| Derive targets from the platform's own configuration where the release exposes them in reportable form; confirm for your release | Reporting lead | Next quarter |
| Supervisors close approvals by the end of WD1; final refresh after that | Head of property operations | Next month-end |
| Refresh failure emails to a group mailbox, not only the model owner | Reporting lead | This week |
| Data health panel on page one of the pack | Reporting lead | Before next month-end |

Microsoft documents that Power BI notifies the semantic model owner of refresh failures by default, emails when it disables a schedule after four consecutive failures, and allows other recipients to be added. An owner mailbox nobody reads defeats all of that.

### The data health panel

| Indicator | Should read | Catches |
|---|---|---|
| Tasks with no target | 0 | New categories, missing lookups |
| Tasks on unknown store | 0 | New stores, code changes |
| Completions awaiting approval | 0 on the final refresh | Close-off not finished |
| Negative durations | 0 | Time zone or entry errors |
| Last refresh | Within 24 hours | Failed or disabled refreshes |
| Rows against last month | Within 20% | Missing or duplicated loads |

Green means the headline is probably right. Red means nobody sends the pack until someone has looked. By the 15th of the month, the first tile would have read 1,140 and rising: two weeks before the deadline instead of the morning of it.

**Copy-ready panel query (SQL SERVER, same illustrative extract as above).** Run it after every refresh, or build the same counts as measures in the model:

```sql
DECLARE @anchor date = DATEADD(day, -7, GETDATE());   -- days 1 to 7 still check the month just closed
DECLARE @from date = DATEFROMPARTS(YEAR(@anchor), MONTH(@anchor), 1);
DECLARE @to   date = DATEADD(month, 1, @from);
SELECT
  SUM(CASE WHEN g.category_code IS NULL THEN 1 ELSE 0 END)           AS no_target,
  SUM(CASE WHEN s.store_code   IS NULL THEN 1 ELSE 0 END)            AS unknown_store,
  SUM(CASE WHEN t.is_approved = 0 THEN 1 ELSE 0 END)                 AS awaiting_approval,
  SUM(CASE WHEN t.hours_taken < 0 THEN 1 ELSE 0 END)                 AS negative_duration,
  COUNT(*)                                                           AS rows_in_month
FROM   rpt.task_fact t
LEFT JOIN rpt.category_target g ON g.category_code = t.category_code
LEFT JOIN rpt.store_dim       s ON s.store_code    = t.store_code
WHERE  t.completed_at >= @from AND t.completed_at < @to;
```

During the month, compare `rows_in_month` with the same day last month, not with last month's total, or every early run will look red. In the first seven days the query covers the whole closed month, so compare it with the full month before.

### The lookup register

Where a hand-kept lookup cannot yet be removed, register it: the report that uses it, where the true values live, the event that must trigger an update, its owner, and when it was last checked.

| Lookup | Used by | True values live in | Update triggered by | Owner | Last checked |
|---|---|---|---|---|---|
| Category target hours | Property performance pack, KPI page | Service level agreement schedule | New or changed task category | Reporting lead | 25th of each month |
| Store to region | Regional pages | Operations structure list | Store opened, closed or moved | Head of property operations | 25th of each month |

## 8. Three months later

- No corrections issued in the quarter.
- The pack went out on WD2 in three months out of three.
- Hand-kept lookups fell from four to two.
- The panel went red once, at the rehearsal on the 25th, for a newly opened store. It was fixed before month-end and never reached the board.

### The month-end runbook

| Day | Activity | Owner |
|---|---|---|
| 25th | Rehearsal on month-to-date data; health panel review | Reporting lead |
| 25th | Compare categories and stores in the platform with every reporting lookup | Reporting lead |
| Last day | No reference data changes over month-end without the reporting lead | Service owner |
| WD1 | Supervisors close completion approvals by 17:00 | Head of property operations |
| WD2 | Final refresh after the overnight extract; health panel; checks A, B and C; pack issued | Reporting lead; head of property operations |
| WD3 | Board meeting | Operations board |
| WD4 | Ten-minute review; update the runbook | Reporting lead |

### Eight questions for any wrong number, in order

1. Did it refresh, and when?
2. Is the row count plausible?
3. Do totals match a direct count from source?
4. Is every reference value matched?
5. Did reference data change this month?
6. Did the report or model change?
7. Are dates and time zones consistent?
8. Is it wrong for everyone, or only for some users (row-level security)?

Here, question 4 found it. Without an order, people usually start at question 6 and read every measure in the model.

### The same failure elsewhere (illustrative)

- A store missing from a regional SQL Server Reporting Services report because its new code was absent from a hard-coded list inside a stored procedure. Hard-coded lists are lookups too.
- Response times that appear to double after the clocks change, because one date column is stored in UTC and the other in local time.
- A manually re-run extract that appends a month instead of replacing it, doubling every count. The rows-against-last-month tile catches it.

## Checklist

- P2 by definition, reason on the ticket; deadline and diagnosis tracks split; 13:00 decision point.
- Level 1: rule out, collect, ask what changed, route with the clue first.
- Measures keep missing reference values visible; tested with a category that has no target.
- Read-only queries on a reporting copy; half-open date ranges.
- The arithmetic closes the whole gap before anything is released.
- Written authority before changing a lookup behind a board measure.
- Checks A, B and C before release; a plain correction note.
- Health panel on page one; lookup register; month-end runbook; refresh alerts to a group mailbox.

## Downloadable template idea

**Month-end reporting control pack:** the lookup register above as a spreadsheet; the month-end runbook with tick boxes and owners per working day; the eight-question diagnosis card for any wrong number; the holding message and the five-sentence correction note as fill-in-the-blanks text; and a reconciliation sheet for checks A, B and C that turns red when the direct count and the report differ.

## Diagrams for the illustrator

1. **Waterfall (hero).** 94.1% for existing categories; a grey block of 2,300 untargeted tasks drops it to 44.4%; 146 late approvals step it to 41.0%; then it returns to 94.1% after the fix, all labels checked.
2. **Two tracks.** Deadline lane and diagnosis lane meeting at a 13:00 line.
3. **Where the number comes from.** MRI Evolution → nightly extract → reporting store → Power BI model → pack, with the hand-kept lookup hanging off the side and its link to the new category broken.
4. **Health panel.** Six tiles on page one; the "no target" tile counting 76, 310, 620, 1,140 through the month.

## Sources

- Microsoft Learn, "Data refresh in Power BI" (notifications, additional recipients): https://learn.microsoft.com/en-us/power-bi/connect-data/refresh-data
- Microsoft Learn, "Configure scheduled refresh" (deactivation after four consecutive failures): https://learn.microsoft.com/en-us/power-bi/connect-data/refresh-scheduled-refresh
- Microsoft Learn, DAX function reference (RELATED, ISBLANK, DIVIDE): https://learn.microsoft.com/en-us/dax/
- MRI Software, MRI Evolution G-Cloud 15 service definition (reporting on Microsoft SQL SERVER; January 2026): https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/709203/231765895062207-service-definition-document-2026-01-27-1906.pdf

All web sources accessed 20 to 22 December 2026.

## Disclaimer

General information only, not professional advice. Every organisation, person, store, task and figure in this article is synthetic. Code is illustrative: test it against your own model and data before use. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice in this article, or for decisions based on it. MRI Evolution is a product of MRI Software; Microsoft Power BI, SQL SERVER and SQL Server Reporting Services are products of Microsoft; ORACLE is a product of Oracle; DB2 is a product of IBM. SCAITECHS LTD is independent and is not affiliated with or endorsed by MRI Software, Microsoft, Oracle or IBM.
