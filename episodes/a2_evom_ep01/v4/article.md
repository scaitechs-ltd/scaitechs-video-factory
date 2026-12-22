# One Million Work Orders, Eighteen Thousand Move: Why Maximo 7.6.1.x to MRI Evolution Is a Translation, Not an Upgrade

*Maximo to MRI Evolution migration series · Flavio Negri, SCAITECHS LTD*

Picture a Maximo 7.6.1.x system that has run for fifteen years. It holds about a million work orders. When the move to MRI Evolution is finished, perhaps eighteen thousand of them will exist in the new system: the open ones, the ones engineers still need to act on. The other 982,000 stay behind. Six months after Go-Live an auditor asks where work order 4471 went. If your answer takes more than ten seconds, the migration was not designed properly.

That single picture explains most of what makes this migration different from the upgrades Maximo teams are used to. You are not carrying a database forward. You are translating an enterprise asset management (EAM) model into a computer-aided facilities management (CAFM) model, choosing what crosses, and proving what happened to everything else.

This article sets out the differences, the objects involved, what MRI Evolution expects at the receiving end, and the profiling queries to run before anyone draws a mapping. The rest of the series goes deep on each stage.

All organisations and numbers are synthetic. MRI Software is not affiliated with SCAITECHS LTD; MRI Evolution is named only as the target of a migration.

---

## 1. Why this is not an upgrade

| | Upgrade (Maximo 7.6.1.x to Maximo Application Suite) | Replacement (Maximo 7.6.1.x to MRI Evolution) |
|---|---|---|
| Data model | Same objects, same tables, IBM upgrade scripts | Different vendor, different concepts, your own mapping |
| History | Comes across by default | Stays behind by default; archived and accounted for |
| Customisation | Re-applied or re-tested | Rebuilt as configuration, or dropped |
| Workflows, escalations, automation scripts | Carried forward | Redesigned in the target's own terms |
| Proof of success | The system starts and regression tests pass | Every source record is in a bucket: moved, excluded or rejected |
| Who decides | Mostly technical | Data owners, finance, help desk, records management |

### 1.1 The support position

IBM ended regular base support for Maximo Asset Management 7.6.1.x on 30 September 2025. It offered, for purchase, one year of Extended Support (to 30 September 2026, a year that is now over) and up to five years of Sustained Support. IBM's announcement lists the eligibility conditions for these options together: current on subscription and support, on **7.6.1.3 or later**, and preparing an upgrade roadmap. IBM's lifecycle page gives 30 September 2030 as the last date of any support. Sustained Support covers usage questions and existing fixes, with no new defect or security fixes. Confirm your own terms with IBM. For planning, assume a source system that will receive no new fixes during dual running, and keep dual running short.

IBM's recommended path is Maximo Application Suite, not a CAFM product. Moving to MRI Evolution is therefore a strategic choice, usually made because the organisation's work is facilities work: buildings, help-desk calls, planned maintenance contracts and service levels, rather than heavy engineering asset management. That choice is legitimate. It also means nobody will hand you an upgrade script.

*Illustrator: a timeline from 2022 to 2030. A solid bar for base support ends at September 2025. A short hatched bar "Extended, 7.6.1.3+ only" ends at September 2026. A thin dashed bar "Sustained: no new fixes" fades out towards 2030. A "Today" marker sits after the hatched bar.*

## 2. Two philosophies: EAM and CAFM

Maximo models the world around **assets and locations**. A location is anything you can put an asset in or hang work on: a building, a plant room, a pipeline section, a route, a ventilation system. One location can sit in several hierarchies at once (`LOCHIERARCHY` per location system). Work orders hang off assets or locations; preventive maintenance (PM) records generate them; job plans describe them.

MRI Evolution models the world around **property and service**. Its structure is closer to the UK public-sector FM convention of site, building, floor, space, then asset (the hierarchy in the government's FM Standard 002 for asset data). Around that sit the help desk, contracts and service levels, planned preventive maintenance (PPM) schedules, suppliers and engineers.

### 2.1 One estate, drawn twice: a museum trust (synthetic)

A museum trust runs six venues. In Maximo, the location tree under one venue looks like this:

```
VENUE-03                     (site-level location)
├── V03-GAL                  gallery wing
│   ├── V03-GAL-HVAC-Z1      climate zone 1 (system, not a space)
│   ├── V03-GAL-G01          gallery room
│   └── V03-GAL-LOAN         loan exhibition (temporary, reused yearly)
├── V03-STORE                collections store
└── V03-ROUTE-FIRE           fire-door inspection route
```

Three of those six nodes are not places. A climate zone is a system. A loan exhibition is a recurring event that someone modelled as a location so work could be booked against it. An inspection route is a sequence. In MRI Evolution each one needs a different home: the climate zone becomes an asset group or system attribute, the loan exhibition becomes a reference on tasks, the fire-door route becomes a PPM schedule covering a set of door assets.

The trust's first mapping draft copied the tree one-to-one and produced "buildings" called *Loan Exhibition* and *Fire Route*. Every report that counted buildings was wrong, and the help desk could not log a call against a real room in the gallery wing because the room sat under a zone. The fix was a two-column rule: for every Maximo location, decide its **target role** (building, floor, space, asset group, reference, schedule) before mapping its fields. The rule took a week of workshops. It saved months.

*Illustrator: the same tree drawn as a Maximo hierarchy on the left; on the right, the nodes fly into MRI Evolution's building, floor and room layout, while three nodes (climate zone, loan exhibition, route) peel away into side trays labelled "asset group", "task reference" and "PPM schedule".*

## 3. What MRI Evolution expects at the receiving end

Public detail on MRI Evolution's internals is thin, so treat target discovery as a work package with its own owner. What is publicly stated (G-Cloud 15 service definition, January 2026, and MRI's own pages):

- **Hosted service on SQL SERVER.** MRI Evolution runs on Microsoft SQL SERVER and is delivered as a hosted service with separate production and test subscriptions. Do not assume you will get database access to the target.
- **Import templates.** MRI's data-migration method is: extract, cleanse, load the data into import templates, then upload and validate. Your pipeline's job is to produce correct template files and to read the results back.
- **Delivery in sprints.** MRI's 4D Framework is sprint-based; components can go live at the end of a sprint. That favours phasing by function or building group, and it means some objects may load while others are still being configured.
- **Training model.** Training is train-the-trainer by default, and end-user training is excluded unless added through change control. Budget for it, or your help desk learns the new system on Go-Live morning.
- **Reporting.** Reporting is SQL Server Reporting Services plus a dashboard tool, with Agora Insights for dashboards. Every Maximo report you depend on needs an owner and a destination.
- **Version 7.** MRI's March 2026 announcement of Evolution v7 describes a new navigation menu, in-app release notes and an AI assistant (Agora Assistant). Menus can move between training and Go-Live; plan screenshots in training material accordingly.
- **SFG20 integration.** SFG20 and MRI describe an API integration that brings SFG20 maintenance schedules into Evolution as classifications and PPM templates. That changes your load order (the mapping episode covers it).

### 3.1 The UK FM objects a generic migration plan forgets

| FM need in MRI Evolution | Where it lives in Maximo 7.6.1.x | Why it matters |
|---|---|---|
| Open help-desk calls | `TICKET` (class `SR`), with `TKSTATUS` history | They carry service-level clocks; logged dates must survive |
| Cost codes and cost centres | `GLACCOUNT`, `CHARTOFACCOUNTS`, GL segments on work orders, PO lines and invoices | Finance reconciles value per code, not in total |
| SFG20 maintenance schedules | PMs and job plans, often with an SFG20 reference in a description, classification or attribute | Statutory (red) tasks must be 100% covered on day one |
| Fault codes | `FAILURECODE` and `FAILURELIST` (failure class, problem, cause, remedy) | Reactive-work analysis and contractor performance depend on them |
| Meter readings | `METER`, `ASSETMETER`, `MEASUREMENT` | Condition- and usage-based PPM needs the latest reading |
| Contracts and service levels | Service agreements, `SLA`, `COMMITMENTS`, often custom | Usually rebuilt, not migrated; but the open calls need them |

## 4. What "most data stays behind" looks like

| Synthetic object | Rows in source | Migrated | Excluded by rule | Rejected with reason |
|---|---:|---:|---:|---:|
| Work orders | 1,000,000 | 18,000 | 979,500 | 2,500 |
| Assets | 60,000 | 41,000 | 18,400 | 600 |
| Purchase orders | 150,000 | 3,100 | 146,600 | 300 |
| Help-desk calls | 420,000 | 1,900 | 417,950 | 150 |

Fewer than two in a hundred work orders migrate. Every one of the other 982,000 must still be accounted for: excluded by a numbered rule that a business owner signed, or rejected with a logged reason, and in both cases kept in an archive with its key. The ledger that proves this, and the SQL that fills it, are the subject of the reconciliation episode. For now, hold one principle: **every record must be able to say where it went.**

*Illustrator: an odometer spinning down from 1,000,000 to 18,000, then a donut chart with three segments: moved (thin, green), excluded (large, grey with an archive icon), rejected (sliver, red).*

## 5. Profile the source before anyone draws a mapping

Run these on a read-only copy, never on production. They use out-of-the-box Maximo tables and work with small changes on DB2, ORACLE and SQL SERVER (SQL SERVER shown).

### 5.1 Work orders by internal status and age

```sql
-- Internal status comes from the synonym domain; select on it, never on the display value.
SELECT s.maxvalue AS internal_status, w.historyflag,
       CASE WHEN w.reportdate >= DATEADD(year, -2, GETDATE()) THEN '0-2 years'
            WHEN w.reportdate >= DATEADD(year, -7, GETDATE()) THEN '2-7 years'
            ELSE '7+ years' END AS age_band,
       COUNT(*) AS work_orders
FROM workorder w
LEFT JOIN (SELECT DISTINCT value, maxvalue FROM synonymdomain WHERE domainid = 'WOSTATUS') s
       ON s.value = w.status
WHERE w.istask = 0
GROUP BY s.maxvalue, w.historyflag,
         CASE WHEN w.reportdate >= DATEADD(year, -2, GETDATE()) THEN '0-2 years'
              WHEN w.reportdate >= DATEADD(year, -7, GETDATE()) THEN '2-7 years'
              ELSE '7+ years' END
ORDER BY internal_status, age_band;
```

If one displayed value has two internal meanings (defined differently per site or organisation), its rows appear twice here: run the conflict check from the scope episode first. A `NULL` internal status in the output is a finding, not noise: it means a status value with no synonym row. The scope episode explains how status synonyms work and why rules must use the internal value.

### 5.2 Location hierarchy depth and role

```sql
WITH prim AS (SELECT siteid, systemid FROM locsystem WHERE primarysystem = 1),
tree (siteid, location, depth) AS (
  SELECT h.siteid, h.location, 0
  FROM lochierarchy h JOIN prim p ON p.siteid = h.siteid AND p.systemid = h.systemid
  WHERE h.parent IS NULL
  UNION ALL
  SELECT c.siteid, c.location, t.depth + 1
  FROM lochierarchy c
  JOIN prim p ON p.siteid = c.siteid AND p.systemid = c.systemid
  JOIN tree t ON t.siteid = c.siteid AND t.location = c.parent)
SELECT t.siteid, t.depth, l.type AS location_type, COUNT(*) AS locations
FROM tree t JOIN locations l ON l.location = t.location AND l.siteid = t.siteid
GROUP BY t.siteid, t.depth, l.type
ORDER BY t.siteid, t.depth;
-- SQL SERVER: add OPTION (MAXRECURSION 100); a loop is itself a defect.
```

Location type (`OPERATING`, `REPAIR`, `STOREROOM`, `COURIER` and your own values) per depth is the first hint of which nodes are places and which are not.

### 5.3 The FM objects

```sql
-- Open help-desk calls
SELECT t.status, COUNT(*) AS open_calls
FROM ticket t
WHERE t.class = 'SR' AND t.historyflag = 0
GROUP BY t.status;

-- Open work orders with and without a failure class (problem codes: add w.problemcode the same way)
SELECT CASE WHEN w.failurecode IS NULL THEN 'No failure class' ELSE 'Has failure class' END AS fault_coding,
       COUNT(*) AS open_work_orders
FROM workorder w
WHERE w.istask = 0 AND w.historyflag = 0
GROUP BY CASE WHEN w.failurecode IS NULL THEN 'No failure class' ELSE 'Has failure class' END;

-- GL accounts actually used on open work and open purchase-order lines
SELECT 'WO' AS source, w.glaccount, COUNT(*) AS rows_using_it
FROM workorder w WHERE w.historyflag = 0 AND w.glaccount IS NOT NULL GROUP BY w.glaccount
UNION ALL
SELECT 'POLINE', pl.gldebitacct, COUNT(*)
FROM poline pl JOIN po p ON p.ponum = pl.ponum AND p.siteid = pl.siteid AND p.revisionnum = pl.revisionnum
WHERE p.historyflag = 0 AND pl.gldebitacct IS NOT NULL GROUP BY pl.gldebitacct;
```

The GL list is usually far shorter than the chart of accounts. In the synthetic estate, 4,000 accounts sat in the chart, but open work and open order lines used just 310: three hundred decisions for finance, not four thousand, and two afternoons with the right person instead of a month of mapping. Map what is used, not what exists.

The fault-coding count is just as telling. If most open work has no failure class, fault-code mapping is a design job, not a data job, and the new system's reactive-work reports start from zero.

### 5.4 The forgotten objects

```sql
SELECT ldownertable, COUNT(*) AS long_descriptions
FROM longdescription
WHERE ldownertable IN ('WORKORDER','ASSET','LOCATIONS','PM','JOBPLAN','JOBTASK','TICKET')
GROUP BY ldownertable;

SELECT ownertable, COUNT(*) AS attachments
FROM doclinks GROUP BY ownertable;
```

`DOCLINKS` counts links, not files or gigabytes. Measure the file store separately and count broken links now; they are cheaper to find before the load than during it.

### 5.5 Source health: records that will be rejected anyway

Every row these queries return is a record that will fail at load. Finding it in week two costs minutes; finding it in dry run three costs a night.

```sql
-- Locations whose parent does not exist in the same site and system
SELECT 'ORPHAN LOCATION' AS finding, h.siteid, h.systemid, h.location, h.parent
FROM lochierarchy h
WHERE h.parent IS NOT NULL
  AND NOT EXISTS (SELECT 1 FROM locations p WHERE p.location = h.parent AND p.siteid = h.siteid);

-- Assets pointing at a location that no longer exists
SELECT 'ASSET ON MISSING LOCATION' AS finding, a.siteid, a.assetnum, a.location
FROM asset a
WHERE a.location IS NOT NULL
  AND NOT EXISTS (SELECT 1 FROM locations l WHERE l.location = a.location AND l.siteid = a.siteid);

-- Open work on inactive sites
SELECT 'OPEN WORK ON INACTIVE SITE' AS finding, w.siteid, COUNT(*) AS open_work_orders
FROM workorder w JOIN site s ON s.siteid = w.siteid
WHERE w.historyflag = 0 AND w.istask = 0 AND s.active = 0
GROUP BY w.siteid;
```

Hand each list to the owner of the object. Then put names against the data: a data owner per object (finance and the help desk included), a records manager for the archive and a migration lead who owns the ledger. Without owners, every query in this section is just an interesting spreadsheet.

### 5.6 Template to download: the profiling workbook

A one-workbook starting kit that turns these queries into a first workshop pack: one tab per query (5.1 to 5.5) with the SQL, a paste area for results and a "finding / owner / decision" column; a location-role tab (one row per location: proposed role, estates owner's decision, date); and a support-position tab (fix-pack level, support option, end date confirmed with IBM, dual-running months). Fill it on a read-only copy in one afternoon and bring it to the first mapping workshop.

## 6. The shape of the programme

| Stage | Question it answers | Covered in |
|---|---|---|
| Scope | What moves, what stays, who signed it? | *The status called Done that wasn't: scope rules and the exclusion register* |
| Mapping | Where does each object land, in what order? | *Four plant rooms, one building: object mapping and load order* |
| Architecture | How do data move, with what tools, at what cost? | *The lakehouse that took longer than the migration* |
| Reconciliation | How do we prove it? | *Ten thousand in, ten thousand out, four hundred wrong* |
| Readiness | What will break on day one? | *Predict day one* |
| Retirement | How do we switch Maximo off safely? | *Two years later, the insurer called* |

### 6.1 Who does what

| Role | Owns |
|---|---|
| Data owner per object (estates, assets, planning, finance, help desk) | Scope rules, value maps, sign-off |
| Migration lead | Ledger, dry-run plan, evidence pack |
| Maximo specialist | Source profiling, extraction, Maximo-side SQL |
| MRI Evolution configuration lead | Target model, import templates, validation |
| Records manager | Retention, archive, legal hold |
| Help-desk lead | Open-call cut-over, user readiness |

## 7. Pitfalls

1. **Treating it as an upgrade.** "Bring everything" fills the target with history nobody can use and makes reconciliation impossible.
2. **Expecting workflows to port.** Escalations, automation scripts and workflow processes are redesigned, not migrated.
3. **Mapping locations one-to-one.** Systems, routes and events modelled as locations become fake buildings.
4. **Forgetting the help desk.** Open calls and their logged dates are often the most visible data on day one.
5. **Leaving finance to the end.** Cost codes need value maps and owners from the first workshop.
6. **Assuming target access.** Plan for import templates in and exports out.
7. **Ignoring the support position.** Base and Extended Support are over; at most, Sustained Support remains. Plan dual running as time on a system that gets no new fixes.

## 8. Readiness checklist

- [ ] Strategic decision recorded: replacement, not upgrade, and why.
- [ ] IBM support position for the dual-running period confirmed (fix-pack level checked).
- [ ] Data owners named per object, including finance and help desk.
- [ ] Profiling queries (5.1 to 5.5) run on a read-only copy; results shared with an owner per finding.
- [ ] Location target-role rule agreed (building, floor, space, asset group, reference, schedule).
- [ ] Target discovery work package opened: templates, mandatory fields, validation, exports.
- [ ] SFG20 licence and integration route confirmed.
- [ ] Archive and records owner named before the first dry run.

## Sources (public pages)

- IBM Support, end of support for Maximo Asset Management 7.6.1.x: https://www.ibm.com/support/pages/node/6570953
- IBM Community, notice of Maximo 7.6.x base and extended support end dates: https://community.ibm.com/community/user/discussion/important-update-for-ibm-maximo-users
- IBM Support, Maximo Asset Management 7.6.1.x lifecycle entry (end of support 30 September 2025; last date for Extended or Sustained Support 30 September 2030): https://www.ibm.com/support/pages/node/6573081
- IBM Support, "IBM Sustained Support" (existing fixes; no new defect or security fixes): https://www.ibm.com/support/pages/node/7008619
- MRI Software, "MRI Evolution v7 – Your key to a connected ecosystem" (31 March 2026): https://www.mrisoftware.com/ae/blog/mri-evolution-v7-your-key-to-a-connected-ecosystem/
- MRI Evolution, G-Cloud 15 service definition (January 2026): https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/709203/231765895062207-service-definition-document-2026-01-27-1906.pdf
- SFG20 and MRI, "Driving Smarter Maintenance Through MRI and SFG20 Integration": https://www.sfg20.co.uk/dpp/webinar/mri
- GOV.UK, Facilities Management Standard 002: Asset Data: https://www.gov.uk/government/publications/facilities-management-standards-for-govs-004-property/facilities-management-standard-002-asset-data
- IBM Documentation, Maximo 7.6.1 REST data import and export: https://www.ibm.com/docs/SSWT9A_7.6.1.2/com.ibm.mif.doc/gp_intfrmwk/rest_api/c_export_impo_data.html

## Disclaimer

General guidance based on public documentation and synthetic examples. SQL is illustrative: test on a copy of your own system and confirm syntax for your database release. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice, or for decisions taken on the basis of this material. MRI Software is not affiliated with SCAITECHS LTD. IBM and Maximo are trademarks of IBM.
