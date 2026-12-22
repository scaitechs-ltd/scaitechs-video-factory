# Two Years Later, the Insurer Called: Archiving the Data Left Behind and Retiring Maximo 7.6.1.x

*Maximo to MRI Evolution migration series · Flavio Negri, SCAITECHS LTD*

Two years after a cold-storage logistics operator moved from Maximo to MRI Evolution, its insurer asked for five years of inspection and maintenance history for the sprinkler systems in its three largest warehouses, before it would renew the property policy. Three of those five years lived in an archive of the old Maximo data. Two lived in MRI Evolution. The facilities manager had one week.

It took an hour. A single business view joined archived work history to current tasks on the sprinkler assets, using the legacy references that the migration had stored on every moved record. One query, one export, one covering note. The insurer renewed.

The same operator was less lucky with something else. A Maximo escalation had, for years, emailed the facilities team sixty days before each contractor's fire-safety certificate expired. Nobody had listed it as a "process". It was switched off with the rest of Maximo at the freeze, and four months later a certificate lapsed without anyone noticing.

Both stories are about the last stage of the migration: archiving everything that stayed behind, and switching Maximo off without losing either data or behaviour. This article gives the archive contents, platform options, eight build steps with SQL, how to join history to current data in reporting, and a decommissioning runbook.

All organisations and numbers are synthetic. MRI Software is not affiliated with SCAITECHS LTD.

---

## 1. Why the archive is part of the migration

Most records do not move: closed work, paid invoices, history, decommissioned assets. In the series' synthetic estate, fewer than two in a hundred work orders migrate. The other 98 still matter for audits, insurance, disputes, warranties, statutory inspection evidence and asset life-cycle decisions. The archive is where they go, and the reconciliation ledger's fifth equation proves they all arrived:

**E5: source total at freeze = archived records, each tagged with its migration bucket.**

Until E5 closes, Maximo cannot be switched off.

### 1.1 The support clock

IBM ended base support for Maximo Asset Management 7.6.1.x on 30 September 2025. The one paid year of Extended Support ended on 30 September 2026. What can remain is paid Sustained Support, up to five years; IBM's lifecycle page gives **30 September 2030** as the last date of any support. IBM's announcement lists the same eligibility conditions for both options: **7.6.1.3 or later**, a current subscription and an upgrade roadmap. Sustained Support offers usage help and existing fixes, with no new defect or security fixes. Confirm your own terms with IBM. For retirement planning the point is simple: an old Maximo kept running "just in case" is an unsupported application stack, and a read-only copy is not an archive strategy.

## 2. What goes into the archive

| Object family | Typical Maximo tables | Why keep it |
|---|---|---|
| Work history | `WORKORDER`, `WOSTATUS`, `LABTRANS`, `MATUSETRANS`, `TOOLTRANS`, `FAILUREREPORT`, `WORKLOG`, `LONGDESCRIPTION` | Compliance evidence, asset and cost history |
| Help-desk history | `TICKET` (SR), `TKSTATUS`, `WORKLOG` | Service-level disputes, complaint evidence |
| Assets and locations | `ASSET`, `ASSETSPEC`, `ASSETSTATUS`, `LOCATIONS`, `LOCHIERARCHY`, `LOCANCESTOR` | Life-cycle and disposal evidence |
| Planned maintenance | `PM`, `JOBPLAN`, `JOBTASK`, `ROUTES` | Proof that maintenance was planned |
| Meters | `METER`, `ASSETMETER`, `MEASUREMENT`, `METERREADING` | Usage and condition history |
| Purchasing and finance | `PO`, `POLINE`, `MATRECTRANS`, `SERVRECTRANS`, `INVOICE`, `INVOICELINE`, `GLACCOUNT` | Financial audit trail |
| Inventory | `INVENTORY`, `INVBALANCES`, `INVTRANS` | Stock valuation history |
| Contracts and suppliers | `CONTRACT`, `CONTRACTLINE`, `COMPANIES` | Warranty and dispute evidence |
| Metadata | `MAXOBJECT`, `MAXATTRIBUTE`, `SYNONYMDOMAIN`, `ALNDOMAIN`, `CLASSSTRUCTURE`, `CLASSSPEC`, `FAILURELIST`, `FAILURECODE` | The meaning of every code |
| Attachments | `DOCLINKS`, `DOCINFO` and the files they point to | Certificates, photos, reports |
| Audit | Status-history tables, `A_*` audit tables where enabled | Who changed what, when |

Start from the database catalogue, not from this list: installations hold custom objects. And include the **metadata**: an archived status code without its synonym-domain row is a number nobody can read in five years.

**Personal data.** Labour transactions, person records and free text contain personal data. Under UK GDPR's storage-limitation principle, keep it no longer than necessary; agree retention per object family with your records manager, and minimise or pseudonymise where history does not need names.

A retention schedule written that way looks like this (synthetic; the periods are yours to set with your records manager and legal advice):

| Object family | Relative retention | Reason written next to it |
|---|---|---|
| Statutory inspection evidence (fire, water hygiene, lifting, pressure) | Longest | Insurers and regulators ask years later |
| Purchasing and finance | At least the period finance and auditors require | Financial audit trail |
| Asset and location history | Life of the asset plus a margin | Disposal, warranty and life-cycle decisions |
| Help-desk history | A few years | Service-level disputes and complaints |
| Labour records with names | Shortest; pseudonymise after | Storage limitation; history rarely needs the name |

## 3. Platform options

| Option | Fits | Watch-outs |
|---|---|---|
| Read-only SQL SERVER or Azure SQL database | Moderate volumes; SQL skills in house; reports reused easily | Always-on cost grows with size |
| Lakehouse (Delta or Parquet on object storage) or Microsoft Fabric | Large volumes; an existing data platform; open formats | Retention and legal hold must be built |
| Read-only copy of Maximo 7.6.1.x | A short bridge only | Old application stack to patch; licence dependency; not designed for retention |
| Commercial application-retirement product | Strict regulatory retention; many systems to retire | Licence; proprietary format |

If your organisation already runs a data platform, archive there; if not, a plain read-only database is usually enough. The architecture episode's advice applies: do not let the archive platform sit on the migration's critical path.

## 4. Building the archive in eight steps

### Step 1: freeze Maximo

After the final cut-over, make Maximo read-only: remove update rights from every security group except a small break-glass group, and disable cron tasks, escalations and integrations. Record the freeze time. Prove nothing changed afterwards:

```sql
SELECT 'FREEZE' AS result_set, 'WORKORDER' AS object_name, MAX(changedate) AS last_change FROM workorder
UNION ALL SELECT 'FREEZE', 'ASSET',   MAX(changedate) FROM asset
UNION ALL SELECT 'FREEZE', 'PO',      MAX(changedate) FROM po
UNION ALL SELECT 'FREEZE', 'TICKET',  MAX(changedate) FROM ticket;
```

Run it at freeze and again before sign-off; the results must be identical. Tables without `CHANGEDATE` are compared by row count and checksum.

**Before** disabling escalations and cron tasks, list them, and ask of each one: *what did this do for a person?*

```sql
SELECT 'ESCALATIONS' AS result_set, e.escalation, e.objectname, e.condition, e.schedule, e.active
FROM escalation e
WHERE e.active = 1
ORDER BY e.objectname;

SELECT 'CRON TASKS' AS result_set, c.crontaskname, c.instancename, c.schedule, c.active
FROM crontaskinstance c
WHERE c.active = 1;
```

The escalations that matter most are the ones that tell a person something. List them with their notification templates and recipients:

```sql
SELECT 'NOTIFYING ESCALATIONS' AS result_set, e.escalation, e.objectname, e.condition,
       n.escpointnum, n.templateid, ct.description AS template, st.type AS send_to_type, st.sendtovalue
FROM escalation e
JOIN escnotification n ON n.escalation = e.escalation
LEFT JOIN commtemplate ct ON ct.templateid = n.templateid
LEFT JOIN commtmpltsendto st ON st.templateid = n.templateid
WHERE e.active = 1
ORDER BY e.objectname, e.escalation;
```

Confirm the notification and recipient table names on your release; escalations can also act through actions and automation scripts, so read the escalation points of any row whose purpose is unclear.

The certificate-expiry email in the opening story would have been on the first list. Every escalation that notified a person needs a replacement in MRI Evolution or a documented decision to drop it, signed by the person it used to notify.

### Step 2: inventory and export

```sql
-- SQL SERVER: every user table with its row count, largest first
SELECT s.name AS schema_name, t.name AS table_name, SUM(p.rows) AS row_count
FROM sys.tables t
JOIN sys.schemas s ON s.schema_id = t.schema_id
JOIN sys.partitions p ON p.object_id = t.object_id AND p.index_id IN (0, 1)
GROUP BY s.name, t.name
ORDER BY row_count DESC;

-- Cross-check against Maximo's own metadata, custom objects first
SELECT objectname, entityname, userdefined
FROM maxobject
WHERE persistent = 1
ORDER BY userdefined DESC, objectname;
```

On DB2 use `SYSCAT.TABLES`; on ORACLE `ALL_TABLES`. Catalogue row counts are estimates; use `COUNT(*)` for evidence.

### Step 3: land raw exports unchanged, with checksums

Land every export as delivered (Parquet or CSV), never edited, and record a manifest:

```sql
CREATE TABLE archive.landing_manifest (
  table_name   varchar(64)  NOT NULL,
  file_name    varchar(260) NOT NULL,
  row_count    bigint       NOT NULL,
  file_bytes   bigint       NOT NULL,
  sha256       char(64)     NOT NULL,
  exported_utc datetime2    NOT NULL,
  freeze_utc   datetime2    NOT NULL,
  CONSTRAINT pk_landing PRIMARY KEY (table_name, file_name));
```

The raw zone is your evidence that the archive holds what Maximo held. Store the database backup's encryption keys and passwords in your organisation's key vault, with named custodians; an encrypted backup nobody can open is not a backup.

### Step 4: conformed tables with bucket tags

```sql
SELECT w.*,
       COALESCE(b.bucket, 'NOT-CLASSIFIED')                         AS migration_bucket,
       CASE WHEN b.bucket = 'IN-SCOPE' THEN CONCAT(w.siteid, '|', w.wonum) END AS mri_legacy_ref,
       @freeze_utc                                                  AS archive_as_at
INTO archive.workorder
FROM raw.workorder w
LEFT JOIN recon.v_wo_bucket_final b ON b.siteid = w.siteid AND b.wonum = w.wonum;
```

`recon.v_wo_bucket_final` is the bucket view as it stood at cut-over (built with an outer join and an unmapped bucket, as in the reconciliation episode), extended with the rejected and load-exception buckets **and with work-order tasks**. The reconciliation view filters `ISTASK = 0`, so without that extension every task row would land here as `NOT-CLASSIFIED`; tasks take their parent's bucket. Any `NOT-CLASSIFIED` row means E5 does not close. `mri_legacy_ref` uses the same `SITEID|WONUM` format as the legacy reference stored in MRI Evolution, so history and current data join without guesswork.

### Step 5: business views

```sql
CREATE VIEW archive.v_work_history AS
SELECT w.siteid, w.wonum, w.description, w.worktype, w.location, w.assetnum,
       w.status AS status_code, st.description AS status_meaning, st.maxvalue AS internal_status,
       w.reportdate, w.actstart, w.actfinish,
       COALESCE(w.actlabcost,0) + COALESCE(w.actmatcost,0)
     + COALESCE(w.actservcost,0) + COALESCE(w.acttoolcost,0) AS actual_cost,
       w.migration_bucket, w.mri_legacy_ref
FROM archive.workorder w
OUTER APPLY (SELECT TOP 1 sd.description, sd.maxvalue
             FROM archive.synonymdomain sd
             WHERE sd.domainid = 'WOSTATUS' AND sd.value = w.status
               AND (sd.siteid = w.siteid OR sd.siteid IS NULL)
               AND (sd.orgid  = w.orgid  OR sd.orgid  IS NULL)
             ORDER BY CASE WHEN sd.siteid IS NOT NULL THEN 0
                           WHEN sd.orgid  IS NOT NULL THEN 1 ELSE 2 END,
                      sd.synonymdomainid) st      -- deterministic tie-break, as in reconciliation
WHERE w.istask = 0;
```

The `OUTER APPLY ... TOP 1` picks the most specific synonym and never drops or duplicates a row; a plain join to `SYNONYMDOMAIN` can do both. Wrap each cost column in `COALESCE`: one `NULL` makes the whole sum `NULL`.

Publish a handful of views people actually ask for: work history per asset, inspection history per statutory regime, purchase history per supplier, help-desk history per building.

### Step 6: attachments manifest

```sql
SELECT 'ATTACHMENTS' AS result_set, dl.ownertable, dl.ownerid, di.document, di.urlname,
       CASE WHEN f.file_path IS NULL THEN 'MISSING FILE' ELSE 'OK' END AS file_status
FROM doclinks dl
JOIN docinfo di ON di.docinfoid = dl.docinfoid
LEFT JOIN archive.file_inventory f ON f.file_path = di.urlname;
```

`archive.file_inventory` is a listing of the file store (path, size, checksum) taken at freeze. Copy the files into the archive's object storage, record their checksums, and keep the manifest. Missing files are recorded, not hidden: they were missing in Maximo too.

### Step 7: close E5 and sign off

```sql
WITH landed AS (                      -- a table may arrive in several files
  SELECT table_name, SUM(row_count) AS landed
  FROM archive.landing_manifest GROUP BY table_name),
archived AS (
  SELECT 'WORKORDER' AS table_name, COUNT(*) AS archived,
         SUM(CASE WHEN migration_bucket = 'NOT-CLASSIFIED' THEN 1 ELSE 0 END) AS not_classified
  FROM archive.workorder)
SELECT 'E5' AS result_set, l.table_name, l.landed, a.archived, a.not_classified,
       l.landed - COALESCE(a.archived, 0) AS unexplained
FROM landed l
LEFT JOIN archived a ON a.table_name = l.table_name
WHERE l.table_name = 'WORKORDER'
  AND (a.archived IS NULL OR l.landed <> a.archived OR a.not_classified > 0);   -- expected: no rows
```

Repeat per object family. The records owner and, where relevant, the auditor sign E5 together with the evidence pack.

### Step 8: retention, legal hold, access and audit

Record retention per object family with its legal or business driver; implement legal hold so that records under dispute cannot be deleted on schedule; grant read access by role; log every query against personal data. Review access annually.

## 5. Joining history to current data

The insurer's question needs one answer across two systems. Build it in reporting (Power BI or SQL Server Reporting Services, for example), not by copying history into MRI Evolution:

```sql
-- Archive side (before cut-over) and current side (MRI Evolution export, after cut-over)
SELECT 'ARCHIVE' AS source,
       CONCAT(h.siteid, '|', h.assetnum) AS asset_ref,      -- same format as the MRI legacy reference
       CONCAT(h.siteid, '|', h.wonum)    AS job_ref,
       h.actfinish AS completed_on, h.status_meaning AS outcome
FROM archive.v_work_history h
WHERE EXISTS (SELECT 1 FROM archive.asset a           -- asset numbers are unique per site only
              JOIN map.sprinkler_classes c ON c.classstructureid = a.classstructureid
              WHERE a.siteid = h.siteid AND a.assetnum = h.assetnum)
  AND h.actfinish < @cutover_utc
UNION ALL
SELECT 'MRI EVOLUTION', t.asset_legacy_ref, t.task_ref, t.completed_on, t.status
FROM stg.tgt_task_export t
WHERE t.asset_type IN (SELECT target_value FROM map.value_map WHERE list_name = 'CLASS_TO_ASSETTYPE' AND source_value IN (SELECT classstructureid FROM map.sprinkler_classes))
  AND t.completed_on >= @cutover_utc
ORDER BY completed_on;
```

Draw a visible **cut-over line** on every report that spans both sides, with a footnote naming both sources. A report that silently blends two systems will one day be challenged; a report that shows where the line is will not.

*Illustrator: a five-year timeline for one sprinkler valve set. Inspection dots on the left are grey (archive), on the right teal (MRI Evolution); a dashed vertical cut-over line separates them; a single "Export for insurer" button lights.*

## 6. The decommissioning runbook

| Step | Owner | Evidence |
|---|---|---|
| Escalations, cron tasks and integrations listed; each replaced or dropped by its recipient | Migration lead, process owners | Signed list |
| Reports re-pointed to the archive or rebuilt; report inventory closed | Report owners | Report list with new sources |
| E5 closed for every object family | Records owner | E5 results, landing manifest |
| Attachments copied and verified | Migration lead | Manifest with checksums |
| Backup encryption keys in the key vault; restore tested | Infrastructure lead | Restore test record |
| User access removed; break-glass account sealed | Security lead | Access report |
| Licence and support ended with IBM; contracts updated | Commercial lead | Termination confirmation |
| Servers and databases decommissioned after a hold period | Infrastructure lead | Decommission record |

Keep the final database backup, with its keys, for the agreed hold period after switch-off, then delete it on schedule. Retirement is the riskiest step precisely because it is the only irreversible one.

### 6.1 The bridge period

If users need the old screens for a few months after Go-Live, a read-only Maximo can serve as a bridge. Give it an end date on the day it is built, put that date in the runbook, and track who still logs in. When logins fall to zero for a month, the bridge has done its job.

## 7. Pitfalls

1. Archiving tables without their metadata, so codes become unreadable.
2. Switching off escalations without asking what they did for people (the lapsed certificate).
3. Encrypted backups whose keys left with a contractor.
4. Reports still pointing at the retired database.
5. Legacy references in a different format on each side, so history cannot be joined.
6. No legal hold, so a record under dispute is deleted on schedule.
7. Keeping old Maximo running "just in case", unsupported, for years.

## 8. Retirement checklist

- [ ] Freeze evidence captured at freeze and at sign-off.
- [ ] Escalations and cron tasks reviewed by the people they served.
- [ ] Inventory from the catalogue, cross-checked with `MAXOBJECT`.
- [ ] Raw exports landed with checksums; metadata included.
- [ ] Conformed tables carry migration bucket and `SITEID|KEY` legacy reference.
- [ ] Business views published; history-plus-current reports show the cut-over line.
- [ ] Attachments copied with checksums; missing files recorded.
- [ ] E5 closed and signed.
- [ ] Retention, legal hold and access rules live; keys in the vault; restore tested.
- [ ] Licence ended; servers decommissioned after the hold period.
- [ ] Read-only bridge (if any) has an end date in the runbook.

## 9. Template to download: the retirement pack

A workbook that becomes the evidence pack on switch-off day: a freeze tab (latest change date per object at freeze and at sign-off, side by side); the escalation and cron-task list with "what did this do for a person?", replacement in MRI Evolution and signature columns; the landing manifest and E5 result per object family; the retention schedule above with a reason per row; and the decommissioning runbook from section 6 with owner, date and evidence link per row. When every row has a name and a date, the switch-off decision can be signed.

## Sources (public pages)

- IBM Support, end of support for Maximo Asset Management 7.6.1.x (extended and sustained options; eligibility conditions, including 7.6.1.3 or later): https://www.ibm.com/support/pages/node/6570953
- IBM Community, notice of Maximo 7.6.x base and extended support end dates: https://community.ibm.com/community/user/discussion/important-update-for-ibm-maximo-users
- IBM Support, Maximo Asset Management 7.6.1.x lifecycle entry (last date for Extended or Sustained Support 30 September 2030): https://www.ibm.com/support/pages/node/6573081
- IBM Support, "IBM Sustained Support" (existing fixes; no new defect or security fixes): https://www.ibm.com/support/pages/node/7008619
- IBM Community, practitioners on work-order record management and archiving: https://community.ibm.com/community/user/discussion/wo-record-management
- IBM Documentation, Maximo 7.6.1 REST data import and export: https://www.ibm.com/docs/SSWT9A_7.6.1.2/com.ibm.mif.doc/gp_intfrmwk/rest_api/c_export_impo_data.html
- ICO, UK GDPR principle (e): storage limitation: https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/data-protection-principles/a-guide-to-the-data-protection-principles/storage-limitation/
- GOV.UK, FM Standard 002: Asset Data: https://www.gov.uk/government/publications/facilities-management-standards-for-govs-004-property/facilities-management-standard-002-asset-data

## Disclaimer

General guidance based on public documentation and synthetic examples. SQL is illustrative: test on a copy of your own system and confirm table names and syntax for your release. Retention periods depend on your legal and contractual obligations; take advice from your records manager. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice, or for decisions taken on the basis of this material. MRI Software is not affiliated with SCAITECHS LTD. IBM and Maximo are trademarks of IBM.
