---
title: Maximo to MRI Evolution: Scope Rules You Can Prove
lead: Decide which Maximo records stay behind, without losing live work by mistake. You will learn to write rules that a business owner can sign, run exactly the version they approved, and show any auditor where a record went.
theme: evolution
photo: network
---
## A Status Called Done Can Still Be Live Work

:::case
{"title":"Nine Hundred Jobs Almost Disappeared","what":"A scope rule said: exclude work orders with status DONE, CLOSED or CANCELLED. Everyone signed. It would have left 900 live jobs behind, across 140 sites.","why":"Years earlier, a team had created DONE as a label for the internal status `INPRG` (in progress). The engineer had finished, but the invoice and the quality check were still open.","fix":"An analyst ran the rule twice, on the label and on the internal value. The counts differed by 900, three weeks before the first dry run."}
:::

Maximo lets every organisation rename its statuses. The table `SYNONYMDOMAIN` holds the label that users see (`VALUE`) and the internal value behind it (`MAXVALUE`). Maximo's own logic runs on the internal value.

:::fig chain
{"title":"Follow the Label to Its Real Meaning","alt":"A chain of four boxes. The user sees the label DONE. The table SYNONYMDOMAIN translates it. The internal value is INPRG, in progress. The scope decision is therefore that the work order moves. A rule on the label would leave 900 live jobs behind.","items":[["eye","DONE","what users see"],["table","SYNONYMDOMAIN","translates the label"],["key","INPRG","what Maximo means"],["circle-check","It moves","still live work"]],"key":2,"good":"**Rule on the internal value.** Live work moves.","bad":"**Rule on the label.** 900 live jobs stay behind."}
:::

Synonyms can be global, or defined for one organisation or one site. The same label can therefore mean different things in different places. A record can also hold a label with no synonym row at all, for example after an old integration or a bulk load. Three rules follow:

1. **Write every scope rule on the internal value**, never on the label.
2. **Use the most specific synonym** for each record: site first, then organisation, then global.
3. **Never let a lookup drop a record.** A status with no synonym goes to a visible “unmapped” bucket. The first check below lists labels with conflicting meanings.

Run both of these checks before you write a rule:

```sql
-- Values whose displayed text has more than one internal meaning (must be empty, or explained)
SELECT domainid, value, COUNT(DISTINCT maxvalue) AS meanings,
       STRING_AGG(CONCAT(COALESCE(orgid,'*'), '/', COALESCE(siteid,'*'),
                         '=', maxvalue), '; ') AS where_defined
FROM src.synonymdomain
WHERE domainid IN ('WOSTATUS','POSTATUS','SRSTATUS','LOCASSETSTATUS',
                   'PMSTATUS','IVSTATUS','ITEMSTATUS')
GROUP BY domainid, value
HAVING COUNT(DISTINCT maxvalue) > 1;

-- Status values used on records but with no synonym row at all.
-- A synonym that exists only for another site is not found here; the view below finds it.
SELECT 'WORKORDER' AS object_name, w.status, COUNT(*) AS records
FROM src.workorder w
WHERE NOT EXISTS (SELECT 1 FROM src.synonymdomain s
                  WHERE s.domainid = 'WOSTATUS' AND s.value = w.status)
GROUP BY w.status;
```

Then run your draft rule on the label and on the internal value, and compare the counts for each site. Look hard at statuses that sound finished: *waiting for invoice*, *waiting for parts*, *works complete pending certificate*. The internal value of each one decides whether the record moves.

## Write Each Rule Once for the Owner and Once for the Database

A scope rule has two halves. The business statement is what a data owner signs. The predicate is the SQL condition that does the same thing. They must never drift apart.

| Object | Business statement (signed by) | Predicate on internal values |
|---|---|---|
| Work orders | Finished, closed, cancelled or historic work stays behind (maintenance data owner) | `istask = 0 AND (maxvalue IN ('COMP','CLOSE','CAN') OR historyflag = 1)` |
| Work-order tasks | Tasks follow their parent; never judged alone | `istask = 1` and parent in the excluded keys |
| Help-desk calls | Resolved and closed calls stay behind; open calls move (help-desk lead) | `class = 'SR' AND (maxvalue IN ('RESOLVED','CLOSED') OR historyflag = 1)` on `SRSTATUS` |
| Assets | Decommissioned assets stay behind (estates data owner) | `maxvalue = 'DECOMMISSIONED'` on `LOCASSETSTATUS` |
| PM schedules | Inactive and draft PMs stay behind (planning lead) | `maxvalue IN ('INACTIVE','DRAFT')` on `PMSTATUS` |
| Purchase orders | Closed, cancelled and superseded revisions stay behind (finance) | `maxvalue IN ('CLOSE','CAN','REVISD')` on `POSTATUS`; check the values on your release |
| Invoices | Paid and cancelled invoices stay behind (finance) | `maxvalue IN ('PAID','CANCEL')` on `IVSTATUS` |
| Items | Obsolete items with zero balance and no reference stay behind (stores lead) | `maxvalue IN ('OBSOLETE','PENDOBS')` and zero balance and unreferenced |

:::warn
**Write every rule in the same direction.** Each row above says what *stays behind*. If you mix “keep” rules with “leave” rules, a record can be caught by neither, and nobody notices. The only “include” rules allowed are numbered tie-breaks, with a name that starts with `INC-`.
:::

Two statuses always need an explicit decision from an owner:

:::fig quad
{"title":"Two Decisions Nobody Should Assume","alt":"Two statuses that need an owner. COMP, completed but not closed: some organisations still invoice or check this work, others treat it as history. RESOLVED help-desk calls: if contracts measure service levels to closure, resolved calls move.","items":[["clipboard-check","COMP: completed, not closed","Is it history, or still to invoice and check?","blue"],["headphones","RESOLVED: call not confirmed","If contracts measure to closure, it moves","coral"]]}
:::

## Look Up the Status Without Losing a Row

This view finds the most specific synonym and marks each record as mapped or unmapped.

```sql
CREATE OR ALTER VIEW stg.v_wo_status AS
SELECT w.workorderid, w.siteid, w.wonum, w.istask, w.parent, w.historyflag, w.status,
       st.maxvalue,
       CASE WHEN st.maxvalue IS NULL THEN 'UNMAPPED' ELSE 'MAPPED' END AS status_resolution
FROM src.workorder w
OUTER APPLY (SELECT TOP 1 s.maxvalue
             FROM src.synonymdomain s
             WHERE s.domainid = 'WOSTATUS' AND s.value = w.status
               AND (s.orgid  = w.orgid  OR s.orgid  IS NULL)
               AND (s.siteid = w.siteid OR s.siteid IS NULL)
             ORDER BY CASE WHEN s.siteid IS NOT NULL THEN 0
                           WHEN s.orgid  IS NOT NULL THEN 1 ELSE 2 END,
                      s.synonymdomainid) st;   -- tie-break keeps the result deterministic
```

:::fig columns
{"title":"Three Ways to Look Up a Status","alt":"Comparison of three SQL lookups. OUTER APPLY with TOP 1 keeps every work order and returns one row each. CROSS APPLY or an inner join silently drops work orders without a synonym. A plain LEFT JOIN keeps them, but counts a work order twice when its label exists at two levels.","cols":[{"title":"OUTER APPLY, TOP 1","icon":"circle-check","color":"green","fit":"Use this one","points":[["y","Keeps every work order"],["y","One row for each"]]},{"title":"CROSS APPLY or inner join","icon":"circle-x","color":"red","fit":"Hides records","points":[["n","Drops rows with no synonym"],["y","No duplicates"]]},{"title":"Plain LEFT JOIN","icon":"triangle-alert","color":"yellow","fit":"Counts twice","points":[["y","Keeps every work order"],["n","Duplicates a label defined at two levels"]]}]}
:::

In an invented dry run, this exact mistake hid 200 records. The [reconciliation article](/insights-maximo-to-mri-evolution-guide-04-reconciliation) tells that story. Now the rules themselves:

```sql
-- EXC-WO-01 v1
-- Business statement: finished, closed, cancelled or historic work orders stay behind.
SELECT v.workorderid AS source_key, v.siteid, v.wonum
FROM stg.v_wo_status v
JOIN stg.scope_param p ON p.run_id = @run_id AND p.siteid = v.siteid
WHERE v.istask = 0
  AND v.status_resolution = 'MAPPED'
  AND (v.maxvalue IN ('COMP','CLOSE','CAN') OR v.historyflag = 1);

-- EXC-WO-02 v1: tasks follow their parent
SELECT t.workorderid AS source_key, t.siteid, t.wonum
FROM src.workorder t
JOIN src.workorder p ON p.wonum = t.parent AND p.siteid = t.siteid
JOIN rec.exclusion_key k ON k.run_id = @run_id AND k.rule_id = 'EXC-WO-01'
                        AND k.source_key = CAST(p.workorderid AS varchar(100))
WHERE t.istask = 1;
```

`UNMAPPED` records are neither in scope nor excluded. They go to a gate that must be empty before you accept an extract. The data owner resolves each one, with a corrected synonym or a new numbered rule.

DB2 and ORACLE accept the same logic, but not all of this SQL SERVER syntax: `TOP 1`, `STRING_AGG`, `CREATE OR ALTER VIEW` and `HASHBYTES` need equivalents. Replace `@run_id` with a host variable. On DB2, replace `OUTER APPLY` with a lateral outer join. On ORACLE, long descriptions are CLOB fields (large text), so compare them with the `DBMS_LOB` functions.

## Prove That the Signed Rule Is the Rule That Ran

Somebody “just fixes a typo” in a rule the night before cut-over. How would you know? Store the text of the rule with its hash. A hash is a code computed from the text: change one character, and the code changes completely.

:::fig steps
{"title":"A Changed Rule Stops the Run","alt":"Four steps: the owner approves the rule text, the register stores the text and its hash, each run computes the hash again and compares it, and the pipeline runs the text from the table. The third step is critical: if the hash differs, the run stops and the change returns to the owner as a new version.","items":[["handshake","Owner approves the rule"],["key","Register stores text and hash"],["git-compare","Run compares the hash"],["play","Pipeline runs the stored text"]],"hot":2,"hotlabel":"Differs? Stop"}
:::

```sql
CREATE TABLE rec.exclusion_rule (
  rule_id             varchar(20)    NOT NULL,
  rule_version        int            NOT NULL,
  object_name         varchar(30)    NOT NULL,
  business_statement  nvarchar(1000) NOT NULL,
  technical_predicate nvarchar(max)  NOT NULL,
  predicate_hash      char(64)       NOT NULL,
  cascade_to          varchar(300)   NULL,
  owner_role          varchar(100)   NOT NULL,
  approval_ref        varchar(100)   NULL,
  archive_destination varchar(100)   NOT NULL,
  CONSTRAINT pk_exclusion_rule PRIMARY KEY (rule_id, rule_version));

CREATE TABLE rec.exclusion_key (
  run_id       int           NOT NULL,
  rule_id      varchar(20)   NOT NULL,
  rule_version int           NOT NULL,
  object_name  varchar(30)   NOT NULL,
  source_key   varchar(100)  NOT NULL,
  value_amount decimal(18,2) NULL,
  CONSTRAINT pk_exclusion_key PRIMARY KEY (run_id, object_name, source_key, rule_id));

-- At run time: refuse to execute a predicate whose hash differs from the approved one
SELECT rule_id, rule_version
FROM rec.exclusion_rule
WHERE predicate_hash <> CONVERT(char(64), HASHBYTES('SHA2_256', technical_predicate), 2);
-- expected: no rows
```

:::warn
The check has value only if the pipeline executes the rule **from this table**, for example with `sp_executesql`. It proves nothing if someone pastes a copy into a script. Keep the approved hash in the signed approval too: a person who can edit the table can change the rule and its hash together.
:::

A change goes back to the owner as version 2. The mechanism is cheap and boring, and it gives an auditor evidence to test.

## Keep a Register of Keys, Not Only Counts

The exclusion register has one row for each rule version. For every run, it also stores the key of each record that the rule excluded. Without keys, “excluded” is a claim. With keys, it is evidence. The counts here are invented.

| Rule | Object | What stays behind | Owner | Run 2 count |
|---|---|---|---|---|
| EXC-WO-01 v1 | Work orders | Finished, closed, cancelled or history | Maintenance lead | 979,500 |
| EXC-WO-02 v1 | Work order tasks | Tasks follow their parent | Maintenance lead | 412,300 |
| EXC-WO-03 v1 | Work logs, labour, materials | Logs and actuals follow their work order | Maintenance lead | 2,915,000 |
| EXC-SR-01 v1 | Help-desk calls | Resolved and closed calls | Help desk | 417,950 |
| EXC-AS-03 v2 | Assets | Decommissioned assets | Estates | 18,437 |
| INC-AS-90 v1 | Assets | Tie-break: assets used by open work or calls move | Estates | 37 included again |
| EXC-PM-01 v1 | PM schedules | Inactive and draft PMs | Planning | 6,240 |
| EXC-PO-01 v1 | Purchase orders | Closed, cancelled, superseded revisions | Finance | 146,600 |
| EXC-IV-01 v1 | Invoices | Paid and cancelled invoices | Finance | 88,450 |

After the tie-break, 18,400 assets stay excluded. Each rule also names its archive table, for example `archive.workorder`, `archive.wo_children` for logs and actuals, or `archive.ticket`.

The steering board reads one summary for each run:

```sql
SELECT r.rule_id, r.rule_version, r.object_name, r.business_statement,
       COUNT(k.source_key) AS records_excluded,
       SUM(k.value_amount) AS value_excluded,
       r.archive_destination
FROM rec.exclusion_rule r
LEFT JOIN rec.exclusion_key k
       ON k.rule_id = r.rule_id AND k.rule_version = r.rule_version AND k.run_id = @run_id
GROUP BY r.rule_id, r.rule_version, r.object_name, r.business_statement, r.archive_destination
ORDER BY r.object_name, r.rule_id;
```

An auditor's question, “where did this record go?”, is one lookup:

```sql
SELECT k.run_id, k.rule_id, k.rule_version, r.business_statement,
       r.owner_role, r.approval_ref, r.archive_destination
FROM rec.exclusion_key k
JOIN rec.exclusion_rule r ON r.rule_id = k.rule_id AND r.rule_version = k.rule_version
WHERE k.object_name = 'WORKORDER' AND k.source_key = @workorderid
ORDER BY k.run_id DESC;
```

Data owners can review the register in a workbook, with the rule text as read-only, the approval and one count for each dry run. This is a review copy. The pipeline always reads the database table.

## Settle Conflicts With Numbered Rules

Each rule looks at one object, so rules collide. Produce a conflict report after every dry run.

| Conflict class | Example | Usual tie-break |
|---|---|---|
| C1: excluded parent, live child | Asset decommissioned, but an open work order or open call references it | Re-include the asset (rule INC-AS-90), flag it for review after Go-Live |
| C2: open transaction, excluded reference data | Open PO line for an obsolete item | Re-include the item as inactive |
| C3: live schedule on excluded asset | Active PM on a decommissioned asset | Exclude the PM; the planning lead confirms |
| C4: open call, closed work | Help-desk call still open, its work order completed | Move the call; link to the archived work order by reference |
| C5: cost code no longer valid | Open PO line on a GL account closed in the chart of accounts | Finance maps it to a live cost code before load |

:::fig quad
{"title":"Three Tie-Breaks That Solve Most Conflicts","alt":"Three common tie-break rules. Open work wins: its asset and location move even when inactive, and are flagged for review. Master data follows references: a trade, item or customer that a migrated record uses also moves. Completeness wins: a partly received purchase order moves with its outstanding lines.","bg":"theme","items":[["wrench","Open work wins","Its asset and location move, flagged for review","blue"],["users","Reference data follows","A trade, item or customer in use also moves","purple"],["package","Completeness wins","A partly received order keeps its outstanding lines","green"]]}
:::

This query finds class C1:

```sql
-- C1: excluded assets still referenced by in-scope work orders or open calls
SELECT a.assetnum, a.siteid, 'open work order' AS referenced_by, w.wonum AS ref
FROM src.asset a
JOIN rec.exclusion_key k ON k.object_name = 'ASSET' AND k.run_id = @run_id
                        AND k.source_key = CAST(a.assetuid AS varchar(100))
JOIN rec.in_scope_key s ON s.object_name = 'WORKORDER' AND s.run_id = @run_id
JOIN src.workorder w ON CAST(w.workorderid AS varchar(100)) = s.source_key
                    AND w.assetnum = a.assetnum AND w.siteid = a.siteid
UNION ALL
SELECT a.assetnum, a.siteid, 'open call', t.ticketid
FROM src.asset a
JOIN rec.exclusion_key k ON k.object_name = 'ASSET' AND k.run_id = @run_id
                        AND k.source_key = CAST(a.assetuid AS varchar(100))
JOIN rec.in_scope_key s ON s.object_name = 'TICKET' AND s.run_id = @run_id
JOIN src.ticket t ON CAST(t.ticketuid AS varchar(100)) = s.source_key
                 AND t.assetnum = a.assetnum AND t.assetsiteid = a.siteid;
```

`rec.in_scope_key` is the companion of `rec.exclusion_key`. It stores the keys that each run selected as in scope.

Give each tie-break a number, an owner and a count. A tie-break that lives in someone's head will be applied differently on cut-over weekend.

## Move Open Calls With Their Clock

Users notice open help-desk calls first. Three decisions matter:

1. **Which calls move?** Usually every call that is not resolved or closed at the freeze. Add resolved calls that are still inside a measurement window, if service levels are measured to closure.
2. **Which dates move?** The reported date and the target dates for response and fix must arrive as data. If the load stamps new dates, every call restarts its clock, and your first service-level report is fiction.
3. **What happens during the freeze?** Log new calls on paper or in a temporary list. After Go-Live, key them into MRI Evolution with their original times. Test first that the screen accepts an earlier time. Decide who does it, and give these calls their own bucket in the ledger.

## Move in Phases Without Copying the Rules

Make the phase a **parameter**, such as a site, region or contract. In an invented programme, offices moved first, then laboratories, then shared plant. The rules stayed the same, and only the table `stg.scope_param` changed.

Records of a later phase were tagged `DEFERRED-PHASE`, not excluded. Nobody could archive and forget them by mistake. Each phase also needs its own ledger.

## Close the Gates Before Any Load

| Gate | Check | Pass |
|---|---|---|
| G1 | Unmapped statuses | Zero |
| G2 | Predicate hashes match approved versions | All |
| G3 | Conflict report classes C1–C5 | All resolved by numbered rules |
| G4 | Every in-scope record has its references in scope (asset, location, cost code) | Zero orphans |
| G5 | Every excluded record has a key in the register | Distinct excluded keys = excluded count in the ledger (a record caught by two rules is still one record) |

Check the quality of each record as well. Every failure goes to an error log with the rule, the key, the action and the person who approved it. Report the number of errors at each gate to the steering board.

| Quality check | Example | Possible outcome |
|---|---|---|
| Mandatory fields | Asset with no description or type | Fix in source, default, or reject |
| References | Asset in a location out of scope | Bring the location in, or reject |
| Format | Postcode, phone, email | Cleanse or reject |
| Value maps | Maximo value with no target value | Extend the map, or reject |
| Duplicates | One building under two codes | Merge before the load |
| Volume | Far too many assets in one building | Review with the business |

:::checklist
{"title":"Your scope is ready when","items":[["search","Both synonym checks have run, and each finding has an owner"],["key","Every rule uses internal values, with a statement and an owner"],["scale","The decisions on `COMP` and `RESOLVED` are written down"],["filter","Status lookups use outer joins, and the unmapped bucket is empty"],["shield-check","Rules are stored with a hash, and each run checks it"],["archive","The register stores the keys of every run"],["git-compare","Conflicts are reported after each dry run and solved by numbered rules"],["clock","Open calls keep their dates, and calls during the freeze have an owner and a bucket"],["layers","Phases are parameters, with a bucket for deferred records"]]}
:::

Next, decide [where each object lands and in what order](/insights-maximo-to-mri-evolution-guide-02-mapping-load-order).

## Sources

- [IBM Support, adding synonym values for work order status](https://www.ibm.com/support/pages/adding-synonym-values-work-order-status-maximo-6)
- [IBM Community, synonym domain defaults](https://community.ibm.com/community/user/discussion/synonym-domain-defaults)
- [IBM Community, work order record management and archiving](https://community.ibm.com/community/user/discussion/wo-record-management)
- [IBM Support, end of support for Maximo Asset Management 7.6.1.x](https://www.ibm.com/support/pages/node/6570953)
- [MRI Evolution, G-Cloud 15 service definition](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/709203/231765895062207-service-definition-document-2026-01-27-1906.pdf)
- [Microsoft Learn, HASHBYTES (Transact-SQL)](https://learn.microsoft.com/en-us/sql/t-sql/functions/hashbytes-transact-sql)
- [IBM Community, upgrade checklist with data profiling practices](https://community.ibm.com/community/user/blogs/avinash-kumar/2026/05/30/ibm-maximo-76-to-mas-9-upgrade-checklist)
