# The Mobilisation Toolkit: One Asset's Journey Through Eleven Excel and Word Templates

*By Flavio Negri, Director and Chief Architect, SCAITECHS LTD*

A chiller sits on a plant room wall. On day one of a new maintenance contract it's a line in someone else's spreadsheet. By Go-Live it needs a location, a classification, a planned maintenance schedule, a statutory check, a supplier, a responsible trade and a service level. That's seven templates before it is anything more than a name.

This guide sets out a mobilisation toolkit of Excel and Word templates for facilities and maintenance contracts: six design rules, the data templates, the control templates, the documents, how they connect through one asset key, the Excel mechanics that make them reliable, early validation, rehearsal loads and a worked example. The examples assume a CAFM or EAM system such as Maximo or MRI Evolution; the toolkit is system-neutral. The 90-day mobilisation process and its gates are covered in a separate guide.

*SCAITECHS LTD is independent and not affiliated with IBM or MRI Software. Product names belong to their owners.*

## 1. Why templates decide register quality

SFG20's *State of Facilities Management 2026* survey (nearly 200 respondents, reported in April 2026) found that registers held in dedicated software averaged about 70% accuracy, against about 60% for spreadsheets and paper, and that 50% of respondents kept at least part of their register in spreadsheets. A mobilisation is the one moment when a whole register is examined asset by asset. Good templates are how that moment closes the ten-point gap instead of copying the problems.

## 2. Six design rules

| # | Rule | Why |
|---|---|---|
| 1 | One version, one owner, one place | Three versions in three inboxes is the commonest failure |
| 2 | A cover tab that explains itself | Purpose, who fills it in, what "done" means, version |
| 3 | Codes from validated lists, never typed | Free text can't be loaded or reported |
| 4 | Capture separate from load | People record what they know; a transformation produces what the system needs |
| 5 | Every row traceable | Source and change recorded per row |
| 6 | Colour with one meaning everywhere | Amber = needs checking; red = blocks the load; nothing else |

### Rule 4 in practice

| Capture (people write) | Load (system needs) |
|---|---|
| "Plant room 2, roof" | LOC-B1-RF-PR02 |
| "Chiller, big" | Classification HVAC-CHL |
| "Yearly, plus gas check" | Two PM lines: annual service; refrigerant leak check |

Keep the engineer's words in the capture sheet, the code in the load sheet, and an owned lookup between them. If the target system changes, only the load sheet changes.

Every data template uses the same four tabs, in the same order: **Cover → Capture → Load → Checks.**

## 3. The data templates (Excel)

There are six data templates. The class attribute tabs are part of the asset capture workbook, not a seventh template.

| Template | Core content | Common trap |
|---|---|---|
| Sites and locations | Hierarchy: site, building, floor, room; codes and descriptions | Rooms recorded only in asset notes |
| Asset capture | Asset key, description, classification, location, condition, criticality, make, model, serial, install date, photo reference | One 90-column sheet for every asset type |
| Asset capture: class attribute tabs | One tab per classification (for example chiller: refrigerant type and charge, capacity) | Class data typed into free text |
| PPM schedule | Asset or location, task, frequency, trade, estimated hours, start date | Frequencies in words ("yearly-ish") |
| Statutory compliance register | Requirement, asset, last inspection, certificate reference, next due | No evidence reference |
| Suppliers and subcontractors | Company, trades, insurance and accreditation expiry, contact role | Expired accreditations discovered after Go-Live |
| People and resources | Role, trade, skills, certificates, rates | Collecting more personal data than needed |

Keep core fields for every asset on one sheet and class-specific attributes on their own tabs.

### Minimum columns for the asset capture sheet

| Column | Rule | Why |
|---|---|---|
| Asset key | Unique per site; text format | Joins every template |
| Source reference | Outgoing provider's ID, survey sheet or document | Traceability |
| Description | Noun first ("Chiller, air-cooled, 400 kW") | Searchable, consistent |
| Classification | From the reference list | Drives attributes, PPM and statutory rules |
| Location code | From the location register | Hierarchy and reporting |
| Make, model, serial | As on the nameplate | Warranty, parts, recalls |
| Install date | Year-month-day; "unknown" allowed with a flag | Lifecycle planning |
| Condition | From a 1–5 scale with definitions | Capital planning |
| Criticality | From the agreed scale | PPM priority and response times |
| Statutory flag | Yes/no from the classification rule | Feeds the statutory register |
| Photo reference | File name per naming rule | Evidence |
| Status | Capture status: received, surveyed, verified, ready to load | Progress tracking |

Everything else belongs on the class-attribute tabs.

## 4. The control templates (Excel)

| Template | Purpose |
|---|---|
| Mobilisation tracker | Every activity with owner, due date, status, dependency |
| RAID log | Risks, assumptions, issues, dependencies, each with owner and date |
| Service level and priority matrix | Priority definitions, attend and fix times, hours of cover |
| Reference data workbook | Every code list the other templates use: classes, location types, trades, priorities, statuses |
| Data quality dashboard | Reads all data templates; three counts per template, every week |

### The dashboard in three formulas per template

```
Blank required field:   =COUNTIFS(Assets[Location],"")
Code not in reference:  =SUMPRODUCT((Assets[Class]<>"")*ISNA(MATCH(Assets[Class],Ref[ClassCode],0)))
Orphan location:        =SUMPRODUCT((Assets[Location]<>"")*ISNA(MATCH(Assets[Location],Locations[Code],0)))
```

The `<>""` test keeps blank cells out of the second and third counts, so a blank location is counted once, as a blank, and not again as an orphan.

Put the dashboard on screen at the start of every mobilisation meeting. Public numbers tend to improve before the next meeting without chasing.

**Why not load first and fix in the system?** Because a live system turns bad data into work: a chiller in the wrong location with an active schedule generates work orders for the wrong building. Fix it in the template, where a mistake costs a keystroke.

## 5. The documents (Word)

| Document | Content | Tip |
|---|---|---|
| Mobilisation strategy | Scope, approach, governance, roles, communication | A dozen pages, not fifty |
| Site survey and handover pack | Pre-filled register extract per building, survey rules, photo naming | Surveyors verify; they don't start from blank |
| Data request letter and information schedule | Exact fields, formats, reply date, secure transfer route | Attach the templates |
| Meeting minutes and actions | Numbered actions with owners and dates | Actions feed the tracker |
| Go-Live readiness checklist and sign-off | Blocking items and signatures | Blocking items, not tasks |
| Lessons learned and handover to operations | What worked, what to change, open risks by name | Written for the next team |

### The data request letter

Send it with the templates attached so the current data holder knows which fields, which format and which date. State the reply date and the secure route. Ask that missing fields be left blank, never deleted, so every sheet keeps its shape. Accept whatever format arrives, and transform it yourself.

### Go-Live readiness: blocking items

- [ ] Zero red flags on any load sheet
- [ ] Statutory register complete for every in-scope asset
- [ ] PPM schedule reviewed and signed by each trade lead
- [ ] Service levels configured and tested
- [ ] Users trained; accounts live

## 6. How the templates connect: one asset's journey

**Diagram for the illustrator (hero):** a board-game layout of eleven squares (data, control and document templates). A glowing token "CH-02" moves square by square; each square lights as it lands.

| Step | Template | What happens to CH-02 |
|---|---|---|
| 1 | Data request letter | Arrives as a row in the outgoing provider's export |
| 2 | Survey pack | Engineer finds it in plant room 2, not plant room 1 |
| 3 | Location register | Location corrected; source "survey" recorded |
| 4 | Asset capture | Nameplate data and photo reference added |
| 5 | Reference workbook | Classification HVAC-CHL selected from the list; refrigerant type and charge then go on its class tab in the asset workbook |
| 6 | PPM schedule | Quarterly and annual service lines |
| 7 | Statutory register | Refrigerant leak checks with certificate reference |
| 8 | Supplier register | Specialist contractor linked; accreditation expiry checked |
| 9 | People and resources | Technician with the right trade and certificate assigned |
| 10 | Service level matrix | Priority 2 on failure |
| 11 | Dashboard → load sheet | Row turns green; appears in the load sheet |

Every template carries the same asset key, and every row records its source. When an auditor asks why the location changed, the answer is a dated survey sheet.

## 7. Excel mechanics that make it reliable

1. **Tables, not ranges**, so formulas and lists grow with the data.
2. **Drop-down lists** (data validation) fed from the reference workbook for every coded column.
3. **A lookup flag** next to each code showing clearly when the code doesn't exist.
4. **Power Query** to transform capture into load: recorded, repeatable, refreshable, instead of copy-paste at midnight.
5. **Protected structure, open inputs:** lock headers and formulas, leave input cells editable.

### Two traps in every mobilisation

- **Leading zeros:** Excel turns asset 00412 into 412. Format code columns as text before any paste.
- **Dates:** typed dates can be read in another regional format. Use year-month-day, and let the rehearsal load prove it.

### Capture to load in seven Power Query steps

The transformation is the heart of rule 4, so record it rather than doing it by hand. A typical query for the asset load sheet:

| Step | Power Query action | Why |
|---|---|---|
| 1 | Source: the Capture table of the asset template | Always reads the latest captured rows |
| 2 | Trim and Clean every text column | Removes invisible spaces and line breaks that fail loads |
| 3 | Change type: codes to Text, dates to Date | Protects leading zeros; rejects impossible dates |
| 4 | Merge with the reference workbook's class list (left outer join) | Brings in the target classification code |
| 5 | Merge with the location register | Brings in the target location code |
| 6 | Add a column "Load ready" = both merges matched and required fields present | One flag the dashboard can count |
| 7 | Keep only "Load ready" rows; rename columns to the target system's field names | The Load tab is produced, never typed |

Rows that fail step 6 go to an exceptions query that feeds the Checks tab, with the reason. Refresh the queries after every survey batch: the load sheet is always one click from current, and the rehearsal uses exactly the logic that production will.

### Naming and change control

| Item | Convention | Example |
|---|---|---|
| Template file | Contract code, template, version | `MOB-Assets-v1.2.xlsx` |
| Survey batch | Site, building, date, surveyor initials | `S01-B2-2027-03-04-JB.xlsx` |
| Photo | Asset key, view, sequence | `CH-02_nameplate_01.jpg` |
| Change log (Cover tab) | Version, date, change, reason, approved by | 1.2, 04 Mar, added refrigerant charge column, F-gas rule, template owner |

Names like these let anyone find the evidence behind a row without asking the person who created it, which matters most after that person has moved to the next contract.

## 8. Validate early, survey to verify

Run the dashboard from week one. Synthetic progress over eight weeks:

| Week | Location completeness | Classification | Statutory evidence (in scope) |
|---|---|---|---|
| 1 | 62% | 55% | 71% |
| 4 | 85% | 80% | 88% |
| 8 | 98% | 96% | 100% |

Send surveyors out with the register you already have, pre-filled per building, so their job is to confirm, correct or add, room by room. Starting from blank sheets takes much longer and still misses things.

### Complete is not evidenced

A statutory row can look finished and still fail an audit. Track evidence as its own state, and let the dashboard count each state separately:

| Evidence state | Meaning | Dashboard colour |
|---|---|---|
| None | No inspection date, no certificate | Red: blocks the load for in-scope assets |
| Date only | Last inspection date typed, no reference | Amber |
| Reference only | Certificate number recorded, document not seen | Amber |
| Evidenced | Certificate filed under the asset key, reference and dates checked against it | Green |

A simple formula counts the amber rows, for example `=COUNTIFS(Statutory[InScope],"Yes",Statutory[EvidenceState],"Date only")+COUNTIFS(Statutory[InScope],"Yes",Statutory[EvidenceState],"Reference only")`. When the first audit after Go-Live asks for the inspection record of one named asset, the answer should take one search, not one week.

**Personal data:** the people and resource register holds names, contacts and certificates. Collect only what the system needs, restrict access, and delete working copies after the load.

## 9. Load in rehearsal

Load order: reference data → sites and locations → suppliers and people → assets (with class attributes) → statutory register → PPM schedule → service levels.

Run at least two rehearsals into a test system: the first finds rejections, the second proves the fixes, with the same people and order as the real load. Compare loaded counts with the dashboard. A rehearsal finds what formulas can't: a code that's in your list but not in the system, a date read the wrong way, a class attribute the system expects but your tab lacks.

For Maximo, a spreadsheet loader such as MxLoader, the free tool by Bruno Portaluri, can load the load sheets directly; see the companion guide.

## 9A. Tailor at the start, not during

Every contract is different, but tailoring during a mobilisation breaks the toolkit: half the sheets end up on one version and half on another. Tailor once, in the first week:

1. **Scope:** which sites, which asset groups, which services are in the contract. Remove templates the contract doesn't need rather than leaving them half-used.
2. **Reference lists:** load the client's classification, priority and location standards into the reference workbook before any template is sent out.
3. **Statutory rules:** agree which classifications carry statutory requirements and at what frequency, with the compliance lead, and record the source of each rule.
4. **Target system:** set the load tabs to the target system's field names and formats. The capture tabs stay the same whatever the system.
5. **Freeze:** issue version 1.0 of every template on the same day, with a change log. Later changes go through the template owner and get a new version number.

The toolkit then improves between mobilisations, not during them: the lessons-learned document lists what to change for next time, and the template owner makes those changes once, for everyone.

## 10. Worked example (synthetic)

A three-site mobilisation:

| Measure | Value |
|---|---|
| Assets in the outgoing spreadsheet | 4,800 |
| Found on survey | 4,410 |
| Not found (removed after checks) | 390 |
| Added on survey (never listed) | 390 |
| Locations corrected | 612 |
| PPM lines produced | 9,300 |
| Statutory items | 1,140 |
| Rejections in rehearsal 1 / rehearsal 2 / Go-Live | 37 / 0 / 0 |

The final total equals the starting total, 4,800, and that's the trap: comparing totals alone would say the register was right. 780 assets changed underneath, and 612 moved room. That's why rows are traceable.

At handover, the asset capture sheets and survey photos become the evidence behind the register; open RAID items go to named people in operations; and the lessons-learned document says which templates to change before the next mobilisation.

### What the example teaches

- **Totals hide movement.** Reconcile row by row on the asset key; a matching total proves nothing about which assets are in it.
- **The survey pays for itself.** 612 corrected locations would otherwise have become 612 sets of planned maintenance routed to the wrong room.
- **Zero rejections at Go-Live is a rehearsal result,** not luck: the 37 from rehearsal one were fixed in the source, so they could not come back.

## 11. Pitfalls

- Several live versions of a template.
- Free text in coded columns.
- Capture and load mixed in one sheet.
- No source column.
- Running the dashboard only before Go-Live.
- Surveys starting from blank sheets.
- Leading zeros and dates corrupted by Excel.
- Loading straight into production.
- Collecting personal data "just in case".

## 12. Checklist

- [ ] Six design rules applied to every template
- [ ] Reference data workbook built first
- [ ] Data templates with Cover, Capture, Load and Checks tabs
- [ ] Data request letter sent with templates attached
- [ ] Dashboard running from week one, shown at every meeting
- [ ] Survey packs pre-filled
- [ ] Power Query transformations saved
- [ ] Two rehearsal loads; counts reconciled with the dashboard
- [ ] Blocking items on the readiness checklist all closed
- [ ] Handover: evidence filed, RAID items assigned, lessons learned written

## Take-away template: the download pack

If you build this toolkit for your own team, package it as one folder so every mobilisation starts from the same version:

- `00_Read_me.docx`: what each file is for, who fills it in, what "done" means.
- `10_Reference_data.xlsx`, then `11_Sites_Locations.xlsx` to `16_PPM_schedule.xlsx`: the six data templates in load order, each with cover, capture, load and checks tabs.
- `20_Mobilisation_tracker.xlsx`, `21_RAID_log.xlsx`, `22_SLA_priority_matrix.xlsx`, `23_DQ_dashboard.xlsx`: the control templates (the reference workbook is file 10).
- `30_Strategy.docx` to `35_Lessons_learned.docx`: the six documents.
- `99_Change_log.xlsx`: version, date, change, owner.

Number the files in load order and the folder doubles as the load sequence. We plan to publish a blank version of this pack on our website.

## Disclaimer

General information only, not professional, legal or data protection advice. Examples and numbers are synthetic. Formulas are illustrative: adjust to your workbook. SCAITECHS LTD is not affiliated with IBM or MRI Software, and accepts no responsibility for errors in calculations, information or advice in this article, or for decisions based on it.

## Sources (public pages, checked 22 December 2026)

1. Electrical Times, report on SFG20's State of Facilities Management 2026 (21 April 2026): https://www.electricaltimes.co.uk/less-than-2-in-5-fm-professionals-have-100-accurate-asset-registers-reveals-new-survey/
2. CBRE, "Mobilisation: setting the foundations for success" (3 August 2022): https://www.cbre.co.uk/insights/articles/mobilisation-setting-the-foundations-for-success
3. Information Commissioner's Office, "Principle (c): Data minimisation": https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/data-protection-principles/a-guide-to-the-data-protection-principles/data-minimisation/
4. Bruno Portaluri, MaximoDev blog (MxLoader author): https://bportaluri.com/
