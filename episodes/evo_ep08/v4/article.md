# A Power BI Technician Dashboard for MRI Evolution

*By Flavio Negri, SCAITECHS LTD*

At half past seven an engineer looks at their phone and asks: what on my list is already late? The mobile app is excellent at the job in front of them, but it is not built to answer questions across all twelve of their open jobs. This guide builds a small, read-only Microsoft Power BI report that answers an engineer's questions in seconds, on a phone, without writing a single value back to MRI Evolution. It covers when to build at all, the questions and their definitions, a permitted data route, the model, measures checked by hand, row-level security tested as two people, the phone layout, and what a pilot changed.

All people, jobs and figures are synthetic. Code is illustrative and must be adapted to your own extract.

## 1. Built-in first

Look inside the product before building outside it.

| Option | Best for | Data | You own |
|---|---|---|---|
| Evolution dashboards and Agora Insights (v7) | In-product views for FM, asset and portfolio data | Live in the product | Configuration |
| SSRS reports (MRI's reporting engine per G-Cloud 15) | Scheduled, printable, parameterised reports | Product database | Report definitions |
| Power BI | Combining sources, phone layouts, matching existing management reports | An extract you manage | The whole pipeline |

Put the seven questions in section 2 to the built-in tools first and note which they answer. Build outside only for a reason you would read out in a meeting:

- Power BI already carries your management reporting;
- you must blend data Evolution does not hold (overtime, vehicle tracking);
- a measure must match an existing report to the decimal place;
- phone layouts matter more than the product's own views provide.

Record the reason and test it again at every upgrade; the product may catch up.

**One rule does not bend: the report is read-only.** Engineers still accept, update and complete jobs in the app. If a supervisor needs minute-by-minute status, that is a job for the product's live views, not a refreshed report.

## 2. Seven questions and their definitions

A synthetic team of 38 engineers and 5 supervisors held two 40-minute workshops. Version one answers seven questions and nothing else.

| # | Question | Asked by |
|---|---|---|
| 1 | What's on my list today? | Engineers |
| 2 | What's already late? | Engineers |
| 3 | Which statutory tasks are coming up? | Engineers |
| 4 | How am I doing? | Engineers |
| 5 | Which kit keeps breaking? | Engineers |
| 6 | Who has too much work? | Supervisors |
| 7 | Which jobs are about to miss their target? | Supervisors |

Definitions are written before the first visual is drawn, copied word for word from the management reporting definitions:

| Measure | Definition |
|---|---|
| Overdue | Open, with target date before today |
| Response compliance | Jobs whose attend target has passed and was met ÷ jobs whose attend target has passed |
| First-time fix | Completed reactive jobs with no follow-on and no repeat (same asset and problem) within 14 days ÷ completed reactive jobs |
| Repeat-failure asset | Three or more reactive jobs on the asset within 90 days |
| Breach watch | Open jobs whose next target falls within the next 2 hours |

No written meaning, no visual.

## 3. The data route

The report needs jobs, assets, locations and engineers, several times a day. On a hosted service, connecting Power BI directly to the production database is normally not permitted, and rightly so. Agree a supported, read-only route in writing with MRI and your IT team: a scheduled extract, a reporting copy or an interface, whichever your contract offers.

```text
MRI Evolution (hosted)
   → agreed read-only extract / reporting copy
   → staging database (owner named; alert on failed load)
       · codes resolved to names
       · every timestamp converted once: UK time to show, UTC to compare
   → Power BI semantic model (scheduled refresh)
   → Power BI app (viewers) → phone
```

**The route nobody owns** is the most common failure: one analyst exporting a grid by hand every morning. It is reliable until their first week off.

### Refresh arithmetic

Microsoft documents up to **8 scheduled refreshes a day on shared capacity** and up to **48 on Premium, Premium Per User or Fabric capacity**.

| Schedule | Refreshes a day | Fits shared capacity? |
|---|---|---|
| Every 2 hours, 07:00–17:00 | 6 | Yes, with 2 spare |
| Hourly, 07:00–18:00 | 12 | No — needs the larger capacity |

Two-hourly data is fine for planning a day and wrong for emergencies, so every page shows the last refresh time and one sentence: *for live job status, use the app*.

## 4. A star model

| Table | Grain | Key columns |
|---|---|---|
| Jobs (fact) | One row per job (93,366 in the synthetic year) | JobID, EngineerID, SiteID, AssetID, DateKey, Priority, IsOpen, IsReactive, TargetDate (UK date), AttendTarget and NextTarget (UK time, to show), AttendTargetUtc and NextTargetUtc (to compare), AttendMet, HasFollowOn, HasRepeat14d |
| Engineers | One row per person | EngineerID, Email (sign-in name), Name, SupervisorEmail, Team |
| Sites | One row per site/room | SiteID, Site, Building, Room, Address |
| Assets | One row per asset | AssetID, Description, Class |
| Calendar | One row per day, weeks start Monday | DateKey, Date, WeekStart, Month |
| RefreshStamp | One row | RefreshedAt (UK time, for the banner), RefreshedAtUtc (for the age check) |
| TeamSummary | One row per team per week | Team, Week, ResponsePct, FTFPct |

Relationships run one way, from each dimension to Jobs. Avoid bidirectional filters: they make security rules leak in surprising ways and slow pages down for no obvious reason. Mark Calendar as a date table.

### A test set you can check on paper

Before writing any measure, create eleven synthetic jobs frozen at 12:00 on a Wednesday: two engineers, a lift with history, a pump whose fault returned, and an urgent job about to run out of time. Keep the set forever and run it after every change.

## 5. Measures, checked by hand

```dax
UK Today =                            -- today's date in the UK, wherever the report runs
VAR U = UTCNOW ()
VAR Mar31 = DATE ( YEAR ( U ), 3, 31 )
VAR Oct31 = DATE ( YEAR ( U ), 10, 31 )
VAR BstStart = Mar31 - ( WEEKDAY ( Mar31, 1 ) - 1 ) + TIME ( 1, 0, 0 )   -- last Sunday in March, 01:00 UTC
VAR BstEnd   = Oct31 - ( WEEKDAY ( Oct31, 1 ) - 1 ) + TIME ( 1, 0, 0 )   -- last Sunday in October, 01:00 UTC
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
VAR Due =
    CALCULATE ( COUNTROWS ( Jobs ), Jobs[AttendTargetUtc] <= UTCNOW (),
                NOT ISBLANK ( Jobs[AttendTargetUtc] ) )
VAR Met =
    CALCULATE ( COUNTROWS ( Jobs ), Jobs[AttendTargetUtc] <= UTCNOW (),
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

**Why only passed targets count for response compliance.** Without that condition, early-morning arrivals that are not yet due inflate the figure (synthetically from about 97% at 08:00, sinking to 89% by the afternoon); with it, the figure holds steady near 90%.

`HasFollowOn` and `HasRepeat14d` are best computed in staging. If you compute them as DAX calculated columns, reference named columns rather than the whole table, or two such columns can depend on each other and create a circular dependency.

### The validation table

| Measure | Engineer one, by hand | Report |
|---|---|---|
| Open jobs | 4 | 4 |
| Overdue | 1 | 1 |
| Due today | 1 | 1 |
| Response compliance | 4 targets passed, 3 met = 75% | 75% |
| First-time fix | 5 reactive jobs; pump fault returned within a week; lift needed a second visit; 3 ÷ 5 = 60% | 60% |
| Repeat-failure assets | 1 (the lift) | 1 |
| Breach watch | 1 | 1 |

If any report figure disagrees with the pencil, the report is wrong until proved otherwise.

### Time zones

The Power BI service evaluates `TODAY()` and `NOW()` in UTC. During British Summer Time, a report opened at 00:35 still believes it is yesterday.

**Synthetic example.** Over a year, the management report showed response compliance of 42,169 ÷ 46,683 = **90.33%**; the first dashboard showed 42,127 ÷ 46,683 = **90.24%**. The 42-job gap was jobs with targets in the last hour of summer evenings.

Fix: convert every timestamp once, in staging, and compare like with like. Two rules cover every measure above:

- **Dates compare with a UK date.** Overdue uses `[UK Today]`, never `TODAY()`.
- **Times and durations compare UTC with UTC.** Response compliance and breach watch use the UTC columns and `UTCNOW()`. "The next two hours" worked out on UK wall-clock times is wrong twice a year: in March it misses a job 90 minutes away, because the clock jumps an hour; in October it includes one that is two and a half hours away.

`UTCNOW()` gives the same answer in Desktop and in the service, so the measures can be tested at your desk. Check `[UK Today]` against these moments at midnight and on both clock-change weekends:

| UTC clock | UK clock | `[UK Today]` |
|---|---|---|
| Sat 27 March 2027, 23:35 | 23:35 GMT | 27 March |
| Sun 28 March 2027, 01:00 | 02:00 BST (clocks have gone forward) | 28 March |
| Sun 28 March 2027, 23:35 | 00:35 BST on Monday | 29 March |
| Sat 30 October 2027, 23:35 | 00:35 BST on Sunday | 31 October |
| Sun 31 October 2027, 01:00 | 01:00 GMT (clocks have gone back) | 31 October |
| Sun 31 October 2027, 23:35 | 23:35 GMT | 31 October |

Ask which clock your source stores. If it keeps UK time only, the hour from 01:00 to 02:00 on the October night happens twice and cannot be told apart afterwards; agree a rule for it and write it in the measure dictionary.

## 6. Row-level security, tested as two people

**Dynamic RLS**, which Microsoft describes as the most common approach, filters the Engineers table to the signed-in user, and the relationship carries the filter to Jobs.

| Role | Table | Filter (DAX) |
|---|---|---|
| Engineer | Engineers | `[Email] = USERPRINCIPALNAME ()` |
| Supervisor | Engineers | `[SupervisorEmail] = USERPRINCIPALNAME ()` |
| Engineer (same role, second table) | TeamSummary | `[Team] = LOOKUPVALUE ( Engineers[Team], Engineers[Email], USERPRINCIPALNAME () )` |
| Supervisor (same role, second table) | TeamSummary | `[Team] IN CALCULATETABLE ( VALUES ( Engineers[Team] ), Engineers[SupervisorEmail] = USERPRINCIPALNAME () )` |

**Two roles, not three.** Roles are additive: someone in two roles sees everything either role allows. A separate Team role that filtered only TeamSummary would leave Engineers and Jobs unfiltered, so its members would see every job; and an Engineer role with no TeamSummary filter would show every team's results. Keep both filters inside each role.

**Test with "view as role" before anyone gets access.** Engineer seven should see one open job; their supervisor should see five open jobs across the team; and each should see only their own team in TeamSummary.

**RLS applies to viewers only.** Workspace Admins, Members and Contributors can see all data. In a synthetic case, a team added all 43 users as workspace members "to make access easier", and every engineer could read every colleague's figures. Publish through a Power BI app, give users the Viewer role, and keep the workspace for the few people who build and maintain the report.

**Team averages without names.** A team average built from secured rows is just the user's own figure again. A small pre-aggregated TeamSummary table, secured by team, lets everyone see the average and no one see an individual.

Maintain the Engineers table (sign-in name, supervisor, team) from the same source as the job data, so access follows joiners and movers at the next refresh with no manual security edits.

## 7. The phone layout

Microsoft's mobile layout guidance, applied:

- the most important visuals at the top;
- only cards, KPIs and buttons side by side;
- text at 9 points or larger; drop gridlines and legends that add nothing;
- build the phone layout of each page at the same time as the desktop layout.

| Page | Audience | Contents |
|---|---|---|
| My work today | Engineers | Data-as-at banner; Overdue and Due today cards; job list sorted by priority then target time, with site, room and asset; tap address to open maps |
| My statutory PPM | Engineers | Statutory tasks due in the next 14 days |
| My performance | Engineers | Response compliance and first-time fix, with team averages |
| Repeat failures | Engineers | Assets with 3+ reactive jobs in 90 days |
| Team workload | Supervisors | Open jobs per engineer, by priority |
| Breach watch | Supervisors | Jobs with a target in the next 2 hours, soonest first |

### Speed on a phone, and releases

Set a budget: the today page ready in under five seconds on a mobile signal. Power BI Desktop's Performance Analyzer times each visual. In the synthetic build, the jobs table took about four seconds because it sorted the whole year's rows before narrowing to one engineer's open work; an IsOpen flag computed in staging, with a page filter on it, brought it under one second. Each visual issues its own query, so keep phone pages to what the seven questions need.

Treat every change as a release: publish to a test workspace, rerun the pencil test set and the two-login check, time the phone page, then update the app.

## 8. The pilot

Four weeks, one supervisor, eight engineers (synthetic):

- seven of eight engineers opened *My work today* every morning;
- the performance page caused anxiety, so team averages were added and the purpose was agreed in writing: coaching, never discipline;
- supervisors checked breach watch at 10:00 and 14:00 and moved work before targets were missed;
- eight weeks after the whole team had the report, the share of status changes tapped in real time rose from **68% to 83%**.

That last result is the hidden benefit: when people can see their own list, they keep it current, and every service level report improves, not just this one.

## Five failures we would test for

| Failure | Symptom | Test that catches it |
|---|---|---|
| UTC "today" | Overdue count wrong just after midnight in summer | Open the report at 00:35 BST against the eleven-job set |
| Two-way relationship | Supervisor sees jobs of another team after a model change | "View as role" for a supervisor after every model edit |
| Workspace members instead of viewers | Engineers see colleagues' figures | Monthly audit of workspace access lists |
| Silent failed load | Page shows yesterday's jobs with no warning | Refresh-time banner turns amber if older than 3 hours |
| Definition drift | Dashboard and board pack disagree by a fraction | Quarterly comparison of the four measures with management reporting |

Each test takes minutes; together they prevent the questions that undermine trust in a new report in its first month.

## Build checklist

- [ ] Built-in options tested against the seven questions; reason for building recorded
- [ ] Definitions written and identical to management reporting
- [ ] Read-only route agreed with MRI and IT; staging owned and monitored
- [ ] Refresh schedule within capacity; refresh time on every page
- [ ] Star model, one-way relationships, date table, refresh stamp
- [ ] Eleven-job test set; validation table passes after every change
- [ ] Timestamps converted in staging; midnight and clock-change tests passed
- [ ] RLS roles tested with "view as role"; users are app viewers only
- [ ] Team averages from a secured summary table
- [ ] Phone layout built for every page
- [ ] Pilot success measures agreed before launch and re-checked after eight weeks

## Template you can build in ten minutes: the measure dictionary and pencil test

| Tab | Columns |
|---|---|
| Measure dictionary | Measure, plain-English meaning, inclusion and exclusion rules, source column, DAX measure name, owner, same as board pack (Y/N) |
| Pencil test set | The eleven synthetic jobs: engineer, asset, priority, logged, targets, attended, closed, follow-on, repeat within 14 days |
| Expected results | Measure, value worked by hand, value in report, agree (Y/N) |
| Refresh plan | Refresh times, count a day, licence limit (8 or 48), last-refresh banner text |
| Release check | Date, change, pencil test passed, two-login test passed, today page time (s), published by |

Rerun the expected-results tab after every release. It takes minutes, and it is the only proof that a change did not move a number by accident.

## Related guides in this series

- Before this: *Mobile Working With MRI Evo GO: The Field Basics*
- Next: *Client Portals With MRI Evolution Reach: Design for Trust*
- See also: *Helpdesk, Reactive Jobs and SLAs in MRI Evolution: Define the Clock*
- See also: *The Week After the MRI Evolution v7 Upgrade*

## Diagrams for the illustrator

1. **The question.** An engineer's phone with one job card and a speech bubble "what's overdue on my list?", twelve ghosted cards behind.
2. **Data route.** Hosted Evolution → agreed extract → staging (owner badge, alert bell) → model → app → phone.
3. **Star model.** Jobs in the centre (93,366 rows), four dimensions with one-way arrows, RefreshStamp and TeamSummary docked.
4. **Validation table.** "By hand" and "Report" columns with ticks.
5. **Two users.** The same page rendered for engineer seven (one job) and their supervisor (five jobs).
6. **Phone layout.** *My work today* building top to bottom.

## Sources

- MRI Software, "MRI Evolution v7 – Your key to a connected ecosystem" (Agora Insights, Agora Assistant), 31 March 2026: https://www.mrisoftware.com/ae/blog/mri-evolution-v7-your-key-to-a-connected-ecosystem/
- MRI Evolution G-Cloud 15 service definition (SSRS and dashboard tool; SQL SERVER database): https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/709203/231765895062207-service-definition-document-2026-01-27-1906.pdf
- Microsoft Learn, Data refresh in Power BI (refresh limits): https://learn.microsoft.com/en-us/power-bi/connect-data/refresh-data
- Microsoft Learn, Row-level security with Power BI: https://learn.microsoft.com/en-us/fabric/security/service-admin-row-level-security
- Microsoft Learn, NOW function (UTC in the Power BI service): https://learn.microsoft.com/en-us/dax/now-function-dax
- Microsoft Learn, RLS guidance (roles are additive): https://learn.microsoft.com/en-us/power-bi/guidance/rls-guidance
- Microsoft Learn, best practices for mobile-optimised Power BI reports: https://learn.microsoft.com/en-us/power-bi/create-reports/power-bi-create-mobile-optimized-report-best-practices

## Disclaimer

This article is general information, not professional advice. All people, jobs and figures are synthetic; code is illustrative. Product capabilities and licence limits change; validate with Microsoft's and MRI Software's documentation and your own testing. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice, or for decisions based on this content. MRI Evolution is a product of MRI Software; Power BI is a Microsoft product; SCAITECHS LTD is independent and not affiliated with either.
