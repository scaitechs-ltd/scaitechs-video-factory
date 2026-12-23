---
title: Maximo to MRI Evolution: Find What Row Counts Miss
lead: Equal row counts can hide hundreds of wrong records. Learn to account for every Maximo record with five simple equations, find missing and duplicate rows with SQL, and collect evidence that an auditor can check, even without access to the target database.
theme: evolution
photo: plant
---
## Perfect Counts Can Hide a Wrong Migration

On a Sunday night a dry run ends. Maximo had 10,000 work orders in scope. MRI Evolution shows 10,000 tasks. The steering group is ready to call it a pass. Then a content check marks 400 records.

:::fig chain
{"title":"Two Errors That Cancel Out","alt":"Four boxes. Ten thousand work orders are in scope. A query silently drops 200 of them. A batch that is run again after a timeout loads 200 other tasks twice. The target shows ten thousand tasks, so the counts agree while 400 records are wrong.","items":[["database","10,000 in scope","the true number"],["filter","200 dropped","by a status lookup"],["repeat","200 loaded twice","after a timeout"],["circle-check","10,000 arrive","the count agrees"]],"key":3,"bad":"**400 records are wrong,** and the count looks perfect.","note":"Illustrative figures."}
:::

A migration to MRI Evolution leaves most of Maximo behind on purpose, so equal counts answer the wrong question. You must prove three things together:

:::fig quad
{"title":"Three Things to Prove Together","alt":"Three proofs. Nothing was lost: each source record is migrated, excluded by a numbered rule or rejected with a logged reason. Nothing was invented: nothing arrived without a source record, and nothing arrived twice. Nothing changed by accident: status, building and outstanding value keep their meaning.","bg":"theme","items":[["search","Nothing was lost","Each record is migrated, excluded by a rule, or rejected with a reason","blue"],["plus","Nothing was invented","No record without a source, and none twice","coral"],["scale","Nothing changed by accident","Status, building and value keep their meaning","purple"]]}
:::

Counts prove only a weak form of the first point. The other two need keys, fingerprints and values.

## Five Equations Account for Every Record

The ledger is one small table in staging. Load copies of the Maximo tables there too, and run every query of this article in staging, never in the live Maximo database. For each object, each scope unit (a site, building group or phase) and each dry run, five equations must balance.

| Equation | Statement | What it proves |
|---|---|---|
| E1 | Raw source count = in scope + excluded by rule + unmapped status | Rules partition the source: every row lands in one bucket only |
| E2 | In scope = extracted + quality-gate rejects | Nothing vanished between selection and extract |
| E3 | Extracted = loaded + load exceptions | Every loader failure was captured |
| E4 | Loaded = verified in the target export + post-load defects | The target shows what was loaded |
| E5 | Raw count at freeze = rows in the archive, every one bucket-tagged | Switching Maximo off loses nothing |

Differences are fine. Differences that nobody can explain are not. Each one needs a cause, an owner and a target date.

:::warn
**Count the unmapped records. Never filter them away.** The “unmapped status” term in E1 must be zero before Go-Live. This term is easy to forget, and that is how records disappear.
:::

### An Example: One Site, One Dry Run

| Measure | Count | Check |
|---|---:|---|
| Source total (work orders, tasks excluded), counted from the raw table | 48,210 | |
| Excluded by EXC-WO-01, history flag set | 39,880 | |
| Excluded by EXC-WO-01, completed, closed or cancelled status | 6,115 | |
| Unmapped status | 0 | |
| In scope | 2,215 | E1 closes: 48,210 = 39,880 + 6,115 + 0 + 2,215 |
| Rejected by quality gate (no valid location) | 14 | |
| Extracted | 2,201 | E2: 2,201 + 14 = 2,215 |
| Load exceptions | 9 | |
| Loaded | 2,192 | E3: 2,192 + 9 = 2,201 |
| Post-load defects (status mapped wrongly) | 2 | |
| Verified in target export | 2,190 | E4: 2,190 + 2 = 2,192 |

:::fig bars
{"title":"From 48,210 Records to 25 That Need a Person","alt":"Bar chart for one invented site. Of 48,210 work orders, 39,880 are excluded as history and 6,115 as finished. 2,215 are in scope. Only 25 records need a person: 14 gate rejects, 9 load failures and 2 defects.","items":[["Excluded: history",39880,"39,880"],["Excluded: finished",6115,"6,115"],["In scope",2215,"2,215"],["Need an owner",25,"25",true]],"why":"14 gate rejects, 9 load failures and 2 defects: 25 named records.","note":"Illustrative figures."}
:::

The run passes, because E1 to E4 balance. E5 is closed later, against the archive.

```sql
-- SQL SERVER syntax; adapt types for DB2 or ORACLE staging areas.
CREATE SCHEMA recon;
GO
CREATE TABLE recon.ledger (
  run_id       VARCHAR(20)   NOT NULL,  -- 'DRY-RUN-02'
  object_name  VARCHAR(30)   NOT NULL,  -- 'WORKORDER'
  scope_unit   VARCHAR(30)   NOT NULL,  -- site or agreed scope unit
  stage        VARCHAR(20)   NOT NULL,  -- SOURCE, EXTRACTED, LOADED, VERIFIED, ARCHIVED
  bucket       VARCHAR(30)   NOT NULL,  -- TOTAL, IN-SCOPE, UNMAPPED-STATUS, REJECTED...
  measure      VARCHAR(10)   NOT NULL,  -- COUNT or VALUE
  currency     VARCHAR(8)    NOT NULL DEFAULT '-',  -- '-' for counts
  amount       DECIMAL(19,4) NOT NULL,
  evidence_ref VARCHAR(200)  NULL,      -- query name, or export file and checksum
  captured_at  DATETIME2     NOT NULL DEFAULT SYSUTCDATETIME(),
  CONSTRAINT pk_ledger PRIMARY KEY
    (run_id, object_name, scope_unit, stage, bucket, measure, currency)
);
```

The column `evidence_ref` matters. Without it, a figure is a claim. With it, anyone can run the named query again or open the named export.

## Compare in Three Directions

:::fig matrix
{"title":"Three Directions, Three Kinds of Finding","alt":"Three comparisons. Source to target asks if each selected record is present and intact, by joining the extract to the target export on the Maximo key and comparing fingerprints; it finds gaps and changed values. Target to source asks if anything has no source or is there twice, by looking for blank, unknown or repeated keys; it finds repeated batches and calls typed by hand. Exclusion to archive asks if each excluded record is archived, by joining the register keys to the archive keys; it finds exclusions without stored keys.","heads":["Source to target","Target to source","Exclusion to archive"],"rows":[{"icon":"search","label":"Question","color":"blue","cells":["Is each record present and intact?","Is anything extra, or there twice?","Is each excluded record archived?"]},{"icon":"git-compare","label":"Method","color":"purple","cells":["Join on the Maximo key, then fingerprints","Look for blank, unknown or repeated keys","Join register keys to archive keys"]},{"icon":"triangle-alert","label":"Typical finding","color":"coral","cells":["Gaps; changed status or location","A repeated batch; calls typed by hand","Counts kept, keys never stored"]}]}
:::

The Maximo key, for example `SITEID|WONUM`, connects all three. For each object, choose the field in MRI Evolution that carries it. Every import template must require it, and nobody may edit it after Go-Live.

```sql
-- Direction 1: in-scope records missing from the target export
SELECT 'DIR-1 Missing in target' AS result_set, x.scope_unit, x.record_key
FROM recon.extract_workorder x
LEFT JOIN stg.tgt_task t
       ON t.legacy_ref = x.record_key AND t.scope_unit = x.scope_unit
WHERE t.legacy_ref IS NULL;

-- Direction 2: arrived twice, or without a key
SELECT 'DIR-2 Duplicate or blank key' AS result_set, scope_unit, legacy_ref, COUNT(*) AS copies
FROM stg.tgt_task
GROUP BY scope_unit, legacy_ref
HAVING COUNT(*) > 1 OR legacy_ref IS NULL OR legacy_ref = '';
```

`stg.tgt_task` is a table that you create for the exported file. It is not a name from MRI. In our story, the second query finds the 200 duplicates in seconds. The 200 dropped records need something else.

## The Popular Query That Drops Records

`WORKORDER.STATUS` holds the label that users see. `SYNONYMDOMAIN.MAXVALUE` holds its meaning. A label can be defined globally, for an organisation or for a site, so each record needs its closest match. The [scope article](/insights-maximo-to-mri-evolution-guide-01-scope-exclusions) explains why.

Many people do this with `CROSS APPLY (SELECT TOP 1 ...)`. It looks correct, but it behaves like an inner join: when the lookup finds nothing, the work order disappears. It is missing from the extract *and* from the ledger, so E1 still closes.

This happens when a synonym exists only for another site, was deleted years ago, or was never there because an integration skipped validation.

### The Corrected View

```sql
CREATE OR ALTER VIEW recon.v_wo_bucket AS
SELECT w.orgid, w.siteid, w.wonum, w.workorderid, w.status, st.maxvalue, x.bucket
FROM dbo.workorder w
OUTER APPLY (                       -- keeps the work order even when no synonym matches
    SELECT TOP 1 s.maxvalue
    FROM dbo.synonymdomain s
    WHERE s.domainid = 'WOSTATUS'
      AND s.value = w.status
      AND (s.orgid  = w.orgid  OR s.orgid  IS NULL)
      AND (s.siteid = w.siteid OR s.siteid IS NULL)
    ORDER BY CASE WHEN s.siteid IS NOT NULL THEN 0
                  WHEN s.orgid  IS NOT NULL THEN 1 ELSE 2 END,
             s.synonymdomainid      -- deterministic if a level holds two rows
) st
CROSS APPLY (SELECT CASE
    WHEN st.maxvalue IS NULL                    THEN 'UNMAPPED-STATUS'
    WHEN w.historyflag = 1                      THEN 'EXCLUDED-HISTORY'
    WHEN st.maxvalue IN ('COMP','CLOSE','CAN')  THEN 'EXCLUDED-STATUS'
    ELSE 'IN-SCOPE' END AS bucket) x
WHERE w.istask = 0;
GO
```

:::fig change
{"title":"One Word Changes the Result","alt":"Comparison of CROSS APPLY and OUTER APPLY for a work order with no matching synonym. With CROSS APPLY the work order disappears, the ledger still balances and nobody sees the gap. With OUTER APPLY the work order stays, lands in the unmapped bucket, and a gate stops the run until the owner decides.","left":"CROSS APPLY","right":"OUTER APPLY","rows":[["trash-2","The work order disappears","circle-check","The work order stays"],["scale","The ledger still balances","triangle-alert","It is counted as unmapped"],["eye","Nobody sees the gap","octagon-alert","A gate stops the run"]]}
:::

Three details matter:

- **The unmapped test comes first**, even before the history flag. You want to see every defect, also in history. The data owner then maps the status or excludes it with a rule.
- **The second `CROSS APPLY` is safe.** It computes one value from columns that always exist, so it always returns one row.
- **`TOP 1` with a tie-break never multiplies rows.** A plain `LEFT JOIN` returns two rows for a label defined at two levels, and counts the work order twice. Run the conflict query of the scope article as well.

### Two Gates That Catch It Every Time

```sql
-- Gate A: the unmapped bucket must be empty before any extract is accepted
SELECT 'GATE-A Unmapped status' AS result_set, siteid, status, COUNT(*) AS records
FROM recon.v_wo_bucket
WHERE bucket = 'UNMAPPED-STATUS'
GROUP BY siteid, status;            -- expected: no rows

-- Gate B: the view must account for every row of the raw table
SELECT 'GATE-B Raw vs bucketed' AS result_set,
       r.siteid, r.raw_total, COALESCE(v.bucketed, 0) AS bucketed,
       r.raw_total - COALESCE(v.bucketed, 0) AS unexplained
FROM (SELECT siteid, COUNT(*) AS raw_total
      FROM dbo.workorder WHERE istask = 0 GROUP BY siteid) r
LEFT JOIN (SELECT siteid, COUNT(*) AS bucketed
           FROM recon.v_wo_bucket GROUP BY siteid) v
       ON v.siteid = r.siteid
WHERE r.raw_total <> COALESCE(v.bucketed, 0);   -- expected: no rows
```

:::warn
**Count the source total from the raw table, never from the view that applies the rules.** If both numbers come from the same query, a lost record is missing on both sides.
:::

### The Same Correction for Purchase Orders

```sql
SELECT 'EV-03 Open PO outstanding value' AS result_set,
       p.siteid, p.currencycode,
       CASE WHEN st.maxvalue IS NULL THEN 'UNMAPPED-STATUS' ELSE 'OPEN' END AS bucket,
       COUNT(DISTINCT p.ponum) AS pos,
       SUM(CASE WHEN pl.linecost > ISNULL(pl.receivedtotalcost, 0)
                THEN pl.linecost - ISNULL(pl.receivedtotalcost, 0) ELSE 0 END) AS outstanding
FROM dbo.po p
OUTER APPLY (SELECT TOP 1 s.maxvalue
             FROM dbo.synonymdomain s
             WHERE s.domainid = 'POSTATUS' AND s.value = p.status
               AND (s.orgid  = p.orgid  OR s.orgid  IS NULL)
               AND (s.siteid = p.siteid OR s.siteid IS NULL)
             ORDER BY CASE WHEN s.siteid IS NOT NULL THEN 0
                           WHEN s.orgid  IS NOT NULL THEN 1 ELSE 2 END,
                      s.synonymdomainid) st
LEFT JOIN dbo.poline pl
  ON pl.ponum = p.ponum AND pl.siteid = p.siteid AND pl.revisionnum = p.revisionnum
WHERE p.historyflag = 0
  AND (st.maxvalue IS NULL OR st.maxvalue NOT IN ('CLOSE','CAN','REVISD'))
GROUP BY p.siteid, p.currencycode,
         CASE WHEN st.maxvalue IS NULL THEN 'UNMAPPED-STATUS' ELSE 'OPEN' END;
```

The condition must accept `NULL` explicitly. `NULL NOT IN (...)` is unknown, so it would drop the rows that you want to see. The status `REVISD` and the history flag keep old revisions out. The join on `REVISIONNUM` stops the lines of one revision being added to another.

`POSTATUS` has no `COMP`, but check your own internal values. Some lines need no receipt. Agree before the first dry run whether to measure them against the invoiced cost.

### The Same Logic on DB2 and ORACLE

| SQL SERVER | DB2 | ORACLE |
|---|---|---|
| `OUTER APPLY (SELECT TOP 1 ...)` | `LEFT OUTER JOIN LATERAL (SELECT ... ORDER BY ... FETCH FIRST 1 ROW ONLY) st ON 1=1` | `OUTER APPLY (SELECT ... FETCH FIRST 1 ROW ONLY)`, 12c and later |
| `ISNULL(a,b)` | `COALESCE(a,b)` | `NVL(a,b)` or `COALESCE` |
| `HASHBYTES('SHA2_256', ...)` | `HASH(..., 2)` where available | `STANDARD_HASH(..., 'SHA256')` |
| `CONCAT_WS('\|', ...)` | `a \|\| '\|' \|\| b` | `a \|\| '\|' \|\| b` |

The syntax changes with release and fix pack, so confirm it on your version. On DB2 and SQL SERVER, use `COALESCE` to turn each `NULL` field into `''` before you join the fields into one string. ORACLE stores an empty string as `NULL`, and its `||` operator treats `NULL` as empty text, so the result there is the same.

## Fingerprints Prove the Content

A fingerprint is a hash: a short code computed from the mapped fields of a record. Compute it in the same way on both sides. If the codes differ, the content differs.

```sql
-- Source side, after value mapping (SQL SERVER 2017+ for CONCAT_WS)
SELECT x.record_key,
       CONVERT(CHAR(64), HASHBYTES('SHA2_256', CONCAT_WS('|',
           UPPER(LTRIM(RTRIM(COALESCE(x.description, '')))),
           COALESCE(x.target_status, ''),     COALESCE(x.target_location_ref, ''),
           COALESCE(x.target_priority, ''),   COALESCE(x.target_fault_code, ''),
           COALESCE(x.target_cost_code, ''),
           COALESCE(CONVERT(CHAR(10), x.target_due_date, 23), ''))), 2) AS fp
INTO recon.fp_source
FROM recon.extract_workorder_mapped x;

SELECT 'EV-04 Fingerprint mismatch' AS result_set, s.record_key
FROM recon.fp_source s
JOIN recon.fp_target t ON t.record_key = s.record_key
WHERE s.fp <> t.fp;
```

:::warn
**Two traps give wrong results.** `CONCAT_WS` skips `NULL` fields *and their separators*. Without `COALESCE`, a record with priority `F1` and no fault code gets the same hash as one with fault code `F1` and no priority. `HASHBYTES` also gives different results for `VARCHAR` and `NVARCHAR`, so convert every field to `NVARCHAR` on both sides.
:::

Most false alarms come from format: spaces at the end, line breaks, encodings and date styles. Clean these first, in the same way on both sides. For small objects, fingerprint every record in scope. For large ones, use a random 1% sample in every dry run and the full set in the final rehearsal.

## Check What a Facilities Team Really Uses

A general checklist misses the objects that a UK facilities team works with every day. EV checks are general, and FM checks are for facilities management.

| ID | Check | Source evidence (Maximo) | Target evidence (MRI Evolution export) | Pass |
|---|---|---|---|---|
| EV-01 | Counts per object and scope unit | Ledger closure | Export manifest row counts | Zero unexplained |
| EV-02 | Status distribution after mapping | `v_wo_bucket` joined to the status map | Task list by status | Same distribution per status, not only in total |
| EV-03 | Open PO and invoice value, by currency | Purchase order query above | PO and invoice exports | Equal to the penny, rounding rule documented |
| EV-04 | Fingerprints | Fingerprint query above | Same expression on export | Zero mismatches or listed exceptions |
| EV-05 | Buildings and locations per target level | `LOCANCESTOR` counts per building | Building and location lists | Equal per target level |
| EV-06 | Asset placement | Expected building and location per asset | Asset export | Zero misplaced |
| FM-01 | **Open help-desk calls** at cut-over | `TICKET` rows of class `SR` not in a final status | Open helpdesk calls by status and priority | Every open call present once, with its original logged date |
| FM-02 | **Cost codes** | Open value by `GLACCOUNT` (or cost centre segment) | Open value by target cost code | Equal per cost code; no value on a default code |
| FM-03 | **SFG20 schedule coverage** | Active PMs by schedule reference, frequency and unit | PPM schedules by SFG20 reference | Same count and frequency per reference; statutory (red) schedules 100% |
| FM-04 | **Fault codes** on open work | Failure class and problem code on open work orders | Fault or problem code on open tasks | Coverage equal; nothing on a catch-all code unless agreed |
| EV-07 | Orphans and placeholders | None | Tasks attached to a stand-in building, supplier or trade | Zero |
| EV-08 | Duplicates | None | Legacy key used twice | Zero |
| EV-09 | Users can work | None | Scripted tests for help desk, engineers, planners | All passed |
| EV-10 | Reports agree | Agreed management reports | Same reports in the target | Same totals, same period |

**Open calls (FM-01)** carry the service-level clock. If a call logged on Friday arrives with Monday's date, its targets restart, and your first report looks better than the truth. Reconcile the logged date, not only the count.

**Cost codes (FM-02)** need a check for each code. Finance will not accept “the total matches”. List every record that landed on a default code because its account had no mapping.

Check also the next due date of each PPM (planned maintenance) schedule, so that the first run does not create a burst of overdue work.

## Use Exports as Evidence

MRI Evolution is normally a hosted service. Plan to reconcile from exports, not from a database login. An export convinces an auditor if somebody else can produce the same file again. Keep a manifest for each one:

| Field | Example |
|---|---|
| Export ID | TGT-EXP-0117 |
| Screen, list view or report | Saved task list for the migration check (its definition kept) |
| Filters | North campus only, records created before cut-over |
| Columns | The seven mapped fields used for the fingerprint, plus task reference and legacy key |
| Exported by, when | Named analyst, UTC timestamp |
| File and SHA-256 checksum | tgt_task_north_dr02.csv, checksum recorded |
| Rows in file | 2,192 |
| Loaded into | `stg.tgt_task`, load-log reference |

Put the saved view itself under change control. The same export is then one click away in every rehearsal and on the night.

## Understand Even 37 Pence

:::case
{"title":"The 37-Pence Difference","what":"In an invented dry run, open purchase order value agreed to within 37 pence across 1,214 lines. It was tempting to call it rounding and sign.","why":"The target recalculated each line as quantity times unit cost and rounded it. Maximo kept the line cost as entered. On a high-value order, the same rule could move pounds.","fix":"Write down one decision. Either load the line cost, so nothing is recalculated, or apply the same rounding to the source and reconcile to 0.00."}
:::

Settle tax as well. Compare net or gross, and know if the target stores tax on the line or on the order.

## Close Every Load Failure With a Reason

:::fig columns
{"title":"Only Three Ways to Close a Failure","alt":"Three accepted outcomes for a load failure. Fixed: the cause is corrected and the record is loaded again. Moved out: a new numbered rule excludes the record and runs in the next dry run. Accepted: the owner accepts the defect in writing.","cols":[{"title":"Fixed","icon":"wrench","color":"green","points":[["-","Correct the cause"],["-","Load the record again"]]},{"title":"Moved out","icon":"archive","color":"purple","points":[["-","Write a new numbered rule"],["-","Run it in the next dry run"]]},{"title":"Accepted","icon":"pencil","color":"yellow","points":[["-","The owner accepts the defect"],["-","The decision is in writing"]]}]}
:::

| Field | Example |
|---|---|
| Exception | LX-0042 |
| Run, wave, batch | Dry run 2, assets wave, batch 3 |
| Key | Site and asset number |
| Error / root cause | Asset type not found / no value map for one Maximo classification |
| Severity | Blocking, major or minor |
| Outcome | Fixed and re-loaded · moved out by a new numbered rule · defect accepted in writing |
| Owner, closed on | Named owner, date |

If the outcome is a new rule, that rule must run in the next dry run, or E1 stops balancing. Report failures to the steering group by root cause. Missing value maps, reference data loaded in the wrong order and poor source data usually explain most of them. The trend between dry runs is the real measure of progress.

## Sign Off on Evidence

| Gate | Who signs | On what evidence |
|---|---|---|
| Each dry run | Migration lead | E1–E4 closed; gates A and B empty; exceptions triaged |
| Go/no-go | Data owners per object, finance, help-desk lead | EV and FM checks passed; open exceptions accepted in writing |
| Switch-off | Records owner, and the auditor where relevant | E5 closed against the archive |

On cut-over weekend, run the fast and decisive checks first. Together they take minutes.

:::fig steps
{"title":"The First Checks on Cut-Over Weekend","alt":"Six quick checks in order: EV-01 counts, gates A and B, EV-03 open order and invoice value, EV-07 placeholders and orphans, EV-08 duplicates, and FM-01 open help-desk calls. Together they decide go or no-go.","items":[["list-checks","EV-01: counts"],["filter","Gates A and B"],["scale","EV-03: open value"],["search","EV-07: orphans"],["repeat","EV-08: duplicates"],["headphones","FM-01: open calls"]],"cols":3}
:::

:::checklist
{"title":"You are ready to sign when","items":[["database","Source totals come from raw tables, never from rule views"],["filter","Status lookups use outer joins, and the unmapped bucket is empty"],["git-merge","The extract and the ledger read the same bucket view"],["key","The exclusion register stores keys, not only counts"],["lock","The legacy key is mandatory in every template, and locked after Go-Live"],["shuffle","Source and target are cleaned in the same way before hashing"],["scale","Rounding, tax and currency are decided in writing"],["clock","Open calls agree on logged date and priority"],["chart-column","Value agrees for each cost code, and the default list is empty or signed"],["shield-check","Statutory SFG20 schedules are at 100%"],["file-text","Every export has a manifest and a checksum"],["bug","Every load failure has a cause and an outcome"]]}
:::

:::tip
Collect it all in one evidence workbook that an auditor can open without SQL: the ledger for each object, the check results, the export manifests and the load failures by root cause.
:::

Next, [predict what will happen on day one](/insights-maximo-to-mri-evolution-guide-05-pitfalls-lessons).

## Sources

- [IBM Support, end of support for Maximo Asset Management 7.6.1.x](https://www.ibm.com/support/pages/node/6570953)
- [IBM Documentation, Maximo 7.6.1 REST data import and export](https://www.ibm.com/docs/SSWT9A_7.6.1.2/com.ibm.mif.doc/gp_intfrmwk/rest_api/c_export_impo_data.html)
- [Microsoft Learn, FROM clause with APPLY](https://learn.microsoft.com/en-us/sql/t-sql/queries/from-transact-sql)
- [MRI Evolution, G-Cloud 15 service definition](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/709203/231765895062207-service-definition-document-2026-01-27-1906.pdf)
- [SFG20, what SFG20 is](https://www.sfg20.co.uk/what-is-sfg20)
- [GOV.UK, Facilities Management Standard 002: Asset Data](https://www.gov.uk/government/publications/facilities-management-standards-for-govs-004-property/facilities-management-standard-002-asset-data)
