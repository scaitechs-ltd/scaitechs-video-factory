# The Week After the MRI Evolution v7 Upgrade

*By Flavio Negri, SCAITECHS LTD*

Monday, 08:05. Forty calls are waiting in the helpdesk queue and the operator cannot find the call screen, because the navigation moved over the weekend. Upstairs, the new dashboard reports 96% statutory compliance for the month; the grid the planners have used for years says 89%. Nothing is broken, and yet by lunchtime nobody trusts the new release.

Upgrades rarely fail on the weekend. They fail in the fortnight after, one small surprise at a time: a saved filter that behaves differently, a Monday report that never arrives, a dashboard that disagrees with the grid. This guide is about making that fortnight boring. It covers what MRI Software has said publicly about MRI Evolution version 7, and five pieces of work that remove most of the surprises: an inventory, journey tests, before-and-after counts, a measure dictionary, and a planned first fortnight.

All organisations and figures below are synthetic.

## 1. What MRI Software has announced for version 7

MRI Software's blog post on version 7 (published 31 March 2026, updated in April) positions the release as a "connected ecosystem". In practical terms it announces four groups of change.

**Look, feel and navigation.** A modernised interface, simplified branding and a new navigation menu. Self-paced onboarding tutorials, and in-app notifications about releases, feature announcements and "What's New" videos.

**Connected modules.** Integrations with MRI Energy Management, Footfall Analytics and an IoT Hub for connected building and asset data, offered through starter packs arranged with your account manager.

**Insight and AI.** MRI Agora Insights dashboards for facilities, asset lifecycle and portfolio data, and Agora Assistant, which MRI describes as a helpdesk-style assistant that answers user questions, helps with data insights and automates everyday tasks.

**Expanded modules.** Reach Dashboard, Time Sheets and Customer Satisfaction.

Just as useful is what the announcement does not cover: hosting, architecture, mobile app versions, upgrade steps and licensing. Two practical consequences follow.

- **Starter packs are projects, not switches.** Energy, footfall and IoT integrations need data mapping, thresholds and owners. Budget time and money for them separately from the core upgrade.
- **Plan from release notes, not from marketing.** If a date or a training plan depends on a detail you cannot find in the release notes for your exact edition, ask MRI in writing and keep the answer with the project file.

### Where version 7 can bite you

The in-app "What's New" notices are good for users, but they tell you something about the product: screens can change between releases. Training material captured during the test phase may not match what users see at Go-Live. Capture screenshots for training from the release you will actually run, in the week you train, and keep a short "what moved" sheet for the helpdesk.

The three expanded modules each touch someone outside the CAFM team. Reach Dashboard is what your clients see. Time Sheets feed payroll or cost allocation. Customer Satisfaction scores end up in contract reviews. Give each one a business owner before it is switched on.

## 2. The configuration inventory

Forgotten configuration causes most of the surprises. Before writing a single test, build an inventory of what your system actually contains. A spreadsheet is enough. Use one row per object and these columns:

| Column | What goes in it |
|---|---|
| Object ID | A stable identifier you will use in test cases |
| Type | Report, saved filter, grid layout, notification, workflow, integration, security rule, mobile set-up, portal page, lock/status setting |
| Owner | A named person, not a team |
| Used by | Role or client |
| Status | KEEP, RETIRE, REBUILD or TEST ONLY |
| Evidence | Why you chose that status (usage data, owner decision) |

Two lines on that list deserve special attention.

- **Contract segregation.** Many service providers rely on Evolution's contract settings to decide which users see which work. A change here is not an inconvenience; it is a potential data leak between clients. It gets its own test (see section 3).
- **Lock and status settings.** Locked SLA targets, tasks and PPM schedules protect your compliance evidence. If a locked schedule becomes editable after the upgrade, nobody will notice until an auditor does. Record every lock setting and test that it still holds.

### The retire column is where the time comes back

Every report nobody opens is a report you do not need to test, fix or explain. In a synthetic estate with 148 reports in the catalogue, the inventory found:

| Status | Reports |
|---|---|
| KEEP (test as is) | 70 |
| REBUILD | 9 |
| TEST ONLY (low use, test once) | 8 |
| RETIRE (not run in 12 months) | 61 |
| **Total** | **148** |

Retiring 61 reports cut the report test pack from 148 to 87, a 41% reduction, before a single test was run.

### How to find unused reports

MRI's G-Cloud 15 service definition lists consultancy on the SSRS reporting engine and the dashboard tool as part of its reporting offer. Where your reports run on SQL Server Reporting Services and you have access to the report server database, its execution log records every report run. If the log goes back far enough, a query of this shape answers "what ran in the last year?":

```sql
-- Illustrative: run against the SSRS ReportServer database, if your hosting allows it
SELECT  c.Path,
        COUNT(e.TimeStart)       AS runs_12_months,
        MAX(e.TimeStart)         AS last_run
FROM    dbo.Catalog c
LEFT JOIN dbo.ExecutionLog3 e
       ON e.ItemPath = c.Path
      AND e.TimeStart >= DATEADD(month, -12, GETDATE())
WHERE   c.Type = 2               -- 2 = report
GROUP BY c.Path
ORDER BY runs_12_months, c.Path;
```

By default SSRS keeps only 60 days of execution history (the retention is a server setting), so check how far back the log goes, and extend it early, before you conclude a report is unused. On a hosted service you may have no access to the report server at all; ask MRI for a usage extract rather than guessing.

Begin with everything that leaves the building: reports, scheduled exports, emails and interfaces. That is what clients and finance see break first. If any report still depends on an older report writer or a hand-built extract outside Evolution, find it now, not on the first month-end.

## 3. Test journeys, not screens

A screen test shows that pages open. A journey test shows that work moves from one person to the next. Seven journeys cover most of a typical FM operation:

1. **Reactive call to closure:** logging, priority, targets, dispatch, mobile completion, closure.
2. **PPM cycle:** dormant tasks to issued tasks for the next period.
3. **Statutory compliance view:** the report or dashboard your compliance lead signs.
4. **Portal request:** a request logged by a client user and tracked to completion.
5. **Integration round trip:** an outbound and inbound message for each live interface.
6. **Asset replaced at the point of work:** old asset status changed, new asset created, PPM moved.
7. **Permissions:** a user on one contract sees only that contract's data.

### A worked journey test

Write each test so that someone who did not design it can run it.

| Step | Action | Expected result |
|---|---|---|
| 1 | Log a priority 2 call at 19:40 on a weekday against location ZZ-TEST-01-003 | Call created; targets from the out-of-hours calendar |
| 2 | Check attend and complete targets | Same targets as the current release for the same call |
| 3 | Push to mobile | Job visible on the test engineer's device within the agreed sync time |
| 4 | Attend; record a temperature reading | Reading stored as data, not free text |
| 5 | Complete with a photo; close | Photo attached to the task; status Closed |
| 6 | Compare SLA outcome with the baseline run | Identical outcome |

Use a clearly named test site with a ZZ prefix so test records never mix with real ones and can be excluded from every report with one filter.

**Synthetic example: the bank-holiday calendar.** In one synthetic first test cycle, this journey failed at step 2. The out-of-hours calendar had been rebuilt during configuration without the bank holidays, so a call logged on a holiday received a weekday target. A screen test would never have found it. Calendars were added to the inventory, and every later cycle deliberately used a holiday date.

### Permissions and login

The permissions journey deserves two named test users: one on contract A and one on contract B. Each must see only their own tasks, and both must see shared buildings only as your rules allow.

Test the login too. MRI's G-Cloud 15 documentation describes Agora Gateway, a central login page with single sign-on and a landing page for MRI applications. If your organisation adopts it at the same time as the upgrade, test it with a real user from every role, including the occasional user who logs in once a month and will have forgotten everything.

### Mobile

Confirm with MRI which version of the MRI Evo GO app your release supports. Then test on the devices your engineers really carry, including the oldest handset still in a van: sign in, download a day's work, go offline in a plant room, complete a job, and watch it synchronise when the signal returns.

### Three cycles

Run three test cycles. The first finds problems. The second proves the fixes. The third proves the timing, so the weekend plan is based on measured durations.

### Train the heaviest users first

Managers pick up a dashboard in a half-hour briefing. Operators need hands-on time: ten real call types, logged on the new navigation, before Monday. Rank training by hours of daily use, not by seniority.

## 4. Count before, count after

The cheapest insurance in any upgrade is a set of counts taken immediately before and immediately after.

| Count | Before | After | Difference | Explanation | Owner |
|---|---|---|---|---|---|
| Open reactive tasks by status | 1,240 | 1,240 | 0 | — | Helpdesk lead |
| Dormant PPM tasks, next 90 days | 3,410 | 3,385 | −25 | Contract setting re-saved during testing rebuilt 25 dormant records | CAFM administrator |
| Active assets | 18,650 | 18,650 | 0 | — | Asset data owner |
| Active locations | 5,230 | 5,230 | 0 | — | Asset data owner |
| Live users | 412 | 409 | −3 | Three leavers disabled by an account review the same day | Security admin |
| Integration messages, last full day | 2,118 | 2,118 | 0 | — | Integration owner |

*Synthetic example.*

Counts do not have to match. **Every difference needs a reason and an owner.** An unexplained difference is treated as a defect until proved innocent.

Include one count per integration (messages sent and received in the last full day). A silent interface then shows up as a zero on Sunday afternoon rather than as a complaint on Wednesday.

### Put the counts on the weekend plan

| When | Activity |
|---|---|
| Friday 18:00 | Freeze changes; run the "before" counts |
| Saturday | Upgrade |
| Sunday 14:00 | Run the "after" counts |
| Sunday 16:00 | Every difference explained or logged as a defect |
| Sunday 18:00 | Go/no-go decision, with the counts on the table |
| Monday 07:00 | Floor walkers at the helpdesk |

The go/no-go decision then rests on numbers rather than on how tired everyone is.

The counts themselves are simple queries or saved grid views. Table and column names differ by release and hosting, so script them during test cycle one and reuse the same script every time.

### No-go triggers and a timed rollback

Write the no-go triggers on Friday, before anyone is tired or invested. Roll back, without debate, if any of these is true at the Sunday decision:

| Trigger | Why |
|---|---|
| A journey fails with no workaround | Work cannot move from one person to the next |
| A count difference nobody can explain by 16:00 | Unexplained differences are defects until proved innocent |
| Login fails for any role | One role locked out on Monday is a helpdesk outage |
| An integration count is zero | A silent interface becomes Wednesday's complaint |

A rollback is a plan only if it has been timed. Agree with MRI, or whoever hosts you, how a rollback works, how long a restore takes and who decides. If a restore takes five hours, the 18:00 go/no-go call has to allow for it. Freeze configuration changes for the fortnight before the upgrade, so what you tested is what you upgrade.

## 5. One definition ends the dashboard argument

Back to Monday morning and the two compliance figures. In the synthetic month:

- 640 statutory PPM tasks were due;
- 47 were suspended (for example, plant out of service);
- 570 were completed on time.

The grid divides by everything due: 570 ÷ 640 = **89.1%**. The dashboard excludes suspended tasks: 570 ÷ (640 − 47) = 570 ÷ 593 = **96.1%**. Both are arithmetically right. They answer different questions.

The fix is a **measure dictionary**, agreed before anyone presents a dashboard. For each measure, write the name, the exact numerator and denominator, inclusions and exclusions, the data source and the owner. At minimum, decide:

- attended on time versus completed on time (two different measures);
- whether suspended and dropped PPMs count, and what evidence a suspension needs;
- how the expanded Customer Satisfaction module's scores are calculated, including whether an unanswered survey counts as neutral or is excluded.

### The twenty questions test

Write down twenty questions managers actually ask ("How many statutory PPMs are overdue at site X?", "What was our P1 attendance last month?"). Answer each one three ways: the grid with filters, the dashboard, and Agora Assistant if you are licensed for it. Where answers disagree, the cause is almost always a filter or a definition.

In a synthetic run of the test, 14 questions agreed all three ways, 4 differed because of a filter and 2 because of a definition. Six fixes, made in a week, before anyone senior asked.

### Governing the assistant

An assistant can only be as consistent as the definitions and records behind it. That is our inference, not a statement by MRI Software; MRI has published little technical detail about Agora Assistant. Treat it like any new team member:

- name an owner for its answers;
- keep a log of the questions people ask;
- review a sample of answers every week for the first month;
- if it automates tasks, start with tasks that can be undone.

## 6. The first fortnight

The upgrade is not finished on Monday morning. Plan two weeks of support around three routines.

1. **Floor walkers (days 1–3).** Put experienced users next to the helpdesk. Operators will not log a ticket about a moved menu; they will simply slow down.
2. **Daily surprise log (days 1–10).** Every oddity, who found it, who owns it, status.
3. **Day-10 review.** Every surprise closed or formally accepted. This, not the weekend, is the finish line.

In a synthetic upgrade, 23 surprises were logged in 10 days (9 on day one, then 6, 4, 2, 1, 1 and none after day six). All 23 were closed or accepted at the day-10 review.

### Connected modules: pilot, then scale

Only after the fortnight should the connected modules be switched on, one at a time. Before each, answer five questions:

1. Where does the data attach in your location hierarchy and asset register?
2. Who owns the thresholds?
3. How many tasks could it create in a bad hour?
4. Who notices when a feed goes quiet?
5. For service providers: does sensor-raised work count against contractual response times?

**Synthetic example: twelve stores.** A retailer piloted IoT temperature sensors in twelve stores on default thresholds. Seven days later the helpdesk was drowning in alarms from chiller cabinets that warmed up for a few minutes while deliveries came in. Three controls fixed it: a named threshold owner, a 20-minute delay before a reading counts as a breach, and a weekly false-alarm review. The point of a pilot is to tune the rules; nobody doubted the sensors.

## Upgrade readiness checklist

Before the upgrade date is fixed:

- [ ] Release notes for your exact version and edition read and summarised; open questions sent to MRI in writing
- [ ] Starter packs (if any) budgeted as separate projects with owners
- [ ] Configuration inventory complete, with owners, statuses and a retire list
- [ ] Contract segregation and lock settings listed and covered by tests
- [ ] Seven journey tests written; ZZ test site in place; three cycles planned
- [ ] Mobile app version confirmed; tests on real devices
- [ ] Measure dictionary signed off; twenty questions test run
- [ ] Baseline count script rehearsed; go/no-go criteria agreed
- [ ] Heavy users trained hands-on on the release they will use
- [ ] Floor walkers, surprise log and day-10 review scheduled

## Template you can build in ten minutes: the upgrade readiness workbook

One workbook, six tabs, used from the inventory to the day-ten review. (We plan to publish a ready-made version on scaitechs.com; until then, these columns are enough.)

| Tab | Columns |
|---|---|
| Inventory | Item, type (report, filter, notification, workflow, integration, security, mobile, portal), owner, runs in last 12 months, status (keep / retire / rebuild / test only), test ID |
| Journeys | Journey ID, steps, expected result, test site (ZZ prefix), cycle 1 / 2 / 3 result, defect ref |
| Counts | Count name, Friday value, Sunday value, difference `=C2-B2`, reason, owner, explained by 16:00 (Y/N) |
| No-go triggers | Trigger, threshold, who calls it, status at 18:00 |
| Surprise log | Date, found by, description, owner, closed or accepted (date) |
| Twenty questions | Question, grid answer, dashboard answer, assistant answer, agree (Y/N), cause (filter / definition), fix |

Add one cell that matters more than the rest: `=COUNTIFS(Counts!G:G,"N")` on the cover sheet. If it is not zero at four o'clock on Sunday, the go/no-go discussion starts there. Pre-fill the column with N, because a blank cell is not counted.

## Related guides in this series

- Next: *A Location Hierarchy in MRI Evolution That Survives Re-Tender*
- See also: *Helpdesk, Reactive Jobs and SLAs in MRI Evolution: Define the Clock*
- See also: *A Power BI Technician Dashboard for MRI Evolution*

## Diagrams for the illustrator

1. **Ecosystem hub.** MRI Evolution in the centre; five spokes to Energy Management, Footfall Analytics, IoT Hub, Agora Insights and Agora Assistant; a small "starter pack" tag on the first three. Teal accent on navy.
2. **Inventory spreadsheet.** A clean spreadsheet mock with the six columns from section 2 and coloured status chips; a 61-row block greyed out and labelled "not run in 12 months".
3. **Before/after bar pairs.** Six pairs of bars for the counts in section 4; two pairs flagged amber with their explanations in callouts.
4. **Three answers.** Three panels side by side (grid, dashboard, assistant) showing 89%, 96% and a question mark, with the fraction 570/640 and 570/593 underneath.
5. **The weekend strip.** Friday to Monday timeline with the count points and the go/no-go flag.
6. **Surprise log.** Ten daily bars falling from 9 to 0 with a cumulative "closed" line rising to 23.

## Sources

- MRI Software, "MRI Evolution v7 – Your key to a connected ecosystem", blog, 31 March 2026: https://www.mrisoftware.com/ae/blog/mri-evolution-v7-your-key-to-a-connected-ecosystem/
- MRI Software, MRI Evolution v7 on-demand webinar page: https://www.mrisoftware.com/ae/resources/mri-evolution-v7/
- MRI Evolution G-Cloud 15 service definition (January 2026), Digital Marketplace: https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/709203/231765895062207-service-definition-document-2026-01-27-1906.pdf
- Apple App Store, "MRI Evo GO": https://apps.apple.com/gb/app/mri-evo-go/id619735661
- Microsoft Learn, SQL Server Reporting Services execution log (ExecutionLog3 view): https://learn.microsoft.com/en-us/sql/reporting-services/report-server/report-server-executionlog-and-the-executionlog3-view

## Disclaimer

This article is general information, not professional advice. All organisations, sites and figures in the examples are synthetic. Product capabilities vary by release, edition and hosting; validate everything with MRI Software's documentation, your release notes and your own testing. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice, or for decisions based on this content. MRI Evolution is a product of MRI Software; SCAITECHS LTD is independent and not affiliated with MRI Software.
