---
title: Pre-Migration Discovery: Find the Surprises in Maximo 7.6 Early
lead: When a Maximo migration fails, the cause is usually something nobody knew was there. This article gives you a five-week, read-only plan to find them: six queries, ten conversations and one backlog. At the end you know what to move, what to retire, and which step comes first.
theme: maximo
photo: fiber
---
## Look Before You Plan

A database job feeds a warehouse system every night. A report runs once a year for a regulator. Forty thousand lines of database code hold a cost rule. If you find these in week two, the price is a meeting. In month four, it is a quarter.

:::fig change
{"title":"Three Things Can Change at Once","alt":"Three changes in a move from Maximo 7.6.1 to Maximo Application Suite 9.2. Named WebSphere servers become containers on Red Hat OpenShift, run by operators. Servers on site often become a cloud. ORACLE or SQL SERVER may become DB2, as a separate step, because the upgrade keeps the database engine.","left":"Maximo 7.6.1","right":"Suite 9.2","rows":[["server","WebSphere on named servers","container","Containers on OpenShift"],["building","Often servers on site","cloud","Often a cloud"],["database","ORACLE or SQL SERVER","database","Perhaps DB2, as a separate step"]]}
:::

“We have run this system for twelve years, we know it.” That is the reason to look. Twelve years means many small decisions by people who have left. Documents describe what was intended. The database describes what happened.

The examples use an ORACLE source. Notes explain what changes on SQL SERVER.

## Give It Five Weeks and Read-Only Access

:::fig timeline
{"title":"A Five-Week Plan","alt":"A plan over five weeks. Access and read-only queries run in weeks one and two. Interviews run in weeks two and three. Classification, decisions and design run in weeks three to five. The order-of-move decision comes at the end of week five.","total":5,"items":[["Access and queries",1,2,"blue"],["Ten interviews",2,3,"teal"],["Classify and decide",3,5,"purple"],["Order of the move",5,5,"yellow"]],"note":"Weeks."}
:::

Ask for a **read-only account on a recent copy of production**, not production itself. Then nobody worries about heavy counts. Run this check first, so that you can repeat every later result.

```sql
-- Pre-flight, ORACLE source, read-only
SELECT USER FROM dual;                                            -- who am I?
SELECT owner FROM all_tables WHERE table_name = 'MAXOBJECT';      -- schema owner
SELECT banner FROM v$version WHERE ROWNUM = 1;                    -- database version
SELECT value FROM nls_database_parameters
 WHERE parameter = 'NLS_CHARACTERSET';                            -- character set
```

A separate read-only account needs two more things:

- **Table names.** Run `ALTER SESSION SET CURRENT_SCHEMA = <schema owner>;` first, with the owner that the check found. Without it, ORACLE does not find the Maximo tables. The account also needs SELECT on them.
- **Dictionary views.** The `USER_` views show only what the connected account owns, so here they return nothing. The queries below use the `DBA_` views. Ask the DBA for `SELECT_CATALOG_ROLE`, or for SELECT on `DBA_SOURCE`, `DBA_SCHEDULER_JOBS` and `DBA_SEQUENCES`.

:::warn
**Zero rows can mean a missing right.** Check your grants before you decide that there is no database code. The `ALL_` views also run, but they list only what the account may see, so they can count too little.
:::

Some facts are in no query. Collect them in week one:

:::checklist
{"title":"What no query shows","items":[["package","Add-ons and industry solutions. Those no longer available in the suite must be deactivated and removed before the upgrade"],["smartphone","Use of Maximo Mobile, Spatial, Scheduler and other parts with their own upgrade"],["clipboard-check","A current Integrity Checker report, in report mode"],["settings","No pending database configuration changes in MAXOBJECTCFG and MAXSYSINDEXES"],["file-code","The customisation archive and its source code"],["plug","Every integration: endpoints, channels, services, tables, files, and the person on the other side"]]}
:::

:::warn
**Find the source code in week one.** Maximo Manage 9.2 runs on Java 25, so custom Java must be compiled again. If only the compiled classes exist, plan a rewrite now.
:::

## Six Queries Show What Exists

### Custom Fields and Objects

```sql
SELECT o.objectname,
       o.userdefined AS custom_object,   -- 0 = standard object, 1 = custom object
       COUNT(*) AS custom_attributes
FROM   maxattribute a
JOIN   maxobject o ON o.objectname = a.objectname
WHERE  a.userdefined = 1
GROUP  BY o.objectname, o.userdefined
ORDER  BY custom_attributes DESC;

SELECT COUNT(*) AS custom_objects FROM maxobject WHERE userdefined = 1;
```

Both tables have a USERDEFINED column. Always write `a.userdefined`, or ORACLE rejects the query as ambiguous.

About a hundred custom attributes on standard objects is normal. Dozens of custom objects usually mean that somebody built a module inside Maximo. Give it its own owner and test plan.

### SQL Saved as Data

Users and consultants save SQL inside Maximo: in relationships, queries, conditions, escalations, start centre KPIs and scripts. Search it for ORACLE dialect.

```sql
-- ORACLE source, read-only. TO_CLOB keeps the UNION ALL valid whether a column is text or CLOB.
WITH stored_sql AS (
  SELECT 'RELATIONSHIP' AS src, TO_CLOB(UPPER(whereclause)) AS t FROM maxrelationship
  UNION ALL SELECT 'QUERY',      TO_CLOB(UPPER(clause))     FROM query
  UNION ALL SELECT 'CONDITION',  TO_CLOB(UPPER(expression)) FROM condition
  UNION ALL SELECT 'ESCALATION', TO_CLOB(UPPER(condition))  FROM escalation
  UNION ALL SELECT 'AUTOSCRIPT', TO_CLOB(UPPER(source))     FROM autoscript
)
SELECT src,
       COUNT(*)                                                     AS fragments,
       SUM(CASE WHEN t LIKE '%NVL(%'        THEN 1 ELSE 0 END)      AS nvl,
       SUM(CASE WHEN t LIKE '%DECODE(%'     THEN 1 ELSE 0 END)      AS decode_fn,
       SUM(CASE WHEN t LIKE '%SYSDATE%'     THEN 1 ELSE 0 END)      AS sysdate_kw,
       SUM(CASE WHEN t LIKE '%ROWNUM%'      THEN 1 ELSE 0 END)      AS rownum_kw,
       SUM(CASE WHEN t LIKE '%(+)%'         THEN 1 ELSE 0 END)      AS plus_join,
       SUM(CASE WHEN t LIKE '%CONNECT BY%'  THEN 1 ELSE 0 END)      AS connect_by,
       SUM(CASE WHEN t LIKE '%TRUNC(%'      THEN 1 ELSE 0 END)      AS trunc_fn,
       SUM(CASE WHEN t LIKE '%TO_CHAR(%'    THEN 1 ELSE 0 END)      AS to_char_fn
FROM   stored_sql
GROUP  BY src
ORDER  BY src;
```

This list is not complete. Start centre KPIs (KPIMAIN), table domains (MAXTABLEDOMAIN), database views and report designs also hold SQL. Check which columns hold it on your release and add them. A hit in a script is a reason to read the script, not a defect.

If you plan a move to DB2, this grid is the best early estimate of the work. Some hits fail there: `ROWNUM`, `CONNECT BY` and calculations with `SYSDATE`. Others are accepted by current DB2 releases but can behave differently with empty strings and dates: `NVL`, `DECODE` and `(+)`. Mark each hit *works unchanged*, *needs a rewrite* or *retire*.

Do the portable rewrites on ORACLE **before** the move, so that production proves them:

| ORACLE | Portable form |
|---|---|
| `NVL` | `COALESCE` |
| `DECODE` | A searched `CASE` |
| `(+)` | `LEFT OUTER JOIN` |
| `CONNECT BY` on locations or assets | A join on LOCANCESTOR or ASSETANCESTOR. Always join on SITEID too, and filter LOCANCESTOR on one SYSTEMID |
| `SYSDATE`, where it fits | The Maximo variable `:&DATE&` |

Forms that only DB2 accepts do not run on ORACLE. One example is a `SYSDATE` calculation that becomes `CURRENT TIMESTAMP` with labelled durations, such as `- 7 DAYS`. Prepare these early and prove them on the DB2 rehearsal database.

### Code Inside the Database

```sql
SELECT type, COUNT(DISTINCT name) AS objects, COUNT(*) AS lines
FROM   dba_source
WHERE  owner = '<schema owner>'      -- from the first check, in capitals
GROUP  BY type
ORDER  BY lines DESC;

SELECT owner, job_name, enabled, repeat_interval, last_start_date
FROM   dba_scheduler_jobs
WHERE  owner = '<schema owner>';
-- then run it without the filter: jobs of other accounts
-- can touch Maximo tables too
-- older estates: also check DBA_JOBS (filter on schema_user)
```

Maximo keeps its rules in the application, so **most** code you find here is custom. Not all: ORACLE Text objects and DBA tools can sit in the same schema. Read the names before you count lines as work.

:::warn
**Write one line for every trigger:** the table, the event and the rule in plain words. A trigger can be the only place where a business rule lives. If nobody rebuilds it, the rule stops and nothing reports it.
:::

On SQL SERVER, join `sys.sql_modules` to `sys.objects` for code, and read `msdb.dbo.sysjobs` for scheduled jobs.

### Data Growth

```sql
SELECT EXTRACT(YEAR FROM reportdate) AS yr, COUNT(*) AS workorders
FROM   workorder
GROUP  BY EXTRACT(YEAR FROM reportdate)
ORDER  BY yr;
```

Repeat it for WOSTATUS, LABTRANS, MATUSETRANS, MATRECTRANS, INVTRANS, the audit tables and your own history tables. The curve shows what you can archive, and the storage you need for five years. Agree the retention rule with the business and the auditors before the move.

### Sequences Behind Their Data

```sql
SELECT ms.sequencename, ms.tbname, ms.name AS columnname, s.last_number
FROM   maxsequence ms
LEFT   JOIN dba_sequences s ON s.sequence_name = ms.sequencename
                            AND s.sequence_owner = '<schema owner>';
-- empty last_number: the sequence is missing, or the owner is wrong
-- with a cache, last_number can be above the real next value,
-- so a small overlap can stay hidden
-- for each row, run: SELECT MAX(<columnname>) FROM <tbname>;
-- flag rows where MAX(column) >= last_number
```

A sequence gives each new row its internal unique ID. Visible numbers, such as a work order number, usually come from the AUTOKEY table instead. If a sequence is behind the data, someone once loaded rows around Maximo. Ask the DBA to correct it before the move: first on a test system, then in production with a backup and a method agreed with IBM Support. If not, a duplicate-key error moves with you.

### Reports That Really Run

```sql
SELECT r.reportname, r.appname, COUNT(u.reportname) AS runs_12m,
       MAX(u.enddate) AS last_run
FROM   report r
LEFT   JOIN reportusagelog u
       ON u.reportname = r.reportname
      AND u.appname = r.appname
      AND u.enddate >= ADD_MONTHS(SYSDATE, -12)
GROUP  BY r.reportname, r.appname
ORDER  BY runs_12m;
```

A report with no runs is a candidate to retire, but ask the reporting lead first. Some legal reports run once a year, and a run a few weeks late falls outside twelve months. Runs started through REST may be missing from the log. If usage logging was never on, switch it on now. Two months of real data are better than a guess.

## Make a Separate List for Java 25

IBM says that Maximo Manage uses only Java 25 from the April 2026 feature release, with no compatibility mode. Recompile custom Java, replace libraries that conflict (IBM names `ant.jar`), and move add-ons to their Java 25 versions. Then test customisations, reports, scripts and web services.

| Item | Where to find it |
|---|---|
| Custom Java classes | CLASSNAME in MAXOBJECT, MAXATTRIBUTE and CRONTASKDEF; integration classes and handlers; look for packages that are not IBM's |
| Other libraries | The customisation archive |
| Add-ons, industry solutions | Installed product list; confirm a Java 25 build for each |
| Scripts by language | `SELECT scriptlanguage, COUNT(*) FROM autoscript GROUP BY scriptlanguage` |
| Changed email templates | Communication templates; apply your changes again by hand after the upgrade |
| User creation code | Scripts and integrations that create users or give roles through APIs; 9.2 removes several of these APIs |
| Self Service Center | Deprecated in favour of Self Serve |

Old code often still compiles. The problem is usually around it: a library, a removed API, or an add-on without a Java 25 build. See [getting customisations ready for Java 25](/insights-mas92-java25-customisations).

## Ten Conversations Show Why

Queries show what exists. People explain why, and who would notice if it stopped. Plan about thirty minutes each.

| Role | A question that works |
|---|---|
| Maximo administrator | What was ever changed directly in the database? Which cron tasks would you miss? |
| DBA | Which outside systems log in? Which jobs run at night, and who owns them? |
| Integration owner | Who reads Maximo tables directly? |
| Reporting lead | Which reports leave the organisation? Which run once a year? |
| Finance | Which monthly figures come from Maximo, and who checks them? |
| Planning | Which screens and queries do you use every morning? |
| Mobile lead | Which devices, apps and offline functions do people need? |
| Security | How do users sign in, and which accounts are shared? |
| Service desk | What do users call about most? |
| Business owner | What must be true on the first Monday after go-live? |

End each one with the same question: *what do you know about Maximo that you think nobody else knows?* Write the answers straight into the backlog.

:::case
{"title":"The Job at Two in the Morning","what":"A query found a database job that ran every night at 02:00. Nobody on the Maximo team knew it.","why":"It wrote stock levels to a file for a warehouse system. The warehouse team believed that Maximo sent the file.","fix":"Before the move, the job became a proper publish channel with an owner."}
:::

## Turn Findings Into Decisions

Keep one backlog in a spreadsheet, such as `discovery-backlog.xlsx`, with one row for each item. Every row gets one of four decisions.

:::fig quad
{"title":"Four Decisions for Every Finding","alt":"Four possible decisions. Retire: nobody needs it, so there is nothing to convert, test or support. Move as it is: it works unchanged. Move and test again: it should work but needs proof. Rework: it must be changed before or during the move.","items":[["archive","Retire","Nothing left to convert, test or support","green"],["arrow-right","Move as it is","It works unchanged","blue"],["scan-search","Move and test again","It should work, but prove it","yellow"],["wrench","Rework","It must change","red"]]}
:::

Record these columns: ID, item, how you found it, category, origin (standard, add-on or custom), decision, effort in days, risk if missed, owner by role, evidence and status. Sort by risk, then by effort. Keep retired rows too. They prove that you removed something on purpose.

:::case
{"title":"410 Reports and One Regulator","what":"Of 410 custom reports, 260 had not run in a year. One of them was a yearly safety report without an owner.","why":"Only an interview revealed it. A list of unused reports would have removed it.","fix":"The team retired 259 reports, rewrote that one and gave it an owner. The conversion work fell by more than half."}
:::

Add two pictures: the architecture before and after, and the data flows. Mark every flow that reads or writes the database directly. Those break when the database changes.

## Decide the Order of the Move

The upgrade keeps your database engine, so a move to DB2 is a separate project. The evidence tells you which comes first. Check the calendar too: IBM ends dual support for Maximo 7.6.1.x on 30 April 2027. 

If you traded up perpetual licences, your right to use 7.6 ends that day too. With a subscription, 7.6 stays within the terms after that date, but without dual support. Confirm your case with IBM in writing. If both steps cannot finish by then, plan the upgrade first.

:::fig columns
{"title":"Which Step Comes First?","alt":"Three cases. DB2 first on the same Maximo release: when there is little database code, stored SQL is mostly portable, or an ORACLE licence renewal is due soon. Upgrade first on ORACLE: when there is a large amount of database code or many systems read tables directly. Clean up first: when hundreds of reports have no owner.","cols":[{"title":"DB2 first","icon":"database","color":"green","fit":"Then upgrade","points":[["y","Little database code"],["y","Mostly portable SQL"],["y","ORACLE renewal due soon"]]},{"title":"Upgrade first","icon":"rocket","color":"blue","fit":"DB2 later, on its own","points":[["y","Very much database code"],["y","Many systems read tables"]]},{"title":"Clean up first","icon":"filter","color":"yellow","fit":"Before either step","points":[["y","Hundreds of reports without an owner"]]}]}
:::

Write the decision on one page: the order, the evidence, the date and who agreed.

:::case
{"title":"41,000 Lines of Database Code","what":"Eighteen packages held a cost allocation engine. Estimates to convert it ran from eight to fourteen weeks.","why":"Converting it during the upgrade would have changed two big things at once.","fix":"The team upgraded on ORACLE first and kept the engine. DB2 became a separate project."}
:::

These limits are rules of thumb, not standards. They help you to start the right conversation early.

| Finding | Small | Changes the plan |
|---|---|---|
| Custom objects | Under 10 | Dozens that form a module |
| Stored SQL in ORACLE dialect | Under 100 hits | Several hundred, many in relationships and conditions |
| Lines of database code | A few hundred | Tens of thousands |
| Triggers on Maximo tables | A few, documented | Dozens, not documented |
| Outside systems reading tables | None or one | Several, without owners |
| Reports with no runs in 12 months | Under 20% | Over 50%: a chance to retire many |

## Watch the Silent Problems Most

:::fig stack
{"title":"Three Levels of Risk","alt":"Three levels of risk. Red, silent: empty strings and NULL, date calculations, text search, triggers with business rules, and outside systems that read tables. Amber, visible if you do not plan: locks, database code, sequences, properties, report SQL, saved queries, Java, JavaScript scripts, email templates and user APIs. Green, cleaning: unused reports, old history, inactive users, old cron tasks and unused domains.","layers":[["octagon-alert","Silent: empty strings, dates, text search, triggers, direct readers","red"],["triangle-alert","Visible: locks, sequences, properties, report SQL, Java, scripts","yellow"],["leaf","Cleaning: unused reports, old history, inactive users, old jobs","green"]]}
:::

The amber group also includes database code, saved queries, JavaScript scripts, email templates and user APIs. The green group includes unused domains.

The [guide to the ORACLE to DB2 move](/insights-mas92-maximo-oracle-to-db2) shows how to fix the silent SQL problems.

## Short Answers and Safe Habits

- **Can we run the queries on production?** They only read, but use a recent copy. Some counts scan large tables.
- **We use SQL SERVER. Does this apply?** Yes. Use `sys.sql_modules`, `sys.objects`, `sys.triggers` and the SQL Server Agent job tables. Search stored SQL for `ISNULL`, `TOP`, `GETDATE`, `DATEDIFF` and `+` between texts.
- **How long do the queries take?** Typically a day to run and a week to understand, because you need the interviews.
- **Who leads?** A solution architect, with the DBA and the Maximo administrator. The sponsor owns the order decision.
- **What if we find too much?** In week three it is a decision about scope. In month four it is a crisis.

AI tools can classify reports, summarise long code and draft SQL. Follow three rules: put no client data or private schemas in public services; let a person review every rewrite; accept it only when it returns the same results as the original on representative data.

:::checklist
{"title":"Discovery is complete when","items":[["key","The read-only account has its grants on the DBA_ views"],["lock","The pre-flight and all six results are saved, with date and database version"],["package","Add-ons, integrations and source code are listed, with owners"],["code","The Java 25 list is complete"],["clipboard-check","The Integrity Checker report is saved, with no pending changes"],["message-circle","Ten interviews are in the backlog"],["list-checks","Every row has a decision, an estimate and an owner"],["network","Both pictures are drawn"],["scale","The order decision is signed"]]}
:::

## Sources

- [IBM Support, Maximo Manage and Java 25 in version 9.2](https://www.ibm.com/support/pages/ibm-maximo-manage-transition-java-25-maximo-application-suite-92-support-announcement)
- [IBM, Introducing Maximo Application Suite 9.2 (25 June 2026)](https://www.ibm.com/new/announcements/introducing-maximo-application-suite-9-2)
- [IBM Community, support dates for Maximo 7.6.x](https://community.ibm.com/community/user/asset-facilities/discussion/important-update-for-ibm-maximo-users)
- IBM Community, practitioner checklist for the upgrade from 7.6 to version 9 (May 2026), and discussion on moving from 7.6.1.2 (November 2025), community.ibm.com
- [IBM, migration from Maximo 7 with the command line tool](https://ibm-mas.github.io/cli/examples/eam-migration/)
