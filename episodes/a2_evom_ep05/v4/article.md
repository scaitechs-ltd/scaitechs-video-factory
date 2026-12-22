# Ten Thousand In, Ten Thousand Out, Four Hundred Wrong: Reconciling a Maximo 7.6.1.x to MRI Evolution Migration

*Maximo to MRI Evolution migration series · Flavio Negri, SCAITECHS LTD*

A dry run finishes on a Sunday night. The extract says 10,000 work orders left Maximo. The target export says 10,000 tasks arrived in MRI Evolution. The steering group is ready to call it a pass. Then a fingerprint check runs, and 400 records light up: 200 tasks were loaded twice by a batch that was re-run after a timeout, and 200 work orders never left the source at all, because the query that decided their scope could not find their status and quietly dropped them. The two errors cancelled out. The counts were perfect, and the migration was wrong.

This article is about making that impossible. It gives you a ledger that accounts for every source record, the SQL that fills it (including a corrected version of the bucket query that caused the silent drop above), the checks a UK facilities team expects on the MRI Evolution side, and the evidence an auditor accepts when you cannot query the target database directly.

All organisations, numbers and incidents here are synthetic. MRI Software is not affiliated with SCAITECHS LTD; MRI Evolution is named only to describe the target of a migration.

---

## 1. Three things reconciliation has to prove

Leaving Maximo 7.6.1.x for MRI Evolution means leaving most of Maximo behind on purpose: finished jobs, settled invoices, old order revisions, scrapped assets. Matching row counts therefore answers the wrong question. The proof you need has three parts, all at once:

1. **Nothing was lost.** Every source record is in exactly one bucket: migrated, excluded by a numbered rule, or rejected with a logged reason.
2. **Nothing was invented.** Nothing arrived in the target that has no source record, and nothing arrived twice.
3. **Nothing was changed by accident.** What arrived carries the same meaning: the same status after mapping, the same building, the same outstanding value.

Counts can only prove a weak form of the first point. The other two need keys, fingerprints and values.

## 2. The ledger: five equations, zero unexplained variance

Physically, the ledger is one modest table in staging. For each object, each scope unit (site, building group or phase) and each dry run, it holds five equations that must balance.

| Equation | Statement | What it proves |
|---|---|---|
| E1 | Raw source count = in scope + excluded by rule + unmapped status | Rules partition the source: every row lands in one bucket only |
| E2 | In scope = extracted + quality-gate rejects | Nothing vanished between selection and extract |
| E3 | Extracted = loaded + load exceptions | Every loader failure was captured |
| E4 | Loaded = seen in the target export + post-load defects | The target shows what was loaded |
| E5 | Raw count at freeze = rows in the archive, every one bucket-tagged | Switching Maximo off loses nothing |

Differences are fine. Differences nobody can explain are not: each needs a cause, a named owner and a target date.

Note the third term in E1. It is new compared with most published versions of this equation, and it exists because of the bug described in section 4. "Unmapped" must be zero before Go-Live, but it must be *counted*, never filtered away.

### 2.1 Worked example: one site, one dry run (synthetic)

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

The run passes, because E1 to E4 balance, yet 25 records still need someone: 14 gate rejects, 9 load failures, 2 defects. That is exactly what a ledger is for. From 48,000 source rows, the steering group is shown 25 named records, each with an owner.

*Illustrator: a waterfall chart. A tall bar of 48,210 falls in two steps (history, finished status) to 2,215, then three thin red slivers (14, 9, 2) peel off into a labelled "25 records, 25 owners" tray. The unmapped bar appears as an empty outlined slot labelled "must be 0".*

### 2.2 The ledger table

```sql
-- SQL SERVER syntax; adapt types for DB2 or ORACLE staging areas.
CREATE SCHEMA recon;
GO
CREATE TABLE recon.ledger (
  run_id       VARCHAR(20)   NOT NULL,  -- 'DRY-RUN-02'
  object_name  VARCHAR(30)   NOT NULL,  -- 'WORKORDER'
  scope_unit   VARCHAR(30)   NOT NULL,  -- site or agreed scope unit
  stage        VARCHAR(20)   NOT NULL,  -- SOURCE, EXTRACTED, LOADED, VERIFIED, ARCHIVED
  bucket       VARCHAR(30)   NOT NULL,  -- TOTAL, IN-SCOPE, EXCLUDED-..., UNMAPPED-STATUS, REJECTED...
  measure      VARCHAR(10)   NOT NULL,  -- COUNT or VALUE
  currency     VARCHAR(8)    NULL,
  amount       DECIMAL(19,4) NOT NULL,
  evidence_ref VARCHAR(200)  NULL,      -- query name, or export file and checksum
  captured_at  DATETIME2     NOT NULL DEFAULT SYSUTCDATETIME(),
  CONSTRAINT pk_ledger PRIMARY KEY (run_id, object_name, scope_unit, stage, bucket, measure)
);
```

Without `evidence_ref` a figure is a claim; with it, anyone can rerun the named query or reopen the named export.

## 3. Three directions of reconciliation

| Direction | Question | Method | Typical finding |
|---|---|---|---|
| Source → target | Is each selected record present, and intact? | Extract left-joined to the target export on the carried Maximo key, then fingerprints | Gaps; status or location drift |
| Target → source | Is anything there that has no source, or is there twice? | Target rows whose legacy key is blank, unknown or repeated | A batch re-run after a timeout; calls typed in by hand during the freeze |
| Exclusion → archive | Is every excluded record in the archive? | Exclusion-register keys joined to archive keys | Exclusions counted, keys never stored |

The preserved Maximo key (for example `SITEID|WONUM`) is the spine of all three. Per object, pick the MRI Evolution field that will carry it (some legacy or external reference; your configuration decides the name). Every import template must require it, and after Go-Live nobody may edit it.

```sql
-- Direction 1: in-scope records missing from the target export
SELECT 'DIR-1 Missing in target' AS result_set, x.scope_unit, x.record_key
FROM recon.extract_workorder x
LEFT JOIN stg.tgt_task t
       ON t.legacy_ref = x.record_key AND t.scope_unit = x.scope_unit
WHERE t.legacy_ref IS NULL;

-- Direction 2: arrived twice
SELECT 'DIR-2 Duplicate legacy key' AS result_set, scope_unit, legacy_ref, COUNT(*) AS copies
FROM stg.tgt_task
GROUP BY scope_unit, legacy_ref
HAVING COUNT(*) > 1;
```

Note that `stg.tgt_task` is a table you create to hold the exported file; it is not a name from MRI's schema.

In the opening story, direction 2 alone would have found the 200 duplicates in seconds. The 200 silent drops needed something else.

## 4. The bucket query, and the bug that hides records

`WORKORDER.STATUS` holds the label users see; `SYNONYMDOMAIN.MAXVALUE` holds what it means. Because a label may be defined at global, organisation or site level, each record must be matched to its *closest* synonym row before any rule tests the meaning. (The scope episode of this series explains why rules must be written on internal values.)

A widely copied pattern does this with `CROSS APPLY (SELECT TOP 1 ...)`. It looks correct. It is not. `CROSS APPLY` behaves like an inner join: when the sub-query returns no row, the outer row disappears. A work order whose status has no matching synonym row (a site-level synonym that exists only for another site, a synonym deleted years ago, a status written by an integration that bypassed validation) is not in scope, not excluded and not rejected. It is simply gone, from the extract *and* from the ledger, so every equation still closes.

That is how 200 work orders vanished in the opening story, and why a duplicate batch of exactly the same size made the counts look perfect.

### 4.1 Corrected bucket view (SQL SERVER)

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

Two design choices matter:

- **`UNMAPPED-STATUS` is tested first**, even before the history flag. An unmapped status is a data defect wherever it sits, and you want to see all of them, including on history. The data owner then writes a rule (map it, or exclude it explicitly), and the bucket empties.
- The second `CROSS APPLY` is safe: it computes a single value from columns that always exist, so it always returns exactly one row.
- `TOP 1` with a tie-break never multiplies rows. A plain `LEFT JOIN` to `SYNONYMDOMAIN` would: a label defined at both organisation and site level returns two rows, and the work order is counted twice. Run the scope episode's conflict query to make sure no level holds two meanings for one label.

### 4.2 Two gates that make the bug impossible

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

Gate B is the general lesson: **the ledger's source total must be counted from the raw table, never from the view that applies the rules.** If the total comes from the same query as the buckets, any record the query loses is lost from both sides of the equation.

### 4.3 The same fix for purchase orders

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
JOIN dbo.poline pl
  ON pl.ponum = p.ponum AND pl.siteid = p.siteid AND pl.revisionnum = p.revisionnum
WHERE p.historyflag = 0
  AND (st.maxvalue IS NULL OR st.maxvalue NOT IN ('CLOSE','CAN','REVISD'))
GROUP BY p.siteid, p.currencycode,
         CASE WHEN st.maxvalue IS NULL THEN 'UNMAPPED-STATUS' ELSE 'OPEN' END;
```

The `WHERE` clause has to admit `NULL` explicitly: `NULL NOT IN (...)` evaluates to unknown, which would drop the very rows you are trying to surface. Superseded revisions are kept out by their `REVISD` status and history flag; joining lines on `REVISIONNUM` as well stops one revision's lines being added to another's header. (`POSTATUS` has no `COMP`; check your own internal values.)

### 4.4 Translating for DB2 and ORACLE

| SQL SERVER | DB2 (LUW) | ORACLE |
|---|---|---|
| `OUTER APPLY (SELECT TOP 1 ...)` | `LEFT OUTER JOIN LATERAL (SELECT ... ORDER BY ... FETCH FIRST 1 ROW ONLY) st ON 1=1` | `OUTER APPLY (SELECT ... FETCH FIRST 1 ROW ONLY)` (12c and later) |
| `ISNULL(a,b)` | `COALESCE(a,b)` | `NVL(a,b)` or `COALESCE` |
| `HASHBYTES('SHA2_256', ...)` | `HASH(..., 2)` where available | `STANDARD_HASH(..., 'SHA256')` |
| `CONCAT_WS('|', ...)` with `COALESCE` per field | `a || '|' || b` with `COALESCE` per field | `a || '|' || b` (ORACLE treats `NULL` as empty here) |

The lateral-join syntax and hash functions vary by release and fix pack: confirm them on your own DB2 or ORACLE version before relying on them. Empty strings differ too: ORACLE stores them as `NULL`, DB2 and SQL SERVER do not. Coalesce each field to `''` before joining it into a string, on every engine.

## 5. Fingerprints: proving content, not existence

Hash the mapped fields of each record, identically on both sides, and you have its fingerprint.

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

The `COALESCE` on every field is not decoration. `CONCAT_WS` silently skips `NULL` arguments *and their separators*, so a record with no priority and fault code `F1` would hash exactly like one with priority `F1` and no fault code. Cast every field to the same type (`NVARCHAR`) on both sides as well: `HASHBYTES` over `VARCHAR` and `NVARCHAR` of the same text gives different hashes.

Most false alarms come from formatting, not data: trailing blanks, embedded line breaks, encodings and date styles. Clean those first, the same way on both sides. Fingerprint every in-scope record on small objects. On large ones, fingerprint a random 1% sample every dry run and the full set on the final rehearsal.

## 6. What a UK FM team will check on the MRI Evolution side

A generic data-migration checklist misses the objects a facilities team actually runs the business on. Add these to the catalogue.

| ID | Check | Source evidence (Maximo) | Target evidence (MRI Evolution export) | Pass |
|---|---|---|---|---|
| EV-01 | Counts per object and scope unit | Ledger closure | Export manifest row counts | Zero unexplained |
| EV-02 | Status distribution after mapping | `v_wo_bucket` joined to the status map | Task list by status | Same distribution per status, not only in total |
| EV-03 | Open PO and invoice value, by currency | Section 4.3 | PO and invoice exports | Equal to the penny, rounding rule documented |
| EV-04 | Fingerprints | Section 5 | Same expression on export | Zero mismatches or listed exceptions |
| EV-05 | Buildings and locations per target level | `LOCANCESTOR` counts per building | Building and location lists | Equal per target level |
| EV-06 | Asset placement | Expected building and location per asset | Asset export | Zero misplaced |
| FM-01 | **Open help-desk calls** at cut-over | `TICKET` rows of class `SR` not in a final status | Open helpdesk calls by status and priority | Every open call present once, with its original logged date |
| FM-02 | **Cost codes** | Open value by `GLACCOUNT` (or cost centre segment) | Open value by target cost code | Equal per cost code; no value on a default code |
| FM-03 | **SFG20 schedule coverage** | Active PMs by schedule reference, frequency and unit | PPM schedules by SFG20 reference | Same count and frequency per reference; statutory (red) schedules 100% |
| FM-04 | **Fault codes** on open work | Failure class and problem code on open work orders | Fault or problem code on open tasks | Coverage equal; nothing on a catch-all code unless agreed |
| EV-07 | Orphans and placeholders | — | Tasks attached to a stand-in building, supplier or trade | Zero |
| EV-08 | Duplicates | — | Legacy key used twice | Zero |
| EV-09 | Users can work | — | Scripted tests for help desk, engineers, planners | All passed |
| EV-10 | Reports agree | Agreed management reports | Same reports in the target | Same totals, same period |

Two of these deserve a sentence each.

**Open help-desk calls (FM-01).** In a CAFM move, open calls are first-order data: they carry the SLA clock. If a call logged on Friday arrives with Monday's date, its response and fix targets restart and your first month's SLA report flatters you. Reconcile the logged date, not only the count.

**Cost codes (FM-02).** Finance will not accept "value matches in total". Reconcile per cost code, and list every record that landed on a default code because its Maximo GL account had no mapping. That list is the financial equivalent of the unmapped-status bucket.

## 7. Evidence when you cannot query the target

MRI Evolution is normally delivered as a hosted service, and its G-Cloud 15 service definition describes a data-migration route of extract, cleanse, load into import templates, then upload and validate. You should plan on reconciling from exports, not from a database login. An export convinces an auditor if someone else can produce the same file again. Keep a manifest for every export:

| Field | Example (synthetic) |
|---|---|
| Export ID | TGT-EXP-0117 |
| Screen, list view or report | Saved task list for the migration check (its definition kept) |
| Filters | North campus only, records created before cut-over |
| Columns | The seven mapped fields fingerprinted in section 5, plus task reference and legacy key |
| Exported by, when | Named analyst, UTC timestamp |
| File and SHA-256 checksum | tgt_task_north_dr02.csv, checksum recorded |
| Rows in file | 2,192 |
| Loaded into | `stg.tgt_task`, load-log reference |

Keep the saved view itself under change control: the identical export is then one click away on every later rehearsal and on the night.

## 8. The 37-pence problem

In a synthetic dry run, open purchase-order value reconciles to within 37 pence across 1,214 lines. It is tempting to sign it off as rounding. Don't, until you know which rounding. Here, the target recalculated each line as quantity × unit cost and rounded per line, while Maximo held the line cost as entered. Thirty-seven pence is harmless; the *rule* behind it is not, because the same rule applied to a high-value framework order could move pounds, and the auditor will ask why your tolerance is not zero.

The fix is a decision, written down: either load the line cost explicitly so no recalculation happens, or document the rounding rule, recompute the source side the same way, and reconcile to 0.00 against the recomputed figure. Settle tax as well: compare net or gross, and know whether your target stores tax on the line or on the order.

## 9. The load exception register

Each load failure is logged, and stays open until one of three outcomes is recorded:

| Field | Example (synthetic) |
|---|---|
| Exception | LX-0042 |
| Run, wave, batch | Dry run 2, assets wave, batch 3 |
| Key | Site and asset number |
| Error / root cause | Asset type not found / no value map for one Maximo classification |
| Severity | Blocking, major or minor |
| Outcome | Fixed and re-loaded · moved out by a new numbered rule · defect accepted in writing |
| Owner, closed on | Named owner, date |

If the outcome is a new rule, the rule must exist and run in the following dry run, otherwise E1 stops balancing. Report exceptions to the steering group by root cause: missing value maps, reference data loaded out of order, and source data quality usually account for most of them, and the trend between dry runs is the real progress measure.

## 10. Sign-off

| Gate | Who signs | On what evidence |
|---|---|---|
| Each dry run | Migration lead | E1–E4 closed; gates A and B empty; exceptions triaged |
| Go/no-go | Data owners per object, finance, help-desk lead | EV and FM checks passed; open exceptions accepted in writing |
| Retirement | Records owner and auditor | E5 closed against the archive |

On cut-over weekend run the fast, decisive checks first: EV-01, gates A and B, EV-03, EV-07, EV-08 and FM-01. Together they run in minutes, and they are the ones that settle the go/no-go call.

## 11. Checklist

- [ ] Source totals counted from raw tables, never from rule views.
- [ ] Every status lookup uses an outer join; `UNMAPPED-STATUS` bucket exists and is empty.
- [ ] Extract and ledger read the same bucket view; totals still come from raw tables.
- [ ] Exclusion register stores keys, not counts.
- [ ] Legacy key mandatory in every import template and locked after Go-Live.
- [ ] One normalisation routine, applied to source and target before hashing.
- [ ] Rounding, tax and currency decided in writing before money is compared.
- [ ] Open help-desk calls reconciled on logged date and priority.
- [ ] Value reconciled per cost code; default-code list empty or signed off.
- [ ] SFG20 schedule coverage checked, statutory schedules at 100%.
- [ ] Every target export has a manifest row and checksum.
- [ ] Load failures logged with a root cause and a closing outcome.

## 12. Template to download: the reconciliation evidence pack

A workbook and folder layout that an auditor can open without SQL: a ledger tab per object (one row per run, scope unit, stage and bucket, with the E1 to E4 checks as formulas that turn red when an equation fails and an evidence-reference column); a check catalogue (EV-01 to EV-10, FM-01 to FM-04) with pass marks and the result per dry run; an export-manifest tab (section 7 fields, including the SHA-256 checksum); and the load-exception register (section 9) with a root-cause pivot so the trend between dry runs is visible on one page.

## Sources (public pages)

- IBM Support, end of support for Maximo Asset Management 7.6.1.x (base support ended 30 September 2025): https://www.ibm.com/support/pages/node/6570953
- IBM Documentation, Maximo 7.6.1 REST data import and export: https://www.ibm.com/docs/SSWT9A_7.6.1.2/com.ibm.mif.doc/gp_intfrmwk/rest_api/c_export_impo_data.html
- Microsoft Learn, `FROM` clause with `APPLY` (CROSS APPLY versus OUTER APPLY semantics): https://learn.microsoft.com/en-us/sql/t-sql/queries/from-transact-sql
- MRI Evolution, G-Cloud 15 service definition (import templates, upload and validate, SQL SERVER database): https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/709203/231765895062207-service-definition-document-2026-01-27-1906.pdf
- SFG20, what SFG20 is (maintenance specification, criticality colours): https://www.sfg20.co.uk/what-is-sfg20
- GOV.UK, FM Standard 002: Asset Data (data quality checks): https://www.gov.uk/government/publications/facilities-management-standards-for-govs-004-property/facilities-management-standard-002-asset-data

## Disclaimer

This article is general guidance based on public documentation and synthetic examples. SQL is illustrative: test it on a copy of your own system and confirm syntax for your database release. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice, or for decisions taken on the basis of this material. MRI Software is not affiliated with SCAITECHS LTD. IBM and Maximo are trademarks of IBM; SFG20 is a trademark of its owner.
