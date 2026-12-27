---
title: Maximo to MRI Evolution: Map the Objects, Then Load Them in Order
lead: Give every Maximo record the right home in MRI Evolution, and never load a record before the one it points to. You get the correct key for each object, the mapping table, the SQL checks and a load plan in seven waves.
theme: evolution
photo: fiber
---
## One Wrong Key Can Merge Four Plant Rooms

:::case
{"title":"Boilers From Four Cities in One Room","what":"Four sites each had a plant room called PLANT-01. After the load, all four had become one room. A technician was about to be sent to service a chiller three hundred miles away.","why":"The mapping used the location code as the key. In Maximo, a location code is unique inside one site, not across sites.","fix":"The key became site plus location. A simple check after the wave, locations for each building in source and target, found the error in a dry run. The fix took ten minutes."}
:::

:::fig change
{"title":"Add the Site to the Key","alt":"Effect of the key on four plant rooms. With the key PLANT-01, four rooms become one, boilers of four sites share a room and maintenance follows them to the wrong place. With the site added to the key, four rooms stay four, each boiler stays in its own site and maintenance goes to the right city.","left":"Key without the site","right":"Key with the site","rows":[["key","PLANT-01","key","SITE-A|PLANT-01"],["building","Four rooms become one","building-2","Four rooms stay four"],["triangle-alert","Work goes to the wrong city","map-pin","Work goes to the right city"]]}
:::

## Keep Fields and Values in Two Separate Maps

:::fig columns
{"title":"Two Layers of Mapping","alt":"Two layers. The structural map says which source field lands in which target field; it has one row for each target field and belongs to the migration analyst with the MRI Evolution configuration lead. The value map says which source value becomes which target value, for lists such as statuses, priorities, trades and cost codes; the data owner of each list decides.","cols":[{"title":"Structural map","icon":"table-2","color":"blue","fit":"Which field goes where?","points":[["-","One row for each target field"],["-","A technical job"],["-","Analyst and configuration lead"]]},{"title":"Value map","icon":"arrow-right-left","color":"purple","fit":"Which value becomes which?","points":[["-","Statuses, priorities, trades, asset types"],["-","Cost codes, fault codes, units"],["-","A business job: the list owner decides"]]}]}
:::

For example, a planner decides if Maximo priority 2 is a P2 or a P3 in the new service levels. Finance decides which cost code replaces an old account. Keep these maps in tables, not in code. Owners can then review them, and the pipeline reads exactly what was approved.

All SQL in this article is for a SQL SERVER staging database. The schema `src` holds the copy of Maximo, `stg` holds the records in scope, and `map` holds the approved decisions. Test it on a copy, and confirm table and column names for your release.

```sql
CREATE TABLE map.value_map (
  list_name     varchar(40)  NOT NULL,  -- 'WO_PRIORITY', 'GL_TO_COSTCODE', 'FAILURE_TO_FAULT'
  source_value  varchar(100) NOT NULL,
  target_value  varchar(100) NOT NULL,
  map_version   int          NOT NULL,
  approved_by   varchar(100) NOT NULL,
  CONSTRAINT pk_value_map PRIMARY KEY (list_name, source_value, map_version));

-- Gate: every value used by in-scope records must have a mapping
-- More than one organisation? Use ORGID + '|' + GLACCOUNT here, in the join and in the map
SELECT 'GL_TO_COSTCODE' AS list_name, w.glaccount AS unmapped_value, COUNT(*) AS records
FROM stg.wo_in_scope w
LEFT JOIN map.value_map m ON m.list_name = 'GL_TO_COSTCODE' AND m.source_value = w.glaccount
                         AND m.map_version = @approved_version   -- the version the owner signed
WHERE w.glaccount IS NOT NULL AND m.source_value IS NULL
GROUP BY w.glaccount;   -- expected: no rows
```

:::warn
**A missing value must stop the pipeline.** Do not fall back to a default. Defaults put records on a catch-all cost code or a “General” trade, and nobody notices until month-end.
:::

## Build Each Key at the Level Where It Is Unique

Every migrated record carries its Maximo key in a legacy-reference field. You can then trace it back in seconds. The key must include every column that makes the record unique **in Maximo**, and those columns differ.

| Object | Unique at | Legacy reference |
|---|---|---|
| Location | Site | `SITEID\|LOCATION` |
| Asset | Site | `SITEID\|ASSETNUM` |
| Work order | Site | `SITEID\|WONUM` |
| PM | Site | `SITEID\|PMNUM` |
| Purchase order | Site | `SITEID\|PONUM\|REVISIONNUM` |
| Service request | Global, with its class | `SR\|TICKETID` |
| Item | Item set | `ITEMSETID\|ITEMNUM` |
| Company | Company set or organisation | `COMPANYSETID\|COMPANY` or `ORGID\|COMPANY` |
| Craft (trade) | Organisation | `ORGID\|CRAFT` |
| Person | Global | `PERSONID` |
| GL account | Organisation | `ORGID\|GLACCOUNT` |
| Failure code | Organisation | `ORGID\|FAILURECODE` |
| Classification | Global, with optional organisation and site | `CLASSSTRUCTUREID` and the path |

The site of a service request is an attribute, not part of its key. For companies, the choice depends on your configuration.

:::warn
**Do not add the site everywhere.** A site key on items, companies or trades does not exist in Maximo, and it splits one supplier into four.
:::

```sql
-- Proof that a candidate key is unique in the source (run per object)
SELECT siteid, location, COUNT(*) AS copies
FROM src.locations
GROUP BY siteid, location
HAVING COUNT(*) > 1;            -- expected: no rows

-- And proof that the code alone is NOT unique (why the site must be in the key)
SELECT location, COUNT(DISTINCT siteid) AS sites_using_code
FROM src.locations
GROUP BY location
HAVING COUNT(DISTINCT siteid) > 1
ORDER BY sites_using_code DESC;
```

After Go-Live, lock the legacy-reference field. It is the only link back to Maximo and to the archive.

Records in MRI Evolution also point to each other with identifiers that the system manages itself. These can differ between environments. Agree with your provider how each load resolves them. Never reuse a prepared load file from one environment in another.

## Decide Where Each Object Lands

The target names below are generic. Confirm them for your release.

| Maximo 7.6.1.x object | MRI Evolution entity (generic; confirm names for your release) | Key points |
|---|---|---|
| Sites, building-level locations | Properties and buildings | Building rule decides which locations are buildings |
| Lower locations | Floors, spaces, zones | Reshape by role, see below |
| Assets, `ASSETSPEC` | Assets and attributes | Pivot specification rows to attribute columns |
| Classifications | Asset types, categories, attributes | Most debated list; SFG20 may supply it, see below |
| Crafts, skills, labour, persons | Trades, engineers, resources | Leavers only if referenced by open work |
| Companies | Suppliers, manufacturers, contractors | De-duplicate across organisations |
| `GLACCOUNT`, GL components | Cost codes, cost centres | Value map owned by finance; only accounts in use |
| `FAILURECODE`, `FAILURELIST` | Fault and problem codes | Flatten the hierarchy |
| `TICKET` class `SR` | Help-desk calls | Original logged dates and targets preserved |
| PMs, job plans, routes | PPM schedules and task instructions | SFG20 reference where it exists |
| `METER`, `ASSETMETER`, `METERREADING`, `MEASUREMENT` | Meters and readings (confirm support for your release) | Latest reading, and the reading at the last service; not history |
| Work orders and tasks | Tasks or jobs | Open work only; tasks follow parents |
| PO, PO lines, invoices | Purchase orders, invoices | Current revision; outstanding value |
| Items, inventory, balances | Parts, stores, stock | Opening balances at cut-off |
| `LONGDESCRIPTION`, `DOCLINKS` | Notes, documents | Often forgotten; size early |

For part-received orders, move the outstanding quantities and values. The received and paid history goes to the archive. Decide also how work logs, planned labour and partial costs travel: as lines, as a note, or only in the archive.

## Turn the Location Tree Into Buildings

MRI Evolution expects something close to site, building, floor, space and asset. Maximo trees can be deeper, flatter, or mixed with systems and routes. Decide the role of each location first, then map its fields.

:::fig quad
{"title":"Six Roles for a Maximo Location","alt":"Six possible roles for a location. Building, floor and space are real places. An asset group holds a system such as a climate zone. A reference holds an event and is noted on tasks. A schedule holds an inspection route and becomes planned maintenance.","items":[["building-2","Building","A real place, filed under a site","blue"],["layers","Floor","A real level inside a building","sky"],["map-pin","Space","A room or zone on a floor","teal"],["boxes","Asset group","A system, not a place","purple"],["file-text","Reference","An event, noted on tasks","yellow"],["calendar-check","Schedule","An inspection route","coral"]]}
:::

Each location also needs its **nearest building**. `LOCANCESTOR` already stores every ancestor of every location, so one query is enough:

```sql
-- Nearest ancestor that is classified as a building (role table maintained by the estates owner)
WITH anc AS (
  SELECT a.siteid, a.location, a.ancestor,
         ROW_NUMBER() OVER (PARTITION BY a.siteid, a.location
                            ORDER BY d.depth DESC) AS rn
  FROM src.locancestor a
  JOIN map.location_role r ON r.siteid = a.siteid AND r.location = a.ancestor AND r.role = 'BUILDING'
  JOIN stg.location_depth d ON d.siteid = a.siteid AND d.location = a.ancestor
  WHERE a.systemid = @primary_system)
SELECT siteid, location, ancestor AS building
FROM anc WHERE rn = 1;
```

`@primary_system` is the code of your main location system in Maximo. `stg.location_depth` holds the depth of each location in the main tree. You compute it once, with the query in [the overview article](/insights-maximo-to-mri-evolution-guide-00-overview). Taking the **deepest** building handles a campus where the site itself is typed as a building.

The estates owner then reviews three lists: locations with no building, locations under more than one building, and buildings with no floors. Correct them in the role table, with the owner's name on each decision, not in code.

```sql
-- Exception list 1: in-scope locations with no building ancestor
SELECT l.siteid, l.location, l.description, r.role
FROM stg.location_in_scope l
LEFT JOIN map.location_role r ON r.siteid = l.siteid AND r.location = l.location
WHERE COALESCE(r.role, '') <> 'BUILDING'
  AND NOT EXISTS (SELECT 1
                  FROM src.locancestor a
                  JOIN map.location_role b ON b.siteid = a.siteid AND b.location = a.ancestor
                                          AND b.role = 'BUILDING'
                  WHERE a.siteid = l.siteid AND a.location = l.location
                    AND a.systemid = @primary_system);
```

Expect a long list the first time. In an invented estate of 2,000 locations, 160 had no building above them: rooftop plant, car parks, external lighting. Most became assets or spaces under the nearest real building. A few became new buildings.

## Bring Numbers to the Classification Workshop

Maximo stores each specification value as a row in `ASSETSPEC`. Import templates usually want columns. Turn only the approved attributes into columns:

```sql
SELECT s.siteid, s.assetnum,
       MAX(CASE WHEN s.assetattrid = 'RATED-KW'   THEN CAST(s.numvalue AS varchar(40)) END) AS rated_kw,
       MAX(CASE WHEN s.assetattrid = 'REFRIGERANT' THEN s.alnvalue END)                  AS refrigerant,
       MAX(CASE WHEN s.assetattrid = 'INSTALL-YR' THEN CAST(s.numvalue AS varchar(40)) END) AS install_year
FROM src.assetspec s
JOIN stg.asset_in_scope a ON a.siteid = s.siteid AND a.assetnum = s.assetnum
GROUP BY s.siteid, s.assetnum;
```

Before the workshop, measure how many assets use each class, and how many attributes are really filled. In an invented estate, twelve classes held 80% of all assets, while forty classes held fewer than five assets each. One attribute was filled on 4% of assets.

Merge tiny classes, and drop attributes that nobody fills. For each other attribute, agree one rule: map it, merge it, move it to a notes field, or keep it only in the archive.

```sql
-- Coverage per class and attribute, in-scope assets only
SELECT c.classificationid, s.assetattrid,
       (SELECT COUNT(*) FROM stg.asset_in_scope x
        JOIN src.classstructure cx ON cx.classstructureid = x.classstructureid
        WHERE cx.classificationid = c.classificationid) AS assets_in_class,
       COUNT(DISTINCT a.assetnum + '|' + a.siteid) AS assets_with_attribute,
       SUM(CASE WHEN s.numvalue IS NOT NULL OR NULLIF(LTRIM(s.alnvalue), '') IS NOT NULL
                THEN 1 ELSE 0 END) AS values_filled
FROM stg.asset_in_scope a
JOIN src.classstructure c ON c.classstructureid = a.classstructureid
LEFT JOIN src.assetspec s ON s.siteid = a.siteid AND s.assetnum = a.assetnum
GROUP BY c.classificationid, s.assetattrid
ORDER BY assets_in_class, c.classificationid;

-- Numeric attributes held as text (e.g. '15 kW'): these fail a numeric template column
SELECT s.assetattrid, s.alnvalue, COUNT(*) AS rows_affected
FROM src.assetspec s
WHERE s.assetattrid IN ('RATED-KW', 'INSTALL-YR')   -- your attributes that go to a numeric column
  AND s.numvalue IS NULL
  AND s.alnvalue IS NOT NULL AND TRY_CAST(s.alnvalue AS decimal(18,4)) IS NULL
GROUP BY s.assetattrid, s.alnvalue;
```

Put in the list every attribute that goes to a numeric column. A value such as “15 kW” is held as text, so check these before the load.

## Choose One Route for SFG20

SFG20 is the UK maintenance standard for building services. It has over 1,500 schedules across more than 110 asset classes, and marks statutory tasks in red. An API integration can bring its schedules into MRI Evolution and create classifications and PPM (planned maintenance) templates from them.

:::fig matrix
{"title":"Who Creates the Classifications?","alt":"Two routes compared. With the SFG20 integration, SFG20 creates the classes and PPM templates, Maximo classes map to SFG20 classes, and the same lists must not be loaded by template. With import templates, your team creates the target types and loads them, Maximo classes map to those types, and the integration must not create the same lists.","heads":["SFG20 integration","Import templates"],"rows":[{"icon":"cog","label":"Who creates them","color":"blue","cells":["SFG20 creates classes and PPM templates","Your team defines and loads them"]},{"icon":"arrow-right-left","label":"Value map","color":"purple","cells":["Maximo class to SFG20 class","Maximo class to your target type"]},{"icon":"triangle-alert","label":"Do not","color":"coral","cells":["Load the same list by template","Create the same list by API"]}]}
:::

Decide one route for each list, and record it in the load plan. Check criticality too: an asset under a statutory SFG20 schedule must end up with a statutory schedule.

Some Maximo PMs or job plans already carry an SFG20 reference. This query finds them:

```sql
SELECT pm.siteid, pm.pmnum, pm.description, pm.frequency, pm.frequnit,
       jp.jpnum, jp.description AS job_plan,
       CASE WHEN jp.description LIKE '%SFG20%' OR pm.description LIKE '%SFG20%' THEN 'REFERENCED' ELSE 'NONE' END AS sfg20_ref
FROM src.pm pm
LEFT JOIN src.jobplan jp ON jp.jpnum = pm.jpnum AND jp.orgid = pm.orgid
                        AND (jp.siteid = pm.siteid OR jp.siteid IS NULL)
                        AND jp.pluscrevnum = pm.pluscjprevnum   -- confirm both columns; no revision, no match
WHERE EXISTS (SELECT 1 FROM src.synonymdomain s           -- internal value, never the label
              WHERE s.domainid = 'PMSTATUS' AND s.value = pm.status AND s.maxvalue = 'ACTIVE');
```

The result is a start for a planner's review, not a mapping. Check the frequency units: every 3 weeks is not a quarterly task. Carry the last-done and next-due dates as well, or the new system creates a wave of overdue work on day one. Decide also what happens to seasonal windows and job plan sequences. Then generate the next three months of schedules on a pilot before the full load.

## Map Fault Codes, Cost Codes, Meters and Calls

Maximo stores a failure hierarchy in `FAILURELIST`, with descriptions in `FAILURECODE`. Fault coding in a CAFM system is usually flatter.

:::fig chain
{"title":"Map the Problem Level","alt":"The Maximo failure hierarchy as four boxes: failure class, problem, cause and remedy. The problem level is highlighted, because it maps to the target fault code. The failure class stays as an attribute if reports need it. Cause and remedy are dropped unless open work depends on them.","items":[["layers","Failure class","attribute, if needed"],["triangle-alert","Problem","becomes the fault code"],["search","Cause","normally dropped"],["wrench","Remedy","normally dropped"]],"key":1,"note":"Keep cause and remedy only if open work depends on them."}
:::

```sql
SELECT fl.orgid, fc_class.failurecode AS failure_class, fc_prob.failurecode AS problem, COUNT(w.wonum) AS open_wos
FROM src.failurelist fl
JOIN src.failurecode fc_prob ON fc_prob.failurecode = fl.failurecode AND fc_prob.orgid = fl.orgid
JOIN src.failurelist parent ON parent.failurelist = fl.parent AND parent.orgid = fl.orgid
JOIN src.failurecode fc_class ON fc_class.failurecode = parent.failurecode AND fc_class.orgid = parent.orgid
LEFT JOIN stg.wo_in_scope w ON w.orgid = fl.orgid
                           AND w.problemcode = fl.failurecode AND w.failurecode = parent.failurecode
WHERE fl.type = 'PROBLEM'
GROUP BY fl.orgid, fc_class.failurecode, fc_prob.failurecode
ORDER BY open_wos DESC;
```

**Cost codes.** Map only the accounts used by open work, open order lines, open invoices and stock. Finance owns the map. A closed or invalid account on an open record is a conflict for the [scope register](/insights-maximo-to-mri-evolution-guide-01-scope-exclusions), never a case for a default.

**Meters.** Move active meters on migrated assets, with the latest reading and its date. For usage-based maintenance, also move the reading at the last service. The history goes to the archive. Without the latest reading, usage-based maintenance starts from zero. The query below returns the latest reading only. Take the reading at the last service from the meter data of the PM, in `PMMETER`.

```sql
SELECT am.siteid, am.assetnum, am.metername, m.metertype,
       am.lastreading, am.lastreadingdate
FROM src.assetmeter am
JOIN src.meter m ON m.metername = am.metername
JOIN stg.asset_in_scope a ON a.siteid = am.siteid AND a.assetnum = am.assetnum
WHERE am.active = 1;
```

**Open help-desk calls.** Keep the original reported date, the target dates and the priority. Load calls last, after the buildings, assets, trades and fault codes that they use.

## Load in Seven Waves and Stop on a Failed Check

:::fig steps
{"title":"Seven Waves, With a Check After Each","alt":"Seven load waves in order: reference values; trades, skills and asset types; suppliers and people; buildings, floors and spaces; assets and meters; parts, stock and PPM schedules; open calls, tasks, orders and invoices. Wave five is marked, because in an invented dry run it stopped on 214 assets whose building had been rejected in wave four.","items":[["list-checks","Reference values"],["wrench","Trades, skills, asset types"],["users","Suppliers and people"],["building-2","Buildings, floors, spaces"],["box","Assets and meters"],["calendar-check","Parts, stock, PPM schedules"],["headphones","Open calls, tasks, orders, invoices"]],"hot":4,"hotlabel":"214 assets failed","note":"Illustrative figures."}
:::

| Wave | Content | Depends on | Check before next wave |
|---|---|---|---|
| 1 | Reference values: statuses, priorities, units, cost codes, fault codes | None | Every value map target exists in the environment |
| 2 | Trades, skills, asset types and attributes (or SFG20 classifications via API) | 1 | Every mapped asset type exists |
| 3 | Suppliers, manufacturers, contractors, people | 1, 2 | No duplicate supplier legacy keys |
| 4 | Buildings, then floors, then spaces | 1, 3 | Counts per building and level equal to plan |
| 5 | Assets, attributes, meters, latest readings | 2, 4 | Every asset placed; no placeholder building |
| 6 | Parts and stock; PPM instructions and schedules | 2, 3, 5 | Schedule count and frequency per SFG20 reference |
| 7 | Open calls, open tasks, purchase orders, invoices | All | Ledger closes; no orphan references |

In that dry run, wave 5 failed on 214 assets, because wave 4 had rejected their building for an address format error. Starting wave 6 anyway would have created 1,100 schedules on missing assets. Stopping cost an afternoon.

Write a runbook for each wave: checks before, load steps, checks after and rollback. Time every wave in every dry run. In the same example, reference data took about twenty minutes, buildings an hour, assets four hours, and open transactions most of a night. These times become your cut-over plan. The slowest wave shows where tuning pays.

## Check the Mapping Before the First Load

:::checklist
{"items":[["key","The unique level of each object is confirmed, and the key format is agreed"],["table","Value maps are in tables, with versions and approvals"],["octagon-alert","An unmapped value stops the pipeline"],["map-pin","Estates owns the role table, and the nearest-building query has run"],["chart-column","Attribute coverage was measured before the workshop"],["route","Each SFG20 list has one route, with no double loading"],["handshake","Fault codes, cost codes, meters and open calls are signed"],["timer","Seven waves are planned, with a check and a time for each"],["lock","The legacy reference is locked after Go-Live"]]}
:::

:::tip
Keep one mapping workbook for the programme: keys, fields, one tab for each value map, location roles and the wave plan. Load the approved value maps from it straight into `map.value_map`.
:::

Next, choose [the architecture, the tools and the budget](/insights-maximo-to-mri-evolution-guide-03-architecture-costs).

## Sources

- [SFG20, what SFG20 is](https://www.sfg20.co.uk/what-is-sfg20)
- [SFG20 and MRI, integration webinar](https://www.sfg20.co.uk/dpp/webinar/mri)
- [GOV.UK, Facilities Management Standard 002: Asset Data](https://www.gov.uk/government/publications/facilities-management-standards-for-govs-004-property/facilities-management-standard-002-asset-data)
- [MRI Evolution, G-Cloud 15 service definition](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/709203/231765895062207-service-definition-document-2026-01-27-1906.pdf)
- [IBM Documentation, Maximo 7.6.1 REST data import and export](https://www.ibm.com/docs/SSWT9A_7.6.1.2/com.ibm.mif.doc/gp_intfrmwk/rest_api/c_export_impo_data.html)
