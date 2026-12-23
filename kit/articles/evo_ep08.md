---
title: A Phone Dashboard for Engineers With MRI Evolution and Power BI
lead: The mobile app shows the job in front of an engineer. It may not answer “what on my list is already late?” Build a small, read-only Power BI report that does, on a phone, in seconds. You get the definitions, the model, tested measures and the security rules.
theme: powerbi
photo: network
---
## Check the Built-In Tools First

Before you build outside MRI Evolution, look inside it.

:::fig columns
{"title":"Three Places to Answer a Question","alt":"Comparison of three options. Evolution dashboards and Agora Insights in version 7: views inside the product on live data, you own only the configuration. SSRS reports: scheduled, printable reports with parameters from the product database, you own the report definitions. Power BI: combines sources, has phone layouts and matches management reports, but uses an extract and you own the whole pipeline.","cols":[{"title":"Built-in dashboards","icon":"monitor","color":"teal","fit":"Agora Insights, version 7","points":[["y","Live data in the product"],["y","Only configuration to own"]]},{"title":"SSRS reports","icon":"file-text","color":"blue","fit":"MRI's reporting engine","points":[["y","Scheduled and printable"],["-","You own report definitions"]]},{"title":"Power BI","icon":"smartphone","color":"yellow","fit":"Phones and mixed sources","points":[["y","Combines several sources"],["y","Matches management reports"],["n","Works on an extract"],["n","You own the whole pipeline"]]}]}
:::

SSRS is SQL Server Reporting Services. Test your questions against the built-in tools, and note which ones they answer. Build outside only for a reason you could say aloud in a meeting:

- Power BI already carries your management reports.
- You must add data that Evolution does not hold, such as overtime or vehicle tracking.
- A measure must match an existing report to the last decimal.
- Phone layouts matter more than the product's own views allow.

Record the reason, and test it again at every upgrade.

:::warn
**The report is read-only.** Engineers still accept, update and complete jobs in the app. If a supervisor needs the status minute by minute, use the product's live views.
:::

## Agree Seven Questions Before Any Visual

In this invented example, 38 engineers and 5 supervisors are the audience. Two workshops of 40 minutes produce seven questions. Version one answers these and nothing else.

:::checklist
{"title":"The seven questions","items":[["clipboard-list","Engineers: what is on my list today?"],["hourglass","Engineers: what is already late?"],["shield-check","Engineers: which statutory tasks are coming?"],["gauge","Engineers: how am I doing?"],["repeat","Engineers: which equipment keeps breaking?"],["users","Supervisors: who has too much work?"],["bell","Supervisors: which jobs will soon miss their target?"]]}
:::

Copy the definitions word for word from your management reporting. If a measure has no written meaning, it gets no visual.

| Measure | Definition |
|---|---|
| Overdue | Open, with a target date before today |
| Response compliance | Of the jobs whose attend target had passed at the last refresh, the share where it was met |
| First-time fix | Completed reactive jobs with no follow-on and no repeat (same asset and problem) within 14 days, divided by all completed reactive jobs |
| Repeat-failure asset | Three or more reactive jobs on the asset within 90 days |
| Breach watch | Open jobs whose next target is within 2 hours |

## Use a Data Route That Somebody Owns

On a hosted service, a direct connection from Power BI to the production database is normally not allowed, for good reasons. Agree a supported, read-only route in writing with MRI and your IT team. It can be a scheduled extract, a reporting copy or an interface, depending on your contract.

:::fig chain
{"title":"From Evolution to the Phone","alt":"A chain of five boxes: hosted MRI Evolution; an agreed read-only extract or reporting copy; a staging database with a named owner and an alert on a failed load, where codes become names and each time is converted once, to UK time for display and UTC for comparison; the Power BI semantic model with scheduled refresh; and the Power BI app on the phone. Staging is highlighted.","items":[["cloud","Evolution","hosted by MRI"],["download","Extract","agreed and read-only"],["database","Staging","owner, alert, names, times"],["layers","Model","scheduled refresh"],["smartphone","App","viewers only"]],"key":2,"good":"**A load fails.** The owner gets an alert.","bad":"**A daily export by hand.** It ends with the first holiday."}
:::

Microsoft documents up to **8 scheduled refreshes a day on shared capacity**. Premium, Premium Per User and Fabric capacity allow up to **48**. Check user licences too: on shared capacity, every reader needs Power BI Pro or Premium Per User. In a Premium Per User workspace, every reader needs Premium Per User.

| Schedule | Refreshes a day | Fits shared capacity? |
|---|---|---|
| Every 2 hours, 07:00 to 17:00 | 6 | Yes, 2 spare |
| Hourly, 07:00 to 18:00 | 12 | No, needs the larger capacity |

Data that is two hours old is fine for planning a day, but wrong for emergencies. Show the last refresh time on every page, with one sentence: *for live job status, use the app*.

## Build a Star, With Filters One Way

A **star model** has one table of events in the centre and descriptive tables around it.

:::fig hub
{"title":"Jobs in the Centre","alt":"A star model. The Jobs table is in the centre, one row for each job, 93,366 rows in the invented year. Four dimension tables filter it in one direction: Engineers with sign-in name, supervisor and team; Sites with building, room and address; Assets with description and class; Calendar with one row for each day and weeks that start on Monday.","center":["clipboard-list","Jobs"],"items":[["user","Engineers","sign-in email, supervisor, team"],["map-pin","Sites","building, room, address"],["box","Assets","description, class"],["calendar","Calendar","one row a day, Monday weeks"]],"note":"Jobs: one row for each job, 93,366 in the invented year."}
:::

| Table | Key columns |
|---|---|
| Jobs | JobID, EngineerID, SiteID, AssetID, DateKey, Priority, IsOpen, IsReactive, TargetDate (UK date), AttendTarget and NextTarget (UK time, to show), AttendTargetUtc and NextTargetUtc (to compare), AttendMet, HasFollowOn, HasRepeat14d |
| Engineers | EngineerID, Email, Name, SupervisorEmail, Team |
| Sites | SiteID, Site, Building, Room, Address |
| Assets | AssetID, Description, Class |
| Calendar | DateKey, Date, WeekStart, Month |
| RefreshStamp (one row) | RefreshedAt (UK time, for the banner), RefreshedAtUtc (for the age check and response compliance); both hold the time of the last good load into staging |
| TeamSummary (a row per team and week) | Team, Week, ResponsePct, FTFPct |

Relationships run one way, from each dimension to Jobs. Filters in both directions can make security rules leak, and they slow pages down. Mark Calendar as the date table.

## Test the Measures With a Pencil

Create **eleven invented jobs**, frozen at 12:00 on a Wednesday. The measures read the real clock, so in the test copy replace `UTCNOW ()`, `[UK Today]` and the refresh time with that fixed moment. Include two engineers, a lift with a history, a pump whose fault came back, and an urgent job that is almost out of time. Keep this set forever, and run it after every change.

```dax
-- Today's date in the UK, wherever the report runs
UK Today =
VAR U = UTCNOW ()
VAR Mar31 = DATE ( YEAR ( U ), 3, 31 )
VAR Oct31 = DATE ( YEAR ( U ), 10, 31 )
-- summer time: last Sunday in March to last Sunday in October, 01:00 UTC
VAR BstStart = Mar31 - ( WEEKDAY ( Mar31, 1 ) - 1 ) + TIME ( 1, 0, 0 )
VAR BstEnd   = Oct31 - ( WEEKDAY ( Oct31, 1 ) - 1 ) + TIME ( 1, 0, 0 )
VAR UkNow = U + TIME ( IF ( U >= BstStart && U < BstEnd, 1, 0 ), 0, 0 )
RETURN
    DATE ( YEAR ( UkNow ), MONTH ( UkNow ), DAY ( UkNow ) )

Overdue =
VAR UkToday = [UK Today]
RETURN
CALCULATE (
    COUNTROWS ( Jobs ),
    Jobs[IsOpen] = TRUE (),
    Jobs[TargetDate] < UkToday,
    NOT ISBLANK ( Jobs[TargetDate] ), -- a blank date would otherwise count as late
    REMOVEFILTERS ( 'Calendar' )      -- late is late, whatever week the page shows
)

Response Compliance % =
-- data is only known up to the last refresh, so do not judge later targets
VAR AsAt = MAX ( RefreshStamp[RefreshedAtUtc] )
VAR Due =
    CALCULATE ( COUNTROWS ( Jobs ), Jobs[AttendTargetUtc] <= AsAt,
                NOT ISBLANK ( Jobs[AttendTargetUtc] ) )
VAR Met =
    CALCULATE ( COUNTROWS ( Jobs ), Jobs[AttendTargetUtc] <= AsAt,
                NOT ISBLANK ( Jobs[AttendTargetUtc] ), Jobs[AttendMet] = TRUE () )
RETURN
    DIVIDE ( Met, Due )

First Time Fix % =
VAR Done =
    CALCULATE ( COUNTROWS ( Jobs ), Jobs[IsReactive] = TRUE (), Jobs[IsOpen] = FALSE () )
VAR Clean =
    CALCULATE ( COUNTROWS ( Jobs ), Jobs[IsReactive] = TRUE (), Jobs[IsOpen] = FALSE (),
                Jobs[HasFollowOn] = FALSE (), Jobs[HasRepeat14d] = FALSE () )
RETURN
    DIVIDE ( Clean, Done )

Breach Watch =
CALCULATE (
    COUNTROWS ( Jobs ),
    Jobs[IsOpen] = TRUE (),
    Jobs[NextTargetUtc] >= UTCNOW (),
    Jobs[NextTargetUtc] < UTCNOW () + TIME ( 2, 0, 0 )
)
```

Response compliance counts only targets that had passed at the last refresh. Without that condition, early arrivals push the figure up: about 97% at 08:00, down to 89% by the afternoon. With it, the figure stays near 90%.

Calculate `HasFollowOn` and `HasRepeat14d` in staging if you can. If you use DAX calculated columns, name the columns you need and not the whole table. Otherwise, two such columns can depend on each other and cause a circular dependency.

| Measure, engineer one | By hand | Report |
|---|---|---|
| Open jobs | 4 | 4 |
| Overdue | 1 | 1 |
| Due today | 1 | 1 |
| Response compliance | 3 of 4 targets met | 75% |
| First-time fix | 3 of 5; pump fault back, lift visited twice | 60% |
| Repeat-failure assets | 1 (the lift) | 1 |
| Breach watch | 1 | 1 |

If the report disagrees with the pencil, the report is wrong until somebody proves otherwise.

## Convert the Clock Before It Misleads You

The Power BI service calculates `TODAY()` and `NOW()` in UTC. In British Summer Time, a report opened at 00:35 still believes it is yesterday.

:::case
{"title":"Fifty Jobs Apart","what":"The management report showed 90% response compliance (9,000 of 10,000). The first dashboard showed 89.5% (8,950).","why":"The gap was 50 jobs with targets in the last hour of summer evenings. One report used local time and the other UTC.","fix":"Staging converts every timestamp once. Measures then compare UK dates with a UK date, and UTC times with UTC."}
:::

Two rules cover every measure above:

- **Compare dates with a UK date.** Overdue uses `[UK Today]`, never `TODAY()`.
- **Compare times and durations in UTC.** Breach watch uses the UTC columns and `UTCNOW()`. Response compliance uses the UTC columns and the last refresh time in UTC.

“The next two hours” in UK clock time is wrong twice a year. In March it misses a job that is 90 minutes away, because the clock jumps one hour. In October it includes a job that is two and a half hours away.

`UTCNOW()` gives the same answer in Power BI Desktop and in the service, so you can test at your desk. Check `[UK Today]` at these moments:

| UTC clock | UK clock | UK Today shows |
|---|---|---|
| Sat 27 March 2027, 23:35 | 23:35 GMT | 27 March |
| Sun 28 March 2027, 01:00 | 02:00 BST, clocks go forward | 28 March |
| Sun 28 March 2027, 23:35 | 00:35 BST on Monday | 29 March |
| Sat 30 October 2027, 23:35 | 00:35 BST on Sunday | 31 October |
| Sun 31 October 2027, 01:00 | 01:00 GMT, clocks go back | 31 October |
| Sun 31 October 2027, 23:35 | 23:35 GMT | 31 October |

Ask which clock your source stores. If it keeps only UK time, the hour from 01:00 to 02:00 on the October night happens twice, and nobody can separate the two later. Agree a rule and write it in the measure dictionary.

## Show Each Person Only Their Own Rows

**Row-level security** (RLS) filters the data by the person who signs in. The rule filters the Engineers table, and the relationship carries the filter to Jobs. Microsoft describes this dynamic form as the most common approach.

| Role and table | Filter (DAX) |
|---|---|
| Engineer role, Engineers table | `[Email] = USERPRINCIPALNAME ()` |
| Engineer role, TeamSummary table | `[Team] = LOOKUPVALUE ( Engineers[Team], Engineers[Email], USERPRINCIPALNAME () )` |
| Supervisor role, Engineers table | `[SupervisorEmail] = USERPRINCIPALNAME ()` |
| Supervisor role, TeamSummary table | `[Team] IN CALCULATETABLE ( VALUES ( Engineers[Team] ), Engineers[SupervisorEmail] = USERPRINCIPALNAME () )` |

:::warn
**Do not create a separate “Team” role.** Roles add up. A person in two roles sees everything that either role allows, and a role with no rule on Engineers allows every job. Keep both filters inside the same role.
:::

:::fig matrix
{"title":"Who Is Really Filtered","alt":"Two kinds of user and what each can see. A viewer who opens the Power BI app sees their own rows but not the rows of colleagues, because row-level security applies. A workspace Admin, Member or Contributor sees their own rows and the rows of all colleagues, because row-level security does not apply to them.","heads":["Own rows","Colleagues' rows","Security rules"],"rows":[{"icon":"smartphone","label":"App viewer","color":"green","cells":["Yes","**No**","Apply"]},{"icon":"users","label":"Workspace member","color":"red","cells":["Yes","**Yes, all of them**","Do not apply"]}]}
:::

:::case
{"title":"Access Made Too Easy","what":"Every engineer could read the figures of every colleague.","why":"All 43 users had been added as workspace members “to make access easier”. RLS does not filter Admins, Members or Contributors.","fix":"Publish through a Power BI app and give users the Viewer role. Keep the workspace for the few people who build the report."}
:::

An average built from filtered rows is only the user's own figure again. The small TeamSummary table solves this: everybody sees the team average, and nobody sees a colleague.

Test with “view as role” first. Then sign in to the published app as one engineer and one supervisor with test accounts, because “view as role” does not check workspace access.

In the example, engineer seven sees one open job, and the supervisor sees five across the team. In TeamSummary, each sees only their own team.

Load the Engineers table from the same source as the jobs. When people move, what they see changes at the next refresh. A new starter must also be added to the security group behind the role and the app.

## Design for a Thumb, Not a Desk

Put the most important visuals at the top. Only cards, KPIs and buttons go side by side. Use text of 9 points or more, and remove gridlines and legends that add nothing. Build the phone layout and the desktop layout of each page together.

| Page | Contents |
|---|---|
| My work today | Refresh time, overdue, due today, job list by priority and target; tap the address for maps |
| My statutory PPM | Statutory tasks due in the next 14 days |
| My performance | Response compliance and first-time fix, with team averages |
| Repeat failures | Assets with three or more reactive jobs in 90 days |
| Team workload | Open jobs for each engineer, by priority |
| Breach watch | Targets in the next 2 hours, soonest first |

The first four pages are for engineers, the last two for supervisors.

Set a limit: the first page is ready in **under five seconds** on a mobile signal. Performance Analyzer in Power BI Desktop times each visual. In the example, the job table needed about four seconds, because it sorted a full year before it filtered. An `IsOpen` flag from staging, used as a page filter, brought it under one second.

Every visual sends its own query, so keep only what the seven questions need.

## Pilot With One Team, Then Release With Care

Eight engineers and one supervisor test the report for four weeks. Seven of the eight open *My work today* every morning. The supervisor checks breach watch at 10:00 and 14:00, and moves work before a target is missed.

The performance page makes people anxious. The team adds averages, and agrees its purpose in writing: **coaching, never discipline**.

:::fig bars
{"title":"People Who See Their List Keep It Current","alt":"Bar chart with two values. The share of status changes entered in real time was 68 per cent before the report and 83 per cent eight weeks after the whole team had it.","items":[["Before the report",68,"68%",true],["Eight weeks after",83,"83%"]],"why":"More real-time updates improve every service report, not only this one.","note":"Illustrative figures: status changes entered in real time."}
:::

Treat each change as a release:

:::fig steps
{"title":"Four Checks for Every Change","alt":"Four steps for each release: publish to a test workspace, run the eleven-job pencil test, check the report as two different people, and time the first page on a phone before the app is updated.","items":[["upload","Publish to a test workspace"],["pencil","Run the pencil test"],["users","Check as two people"],["timer","Time the phone page, then update"]],"cols":4,"bg":"navy"}
:::

### Five Failures to Test For

| Failure | What you see | Test |
|---|---|---|
| “Today” in UTC | Wrong overdue count after midnight in summer | Open at 00:35 BST with the eleven jobs |
| Two-way relationship | A supervisor sees another team | “View as role” after every model change |
| Members, not viewers | Engineers see colleagues' figures | Monthly check of workspace access |
| Silent failed load | Yesterday's jobs, no warning | Refresh banner turns amber if older than 3 hours |
| Definitions drift | Dashboard and board pack differ slightly | Compare four measures every quarter |

:::checklist
{"title":"Ready to launch","items":[["search","Built-in tools tested; reason to build recorded"],["file-text","Definitions identical to management reporting"],["database","Read-only route agreed; staging owned and monitored"],["clock","Refresh count within capacity; refresh time on every page"],["pencil","Eleven-job test passes after every change"],["timer","Midnight and clock-change tests passed"],["lock","Roles tested; users are app viewers only"],["target","Success measures agreed, checked again after eight weeks"]]}
:::

Keep one workbook with the measure dictionary, the pencil test, the expected results, the refresh plan and a log of release checks. Read also [the field basics of Evo GO](/insights-mri-evolution-go-technician-dashboard), [helpdesk jobs and SLAs](/insights-mri-evolution-helpdesk-slas) and [client portals with Reach](/insights-mri-evolution-reach-client-portals). All people and figures here are invented, and the code is illustrative.

## Sources

- [MRI Software, MRI Evolution v7: Your key to a connected ecosystem (31 March 2026)](https://www.mrisoftware.com/ae/blog/mri-evolution-v7-your-key-to-a-connected-ecosystem/)
- [MRI Evolution G-Cloud 15 service definition](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/709203/231765895062207-service-definition-document-2026-01-27-1906.pdf)
- [Microsoft Learn, Data refresh in Power BI](https://learn.microsoft.com/en-us/power-bi/connect-data/refresh-data)
- [Microsoft Learn, Row-level security with Power BI](https://learn.microsoft.com/en-us/fabric/security/service-admin-row-level-security)
- [Microsoft Learn, Row-level security guidance](https://learn.microsoft.com/en-us/power-bi/guidance/rls-guidance)
- [Microsoft Learn, NOW function (UTC in the Power BI service)](https://learn.microsoft.com/en-us/dax/now-function-dax)
- [Microsoft Learn, Best practices for mobile-optimised reports](https://learn.microsoft.com/en-us/power-bi/create-reports/power-bi-create-mobile-optimized-report-best-practices)
