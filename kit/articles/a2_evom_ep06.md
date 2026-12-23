---
title: Predict Day One: Six Checks Before You Go Live on MRI Evolution
lead: Correct data can still cause a bad first Monday. Run six short queries on Maximo weeks before Go-Live, and you will see the problems that wait in your data. Each query comes with what it predicts, who decides and what to do.
theme: evolution
photo: plant
---
## Correct Data Can Still Fail on Monday

:::case
{"title":"3,400 Overdue Tasks at 07:40","what":"On the first Monday, the help desk opened MRI Evolution and found 3,400 overdue maintenance tasks. They were on every engineer's mobile list and on the customer portal.","why":"The schedules had been overdue in Maximo for months. Some checks were done on paper, some equipment was already sold, and some dates were never recorded. The migration copied all of this faithfully.","fix":"It took three weeks to clear. A query six weeks earlier would have shown the problem, and a planning review takes about two days."}
:::

Dry runs prove that data arrives. They rarely prove what the new system **does** with it. On day one, schedulers create work, service-level clocks run, mobile devices sync and portals publish. So do not ask “is this data wrong?” Ask “what will the new system do with it on Monday morning?”

:::fig quad
{"title":"Six Queries and What They Predict","alt":"Six queries. Overdue schedules predict a flood of overdue maintenance tasks. Forgotten open calls predict instant service-level breaches. Duplicate buildings predict calls logged in the wrong place. Risky characters predict broken names and rejected rows. Codes that a spreadsheet damages predict lost zeros and false dates. Long text predicts instructions that are cut short.","items":[["calendar","Overdue schedules","A flood of overdue tasks","coral"],["headphones","Forgotten calls","Instant service-level breaches","blue"],["building-2","Duplicate buildings","Calls in the wrong place","purple"],["file-text","Risky characters","Broken names, rejected rows","teal"],["file-spreadsheet","Codes at risk","Lost zeros and false dates","yellow"],["pencil","Long text","Instructions cut short","red"]]}
:::

These queries do not replace [reconciliation](/insights-maximo-to-mri-evolution-guide-04-reconciliation). That proves the data arrived intact. You need both. Run them on a restored copy of the source. The syntax is SQL SERVER, version 2017 or later, so adapt it for DB2 or ORACLE. In the queries and tables, PPM means planned preventive maintenance.

## Overdue Schedules Become a Flood of Tasks

```sql
SELECT 'EM-01 PPM flood risk' AS result_set, pm.siteid,
       COUNT(*) AS active_schedules,
       SUM(CASE WHEN pm.nextdate < DATEADD(day, -30, GETDATE())
                THEN 1 ELSE 0 END) AS overdue_30d_plus,
       SUM(CASE WHEN pm.nextdate IS NULL
                THEN 1 ELSE 0 END) AS no_next_date,
       SUM(CASE WHEN pm.laststartdate IS NULL AND pm.lastcompdate IS NULL
                THEN 1 ELSE 0 END) AS never_run,
       SUM(CASE WHEN pm.frequnit = 'WEEKS' AND pm.frequency IN (3, 6, 12)
                THEN 1 ELSE 0 END) AS suspicious_weeks
FROM pm
WHERE EXISTS (SELECT 1 FROM synonymdomain s          -- internal value, not the label
              WHERE s.domainid = 'PMSTATUS' AND s.value = pm.status AND s.maxvalue = 'ACTIVE')
GROUP BY pm.siteid
ORDER BY overdue_30d_plus DESC;
```

Every active schedule that is overdue in Maximo becomes an overdue task the first time the new system generates work. “Never run” often means that the work is done elsewhere, or not at all.

No next date is not always an error: check if the schedule runs on a meter. A frequency of 3, 6 or 12 **weeks** needs a second look, because it is often a quarterly, six-monthly or yearly task with the wrong unit. Compare it with its SFG20 schedule (the UK maintenance standard).

In the example, about 3,400 schedules were more than 30 days overdue, and roughly 900 had never run. With the planning lead, give each one a treatment, recorded as a numbered rule:

:::fig columns
{"title":"Three Treatments for an Overdue Schedule","alt":"Three treatments. Reset: the work is done but the date was not recorded; load it with an evidenced last-done date. One catch-up task: the work is really overdue; create one task with a realistic date, not the whole backlog. Retire: the asset is gone or the schedule is obsolete; exclude it by rule and archive it.","cols":[{"title":"Reset","icon":"refresh-cw","color":"green","fit":"Done, but not recorded","points":[["-","Load the last-done date, with evidence"],["-","The next due date follows"]]},{"title":"One catch-up task","icon":"calendar-check","color":"yellow","fit":"Really overdue","points":[["-","One task with a realistic date"],["-","Not the whole backlog"]]},{"title":"Retire","icon":"archive","color":"purple","fit":"Asset gone, or obsolete","points":[["-","Exclude by a numbered rule"],["-","Keep it in the archive"]]}]}
:::

:::warn
**Statutory schedules need evidence.** SFG20 marks them in red. Without proof that the work was done, do not reset the date. Create a catch-up task, and tell the person responsible for compliance **now**. A competent person decides which checks cannot wait for Go-Live.
:::

## Forgotten Calls Arrive as Breaches

```sql
SELECT 'EM-02 Zombie calls' AS result_set, t.siteid, t.ticketid, t.status, t.reportdate,
       MAX(wl.createdate) AS last_activity
FROM ticket t
LEFT JOIN worklog wl ON wl.recordkey = t.ticketid AND wl.class = 'SR'
WHERE t.class = 'SR' AND t.historyflag = 0
  AND t.reportdate < DATEADD(day, -90, GETDATE())
GROUP BY t.siteid, t.ticketid, t.status, t.reportdate
HAVING MAX(wl.createdate) IS NULL OR MAX(wl.createdate) < DATEADD(day, -60, GETDATE());
```

A call that is open for months with no activity is usually finished work that nobody closed. You must migrate calls with their original dates, or service-level reports are not honest. On day one these old calls appear as breached, where managers and customers can see them.

Ninety and sixty days are starting points. Tune them to your service levels, because project work can be open for months for good reasons. The query makes a list for a person. It never closes anything.

:::fig bars
{"title":"What 600 Forgotten Calls Really Were","alt":"Bar chart of 600 invented forgotten calls after review: 450 were finished work and were closed in two afternoons, 90 were real and got a new priority, and 60 were duplicates of other calls.","items":[["Finished work, closed",450,"450"],["Real, new priority",90,"90",true],["Duplicates",60,"60"]],"why":"Two afternoons closed 450 calls. Otherwise, all 600 open as breaches.","note":"Illustrative figures."}
:::

Before the freeze, the help-desk lead works through the list: close what is done, and set the right priority on what is real. This reduces the open calls to migrate. The rest move with their true dates and a line in the Go-Live briefing.

## Two Codes for One Building Split Its Assets

```sql
-- Same normalised name within an organisation, different codes, both with the BUILDING role
SELECT 'EM-03 Probable duplicate buildings' AS result_set, l.orgid,
       UPPER(LTRIM(RTRIM(REPLACE(REPLACE(l.description, '(', ''), ')', '')))) AS norm_name,
       COUNT(*) AS codes,
       STRING_AGG(CONCAT(l.siteid, '/', l.location, ' @',
                  COALESCE(l.saddresscode, '-')), ', ') AS candidates
FROM locations l
JOIN map.location_role r ON r.siteid = l.siteid AND r.location = l.location AND r.role = 'BUILDING'
GROUP BY l.orgid, UPPER(LTRIM(RTRIM(REPLACE(REPLACE(l.description, '(', ''), ')', ''))))
HAVING COUNT(*) > 1;
```

Maximo has no built-in “building” type. You identify buildings by your [location role table](/insights-maximo-to-mri-evolution-guide-02-mapping-load-order), a classification or a naming rule. Show the service address too, if you have it.

Duplicates often come from two teams or from an acquisition. Half of the assets sit under one code and half under the other. The help desk picks the first in the list, and the engineer goes to the wrong plant room.

:::fig steps
{"title":"Merge Duplicate Buildings in This Order","alt":"Four steps in order: the estates owner chooses the code that survives, the old code is recorded as an alias, every asset, schedule and open call is moved to the surviving code in the mapping tables, and only then the data is loaded.","items":[["user-cog","Owner chooses one code"],["key","Old code becomes an alias"],["shuffle","Records point to the new code"],["upload","Then load"]],"hot":2,"hotlabel":"Before the load"}
:::

With an alias, anyone who searches for the old code still finds the building. Never repair the pointers in the target afterwards. On the Maximo copy, this query lists the records to re-point. Run the same check on the staging tables after the change. There it must return no rows:

```sql
-- Records that carry a merged code
-- In the Maximo copy: the list to re-point. In staging after step 3: no rows
SELECT 'ASSET' AS object_name, a.siteid, a.assetnum AS record, m.old_location
FROM asset a JOIN map.building_merge m ON m.siteid = a.siteid AND m.old_location = a.location
UNION ALL
SELECT 'OPEN CALL', t.siteid, t.ticketid, m.old_location
FROM ticket t JOIN map.building_merge m ON m.siteid = t.siteid AND m.old_location = t.location
WHERE t.class = 'SR' AND t.historyflag = 0;
```

The estates owner signs the table `map.building_merge`: site, old location, surviving location, who decided and when. Add PMs and work orders in scope to the query in the same way. Assets in rooms below a merged building move by themselves when the role table changes.

## Some Characters Break on the Way

```sql
SELECT 'EM-04 Risky characters' AS result_set, w.siteid, w.wonum, w.description
FROM workorder w
JOIN recon.v_wo_bucket b ON b.siteid = w.siteid AND b.wonum = w.wonum AND b.bucket = 'IN-SCOPE'
WHERE w.description LIKE '%[^ -~]%' COLLATE Latin1_General_BIN
   OR CHARINDEX(CHAR(9),  w.description) > 0
   OR CHARINDEX(CHAR(10), w.description) > 0
   OR CHARINDEX(CHAR(13), w.description) > 0;
```

`recon.v_wo_bucket` is the view from the reconciliation article. The query finds accented letters, £ and € signs, curly quotes from emails, tabs and line breaks. They are valid in Maximo. They break when a file has the wrong encoding, or when a tab moves every column to the right.

- Agree one file encoding. UTF-8 is usual, but confirm what the import accepts.
- Put quotes around every text field, and replace tabs.
- Decide for each field if line breaks stay.
- Put twenty of these records in every dry run on purpose. Compare their fingerprints, and check them by eye in the target.

## A Spreadsheet Can Damage Your Codes

```sql
SELECT 'EM-05 Codes at risk' AS result_set, 'ASSET' AS object_name,
       a.siteid, a.assetnum AS code,
       CASE WHEN a.assetnum LIKE '0%' THEN 'Leading zero'
            WHEN a.assetnum NOT LIKE '%[^0-9]%' AND LEN(a.assetnum) > 11
                 THEN 'Long number'
            WHEN a.assetnum LIKE '%[0-9]E[0-9]%'
                 THEN 'Looks like scientific notation'
            WHEN a.assetnum LIKE '[0-9]%-%-%' OR a.assetnum LIKE '[0-9]%/%/%'
                 THEN 'Looks like a date'
       END AS risk
FROM asset a
WHERE a.assetnum LIKE '0%'
   OR (a.assetnum NOT LIKE '%[^0-9]%' AND LEN(a.assetnum) > 11)
   OR a.assetnum LIKE '%[0-9]E[0-9]%'
   OR a.assetnum LIKE '[0-9]%-%-%' OR a.assetnum LIKE '[0-9]%/%/%';
```

Run the same pattern on locations, items, GL accounts and supplier codes. The date test looks for two separators. If you have codes such as 3-4, add a test for one, because a spreadsheet can read them as dates too. Sooner or later, somebody opens a load file in a spreadsheet “just to check”, and saves it.

:::fig matrix
{"title":"What Happens When You Open and Save","alt":"Three codes before and after a spreadsheet opens and saves the file. 00412 loses its leading zeros and becomes 412. 3E10 is read as scientific notation and becomes thirty billion. 12-10-07 is read as a date and becomes a calendar date. The legacy reference then matches nothing.","heads":["Code in Maximo","After the spreadsheet"],"rows":[{"icon":"x","label":"Leading zeros","color":"coral","cells":["00412","412"]},{"icon":"x","label":"Letter E","color":"coral","cells":["3E10","30,000,000,000"]},{"icon":"x","label":"Dashes","color":"coral","cells":["12-10-07","A calendar date"]}],"note":"The legacy reference no longer matches anything."}
:::

:::warn
**Never open a load file in a spreadsheet.** Use a text viewer or a query. If the business must review in a spreadsheet, give them a copy with every column typed as text, and never load that copy.
:::

## Long Instructions Can Be Cut Without Warning

```sql
-- Replace 255 with the length of the target field agreed for your release
SELECT 'EM-06 Truncation risk' AS result_set, ld.ldownertable,
       COUNT(*) AS over_limit, MAX(LEN(ld.ldtext)) AS longest
FROM longdescription ld
JOIN workorder w ON w.workorderid = ld.ldkey AND ld.ldownertable = 'WORKORDER'
JOIN recon.v_wo_bucket b ON b.siteid = w.siteid AND b.wonum = w.wonum AND b.bucket = 'IN-SCOPE'
WHERE LEN(ld.ldtext) > 255
GROUP BY ld.ldownertable;
```

Repeat this for job plans and job tasks, where long text matters most. Two cautions:

- Maximo 7.6 usually stores long descriptions as rich text, so `LEN` also counts HTML tags. Remove the tags before you decide.
- If `LDTEXT` is an old `NTEXT` column, convert it to `NVARCHAR(MAX)` before you use `LEN`.

If the target field is too short, the import rejects the row or cuts the text silently. A safety instruction that stops at “isolate at panel B before…” is the worst result in this whole list.

Confirm the field lengths with MRI for your release. You can also measure them in ten minutes: load one very long text into test, export it, and see what survived. Move text that is too long to a document or a larger field, and log every case. Never cut an instruction without the planning lead's approval.

## Rehearse Monday, Not Only the Weekend

After the final dry run and before the go/no-go meeting, rehearse day one in test. It takes half a day. It is the only test that sees the system as its users will.

| Step | Owner | What to record | Surprise threshold |
|---|---|---|---|
| Run the first PPM generation for the Go-Live week | Planning lead | Tasks generated, overdue on creation | Any overdue task not on the catch-up list |
| Open the help desk's main queues | Help-desk lead | Open calls, breached calls, unassigned calls | Breaches not in the Go-Live briefing |
| Sync one engineer's device per trade | Mobile lead | Tasks on device, sync time | A list longer than a working week |
| Open the self-service portal as an ordinary user | Customer-service lead | Compliance figures shown | Any figure nobody has been warned about |
| Search for ten buildings by name | Help-desk lead | Results per search | Two results for one building |
| Open ten task instructions with long text | Planning lead | Text complete or cut | Any instruction cut short |

If a number surprises the people who will see it on Monday, you found your incident a week early. Sort what remains by severity:

| Severity | Definition | Example | Response |
|---|---|---|---|
| Blocking | A business process cannot run | Calls cannot be logged against a building | Fix before Go-Live or roll back |
| Major | Runs, with significant manual work | 400 catch-up tasks need manual planning | Fix in week one; named owner |
| Minor | Cosmetic or rare | Curly quotes shown as symbols in old notes | Backlog |

## Tell People Before They Find Out

:::warn
**A breach that you announce is a plan. A breach that they discover is an incident.** Before Go-Live, brief managers and the board on every number that will look worse than last month.
:::

Tell users which records stay behind and why. Otherwise they report deliberate exclusions as “missing” data. Analysts find problems, but owners decide, and owners need time. Start at least six weeks before cut-over. After the last dry run it is too late.

:::checklist
{"title":"Ready for day one","items":[["scan-search","Six queries have run on a restored copy, and each result has an owner"],["calendar-check","Each overdue schedule is reset, caught up or retired, with evidence for statutory work"],["clock","Frequency units are checked against SFG20"],["headphones","Forgotten calls are closed before the freeze"],["building-2","Duplicate buildings are merged, with aliases"],["file-text","Rules for encoding, quotes and spreadsheets are written and followed"],["pencil","Target field lengths are confirmed, and long text has a home"],["play","Day one is rehearsed: schedules, help desk, mobile and portal"]]}
:::

:::tip
Keep it in one readiness workbook: a tab for each query with counts, owner and decision, then the rehearsal results and the list of open problems.
:::

After Go-Live, one stage is left: [archive the old data and retire Maximo](/insights-maximo-to-mri-evolution-guide-06-archiving-retiring-maximo).

## Sources

- [SFG20, what SFG20 is](https://www.sfg20.co.uk/what-is-sfg20)
- [Buildings.com, why CMMS implementations fail, 6 March 2026](https://www.buildings.com/smart-buildings/software-technology/article/55362029/why-cmms-implementations-fail-in-facility-operations-and-what-leaders-can-do-differently)
- [Expansive FM, 7 reasons why CAFM implementations fail, 8 August 2026](https://www.expansivefm.com/latest/7-reasons-why-cafm-implementations-fail)
- [Panorama Consulting, ERP hypercare checklist](https://www.panorama-consulting.com/erp-hypercare-checklist/)
- [MRI Evolution, G-Cloud 15 service definition](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/709203/231765895062207-service-definition-document-2026-01-27-1906.pdf)
