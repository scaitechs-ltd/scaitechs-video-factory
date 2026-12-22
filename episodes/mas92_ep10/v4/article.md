# Pre-Migration Discovery for Maximo 7.6.1.x

*By Flavio Negri, SCAITECHS LTD*

Most Maximo migrations do not fail on hard technical problems. They fail on things nobody knew were there: a nightly database job that feeds a warehouse system, a report that runs once a year for a regulator, forty thousand lines of PL/SQL that implement a cost allocation rule, an outside system that reads Maximo tables directly. Discovery is the five-week, read-only exercise that finds those things while changing the plan still costs a meeting rather than a quarter.

This guide gives you the plan, the read-only SQL pack (with queries you can adapt), the interview set, the 9.2-specific items to look for, and the backlog format that turns findings into decisions. The examples are written for an ORACLE source; SQL SERVER equivalents are noted where they differ.

---

## 1. Why discovery comes first

A move from Maximo 7.6.1 to Maximo Application Suite 9.2 can change three things at once:

1. **The application platform.** WebSphere on named servers becomes Maximo Manage in containers on Red Hat OpenShift, run by operators. From the April 2026 feature release, Maximo Manage runs on Java 25 only, with no compatibility mode.
2. **The hosting model.** Often from on-premises servers to a cloud.
3. **The database engine.** For many estates, from ORACLE or SQL SERVER to DB2, as a separate step, because the Manage upgrade itself keeps your engine.

Each change is manageable. Together, on a system customised for ten years or more, they compound. Discovery does not shrink the work; it moves the surprises from month four to week two.

The usual objection is "we have run this system for twelve years, we know it". That is the reason to do it. Twelve years means many small decisions, often made by people who have left. Documentation describes what was intended. The database describes what actually happened.

---

## 2. The five-week plan

| Weeks | Activity | Output |
|---|---|---|
| 1–2 | Access, pre-flight, read-only SQL pack, inventory of what queries cannot show | Raw findings, counts by category |
| 2–3 | About ten interviews of 30 minutes | Owners, hidden dependencies, business-critical outputs |
| 3–5 | Classify, decide, design | Migration backlog, order-of-move decision, before/after architecture, data-flow map |

**Diagram for the illustrator (Gantt):** three horizontal bars on a five-week axis, overlapping as in the table. A diamond at the end of week five labelled "Order-of-move decision". Use the series blue for the bars and amber for the diamond.

### Week one: access and trust

- Ask for a **read-only account on a recent copy of production**, not production itself. A copy also lets you run heavier counts without anyone worrying.
- Run the **pre-flight** query before any other, so every later result is reproducible:

```sql
-- Pre-flight, ORACLE source, read-only
SELECT USER FROM dual;                                            -- who am I?
SELECT owner FROM all_tables WHERE table_name = 'MAXOBJECT';      -- schema owner
SELECT banner FROM v$version WHERE ROWNUM = 1;                    -- database version
SELECT value FROM nls_database_parameters
 WHERE parameter = 'NLS_CHARACTERSET';                            -- character set
```

- Collect the inventory that no query reveals:
  - installed add-ons and industry solutions, including any no longer available in the suite (they must be deactivated and removed before an upgrade can proceed);
  - use of Maximo Mobile, Maximo Spatial, Scheduler and other separately upgraded components;
  - a current **Integrity Checker** report (in report mode);
  - confirmation that no database configuration changes are pending (MAXOBJECTCFG and MAXSYSINDEXES show no pending changes);
  - the **customisation archive and its source code**;
  - every integration: endpoints, publish channels, enterprise services, interface tables, file drops, and the system and person on the other side.

**The source code point is new in importance.** If the compiled classes exist but the source is lost, you discover it when Java 25 forces a recompile. Find the source in week one or plan a rewrite.

---

## 3. The read-only SQL pack

Six queries, each answering one question. Adapt names to your schema; run them on the copy.

Two things matter when you connect with a separate read-only account:

- **Table names.** Run `ALTER SESSION SET CURRENT_SCHEMA = <schema owner>;` first, using the owner from the pre-flight, or the unqualified Maximo table names will not resolve. The account still needs SELECT on those tables.
- **Dictionary views.** The `USER_` views show only what the connected account itself owns, so from a read-only account they return nothing. Queries C and E therefore use the `DBA_` views filtered by owner. Ask the DBA for `SELECT_CATALOG_ROLE`, or SELECT on `DBA_SOURCE`, `DBA_SCHEDULER_JOBS` and `DBA_SEQUENCES`. The `ALL_` views also run, but list only objects the account has privileges on, so they can undercount.

Zero rows means check your grants first, not that there is no database code.

### Query A: how much of the data model is custom?

```sql
SELECT o.objectname,
       COUNT(*) AS custom_attributes
FROM   maxattribute a
JOIN   maxobject o ON o.objectname = a.objectname
WHERE  a.userdefined = 1
GROUP  BY o.objectname
ORDER  BY custom_attributes DESC;

SELECT COUNT(*) AS custom_objects FROM maxobject WHERE userdefined = 1;
```

Both tables have a USERDEFINED column, so always qualify it with the alias (`a.userdefined`), or ORACLE rejects the query as ambiguous.

**How to read it:** a hundred or so custom attributes spread over standard objects is normal. Dozens of custom objects usually means a module was built inside Maximo. Treat it as a sub-system with its own owner and test plan.

### Query B: how much stored SQL is written in ORACLE dialect?

Maximo keeps hand-written SQL as data: relationship where clauses (MAXRELATIONSHIP), saved queries (QUERY), conditions (CONDITION), escalations (ESCALATION), start centre KPIs (KPIMAIN) and automation scripts (AUTOSCRIPT). Search them for ORACLE-dialect constructs. Some (`ROWNUM`, `CONNECT BY`, `SYSDATE` arithmetic) fail on a standard DB2 Maximo database; others (`NVL`, `DECODE`, `(+)`) are accepted by current DB2 releases but can behave differently with empty strings and dates. Both kinds go in the grid.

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

Start centre KPIs (KPIMAIN) hold SQL too: check which of its columns carry clauses on your release and add them to the list. Automation scripts are counted here only for SQL text they contain; a script hit is a pointer to read the script, not a defect. Store the result as a grid (source × construct).

**Diagram for the illustrator (heat map):** rows are the six storage places, columns are the eight constructs, cells shaded by count. A legend from pale amber (few) to deep red (many).

**How to read it:** this grid is the most reliable early estimate of conversion effort. Classify every hit as *works unchanged*, *needs a rewrite* or *retire*. Do the portable rewrites on ORACLE, before the move, so they are proven in production before the platform changes: `NVL` to `COALESCE`, `DECODE` to a searched `CASE`, `(+)` to `LEFT OUTER JOIN`, `CONNECT BY` on locations or assets to a join on LOCANCESTOR or ASSETANCESTOR. DB2-only forms, such as `SYSDATE` arithmetic to `CURRENT TIMESTAMP` with labelled durations, do not run on ORACLE: prepare them beforehand and prove them on the DB2 rehearsal database. Where a Maximo bind variable such as `:&DATE&` fits, use it instead.

### Query C: what database code lives in the Maximo schema?

```sql
SELECT type, COUNT(DISTINCT name) AS objects, COUNT(*) AS lines
FROM   dba_source
WHERE  owner = '<schema owner>'   -- from the pre-flight, in capitals
GROUP  BY type
ORDER  BY lines DESC;

SELECT job_name, enabled, repeat_interval, last_start_date
FROM   dba_scheduler_jobs
WHERE  owner = '<schema owner>';
-- then run it without the filter: jobs owned by other accounts can touch Maximo tables too
-- on older estates also check DBA_JOBS (filter on schema_user)
```

Standard Maximo keeps its business logic in the application, so most packages, procedures, functions and triggers you find here are custom. **Most, not all:** ORACLE Text index objects and DBA utilities can appear in the same schema. Review the names before counting lines as conversion work.

**Triggers deserve a line each.** A trigger runs on every insert or update and can be the only place a business rule exists. If it is not rebuilt on the target, the rule stops and nothing reports it. For every trigger, record the table, the event and the rule in plain words.

On SQL SERVER, use `sys.sql_modules` joined to `sys.objects` for code, and `msdb.dbo.sysjobs` for SQL Agent jobs.

### Query D: how fast does the data grow?

```sql
SELECT EXTRACT(YEAR FROM reportdate) AS yr, COUNT(*) AS workorders
FROM   workorder
GROUP  BY EXTRACT(YEAR FROM reportdate)
ORDER  BY yr;
```

Repeat for the large transaction tables: WOSTATUS, LABTRANS, MATUSETRANS, MATRECTRANS, INVTRANS, the audit tables and any custom history tables.

**How to read it:** the curve shows what you can archive before the move and what storage the target needs for five years. Every year left behind is a year you do not convert, load, reconcile or store. Agree the retention rule with the business and auditors before the move.

### Query E: is any sequence behind its own data?

MAXSEQUENCE records, for each sequence, the table and column it feeds. Compare the next value with the highest value in that column:

```sql
SELECT ms.sequencename, ms.tbname, ms.name AS columnname, s.last_number
FROM   maxsequence ms
JOIN   dba_sequences s ON s.sequence_name = ms.sequencename
                       AND s.sequence_owner = '<schema owner>';
-- for each row, run: SELECT MAX(<columnname>) FROM <tbname>;
-- flag rows where MAX(column) >= last_number
```

A sequence behind its data means someone once loaded rows around Maximo. It is a duplicate-key error waiting to happen. Fix it now, or the defect moves with you.

### Query F: which reports actually run?

```sql
SELECT r.reportname, r.appname, COUNT(u.reportname) AS runs_12m,
       MAX(u.enddate) AS last_run
FROM   report r
LEFT   JOIN reportusagelog u
       ON u.reportname = r.reportname
      AND u.enddate >= ADD_MONTHS(SYSDATE, -12)
GROUP  BY r.reportname, r.appname
ORDER  BY runs_12m;
```

Zero-run reports are retirement candidates, but only after the reporting lead confirms, because some audit and regulatory reports run once a year. If usage logging was never enabled, enable it now; two months of real data beats a guess.

---

## 4. Java 25 and the other 9.2 items to catch early

IBM's support announcement is explicit: from the April 2026 feature release, Maximo Manage 9.2 is based exclusively on Java 25, with no compatibility mode. IBM's listed actions are to recompile Java customisations with Java 25, upgrade conflicting JARs (ant.jar is named), move industry solutions and add-ons to their Java 25 versions, and test customisations, reports, automation scripts and web services.

Discovery should therefore produce:

| Item | How to find it |
|---|---|
| Custom Java classes | Class names in MAXOBJECT (CLASSNAME), MAXATTRIBUTE (CLASSNAME), crontasks (CRONTASKDEF.CLASSNAME), integration processing classes and handlers, where the package is not IBM's |
| Third-party libraries | The customisation archive contents |
| Add-ons and industry solutions | Installed product list; confirm each has a Java 25 build |
| Automation scripts by language | `SELECT scriptlanguage, COUNT(*) FROM autoscript GROUP BY scriptlanguage` |
| Customised email templates | Communication templates changed from the shipped ones; reapply by hand after the upgrade |
| User provisioning code | Scripts or integrations that create users or assign roles through APIs; several of these APIs are removed in 9.2 |
| Self Service Center use | Deprecated in favour of Self Serve |

Old code often still compiles. What breaks is usually around it: a third-party library, a removed API, an add-on without a Java 25 build.

---

## 5. Ten conversations

Queries show what exists. People explain why, and who would notice if it stopped.

| Role | Questions that work |
|---|---|
| Maximo administrator | What was ever changed directly in the database? Which cron tasks would you notice if they stopped? |
| DBA | Which outside systems log in? Which jobs run at night, and who owns them? |
| Integration owner | Who reads Maximo tables directly instead of using the integration framework? |
| Reporting lead | Which reports go outside the organisation? Which run once a year? |
| Finance | Which monthly figures come out of Maximo, and who checks them? |
| Planning and scheduling | Which screens and queries do you use every morning? |
| Mobile lead | Which devices, which apps, which offline behaviour do people rely on? |
| Security | How do users sign in today, and which accounts are shared? |
| Service desk | What do users call about most? |
| Business owner | What must be true on the first Monday after go-live? |

End every interview with the same question: *what do you know about Maximo that you think nobody else knows?* Write answers straight into the backlog.

---

## 6. Three discovery stories (synthetic)

**410 reports, one regulator.** A rail maintenance company has 410 custom reports; 260 have not run in a year. One interview reveals that a yearly safety compliance report, with no owner, uses CONNECT BY over the location hierarchy. 259 reports are retired; that one is rewritten with LOCANCESTOR and given an owner. Report conversion work falls by more than half.

**The 2 a.m. job.** Query C finds a database job that runs nightly at 02:00. The DBA interview traces it: it writes stock levels to a file that a warehouse system collects. The warehouse team believed Maximo sent it. It becomes a publish channel with an owner, before the move.

**41,000 lines.** Eighteen packages hold a cost allocation engine. Conversion estimates range from eight to fourteen weeks. The team upgrades on ORACLE first, keeps the engine unchanged, and plans DB2 as a separate project.

---

## 7. What discovery produces

### The migration backlog

| Field | Example |
|---|---|
| Item | Report `wo_cost_by_site.rptdesign` |
| Type | Report / custom object / database code / integration / script |
| Origin | Standard, industry solution, add-on, custom |
| Finding | Uses NVL and ROWNUM before ORDER BY |
| Decision | Retire / migrate as is / migrate and retest / rework |
| Estimate | 0.5 day |
| Owner | Reporting lead |

Retire is the most valuable decision: everything retired is one less thing to convert, test and support.

**Diagram for the illustrator (funnel):** findings enter a funnel at the top (reports, objects, code, integrations as coloured streams) and split into four bins at the bottom, sized by count. Retire in green, migrate as is in blue, migrate and retest in amber, rework in red.

### Two pictures

- **Architecture before and after.** Servers, databases, integrations, identity.
- **Data flows.** Mark every flow that touches the database directly instead of using the integration framework. Those break when the database changes.

### One decision: the order of the move

| Evidence | Points to |
|---|---|
| Little database code; stored SQL mostly portable | DB2 first on the same release, then upgrade |
| ORACLE licence renewal due soon | DB2 first |
| Large PL/SQL estate; many systems reading tables directly | Upgrade on ORACLE first; DB2 later as its own project |
| Hundreds of unowned reports | Retire and rationalise before either step |

Write the decision as a one-page record: the order, the evidence, the date and who agreed it.

### Using AI tools safely

AI tools can classify reports, summarise long packages and draft SQL rewrites. Three rules: no client data or proprietary schemas in public services; a person reviews every rewrite; nothing is accepted until it returns the same results as the original on representative data in a controlled environment.

---

## 8. Checklist

- [ ] Read-only account on a recent production copy, with grants on the `DBA_` views
- [ ] Pre-flight results recorded
- [ ] Queries A–F run and saved with date and database version
- [ ] Inventory of add-ons, industry solutions, Mobile, Spatial, Scheduler
- [ ] Integrity Checker report; no pending database configuration changes
- [ ] Customisation archive and source located
- [ ] Java 25 list: classes, libraries, add-on builds, scripts by language
- [ ] Integrations listed with owners
- [ ] Ten interviews held, answers in the backlog
- [ ] Backlog complete: decision, estimate, owner for every line
- [ ] Before/after architecture and data-flow map
- [ ] Order-of-move decision record signed

---

## 9. Reading the results: thresholds that change the plan (synthetic guidance)

| Finding | Small | Plan-changing |
|---|---|---|
| Custom objects | Under 10 | Dozens, forming a module |
| ORACLE-dialect stored SQL hits | Under 100 | Several hundred, many in relationships and conditions |
| Lines of database code | A few hundred | Tens of thousands |
| Triggers on Maximo tables | A handful, documented | Dozens, undocumented |
| Outside systems reading tables directly | None or one | Several, without owners |
| Reports with zero runs in 12 months | Under 20% | Over 50% (retirement opportunity) |

These are rules of thumb, not standards. Their purpose is to start the right conversation early.

---

## 10. Common questions

**Can we run the pack on production?** The queries are read-only, but run them on a recent copy. Some counts scan large tables, and a copy removes any argument about load.

**We use SQL SERVER, not ORACLE. Does this apply?** Yes. Replace the ORACLE dictionary views with `sys.sql_modules`, `sys.objects`, `sys.triggers` and SQL Agent's job tables, and search stored SQL for `ISNULL`, `TOP`, `GETDATE`, `+` concatenation and `DATEDIFF`.

**How long does the pack take?** Typically a day to run and a week to interpret, because interpretation needs the interviews.

**Who should own discovery?** A solution architect, with the DBA and the Maximo administrator as co-authors. The sponsor owns the order-of-move decision.

**What if discovery finds too much?** That is the point. A large finding in week three is a scope decision; the same finding in month four is a crisis.

---

## 11. The watch-list: twenty items, three severities

| Severity | Items | Found by |
|---|---|---|
| Red (silent) | Empty strings vs NULL; date arithmetic; search type TEXT; triggers holding business rules; outside readers of tables | Query B, Query C, interviews |
| Amber (visible if unplanned) | Locking behaviour; database code; sequences; system properties; report SQL; saved queries; Java customisations; JavaScript scripts; email templates; user provisioning APIs | Queries A–F, Java 25 list |
| Green (housekeeping) | Unused reports; archived history; inactive users; stale cron tasks; unused domains | Query F, interviews |

Every item links to the guide that fixes it: the SQL items to the ORACLE to DB2 guide, the report items to the reports guide, and the Java, identity and API items to the guide on what 9.2 really changes.

---

## Template to copy: the migration backlog

Build the backlog as a spreadsheet from day one, one row per item, so it can be filtered by owner and decision. Suggested file name: `discovery-backlog.xlsx`.

| Column | Example (synthetic) |
|---|---|
| ID | DB-014 |
| Item | Nightly database job writing stock levels to a file |
| Found by | Query C (database code) and the DBA interview |
| Category | Integration / database code / report / custom object / stored SQL / Java |
| Decision | Keep as is / rewrite / replace with a supported interface / retire |
| Effort (days) | 6 |
| Risk if missed | High: warehouse stops receiving stock levels on night one |
| Owner | Integration owner (role, not name) |
| Evidence | Query output file name and interview date |
| Status | Open / agreed / done / verified on target |

Sort by risk, then by effort. Retired rows stay in the sheet with their evidence: they are the proof that something was removed on purpose.

---

## Sources

- IBM Support, "IBM Maximo Manage transition to Java 25: Maximo Application Suite 9.2 support announcement": https://www.ibm.com/support/pages/ibm-maximo-manage-transition-java-25-maximo-application-suite-92-support-announcement
- IBM, "Introducing Maximo Application Suite 9.2" (25 June 2026): https://www.ibm.com/new/announcements/introducing-maximo-application-suite-9-2
- IBM Community, "Important update for IBM Maximo users" (7.6.x support dates): https://community.ibm.com/community/user/asset-facilities/discussion/important-update-for-ibm-maximo-users
- IBM Community, practitioner checklist "IBM Maximo 7.6 to MAS 9 upgrade checklist" (May 2026) and the community thread on 7.6.1.2 to MAS 9 watch-outs (Nov 2025), community.ibm.com
- IBM Maximo Application Suite CLI, "Migration from EAM 7 to MAS 9": https://ibm-mas.github.io/cli/examples/eam-migration/

---

*Disclaimer: this article gives general information only, not professional advice. All organisations, people and figures in the examples are synthetic. Queries are illustrative and read-only; adapt and test them on a copy of your own system. Validate every point against the vendor's documentation for your release. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice, or for decisions based on this content. IBM, Maximo and Db2 are trademarks of IBM. ORACLE is a trademark of Oracle Corporation.*
