---
title: Moving BIRT and Cognos Reports to DB2 Without Wrong Answers
lead: Move your Maximo reports from ORACLE or SQL SERVER to DB2 and prove that they still tell the truth. You get a SQL cookbook, the three conversions that return wrong rows without an error, and a method to convert and check a library of several hundred reports.
theme: maximo
photo: fiber
---
## Fear the Reports That Do Not Fail

When a report fails after a database change, someone notices on the first test run. The dangerous reports run, look fine and return the wrong rows. A monthly labour cost falls by 7%. A job that is 45 days old shows an age of 115. No error appears.

:::fig quad
{"title":"Three Conversions That Lie","alt":"Three SQL conversions that run without an error and give wrong answers. Outer join: a filter in WHERE drops rows, and labour cost falls by 7 per cent. DECODE with NULL: a simple CASE never matches NULL. Date subtraction: 45 days is shown as 115.","items":[["table","Lost rows","A filter in WHERE breaks the outer join","coral"],["message-circle-question-mark","Missed NULL","A simple CASE never matches NULL","purple"],["calendar","Wrong age","45 days is shown as 115","yellow"]],"note":"Illustrative figures."}
:::

For every report, decide first: convert it, retire it or rebuild it in another tool. Whatever you keep must return the same answers on DB2.

## Know What IBM Has Really Said

- **BIRT is not deprecated.** We found no IBM notice that says so. BIRT is still the report engine inside Maximo Manage, and IBM's notes for Manage 9.1 describe an update of its runtime. Community talk about BIRT being “phased out” is opinion.
- **The designer must match the runtime.** Use the BIRT designer version of your target release. Designs saved in a newer designer may not deploy.

:::fig columns
{"title":"Where a Report Can Live","alt":"Four options for a report. BIRT: built into Maximo Manage. Cognos Analytics 12 on your own licence: a stand-alone server, possible from Manage 9.0. Cognos included with the suite: limited to suite data and a few authors, needs Cloud Pak for Data. Power BI or another tool: a rebuild on a reporting copy with its own data model.","cols":[{"title":"BIRT","icon":"file-text","color":"blue","fit":"Built into Manage","points":[["y","No extra server"],["-","Rewrite the SQL"]]},{"title":"Your Cognos","icon":"key","color":"teal","fit":"Version 12, own licence","points":[["y","From Manage 9.0"],["-","A stand-alone server"]]},{"title":"Suite Cognos","icon":"package","color":"purple","fit":"Included, limited scope","points":[["n","Suite data, few authors"],["n","Needs Cloud Pak for Data"]]},{"title":"Power BI, other","icon":"chart-column","color":"yellow","fit":"On a reporting copy","points":[["-","A full rebuild"],["-","Its own data model"]]}]}
:::

Cloud Pak for Data needs significant cluster resources. Check the current Cognos terms of your contract before you plan on the included version.

## Rewrite the SQL Instead of Trusting Compatibility Mode

DB2 has an ORACLE compatibility setting, `DB2_COMPATIBILITY_VECTOR=ORA`. It enables `ROWNUM`, `DUAL` and `CONNECT BY`. It does not solve the problem, for two reasons.

- **The data types come too late.** The ORACLE behaviour of `NUMBER`, `VARCHAR2` and `DATE` applies only to databases created after the setting. This includes the rule that an empty string is NULL. A Maximo database on DB2 is normally created without it, and you cannot realistically add it later.
- **Some code runs with a new meaning.** Recent DB2 releases can accept `(+)`, `NVL` and `DECODE` even without the setting; check this on your release. The code then follows DB2 rules for empty strings and dates. Convert it anyway.

SQL SERVER reports have no compatibility mode at all.

:::tip
**One rule for both sources:** rewrite every data set, in portable SQL where you can. Dates, `LOCATE` and `VARCHAR_FORMAT` need the DB2 form, so test those on DB2 and not on the old database.
:::

## Keep This Cookbook Open

### Nulls, Text and Conditions

| Purpose | ORACLE | SQL SERVER | DB2 |
|---|---|---|---|
| Replace NULL | `NVL(a,b)` | `ISNULL(a,b)` | `COALESCE(a,b)` |
| Condition | `DECODE(x,1,'A','B')` | `CASE` or `IIF` | `CASE WHEN x = 1 THEN 'A' ELSE 'B' END` |
| Join text | `a \|\| b` | `a + b` | `COALESCE(a,'') \|\| COALESCE(b,'')` |
| Find text | `INSTR(s,'x')` | `CHARINDEX('x',s)` | `LOCATE('x',s)` |
| Part of text | `SUBSTR(s,1,5)` | `SUBSTRING(s,1,5)` | `SUBSTR(s,1,5)` |
| Compare text | Case-sensitive | Often not case-sensitive | `UPPER(col) = UPPER(:p)` |

DB2 compares text case-sensitively by default. In `COALESCE`, both values need compatible types, so cast them explicitly.

### Dates

| Purpose | ORACLE | SQL SERVER | DB2 |
|---|---|---|---|
| Now | `SYSDATE` | `GETDATE()` | `CURRENT TIMESTAMP` |
| Today | `TRUNC(SYSDATE)` | `CAST(GETDATE() AS DATE)` | `CURRENT DATE` |
| Add 30 days | `d + 30` | `DATEADD(day,30,d)` | `d + 30 DAYS` |
| Add half a day | `d + 0.5` | `DATEADD(hour,12,d)` | `d + 12 HOURS` |
| Whole days between | `TRUNC(d2) - TRUNC(d1)` | `DATEDIFF(day,d1,d2)` | `DAYS(d2) - DAYS(d1)` |
| Format | `TO_CHAR(d,'YYYY-MM')` | `FORMAT(d,'yyyy-MM')` | `VARCHAR_FORMAT(d,'YYYY-MM')` |

:::warn
**Rule for the whole library:** use named units such as `30 DAYS`, or the `DAYS()` function. Never subtract one date from another directly.
:::

### Row Limits, Hierarchies and the Latest Record

| Purpose | ORACLE | SQL SERVER | DB2 |
|---|---|---|---|
| First n rows | `WHERE ROWNUM <= n` | `TOP n` | `ORDER BY x FETCH FIRST n ROWS ONLY` |
| Hierarchy | `CONNECT BY PRIOR` | Recursive query | Join to `LOCANCESTOR` or `ASSETANCESTOR` |
| Latest in a group | Analytic or subquery | `ROW_NUMBER()` | `ROW_NUMBER()`, keep row 1 |

For a hierarchy you can also use a recursive query with a limit on its depth. This example returns the latest reading of each continuous meter on each asset (gauge readings are in the MEASUREMENT table):

```sql
WITH r AS (
  SELECT m.assetnum, m.siteid, m.metername, m.readingdate, m.reading,
         ROW_NUMBER() OVER (PARTITION BY m.assetnum, m.siteid, m.metername
                            ORDER BY m.readingdate DESC) AS rn
  FROM   meterreading m
)
SELECT assetnum, siteid, metername, readingdate, reading FROM r WHERE rn = 1;
```

## Repair the Three Conversions That Lie

### The Outer Join That Loses Rows

```sql
-- Wrong: the filter on the optional table is in WHERE
FROM workorder wo
LEFT OUTER JOIN locations l ON l.location = wo.location AND l.siteid = wo.siteid
WHERE l.type = 'OPERATING'
-- Right, when the ORACLE filter was l.type(+) = 'OPERATING'
-- (without the plus sign, ORACLE removed these rows too: keep WHERE)
FROM workorder wo
LEFT OUTER JOIN locations l ON l.location = wo.location AND l.siteid = wo.siteid
                           AND l.type = 'OPERATING'
```

:::case
{"title":"Labour Cost Falls by 7%","what":"After the first DB2 rehearsal, the monthly cost report of one team showed labour down by 7%.","why":"The filter on the location table was in WHERE. Work orders with no location disappeared.","fix":"The filter moved into the join. A comparison of the two results found the cause in minutes."}
:::

### The NULL That Never Matches

`DECODE(status, NULL, 'none', status)` matches NULL, because `DECODE` treats two NULLs as equal. `CASE status WHEN NULL THEN 'none'` never matches, because NULL is not equal to anything. Always write `CASE WHEN status IS NULL THEN`.

### The 45-Day Job That Reads as 115

On DB2, `CURRENT DATE - DATE(reportdate)` does not return days. It returns a date duration in the form yyyymmdd. One month and 15 days is therefore 115. Use `DAYS(CURRENT DATE) - DAYS(reportdate)`.

In an invented example, one report showed the wrong age for every open job. The fix was one line. A search of the library then found 11 more reports with the same pattern.

## Look Inside the BIRT Scripted Data Set

Most Maximo BIRT reports do not keep SQL in a plain data set. They build it in JavaScript, in a **scripted data set**:

```javascript
// open(): the statement is built as a string, often in pieces
maximoDataSet = MXReportDataSetProvider.create(this.getDataSource().getName(), this.getName());
maximoDataSet.open();
var sqlText = "select wo.wonum, wo.description as wo_desc, a.description as asset_desc, "
            + "l.description as loc_desc, wo.actlabcost "
            + "from workorder wo "
            + "left outer join asset a on a.assetnum = wo.assetnum and a.siteid = wo.siteid "
            + "left outer join locations l on l.location = wo.location and l.siteid = wo.siteid "
            + "where wo.workorderid in (select workorder.workorderid from workorder where "
            + params["where"] + ")";
maximoDataSet.setQuery(sqlText);

// fetch(): bind each output column to the alias
row["wo_desc"]    = maximoDataSet.getString("wo_desc");
row["asset_desc"] = maximoDataSet.getString("asset_desc");
```

:::checklist
{"title":"Check every design","items":[["scan-search","Read the whole open method: list every place that extends the SQL"],["key","Give every column its own alias: three tables here have a DESCRIPTION"],["x","Remove fixed schema names such as MAXIMO.WORKORDER"],["search","Convert the saved queries that reach the report"]]}
:::

Without its own alias, a column can show the wrong field or stop the report. A fixed schema name works only until the target schema has another owner.

:::case
{"title":"It Works Here and Fails There","what":"A report ran well from Report Administration, but failed from the work order list.","why":"The where parameter carries the user's query into the report. A public saved query still used CONNECT BY.","fix":"The team added the saved queries, stored in the QUERY table, to the report programme."}
:::

## See One Report Before and After

This is the original report:

```sql
-- Before: ORACLE
SELECT wo.wonum,
       NVL(wo.actlabcost,0) + NVL(wo.actmatcost,0)        AS total_cost,
       DECODE(wo.status,'COMP','Complete','Open')         AS state,
       TRUNC(SYSDATE) - TRUNC(wo.reportdate)              AS age_days
FROM   workorder wo, locations l
WHERE  wo.location = l.location(+)
AND    l.siteid(+) = wo.siteid
AND    wo.reportdate > SYSDATE - 90
AND    ROWNUM <= 500
ORDER  BY wo.reportdate DESC;
```

```sql
-- After: rewritten for DB2
SELECT wo.wonum,
       COALESCE(wo.actlabcost,0) + COALESCE(wo.actmatcost,0)       AS total_cost,
       CASE WHEN wo.status = 'COMP' THEN 'Complete' ELSE 'Open' END AS state,
       DAYS(CURRENT DATE) - DAYS(wo.reportdate)                     AS age_days
FROM   workorder wo
LEFT OUTER JOIN locations l
       ON l.location = wo.location AND l.siteid = wo.siteid
WHERE  wo.reportdate > CURRENT TIMESTAMP - 90 DAYS
ORDER  BY wo.reportdate DESC
FETCH FIRST 500 ROWS ONLY;
```

:::warn
**Tell the owner before the test.** The old report cut 500 rows first and sorted them later. The new one returns the 500 most recent. The output changes, and that change is the fix. Record it as an expected difference.
:::

## Convert Cognos Layer by Layer

:::fig stack
{"title":"Four Layers, Each With Its Own Test","alt":"Four layers of a Cognos conversion, from top to bottom. Packages and reports: totals match. Native SQL: query subjects pass their test. Framework model: verifies cleanly. Data source connection: sign-on works and the schema is found. When all four pass, the result is the same answers on DB2.","layers":[["file-text","Packages and reports: totals match","purple"],["code","Native SQL: query subjects pass","blue"],["network","Framework model: verifies cleanly","teal"],["plug","Data source: sign-on and schema work","green"]],"out":["circle-check","Same answers","Start at the bottom and test each layer"]}
:::

- **Data source.** Create the DB2 connection under the same data source name.
- **Framework model.** Import the metadata again. Check date against timestamp, decimal precision, relationships and determinants.
- **Native SQL.** Rewrite it with the cookbook, or use model query subjects so that Cognos writes the SQL.
- **Packages and reports.** Publish them again. Run every report with the same prompts on both databases.

Data modules follow the same pattern: change the connection, reload the metadata and test every date calculation.

## Run the Library Like a Production Line

:::fig bars
{"title":"What Happens to 400 Reports","alt":"Bar chart of an invented library of 400 reports. 140 are retired, 150 are green and already portable, 80 are amber and need a mechanical rewrite, 30 are red and need a change of logic.","items":[["Retired",140,"140"],["Green: portable",150,"150"],["Amber: rewrite",80,"80"],["Red: logic change",30,"30",true]],"why":"Retire first: about a third of the work disappears.","note":"Illustrative figures."}
:::

1. **List** every BIRT design (from the REPORT table) and every Cognos report, with owner, last run and users. Include scheduled reports and where their output went, because both work differently in the suite.
2. **Retire** reports with no run in twelve months and no audit need. Maximo's usage log (REPORTUSAGELOG) can miss reports that another system starts through REST, so ask the owner too. Check yearly regulatory reports with the reporting lead first.
3. **Classify.** Red means a logic change: dates, hierarchies, or a row limit before the sort.
4. **Convert in batches** by application area, with one reviewer for each batch.
5. **Compare** every report on a frozen copy of the data.
6. **Sign off** with the owner on totals and sample records.

AI tools may draft amber rewrites. Keep client data and schemas out of public services, and have a person review every rewrite.

This search finds the most common patterns. A report with no hit is not proven portable: date subtraction, `= ''`, joining text with `+` and the saved queries that users apply do not show here. First export the designs from the REPORTDESIGN table or your source control. Search Cognos reports and models for native SQL in the same way.

```sh
# Find ORACLE- and SQL SERVER-specific tokens across all report designs
grep -l -i -E \
  "nvl\(|decode\(|sysdate|rownum|\(\+\)|connect by|isnull\(|getdate\(|dateadd\(|datediff\(|charindex\(|instr\(|to_char\(|trunc\(|top *\(?[0-9]" \
  *.rptdesign

# Count hits per construct to prioritise
for t in "nvl(" "decode(" "sysdate" "rownum" "(+)" "connect by"; do
  printf "%-12s %s\n" "$t" "$(grep -i -o -F "$t" *.rptdesign | wc -l)"; done
```

For a first plan, use 0.25 day for a green report, 0.5 day for amber and 1 to 2 days for red, with comparison and sign-off. These are invented planning values. Measure your first batch and plan again.

Each week, follow four numbers: reports retired, reports converted, reports with no difference at the first attempt (target 80% after the first batch), and differences open for more than five working days (target near zero).

## Prove Every Report on Frozen Data

:::fig steps
{"title":"The Frozen-Copy Test","alt":"Five steps. Freeze one copy of the old database and load DB2 from that same copy, so the data is identical. Run the old and new report with the same parameters. Put both results in tables. Compare them in both directions. Keep the evidence with the owner's name.","items":[["database","Freeze one copy, load DB2 from it"],["play","Run old and new, same parameters"],["table-2","Put both results in tables"],["git-compare","Compare in both directions"],["archive","Keep the evidence"]],"hot":3,"hotlabel":"finds silent errors","cols":5}
:::

```sql
SELECT * FROM result_old EXCEPT ALL SELECT * FROM result_new;   -- missing on DB2
SELECT * FROM result_new EXCEPT ALL SELECT * FROM result_old;   -- extra on DB2
```

`EXCEPT ALL` also compares duplicate rows. Plain `EXCEPT` ignores them. Check the row counts too. Also check missing keys, column values, and NULL against empty string. An invented result looks like this:

| Report | Old rows | New rows | Result |
|---|---|---|---|
| Work order cost by site | 912 | 847 | 65 keys missing: outer-join filter in WHERE |
| Maintenance compliance | 3,120 | 3,120 | No difference |
| Stock value by storeroom | 418 | 418 | No difference |

Time the heavy reports with realistic data. A report that returns the right rows after twenty minutes, while it holds locks, is still a defect. Move heavy reporting to a read-only standby, if the report can accept uncommitted reads and does not write to the database.

:::checklist
{"title":"Keep one record for each report","items":[["user","Owner, last run and number of runs in 12 months"],["flag","Decision and colour: green, amber or red"],["code","SQL changes made, and saved queries affected"],["git-compare","Rows on both sides, and the comparison both ways"],["timer","Time on DB2 with month-end volume"],["circle-check","Date of the data copy, owner's name and sign-off date"]]}
:::

## Answer the Usual Questions

**Can the BIRT designer convert the SQL?** No. It edits designs. The SQL is your work.

**Should we move everything to Cognos or Power BI at the same time?** Only with a reason beyond the migration. If you change database and tool together, every difference has twice as many possible causes.

**What about reports that call database functions or procedures?** They are database code. List them in discovery. Rebuild them on DB2, or move the logic into the report or into Maximo.

The database move itself is a separate project from the upgrade. Our article on [moving Maximo from ORACLE to DB2](/insights-mas92-maximo-oracle-to-db2) covers it.

## Sources

- [IBM Docs, what's new in Maximo Manage 9.1](https://www.ibm.com/docs/SSLPL8_cd/com.ibm.mam.doc/overview/c_wn_manage_91.html)
- [IBM Docs, configuring a stand-alone Cognos Analytics server](https://www.ibm.com/docs/en/SSLPL8_cd/com.ibm.mam.doc/cognos/c_ctr_cognos_standalone.html)
- [IBM DB2 documentation, compatibility vector](https://www.ibm.com/docs/en/db2/11.5?topic=variables-db2-compatibility-vector-registry-variable)
- IBM Community blog, Cognos licensing clarified (January 2024), community.ibm.com
- IBM Community, user group discussion on the future of BIRT (November 2025), community.ibm.com. Opinion, not an IBM statement
- [Eclipse BIRT project](https://eclipse-birt.github.io/birt-website/)
