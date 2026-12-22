# Planned Maintenance in MRI Evolution: Three Layers, One Control Total

*By Flavio Negri, SCAITECHS LTD*

A monthly safety check is completed on 13 January. The next is completed on 15 February. Both show as "on time" in every report, yet 33 days passed between them, and the rule says no more than a month. Nothing failed in the software. The schedule did exactly what it was configured to do.

This guide explains the mechanics of planned preventive maintenance (PPM) in MRI Evolution that decide whether compliance is real or only reported: the three layers PPM is made of, how Evolution holds each one, the choice between fixed and shiftable dates, the control total that proves what was generated, and how to flatten a year's workload without moving a statutory task out of its window. A companion case study follows a synthetic university through the same ideas as a six-month project.

All organisations and figures below are synthetic.

## 1. Three layers, three speeds

PPM is three different things that change at different speeds and belong to different people.

| Layer | What it says | Changes when | Owner |
|---|---|---|---|
| 1. Task library | What a type of asset needs, and how often | A standard or regulation changes | Technical lead |
| 2. Schedules | Which real assets get which tasks, from when, by whom | Assets are added, removed or re-contracted | CAFM administrator |
| 3. Generated work | What is due this period, and who will do it | Every planning cycle | Planners |

Kept apart, a change to a standard is one edit in layer 1 that flows to every schedule using it. Blended, the same change means editing hundreds of copied schedules by hand. A few copies always slip through, and they never complain: they keep producing work to last year's rule.

The first job is therefore organisational: agree and write down the three owners. When something goes wrong, the first diagnostic question is always *which layer does this live in?*

### How MRI Evolution holds the layers

| Layer | Evolution object | Key behaviour |
|---|---|---|
| Task library | Instruction set | Selecting it on a PPM fills code, priority, compliance flag, discipline and estimates |
| Schedules | PPM (a frequency-based work instance on an asset) | Interval = period × frequency unit (six-monthly = period 6, frequency monthly); building and location come from the asset; contract and optional resource; last issued date drives the next issue date |
| Generated work | Dormant tasks → issued (active) tasks | Dormant tasks are built ahead for planning; issuing assigns resources and can generate permits and mobile audits; auto issue can promote tasks a set number of days before they fall due |

Decide who may edit, cancel or downgrade SLA targets, tasks and PPM schedules, and restrict everyone else. Exact screens, permissions and option names vary by release; confirm them for yours.

### Where Evolution bites: the dormant horizon

How many years ahead dormant tasks are built is a contract setting. When you edit a schedule you need to know which dormant tasks were rebuilt and which were not, so **count dormant tasks after every change, not before**. Filter by contract and due month, export the totals and keep them with the change record.

## 2. The task library

Write instructions for a competent engineer who has never seen the building.

- One action per step, each with an expected result.
- Every reading a number with a unit, in its own field, not free text.
- Safety prerequisites first.
- Statutory steps marked, with the standard they come from, so an auditor can trace them.

A synthetic example:

```text
MECH-BOILER-GAS-12M-STD   Annual service, gas boiler
01  Isolate and lock off                     (SAFETY)
02  Inspect flue and terminal                (STATUTORY)   expected: no defects
03  Record CO2                               [reading, %]  expected: per manufacturer
04  Record flow temperature                  [reading, °C]
05  Test safety devices                      (STATUTORY)   expected: operate
```

A stored reading is evidence; a ticked box is only a claim.

### Naming

Build each name from four parts so that sets sort and filter the same way in every report:

| Discipline | Asset type | Frequency | Variant | Name |
|---|---|---|---|---|
| MECH | BOILER-GAS | 12M | STD | MECH-BOILER-GAS-12M-STD |
| ELEC | EMLIGHT | 1M | FUNC | ELEC-EMLIGHT-1M-FUNC |
| ELEC | EMLIGHT | 12M | DUR3H | ELEC-EMLIGHT-12M-DUR3H |

### Control the variants

Keep one instruction set per asset type and frequency. Hold local notes (where the key is kept, access restrictions) on the asset or location, not in a copied instruction set.

**Synthetic example: rationalising a library.** A portfolio where every site had its own edited copies was rationalised:

| | Annual visits |
|---|---|
| Before | 21,800 |
| Duplicate and ghost schedules removed | −2,000 |
| Visits above the standard frequency (habit) reduced | −1,900 |
| **After** | **17,900** |

Total reduction: 3,900 visits a year, each one explained.

### Updates

If you use SFG20, it publishes more than 200 schedule updates a year and offers a review-and-approve step before updates are applied. Whatever your source, name one owner who decides each update and applies it once, with the date, so you can show which version of an instruction applied on which day.

## 3. Schedules on assets

**Hold schedules on the asset, not the room.** A schedule on a plant room cannot say which of its three boilers was serviced, and that is precisely what an auditor asks. Asset-level schedules also carry history across replacements.

**Work with no asset** (clearing gutters on a block, for example) belongs on the location as a location-based task. Do not invent an asset called "Gutters": fake assets inflate counts and appear in lifecycle reports as kit to be replaced.

**One representation per interval.** If two spellings exist, every count and report must know both, and one day one of them will not.

| Interval | Always written as |
|---|---|
| Weekly | Period 1, frequency weekly |
| Monthly | Period 1, frequency monthly |
| Quarterly | Period 3, frequency monthly |
| Six-monthly | Period 6, frequency monthly |
| Annual | Period 12, frequency monthly (never "1 yearly") |

**Make the deliverer true:** in-house, subcontractor or specialist, under the contract that pays for it. Put a named resource on the schedule only if the same resource always does the work; otherwise assign at issue.

**Lock statutory schedules**, and keep a log line for every unlock: who, when and why.

## 4. Fixed or shiftable

When a task is done early or late, should the next due date move?

| | Fixed pattern | Shiftable PPM |
|---|---|---|
| Due | 15 January | 15 January |
| Done | 13 January | 13 January |
| Next due | 15 February | 13 February |
| Gap between visits | **33 days** | One month |

With a fixed pattern both visits are "on time" and the maximum interval is still breached. With a shiftable PPM, Evolution calculates the next date from the actual completion, so the gap stays within the interval as long as each visit is done by its due date. A late visit still breaches it.

### Why not make everything shiftable?

Drift. If a shiftable monthly task is done four days late every time, each due date moves four days later. After eleven cycles the December visit has slid about 44 days, into late January. For a regime judged against calendar windows ("once in every quarter"), drift eventually loses a window.

The wording of the rule tells you which one you need:

| Rule wording | Type | Suits |
|---|---|---|
| "Not more than one month between tests" | Maximum interval | Shiftable |
| "Once in every calendar quarter" | Calendar window | Fixed |

Decide per regime with your competent person, write the choice on the instruction set, and test the behaviour on one family of assets before rolling it out.

## 5. The control total

Before anything is generated, work out what should be generated.

| Assets | Frequency | Tasks a year |
|---|---|---|
| 4 boilers | Annual | 4 |
| 6 air handling units | Quarterly | 24 |
| 20 emergency lights | Monthly function + annual duration | 240 + 20 = 260 |
| Fire alarm system | Weekly | 52 |
| 30 thermostatic mixing valves | Six-monthly | 60 |
| **Total** | | **400** |

With dormant work built two years ahead, the system should hold about 800 dormant tasks for this building.

**Synthetic example.** The count after loading is 752: **48 short**, which is 24 a year. Which line is 24? The air handling units: one quarterly schedule never reached the six units (6 × 4 × 2 years = 48). The dormant layer found it months before an engineer would have. If the count is high instead, look for copies: two schedules for the same asset and frequency.

Illustrative query shape (names vary by release):

```sql
SELECT asset_type, COUNT(*) AS dormant_tasks
FROM   tasks
WHERE  status = 'Dormant'
  AND  building_code = 'DEMO-B01'
GROUP BY asset_type
ORDER BY asset_type;
```

Keep the control total with the contract and update it whenever assets are added or removed, so next year's comparison starts from the right number.

### The monthly generation check

1. **Count** the work due, per site and per trade.
2. **Compare** with last month and the same month last year; anything more than ±10% needs a reason.
3. **Look for the usual suspects:** tasks on inactive assets, statutory assets with no schedule, duplicates.
4. **Explain** every difference in writing **before** issuing.
5. **Issue.**

**Synthetic example.** A site normally has about 310 tasks due a month. This month it had 372: 62 over, or 20%, outside tolerance. A bulk copy had cloned 62 emergency lighting tests. The count stopped 62 wasted visits before anyone drove anywhere.

## 6. Flattening the load

Every maintenance year has a shape, and it is usually an accident: schedules start when contracts start, and contracts cluster in January and April.

**Synthetic example.** A team has 400 planned hours a month (4,800 a year) and plans to 95% of capacity: a ceiling of **380 hours a month**. Its planned work totals **4,540 hours**, which fits within the annual ceiling of 4,560 hours, but not month by month.

| Month | Before (h) | Move | After (h) |
|---|---|---|---|
| Jan | 690 | −310 (70 to Feb, 80 to Mar, 20 to each of May–Dec) | 380 |
| Feb | 310 | +70 | 380 |
| Mar | 300 | +80 | 380 |
| Apr | 520 | −140 (20 to each of May–Nov) | 380 |
| May | 340 | +20 +20 | 380 |
| Jun | 340 | +20 +20 | 380 |
| Jul | 340 | +20 +20 | 380 |
| Aug | 340 | +20 +20 | 380 |
| Sep | 340 | +20 +20 | 380 |
| Oct | 340 | +20 +20 | 380 |
| Nov | 340 | +20 +20 | 380 |
| Dec | 340 | +20 | 360 |
| **Total** | **4,540** | **0** | **4,540** |

Checks: January sheds 70 + 80 + (8 × 20) = 310 hours; April sheds 7 × 20 = 140 hours. After the moves, every month is at or below the 380-hour ceiling, and the annual total is unchanged at 4,540 hours (94.6% of capacity), leaving 20 hours of room in December.

### How to move work in Evolution

- Change the start month or the last issued date on the schedules concerned.
- Choose what moves by **building or route**, never at random, so an engineer still visits each building once a month rather than three times.
- **Move non-statutory work first.** A statutory task moves only inside its legal window, only before its next generation run, and with the change logged.
- Work already issued does not move when the schedule changes; only future dormant work follows.
- **Verify in the dormant layer**, month by month, before the next issue run. If dormant hours do not match the plan, a schedule did not take the change.

A flat year matters beyond the planners: specialist subcontractors staff for their busiest month and price it into the quiet ones.

### Calibrate the estimates before you flatten

Every hour in the load plan comes from the time estimate on an instruction set (layer 1). **Synthetic example:** the building from the control total has 20 emergency lights, so 240 monthly tests a year. Each was estimated at 5 minutes; completed jobs show a median of 12. The shortfall is 240 × 7 = 1,680 minutes, or 28 hours a year in one building. Across a team's 40 buildings that is 1,120 hours, against a year with only 260 hours of room (4,800 − 4,540).

Method: take the ten task types with the most planned hours, compare each estimate with the median actual time from three months of completed jobs, and correct the instruction set where they differ by more than about 20%. Then rerun the load plan.

## Diagnosing faults by layer

Most PPM complaints can be traced to one layer within minutes if you ask the right first question.

| Symptom | Likely layer | First check |
|---|---|---|
| Engineers follow an out-of-date procedure | 1 — library | Is there a local copy of the instruction set? |
| Work generated for an asset that no longer exists | 2 — schedules | Is the schedule still active on an inactive asset? |
| Same asset visited twice in a month | 2 — schedules | Two schedules for one asset and frequency? |
| Statutory interval breached though every task was "on time" | 2 — schedules | Fixed pattern where the rule is a maximum interval? |
| Month suddenly 20% heavier | 3 — generated work | Bulk copy or re-phasing since last month? |
| Dormant count does not match the control total | 2 or 3 | Missing schedule, or dormant tasks not rebuilt after an edit? |
| Compliance report disagrees with the grid | Reporting | Are suspended or dropped tasks counted the same way? |

Write the answer into the monthly generation record. Over a year, the pattern of faults shows which layer needs its owner's attention.

## PPM mechanics checklist

- [ ] Three layer owners named in writing
- [ ] Instruction sets: one per asset type and frequency; readings as data; statutory steps referenced
- [ ] Naming standard applied; update owner and review process in place
- [ ] Schedules on assets; location tasks for work with no asset
- [ ] One representation per interval
- [ ] Deliverers correct; resources named only where fixed
- [ ] Statutory schedules locked; unlock log running
- [ ] Fixed or shiftable decided per regime and recorded on the instruction set
- [ ] Control total calculated and reconciled against the dormant count
- [ ] Monthly generation check (count, compare, explain, issue) running
- [ ] Monthly load under the planning ceiling; statutory windows respected

## Template you can build in ten minutes: the control total and load calculator

| Tab | Columns |
|---|---|
| Control total | Building, asset type, quantity, visits a year per asset, tasks a year `=C2*D2`, dormant horizon (years), expected dormant `=E2*F2`, counted, gap `=H2-G2`, gap ÷ tasks a year (which line is it?) |
| Monthly check | Site, trade, due this month, last month, same month last year, change % `=(C2-D2)/D2`, reason if over 10% |
| Load plan | Month, planned hours before, moved out, moved in, after, ceiling, under ceiling `=E2<=F2` |
| Estimate calibration | Instruction set, estimate (min), median actual (min), difference % `=(C2-B2)/B2`, corrected (Y/N) |

In the control-total tab, the ratio of the gap to each line's yearly tasks points straight at the suspect: in the worked example, 48 ÷ 24 = 2 years of one quarterly schedule.

## Related guides in this series

- Before this: *An Asset Register You Can Prove*
- Next: *Case Study: A University Moves Its Planned Maintenance Into MRI Evolution*

## Diagrams for the illustrator

1. **The 33-day gap.** Two calendar months with green ticks on 13 January and 15 February and a red bracket "33 days".
2. **Three-layer stack.** Library, schedules, generated work as stacked bands, each with an owner badge and a speed icon (years, months, weeks); mapped to Evolution objects on the right.
3. **Fixed vs shiftable timelines.** Two parallel timelines; on the second, the next-due marker slides back to the completion date.
4. **Control total.** The five-row table summing to 400; beside it, counters "expected 800 / counted 752 / −48" with the AHU row highlighted.
5. **Load chart.** Twelve monthly bars before and after, with a capacity line at 400 and a planning ceiling at 380; moved hour-blocks shown as coloured segments.

## Sources

- MRI Software, MRI Evolution product pages and G-Cloud 15 service definition (January 2026), including the PPM planner: https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/709203/231765895062207-service-definition-document-2026-01-27-1906.pdf
- SFG20, "What is SFG20" (update process, statutory and non-statutory tasks): https://www.sfg20.co.uk/what-is-sfg20
- SFG20 home page (200+ schedule updates a year), checked 22 December 2026: https://sfg20.co.uk/
- GOV.UK, Facilities Management Standard 002: Asset Data (criticality and maintenance data): https://www.gov.uk/government/publications/facilities-management-standards-for-govs-004-property/facilities-management-standard-002-asset-data

## Disclaimer

This article is general information, not professional or legal advice. All organisations and figures are synthetic. Statutory intervals and the interpretation of maintenance rules must be confirmed with competent persons and the relevant standards. Product behaviour varies by release and configuration; validate with MRI Software's documentation and your own testing. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice, or for decisions based on this content. MRI Evolution is a product of MRI Software; SCAITECHS LTD is independent and not affiliated with MRI Software.
