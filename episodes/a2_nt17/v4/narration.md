# The Mobilisation Toolkit: One Asset's Journey Through Eleven Excel and Word Templates: narration

Presenter: Mark (AI-generated presenter; the AI-disclosure line follows the hook). Read at about 150 words a minute.
Spoken words: 1817. Estimated runtime with chapter wipes, holds and the 20-second end card: 12:38.
Generated from scenecues.md (single source of truth: the narration there is word for word the same). Speaker labels: MARK = on camera or picture-in-picture; NARRATION = Mark's voice-over; CHALLENGER = viewer-question voice (placeholder name).
Written house style (DB2, ORACLE, SQL SERVER) is spoken through the engine's SSML substitutions.

## Part 1 (318 words, about 2.1 min)

### 0. Hook

**NARRATION:** A chiller on a plant room wall. On day one of a new maintenance contract, it's a line in someone else's spreadsheet. By Go-Live, it needs a location, a classification, a planned maintenance schedule, a statutory check, a supplier, a technician and a service level. That's seven templates before it's anything more than a name. Let's follow it through the eleven templates it touches.

### 0B. Roadmap

**MARK:** I'm Mark, an AI-generated presenter. The examples use a CAFM or EAM system such as Maximo or MRI Evolution; we're independent and not affiliated with IBM or MRI Software. Here's the plan: six design rules every template should follow, the data templates, the control templates, the documents, how they connect, how to validate early, and one asset's full journey with the numbers.

### 1. Six design rules

**NARRATION:** Mobilisation templates fail for boring reasons. Three versions in three inboxes. Free text where a code should be. A column called "notes" that holds the asset's real location. So before any template, six rules. One version, one owner, one place. A cover tab that says what the template is for, who fills it in, and what "done" means. Codes picked from validated lists, never typed. Capture kept separate from the load format, so people fill in what they know, and a transformation turns it into what the system needs. Every row traceable to its source. And colour with one meaning across every template: amber means "needs checking", red means "blocks the load", nothing else. Rule four matters most: capture is not load. The engineer on site writes "plant room two, on the roof". The system needs a location code. Keep both: the engineer's words in the capture sheet, the code in the load sheet, and a lookup between them that someone owns. When the system changes, or the next mobilisation uses a different one, only the load sheet changes. The capture sheet, and the people who fill it in, stay the same.

## Part 2 (428 words, about 2.9 min)

### 2. The data templates

**NARRATION:** Six data templates carry the asset register and everything that hangs off it. Sites and locations, in a hierarchy: site, building, floor, room. Assets, with a classification, a condition, a criticality and the attributes their class needs. The planned maintenance schedule: which task, how often, by which trade. The statutory register: what the law requires, the last inspection, the certificate, the next due date. Suppliers and subcontractors. And people and resources: trades, skills, rates. Each has a cover tab, a capture tab, a load tab and a checks tab, in the same order, so anyone who has used one can use them all. The classic mistake is one asset sheet with ninety columns, because a chiller, a fire door and a lift all need different details. Keep the core fields for every asset on one sheet, and put the class-specific attributes, like refrigerant type and charge for a chiller, on their own tabs. Why so much care? SFG20's State of Facilities Management survey for twenty twenty-six, reported in April, found that registers kept in dedicated software averaged about seventy percent accuracy, against about sixty for spreadsheets and paper, and half kept at least part of it in spreadsheets. Your templates are where that gap closes, or doesn't. A mobilisation is the one moment when the whole register gets looked at, asset by asset.

### 3. The control templates

**NARRATION:** Then the templates that control the work. A mobilisation tracker: every activity with an owner, a due date and a status. A RAID log: risks, assumptions, issues, dependencies. A service level and priority matrix: what counts as priority one, how fast you must attend, how fast you must fix. A reference data workbook that holds every code list the other templates pick from. And a data quality dashboard that reads all of them. The dashboard needs no software. Count rows where a required field is blank. Count codes that don't exist in the reference workbook. Count assets whose location isn't in the location sheet. Three formulas per template, and the same three numbers every week. Put the dashboard on the screen at the start of every mobilisation meeting. When the numbers are public, the people who own the gaps tend to close them before the next meeting, without anyone having to chase.

**CHALLENGER:** Why bother with spreadsheets? Load into the system and fix it there.

**MARK:** Because a live system turns bad data into work. Load a chiller into the wrong location with an active schedule, and it starts generating work orders for the wrong building. Fix it in the template, where a mistake costs a keystroke.

## Part 3 (344 words, about 2.3 min)

### 4. The documents

**NARRATION:** Six documents complete the kit. The mobilisation strategy: scope, approach, governance, in a dozen pages. The site survey and handover pack, which the surveyors carry. The data request letter, sent to whoever holds the data today. Meeting minutes with numbered actions. The Go-Live readiness checklist with sign-off. And lessons learned, written for the operations team that takes over. The data request letter is the one that saves a month. Send it with the templates attached, so the outgoing holder knows exactly which fields, which format and which date. A vague request gets a vague export, usually late. Give it a reply date, name the secure transfer route, and say what you'll do if a field doesn't exist: leave the column blank, never delete it, so every sheet keeps the same shape. And accept the source in whatever format it comes. Transform it yourself. The readiness checklist should name blocking items, not just tasks: zero red flags on the load sheets, the statutory register complete for every asset in scope, the planned maintenance schedule reviewed by each trade lead, service levels configured and tested, and users trained with live accounts.

### 5. How they connect

**NARRATION:** Now follow the chiller. It arrives as a row in the outgoing provider's spreadsheet, in reply to the data request letter. The survey pack sends an engineer to find it: it's there, but in plant room two, not plant room one. The location register gets the corrected location. The asset capture sheet gets the nameplate data and a photo reference. The reference workbook supplies its class. The planned maintenance schedule gives it a quarterly service and an annual one. The statutory register adds its refrigerant leak checks. The supplier register links the specialist contractor. The service level matrix makes it priority two when it fails. The dashboard turns green for its row. And only then does it appear in a load sheet. Every template carries the same asset key, and every row records where its data came from. When an auditor asks why the location changed, the answer is a survey sheet, not a memory.

## Part 4 (336 words, about 2.2 min)

### 6. Excel mechanics

**NARRATION:** None of this needs special software. Plain Excel, used well, does it. Format every sheet as a table, so formulas and lists grow with the data. Feed every coded column from a drop-down list that reads the reference workbook. Use a lookup next to each code that shows a clear flag when the code doesn't exist. Use Power Query to turn the capture sheet into the load sheet, so the transformation is recorded and repeatable instead of done by hand at midnight. And protect the structure, the headers and formulas, while leaving the input cells open. Repeatable beats heroic. And two traps that bite every mobilisation. Excel strips leading zeros from codes that look like numbers, so asset 00412 becomes 412. And dates typed in one format can be read in another. Format code columns as text, write dates in year-month-day order, and let the rehearsal load prove it.

### 7. Validate early

**NARRATION:** Run the dashboard from week one, not the week before Go-Live. In our synthetic mobilisation, location completeness climbs from sixty-two to ninety-eight percent over eight weeks, classification from fifty-five to ninety-six, and statutory evidence reaches a hundred percent for in-scope assets. Survey to verify, not to discover from nothing. Send surveyors out with the register you already have, pre-filled, so their job is to confirm, correct or add, room by room. A survey that starts from a blank sheet takes three times as long and still misses things. One caution. The people and resource register holds personal data: names, contact details, sometimes certificates. Collect only what the system needs, restrict who can open it, and delete the working copies after the load. And make the dashboard honest about evidence, not just completeness. A statutory row with a next due date but no certificate reference is amber, not green. Get the certificate itself, file it under the asset key, and record its reference. When the first audit after Go-Live asks for the lift inspection record of one named asset, the answer should take one search, not one week.

## Part 5 (391 words, about 2.6 min)

### 8. Load in rehearsal

**NARRATION:** Load in dependency order: reference data first, then locations, then suppliers and people, then assets, then the statutory register and the planned maintenance schedule, and finally service levels. Always rehearse into a test system first, then compare record counts with the dashboard.

**CHALLENGER:** A full rehearsal, just for spreadsheets?

**MARK:** Yes. The rehearsal finds what formulas can't: a code that exists in your list but not in the system, a date format the loader reads the American way, a classification attribute the system expects but your tab doesn't have. Thirty-seven rejections in rehearsal is good news. Thirty-seven on the Saturday of Go-Live isn't. Run at least two rehearsals: the first to find the rejections, the second to prove the fixes, with the same people and the same load order you'll use for real.

### 9. A worked journey

**NARRATION:** A synthetic three-site mobilisation. Four thousand eight hundred assets arrive in the outgoing spreadsheet. The survey finds four thousand four hundred and ten, adds three hundred and ninety that nobody had listed, and corrects six hundred and twelve locations. The templates produce nine thousand three hundred planned maintenance lines and eleven hundred and forty statutory items. Notice the final number happens to match the starting number. That's the trap: if you'd only compared totals, you'd think the register was right. Seven hundred and eighty assets changed underneath, and six hundred and twelve moved room. Same total, different register. That's why rows are traceable. And at handover, the templates don't disappear. The asset capture sheet and the survey photos become the evidence behind the register. The RAID log's open items go to the operations manager by name. The lessons learned document says, in plain words, which templates worked and which the next team should change. A toolkit that improves with every mobilisation is worth far more than one that's rebuilt from scratch each time.

### 10. Close

**MARK:** So. Six design rules, with capture kept separate from load. Six data templates, five control templates, six documents, all sharing one asset key, and one chiller that touched eleven of them. A data request letter with the templates attached. A dashboard from week one. Surveys that verify. A rehearsal load before the real one. Next time: the load itself. Four thousand assets into Maximo by Friday, with a free tool written by Bruno Portaluri. The template structure is in the article on our website.

**NARRATION:** Thanks for watching.
