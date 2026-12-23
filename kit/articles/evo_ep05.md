---
title: From Seven Spreadsheets to Planned Maintenance You Can Prove
lead: How many statutory checks are overdue this morning? One campus could not answer. This invented case follows its six-month move into MRI Evolution, and shows how to clean the register, choose dates that do not drift, level the workload and report figures a committee can trust.
theme: evolution
photo: factory
---
## Start With the Question Nobody Could Answer

A campus estate has 42 buildings on two sites: teaching blocks, laboratories, residences, a pool and two listed buildings. About two dozen engineers look after them. Specialists handle lifts, fire alarms, water hygiene and fume cupboards.

Planned preventive maintenance (PPM) lives in seven spreadsheets, one for each trade, and in paper logbooks in plant rooms. The brief is one regime that can be audited, within six months, and a monthly compliance pack that the committee trusts.

:::fig change
{"title":"What Six Months Must Change","alt":"Four changes: seven spreadsheets by trade become one register in MRI Evolution; paper logbooks become records with evidence; repeated and unclear frequencies become eight controlled values; an unknown number of overdue checks becomes a monthly compliance pack.","left":"Before","right":"After six months","rows":[["file-spreadsheet","Seven trade spreadsheets","database","One register"],["book-open","Paper logbooks","shield-check","Records with evidence"],["shuffle","23 ways to write a frequency","list-checks","Eight agreed values"],["message-circle-question-mark","Overdue checks unknown","chart-column","A monthly compliance pack"]]}
:::

**Draw the calendar first.** Laboratories and residences are busy in term, and some work can happen only when students are away. The team marks 52 weeks, with the vacations as the only access windows for residences and for stopping laboratory extraction.

**Plan your own training.** MRI's public service definition describes “train the trainer” as the default. Key staff become super users, and the customer trains the end users unless this is added through change control. Without a plan, the helpdesk spends Go-Live answering “how do I…?”.

## Count for One Week Before You Load Anything

:::fig bars
{"title":"What 6,800 Rows Were Hiding","alt":"Bar chart of findings in the profiling week. 1,050 rows listed equipment that another trade also listed. 610 rows pointed to the main plant room, although some buildings have nine plant rooms. 380 rows described a job without any equipment, such as clearing gutters.","items":[["Listed by more than one trade",1050,"1,050",true],["Only “main plant room”",610,"610"],["A job with no equipment",380,"380"]],"why":"Some buildings have nine plant rooms.","note":"Illustrative figures."}
:::

The worst finding was a colour. In two sheets, statutory work was marked **only by a red row**. An import reads values, not formatting. It would have lost the most important fact in the file without an error. A short script turned the colour into a column first:

```python
# Illustrative: adapt sheet, column and colour codes to your files
from openpyxl import load_workbook

wb = load_workbook("mech_ppm.xlsx")      # openpyxl keeps cell formatting
ws = wb.active
for row in ws.iter_rows(min_row=2):
    rgb = row[0].fill.fgColor.rgb       # e.g. 'FFFF0000' for red
    flag = "Y" if rgb in ("FFFF0000", "FFC00000") else "N"
    ws.cell(row=row[0].row, column=13, value=flag)   # new 'Statutory' column
wb.save("mech_ppm_flagged.xlsx")
```

:::warn
**Check how the colour was applied.** It may be a direct fill, a theme colour or conditional formatting. Conditional formatting is not stored in the cell's fill, so this script would miss it.
:::

Before anything moves, every column, abbreviation and colour needs a written meaning and an owner.

:::case
{"title":"The Inspections Nobody Listed","what":"The campus has 18 passenger lifts. Their 36 statutory examinations a year were in no sheet.","why":"The insurer's inspector did them, so no trade listed them. In Great Britain, LOLER 1998 (regulation 9) asks for a thorough examination at least every six months for equipment that lifts people, or at the times set in an examination scheme.","fix":"They became tasks delivered by the insurer, with the report as evidence. The same question found the missing pressure system examinations."}
:::

Ask every insurer, landlord and specialist which inspections they carry out for you.

## Explain Every Row You Remove

The register has four levels: site, building, floor and room. Building codes are neutral, because buildings are sometimes renamed. Rooms are loaded in order of need: plant rooms, laboratories, kitchens and residences, then the rest.

Two surveyors spent three weeks in every plant room, laboratory and riser, with tablets and printed barcode labels. The 610 “main plant rooms” became named and numbered rooms.

An item gets its own asset record if one of these is true:

- It has its own legal inspection.
- Somebody will want its breakdown history.
- Its replacement cost is above the agreed limit.

Everything else becomes one line for each room, with a quantity.

Duplicates are removed in two passes. A script finds strong matches: same building, type and serial number. A person reviews weak matches: same building and type, no serial number. In one plant room, three trades listed the same air handling unit. A fourth line described a unit removed two years earlier.

| Step | Rows | Total |
|---|---|---|
| Spreadsheet rows | 6,800 | 6,800 |
| Duplicates across trades | −1,050 | 5,750 |
| Jobs with no equipment, now location tasks | −380 | 5,370 |
| Assets that had gone | −120 | 5,250 |
| Assets found on the survey | +210 | 5,460 |
| Small items folded into grouped records | −510 | **4,950** |

Show all the steps. If you show only the first and last numbers, someone will ask where 1,850 rows went.

## Give Each Frequency One Meaning

| Found in the sheets | Agreed value |
|---|---|
| weekly, wkly, 1W | Weekly |
| monthly, mthly, 1M, every month | Monthly |
| quarterly, qtrly, 3M | Quarterly |
| 6M, half-yearly, **bi-annual (sheet A)** | Six-monthly |
| annual, yearly, 12M | Annual |
| 14M | Every 14 months |
| **bi-annual (sheet B)**, 2-yearly, 24M | Every 2 years |
| 5-yearly, 60M | Every 5 years |

:::warn
**“Bi-annual” had two meanings.** One trade meant twice a year, and another meant every two years. That is four times as many visits. Check each one with the trade that wrote it, and keep the translation table.
:::

## Stop Dates From Drifting Into the Wrong Season

A fume cupboard test is due on 10 March and done late, on 2 April. In this example, the longest interval allowed is 14 months, the general maximum for testing local exhaust ventilation in Great Britain (COSHH 2002, regulation 9). A **fixed** schedule counts from the due date. A **floating** one (Evolution calls it shiftable) counts from the day the work was done.

:::fig matrix
{"title":"One Late Test, Two Very Different Years","alt":"Comparison of two schedule settings after a test due on 10 March was done on 2 April. Fixed: the next test is due on 10 May next year, about 13 months after the late test, with about three weeks of slack. Floating: the next is due on 2 June next year, a full 14 months later, with no slack, in the exam period.","heads":["Next due","Interval","Slack"],"rows":[{"icon":"lock","label":"Fixed","color":"green","cells":["10 May","About 13 months","**About 3 weeks**"]},{"icon":"shuffle","label":"Floating","color":"red","cells":["2 June, exam period","14 months","**None**"]}],"note":"Teaching example: 14 months is the longest interval allowed."}
:::

With no slack, the first late day is a breach. A 14-month cycle also moves two months later every time, even when it is fixed. Sooner or later it falls in term, when the laboratories cannot stop. A fixed date at the maximum has one more risk: after an early test, the next date can fall beyond the maximum.

The campus's competent person chose a better design: a **fixed 12-month cycle in the Easter vacation**. A test one month late is still inside the maximum. Easter moves from year to year, so the coordinator checks the date against each year's calendar.

| Work | Choice here |
|---|---|
| Fume cupboards | Fixed, 12 months, Easter vacation |
| Local exhaust ventilation | Fixed, inside its maximum interval |
| Filters, belts and similar condition-based tasks | Floating |

Check whether your task library covers special laboratory equipment. Here it did not, so the competent persons wrote and signed those instructions themselves. The intervals here are examples: your written schemes, risk assessments and competent persons decide yours.

## Level the Quarter, Building by Building

The old sheets put 484 of the 1,560 quarterly jobs in the first week. That is 31% of the quarter. Over twelve start weeks, with week 13 free for catching up, the target is about 130 jobs a week.

:::fig bars
{"title":"The Busiest Week, Before and After","alt":"Bar chart of jobs per week in a quarter. Before, the busiest week had 484 jobs, 31 per cent of the quarter. After, the busiest week is the Easter vacation week with 187 jobs, 12 per cent. The other eleven weeks have 124 or 125 jobs each.","items":[["Before: first week",484,"484",true],["After: Easter week",187,"187"],["After: other weeks",125,"124 or 125"]],"why":"From 31% of the quarter to 12%. All 187 jobs in Easter week need students away.","note":"Illustrative figures. The quarter has 1,560 jobs."}
:::

The method has three steps:

1. Place the jobs that fit only one week, and staff that week separately.
2. Sort the other buildings by number of jobs, largest first.
3. Put each whole building into the week with the lowest total, so engineers do not return three times.

```text
weeks = [0] * 12
for job in pinned_jobs:             # e.g. residences and labs: vacation week only
    weeks[job.week - 1] += 1        # weeks count from 1, the list from 0
for b in sorted(movable_buildings, key=lambda b: b.jobs, reverse=True):
    w = weeks.index(min(weeks))     # lightest week so far
    weeks[w] += b.jobs              # whole building, one week
```

In residences and laboratories, 187 jobs can be done only when students are away. They fill the Easter week, which is already above the target of 130. The script adds no other work to it, and the team brings in extra subcontractors. The other 1,373 jobs spread over eleven weeks, at 124 or 125 each. Because buildings stay whole, expect your own weeks to be a little less even.

The same method as a short script:

```python
# Illustrative: jobs per building for one quarter; fixed weeks are pre-loaded first
jobs = {"TEACH-04": 96, "SPORT-01": 88, "LIB-01": 57}      # ... every building, movable jobs only
weeks = [0] * 12
weeks[1] += 187         # residence and lab jobs fixed to the Easter week (here week 2)
plan = {}
for building, n in sorted(jobs.items(), key=lambda kv: -kv[1]):
    w = min(range(12), key=lambda i: weeks[i])
    weeks[w] += n
    plan[building] = w + 1                                   # start week 1-12
print(plan, weeks)
```

Check the result against the calendar before you load it. Vacations, exams and shutdowns come before arithmetic.

Statutory schedules are then locked. Only the PPM coordinator can open them, and each change records who, when and why. Every quarter, the coordinator reviews the plan as buildings open, close or change use.

## Pilot Until Every Difference Has a Reason

Six buildings ran for one month. Each week, the team compared the tasks from Evolution with the tasks the old sheets would have asked for: **300 against 296**.

| Reason | Tasks | Which side was wrong |
|---|---|---|
| Fume cupboards found on the survey | +8 | Old sheets |
| Water hygiene outlets with no schedule yet | −6 | New regime, corrected |
| One pool item split into three on purpose | +2 | Neither, agreed change |
| **Total** | **+4** | |

The numbers do not have to match. They have to be explained. The pilot also found 14 schedules on assets that no longer exist, and emergency lighting tests on the same day in every building. All were corrected before Go-Live.

:::fig steps
{"title":"From Pilot to 42 Buildings","alt":"Five steps: pilot six buildings for one month; explain every difference; train six super users, who train supervisors, who train engineers on their own phones in the week before; go live in three waves of twelve buildings in the summer vacation; reconcile the first run of each wave.","items":[["flag","Pilot six buildings, one month"],["scale","Explain every difference"],["graduation-cap","Train the week before each wave"],["rocket","Three waves of twelve buildings"],["scan-search","Reconcile each first run"]],"hot":1,"hotlabel":"before Go-Live","cols":5}
:::

Six super users trained the supervisors, and the supervisors trained their engineers on the phones they would use. Helpdesk questions fell from wave to wave. MRI's service definition describes a delivery method in sprints, the “4D Framework”, where parts usually go live at the end of a sprint. Waves fit it well.

## Report the Repairs, Not Only the Checks

In month three, the pack showed 96% of statutory tasks done on time. A committee member asked how many faults those checks had found. Nobody knew.

:::case
{"title":"The Month the Number Lied","what":"Thirty-one emergency lights had failed their test. Two months later, they were still not repaired.","why":"The pack counted inspections and said nothing about the repairs that followed.","fix":"Each repair is now raised from the inspection task, so the link stays. The pack shows repairs open for more than 30 days next to on-time compliance. This is a report limit, not a repair time: a competent person decides how urgent each fault is."}
:::

:::fig quad
{"title":"The Pack in Month Six","alt":"Four figures from the compliance pack in month six. Statutory tasks due: 640. Done on time: 608, which is 95.0 per cent. Overdue at month end: 22, made of 14 from this month and 8 still open from earlier months. Repairs open for more than 30 days: 3.","items":[["clipboard-list","640 due","Statutory tasks this month","blue"],["circle-check","608 on time","95.0% of the tasks due","green"],["hourglass","22 overdue","14 from this month, 8 from earlier","coral"],["wrench","3 open repairs","Open for more than 30 days","yellow"]],"note":"Illustrative figures."}
:::

Of the 640 tasks, 32 were not done on time: 18 were finished late and 14 are still open. Write the 8 older items in words on the slide. Otherwise, someone will read 22 as this month's misses.

The pack is a Power BI report on a read-only feed, with one written definition for each measure. Supervisors use Evolution's own dashboards every day. Both must show the same number.

:::checklist
{"title":"Before you call it done","items":[["calendar","Calendar mapped, training planned"],["eye","Every column, abbreviation and colour has a meaning"],["file-spreadsheet","Every step from rows to assets explained"],["search","Insurer and landlord inspections listed"],["shield-check","Intervals confirmed by competent persons"],["lock","Statutory schedules locked, reviewed each quarter"],["scale","Pilot and waves reconciled"],["wrench","Repairs linked to inspections and reported"]]}
:::

Keep five tables in one workbook: the row-by-row bridge, the frequency translation, the hidden meanings, the pilot comparison and the outside inspections. A final cell such as `=IF(C7=4950,"balanced","check")`, with your own total, warns you if the bridge does not add up.

Read next: [planned maintenance in MRI Evolution](/insights-mri-evolution-ppm), [PPM schedules](/insights-mri-evolution-ppm-schedules) and [an asset register you can prove](/insights-mri-evolution-asset-register-you-can-prove). All names and figures in this case are invented.

## Sources

- [MRI Evolution G-Cloud 15 service definition (January 2026)](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/709203/231765895062207-service-definition-document-2026-01-27-1906.pdf)
- [GOV.UK, Facilities Management Standard 002: Asset Data](https://www.gov.uk/government/publications/facilities-management-standards-for-govs-004-property/facilities-management-standard-002-asset-data)
- [SFG20, What is SFG20](https://www.sfg20.co.uk/what-is-sfg20)
- [LOLER 1998, regulation 9](https://www.legislation.gov.uk/uksi/1998/2307/regulation/9)
- [COSHH 2002, regulation 9](https://www.legislation.gov.uk/uksi/2002/2677/regulation/9)
- [openpyxl documentation, styles and fills](https://openpyxl.readthedocs.io/en/stable/styles.html)
