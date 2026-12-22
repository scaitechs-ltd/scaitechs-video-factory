---
title: EVO_Ep05 scene cues v4.0 (Visual Standard v3, new engine) — Case Study: A University Moves Its Planned Maintenance Into MRI Evolution
presenter: Ada (AI-generated presenter)
series: MRI Evolution Deep Dives
next: "Helpdesk, Reactive Jobs and SLAs in MRI Evolution"
format: cue grammar of MAS92_Ep00_SceneCues_v3.1.md; "#### Part n" lines mark narration parts and are skipped by the parser.
clearance: public; DEMO University and all figures synthetic
---

# Case Study: A University Moves Its Planned Maintenance Into MRI Evolution

**Series:** MRI Evolution Deep Dives. **Presenter:** Ada (AI-generated, labelled). **Challenger:** placeholder "Challenger".
**Episode identity:** opening = a fume cupboard sash and a calendar page flipping from 10 March to 2 April; hero diagram = the register waterfall 6,800 → 4,950; signature visual = an academic-year calendar heatmap that cools from one red week to an even band. Accent: academic burgundy #8C2D4A on navy. Case-led; the mechanics live in the previous episode.

**Visual families (addendum 22 Dec 01:40):** every scene carries family=drawn | photo | slide (chapter wipes and the end card are family=transition). Never more than two scenes in a row from one family; at least 8 photo/B-roll and 6 slide scenes. Photo scenes carry a stock search query (kw=, Pexels/Pixabay/Unsplash, no faces, no logos) and a fallback drawn illustration (fallback=). Slide scenes are version-1-style multi-box slides, animated (slide_style=). Kinetic scenes tagged photo use the kt_plate layout (words over the photo); PiP scenes tagged photo put the presenter card over the photo backdrop — the engine may need a small change to honour family on those kinds (see report).

## 0. Cold open

#### Part 1
[[T01 hook_burst | id=S01 | text="Due 10 March. Tested 2 April." | broll="Laboratory fume cupboard with sash half open, clean bench, no people, no labels legible" | kw="laboratory fume hood; lab fume cupboard empty" | src="Pexels or Pixabay" | motion="push-in on the sash; a calendar page flips from 10 March to 2 April at 2.4 s" | beats=0.8;1.6;2.4;3.2 | sfx=whoosh | fallback="drawn line-art illustration of: Due 10 March. Tested 2 April." | family=photo]]
**ADA:** A fume cupboard test, due on the tenth of March. Done on the second of April.
[[T09 chart | id=S02 | text="Slack before next year's test" | motion="chart_duo: two bars, 'fixed' about a month of slack, 'floating' shrinks to zero; an exams band shades June" | beats=1.0;2.5 | tag="Synthetic example" | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
One scheduling setting decides how much slack next year's test has, and whether it lands in the exams.
[[T02 presenter | id=S03 | slot=[ADA ON SCREEN] | lower_third="Ada · AI-generated presenter · SCAITECHS Academy" | text="Ada · AI-generated presenter" | motion="presenter card left; a campus outline with 42 buildings fades in behind" | beats=1.5;3.0 | kw="university campus aerial" | src="Pexels, Pixabay or Unsplash (no faces, no logos)" | layout_hint="presenter PiP over the photo backdrop, Ken Burns 100 to 106%" | fallback="drawn line-art illustration of: Ada · AI-generated presenter" | family=photo]]
I'm Ada, an AI-generated presenter.
[[PH photo | id=S04 | text="Synthetic university. Real method." | photo="Full-bleed: university campus quad with old and new buildings, early morning, no people" | kw="university campus aerial; campus quad buildings morning" | src="Pexels, Pixabay or Unsplash (no faces, no logos)" | motion="Ken Burns 100 to 106%; seven spreadsheet icons stack and compress into one signed compliance pack" | beats=2.0;4.0;6.0 | fallback="drawn line-art illustration of: Synthetic university. Real method." | family=photo]]
Today we follow an invented university from seven spreadsheets to a compliance pack a committee can trust. Every name and number is synthetic. The method is the one we'd use on a real estate.

## 0B. The route

[[TS title_slide | id=S05 | text="Case Study: A University Moves Its Planned Maintenance Into MRI Evolution" | series="MRI Evolution Deep Dives" | subtitle="From seven spreadsheets to proof, in six months" | motion="title writes across a campus map; seven route stamps follow along an academic-year strip" | steps="The brief; Profiling; The register; Frequencies; The stagger; Pilot and waves; Proof" | layout_hint="title_roadmap: title settles to the top, then the route items drop in one by one on the spoken word" | beats=1.0;2.5;4.0;5.5;7.0;8.5;10.0 | family=drawn]]
**ADA:** Seven steps. The brief. A week of profiling before anything moves. Six thousand eight hundred rows becoming a register. Frequencies, and that fume cupboard. Staggering a quarter. A pilot and three go-live waves. And the month the compliance number lied.

## 1. The brief

[[CW chapter_wipe | id=S06 | chapter=1 | text="The brief" | hold=0.6 | sfx=whoosh | family=transition]]
[[PH photo | id=S07 | text="DEMO University: 42 buildings, 2 campuses" | photo="Full-bleed: aerial view of a university campus with mixed old and new buildings, no signage legible" | kw="university campus aerial; college buildings drone" | src="Pexels or Pixabay" | motion="slow aerial drift; building outlines highlight in three colours: labs, residences, other" | beats=3.5;7.0;10.5 | fallback="drawn line-art illustration of: DEMO University: 42 buildings, 2 campuses" | family=photo]]
**ADA:** DEMO University has forty-two buildings on two campuses: teaching blocks, laboratories, residences, a pool and two listed buildings. The work is shared between two dozen of the university's own engineers and specialist firms for lifts, fire alarms, water hygiene and fume cupboards.
[[T07 comparison | id=S08 | text="Today vs the brief" | cols="Today; In six months" | rows="7 spreadsheets, one per trade / one auditable regime; Paper logbooks in plant rooms / readings on mobile; 'How many statutory checks are overdue?' — nobody knows / a monthly pack the committee trusts" | motion="split screen; left side papers flutter, right side settles into one dashboard tile" | beats=2.0;4.0;6.0 | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
Each trade keeps its own spreadsheet, seven in all, and the plant rooms still hold paper logbooks. Ask how many statutory checks are overdue this morning, and you get seven partial answers. The estates director wants a single regime an auditor can follow within six months, and a monthly pack the governing committee believes.
[[T09 chart | id=S09 | text="Academic year: when can work happen?" | motion="calendar heatmap of 52 weeks; term weeks shade amber for labs and residences, vacations turn green; summer glows" | beats=2.0;4.0;6.0 | family=drawn]]
A campus adds one constraint most estates don't have. Labs are busy in term, residences are full in term, and some work can only happen when students are away. So the calendar is part of the design from day one.
[[KT kinetic | id=S09b | text="Calendar first." | motion="academic calendar slams onto the planning board" | sfx=tick | kw="laboratory fume cupboard" | src="Pexels, Pixabay or Unsplash (no faces, no logos)" | layout_hint="kt_plate: words over the photo, Ken Burns 100 to 106%" | fallback="drawn line-art illustration of: Calendar first." | family=photo]]
The calendar comes before the schedules.
[[T11 pitfall | id=S10 | text="Pitfall: assuming end-user training is included" | fix="Fix: plan train-the-trainer and your own cascade" | motion="a training box with 'included?' shakes; flips to a cascade diagram: super users → trainers → engineers" | beats=3.0;6.0 | family=drawn]]
And one commercial point to settle early. MRI's public service description says its default is train-the-trainer: key staff become super users, and end-user training is delivered by the customer unless it's added through change control. Plan your own cascade, or the helpdesk will spend go-live answering how do I.

## 2. Profile before you plan

[[CW chapter_wipe | id=S11 | chapter=2 | text="Profile before you plan" | hold=0.6 | sfx=whoosh | family=transition]]
[[KT kinetic | id=S12 | text="Count first. Move later." | motion="an import button greys out; a magnifier icon takes its place" | sfx=tick | kw="empty lecture theatre" | src="Pexels, Pixabay or Unsplash (no faces, no logos)" | layout_hint="kt_plate: words over the photo, Ken Burns 100 to 106%" | fallback="drawn line-art illustration of: Count first. Move later." | family=photo]]
**ADA:** The temptation is to import on day one.
[[T03 pip | id=S12b | pip=Ada | text="One week. Nothing loaded." | main="a calendar week with count written on every day; the import button stays grey" | motion="Ada PiP lower right" | beats=2.5 | family=drawn]]
This team resists. For one week, nobody loads anything; they count.
[[T09 chart | id=S13 | text="What profiling found (synthetic)" | motion="horizontal bars build one by one: 6,800 rows; about 1,050 duplicates across trades; 610 rows saying 'main plant room'; 23 spellings of a frequency; 380 rows with no asset" | beats=2.0;4.0;6.0;8.0 | tag="Synthetic example" | family=drawn]]
Six thousand eight hundred rows. Roughly a thousand and fifty are the same kit listed by more than one trade. Six hundred and ten point at a room called main plant room, on a campus where some buildings have nine plant rooms. Frequencies are written twenty-three different ways. And three hundred and eighty rows describe a job with no equipment behind it, such as clearing a block's gutters.
[[PH photo | id=S14 | text="The red fill" | photo="Full-bleed: close-up of a laptop screen edge and a printed spreadsheet with some rows highlighted red, numbers unreadable" | kw="spreadsheet printout red highlight; excel printout highlighted rows" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 108%; red rows pulse once" | beats=3.5;7.0 | fallback="drawn line-art illustration of: The red fill" | family=photo]]
Then the finding that justified the whole week. In two of the sheets, the only sign that a job was a legal requirement was the colour of the row. Red meant statutory. There was no column for it.
[[T12 code | id=S15 | text="Reading a fill colour before it's lost" | lang=python | motion="short script types in; a new column 'statutory = Y' appears beside every red row" | label="Illustrative; adapt colour codes to your files" | beats=2.0;4.0;6.0 | family=drawn]]
A normal import reads values, not formatting, so it would have dropped the most important attribute in the file without a single error. A few lines of script turned the colour into a real column before anything moved.
[[T15 challenger | id=S16 | who=CHALLENGER | text="So profiling is about what an import would lose?" | motion="card slides in from the right; music dips" | family=drawn]]
**CHALLENGER:** So the week of counting is really about what a load would quietly throw away?
[[T03 pip | id=S17 | pip=Ada | text="Decide what every column means" | main="spreadsheet header row; each column gets a definition tag and an owner" | motion="Ada PiP lower right" | beats=2.5;5.0 | kw="student residence building exterior" | src="Pexels, Pixabay or Unsplash (no faces, no logos)" | layout_hint="presenter PiP over the photo backdrop, Ken Burns 100 to 106%" | fallback="drawn line-art illustration of: Decide what every column means" | family=photo]]
**ADA:** Yes. Before anything moves, every column, every abbreviation and every colour gets a written meaning and an owner.
[[PH photo | id=SR1 | text="The inspections nobody listed" | photo="Full-bleed: lift motor room with machinery and a logbook on a shelf, no people, no brand plates legible" | kw="lift motor room machinery; elevator machine room" | src="Pexels, Pixabay or Unsplash (no faces, no logos)" | motion="Ken Burns 100 to 107%; a clipboard icon labelled 'insurer inspection' fades in over the motor" | beats=3.0;6.0;9.0 | fallback="drawn line-art illustration of: The inspections nobody listed" | family=photo]]
**ADA:** The profiling week found one more gap, and this one wasn't in any sheet at all. The university has eighteen passenger lifts. The lifting equipment regulations expect lifts that carry people to be thoroughly examined at least every six months, and here the insurer's engineering inspector did those examinations. Because the insurer did them, no trade listed them.
[[T08 metric | id=SR2 | text="36 statutory examinations a year, in no spreadsheet" | motion="counter: 18 lifts × 2 = 36; a second, smaller counter for pressure systems examinations appears beside it" | beats=1.5;3.5 | sfx=tick | tag="Synthetic example" | family=drawn]]
**ADA:** That's thirty-six statutory examinations a year, invisible to every compliance figure. They went in as tasks delivered by the insurer, with the report attached as evidence. The same check found the pressure systems examinations, also done by the insurer, also missing. So ask every insurer, landlord and specialist which inspections they carry out on your behalf. If you can't see them, you can't prove them.

## 3. 6,800 rows become 4,950 assets

#### Part 2
[[CW chapter_wipe | id=S18 | chapter=3 | text="6,800 rows become 4,950 assets" | hold=0.6 | sfx=whoosh | family=transition]]
[[T04 architecture | id=S19 | text="Four levels, rooms by priority" | motion="site → building → floor → room tree; rooms fill in priority order: plant rooms, labs, kitchens, residences, then the rest" | beats=2.0;4.0;6.0 | family=drawn]]
**ADA:** First the foundations: site, building, floor and room, with neutral building codes, because universities rename buildings after donors. The survey team loads the rooms that matter most first: plant rooms, then labs, kitchens and residences.
[[T09 chart | id=S20 | text="The register waterfall (synthetic)" | motion="waterfall builds step by step: 6,800 rows; −1,050 duplicates; −380 task-only rows to location tasks; −120 removed assets; +210 found on survey; −510 merged into grouped records; lands on 4,950" | beats=2.0;4.0;6.0;8.0;10.0;12.0 | tag="Synthetic example" | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
Then the register, and every step is on the bridge. Start with six thousand eight hundred rows. Take out a thousand and fifty duplicates. Move three hundred and eighty task-only rows to location tasks, because gutters aren't assets. Remove a hundred and twenty assets the survey proved had gone. Add two hundred and ten the survey found that no spreadsheet listed. And fold small items into grouped records under the registration rule, which takes out five hundred and ten more rows. Four thousand nine hundred and fifty.
[[KT kinetic | id=S21 | text="Every row has a reason." | motion="the waterfall's steps each get a small reason tag" | sfx=tick | family=drawn]]
Every one of the six thousand eight hundred rows ends up somewhere, with a reason.
[[T13 checklist | id=S22 | text="Registration rule" | items="Own statutory duty → own record; Failure history worth tracking → own record; Replacement cost over threshold → own record; Otherwise → grouped by room with a quantity" | motion="items tick" | beats=2.0;4.0;6.0 | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
The rule behind the merge is written down. Three triggers earn an item its own record: a legal inspection of its own, a breakdown history someone will want, or a replacement cost over the agreed limit. Anything without a trigger becomes one line per room with a count.
[[PH photo | id=S22b | text="Three weeks on foot" | photo="Full-bleed: surveyor with a tablet and barcode labels in a university plant room, back view" | kw="surveyor tablet plant room; asset survey barcode labels" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%" | beats=3.5;7.0;10.5 | fallback="drawn line-art illustration of: Three weeks on foot" | family=photo]]
A three-week survey settles what the sheets can't. Two surveyors with tablets and pre-printed barcode labels walk every plant room, lab and riser, and the six hundred and ten main plant rooms become named, numbered rooms.
[[T05 migration_path | id=S23 | text="Two-pass de-duplication" | steps="Pass 1: strong match on building + type + serial; Pass 2: weak match, reviewed by a person; Survey confirms" | motion="rows flow through two filters; the second has a person icon" | beats=2.0;4.0;6.0 | family=drawn]]
De-duplication runs in two passes. A script pairs rows that agree on building, equipment type and serial number. Then a weak match, on building and type alone, which a person reviews. In one plant room, the same air handling unit appeared in three trades' sheets, and a fourth line described a unit that had been taken out two years earlier.

## 4. Frequencies, and the fume cupboard

[[CW chapter_wipe | id=S24 | chapter=4 | text="Frequencies, and the fume cupboard" | hold=0.6 | sfx=whoosh | family=transition]]
[[T06 matrix | id=S25 | text="23 spellings → 8 controlled values" | cols="Found in the sheets; Controlled value" | rows="weekly, wkly, 1W; Weekly; monthly, mthly, 1M, every month; Monthly; quarterly, 3M, qtrly; Quarterly; bi-annual (sheet A); Six-monthly; bi-annual (sheet B); Every 2 years" | motion="messy spellings on the left slide into eight clean chips on the right; two 'bi-annual' cards split in opposite directions" | beats=2.0;4.0;6.0;8.0 | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
**ADA:** The twenty-three spellings collapse into eight allowed values. The translation table stays on file, so any row can be traced back to what the sheet actually said. Watch bi-annual. In one trade's sheet it meant twice a year. In another, every two years. Same word, a four-fold difference in visits.
[[KT kinetic | id=S25b | text="Read every bi-annual twice." | motion="the word splits into 2/yr and 1/2yr" | sfx=tick | family=drawn]]
So every bi-annual is checked with the trade that wrote it.
[[T10 timeline | id=S26 | text="Fume cupboard, 14-month cycle (synthetic)" | steps="Due 10 Mar; Tested 2 Apr; Fixed 14 m: next due 10 May (1 month slack); Floating 14 m: next due 2 Jun (no slack)" | motion="timeline; the late test marker lands; two branches draw to two different next-due dates" | beats=2.0;4.0;6.0;8.0 | tag="Synthetic example" | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
Now the fume cupboard. In this example the maximum allowed between tests is fourteen months. Due on the tenth of March, tested late on the second of April. With a fixed fourteen-month interval, the next is due fourteen months after the due date: the tenth of May next year, about thirteen months after the test, so a month of slack. With a floating interval, it's due fourteen months after the test: the second of June. Zero slack, and in the middle of exams.
[[T09 chart | id=S27 | text="Floating, late three times" | motion="three cycles each start a few weeks late; the anniversary marker slides from March (vacation, green) to June to October (term, amber)" | beats=2.0;4.0;6.0 | tag="Synthetic example" | family=drawn]]
Float it, and let it run late three times in a row, and each cycle starts from a later date. The anniversary slides from March to June to the autumn, out of the vacation and into term, when the labs can't be shut down. And with zero slack, the first day late is a breach.
[[T03 pip | id=S28 | pip=Ada | text="Fixed 12 months inside a 14-month maximum" | main="a 14-month maximum bar with a 12-month fixed cycle inside it; the 2-month slack zone shaded green; filters and belts on a floating track below" | motion="Ada PiP lower left" | beats=2.5;5.0 | kw="facilities engineer plant room pipes" | src="Pexels, Pixabay or Unsplash (no faces, no logos)" | layout_hint="presenter PiP over the photo backdrop, Ken Burns 100 to 106%" | fallback="drawn line-art illustration of: Fixed 12 months inside a 14-month maximum" | family=photo]]
So the competent person chose differently from a simple maximum-interval rule. Fume cupboards run on a fixed twelve-month cycle, planned into the Easter vacation, inside the fourteen-month maximum.
[[T08 metric | id=S28b | text="Slack: 2 months" | motion="a slack bar between 12 and 14 months fills green" | beats=2.0 | family=drawn]]

Even a test a month late stays legal, and the date never leaves the vacation.
[[T13 checklist | id=S28c | text="This case: fixed or floating" | items="Fume cupboards: fixed, 12 months, Easter vacation; LEV: fixed, inside its maximum; Filters and belts: floating" | motion="items tick" | beats=2.0;4.0;6.0 | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
Condition-based tasks, like filter changes, float. Evolution calls the floating version shiftable; check the naming on your release. And note that specialist lab kit, like fume cupboards and local exhaust ventilation, is often missing from generic task libraries, so the university's competent persons wrote and signed those instruction sets themselves.

## 5. Staggering a quarter

[[CW chapter_wipe | id=S29 | chapter=5 | text="Staggering a quarter" | hold=0.6 | sfx=whoosh | family=transition]]
[[T09 chart | id=S30 | text="Quarterly jobs by start week: before" | motion="twelve weekly bars; week one towers at 484 (31%), the rest are low; a target line at 130 draws across" | beats=2.0;4.0 | tag="Synthetic example" | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
**ADA:** Fifteen hundred and sixty quarterly jobs. The spreadsheets piled far too many of them into the first week of the quarter: four hundred and eighty-four jobs, thirty-one per cent of the quarter, in one week.
[[T12 code | id=S31 | text="Largest building first, into the lightest week" | lang=python | motion="pseudocode types in; buildings sorted by job count drop one by one into the week with the lowest running total" | label="Illustrative" | beats=2.0;4.0;6.0 | family=drawn]]
Spread over twelve start weeks, the target is a hundred and thirty a week. The method is simple. Sort buildings largest first, and drop each one into the week with the lowest running total, keeping a building's jobs together so engineers aren't sent back three times.
[[T15 challenger | id=S32 | who=CHALLENGER | text="So why is the peak still 12%?" | motion="card slides in from the left; music dips" | beats=3.5 | family=drawn]]
**CHALLENGER:** If the target is a hundred and thirty a week, why is the new peak still twelve per cent?
[[T09 chart | id=S33 | text="After: one honest peak" | motion="bars settle: nine weeks at 125, two at 124, and the Easter vacation week at 187 (12%), a fully hatched bar labelled 'residences and labs: vacation access only'" | beats=2.0;4.0;6.0 | tag="Synthetic example" | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
**ADA:** Because a hundred and eighty-seven jobs, in residences and labs, can only be done when students are away. They all land in the Easter vacation week: twelve per cent, already over the target before anything else is added. The other eleven weeks carry a hundred and twenty-four or a hundred and twenty-five. The peak isn't a planning failure; it's the calendar, made visible, and the team staffs that one week with extra subcontract cover.
[[T04 architecture | id=S34 | text="Lock the result" | motion="statutory schedule cards receive padlocks; only the PPM coordinator icon holds a key; an unlock writes who, when, why" | beats=2.0;4.0 | family=drawn]]
Then the statutory schedules are locked. Only the planned maintenance coordinator can unlock them, and every unlock records who, when and why. Locked doesn't mean frozen, though: the coordinator reviews the stagger every quarter, as buildings open, close and change use.

## 6. Pilot, then three waves

#### Part 3
[[CW chapter_wipe | id=S35 | chapter=6 | text="Pilot, then three waves" | hold=0.6 | sfx=whoosh | family=transition]]
[[T08 metric | id=S36 | text="Expected 296 · Generated 300" | motion="two counters; the +4 difference splits into three reason tags: +8 fume cupboards, −6 sentinel outlets, +2 pool plant split" | beats=2.0;4.0;6.0 | tag="Synthetic example" | family=drawn]]
**ADA:** Six buildings run as a pilot for a month. Every week, Evolution produces the coming period's tasks, and the team lays them next to what the old sheets would have asked for. The sheets said two hundred and ninety-six. Evolution says three hundred. Four apart, and each of the four must be explained.
[[T06 matrix | id=S37 | text="Reconciling the four" | cols="Difference; Count; Who was wrong" | rows="Fume cupboards found on survey; +8; old regime; Sentinel water outlets without a schedule; −6; new regime, fixed; Pool plant split into three assets; +2; agreed change" | motion="rows build; the count column sums to +4" | beats=2.0;4.0;6.0 | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
Eight more fume cupboard tests, for cupboards the old sheets never listed: the old regime was wrong. Six fewer water hygiene outlet checks, because those outlets had no schedule yet: the new regime was wrong, and was corrected. Two more pool tasks, because one plant item had been split into three on purpose. Plus eight, minus six, plus two: four.
[[KT kinetic | id=S38 | text="Explained, not equal." | motion="≠ sign turns into a tick when three reason tags attach" | sfx=tick | family=drawn]]
The numbers didn't need to match. They needed to be explained.
[[PH photo | id=S39 | text="Go-live in the summer vacation" | photo="Full-bleed: empty university lecture theatre in summer light, rows of seats, no people" | kw="empty lecture hall summer; university auditorium empty" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%" | beats=3.5;7.0;10.5;14.0;17.5;21.0;24.5 | fallback="drawn line-art illustration of: Go-live in the summer vacation" | family=photo]]
The pilot also caught fourteen schedules on removed assets, and monthly emergency lighting tests landing on the same day in every building. All fixed. Then the remaining thirty-six buildings went live in three waves of twelve, timed into the summer vacation, each wave with its own first-run reconciliation. MRI's delivery method works in sprints, with components going live at sprint ends, which suits waves well.
[[T10 timeline | id=S39b | text="The training cascade, per wave" | steps="6 super users; Supervisors; Engineers on their own phones; Go-live week" | motion="cascade draws top to bottom; each tier lights as spoken" | beats=3.5;7.0;10.5;14.0;17.5 | family=drawn]]
Each wave started with the cascade. Six super users trained the supervisors, and supervisors trained their engineers on the phones they'd use, the week before their buildings went live. Helpdesk questions in each wave's first week fell from wave one to wave three, as the super users got better at it.

## 7. The month the number lied

[[CW chapter_wipe | id=S40 | chapter=7 | text="The month the number lied" | hold=0.6 | sfx=whoosh | family=transition]]
[[T08 metric | id=S41 | text="Month 3: 96% on time" | motion="a big green 96% gauge; then a small counter beneath it appears: 'emergency lighting failures open > 2 months: 31', and the gauge dims" | beats=2.0;4.0;6.0 | tag="Synthetic example" | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
**ADA:** In month three the pack showed ninety-six per cent of statutory tasks done on time. Then a committee member asked how many faults those inspections had found. Nobody knew. The answer, once someone dug it out: thirty-one failed emergency lights, still not repaired after two months.
[[T05 migration_path | id=S42 | text="Inspection → remedial, linked" | steps="Inspection finds a fault; Remedial raised from the inspection; Link kept; Remedials open > 30 days reported" | motion="a remedial task sprouts from the inspection task with a visible link; a 30-day clock appears on it" | beats=2.0;4.0;6.0 | family=drawn]]
The fix was a process, not a report. Remedials are raised from the inspection itself, so the link is kept, and the pack shows remedials open more than thirty days, next to on-time compliance.
[[KT kinetic | id=S43 | text="Found isn't fixed." | motion="green gauge and red counter shown side by side, equal size" | sfx=tick | family=drawn]]
Finding a fault isn't the same as fixing it.
[[T06 matrix | id=S44 | text="Month 6 (synthetic)" | cols="Measure; Value" | rows="Statutory tasks due; 640; Done on time; 608 (95.0%); Not done on time; 32 (18 late, 14 still open); Overdue at month end; 22 (14 this month + 8 carried); Remedials open > 30 days; 3" | motion="rows build; '22' gets a note '8 carried from earlier months'" | beats=2.0;4.0;6.0;8.0;10.0 | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
By month six: six hundred and forty statutory tasks due, six hundred and eight on time, ninety-five per cent. Thirty-two missed their date: eighteen were finished late, and fourteen are still open. Add eight still open from before, and the overdue figure at month end is twenty-two. Put that on the slide in words, or someone will subtract and get it wrong. The pack itself was built in Power BI on a read-only feed, and that build gets its own episode later in this series.
[[PH photo | id=S44b | text="The committee sees both numbers" | photo="Full-bleed: empty board room with a large screen showing an abstract chart, chairs around a table" | kw="board room screen chart empty; meeting room presentation" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%" | beats=3.5;7.0 | fallback="drawn line-art illustration of: The committee sees both numbers" | family=photo]]
The committee now sees on-time compliance, overdue with its carry-over, and remedials, side by side, every month, from one set of definitions.

## 8. Close

[[CW chapter_wipe | id=S45 | chapter=8 | text="Close" | hold=0.6 | sfx=whoosh | family=transition]]
[[T02 presenter | id=S46 | slot=[ADA ON SCREEN] | text="Recap" | motion="recap card: five takeaways tick in" | beats=1.5;3.0;4.5;6.0 | family=drawn]]
**ADA:** So: profile for a week, and look for meaning hidden in colour. Build the register on a bridge where every row has a reason. Fix statutory intervals, and read every bi-annual twice. Stagger around the calendar, and accept an honest peak. Reconcile every first run, and report remedials next to compliance.
[[T07 comparison | id=S47 | text="Next: helpdesk and SLAs" | cols="Manager A; Manager B" | rows="Ceiling leak, Friday 22:40: met / breached" | motion="teaser: two verdict stamps on the same job" | beats=2.0 | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
Next time: a ceiling leak on a Friday night, one job, and two managers who can't agree whether the service level was met.
[[PH photo | id=S48 | text="Independent of MRI Software" | photo="Full-bleed: soft-focus library reading room at dusk, no people, no signage" | kw="library reading room dusk blur; empty library evening" | src="Pexels or Unsplash" | motion="slow drift; small text block bottom left, no logos" | beats=3.5;7.0;10.5 | fallback="drawn line-art illustration of: Independent of MRI Software" | family=photo]]
MRI Evolution is a product of MRI Software. Sky Tecks is independent and not affiliated with MRI Software. Examples are synthetic, and nothing here is professional or legal advice.
[[EC end_card | id=S49 | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | contact="info@scaitechs.com" | pointers="Full case study with the waterfall and stagger: scaitechs.com; Playlist: MRI Evolution Deep Dives" | disclaimer="General information only. DEMO University and all figures are synthetic. Confirm statutory requirements with competent persons. Validate with MRI Software documentation and your own testing. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice. MRI Evolution is a product of MRI Software; SCAITECHS LTD is not affiliated with MRI Software." | ai_notice="Ada is an AI-generated presenter. The voice is synthetic." | motion="elements slide in staggered; music rises" | family=transition]]
**ADA:** Thanks for watching.

---

## Data payloads (YAML, keyed by scene id)

```yaml
data:
  S13:
    bars: [{label: "Rows", value: 6800}, {label: "Duplicates", value: 1050}, {label: "'Main plant room'", value: 610}, {label: "Frequency spellings", value: 23}, {label: "Rows with no asset", value: 380}]
  S15:
    code: |
      from openpyxl import load_workbook
      wb = load_workbook("mech_ppm.xlsx")          # formatting is kept by openpyxl
      ws = wb.active
      for row in ws.iter_rows(min_row=2):
          fill = row[0].fill.fgColor.rgb           # e.g. 'FFFF0000' for red
          flag = "Y" if fill in ("FFFF0000", "FFC00000") else "N"
          ws.cell(row=row[0].row, column=13, value=flag)   # new 'statutory' column
      wb.save("mech_ppm_flagged.xlsx")
  S20:
    waterfall:
      - {label: "Spreadsheet rows", value: 6800}
      - {label: "Duplicates across trades", value: -1050}
      - {label: "Task-only rows → location tasks", value: -380}
      - {label: "Removed assets (survey)", value: -120}
      - {label: "Found on survey, not listed", value: 210}
      - {label: "Merged into grouped records", value: -510}
      - {label: "Assets", value: 4950}
    check: "6800 - 1050 - 380 - 120 + 210 - 510 = 4950"
  S30:
    weeks_before: [484, 98, 96, 95, 94, 93, 93, 92, 92, 91, 106, 126]
    note: "484 / 1,560 = 31.0%; weeks sum to 1,560"
  S33:
    weeks_after: [125, 125, 125, 125, 125, 187, 125, 125, 124, 125, 124, 125]
    peak: "187 / 1,560 = 12.0% (Easter vacation week: all 187 are residence and lab jobs fixed to that week; no movable work added)"
    check: "9 x 125 + 2 x 124 + 187 = 1,560"
  S36:
    expected: 296
    generated: 300
    reasons: {fume_cupboards_found: 8, sentinel_outlets_missing_in_new: -6, pool_plant_split: 2}
  S44:
    due: 640
    on_time: 608
    pct: "608 / 640 = 95.0%"
    not_on_time: "640 - 608 = 32 = 18 finished late + 14 still open"
    overdue_month_end: "22 = 14 this month + 8 carried"
```
