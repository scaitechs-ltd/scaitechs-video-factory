---
title: After the Move to MRI Evolution: Archive the Data and Retire Maximo
lead: Switch Maximo off without losing its history or the quiet jobs it did for people. You get the content of the archive, the platform options, eight build steps with SQL, and a list of steps for the final switch-off.
theme: evolution
photo: factory
---
## The Archive Answers Questions Years Later

:::case
{"title":"One Hour Instead of One Week","what":"Two years after the move, an insurer asked one team for five years of sprinkler inspections at its three largest buildings. The team had one week. It took one hour.","why":"Three of the years were in the Maximo archive and two in MRI Evolution. Every moved record had kept its Maximo reference.","fix":"One view joined both sides: one query, one export, one covering note. The insurer renewed the policy."}
:::

:::case
{"title":"The Email That Stopped","what":"In the same team, a contractor's fire-safety certificate expired, and nobody noticed.","why":"A Maximo escalation (an automatic rule) had sent an email sixty days before each expiry. It was switched off with the rest of Maximo, four months earlier. Nobody had listed it as a process.","fix":"The lesson: before the switch-off, list every escalation and ask what it did for a person."}
:::

In the example estate of this series, fewer than two in a hundred work orders migrate. The others still matter for audits, insurance, disputes, warranties and inspection evidence. One equation from the [reconciliation ledger](/insights-maximo-to-mri-evolution-guide-04-reconciliation) proves that they are all safe:

**E5: source total at the freeze = archived records, each tagged with its migration bucket.**

:::fig stack
{"title":"Every Record Reaches the Archive With a Tag","alt":"Four groups of Maximo records all go into the archive: migrated records as they were at cut-over, records excluded by a rule, rejected records and load exceptions. When each one is there with its tag, equation E5 closes and Maximo can be switched off.","layers":[["circle-check","Migrated, as at cut-over","green"],["filter","Excluded by a rule","purple"],["circle-x","Rejected, with a reason","coral"],["bug","Load exceptions","yellow"]],"out":["archive","E5 closes","All records are archived and tagged"]}
:::

:::warn
**Do not switch Maximo off until E5 closes.** The archive also needs a copy of the migrated records as they were at cut-over, not only the excluded ones.
:::

### IBM Support Sets the Clock

Base support for Maximo 7.6.1.x ended on 30 September 2025. The paid year of Extended Support ended on 30 September 2026. With a Maximo Application Suite licence, dual support can apply until 30 April 2027. For perpetual licences traded up to the suite, the right to use 7.6 also ends that day. Otherwise, only paid Sustained Support can remain, and IBM gives **30 September 2030** as the last date of any support.

It covers usage help and existing fixes, with no new defect or security fixes. IBM lists the same conditions for both paid options: **7.6.1.3 or later**, a current subscription and an upgrade roadmap. Confirm your own terms with IBM. An old Maximo kept “just in case” is an unsupported system, not an archive.

## Archive the Meaning, Not Only the Rows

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

Start from the database catalogue, not from this list, because most installations have custom objects.

:::warn
**Include the metadata.** In five years, a status code without its `SYNONYMDOMAIN` row is a value that nobody can read.
:::

### Set a Retention Period for Each Family

Labour records and free text contain personal data. Under UK GDPR, keep it no longer than necessary. Remove or replace names where history does not need them. This is an example of a schedule. Set your own periods with your records manager and legal advice.

| Object family | Relative retention | Reason written next to it |
|---|---|---|
| Statutory inspection evidence (fire, water hygiene, lifting, pressure) | Longest | Insurers and regulators ask years later |
| Purchasing and finance | At least the period finance and auditors require | Financial audit trail |
| Asset and location history | Life of the asset plus a margin | Disposal, warranty and life-cycle decisions |
| Help-desk history | A few years | Service-level disputes and complaints |
| Labour records with names | Shortest; pseudonymise after | Storage limitation; history rarely needs the name |

## Choose a Platform That Fits What You Have

:::fig columns
{"title":"Four Places to Keep the History","alt":"Four archive options. A read-only SQL SERVER or Azure SQL database fits moderate volumes and SQL skills, and reports are easy to reuse, but cost grows with size. A lakehouse or Microsoft Fabric fits large volumes and an existing platform with open formats, but retention and legal hold must be built. A read-only Maximo fits only as a short bridge: old software to patch, licence dependency, not made for retention. A commercial retirement product fits strict retention rules and many systems, but has a licence cost and a proprietary format.","cols":[{"title":"Read-only SQL","icon":"database","color":"blue","fit":"Moderate volumes","points":[["y","Reports are easy to reuse"],["n","Cost grows with size"]]},{"title":"Lakehouse or Fabric","icon":"layers","color":"teal","fit":"Large volumes","points":[["y","Open formats"],["n","Build retention and legal hold"]]},{"title":"Read-only Maximo","icon":"hourglass","color":"yellow","fit":"A short bridge only","points":[["n","Old software to patch"],["n","Depends on the licence"]]},{"title":"Retirement product","icon":"archive","color":"purple","fit":"Strict retention rules","points":[["y","Good for many systems"],["n","Licence, own format"]]}]}
:::

If you already run a data platform, archive there. If not, a plain read-only database is usually enough. Build the archive alongside the migration, so that it is checked before the licence ends. Do not let the archive platform [delay the migration](/insights-maximo-to-mri-evolution-guide-03-architecture-costs).

## Build the Archive in Eight Steps

:::fig steps
{"title":"From Freeze to Protected Archive","alt":"Eight steps: freeze Maximo, make the inventory, land raw exports with checksums, tag each record with its bucket, publish business views, check attachments, close equation E5 and sign, and set retention and access. Step seven is critical, because Maximo cannot be switched off before it.","items":[["lock","Freeze Maximo"],["clipboard-list","Make the inventory"],["download","Land raw exports"],["award","Tag each record"],["eye","Publish views"],["file-text","Check attachments"],["scale","Close E5 and sign"],["shield-check","Set retention, access"]],"hot":6,"hotlabel":"Before switch-off","cols":4}
:::

### Freeze Maximo and List What It Did for People

After the final cut-over, make Maximo read-only. Remove update rights from every security group, except a small emergency group. Disable cron tasks (scheduled jobs), escalations and integrations. Record the time, then prove that nothing changed:

```sql
SELECT 'FREEZE' AS result_set, 'WORKORDER' AS object_name, MAX(changedate) AS last_change FROM workorder
UNION ALL SELECT 'FREEZE', 'ASSET',   MAX(changedate) FROM asset
UNION ALL SELECT 'FREEZE', 'PO',      MAX(changedate) FROM po
UNION ALL SELECT 'FREEZE', 'TICKET',  MAX(changedate) FROM ticket;
```

Run it at the freeze and again before sign-off. The results must be identical. Compare row counts too, because a change date does not show deleted rows. For tables without `CHANGEDATE`, compare the row count and a checksum.

**Before** you disable escalations and cron tasks, list them. Ask of each one: *what did this do for a person?*

```sql
SELECT 'ESCALATIONS' AS result_set, e.escalation, e.objectname, e.condition, e.schedule, e.active
FROM escalation e
WHERE e.active = 1
ORDER BY e.objectname;

SELECT 'CRON TASKS' AS result_set, c.crontaskname, c.instancename, c.schedule, c.active
FROM crontaskinstance c
WHERE c.active = 1;
```

The most important ones tell a person something. This query shows their message templates and recipients:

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

Confirm the table names on your release. Escalations can also act through actions and automation scripts, so read the details of any row that is not clear.

Every escalation that notified a person needs a replacement in MRI Evolution, or a written decision to drop it. The person who received the message signs that decision.

### Make the Inventory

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

On DB2, use `SYSCAT.TABLES`. On ORACLE, use `ALL_TABLES`. The row counts in a catalogue are estimates, so use `COUNT(*)` for evidence.

### Land the Raw Exports Unchanged

Keep every export as delivered, in Parquet or CSV format. Never edit it. Record a manifest:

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

Together with the row counts taken at the freeze, this raw zone shows that the archive holds what Maximo held. Retention is the only exception to “never edit it”: when a period ends, remove the expired records from the raw files too, unless a legal hold applies, and record it in the manifest.

:::warn
**Keep the keys of the backup.** Store encryption keys and passwords in your organisation's key vault, with named people responsible. An encrypted backup that nobody can open is not a backup.
:::

### Tag Each Record With Its Bucket

```sql
SELECT w.*,
       COALESCE(b.bucket, 'NOT-CLASSIFIED')                         AS migration_bucket,
       CASE WHEN b.bucket = 'IN-SCOPE' THEN CONCAT(w.siteid, '|', w.wonum) END AS mri_legacy_ref,
       @freeze_utc                                                  AS archive_as_at
INTO archive.workorder
FROM raw.workorder w
LEFT JOIN recon.v_wo_bucket_final b ON b.siteid = w.siteid AND b.wonum = w.wonum;
```

`recon.v_wo_bucket_final` is the bucket view at cut-over, with the buckets for rejected records and load exceptions added. It must also include **work order tasks**. The reconciliation view leaves them out (`ISTASK = 0`), so here each task takes the bucket of its parent. Any `NOT-CLASSIFIED` row means that E5 does not close.

`mri_legacy_ref` has the same `SITEID|WONUM` format as the reference in MRI Evolution. History and current data can then be joined without guessing.

### Publish the Views That People Ask For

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

`OUTER APPLY` with `TOP 1` takes the most specific synonym, and never drops or repeats a row. A plain join can do both. Keep `COALESCE` around each cost, because one `NULL` makes the whole sum `NULL`.

A few views are enough: work history for each asset, inspections for each statutory area, purchases for each supplier, and calls for each building.

### Check the Attachments

```sql
SELECT 'ATTACHMENTS' AS result_set, dl.ownertable, dl.ownerid, di.document, di.urlname,
       CASE WHEN f.file_path IS NULL THEN 'MISSING FILE' ELSE 'OK' END AS file_status
FROM doclinks dl
JOIN docinfo di ON di.docinfoid = dl.docinfoid
LEFT JOIN archive.file_inventory f ON f.file_path = di.urlname;
```

`archive.file_inventory` lists the file store at the freeze: path, size and checksum. Copy the files into the archive storage and keep the manifest. A row can also show as missing because it is a web link or its path is written differently. Open those documents in Maximo before you decide. Record the files that are truly missing, do not hide them.

### Close E5 and Sign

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

This query cannot see rows, or whole tables, that never left Maximo. For every table in the inventory, compare the landed rows with the `COUNT(*)` taken in Maximo at the freeze too. Repeat both checks for each object family. The records owner signs E5 with the evidence pack, and the auditor signs too where relevant.

### Protect the Archive

Record the retention period of each family with its legal or business reason. Add a legal hold, so that a record in a dispute cannot be deleted on schedule. Give read access by role, and log every query on personal data. Review access every year.

## Join History and Current Data in Reports

Do not copy history into MRI Evolution. Join the two sides in your reporting tool, for example Power BI or SQL Server Reporting Services.

:::fig flow
{"title":"One Answer From Two Systems","alt":"Two sources feed one report. The archive holds work history before cut-over. MRI Evolution exports hold tasks after cut-over. Both use the same reference, site and asset number. The report shows both with a visible cut-over line and names both sources.","groups":[{"title":"Two sources","icon":"database","color":"blue","items":[["archive","Archive: before cut-over"],["cloud","MRI Evolution: after"]]},{"title":"One key","icon":"key","color":"purple","items":[["map-pin","Site and asset number"],["git-merge","Same format on both sides"]]},{"title":"One report","icon":"chart-line","color":"green","items":[["minus","Visible cut-over line"],["file-text","Both sources named"]]}]}
:::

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
  AND h.actfinish < @cutover_local   -- same moment, in the time zone of the Maximo server
UNION ALL
SELECT 'MRI EVOLUTION', t.asset_legacy_ref, t.task_ref, t.completed_on, t.status
FROM stg.tgt_task_export t
WHERE t.asset_type IN (SELECT target_value FROM map.value_map WHERE list_name = 'CLASS_TO_ASSETTYPE' AND source_value IN (SELECT classstructureid FROM map.sprinkler_classes))
  AND t.completed_on >= @cutover_utc     -- use the time zone of your MRI Evolution export
ORDER BY completed_on;
```

Draw a visible **cut-over line** on every report that covers both sides, with a note that names both sources. One day, somebody will challenge a report that mixes two systems silently.

## Switch Maximo Off in a Controlled Order

| Step | Owner | Evidence |
|---|---|---|
| Escalations, cron tasks and integrations listed; each replaced or dropped by its recipient | Migration lead, process owners | Signed list |
| Reports re-pointed to the archive or rebuilt; report inventory closed | Report owners | Report list with new sources |
| E5 closed for every object family | Records owner | Freeze counts, E5 results, landing manifest |
| Attachments copied and verified | Migration lead | Manifest with checksums |
| Backup encryption keys in the key vault; restore tested | Infrastructure lead | Restore test record |
| User access removed; break-glass account sealed | Security lead | Access report |
| Rights to keep or restore Maximo and its database software after the end date confirmed in writing by IBM; then licence and support ended, contracts updated | Commercial lead | Termination confirmation |
| Servers and databases decommissioned after a hold period | Infrastructure lead | Decommission record |

Integrations and certificates retire with the servers. Give notice on licence and support contracts in time. Keep the final backup and its keys for the agreed hold period, then delete it on schedule. Retirement is the riskiest step, because it is the only one that you cannot undo.

### Give a Bridge an End Date

Some users may need the old screens for a few months. A read-only Maximo can serve them.

:::fig chain
{"title":"A Bridge Is Not a Home","alt":"Four boxes for a temporary read-only Maximo: set the end date on the day you build it, write it in the plan, track who still logs in, and close the bridge when nobody has logged in for a month.","items":[["calendar","Set the end date","on the first day"],["file-text","Write it down","in the switch-off plan"],["users","Track logins","who still needs it?"],["circle-check","Close it","no logins for a month"]],"key":0}
:::

## Check These Before You Switch Off

:::checklist
{"items":[["lock","The freeze check gives the same result at the freeze and at sign-off"],["bell","People who received automatic messages have reviewed each escalation and cron task"],["clipboard-list","The inventory comes from the catalogue and agrees with `MAXOBJECT`"],["download","Raw exports match the freeze row counts, have checksums, and include the metadata"],["key","Records carry their bucket and a reference in the same format on both sides"],["chart-line","Reports no longer use the old database, and show the cut-over line"],["file-text","Attachments are copied, and missing files are recorded"],["scale","E5 is closed and signed for every object family"],["shield-check","Retention, legal hold and access rules are active"],["archive","The backup keys are in the vault, and a restore was tested"],["server","IBM confirmed in writing what you may still keep or restore, the licence has ended, and servers go after the hold period"],["calendar","Any read-only bridge has an end date"]]}
:::

:::tip
Keep one retirement workbook with the freeze results, the escalation list, the E5 results, the retention periods and the switch-off steps. When every row has a name and a date, the decision can be signed.
:::

For more detail, read [keeping access to unmigrated data](/insights-evo-unmigrated-data-access) and [decommissioning Maximo](/insights-evo-maximo-decommission-access).

## Sources

- [IBM Support, end of support for Maximo Asset Management 7.6.1.x](https://www.ibm.com/support/pages/node/6570953)
- [IBM Community, end dates of base and extended support for Maximo 7.6.x](https://community.ibm.com/community/user/discussion/important-update-for-ibm-maximo-users)
- [IBM Support, lifecycle entry for Maximo Asset Management 7.6.1.x](https://www.ibm.com/support/pages/node/6573081)
- [IBM Support, IBM Sustained Support](https://www.ibm.com/support/pages/node/7008619)
- [IBM Community, work order record management and archiving](https://community.ibm.com/community/user/discussion/wo-record-management)
- [IBM Documentation, Maximo 7.6.1 REST data import and export](https://www.ibm.com/docs/SSWT9A_7.6.1.2/com.ibm.mif.doc/gp_intfrmwk/rest_api/c_export_impo_data.html)
- [ICO, UK GDPR principle (e): storage limitation](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/data-protection-principles/a-guide-to-the-data-protection-principles/storage-limitation/)
- [GOV.UK, Facilities Management Standard 002: Asset Data](https://www.gov.uk/government/publications/facilities-management-standards-for-govs-004-property/facilities-management-standard-002-asset-data)
