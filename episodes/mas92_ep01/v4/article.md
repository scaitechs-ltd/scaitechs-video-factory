# Moving IBM Maximo 7.6.1.x from ORACLE to DB2

*By Flavio Negri, SCAITECHS LTD*

When a Maximo database moves from ORACLE to DB2, the data copy almost never fails. What fails is everything around it: a workload report that quietly loses a hundred and forty engineers, an escalation that fires on every open work order, a description search that errors at eight on the first morning, a duplicate key at two minutes past six. None of those raise an error during the load. This guide shows where they come from and how to remove them before go-live.

It assumes you have run discovery (the read-only SQL pack and interviews from the previous guide in this series) and that the evidence supports moving to DB2 first, on the same Maximo 7.6.1 release, before upgrading to Maximo Application Suite 9.2.

---

## 1. Why the order matters

IBM's upgrade from Maximo 7.6.1 to Maximo Manage keeps your database engine: an ORACLE-based Maximo becomes an ORACLE-based Manage. A move to DB2 is therefore a separate project. You can do it before the upgrade or after it. When discovery shows little database code and mostly portable stored SQL, doing it first, on the same release, has a decisive advantage: one change at a time, so every defect has one obvious cause.

```
Maximo 7.6.1 on ORACLE ──► Maximo 7.6.1 on DB2 ──► (stabilise) ──► Maximo Application Suite 9.2 on DB2
```

**Diagram for the illustrator:** three isometric blocks in a row. In the first transition only the lower (database) block changes colour from ORACLE red to DB2 blue; a small flag labelled "stabilise" sits between the second and third blocks; in the last transition only the upper (application) block changes.

---

## 2. Preconditions: identical software, agreed conventions

The precondition everyone underestimates is **identical software on both sides**:

| Item | Source (ORACLE) | Target (DB2) |
|---|---|---|
| Base release | 7.6.1.x | Same |
| Fix pack and interim fixes | As installed | Same list |
| Industry solutions and add-ons | As installed | Same versions |
| Customisation archive | Build N | Same build N |

A target installed from a slightly newer fix pack can carry a different attribute definition, and the load then fails on a column nobody touched. Prove it rather than assume it: compare the installed product list, then compare the metadata row by row.

```sql
-- Run on both databases; diff the two outputs
SELECT objectname, attributename, maxtype, length, scale, required, persistent
FROM   maxattribute
ORDER  BY objectname, attributename;

SELECT objectname, entityname, persistent, userdefined FROM maxobject ORDER BY objectname;
SELECT parent, name, child, whereclause FROM maxrelationship ORDER BY parent, name;
```

Agree three conventions before the first rehearsal, in writing:
- **Collation and case sensitivity.** DB2 compares strings case-sensitively by default. Know what your ORACLE source does, especially for user-entered status and code values.
- **Time zone.** If ORACLE ran on UK local time and DB2 runs on UTC, records created after go-live sit an hour apart in summer. Decide, then test a record created at 00:30 on the night the clocks change.
- **Character set.** Confirm the DB2 code set handles every character your data contains, including names and free-text descriptions.

---

## 3. The runbook

| # | Step | Note |
|---|---|---|
| 1 | Freeze configuration | No Application Designer, domain or Database Configuration changes during the move |
| 2 | Build the DB2 database to IBM's Maximo guidance | Page sizes, buffer pools, table spaces |
| 3 | Let Maximo create the empty schema | Never translate ORACLE DDL by hand |
| 4 | Apply the identical customisation archive | Same build as the source |
| 5 | Compare metadata | Section 2 queries; zero unexplained differences |
| 6 | Archive history you no longer need | Agree retention with the business and auditors |
| 7 | Load the data | With an ETL tool your team trusts, into the schema Maximo created |
| 8 | Restore DB2-specific system properties | Section 8 |
| 9 | Apply the stored-SQL rewrites | Portable ones already proven on ORACLE; DB2-only ones proven in rehearsal |
| 10 | RUNSTATS on every table and index; rebind packages | Before any performance test |
| 11 | Reset sequences | The very last data step, after the final delta |
| 12 | Integrity Checker until clean; reconcile with the business | Totals the business already trusts |

**Rehearse three times.** The first rehearsal finds the problems. The second proves the fixes. The third proves the timing end to end with the people who will run the cutover. Set go/no-go points with a named decision maker, and keep the ORACLE source untouched until sign-off, so going back is a connection change rather than a restore.

---

## 4. Can DB2 just pretend to be ORACLE?

DB2 has a registry variable, `DB2_COMPATIBILITY_VECTOR`, with an ORACLE profile:

```sh
db2set DB2_COMPATIBILITY_VECTOR=ORA
db2stop
db2start
```

It enables features such as `ROWNUM`, `DUAL` and `CONNECT BY`. (On current DB2 releases the `(+)` outer join operator, and functions such as `NVL`, `DECODE`, `INSTR` and `TO_CHAR`, are accepted even without it, which is a trap of its own: they run, but empty strings and date formats keep DB2 behaviour.) The catch is that the parts that matter most for data behaviour (ORACLE `NUMBER`, `VARCHAR2` semantics including empty string as NULL, and `DATE` as a timestamp) only take effect for databases **created** after the setting is made. A Maximo database on DB2 is normally created without them, and retrofitting instance-wide ORACLE behaviour onto a standard Maximo database would change how every table treats dates and empty strings, which nobody can test fully.

The reliable answer is SQL you rewrite and test yourself, in two groups:

- **Portable rewrites**, where one form runs on both databases: `COALESCE`, searched `CASE`, `LEFT OUTER JOIN`, the ancestor tables, and `FETCH FIRST` on ORACLE 12c or later. Make them on ORACLE, before the move, and prove them in production there.
- **DB2-only rewrites**, such as the date forms in Trap 2, `LOCATE` and `VARCHAR_FORMAT`. These do not run on ORACLE. Prepare them beforehand, prove them on the DB2 rehearsal database and apply them at cutover.

---

## 5. The five SQL traps that never raise an error

### Trap 1: empty strings and NULL

On ORACLE, `''` is NULL, and `||` ignores NULLs. On DB2, `''` is a real value, and anything concatenated with NULL is NULL.

| Statement | ORACLE | DB2 |
|---|---|---|
| `'JOHN' \|\| NULL \|\| ' SMITH'` | `JOHN SMITH` | NULL |
| `WHERE middlename = ''` | Never true | True for empty values |
| `WHERE middlename IS NULL` | True for empty and NULL | True for NULL only |

**Fix:** wrap each nullable part, then trim.

```sql
TRIM(COALESCE(firstname,'') || ' ' || COALESCE(middlename,'') || ' ' || COALESCE(lastname,''))
```

Then search every stored fragment for `= ''` and `<> ''`.

**Worked example (synthetic).** A port operator's workload report built a display name from first name, middle name and team code. In rehearsal one it showed 760 engineers instead of 900. No error. A comparison of totals between the two systems caught it; the COALESCE fix took ten minutes; finding it took two days.

### Trap 2: date arithmetic

| ORACLE | DB2 form (does not run on ORACLE) |
|---|---|
| `SYSDATE` | `CURRENT TIMESTAMP` |
| `TRUNC(SYSDATE)` | `CURRENT DATE` |
| `reportdate + 1` | `reportdate + 1 DAY` |
| `reportdate + 0.5` | `reportdate + 12 HOURS` |
| `SYSDATE - reportdate` (days) | `DAYS(CURRENT TIMESTAMP) - DAYS(reportdate)` |

The dangerous one is subtraction. On DB2, timestamp minus timestamp returns a **timestamp duration**: a decimal packing years, months, days, hours, minutes and seconds (yyyymmddhhmmss). One minute comes back as 100; one day as 1,000,000.

```sql
-- Wrong after a literal translation: almost every row qualifies
WHERE (CURRENT TIMESTAMP - reportdate) > 30
-- Right, and index-friendly
WHERE reportdate < CURRENT TIMESTAMP - 30 DAYS
```

An escalation translated word for word compares 30 with packed numbers, so anything older than about 30 seconds qualifies and the escalation fires on nearly every open work order.

### Trap 3: outer joins

```sql
-- ORACLE
WHERE wo.location = l.location(+) AND l.siteid(+) = 'B1'
-- Portable
FROM workorder wo
LEFT OUTER JOIN locations l
  ON l.location = wo.location AND l.siteid = 'B1'
```

Keep any filter on the optional table in the `ON` clause. Moved into `WHERE`, it silently turns the outer join into an inner join.

### Trap 4: hierarchies

Replace `CONNECT BY` on locations or assets with Maximo's ancestor tables:

```sql
SELECT l.location, l.description
FROM   locations l
JOIN   locancestor a ON a.location = l.location AND a.siteid = l.siteid
WHERE  a.ancestor = 'B1' AND a.siteid = 'SITE1'
  AND  a.systemid = '<primary system>';
```

LOCANCESTOR and ASSETANCESTOR hold every parent of every record, so the query is one join on any database. Use a recursive common table expression only for custom hierarchies, and give it a depth guard.

### Trap 5: row limits, DECODE and renamed functions

| ORACLE | Rewrite | Watch |
|---|---|---|
| `WHERE ROWNUM <= 10 ... ORDER BY x` | `ORDER BY x FETCH FIRST 10 ROWS ONLY` | Portable from ORACLE 12c. The old query took ten rows, then sorted; the new one sorts first. Results can change, correctly |
| `DECODE(status, NULL, 'none', status)` | `CASE WHEN status IS NULL THEN 'none' ELSE status END` | Portable. DECODE treats NULL = NULL as a match; a simple CASE does not |
| `NVL(a, b)` | `COALESCE(a, b)` | Portable. DB2 wants compatible types; cast explicitly |
| `INSTR(text, 'x')` | `LOCATE('x', text)` | DB2 only; arguments reversed |
| `TO_CHAR(d, 'YYYY-MM-DD')` | `VARCHAR_FORMAT(d, 'YYYY-MM-DD')` | DB2 only |
| `SELECT ... FROM dual` | `SELECT ... FROM sysibm.sysdummy1` or `VALUES (...)` | DB2 only |

---

## 6. Locks, statistics and page sizes

### Locks

On ORACLE, readers never block writers. On DB2, locks are held in memory; when the lock list fills, row locks can **escalate** to a table lock.

**Worked example (synthetic).** A hospital estate's month-end report starts at 09:00 on the first morning. The lock list fills, locks escalate, and `LOCKTIMEOUT` is still −1 (wait indefinitely). At 09:20 screens freeze at three sites; nobody sees an error.

Day-one settings:
- a finite `LOCKTIMEOUT`, agreed with the application team;
- monitoring of lock escalations and lock waits from the first day;
- heavy reporting on a read-only standby (DB2 HADR with reads on standby), so month-end never competes with people closing work orders;
- IBM's Maximo tuning guidance for DB2 lists registry settings that reduce reader/writer contention (for example `DB2_SKIPINSERTED`, `DB2_SKIPDELETED`, `DB2_EVALUNCOMMITTED`); test them on your own workload before adopting them.

### Statistics

A freshly loaded DB2 database has no statistics, so the optimiser guesses. Run `RUNSTATS` on every table with distribution and index statistics, rebind packages, and only then start performance testing. Compare the slowest screens and heaviest cron tasks against timings captured on ORACLE.

### Page sizes

DB2 stores a row inside one page. Heavily customised wide tables need table spaces with larger pages, and adding attributes later can fail if a table already sits near the limit. Check row widths before the move and leave headroom.

---

## 7. Sequences

MAXSEQUENCE lists every sequence and the table and column it feeds. After the final data load, each sequence must restart above the highest value already present.

```sql
-- For each MAXSEQUENCE row: find the maximum, then restart above it with a margin
SELECT MAX(workorderid) FROM workorder;          -- e.g. 121050
ALTER SEQUENCE workorderseq RESTART WITH 121150;  -- margin of 100
```

**Worked example (synthetic).** A transport operator reset sequences before the final delta load. The first service request on go-live morning failed with a duplicate key at 06:02. Rule: reset sequences as the very last data step, with a margin, and keep the evidence.

---

## 8. System properties and text search

**Database properties.** Maximo keeps database-specific system properties (the `mxe.db` family) in its own tables. Copy the data, and DB2 inherits ORACLE settings. Export the properties from a clean DB2 installation of the same release before the load and restore them immediately after it.

**Search type TEXT.** Attributes with search type TEXT used ORACLE Text on the source. On DB2 they need DB2 text search configured, or a switch to WILDCARD for those attributes. List them:

```sql
SELECT objectname, attributename FROM maxattribute WHERE searchtype = 'TEXT';
```

---

## 9. The go-live checklist

- [ ] Identical software proven (products, fix packs, add-ons, archive build)
- [ ] Collation, time zone and character set agreed and tested
- [ ] Every stored SQL fragment searched and classified; portable rewrites proven on ORACLE, DB2-only rewrites proven in rehearsal
- [ ] Concatenations and empty-string comparisons fixed
- [ ] Date arithmetic uses labelled durations or DAYS()
- [ ] Outer joins rewritten; hierarchies on ancestor tables
- [ ] Lock timeout set; escalation monitoring live; reporting on standby
- [ ] RUNSTATS and rebind done; performance compared with ORACLE timings
- [ ] Row widths checked
- [ ] Sequences reset after the final delta, with evidence
- [ ] `mxe.db` properties restored from a clean DB2 install
- [ ] Search type TEXT handled
- [ ] Integrity Checker clean
- [ ] Every custom report compared on business totals
- [ ] ORACLE source kept read-only for a few weeks after go-live

**The one habit:** ask the old and new systems the same business question and compare the answers. None of the failures above produced an error; every one was caught that way.

---

## 10. A cutover weekend, hour by hour (synthetic, from rehearsal three)

| Time | Step | Owner |
|---|---|---|
| Fri 18:00 | Freeze; users logged out; integrations paused; queues drained | Maximo administrator |
| Fri 19:00 | Final ORACLE export / ETL extract of the delta | DBA |
| Fri 22:00 | Load delta into DB2 | DBA |
| Sat 02:00 | Stored-SQL rewrites applied; `mxe.db` properties restored | Maximo administrator |
| Sat 03:00 | RUNSTATS, rebind | DBA |
| Sat 05:00 | **Sequences reset** | DBA |
| Sat 06:00 | Integrity Checker | Maximo administrator |
| Sat 09:00 | Business reconciliation: agreed totals, both systems | Business owners |
| Sat 14:00 | Report parity sample; integration smoke tests | Reporting lead, integration owner |
| Sat 18:00 | **Go / no-go** | Named decision maker |
| Sun | Integrations resumed; monitoring | All |

The timings come from rehearsal three, not from estimates. If the Saturday reconciliation fails, going back is a connection change because the ORACLE source was never modified.

---

## 11. Reconciliation queries the business already trusts

```sql
-- Open work orders by site and status
SELECT siteid, status, COUNT(*) FROM workorder
WHERE historyflag = 0 GROUP BY siteid, status ORDER BY siteid, status;

-- Labour hours this month by craft
SELECT craft, SUM(regularhrs) FROM labtrans
WHERE startdate >= <first day of month> GROUP BY craft;

-- Stock value by storeroom
SELECT b.location, SUM(b.curbal * c.avgcost) FROM invbalances b
JOIN invcost c ON c.itemnum = b.itemnum AND c.itemsetid = b.itemsetid
 AND c.location = b.location AND c.siteid = b.siteid
 AND COALESCE(c.conditioncode,'~') = COALESCE(b.conditioncode,'~')
GROUP BY b.location;
```

Run each on both databases at the same snapshot point and compare. Replace the date placeholder with the form each engine accepts. The stock value join includes the condition code, because condition-enabled items can hold one balance row and one cost row per condition; without it those items multiply and the value is overstated. *Illustrative; adapt to your configuration.*

---

## 12. Common questions

**Can we move ORACLE to DB2 and upgrade in one weekend?** Technically you could chain them, but every defect would have two possible causes. Discovery decides the order; when DB2 first is chosen, stabilise before upgrading.

**Does the ORACLE-to-DB2 move change Maximo licensing?** It changes database licensing. Check DB2 entitlements and editions with IBM before sizing the database server.

**What about SQL SERVER sources?** The same method applies. The traps differ: `ISNULL`, `TOP`, `GETDATE`, `+` concatenation and case-insensitive collations are the usual suspects.

**How much stored SQL is typical?** It varies enormously. Discovery's Query B grid is the only reliable estimate for your estate.

---

## Template to copy: the cutover runbook

Suggested file name `oracle-to-db2-runbook.xlsx`, one row per step in the order of section 3:

| Column | Content |
|---|---|
| Step | For example "Reset sequences above MAX + margin" |
| Owner | Role, not name |
| Rehearsal 1 / 2 / 3 duration | Measured, in minutes |
| Planned start on the night | From rehearsal three |
| Evidence | Query output or screenshot file name |
| Go/no-go point | Yes on the steps after which going back costs more than a connection change |

Add a second sheet with the reconciliation queries of section 11 and two result columns, ORACLE and DB2, with a difference column that must read zero before sign-off.

---

## Sources

- IBM Db2 documentation, "DB2_COMPATIBILITY_VECTOR registry variable": https://www.ibm.com/docs/en/db2/11.5?topic=variables-db2-compatibility-vector-registry-variable
- IBM Db2 documentation, "Compatibility features for Oracle": https://www.ibm.com/docs/en/db2/11.5?topic=features-compatibility-oracle
- IBM Db2 documentation, built-in functions list (NVL, DECODE, INSTR, TO_CHAR are built-in on DB2 for Linux, UNIX and Windows; the outer join operator bit of the compatibility vector is obsolete because the operator is always enabled)
- IBM Db2 documentation, datetime arithmetic and durations (SQL reference, "Datetime arithmetic in SQL")
- IBM Redbooks, "Oracle to DB2 Conversion Guide: Compatibility Made Easy" (SG24-7736)
- IBM Community, practitioner thread on 7.6.1.2 to MAS 9 watch-outs (collation, time zone, case sensitivity), Nov 2025, community.ibm.com
- IBM Support, Maximo Manage Java 25 announcement (for the later upgrade step): https://www.ibm.com/support/pages/ibm-maximo-manage-transition-java-25-maximo-application-suite-92-support-announcement

---

*Disclaimer: this article gives general information only, not professional advice. All organisations, people and figures in the examples are synthetic. SQL is illustrative; test every statement on your own release and data. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice, or for decisions based on this content. IBM, Maximo and Db2 are trademarks of IBM. ORACLE is a trademark of Oracle Corporation.*
