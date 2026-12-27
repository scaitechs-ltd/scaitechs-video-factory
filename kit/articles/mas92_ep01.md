---
title: Moving Maximo 7.6 From ORACLE to DB2 Without Silent Errors
lead: The data copy almost never fails. The trouble comes later, from reports that lose rows and alerts that fire on every work order, with no error message. This article shows where these silent errors hide, how to remove them before go-live, and how to run the move in one weekend.
theme: maximo
photo: fiber
---
## Change One Thing at a Time

IBM's upgrade to Maximo Manage keeps your database engine. A Maximo on ORACLE becomes a Manage on ORACLE. A move to DB2 is therefore a **separate project**, before or after the upgrade.

This article is for teams whose [discovery](/insights-mas92-pre-migration-discovery) found little database code and mostly portable SQL. For them, DB2 first has one big advantage: every defect has one obvious cause. Check the calendar first: IBM's dual support for Maximo 7.6.1.x ends on 30 April 2027. 

If you traded up perpetual licences, your right to use 7.6 ends that day too. With a subscription, 7.6 stays within the terms after that date, but without dual support. Confirm your case with IBM in writing. If two projects do not fit before that date, ask IBM about your options before you start.

:::fig chain
{"title":"DB2 First, Then the Upgrade","alt":"A chain of four boxes. Maximo 7.6.1 runs on ORACLE. It moves to DB2 on the same Maximo release, so only the database changes. The team then lets the system settle. Last, Maximo is upgraded to Maximo Application Suite 9.2 on DB2, so only the application changes.","items":[["database","Maximo 7.6.1 on ORACLE","today"],["arrow-right-left","Maximo 7.6.1 on DB2","only the database changes"],["hourglass","Stabilise","fix and measure"],["rocket","Suite 9.2 on DB2","only the application changes"]],"key":1}
:::

## Prove That Both Sides Run the Same Software

Teams underestimate this condition most. The target needs the same base release, the same fix pack and interim fixes, the same industry solutions and add-ons, and the same build of the customisation archive.

A slightly newer fix pack can define a column differently. The load then fails on a column that nobody touched. Compare the installed product lists, then run these queries on both databases and compare the results.

```sql
-- Run on both databases; compare the two outputs
SELECT objectname, attributename, maxtype, length, scale, required, persistent
FROM   maxattribute
ORDER  BY objectname, attributename;

SELECT objectname, entityname, persistent, userdefined FROM maxobject ORDER BY objectname;
SELECT parent, name, child, whereclause FROM maxrelationship ORDER BY parent, name;
```

A rehearsal database is a copy of production, so it still knows the real addresses. Before you start Maximo on it, switch off outbound interfaces, emails, cron tasks and escalations.

Also agree three points in writing before the first rehearsal:

:::checklist
{"title":"Three agreements before you start","items":[["file-text","**Upper and lower case.** DB2 compares text case-sensitively by default. Check what your ORACLE source does, above all for codes typed by users."],["clock","**Time zone.** If ORACLE used UK local time and DB2 uses UTC, new records sit an hour apart in summer. Decide, then test records created at 00:30 and 01:30 on the night the clocks go back."],["book-open","**Character set.** Confirm that DB2 can store every character in your names and descriptions."]]}
:::

:::warn
**Check the version and the licence.** Choose a DB2 version that IBM's compatibility reports list for your 7.6.1 fix pack and for the Manage version you will upgrade to. A new DB2 12 installation without a licence file runs as a 30-day trial. An upgrade of DB2 from 11 to 12 fails without the licence.
:::

## Follow Twelve Steps in This Order

| Step | What to do | Why, or how |
|---|---|---|
| Freeze | Stop changes to applications, domains and database configuration | The target must not move |
| Build | Create the DB2 database to IBM's Maximo guidance | Page sizes, buffer pools, table spaces |
| Schema | Let Maximo create the empty schema | Never translate ORACLE table scripts by hand |
| Customise | Apply the same customisation archive | Same build as the source |
| Compare | Run the queries above | No unexplained difference |
| Archive | Leave behind history you do not need | Agree with the business and the auditors |
| Load | Use a load tool that your team trusts | Into the schema Maximo created |
| Restore | Put back the DB2 system properties | See the section on properties |
| Rewrite | Apply the SQL rewrites | Portable ones proven on ORACLE, DB2-only ones in rehearsal |
| Statistics | Run `RUNSTATS` on every table and index, then rebind packages | Before any performance test |
| Reset | Restart the sequences | The very last data step |
| Check | Run Integrity Checker in report mode until clean, then compare totals. Test any repair on a restored copy first, with a backup | Use totals the business trusts |

:::fig steps
{"title":"Rehearse Three Times, Then Go","alt":"Four steps. The first rehearsal finds the problems. The second rehearsal proves the fixes. The third rehearsal proves the timing with the people who will run the cutover. Then the real cutover, with a named person who decides go or no-go.","items":[["scan-search","First rehearsal finds the problems"],["wrench","Second proves the fixes"],["timer","Third proves the timing"],["rocket","Cutover, with a named decision maker"]],"hot":3,"cols":4}
:::

Keep the ORACLE source untouched until sign-off. Until users start work on DB2, going back is a change of connection, not a restore. After that, going back loses all the work entered on DB2, so take the go or no-go decision before you open the system.

## DB2 Cannot Simply Pretend to Be ORACLE

DB2 has a compatibility setting with an ORACLE profile:

```sh
db2set DB2_COMPATIBILITY_VECTOR=ORA
db2stop
db2start
```

It enables features such as `ROWNUM`, `DUAL` and `CONNECT BY`. However, the parts that matter most for data work only in databases **created after** the setting: ORACLE `NUMBER`, `DATE` as a timestamp, and an empty string as NULL.

A Maximo database on DB2 is normally created without them. If you force ORACLE behaviour onto it, every table may treat dates and empty strings differently. Nobody can test that fully.

There is a second trap. Current DB2 releases accept `(+)`, `NVL`, `DECODE`, `INSTR` and `TO_CHAR` even without the setting. They run, but empty strings and dates still behave the DB2 way.

The reliable answer is SQL that you rewrite and test yourself, in two groups:

:::fig columns
{"title":"Two Groups of SQL Rewrites","alt":"Two groups of rewrites. Portable rewrites run on both databases: COALESCE, searched CASE, LEFT OUTER JOIN, the ancestor tables, and FETCH FIRST on ORACLE 12c or later. Make them on ORACLE before the move and prove them in production there. DB2-only rewrites do not run on ORACLE: date forms, LOCATE and VARCHAR_FORMAT. Prepare them early, prove them on the DB2 rehearsal database and apply them at the cutover.","bg":"ice","cols":[{"title":"Portable","icon":"circle-check","color":"green","fit":"Prove on ORACLE, before the move","points":[["y","COALESCE, searched CASE"],["y","LEFT OUTER JOIN"],["y","Ancestor tables"],["y","FETCH FIRST, from ORACLE 12c"]]},{"title":"DB2 only","icon":"database","color":"db2","fit":"Prove in rehearsal, apply at cutover","points":[["-","Date forms, such as + 1 DAY"],["-","LOCATE"],["-","VARCHAR_FORMAT"],["n","These do not run on ORACLE"]]}]}
:::

## Five SQL Traps Give No Error

:::fig matrix
{"title":"The Same Statement, Two Results","alt":"Three behaviours compared between ORACLE and DB2. Joining text with a NULL: ORACLE ignores the NULL and keeps the name; DB2 returns NULL and the name disappears. An empty string: ORACLE treats it as NULL; DB2 treats it as a real value. Subtracting two dates with a time: ORACLE date arithmetic gives a number of days; DB2 gives a packed number in which one day is 1,000,000.","heads":["ORACLE","DB2"],"rows":[{"icon":"user","label":"Text joined with NULL","color":"blue","cells":["The name stays","The whole name becomes NULL"]},{"icon":"file-text","label":"Empty string","color":"purple","cells":["The same as NULL","A real, empty value"]},{"icon":"calendar","label":"Date and time, subtracted","color":"coral","cells":["A number of days","A packed number: one day is 1,000,000"]}]}
:::

### Empty Strings and NULL

NULL means “no value”. On DB2, text joined with NULL becomes NULL.

| Statement | ORACLE | DB2 |
|---|---|---|
| `'JOHN' \|\| NULL \|\| ' SMITH'` | `JOHN SMITH` | NULL |
| `WHERE middlename = ''` | Never true | True for empty values |
| `WHERE middlename IS NULL` | True for empty and NULL | True for NULL only |

Protect each part that can be NULL, then trim the result. Search every stored statement for `= ''` and `<> ''` as well.

```sql
TRIM(COALESCE(firstname,'') || ' ' || COALESCE(middlename,'') || ' ' || COALESCE(lastname,''))
```

:::case
{"title":"The Report That Lost 140 Engineers","what":"In the first rehearsal, a workload report showed 760 engineers instead of 900. There was no error.","why":"The report joined first name, middle name and team code. One NULL removed the whole name on DB2.","fix":"A comparison of totals between the two systems found it. The COALESCE fix took ten minutes. Finding the cause took two days."}
:::

### Date Arithmetic

| ORACLE | DB2 form (does not run on ORACLE) |
|---|---|
| `SYSDATE` | `CURRENT TIMESTAMP` |
| `TRUNC(SYSDATE)` | `CURRENT DATE` |
| `reportdate + 1` | `reportdate + 1 DAY` |
| `reportdate + 0.5` | `reportdate + 12 HOURS` |
| `TRUNC(SYSDATE) - TRUNC(reportdate)` (whole days) | `DAYS(CURRENT TIMESTAMP) - DAYS(reportdate)` |
| `(d2 - d1) * 24` (hours) | `(DAYS(d2) - DAYS(d1)) * 24 + (MIDNIGHT_SECONDS(d2) - MIDNIGHT_SECONDS(d1)) / 3600.0` |

Subtraction is the dangerous one. DB2 returns a **timestamp duration**, a number that packs years, months, days, hours, minutes and seconds (`yyyymmddhhmmss`). One minute is 100. One day is 1,000,000.

```sql
-- Wrong after a literal translation: almost every row qualifies
WHERE (CURRENT TIMESTAMP - reportdate) > 30
-- Right, and it can use an index
WHERE reportdate < CURRENT TIMESTAMP - 30 DAYS
```

:::warn
**A word-for-word translation can flood your users.** An escalation meant for work older than 30 days now fires on work older than about 30 **seconds**: nearly every open work order.
:::

### Outer Joins

```sql
-- ORACLE
WHERE wo.location = l.location(+) AND wo.siteid = l.siteid(+)
  AND l.type(+) = 'OPERATING'
-- Portable
FROM workorder wo
LEFT OUTER JOIN locations l
  ON l.location = wo.location AND l.siteid = wo.siteid
  AND l.type = 'OPERATING'
```

A filter that has `(+)` on ORACLE belongs in the `ON` clause. In the `WHERE` clause, it removes the rows that have no match, without a warning. A filter without `(+)` already removed those rows on ORACLE: leave it in `WHERE`.

### Hierarchies

Replace `CONNECT BY` on locations or assets with Maximo's own tables, LOCANCESTOR and ASSETANCESTOR. They hold every parent of every record, so one join works on any database.

```sql
SELECT l.location, l.description
FROM   locations l
JOIN   locancestor a ON a.location = l.location AND a.siteid = l.siteid
WHERE  a.ancestor = 'B1' AND a.siteid = 'SITE1'
  AND  a.systemid = '<primary system>';
```

The filter on `systemid` matters. A location can belong to several location systems, and without it the same location can appear more than once.

Use a recursive query only for hierarchies you built yourself, and limit its depth.

### Row Limits and Renamed Functions

| ORACLE | Rewrite | Watch |
|---|---|---|
| `WHERE ROWNUM <= 10 ... ORDER BY x` | `ORDER BY x FETCH FIRST 10 ROWS ONLY` | Portable from ORACLE 12c. The old query took ten rows, then sorted. The new one sorts first, so results can change, correctly |
| `DECODE(status, NULL, 'none', status)` | `CASE WHEN status IS NULL THEN 'none' ELSE status END` | Portable. DECODE matches NULL with NULL; a simple CASE does not |
| `NVL(a, b)` | `COALESCE(a, b)` | Portable. DB2 wants compatible types; cast them |
| `INSTR(text, 'x')` | `LOCATE('x', text)` | DB2 only. The arguments change places |
| `TO_CHAR(d, 'YYYY-MM-DD')` | `VARCHAR_FORMAT(d, 'YYYY-MM-DD')` | DB2 only |
| `SELECT ... FROM dual` | `SELECT ... FROM sysibm.sysdummy1` or `VALUES (...)` | DB2 only |

## Prepare DB2 for the First Busy Morning

On ORACLE, readers never block writers. DB2 keeps its locks in memory. When that memory fills, many row locks can become **one lock on the whole table**.

:::case
{"title":"Screens Freeze at Twenty Past Nine","what":"On the first morning, a month-end report started at 09:00. At 09:20 the screens froze at three sites. Nobody saw an error.","why":"The lock memory filled, row locks became a table lock, and LOCKTIMEOUT was still −1, which means “wait for ever”.","fix":"Set a finite lock timeout, monitor lock waits, and move heavy reports to a read-only standby database."}
:::

:::fig quad
{"title":"Four Settings Before Users Arrive","alt":"Four areas to prepare on DB2. Locks: set a finite lock timeout and watch lock waits and escalations from day one. Reports: run heavy reports on a read-only standby. Statistics: run RUNSTATS on every table and rebind before tests. Page size: check wide tables and leave room for new attributes.","bg":"blue","items":[["lock","Locks","A finite timeout, and lock monitoring from day one","coral"],["chart-column","Reports","Heavy ones on a read-only standby","teal"],["gauge","Statistics","RUNSTATS on every table, then rebind","yellow"],["columns-3","Page size","Room for wide tables and new attributes","purple"]]}
:::

- **Locks.** Agree the timeout with the application team. IBM's Maximo guidance also lists settings that reduce waiting, such as `DB2_SKIPINSERTED`, `DB2_SKIPDELETED` and `DB2_EVALUNCOMMITTED`. Test them on your own workload first.
- **Standby.** DB2 calls this High Availability Disaster Recovery (HADR), with reads on standby. Queries there use uncommitted read, so a report can show changes that are not yet committed, and some maintenance on the primary interrupts them. Reports that write to the database cannot run there. Check the licence for a standby that serves reports.
- **Statistics.** A freshly loaded database has none, so DB2 guesses how to run each query. Include distribution and index statistics. Then compare the slowest screens and heaviest cron tasks with your ORACLE timings.
- **Page size.** DB2 stores a row inside one page. Tables with many custom columns need larger pages. A table near the limit can refuse a new attribute later.

## Reset the Sequences Last

A sequence gives each new record its internal unique ID. The MAXSEQUENCE table lists every sequence and the column it feeds. After the final load, each one must restart above the highest value in the data.

```sql
-- For each MAXSEQUENCE row: find the maximum, then restart above it with a margin
SELECT MAX(workorderid) FROM workorder;          -- e.g. 121050
ALTER SEQUENCE workorderseq RESTART WITH 121150;  -- margin of 100
```

:::case
{"title":"A Duplicate Key at 06:02","what":"The first service request on go-live morning failed with a duplicate key.","why":"The team had reset the sequences before the final load, and that load brought higher numbers.","fix":"The sequence reset is now the last data step, with a margin and with saved evidence."}
:::

## Two Settings Travel With the Data by Mistake

**Database properties.** Maximo keeps settings for its database in its own tables (the `mxe.db` family). If you copy the data, DB2 inherits ORACLE settings. Export these properties from a clean DB2 installation of the same release before the load. Restore them right after it.

**Text search.** Attributes with search type TEXT used ORACLE Text. On DB2 they need DB2 text search, or a change to the search type WILDCARD. If you forget them, description searches fail on the first morning. List them:

```sql
SELECT objectname, attributename FROM maxattribute WHERE searchtype = 'TEXT';
```

## Run the Cutover Hour by Hour

These invented times come from a third rehearsal, not from an estimate.

| Time | Step | Owner |
|---|---|---|
| Fri 18:00 | Freeze; users out; integrations paused; queues empty | Maximo administrator |
| Fri 19:00 | Final ORACLE extract of the changes | DBA |
| Fri 22:00 | Load the changes into DB2 | DBA |
| Sat 02:00 | SQL rewrites applied; `mxe.db` properties restored | Maximo administrator |
| Sat 03:00 | RUNSTATS and rebind | DBA |
| Sat 05:00 | **Sequences reset** | DBA |
| Sat 06:00 | Integrity Checker | Maximo administrator |
| Sat 09:00 | Agreed totals compared on both systems | Business owners |
| Sat 14:00 | Sample of reports; quick integration tests | Reporting lead, integration owner |
| Sat 18:00 | **Go or no-go** | Named decision maker |
| Sun | Integrations resumed; monitoring | All |

Keep the runbook in a spreadsheet, for example `oracle-to-db2-runbook.xlsx`. Give each step an owner by role, the measured minutes of each rehearsal, the planned start, the evidence file and a go or no-go mark. Mark the steps after which going back costs more than a change of connection.

## Compare Answers the Business Already Trusts

Ask both systems the same question, at the same snapshot. Adapt these examples to your configuration.

```sql
-- Work orders not closed or cancelled, by site and status
SELECT siteid, status, COUNT(*) FROM workorder
WHERE historyflag = 0 GROUP BY siteid, status ORDER BY siteid, status;

-- Labour hours this month by craft
SELECT craft, SUM(regularhrs) FROM labtrans
WHERE startdate >= <first day of month> GROUP BY craft;

-- Stock value by storeroom
SELECT b.siteid, b.location, SUM(b.curbal * c.avgcost) FROM invbalances b
JOIN invcost c ON c.itemnum = b.itemnum AND c.itemsetid = b.itemsetid
  AND c.location = b.location AND c.siteid = b.siteid
  AND COALESCE(c.conditioncode,'~') = COALESCE(b.conditioncode,'~')
GROUP BY b.siteid, b.location;
```

Replace the date placeholder with the form that each database accepts. The stock query also joins on the condition code. An item can have one balance and one cost for each condition, and without this join the value is too high.

Add a second sheet to the runbook with the ORACLE result, the DB2 result and the difference. The difference must be zero before sign-off. This one habit finds most of the wrong figures. It does not test escalations, locks, sequences or text search: check those separately.

## Check These Points Before Go-Live

:::checklist
{"items":[["layers","Same products, fix packs, add-ons and archive build on both sides"],["clock","Case rules, time zone and character set agreed and tested"],["scan-search","Every stored SQL statement found and classified; portable rewrites proven on ORACLE, DB2-only ones in rehearsal"],["file-code","Text joins, empty strings, dates and outer joins corrected"],["network","Hierarchies use the ancestor tables"],["lock","Lock timeout set, lock monitoring live, reports on the standby"],["gauge","RUNSTATS and rebind done; speed compared with ORACLE"],["columns-3","Row widths checked"],["key","Sequences reset after the final load, with evidence"],["settings","The mxe.db properties restored from a clean DB2 installation"],["search","Search type TEXT handled"],["circle-check","Integrity Checker clean, and every custom report compared on totals"],["archive","ORACLE source kept read-only for a few weeks"]]}
:::

## Short Answers to Common Questions

- **Can we move and upgrade in one weekend?** It is technically possible, but every defect would then have two possible causes. Stabilise first.
- **Does the move change our Maximo licence?** It changes the database licence. Check DB2 editions and entitlements with IBM before you size the server.
- **What if our source is SQL SERVER?** The method is the same. The usual traps are `ISNULL`, `TOP`, `GETDATE`, joining text with `+`, and comparisons that ignore case.
- **How much stored SQL is typical?** It varies enormously. Only a count on your own system is reliable.

The reports need their own plan: see [BIRT and Cognos reports to DB2](/insights-mas92-birt-cognos-reports-to-db2).

## Sources

- [IBM, the DB2_COMPATIBILITY_VECTOR variable](https://www.ibm.com/docs/en/db2/11.5?topic=variables-db2-compatibility-vector-registry-variable)
- [IBM, DB2 compatibility features for ORACLE](https://www.ibm.com/docs/en/db2/11.5?topic=features-compatibility-oracle)
- IBM DB2 documentation, list of built-in functions. The outer join part of the compatibility setting is obsolete because the operator is always enabled.
- IBM DB2 documentation, SQL reference, “Datetime arithmetic in SQL”
- IBM Redbooks, ORACLE to DB2 Conversion Guide: Compatibility Made Easy (SG24-7736)
- IBM Community, practitioner discussion on moving from 7.6.1.2 to version 9 (November 2025), community.ibm.com
- [IBM Support, Maximo Manage and Java 25, for the later upgrade](https://www.ibm.com/support/pages/ibm-maximo-manage-transition-java-25-maximo-application-suite-92-support-announcement)
