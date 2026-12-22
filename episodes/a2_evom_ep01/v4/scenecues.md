---
title: a2_evom_ep01 scene-cue script v4.0 (Visual Standard v3 engine)
series: "Maximo to MRI Evolution migration"
episode_title: "One million work orders, eighteen thousand move"
presenter: Mark
clearance: public
author: Flavio Negri
standard: SCAITECHS Video Visual Standard v3 (engine branch visual-v3-engine)
identity: "hero diagram = estate tree that snaps into buildings; opening = odometer spinning down 1,000,000 to 18,000; motif = blueprint grid; accent = translation teal #00838F"
---

# One million work orders, eighteen thousand move

## How to read this file

- Same format as MAS92_Ep00_SceneCues_v3.1. Cues are stripped before TTS; `[[+ ...]]` is a build step on the next word.
- Speakers: `MARK` (AI-generated presenter), `CHALLENGER` (placeholder; voice and name for Flavio to confirm).
- Scenarios are synthetic and tagged "Synthetic example" on screen. SQL panels labelled "Illustrative, confirm for your release". No episode numbers on screen. MRI Evolution screens drawn as neutral wireframes labelled "Illustrative layout", never imitated.
- Asset policy: Pexels, Pixabay or Unsplash only; no logos, no recognisable people, no real sites.

---

## 0. Cold open

[[H01 hook_burst | id=S01 | text="1,000,000 → 18,000" | motion="odometer spins down from 1,000,000; digits blur; it lands on 18,000 at 3.2 s with a hard stop" | beats=0.8;1.6;2.4;3.2 | sfx=whoosh | family=drawn]]
**MARK:** One million work orders in Maximo. Eighteen thousand of them will move to MRI Evolution.
[[K01 kinetic | id=S02 | layout=kt_center | text="Where did 4471 go?" | motion="question types in; a ten-second countdown ring starts" | sfx=tick | family=drawn]]
Six months after Go-Live, an auditor asks where work order forty-four seventy-one went.
[[PX101 broll | id=SP101 | layout=photo_full | text="You have ten seconds" | broll="Engineer in hi-vis checking an air-handling unit, face turned away or out of frame" | kw="engineer hvac maintenance back view; technician air handling unit" | src="Pexels, Pixabay or Unsplash" | motion="slow Ken Burns 100 to 107%" | fallback="drawn illustration in house style: Engineer in hi-vis checking an air-handling unit, gentle parallax" | family=photo]]
You have ten seconds.
[[P01 presenter | id=S03 | slot=[MARK ON SCREEN] | layout=pip_card | lower_third="Mark · AI-generated presenter · SCAITECHS Academy (4 s)" | text="A translation, not an upgrade" | motion="name card slides in; AI label pulses" | beats=0.5;2.0 | family=drawn]]
I'm Mark, an AI-generated presenter. MRI Software isn't affiliated with SCAITECHS; we name MRI Evolution only as the target of a migration.
[[R01 timeline | id=S04 | layout=roadmap_rail | text="What you'll get" | steps="Not an upgrade; One estate, drawn twice; What Evolution expects; What stays behind; Profile first" | motion="rail draws; five stations pop" | beats=0.6;1.4;2.2;3.0;3.8 | family=drawn]]
This episode is the map for the series. Why this move isn't an upgrade. One estate, drawn two ways.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
What MRI Evolution expects at the receiving end. What stays behind and how to account for it. And the queries to run before anyone draws a mapping.

---

## 1. Not an upgrade

[[CW chapter_wipe | id=S05 | chapter=1 | text="Not an upgrade" | hold=0.6 | sfx=whoosh | motion="0.6 s blueprint-grid wipe, teal" | family=transition]]
[[CP01 slide | layout=v1_comparison | slide_style="multi-box slide in the version-1 house style (boxes, arrows, highlight bar), animated: boxes enter one by one on the spoken word, highlight moves to the item being named, boxes slide or scale" | id=S06 | text="Upgrade vs replacement" | left="Upgrade: same tables, IBM scripts, history comes along" | right="Replacement: new model, your mapping, history stays behind" | motion="split screen; rows build in pairs; the 'history' row on the right turns grey with an archive icon" | beats=1.0;2.5;4.0;5.5 | family=slide]]
**MARK:** Maximo teams know upgrades. Same objects, same tables, IBM's scripts carry the data forward, and history comes along by default.
[[+ step=2 | motion="right column builds"]]
This is different. A different vendor, a different data model, and nobody hands you a script. History stays behind by default.
[[+ step=3 | motion="highlight bar moves to the next box; the box just named scales up slightly"]]
Workflows, escalations and automation scripts don't port; they're redesigned. The same goes for database configuration changes, conditional user interface rules and every custom field someone added in two thousand and twelve.
[[+ step=4 | motion="highlight bar moves to the next box; the box just named scales up slightly"]]
Each one is a question for the business: do we still need this, and if so, what does it look like in a facilities system?
[[+ step=5 | motion="bottom row: 'proof = every record in a bucket'"]]
And success isn't "the system starts". Success is being able to say, for every source record, whether it moved, was excluded by a rule, or was rejected with a reason.
[[PH photo | id=S07 | layout=photo_full | text="Fifteen years of history" | photo="Full-bleed: long corridor of archive shelving with boxes, soft light, no labels legible" | kw="archive shelves corridor; records storage aisle" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 108%, slow push down the aisle" | fallback="drawn illustration in house style: long corridor of archive shelving with boxes, gentle parallax" | family=photo]]
Why now? Because of the support clock.
[[A01 architecture | id=S08 | layout=arch_timeline | text="The support clock" | motion="timeline 2022 to 2030 draws; base-support bar stops at September 2025; a short hatched bar 'Extended, 7.6.1.3+ only' stops at September 2026; a thin dashed bar 'Sustained: no new fixes' fades towards 2030; a 'Today' marker drops after the hatched bar" | beats=1.0;2.5;4.0;5.5 | family=drawn]]
IBM ended base support for Maximo seven point six point one on the thirtieth of September twenty twenty-five.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
It offered one more year of extended support, but only to systems on seven point six point one point three or later, with a current subscription and an upgrade roadmap.
[[+ step=3 | motion="hatched 'Extended' bar ends at September 2026; 'Today' marker drops"]]
That year ended in September twenty twenty-six. What can remain is sustained support, up to twenty thirty at the latest, and sustained support means help with known problems, not new fixes.
[[+ step=4 | motion="the dashed sustained bar dims; label 'no new fixes' pulses"]]
So whatever fix pack you're on, the system you're leaving is not going to get better while you run it alongside the new one.
[[PX102 broll | id=SP102 | layout=photo_split | text="If you plan months of dual…" | broll="Building-management control room with screens, people out of focus, no logos" | kw="control room screens building management; operations centre monitors" | src="Pexels, Pixabay or Unsplash" | motion="slow Ken Burns 100 to 107%" | fallback="drawn illustration in house style: Building-management control room with screens, gentle parallax" | family=photo]]
Plan dual running as time spent on a system that gets no new fixes. Keep it short, freeze changes to it, and test that you can restore it.
[[CH01 challenger | id=S09 | text="Why not just move to Maximo Application Suite?" | motion="question card; words appear with the voice" | family=drawn]]
**CHALLENGER:** But isn't IBM's own answer Maximo Application Suite? Why switch products at all?
[[K02 kinetic | id=S10 | layout=kt_stack | text="Buildings · Calls · Contracts · Service levels" | motion="four words stack, each with a small icon" | sfx=tick | family=drawn]]
**MARK:** It is IBM's path, and for engineering-heavy estates it's often the right one. Organisations choose a CAFM system like MRI Evolution when their work is facilities work: buildings, help-desk calls, maintenance contracts and service levels.
[[+ step=2 | motion="key phrase of the sentence punches in, replacing the previous words"]]
That's a legitimate strategic choice. It just means you're translating, not upgrading.

---

## 2. One estate, drawn twice

[[CW chapter_wipe | id=S11 | chapter=2 | text="One estate, drawn twice" | hold=0.6 | sfx=whoosh | family=transition]]
[[PH photo | id=S12 | layout=photo_split | tag="Synthetic example" | text="A museum trust · six venues" | photo="Split: empty museum gallery with white walls and benches, no artworks identifiable, no people" | kw="empty museum gallery interior; gallery hall white" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%" | fallback="drawn illustration in house style: empty museum gallery with white walls and benches, gentle parallax" | family=photo]]
**MARK:** Here's what translating means in practice. A museum trust runs six venues on Maximo. Under one venue, the location tree has a gallery wing, a gallery room, a collections store, and three more nodes.
[[A02 architecture | id=S13 | layout=arch_tree | text="Maximo location tree" | motion="tree grows node by node: venue, gallery wing, climate zone, gallery room, loan exhibition, store, fire-door route" | beats=1.0;2.0;3.0;4.0;5.0;6.0 | family=drawn]]
A climate zone, which is really a system. A loan exhibition, an event that comes back every year, modelled as a location so work could be booked against it.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
And a fire-door inspection route, which is a sequence, not a place.
[[PF01 slide | layout=v1_pitfall | slide_style="multi-box slide in the version-1 house style (boxes, arrows, highlight bar), animated: boxes enter one by one on the spoken word, highlight moves to the item being named, boxes slide or scale" | id=S14 | text="'Loan Exhibition' became a building" | motion="card shakes; a building icon labelled 'Loan Exhibition' wobbles; flips to the fix" | sfx=tick | family=slide]]
The first mapping draft copied the tree one-to-one. MRI Evolution suddenly had buildings called Loan Exhibition and Fire Route.
[[+ step=2 | motion="highlight bar moves to the next box; the box just named scales up slightly"]]
Every report that counted buildings was wrong, and the help desk couldn't log a call against a real gallery room, because the room sat under a climate zone.
[[MG01 migration_path | id=S15 | layout=morph | text="Decide the role first" | steps="Building; Floor; Space; Asset group; Task reference; PPM schedule" | motion="tree nodes fly into a building-floor-room layout; three nodes peel off into side trays labelled asset group, task reference, PPM schedule" | beats=1.0;2.5;4.0;5.5 | family=drawn]]
The fix was one extra column. For every Maximo location, decide its target role first: building, floor, space, asset group, a reference on tasks, or a planned maintenance schedule.
[[+ step=2 | motion="climate zone lands in 'asset group'"]]
The climate zone became an asset group. The loan exhibition became a reference on tasks.
[[+ step=3 | motion="route lands in 'PPM schedule' covering door assets"]]
The fire-door route became a planned maintenance schedule covering a set of door assets. A week of workshops. Months saved.
[[K03 kinetic | id=S16 | layout=kt_plate | text="Role first. Fields second." | motion="plate flips in" | family=drawn]]
That's the difference between the two philosophies. Maximo is enterprise asset management: assets and locations, and a location is anything you can hang work on.
[[+ step=2 | motion="key phrase of the sentence punches in, replacing the previous words"]]
MRI Evolution is facilities management: site, building, floor, space, then the asset, close to the hierarchy in the UK government's own asset data standard.
[[+ step=3 | motion="key phrase of the sentence punches in, replacing the previous words"]]
Role first. Fields second.
[[PH photo | id=S16b | layout=photo_band | text="Assets and locations vs property and service" | photo="Band: building facade with plant on the roof, wide, no signage" | kw="building rooftop plant facade" | src="Pexels or Pixabay" | motion="slow pan right" | fallback="drawn illustration in house style: building facade with plant on the roof, gentle parallax" | family=photo]]
One more Maximo habit to watch: a single location can sit in several hierarchies at once, one per location system.
[[+ step=2 | motion="cut to a second framing of the same subject (tighter crop, slow push continues); caption updates to the phrase just spoken"]]
Electrical, mechanical, fire. In Maximo that's powerful. In a building-first model, only one of those hierarchies can be the spine.
[[+ step=3 | motion="cut to a second framing of the same subject (tighter crop, slow push continues); caption updates to the phrase just spoken"]]
Pick the primary system deliberately, and treat the others as attributes or asset groups.

---

## 3. What Evolution expects

[[CW chapter_wipe | id=S17 | chapter=3 | text="What Evolution expects" | hold=0.6 | sfx=whoosh | family=transition]]
[[A03 slide | layout=v1_flow | slide_style="version-1 box-and-arrow slide, animated: boxes enter left to right, arrows draw, highlight bar follows the narration" | id=S18 | text="Extract, cleanse, template, validate" | motion="four stages draw left to right; an import-template sheet icon fills at stage three; a green check at stage four" | beats=1.0;2.5;4.0;5.5 | family=slide]]
**MARK:** Public detail about MRI Evolution's internals is thin, so treat target discovery as a work package with its own owner.
[[+ step=2 | motion="highlight bar moves to the next box; the box just named scales up slightly"]]
Here's what is published. It's a hosted service on SQL SERVER, with separate production and test subscriptions.
[[+ step=3 | motion="template sheet fills"]]
MRI's own migration method is extract, cleanse, load into import templates, then upload and validate. So your pipeline's real job is to produce correct template files, and to read the results back.
[[+ step=4 | motion="green check"]]
Don't assume you'll get a database login on the target. Plan for templates in and exports out.
[[BR01 broll | id=S19 | layout=photo_band | text="Sprints, not a big bang" | broll="Wide: team planning board with sticky notes, hands only, no faces" | kw="sprint planning board sticky notes" | src="Pexels or Pixabay video" | motion="slow pan; band caption" | fallback="drawn illustration in house style: team planning board with sticky notes, gentle parallax" | family=photo]]
Delivery runs in sprints, and components can go live at the end of a sprint. That favours phasing by function or by building group.
[[+ step=2 | motion="cut to a second framing of the same subject (tighter crop, slow push continues); caption updates to the phrase just spoken"]]
Training is train-the-trainer by default, and end-user training is excluded unless you add it. Budget for it, or your help desk learns the system on Go-Live morning.
[[X01 slide | layout=v1_matrix | slide_style="multi-box slide in the version-1 house style (boxes, arrows, highlight bar), animated: boxes enter one by one on the spoken word, highlight moves to the item being named, boxes slide or scale" | id=S20 | text="What FM teams run on" | rows="Open help-desk calls; Cost codes; SFG20 schedules; Fault codes; Meter readings" | cols="Maximo home; Why it matters" | motion="rows build one by one with the Maximo table name on the left" | beats=1.0;2.0;3.0;4.0;5.0 | family=slide]]
Then there are the objects a generic migration plan forgets. Open help-desk calls, which in Maximo are service-request tickets, and which carry service-level clocks.
[[+ step=2 | motion="row 2"]]
Cost codes, from Maximo's general-ledger accounts, because finance reconciles value per code.
[[+ step=3 | motion="row 3 with a red statutory dot"]]
SFG20 maintenance schedules, where statutory tasks must be fully covered on day one. MRI and SFG20 describe an integration that brings schedules in through an API, which changes your load order.
[[+ step=4 | motion="row 4"]]
Fault codes, from Maximo's failure class, problem, cause and remedy.
[[+ step=5 | motion="row 5"]]
And meter readings, because usage-based maintenance needs the latest reading.
[[PH photo | id=S21 | layout=photo_frame | text="Menus can move" | photo="Framed: laptop on a desk showing a blurred generic dashboard, no brand, no text legible" | kw="laptop dashboard blurred desk" | src="Unsplash" | motion="Ken Burns 100 to 105%" | fallback="drawn illustration in house style: laptop on a desk showing a blurred generic dashboard, gentle parallax" | family=photo]]
One more practical point. MRI announced Evolution version seven in March twenty twenty-six, with a new navigation menu and in-app release notes.
[[+ step=2 | motion="cut to a second framing of the same subject (tighter crop, slow push continues); caption updates to the phrase just spoken"]]
Menus can move between your training and your Go-Live, so plan your training screenshots late. And list every Maximo report your people actually open.
[[+ step=3 | motion="cut to a second framing of the same subject (tighter crop, slow push continues); caption updates to the phrase just spoken"]]
Evolution's reporting is SQL Server Reporting Services and dashboards, with Agora Insights on top. Each report you depend on needs an owner and a destination, or it quietly disappears at Go-Live, and somebody notices at the first month-end.

---

## 4. What stays behind

[[CW chapter_wipe | id=S22 | chapter=4 | text="What stays behind" | hold=0.6 | sfx=whoosh | family=transition]]
[[C01 chart | id=S23 | layout=chart_duo | tag="Synthetic example" | text="Rows in source vs migrated" | motion="paired bars per object; source bars tall and grey; migrated bars short and teal; labels count up" | beats=1.0;2.0;3.0;4.0 | sfx=tick | family=drawn]]
**MARK:** Let's put numbers on it, with a synthetic estate. One million work orders, eighteen thousand migrate. Sixty thousand assets, forty-one thousand migrate.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
A hundred and fifty thousand purchase orders, about three thousand migrate.
[[+ step=3 | motion="help-desk calls pair builds: 420,000 vs 1,900"]]
And four hundred and twenty thousand help-desk calls, of which fewer than two thousand are still open.
[[M01 metric | id=S24 | layout=metric_dots | tag="Synthetic example" | text="Fewer than 2 in 100 work orders move" | motion="100 dots; two turn teal; the rest grey with an archive glyph" | beats=1.0;2.5 | family=drawn]]
Fewer than two in every hundred work orders move.
[[PX103 broll | id=SP103 | layout=photo_frame | text="The other ninety-eight still have to…" | broll="Server racks with blue light, slow dolly, no brand" | kw="server racks blue light data centre" | src="Pexels, Pixabay or Unsplash" | motion="slow Ken Burns 100 to 107%" | fallback="drawn illustration in house style: Server racks with blue light, gentle parallax" | family=photo]]
The other ninety-eight still have to be accounted for.
[[CN01 counters | id=S25 | layout=metric_cards | tag="Synthetic example" | text="Moved · Excluded · Rejected" | motion="three cards count up: 18,000 / 979,500 / 2,500; total card checks to 1,000,000" | beats=1.0;2.0;3.0;4.0 | sfx=tick | family=drawn]]
Each one is either excluded by a numbered rule that a business owner signed, or rejected with a logged reason.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
And in both cases, its key goes into an archive. Rejected doesn't mean lost, either. A rejected record has a reason, an owner and a date, and it either gets fixed and loaded next time, or it's excluded by a new rule.
[[K06 kinetic | id=S25b | layout=kt_stack | text="Moved · Excluded · Rejected" | motion="three words stack in teal, grey and red" | sfx=tick | family=drawn]]
Those three buckets are the whole game. Moved, excluded, rejected.
[[PX104 broll | id=SP104 | layout=photo_band | text="A ledger checks that the buckets…" | broll="Pipework and pumps in a clean plant room, no people" | kw="plant room pumps pipework; mechanical room pipes" | src="Pexels, Pixabay or Unsplash" | motion="slow Ken Burns 100 to 107%" | fallback="drawn illustration in house style: Pipework and pumps in a clean plant room, gentle parallax" | family=photo]]
A ledger checks that the buckets add up to the source, per object and per site, on every dry run.
[[+ step=2 | motion="cut to a second framing of the same subject (tighter crop, slow push continues); caption updates to the phrase just spoken"]]
That's how the auditor gets an answer in ten seconds: work order forty-four seventy-one, excluded by work-order rule one, completed in twenty nineteen, here's its row in the archive.
[[CH02 challenger | id=S26 | text="Why not keep the history in Evolution too?" | motion="question card; words appear with the voice" | family=drawn]]
**CHALLENGER:** Wouldn't it be simpler to bring the history across as well? Then nothing's left behind.
[[K04 kinetic | id=S27 | layout=kt_block | text="History you can't use is just weight." | motion="block text drops; 'weight' sinks a few pixels" | family=drawn]]
**MARK:** It sounds simpler. In practice, fifteen years of closed work in a CAFM system fills every list, slows every search, and maps badly, because the old statuses, trades and locations don't exist in the new model.
[[PX105 broll | id=SP105 | layout=photo_full | text="History belongs in an archive you…" | broll="Open-plan office at dusk, empty desks, city lights outside" | kw="empty open plan office dusk" | src="Pexels, Pixabay or Unsplash" | motion="slow Ken Burns 100 to 107%" | fallback="drawn illustration in house style: Open-plan office at dusk, gentle parallax" | family=photo]]
History belongs in an archive you can query, joined to current data in reporting. The last episode of the series builds exactly that.

---

## 5. Profile first

[[CW chapter_wipe | id=S28 | chapter=5 | text="Profile first" | hold=0.6 | sfx=whoosh | family=transition]]
[[CD01 code | id=S29 | layout=code_editor | lang=sql | label="Illustrative, confirm for your release" | text="Work orders by internal status and age" | motion="query types in; a result grid fades in below with age bands" | beats=1.5;3.5 | family=drawn]]
**MARK:** Before the first mapping workshop, profile the source on a read-only copy. Four queries tell you most of what you need.
[[+ step=2 | motion="highlight moves to the clause being described; the matching result rows pulse"]]
First, work orders by internal status, history flag and age band. If a row comes back with an empty internal status, that's a status with no synonym behind it.
[[+ step=3 | motion="highlight moves to the clause being described; the matching result rows pulse"]]
Write it down. It'll matter later.
[[A04 slide | id=S30 | layout=v1_layers | slide_style="version-1 multi-box slide: boxes enter one by one on the spoken word, highlight bar moves to the item being named, boxes slide and scale" | text="Hierarchy depth and location type" | motion="isometric layers stack per depth; colours by location type; one layer flashes amber where 'route' types appear" | beats=1.0;2.5;4.0 | family=slide]]
Second, the depth of the primary location hierarchy per site, broken down by location type.
[[+ step=2 | motion="amber layer"]]
That's your first hint of which nodes are places, and which are systems, routes or events wearing a location's clothes.
[[+ step=3 | motion="a loop arrow flashes red"]]
If the recursive query loops, that's a defect in the source. Fix it there.
[[CK01 slide | layout=v1_checklist | slide_style="multi-box slide in the version-1 house style (boxes, arrows, highlight bar), animated: boxes enter one by one on the spoken word, highlight moves to the item being named, boxes slide or scale" | id=S31 | text="The FM profile" | items="Open service requests by status; Open work without a failure class; GL accounts actually used; Long descriptions and attachments" | motion="items tick on the spoken word; progress ring fills" | family=slide]]
Third, the facilities objects: open service requests by status, open work orders with no failure class, and the general-ledger accounts actually used on open work and open orders.
[[+ step=2 | motion="highlight bar moves to the next box; the box just named scales up slightly"]]
That list is always shorter than the chart of accounts. Map what's used, not what exists. In a synthetic estate with four thousand general-ledger accounts on the books, open work and open orders used just three hundred and ten.
[[+ step=3 | motion="highlight bar moves to the next box; the box just named scales up slightly"]]
That's three hundred and ten decisions for finance, not four thousand, and it turns a month of mapping into two afternoons with the right person in the room.
[[+ step=4 | motion="highlight bar moves to the next box; the box just named scales up slightly"]]
The same goes for failure codes: if most open work has no failure class at all, your fault-code mapping is a design job, not a data job, and the reactive-work reports in the new system start from zero.
[[+ step=5 | motion="highlight bar moves to the next box; the box just named scales up slightly"]]
Fourth, the forgotten objects: long descriptions and attachments. The attachment table counts links, not files, so measure the file store separately, and count the broken links now, while they're cheap.
[[+ step=6 | motion="highlight bar moves to the next box; the box just named scales up slightly"]]
Finally, check the health of the source itself. Locations whose parent doesn't exist. Assets pointing at a location that was deleted.
[[+ step=7 | motion="highlight bar moves to the next box; the box just named scales up slightly"]]
Work orders on a site nobody uses. Every one of those is a record that will be rejected at load, so it's far cheaper to find it in week two than in dry run three.
[[PH photo | id=S32 | layout=photo_full | text="Owners, not just analysts" | photo="Full-bleed: meeting table with laptops and printed charts, hands only, no faces" | kw="meeting table charts hands laptops" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 107%" | fallback="drawn illustration in house style: meeting table with laptops and printed charts, gentle parallax" | family=photo]]
And then put names against the data. A data owner for each object, including finance and the help desk.
[[+ step=2 | motion="cut to a second framing of the same subject (tighter crop, slow push continues); caption updates to the phrase just spoken"]]
A records manager for the archive. A migration lead who owns the ledger. Without owners, every one of these queries is just an interesting spreadsheet.

---

## 6. The route through the series

[[CW chapter_wipe | id=S32b | chapter=6 | text="The route through the series" | hold=0.6 | sfx=whoosh | family=transition]]
[[T01 timeline | id=S32c | layout=route_bar | text="Six stages" | steps="Scope; Mapping and load order; Architecture and cost; Reconciliation; Predict day one; Archive and retire" | motion="route bar draws; six stations light one by one with their episode titles (no numbers)" | beats=1.0;2.0;3.0;4.0;5.0;6.0 | family=drawn]]
**MARK:** Here's the route from here. Scope comes first: which records move, written as rules a business owner can sign.
[[+ step=2 | motion="station 2"]]
Then mapping and load order: where each object lands, and in what sequence, so nothing loads before the records it points to.
[[+ step=3 | motion="station 3"]]
Then architecture and cost: the tools, the staging area, and the honest cost of dual running.
[[+ step=4 | motion="station 4"]]
Then reconciliation, the ledger that proves it.
[[+ step=5 | motion="station 5"]]
Then six queries that predict what breaks on day one.
[[+ step=6 | motion="station 6 with an archive icon"]]
And finally, archiving what stayed behind and switching Maximo off, safely.

---

## 7. Recap

[[CW chapter_wipe | id=S33 | chapter=7 | text="Recap" | hold=0.6 | sfx=whoosh | family=transition]]
[[P02 presenter | id=S34 | slot=[MARK ON SCREEN] | layout=recap_site | text="Key takeaways" | items="Translation, not upgrade; The source gets no new fixes: keep dual running short; Role first, fields second; Templates in, exports out; Every record says where it went" | motion="recap cards stack beside the name card" | family=drawn]]
**MARK:** So. This is a translation, not an upgrade. Check your support position before you plan dual running: the system you're leaving gets no new fixes. Decide each location's role before its fields.
[[PX106 broll | id=SP106 | layout=photo_split | text="Expect import templates in and exports…" | broll="Abstract network of light points over a dark city at night" | kw="network connections city night abstract" | src="Pexels, Pixabay or Unsplash" | motion="slow Ken Burns 100 to 107%" | fallback="drawn illustration in house style: Abstract network of light points over a dark city at night, gentle parallax" | family=photo]]
Expect import templates in and exports out. And make sure every record can say where it went, so the auditor's question takes ten seconds, not ten days.
[[+ step=2 | motion="cut to a second framing of the same subject (tighter crop, slow push continues); caption updates to the phrase just spoken"]]
Run the four profiling queries this week, on a copy. They cost an afternoon, and they'll change your plan.
[[K05 kinetic | id=S35 | layout=kt_center | text="The status called 'Done'." | motion="the word 'Done' appears in quotes, then a red question mark replaces the full stop" | sfx=tick | family=drawn]]
Next time: scope. How one status called Done, which wasn't, nearly left nine hundred live jobs behind, and how to write scope rules a business owner can sign.
[[E01 end_card | id=S36 | text="Thanks for watching" | next="The status called 'Done' that wasn't: scope rules and the exclusion register" | author="Flavio Negri, SCAITECHS LTD" | ai_notice="Presented by an AI-generated presenter" | disclaimer="Synthetic examples. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice. MRI Software is not affiliated with SCAITECHS LTD." | hold=20 | family=transition]]
The full article, with every query, is on the SCAITECHS website. Thanks for watching.

---

## Data payloads (YAML, keyed by scene id)

```yaml
data:
  S01: {from: 1000000, to: 18000}
  S08:
    bars: [{label: "Base support", from: "2022", to: "2025-09-30"}, {label: "Extended (7.6.1.3+ only)", from: "2025-10", to: "2026-09-30", hatched: true}, {label: "Sustained: no new fixes", from: "2025-10", to: "up to 2030-09-30", dashed: true}]
    marker: {label: "Today", at: "2026-12"}
  S13:
    tree: ["VENUE-03", ["V03-GAL", ["V03-GAL-HVAC-Z1", "V03-GAL-G01", "V03-GAL-LOAN"]], "V03-STORE", "V03-ROUTE-FIRE"]
  S23:
    synthetic: true
    groups: ["Work orders", "Assets", "Purchase orders", "Help-desk calls"]
    series: [{name: "In source", values: [1000000, 60000, 150000, 420000]}, {name: "Migrated", values: [18000, 41000, 3100, 1900]}]
  S25: {synthetic: true, counters: [{label: "Moved", value: 18000}, {label: "Excluded by rule", value: 979500}, {label: "Rejected", value: 2500}]}
  S29:
    code: |
      SELECT s.maxvalue AS internal_status, w.historyflag, age_band, COUNT(*)
      FROM workorder w
      LEFT JOIN (SELECT DISTINCT value, maxvalue FROM synonymdomain
                 WHERE domainid = 'WOSTATUS') s ON s.value = w.status
      WHERE w.istask = 0
      GROUP BY s.maxvalue, w.historyflag, age_band;
```
