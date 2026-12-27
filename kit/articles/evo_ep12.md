---
title: 300 Sites Into MRI Evolution in Twelve Weeks: A Worked Example
lead: You inherit 41,000 spreadsheet rows, and planned maintenance must run in twelve weeks. This worked example shows how to clean the site list, map the common descriptions, survey only what matters, and prove the result before day one. You can copy the plan, the queries and the checks.
theme: evolution
photo: factory
---
## The Platform Is Ready, but the Data Is Not

A facilities provider has won a maintenance contract for a large estate. Its CAFM system (computer-aided facilities management), MRI Evolution, is already live and configured. The problem is the data that arrives from the outgoing provider. The organisations and all figures here are invented for teaching.

| What arrives | Volume | State |
|---|---|---|
| Site list | 312 rows | Includes duplicates and closed sites |
| Asset spreadsheets | 11 files, about 41,000 rows | Different columns, few serial numbers or install dates, free-text descriptions |
| Statutory certificates | PDFs for about 60% of sites | Evidence, not data you can load |

The same air-conditioning unit appears as “AC unit”, “A/C” and “Split unit cassette 2”. This is normal. Many people kept these lists over many years, for different purposes.

Treat the files as raw material to refine, not as a register to copy. Index the PDFs by site and type. Use them later to check the register, not to build it.

:::fig timeline
{"title":"Twelve Weeks on One Page","alt":"Timeline of twelve weeks. Scope and target dictionary in weeks 1 to 2. Profiling and site list in weeks 2 to 4. Statutory and sample surveys in weeks 3 to 6. Mapping workshops and rules in weeks 4 to 7. Two rehearsals in weeks 8 to 11. Go-Live in week 12.","total":12,"items":[["Scope and target",1,2,"navy"],["Profile, fix site list",2,4,"blue"],["Surveys",3,6,"teal"],["Map descriptions",4,7,"purple"],["Two rehearsals",8,11,"coral"],["Go-Live",12,12,"green"]],"note":"Unit: weeks. Verification continues until day 90."}
:::

## Agree Three Buckets of Scope by Week Two

Both parties sign the scope in week two.

:::fig columns
{"title":"What Loads, When, and What Never Loads","alt":"Three scope buckets. By day one: 300 live sites with addresses, the maintainable asset register, and statutory and contractual maintenance schedules. Within 90 days: remaining non-critical assets and historical certificates. Not loaded: closed sites, decommissioned assets and the job history of the outgoing provider, which stays in a read-only archive.","cols":[{"title":"By day one","icon":"flag","color":"green","points":[["y","300 live sites with addresses"],["y","Maintainable assets"],["y","Statutory and contract schedules"]]},{"title":"Within 90 days","icon":"calendar","color":"yellow","points":[["-","Other non-critical assets"],["-","Historical certificates"]]},{"title":"Not loaded","icon":"archive","color":"grey","points":[["n","Closed sites"],["n","Decommissioned assets"],["n","Old job history: read-only archive"]]}]}
:::

At the same time, the team builds the target data dictionary for the configured system. It follows the load order: reference lists, locations, assets, task content, schedules. Confirm mandatory fields and controlled lists for each one.

## Clean the Site List First

Every row hangs from a site. A row without a site cannot be loaded, scheduled or visited.

Profiling means counting what is wrong before you fix it. Here is what it found:

| Finding | Affected |
|---|---|
| Site name not on the site list | About 3,900 rows |
| Asset type blank or free text | About 7,200 rows |
| Probable duplicates | About 4,600 rows |
| Rows on closed sites | 1,150 rows |
| Postcode fails a format check | 85 sites |

- **Sites.** 312 rows, less 7 duplicates and 5 closed sites, leave exactly **300**. Each has one agreed name and one code.
- **Addresses.** Check each one against a postcode pattern. Give test records a reserved ZZ postcode, such as ZZ9 9ZZ, so nobody can mistake them for real sites.
- **Names.** A lookup table of about 140 spellings resolves the 3,900 rows. Each spelling points to a site code, and every rehearsal reuses the table. Fix the list, not the rows.

## Map the Common Descriptions, Survey the Rare Ones

There are about 2,700 different descriptions. Sorted by frequency, the top 300 cover roughly 85% of the rows.

:::fig bars
{"title":"How Far Each Move Takes You","alt":"Bar chart of the share of rows with a mapped description. After six workshops on the top 300 descriptions, about 85 percent. After keyword rules for the middle group, about 94 percent. The remaining 6 percent are rare descriptions that go to a site survey.","items":[["Top 300, in workshops",85,"85%"],["Plus keyword rules",94,"94%"],["Left for site survey",6,"6%",true]],"why":"Do not guess at thousands of rare descriptions.","note":"Illustrative figures. Approximate share of rows."}
:::

1. **Count** every distinct description.
2. **Hold six workshops** of 90 minutes, one for each trade, with the engineering leads. They map the top 300.
3. **Use keyword rules** for the middle group. For example, “split”, “cassette” and “VRF” map to air-conditioning types. A person checks a sample.
4. **Survey the rest** on site.

Every decision becomes a written rule with an approver. For example, rule M-014, version 1.1: descriptions that contain “EL” as a separate word, “emerg light” or “emergency lighting” map to Emergency Lighting. Without the separate word, “panel” and “fuel tank” would match too. The electrical lead approved it.

### Two Queries That Set the Plan

These SQL SERVER queries are illustrative. Run them on a staging copy of the sheets after every new extract.

```sql
-- Head and tail: how many distinct descriptions cover 85% of rows?
WITH d AS (
    SELECT description, COUNT(*) AS n
    FROM   stg_assets
    GROUP BY description
)
SELECT description, n,
       ROW_NUMBER() OVER (ORDER BY n DESC, description)                      AS rank_no,
       SUM(n) OVER (ORDER BY n DESC, description ROWS UNBOUNDED PRECEDING) * 1.0
         / SUM(n) OVER ()                                                    AS cumulative_share
FROM   d
ORDER BY n DESC, description;

-- Site names the lookup table does not resolve yet
SELECT a.site_name_raw, COUNT(*) AS rows_affected
FROM   stg_assets a
LEFT JOIN site_name_lookup l ON l.site_name_raw = a.site_name_raw
WHERE  l.site_code IS NULL
  AND  NOT EXISTS (SELECT 1 FROM site_list s
                   WHERE s.site_name = a.site_name_raw)
GROUP BY a.site_name_raw
ORDER BY rows_affected DESC;
```

The first query shows where workshops stop and surveys start. The second should return nothing before rehearsal one. It leaves out names that already match the received site list exactly. In the lookup table, allow one row for each spelling, so that no name points to two sites.

## Survey for Safety First, Completeness Later

:::fig stack
{"title":"Three Survey Tiers","alt":"Three survey tiers as layers. Tier 1: all 300 sites, statutory and critical equipment only, such as fire, water, gas, electrical distribution, lifts, food refrigeration and air conditioning with F-gas. Tier 2: 30 sample sites covering every region and site format, everything on site. Tier 3: the remaining sites, verified on the first planned visit with mobile tools. The result on day one is a register with the statutory assets first and the rest later.","layers":[["shield-check","Tier 1, all 300 sites: fire, water, gas, electrical, lifts, refrigeration, F-gas","red"],["scan-search","Tier 2, 30 sample sites: everything, in every region and format","blue"],["smartphone","Tier 3, the other sites: verified on the first planned visit","teal"]],"out":["flag","Day one","Statutory assets first, the rest later"]}
:::

Agree the full tier 1 list with a competent person for each trade. It also covers lifting equipment, pressure systems and powered doors, where a site has them.

Size the team from hours, not from the first plan:

| Item | Calculation | Surveyor-days |
|---|---|---|
| Tier 1, all sites | 300 sites × 2.5 hours with travel ÷ 7.5 hours a day | 100 |
| Tier 2, sample sites | 30 sites × about 1 day | 30 |
| **Total needed** | | **130** |
| Five surveyors | 5 × 20 working days | 100: short by 30 |
| Seven surveyors | 7 × 20 working days | 140: 10 in reserve |

Book the surveyors before surveys start in week three. Give each one a block of barcode labels and a fixed route by region.

### Tell the Client What the Sample Says

About 12% of the listed non-critical assets no longer exist. About 8% of the assets found on site are on no spreadsheet.

So of every 100 non-critical assets on the list, about 88 are real. If those 88 are 92% of what is on site, the true count is about 96. This part of the register is roughly the right size, but about one listed asset in eight is wrong.

:::warn
**Say this in writing in week five**, with the plan to close the gap and the target for day 90. If the client hears it after Go-Live, from an engineer in front of an unlisted unit, it sounds like your mistake.
:::

## Rehearse Twice and Account for Every Row

| Rehearsal 1 | Extracted | Excluded by rule | Loaded | Rejected |
|---|---|---|---|---|
| Sites | 312 | 12 | 300 | 0 |
| Assets | 41,000 | 9,800 | 30,950 | 250 |
| Maintenance schedules | Generated | None | 48,200 | 140 |

For assets, 9,800 + 30,950 + 250 = 41,000. No row is missing.

The 250 rejected assets had three causes: an unknown room (118), a missing mandatory field (84) and an invalid type (48). A rule or an addition to the location hierarchy fixed each group. Rehearsal 2 rejected only 28 rows, and each was a real question for a site visit.

Rehearsal 2 also measured time. The full load took eleven hours, so the cut-over gives it a whole Saturday.

### Test the Workload, Not Only the Data

Loaded data can be correct and still produce the wrong work. At the end of each rehearsal, generate the first month of planned work in the test copy, with outgoing emails and links to other systems switched off. Compare it line by line with the service schedule in the contract.

When you spread start dates, work out the due date of each statutory check from the last certificate and the required interval, and never plan the visit after it. If the date has passed, or there is no certificate, plan the check at once.

:::fig matrix
{"title":"Two Faults That Row Counts Did Not Show","alt":"Two faults found by comparing generated work with the contract. Refrigeration checks: the contract required 64 sites, 52 were generated, because 12 sites had a different format code; one mapping rule fixed it. Quarterly tasks: the contract spread them through the quarter, all were generated in week one, because every schedule started on day one; start dates spread by region and trade, within statutory due dates, fixed it.","heads":["Refrigeration checks","Quarterly tasks"],"rows":[{"icon":"file-text","label":"Contract","color":"navy","cells":["64 sites","Spread over the quarter"]},{"icon":"cog","label":"Generated","color":"coral","cells":["52 sites","All in week one"]},{"icon":"search","label":"Cause","color":"purple","cells":["12 sites coded differently","Every schedule began on day one"]},{"icon":"wrench","label":"Fix","color":"green","cells":["One mapping rule","Starts spread, within statutory due dates"]}],"note":"Illustrative figures."}
:::

## Go Live With a Written Plan and a Way Back

:::fig steps
{"title":"The Cut-Over Weekend","alt":"Five steps for Go-Live. Load everything in the rehearsed order on Saturday. Check counts after every stage. Decide on Sunday afternoon from the final reconciliation, before the fall-back deadline; this is the critical step. On Monday regional managers check their own sites. Engineers receive their first jobs on their phones the same morning.","items":[["upload","Load in rehearsed order"],["scale","Check counts at each stage"],["flag","Decide on Sunday afternoon"],["users","Regional checks on Monday"],["smartphone","First jobs on phones"]],"hot":2,"hotlabel":"Go or fall back","cols":5}
:::

On Monday, every regional manager answers two questions about their own sites. Are the statutory assets there? Does the first week of planned work look right? The helpdesk logs anything wrong for the exception report.

This is a new contract, not a replacement system, so there is no old system to freeze. You must still collect the final certificates from the outgoing provider.

The platform is already live, so take a backup before the load, and test the restore first. If other contracts use the same system, a restore also removes their new work. Agree the way back with MRI Software or your database team before the weekend.

## Finish the Register in the First 90 Days

Three tracks run in parallel. Engineers confirm, add and retire assets on their first visits. A weekly exception report gives every line an owner and a target week. Certificates are attached site by site under one name pattern: type, site number, month and year.

| Measure | Day 1 | Day 90 |
|---|---|---|
| Sites with statutory assets verified | 300 | 300 |
| Sites fully verified | 30 | 210 |
| Open register exceptions | 1,900 | 260 |

### The Weekly Exception Report

| Exception | Owner | Target |
|---|---|---|
| Active asset with no live schedule and no recorded reason | Regional planner | Zero for statutory assets within 1 week |
| Live schedule on an inactive or removed asset | CAFM administrator | Zero within 1 week |
| Live site with no statutory asset | Regional manager | Zero at all times |
| Asset not yet confirmed on a visit | Engineers, via supervisors | All sites by the agreed date |
| Statutory asset with no certificate for the last cycle | Compliance coordinator | Same day: tell the competent person. Lifting or pressure equipment stays out of use until there is proof of a valid examination. Within 1 week: evidence found, or check booked. 100% covered within 90 days |

At day 90 the project closes. Hand over the reconciliation and rehearsal reports, the mapping rules with approvers, the lookup tables, the open exceptions, the survey results and the accuracy target.

Name the new owner in the contract governance pack. The monthly checks then have somewhere to report: statutory assets with no schedule, schedules on inactive assets, duplicate barcodes and certificate coverage.

## Give Every Role and Risk an Owner

| Role | Responsible for |
|---|---|
| Contract director | Scope, client relationship, go or fall-back decision |
| Migration lead | Plan, rehearsals, cut-over script, reconciliation |
| CAFM administrator | Target dictionary; test and live configured the same |
| Trade leads | Mapping workshops and rules for their trade |
| Survey coordinator | Surveys, repeat visits, survey data into staging |
| Regional managers | Monday checks and exceptions in their region |
| MRI Software | Template validation and upload, as agreed |

| Main risk | Likelihood, impact | What reduces it |
|---|---|---|
| Statutory equipment missing at Go-Live | Medium, high | Tier 1 survey at every site; Monday checks |
| Test and live configured differently | Medium, high | Compare configuration before each rehearsal and before cut-over |
| Quarterly work bunched in week one | High, medium | Spread start dates within statutory due dates; test generation each time |
| Survey access refused | Medium, medium | Letters from the client; repeat tier 1 visits before Go-Live, the rest on the first visit |
| Accuracy disputed later | Medium, high | Written estimate in week five; weekly report |

Send the client one page every Friday, from week three to day 90. Show sites confirmed, mapping coverage, rehearsal results, the contract test and the top five risks. After Go-Live, add verified sites, open exceptions and certificates. A client who sees the same page every week is rarely surprised.

## What to Do Differently Next Time

- **Ask for the list of site formats on day one.** The refrigeration gap came from a code nobody had thought to ask about.
- **Book tier 1 surveys before the scope is signed.** Survey capacity, not data work, set the pace.
- **Agree “accurate enough” as a number.** For example, 95% on a sample walk by day 90.

:::checklist
{"title":"Checklist for a register under deadline","items":[["pencil","Scope buckets signed by the end of week two"],["map-pin","Each live site has one code and a checked postcode"],["list-checks","Every site name resolves before rehearsal one"],["shuffle","Common descriptions mapped, rules sampled, rare ones surveyed"],["message-circle","Accuracy estimate shared with the client in writing"],["scale","Two rehearsals balance to the row"],["calendar-check","First month of work compared with the contract"],["clock","Cut-over plan has stage timings and a fall-back deadline"],["bell","Weekly exception report has owners for ninety days"]]}
:::

For the method behind this plan, read [data loads into MRI Evolution from any source](/insights-mri-evolution-data-loads-any-source). For life after Go-Live, read [what good Level 1 to 3 support looks like](/insights-good-level-1-to-3-support).

## Sources

Validate everything with MRI Software’s documentation and your own testing.

- [MRI Evolution G-Cloud 15 service definition, January 2026 (PDF): migration method and import templates](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/709203/231765895062207-service-definition-document-2026-01-27-1906.pdf)
- [GOV.UK, Facilities Management Standard 002: Asset Data](https://www.gov.uk/government/publications/facilities-management-standards-for-govs-004-property/facilities-management-standard-002-asset-data)
- [Government Business, SFG20 State of FM 2026](https://governmentbusiness.co.uk/node/30944)
- [UK Digital Marketplace, MRI Evolution service listing (G-Cloud 15)](https://www.applytosupply.digitalmarketplace.service.gov.uk/g-cloud/services/231765895062207)
- [MRI Software, facilities management software for service providers](https://www.mrisoftware.com/uk/facilities-management-software-for-service-providers/)
