---
title: EVO_Ep03 scene cues v4.0 (Visual Standard v3, new engine) — An Asset Register You Can Prove
presenter: Ada (AI-generated presenter)
series: MRI Evolution Deep Dives
next: "Planned Maintenance in MRI Evolution: Three Layers, One Control Total"
format: cue grammar of MAS92_Ep00_SceneCues_v3.1.md; "#### Part n" lines mark narration parts and are skipped by the parser.
clearance: public; all organisations, sites and figures synthetic
---

# An Asset Register You Can Prove

**Series:** MRI Evolution Deep Dives. **Presenter:** Ada (AI-generated, labelled). **Challenger:** placeholder "Challenger".
**Episode identity:** opening = an engineer's torch beam sweeping an empty plinth where an air handling unit used to be; hero diagram = a four-axis trust radar (complete, accurate, consistent, current) that grows from month one to month six; signature visual = the "ghost visit" counter falling from 112 to 0 with pounds draining from a meter. Accent: survey orange #E07A1F on navy.

**Visual families (addendum 22 Dec 01:40):** every scene carries family=drawn | photo | slide (chapter wipes and the end card are family=transition). Never more than two scenes in a row from one family; at least 8 photo/B-roll and 6 slide scenes. Photo scenes carry a stock search query (kw=, Pexels/Pixabay/Unsplash, no faces, no logos) and a fallback drawn illustration (fallback=). Slide scenes are version-1-style multi-box slides, animated (slide_style=). Kinetic scenes tagged photo use the kt_plate layout (words over the photo); PiP scenes tagged photo put the presenter card over the photo backdrop — the engine may need a small change to honour family on those kinds (see report).

## 0. Cold open

#### Part 1
[[T01 hook_burst | id=S01 | text="Service due: AHU-07" | broll="Dim plant room, torch beam sweeping across an empty concrete plinth with old bolt holes, no people" | kw="empty plant room torch; concrete plinth bolts" | src="Pexels or Pixabay video" | motion="torch beam sweeps; a job card 'Service AHU-07' slides in; a red 'removed 2 years ago' stamp hits it at 3.2 s" | beats=0.8;1.8;3.2 | sfx=whoosh | fallback="drawn line-art illustration of: Service due: AHU-07" | family=photo]]
**ADA:** Tuesday morning. An engineer drives forty minutes to service air handling unit seven. It was removed two years ago.
[[T08 metric | id=S02 | text="112 ghost visits a year" | motion="counter spins up to 112; a pound meter beside it fills to £9,520" | beats=1.0;2.5 | sfx=tick | tag="Synthetic example" | family=drawn]]
In one synthetic estate, that happened a hundred and twelve times a year.
[[T02 presenter | id=S03 | slot=[ADA ON SCREEN] | lower_third="Ada · AI-generated presenter · SCAITECHS Academy" | text="Ada · AI-generated presenter" | motion="presenter card right; a barcode tag swings on the card edge" | beats=1.5;3.0 | family=drawn]]
I'm Ada, an AI-generated presenter.
[[T09 chart | id=S04 | text="Fully accurate registers: 15%" | motion="one bar of 100 asset icons; 15 light up; source line SFG20 State of FM 2026 under it" | beats=1.5;3.0 | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
And that estate isn't unusual. In SFG20's State of F M survey for twenty twenty-six, only fifteen per cent of respondents said their asset register was completely accurate. Today: how to build one you can prove, and keep proving.

## 0B. The route

[[TS title_slide | id=S05 | text="An Asset Register You Can Prove" | series="MRI Evolution Deep Dives" | subtitle="Four properties, one score, monthly" | motion="title stamps like a survey label, then the route items print as a label roll" | steps="What trust means; The granularity rule; One classification list; The attribute matrix; Onboarding a building; Keeping it true" | layout_hint="title_roadmap: title settles to the top, then the route items drop in one by one on the spoken word" | beats=1.0;2.5;4.0;5.5;7.0;8.5 | family=drawn]]
**ADA:** Six stops on the way. What trust actually means, measured. The granularity rule. One classification list. The attribute matrix. Onboarding one building, with the checks most teams skip. And the habits that keep it true after the surveyors leave.

## 1. Trust, measured

[[CW chapter_wipe | id=S06 | chapter=1 | text="Trust, measured" | hold=0.6 | sfx=whoosh | family=transition]]
[[T09 chart | id=S07 | text="State of FM 2026: the register gap" | motion="three bars animate: 15% fully accurate; about 1 in 10 with no register; 38% don't update or don't know how often; source line under the chart" | beats=1.5;3.0;4.5 | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
**ADA:** The same survey has two more numbers worth knowing. About one organisation in ten has no asset register at all. And thirty-eight per cent either don't update theirs on a schedule or don't know how often it's updated.
[[KT kinetic | id=S08 | text="Trusted = nobody double-checks." | motion="a tick lands on a register; a hidden side-spreadsheet folds away" | sfx=tick | family=drawn]]
You can tell a register is trusted when nobody keeps a private copy any more.
[[T04 architecture | id=S09 | text="Four properties of trust" | motion="radar chart draws its four axes one by one: Complete, Accurate, Consistent, Current; a small definition tag appears on each" | beats=2.0;4.0;6.0;8.0 | family=drawn]]
That rests on four properties you can measure. Complete means nothing that needs servicing or replacing is missing. Accurate means a walk round the building finds what the records say. Consistent means two boilers on two sites look alike in the data. Current means a change made on Tuesday is in the register by the following week.
[[T06 matrix | id=S10 | text="How each one is scored" | cols="Property; Measure; Target" | rows="Complete; statutory assets with a live PPM ÷ statutory assets found; 100%; Accurate; sample walk: found as recorded ÷ sampled; 95%; Consistent; assets passing the attribute matrix ÷ all; 95%; Current; site changes recorded within 10 days ÷ all changes; 90%" | motion="rows build; targets slide into the last column" | beats=2.0;4.0;6.0;8.0 | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
Then turn each into a percentage you can publish. Completeness: statutory assets with live planned maintenance, divided by statutory assets found. Accuracy: from a sample walk, assets found exactly as recorded. Consistency: records that pass your attribute rules. Currency: site changes recorded within ten days.
[[PH photo | id=S11 | text="The sample walk" | photo="Full-bleed: clipboard and tablet held in a plant room, gloved hand pointing at a pump, no faces" | kw="maintenance survey tablet plant room; engineer inspection clipboard" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 107%; pins drop on a mini floor plan: green found, red missing, amber in the wrong room" | beats=3.5;7.0;10.5;14.0;17.5 | fallback="drawn line-art illustration of: The sample walk" | family=photo]]
The sample walk is the honest one. In a synthetic estate, forty assets were picked at random and walked. Thirty-four were exactly as recorded. Three didn't exist any more. Three were there, but in a different room from the one recorded. Anything you pass that isn't in the register goes on a separate list. Accuracy: eighty-five per cent, and six records to fix. The State of F M survey makes a related point. Organisations using software put their register accuracy at around seventy per cent, against around sixty for spreadsheets and paper. Software helps. It doesn't do the job on its own.
[[T09 chart | id=SR1 | text="How sure is a sample of forty?" | motion="chart_duo: two error bars around 85%; 'sample 40' spans plus or minus 11 points, 'sample 200' spans plus or minus 5; a '95% confidence' tag under the axis" | beats=2.0;4.0;6.0 | tag="Synthetic example" | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
**ADA:** How much can forty assets tell you? Enough to see a problem, not enough to quote a number. At eighty-five per cent, a sample of forty carries a margin of about eleven points either way, at the usual ninety-five per cent confidence. To get that down to about five points, you need around two hundred.
[[KT kinetic | id=SR1b | text="85% from 40, ±11" | motion="kt_stack: the number lands, then the caveat slides under it in smaller type" | beats=1.2 | sfx=tick | family=drawn]]
**ADA:** So quote it honestly: eighty-five per cent, from forty, give or take eleven.
[[PH photo | id=SR1c | text="A different forty each time" | photo="Full-bleed: surveyor's tablet resting on a plant room handrail, pipes behind, no people" | kw="surveyor tablet plant room; maintenance inspection tablet pipes" | src="Pexels, Pixabay or Unsplash (no faces, no logos)" | motion="Ken Burns 100 to 106%; five small sample cards stack up to 200" | beats=2.0;4.0 | fallback="drawn line-art illustration of: A different forty each time" | family=photo]]
**ADA:** Then build up to two hundred over a few months of rolling walks, a different forty each time.
[[T03 pip | id=S12 | pip=Ada | text="The government standard asks for rolling samples" | main="calendar with sample walks every month, each covering different assets" | motion="Ada PiP lower right" | beats=2.5;5.0 | family=drawn]]
The UK government's asset data standard asks for exactly this: regular sample surveys, each covering different assets, so over time the whole register is checked.

## 2. The granularity rule

[[CW chapter_wipe | id=S13 | chapter=2 | text="The granularity rule" | hold=0.6 | sfx=whoosh | family=transition]]
[[T07 comparison | id=S14 | text="Region A vs Region B (synthetic)" | cols="Region A; Region B" | rows="Emergency lights: 1,240 individual fittings / 1 item per building; Annual test failure: which fitting? / 'somewhere in the building'; Compliance report: comparable? / no" | motion="split screen; left fills with many dots, right shows one block per building; a 'not comparable' bar drops across both" | beats=2.0;4.0;6.0 | tag="Synthetic example" | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
**ADA:** Registers rarely fail because data is missing. They fail because the level of detail changes from one surveyor to the next. In a synthetic housing provider, one region recorded every emergency light fitting, twelve hundred and forty of them. The other recorded one line per building. So the two regions' compliance figures meant different things, and when a light failed its yearly test in the second region, the record could only say it was somewhere in the building.
[[T13 checklist | id=S15 | text="Register it individually if…" | items="It has its own planned maintenance; It has its own statutory or insurance inspection; Someone wants its own cost or failure history" | motion="items tick; footer types: 'otherwise: group it with a quantity, or make it a component'" | beats=2.5;5.0;7.5 | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
So decide detail by asset type, never by surveyor, with three questions. One: is it serviced on its own schedule? Two: is it inspected on its own, for the law or for the insurer? Three: will anyone ever ask what that one item cost, or how often it broke? A single yes means its own record. Three noes mean a grouped line with a count, or a component under a parent.
[[KT kinetic | id=S16 | text="Follow the certificate." | motion="a certificate icon lists three item numbers; three asset tags light" | sfx=tick | family=drawn]]
When in doubt, look at the paperwork.
[[T03 pip | id=S16d | pip=Ada | text="Follow the certificate" | main="inspection certificate lists items 1, 2, 3; three asset tags light" | motion="Ada PiP lower right" | beats=3.0 | family=drawn]]
If the inspector's certificate lists items one by one, record them one by one.
[[PH photo | id=S16b | text="Door by door, or floor by floor?" | photo="Full-bleed: row of fire doors along a corridor with closers visible, no signage legible, no people" | kw="fire doors corridor; fire door closer hallway" | src="Pexels or Unsplash" | motion="Ken Burns pan along the doors; each door gets a small tag in turn" | beats=3.5;7.0;10.5;14.0;17.5 | fallback="drawn line-art illustration of: Door by door, or floor by floor?" | family=photo]]
Apply that and the answers sort themselves. Fire doors inspected door by door get a record each. Standard office light fittings get one grouped line per floor, with a count. Boilers, lifts, generators and fire alarm panels are always individual, because each one has its own service and its own certificate.
[[KT kinetic | id=S16c | text="One yes, one record." | motion="a single tick turns a grouped block into individual tags" | sfx=tick | family=drawn]]
One yes is enough.
[[T15 challenger | id=S17 | who=CHALLENGER | text="Why not model every component, to be safe?" | motion="card slides in from the right; music dips" | family=drawn]]
**CHALLENGER:** Why not record every component, just to be safe?
[[T03 pip | id=S18 | pip=Ada | text="Depth costs effort at every replacement" | main="a three-level tree greys out over time; a flat, correct list stays bright" | motion="Ada PiP lower left" | beats=2.5;5.0;7.5 | kw="air handling unit plant room" | src="Pexels, Pixabay or Unsplash (no faces, no logos)" | layout_hint="presenter PiP over the photo backdrop, Ken Burns 100 to 106%" | fallback="drawn line-art illustration of: Depth costs effort at every replacement" | family=photo]]
**ADA:** Every extra level is something to update each time a part is swapped, and in practice nobody does. A deep tree that's out of date is worse than a shallow one that's correct. Add a level only where it earns its keep: the supply and extract fans inside an air handling unit, say, because they fail and get serviced on their own.

## 3. One classification list

#### Part 2
[[CW chapter_wipe | id=S19 | chapter=3 | text="One classification list" | hold=0.6 | sfx=whoosh | family=transition]]
[[T04 architecture | id=S20 | text="Classification drives everything downstream" | motion="one classification node 'Boiler, gas, >70 kW' draws arrows to: task set, criticality, attribute rules, reports, lifecycle; each arrow lights in turn" | beats=1.5;3.0;4.5;6.0;7.5 | family=drawn]]
**ADA:** Every asset needs exactly one classification, from one controlled list. That single choice drives which planned maintenance it gets, its criticality, which attributes are mandatory, and how it's reported. So one person owns the list. Each class points to a set of maintenance tasks, or carries an explicit 'no planned maintenance' flag. And a catch-all class called other or miscellaneous is not allowed anywhere near production. When a surveyor finds something that fits nowhere, it waits in staging while the owner decides, ideally within a week, and a new class only goes live once its maintenance tasks are attached.
[[PH photo | id=S21 | text="Maintenance libraries as the backbone" | photo="Full-bleed: row of bound technical manuals on a shelf in a plant room office, spines unreadable" | kw="technical manuals shelf; maintenance manuals binder" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%" | beats=3.5;7.0 | fallback="drawn line-art illustration of: Maintenance libraries as the backbone" | family=photo]]
Many UK estates align their classes with a maintenance library such as SFG20, which publishes more than fifteen hundred maintenance schedules and updates them through the year.
[[T05 migration_path | id=S22 | text="SFG20 → MRI Evolution (as presented publicly)" | steps="SFG20 library (licence); Real-time API; Classifications and PPM templates in Evolution; Criticality carried over" | motion="three-stage pipe draws; schedule tokens flow along it; a licence key icon sits on the first stage" | beats=2.0;4.0;6.0 | family=drawn]]
SFG20 and MRI have presented an integration where Evolution pulls schedules through an interface, creating classifications and maintenance templates, with criticality carried across. It needs an SFG20 licence, and which route your edition supports is one to confirm with both companies.
[[T11 pitfall | id=S23 | text="Pitfall: classes loaded twice" | fix="Fix: one source per class; decide before the first load" | motion="two identical class cards collide; one fades; a 'source: SFG20 API' tag pins on the survivor" | beats=2.5;5.0;7.5 | family=drawn]]
Here's where that bites. If the same classes also arrive in your migration templates, you get two of everything, and planned maintenance doubles. Decide one source per class before the first load.
[[T06 matrix | id=S24 | text="Criticality, kept short" | cols="Colour; Meaning; Drives" | rows="Red; statutory or legal; fixed-date PPM, P1 default; Pink; business critical; tight response; Amber; function critical; standard response; Green; discretionary; run to fail allowed" | motion="four colour chips drop in; drive column fills" | beats=2.0;4.0;6.0 | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
And keep criticality short. The government standard uses four colours: red for statutory, pink for business critical, amber for function critical, and green for discretionary. Make it drive reactive priority defaults and the order of capital replacement, or nobody will bother keeping it right.

## 4. The attribute matrix

[[CW chapter_wipe | id=S25 | chapter=4 | text="The attribute matrix" | hold=0.6 | sfx=whoosh | family=transition]]
[[PH photo | id=S25b | text="One block of labels per team" | photo="Full-bleed: close-up of a barcode asset label on a metal equipment casing, numbers blurred" | kw="asset tag barcode label metal; equipment barcode sticker" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 108%; a scanner line passes over the label" | beats=3.5;7.0;10.5;14.0 | fallback="drawn line-art illustration of: One block of labels per team" | family=photo]]
**ADA:** Start with the label on the machine. Give each survey team its own block of barcode numbers, so two teams can never issue the same one, and record the barcode in the same visit as the asset, never later from memory.
[[T06 matrix | id=S26 | text="Mandatory fields by asset group" | cols="Field; All assets; Statutory and safety; High-value plant; Grouped" | rows="Classification, location, description, status: ✓ ✓ ✓ ✓; Barcode, serial, install date: – ✓ ✓ –; Condition and survey date: – ✓ ✓ –; Replacement cost, life: – – ✓ –; Quantity: – – – ✓" | motion="grid builds column by column; ticks drop" | beats=2.0;4.0;6.0;8.0 | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
**ADA:** Evolution's asset record has dozens of fields, from manufacturer and model to replacement cost and risk scores. Try to fill them all for every asset and the survey never ends. The attribute matrix decides which fields are compulsory for which kind of asset. Four fields for everything: classification, location, description and status. Barcode, serial number and install date for statutory and safety assets. Condition, with its survey date, for those too. For expensive plant, add what it would cost to replace and how long it should last. And a quantity for anything grouped.
[[KT kinetic | id=S27 | text="Undated grades expire silently." | motion="condition grade 'C' with a date stamp sliding under it" | sfx=tick | family=drawn]]
That survey date matters more than it looks.
[[T08 metric | id=S27b | text="Grade C · surveyed 6 years ago" | motion="grade chip; date stamp fades to grey; a question mark appears" | beats=2.0 | family=drawn]]
A grade of C from six years ago tells you almost nothing about today.
[[T13 checklist | id=S28 | text="Condition grades (BS 8544, as used in the government standard)" | items="A as new; B serviceable; C major repairs; D replacement advised; E upgrade; F asset required; X unknown" | motion="seven grade chips tick in" | beats=1.0;2.0;3.0;4.0;5.0;6.0 | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
If you need a scale, the government standard uses the British Standard eighty-five forty-four grades: A as new, B serviceable, C needing major repairs, D replacement advised, E upgrade needed, F asset required, and X for unknown. Agree the scale before the survey, not after.
[[T12 code | id=S29 | text="Description pattern" | lang=text | motion="description builds in three coloured segments: type and number; key characteristic; where" | beats=2.0;4.0 | family=drawn]]
Descriptions follow one pattern as well. Type and number, one key characteristic, then a hint of where: Boiler two, gas fired, two hundred and fifty kilowatts, roof plant room one. The location field stays the truth; the description just helps a human find it.

## 5. Onboarding one building

[[CW chapter_wipe | id=S30 | chapter=5 | text="Onboarding one building" | hold=0.6 | sfx=whoosh | family=transition]]
[[T10 timeline | id=S31 | text="Pre-survey pack → survey → staging → import" | steps="Pack: locations, classes, matrix, grades, label range; Survey: plant rooms first; Staging checks; Import; Reconcile counts" | motion="five stations light along a path through a building cross-section" | beats=2.0;4.0;6.0;8.0 | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
**ADA:** Let's onboard one synthetic building. This time it's a synthetic sports centre. The surveyors arrive with everything decided in advance: the rooms they may use, the classes they may choose, the matrix, the grading scale, and a block of barcode numbers that only their team can issue. They start in the plant rooms, where most of the value is, and work down through the floors.
[[T09 chart | id=S32 | text="386 rows surveyed, 34 issues (synthetic)" | motion="stacked bar of 386 rows; issue slices peel off: 7 unknown rooms, 4 duplicate barcodes, 11 wrong classes, 12 statutory assets missing a serial or install date; settles to 383 loaded" | beats=2.0;4.0;6.0;8.0 | tag="Synthetic example" | family=drawn]]
Before a single row goes near the live system, it sits in a staging sheet and gets checked. Three hundred and eighty-six rows came back. Seven named rooms the hierarchy didn't have, and three of those were a roof plant room built after the last survey. Four barcodes appeared twice. Eleven had the wrong class. And twelve statutory assets had no serial number or no install date.
[[T15 challenger | id=S33 | who=CHALLENGER | text="Why not import first and fix it in the system?" | motion="card slides in from the left; music dips" | family=drawn]]
**CHALLENGER:** Wouldn't it be quicker to import everything and fix it in the system?
[[T03 pip | id=S34 | pip=Ada | text="Once it's live, PPM and mobile use it" | main="a duplicate asset appears in production; two PPM schedules and two mobile tasks sprout from it" | motion="Ada PiP lower right" | beats=2.5;5.0;7.5 | kw="fire door corridor" | src="Pexels, Pixabay or Unsplash (no faces, no logos)" | layout_hint="presenter PiP over the photo backdrop, Ken Burns 100 to 106%" | fallback="drawn line-art illustration of: Once it's live, PPM and mobile use it" | family=photo]]
**ADA:** Once a duplicate is live, planned maintenance and mobile tasks start using it, and now you're fixing history, not a spreadsheet. Correct the sheet, add the missing rooms to the hierarchy, then load. Afterwards, count the live records by class and by room and compare them with the sheet. Three rows were true duplicates and were removed; three hundred and eighty-three went live, and the counts matched to the row.
[[T08 metric | id=S34b | text="Sheet count = live count" | motion="two counters, staging 383 and live 383, slide together and lock with a green tick" | sfx=tick | tag="Synthetic example" | beats=3.5;7.0;10.5;14.0;17.5 | family=drawn]]
That matching count is your proof. If an auditor asks how you know the import was complete, you show two numbers that agree, by class and by room. And the duplicated barcodes? Three were the same asset listed twice. The fourth was an old label, peeled off and reused, which is exactly why each team gets its own block.
[[KT kinetic | id=S35 | text="Statutory: schedule, or signed reason." | motion="statutory red chip; a PPM link snaps on" | sfx=tick | kw="surveyor clipboard plant room" | src="Pexels, Pixabay or Unsplash (no faces, no logos)" | layout_hint="kt_plate: words over the photo, Ken Burns 100 to 106%" | fallback="drawn line-art illustration of: Statutory: schedule, or signed reason." | family=photo]]
One more gate before go-live.

[[T03 pip | id=S35c | pip=Ada | text="Statutory without a schedule? Not live." | main="red statutory chip blocked at a gate until a PPM link or signed note attaches" | motion="Ada PiP lower left" | beats=3.0 | family=drawn]]
And nothing statutory goes live without a maintenance schedule attached, or a signed note saying why it doesn't need one.

## 6. Keeping it true

#### Part 3
[[CW chapter_wipe | id=S36 | chapter=6 | text="Keeping it true" | hold=0.6 | sfx=whoosh | family=transition]]
[[PH broll | id=S37 | text="Replaced on site. Recorded on site." | broll="Full-bleed: engineer's hands fitting a new pump in a plant room, close-up, no faces" | kw="engineer installing pump hands; plant room repair close up" | src="Pexels or Pixabay video" | motion="slow push-in; a phone outline overlays with a 'replace asset?' prompt" | beats=3.5;7.0;10.5 | fallback="drawn line-art illustration of: Replaced on site. Recorded on site." | family=photo]]
**ADA:** The day the surveyors leave is the most accurate your register will ever be, unless something changes in how work is closed. Our ghost air handling unit is the proof: it was replaced during a repair, and nobody told the register.
[[T05 migration_path | id=S38 | text="Replacement at the point of work" | steps="Engineer closes the job; Prompt: asset replaced?; Old asset status changed; New asset created; PPM moves to the new asset" | motion="five steps draw; the PPM link visibly jumps from the old asset to the new" | beats=1.5;3.0;4.5;6.0 | family=drawn]]
So the register has to be updated by the job itself, not by a yearly clean-up. When an engineer replaces an asset, closing the job should prompt for it. The old asset's status changes, never deleted, the new one is created, and the planned maintenance moves across.
[[T04 architecture | id=S39 | text="Sensors need the right asset" | motion="an IoT sensor icon tries to attach to a ghost asset and fails; it re-attaches to the real one; readings start flowing" | beats=2.0;4.0;6.0 | family=drawn]]
It matters more with version seven's IoT Hub. A sensor reading is only useful if it's attached to the asset that's really there. Attach it to a ghost, and alarms go to a machine that left two years ago.
[[PH photo | id=S39b | text="A share of sites, every year" | photo="Full-bleed: engineer scanning a label on rooftop plant with a phone, back view, overcast sky" | kw="engineer rooftop phone scan; technician rooftop hvac" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%" | beats=3.5;7.0;10.5;14.0;17.5;21.0;24.5 | fallback="drawn line-art illustration of: A share of sites, every year" | family=photo]]
Add a rolling check on top. Each year, verify a share of sites on foot, using whatever mobile tools you're licensed for, so every site is walked at least once in your survey cycle. Give each region or contract a named owner for its slice of the register. And never delete an asset that has history; change its status, so its past work keeps its home.
[[T08 metric | id=S40 | text="Ghost visits: 112 → 0" | motion="counter falls month by month 112, 64, 31, 12, 3, 0; the pound meter drains" | beats=1.0;2.0;3.0;4.0;5.0 | tag="Synthetic example" | family=drawn]]
In our synthetic estate, the monthly checks took ghost visits from a hundred and twelve a year to zero in six months. At an average of eighty-five pounds a visit, that's about nine and a half thousand pounds a year that was being spent servicing nothing.
[[T12 code | id=S41 | text="Five monthly checks (illustrative)" | lang=sql | motion="five short checks type in; result counts appear; the trend arrow beside each points down" | label="Illustrative; table names vary by release" | beats=1.5;3.0;4.5;6.0;7.5 | family=drawn]]
Five queries, run on the first Monday of the month. Anything active that has no room. Anything statutory with no schedule running. Schedules still running on assets marked inactive, which is where ghost visits come from. Barcodes used twice. And grades that are older than your survey cycle.
[[KT kinetic | id=S41b | text="Four numbers. Every month." | motion="four percentage chips pin onto a noticeboard" | sfx=tick | kw="facilities engineer plant room pipes" | src="Pexels, Pixabay or Unsplash (no faces, no logos)" | layout_hint="kt_plate: words over the photo, Ken Burns 100 to 106%" | fallback="drawn line-art illustration of: Four numbers. Every month." | family=photo]]
And publish the four trust numbers every month.
[[T09 chart | id=S42 | text="Trust score, month 1 → month 6 (synthetic)" | motion="radar from chapter one returns; the month-one shape grows into the month-six shape: complete 78 → 96, accurate 85 → 95, consistent 65 → 91, current 40 → 86" | beats=2.0;4.0;6.0;8.0 | tag="Synthetic example" | family=drawn]]
In the synthetic estate, currency moved most, from forty to eighty-six per cent, simply because closing a job now asked the question.

## 7. Close

[[CW chapter_wipe | id=S43 | chapter=7 | text="Close" | hold=0.6 | sfx=whoosh | family=transition]]
[[T02 presenter | id=S44 | slot=[ADA ON SCREEN] | text="Recap" | motion="recap card: five takeaways tick in" | beats=1.5;3.0;4.5;6.0 | family=drawn]]
**ADA:** So: measure trust with four numbers and a sample walk. Decide detail by asset type, and follow the certificate. One classification list, one source per class. An attribute matrix, with dated condition grades. And make replacement on site update the register on site.
[[T07 comparison | id=S45 | text="Next: three layers, one control total" | cols="Library; Schedules; Generated work" | rows="What; Which assets; What's due" | motion="teaser: three stacked layers slide apart" | beats=2.0 | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
Next time: planned maintenance in three layers, and why a hundred per cent compliance can hide a thirty-three day gap.
[[PH photo | id=S46 | text="Independent of MRI Software" | photo="Full-bleed: soft-focus city skyline at blue hour, no logos or legible signage" | kw="city skyline blue hour bokeh; skyline dusk soft focus" | src="Pexels or Unsplash" | motion="slow drift; small text block bottom left, no logos" | beats=3.5;7.0 | fallback="drawn line-art illustration of: Independent of MRI Software" | family=photo]]
MRI Evolution is a product of MRI Software. Sky Tecks is independent and not affiliated with MRI Software. Examples are synthetic, and nothing here is professional advice.
[[EC end_card | id=S47 | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | contact="info@scaitechs.com" | pointers="Article with the attribute matrix and checks: scaitechs.com; Playlist: MRI Evolution Deep Dives" | disclaimer="General information only. Examples are synthetic. Validate with MRI Software documentation and your own testing. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice. MRI Evolution is a product of MRI Software; SCAITECHS LTD is not affiliated with MRI Software." | ai_notice="Ada is an AI-generated presenter. The voice is synthetic." | motion="elements slide in staggered; music rises" | family=transition]]
**ADA:** Thanks for watching.

---

## Data payloads (YAML, keyed by scene id)

```yaml
data:
  S02:
    counters: [{label: "Ghost visits a year", value: 112}, {label: "Cost at £85 a visit", value: "£9,520"}]
  S07:
    bars:
      - {label: "Fully accurate register", value: 15}
      - {label: "No register at all (about 1 in 10)", value: 10}
      - {label: "Don't update or don't know how often", value: 38}
    source: "SFG20 State of FM 2026 report"
  S11:
    sample: {walked: 40, as_recorded: 34, missing: 3, wrong_room: 3, accuracy: "34/40 = 85%"}
  S32:
    rows_surveyed: 386
    issues: {unknown_location: 7, of_which_new_roof_plant_room: 3, duplicate_barcode: 4, of_which_same_asset_twice: 3, of_which_old_label_reused: 1, classification: 11, statutory_missing_serial_or_date: 12}
    ready_after_fixes: 383
    note: "3 rows removed as true duplicates; 386 - 3 = 383 loaded"
  S40:
    series: [112, 64, 31, 12, 3, 0]
    cost: "112 x £85 = £9,520 a year"
  S41:
    code: |
      -- illustrative only
      active assets with no location                     -> 0
      statutory assets with no live PPM                  -> 4
      live PPM on inactive assets                        -> 2
      duplicate barcodes                                 -> 0
      condition grade older than survey cycle (5 years)  -> 37
  S42:
    axes: [Complete, Accurate, Consistent, Current]
    month1: [78, 85, 65, 40]
    month6: [96, 95, 91, 86]
```
