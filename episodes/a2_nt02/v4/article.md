# Two Moves Again: Maximo 7.6.1.x From SQL SERVER to ORACLE, Then Maximo Application Suite 9.2

*By Flavio Negri, Director and Chief Architect, SCAITECHS LTD*

On SQL SERVER an empty string is a value. On ORACLE an empty string is NULL. Copy a Maximo database from one to the other and a saved query that compares a column with `''` returns zero rows. There's no error message, just an empty list on a planner's screen.

This guide covers the route from Maximo 7.6.1.x on SQL SERVER to Maximo Application Suite 9.2 on ORACLE, in two moves:

1. **Step one:** the same Maximo release moves from SQL SERVER to ORACLE. Nothing else changes.
2. **Step two:** after a month end on ORACLE, Maximo is upgraded to Maximo Manage 9.2, still on ORACLE.

The data copy is rarely what goes wrong. SQL SERVER habits stored inside Maximo as data are: empty strings, case-insensitive comparisons, T-SQL functions, date arithmetic and trailing spaces. Then there is the plumbing nobody remembers: database properties, sequences, character semantics and attachments.

## 1. Should you move at all?

Maximo Manage in Maximo Application Suite 9.2 supports SQL SERVER, ORACLE and DB2. Moving to ORACLE is a business decision, not a vendor requirement.

| Reason | Holds up? | Test |
|---|---|---|
| Corporate database standard is ORACLE | Yes | Written standard, with the exception process if any |
| ORACLE team, licences and tooling already in place | Yes | Licence position confirmed by procurement |
| SQL SERVER skills leaving the organisation | Yes | Named people, dates |
| "ORACLE is faster" | Not without proof | Benchmark your own workload on both |
| "The upgrade is a good moment" | Only as timing | It is, but as a separate step |

Count the cost of moving honestly:

- two database licences during the overlap;
- retraining for whoever supports Maximo out of hours;
- new backup, monitoring and patching tooling;
- every report developer and integration developer who writes T-SQL from memory.

If the sums still favour ORACLE, move. If they don't, staying on SQL SERVER through the upgrade is a legitimate decision.

### Why two steps

The upgrade to Maximo Manage runs against your existing database family, so the engine change is a separate migration. Doing it first, on the same release, means every Monday-morning defect has one cause. A combined move (new engine and new release in one weekend) turns every defect into an argument about which change caused it.

**Diagram for the illustrator (hero):** twin SQL consoles side by side. Left: SQL SERVER (slate). Right: ORACLE (red). The same statement is typed into both and the row counts differ (1,204 vs 0). The motif returns in every section below with a different statement.

## 2. Habit one: empty strings

| Statement | SQL SERVER | ORACLE |
|---|---|---|
| `INSERT ... VALUES ('')` | Stores an empty string | Stores NULL |
| `WHERE col = ''` | Finds the rows | Finds nothing (comparison with NULL) |
| `''` into a NOT NULL column | Accepted | Rejected: the load fails |
| `'Pump ' + NULL` (default settings) | NULL | — |
| `'Pump ' \|\| NULL` | — | `'Pump '` |

Two failure modes follow:

- **Loud:** a required column that holds empty strings can't be loaded on ORACLE. The load stops in the middle of the night.
- **Quiet:** filters that compare with `''` return nothing. Concatenations that used to collapse to NULL now return part of a value. A report that showed a blank description for years starts to show half a description. It looks plausible, so nobody raises a defect.

### Profile before the load

Generate the counts for each character column on the SQL SERVER source:

```sql
-- SQL SERVER, read-only. Generates a UNION ALL script; run its output.
SELECT 'SELECT ''' + TABLE_NAME + ''' AS t, ''' + COLUMN_NAME + ''' AS c, COUNT(*) AS n, SUM(CASE WHEN DATALENGTH('
       + COLUMN_NAME + ') = 0 THEN 1 ELSE 0 END) AS zero_length FROM '
       + TABLE_SCHEMA + '.' + TABLE_NAME + ' WHERE ' + COLUMN_NAME + ' = '''' UNION ALL'
  FROM INFORMATION_SCHEMA.COLUMNS
 WHERE TABLE_SCHEMA = 'dbo'
   AND DATA_TYPE IN ('varchar','nvarchar','char','nchar');
```

Remove the final `UNION ALL`, run the output, and keep the rows where `n > 0`. On SQL SERVER, `= ''` also matches values made only of spaces, because trailing spaces are ignored in that comparison. That's the behaviour you want to catch, so `n` counts both kinds and `zero_length` counts only the truly empty ones.

Decide column by column:

| Situation | Action |
|---|---|
| Optional column, blank means "unknown" | Let it become NULL; check queries that used `= ''` |
| Required column | Put in a real default agreed with the business, before the load |
| An interface keeps writing blanks | Fix the interface first, then clean the data |

After the load, count NULLs in the flagged columns. The total should equal the zero-length strings left on SQL SERVER at the final export (`zero_length`) plus the NULLs already there. Values made only of spaces do not become NULL on ORACLE: trim them before the load, or count them separately. Any other number means something converted that you didn't plan.

## 3. Habit two: case

Most SQL SERVER Maximo databases use a case-insensitive collation, so `WHERE status = 'appr'` finds approved work orders stored as `APPR`. ORACLE compares text case-sensitively by default, so the same clause returns nothing.

Maximo's own generated searches cope. Hand-written where clauses, report data sets and integration queries often relied on the collation without anyone knowing.

| SQL SERVER (case-insensitive) | ORACLE fix |
|---|---|
| `WHERE status = 'appr'` | `WHERE status = 'APPR'`: correct the literal |
| `WHERE description LIKE '%pump%'` | `WHERE UPPER(description) LIKE '%PUMP%'` for free-text search |
| `ORDER BY description` | `ORDER BY UPPER(description)` where users expect the old order |

Correct literals wherever you can. Wrapping columns in `UPPER` stops normal index use unless there's a function-based index, so keep it for free-text searches and avoid it on large tables in hot paths.

## 4. Habits three to five: dialect

| Purpose | SQL SERVER | ORACLE |
|---|---|---|
| NULL replacement | `ISNULL(a,b)` | `NVL(a,b)` or `COALESCE(a,b)` |
| Concatenation | `a + b` | `a \|\| b` |
| Current date and time | `GETDATE()` | `SYSDATE` or `CURRENT_TIMESTAMP` |
| Add days | `DATEADD(day, 30, d)` | `d + 30` |
| First n rows | `SELECT TOP 10 ...` | `... FETCH FIRST 10 ROWS ONLY` |
| Substring | `SUBSTRING(s,1,3)` | `SUBSTR(s,1,3)` |
| Length | `LEN(s)`: ignores trailing spaces | `LENGTH(s)`: counts them |
| Position | `CHARINDEX('x', s)` | `INSTR(s, 'x')` |
| Date to text | `CONVERT(varchar(10), d, 103)` | `TO_CHAR(d, 'DD/MM/YYYY')` |
| Quoted identifier | `[status]` | `"STATUS"` |
| Dirty-read hint | `WITH (NOLOCK)` | Remove it |

### Worked translation: "open work older than 30 days"

```sql
-- SQL SERVER (original saved query)
status NOT IN ('COMP','CLOSE','CAN') AND DATEDIFF(day, reportdate, GETDATE()) > 30

-- ORACLE, literal translation: works, but can't use an index on REPORTDATE
status NOT IN ('COMP','CLOSE','CAN') AND TRUNC(SYSDATE) - TRUNC(reportdate) > 30

-- ORACLE, recommended: column left bare, arithmetic on the constant side
status NOT IN ('COMP','CLOSE','CAN') AND reportdate < SYSDATE - 30
```

`DATEDIFF(day, ...)` counts midnights crossed. `SYSDATE - 30` measures exactly 30 × 24 hours. For a report labelled "older than 30 days" the difference rarely matters. For a service level measured in calendar days it can. Agree the business definition, then test with records reported just before and just after midnight.

A note on status values: Maximo stores internal status values through synonym domains. Where a site uses synonyms, filter on the internal value (through the synonym domain) rather than a site-specific synonym, so the query survives configuration changes.

### Where the SQL hides

None of this lives in code you can search with a text editor. It lives in Maximo tables, moves with the data copy and fails only when used:

| Where | Table (7.6.1) | Column |
|---|---|---|
| Saved queries | QUERY | CLAUSE |
| Relationships | MAXRELATIONSHIP | WHERECLAUSE |
| Conditional expressions | CONDITION | EXPRESSION |
| Escalations | ESCALATION | CONDITION |
| Workflow conditions | WFCONDITION | CONDITION |
| Data restrictions | SECURITYRESTRICT | RESTRICTION (where applicable) |
| KPIs | KPIMAIN | CLAUSE |
| Automation scripts | AUTOSCRIPT | SOURCE |
| BIRT report data sets | Report design files | Data set SQL |

Column names can vary by release and add-on: confirm them on your system with `sp_help` before running the inventory. A starter query:

```sql
-- SQL SERVER, read-only
SELECT 'QUERY' AS src, app AS owner_obj, clausename AS name FROM query
 WHERE clause LIKE '%ISNULL(%' OR clause LIKE '%GETDATE(%' OR clause LIKE '%DATEADD(%'
    OR clause LIKE '%DATEDIFF(%' OR clause LIKE '%TOP %' OR clause LIKE '%[[]%'
UNION ALL
SELECT 'MAXRELATIONSHIP', parent, name FROM maxrelationship
 WHERE whereclause LIKE '%ISNULL(%' OR whereclause LIKE '%GETDATE(%'
UNION ALL
SELECT 'CONDITION', conditionnum, description FROM condition
 WHERE expression LIKE '%ISNULL(%' OR expression LIKE '%GETDATE(%';
```

(`'%[[]%'` finds a literal opening square bracket in T-SQL `LIKE`.) String concatenation with `+` is harder to find by pattern. Review every flagged item by eye, and run every public saved query on the ORACLE rehearsal database with its result count beside the SQL SERVER count.

## 5. Moving the data

Three settings must be right before the first row moves:

1. **Character set:** create the ORACLE database with a Unicode character set (AL32UTF8).
2. **Length semantics: characters, not bytes.** A 40-character Maximo column must hold 40 characters even when some are accented letters taking two bytes. With byte semantics, a supplier name with accents or a Welsh place name can fail the load. Confirm the setting IBM documents for Maximo on ORACLE for your release.
3. **One type map:** document how each SQL SERVER type maps to an ORACLE type (character, numeric precision, dates, large text, binary) and use the same map in every rehearsal.

**Attachments** usually live on a file share, not in the database. The document-link records move with the data; the files, and the paths Maximo uses to reach them, must move too.

**Tooling:** an ETL product, ORACLE's own migration tools, or bulk export and SQL*Loader scripts all work. The order matters more than the tool: freeze, export, load in dependency order, enable constraints and indexes, collect statistics, reset sequences, reconcile.

**Diagram:** a five-lane process with a token moving from SQL SERVER to ORACLE; lanes light as named.

## 6. The plumbing

### Database properties: don't copy them

Maximo keeps database-specific settings in its system properties (the `mxe.db` family): driver, URL, schema owner, and the functions Maximo uses when it builds SQL, such as the NULL-replacement function (ISNULL on SQL SERVER, NVL on ORACLE). Copy MAXPROPVALUE from SQL SERVER and the ORACLE Maximo builds T-SQL, with errors in apparently random places.

Capture these properties from a clean ORACLE install of the same release before the load, exclude them from the copy, and check them again afterwards:

```sql
-- ORACLE, read-only
SELECT p.propname, v.propvalue
  FROM maxprop p
  JOIN maxpropvalue v ON v.propname = p.propname
 WHERE p.propname LIKE 'mxe.db.%'
 ORDER BY p.propname;
```

### Sequences: rebuild from the data

MAXSEQUENCE lists each sequence and the table and column it feeds. After the final load, every ORACLE sequence must restart above the maximum value already in its column.

```sql
-- ORACLE 18c and later: example for WORKORDERID with a margin of 1,000
DECLARE v_max NUMBER;
BEGIN
  SELECT NVL(MAX(workorderid), 0) INTO v_max FROM workorder;
  EXECUTE IMMEDIATE 'ALTER SEQUENCE workorderseq RESTART START WITH ' || TO_CHAR(v_max + 1000);
END;
/
```

Generate one block per MAXSEQUENCE row, run it as the very last data step, and keep the output as evidence. On older ORACLE releases without `RESTART`, drop and recreate the sequence with the same name and grants.

### Identical software

Same Maximo release, fix pack, interim fixes, industry solutions, add-ons and customisations on both sides. Otherwise the load fails on columns nobody touched, and you spend a rehearsal finding out why.

## 7. Rehearse and reconcile

| Rehearsal | Purpose | Exit criterion |
|---|---|---|
| 1 | Find the problems | Defect list, empty-string profile acted on |
| 2 | Prove the fixes | Reconciliation clean; Start Centers checked by real users |
| 3 | Prove the timing | End-to-end within the window, with the cutover team |

### Reconciliation layers

| Layer | Check |
|---|---|
| Row counts | Every table |
| Business totals | Open work by site and status; stock value by storeroom; assets by status; open PO value |
| Empty-string conversion | NULL counts in flagged columns equal the plan |
| Saved queries | Result count for every public query, both engines |
| Start Centers and KPIs | Opened as a user from each security group, not as an administrator |
| Reports | Totals of the top 20 with the same parameters |

### Cutover weekend (synthetic)

| Time | Activity |
|---|---|
| Fri 19:00 | Freeze: users out, cron tasks stopped, integrations queued |
| Fri 21:00 | Export |
| Sat 07:00 | Load complete |
| Sat 11:00 | Sequences, statistics, Integrity Checker |
| Sat 15:00 | Reconciliation |
| Sat 19:00 | Go or no-go, signed by the business owner |

Rollback is simple while SQL SERVER is untouched. Keep it untouched until the totals are signed.

## 8. Step two on ORACLE

After a month end on ORACLE, step two is a standard upgrade:

- Maximo moves to containers on Red Hat OpenShift, and Manage connects to your ORACLE database.
- From the April 2026 feature release, Maximo Manage runs on Java 25 only. Rebuild custom Java and retest scripts, reports and integrations.
- Users and security move under suite administration.
- Run the Integrity Checker until it is clean; rebuild the customisation archive; rehearse on a fresh copy of ORACLE production; store the encryption keys on the day of activation.

Ask your DBA early which session-level settings were added to tune Maximo on ORACLE. Practitioner reports for 9.2 say some session-start settings used in 7.6 no longer apply. Find yours in discovery, not in performance testing.

## 9. Worked example (synthetic)

An invented logistics business runs Maximo 7.6.1.3 on SQL SERVER: about 300 users, 9 integrations, 60 BIRT reports.

| Phase | Weeks |
|---|---|
| Discovery and inventory | 6 |
| Step one build | 8 |
| Three rehearsals | 6 |
| Live on ORACLE through a month end | 6 |
| Step two | 12 |
| Hypercare | 4 |
| **Total** | **42** |

What the first rehearsal found: 41 columns holding empty strings (two interfaces were writing blanks every night), 63 case-dependent clauses and 118 dialect fixes. The team fixed the two interfaces first, cleaned the data on SQL SERVER, and the cutover load ran with no constraint errors.

The one real defect came from a KPI on a Start Center that joined two strings with `+`. It showed a number on SQL SERVER and an error on ORACLE. It was found in rehearsal two because the test script required every Start Center to be opened by a real user from each security group.

## 10. Pitfalls

- Copying `mxe.db` properties from SQL SERVER.
- Loading before profiling empty strings.
- Fixing case with `UPPER` everywhere and making Monday slow instead of wrong.
- Translating `DATEDIFF` literally without agreeing the business definition.
- Forgetting `LEN` vs `LENGTH` in validations.
- Byte length semantics on a Unicode database.
- Moving document-link records without the files.
- Testing Start Centers only as an administrator.
- Starting step two before a month end on ORACLE.

## 11. Checklist

- [ ] Business case uses reasons that hold up; costs of the overlap counted
- [ ] Empty-string profile run; decision per column; interfaces fixed
- [ ] Inventory of SQL stored as data, with an owner per item
- [ ] ORACLE created with Unicode and character length semantics
- [ ] Type map documented and reused
- [ ] `mxe.db` properties captured from a clean ORACLE install and excluded from the copy
- [ ] Sequence reset script generated from MAXSEQUENCE and tested
- [ ] Attachments and paths moved and tested
- [ ] Three rehearsals; reconciliation on six layers
- [ ] Production stable on ORACLE through a month end
- [ ] Step two: Integrity Checker clean, archive rebuilt for Java 25, keys stored

## Take-away template: the SQL SERVER to ORACLE inventory workbook

Suggested structure (we plan to publish a blank copy on our website):

- **Empty strings tab:** output of the profile script: table, column, empty-string count, zero-length count, NULL count, required flag, decision (convert to NULL, default, fix interface), owner.
- **Stored SQL tab:** one row per hit (table, record key, pattern found such as `ISNULL` or `+`), translated clause, result count on SQL SERVER, result count on ORACLE, status.
- **Type map tab:** every SQL SERVER type with its ORACLE type, frozen after rehearsal one.
- **Connections tab:** every login seen in a month of database login records, with system, owner, driver and test date.
- **Reconciliation tab:** the six layers from section 7, with a check that NULLs after the load equal zero-length strings plus NULLs before.

## Disclaimer

General information only, not professional, licensing or security advice. Examples, organisations and numbers are synthetic. SQL is illustrative: test it on a copy and confirm table and column names for your release. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice in this article, or for decisions based on it.

## Sources (public pages, checked 22 December 2026)

1. IBM Support, "IBM Maximo Manage transition to Java 25 from Maximo Application Suite 9.2" (modified 29 April 2026): https://www.ibm.com/support/pages/node/7270573
2. IBM Support, Maximo Asset Management 7.6.1.x end of base support and dual-support note: https://www.ibm.com/support/pages/node/7116771
3. IBM, "Introducing Maximo Application Suite 9.2" (25 June 2026): https://www.ibm.com/new/announcements/introducing-maximo-application-suite-9-2
4. ORACLE Database SQL Language Reference, "Nulls" (empty strings treated as NULL): https://docs.oracle.com/en/database/oracle/oracle-database/19/sqlrf/Nulls.html
5. Microsoft Learn, "SET CONCAT_NULL_YIELDS_NULL (Transact-SQL)": https://learn.microsoft.com/en-us/sql/t-sql/statements/set-concat-null-yields-null-transact-sql
6. Microsoft Learn, "Collation and Unicode support": https://learn.microsoft.com/en-us/sql/relational-databases/collations/collation-and-unicode-support
