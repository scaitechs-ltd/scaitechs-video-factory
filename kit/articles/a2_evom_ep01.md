---
title: From Maximo 7.6 to MRI Evolution: A Translation, Not an Upgrade
lead: See why most Maximo records stay behind when you move to MRI Evolution, and how to account for every one of them. You also get the SQL queries that show the true state of your data before anyone draws a mapping.
theme: evolution
photo: factory
---
## Most Records Stay Behind, on Purpose

Picture a Maximo system that has run for fifteen years. It holds one million work orders. After the move to MRI Evolution, about 18,000 of them exist in the new system: the open ones that engineers still need.

:::fig bars
{"title":"Where One Million Work Orders Go","alt":"Bar chart of one million work orders in the source. 979,500 are excluded by a signed rule and archived, 18,000 migrate to MRI Evolution, and 2,500 are rejected with a logged reason.","items":[["Excluded by rule",979500,"979.5k"],["Migrated",18000,"18k"],["Rejected, with a reason",2500,"2.5k",true]],"why":"Fewer than two in a hundred move. All of them are accounted for.","note":"Illustrative figures, in thousands (k)."}
:::

Six months after Go-Live, an auditor asks where work order 4471 went. If the answer takes more than ten seconds, the migration was not designed properly. So keep one principle from the start: **every record must be able to say where it went.**

The other main objects follow the same pattern. The figures are invented.

| Object | Rows in source | Migrated | Excluded by rule | Rejected with reason |
|---|---:|---:|---:|---:|
| Work orders | 1,000,000 | 18,000 | 979,500 | 2,500 |
| Assets | 60,000 | 41,000 | 18,400 | 600 |
| Purchase orders | 150,000 | 3,100 | 146,600 | 300 |
| Help-desk calls | 420,000 | 1,900 | 417,950 | 150 |

An excluded record is covered by a numbered rule that a business owner signed. A rejected record has a logged reason. Both are kept in an archive with their key.

## A Change of Product Needs Your Own Mapping

Maximo is an enterprise asset management (EAM) system. MRI Evolution is a computer-aided facilities management (CAFM) system. You are not carrying a database forward. You translate one model into another.

:::fig matrix
{"title":"Upgrade or Replacement?","alt":"Comparison of an upgrade to Maximo Application Suite with a replacement by MRI Evolution. Data model: same tables and IBM scripts, against different concepts and your own mapping. History: comes across by default, against stays behind and is archived. Customisation: applied again or tested again, against rebuilt as configuration or dropped. Workflows and scripts: carried forward, against redesigned. Proof of success: system starts and tests pass, against every record is in a bucket. Who decides: mostly technical people, against data owners, finance, help desk and records management.","heads":["Upgrade to Maximo Application Suite","Replacement by MRI Evolution"],"rows":[{"icon":"database","label":"Data model","color":"blue","cells":["Same tables, IBM upgrade scripts","Other concepts, your own mapping"]},{"icon":"archive","label":"History","color":"purple","cells":["Comes across by default","Stays behind, archived and counted"]},{"icon":"wrench","label":"Custom changes","color":"coral","cells":["Applied again or tested again","Rebuilt as configuration, or dropped"]},{"icon":"workflow","label":"Workflows, escalations, scripts","color":"teal","cells":["Carried forward","Redesigned in the new system"]},{"icon":"circle-check","label":"Proof of success","color":"green","cells":["It starts, and regression tests pass","Every record is moved, excluded or rejected"]},{"icon":"users","label":"Who decides","color":"navy","cells":["Mostly technical people","Data owners, finance, help desk, records"]}]}
:::

IBM recommends Maximo Application Suite, not a CAFM product. Moving to MRI Evolution is therefore a strategic choice. It is a valid one when the work is facilities work: buildings, help-desk calls, planned maintenance contracts and service levels. But nobody will hand you an upgrade script.

## The Old System Gets No New Fixes

:::fig steps
{"title":"IBM Support for Maximo 7.6.1.x","alt":"Three support stages for Maximo 7.6.1.x. Base support ended on 30 September 2025. The paid Extended Support year ended on 30 September 2026. Paid Sustained Support can run until 30 September 2030 at the latest, with no new fixes.","items":[["circle-x","Base support ended 30 September 2025"],["hourglass","Extended Support ended 30 September 2026"],["shield","Sustained Support: 30 September 2030 at the latest"]],"hot":2,"hotlabel":"No new fixes","cols":3}
:::

IBM offered both paid options under the same conditions: a current subscription and support contract, version **7.6.1.3 or later**, and an upgrade roadmap in preparation. Sustained Support runs for up to five years. It covers usage questions and existing fixes, with no new defect or security fixes.

:::warn
Confirm your own terms with IBM. For planning, assume that the old system gets no new fixes while both systems run, and keep that period short.
:::

## Two Products See the Same Estate Differently

:::fig columns
{"title":"How Each Product Models the World","alt":"Two columns. Maximo is built around assets and locations: a location can be a building, a route or a system, and can sit in several hierarchies. MRI Evolution is built around property and service: site, building, floor, space and asset, with help desk, contracts, service levels and planned maintenance around them.","cols":[{"title":"Maximo","icon":"network","color":"blue","fit":"Assets and locations","points":[["-","A location can be a building, a route or a system"],["-","One location, several hierarchies"],["-","PM records generate work orders"],["-","Job plans describe the work"]]},{"title":"MRI Evolution","icon":"building-2","color":"teal","fit":"Property and service","points":[["-","Site, building, floor, space, asset"],["-","Help desk, contracts, service levels"],["-","Planned maintenance (PPM) schedules"],["-","Suppliers and engineers"]]}]}
:::

The structure of MRI Evolution is close to the UK government standard for asset data, FM Standard 002. In Maximo, `LOCHIERARCHY` stores each hierarchy separately. Here is one invented building in a Maximo location tree:

```
BLDG-03                      (site-level location)
├── B03-WING                 public wing
│   ├── B03-WING-HVAC-Z1     climate zone 1 (a system, not a space)
│   ├── B03-WING-R01         room
│   └── B03-WING-EVENT       yearly event (temporary, used again each year)
├── B03-STORE                store
└── B03-ROUTE-FIRE           fire-door inspection route
```

Three of these nodes are not places. Each one needs a different home in MRI Evolution.

:::fig change
{"title":"Give Each Location Its Real Role","alt":"Three Maximo locations that are not places, each with its new home. The climate zone becomes an asset group or a system attribute. The yearly event becomes a reference on tasks. The fire-door route becomes a planned maintenance schedule that covers a set of doors.","left":"Location in Maximo","right":"Home in MRI Evolution","rows":[["fan","Climate zone","boxes","Asset group or system attribute"],["calendar","Yearly event","file-text","Reference on tasks"],["route","Fire-door route","calendar-check","PPM schedule for a set of doors"]]}
:::

:::case
{"title":"The Buildings That Were Not Buildings","what":"The first draft copied the location tree one to one. Reports counted an event and a fire route as buildings, and the help desk could not log a call against a real room.","why":"Systems, routes and events had been stored as locations in Maximo.","fix":"For every location, the team decided its **target role** first: building, floor, space, asset group, reference or schedule. It took a week of workshops and saved months."}
:::

## What MRI Evolution Expects From You

Public detail about the inside of MRI Evolution is thin. Treat target discovery as a work package with its own owner. Ask early for the data dictionary and the import templates for your exact version, and test your assumptions with a small pilot load.

:::fig chain
{"title":"The Published Route Into MRI Evolution","alt":"Five steps of the data migration method that MRI describes: extract the data, cleanse it, load it into import templates, upload the templates, and validate the result. The import templates are the highlighted step.","items":[["database","Extract","from Maximo"],["filter","Cleanse","fix or reject"],["file-spreadsheet","Fill templates","your main output"],["upload","Upload","by wave"],["circle-check","Validate","read it back"]],"key":2}
:::

MRI's service definition of January 2026 and its own pages also say this:

- **Hosting.** It is a hosted service on Microsoft SQL SERVER, with separate production and test subscriptions. Do not assume that you will get access to the database.
- **Sprints.** Parts can go live at the end of a sprint. This favours phases by function or building group. Some objects may load while others are still being configured.
- **Training.** MRI trains your trainers. End-user training is excluded unless you add it through change control. Budget for it, or the help desk learns the system on Go-Live morning.
- **Reporting.** It uses SQL Server Reporting Services and a dashboard tool, with Agora Insights for dashboards. Every Maximo report that you need must have an owner and a destination.
- **Version 7.** MRI announced it in March 2026, with a new menu, release notes in the product and an AI assistant (Agora Assistant). Menus can move between training and Go-Live, so plan your screenshots.
- **SFG20.** This is the UK standard for building maintenance. An API integration brings its schedules in as classifications and PPM templates. That changes your [load order](/insights-maximo-to-mri-evolution-guide-02-mapping-load-order).

### Objects That a General Plan Forgets

| FM need in MRI Evolution | Where it lives in Maximo 7.6.1.x | Why it matters |
|---|---|---|
| Open help-desk calls | `TICKET` (class `SR`), with `TKSTATUS` history | They carry service-level clocks; logged dates must survive |
| Cost codes and cost centres | `GLACCOUNT`, `CHARTOFACCOUNTS`, GL segments on work orders, PO lines and invoices | Finance reconciles value per code, not in total |
| SFG20 maintenance schedules | PMs and job plans, often with an SFG20 reference in a description, classification or attribute | Statutory (red) tasks must be 100% covered on day one |
| Fault codes | `FAILURECODE` and `FAILURELIST` (failure class, problem, cause, remedy) | Reactive-work analysis and contractor performance depend on them |
| Meter readings | `METER`, `ASSETMETER`, `MEASUREMENT` | Condition- and usage-based PPM needs the latest reading |
| Contracts and service levels | Service agreements, `SLA` and its commitments, often custom | Usually rebuilt, not migrated; but the open calls need them |

## Profile the Source Before Anyone Draws a Mapping

Run these queries on a read-only copy, never on production. They use standard Maximo tables. The syntax is SQL SERVER; DB2 and ORACLE need small changes.

### Work Orders by Internal Status and Age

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

An empty (`NULL`) internal status is a finding. It means a status value with no synonym row. If one label has two internal meanings, its rows appear twice here, so run the conflict check in [the scope article](/insights-maximo-to-mri-evolution-guide-01-scope-exclusions) first.

### Depth and Type of the Location Tree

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
-- A loop or a broken parent is never reached from the top, so this query hides it.
-- Compare the total with COUNT(*) of LOCHIERARCHY for the same sites and systems, and explain any difference.
```

The type at each depth (`OPERATING`, `REPAIR`, `STOREROOM`, `COURIER` and your own values) is the first sign of which nodes are places.

### Calls, Fault Codes and Cost Codes

```sql
-- Help-desk calls not yet in history (RESOLVED calls can be included: check each status)
SELECT t.status, COUNT(*) AS calls
FROM ticket t
WHERE t.class = 'SR' AND t.historyflag = 0
GROUP BY t.status;

-- Work orders not yet in history, with and without a failure class (problem codes: add w.problemcode the same way)
-- For open work only, join the WOSTATUS synonyms and leave out COMP, CLOSE and CAN.
SELECT CASE WHEN w.failurecode IS NULL THEN 'No failure class'
            ELSE 'Has failure class' END AS fault_coding,
       COUNT(*) AS work_orders
FROM workorder w
WHERE w.istask = 0 AND w.historyflag = 0
GROUP BY CASE WHEN w.failurecode IS NULL THEN 'No failure class' ELSE 'Has failure class' END;

-- GL accounts used on work and purchase-order lines not yet in history (for open work only, filter the status as above)
SELECT 'WO' AS source, w.glaccount, COUNT(*) AS rows_using_it
FROM workorder w WHERE w.historyflag = 0 AND w.glaccount IS NOT NULL GROUP BY w.glaccount
UNION ALL
SELECT 'POLINE', pl.gldebitacct, COUNT(*)
FROM poline pl
JOIN po p ON p.ponum = pl.ponum AND p.siteid = pl.siteid
        AND p.revisionnum = pl.revisionnum
WHERE p.historyflag = 0 AND pl.gldebitacct IS NOT NULL GROUP BY pl.gldebitacct;
```

The list of general ledger (GL) accounts is usually far shorter than the chart of accounts. In one invented estate, the chart held 4,000 accounts, but open work and open order lines used only 310. Finance needed two afternoons, not a month. Map what is used, not what exists.

If most open work has no failure class, fault coding is a design job, not a data job. Reports on reactive work then start from zero.

### Long Descriptions and Attachments

```sql
SELECT ldownertable, COUNT(*) AS long_descriptions
FROM longdescription
WHERE ldownertable IN ('WORKORDER','ASSET','LOCATIONS','PM','JOBPLAN','JOBTASK','TICKET')
GROUP BY ldownertable;

SELECT ownertable, COUNT(*) AS attachments
FROM doclinks GROUP BY ownertable;
```

`DOCLINKS` counts links, not files or gigabytes. Measure the file store separately, and count the broken links now. They are cheaper to find before the load than during it.

### Records That Can Fail at Load

Every row that these queries return can fail when you load it, or land in the wrong place. Found in week two, it costs minutes. Found in the third dry run, it costs a night.

```sql
-- Locations whose parent does not exist in the same site
SELECT 'ORPHAN LOCATION' AS finding, h.siteid, h.systemid, h.location, h.parent
FROM lochierarchy h
WHERE h.parent IS NOT NULL
  AND NOT EXISTS (SELECT 1 FROM locations p WHERE p.location = h.parent AND p.siteid = h.siteid);

-- Assets pointing at a location that no longer exists
SELECT 'ASSET ON MISSING LOCATION' AS finding, a.siteid, a.assetnum, a.location
FROM asset a
WHERE a.location IS NOT NULL
  AND NOT EXISTS (SELECT 1 FROM locations l WHERE l.location = a.location AND l.siteid = a.siteid);

-- Work not yet in history on inactive sites (for open work only, filter the status as above)
SELECT 'WORK ON INACTIVE SITE' AS finding, w.siteid, COUNT(*) AS work_orders
FROM workorder w JOIN site s ON s.siteid = w.siteid
WHERE w.historyflag = 0 AND w.istask = 0 AND s.active = 0
GROUP BY w.siteid;
```

:::tip
**Bring the results to the first workshop in one workbook.** Use one tab for each query, with columns for finding, owner and decision. Add a tab with the proposed role of each location, and a tab with your IBM support position and the months of dual running.
:::

## Agree Six Principles and Name the Owners

:::fig quad
{"title":"Six Principles for the Whole Programme","alt":"Six principles. No orphan records: each is migrated, excluded, rejected or archived. Business rules first: an owner decides, then it becomes SQL. Keep the Maximo code on every migrated record. Load in order of dependency. Reconcile in both directions. Archive before switching Maximo off.","items":[["search","No orphan records","Each one is moved, excluded, rejected or archived","blue"],["handshake","Business rules first","An owner decides, then it becomes SQL","teal"],["key","Keep the Maximo code","On every migrated record","purple"],["layers","Load in order","References first, transactions last","yellow"],["arrow-right-left","Check both ways","Source to target, target to source","coral"],["archive","Archive before switch-off","And prove that it is complete","green"]]}
:::

Without owners, the results of every query are only an interesting spreadsheet.

| Role | Owns |
|---|---|
| Data owner per object (estates, assets, planning, finance, help desk) | Scope rules, value maps, sign-off |
| Migration lead | Ledger, dry-run plan, evidence pack |
| Maximo specialist | Source profiling, extraction, Maximo-side SQL |
| MRI Evolution configuration lead | Target model, import templates, validation |
| Records manager | Retention, archive, legal hold |
| Help-desk lead | Open-call cut-over, user readiness |

Each stage has its own article:

| Stage | Question it answers |
|---|---|
| [Scope](/insights-maximo-to-mri-evolution-guide-01-scope-exclusions) | What moves, what stays, and who signed it? |
| [Mapping](/insights-maximo-to-mri-evolution-guide-02-mapping-load-order) | Where does each object land, and in what order? |
| [Architecture](/insights-maximo-to-mri-evolution-guide-03-architecture-costs) | How do data move, with which tools, at what cost? |
| [Reconciliation](/insights-maximo-to-mri-evolution-guide-04-reconciliation) | How do we prove it? |
| [Readiness](/insights-maximo-to-mri-evolution-guide-05-pitfalls-lessons) | What will break on day one? |
| [Retirement](/insights-maximo-to-mri-evolution-guide-06-archiving-retiring-maximo) | How do we switch Maximo off safely? |

## Check That You Are Ready to Start

:::warn
**Three expensive habits.** “Bring everything” fills the new system with history that nobody can use, and makes reconciliation impossible. Expecting workflows to move wastes months. Leaving finance to the end delays every cost code, because each one needs a mapping and an owner from the first workshop.
:::

:::checklist
{"items":[["file-text","The decision is recorded: replacement, not upgrade, and why"],["shield","IBM support is confirmed for the period when both systems run, with the fix pack level"],["users","Each object has a data owner, including finance and help desk"],["scan-search","The profiling queries have run on a read-only copy, and each finding has an owner"],["map-pin","The rule for location roles is agreed"],["target","Target discovery is open: templates, mandatory fields, validation, exports"],["list-checks","The SFG20 licence and integration route are confirmed"],["archive","The archive and records owner is named before the first dry run"]]}
:::

## Sources

- [IBM Support, end of support for Maximo Asset Management 7.6.1.x](https://www.ibm.com/support/pages/node/6570953)
- [IBM Community, end dates of base and extended support for Maximo 7.6.x](https://community.ibm.com/community/user/discussion/important-update-for-ibm-maximo-users)
- [IBM Support, lifecycle entry for Maximo Asset Management 7.6.1.x](https://www.ibm.com/support/pages/node/6573081)
- [IBM Support, IBM Sustained Support](https://www.ibm.com/support/pages/node/7008619)
- [MRI Software, MRI Evolution v7, 31 March 2026](https://www.mrisoftware.com/ae/blog/mri-evolution-v7-your-key-to-a-connected-ecosystem/)
- [MRI Evolution, G-Cloud 15 service definition, January 2026](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/709203/231765895062207-service-definition-document-2026-01-27-1906.pdf)
- [SFG20 and MRI, integration webinar](https://www.sfg20.co.uk/dpp/webinar/mri)
- [GOV.UK, Facilities Management Standard 002: Asset Data](https://www.gov.uk/government/publications/facilities-management-standards-for-govs-004-property/facilities-management-standard-002-asset-data)
- [IBM Documentation, Maximo 7.6.1 REST data import and export](https://www.ibm.com/docs/SSWT9A_7.6.1.2/com.ibm.mif.doc/gp_intfrmwk/rest_api/c_export_impo_data.html)
