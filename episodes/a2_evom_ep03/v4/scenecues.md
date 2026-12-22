---
title: a2_evom_ep03 scene-cue script v4.0 (Visual Standard v3 engine)
series: "Maximo to MRI Evolution migration"
episode_title: "Four plant rooms, one building"
presenter: Mark
clearance: public
author: Flavio Negri
standard: SCAITECHS Video Visual Standard v3 (engine branch visual-v3-engine)
identity: "hero diagram = seven-wave Gantt with one failing wave; opening = four boilers from four cities sliding into one room; motif = isometric floor plans; accent = plant-room orange #D84315"
---

# Four plant rooms, one building

## How to read this file

- Same format as MAS92_Ep00_SceneCues_v3.1. Cues are stripped before TTS; `[[+ ...]]` is a build step on the next word.
- Speakers: `MARK` (AI-generated presenter), `CHALLENGER` (placeholder; voice and name for Flavio to confirm).
- Scenarios are synthetic and tagged "Synthetic example" on screen. SQL panels labelled "Illustrative, confirm for your release". No episode numbers on screen.
- Asset policy: Pexels, Pixabay or Unsplash only; no logos, no recognisable people or hotels.

---

## 0. Cold open

[[H01 hook_burst | id=S01 | text="4 cities. 1 plant room." | motion="four boiler icons start on four map pins; at 2.4 s they slide together into one isometric room and stack awkwardly" | beats=0.8;1.6;2.4;3.2 | sfx=whoosh | family=drawn]]
**MARK:** Four hotels in four cities. And, after one load, one plant room holding all of their boilers.
[[K01 kinetic | id=S02 | layout=kt_center | text="The data was fine. The key wasn't." | motion="two lines punch in; 'key' in orange" | sfx=tick | family=drawn]]
The data was fine.
[[PX101 broll | id=SP101 | layout=photo_full | text="The key wasn't" | broll="Engineer in hi-vis checking an air-handling unit, face turned away or out of frame" | kw="engineer hvac maintenance back view; technician air handling unit" | src="Pexels, Pixabay or Unsplash" | motion="slow Ken Burns 100 to 107%" | fallback="drawn illustration in house style: Engineer in hi-vis checking an air-handling unit, gentle parallax" | family=photo]]
The key wasn't.
[[P01 presenter | id=S03 | slot=[MARK ON SCREEN] | layout=pip_card | lower_third="Mark · AI-generated presenter · SCAITECHS Academy (4 s)" | text="Mapping and load order" | motion="name card slides in; AI label pulses" | beats=0.5;2.0 | family=drawn]]
I'm Mark, an AI-generated presenter. MRI Software isn't affiliated with SCAITECHS; we name MRI Evolution only as the target of a migration.
[[R01 timeline | id=S04 | layout=roadmap_rail | text="What you'll get" | steps="Keys; Two layers of mapping; Locations into buildings; SFG20 and classes; FM objects; Seven waves" | motion="rail draws; six stations pop" | beats=0.6;1.4;2.2;3.0;3.8;4.6 | family=drawn]]
This episode is about mapping Maximo objects onto MRI Evolution, and the order you load them in. Keys first, because that's what broke the hotels.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
Then the two layers of mapping. Turning a Maximo location tree into buildings. SFG20 and classifications. The facilities objects people forget.
[[+ step=3 | motion="highlight moves to the element just named; next label slides in"]]
And a load plan in seven waves.

---

## 1. Keys

[[CW chapter_wipe | id=S05 | chapter=1 | text="Keys" | hold=0.6 | sfx=whoosh | motion="0.6 s isometric floor-plan wipe, orange" | family=transition]]
[[PH photo | id=S06 | layout=photo_full | tag="Synthetic example" | text="A hotel group · four city hotels" | photo="Full-bleed: hotel plant room with boilers and insulated pipework, no people, no logos" | kw="boiler room pipes; hotel plant room" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 107%" | fallback="drawn illustration in house style: hotel plant room with boilers and insulated pipework, gentle parallax" | family=photo]]
**MARK:** The hotel group ran four city hotels on one Maximo system, one site per hotel. Each site had, quite sensibly, a location called plant zero one for its main plant room.
[[A01 slide | layout=v1_flow | slide_style="version-1 box-and-arrow slide, animated: boxes enter left to right, arrows draw, highlight bar follows the narration" | id=S07 | text="Location code alone is not unique" | motion="four pins each tagged PLANT-01; arrows converge on one target building; then tags rewrite to LON|PLANT-01, MAN|PLANT-01, BRI|PLANT-01, LEE|PLANT-01 and the boilers fly home" | beats=1.0;2.5;4.0;5.5 | family=slide]]
The first mapping draft used the location code as the legacy reference in MRI Evolution. When the locations loaded, the four plant rooms collapsed into one, under whichever hotel loaded first.
[[+ step=2 | motion="boilers and schedules pile into one room"]]
Boilers from four cities in one room. Their planned maintenance followed them. A technician was about to be sent, on paper, to service a chiller three hundred miles away.
[[+ step=3 | motion="tags rewrite with site prefixes"]]
The fix was one line. In Maximo, a location is unique within a site, not across sites. So the legacy reference has to be site, then a separator, then location.
[[PH photo | id=S07b | layout=photo_frame | text="Found by a count, not by a complaint" | photo="Framed: hotel corridor with identical doors receding, no room numbers legible" | kw="hotel corridor doors perspective" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%" | fallback="drawn illustration in house style: hotel corridor with identical doors receding, gentle parallax" | family=photo]]
How was it found? Not by a technician. By a dull check after the wave: locations per building, source against target.
[[+ step=2 | motion="cut to a second framing of the same subject (tighter crop, slow push continues); caption updates to the phrase just spoken"]]
Three hotels were each one plant room short, and one hotel had four. A count per building, run after every wave, turned a nasty Go-Live surprise into a ten-minute fix in a dry run.
[[+ step=3 | motion="cut to a second framing of the same subject (tighter crop, slow push continues); caption updates to the phrase just spoken"]]
It also showed why the key matters after Go-Live. Every future question, from an auditor, from finance, from an engineer asking where an old job went, starts with a legacy reference.
[[+ step=4 | motion="cut to a second framing of the same subject (tighter crop, slow push continues); caption updates to the phrase just spoken"]]
If that reference is ambiguous, every answer is a guess.
[[X01 slide | layout=v1_matrix | slide_style="multi-box slide in the version-1 house style (boxes, arrows, highlight bar), animated: boxes enter one by one on the spoken word, highlight moves to the item being named, boxes slide or scale" | id=S08 | text="Unique at which level?" | rows="Location, asset, work order, PO, call; Item; Company; Trade; Person; GL account, failure code" | cols="Site; Item set; Organisation; Global" | motion="ticks land in the right column row by row" | beats=1.0;2.0;3.0;4.0;5.0;6.0 | family=slide]]
And here's the trap on the other side. Not everything in Maximo is unique per site. Locations, assets, work orders, maintenance schedules and purchase orders are.
[[+ step=2 | motion="highlight bar moves to the next box; the box just named scales up slightly"]]
And purchase orders need their revision number in the key too, or revision two overwrites revision one. Service requests are different again.
[[+ step=3 | motion="highlight bar moves to the next box; the box just named scales up slightly"]]
A ticket number is unique across the whole system, with its class, so the site is an attribute of the call, not part of its key.
[[+ step=4 | motion="item row ticks 'item set'"]]
Items are unique per item set.
[[+ step=5 | motion="company row ticks organisation or company set"]]
Companies per organisation or company set, depending on your configuration.
[[+ step=6 | motion="trade row"]]
Trades per organisation.
[[+ step=7 | motion="person row ticks global"]]
People are global.
[[+ step=8 | motion="GL and failure code row ticks organisation"]]
And general-ledger accounts and failure codes belong to an organisation. Copy site-plus-code onto suppliers and you'll split one supplier into four.
[[+ step=9 | motion="highlight bar moves to the next box; the box just named scales up slightly"]]
Check the uniqueness level per object, and prove it with a query: count duplicates on the candidate key.
[[+ step=10 | motion="highlight bar moves to the next box; the box just named scales up slightly"]]
Zero rows, or it isn't a key.
[[K07 kinetic | id=S08b | layout=kt_center | text="Zero rows, or it isn't a key." | motion="words punch in; 'zero' in orange" | sfx=tick | family=drawn]]
Then run the opposite query too: which codes are used on more than one site?
[[PX102 broll | id=SP102 | layout=photo_full | text="That list is your proof, for…" | broll="Building-management control room with screens, people out of focus, no logos" | kw="control room screens building management; operations centre monitors" | src="Pexels, Pixabay or Unsplash" | motion="slow Ken Burns 100 to 107%" | fallback="drawn illustration in house style: Building-management control room with screens, gentle parallax" | family=photo]]
That list is your proof, for the design review, that the site has to be part of the key.

---

## 2. Two layers of mapping

[[CW chapter_wipe | id=S09 | chapter=2 | text="Two layers of mapping" | hold=0.6 | sfx=whoosh | family=transition]]
[[A02 architecture | id=S10 | layout=arch_iso | text="Structure and values" | motion="lower isometric layer: field-to-field lines between Maximo and Evolution blocks; upper layer: value pairs (P2 → P3, GL 4410 → FM-HVAC) drop in" | beats=1.0;2.5;4.0 | family=drawn]]
**MARK:** Mapping has two layers. Structural mapping says which Maximo object and field lands in which Evolution entity and field. That's a technical job, done with the Evolution configuration lead.
[[+ step=2 | motion="value pairs drop"]]
Value mapping says which source value becomes which target value. Priorities, trades, asset types, cost codes, fault codes, units.
[[+ step=3 | motion="highlight moves to the element just named; next label slides in"]]
That's a business job. A planner decides whether Maximo priority two is a P2 or a P3 under the new service levels.
[[+ step=4 | motion="highlight moves to the element just named; next label slides in"]]
Finance decides which cost code an old ledger account becomes.
[[+ step=5 | motion="a table icon with a version number locks"]]
Keep value maps in tables, versioned and approved, so the pipeline reads exactly what the owner signed.
[[K05 kinetic | id=S10b | layout=kt_block | text="Priority 2 → P2? Or P3?" | motion="two candidate targets flicker; a planner's tick lands on one" | sfx=tick | family=drawn]]
A worked example. Maximo has priorities one to five. The new contract has four, each with its own response and fix times.
[[+ step=2 | motion="key phrase of the sentence punches in, replacing the previous words"]]
Mapping priority two to P2 looks natural, but if P2 means a four-hour response and the old priority two meant next working day, you've just promised building users something nobody can deliver.
[[+ step=3 | motion="key phrase of the sentence punches in, replacing the previous words"]]
That's why value maps are signed by the people who own the service, not by the people who write the SQL.
[[PF01 slide | layout=v1_pitfall | slide_style="multi-box slide in the version-1 house style (boxes, arrows, highlight bar), animated: boxes enter one by one on the spoken word, highlight moves to the item being named, boxes slide or scale" | id=S11 | text="Missing map? Use the default." | motion="card shakes: records pour onto a 'General' cost code; flips to 'stop the pipeline'" | sfx=tick | family=slide]]
And when a value has no mapping, stop the pipeline. Don't fall back to a default. Defaults are how hundreds of jobs end up on a catch-all cost code, or a trade called General, and nobody notices until month-end.

---

## 3. Locations into buildings

[[CW chapter_wipe | id=S12 | chapter=3 | text="Locations into buildings" | hold=0.6 | sfx=whoosh | family=transition]]
[[MG01 migration_path | id=S13 | layout=morph | text="Nearest building ancestor" | steps="Maximo tree; Role table; Building, floor, space" | motion="a deep Maximo tree; nodes tagged with roles; the tree folds node by node into a building-floor-space stack" | beats=1.0;2.5;4.0;5.5 | family=drawn]]
**MARK:** MRI Evolution thinks in site, building, floor, space, then asset. Maximo trees are deeper, shallower, or mixed with systems and routes.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
So first, the estates owner gives every location a role: building, floor, space, or something that isn't a place at all.
[[+ step=3 | motion="role chips appear on nodes"]]
Then, for every location in scope, you need its nearest building ancestor: the building Evolution will file it under.
[[+ step=4 | motion="the tree folds"]]
Maximo already stores every ancestor of every location in the location ancestor table, per location system. Join it to the role table, take the deepest ancestor that's a building, and you have the answer in one query, no recursion.
[[CD01 code | id=S14 | layout=code_editor | lang=sql | label="Illustrative, confirm for your release" | text="One query, no recursion" | motion="query types in; ROW_NUMBER over depth DESC highlights; a result grid shows location → building" | beats=1.5;3.5 | family=drawn]]
Why the deepest? Because on some campuses the site-level location is itself typed as a building. Taking the deepest building ancestor files a room under its real building, not under the campus.
[[CK01 slide | layout=v1_checklist | slide_style="multi-box slide in the version-1 house style (boxes, arrows, highlight bar), animated: boxes enter one by one on the spoken word, highlight moves to the item being named, boxes slide or scale" | id=S15 | text="The estates owner's exception list" | items="No building ancestor; Under two buildings in different systems; Buildings with no floors; Systems and routes typed as places" | motion="items tick on the spoken word; progress ring" | family=slide]]
Then hand the estates owner an exception list. Locations with no building above them. Locations under two different buildings in different systems.
[[+ step=2 | motion="highlight bar moves to the next box; the box just named scales up slightly"]]
Buildings with no floors. Fix those in the role table, with a name against each decision, never with a special case in code.
[[+ step=3 | motion="highlight bar moves to the next box; the box just named scales up slightly"]]
Expect the list to be long the first time. In a synthetic estate of two thousand locations, the first run flagged a hundred and sixty with no building above them: plant on roofs, car parks, external lighting.
[[+ step=4 | motion="highlight bar moves to the next box; the box just named scales up slightly"]]
Most became assets or spaces under the nearest real building; a handful became new buildings. And once a record has its legacy reference in Evolution, lock that field.
[[+ step=5 | motion="highlight bar moves to the next box; the box just named scales up slightly"]]
After Go-Live it's the only thread back to Maximo and to the archive. If someone can edit it, someday someone will.

---

## 4. SFG20 and classifications

[[CW chapter_wipe | id=S16 | chapter=4 | text="SFG20 and classifications" | hold=0.6 | sfx=whoosh | family=transition]]
[[BR01 broll | id=S17 | layout=photo_split | text="The UK maintenance standard" | broll="Close-up: engineer's gloved hand on a pressure gauge, face not shown" | kw="pressure gauge gloved hand maintenance" | src="Pexels or Pixabay video" | motion="Ken Burns 100 to 106%" | fallback="drawn illustration in house style: engineer's gloved hand on a pressure gauge, gentle parallax" | family=photo]]
**MARK:** In the UK, building-services maintenance usually means SFG20: more than fifteen hundred maintenance schedules across over a hundred and ten asset classes, with statutory tasks flagged red.
[[+ step=2 | motion="cut to a second framing of the same subject (tighter crop, slow push continues); caption updates to the phrase just spoken"]]
SFG20 and MRI describe an integration that brings schedules into Evolution through an API, and creates classifications and maintenance templates from them.
[[CH01 challenger | id=S18 | text="So SFG20 just replaces our Maximo classes?" | motion="question card; words appear with the voice" | family=drawn]]
**CHALLENGER:** So if SFG20 creates the classes, can't we just forget our Maximo classifications?
[[CP01 slide | layout=v1_comparison | slide_style="multi-box slide in the version-1 house style (boxes, arrows, highlight bar), animated: boxes enter one by one on the spoken word, highlight moves to the item being named, boxes slide or scale" | id=S19 | text="Map to SFG20, don't load twice" | left="Maximo class → SFG20 class (value map)" | right="One route per list: API or template, never both" | motion="split screen; a red 'double load' badge strikes through a template icon" | family=slide]]
**MARK:** Not forget. Translate. Your Maximo classes become a value map onto SFG20 classes, and that map matters, because criticality travels with it.
[[+ step=2 | motion="highlight bar moves to the next box; the box just named scales up slightly"]]
An asset under a statutory schedule in Maximo must land under a statutory schedule in Evolution. And decide one route per list.
[[+ step=3 | motion="highlight bar moves to the next box; the box just named scales up slightly"]]
If the API creates classifications and maintenance templates, don't load the same lists through import templates as well, or you'll spend a week untangling duplicates.
[[C01 chart | id=S20 | layout=chart_duo | tag="Synthetic example" | text="Classes vs assets using them" | motion="bars: 40 classes with fewer than 5 assets each; 12 classes holding 80% of assets; an attribute bar at 4% coverage turns grey" | beats=1.0;2.5;4.0 | sfx=tick | family=drawn]]
Bring numbers to the classification workshop. In a synthetic estate, forty classes held fewer than five assets each, while twelve classes held eighty percent of everything.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
One attribute was filled on four percent of assets. Forty tiny classes are a signal to merge. An attribute nobody fills is a signal to drop.
[[PH photo | id=S20b | layout=photo_full | text="Rows become columns" | photo="Full-bleed: equipment nameplate on a chiller, generic, no brand legible" | kw="equipment nameplate industrial closeup" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 108%" | fallback="drawn illustration in house style: equipment nameplate on a chiller, gentle parallax" | family=photo]]
The attributes themselves need reshaping too. Maximo stores specification values as rows, one row per asset per attribute.
[[+ step=2 | motion="cut to a second framing of the same subject (tighter crop, slow push continues); caption updates to the phrase just spoken"]]
Import templates usually want columns: rated power, refrigerant, install year. Pivot only the attributes in the approved attribute map, numbers from the numeric value and text from the alphanumeric value, and leave the rest in the archive.
[[+ step=3 | motion="cut to a second framing of the same subject (tighter crop, slow push continues); caption updates to the phrase just spoken"]]
Watch the data types on the way. A number stored as text in Maximo, with a unit typed into the same field, will fail a numeric template column.
[[+ step=4 | motion="cut to a second framing of the same subject (tighter crop, slow push continues); caption updates to the phrase just spoken"]]
Better to find that in profiling than in wave five.
[[K02 kinetic | id=S21 | layout=kt_stack | text="3 weeks ≠ 1 quarter" | motion="'every 3 weeks' and 'quarterly' slide in and fail to match; a red not-equal sign" | sfx=tick | family=drawn]]
And read frequency units carefully. A Maximo schedule set to three, in weeks, is not a quarterly SFG20 task.

---

## 5. The facilities objects

[[CW chapter_wipe | id=S22 | chapter=5 | text="The facilities objects" | hold=0.6 | sfx=whoosh | family=transition]]
[[A03 architecture | id=S23 | layout=arch_tree | text="Failure hierarchy, flattened" | motion="four-level tree: failure class → problem → cause → remedy; cause and remedy fade; problem level maps across to a flat fault-code list" | beats=1.0;2.5;4.0 | family=drawn]]
**MARK:** Four objects make or break a facilities migration. First, fault codes. Maximo has a failure hierarchy: failure class, problem, cause, remedy. CAFM fault coding is usually flatter.
[[+ step=2 | motion="cause and remedy fade"]]
Map the problem level to the target's fault code. Keep the failure class as an attribute if reporting needs it.
[[+ step=3 | motion="flat list lights"]]
And drop cause and remedy unless open work depends on them. Count open work per problem code first, so you map what's used.
[[+ step=4 | motion="highlight moves to the element just named; next label slides in"]]
In most estates, a few dozen problem codes cover nearly all open work, and the long tail can map to a handful of broader codes, with the data owner's agreement.
[[PH photo | id=S24 | layout=photo_band | text="Cost codes are finance's" | photo="Band: spreadsheet printout with columns and a pen, numbers not legible" | kw="spreadsheet printout pen finance" | src="Pexels or Unsplash" | motion="slow pan" | fallback="drawn illustration in house style: spreadsheet printout with columns and a pen, gentle parallax" | family=photo]]
Second, cost codes. Map only the general-ledger accounts that in-scope records actually use, on open work, open order lines, open invoices and stock.
[[+ step=2 | motion="cut to a second framing of the same subject (tighter crop, slow push continues); caption updates to the phrase just spoken"]]
Finance owns that map. And an open record sitting on an account finance has closed is a conflict for the scope register, not something to default.
[[CN01 counters | id=S25 | layout=metric_cards | text="Meters: latest reading only" | motion="a meter card shows 3,412 readings collapsing into one card: 'latest: 18,204 kWh, 3 Dec'" | beats=1.0;2.5 | family=drawn]]
Third, meters. Move active meters on migrated assets, and the latest reading with its date. Reading history goes to the archive.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
Usage-based maintenance in the target needs that latest reading, or it schedules from zero.
[[K03 kinetic | id=S26 | layout=kt_plate | text="Open calls load last." | motion="plate flips; a call-ticket icon waits at the end of a queue" | family=drawn]]
Fourth, open help-desk calls. They reference buildings, assets, trades and fault codes, so they load last, with their original reported date, their targets and their priority intact.
[[+ step=2 | motion="key phrase of the sentence punches in, replacing the previous words"]]
And two quiet objects travel with everything else: long descriptions and attachments.
[[PX103 broll | id=SP103 | layout=photo_split | text="Long descriptions live in one shared…" | broll="Server racks with blue light, slow dolly, no brand" | kw="server racks blue light data centre" | src="Pexels, Pixabay or Unsplash" | motion="slow Ken Burns 100 to 107%" | fallback="drawn illustration in house style: Server racks with blue light, gentle parallax" | family=photo]]
Long descriptions live in one shared table, keyed by the owning table and record. Attachments are links to files that may or may not still exist.
[[+ step=2 | motion="cut to a second framing of the same subject (tighter crop, slow push continues); caption updates to the phrase just spoken"]]
Size both early, and decide which ones follow their record.

---

## 6. Seven waves

[[CW chapter_wipe | id=S27 | chapter=6 | text="Seven waves" | hold=0.6 | sfx=whoosh | family=transition]]
[[T01 timeline | id=S28 | layout=gantt | text="Load order in seven waves" | steps="Reference values; Trades and asset types; Suppliers and people; Buildings, floors, spaces; Assets and meters; Parts and PPM; Open calls, tasks, orders" | motion="Gantt bars draw one by one with a check diamond between each" | beats=1.0;2.0;3.0;4.0;5.0;6.0;7.0 | family=drawn]]
**MARK:** Now the load order. Wave one, reference values: statuses, priorities, units, cost codes, fault codes.
[[+ step=2 | motion="wave 2"]]
Wave two, trades, skills, asset types and attributes, or the SFG20 classes if the API supplies them.
[[+ step=3 | motion="wave 3"]]
Wave three, suppliers, manufacturers, clients and people.
[[+ step=4 | motion="wave 4"]]
Wave four, buildings, then floors, then spaces.
[[+ step=5 | motion="wave 5"]]
Wave five, assets with their attributes, meters and latest readings.
[[+ step=6 | motion="wave 6"]]
Wave six, parts and stock, then maintenance instructions and schedules.
[[+ step=7 | motion="wave 7"]]
And wave seven, the open transactions: calls, tasks, purchase orders, invoices.
[[PF02 slide | layout=v1_pitfall | slide_style="multi-box slide in the version-1 house style (boxes, arrows, highlight bar), animated: boxes enter one by one on the spoken word, highlight moves to the item being named, boxes slide or scale" | id=S29 | tag="Synthetic example" | text="Wave five fails: 214 assets" | motion="wave 5 bar turns red; an arrow loops back to wave 4 'building rejected: address format'; waves 6 and 7 slide right by half a day" | sfx=tick | family=slide]]
Never start a wave until the previous wave's check passes. In one dry run, wave five failed on two hundred and fourteen assets, because their building had been rejected in wave four over an address format.
[[CH02 challenger | id=S30 | text="Couldn't we push on and fix it later?" | motion="question card; words appear with the voice" | family=drawn]]
**CHALLENGER:** Couldn't you just carry on with wave six and fix those two hundred later?
[[M01 metric | id=S31 | layout=metric_dots | tag="Synthetic example" | text="214 assets → 1,100 orphan schedules" | motion="214 dots multiply into 1,100 red dots, then collapse back as the pause is chosen" | beats=1.0;2.5;4.0 | family=drawn]]
**MARK:** You could. You'd get eleven hundred maintenance schedules on assets that don't exist, and every one of them would have to be found and deleted.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
Stopping cost an afternoon. Carrying on would have cost the next dry run.
[[BR02 broll | id=S31b | layout=photo_band | tag="Synthetic example" | text="A dry run is a timetable" | broll="Wide: railway departure board flickering, text not legible" | kw="departure board flicker station" | src="Pexels or Pixabay video" | motion="slow push-in" | fallback="drawn illustration in house style: railway departure board flickering, gentle parallax" | family=photo]]
Time each wave on every dry run. In that same programme, reference data took twenty minutes, buildings an hour, assets four hours, and open transactions most of a night.
[[+ step=2 | motion="cut to a second framing of the same subject (tighter crop, slow push continues); caption updates to the phrase just spoken"]]
Those timings become your cut-over plan, and the slowest wave tells you where to spend tuning effort before the real weekend.

---

## 7. Recap

[[CW chapter_wipe | id=S32 | chapter=7 | text="Recap" | hold=0.6 | sfx=whoosh | family=transition]]
[[P02 presenter | id=S33 | slot=[MARK ON SCREEN] | layout=recap_site | text="Key takeaways" | items="Keys at the right level; Values mapped by owners, no defaults; Role first, nearest building; SFG20: map, don't double-load; Faults, costs, meters, calls; Seven waves, check between each" | motion="recap cards stack beside the name card" | family=drawn]]
**MARK:** So. Build every key at the level Maximo makes it unique: site for most things, item set, organisation or global for the rest.
[[+ step=2 | motion="next recap card or key phrase highlights beside the name card"]]
Let owners map values, and fail on a missing map instead of defaulting. Give locations a role, then find their nearest building.
[[+ step=3 | motion="next recap card or key phrase highlights beside the name card"]]
Map classes onto SFG20 and load each list once. Treat faults, costs, meters and open calls as first-class objects.
[[+ step=4 | motion="next recap card or key phrase highlights beside the name card"]]
And load in seven waves, with a check between every one.
[[K06 kinetic | id=S33b | layout=kt_stack | text="Key · Role · Wave" | motion="three words stack in orange" | family=drawn]]
Key, role, wave. Get those three right and most of the drama in this episode simply never happens.
[[+ step=2 | motion="key phrase of the sentence punches in, replacing the previous words"]]
Start with the key query this week. It takes five minutes. And it might save you a chiller.
[[PH photo | id=S34 | layout=photo_split | text="The lakehouse that took longer than the migration" | photo="Split: marina with moored boats at dusk, no names or logos legible" | kw="marina boats dusk" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%; right half: a stopwatch overtakes a calendar" | sfx=tick | fallback="drawn illustration in house style: marina with moored boats at dusk, gentle parallax" | family=photo]]
Next time: architecture, tools and cost. Including a marina group whose data platform took longer to build than the migration it was built for.
[[E01 end_card | id=S35 | text="Thanks for watching" | next="The lakehouse that took longer than the migration: architecture, tools and cost" | author="Flavio Negri, SCAITECHS LTD" | ai_notice="Presented by an AI-generated presenter" | disclaimer="Synthetic examples. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice. MRI Software is not affiliated with SCAITECHS LTD." | hold=20 | family=transition]]
The full article, with every query, is on the SCAITECHS website. Thanks for watching.

---

## Data payloads (YAML, keyed by scene id)

```yaml
data:
  S07: {synthetic: true, pins: ["LON", "MAN", "BRI", "LEE"], code: "PLANT-01", fixed_key: "SITEID|LOCATION"}
  S08:
    rows: ["Location, asset, work order, PO, call", "Item", "Company", "Trade", "Person", "GL account, failure code"]
    level: ["Site", "Item set", "Organisation or company set", "Organisation", "Global", "Organisation"]
  S14:
    code: |
      WITH anc AS (
        SELECT a.siteid, a.location, a.ancestor,
               ROW_NUMBER() OVER (PARTITION BY a.siteid, a.location
                                  ORDER BY d.depth DESC) AS rn
        FROM locancestor a
        JOIN map.location_role r ON r.siteid = a.siteid
             AND r.location = a.ancestor AND r.role = 'BUILDING'
        JOIN stg.location_depth d ON d.siteid = a.siteid AND d.location = a.ancestor
        WHERE a.systemid = @primary_system)
      SELECT siteid, location, ancestor AS building FROM anc WHERE rn = 1;
  S20: {synthetic: true, small_classes: 40, top_classes: 12, top_share_pct: 80, low_attribute_pct: 4}
  S25: {synthetic: true, readings_history: 3412, latest: "18,204 kWh"}
  S28:
    waves: ["Reference values", "Trades and asset types", "Suppliers and people", "Buildings, floors, spaces", "Assets and meters", "Parts and PPM", "Open calls, tasks, orders"]
  S31: {synthetic: true, failed_assets: 214, orphan_schedules_if_continued: 1100}
```
