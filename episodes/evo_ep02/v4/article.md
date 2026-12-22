# A Location Hierarchy in MRI Evolution That Survives Re-Tender

*By Flavio Negri, SCAITECHS LTD*

Open the floor report for a synthetic college campus and you will find four ground floors in the same building: "Ground", "GF", "Level 0" and "00". Each was loaded from a different spreadsheet, each is real in the data, and none of the floor totals add up. Every call, planned maintenance task, cost, certificate and sensor reading in a CAFM system hangs off the location list, so an error there is repeated in every report built on top of it. No dashboard can correct it.

This guide shows how to design a location hierarchy for MRI Evolution that people can use on the phone, that reports can trust, and that survives the events that usually break it: acquisitions, refurbishments, building splits and, above all, contract re-tenders.

All organisations, codes and figures below are synthetic.

## 1. Start from the hierarchy that is already written

You do not need to invent levels. The UK government's Facilities Management Standard 002: Asset Data, part of the property functional standard GovS 004, was written for a public estate of more than 300,000 properties. It defines five levels:

**Site → Building → Floor → Space → FM Asset**

It also fixes how floors are coded, following the ISO 19650 convention:

| Code | Meaning |
|---|---|
| 00–09 | Ground floor to ninth floor |
| B1–B3 | Below-ground levels |
| M1, M2 | Mezzanines above levels one and two |
| RF, RS | Roof level, without and with a ceiling |
| EE, ES | External elevation; other external spaces |
| WB, WS | Whole building; whole site |
| ZZ | Lifts and stairs |

With this list, the four ground floors become one: `00`.

The same standard classifies spaces using the Uniclass Spaces/Locations table. That gives you a maintained list of space types rather than one typed by a project team in a hurry. It also draws a clear line that saves a lot of rework: **a space is a place; an asset is a thing you maintain.** A plant room recorded as an asset can never hold its boilers, pumps and valves properly.

### How this maps to MRI Evolution

MRI Evolution's building blocks line up with the standard:

| Standard level | MRI Evolution object | Notes |
|---|---|---|
| Site | Site | Top of the physical tree |
| Building | Building | Can be a whole building or a wing with its own address |
| Floor | Floor | Created under the building before locations are added |
| Space | Location | Number, description, floor and location type |
| FM Asset | Asset | Linked to its location |

Evolution also offers location types, space functions and group locations for rooms that are sometimes combined. MRI's G-Cloud 15 service definition describes a property register covering buildings and locations, and a two-way integration with Autodesk CAD.

### Where Evolution can bite you: the contract association

In the Evolution builds we have worked with, a building must be associated with a contract before work can be logged against it. Load a new building, forget the association, and on Monday the helpdesk cannot find it. Check this behaviour on your own release and put "every building associated with its contract" on the Go-Live checklist.

## 2. Three tests for every level

Before you add a level, ask whether it should be a level at all. Apply three tests:

1. **Logging test:** when someone logs a job, do they ever pick it?
2. **Reporting test:** does any report total by it?
3. **Ownership test:** who, by name, keeps it right?

Fail any one and it belongs as a field on the record (an attribute), not as a branch in the tree.

### Worked example: wing, zone, department

| Candidate | Logging | Reporting | Owner | Decision |
|---|---|---|---|---|
| East wing (own entrance) | Yes | Yes | Estates | Building (Evolution allows a building to be a wing) |
| Heating zone 4 | No — no caller ever says "zone 4" | Sometimes | Engineering | Attribute on the location |
| Department | Sometimes | Yes | Nobody — departments move yearly | Lookup table joined in reports |

### Two estates, two shapes

The tests produce different shapes for different estates, and that is correct.

| | Store estate | Campus |
|---|---|---|
| Callers say | "the stockroom", "the roof" | "room 2.07 on the second floor" |
| Locations per building | 4 to 6 (sales floor, stockroom, plant, roof) | 100 or more |
| Floors needed | Rarely | Always |

### What about regions?

Managers often ask for a region level above sites. Run the tests: no caller ever picks a region, and regions are redrawn whenever the management structure changes. Report by region through an attribute or a lookup table you can change in a minute. Whether your release supports levels above site is one to confirm with MRI; even where it does, the tests usually say no.

## 3. One coding standard

The most valuable document in a hierarchy project is one page long: the coding standard. Agree it before a single row is loaded.

### A synthetic standard

| Element | Pattern | Example |
|---|---|---|
| Site | 3 letters | `NCL` |
| Building | Site + `B` + 2 digits | `NCL-B03` (Library block) |
| External areas | Site + `X` + 2 digits | `NCL-X01` |
| Floor | Standard list only | `01` |
| Location | Floor + 3-digit sequence | `01-012` |
| Plant rooms / risers | `P` / `R` prefix on the sequence | `RF-P01`, `02-R03` |
| Description | Function, then identifier | `WC Male 1` |

### Three rules that make it last

1. **No meaning that can change.** No contract, client or department inside a code. They move; the code must not.
2. **Fixed width.** Codes sort the same way in every export and spreadsheet.
3. **Codes for joins, names for humans.** Never join a report on a name, because somebody will edit it.

### Load the floor list first

In the synthetic college, three legacy spreadsheets produced 1,960 locations. A mapping table from every old floor label to its standard code revealed that 214 were the same room recorded under a different floor name. The clean register held 1,746 locations (1,960 − 214).

| Old label | Standard code |
|---|---|
| Ground, GF, Level 0, G | 00 |
| First, 1st, L1, Level 1 | 01 |
| Basement, LG, Lower ground | B1 |
| Roof, Plant deck | RF |

Then make the list a rule, not a reminder: configure the import template and screens so only listed codes are accepted. Keep the old label in a separate reference field so engineers who still say "level zero" can search for it.

## 4. From a caller's sentence to a record

The real test of a hierarchy is the helpdesk phone.

**Call 1.** "The hand dryer in the gents next to the reading room, upstairs in the Library, is sparking."

| Phrase | Field | Value |
|---|---|---|
| "the Library" | Building | `NCL-B03` |
| "upstairs" | Floor | `01` |
| "the gents" | Location type | WC |
| — | Result | One match: `01-012 WC Male 1` |

No free text and no guessing, and the repair cost lands on the right room.

**Call 2.** "The barrier at the main gate won't lift." It is outdoors, but it still has a home, because each site has one external building with its own locations. *Main Gate Barrier* (`NCL-X01-003`) comes up on the first search.

### Descriptions

Build descriptions from function plus identifier: `WC Male 1`, `Office 02-014`, `Plant Room Roof 1`. A description built on a person's name is wrong the day they move office; one built on what the room is for stays right until someone knocks a wall down.

Location types do more than describe. Depending on configuration, they also control whether a room is bookable or selectable for certain work. Keep the type list as controlled as the floor list.

### The nursery that should have been a building

A synthetic school trust built a nursery onto its main school and recorded it as four more rooms. Within a year the nursery had a separate front door, its own postal address and its own electricity meter, and the trust still could not report what it cost to run. The rule: **its own door, its own address or its own meter means its own building, from day one.** Evolution lets a building be a wing, so use that deliberately.

### Special cases, one rule each

| Case | Rule |
|---|---|
| External areas | One external building per site, with its own locations |
| Plant rooms and roofs | Locations (they hold most of the planned maintenance) |
| Risers | A location on the floor where you gain access |
| Rooms sometimes combined | Group locations, never duplicates |
| Tenancy | An attribute: tenants leave, buildings stay |
| Temporary buildings | Clear suffix and a planned end date, so they move to history cleanly |

### Shared plant: record it where it stands

A boiler house that heats four buildings is the case that trips up almost every campus. Recording the boilers under each building creates four records, four services and four certificates for one set of boilers. Put plant where it physically stands (the energy centre or plant building) and record the buildings it serves as a relationship or attribute. Engineers find it where it is; costs can still be apportioned across the buildings served. The tell-tale sign of the mistake is the same serial number appearing in two buildings.

## 5. Designing for change

Estates are bought, sold, split, merged and refurbished. A hierarchy that lasts has a written rule for each.

### The re-tender that broke forty sites

A synthetic service provider used the client contract as the top level of its tree. When the contract was re-tendered and split in two, forty sites had to move to a new branch. Every historic report broke at the boundary, and monthly comparisons across the split date became meaningless.

**Rule: anything a procurement team can re-tender does not belong in the tree.**

| Physical tree | Commercial layer |
|---|---|
| Site, building, floor, location | Contract, client, cost centre |
| Changes when the estate changes | Changes at every re-tender |
| Owned by the CAFM administrator | Owned by the commercial team |
| Held as the hierarchy | Held as associations and segregation settings |

At the next re-tender you re-point the associations; the tree and its history stay where they were.

### Rules for every other change

- **Acquisition:** code to your standard, never the seller's; keep the seller's code in a reference field.
- **Disposal:** move the building to history. Delete it and years of work orders lose their address.
- **Temporary closure:** suspend the building and confirm that its planned maintenance stops issuing.
- **Refurbishment:** map every old room number to its new number before the building reopens, so history follows the room.

### Splitting a building

1. The larger part keeps the original code.
2. Create a new building for the smaller part.
3. Move its locations and assets.
4. Check that their planned maintenance moved with them.
5. Associate the new building with its contract (or nobody can log work there).
6. Record the change in the change log.
7. Warn report owners to expect a step change.

### The change log

The government standard lists what each change record needs. A synthetic entry:

| Reason | Date | Requested by | Approved by | Required data complete? |
|---|---|---|---|---|
| Split NCL-B03 into B03 and B07 after refurbishment | 14 March | Estates manager | CAFM administrator | Yes |

### Drawings

If you plan to link CAD drawings, the space codes on the drawings and in the hierarchy must be identical. Agree them before either side is loaded; fixing them afterwards means changing two systems at once.

## 6. Six checks, every month

A hierarchy needs a monthly health check, and it fits on one screen. Run it on the same export on the same day each month.

| # | Check | Synthetic result |
|---|---|---|
| 1 | Locations with no floor | 0 |
| 2 | Location numbers used twice in one building | 3 |
| 3 | Floor codes not on the standard list | 0 |
| 4 | Active locations in inactive buildings | 7 |
| 5 | Buildings with no locations | 0 |
| 6 | Calls logged at building level where rooms exist | 18% |

The sixth check is the most revealing. Eighteen per cent of calls logged against a building rather than a room does not mean lazy operators; it means people cannot find the room. In the synthetic college, fixing location types and descriptions brought it from 18% to 6% over six months. Watch the trend, not the single number, and keep results in one sheet so you can show when a problem started and when it was fixed.

An illustrative SQL shape for checks 2 and 6 (table and column names vary by release and hosting; use your own export where you have no database access):

```sql
-- Check 2: duplicate location numbers within a building
SELECT building_code, location_no, COUNT(*) AS n
FROM   locations
WHERE  active = 1
GROUP BY building_code, location_no
HAVING COUNT(*) > 1;

-- Check 6: share of calls logged at building level where the building has rooms
SELECT CAST(SUM(CASE WHEN t.location_id IS NULL THEN 1 ELSE 0 END) AS decimal(9,2))
       / COUNT(*) AS share_building_level
FROM   tasks t
WHERE  t.created >= DATEADD(month, -1, GETDATE())
  AND  EXISTS (SELECT 1 FROM locations l WHERE l.building_id = t.building_id AND l.active = 1);
```

### Owners

| Role | Duty |
|---|---|
| CAFM administrator | Holds the coding standard; signs off structural changes |
| Data owners | Check their own part of the estate |
| Helpdesk lead | Collects every place a caller could not find |
| Engineers | Report missing rooms from site — they walk every corridor |

## Checklist before the first location is loaded

- [ ] Evidence collected on how callers and reports describe the estate
- [ ] Levels chosen with the three tests; regions and departments as attributes or lookups
- [ ] Coding standard agreed and published (one page)
- [ ] Floor list loaded first, with a mapping table; only listed codes accepted
- [ ] Location types controlled; descriptions follow function + identifier
- [ ] Buildings with their own door, address or meter modelled as buildings
- [ ] Every building associated with its contract
- [ ] Contracts held as associations, never as tree levels
- [ ] Rules written for acquisition, disposal, closure, refurbishment and splits
- [ ] Change log running; six monthly checks scheduled with owners

## Template you can build in ten minutes: the location coding workbook

| Tab | Columns |
|---|---|
| Floor codes | Code (00, 01–09, B1–B3, M1, RF, external, whole building, whole site), meaning, sort order |
| Location types | Type code, description, bookable (Y/N), selectable for which work |
| Coding rules | Rule, example, owner (the CAFM administrator) |
| Old-label map | Old floor label, building, standard floor code, mapped by, date |
| Monthly checks | Month, the six counts, trend vs last month, actions |
| Change log | Change, reason, date, requested by, approved by, required fields complete (Y/N) |

Two formulas earn their place. In the old-label map, `=COUNTIF('Floor codes'!A:A,C2)=0` flags any target code that is not on the list. In the monthly checks, `=IF(B3>B2,"rising","falling or flat")` beside each count keeps attention on the trend rather than the number.

## Related guides in this series

- Before this: *The Week After the MRI Evolution v7 Upgrade*
- Next: *An Asset Register You Can Prove*
- See also: *Moving Data Into MRI Evolution: Load Order Is the Migration*

## Diagrams for the illustrator

1. **The five-level tree.** Site → Building → Floor → Location → Asset, with floor codes from the ISO 19650 list on the floor nodes.
2. **Four labels, one code.** One floor plan with "Ground", "GF", "Level 0" and "00" stamped on it, collapsing into `00`.
3. **Caller's sentence to record.** The sentence in a speech bubble; each phrase lifts and lands in a field of a record card.
4. **The re-tender break.** A tree with a contract box as root, splitting in two; forty branches snapping; a report line with a cliff at the split date. Beside it, the corrected design: a physical tree with contract tags attached by association lines.
5. **Monthly trend.** A line falling from 18% to 6% for building-level calls, with a marker where location types were fixed.

## Sources

- GOV.UK, Facilities Management Standard 002: Asset Data (GovS 004: Property): https://www.gov.uk/government/publications/facilities-management-standards-for-govs-004-property/facilities-management-standard-002-asset-data
- MRI Evolution G-Cloud 15 service definition (January 2026): https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/709203/231765895062207-service-definition-document-2026-01-27-1906.pdf
- NBS, Uniclass classification tables: https://www.thenbs.com/our-tools/uniclass

## Disclaimer

This article is general information, not professional advice. All organisations, codes and figures are synthetic. Product behaviour varies by release and configuration; validate with MRI Software's documentation and your own testing. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice, or for decisions based on this content. MRI Evolution is a product of MRI Software; SCAITECHS LTD is independent and not affiliated with MRI Software.
