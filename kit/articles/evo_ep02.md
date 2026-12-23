---
title: A Location Hierarchy in MRI Evolution That Survives Re-Tender
lead: Design a location list that callers can use on the phone, that reports can trust, and that stays intact when a contract changes hands. You get five levels, three tests, a one-page coding standard and six monthly checks.
theme: evolution
photo: factory
---
## One Wrong Location Repeats in Every Report

Open the floor report of an invented college campus. The same building has four ground floors: "Ground", "GF", "Level 0" and "00". Each came from a different spreadsheet, and none of the floor totals add up.

In a CAFM system (software that manages buildings and their maintenance), everything hangs from the location list: calls, planned tasks, costs, certificates and sensor readings. An error there appears again in every report, and no dashboard can correct it.

All codes and figures in this article are synthetic.

## Use Five Levels That Already Exist

You do not need to invent levels. The UK government's Facilities Management Standard 002, on asset data, was written for a public estate of more than 300,000 properties. It defines five levels, and MRI Evolution has an object for each.

:::fig stack
{"title":"Five Levels, Five Objects in MRI Evolution","alt":"Five layers from top to bottom. Site is a site in MRI Evolution and the top of the physical tree. Building can be a whole building or a wing with its own address. Floor is created before the locations. Space is called a location. The fifth level, the asset, is linked to its location. The result is one physical tree for calls, costs and reports.","layers":[["map-pin","Site: the top of the tree","navy"],["building-2","Building: or a wing with an address","blue"],["layers","Floor: created before locations","teal"],["map","Space: called a location here","yellow"],["cog","Asset: linked to its location","coral"]],"out":["network","One physical tree","for calls, costs and reports"]}
:::

A location holds a number, a description, a floor and a location type. MRI Evolution also offers space functions, and group locations for rooms that are sometimes combined. MRI's G-Cloud 15 service definition describes the property register, and a two-way integration with Autodesk CAD.

The standard also fixes the floor codes. They follow the ISO 19650 convention.

| Code | Meaning |
|---|---|
| 00 to 09 | Ground floor to ninth floor |
| B1 to B3 | Levels below ground |
| M1, M2 | Mezzanines above levels one and two |
| RF, RS | Roof level, without and with a ceiling |
| EE, ES | External elevation; other external spaces |
| WB, WS | Whole building; whole site |
| ZZ | Lifts and stairs |

With this list, the four ground floors become one: `00`.

For types of space, the standard uses the Uniclass Spaces/Locations table. You get a list that somebody maintains, not one typed in a hurry.

:::tip
**A space is a place. An asset is a thing you maintain.** If you record a plant room as an asset, it can never hold its boilers, pumps and valves properly.
:::

:::warn
**Link every building to its contract.** In the builds we have worked with, nobody can log work against a building without this association. Load a building, forget the link, and on Monday the helpdesk cannot find it. Check this on your own release, and put it on the go-live checklist.
:::

## Test Every Level Before You Add It

Ask three questions. If the answer to any of them is no, the idea is a field on the record (an attribute), not a branch of the tree.

:::fig quad
{"title":"Three Tests for a New Level","alt":"Three tests for a new level in the hierarchy. Logging: does someone pick it when they log a job? Reporting: does a report total by it? Ownership: does a named person keep it right? All three must be yes.","items":[["phone","Logging","Do people pick it when they log a job?","blue"],["chart-column","Reporting","Does any report total by it?","yellow"],["user","Ownership","Who, by name, keeps it right?","teal"]],"note":"All three must be yes."}
:::

| Candidate | Logging | Reports | Owner | Decision |
|---|---|---|---|---|
| East wing, own entrance | Yes | Yes | Estates | A building: a wing is allowed |
| Heating zone 4 | No, no caller says it | At times | Engineering | A field on the location |
| Department | Sometimes | Yes | Nobody, it moves each year | A lookup table joined in reports |
| Region | No | Yes | Changes with the managers | A field or lookup table |

Managers often ask for a region above the sites. You can change a lookup table in a minute, but not a tree. Whether your release supports levels above the site is a point to confirm with MRI.

Different estates give different shapes, and that is correct. In a chain of stores, callers say "the stockroom" or "the roof", so four to six locations for each building are enough, and callers rarely need to name a floor. On a campus, they say "room 2.07 on the second floor". You always need floors, and often 100 or more locations in one building.

## Agree One Page of Coding Rules

The most valuable document in the project is one page long. Agree it before you load a single row.

| Element | Pattern | Example |
|---|---|---|
| Site | 3 letters | `NCL` |
| Building | Site + `B` + 2 digits | `NCL-B03` (Library block) |
| External areas | Site + `X` + 2 digits | `NCL-X01` |
| Floor | Standard list only | `01` |
| Location | Floor + 3 digits | `01-012` |
| Plant rooms, risers | `P` or `R` before the number | `RF-P01`, `02-R03` |
| Description | Function, then identifier | `WC Male 1` |

Three rules make it last:

1. **Put no meaning in a code that can change.** Contracts, clients and departments move. The code must not.
2. **Keep a fixed width.** Codes then sort the same way in every export.
3. **Use codes for joins and names for people.** Never join a report on a name, because somebody will edit it.

Record addresses in one way as well. Engineer routing and regional reports depend on postcodes, so check them when they are entered.

### Load the Floor List First

In the synthetic college, three old spreadsheets gave 1,960 locations. A mapping table from each old floor label to its standard code showed that 214 were the same room under a different floor name.

:::fig bars
{"title":"One Floor List Removed 214 Duplicates","alt":"Bar chart of the synthetic college. The three spreadsheets held 1,960 locations. 214 of them were duplicates of the same room under another floor name. The clean register held 1,746 locations.","items":[["In three spreadsheets",1960,"1,960",true],["Same room twice",214,"214",true],["Clean register",1746,"1,746"]],"why":"The duplicates came only from floor names such as GF and Level 0.","note":"Illustrative figures."}
:::

| Old label | Standard code |
|---|---|
| Ground, GF, Level 0, G | 00 |
| First, 1st, L1, Level 1 | 01 |
| Basement, LG, Lower ground | B1 |
| Roof, Plant deck | RF |

Then make the list a rule. Set the import template and the screens to accept only listed codes. Keep the old label in a separate reference field, so engineers who still say "level zero" can search for it.

## Turn a Caller's Sentence Into a Record

The real test is the helpdesk phone. A caller says: "The hand dryer in the gents next to the reading room, upstairs in the Library, is sparking."

:::fig chain
{"title":"From Three Phrases to One Room","alt":"A chain of four boxes. The Library gives building NCL-B03. Upstairs gives floor 01. The gents gives the location type WC. The result is one match, room 01-012, WC Male 1, so the repair cost lands on the right room.","items":[["building","“the Library”","building NCL-B03"],["layers","“upstairs”","floor 01"],["filter","“the gents”","location type WC"],["map-pin","One match","01-012 WC Male 1"]],"key":3,"good":"**No guessing.** The cost lands on the right room."}
:::

A second caller says: "The barrier at the main gate won't lift." It is outdoors, but it still has a home. Each site has one external building with its own locations, so *Main Gate Barrier* (`NCL-X01-003`) appears in the first search.

Describe a room by its function plus an identifier: `WC Male 1`, `Office 02-014`, `Plant Room Roof 1`. A description with a person's name is wrong on the day they move office.

Location types also need control. Depending on your configuration, they decide whether a room can be booked or selected for certain work.

### Give Special Cases One Rule Each

| Case | Rule |
|---|---|
| External areas | One external building for each site, with its own locations |
| Plant rooms and roofs | Locations: they hold most of the planned maintenance |
| Risers | A location on the floor where you gain access |
| Rooms sometimes combined | Group locations, never duplicates |
| Tenancy | A field: tenants leave, buildings stay |
| Temporary buildings | A clear suffix and a planned end date |

:::case
{"title":"The Nursery That Should Have Been a Building","what":"A school trust built a nursery onto its main school and recorded it as four more rooms. It could not report what the nursery cost to run.","why":"Within a year the nursery had its own front door, postal address and electricity meter.","fix":"The rule is now: its own door, address or meter means its own building, from day one."}
:::

### Record Shared Plant Where It Stands

A boiler house that heats four buildings causes trouble on almost every campus. If you record the boilers under each building, you get four records, four services and four certificates for one set of boilers.

Put the plant where it physically stands, and record the buildings it serves as a relationship or a field. You can still divide the costs. The sign of the mistake is one serial number in two buildings.

## Keep the Contract Out of the Tree

A synthetic service provider used the client contract as the top level. The contract was re-tendered and split in two, and forty sites had to move to a new branch. Every historic report broke at that date.

**Anything that a procurement team can re-tender does not belong in the tree.**

:::fig columns
{"title":"Two Layers That Change at Different Times","alt":"Two columns. The physical tree holds site, building, floor and location, changes only when the estate changes, and belongs to the CAFM administrator. The commercial layer holds contract, client and cost centre, changes at every re-tender, belongs to the commercial team, and is held as associations and segregation settings.","cols":[{"title":"Physical tree","icon":"building-2","color":"teal","fit":"Site, building, floor, location","points":[["-","Changes with the estate"],["-","Owned by the CAFM administrator"],["-","Held as the hierarchy"]]},{"title":"Commercial layer","icon":"handshake","color":"yellow","fit":"Contract, client, cost centre","points":[["-","Changes at every re-tender"],["-","Owned by the commercial team"],["-","Held as associations and segregation settings"]]}]}
:::

At the next re-tender you re-point the associations. The tree stays where it was. First check on a test system that old jobs keep the old contract, in reports and in access rules.

### Write a Rule for Every Other Change

- **You buy a site:** use your codes, never the seller's. Keep the seller's code in a reference field.
- **You sell a site:** move the building to history. If you delete it, years of work orders lose their address.
- **You close it for a time:** stop only the maintenance that is no longer needed. Water hygiene, fire safety, insurance and other legal checks may have to continue in an empty building. Ask the duty holder to approve the list, and confirm that suspending the building does not stop those tasks.
- **You refurbish:** map every old room number to its new number before the building reopens.
- **You link CAD drawings:** use identical space codes in both, and agree them before either side is loaded.

### Split a Building in the Right Order

:::fig steps
{"title":"Seven Steps to Split a Building","alt":"Seven steps: the larger part keeps the original code; create a new building for the smaller part; move its locations and assets; check that planned maintenance moved with them; link the new building to its contract; record the change in the change log; warn report owners of a step in their figures. Step five is highlighted because without it nobody can log work.","items":[["key","Larger part keeps the code"],["plus","Create the smaller building"],["truck","Move locations and assets"],["calendar-check","Check planned maintenance"],["handshake","Link it to the contract"],["pencil","Record it in the log"],["bell","Warn report owners"]],"hot":4,"hotlabel":"Or nobody can log work","cols":4}
:::

Each entry in the change log needs a reason, a date, who requested it, who approved it, and whether the required data is complete. Example: "Split NCL-B03 into B03 and B07 after refurbishment, 14 March, estates manager, CAFM administrator, yes".

## Check Six Things Every Month

Run the checks on the same export, on the same day each month.

| Check | Example result |
|---|---|
| Locations with no floor | 0 |
| Location numbers used twice in one building | 3 |
| Floor codes not on the standard list | 0 |
| Active locations in inactive buildings | 7 |
| Buildings with no locations | 0 |
| Calls logged at building level where rooms exist | 18% |

The last check tells you the most. It does not mean that operators are lazy. It means that people cannot find the room. In the synthetic college, better location types and descriptions brought it from 18% to 6% in six months. Watch the trend, not one number.

This SQL SERVER example shows checks two and six. Table and column names vary by release and hosting. Use your own export if you have no database access.

```sql
-- Duplicate location numbers within a building
SELECT building_code, location_no, COUNT(*) AS n
FROM   locations
WHERE  active = 1
GROUP BY building_code, location_no
HAVING COUNT(*) > 1;

-- Share of calls logged at building level where the building has rooms
-- Add a filter for reactive calls if your task table also holds planned tasks
SELECT CAST(SUM(CASE WHEN t.location_id IS NULL THEN 1 ELSE 0 END) AS decimal(9,2))
       / COUNT(*) AS share_building_level
FROM   tasks t
WHERE  t.created >= DATEADD(month, -1, GETDATE())
  AND  EXISTS (SELECT 1 FROM locations l WHERE l.building_id = t.building_id AND l.active = 1);
```

:::fig hub
{"title":"Four Roles Keep the List True","alt":"One location list in the centre with four roles. The CAFM administrator holds the coding standard and signs structural changes. Data owners check their own part of the estate. The helpdesk lead collects places that callers could not find. Engineers report missing rooms from site.","center":["map-pin","The location list"],"items":[["user-cog","CAFM administrator","holds the standard, signs changes"],["users","Data owners","check their part of the estate"],["headphones","Helpdesk lead","collects places not found"],["wrench","Engineers","report missing rooms"]]}
:::

## Before You Load the First Location

:::checklist
{"items":[["message-circle","You know how callers and reports describe the estate"],["scale","The levels passed the three tests; regions and departments are fields or lookups"],["file-text","The one-page coding standard is agreed and published"],["list-checks","The floor list and its mapping table load first, and only listed codes are accepted"],["pencil","Location types are controlled; descriptions use function plus identifier"],["building","Anything with its own door, address or meter is a building"],["handshake","Every building is linked to its contract, and no contract is a tree level"],["repeat","Rules exist for buying, selling, closing, refurbishing and splitting"],["calendar-check","The change log runs, and the monthly checks have owners"]]}
:::

### Build the Workbook in Ten Minutes

| Tab | Columns |
|---|---|
| Floor codes | Code, meaning, sort order |
| Location types | Type code, description, bookable (Y/N), selectable for which work |
| Coding rules | Rule, example, owner |
| Old-label map | Old floor label, building, standard code, mapped by, date |
| Monthly checks | Month, the six counts, trend, actions |
| Change log | Change, reason, date, requested by, approved by, fields complete (Y/N) |

Two formulas help. In the old-label map, `=ISNA(MATCH(C2&"",'Floor codes'!A:A,0))` finds a code that is not on the list. Format both columns as text first, so Excel keeps the zero in `01`. In the monthly checks, `=IF(G3>G2,"rising","falling or flat")` shows the trend of the sixth check, calls logged at building level.

If some of your assets are in IBM Maximo, agree which system is the master for each class of asset, and use the same site names in both.

Next, build [an asset register you can prove](/insights-mri-evolution-asset-register-you-can-prove), or see [how to load the data in the right order](/insights-mri-evolution-data-loads-any-source).

## Sources

- [GOV.UK, Facilities Management Standard 002: Asset Data (GovS 004: Property)](https://www.gov.uk/government/publications/facilities-management-standards-for-govs-004-property/facilities-management-standard-002-asset-data)
- [MRI Evolution G-Cloud 15 service definition, January 2026](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/709203/231765895062207-service-definition-document-2026-01-27-1906.pdf)
- [NBS, Uniclass classification tables](https://www.thenbs.com/our-tools/uniclass)
- [MRI Software, MRI Evolution product page](https://mrisoftware.com/products/evolution)
