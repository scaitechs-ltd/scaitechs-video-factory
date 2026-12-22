# Four Plant Rooms, One Building: Object Mapping and Load Order from Maximo 7.6.1.x to MRI Evolution

*Maximo to MRI Evolution migration series · Flavio Negri, SCAITECHS LTD*

A hotel group ran four city hotels on one Maximo system, one site per hotel. Each site had, sensibly, a location called `PLANT-01` for its main plant room. The first mapping draft used the location code as the legacy reference in MRI Evolution. When the wave that loads buildings and spaces ran, the four plant rooms collapsed into one, under whichever hotel loaded first. Boilers from four cities now sat in a single room. Planned maintenance for all four followed them. A technician in one city was about to be sent, on paper, to service a chiller three hundred miles away.

Nothing was wrong with the data. The **key** was wrong. Maximo locations are unique within a site, not across sites, and the mapping had forgotten that.

It was not a technician who found it. It was a dull check run after the wave: locations per building, source against target. Three hotels were each one plant room short and one hotel had four. A ten-minute fix in a dry run instead of a Go-Live incident.

This article covers the two layers of mapping, keys and traceability, the object-by-object matrix including the UK FM objects (help-desk calls, cost codes, fault codes, SFG20 schedules, meter readings), reshaping a Maximo location hierarchy into buildings, and the load order that stops a record arriving before the record it points to.

All organisations and numbers are synthetic. MRI Software is not affiliated with SCAITECHS LTD.

---

## 1. Two layers of mapping

| Layer | Question | Artefact | Owner |
|---|---|---|---|
| Structural | Which source object and field lands in which target entity and field? | Mapping matrix, one row per target field | Migration analyst with the MRI Evolution configuration lead |
| Value | Which source value becomes which target value? | Value maps: statuses, priorities, trades, asset types, cost codes, fault codes, units | Data owner per list |

Structural mapping is a technical job. Value mapping is a business job: a planner decides whether Maximo priority 2 is a P2 or a P3 in the new service levels; finance decides which cost code an old GL account becomes. Keep value maps in tables, not in code, so owners can review them and the pipeline reads exactly what was approved.

```sql
CREATE TABLE map.value_map (
  list_name     varchar(40)  NOT NULL,  -- 'WO_PRIORITY', 'GL_TO_COSTCODE', 'FAILURE_TO_FAULT'
  source_value  varchar(100) NOT NULL,
  target_value  varchar(100) NOT NULL,
  map_version   int          NOT NULL,
  approved_by   varchar(100) NOT NULL,
  CONSTRAINT pk_value_map PRIMARY KEY (list_name, source_value, map_version));

-- Gate: every value used by in-scope records must have a mapping
SELECT 'GL_TO_COSTCODE' AS list_name, w.glaccount AS unmapped_value, COUNT(*) AS records
FROM stg.wo_in_scope w
LEFT JOIN map.value_map m ON m.list_name = 'GL_TO_COSTCODE' AND m.source_value = w.glaccount
WHERE w.glaccount IS NOT NULL AND m.source_value IS NULL
GROUP BY w.glaccount;   -- expected: no rows
```

A missing value map should stop the pipeline, not fall back to a default. Defaults are how records end up on a catch-all cost code or a "General" trade that nobody notices until month-end.

## 2. Keys: the level each object is unique at

Every migrated record carries its Maximo key into a legacy-reference field in MRI Evolution, so any record can be traced back in seconds. The key must include every column that makes the record unique **in Maximo**, and those columns differ by object.

| Object | Unique in Maximo at | Legacy reference to carry |
|---|---|---|
| Location, asset, work order, PM, PO | Site (`SITEID`) | `SITEID|LOCATION`, `SITEID|ASSETNUM`, `SITEID|WONUM`, `SITEID|PMNUM`, `SITEID|PONUM|REVISIONNUM` |
| Service request (`TICKET`) | Global, with its class | `SR|TICKETID` (a ticket's site is an attribute, not part of its key) |
| Item | Item set (`ITEMSETID`) | `ITEMSETID|ITEMNUM` |
| Company (supplier, manufacturer) | Company set or organisation | `COMPANYSETID|COMPANY` or `ORGID|COMPANY` per your configuration |
| Craft (trade) | Organisation | `ORGID|CRAFT` |
| Person | Global | `PERSONID` |
| GL account | Organisation | `ORGID|GLACCOUNT` |
| Failure code | Organisation | `ORGID|FAILURECODE` |
| Classification | Global (with optional org and site) | `CLASSSTRUCTUREID` plus the hierarchy path for readability |

The hotel group's fix was a one-line change to the location key: `SITEID|LOCATION` instead of `LOCATION`. The lesson is wider: a viewer who copies `SITEID|...` onto items, companies or crafts will build keys that do not exist in Maximo and will split one supplier into four. Check the uniqueness level per object.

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

*Illustrator: four hotel silhouettes on a UK map, each with a "PLANT-01" tag. Arrows from all four converge on one target building and four boiler icons pile into one room. Then the tags rewrite to "LON|PLANT-01", "MAN|PLANT-01" and so on, and the boilers fly back to their own cities.*

## 3. The object mapping matrix

| Maximo 7.6.1.x object | MRI Evolution entity (generic; confirm names for your release) | Key points |
|---|---|---|
| Sites, building-level locations | Properties and buildings | Building rule decides which locations are buildings |
| Lower locations | Floors, spaces, zones | Reshape by role (section 4) |
| Assets, `ASSETSPEC` | Assets and attributes | Pivot specification rows to attribute columns |
| Classifications | Asset types, categories, attributes | Most debated list; SFG20 may supply it (section 6) |
| Crafts, skills, labour, persons | Trades, engineers, resources | Leavers only if referenced by open work |
| Companies | Suppliers, manufacturers, contractors | De-duplicate across organisations |
| `GLACCOUNT`, GL components | Cost codes, cost centres | Value map owned by finance; only accounts in use |
| `FAILURECODE`, `FAILURELIST` | Fault and problem codes | Hierarchy flattening (section 7) |
| `TICKET` class `SR` | Help-desk calls | Original logged dates and targets preserved |
| PMs, job plans, routes | PPM schedules and task instructions | SFG20 reference where it exists |
| `METER`, `ASSETMETER`, `MEASUREMENT` | Meters and readings (confirm support for your release) | Latest reading, not history |
| Work orders and tasks | Tasks or jobs | Open work only; tasks follow parents |
| PO, PO lines, invoices | Purchase orders, invoices | Current revision; outstanding value |
| Items, inventory, balances | Parts, stores, stock | Opening balances at cut-off |
| `LONGDESCRIPTION`, `DOCLINKS` | Notes, documents | Often forgotten; size early |

## 4. Reshaping the location hierarchy into buildings

MRI Evolution expects something close to site, building, floor, space, asset. Maximo hierarchies are deeper, shallower or mixed with systems and routes. Decide each location's **role** first (building, floor, space, asset group, reference, schedule), then map fields.

For every in-scope location you need its **nearest building ancestor**: the building that MRI Evolution will file it under. `LOCANCESTOR` holds every ancestor of every location per location system, so this is one query rather than a recursive walk:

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

`stg.location_depth` is the depth of each location in the primary hierarchy (computed once with the recursive query from the series overview). Taking the **deepest** building ancestor handles campuses where a site-level location is itself typed as a building.

Then produce the exception list the estates owner reviews: locations with no building ancestor, locations under more than one building in different systems, and buildings with no floors. Do not fix these in code; fix them in the role table, with the owner's name against each decision.

Expect the list to be long the first time. In a synthetic estate of 2,000 locations, the first run flagged 160 with no building above them: rooftop plant, car parks, external lighting. Most became assets or spaces under the nearest real building; a handful became new buildings.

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

Once a record carries its legacy reference in MRI Evolution, lock that field. After Go-Live it is the only thread back to Maximo and to the archive.

## 5. Classifications and attributes

Maximo stores specification values as rows in `ASSETSPEC` (one row per asset and attribute). Target templates usually want columns. Pivot only the attributes in the approved attribute map:

```sql
SELECT s.siteid, s.assetnum,
       MAX(CASE WHEN s.assetattrid = 'RATED-KW'   THEN CAST(s.numvalue AS varchar(40)) END) AS rated_kw,
       MAX(CASE WHEN s.assetattrid = 'REFRIGERANT' THEN s.alnvalue END)                  AS refrigerant,
       MAX(CASE WHEN s.assetattrid = 'INSTALL-YR' THEN CAST(s.numvalue AS varchar(40)) END) AS install_year
FROM src.assetspec s
JOIN stg.asset_in_scope a ON a.siteid = s.siteid AND a.assetnum = s.assetnum
GROUP BY s.siteid, s.assetnum;
```

Bring coverage numbers to the classification workshop: for each Maximo class, how many in-scope assets use it and how many of its attributes are actually populated. In a synthetic estate, forty classes held fewer than five assets each while twelve classes held 80% of all assets, and one attribute was filled on 4% of assets. Forty tiny classes are a sign to merge; an attribute nobody fills is a sign to drop.

```sql
-- Coverage per class and attribute, in-scope assets only
SELECT c.classificationid, s.assetattrid,
       COUNT(DISTINCT a.assetnum + '|' + a.siteid) AS assets_in_class,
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
JOIN src.assetattribute aa ON aa.assetattrid = s.assetattrid AND aa.orgid = s.orgid
WHERE aa.datatype = 'NUMERIC' AND s.numvalue IS NULL
  AND s.alnvalue IS NOT NULL AND TRY_CAST(s.alnvalue AS decimal(18,4)) IS NULL
GROUP BY s.assetattrid, s.alnvalue;
```

`ASSETATTRIBUTE` is defined per organisation in a standard installation; confirm its key columns on your release before running the second query.

## 6. SFG20 and the load order

SFG20 is the UK maintenance-specification standard for building services: over 1,500 schedules across more than 110 asset classes, with tasks flagged red where they are statutory. SFG20 and MRI describe an API integration that brings schedules into MRI Evolution and creates classifications and PPM templates from them.

That integration changes your migration in two ways:

1. **Classification source.** If SFG20 creates the asset classifications, your Maximo classes map *to* SFG20 classes, not into new target types. Build the value map Maximo class → SFG20 class, and check criticality: a Maximo asset under a statutory SFG20 schedule must end up with a statutory schedule.
2. **Double loading.** Do not load the same classifications or PPM templates through import templates as well. Decide one route per list and record it in the wave plan.

Where Maximo PMs or job plans already carry an SFG20 schedule reference (often in a description, a classification attribute or a job-plan field), extract it:

```sql
SELECT pm.siteid, pm.pmnum, pm.description, pm.frequency, pm.frequnit,
       jp.jpnum, jp.description AS job_plan,
       CASE WHEN jp.description LIKE '%SFG20%' OR pm.description LIKE '%SFG20%' THEN 'REFERENCED' ELSE 'NONE' END AS sfg20_ref
FROM src.pm pm
LEFT JOIN src.jobplan jp ON jp.jpnum = pm.jpnum AND jp.orgid = pm.orgid
                        AND (jp.siteid = pm.siteid OR jp.siteid IS NULL)
                        AND jp.pluscrevnum = pm.pluscjprevnum   -- the revision the PM uses
WHERE EXISTS (SELECT 1 FROM src.synonymdomain s           -- internal value, never the label
              WHERE s.domainid = 'PMSTATUS' AND s.value = pm.status AND s.maxvalue = 'ACTIVE');
```

Treat the result as a starting point for a planner's review, not as a mapping. Check frequency units in particular: a Maximo PM on a frequency of 3 in weeks is not a quarterly SFG20 task.

## 7. Fault codes, cost codes, meters and open calls

**Fault codes.** Maximo's failure hierarchy lives in `FAILURELIST` (failure class → problem → cause → remedy), with descriptions in `FAILURECODE`. CAFM fault coding is usually flatter: a fault or problem code on the call or task. Map the **problem** level to the target fault code, keep the failure class as an attribute if reporting needs it, and drop cause and remedy unless open work depends on them.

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

**Cost codes.** Map only GL accounts used by in-scope records (open work, open PO lines, open invoices, stock). Finance owns the map. Closed or invalid accounts on open records are a conflict for the scope register, not something to default.

**Meters.** Migrate active meters on migrated assets and the latest reading per meter, with its date. Reading history goes to the archive. Usage-based PPM in the target needs the latest reading to schedule correctly, or it schedules from zero.

```sql
SELECT am.siteid, am.assetnum, am.metername, m.metertype,
       am.lastreading, am.lastreadingdate
FROM src.assetmeter am
JOIN src.meter m ON m.metername = am.metername
JOIN stg.asset_in_scope a ON a.siteid = am.siteid AND a.assetnum = am.assetnum
WHERE am.active = 1;
```

**Open help-desk calls.** Map calls with their original reported date, target dates and priority. Load them last, after the buildings, assets, trades and fault codes they reference.

## 8. Load order in seven waves

| Wave | Content | Depends on | Check before next wave |
|---|---|---|---|
| 1 | Reference values: statuses, priorities, units, cost codes, fault codes | — | Every value map target exists in the environment |
| 2 | Trades, skills, asset types and attributes (or SFG20 classifications via API) | 1 | Every mapped asset type exists |
| 3 | Suppliers, manufacturers, contractors, people | 1 | No duplicate supplier legacy keys |
| 4 | Buildings, then floors, then spaces | 1, 3 | Counts per building and level equal to plan |
| 5 | Assets, attributes, meters, latest readings | 2, 4 | Every asset placed; no placeholder building |
| 6 | Parts and stock; PPM instructions and schedules | 2, 3, 5 | Schedule count and frequency per SFG20 reference |
| 7 | Open calls, open tasks, purchase orders, invoices | All | Ledger closes; no orphan references |

Never start a wave until the previous wave's check passes. In a synthetic dry run, wave 5 failed on 214 assets whose building had been rejected in wave 4 for an address format error. Starting wave 6 anyway would have produced 1,100 schedules on missing assets. Stopping cost an afternoon.

Time every wave on every dry run. In the same programme, reference data took about twenty minutes, buildings an hour, assets four hours and open transactions most of a night. Those timings become the cut-over plan, and the slowest wave tells you where tuning pays.

*Illustrator: a Gantt chart of seven waves. Wave 5 turns red with "214 assets: building rejected in wave 4"; an arrow loops back to wave 4; waves 6 and 7 slide right by half a day; the end date barely moves.*

## 9. Pitfalls

1. Keys without the uniqueness level (the four plant rooms).
2. `SITEID|...` keys on objects that are not site-level (one supplier split into four).
3. Defaults instead of failing on a missing value map.
4. Mapping locations before deciding their role.
5. Loading classifications through both SFG20 and templates.
6. Frequency units misread (weeks against months).
7. Starting a wave on a failed check "to save time".

## 10. Checklist

- [ ] Uniqueness level confirmed per object; legacy reference format agreed.
- [ ] Value maps in tables, versioned and approved; gate on unmapped values.
- [ ] Location role table owned by estates; nearest-building query run.
- [ ] Attribute coverage measured per class before the workshop.
- [ ] SFG20 route decided per list; no double loading.
- [ ] Fault-code, cost-code, meter and open-call mappings signed.
- [ ] Seven-wave plan with a check between waves; wave timings recorded per dry run.
- [ ] Legacy-reference field locked against editing after Go-Live.

## 11. Template to download: the mapping workbook

One workbook per programme: a key tab (object, uniqueness level, legacy-reference format, duplicate-check result); a structural-mapping tab (one row per target field: source object and field, transformation, mandatory yes/no); one value-map tab per list (source value, target value, version, approved by, date), exported straight into `map.value_map`; a location-role tab; and a wave plan (wave, objects, check, owner, timing per dry run).

## Sources (public pages)

- SFG20, what SFG20 is: https://www.sfg20.co.uk/what-is-sfg20
- SFG20 and MRI, "Driving Smarter Maintenance Through MRI and SFG20 Integration": https://www.sfg20.co.uk/dpp/webinar/mri
- GOV.UK, FM Standard 002: Asset Data (site, building, floor, space, asset): https://www.gov.uk/government/publications/facilities-management-standards-for-govs-004-property/facilities-management-standard-002-asset-data
- MRI Evolution, G-Cloud 15 service definition (import templates): https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/709203/231765895062207-service-definition-document-2026-01-27-1906.pdf
- IBM Documentation, Maximo 7.6.1 REST data import and export: https://www.ibm.com/docs/SSWT9A_7.6.1.2/com.ibm.mif.doc/gp_intfrmwk/rest_api/c_export_impo_data.html

## Disclaimer

General guidance based on public documentation and synthetic examples. SQL is illustrative: test on a copy of your own system and confirm table and column names for your release and configuration. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice, or for decisions taken on the basis of this material. MRI Software is not affiliated with SCAITECHS LTD. IBM and Maximo are trademarks of IBM; SFG20 is a trademark of its owner.
