# Case Study: 300 Sites Into MRI Evolution in Twelve Weeks

*By Flavio Negri, SCAITECHS LTD*

Three hundred and twelve sites. Forty-one thousand spreadsheet rows. About 2,700 different ways of describing equipment. Twelve weeks until the contract starts, and on day one planned maintenance has to be running.

A synthetic facilities provider has won a maintenance contract from a synthetic retailer with stores, two distribution centres and a head office. MRI Evolution is already live and configured, so the platform is not the problem; the inherited data is. This case study applies the eight-step migration method from the companion guide under a deadline, week by week: what arrives, scope, the site list, mapping the head and surveying the tail, tiered surveys, two rehearsals, a test of the workload against the contract, Go-Live and the first ninety days. Every organisation and figure is synthetic.

## Weeks 1–2: what arrives, and the scope

**The handover:**

| Item | Volume | State |
|---|---|---|
| Site list | 312 rows | Duplicates and closed stores included |
| Asset spreadsheets | 11 (by trade and region), ~41,000 rows | Inconsistent columns; few serials or install dates; free-text descriptions |
| Statutory certificates | PDFs for ~60% of sites | Evidence, not loadable data |

The same air-conditioning unit appears as "AC unit", "A/C" and "Split unit cassette 2". This is normal: inherited registers are kept by many people over many years for different purposes. Treat the pile as raw material to refine, not a register to copy. The PDFs are indexed by site and type and used later to check the register, not to build it.

**Scope, signed by both parties in week two:**

| Bucket | Contents |
|---|---|
| By day one | 300 live sites with addresses; maintainable asset register; statutory and contractual PPM schedules |
| Within 90 days | Remaining non-critical assets; historical certificates |
| Not loaded | Closed stores; decommissioned assets; the outgoing provider's job history (read-only archive) |

In parallel, the team builds the target data dictionary for the configured Evolution system in load order: reference lists, locations, assets, task content, schedules.

## Weeks 2–4: the site list first

**Profiling every sheet:**

| Finding | Rows / sites |
|---|---|
| Site name not recognised by the site list | ~3,900 rows |
| Blank or free-text asset type | ~7,200 rows |
| Probable duplicates | ~4,600 rows |
| Rows on closed stores | 1,150 rows |
| Postcode failing a format check | 85 sites |

Start with the sites, because every row hangs from one: a row that cannot be tied to a site cannot be loaded, scheduled or visited.

- 312 − 7 duplicate rows − 5 closed stores = **300 sites**, each with one agreed name and one site code.
- Addresses validated against a postcode pattern; test records use reserved ZZ postcodes (for example ZZ9 9ZZ) so they can never be mistaken for real sites.
- The ~3,900 mismatched names are resolved through a lookup table of about 140 spellings, each pointing to a site code, reused in every rehearsal: fix the list, not the rows.

## Weeks 4–7: map the head, survey the tail

About 2,700 distinct descriptions, but sorted by frequency the **top 300 cover roughly 85% of rows**.

| Move | Method | Coverage |
|---|---|---|
| 1. Count every description | Distinct values with counts | — |
| 2. Map the head | Six 90-minute workshops, one per trade, with engineering leads | Top 300 → ~85% of rows |
| 3. Keyword rules for the middle | "split", "cassette", "VRF" → air-conditioning types; sample checked by a person | → ~94% of rows |
| 4. Survey the tail | Rare descriptions resolved on site | Remaining ~6% |

Every decision becomes a written rule with an approver, for example: *M-014 — descriptions containing "EL", "emerg light" or "emergency lighting" map to Emergency Lighting; approved by the electrical lead; v1.1.*

### Three survey tiers

| Tier | Where | What |
|---|---|---|
| 1 | All 300 sites | Statutory and critical kit: fire, water, gas, electrical distribution, lifts, refrigeration in food stores |
| 2 | 30 sample sites covering every region and store format | Everything |
| 3 | Remaining sites | Verification on the first planned visit using mobile asset tools |

Day-one compliance matters more than day-one completeness.

### Sizing the survey team

| Item | Calculation | Surveyor-days |
|---|---|---|
| Statutory tier, all sites | 300 sites × 2.5 h (incl. travel) = 750 h ÷ 7.5 h a day | 100 |
| Full survey, sample sites | 30 sites × about 1 day | 30 |
| **Total** | | **130** |
| Capacity, five surveyors | 5 × 20 working days | 100 (short by 30) |
| Capacity, seven surveyors | 7 × 20 working days | 140 (10 days reserve) |

Book the surveyors in week three, give each a block of barcode labels and a fixed route by region.

### What the sample says

- About **12%** of listed non-critical assets no longer exist.
- About **8%** of assets found on site appear on no spreadsheet.

Per 100 listed rows, about 88 assets exist. If those 88 are 92% of what is really on site, the true count is 88 ÷ 0.92 ≈ **96**. The register is roughly the right size, but about one asset in eight is the wrong one.

Tell the client in week five, in writing, with the plan to close the gap by day 90. Heard after Go-Live from an engineer standing in front of an unlisted unit, it sounds like your mistake.

## Weeks 8–11: two rehearsals

**Rehearsal 1:**

| Entity | Extracted | Excluded by rule | Loaded | Rejected |
|---|---|---|---|---|
| Sites | 312 | 12 | 300 | 0 |
| Assets | 41,000 | 9,800 | 30,950 | 250 |
| PPM schedules | Generated from assets and task library | — | 48,200 | 140 |

Check: 9,800 + 30,950 + 250 = 41,000. Every row is accounted for.

**Rejects by reason (assets, rehearsal 1):** unknown room 118; missing mandatory field 84; invalid type 48 (total 250). Each group was fixed by a rule or a hierarchy addition. **Rehearsal 2 rejected 28 asset rows**, each a genuine question for a site visit. Rehearsal 2 also measured timings: the full load took eleven hours, so the cut-over gives it a whole Saturday.

### Test the workload, not just the data

Each rehearsal ends by generating the contract's first month of planned work and comparing it, line by line, with the contract's service schedule.

| Check | Contract | Generated | Cause | Fix |
|---|---|---|---|---|
| Refrigeration checks | 64 food stores | 52 stores | Schedules linked by store-format code; 12 stores coded differently | One mapping rule (survives every rehearsal) |
| Quarterly tasks | Spread through the quarter | All in week one | Every schedule started on contract day one | Start dates spread by region and trade (stagger method) |

Loaded data can be correct and still produce the wrong workload.

## Week 12: Go-Live

The final load runs over a weekend against a written cut-over plan, in the rehearsed order (reference lists, sites, assets, task content, schedules), with counts checked after every stage and a fall-back deadline. The go decision is taken on Sunday afternoon from the final reconciliation.

On Monday every regional manager checks their own sites with two questions: are the statutory assets there, and does the first week's planned work look right? Engineers receive their first jobs on their phones the same morning, and the helpdesk logs anything that looks wrong so it feeds the exception report. Because this is a new contract rather than a replacement system, there is no old system to freeze, but the outgoing provider's final certificates still need collecting.

## Days 1–90: the register's real life begins

Three tracks run in parallel:

1. **Verification on first visits** — engineers confirm what is there, adding missing kit and retiring what has gone.
2. **Weekly exception report** — assets without schedules, schedules on retired assets, sites with no statutory kit recorded; every line has an owner and a target week.
3. **Certificates attached** site by site, named to one convention (certificate type, store number, month and year, e.g. *Fire alarm service – Store 0142 – Oct 2026*).

| Measure | Day 1 | Day 90 |
|---|---|---|
| Sites with statutory assets verified | 300 | 300 |
| Sites fully verified | 30 (the sample) | 210 |
| Open register exceptions | 1,900 | 260 |

## The plan on one page

| Week | Data work | Field work | Client touchpoint |
|---|---|---|---|
| 1 | Receive handover; inventory files | — | Kick-off; handover gaps listed |
| 2 | Scope buckets; target dictionary | Survey teams booked | Scope signed |
| 3 | Profiling; site list to 300 | Tier 1 surveys start | Site list confirmed |
| 4 | Lookup table for site names; head workshops begin | Tier 1 and sample surveys | — |
| 5 | Keyword rules; mapping spec v1 | Sample surveys complete | Accuracy estimate shared in writing |
| 6 | Staging transformations | Tier 1 surveys complete | — |
| 7 | Survey results merged; tail resolved | Re-visits for queries | Progress review |
| 8–9 | Rehearsal 1; reconciliation; contract PPM test | — | Rehearsal results shared |
| 10–11 | Rehearsal 2 at full volume; timings; cut-over script | — | Go-Live readiness review |
| 12 | Cut-over weekend | Monday site checks; first jobs on phones | Day-one confirmation |

## Roles

| Role | Responsibility |
|---|---|
| Contract director (sponsor) | Scope, client relationship, go/fall-back decision |
| Migration lead | Plan, rehearsals, cut-over script, reconciliation reports |
| CAFM administrator | Target dictionary, configuration parity between test and live |
| Trade leads | Head-mapping workshops; approval of rules for their trade |
| Survey coordinator | Tiered surveys, query re-visits, survey data into staging |
| Regional managers | Monday checks; exception owners in their region |
| MRI Software | Template validation and upload per the agreed method |

## The weekly client report

One page, every Friday, from week three to day 90:

1. Sites confirmed (of 300) and statutory tier progress.
2. Mapping coverage (% of rows mapped by head workshops and rules).
3. Latest rehearsal counts and rejects by reason.
4. Contract PPM test result: lines matched, lines open.
5. Top five risks with owners.
6. After Go-Live: fully verified sites, open exceptions, certificates attached.

A client who has seen the same page for nine weeks rarely gets surprised at Go-Live.

## Risk register (top five)

| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| Statutory kit missing from the register at Go-Live | Medium | High | Tier 1 survey at every site; Monday regional checks |
| Configuration differs between test and live | Medium | High | Configuration snapshot compared before each rehearsal and before cut-over |
| Quarterly work bunched in week one | High (found in rehearsal) | Medium | Start dates spread by region and trade; generation test each rehearsal |
| Survey access refused at some stores | Medium | Medium | Store manager letters from the client; tier 3 verification on first visit |
| Inherited accuracy disputed after Go-Live | Medium | High | Written accuracy estimate in week five; weekly report |

## What we would do differently

- **Request the store-format list on day one.** The refrigeration gap came from a code nobody had thought to ask about.
- **Book tier 1 surveys before scope is signed.** Survey capacity, not data work, set the critical path.
- **Agree "accurate enough" numerically** (for example, 95% on a sample walk by day 90) rather than in words.

## The weekly exception report, defined

| Exception | Definition | Owner | Target |
|---|---|---|---|
| Asset with no schedule | Active maintainable asset with no live PPM and no recorded "no PPM required" reason | Regional planner | Zero for statutory assets within 1 week |
| Schedule on a retired asset | Live PPM attached to an asset with status inactive or removed | CAFM administrator | Zero within 1 week |
| Site with no statutory assets | Live site with no asset in a statutory class | Regional manager | Zero at all times |
| Unverified asset | Asset not yet confirmed on a first visit | Engineers via supervisors | All sites fully verified by agreed date |
| Certificate missing | Statutory asset with no certificate attached for the last cycle | Compliance coordinator | 100% within 90 days |

## Day 90: handing over to business as usual

At day 90 the project closes and the register becomes an operational responsibility. The handover pack contains: the final reconciliation and rehearsal reports; the mapping specification with every rule and approver; the lookup tables; the list of remaining exceptions with owners and dates; the survey results and the agreed accuracy target; and the monthly checks that will continue (statutory assets with no PPM, schedules on inactive assets, duplicate barcodes, certificate coverage). Name the business-as-usual owner in the contract governance pack, so the monthly checks have somewhere to report.

## How the numbers moved, week by week

The weekly report made progress visible to the client: mapped rows rose from zero to about 94% by week six; tier 1 surveys finished in week six; rehearsal rejects fell from 250 to 28 between weeks nine and eleven; and after Go-Live, fully verified sites climbed by roughly fourteen a week, from 30 on day one to 210 by day 90.

## Six lessons that travel

1. **Clean the site list first** — everything hangs from it.
2. **Map the head, survey the tail** — do not guess thousands of rare descriptions.
3. **Statutory before complete** — day-one compliance beats day-one completeness.
4. **Rehearse twice** — the first rehearsal always finds configuration gaps; the second proves fixes and timings.
5. **Test the workload against the contract** — correct data can still produce the wrong month.
6. **Share accuracy early** — agree with the client what "accurate enough" means for an inherited register.

## Copy-ready: the two profiling queries that set the plan

Illustrative SQL SERVER query shapes on a staging copy of the inherited sheets.

```sql
-- Head and tail: how many distinct descriptions cover 85% of rows?
WITH d AS (
    SELECT description, COUNT(*) AS n
    FROM   stg_assets
    GROUP BY description
)
SELECT description, n,
       ROW_NUMBER() OVER (ORDER BY n DESC)                                   AS rank_no,
       SUM(n) OVER (ORDER BY n DESC ROWS UNBOUNDED PRECEDING) * 1.0
         / SUM(n) OVER ()                                                    AS cumulative_share
FROM   d
ORDER BY n DESC;

-- Site names the lookup table does not resolve yet
SELECT a.site_name_raw, COUNT(*) AS rows_affected
FROM   stg_assets a
LEFT JOIN site_name_lookup l ON l.site_name_raw = a.site_name_raw
WHERE  l.site_code IS NULL
GROUP BY a.site_name_raw
ORDER BY rows_affected DESC;
```

Run both after every new extract. The first tells you where the workshops stop and the surveys start; the second should shrink to zero before rehearsal one.

## Migration-under-deadline checklist

- [ ] Scope buckets signed by both parties by the end of week two
- [ ] Survey firms booked in week three; team sized from hours, not from the first plan
- [ ] Site list reduced to live sites, each with one code and a checked postcode
- [ ] Site-name lookup resolves every row before rehearsal one
- [ ] Head mapped in trade workshops; keyword rules sample-checked; tail sent to survey
- [ ] Accuracy estimate from the sample shared with the client in writing
- [ ] Two rehearsals, each with a reconciliation that balances to the row
- [ ] First month of planned work generated and compared with the contract schedule, line by line
- [ ] Quarterly start dates staggered by region and trade
- [ ] Cut-over plan with stage timings from rehearsal two and a fall-back deadline
- [ ] Monday checks by every regional manager; weekly exception report with owners for ninety days

## Template you can build in ten minutes: the twelve-week tracker

| Tab | Columns |
|---|---|
| Plan | Week, data work, field work, client touchpoint, status |
| Survey sizing | Tier, sites, hours a site, total hours `=B2*C2`, surveyor-days `=D2/7.5`, window days, surveyors needed `=ROUNDUP(E2/F2,0)` |
| Weekly client report | The six lines from the weekly report above, week by week |
| Exceptions | Exception type, site, asset, owner, week due, closed |
| Certificates | Store number, certificate type, month and year, attached to asset (Y/N) |

With the worked figures (750 hours, 7.5 hours a day, plus 30 full-survey days, in a 20-day window), the sizing tab returns 6.5, so seven surveyors, with the reserve shown in days.

## Related guides in this series

- Before this: *Moving Data Into MRI Evolution: Load Order Is the Migration*
- Next: *What Good Level 1 to Level 3 Support Looks Like for IBM Maximo, Maximo Application Suite and MRI Evolution* (Support and Hypercare series)
- See also: *Case Study: A University Moves Its Planned Maintenance Into MRI Evolution*

## Diagrams for the illustrator

1. **The map.** UK outline with 312 dots; 12 blink out; 300 remain with tier colours (all statutory; 30 sample sites highlighted).
2. **Pareto curve.** 2,700 descriptions; the first 300 shaded, reaching 85% of rows; keyword band to 94%; flat tail.
3. **Per 100 rows.** 100 icons; 12 fade; 8 new appear; "88 listed and real, ~96 on site".
4. **Reconciliation equation.** 9,800 + 30,950 + 250 = 41,000 turning green; rejects 250 → 28.
5. **Contract test.** Refrigeration 64 vs 52 with twelve store dots lighting after one rule; quarterly bars bunched then spread.
6. **Day 1 → day 90.** Fully verified sites 30 → 210; exceptions 1,900 → 260.

## Sources

- MRI Evolution G-Cloud 15 service definition (January 2026): data migration method and import templates: https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/709203/231765895062207-service-definition-document-2026-01-27-1906.pdf
- GOV.UK, Facilities Management Standard 002: Asset Data (verification sampling): https://www.gov.uk/government/publications/facilities-management-standards-for-govs-004-property/facilities-management-standard-002-asset-data
- SFG20 State of FM 2026 (register accuracy context), via Government Business: https://governmentbusiness.co.uk/node/30944

## Disclaimer

This article is general information, not professional advice. The provider, the retailer and all figures are synthetic. Validate with MRI Software's documentation and your own testing. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice, or for decisions based on this content. MRI Evolution is a product of MRI Software; SCAITECHS LTD is independent and not affiliated with MRI Software.
