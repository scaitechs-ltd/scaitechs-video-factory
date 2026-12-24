---
title: Moving Data Into MRI Evolution: Load Order Is the Migration
lead: Move data from spreadsheets, another facilities system (CAFM) or an asset management system, and be able to prove where every record came from. You get eight steps, a load order that avoids false errors, and a three-layer check for the result.
theme: evolution
photo: fiber
---
## Know Where Every Record Came From

Six months after go-live, an auditor points at one asset and asks: "Where did this come from?" One team answers in ten seconds, from four fields on the record. Another team searches old spreadsheets and emails for two days. The tool is the same. The method is different.

:::fig steps
{"title":"Eight Steps That Work for Any Source","alt":"Eight steps of the method: decide what to move, understand the target, profile the source, map with versions, cleanse in the right place, load in dependency order, reconcile in three layers, rehearse and cut over. The loading step is highlighted.","items":[["filter","Decide what to move"],["target","Understand the target"],["search","Profile the source"],["shuffle","Map, with versions"],["check","Cleanse in one place"],["layers","Load in order"],["scale","Reconcile in three layers"],["rocket","Rehearse, then cut over"]],"hot":5,"hotlabel":"Order decides success","cols":4}
:::

Filling in an import template is the easy part. The work is in the decisions around it. Only the extraction changes from one source to another. All figures here are invented.

## Agree Three Buckets Before You Start

:::fig columns
{"title":"Every Record Goes Into One Bucket","alt":"Three buckets for the data. Load by go-live: live sites, maintainable assets, statutory and contractual maintenance schedules. Load later, within 90 days: non-critical assets and historical certificates. Leave behind in a read-only archive: closed sites, disposed assets and old job history.","cols":[{"title":"Load by go-live","icon":"rocket","color":"green","fit":"Into MRI Evolution","points":[["y","Live sites"],["y","Maintainable assets"],["y","Statutory and contract schedules"]]},{"title":"Load later","icon":"hourglass","color":"yellow","fit":"In the first 90 days","points":[["-","Non-critical assets"],["-","Historical certificates"]]},{"title":"Leave behind","icon":"archive","color":"grey","fit":"A read-only archive","points":[["n","Closed sites"],["n","Disposed assets"],["n","Old job history"]]}]}
:::

Both sides sign the buckets. Leaving history behind does not mean losing it. An archive that you can search by site and asset answers the rare old question. Agree its retention and access with your records owner.

Write every exclusion as a rule, not as a single choice. A rule gives the same answer on every extract.

| Rule | Example | Rows found |
|---|---|---|
| X-01 | Assets disposed before the cut-off date, unless statutory | 1,150 |
| X-02 | Sites closed before the contract start | 12 sites |
| X-03 | Job history older than the current contract | All |

## Learn What the Target Accepts

MRI's G-Cloud 15 service definition describes the route. You extract and clean the data and put it into MRI's **import templates**. MRI then uploads and validates it. The templates are therefore the agreement between the two sides.

Get them early, for your own configured system, and ask three questions:

- Which fields does MRI validate during the upload?
- What does a rejection report look like?
- How long does a full upload take? The answer shapes your rehearsal plan.

Then write a target data dictionary, and confirm it with the person who configured the system.

| Entity | Mandatory fields | Controlled lists | Depends on |
|---|---|---|---|
| Sites | Code, name, address, postcode | Region | Nothing |
| Buildings | Code, site, link to a contract | Building type, contracts | Sites, contracts |
| Floors | Code for each building | Floor list | Buildings |
| Locations | Number, floor, type | Location types | Floors |
| Classes, instruction sets | Code, description | None | Reference lists |
| Assets | Code, class, location, status | Classes, statuses | Locations, classes |
| Maintenance schedules | Asset, instruction set, period, frequency, start | Frequencies | Assets, instruction sets |

Rehearse in a test environment that is configured like production. A rehearsal against last month's configuration proves little.

:::warn
**Use one source for each list.** If classes and maintenance templates arrive through an interface with SFG20 (the UK maintenance standard), do not load them again through templates. Two sources create duplicate classes and duplicate maintenance.
:::

## Measure the Source Before You Decide

To profile data means to count its problems. Profile a staging copy, never the live source. Keep the results, so you can compare the next extract.

```sql
-- Illustrative profiling queries on a staging copy
SELECT SUM(CASE WHEN NULLIF(TRIM(asset_type), '') IS NULL THEN 1 ELSE 0 END) AS blank_type
FROM   stg_assets;

SELECT COUNT(*) AS unmatched_site
FROM   stg_assets a
WHERE  NOT EXISTS (SELECT 1 FROM ref_sites s WHERE s.site_name = a.site_name);

SELECT description, COUNT(*) AS n
FROM   stg_assets
GROUP BY description
ORDER BY n DESC;
```

:::fig bars
{"title":"What a Profile of 18,400 Assets Shows","alt":"Bar chart of problems in a source with 18,400 asset rows: 2,150 rows have a blank asset type, about 1,020 are probable duplicates, and 640 have a site name that matches nothing. The rows also use 1,380 distinct descriptions.","items":[["Blank asset type",2150,"2,150",true],["Probable duplicates",1020,"about 1,020",true],["Unknown site name",640,"640",true]],"why":"The rows use 1,380 different descriptions, so you cannot write one rule for each.","note":"Illustrative figures."}
:::

If the next extract shows twice as many blanks, the business must know before you load anything.

Spreadsheets need the most profiling. Expect merged cells, mixed date formats, hidden rows and several versions of the "same" list.

## Give Every Mapping Rule a Version

The mapping specification holds each rule in plain English, with an identifier, an approver and a version.

| Rule | Source condition | Target | Approved by | Version |
|---|---|---|---|---|
| M-014 | Description contains "emerg light" or "emergency light" | Class: Emergency Lighting | Electrical lead | 1.1 |
| M-022 | Floor "GF", "Ground" or "Ground floor" | Floor 00 | CAFM lead | 1.2 |
| M-031 | Status "Scrapped" | Excluded | Contract manager | 1.3 |

When a rule changes between rehearsals, its version changes too. Every row then records which version shaped it.

With 1,380 descriptions, work in three groups:

1. Map the most frequent ones in workshops with the trade leads.
2. Use keyword rules for the middle group.
3. Send the rare ones to a site check. Do not guess.

Record every decision, even the obvious ones. In a year, nobody will remember why "boiler house" became "plant room".

### Correct Each Problem in One Place

| Correct it in the source | Correct it in staging | Correct it after go-live |
|---|---|---|
| Data still used daily, such as live site names | One-off changes, such as floor labels and frequencies | Items that need a site visit, such as unverified non-critical assets |

:::case
{"title":"The Corrections That Came Undone","what":"After rehearsal one, the team corrected records by hand in the test system. After rehearsal two, every error was back.","why":"The second rehearsal loaded fresh data from the source, which still had the errors.","fix":"Each correction became a rule or a change in the source. Each deferred one received an owner and a date."}
:::

## Load Parents Before Children

If you load in the wrong order, good rows are rejected for the wrong reason. A perfect asset fails because its room is not there yet.

:::fig flow
{"title":"The Load Order","alt":"The load order in four groups from left to right. First the reference lists: statuses, priorities, floor codes, location types. Then the places: sites, buildings and floors, locations. Then classes with instruction sets, and assets. Last, maintenance schedules and open work, if there is any.","groups":[{"title":"Lists","icon":"list-checks","color":"navy","items":[["circle-check","Statuses, priorities"],["layers","Floor codes, types"]]},{"title":"Places","icon":"map-pin","color":"blue","items":[["map","Sites"],["building-2","Buildings, floors"],["map-pin","Locations"]]},{"title":"Things","icon":"cog","color":"teal","items":[["file-text","Classes, instructions"],["cog","Assets"]]},{"title":"Work","icon":"wrench","color":"yellow","items":[["calendar","Schedules"],["clipboard-list","Open work, if any"]]}]}
:::

Load each stage as a numbered batch and check its counts before the next one starts. A failure found in stage three is a short correction. The same failure after stage seven means a full reload. Measure each stage in rehearsal, so the cutover plan uses real times.

### Stamp the Origin on Every Row

| Field | Example |
|---|---|
| Source system | LEGACY-CAFM |
| Source key | AST-0004417 |
| Mapping version | 1.3 |
| Load batch | FINAL-ASSETS-03 |

Keep these four values in user-defined fields, or in a cross-reference table that you control.

In our example, the source row AST-0004417 said "emergency light", with the floor "ground". Rule M-014 made it Emergency Lighting, and rule M-022 set floor 00. It loaded in batch FINAL-ASSETS-03. One lookup answers the auditor.

### Give Each Reference List an Owner

An owner from the business approves every value before rehearsal one.

| List | Typical owner | Common problem |
|---|---|---|
| Asset statuses | CAFM administrator | 9 in the source, 4 in the target |
| Priorities | Helpdesk lead | Same names, different meanings |
| Floor codes | CAFM administrator | "GF", "Ground" and "00" together |
| Location types | Estates manager | Types used as descriptions |
| Asset classes | Engineering lead | Two sources: SFG20 and templates |
| Frequencies | Planning lead | "Bi-annual" with two meanings |
| Problem types | Helpdesk lead | Too many, and they overlap |
| Contracts, cost centres | Commercial or finance | Codes reused after a re-tender |

Load these lists in their own first batch, compare them value by value, and freeze them. If a list changes after the assets are loaded, you usually have to reload everything that depends on it.

## Reconcile in Three Layers

Counts can match while the values are wrong. So check three things.

:::fig stack
{"title":"Every Asset Is Accounted For","alt":"Three parts that add up to the 18,400 extracted assets: 3,050 were excluded by rule, 15,210 were loaded and 140 were rejected. If the sum is not exact, a row is missing.","layers":[["filter","3,050 excluded by rule","grey"],["circle-check","15,210 loaded","green"],["circle-x","140 rejected","red"]],"out":["scale","18,400 extracted","the sum must be exact"],"note":"Illustrative figures."}
:::

- **Counts:** extracted = excluded + loaded + rejected, for each entity and each site.
- **Values:** compare key fields row by row between staging and MRI Evolution: class, location and status for assets, and the next due date for maintenance schedules.
- **Sample:** open records on screen and check them on site, for example 50 assets on 5 sites.

Group the rejected rows by reason. One rule often solves many of them.

| Reason | Rows | Solution |
|---|---|---|
| Missing mandatory field | 62 | Source correction, or a default that is marked for checking |
| Unknown location | 41 | Add the rooms to the location load |
| Invalid class | 25 | Mapping rule |
| Duplicate key | 12 | Rule to remove duplicates |

After the rule changes, rehearsal two had only eleven rejected rows. Each was a real question for a site visit.

### Use the Same Report Every Time

:::checklist
{"items":[["file-text","Header: rehearsal number, extract date, mapping version, configuration date"],["list-checks","Counts by entity, with excluded rows by rule, and proof that they add up"],["map-pin","Asset and schedule counts by site, with changes since the last rehearsal"],["git-compare","Fields and rows compared, with mismatches by field"],["circle-x","Rejected rows by reason, with the correction for each group"],["eye","Findings from the sample on screen and on site"],["timer","Duration of each stage"],["pencil","Sign-off by the data owner of each entity"]]}
:::

## Rehearse Twice, Then Cut Over by the Hour

Rehearse at least twice. Use a fresh extract at full volume the second time.

:::fig timeline
{"title":"A Twelve-Week Outline","alt":"A plan of twelve weeks. Weeks 1 to 2: buckets, templates, target dictionary and first decision workshops. Weeks 2 to 4: profiling and the first mapping version. Weeks 4 to 7: transformations in staging, lists confirmed. Weeks 8 to 9: rehearsal one. Weeks 10 to 11: rehearsal two on a fresh extract. Week 12: cutover weekend and confirmation on Monday.","total":12,"items":[["Buckets, templates, workshops",1,2,"blue"],["Profiling, first mapping",2,4,"teal"],["Staging, lists, origin fields",4,7,"purple"],["Rehearsal one",8,9,"yellow"],["Rehearsal two, full volume",10,11,"yellow"],["Cutover weekend",12,12,"coral"]],"note":"Weeks. Illustrative plan."}
:::

Write the cutover with a named owner on every line, and a deadline for falling back. Agree with MRI who uploads during the weekend, and who makes and restores the backup of the target. Take that backup before the first load, and test a restore in rehearsal.

| When | Activity | Owner |
|---|---|---|
| Friday 18:00 | Final extract; the source is frozen | Source owner |
| Saturday | Load the stages in order, count after each | Migration lead |
| Sunday 12:00 | Reconcile in three layers | Data owner |
| Sunday 16:00 | Go, or fall back | Sponsor |
| Monday 07:00 | Site or contract owners confirm their statutory assets | Operations |

Keep the source read-only until the 90-day loads are finished and checked, so you can still check questions against it.

### Look at What Changed Since the Last Rehearsal

The source keeps moving until the cutover. Compare the final extract with rehearsal two by source key.

| Difference | Example | What to do |
|---|---|---|
| New keys | 96 | Run them through the same rules |
| Missing keys | 31 | Find the reason: disposed, merged or deleted by mistake |
| Changed rows | 214 | Look for changes that move a record to another bucket |

Freeze the source before you take the final extract, and keep it frozen for the 48 hours of the cutover. Write urgent changes on a short paper form, and enter them after go-live with their own batch number.

### Name Who Owns What

| Role | Owns |
|---|---|
| Sponsor | The buckets, and the decision to go or fall back |
| Migration lead | Plan, load order, rehearsals, cutover script |
| Data owners, one for each list | Business decisions and sign-off |
| CAFM administrator | Target dictionary, equal configuration, reference lists |
| Mapping analyst | Mapping rules, versions, staging |
| MRI Software | Template validation and upload, as agreed |
| Operations leads | Monday confirmation of statutory assets |

## Avoid Four Common Failures

:::fig quad
{"title":"Four Ways It Goes Wrong","alt":"Four common failures. Cleansing takes six weeks instead of two because the business must decide, so start workshops in week one. Lists arrive after the records that need them, so whole batches fail. The mapping has no versions, so rehearsal two behaves differently. Deferred corrections have no owner, so they become permanent.","items":[["hourglass","Cleansing is slow","Two weeks planned, six needed","coral"],["list-checks","Lists come late","Whole batches fail","yellow"],["git-branch","No versions","Rehearsal two behaves differently","blue"],["user","No owner","Deferred work becomes permanent","purple"]]}
:::

Cleansing is slow because people must decide, for example which of two addresses is right. Start the decision workshops in week one.

Keep the staging database, the mapping specification and the origin fields for at least the first year. They answer disputes, support audits and make the next migration cheaper. Give the list of open corrections to a named owner, and review it monthly until it is empty.

:::checklist
{"title":"Migration checklist","items":[["filter","Buckets signed, exclusions written as rules, archive retention agreed"],["file-text","Import templates received, with validation and upload time understood"],["target","Target dictionary confirmed, and the test system matches production"],["database","One source for each reference list"],["search","Source profiled in staging, again for each extract"],["git-branch","Mapping rules have versions and approvers"],["check","Every correction is a rule or a source change; deferred ones have an owner"],["layers","Load order fixed, stages timed, origin stamped"],["scale","Three-layer check after each rehearsal, rejected rows grouped by reason"],["rocket","Two rehearsals done, cutover by the hour with a fall-back deadline"]]}
:::

### Build the Workbook in Ten Minutes

| Tab | Columns |
|---|---|
| Buckets | Rule, bucket, approved by, date |
| Target dictionary | Entity, field, mandatory, controlled list, depends on |
| Mapping rules | Rule ID, condition, result, approver, version introduced, version retired |
| Batch log | Batch, stage, rehearsal, rows in, loaded, rejected, start, end, duration |
| Reconciliation | A: entity, B: extracted, C: excluded by rule, D: loaded, E: rejected, F: check |
| Rejects | Reason, count, solution (rule, source, site visit), owner |
| Final changes | Source key, new, gone or changed, reviewed by, action |

The check in column F is `=B2-C2-D2-E2`, and it must be 0. If it is not, a row is missing from the story.

See the method in [a scenario with 300 sites](/insights-scenario-300-site-asset-register), and prepare the target with [a location hierarchy that lasts](/insights-mri-evolution-asset-register-locations).

## Sources

- [MRI Evolution G-Cloud 15 service definition, January 2026 (data migration and import templates)](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/709203/231765895062207-service-definition-document-2026-01-27-1906.pdf)
- [SFG20 and MRI webinar, integration of maintenance schedules](https://www.sfg20.co.uk/dpp/webinar/mri)
- [Buildings.com, why CMMS implementations fail, 6 March 2026](https://www.buildings.com/smart-buildings/software-technology/article/55362029/why-cmms-implementations-fail-in-facility-operations-and-what-leaders-can-do-differently)
- [Expansive FM, 7 reasons why CAFM implementations fail, 8 August 2026](https://www.expansivefm.com/latest/7-reasons-why-cafm-implementations-fail)
