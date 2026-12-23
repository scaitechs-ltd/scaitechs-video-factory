---
title: An Asset Register You Can Prove
lead: Stop sending engineers to machines that were removed years ago. This article shows how to measure trust in your MRI Evolution asset register, decide what to record before any survey, check the data before import, and keep it true afterwards.
theme: evolution
photo: plant
---
## A Wrong Register Sends People to Nothing

An engineer drives forty minutes to service air handling unit 7. On site there is only an empty concrete base with four bolt holes. The unit was removed two years ago during a repair, and nobody told the register.

In one synthetic estate this happened 112 times a year. At £85 for each visit, that is £9,520 a year spent on nothing. The new unit had no maintenance history at all.

This is common. The figures below come from SFG20's *State of FM 2026* survey.

:::fig bars
{"title":"Most Registers Are Not Fully Right","alt":"Bar chart from the SFG20 State of FM 2026 survey. Fewer than two in five respondents said their asset register was completely accurate. About 10 percent of organisations had no register. 38 percent did not update it on a schedule or did not know how often it was updated.","items":[["Completely accurate",40,"< 40%"],["No register at all",10,"about 10%",true],["No schedule, or not known",38,"38%",true]],"why":"Users of software put their accuracy near 70%, against 60% for spreadsheets and paper. Software helps, but does not do the job alone.","note":"Source: SFG20 State of FM 2026, as reported in the press."}
:::

Unless a source is given, the figures and organisations in this article are synthetic.

## Turn Trust Into Four Numbers

You can see that people trust a register when nobody keeps a private copy. Four properties create that trust. Publish each one every month as a percentage.

| What trust needs | Plain meaning | How to measure it | Target |
|---|---|---|---|
| Complete | Nothing important is missing | Statutory assets with a live schedule ÷ statutory assets found | 100% |
| Accurate | Records match the site | Found exactly as recorded ÷ assets sampled | 95% |
| Consistent | Two boilers look alike | Records that pass the field rules ÷ all records | 95% |
| Current | Changes appear quickly | Site changes recorded within 10 days ÷ all site changes | 90% |

The targets are suggestions. A statutory asset is one that the law requires you to maintain or inspect.

### Walk to a Sample of Assets

Accuracy cannot be calculated from the data alone. Pick assets at random from the register and walk to them. List separately anything you pass that is not recorded. The UK government's FM Standard 002 asks for the same: regular sample surveys, with different assets each time.

Synthetic example, with forty assets:

| Result | Count |
|---|---|
| Found exactly as recorded | 34 |
| In the register, not on site (ghosts) | 3 |
| On site, but recorded in the wrong room | 3 |

Accuracy is 34 ÷ 40 = **85%**, with six records to correct. Assets you pass that are not in the register go on the separate list. They are not part of the forty.

:::warn
**Forty assets show a problem, but not an exact number.** At 85%, the margin of error is about ±11 points (at 95% confidence). About 200 assets bring it to ±5 points. Always publish the sample size and the margin, and reach 200 with a different forty each month.
:::

## Decide the Level of Detail by Asset Type

Registers fail when the level of detail changes from one surveyor to the next. In a synthetic housing estate, region A recorded all 1,240 emergency light fittings. Region B recorded one line for each building. When a light failed its test in region B, the record could only say "somewhere in the building".

:::fig hub
{"title":"One Yes Means Its Own Record","alt":"The decision to record an asset individually, with three questions. Is it serviced on its own schedule? Is it inspected on its own for the law or an insurer? Will anyone ask what this one item cost or how often it failed? One yes means an individual record. Three times no means a grouped line with a quantity, or a component under a parent.","center":["message-circle-question-mark","Its own record?"],"items":[["calendar","Service","does it have its own schedule?"],["shield-check","Inspection","is it inspected for the law or an insurer?"],["search","Questions","will anyone ask its cost or failures?"]],"note":"Three times no: a grouped line with a quantity, or a component under a parent."}
:::

If you are in doubt, follow the paperwork. If the certificate lists items one by one, record them one by one.

| Asset type | Decision | Why |
|---|---|---|
| Boilers, lifts, generators, fire alarm panels | Individual | Own service and certificate |
| Fire doors inspected one by one | Individual | The certificate names each door |
| Emergency light fittings | Individual if tested and certified one by one | Annual duration test for each fitting |
| Standard office lights | Grouped by floor, with quantity | No individual maintenance or history |
| Fans in an air handling unit | Components under the unit | They fail and are serviced separately |

Do not make the tree too deep. Every level must be updated when a part is changed, and in practice nobody does it. Add a level only for components with their own maintenance or their own failure history.

## Keep One Classification List

Every asset needs exactly one class from one controlled list. That choice decides its planned maintenance, its criticality, its compulsory fields and its place in reports.

:::checklist
{"title":"Rules for the list","items":[["user","One owner approves every addition and change"],["list-checks","Each class points to a set of tasks, or says \"no planned maintenance\""],["circle-x","No class called \"Other\" or \"Miscellaneous\" in the live system"],["hourglass","Items that fit nowhere wait in staging, ideally less than a week"]]}
:::

Many UK estates align their classes with SFG20, a library of more than 1,500 maintenance schedules. SFG20 and MRI Software have presented an integration that brings schedules into MRI Evolution and creates classes and maintenance templates, with their criticality. It needs an SFG20 licence. Confirm with both companies which route your edition supports.

:::warn
**Choose one source for each class before the first load.** If the same classes also arrive through your import templates, you get everything twice, and planned maintenance doubles. Write the decision in the mapping specification.
:::

### Use Four Criticality Colours

FM Standard 002 uses four colours. They must drive something, such as default priorities or replacement order. If they do not, nobody will keep them right.

:::fig matrix
{"title":"What Each Colour Should Drive","alt":"Four criticality colours of FM Standard 002, with their meaning and what they should drive. Red: statutory or legal; fixed-date planned maintenance and default priority one for reactive calls. Pink: mandatory and business critical; tight response targets. Amber: function critical, best practice; standard response. Green: discretionary; running to failure is acceptable.","heads":["Meaning","What it drives"],"rows":[{"icon":"scale","label":"Red","color":"red","cells":["Statutory or legal","Fixed maintenance dates; P1 for calls"]},{"icon":"triangle-alert","label":"Pink","color":"purple","cells":["Mandatory, business critical","Tight response targets"]},{"icon":"gauge","label":"Amber","color":"yellow","cells":["Function critical, best practice","Standard response"]},{"icon":"leaf","label":"Green","color":"green","cells":["Discretionary","May run until it fails"]}],"note":"The box for pink is drawn in purple."}
:::

## Ask Only for Fields That Matter

An asset record in MRI Evolution has dozens of fields. If you try to fill them all, the survey never ends. A field matrix says which fields are compulsory for which kind of asset.

| Field | All assets | Statutory, safety | High-value plant | Grouped lines |
|---|---|---|---|---|
| Classification, location, description, status | ✓ | ✓ | ✓ | ✓ |
| Barcode | | ✓ | ✓ | |
| Serial number, install date | | ✓ | ✓ | |
| Condition grade with survey date | | ✓ | ✓ | |
| Criticality | | ✓ | ✓ | |
| Replacement cost, expected life | | | ✓ | |
| Quantity | | | | ✓ |

FM Standard 002 lists 27 core fields. This matrix is a practical start for a first survey. Add one field at a time, when someone has a real use for it.

- **Barcodes:** give each survey team its own block of numbers, so two teams never issue the same code. Record the barcode during the visit, never later from memory.
- **Condition:** always store the survey date with the grade. A grade C from six years ago says almost nothing about today.
- **Descriptions:** use one pattern: type and number, one key characteristic, then a hint of the place. Example: *Boiler 2, gas fired, 250 kW, Roof Plant Room 1.*

For condition, FM Standard 002 uses the BS 8544 grades. Agree the scale before the survey.

| Grade | Meaning |
|---|---|
| A | As new |
| B | Serviceable |
| C | Major repairs needed |
| D | Replacement advised |
| E | Upgrade needed |
| F | Asset required |
| X | Unknown |

## Check in Staging Before You Import

Staging is a waiting area outside the live system. In this synthetic example, a sports centre joins a maintenance contract.

:::fig steps
{"title":"One Building, From Survey to Live","alt":"Five steps to bring one building into the register: prepare the pack with lists, matrix, scale and barcodes; survey plant rooms first, then floor by floor; check the rows in staging; import; reconcile counts by class and room. The staging check is highlighted.","items":[["package","Prepare lists and barcodes"],["map","Survey plant rooms first"],["filter","Check rows in staging"],["upload","Import"],["scale","Reconcile by class and room"]],"hot":2,"hotlabel":"Most teams skip this","cols":5}
:::

The survey returned 386 rows. Staging found these problems:

| Issue | Rows | Fix |
|---|---|---|
| Location not in the hierarchy | 7 | Add a new roof plant room (3 rows); correct the other 4 |
| Duplicate barcode | 4 | Remove 3 rows for assets listed twice; replace 1 old label that was reused |
| Wrong classification | 11 | Reclassify with the owner of the list |
| Statutory asset without serial number or date | 12 | Return visit before import |

The import loaded 386 − 3 = **383** rows. The live counts by class and by room then matched the staging sheet exactly. Keep that pair of numbers: it is your evidence that the import was complete.

:::warn
**No statutory asset goes live without a maintenance schedule,** or a signed note that says why it does not need one.
:::

Why not import everything and correct it later? Because planned maintenance and mobile tasks start to use a duplicate as soon as it is live. You then have to correct history, not a spreadsheet.

## Let Every Repair Update the Register

The register is most accurate on the day the surveyors leave. To keep it that way, change how jobs are closed.

:::fig chain
{"title":"A Replacement Updates the Register","alt":"A chain of five boxes. The engineer closes the job. The system asks whether an asset was replaced. The old asset changes status and is never deleted. The new asset is created with its compulsory fields. The planned maintenance moves to the new asset. If this step is missing, the next visit is to a ghost.","items":[["wrench","Close the job","engineer on site"],["message-circle","Ask","was an asset replaced?"],["archive","Old asset","new status, never deleted"],["plus","New asset","with compulsory fields"],["calendar-check","Schedule","moves to the new asset"]],"key":4,"good":"**All five steps.** History and maintenance stay correct.","bad":"**Question missing.** The next visit finds nothing."}
:::

How you configure this depends on your release and mobile set-up. Test it from start to finish.

Sensors need the same care. MRI Evolution v7 introduces an IoT Hub integration. A sensor on a ghost asset sends alarms for a machine that left years ago, so walk a sample of the building before you map sensors to it.

Verify a share of the sites on foot each year, until every site is covered in your survey cycle. Give each region or contract a named owner.

### Run Five Checks on the First Monday

| Check | Example result |
|---|---|
| Active assets with no location | 0 |
| Statutory assets with no live schedule | 4 |
| Live schedules on inactive assets (these cause ghost visits) | 2 |
| Duplicate barcodes | 0 |
| Condition grades older than the survey cycle | 37 |

This SQL finds live schedules on inactive assets. Names vary by release. Use your export if you have no database access.

```sql
SELECT a.asset_code, a.status, p.ppm_code, p.next_due
FROM   assets a
JOIN   ppm_schedules p ON p.asset_id = a.asset_id
WHERE  p.active = 1
  AND  (a.status IS NULL OR a.status NOT IN ('Active', 'In service'));
```

### Expect Results in Six Months

In the synthetic estate, ghost visits fell from 112 a year to zero in six months (112, 64, 31, 12, 3, 0). Each figure is the number of yearly visits still scheduled on assets that are gone, counted each month.

| Property | Month 1 | Month 6 |
|---|---|---|
| Complete | 78% | 96% |
| Accurate (sample walk) | 85% | 95% |
| Consistent | 65% | 91% |
| Current | 40% | 86% |

"Current" improved most, because closing a job now asked the question.

## Start With This List

:::checklist
{"items":[["gauge","Define the four trust numbers and plan the first sample walk"],["layers","Decide the level of detail for each asset type"],["list-checks","Agree one classification list, one owner and one source for each class"],["triangle-alert","Agree criticality colours that drive priorities"],["table","Agree the field matrix, and the condition scale with survey dates"],["key","Reserve a block of barcodes for each survey team"],["filter","Check in staging before every import, and reconcile after it"],["shield-check","Give every statutory asset a schedule or a signed reason"],["wrench","Set up and test the replacement question at job closure"],["calendar","Run the five monthly checks and publish the numbers"]]}
:::

### Build the Scorecard in Ten Minutes

| Tab | Columns |
|---|---|
| Field matrix | Class, criticality colour, each compulsory field as Y/N |
| Barcode blocks | Team, first number, last number, issued on, returned unused |
| Sample walk | Date, asset code, result (as recorded, details wrong, not found), note; unregistered assets on a separate list |
| Trust numbers | Month, the four percentages, sample size |

Calculate the margin of error with one formula. With the accuracy in `B2` (0.85) and the sample size in `C2` (40), `=1.96*SQRT(B2*(1-B2)/C2)` gives 0.11. You then publish 85% ± 11 points.

The register depends on [a good location hierarchy](/insights-mri-evolution-asset-register-locations). Next, connect it to [planned maintenance](/insights-mri-evolution-ppm), or see [a scenario with 300 sites](/insights-scenario-300-site-asset-register).

## Sources

- [Government Business, SFG20 State of FM 2026 report](https://governmentbusiness.co.uk/node/30944)
- [FM Business Daily, SFG20 State of FM 2026 survey findings, April 2026](https://news.fmbusinessdaily.com/2026/04/less-than-2-in-5-fm-professionals-have-100-accurate-asset-registers-reveals-new-survey/)
- [SFG20, what is SFG20](https://www.sfg20.co.uk/what-is-sfg20)
- [SFG20 home page (1,500+ schedules), checked 22 December 2026](https://sfg20.co.uk/)
- [SFG20 and MRI webinar, integration of maintenance schedules](https://www.sfg20.co.uk/dpp/webinar/mri)
- [GOV.UK, Facilities Management Standard 002: Asset Data (GovS 004)](https://www.gov.uk/government/publications/facilities-management-standards-for-govs-004-property/facilities-management-standard-002-asset-data)
- [MRI Software, MRI Evolution v7, 31 March 2026](https://www.mrisoftware.com/ae/blog/mri-evolution-v7-your-key-to-a-connected-ecosystem/)
