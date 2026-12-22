---
title: EVO_Ep02 scene cues v4.0 (Visual Standard v3, new engine) — A Location Hierarchy in MRI Evolution That Survives Re-Tender
presenter: Ada (AI-generated presenter)
series: MRI Evolution Deep Dives
next: "An Asset Register You Can Prove"
format: cue grammar of MAS92_Ep00_SceneCues_v3.1.md; "#### Part n" lines mark narration parts and are skipped by the parser.
clearance: public; all organisations, sites and figures synthetic
---

# A Location Hierarchy in MRI Evolution That Survives Re-Tender

**Series:** MRI Evolution Deep Dives. **Presenter:** Ada (AI-generated, labelled). **Challenger:** placeholder "Challenger" (voice not chosen).
**Episode identity:** opening = four "ground floor" labels stamping onto one floor plan; hero diagram = a growing location tree (Site → Building → Floor → Location → Asset) coded with ISO 19650 floor codes, which snaps when a contract box is used as its root; signature visual = a caller's sentence turning word by word into a coded record. Accent: architectural blue-green #2A9D8F on navy; floor plans drawn as clean line art. No construction-site B-roll.

**Visual families (addendum 22 Dec 01:40):** every scene carries family=drawn | photo | slide (chapter wipes and the end card are family=transition). Never more than two scenes in a row from one family; at least 8 photo/B-roll and 6 slide scenes. Photo scenes carry a stock search query (kw=, Pexels/Pixabay/Unsplash, no faces, no logos) and a fallback drawn illustration (fallback=). Slide scenes are version-1-style multi-box slides, animated (slide_style=). Kinetic scenes tagged photo use the kt_plate layout (words over the photo); PiP scenes tagged photo put the presenter card over the photo backdrop — the engine may need a small change to honour family on those kinds (see report).

## 0. Cold open

#### Part 1
[[T01 hook_burst | id=S01 | text="Four ground floors" | broll="Drawn floor plan of a three-storey teaching block, top-down, line art" | motion="plan pushes in; four labels stamp onto the same floor one after another: 'Ground', 'GF', 'Level 0', '00'" | beats=0.8;1.6;2.4;3.2 | sfx=whoosh | family=drawn]]
**ADA:** One campus, one report, and four ground floors. Ground. G F. Level zero. Double zero.
[[KT kinetic | id=S02 | text="Four labels. One floor." | motion="kt_stack: four labels collapse into one '00' tile; the floor total bar joins up" | beats=1.2 | sfx=tick | kw="campus floor plan corridor signage; building floor sign ground floor" | src="Pexels or Pixabay" | layout_hint="kt_plate: words over the photo, Ken Burns 100 to 105%" | fallback="drawn line-art illustration of the same words" | family=photo]]
Each one is real in the data, and the floor totals never add up.
[[T02 presenter | id=S03 | slot=[ADA ON SCREEN] | lower_third="Ada · AI-generated presenter · SCAITECHS Academy" | text="Ada · AI-generated presenter" | motion="presenter card centre, then shrinks to a lower-right PiP" | beats=1.5;3.0 | family=drawn]]
I'm Ada, an AI-generated presenter.
[[PH photo | id=S04 | text="Where things are decides every report" | photo="Full-bleed: campus walkway between teaching buildings, early morning, no people" | kw="university campus buildings walkway morning; campus aerial empty" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%; calls, PPM, costs, certificates and sensor icons hang from one location pin" | beats=1.5;3.0;4.5 | fallback="drawn line-art illustration of: a location pin with five icons hanging from it" | family=photo]]
Almost everything in a CAF-M system hangs off one list: where things are. Calls, planned maintenance, costs, certificates, sensor readings and client reports all group by it. If that list is wrong, every report carries the same quiet error, and no dashboard can fix it.

## 0B. The route

[[TS title_slide | id=S05 | text="A Location Hierarchy That Survives Re-Tender" | series="MRI Evolution Deep Dives" | subtitle="Design it once, from the way people talk" | motion="title draws as a tree, words hanging from branches" | steps="The standard already written; Three tests for a level; One coding standard; A caller's sentence; Built for change; Monthly checks" | layout_hint="title_roadmap: title settles to the top, then the route items drop in one by one on the spoken word" | beats=1.0;2.5;4.0;5.5;7.0;8.5 | family=drawn]]
**ADA:** Here's the plan. The hierarchy the UK government has already published. Three tests that decide every level. One coding standard, built live. A caller's sentence turned into a record. A design that survives a re-tender. And six checks to run every month.

## 1. The hierarchy that's already written

[[CW chapter_wipe | id=S06 | chapter=1 | text="The hierarchy that's already written" | hold=0.6 | sfx=whoosh | family=transition]]
[[T04 architecture | id=S07 | text="Site → Building → Floor → Space → Asset" | motion="tree grows top-down: one site node; three buildings; floors under one building; spaces under one floor; asset icons under a plant room; each level labelled as it appears" | beats=1.5;3.0;4.5;6.0;7.5 | family=drawn]]
**ADA:** You don't have to invent a hierarchy. The UK government's facilities management standard for asset data, written for an estate of more than three hundred thousand public properties, sets out five levels: site, building, floor, space, and the asset itself.
[[T06 matrix | id=S08 | text="Floor codes (ISO 19650 convention)" | cols="Code; Meaning" | rows="00 to 09: ground to ninth floor; B1 to B3: below ground; M1, M2: mezzanines; RF, RS: roof; EE, ES: external; WB, WS: whole building, whole site" | motion="legend card builds row by row; '00' glows" | beats=1.5;3.0;4.5;6.0 | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
It also fixes floor codes, following the ISO nineteen six fifty convention. Double zero is the ground floor, zero one to zero nine go up, B one to B three go down, M one is a mezzanine, R F is the roof, and there are codes for external areas, the whole building and the whole site. Four ground floors become one: double zero.
[[T11 pitfall | id=S08b | text="Pitfall: a plant room recorded as an asset" | fix="Fix: spaces are places, assets are things you maintain" | motion="plant room icon sits in the asset list and shakes; it flips into the location tree, with its boilers hanging beneath it" | beats=3.0;6.0;9.0 | family=drawn]]
The same standard classifies spaces with the Uniclass tables, which gives you a ready-made list of space types instead of a list someone typed in a hurry. And it draws a clear line: a space is a place, an asset is a thing you maintain. Model a plant room as an asset and you'll never get its contents right.
[[PH photo | id=S09 | text="Built from buildings, floors and locations" | photo="Full-bleed: modern campus buildings from a footpath, early morning, no people close up, no signage legible" | kw="university campus buildings morning; college campus path" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 107%; three translucent level labels float over three buildings" | beats=3.5;7.0;10.5;14.0 | fallback="drawn line-art illustration of: Built from buildings, floors and locations" | family=photo]]
MRI Evolution's own building blocks map onto that neatly. Buildings belong to sites, and a building can be a whole building or a wing with its own address. Floors sit under buildings. Locations sit on floors, each with a number, a description and a location type.
[[T11 pitfall | id=S10 | text="Where Evolution bites: the contract link" | fix="Check: every building associated with its contract before go-live" | motion="building tile greys out with a 'cannot log' badge; a contract link snaps on and it turns blue" | beats=3.0;6.0;9.0 | family=drawn]]
And here's where Evolution can bite you. In the builds we've worked with, a building has to be associated with a contract before anyone can log work against it. Load a new building, forget the association, and the helpdesk simply can't find it on Monday. Check that behaviour on your own release, and put the association on the go-live checklist.

## 2. Three tests for every level

[[CW chapter_wipe | id=S11 | chapter=2 | text="Three tests for every level" | hold=0.6 | sfx=whoosh | family=transition]]
[[KT kinetic | id=S12 | text="Level, or attribute?" | motion="a proposed level card wobbles between two slots: 'level' and 'attribute'" | sfx=tick | family=drawn]]
**ADA:** Before you add any level, ask whether it should be a level at all.
[[T13 checklist | id=S13 | text="Three tests" | items="Would a caller choose it when logging?; Would anyone group a report by it?; Is one named person keeping it right?" | motion="three tests tick as spoken; a fourth line types: 'Any no? Make it an attribute.'" | beats=2.0;4.5;7.0;9.0 | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
Three tests. First: when someone logs a job, do they ever pick it? Second: does any report total by it? Third: who, by name, keeps it right? Fail any one, and it becomes a field on the record instead of a branch in the tree.
[[T07 comparison | id=S14 | text="Two estates, two shapes" | cols="Store estate; Campus" | rows="Callers say: 'the stockroom' / 'room two-oh-seven'; Locations per building: 4 to 6 / 100 or more; Floors needed: rarely / always" | motion="split screen: a flat shop plan with four zones vs a tall teaching block with numbered rooms" | beats=2.0;4.0;6.0 | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
That's why two estates end up with different shapes. A store estate where callers say the stockroom or the roof may need only four to six locations per building: sales floor, stockroom, plant, roof. On a campus, people give room numbers and floors, so the tree needs both.
[[PH photo | id=S14b | text="Wing, zone, department?" | photo="Full-bleed: long hospital-style corridor with wayfinding colour bands on the floor, no signage legible, no people" | kw="corridor floor colour bands; building corridor wayfinding" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%; three candidate labels float in: wing, zone, department" | beats=3.5;7.0;10.5;14.0;17.5;21.0;24.5 | fallback="drawn line-art illustration of: Wing, zone, department?" | family=photo]]
Try the tests on three candidates. A wing with its own entrance passes all three, so it can be a building. A heating zone fails the first test, because no caller has ever said zone four, so it's an attribute on the location. A department fails the third, because departments move every year, so it lives on a lookup table that reports can join to.
[[T15 challenger | id=S15 | who=CHALLENGER | text="Why not add a region level above sites?" | motion="question card slides in; music dips" | family=drawn]]
**CHALLENGER:** Our managers want regions. Why not add a region level above the sites?
[[T03 pip | id=S16 | pip=Ada | text="Regions change. Sites don't." | main="region boundaries redraw on a map while site dots stay still" | motion="Ada PiP lower right; boundary lines move twice" | beats=2.5;5.0;7.5 | kw="floor plan drawing desk" | src="Pexels, Pixabay or Unsplash (no faces, no logos)" | layout_hint="presenter PiP over the photo backdrop, Ken Burns 100 to 106%" | fallback="drawn line-art illustration of: Regions change. Sites don't." | family=photo]]
**ADA:** Run the three tests. A caller never picks a region, and regions get redrawn every time the management team changes. Report by region using an attribute or a lookup table you can change in a minute. Whether your release supports levels above site is one to confirm, but even where it does, ask whether it passes the tests.

## 3. One coding standard, built live

[[CW chapter_wipe | id=S17 | chapter=3 | text="One coding standard, built live" | hold=0.6 | sfx=whoosh | family=transition]]
[[T12 code | id=S18 | text="Coding standard (synthetic)" | lang=text | motion="code builds piece by piece: site 'NCL', building 'NCL-B03', external 'NCL-X01', floor '01', location '01-012'; each segment highlights as named" | beats=2.0;4.0;6.0;8.0;10.0 | tag="Synthetic example" | family=drawn]]
**ADA:** The most valuable document in a hierarchy project is one page long: the coding standard. Let's build one for a synthetic college. The site gets three letters: N C L. Buildings take the site code, a B and two digits, which gives N C L B zero three for the Library block. External areas get their own X numbers. Floors from the standard list only. Then each location is the floor plus a three-digit sequence: zero one, zero one two. P for plant rooms and R for risers keep them easy to filter.
[[KT kinetic | id=S19 | text="Codes for joins. Names for humans." | motion="two columns: codes slide into a join icon; names slide into a speech bubble" | sfx=tick | family=drawn]]
Three rules make it last. Codes for joins, names for humans.
[[T06 matrix | id=S20 | text="Three rules" | cols="Rule; Why" | rows="No meaning that can change; Contracts, clients and departments move; Fixed width; Sorts correctly everywhere; Never key a report on a name; Names get edited" | motion="rows build; a 'contract' token tries to enter a code and bounces off" | beats=2.0;4.0;6.0 | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
Never put anything that can change inside a code: no contract, no client, no department. Keep codes fixed width, so they sort the same in every export. And never join a report on a name, because somebody will edit it.
[[T09 chart | id=S21 | text="Floor list first: 214 duplicates gone (synthetic)" | motion="bar of 1,960 locations; a 214 slice labelled 'same room, different floor label' turns amber, then merges away; bar settles at 1,746" | beats=2.0;4.0;6.0 | tag="Synthetic example" | family=drawn]]
[[KT kinetic | id=S20b | text="Four labels. One code: 00." | motion="four labels collapse into one code" | sfx=tick | kw="building wayfinding corridor" | src="Pexels, Pixabay or Unsplash (no faces, no logos)" | layout_hint="kt_plate: words over the photo, Ken Burns 100 to 106%" | fallback="drawn line-art illustration of: Four labels. One code: 00." | family=photo]]
So the floor list goes in first.
[[T05 migration_path | id=S20c | text="Old label → standard code" | steps="Ground, GF, Level 0 → 00; First, L1 → 01; Basement, LG → B1; Roof → RF" | motion="mapping lanes draw; labels slide along into codes" | beats=2.0;4.0;6.0 | family=drawn]]
In the synthetic college, three old spreadsheets had produced one thousand nine hundred and sixty locations. Once every floor label was mapped to the standard list, two hundred and fourteen turned out to be the same room under a different floor name. The clean register had one thousand seven hundred and forty-six.
[[PH photo | id=S22 | text="A validation rule, not a reminder" | photo="Full-bleed: close-up of a laptop keyboard and a printed floor plan with coloured pen marks, no screen content" | kw="floor plan pen laptop; architect plan desk" | src="Pexels or Unsplash" | motion="slow pan; a small 'only 00-09, B1-B3, M1, RF' badge stamps on" | beats=3.5;7.0;10.5 | fallback="drawn line-art illustration of: A validation rule, not a reminder" | family=photo]]
Every old label is mapped to its standard code. Then make the list a rule, not a reminder. If the import or the screen only accepts codes from the list, the fourth ground floor can never come back. 
[[T03 pip | id=S22b | pip=Ada | text="Keep the old label searchable" | main="search box: typing 'level 0' returns rooms on floor 00" | motion="Ada PiP lower right" | beats=2.5;5.0 | family=drawn]]
Keep the old labels too, in a field of their own, so engineers who still say level zero can search for it.

## 4. A caller's sentence becomes a record

#### Part 2
[[CW chapter_wipe | id=S23 | chapter=4 | text="A caller's sentence becomes a record" | hold=0.6 | sfx=whoosh | family=transition]]
[[T10 timeline | id=S24 | text="From words to record" | steps="'the Library' → NCL-B03; 'upstairs' → 01; 'the gents' → type WC; One match: 01-012 WC Male 1" | motion="the caller's sentence appears as a speech bubble; each phrase lifts out and lands on its field; the record card assembles" | beats=2.0;4.0;6.0;8.0 | tag="Synthetic example" | family=drawn]]
**ADA:** Here's the test of all that work. The phone rings. The hand dryer in the gents next to the reading room, upstairs in the Library, is sparking. The operator chooses the Library block, floor zero one, type W C, and the list shrinks to a single room: zero one, zero one two, W C Male one. Nobody types free text, nobody guesses, and the repair cost lands on the right room.
[[PH broll | id=S25 | text="'The car park barrier is stuck'" | broll="Full-bleed: car park entry barrier arm raising slowly, overcast day, no plates or signage" | kw="car park barrier arm; parking gate barrier" | src="Pexels or Pixabay video" | motion="slow push-in; tag 'NCL-X01 · Main Gate Barrier' slides on" | beats=3.5;7.0;10.5 | fallback="drawn line-art illustration of: 'The car park barrier is stuck'" | family=photo]]
Ten minutes later: the barrier at the main gate won't lift. It's outdoors, but it still has a home, because each site has one external building with its own locations. Main Gate Barrier comes up on the first search.
[[KT kinetic | id=S26 | text="Function first. Then an identifier." | motion="'WC Male 1' builds left to right; a crossed-out 'Dr Smith's office' fades" | sfx=tick | family=drawn]]
Notice the description pattern: function first, then an identifier.
[[T03 pip | id=S27 | pip=Ada | text="People's names go stale in months" | main="door sign with a person's name fades to 'Office 02-014'" | motion="Ada PiP lower left" | beats=2.5;5.0;7.5;10.0;12.5;15.0;17.5;20.0;22.5 | kw="architect blueprint ruler" | src="Pexels, Pixabay or Unsplash (no faces, no logos)" | layout_hint="presenter PiP over the photo backdrop, Ken Burns 100 to 106%" | fallback="drawn line-art illustration of: People's names go stale in months" | family=photo]]
A description built on a person's name is wrong the day they move office. Built on what the room is for, plus a number, it stays right until somebody knocks a wall down. And a location type does more than describe; depending on your configuration, it's also what makes a room bookable or selectable for certain work, so keep the type list as controlled as the floor list.
[[T04 architecture | id=S28 | text="The nursery that should have been a building" | motion="school building node with rooms; a 'nursery' room group grows its own door, address tag and meter icon; it lifts out and becomes a sibling building" | beats=2.0;4.0;6.0;8.0 | tag="Synthetic example" | family=drawn]]
One more rule saves a painful rebuild. A synthetic school trust built a nursery onto its main school and recorded it as four more rooms. Within a year the nursery had a separate front door, its own postal address and its own electricity meter, and the trust still couldn't show what the nursery cost to run. The test is simple: its own door, its own address or its own meter means its own building, from the first day. Evolution lets a building be a wing, so use that on purpose.
[[T13 checklist | id=S29 | text="Special cases, one rule each" | items="External areas: one external building per site; Plant rooms and roofs: locations; Risers: location on the floor of access; Combined rooms: group locations; Tenancy: an attribute" | motion="items tick as spoken" | beats=2.0;4.0;6.0;8.0 | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
The other special cases each get one rule. Outdoor areas sit in that one external building per site. Plant rooms and roofs are locations, because that's where most of the planned maintenance lives. Risers sit on the floor where you get in. Rooms that are sometimes joined into one use group locations, so nothing is recorded twice. And tenancy is an attribute, because tenants leave and buildings stay.
[[T04 architecture | id=SR1 | text="Shared plant: one boiler house, four buildings" | motion="an energy centre block draws with two boilers inside; four building blocks draw around it; 'serves' arrows run out one by one; a ghosted copy of the boilers under each building fades out with a red cross" | beats=2.0;4.0;6.0;8.0 | tag="Synthetic example" | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
**ADA:** One case trips up almost every campus: shared plant. A boiler house heats four buildings. Recording the boilers under each building feels helpful, and it creates four records, four services and four certificates for one set of boilers. Put plant where it physically stands, in the energy centre or plant building, and record the buildings it serves as a relationship or an attribute. Engineers find it where it is, and costs can still be split across the buildings it serves. If the same serial number ever appears in two buildings, that's the tell.
[[KT kinetic | id=SR2 | text="Record it where it stands." | motion="kt_plate: the words land over a boiler house photo; a 'serves: 4' tag swings under them" | beats=1.2 | sfx=tick | kw="boiler room gauges close up; boiler house pipes" | src="Pexels or Pixabay" | layout_hint="kt_plate: words over the photo, Ken Burns 100 to 105%" | fallback="drawn line-art illustration of: a boiler with a serves-4 tag" | family=photo]]
**ADA:** Record plant where it stands, and what it serves beside it.

## 5. Built for change

[[CW chapter_wipe | id=S30 | chapter=5 | text="Built for change" | hold=0.6 | sfx=whoosh | family=transition]]
[[T05 migration_path | id=S31 | text="Contract at the top: what re-tender does" | steps="Contract A at the root; Re-tender splits it into A and C; Forty sites move; History breaks at the boundary" | motion="tree with a contract box as root; the box is dragged and splits in two; forty site branches snap and re-hang; a report line chart shows a cliff at the split date" | beats=2.0;4.0;6.0;8.0 | tag="Synthetic example" | family=drawn]]
**ADA:** Now the design choice that breaks everything. In a synthetic service provider, the top level of the hierarchy was the client contract. Then the contract was re-tendered and split in two. Forty sites had to move to a new branch, and every historic report broke at the boundary.
[[KT kinetic | id=S32 | text="Tendered? Then it's not a level." | motion="words stack; the contract box shrinks into a small tag beside the tree" | sfx=tick | family=drawn]]
Anything a procurement team can re-tender doesn't belong in the tree.
[[PH photo | id=S32b | text="Acquired? Code it your way" | photo="Full-bleed: set of keys on a table next to a signed document, shallow focus, no text legible" | kw="keys contract table; property handover keys" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 107%" | beats=3.5;7.0;10.5;14.0;17.5;21.0;24.5 | fallback="drawn line-art illustration of: Acquired? Code it your way" | family=photo]]
The same thinking covers every other change. When you acquire buildings, code them to your standard, never the seller's, and keep the seller's codes as a reference field. When a building closes for a while, suspend it and check that its planned maintenance stops issuing. And before a refurbishment opens, map every old room number to its new one, so the history follows the room.
[[T07 comparison | id=S33 | text="Physical vs commercial" | cols="Physical (the tree); Commercial (associations)" | rows="Site, building, floor, location / Contract, client, cost centre; Changes when the estate changes / Changes at every re-tender; Owned by the CAF-M administrator / Owned by commercial" | motion="two columns; association lines draw from contract tags to buildings and can be re-pointed without moving the tree" | beats=2.0;4.0;6.0 | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
So the tree describes bricks and rooms only. Contracts are attached to it, through associations and segregation settings. At the next re-tender you re-point the associations, and the tree, and its history, stay exactly where they were.
[[T15 challenger | id=S34 | who=CHALLENGER | text="What if one building becomes two?" | motion="question card slides in from the left; music dips" | family=drawn]]
**CHALLENGER:** And when one building is split into two?
[[T10 timeline | id=S35 | text="Splitting a building, in order" | steps="Keep the code for the larger part; New building for the new part; Move locations and assets; Re-check their PPMs; Associate the contract; Log the change; Warn report owners" | motion="steps light in sequence on a building that splits along a dotted line" | beats=1.5;3.0;4.5;6.0;7.5;9.0 | family=drawn]]
**ADA:** The bigger half keeps the old code. The smaller half gets a new building record. Move its locations and assets, check that their planned maintenance followed, and associate the new building with its contract, or nobody can log work there. Write it in the change log, and warn report owners to expect a step.
[[T06 matrix | id=S36 | text="Change log (fields from the government standard)" | cols="Reason; Date; Requested by; Approved by; Data complete?" | rows="Split NCL-B03 into B03 and B07; 14 Mar; Estates; CAF-M admin; Yes" | motion="log row types in field by field" | beats=2.0;4.0 | tag="Synthetic example" | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
The government standard lists what that log needs: the reason, the date, who asked, who approved, and confirmation that every required field is complete.
[[KT kinetic | id=S36b | text="Sold? History. Never deleted." | motion="building tile slides into an archive drawer" | sfx=tick | family=drawn]]

Sold buildings go to history. Delete one, and its jobs lose their address.
[[PH photo | id=S37 | text="CAD and the hierarchy share one ID" | photo="Full-bleed: large-format architectural drawing on a light table, hands with a ruler, no text legible" | kw="architectural drawing light table; blueprint ruler hands" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%" | beats=3.5;7.0;10.5;14.0 | fallback="drawn line-art illustration of: CAD and the hierarchy share one ID" | family=photo]]
If you plan to link drawings, MRI lists a two-way Autodesk CAD integration. That only works if the space codes on the drawings and in the hierarchy are the same codes, so agree them before either side is loaded. Fixing them afterwards means touching both systems at once.

## 6. Six checks, every month

#### Part 3
[[CW chapter_wipe | id=S38 | chapter=6 | text="Six checks, every month" | hold=0.6 | sfx=whoosh | family=transition]]
[[T12 code | id=S39 | text="Monthly checks on an export (illustrative)" | lang=sql | motion="editor shows six short checks; each result count lands beside it; two non-zero results glow amber" | label="Illustrative; table names vary by release" | beats=1.5;3.0;4.5;6.0;7.5;9.0 | family=drawn]]
**ADA:** A hierarchy needs a monthly health check, and it fits on one screen. Count rooms without a floor. Count location numbers used twice in one building. Count floor codes that aren't on the list. Count live rooms sitting in closed buildings. And count buildings that have no rooms under them at all.
[[T08 metric | id=S40 | text="Calls logged at building level: 18%" | motion="counter rises to 18%; a target line at 5% appears; arrow points to 'operators can't find the room'" | beats=2.0;4.0 | tag="Synthetic example" | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
And the most telling one: calls logged only at building level when the building has rooms. In our synthetic college it was eighteen per cent. That isn't lazy operators. It means people can't find the room, so the descriptions or types need fixing. 
[[T09 chart | id=S40b | text="Building-level calls: trend, not number" | motion="monthly line falls from 18% to 6% over six months; a 'room types fixed' marker at month two" | beats=2.0;4.0;6.0;8.0 | tag="Synthetic example" | family=drawn]]
Watch the trend rather than the number: if it falls month on month, the hierarchy is getting easier to use. Run all six checks on the same export, on the same day each month, and keep the results in one sheet, so a year later you can show exactly when a problem started and when it was fixed.
[[T03 pip | id=S41 | pip=Ada | text="Owners, not volunteers" | main="four role cards: CAF-M administrator, data owners, helpdesk lead, engineers" | motion="Ada PiP lower right; each card lights with its duty" | beats=2.0;4.0;6.0 | kw="facilities engineer plant room pipes" | src="Pexels, Pixabay or Unsplash (no faces, no logos)" | layout_hint="presenter PiP over the photo backdrop, Ken Burns 100 to 106%" | fallback="drawn line-art illustration of: Owners, not volunteers" | family=photo]]
Give the checks owners. The CAF-M administrator holds the coding standard and signs off anything structural. Each data owner checks their own slice of the estate. The helpdesk lead collects every place a caller couldn't find. And engineers report missing rooms from site, because they're the only people who walk every corridor.

## 7. Close

[[CW chapter_wipe | id=S42 | chapter=7 | text="Close" | hold=0.6 | sfx=whoosh | family=transition]]
[[T02 presenter | id=S43 | slot=[ADA ON SCREEN] | text="Recap" | motion="recap card: five takeaways tick in" | beats=1.5;3.0;4.5;6.0 | family=drawn]]
**ADA:** So: start from the five levels the standard already gives you. Test every level against how people speak and report. Load the floor list first and enforce it. Keep the tree physical and contracts as associations. And run the six checks every month.
[[T09 chart | id=S44 | text="Next: an asset register you can prove" | motion="teaser: a counter of 'ghost' maintenance visits ticking down from 112 to 0" | beats=2.0 | family=drawn]]
Next time: the asset register, and the engineer sent to service a machine that was removed two years ago.
[[PH photo | id=S45 | text="Independent of MRI Software" | photo="Full-bleed: soft-focus city skyline at blue hour, no logos or legible signage" | kw="city skyline blue hour bokeh; skyline dusk soft focus" | src="Pexels or Unsplash" | motion="slow drift; small text block bottom left, no logos" | beats=3.5;7.0 | fallback="drawn line-art illustration of: Independent of MRI Software" | family=photo]]
MRI Evolution is a product of MRI Software. Sky Tecks is independent and not affiliated with MRI Software. Examples are synthetic, and nothing here is professional advice.
[[EC end_card | id=S46 | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | contact="info@scaitechs.com" | pointers="Article with the coding standard and checks: scaitechs.com; Playlist: MRI Evolution Deep Dives" | disclaimer="General information only. Examples are synthetic. Validate with MRI Software documentation and your own testing. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice. MRI Evolution is a product of MRI Software; SCAITECHS LTD is not affiliated with MRI Software." | ai_notice="Ada is an AI-generated presenter. The voice is synthetic." | motion="elements slide in staggered; music rises" | family=transition]]
**ADA:** Thanks for watching.

---

## Data payloads (YAML, keyed by scene id)

```yaml
data:
  S07:
    levels: [Site, Building, Floor, Space, "FM Asset"]
    source: "GOV.UK FM Standard 002: Asset Data (GovS 004), Appendix 2"
  S08:
    columns: [Code, Meaning]
    rows:
      - {Code: "00-09", Meaning: "Ground to ninth floor"}
      - {Code: "B1-B3", Meaning: "Below ground"}
      - {Code: "M1, M2", Meaning: "Mezzanines"}
      - {Code: "RF, RS", Meaning: "Roof (without / with ceiling)"}
      - {Code: "EE, ES", Meaning: "External elevation / external spaces"}
      - {Code: "WB, WS", Meaning: "Whole building / whole site"}
      - {Code: "ZZ", Meaning: "Lifts and stairs"}
  S18:
    code: |
      Site        NCL
      Building    NCL-B03        (B + 2 digits; X01.. for external areas)
      Floor       01             (standard list only)
      Location    01-012         (floor + 3-digit sequence; P = plant, R = riser)
      Description WC Male 1      (function, then identifier)
  S21:
    series: [{name: "Locations", values: [1960, 1746]}]
    note: "1,960 - 214 = 1,746"
  S39:
    code: |
      -- illustrative: adapt names to your export
      locations with no floor                         -> 0
      duplicate location numbers within a building    -> 3
      floor codes not in the standard list            -> 0
      active locations in inactive buildings          -> 7
      buildings with no locations                     -> 0
      calls logged at building level where rooms exist -> 18%
```
