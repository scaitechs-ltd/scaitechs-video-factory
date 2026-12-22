# Case Study: A University Moves Its Planned Maintenance Into MRI Evolution

*By Flavio Negri, SCAITECHS LTD*

A fume cupboard test is due on 10 March and done late, on 2 April. With one scheduling setting, next year's test is due on 10 May, with a month of slack. With the other, it is due on 2 June: no slack at all, and in the middle of the exam period when the lab cannot be shut down. Nothing in the task record looks wrong either way.

This case study follows DEMO University, an invented estate, from seven trade spreadsheets to a monthly compliance pack its governing committee trusts, over six months in MRI Evolution. Every name and number is synthetic; the method is the one we would use on a real estate. The mechanics behind it (task library, schedules, generated work, fixed versus shiftable dates, control totals) are covered in the companion guide on planned maintenance; this article is about the project.

## 1. The estate and the brief

| | DEMO University |
|---|---|
| Buildings | 42 on two campuses: teaching blocks, laboratories, residences, a pool, two listed buildings |
| Workforce | About two dozen in-house engineers; specialists for lifts, fire alarms, water hygiene and fume cupboards |
| Starting point | Seven spreadsheets (one per trade); paper logbooks in plant rooms |
| The question nobody could answer | "How many statutory checks are overdue this morning?" |
| Brief | One auditable regime within six months; a monthly compliance pack the committee trusts |

### The calendar comes first

A campus adds a constraint most estates do not have. Laboratories are busy in term; residences are full in term; some work can happen only when students are away. The academic calendar was therefore drawn as a 52-week heatmap before any schedule was designed, with vacation weeks marked as the only access windows for residences and for shutting down lab extraction.

### Training: plan your own cascade

MRI's public service definition (G-Cloud 15) describes train-the-trainer as the default: key staff become super users, administrators are trained where appropriate, and end-user training is delivered by the customer unless added through change control. DEMO University planned its own cascade from the start (section 6). Without it, the helpdesk spends Go-Live answering "how do I…".

## 2. Profile before you plan

The temptation is to import on day one. For one week, nobody loaded anything; the team counted.

| Finding | Count | Why it matters |
|---|---|---|
| Rows across seven sheets | 6,800 | The starting control total |
| Same kit listed by more than one trade | ~1,050 | Would have created duplicate assets and duplicate PPM |
| Rows pointing at "main plant room" | 610 | Some buildings have nine plant rooms |
| Ways of writing a frequency | 23 | Unmappable without a translation table |
| Rows describing a job with no equipment (e.g. clearing gutters) | 380 | Location tasks, not assets |
| Statutory work marked **only by red row fill** | 2 sheets | An import reads values, not formatting |

The last finding justified the whole week. A normal import would have dropped the most important attribute in the file without raising a single error. A few lines of script turned the colour into a real column before anything moved:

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

Check how fills were applied (direct fill, theme colours or conditional formatting) before trusting the result; conditional formatting is not stored in the cell's fill.

**Rule:** before anything moves, every column, abbreviation and colour gets a written meaning and an owner.

### The inspections nobody listed

The profiling week also found a gap that was in no sheet at all. DEMO University has 18 passenger lifts. Under the Lifting Operations and Lifting Equipment Regulations 1998, lifting equipment for lifting people needs a thorough examination at least every six months, and here the insurer's engineering inspector carried them out. Because the insurer did them, no trade listed them: 36 statutory examinations a year, invisible to every compliance figure. They were added as tasks delivered by the insurer, with the report attached as evidence. The same question found the pressure systems examinations under the written scheme, also done by the insurer and also missing. Ask every insurer, landlord and specialist which inspections they carry out on your behalf.

## 3. From 6,800 rows to 4,950 assets

### Foundations

The hierarchy has four levels (site, building, floor, room) with neutral building codes, because universities rename buildings after donors. Rooms were loaded in priority order: plant rooms, laboratories, kitchens and residences, then the rest.

A three-week survey settled what the sheets could not. Two surveyors with tablets and pre-printed barcode labels walked every plant room, lab and riser; the 610 "main plant rooms" became named, numbered rooms.

### The registration rule

Three triggers earn an item its own asset record:

1. its own legal inspection;
2. a breakdown history someone will want;
3. a replacement cost above the agreed threshold.

Anything without a trigger becomes one line per room with a quantity.

### Two-pass de-duplication

1. **Strong match (scripted):** same building, equipment type and serial number.
2. **Weak match (reviewed by a person):** same building and type, no serial.

In one plant room, the same air handling unit appeared in three trades' sheets, and a fourth line described a unit removed two years earlier. Without the survey, that fourth line would have generated maintenance on fresh air.

### The register bridge

Every row ends somewhere, with a reason:

| Step | Rows | Running total |
|---|---|---|
| Spreadsheet rows | 6,800 | 6,800 |
| Duplicates across trades removed | −1,050 | 5,750 |
| Task-only rows moved to location tasks | −380 | 5,370 |
| Assets the survey proved had gone | −120 | 5,250 |
| Assets found on survey, listed nowhere | +210 | 5,460 |
| Net rows removed by folding small items into grouped records (registration rule) | −510 | **4,950** |

Check: 6,800 − 1,050 − 380 − 120 + 210 − 510 = 4,950. Present this as a waterfall chart; a table that shows only the first and last numbers invites the question "where did 1,850 rows go?".

## 4. Frequencies, and the fume cupboard

### 23 spellings, 8 values

| Found in the sheets | Controlled value |
|---|---|
| weekly, wkly, 1W | Weekly |
| monthly, mthly, 1M, every month | Monthly |
| quarterly, qtrly, 3M | Quarterly |
| 6M, half-yearly, **bi-annual (sheet A)** | Six-monthly |
| annual, yearly, 12M | Annual |
| **bi-annual (sheet B)**, 2-yearly, 24M | Every 2 years |
| 14M | Every 14 months |
| 5-yearly, 60M | Every 5 years |

The translation table stays on file so any row can be traced to what the sheet actually said. "Bi-annual" meant twice a year in one trade's sheet and every two years in another: a four-fold difference in visits. Every "bi-annual" was checked with the trade that wrote it.

### The fume cupboard

In this example the maximum allowed between thorough examinations is 14 months. The test was due on 10 March and done on 2 April.

| Setting | Next due | Interval after the late test | Slack |
|---|---|---|---|
| Fixed, 14 months from the due date | 10 May next year | ~13 months | ~1 month |
| Floating, 14 months from the test | 2 June next year | 14 months | **None** |

Under floating dates, three late tests in a row push the anniversary from March to June to the autumn, out of the vacation and into term, when the labs cannot be shut down. With zero slack, the first day late is a breach.

The university's competent person therefore chose a different design: **fume cupboards on a fixed 12-month cycle, planned into the Easter vacation, inside the 14-month maximum.** Even a test a month late stays within the maximum, and the date never leaves the vacation.

| Regime | Choice in this case |
|---|---|
| Fume cupboards | Fixed, 12 months, Easter vacation |
| Local exhaust ventilation | Fixed, inside its maximum interval |
| Filters, belts and other condition-based tasks | Floating (Evolution: shiftable) |

Specialist lab kit such as fume cupboards and local exhaust ventilation is often missing from generic task libraries, so the university's competent persons wrote and signed those instruction sets themselves. Statutory intervals in this case are examples for teaching; your written schemes, risk assessments and competent persons decide.

## 5. Staggering a quarter

The spreadsheets piled far too many of the 1,560 quarterly jobs into the first week of the quarter: 484 jobs, **31%** of the quarter, in one week.

Spread over twelve start weeks (week 13 left for catch-up), the target is 1,560 ÷ 12 = **130 jobs a week**. The method:

1. Place jobs with access constraints in their only possible week first, and staff that week separately.
2. Sort the remaining buildings by quarterly job count, largest first.
3. Place each building, with all its jobs, into the week with the lowest running total (keeping a building together means engineers are not sent back three times).

```text
weeks = [0] * 12
for job in pinned_jobs:             # e.g. residences and labs: vacation week only
    weeks[job.week] += 1
for b in sorted(movable_buildings, key=lambda b: b.jobs, reverse=True):
    w = weeks.index(min(weeks))     # lightest week so far
    weeks[w] += b.jobs              # whole building, one week
```

In this example the balanced weeks land at 124 or 125 jobs. Because buildings stay whole, expect your own weeks to be a little less even.

### Why the peak is still 12%

In residences and laboratories, 187 jobs can only be done when students are away, so they are pinned to the Easter vacation week: **187 jobs, 12%** of the quarter (187 ÷ 1,560), already above the 130 target. No movable work is added to it. The remaining 1,373 jobs spread over the other eleven weeks at 124 or 125 each.

| Weeks | Jobs per week | Total |
|---|---|---|
| Easter vacation week | 187 | 187 |
| 9 weeks | 125 | 1,125 |
| 2 weeks | 124 | 248 |
| **Quarter** | | **1,560** |

The remaining peak is not a planning failure; it is the calendar made visible. The team staffs that one week with extra subcontract cover.

### Lock, then review

Statutory schedules were then locked; only the PPM coordinator can unlock them, and every unlock records who, when and why. Locked does not mean frozen: the coordinator reviews the stagger every quarter as buildings open, close and change use.

## 6. Pilot, then three waves

### Pilot: six buildings, one month

Every week, Evolution generated the coming period's tasks and the team compared them with what the old sheets would have asked for.

| | Tasks |
|---|---|
| Expected from the spreadsheets | 296 |
| Generated by Evolution | 300 |
| Difference | +4 |

| Reason | Count | Who was wrong |
|---|---|---|
| Fume cupboards found on survey, never listed | +8 | Old regime |
| Water hygiene sentinel outlets without a schedule yet | −6 | New regime (corrected) |
| One pool plant item deliberately split into three | +2 | Agreed change |
| **Total** | **+4** | |

The numbers did not need to match; they needed to be explained. The pilot also found fourteen schedules on removed assets and monthly emergency lighting tests falling on the same day in every building. All were fixed before Go-Live.

### Three waves in the summer vacation

The remaining 36 buildings went live in three waves of twelve, timed into the summer vacation, each with its own first-run reconciliation. MRI's G-Cloud 15 service definition describes its delivery method (the "4D Framework") as sprint-based, with components typically going live at sprint ends, which suits waves well.

Each wave started with the training cascade: six super users trained supervisors, and supervisors trained their engineers on the phones they would use, in the week before their buildings went live. First-week helpdesk questions fell from wave one to wave three as the super users improved.

## 7. The month the number lied

In month three the pack showed **96%** of statutory tasks done on time. A committee member asked how many faults those inspections had found. Nobody knew. Once someone dug it out: **31 failed emergency lights**, still not repaired after two months.

The fix was a process, not a report:

- remedials are raised **from the inspection task**, so the link is kept;
- the pack reports **remedials open more than 30 days** next to on-time compliance.

Finding a fault is not the same as fixing it.

### Month six

| Measure | Value |
|---|---|
| Statutory tasks due | 640 |
| Done on time | 608 (**95.0%**) |
| Not done on time | 32 (18 finished late, 14 still open) |
| Overdue at month end | **22** (14 from this month + 8 still open from earlier months) |
| Remedials open more than 30 days | 3 |

Put the carry-over on the slide in words, or someone will read 22 as this month's misses and draw the wrong conclusion. The pack was built in Microsoft Power BI on a read-only data feed with one written definition per measure; supervisors use Evolution's own dashboards day to day. The rule for both: the slide and the grid must return the same number.

## Set-up checklist

- [ ] Academic (or business) calendar mapped before schedules are designed
- [ ] Training cascade planned; MRI scope for end-user training confirmed
- [ ] One week of profiling: every column, abbreviation and colour given a meaning
- [ ] Hierarchy loaded where maintenance happens; neutral building codes
- [ ] Registration rule written; two-pass de-duplication; survey complete
- [ ] Register bridge from source rows to assets, every step explained
- [ ] Frequencies mapped to controlled values; every "bi-annual" checked
- [ ] Statutory intervals confirmed with competent persons; fixed/floating chosen per regime
- [ ] Quarter staggered with pinned access-window jobs; honest peak staffed
- [ ] Statutory schedules locked; quarterly stagger review
- [ ] Pilot runs reconciled, every difference explained; waves reconciled
- [ ] Remedials linked to inspections and reported beside compliance
- [ ] Measures defined before they are reported; carry-over shown

## Copy-ready: the stagger, in a few lines

The stagger rule from section 5 (largest buildings first, each into the week with the lowest running total, a building's jobs kept together) fits in a short script:

```python
# Illustrative: jobs per building for one quarter; fixed weeks are pre-loaded first
jobs = {"TEACH-04": 96, "SPORT-01": 88, "LIB-01": 57}      # ... every building, movable jobs only
weeks = [0] * 12
weeks[5] += 187         # residence and lab jobs fixed to the Easter vacation week (week 6)
plan = {}
for building, n in sorted(jobs.items(), key=lambda kv: -kv[1]):
    w = min(range(12), key=lambda i: weeks[i])
    weeks[w] += n
    plan[building] = w + 1                                   # start week 1-12
print(plan, weeks)
```

Check the result against the calendar before you load it: vacations, exams and shutdowns override the arithmetic.

## Template you can build in ten minutes: the register bridge and frequency table

| Tab | Columns |
|---|---|
| Bridge | Step (start, duplicates, task-only rows, removed, found by survey, folded), rows, running total (`=B2` in the first row, then `=C2+B3` and down), evidence file |
| Frequency translation | Value as written, trade, meaning confirmed with (name), allowed value, period, frequency |
| Hidden meaning | Sheet, column or colour, meaning, owner, converted to column (Y/N) |
| Pilot reconciliation | Building, old-sheet count, Evolution count, difference, explanation, which regime was wrong |
| Insurer and landlord inspections | Asset type, inspector, interval, evidence held by, task created (Y/N) |

The bridge must end on the register count. A last cell `=IF(C7=4950,"balanced","check")` (with your own total) stops a bridge being presented that does not add up.

## Related guides in this series

- Before this: *Planned Maintenance in MRI Evolution: Three Layers, One Control Total*
- Next: *Helpdesk, Reactive Jobs and SLAs in MRI Evolution: Define the Clock*
- See also: *A Power BI Technician Dashboard for MRI Evolution*

## Diagrams for the illustrator

1. **Fume cupboard timeline.** Due 10 March, tested 2 April; two branches to 10 May (1 month slack, green) and 2 June (no slack, red, "exams").
2. **Register waterfall.** Six steps from 6,800 to 4,950 with reason labels.
3. **Academic heatmap.** 52 weeks; term weeks amber for labs and residences; vacations green.
4. **Stagger before/after.** Twelve weekly bars: before, one tower at 484 (31%); after, eleven bars at 124–125 and one fully hatched at 187, "residences and labs: vacation only".
5. **Pilot reconciliation.** Two counters, 296 and 300, with three reason tags summing to +4.
6. **Month-three twist.** A 96% gauge beside a red counter "31 failed lights open > 2 months", equal size.

## Sources

- MRI Evolution G-Cloud 15 service definition (January 2026): training approach, 4D Framework, reporting: https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/709203/231765895062207-service-definition-document-2026-01-27-1906.pdf
- GOV.UK, Facilities Management Standard 002: Asset Data (GovS 004): https://www.gov.uk/government/publications/facilities-management-standards-for-govs-004-property/facilities-management-standard-002-asset-data
- SFG20, "What is SFG20": https://www.sfg20.co.uk/what-is-sfg20
- openpyxl documentation, styles and fills: https://openpyxl.readthedocs.io/en/stable/styles.html

## Disclaimer

This article is general information, not professional or legal advice. DEMO University and all figures are synthetic. Statutory intervals are teaching examples; confirm requirements with competent persons, your written schemes and the relevant standards. Product behaviour varies by release; validate with MRI Software's documentation and your own testing. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice, or for decisions based on this content. MRI Evolution is a product of MRI Software; SCAITECHS LTD is independent and not affiliated with MRI Software.
