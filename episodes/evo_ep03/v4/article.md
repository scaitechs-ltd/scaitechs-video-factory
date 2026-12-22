# An Asset Register You Can Prove

*By Flavio Negri, SCAITECHS LTD*

On a Tuesday morning an engineer drives forty minutes to service air handling unit 7. When they arrive, there is an empty concrete plinth with four bolt holes: the unit was removed two years ago, during a repair, and nobody told the register. In one synthetic estate this happened 112 times a year. At an average of £85 per wasted visit, that is £9,520 a year spent servicing nothing, before counting the new unit that had no maintenance history at all.

That estate is not unusual. In SFG20's *State of FM 2026* survey, only 15% of respondents said their asset register was completely accurate. Roughly one in ten organisations had no register at all, and 38% either did not update theirs on a schedule or did not know how often it was updated.

This guide shows how to build an asset register in MRI Evolution that you can prove is right, using four measurable properties, three decisions made before any survey, a staging step most teams skip, and a short set of monthly habits.

All organisations and figures below are synthetic unless a source is given.

## 1. Trust, measured

You can tell a register is trusted when nobody keeps a private copy any more: engineers find the boiler where the record says, planned maintenance lands on real assets, and finance stops maintaining a spreadsheet on the side. Trust rests on four properties, and each can be turned into a percentage you publish monthly.

| Property | Plain meaning | Measure | Suggested target |
|---|---|---|---|
| Complete | Nothing that needs servicing or replacing is missing | Statutory assets with a live PPM ÷ statutory assets found | 100% |
| Accurate | A walk round the building finds what the records say | Sample walk: found exactly as recorded ÷ assets sampled | 95% |
| Consistent | Two boilers on two sites look alike in the data | Records passing the attribute matrix ÷ all records | 95% |
| Current | A change made on Tuesday is in the register next week | Site changes recorded within 10 days ÷ all site changes | 90% |

### The sample walk

Accuracy is the honest measure, because it cannot be calculated from the data alone. Pick assets at random from the register, walk to them, and list separately anything you pass that is not recorded.

**Synthetic example.** Forty assets were sampled and walked:

| Result | Count |
|---|---|
| Found exactly as recorded | 34 |
| In the register, not on site (ghosts) | 3 |
| On site, but recorded in the wrong room | 3 |

Accuracy = 34 ÷ 40 = **85%**, with six records to fix. Assets you pass that are not in the register go on a separate list; they are not part of the forty.

The UK government's FM Standard 002 (asset data, under GovS 004) asks for exactly this: regular sample surveys, each covering different assets, so that over time the whole register is verified.

The SFG20 survey adds context: organisations using software put their register accuracy at around 70%, against around 60% for spreadsheets and paper. Software helps; it does not do the job by itself.

### How sure is a sample of forty?

A sample of forty is enough to see a problem, not enough to quote a number. At an observed 85%, the margin of error at 95% confidence is about ±11 points (1.96 × √(0.85 × 0.15 ÷ 40) ≈ 0.11). Around 200 assets bring it to about ±5 points (1.96 × √(0.85 × 0.15 ÷ 200) ≈ 0.05). Report the figure with its sample and margin ("85%, from 40 assets, ±11") and build up to 200 over several months of rolling walks, a different forty each time.

## 2. The granularity rule

Registers rarely fail because data is missing. They fail because the level of detail changes from one surveyor to the next.

**Synthetic example.** A housing provider's Region A recorded every emergency light fitting (1,240 of them). Region B recorded one line per building. The two regions' compliance figures meant different things, and when a light failed its annual test in Region B, the record could only say it was "somewhere in the building".

Decide granularity **by asset type, never by surveyor**, with three questions:

1. Is it serviced on its own schedule?
2. Is it inspected on its own, for the law or for an insurer?
3. Will anyone ever ask what that one item cost, or how often it failed?

One "yes" means an individual record. Three "no" answers mean a grouped line with a quantity, or a component under a parent.

When in doubt, follow the paperwork: if the inspector's certificate lists items one by one, record them one by one.

| Asset type | Decision | Why |
|---|---|---|
| Boilers, lifts, generators, fire alarm panels | Individual | Own service, own certificate |
| Fire doors inspected door by door | Individual | Certificate names each door |
| Emergency light fittings | Individual where tested and certified per fitting | Annual duration test per fitting |
| Standard office light fittings | Grouped per floor, with quantity | No individual maintenance or history |
| AHU supply and extract fans | Components under the AHU | Fail and are serviced separately |

### How deep should the tree go?

Every extra level is something to update each time a part is swapped, and in practice nobody does. A deep tree that is out of date is worse than a shallow one that is correct. Add a level only where it earns its keep: separately maintained components, or components with their own failure history.

## 3. One classification list

Every asset needs exactly one classification from one controlled list. That single choice drives which planned maintenance it receives, its criticality, which attributes are compulsory and how it is reported.

Rules for the list:

- **One owner** approves additions and changes.
- **Each class points to a task set**, or carries an explicit "no planned maintenance" flag.
- **No catch-all class** ("Other", "Miscellaneous") in production.
- **Unfit items wait in staging** while the owner decides, ideally within a week; a new class goes live only once its maintenance tasks are attached.

### SFG20 as the backbone

Many UK estates align classes with a maintenance library such as SFG20, which publishes more than 1,500 maintenance schedules and issues updates through the year. SFG20 and MRI Software have presented an integration in which MRI Evolution pulls schedules through an interface, creating classifications and PPM templates with criticality carried across. It requires an SFG20 licence, and which route your edition supports is one to confirm with both companies.

**Where it bites.** If the same classes also arrive through your migration import templates, you get two of everything and planned maintenance doubles. Decide **one source per class** before the first load, and write it in the mapping specification.

### Criticality, kept short

FM Standard 002 uses four criticality colours:

| Colour | Meaning | What it should drive |
|---|---|---|
| Red | Statutory or legal | Fixed-date PPM; P1 default for reactive calls |
| Pink | Mandatory, business critical | Tight response targets |
| Amber | Function critical, best practice | Standard response |
| Green | Discretionary | Run-to-fail acceptable |

If criticality does not drive anything (priority defaults, replacement order), nobody will keep it right.

## 4. The attribute matrix

MRI Evolution's asset record has dozens of fields, from manufacturer, model and serial number to purchase and replacement cost, lifespan, warranty, condition and risk scores. Try to fill them all for every asset and the survey never ends. The attribute matrix decides which fields are compulsory for which kind of asset.

| Field | All assets | Statutory and safety | High-value plant | Grouped populations |
|---|---|---|---|---|
| Classification, location, description, status | ✓ | ✓ | ✓ | ✓ |
| Barcode | | ✓ | ✓ | |
| Serial number, install date | | ✓ | ✓ | |
| Condition grade **with survey date** | | ✓ | ✓ | |
| Criticality | | ✓ | ✓ | |
| Replacement cost, expected life | | | ✓ | |
| Quantity | | | | ✓ |

FM Standard 002 lists 27 core asset fields; the matrix above is a practical subset for a first survey. Extend it deliberately, one field at a time, when someone has a real use for it.

### Labels

Give each survey team its own block of barcode numbers so two teams can never issue the same code, and record the barcode in the same visit as the asset, never later from memory.

### Condition grades

A grade of C from six years ago says almost nothing about today; always store the survey date with the grade. If you need a scale, FM Standard 002 uses the BS 8544 grades:

| Grade | Meaning |
|---|---|
| A | As new |
| B | Serviceable |
| C | Major repairs needed |
| D | Replacement advised |
| E | Upgrade needed |
| F | Asset required |
| X | Unknown |

Agree the scale before the survey, not after.

### Descriptions

One pattern: type and number, one key characteristic, then a hint of where. *Boiler 2, gas fired, 250 kW, Roof Plant Room 1.* The location field remains the truth; the description just helps a human find the asset.

## 5. Onboarding one building

A synthetic sports centre is joining the maintenance contract.

**1. Pre-survey pack.** The surveyors arrive with everything decided: the location list, the classification list, the attribute matrix, the condition scale and their own barcode block.

**2. Survey.** Plant rooms first (that is where most of the value and maintenance sits), then floor by floor.

**3. Staging checks.** Before a single row goes near the live system it sits in a staging sheet and is checked. 386 rows came back:

| Issue | Rows | Fix |
|---|---|---|
| Location not in hierarchy | 7 (3 were a roof plant room built after the last survey) | Add the plant room to the hierarchy; correct the other 4 |
| Duplicate barcode | 4 (3 assets listed twice; 1 old label reused) | Remove the 3 duplicate rows; re-label the other |
| Wrong classification | 11 | Reclassify with the list owner |
| Statutory asset missing serial or install date | 12 | Return visit before import |

**4. Import.** 386 − 3 duplicates = **383** rows loaded.

**5. Reconcile.** Count live records by class and by room and compare with the staging sheet. They matched to the row. That matching pair of numbers is your evidence if anyone asks how you know the import was complete.

**Gate.** No statutory asset goes live without a maintenance schedule attached, or a signed note saying why it does not need one.

Why not import everything and fix it in the system? Because once a duplicate is live, planned maintenance and mobile tasks start using it. You are then fixing history, not a spreadsheet.

## 6. Keeping it true

The day the surveyors leave is the most accurate your register will ever be, unless the way work is closed changes. The ghost AHU at the start of this article was replaced during a reactive repair; the job closed, and the register never heard about it.

### Replacement at the point of work

Make the job update the register:

1. The engineer closes the job.
2. Closure prompts: *was an asset replaced?*
3. The old asset's status changes (it is never deleted, so its history keeps its home).
4. The new asset is created with the matrix fields.
5. The planned maintenance moves to the new asset.

How this is configured depends on your release and mobile set-up; test it as one of your journey tests.

### Sensors need the right asset

MRI Evolution v7 introduces an IoT Hub integration. A sensor reading is useful only if it is attached to the asset that is really there; attach it to a ghost and alarms go to a machine that left two years ago. Run the sample walk on any building before sensors are mapped to it.

### Rolling verification and owners

Verify a share of sites on foot each year, so every site is walked at least once in your survey cycle. Give each region or contract a named owner for its slice of the register.

### Five monthly checks

Run on the first Monday of the month, on the same export:

| # | Check | Synthetic result |
|---|---|---|
| 1 | Active assets with no location | 0 |
| 2 | Statutory assets with no live PPM | 4 |
| 3 | Live PPM on inactive assets (the source of ghost visits) | 2 |
| 4 | Duplicate barcodes | 0 |
| 5 | Condition grades older than the survey cycle | 37 |

Illustrative SQL for check 3 (names vary by release; use your export where you have no database access):

```sql
SELECT a.asset_code, a.status, p.ppm_code, p.next_due
FROM   assets a
JOIN   ppm_schedules p ON p.asset_id = a.asset_id
WHERE  p.active = 1
  AND  a.status NOT IN ('Active', 'In service');
```

### The result

In the synthetic estate, ghost visits fell from 112 a year to zero in six months (112, 64, 31, 12, 3, 0: the yearly visits still scheduled on assets that are gone, counted each month). The trust score moved as follows:

| Property | Month 1 | Month 6 |
|---|---|---|
| Complete | 78% | 96% |
| Accurate (sample walk) | 85% | 95% |
| Consistent | 65% | 91% |
| Current | 40% | 86% |

Currency moved most, simply because closing a job now asked the question.

## Register checklist

- [ ] Four trust measures defined; sample walk scheduled
- [ ] Granularity decided per asset type (three questions; follow the certificate)
- [ ] One classification list, one owner, no catch-all class; one source per class
- [ ] Criticality colours agreed and driving priorities
- [ ] Attribute matrix agreed; condition scale with survey dates
- [ ] Barcode blocks reserved per survey team
- [ ] Staging checks before every import; reconciliation after
- [ ] Every statutory asset has a schedule or a signed reason
- [ ] Replacement at the point of work configured and tested
- [ ] Five monthly checks running; trust score published

## Template you can build in ten minutes: the register trust scorecard

| Tab | Columns |
|---|---|
| Attribute matrix | Class, criticality colour, mandatory fields (classification, location, description, status, barcode, serial, install date, condition + date, replacement cost, life, quantity) as Y/N |
| Barcode blocks | Team, first number, last number, issued on, returned unused |
| Sample walk | Date, asset code, found as recorded / found, details wrong / not found, note (list unregistered assets separately) |
| Trust numbers | Month, completeness %, accuracy %, consistency %, currency %, sample size |

The margin on the sample walk is one formula. With the accuracy in `B2` (for example 0.85) and the sample size in `C2` (for example 40): `=1.96*SQRT(B2*(1-B2)/C2)` gives 0.11, so you quote 85% ± 11 points. Put it next to every accuracy figure you publish.

## Related guides in this series

- Before this: *A Location Hierarchy in MRI Evolution That Survives Re-Tender*
- Next: *Planned Maintenance in MRI Evolution: Three Layers, One Control Total*
- See also: *Mobile Working With MRI Evo GO: The Field Basics*
- See also: *Case Study: 300 Sites Into MRI Evolution in Twelve Weeks*

## Diagrams for the illustrator

1. **Ghost plinth.** An empty concrete plinth with bolt holes, a job card "Service AHU-07" and a red stamp "removed 2 years ago".
2. **Trust radar.** Four axes (Complete, Accurate, Consistent, Current); month-1 shape inside the month-6 shape.
3. **Region A vs Region B.** Left: a building filled with 1,240 small dots; right: one block per building; a "not comparable" bar across both.
4. **Classification fan-out.** One class node with arrows to task set, criticality, attribute rules, reports and lifecycle.
5. **Staging funnel.** 386 rows in; issue slices peeling off; 383 out; two matching counters.
6. **Replacement flow.** Five steps with the PPM link visibly jumping from the old asset to the new one.

## Sources

- SFG20 State of FM 2026 report, as reported by Government Business: https://governmentbusiness.co.uk/node/30944
- SFG20, "What is SFG20": https://www.sfg20.co.uk/what-is-sfg20
- SFG20 home page (1,500+ schedules; 200+ schedule updates a year), checked 22 December 2026: https://sfg20.co.uk/
- FM Business Daily, SFG20 State of FM 2026 survey findings (15% fully accurate; 38% no schedule or unknown; about 70% vs 60% accuracy), April 2026: https://news.fmbusinessdaily.com/2026/04/less-than-2-in-5-fm-professionals-have-100-accurate-asset-registers-reveals-new-survey/
- SFG20 x MRI webinar, "Driving Smarter Maintenance Through MRI and SFG20 Integration": https://www.sfg20.co.uk/dpp/webinar/mri
- GOV.UK, Facilities Management Standard 002: Asset Data (GovS 004): https://www.gov.uk/government/publications/facilities-management-standards-for-govs-004-property/facilities-management-standard-002-asset-data
- MRI Software, "MRI Evolution v7 – Your key to a connected ecosystem", 31 March 2026: https://www.mrisoftware.com/ae/blog/mri-evolution-v7-your-key-to-a-connected-ecosystem/

## Disclaimer

This article is general information, not professional advice. Survey statistics are as reported by the cited sources; all other organisations and figures are synthetic. Product behaviour varies by release and configuration; validate with MRI Software's and SFG20's documentation and your own testing. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice, or for decisions based on this content. MRI Evolution is a product of MRI Software; SCAITECHS LTD is independent and not affiliated with MRI Software or SFG20.
