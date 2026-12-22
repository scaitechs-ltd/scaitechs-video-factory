# Moving Data Into MRI Evolution: Load Order Is the Migration

*By Flavio Negri, SCAITECHS LTD*

Six months after Go-Live, an auditor points at one asset record and asks: where did this come from? One team answers in ten seconds, from four fields stamped on the record. Another spends two days digging through old spreadsheets and emails. The difference is not the tool; it is the method used to move the data.

This guide sets out a source-neutral, eight-step method for moving data into MRI Evolution from spreadsheets, another CAFM system or an EAM system. Filling an import template is the easy part; deciding what to leave behind, loading in dependency order, versioning the mapping rules, stamping provenance and reconciling in three layers is what makes the result defensible. A companion case study applies the method to a 300-site onboarding; the Maximo-specific extraction is covered in a separate series. All figures are synthetic.

## Step 1. Decide what to move, and what to leave behind

Agree three buckets with the business and have both sides sign them:

| Bucket | Typical contents | Destination |
|---|---|---|
| Load by Go-Live | Live sites, maintainable assets, statutory and contractual PPM schedules | MRI Evolution |
| Load later | Non-critical assets, historical certificates | MRI Evolution, first 90 days |
| Leave behind | Closed sites, disposed assets, old job history | Read-only, searchable archive |

Leaving history behind does not mean losing it: a read-only archive searchable by site and asset answers the occasional historical question without loading years of closed jobs into a live system. Agree retention and access with your records owner.

**Write every exclusion as a rule**, not a one-off choice, so it gives the same answer on every extract:

| Rule | Example | Rows matched (synthetic) |
|---|---|---|
| X-01 | Exclude assets with status Disposed before the cut-off date, unless statutory | 1,150 |
| X-02 | Exclude sites closed before contract start | 12 sites |
| X-03 | Exclude job history older than the current contract | All |

## Step 2. Understand the target before you map

MRI's G-Cloud 15 service definition describes the route: the client extracts and cleanses the data and loads it into MRI's **import templates**; MRI then uploads and validates it. The templates are therefore the interface contract. Obtain them early, for your configured system, and ask:

- which fields MRI validates on upload;
- what a rejection report looks like;
- how long a full upload takes (this shapes the rehearsal plan).

Build a **target data dictionary** for the configured system and confirm it with whoever configured Evolution:

| Entity | Mandatory fields | Controlled lists | Depends on |
|---|---|---|---|
| Sites | Code, name, address, postcode | Region | — |
| Buildings | Code, site, contract association | Building type | Sites |
| Floors | Code per building | Floor list | Buildings |
| Locations | Number, floor, type | Location types | Floors |
| Classifications / instruction sets | Code, description | — | Reference lists |
| Assets | Code, class, location, status | Classes, statuses | Locations, classifications |
| PPM schedules | Asset, instruction set, period, frequency, start | Frequencies | Assets, instruction sets |

Rehearse into a test environment configured like production; a rehearsal against last month's configuration proves little.

**Where it bites: two sources for one list.** If classifications and PPM templates arrive through an SFG20 interface, do not load them again through migration templates. Two sources produce duplicate classes and duplicate planned maintenance. Decide one source per list before the first load.

## Step 3. Profile the source

Measure before deciding. Profile a staging copy, never the live source, and keep the results so you can compare the next extract.

```sql
-- Illustrative profiling queries on a staging copy
SELECT SUM(CASE WHEN asset_type IS NULL OR asset_type = '' THEN 1 ELSE 0 END) AS blank_type
FROM   stg_assets;

SELECT COUNT(*) AS unmatched_site
FROM   stg_assets a
WHERE  NOT EXISTS (SELECT 1 FROM ref_sites s WHERE s.site_name = a.site_name);

SELECT description, COUNT(*) AS n
FROM   stg_assets
GROUP BY description
ORDER BY n DESC;
```

**Synthetic profile** of one source:

| Check | Rows |
|---|---|
| Asset rows | 18,400 |
| Blank asset type | 2,150 |
| Site name matching nothing | 640 |
| Probable duplicates | ~1,020 |
| Distinct descriptions | 1,380 |

If the second extract a month later shows blanks doubling, the business needs to know before anything is loaded.

## Step 4. Map, with versions

The mapping specification holds every rule in plain English, with an identifier, an approver and the version it arrived in:

| Rule | Source condition | Target | Approved by | Version |
|---|---|---|---|---|
| M-014 | Description contains "emerg light" | Class: Emergency Lighting | Electrical lead | 1.1 |
| M-022 | Floor "GF" or "Ground" | Floor 00 | CAFM administrator | 1.2 |
| M-031 | Status "Scrapped" | Excluded | Contract manager | 1.3 |

**Version the rules, not just the data.** When a rule changes between rehearsals, its version changes, and every row records which version shaped it.

With 1,380 distinct descriptions, do not write a rule per value: map the most frequent ones in workshops with trade leads, use keyword rules for the middle band, and send rare leftovers to a site check rather than guessing. Record every decision, including the obvious ones; in a year nobody will remember why "boiler house" became "plant room".

## Step 5. Cleanse in the right place

| Fix in the source | Fix in staging | Fix after Go-Live |
|---|---|---|
| Data still used daily (e.g. live site names) | One-off transformations (floor labels, frequencies) | Items only a site visit can settle (unverified non-critical assets) |

**Never fix the same problem twice.** Hand corrections in the test system after rehearsal one look fixed, then rehearsal two reloads from source and every hand fix disappears. Every correction becomes a rule or a source change. Every deferred fix gets an owner and a date.

## Step 6. Load in dependency order

```text
Reference lists (statuses, priorities, floor codes, location types)
  → Sites → Buildings and floors → Locations
  → Classifications and instruction sets
  → Assets
  → PPM schedules
  → Open work (if any)
```

Load out of order and good rows are rejected for the wrong reason: a perfect asset fails because its room has not been loaded yet. Load each stage as a numbered batch, check its counts, and only then start the next. A failure found in stage three is a short fix; found after stage seven, it is a full reload. Time each stage in rehearsal so the cut-over plan uses measured durations.

### Provenance on every row

| Field | Example |
|---|---|
| Source system | LEGACY-CAFM |
| Source key | AST-0004417 |
| Mapping version | 1.3 |
| Load batch | R2-ASSETS-03 |

Hold these in user-defined fields or in a cross-reference table you control.

**One asset's journey (synthetic).** Source row AST-0004417, described "emerg light, ground floor". Rule M-014 classified it as Emergency Lighting; rule M-022 set floor 00; it loaded in batch R2-ASSETS-03. Six months later, one lookup answers the auditor.

## Four ways it goes wrong

1. **Cleansing takes longer than planned** — teams plan two weeks and need six, because the business must make decisions (which of two addresses is right, whether a unit is still on contract). Start decision workshops in week one and give each list a business owner.
2. **Reference lists loaded after the records that need them** — whole batches fail.
3. **An unversioned mapping specification** — rehearsal two does not behave like rehearsal one.
4. **No owner for post-Go-Live fixes** — the deferred list quietly becomes permanent.

## Step 7. Reconcile in three layers

| Layer | Check | Example |
|---|---|---|
| Counts | Extracted = excluded + loaded + rejected, per entity and per site | 18,400 = 3,050 + 15,210 + 140 |
| Values | Key fields compared row by row between staging and Evolution | Class, location, status |
| Sample | Records opened on screen and checked on site | 50 assets; 5 sites |

Counts can match while values do not, which is why the second layer exists.

**Rejects by reason (rehearsal 1, synthetic):**

| Reason | Rows | Fix |
|---|---|---|
| Missing mandatory field | 62 | Default rule or source correction |
| Unknown location | 41 | Add rooms to the hierarchy load |
| Invalid class | 25 | Mapping rule |
| Duplicate key | 12 | De-duplication rule |
| **Total** | **140** | |

Rule fixes took rehearsal two down to eleven rejects, each a genuine question for a site visit. Put all three layers in one reconciliation report per rehearsal and compare rehearsals side by side.

## Step 8. Rehearse, then cut over

Rehearse at least twice, the second time against a fresh extract at full volume. Then write the cut-over hour by hour with a named owner on every line and a fall-back deadline.

| When | Activity | Owner |
|---|---|---|
| Friday 18:00 | Final extract; source frozen | Source owner |
| Saturday | Stage loads in order, counts after each | Migration lead |
| Sunday 12:00 | Three-layer reconciliation | Data owner |
| Sunday 16:00 | Go, or fall back | Sponsor |
| Monday 07:00 | Site or contract owners confirm their statutory assets | Operations |

Keep the source read-only for a few weeks afterwards so questions can still be checked against it. The same eight steps work from spreadsheets, another CAFM or an EAM system; only extraction changes.

### The final delta

Between the last rehearsal and the cut-over weekend the source keeps moving. Compare the final extract with rehearsal two's by source key. **Synthetic example:** 96 new keys (run through the same rules), 31 keys gone (each needs a reason: disposed, merged or deleted by mistake) and 214 rows with at least one mapped field changed (check for changes that move a record between buckets, such as a status that now excludes it). Then freeze the source for the final 48 hours; anything urgent goes on a short paper form and is keyed in after Go-Live with its own batch number, so those records carry provenance too.

## Roles

| Role | Owns |
|---|---|
| Sponsor | Scope buckets, go/fall-back decision |
| Migration lead | Plan, load order, rehearsals, cut-over script |
| Data owners (one per list) | Business decisions on their list; sign-off of reconciliation |
| CAFM administrator | Target dictionary, configuration parity, reference lists |
| Mapping analyst | Mapping specification, rule versions, staging transformations |
| MRI Software | Template validation and upload, per the agreed method |
| Operations leads | Monday confirmation of statutory assets per site or contract |

## What goes in the reconciliation report

One report per rehearsal and one for the live load, with the same layout every time so rehearsals can be compared:

1. **Header:** rehearsal number, extract date, mapping specification version, configuration snapshot date.
2. **Counts per entity:** extracted, excluded (by rule ID), loaded, rejected, and the check that they sum.
3. **Counts per site** for assets and schedules, with differences against the previous rehearsal highlighted.
4. **Value comparison:** fields compared, rows compared, mismatches by field.
5. **Rejects by reason,** with the rule or source change raised for each group.
6. **Sample results:** records opened on screen and on site, with findings.
7. **Timing:** duration of each stage, for the cut-over plan.
8. **Sign-off:** data owners per entity.

## A twelve-week outline

| Weeks | Work |
|---|---|
| 1–2 | Scope buckets and exclusion rules; templates and target dictionary; decision workshops start |
| 2–4 | Profiling; mapping specification v1; source fixes requested |
| 4–7 | Transformations in staging; reference lists confirmed; provenance design |
| 8–9 | Rehearsal 1; reconciliation report; rejects grouped; rules updated |
| 10–11 | Rehearsal 2 on a fresh extract at full volume; timings; cut-over script |
| 12 | Cut-over weekend; Monday confirmation; post-Go-Live fix list with owners |

## Reference lists and their owners

Reference lists load first and change rarely, so each needs a business owner who approves every value before rehearsal one.

| Reference list | Typical owner | Common problem |
|---|---|---|
| Asset statuses | CAFM administrator | Source has 9 statuses, target 4; mapping needs agreement |
| Priorities | Helpdesk lead | Priority names match, meanings do not |
| Floor codes | CAFM administrator | "GF", "Ground", "00" in one source |
| Location types | Estates manager | Types used as descriptions |
| Asset classes | Engineering lead | Two sources (SFG20 feed and templates) |
| Frequencies | Planning lead | "Bi-annual" with two meanings |
| Problem types | Helpdesk lead | Too many, overlapping |
| Contracts and cost centres | Commercial / finance | Codes reused after re-tender |

Load reference lists in a dedicated first batch, reconcile them value by value, and freeze them for the rest of the rehearsal. A change to a reference list after assets are loaded usually means reloading everything that depends on it.

## After Go-Live

Keep the staging database, the mapping specification and the provenance fields for at least the first year. They answer disputes, support audits and make the next migration (there is always a next one) far cheaper. Hand the post-Go-Live fix list to a named business-as-usual owner, with a monthly review until it is empty.

## Migration checklist

- [ ] Three buckets signed; exclusions written as rules; archive retention agreed
- [ ] Import templates for the configured system obtained; validation and timing understood
- [ ] Target data dictionary confirmed; test environment matches production configuration
- [ ] One source per reference list (SFG20 vs templates decided)
- [ ] Source profiled on a staging copy; profile repeated on each extract
- [ ] Mapping specification versioned with approvers
- [ ] Every correction a rule or a source change; deferred fixes owned
- [ ] Load order fixed; stages timed; provenance stamped
- [ ] Three-layer reconciliation per rehearsal; rejects grouped by reason
- [ ] Two rehearsals; hour-by-hour cut-over with fall-back deadline

## Template you can build in ten minutes: the mapping specification and reconciliation report

| Tab | Columns |
|---|---|
| Buckets | Rule, bucket (by Go-Live / within 90 days / archive), approved by, date |
| Target dictionary | Entity, field, mandatory, controlled list, depends on |
| Mapping rules | Rule ID (M-014), condition, result, approver, version introduced, version retired |
| Batch log | Batch, stage, rehearsal, rows in, loaded, rejected, start, end, duration |
| Reconciliation | Entity (A), extracted (B), excluded by rule (C), loaded (D), rejected (E), check (F) `=B2-C2-D2-E2` (must be 0) |
| Rejects | Reason, count, fix (rule / source / site visit), owner |
| Final delta | Source key, new / gone / changed, reviewed by, action |

The check cell is the whole method in one formula: if it is not zero, a row is missing from the story.

## Related guides in this series

- Before this: *CAFM or IWMS? A Decision You Make Once a Decade*
- Next: *Case Study: 300 Sites Into MRI Evolution in Twelve Weeks*
- See also: *A Location Hierarchy in MRI Evolution That Survives Re-Tender*

## Diagrams for the illustrator

1. **Ten seconds vs two days.** One asset record with a provenance stamp and a stopwatch at 0:10; beside it, a desk buried in spreadsheets.
2. **Load-order graph.** Nodes lighting in sequence; an "assets" block trying to load before "locations" and bouncing red.
3. **Mapping specification.** Rows with rule IDs, approvers and version tabs 1.1–1.3.
4. **Reconciliation equation.** 18,400 = 3,050 + 15,210 + 140 turning green.
5. **Rejects by reason.** Four bars with "rule fix" tags; rehearsal 2 showing 11.

## Sources

- MRI Evolution G-Cloud 15 service definition (January 2026): data migration method and import templates: https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/709203/231765895062207-service-definition-document-2026-01-27-1906.pdf
- SFG20 x MRI webinar, "Driving Smarter Maintenance Through MRI and SFG20 Integration": https://www.sfg20.co.uk/dpp/webinar/mri
- Buildings.com, "Why CMMS implementations fail", 6 March 2026: https://www.buildings.com/smart-buildings/software-technology/article/55362029/why-cmms-implementations-fail-in-facility-operations-and-what-leaders-can-do-differently
- Expansive FM, "7 reasons why CAFM implementations fail", 8 August 2026: https://www.expansivefm.com/latest/7-reasons-why-cafm-implementations-fail

## Disclaimer

This article is general information, not professional advice. All figures are synthetic; code is illustrative. Product behaviour and templates vary by release and configuration; validate with MRI Software's documentation and your own testing. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice, or for decisions based on this content. MRI Evolution is a product of MRI Software; SCAITECHS LTD is independent and not affiliated with MRI Software.
