---
title: EVO_Ep04 scene cues v4.0 (Visual Standard v3, new engine) — Planned Maintenance in MRI Evolution: Three Layers, One Control Total
presenter: Ada (AI-generated presenter)
series: MRI Evolution Deep Dives
next: "Case Study: A University Moves Its Planned Maintenance Into MRI Evolution"
format: cue grammar of MAS92_Ep00_SceneCues_v3.1.md; "#### Part n" lines mark narration parts and are skipped by the parser.
clearance: public; all organisations, sites and figures synthetic
---

# Planned Maintenance in MRI Evolution: Three Layers, One Control Total

**Series:** MRI Evolution Deep Dives. **Presenter:** Ada (AI-generated, labelled). **Challenger:** placeholder "Challenger".
**Episode identity:** opening = a calendar with two green ticks 33 days apart and a hidden red gap between them; hero diagram = a three-layer stack (task library → schedules on assets → generated work) that separates and re-joins; signature visual = the monthly load bar chart flattening under a 380-hour ceiling line. Accent: compliance green #2E9E5B on navy. Differs from the university case study: this episode is the mechanics; the case study is the project.

**Visual families (addendum 22 Dec 01:40):** every scene carries family=drawn | photo | slide (chapter wipes and the end card are family=transition). Never more than two scenes in a row from one family; at least 8 photo/B-roll and 6 slide scenes. Photo scenes carry a stock search query (kw=, Pexels/Pixabay/Unsplash, no faces, no logos) and a fallback drawn illustration (fallback=). Slide scenes are version-1-style multi-box slides, animated (slide_style=). Kinetic scenes tagged photo use the kt_plate layout (words over the photo); PiP scenes tagged photo put the presenter card over the photo backdrop — the engine may need a small change to honour family on those kinds (see report).

## 0. Cold open

#### Part 1
[[T01 hook_burst | id=S01 | text="On time. On time. Breach." | broll="Drawn wall calendar, January and February side by side, clean line art" | motion="green tick lands on 13 January, another on 15 February; a red bracket opens between them reading '33 days'" | beats=0.8;1.8;3.0 | sfx=whoosh | family=drawn]]
**ADA:** A monthly safety check, done on the thirteenth of January. The next one, done on the fifteenth of February.
[[T11 pitfall | id=S02 | text="Both on time" | fix="Gap: 33 days. Rule: one month." | motion="two green 'on time' badges; the card shakes and flips to a red 33-day bracket" | beats=1.0;2.5 | sfx=tick | family=drawn]]
Both tasks show as on time. The gap between them was thirty-three days, and the rule says a month.
[[T02 presenter | id=S03 | slot=[ADA ON SCREEN] | lower_third="Ada · AI-generated presenter · SCAITECHS Academy" | text="Ada · AI-generated presenter" | motion="presenter card right; a compliance gauge reads 100% while a red dot pulses behind it" | beats=1.5;3.0 | kw="wall planner maintenance board" | src="Pexels, Pixabay or Unsplash (no faces, no logos)" | layout_hint="presenter PiP over the photo backdrop, Ken Burns 100 to 106%" | fallback="drawn line-art illustration of: Ada · AI-generated presenter" | family=photo]]
I'm Ada, an AI-generated presenter.
[[TS title_slide | id=S04 | text="Planned Maintenance: Three Layers, One Control Total" | series="MRI Evolution Deep Dives" | subtitle="The mechanics that make compliance provable" | motion="title builds in three stacked bands that separate and re-join" | beats=1.5;3.0;4.5;6.0 | family=drawn]]
That's how a schedule can be compliant on paper and breached in reality. Today we take planned maintenance apart into its three layers, and put numbers on each one.

## 0B. The route

[[T14 timeline | id=S05 | text="Today's route" | steps="Three layers; The task library; Schedules on assets; Fixed or shiftable; The control total; Flattening the load" | motion="line draws; six milestones pop" | beats=1.0;2.5;4.0;5.5;7.0;8.5 | family=drawn]]
**ADA:** Six moves, in order. Three layers and how Evolution holds them. The task library. Schedules on assets. Fixed or shiftable dates, and that thirty-three day gap. The control total that proves what was generated. And flattening a year of workload without breaking the rules.

## 1. Three layers, three speeds

[[CW chapter_wipe | id=S06 | chapter=1 | text="Three layers, three speeds" | hold=0.6 | sfx=whoosh | family=transition]]
[[T04 architecture | id=S07 | text="Library → Schedules → Generated work" | motion="three horizontal bands build bottom-up: 'What each asset type needs', 'Which assets get it', 'What is due this period'; each band gets an owner badge and a speed icon (years, months, weeks)" | beats=2.0;4.0;6.0;8.0 | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
**ADA:** Planned maintenance is three different things that change at different speeds. The task library says what a type of asset needs and how often. It moves only when a standard moves, and it belongs to a technical lead. The schedules pin those tasks onto real assets, with a start date and a deliverer. They change when assets come and go, and the CAF-M administrator owns them. The generated work is what's due this period. It turns over every cycle, and it belongs to the planners.
[[KT kinetic | id=S08 | text="One edit, or four hundred." | motion="a single edit in the top band ripples down to 400 schedule cards" | sfx=tick | family=drawn]]
Keep them apart, and a changed standard is one edit.
[[T07 comparison | id=S09 | text="Layers kept apart vs layers mixed" | cols="Kept apart; Mixed" | rows="Standard changes: 1 edit flows down / hundreds of copied edits; Missed copies: none / always some; Evidence: one version per date / who knows" | motion="split screen; on the right, three copies stay amber after the change" | beats=2.0;4.0;6.0 | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
Blend them, and one new rule means editing hundreds of copied schedules by hand. A few copies always slip through, and they don't complain: they keep producing work to last year's rule.
[[PH photo | id=S09b | text="Three owners, three speeds" | photo="Full-bleed: planner's desk with a wall planner and coloured magnets, hands only, nothing legible" | kw="wall planner magnets office; maintenance planning board" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%" | beats=3.5;7.0;10.5;14.0 | fallback="drawn line-art illustration of: Three owners, three speeds" | family=photo]]
So the first job isn't technical. It's agreeing three owners: who signs off the library, who changes schedules, and who issues the work. Write the names down, because every problem later in this video ends with one of them. When something goes wrong, the first question is always which layer it lives in.
[[T05 migration_path | id=S10 | text="How MRI Evolution holds the layers" | steps="Instruction set; PPM on an asset (frequency-based); Dormant tasks; Issued tasks" | motion="each layer slides into its Evolution object; an 'auto issue' clock appears on the last arrow; a padlock on the PPM" | beats=2.0;4.0;6.0;8.0 | family=drawn]]
In Evolution the layers have names. The library is the instruction set, which fills in the code, priority, compliance flag, discipline and estimates when it's selected on a planned task. The schedule is the P P M itself, set on an asset, with a period and a frequency, so six-monthly is period six, frequency monthly. And generated work lives in two states: dormant tasks built ahead for planning, and issued tasks with resources assigned. Auto issue can promote them automatically, a set number of days before they fall due.
[[T11 pitfall | id=S11 | text="Where Evolution bites: the dormant horizon" | fix="Know how many years ahead your contract builds dormant work" | motion="a timeline of dormant tasks extends two years; an edit to a schedule ripples only into future dormant tasks" | beats=3.0;6.0;9.0 | family=drawn]]
Here's where it bites. How far ahead dormant work is built is a contract setting. Edit a schedule, and you need to know which dormant tasks were rebuilt and which weren't. Always count them after a change, not before. In practice, filter dormant tasks by contract and due month, export the totals, and keep them with the change record.

## 2. The task library

[[CW chapter_wipe | id=S12 | chapter=2 | text="The task library" | hold=0.6 | sfx=whoosh | family=transition]]
[[PH photo | id=S13 | text="Written for a competent engineer" | photo="Full-bleed: engineer with a torch reading a gauge on a boiler, close-up of gloved hand and gauge, no face" | kw="engineer reading boiler gauge; maintenance gauge torch" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 107%" | fallback="drawn line-art illustration of: Written for a competent engineer" | family=photo]]
**ADA:** Write instructions for a competent engineer who's never seen this building.
[[T12 code | id=S14 | text="One instruction set (synthetic)" | lang=text | motion="instruction steps type in; statutory steps highlight red; reading fields highlight blue with units" | beats=2.0;4.0;6.0;8.0 | tag="Synthetic example" | family=drawn]]
One action per step, with an expected result. Every reading a number with a unit, in its own field. Safety prerequisites first. Statutory steps marked, with the standard they come from, so an auditor can trace them.
[[T06 matrix | id=S15 | text="A naming standard that sorts" | cols="Discipline; Asset type; Frequency; Variant" | rows="MECH; BOILER-GAS; 12M; STD; ELEC; EMLIGHT; 1M; FUNC; ELEC; EMLIGHT; 12M; DUR3H" | motion="three names assemble from their four parts" | beats=2.0;4.0;6.0 | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
Build each name from four parts: discipline, asset type, frequency and variant. Then the annual gas boiler service and the monthly emergency light test sort and filter the same way in every report.
[[T09 chart | id=S16 | text="Library rationalised: visits 21,800 → 17,900" | motion="waterfall: 21,800 annual visits; minus 2,000 duplicate and ghost schedules; minus 1,900 visits above the standard frequency; lands at 17,900" | beats=2.0;4.0;6.0 | tag="Synthetic example" | family=drawn]]
Then control the variants. Keep one instruction set per asset type and frequency, and hold local notes, like where the key is kept, separately on the asset or location. In one synthetic portfolio, every site had its own slightly edited copies. Rationalising them took annual visits from twenty-one thousand eight hundred to seventeen thousand nine hundred. Two thousand came from duplicate and ghost schedules. The other nineteen hundred were visits done more often than the standard needed, out of habit.
[[T03 pip | id=S17 | pip=Ada | text="One owner applies every update once" | main="an update arrives; an owner reviews it; it flows into one instruction set; schedules follow" | motion="Ada PiP lower right" | beats=2.5;5.0;7.5 | kw="boiler service gauge engineer hands" | src="Pexels, Pixabay or Unsplash (no faces, no logos)" | layout_hint="presenter PiP over the photo backdrop, Ken Burns 100 to 106%" | fallback="drawn line-art illustration of: One owner applies every update once" | family=photo]]
If you use SFG20, it publishes hundreds of updates a year, with a review step before they're applied. Whatever your source, name one owner who decides each update and applies it once, with the date, so you can show which version applied on which day.
[[KT kinetic | id=S17b | text="Readings are evidence." | motion="a reading field fills with 6.2 %; a certificate icon stamps beside it" | sfx=tick | family=drawn]]
A stored reading is evidence. A ticked box is a claim.

## 3. Schedules on assets

#### Part 2
[[CW chapter_wipe | id=S18 | chapter=3 | text="Schedules on assets" | hold=0.6 | sfx=whoosh | family=transition]]
[[T07 comparison | id=S19 | text="On the asset, not the room" | cols="Schedule on the room; Schedule on the asset" | rows="Which boiler was serviced? unknown / Boiler 2; History follows replacement? no / yes; Evidence for audit: weak / strong" | motion="split screen; on the left a room box with three boilers inside and one task; on the right each boiler with its own task" | beats=2.0;4.0;6.0 | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
**ADA:** Hold schedules on the asset, not on the room. A schedule on a room can't say which of three boilers was serviced, and that's the question an auditor asks.
[[KT kinetic | id=S20 | text="Annual is 12 monthly. Always." | motion="'1 yearly' crossed out; '12 monthly' stamps" | sfx=tick | family=drawn]]
Then pick one way to write each frequency.
[[T13 checklist | id=S21 | text="One representation per interval" | items="Weekly: period 1, weekly; Monthly: period 1, monthly; Quarterly: period 3, monthly; Six-monthly: period 6, monthly; Annual: period 12, monthly" | motion="items tick; a '1 yearly' item tries to join and is bounced" | beats=1.5;3.0;4.5;6.0;7.5 | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
Annual is always twelve monthly, never sometimes one yearly. Quarterly is always period three, frequency monthly. If two spellings exist, every count and every report has to know both, and one day one of them won't.
[[PH photo | id=S22 | text="Who really does it?" | photo="Full-bleed: lift engineer's tool bag and harness by an open lift motor room door, no logos, no faces" | kw="lift motor room tools; elevator maintenance bag" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%" | beats=3.5;7.0;10.5 | fallback="drawn line-art illustration of: Who really does it?" | family=photo]]
Then make the deliverer true: your own engineers, a subcontractor or a specialist, under the contract that pays for it. Put a named resource on the schedule only if the same one always does the job. If it varies, choose the resource when the work is issued.
[[T15 challenger | id=S22b | who=CHALLENGER | text="What about gutters? There's no asset." | motion="card slides in from the left; music dips" | family=drawn]]
**CHALLENGER:** And work that has no asset, like clearing the gutters on a block?
[[T03 pip | id=S22c | pip=Ada | text="Location tasks, not fake assets" | main="a fake asset called 'Gutters' is crossed out; the task attaches to the roof location instead" | motion="Ada PiP lower right" | beats=2.5;5.0;7.5 | kw="calendar planning desk" | src="Pexels, Pixabay or Unsplash (no faces, no logos)" | layout_hint="presenter PiP over the photo backdrop, Ken Burns 100 to 106%" | fallback="drawn line-art illustration of: Location tasks, not fake assets" | family=photo]]
**ADA:** Then schedule it against the location, as a location task. Don't invent an asset called gutters to hang it on. Fake assets pollute the register, inflate the asset counts, and turn up in lifecycle reports as kit that needs replacing.
[[T04 architecture | id=S23 | text="Lock statutory schedules" | motion="statutory schedule cards get padlocks; an unlock request shows who, when and why, then writes a log line" | beats=2.0;4.0;6.0 | family=drawn]]
And lock the statutory schedules. Nobody should be able to edit, cancel or downgrade a target, task or schedule without a named approval. Keep a line in a log for every unlock: who, when and why.

## 4. Fixed or shiftable

[[CW chapter_wipe | id=S24 | chapter=4 | text="Fixed or shiftable" | hold=0.6 | sfx=whoosh | family=transition]]
[[T10 timeline | id=S25 | text="Fixed pattern" | steps="Due 15 Jan; Done 13 Jan; Next due 15 Feb; Gap 33 days" | motion="timeline with due markers on the 15th; the done marker lands on the 13th; the next stays on the 15th; a red bracket measures 33 days" | beats=2.0;4.0;6.0 | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
**ADA:** Back to the opening. With a fixed pattern, the next due date doesn't move when work is done early or late. Done on the thirteenth of January, next due on the fifteenth of February: a thirty-three day gap, and both tasks show as on time.
[[T05 migration_path | id=S26 | text="Shiftable PPM" | steps="Due 15 Jan; Done 13 Jan; Next due 13 Feb; Gap one month" | motion="same timeline; the next due marker slides back to the 13th, following the actual completion" | beats=2.0;4.0;6.0 | family=drawn]]
Make it shiftable, and Evolution counts the next date from when the work was actually done. Thirteenth of January done, thirteenth of February due. Do each test by its due date, and the gap never exceeds a month. A late test still breaks the limit.
[[T15 challenger | id=S27 | who=CHALLENGER | text="Why not make everything shiftable?" | motion="card slides in from the right; music dips" | family=drawn]]
**CHALLENGER:** Then why not make everything shiftable?
[[T09 chart | id=S28 | text="Drift: shiftable done late, every time" | motion="twelve monthly dots; each lands four days late; the series slides right across the year until the last falls into the next January" | beats=2.0;4.0;6.0 | tag="Synthetic example" | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
**ADA:** No, because of drift. If a shiftable task is done four days late every month, the whole series slides later and later, and a regime that's judged against calendar windows, like a quarterly inspection that must fall in each quarter, ends up missing one.
[[T03 pip | id=S29 | pip=Ada | text="Decide per regime. Write it on the instruction set." | main="two regime cards: 'maximum interval' → shiftable; 'calendar window' → fixed" | motion="Ada PiP lower left" | beats=3.0;6.0 | family=drawn]]
[[PH photo | id=S29b | text="Read the rule's own words" | photo="Full-bleed: printed regulation document with a highlighter pen, text blurred" | kw="document highlighter regulation; reading compliance document" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 107%" | beats=3.5;7.0;10.5;14.0;17.5;21.0;24.5 | fallback="drawn line-art illustration of: Read the rule's own words" | family=photo]]
The wording of the rule tells you which one you need. Not more than a month between tests is a maximum interval. Once in every quarter is a calendar window. So decide per regime. A monthly emergency lighting function test is usually read as a maximum interval, so shiftable suits it. An inspection that must happen once in each calendar quarter suits fixed. Your competent person's reading of the rule wins. Where the rule is a maximum interval, shiftable protects you. Where the rule is a calendar window, fixed does. Write the choice on the instruction set, and test it on one family of assets before rolling it out.

## 5. The control total

[[CW chapter_wipe | id=S30 | chapter=5 | text="The control total" | hold=0.6 | sfx=whoosh | family=transition]]
[[T06 matrix | id=S31 | text="What the schedules should produce (synthetic building)" | cols="Assets; Frequency; Tasks a year" | rows="4 boilers; annual; 4; 6 air handling units; quarterly; 24; 20 emergency lights; monthly + annual; 260; Fire alarm; weekly; 52; 30 mixing valves; six-monthly; 60" | motion="rows build; the right column sums at the bottom to 400" | beats=2.0;4.0;6.0;8.0 | tag="Synthetic example" | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
**ADA:** Now the bottom layer, the one everybody looks at. Before anything is generated, work out what should be. Take a synthetic building. Four boilers serviced once a year: four tasks. Six air handling units every quarter: twenty-four. Twenty emergency lights, monthly tests plus an annual duration test, is two hundred and sixty. A weekly fire alarm test is fifty-two. Thirty mixing valves, six-monthly, is sixty. Four hundred a year.
[[T08 metric | id=S32 | text="Expected 800 dormant · counted 752" | motion="two counters: expected 800 (two years ahead), counted 752; difference −48 turns amber" | beats=1.5;3.0;4.5 | tag="Synthetic example" | family=drawn]]
With dormant work built two years ahead, the system should hold about eight hundred. Count them straight after loading. Here the count is seven hundred and fifty-two: forty-eight short.
[[KT kinetic | id=S33 | text="48 short = 24 a year." | motion="−48 splits into two years of −24" | sfx=tick | kw="lift motor room tools" | src="Pexels, Pixabay or Unsplash (no faces, no logos)" | layout_hint="kt_plate: words over the photo, Ken Burns 100 to 106%" | fallback="drawn line-art illustration of: 48 short = 24 a year." | family=photo]]
That's twenty-four a year.
[[T03 pip | id=S33b | pip=Ada | text="Which line is twenty-four?" | main="the control-total table returns; the AHU row (24) highlights" | motion="Ada PiP lower left" | beats=2.0;4.0 | family=drawn]]
Which line is twenty-four? Look for the asset type whose expected count matches the gap. If the count is high instead, look for copies: two schedules for the same asset and frequency.
[[T12 code | id=S34 | text="Work the gap back (illustrative)" | lang=sql | motion="query groups dormant tasks by asset type; the air handling unit row shows 0 against an expected 48" | label="Illustrative; table names vary by release" | beats=2.0;4.0;6.0 | family=drawn]]
The air handling units. One quarterly schedule never made it onto the units, and the dormant layer found it, months before an engineer would have.
[[T13 checklist | id=S35 | text="The monthly generation check" | items="Count due by site and discipline; Compare with last month and last year; Tolerance: ±10%; Exceptions: inactive assets, statutory with no PPM, duplicates; Issue, then record the explanation" | motion="items tick; a filed record stamps at the end" | beats=2.0;4.0;6.0;8.0 | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
Then repeat it every month. Total the work due, per site and per trade. Hold it against last month and the same month last year; anything more than ten per cent out needs a reason. Look for the usual suspects: tasks on inactive assets, statutory assets with nothing scheduled, and duplicates. Write the reason down before you issue. Auditors ask to see exactly that note.
[[T09 chart | id=S36 | text="372 due vs usual 310 (synthetic)" | motion="bar for this month at 372 rises above a tolerance band around 310; a 62-task slice labelled 'bulk copy duplicated emergency lighting' turns red" | beats=2.0;4.0 | tag="Synthetic example" | family=drawn]]
One synthetic site normally has about three hundred and ten tasks due a month. This month it had three hundred and seventy-two, twenty per cent over. Someone's bulk copy had cloned sixty-two emergency lighting tests. The count stopped sixty-two wasted visits before anyone drove anywhere.
[[KT kinetic | id=S36b | text="Count. Compare. Explain." | motion="three words stamp in sequence" | sfx=tick | family=drawn]]
Count, compare, explain. Every month, before issuing.

## 6. Flattening the load

#### Part 3
[[CW chapter_wipe | id=S37 | chapter=6 | text="Flattening the load" | hold=0.6 | sfx=whoosh | family=transition]]
[[PH broll | id=S37b | text="Every year has a shape" | broll="Full-bleed: time-lapse of a depot car park filling with vans in the morning, no plates, no logos" | kw="van depot timelapse morning; vehicles parking timelapse" | src="Pexels or Pixabay video" | motion="slow push-in" | beats=3.5;7.0 | fallback="drawn line-art illustration of: Every year has a shape" | family=photo]]
**ADA:** Every maintenance year has a shape, and it's usually an accident. Schedules start when contracts start, and contracts love January and April.
[[T09 chart | id=S38 | text="Planned hours by month, before (synthetic)" | motion="twelve bars: January 690, February 310, March 300, April 520, May to December 340 each; a capacity line at 400 and a planning ceiling at 380" | beats=2.0;4.0;6.0 | tag="Synthetic example" | family=drawn]]
Here's a synthetic team. It has four hundred planned hours a month, and plans to ninety-five per cent of that, a ceiling of three hundred and eighty. The year's planned work is four thousand five hundred and forty hours. But January carries six hundred and ninety, and April five hundred and twenty, because that's when most contracts happened to start.
[[KT kinetic | id=S39 | text="Same hours. Different shape." | motion="bars wobble, total badge 4,540 h stays fixed" | sfx=tick | kw="facilities engineer plant room pipes" | src="Pexels, Pixabay or Unsplash (no faces, no logos)" | layout_hint="kt_plate: words over the photo, Ken Burns 100 to 106%" | fallback="drawn line-art illustration of: Same hours. Different shape." | family=photo]]
The total doesn't need to change. Only the shape does.
[[T05 migration_path | id=S40 | text="Moving hours (non-statutory first)" | steps="January sheds 310 h: 70 to Feb, 80 to Mar, 20 to each of May-Dec; April sheds 140 h: 20 to each of May-Nov" | motion="hour blocks lift off the January and April bars and drop into later months" | beats=2.0;4.0;6.0;8.0 | family=drawn]]
Choose which work moves by building or by route, never at random, so an engineer still visits each building once a month instead of three times. January sheds three hundred and ten hours: seventy to February, eighty to March, and twenty to each month from May to December. April sheds a hundred and forty: twenty to each month from May to November.
[[T09 chart | id=S41 | text="After: every month at or under 380 h" | motion="bars settle: January to November at 380, December at 360; ceiling line glows green; total badge still 4,540 h" | beats=2.0;4.0 | tag="Synthetic example" | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
Every month now sits at three hundred and eighty hours or below.
[[T08 metric | id=S41b | text="4,540 ÷ 4,800 = 94.6%" | motion="two counters divide into a percentage chip; it settles under the 95% line" | beats=2.0 | family=drawn]]

That's about ninety-five per cent of capacity across the year, with a little room left in December for the unexpected. December lands at three hundred and sixty. And the total is still four thousand five hundred and forty.
[[T12 code | id=S41c | text="Dormant hours by month (illustrative)" | lang=sql | motion="query sums dormant task hours by due month; twelve results line up under the plan values and tick" | label="Illustrative; names vary by release" | beats=2.5;5.0;7.5;10.0 | family=drawn]]
Then check it where it counts: in the dormant layer, month by month, before the next issue run. If the dormant hours don't match the plan, a schedule didn't take the change.
[[T11 pitfall | id=S42 | text="Pitfall: moving a statutory task out of its window" | fix="Move non-statutory work first; statutory only within its legal window" | motion="a red statutory block tries to slide two months and bounces off a window edge" | beats=3.0;6.0 | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
In Evolution you move the work by changing the start month or the last issued date on the schedules. Move non-statutory work first. A statutory task only moves inside its legal window, and only before its next generation run, with the change logged. And remember that work already issued won't move when you change the schedule; only future dormant work follows.
[[PH photo | id=S43 | text="Subcontractors price peaks" | photo="Full-bleed: small group of technicians' vans parked at dawn outside a depot, no logos, no plates" | kw="service vans depot dawn; work vans parked morning" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%" | beats=3.5;7.0;10.5 | fallback="drawn line-art illustration of: Subcontractors price peaks" | family=photo]]
A flat year matters beyond the planners. Specialist subcontractors staff for their busiest month and charge for it in the quiet ones.
[[T09 chart | id=SR1 | text="Estimated vs actual minutes per test (synthetic)" | motion="chart_duo: emergency light monthly test, estimate 5 min vs actual 12 min; the gap bar fills red; a counter beside it climbs to 28 hours a year, then to 1,120 hours across 40 buildings" | beats=2.0;4.0;6.0;8.0 | tag="Synthetic example" | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
**ADA:** One more check before you trust any of those hours: are the estimates true? Every hour in that plan comes from the time estimate on an instruction set, so this is layer one again. Take the building from the control total, with twenty emergency lights: two hundred and forty monthly tests a year. Each test was estimated at five minutes. Completed jobs said twelve, because the engineer has to find the key, reach the fitting and log the result. That's twenty-eight hours a year in one building. Across a team's forty buildings, more than a thousand hours, against a year that only had two hundred and sixty hours of room.
[[KT kinetic | id=SR2 | text="Calibrate before you flatten." | motion="kt_stack: a ruler slides under the load chart; the bars jump up to their real height" | beats=1.2 | sfx=tick | family=drawn]]
**ADA:** So calibrate before you flatten.
[[T03 pip | id=SR3 | pip=Ada | text="Estimate vs median actual, top ten task types" | main="a table of ten task types: estimate, median actual, difference; rows over 20% turn amber and get a 'fix in layer one' tag" | motion="Ada PiP lower left" | beats=2.5;5.0;7.5 | kw="boiler service gauge engineer hands" | src="Pexels, Pixabay or Unsplash (no faces, no logos)" | layout_hint="presenter PiP over the photo backdrop, Ken Burns 100 to 106%" | fallback="drawn line-art illustration of: Estimate vs median actual, top ten task types" | family=photo]]
**ADA:** Take the ten task types with the most planned hours, compare each estimate with the median actual time from three months of completed jobs, and correct the instruction set wherever they differ by more than about a fifth. Then rerun the load. A ceiling means nothing if the hours underneath it are wishes.

## 7. Close

[[CW chapter_wipe | id=S44 | chapter=7 | text="Close" | hold=0.6 | sfx=whoosh | family=transition]]
[[T02 presenter | id=S45 | slot=[ADA ON SCREEN] | text="Recap" | motion="recap card: five takeaways tick in" | beats=1.5;3.0;4.5;6.0 | family=drawn]]
**ADA:** So: three layers, kept apart, with an owner each. Schedules on assets, one spelling per frequency, statutory ones locked. Fixed or shiftable, decided per regime. A control total before generation, and a count every month. And a year flattened under the ceiling, without moving a statutory task out of its window.
[[T08 metric | id=S46 | text="Next: 6,800 rows → 4,950 assets" | motion="teaser counter drops from 6,800 to 4,950 with a waterfall flicker" | beats=2.0 | family=drawn]]
Next time, all of this meets a real project shape: a synthetic university, six thousand eight hundred spreadsheet rows, and the colour fill that almost lost every statutory flag.
[[PH photo | id=S47 | text="Independent of MRI Software" | photo="Full-bleed: soft-focus campus clock tower at dusk, no signage" | kw="clock tower dusk soft focus; campus tower evening" | src="Pexels or Unsplash" | motion="slow drift; small text block bottom left, no logos" | beats=3.5;7.0;10.5 | fallback="drawn line-art illustration of: Independent of MRI Software" | family=photo]]
MRI Evolution is a product of MRI Software. Sky Tecks is independent and not affiliated with MRI Software. Examples are synthetic, and nothing here is professional or legal advice.
[[EC end_card | id=S48 | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | contact="info@scaitechs.com" | pointers="Article with the control total and load tables: scaitechs.com; Playlist: MRI Evolution Deep Dives" | disclaimer="General information only. Examples are synthetic. Confirm statutory requirements with competent persons. Validate with MRI Software documentation and your own testing. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice. MRI Evolution is a product of MRI Software; SCAITECHS LTD is not affiliated with MRI Software." | ai_notice="Ada is an AI-generated presenter. The voice is synthetic." | motion="elements slide in staggered; music rises" | family=transition]]
**ADA:** Thanks for watching.

---

## Data payloads (YAML, keyed by scene id)

```yaml
data:
  S14:
    code: |
      MECH-BOILER-GAS-12M-STD   Annual service, gas boiler
      01  Isolate and lock off (SAFETY)
      02  Inspect flue and terminal (STATUTORY: Gas Safety)      expected: no defects
      03  Record CO2 %              [reading, %]                  expected: per manufacturer
      04  Record flow temperature   [reading, °C]
      05  Test safety devices       (STATUTORY)                   expected: operate
  S16:
    waterfall: [{label: "Annual visits before", value: 21800}, {label: "Duplicate and ghost schedules", value: -2000}, {label: "Visits above standard frequency", value: -1900}, {label: "After", value: 17900}]
  S31:
    rows:
      - {assets: "4 boilers", frequency: "annual", tasks: 4}
      - {assets: "6 AHUs", frequency: "quarterly", tasks: 24}
      - {assets: "20 emergency lights", frequency: "monthly + annual duration", tasks: 260}
      - {assets: "Fire alarm", frequency: "weekly", tasks: 52}
      - {assets: "30 mixing valves", frequency: "six-monthly", tasks: 60}
    total: 400
  S32:
    expected_dormant_2y: 800
    counted: 752
    difference: -48
    explanation: "AHU quarterly schedule missing: 6 x 4 x 2 = 48"
  S36:
    usual: 310
    this_month: 372
    over: "62 = 20%"
  S38:
    months: [Jan, Feb, Mar, Apr, May, Jun, Jul, Aug, Sep, Oct, Nov, Dec]
    before: [690, 310, 300, 520, 340, 340, 340, 340, 340, 340, 340, 340]
    capacity: 400
    ceiling_95pct: 380
    total: 4540
  S41:
    after: [380, 380, 380, 380, 380, 380, 380, 380, 380, 380, 380, 360]
    total: 4540
    moves: "Jan -310 (Feb +70, Mar +80, May-Dec +20 each = 160); Apr -140 (May-Nov +20 each)"
    check: "380 x 11 + 360 = 4,540; 4,540 / 4,800 = 94.6% of capacity"
```
