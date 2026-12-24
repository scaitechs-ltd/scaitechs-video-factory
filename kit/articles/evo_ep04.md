---
title: Planned Maintenance in MRI Evolution: Three Layers, One Control Total
lead: Know that every planned task exists, before an engineer or an auditor finds the gap. This guide shows who should own each layer of the plan, how to calculate what the system must generate, and how to spread the work evenly over the year.
theme: evolution
photo: factory
---
## Two Visits on Time, One Rule Broken

A monthly safety check is completed on 13 January. The next one is completed on 15 February. Every report shows both as “on time”. Yet 33 days passed between them, and the rule says no more than a month.

Nothing failed in the software. The schedule did exactly what someone configured. Planned preventive maintenance (PPM) is safe only when you understand that configuration.

## Give Each Layer an Owner

PPM is three things. They change at different speeds and belong to different people.

:::fig matrix
{"title":"Three Layers, Three Speeds, Three Owners","alt":"Three layers of planned maintenance. The task library says what each asset type needs, changes when a standard changes, is owned by the technical lead, and is held as instruction sets. Schedules say which asset gets which task, change with assets and contracts, are owned by the CAFM administrator, and are held as PPM records. Generated work says what is due now, changes every planning cycle, is owned by planners, and is held as dormant and issued tasks.","heads":["Task library","Schedules","Generated work"],"rows":[{"icon":"message-circle-question-mark","label":"It says","color":"blue","cells":["What a type of asset needs","Which asset gets which task","What is due, and for whom"]},{"icon":"refresh-cw","label":"It changes","color":"teal","cells":["When a standard changes","When assets or contracts change","Every planning cycle"]},{"icon":"user","label":"Owner","color":"purple","cells":["Technical lead","CAFM administrator","Planners"]},{"icon":"database","label":"In Evolution","color":"navy","cells":["Instruction set","PPM record","Dormant, then issued tasks"]}]}
:::

When the layers stay apart, a change to a standard is one edit in the library. When they are mixed, someone must edit hundreds of copied schedules by hand. A few copies always slip through, and they keep producing work to last year's rule.

Write down the three owners first. When something goes wrong, the first question is always: which layer does this live in?

### See How Evolution Links Them

Selecting an instruction set on a PPM fills in the code, priority, compliance flag, discipline and estimates. The PPM adds the interval, contract and optional resource. Building and location come from the asset. The last issued date drives the next issue date.

Evolution then builds **dormant tasks** ahead of time for planning. Issuing a task assigns the resource, and can create permits and mobile audits. Auto issue can release tasks a set number of days before they are due.

Decide who may edit, cancel or downgrade SLA targets, tasks and PPM schedules, and restrict everyone else. Screens, permissions and option names vary, so confirm them for your release.

:::warn
**Count dormant tasks after every change, not only before.** A contract setting decides how many years ahead they are built. After you edit a schedule, you must know which dormant tasks were rebuilt. Filter by contract and due month, export the totals and keep them with the change record.
:::

## Keep One Instruction for Each Job

Write for a competent engineer who has never seen the building. Put safety first. Use one action in each step, with an expected result. Give every reading its own field and a unit. Mark each statutory step with the standard it comes from.

```text
MECH-BOILER-GAS-12M-STD   Annual service, gas boiler
01  Isolate and lock off            (SAFETY)
02  Inspect flue and terminal       (STATUTORY)   expected: no defects
03  Remove lock, restore supplies   (SAFETY)
04  Restart the boiler                            expected: normal start
05  Record CO2                      [reading, %]  expected: per manufacturer
06  Record flow temperature         [reading, °C]
07  Test safety devices             (STATUTORY)   expected: operate
```

This is a short example, not a full procedure. In the UK, gas work needs a Gas Safe registered engineer. Always follow the manufacturer's instructions.

A stored reading is evidence. A ticked box is only a claim.

The name has four parts, so sets sort and filter in the same way everywhere: discipline, asset type, frequency and variant. Two more examples are `ELEC-EMLIGHT-1M-FUNC` (monthly function test) and `ELEC-EMLIGHT-12M-DUR3H` (annual duration test).

Keep one set for each asset type and frequency. Store local notes, such as where the key is, on the asset or the location. Do not store them in a copied set.

:::fig bars
{"title":"Fewer Copies, Fewer Visits","alt":"Annual visits in one example portfolio. Before the clean-up there were 21,800 visits. Removing duplicate and ghost schedules cut 2,000. Reducing visits above the standard frequency cut 1,900. After the clean-up 17,900 visits remained.","items":[["Before",21800,"21,800",true],["Duplicates and ghosts removed",2000,"2,000"],["Extra visits from habit removed",1900,"1,900"],["After",17900,"17,900"]],"why":"That is 3,900 fewer visits a year, each one explained.","note":"Illustrative figures."}
:::

SFG20, the UK library of maintenance specifications, publishes hundreds of schedule updates a year. It offers a step to review and approve them. Whatever your source, one named owner decides on each update and applies it once, with the date. You can then show which version applied on which day.

## Put Schedules on Real Assets

**Hold the schedule on the asset, not the room.** A schedule on a plant room cannot say which of its three boilers was serviced. An auditor asks exactly that. The history also stays with the right machine when an asset is replaced.

**Use a location task when there is no asset.** Clearing the gutters of a block is one example. Do not invent an asset called “Gutters”. Fake assets inflate the counts and appear in reports as equipment to replace.

**Write each interval in one way:**

| Interval | Always written as |
|---|---|
| Weekly | Period 1, frequency weekly |
| Monthly | Period 1, frequency monthly |
| Quarterly | Period 3, frequency monthly |
| Six-monthly | Period 6, frequency monthly |
| Annual | Period 12, frequency monthly (never “1 yearly”) |

**Name the real deliverer:** in-house, subcontractor or specialist, under the contract that pays. Put a named person on the schedule only if the same person always does the work. Otherwise assign at issue.

**Restrict changes to statutory schedules.** Keep a log each time someone opens one for editing: who, when and why. If an inspection finds a defect, raise the repair as a linked job, so the compliance picture includes it.

## Read the Rule Before You Choose the Date Type

Should the next due date move when a visit is early or late? The wording of the rule tells you.

:::fig columns
{"title":"Fixed or Shiftable?","alt":"Two date types for a task due 15 January and done 13 January. Fixed: next due 15 February, a gap of 33 days; suits rules such as once in every calendar quarter; it can breach a maximum interval. Shiftable: next due 13 February, one month later; suits rules such as not more than one month between tests; repeated late visits make the dates drift.","cols":[{"title":"Fixed","icon":"calendar","color":"blue","fit":"“Once in every calendar quarter”","points":[["-","Due 15 Jan, done 13 Jan"],["-","Next due 15 Feb: 33 days"],["y","Stays in its calendar window"],["n","Can break a maximum interval"]]},{"title":"Shiftable","icon":"refresh-cw","color":"teal","fit":"“Not more than one month between tests”","points":[["-","Due 15 Jan, done 13 Jan"],["-","Next due 13 Feb: one month"],["y","An early visit cannot stretch the gap"],["n","Late visits make the dates drift"]]}]}
:::

A shiftable date protects the interval only if the next visit is on time. A late visit still breaks it.

Drift is the other risk. If a monthly task is four days late every time, each due date moves four days. After eleven cycles, the December visit has moved about 44 days, into late January. A rule based on calendar windows will eventually lose a window.

Decide for each regime with your competent person. Write the choice on the instruction set, and test it on one family of assets first. The article on [calendar and shiftable PPMs](/insights-mri-evolution-ppm) covers special cases such as gas checks.

## Calculate What the System Must Generate

A control total is the number of tasks you expect. Work it out before the system generates anything.

| Assets | Frequency | Tasks a year |
|---|---|---|
| 4 boilers | Annual | 4 |
| 6 air handling units | Quarterly | 24 |
| 20 emergency lights | Monthly function test and annual duration test | 260 |
| 1 fire alarm system | Weekly | 52 |
| 30 thermostatic mixing valves | Six-monthly | 60 |
| **Total** | | **400** |

With dormant work built two years ahead, this building should hold about 800 dormant tasks. The system holds 752.

:::fig chain
{"title":"Find the Missing 48 Tasks","alt":"A chain of four boxes. Expected 800 dormant tasks in two years. Counted 752. The gap is 48, which is 24 a year. The line with 24 tasks a year is the air handling units: one quarterly schedule never reached the six units.","items":[["target","Expected 800","400 a year, two years"],["search","Counted 752","in the dormant layer"],["minus","Gap 48","24 for each year"],["fan","Six air units","the line with 24 a year"]],"key":3,"good":"**Count too low:** look for a missing schedule.","bad":"**Count too high:** look for two copies of one schedule.","note":"Illustrative figures."}
:::

The count found the gap months before an engineer would have. This is the shape of the query. Names vary by release:

```sql
SELECT asset_type, COUNT(*) AS dormant_tasks
FROM   tasks
WHERE  status = 'Dormant'
  AND  building_code = 'DEMO-B01'
GROUP BY asset_type
ORDER BY asset_type;
```

Keep the control total with the contract. Update it whenever assets are added or removed.

### Check Before You Issue

:::fig steps
{"title":"The Monthly Check, in This Order","alt":"Five steps every month. Count the work due by site and trade. Compare with last month and with the same month last year. Look for tasks on inactive assets, statutory assets with no schedule, and duplicates. Explain every difference in writing. Only then issue the work.","items":[["clipboard-list","Count by site and trade"],["git-compare","Compare: over 10% needs a reason"],["scan-search","Look for the usual suspects"],["pencil","Explain differences in writing"],["truck","Issue the work"]],"hot":3,"hotlabel":"Before you issue","cols":5}
:::

Compare with last month and with the same month last year. The usual suspects are tasks on inactive assets, statutory assets with no schedule, and duplicates.

:::case
{"title":"Sixty-Two Visits Nobody Needed","what":"A site normally has about 310 tasks a month. This month it had 372, which is 20% more.","why":"A bulk copy had cloned 62 emergency lighting tests.","fix":"The monthly count stopped the extra visits before anyone drove anywhere."}
:::

## Spread the Work Over the Year

Every maintenance year has a shape, and it is usually an accident. Schedules start when contracts start, and contracts cluster in January and April.

In this example, a team has 400 planned hours a month and plans to 95% of that: a ceiling of 380 hours. The year's work is 4,540 hours. It fits under the annual ceiling of 4,560 hours, but not month by month.

| Month | Before (h) | Change | After (h) |
|---|---|---|---|
| January | 690 | -310 | 380 |
| February | 310 | +70 | 380 |
| March | 300 | +80 | 380 |
| April | 520 | -140 | 380 |
| May to November, each month | 340 | +40 | 380 |
| December | 340 | +20 | 360 |
| **Year** | **4,540** | **0** | **4,540** |

January gives 70 hours to February, 80 to March and 20 to each month from May to December. April gives 20 hours to each month from May to November. December keeps 20 hours free. The plan uses 94.6% of capacity.

A level year also helps with cost. Specialist subcontractors staff for their busiest month, and price it into the quiet ones.

### Move Work Without Breaking a Window

- Change the start month or the last issued date on the schedule.
- Choose what moves by **building or route**, so an engineer visits each building once a month and not three times.
- Move non-statutory work first.
- Verify the result in the dormant layer, month by month, before the next issue run.

:::warn
**A statutory task moves only inside its legal window**, only before its next generation run, and with the change logged. Work already issued does not move when the schedule changes.
:::

### Correct the Estimates First

Every hour in the plan comes from an estimate on an instruction set. In the building above, 240 monthly light tests were estimated at 5 minutes each. The median of the completed jobs was 12 minutes.

:::fig bars
{"title":"Seven Minutes That Break the Plan","alt":"Bars in hours a year. The estimate error is 28 hours a year in one building. Across 40 buildings it is 1,120 hours. The plan has only 260 hours of room.","items":[["Error in one building",28,"28 h"],["Error in 40 buildings",1120,"1,120 h",true],["Room in the yearly plan",260,"260 h"]],"why":"7 minutes for each of 240 tests is 28 hours a year.","note":"Illustrative figures. Room is 4,800 hours of capacity less 4,540 planned.","bg":"purple"}
:::

Take the ten task types with the most planned hours. Compare each estimate with the median actual time from three months of completed jobs. Correct the set where they differ by more than about 20%, then run the load plan again.

## Find the Faulty Layer in Minutes

| Symptom | Likely layer | First check |
|---|---|---|
| Engineers follow an old procedure | Library | A local copy of the set? |
| Work for an asset that no longer exists | Schedules | Active schedule on an inactive asset? |
| Same asset visited twice in a month | Schedules | Two schedules for one asset and frequency? |
| Interval broken, every task “on time” | Schedules | Fixed dates on a maximum interval? |
| Month suddenly 20% heavier | Generated work | Bulk copy, or a change of start dates? |
| Dormant count differs from the control total | Schedules or generated work | Missing schedule, or tasks not rebuilt? |
| Report disagrees with the grid | Reporting | Suspended or dropped tasks counted the same way? |

Record the answer each month. Over a year, the pattern shows which layer needs its owner's attention.

## Build the Workbook

One spreadsheet with four tabs is enough.

| Tab | Columns |
|---|---|
| Control total | A building, B asset type, C quantity, D visits a year, E tasks a year `=C2*D2`, F horizon in years, G expected `=E2*F2`, H counted, I gap `=G2-H2`, J gap ÷ tasks a year |
| Monthly check | A site, B trade, C due now, D last month, E same month last year, F change `=(C2-D2)/D2`, G reason |
| Load plan | A month, B before, C moved out, D moved in, E after, F ceiling, G under ceiling `=E2<=F2` |
| Estimates | A set, B estimate, C median actual, D difference `=(C2-B2)/B2`, E corrected |

The last column of the control total points to the suspect. In the example, 48 ÷ 24 = 2: exactly two years of one quarterly schedule.

:::checklist
{"items":[["users","Name the three layer owners in writing"],["file-text","Keep one set for each asset type and frequency"],["book-open","Name the owner who reviews updates to the standard"],["calendar","Write every interval in one way"],["scale","Record fixed or shiftable for each regime"],["lock","Restrict statutory schedules and log each change"],["target","Match the dormant count with the control total"],["clipboard-check","Count, compare and explain before you issue"],["chart-column","Keep every month under the planning ceiling"]]}
:::

To see these ideas in one project, read the [university scenario](/insights-scenario-university-ppm-mri-evolution). If the asset counts are in doubt, start with [an asset register you can prove](/insights-mri-evolution-asset-register-you-can-prove).

## Sources

- [MRI Evolution, G-Cloud 15 service definition, January 2026](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/709203/231765895062207-service-definition-document-2026-01-27-1906.pdf)
- [MRI Software, MRI Evolution product page](https://mrisoftware.com/products/evolution)
- [MRI Software, software for service providers](https://www.mrisoftware.com/uk/facilities-management-software-for-service-providers/)
- [SFG20, What is SFG20](https://www.sfg20.co.uk/what-is-sfg20)
- [SFG20 home page, checked 22 December 2026](https://sfg20.co.uk/)
- [SFG20 and MRI Software](https://www.sfg20.co.uk/digital-partner/mri-software)
- [GOV.UK, Facilities Management Standard 002: Asset Data](https://www.gov.uk/government/publications/facilities-management-standards-for-govs-004-property/facilities-management-standard-002-asset-data)
- [UK Digital Marketplace, MRI Evolution (G-Cloud 15)](https://www.applytosupply.digitalmarketplace.service.gov.uk/g-cloud/services/231765895062207)
