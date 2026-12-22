# The Status Called "Done" That Wasn't: Scope Rules and the Exclusion Register for a Maximo 7.6.1.x to MRI Evolution Migration

*Maximo to MRI Evolution migration series · Flavio Negri, SCAITECHS LTD*

Three weeks before the first dry run, a retail chain's migration team circulated its scope rule for work orders: *exclude anything with status DONE, CLOSED or CANCELLED*. It looked obvious. Everyone signed. The rule would have left 900 live jobs behind.

In that organisation, **DONE** did not mean finished. Years earlier the stores team had created DONE as a synonym of Maximo's internal status `INPRG` (in progress): the engineer had finished on site, but the job was still waiting for a contractor's invoice and a store manager's sign-off. The money and the quality check were still open. Nine hundred jobs, across 140 stores, would have vanished from the new system on Go-Live morning, and the first anyone would have known was a contractor chasing payment for work the new system had never heard of.

The rule was caught because one analyst ran it twice: once on the displayed status, once on the internal value. The counts differed by 900. This article shows how to write scope rules that cannot make that mistake, how to keep the evidence that they were applied exactly as approved, and how to settle the conflicts that every set of rules produces.

All organisations and numbers are synthetic. MRI Software is not affiliated with SCAITECHS LTD.

---

## 1. Why status text lies: synonyms and internal values

Maximo lets every organisation rename statuses. The table `SYNONYMDOMAIN` holds, for each status domain (`WOSTATUS`, `POSTATUS`, `SRSTATUS` and so on), the displayed values (`VALUE`) and the internal value each one stands for (`MAXVALUE`). Maximo's own logic runs on the internal value: a status that is a synonym of `INPRG` behaves as in progress, whatever it is called.

Synonyms can be defined globally, per organisation or per site. So the same displayed text can, in principle, mean different things in different places, and a displayed value can exist on records with no synonym row behind it (an old integration, a bulk load, a retired synonym).

Three rules follow:

1. **Write every scope rule on the internal value**, never on the displayed text.
2. **Resolve the most specific synonym** (site, then organisation, then global) for each record.
3. **Never let a lookup drop a record.** A status with no synonym, or with conflicting meanings, must land in a visible "unmapped" bucket, not disappear.

```sql
-- Values whose displayed text has more than one internal meaning (must be empty, or explained)
SELECT domainid, value, COUNT(DISTINCT maxvalue) AS meanings,
       STRING_AGG(CONCAT(COALESCE(orgid,'*'), '/', COALESCE(siteid,'*'), '=', maxvalue), '; ') AS where_defined
FROM src.synonymdomain
WHERE domainid IN ('WOSTATUS','POSTATUS','SRSTATUS','LOCASSETSTATUS','PMSTATUS','IVSTATUS','ITEMSTATUS')
GROUP BY domainid, value
HAVING COUNT(DISTINCT maxvalue) > 1;

-- Status values used on records but with no synonym row at all
SELECT 'WORKORDER' AS object_name, w.status, COUNT(*) AS records
FROM src.workorder w
WHERE NOT EXISTS (SELECT 1 FROM src.synonymdomain s
                  WHERE s.domainid = 'WOSTATUS' AND s.value = w.status)
GROUP BY w.status;
```

Run both before writing a single rule. In the retail chain, the first query would have shown DONE → `INPRG` on day one; the second usually finds a handful of legacy values nobody remembers. Then run your draft rule twice, once on the displayed status and once on the internal value, and compare the counts per site. In the retail chain the difference was 900 records, and every one of them was live work.

Look hard at the completion-type statuses organisations add themselves: *waiting for invoice*, *waiting for parts*, *works complete pending certificate*. Each one is a synonym of some internal value, and that internal value decides whether the record moves.

*Illustrator: a status badge reading "DONE" flips over like a card to reveal "INPRG" on the back. Behind it, a row of 900 small job tiles stays lit.*

## 2. From business statement to SQL predicate

A scope rule has two halves that must never drift apart: a **business statement** a data owner can sign, and a **technical predicate** that implements it.

| Object | Business statement (signed by) | Predicate on internal values |
|---|---|---|
| Work orders | Finished, closed, cancelled or historic work stays behind (maintenance data owner) | `istask = 0 AND (maxvalue IN ('COMP','CLOSE','CAN') OR historyflag = 1)` |
| Work-order tasks | Tasks follow their parent; never judged alone | `istask = 1` and parent in the excluded keys |
| Help-desk calls | Resolved and closed calls stay behind; open calls move (help-desk lead) | `class = 'SR' AND (maxvalue IN ('RESOLVED','CLOSED') OR historyflag = 1)` on `SRSTATUS` |
| Assets | Decommissioned assets stay behind (estates data owner) | `maxvalue = 'DECOMMISSIONED'` on `LOCASSETSTATUS` |
| PM schedules | Inactive and draft PMs stay behind (planning lead) | `maxvalue IN ('INACTIVE','DRAFT')` on `PMSTATUS` |
| Purchase orders | Closed, cancelled and superseded revisions stay behind (finance) | `maxvalue IN ('CLOSE','CAN') OR revisionnum < current` |
| Invoices | Paid and cancelled invoices stay behind (finance) | `maxvalue IN ('PAID','CANCEL')` on `IVSTATUS` |
| Items | Obsolete items with zero balance and no reference stay behind (stores lead) | `maxvalue IN ('OBSOLETE','PENDOBS')` and zero balance and unreferenced |

Two decisions always need an explicit owner:

- **`COMP` (completed, not closed).** Some organisations still invoice or quality-check completed work; others treat it as history. The retail chain's DONE problem is a variant of this: work physically complete but commercially open.
- **`RESOLVED` help-desk calls.** A resolved call that the requester has not yet confirmed may still count against a service level. If your contracts measure to closure, resolved calls move.

**Write every predicate in the same direction.** Every row in the table above describes what *stays behind*. Keep it that way. A register that mixes "keep" rules with "leave" rules is how a record ends up caught by neither, and nobody notices because no rule fired. The only "include" rules allowed are numbered tie-breaks (section 5), and they are labelled `INC-` so they stand out.

### 2.1 A status-resolution view that cannot lose records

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

`OUTER APPLY` keeps every work order; an inner join or `CROSS APPLY` would silently drop those without a synonym, and a plain `LEFT JOIN` would duplicate any work order whose label is defined at more than one level. The reconciliation episode shows how that exact bug hid 200 records in a dry run.

### 2.2 The rule as SQL

```sql
-- EXC-WO-01 v1 (synthetic identifier)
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

Records with `status_resolution = 'UNMAPPED'` are neither in scope nor excluded: they go to a gate that must be empty before an extract is accepted. The data owner resolves each one, by fixing the synonym or by a new numbered rule.

DB2 and ORACLE accept the same logic; replace `@run_id` with a host variable, `OUTER APPLY` with a lateral outer join on DB2, and remember that on ORACLE long descriptions are CLOBs and must be compared with `DBMS_LOB` functions.

## 3. Proving the rule that ran is the rule that was signed

Rules change between dry runs. Somebody "just fixes a typo" in a predicate the night before cut-over. The register must prove that the predicate that executed is the one the owner approved. Store the predicate text and its hash; check the hash at run time.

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

The check only means something if the pipeline executes the predicate **from this table** (for example with `sp_executesql` over the stored text), never from a copy pasted into a script. Change one character, say `'CAN'` to `'CANC'`, and the hash changes completely. The run stops, and the change goes back to the owner as version 2. That is the whole mechanism: boring, cheap, and the reason an auditor will accept your scope.

*Illustrator: a predicate line on screen; one character is edited; the 64-character hash beneath it scrambles entirely and turns red; a padlock closes on the run button.*

## 4. The exclusion register

One row per rule version, plus, for every run, the keys each rule excluded.

| Rule | Object | Statement (short) | Owner | Run 2 count | Destination |
|---|---|---|---|---:|---|
| EXC-WO-01 v1 | WORKORDER | Finished, closed, cancelled or history | Maintenance data owner | 979,500 | archive.workorder |
| EXC-WO-02 v1 | WORKORDER (tasks) | Tasks follow their parent | Maintenance data owner | 412,300 | archive.workorder |
| EXC-WO-03 v1 | WORKLOG, LABTRANS, MATUSETRANS | Logs and actuals follow their work order | Maintenance data owner | 2,915,000 (cascade) | archive.wo_children |
| EXC-SR-01 v1 | TICKET (SR) | Resolved and closed calls | Help-desk lead | 417,950 | archive.ticket |
| EXC-AS-03 v2 | ASSET | Decommissioned assets | Estates data owner | 18,437 | archive.asset |
| INC-AS-90 v1 | ASSET | Assets referenced by open work or open calls move (tie-break) | Estates data owner | 37 re-included (net excluded 18,400) | n/a |
| EXC-PM-01 v1 | PM | Inactive and draft PMs | Planning lead | 6,240 | archive.pm |
| EXC-PO-01 v1 | PO | Closed, cancelled, superseded revisions | Finance | 146,600 | archive.po |
| EXC-IV-01 v1 | INVOICE | Paid and cancelled invoices | Finance | 88,450 | archive.invoice |

The steering board reads the register as a one-page summary per run:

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

And the auditor's question, "where did this record go?", is one lookup:

```sql
SELECT k.run_id, k.rule_id, k.rule_version, r.business_statement, r.owner_role, r.approval_ref, r.archive_destination
FROM rec.exclusion_key k
JOIN rec.exclusion_rule r ON r.rule_id = k.rule_id AND r.rule_version = k.rule_version
WHERE k.object_name = 'WORKORDER' AND k.source_key = @workorderid
ORDER BY k.run_id DESC;
```

## 5. Conflicts and tie-breaks

Rules written per object collide across objects. Run a conflict report after every dry run:

| Conflict class | Example | Usual tie-break |
|---|---|---|
| C1: excluded parent, live child | Asset decommissioned, but an open work order or open call references it | Re-include the asset (rule INC-AS-90), flag it for review after Go-Live |
| C2: open transaction, excluded reference data | Open PO line for an obsolete item | Re-include the item as inactive |
| C3: live schedule on excluded asset | Active PM on a decommissioned asset | Exclude the PM; the planning lead confirms |
| C4: open call, closed work | Help-desk call still open, its work order completed | Move the call; link to the archived work order by reference |
| C5: cost code no longer valid | Open PO line on a GL account closed in the chart of accounts | Finance maps it to a live cost code before load |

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

`rec.in_scope_key` is the companion of `rec.exclusion_key`: the keys each run selected as in scope, stored the same way.

Write each tie-break as a numbered rule with an owner and a count, like any other. A tie-break that lives only in someone's head will be applied differently on cut-over weekend.

## 6. Open help-desk calls: scope with a clock attached

In an FM migration, open help-desk calls are the records users notice first. Three scope decisions matter:

1. **Which calls move.** Usually anything not resolved or closed at the freeze, plus resolved calls still inside a measurement window if service levels are measured to closure.
2. **Which dates move with them.** The reported date and the target response and fix dates must come across as data, not be re-stamped by the load. Otherwise every call restarts its clock and your first service-level report is fiction.
3. **What happens during the freeze.** Calls logged between the final extract and Go-Live are logged on paper or in a temporary list and keyed into MRI Evolution after Go-Live with their original times. Decide who keys them, and add them to the ledger as a separate bucket.

## 7. Phasing without breaking the rules

If the move is phased, make the phase a **parameter**, not a copy of the rules. A synthetic science-park landlord phased by building type: offices first, then laboratories, then shared plant. The rules stayed identical; only `stg.scope_param` changed between phases. Records that belonged to later phases were tagged `DEFERRED-PHASE` in the ledger, not excluded, so they could never be archived and forgotten by mistake.

## 8. Quality gates before any load

| Gate | Check | Pass |
|---|---|---|
| G1 | Unmapped statuses | Zero |
| G2 | Predicate hashes match approved versions | All |
| G3 | Conflict report classes C1–C5 | All resolved by numbered rules |
| G4 | Every in-scope record has its references in scope (asset, location, cost code) | Zero orphans |
| G5 | Every excluded record has a key in the register | Distinct excluded keys = excluded count in the ledger (a record caught by two rules is still one record) |

## 9. Checklist

- [ ] Synonym conflict and missing-synonym queries run; findings owned.
- [ ] Every rule written on internal values, with a business statement and an owner.
- [ ] `COMP` and `RESOLVED` decisions recorded explicitly.
- [ ] Status resolution uses outer joins; unmapped bucket gated at zero.
- [ ] Predicates stored with hashes; run-time hash check in place.
- [ ] Exclusion register stores keys per run.
- [ ] Conflict report after every dry run; tie-breaks written as rules.
- [ ] Open-call dates preserved; freeze-period calls planned.
- [ ] Phasing implemented as parameters, with a deferred bucket.
- [ ] Freeze-period calls have an owner and their own ledger bucket.

## 10. Template to download: the exclusion register workbook

A workbook that mirrors `rec.exclusion_rule` so data owners can review and sign rules without reading SQL. Columns: rule ID and version, object, business statement, predicate (read-only), predicate hash, cascade, owner, approval reference and date, archive destination, and one count column per dry run. A second tab holds the conflict report (C1 to C5) with the tie-break rule that resolves each class, and a third the five gates with pass or fail per run. The workbook is a review copy: the pipeline always executes the predicate from the database table, never from the spreadsheet.

## Sources (public pages)

- IBM Support, adding synonym values for work order status (synonyms map to internal values): https://www.ibm.com/support/pages/adding-synonym-values-work-order-status-maximo-6
- IBM Community, "synonym domain defaults" discussion: https://community.ibm.com/community/user/discussion/synonym-domain-defaults
- IBM Community, practitioners' discussion of work-order record management and archiving: https://community.ibm.com/community/user/discussion/wo-record-management
- IBM Support, end of support for Maximo Asset Management 7.6.1.x: https://www.ibm.com/support/pages/node/6570953
- MRI Evolution, G-Cloud 15 service definition: https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/709203/231765895062207-service-definition-document-2026-01-27-1906.pdf
- Microsoft Learn, `HASHBYTES` (Transact-SQL): https://learn.microsoft.com/en-us/sql/t-sql/functions/hashbytes-transact-sql

## Disclaimer

General guidance based on public documentation and synthetic examples. SQL is illustrative: test on a copy of your own system and confirm syntax and status values for your release. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice, or for decisions taken on the basis of this material. MRI Software is not affiliated with SCAITECHS LTD. IBM and Maximo are trademarks of IBM.
