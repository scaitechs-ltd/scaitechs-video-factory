# Moving BIRT and Cognos Reports to DB2

*By Flavio Negri, SCAITECHS LTD*

When Maximo reports move from ORACLE or SQL SERVER to DB2, the ones that fail are the lucky ones: somebody notices on the first test run. The dangerous reports are the ones that run, look fine, and return the wrong rows. A monthly labour cost figure that drops seven per cent overnight, an ageing report that calls a 45-day-old job "115", a list that shows different work orders after conversion. None of them raise an error.

This guide gives you the facts about BIRT and Cognos in Maximo Manage today, a three-column SQL cookbook, the three conversions that produce valid SQL and wrong answers, what hides inside a BIRT scripted data set, Cognos in four layers, and a production line with proof for a library of several hundred reports.

---

## 1. What IBM has actually said

- **BIRT is not deprecated.** There is no IBM deprecation notice for BIRT. It remains the report engine built into Maximo Manage, and IBM's "What's new in Maximo Manage 9.1" covers an update of the BIRT runtime. Community discussion about BIRT being "phased out" is opinion, not an IBM statement.
- **Cognos Analytics 12, your own licence.** From Maximo Manage 9.0 you can configure a stand-alone Cognos Analytics server (IBM Docs, "Configuring Cognos Analytics stand-alone server").
- **Cognos included with the suite.** The entitlement that comes with Maximo Application Suite is scoped to suite data and a small number of authoring users, and it runs on Cloud Pak for Data, which needs significant cluster resources. Check the current terms for your contract before planning on it.
- **Designer and runtime must match.** Use the BIRT designer version that matches your target release's runtime; designs saved in a newer designer may not deploy.

**Diagram for the illustrator (decision tree):** a root node "Maximo Manage data" with four branches: BIRT (built in), Cognos Analytics 12 on your own licence (stand-alone), Cognos included with the suite (limited scope), Power BI or another tool on a reporting replica (rebuild, own data model). Each branch carries a small licence tag and an owner tag.

The practical consequence: decide per report whether to convert, retire or rebuild elsewhere. Whatever you keep must return the same answers on DB2.

---

## 2. Why the compatibility vector does not save you

DB2's ORACLE compatibility profile (`DB2_COMPATIBILITY_VECTOR=ORA`) enables `ROWNUM`, `DUAL` and `CONNECT BY`. Current DB2 releases accept the `(+)` operator, `NVL` and `DECODE` even without it; they run, but with DB2 semantics for empty strings and dates, so convert them anyway. ORACLE `NUMBER`, `VARCHAR2` (including empty string as NULL) and `DATE` semantics only apply to databases **created** after the setting. A Maximo database on DB2 is normally created without them, and retrofitting them is not a realistic option. SQL SERVER reports have no compatibility mode at all.

So for both sources the rule is: **rewrite every data set in portable SQL.** Portable reports also survive the next upgrade.

---

## 3. The cookbook

### Nulls, strings and types

| Purpose | ORACLE | SQL SERVER | DB2 portable |
|---|---|---|---|
| Null replacement | `NVL(a,b)` | `ISNULL(a,b)` | `COALESCE(a,b)` (compatible types; cast explicitly) |
| Conditional | `DECODE(x,1,'A','B')` | `CASE` / `IIF` | searched `CASE WHEN x = 1 THEN 'A' ELSE 'B' END` |
| Concatenation | `a \|\| b` | `a + b` | `COALESCE(a,'') \|\| COALESCE(b,'')` |
| Find text | `INSTR(s,'x')` | `CHARINDEX('x',s)` | `LOCATE('x',s)` |
| Substring | `SUBSTR(s,1,5)` | `SUBSTRING(s,1,5)` | `SUBSTR(s,1,5)` |
| Upper-case compare | case-sensitive | often case-insensitive | case-sensitive: `UPPER(col) = UPPER(:p)` |

### Dates

| Purpose | ORACLE | SQL SERVER | DB2 portable |
|---|---|---|---|
| Now | `SYSDATE` | `GETDATE()` | `CURRENT TIMESTAMP` |
| Today | `TRUNC(SYSDATE)` | `CAST(GETDATE() AS DATE)` | `CURRENT DATE` |
| Add 30 days | `d + 30` | `DATEADD(day,30,d)` | `d + 30 DAYS` |
| Add half a day | `d + 0.5` | `DATEADD(hour,12,d)` | `d + 12 HOURS` |
| Days between | `d2 - d1` | `DATEDIFF(day,d1,d2)` | `DAYS(d2) - DAYS(d1)` |
| Format | `TO_CHAR(d,'YYYY-MM')` | `FORMAT(d,'yyyy-MM')` | `VARCHAR_FORMAT(d,'YYYY-MM')` |

**Rule for the whole library:** date arithmetic always uses labelled durations or `DAYS()`, never bare subtraction.

### Row limits, hierarchies and "latest per asset"

| Purpose | ORACLE | SQL SERVER | DB2 portable |
|---|---|---|---|
| First n rows | `WHERE ROWNUM <= n` | `TOP n` | `... ORDER BY x FETCH FIRST n ROWS ONLY` |
| Hierarchy | `CONNECT BY PRIOR` | recursive CTE | join to LOCANCESTOR / ASSETANCESTOR, or a recursive CTE with a depth guard |
| Latest per group | analytic or subquery | `ROW_NUMBER()` | `ROW_NUMBER() OVER (PARTITION BY ... ORDER BY ... DESC)` in a CTE, keep row 1 |

```sql
WITH r AS (
  SELECT m.assetnum, m.siteid, m.metername, m.readingdate, m.reading,
         ROW_NUMBER() OVER (PARTITION BY m.assetnum, m.siteid, m.metername
                            ORDER BY m.readingdate DESC) AS rn
  FROM   meterreading m
)
SELECT assetnum, siteid, metername, readingdate, reading FROM r WHERE rn = 1;
```

---

## 4. Three conversions that lie

### Lie one: the outer join that became an inner join

```sql
-- Wrong: the filter on the optional table is in WHERE
FROM workorder wo
LEFT OUTER JOIN locations l ON l.location = wo.location
WHERE l.siteid = 'NORTH'
-- Right
FROM workorder wo
LEFT OUTER JOIN locations l ON l.location = wo.location AND l.siteid = 'NORTH'
```

**Synthetic example.** A regional bus company's monthly cost report showed labour down 7% after the first DB2 rehearsal. Work orders with no location had dropped out. The result-set diff found it in minutes.

### Lie two: DECODE and NULL

`DECODE(status, NULL, 'none', status)` matches NULL, because DECODE treats two NULLs as equal. `CASE status WHEN NULL THEN 'none' ...` never matches, because NULL = NULL is unknown. Always use `CASE WHEN status IS NULL THEN ...`.

### Lie three: the 45-day job that reads as 115

On DB2, `CURRENT DATE - reportdate` returns a **date duration** in yyyymmdd form. Forty-five days (one month and fifteen days) reads as 115. Use `DAYS(CURRENT DATE) - DAYS(reportdate)`.

**Synthetic example.** An estates team's ageing report got every open job's age wrong. The fix was one line; a library-wide search found eleven more reports with the same pattern.

---

## 5. Inside a BIRT scripted data set

Most Maximo BIRT reports do not hold SQL in a plain data set. They use a **scripted data set** in JavaScript:

```javascript
// open(): the statement is built as a string, often in pieces
maximoDataSet = MXReportDataSetProvider.create(this.getDataSource().getName(), this.getName());
maximoDataSet.open();
var sqlText = "select wo.wonum, wo.description as wo_desc, a.description as asset_desc, "
            + "l.description as loc_desc, wo.actlabcost "
            + "from workorder wo "
            + "left outer join asset a on a.assetnum = wo.assetnum and a.siteid = wo.siteid "
            + "left outer join locations l on l.location = wo.location and l.siteid = wo.siteid "
            + "where " + params["where"];
maximoDataSet.setQuery(sqlText);

// fetch(): bind each output column to the alias
row["wo_desc"]    = maximoDataSet.getString("wo_desc");
row["asset_desc"] = maximoDataSet.getString("asset_desc");
```

Three checks for every design:

1. **Read the whole open method.** Search the `.rptdesign` for `select`, then list every place the string is extended.
2. **Unique aliases.** Work order, asset and location all have a DESCRIPTION column. Without unique aliases the bindings in fetch collide and the report errors or shows the wrong field.
3. **No hard-coded schema names.** `MAXIMO.WORKORDER` works until the target schema has a different owner.

### The where parameter brings saved queries in

`params["where"]` carries whatever query the user applied in the application list, including public saved queries. **Synthetic example:** a fleet operator's report ran perfectly from Report Administration and failed from the work order list; the public saved query still walked the location hierarchy with `CONNECT BY`. Convert saved queries (the QUERY table) as part of the report programme.

---

## 6. A worked example: one report, before and after

**Before (ORACLE):**

```sql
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

**After (portable, DB2):**

```sql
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

Tell the report owner in advance: the old version cut 500 rows and then sorted them. The new one returns the 500 most recent, as the title always promised. The output changes; that change is the fix.

---

## 7. Cognos in four layers

| Layer | Action | Test |
|---|---|---|
| 1. Data source connection | Create the DB2 connection under the same data source name | Sign-on and schema resolve |
| 2. Framework model | Re-import metadata; check date vs timestamp, decimal precision, relationships and determinants | Model verifies cleanly |
| 3. Native SQL and pass-through query subjects | Rewrite with the cookbook, or replace with model query subjects so Cognos generates the dialect | Query subjects test |
| 4. Packages and reports | Republish; run every report with the same prompts on both databases | Totals match |

Data modules follow the same pattern: repoint the connection, reload the metadata, retest every date calculation.

---

## 8. The production line

1. **Inventory.** Every BIRT design (the REPORT table lists registered designs by application) and every Cognos specification, with owner, last run date and consumers (from the usage log). Include scheduled reports and where their output went, because scheduling and output locations work differently in the suite.
2. **Retire before converting.** Reports not run in twelve months and not needed for audit go first. In most libraries that removes about a third of the work. Confirm yearly regulatory reports with the reporting lead.
3. **Classify.** Green (already portable), amber (mechanical rewrite), red (logic change: dates, hierarchies, row limits before sort).
4. **Convert in batches** by application area, one reviewer per batch. AI tools may draft amber rewrites; keep client data and schemas out of public services and have a person review every rewrite.
5. **Diff every report** on a frozen snapshot (section 9).
6. **Sign off with the owner** on totals and spot-checked records.

**Diagram for the illustrator (funnel):** 400 reports enter; 140 drop out to a green "Retired" tray; 260 continue and split into green 150, amber 80, red 30; all converge into a "Parity proved" box at the bottom.

### Four weekly measures

| Measure | Target |
|---|---|
| Reports retired | Rising early, then flat |
| Reports converted per week | Steady |
| Zero diff at first attempt | 80% after the first batch |
| Diffs open over five working days | Near zero |

---

## 9. Proof: the frozen-snapshot diff

1. Restore the same backup to an ORACLE (or SQL SERVER) instance and to DB2, so the data is identical.
2. Run the original and converted report with the same parameters; export both result sets to tables.
3. Compare with set arithmetic in both directions:

```sql
SELECT * FROM result_old EXCEPT SELECT * FROM result_new;   -- missing on DB2
SELECT * FROM result_new EXCEPT SELECT * FROM result_old;   -- extra on DB2
```

4. Check row counts, missing keys, column values, and NULL versus empty string.
5. Time the heavy reports on DB2 with realistic data. A report that returns the right rows in twenty minutes while holding locks is still a defect; move heavy reporting to a read-only standby.
6. Keep the evidence pack: snapshot date, both row counts, diff result, owner's name.

**Parity scoreboard (example):**

| Report | Old rows | New rows | Result |
|---|---|---|---|
| WO cost by site | 912 | 847 | 65 keys missing: outer-join filter in WHERE |
| PM compliance | 3,120 | 3,120 | Zero diff |
| Stock value by storeroom | 418 | 418 | Zero diff |

---

## 10. A report conversion record

Keep one record per report; it doubles as audit evidence.

| Field | Example |
|---|---|
| Report | `wo_cost_by_site.rptdesign` |
| Owner | Finance business partner |
| Last run / runs in 12 months | 2026-11-30 / 48 |
| Classification | Red (row limit before sort; date arithmetic) |
| Changes | NVL → COALESCE; DECODE → CASE; age via DAYS(); ROWNUM → FETCH FIRST; aliases made unique |
| Saved queries affected | `FIN-OPEN-WO` (public) rewritten |
| Diff result | Zero diff after fix; first attempt 65 keys missing (outer-join filter) |
| Timing on DB2 | 41 s at month-end volume, on standby |
| Signed off | Owner, date |

---

## 11. Searching a library in minutes

```sh
# Find ORACLE- and SQL SERVER-specific tokens across all report designs
grep -l -i -E "nvl\(|decode\(|sysdate|rownum|\(\+\)|connect by|isnull\(|getdate\(|top [0-9]" *.rptdesign

# Count hits per construct to prioritise
for t in "nvl(" "decode(" "sysdate" "rownum" "(+)" "connect by"; do
  printf "%-12s %s\n" "$t" "$(grep -i -o -F "$t" *.rptdesign | wc -l)"; done
```

Export the designs from the REPORTDESIGN table (or your source control) first. Search Cognos report specifications and framework models the same way for native SQL.

---

## 12. Common questions

**Can the BIRT designer convert SQL for us?** No. It edits designs; the SQL is yours.

**Should we move everything to Cognos or Power BI while we are at it?** Only if there is a reason beyond the migration. Changing database and reporting tool at the same time doubles the causes of every difference.

**What about reports that call database functions or procedures?** They are database code: list them in discovery and rebuild them on DB2, or move the logic into the report or into Maximo.

**How do we handle reports that legitimately change output (the ROWNUM case)?** Document the change, get the owner's agreement before the diff, and record it as an expected difference in the conversion record.

**How long per report?** Synthetic planning values: green 0.25 day, amber 0.5 day, red 1–2 days, including diff and sign-off. Measure your first batch and re-plan.

---

## Template to copy: the report register

Suggested file name `report-conversion-register.xlsx`, generated from the REPORT table and the usage log, then extended by hand:

| Column | Content |
|---|---|
| Report and application | From the REPORT table |
| Runs in 12 months, last run | From the usage log |
| Owner | Named role who signs the diff |
| Colour | Green (portable), amber (mechanical rewrite), red (logic change) |
| Decision | Convert, retire, rebuild elsewhere |
| Constructs found | From the library search in section 11 |
| Diff result | Rows on source, rows on DB2, EXCEPT both ways |
| Signed off | Owner and date |

The four weekly measures of section 8 are pivot tables on this one sheet.

---

## Sources

- IBM Docs, "What's new in Maximo Manage 9.1": https://www.ibm.com/docs/SSLPL8_cd/com.ibm.mam.doc/overview/c_wn_manage_91.html
- IBM Docs, "Configuring Cognos Analytics stand-alone server": https://www.ibm.com/docs/en/SSLPL8_cd/com.ibm.mam.doc/cognos/c_ctr_cognos_standalone.html
- IBM Db2 documentation, "DB2_COMPATIBILITY_VECTOR registry variable": https://www.ibm.com/docs/en/db2/11.5?topic=variables-db2-compatibility-vector-registry-variable
- IBM Community blog, "Cognos licensing clarified" (Jan 2024), community.ibm.com
- IBM Community, ADMUG discussion on BIRT's future (Nov 2025), community.ibm.com (opinion, not an IBM statement)
- Eclipse BIRT project: https://eclipse.github.io/birt-website/

---

*Disclaimer: this article gives general information only, not professional advice. All organisations and figures in the examples are synthetic. SQL and script fragments are illustrative; test them on your release and data. Licensing statements summarise public sources and may change; confirm with IBM for your contract. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice, or for decisions based on this content. IBM, Maximo, Cognos and Db2 are trademarks of IBM. Eclipse BIRT is a project of the Eclipse Foundation. ORACLE is a trademark of Oracle Corporation; SQL SERVER and Power BI are trademarks of Microsoft.*
