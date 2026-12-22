---
title: a2_evom_ep06 scene-cue script v4.0 (Visual Standard v3 engine + 22 Dec addendum)
series: "Maximo to MRI Evolution migration"
episode_title: "Predict day one"
presenter: Mark
clearance: public
author: Flavio Negri
standard: SCAITECHS Video Visual Standard v3 (engine branch visual-v3-engine); 22 Dec addendum (families drawn | photo | slide)
identity: "hero diagram = Monday-morning calendar buried by task cards, then rewound into three trays; opening = help-desk screen counter racing to 3,400; motif = weather-radar sweep; accent = alert red #C62828 with calm teal"
---

# Predict day one

## How to read this file

- Same format as MAS92_Ep00_SceneCues_v3.1. Cues are stripped before TTS; `[[+ ...]]` is a build step on the next word.
- Every scene carries `family=drawn | photo | slide` (chapter wipes and end card = transition). Never more than two scenes in a row from one family. Photo scenes carry a stock query (`kw`) and a drawn `fallback`. `slide` = version-1-style multi-box slide, animated (boxes enter one by one, highlight moves).
- Speakers: `MARK` (AI-generated presenter), `CHALLENGER` (placeholder; voice and name for Flavio to confirm).
- Scenarios are synthetic and tagged "Synthetic example" on screen. SQL panels labelled "Illustrative, confirm for your release". No episode numbers on screen.
- Asset policy: Pexels, Pixabay or Unsplash only; no identifiable faces, no logos, no real sites.

---

## 0. Cold open

[[H01 hook_burst | id=S01 | text="07:40 · Monday" | motion="a help-desk screen counter races from 0 to 3,400 overdue; red rows pour down the screen; at 3.2 s the counter freezes" | beats=0.8;1.6;2.4;3.2 | sfx=whoosh | family=drawn]]
**MARK:** Seven forty, the first Monday after Go-Live. Three thousand four hundred overdue maintenance tasks.
[[PH01 photo | id=S02 | layout=photo_full | pip=true | lower_third="Mark · AI-generated presenter · SCAITECHS Academy (4 s)" | text="Nothing failed" | photo="Full-bleed: empty help-desk office early morning, screens on, chairs empty, no faces" | kw="empty help desk office morning screens" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 107%; Mark PiP name card bottom right" | family=photo | fallback="drawn illustration in house style: help-desk office with glowing screens at dawn, gentle parallax"]]
And nothing in the migration had failed. I'm Mark, an AI-generated presenter. MRI Software isn't affiliated with SCAITECHS; we name MRI Evolution only as the target of a migration.
[[R01 timeline | id=S03 | layout=roadmap_rail | text="Six queries" | steps="Overdue schedules; Zombie calls; Duplicate buildings; Risky characters; Spreadsheet damage; Text too long" | motion="rail draws; six stations pop, each with a small radar blip" | beats=0.6;1.4;2.2;3.0;3.8;4.6 | family=drawn]]
This episode is a pre-flight check. Six queries you can run on a copy of Maximo this week, each one predicting a specific thing that will go wrong on day one, and who should decide what to do about it.

---

## 1. Monday morning

[[CW chapter_wipe | id=S04 | chapter=1 | text="Monday morning" | hold=0.6 | sfx=whoosh | motion="0.6 s radar-sweep wipe, red" | family=transition]]
[[PH02 photo | id=S05 | layout=photo_split | tag="Synthetic example" | text="A leisure-centre chain" | photo="Split: indoor swimming pool empty, early light, no people" | kw="indoor swimming pool empty morning" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%" | family=photo | fallback="drawn illustration in house style: leisure-centre pool hall, gentle parallax"]]
**MARK:** Here's the story, a synthetic case built from patterns that repeat everywhere. A leisure-centre chain moves from Maximo to MRI Evolution over a weekend.
[[+ step=2 | motion="cut to a second framing of the same subject (tighter crop, slow push continues); caption updates to the phrase just spoken"]]
The ledger closes. Every check passes. On Monday at seven forty, the help desk opens the new system and finds three thousand four hundred overdue planned-maintenance tasks.
[[A01 architecture | id=S06 | layout=arch_map | text="Where 3,400 came from" | motion="three source streams flow into one red pool: 'checks done on paper', 'kit sold two years ago', 'last-done date never recorded'" | beats=1.0;2.5;4.0 | family=drawn]]
The weekend's first scheduling run had done exactly what it was told. Hundreds of schedules had been overdue in Maximo for months. Pool-plant checks that were actually being done on paper.
[[+ step=2 | motion="stream 2"]]
Gym-equipment inspections for kit sold two years earlier.
[[+ step=3 | motion="stream 3"]]
A block of water-hygiene tasks whose last-done date had never been recorded. Maximo had lived with them quietly, for years.
[[+ step=4 | motion="highlight moves to the element just named; next label slides in"]]
Its own scheduler had been tuned, filtered and worked around until nobody saw them any more.
[[BR01 broll | id=S07 | layout=photo_band | text="Every engineer's list. The self-service portal." | broll="Close-up: hand holding a phone with a long blurred task list, no face, no app branding" | kw="hand phone scrolling list closeup" | src="Pexels or Pixabay video" | motion="slow push-in" | family=photo | fallback="drawn illustration in house style: phone with an endless task list, gentle parallax"]]
The new system turned each one into a live, overdue task. On every engineer's mobile list. And on the self-service portal, where compliance suddenly looked catastrophic.
[[K01 kinetic | id=S08 | layout=kt_center | text="Migrated faithfully. That was the problem." | motion="two lines; 'faithfully' in teal, 'problem' in red" | sfx=tick | family=drawn]]
The data was migrated faithfully. That was the problem.
[[SL01 slide | id=S09 | layout=v1_boxes | slide_style="version-1 multi-box slide: boxes enter one by one on the spoken word, highlight bar moves to the item being named" | text="Dry runs test content. Day one tests behaviour." | boxes="Schedulers generate work; SLA clocks tick; Devices sync; Portals publish; People search" | family=slide]]
Dry runs prove that data arrives. They rarely prove what the target does with it once live processes start.
[[+ step=2 | motion="highlight bar moves to the next box; the box just named scales up slightly"]]
Schedulers generate work. Service-level clocks tick. Devices sync. Portals publish. People search. So for each query, the question isn't "is this data wrong?" It's "what will the new system do with it on Monday morning?"
[[A02 architecture | id=S09b | layout=arch_iso | text="Who sees what, first" | motion="isometric stack: scheduler → task lists → engineer phones → help-desk views → self-service portal; each layer lights as named" | beats=1.0;2.0;3.0;4.0 | family=drawn]]
And think about who sees it first. The scheduler runs overnight. By six, engineers' phones have synced their lists.
[[+ step=2 | motion="help-desk layer"]]
By eight, the help desk is looking at its queues.
[[+ step=3 | motion="portal layer glows red"]]
And by nine, the area managers are looking at the portal. Every query in this episode is about getting to that nine o'clock moment without a surprise.

---

## 2. Overdue schedules

[[CW chapter_wipe | id=S10 | chapter=2 | text="Overdue schedules" | hold=0.6 | sfx=whoosh | family=transition]]
[[CD01 code | id=S11 | layout=code_editor | lang=sql | label="Illustrative, confirm for your release" | text="Query one: PPM flood risk" | motion="query types in; result grid: per site, active, overdue 30 days+, no next date, never run, suspicious weeks; the overdue column flashes red" | beats=1.5;3.5;5.0 | family=drawn]]
**MARK:** Query one. For every active schedule, per site: how many are overdue by more than thirty days, how many have no next date, how many have never run at all.
[[+ step=2 | motion="highlight moves to the clause being described; the matching result rows pulse"]]
And one more column: schedules set to three, six or twelve weeks. One detail in the query itself: test the schedule's status on its internal value, not the label people see, exactly as the scope rules do.
[[+ step=3 | motion="highlight moves to the clause being described; the matching result rows pulse"]]
A site that renamed active to live would otherwise vanish from the count, and its overdue schedules with it.
[[PH03 photo | id=S12 | layout=photo_frame | text="3 weeks or a quarter?" | photo="Framed: wall planner calendar with coloured markers, no text legible" | kw="wall planner calendar markers" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%" | family=photo | fallback="drawn illustration in house style: wall planner with coloured blocks, gentle parallax"]]
Why those? Because in many estates, a task every three weeks is really a quarterly task, keyed with the wrong unit.
[[+ step=2 | motion="cut to a second framing of the same subject (tighter crop, slow push continues); caption updates to the phrase just spoken"]]
Every six weeks is really six-monthly. Check each one against the SFG20 schedule it's meant to follow.
[[+ step=3 | motion="cut to a second framing of the same subject (tighter crop, slow push continues); caption updates to the phrase just spoken"]]
Get this wrong and the damage runs the other way from the Monday flood: a quarterly inspection quietly becomes a three-weekly one, engineers get four times the work, and contractor invoices follow.
[[+ step=4 | motion="cut to a second framing of the same subject (tighter crop, slow push continues); caption updates to the phrase just spoken"]]
Or an annual statutory test becomes every twelve weeks, and nobody questions it because it's never late.
[[C01 chart | id=S13 | layout=chart_stack | tag="Synthetic example" | text="Overdue by site" | motion="stacked bars per centre: overdue, never run, no next date; one centre towers above the rest" | beats=1.0;2.0;3.0 | sfx=tick | family=drawn]]
In the leisure chain, this query six weeks earlier would have shown about three thousand four hundred schedules overdue by more than thirty days, and roughly nine hundred that had never run at all.
[[SL02 slide | id=S14 | layout=v1_trays | slide_style="version-1 three-column slide with headers; cards slide into each column as named; highlight bar follows" | text="Reset · Catch-up · Retire" | boxes="Reset: work done, date not recorded; Catch-up: one task, realistic date; Retire: asset gone, schedule obsolete" | family=slide]]
With the planning lead, give each overdue schedule one of three treatments. Reset, when the work is being done and the last-done date simply wasn't recorded: load it with an evidenced date, and the next due date follows.
[[+ step=2 | motion="catch-up column fills"]]
One catch-up task, when the work is genuinely overdue: a single task with a realistic target date, not the whole backlog.
[[+ step=3 | motion="retire column fills"]]
Or retire, when the asset's gone or the schedule's obsolete: exclude it by rule, and archive it.
[[CH01 challenger | id=S15 | text="Can't we just reset everything to today?" | motion="question card; words appear with the voice" | family=drawn]]
**CHALLENGER:** Wouldn't it be simpler to reset every due date to Go-Live day and start clean?
[[PH04 photo | id=S16 | layout=photo_full | text="Statutory means evidence" | photo="Full-bleed: water-tank inspection hatch in a plant room, no people" | kw="water tank plant room inspection" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 108%" | family=photo | fallback="drawn illustration in house style: plant-room water tank with inspection hatch, gentle parallax"]]
**MARK:** Simpler, yes. Honest, no. For statutory schedules, the ones SFG20 marks red, a reset needs evidence that the work was done.
[[+ step=2 | motion="cut to a second framing of the same subject (tighter crop, slow push continues); caption updates to the phrase just spoken"]]
Without it, resetting the date hides a compliance gap inside your migration. The honest outcome is a catch-up task, and a compliance conversation before Go-Live, not after.
[[M01 metric | id=S17 | layout=metric_dots | tag="Synthetic example" | text="2 days of review vs 3 weeks of clean-up" | motion="two dots grow into bars: review 2 days (teal), clean-up 3 weeks (red)" | beats=1.0;2.5 | sfx=tick | family=drawn]]
The planning review takes about two days. The Monday incident took three weeks to clear.
[[K04 kinetic | id=S17b | layout=kt_plate | text="Two days now, or three weeks later." | motion="plate flips; 'now' in teal" | sfx=tick | family=drawn]]
And notice who does the work. The analyst runs the query in ten minutes. The planning lead makes the decisions.
[[+ step=2 | motion="key phrase of the sentence punches in, replacing the previous words"]]
That's the pattern for all six: analysts find, owners decide. If you hand an owner a list of three thousand schedules the week before cut-over, they can't decide well.
[[+ step=3 | motion="key phrase of the sentence punches in, replacing the previous words"]]
Hand it to them six weeks out, sorted by site and by statutory flag, and they can.

---

## 3. Zombie calls

[[CW chapter_wipe | id=S18 | chapter=3 | text="Zombie calls" | hold=0.6 | sfx=whoosh | family=transition]]
[[BR02 broll | id=S19 | layout=photo_split | text="Open for months. Touched by nobody." | broll="Close-up: dusty in-tray with old paper forms, nothing legible" | kw="dusty in tray paper forms" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%" | family=photo | fallback="drawn illustration in house style: in-tray with forgotten forms, gentle parallax"]]
**MARK:** Query two: zombie help-desk calls. Service requests that are still open, logged more than ninety days ago, with no work-log activity for sixty days.
[[+ step=2 | motion="cut to a second framing of the same subject (tighter crop, slow push continues); caption updates to the phrase just spoken"]]
Ninety and sixty are starting points, not rules. Tune them to your service levels: an estate with a lot of planned project work may have legitimate calls open for months.
[[+ step=3 | motion="cut to a second framing of the same subject (tighter crop, slow push continues); caption updates to the phrase just spoken"]]
The point is to produce a list a human can review, not to close anything automatically.
[[CD02 code | id=S20 | layout=code_terminal | lang=sql | label="Illustrative, confirm for your release" | text="Query two: open, old, silent" | motion="query runs; a list of calls with 'last activity' dates appears; a breach badge lights on each" | beats=1.5;3.0 | family=drawn]]
These are usually finished work that nobody closed. And here's the catch. You must migrate open calls with their original dates, or your service-level reporting is fiction.
[[+ step=2 | motion="highlight moves to the clause being described; the matching result rows pulse"]]
So every zombie arrives in the new system already breached, on the dashboards and on the portal your customers and managers read.
[[SL03 slide | id=S21 | layout=v1_flow | slide_style="version-1 box-and-arrow slide: boxes enter left to right, arrows draw, highlight follows" | text="Close-out campaign" | boxes="List; Close what's done; Re-prioritise what's real; Migrate with true dates; Brief managers and the board" | family=slide]]
So before the freeze, the help-desk lead runs a close-out campaign on that list. Close what's done.
[[+ step=2 | motion="highlight bar moves to the next box; the box just named scales up slightly"]]
Re-prioritise what's real. What remains migrates with its true dates, and a line in the Go-Live briefing, so nobody's surprised by the breach count on Monday.
[[K05 kinetic | id=S21b | layout=kt_center | text="Close before you move." | motion="words punch in" | family=drawn]]
A useful side effect: a close-out campaign shrinks your open-call migration, often by a third or more, and every call you don't migrate is one fewer chance of a wrong date, a wrong priority, or a wrong building.
[[+ step=2 | motion="key phrase of the sentence punches in, replacing the previous words"]]
In the leisure chain, the zombie list held about six hundred calls. Four hundred and fifty were finished work, closed in two afternoons.
[[+ step=3 | motion="key phrase of the sentence punches in, replacing the previous words"]]
Ninety were real and got new priorities. Sixty were duplicates of other calls. Without the campaign, all six hundred would have opened Monday as breaches.

---

## 4. Duplicate buildings

[[CW chapter_wipe | id=S22 | chapter=4 | text="Duplicate buildings" | hold=0.6 | sfx=whoosh | family=transition]]
[[PH05 photo | id=S23 | layout=photo_band | text="One building, two records" | photo="Band: two identical office building entrances side by side, no signage" | kw="two identical building entrances" | src="Pexels or Unsplash" | motion="slow pan" | family=photo | fallback="drawn illustration in house style: one building drawn twice with a dotted outline, gentle parallax"]]
**MARK:** Query three: probable duplicate buildings. Same normalised name, same organisation, two different location codes, both with the building role.
[[+ step=2 | motion="cut to a second framing of the same subject (tighter crop, slow push continues); caption updates to the phrase just spoken"]]
Show the service address next to each, if you have one, to help the owner decide.
[[CP01 comparison | id=S24 | text="Half the assets here, half there" | left="Building A: 140 assets, 3 calls" | right="Building A (2): 120 assets, 0 calls" | motion="split screen; an engineer icon walks to the wrong side; then both merge into one with an alias tag" | family=drawn]]
These usually come from two teams, or from an acquisition years ago. In the target, half the assets sit under one record and half under the other.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
The help desk logs a call against whichever comes first in the search list, and the engineer goes to the wrong plant room.
[[+ step=3 | motion="highlight moves to the element just named; next label slides in"]]
Twice, usually, before anyone works out why. The fix is a merge in the role and mapping tables, a surviving code, and an alias recorded against it.
[[MG01 migration_path | id=S24b | layout=morph | text="Merge with an alias" | steps="Two codes; One survivor; Alias recorded; Assets re-pointed" | motion="two building tokens slide together; the loser's code becomes a small alias tag on the survivor; asset tokens re-point" | beats=1.0;2.0;3.0;4.0 | family=drawn]]
The order matters. First the owner chooses which code survives.
[[+ step=2 | motion="survivor glows"]]
Then the other code is recorded as an alias against the survivor's legacy reference, so anyone searching for the old code still finds the building.
[[+ step=3 | motion="assets re-point"]]
And then every asset, schedule and open call that pointed at the old code is re-pointed in the mapping, before the load, not after.

---

## 5. Characters and spreadsheets

[[CW chapter_wipe | id=S25 | chapter=5 | text="Characters and spreadsheets" | hold=0.6 | sfx=whoosh | family=transition]]
[[SL04 slide | id=S26 | layout=v1_grid | slide_style="version-1 grid of boxes: each risky character appears in its own box, then a red border pulses" | text="Valid here. Broken there." | boxes="é ñ ü; £ €; curly quotes; tab; line break" | family=slide]]
**MARK:** Query four: characters that won't survive a round trip. Accented names. Pound and euro signs. Curly quotes pasted from email. Tabs and line breaks inside descriptions. They're all valid in Maximo.
[[K02 kinetic | id=S27 | layout=kt_stack | text="Encoding · Quoting · Tabs · Line breaks" | motion="four words stack with a tick each" | sfx=tick | family=drawn]]
They break when a template file is saved in the wrong encoding, when a parser meets an unexpected line break, or when a tab shifts every column one place to the right.
[[+ step=2 | motion="key phrase of the sentence punches in, replacing the previous words"]]
Agree one encoding, quote every text field, replace tabs, decide per field whether line breaks stay. Then round-trip these exact records through a dry run and compare fingerprints.
[[+ step=3 | motion="key phrase of the sentence punches in, replacing the previous words"]]
The records this query finds are your best test cases, because they're the ones most likely to break.
[[+ step=4 | motion="key phrase of the sentence punches in, replacing the previous words"]]
Put twenty of them in every dry run on purpose, and check them by eye in the target as well as by hash.
[[PH06 photo | id=S28 | layout=photo_full | text="Somebody will open it in a spreadsheet" | photo="Full-bleed: laptop screen with a blurred grid of cells, coffee cup, no brand" | kw="laptop spreadsheet blurred desk coffee" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 107%" | family=photo | fallback="drawn illustration in house style: laptop showing a grid of cells, gentle parallax"]]
Query five: codes a spreadsheet will damage. Because somebody, somewhere, will open a template file in a spreadsheet, just to check it.
[[CD03 code_diff | id=S29 | layout=code_swap | lang=text | label="Illustrative" | text="Before and after 'just checking'" | motion="00412 becomes 412; 3E10 becomes 30000000000; 12-10-07 becomes a date; each flips with a red flash" | beats=1.0;2.0;3.0 | sfx=tick | family=drawn]]
Asset zero zero four one two becomes four hundred and twelve. Code three E ten becomes thirty billion.
[[+ step=2 | motion="highlight moves to the changed line being described"]]
Twelve, ten, oh seven becomes a date. Save, upload, and the legacy reference no longer matches anything. The query looks for leading zeros, long numbers, anything that looks like scientific notation or a date, on assets, locations, items, cost codes and suppliers.
[[CH02 challenger | id=S30 | text="Business users need to review the files, though." | motion="question card; words appear with the voice" | family=drawn]]
**CHALLENGER:** But the data owners want to review the files. In a spreadsheet. That's how they work.
[[SL05 slide | id=S31 | layout=v1_rules | slide_style="version-1 rule slide: three numbered boxes slide in, the third flashes red" | text="Spreadsheet rules" | boxes="Review copy: every column typed as text; Load files: never opened in a spreadsheet; Reviewed copy: never loaded back" | family=slide]]
**MARK:** Then give them a review copy, generated with every column typed as text. Never open the load files themselves. And never, ever load the reviewed copy back.
[[K06 kinetic | id=S31b | layout=kt_block | text="Review a copy. Load the original." | motion="block text; 'copy' and 'original' in different colours" | sfx=tick | family=drawn]]
It sounds pedantic. It's the single most common way a clean dry run turns into a messy production load: one helpful person, one quick fix in a spreadsheet, one file saved over the one the pipeline produced.

---

## 6. Text too long

[[CW chapter_wipe | id=S32 | chapter=6 | text="Text too long" | hold=0.6 | sfx=whoosh | family=transition]]
[[PH07 photo | id=S33 | layout=photo_frame | text="Isolate at panel B before…" | photo="Framed: electrical distribution panel with lockout tag, no brand, no face" | kw="electrical panel lockout tag" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%" | family=photo | fallback="drawn illustration in house style: electrical panel with a lockout tag, gentle parallax"]]
**MARK:** Query six: text longer than the target allows. Long descriptions on in-scope work, and above all on job plans and job tasks, because task instructions are where long text matters most.
[[CN01 counters | id=S34 | layout=metric_cards | tag="Synthetic example" | text="Over the limit" | motion="cards count up: work orders 1,240; job tasks 312; longest 4,800 characters" | beats=1.0;2.0;3.0 | family=drawn]]
If the target field is shorter than the source, an import either rejects the row or truncates it silently.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
Silent truncation of a safety instruction, "isolate at panel B before", and then nothing, is the worst outcome on this entire list.
[[K03 kinetic | id=S35 | layout=kt_block | text="Never truncate an instruction." | motion="block text; 'never' in red" | family=drawn]]
Confirm target field lengths with MRI for your release. Move over-length text to an attached document or a field that takes it, log every case, and never truncate instructions without the planning lead's sign-off.
[[+ step=2 | motion="key phrase of the sentence punches in, replacing the previous words"]]
The easiest way to find the real limits is empirical: load a test record with a deliberately long text into the test environment, then export it back and measure what survived.
[[+ step=3 | motion="key phrase of the sentence punches in, replacing the previous words"]]
It takes ten minutes, and it beats any assumption.
[[BR03 broll | id=S36 | layout=photo_split | text="Rehearse the first Monday" | broll="Wide: engineer from behind walking down a plant-room aisle with a tablet" | kw="engineer back view plant room tablet" | src="Pexels or Pixabay video" | motion="slow dolly" | family=photo | fallback="drawn illustration in house style: engineer silhouette with tablet in a plant room, gentle parallax"]]
Then rehearse day one itself, once, in test, after your final dry run. Run the first maintenance generation.
[[+ step=2 | motion="cut to a second framing of the same subject (tighter crop, slow push continues); caption updates to the phrase just spoken"]]
Open the help desk's main views. Sync one engineer's device. Open the self-service portal. Count what appears.
[[+ step=3 | motion="cut to a second framing of the same subject (tighter crop, slow push continues); caption updates to the phrase just spoken"]]
Write each number down, next to the name of the person who'll see it first.
[[SL06 slide | id=S37 | layout=v1_triage | slide_style="version-1 three-row triage slide: rows enter top to bottom, colour bars grow" | text="Triage what remains" | boxes="Blocking: fix or roll back; Major: week one, named owner; Minor: backlog" | family=slide]]
If any number surprises the people who'll see it on Monday, you've found your incident a week early.
[[+ step=2 | motion="highlight bar moves to the next box; the box just named scales up slightly"]]
Triage what remains: blocking means fix before Go-Live or roll back, major means week one with a named owner, minor goes on the backlog.

---

## 7. Recap

[[CW chapter_wipe | id=S38 | chapter=7 | text="Recap" | hold=0.6 | sfx=whoosh | family=transition]]
[[P02 presenter | id=S39 | slot=[MARK ON SCREEN] | layout=recap_site | text="Key takeaways" | items="Overdue: reset, catch-up, retire; Zombie calls closed before the freeze; Duplicate buildings merged; One encoding, no spreadsheets; Never truncate instructions; Rehearse Monday" | motion="recap cards stack beside the name card" | family=drawn]]
**MARK:** So. Data can be right and day one can still fail, because Maximo's quiet workarounds become the new system's loud defaults.
[[+ step=2 | motion="next recap card or key phrase highlights beside the name card"]]
Sort overdue schedules into reset, catch-up and retire, with evidence for anything statutory. Close zombie calls before the freeze.
[[+ step=3 | motion="next recap card or key phrase highlights beside the name card"]]
Merge duplicate buildings. Agree one encoding and keep load files away from spreadsheets. Never truncate an instruction. And rehearse Monday, not just the weekend.
[[+ step=4 | motion="next recap card or key phrase highlights beside the name card"]]
Run these six queries at least six weeks before cut-over, because the owners need time to decide.
[[+ step=5 | motion="next recap card or key phrase highlights beside the name card"]]
Six queries, six owners, one rehearsal. That's the difference between a Monday that makes the news inside the company, and one nobody remembers.
[[PH08 photo | id=S40 | layout=photo_full | text="Two years later, the insurer called." | photo="Full-bleed: fire-suppression sprinkler pipes on a warehouse ceiling, no people" | kw="sprinkler pipes ceiling warehouse" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 107%; a phone icon rings once" | sfx=tick | family=photo | fallback="drawn illustration in house style: ceiling sprinkler pipework, gentle parallax"]]
Next time, the last step: archiving everything that stayed behind, and switching Maximo off. And the day, two years later, when an insurer called.
[[E01 end_card | id=S41 | text="Thanks for watching" | next="Two years later, the insurer called: archiving and retiring Maximo" | author="Flavio Negri, SCAITECHS LTD" | ai_notice="Presented by an AI-generated presenter" | disclaimer="Synthetic examples. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice. MRI Software is not affiliated with SCAITECHS LTD." | hold=20 | family=transition]]
The full article, with all six queries, is on the SCAITECHS website. Thanks for watching.

---

## Data payloads (YAML, keyed by scene id)

```yaml
data:
  S01: {synthetic: true, overdue: 3400}
  S11:
    code: |
      SELECT pm.siteid, COUNT(*) AS active,
        SUM(CASE WHEN pm.nextdate < DATEADD(day,-30,GETDATE()) THEN 1 ELSE 0 END) AS overdue_30d,
        SUM(CASE WHEN pm.nextdate IS NULL THEN 1 ELSE 0 END) AS no_next_date,
        SUM(CASE WHEN pm.laststartdate IS NULL AND pm.lastcompdate IS NULL THEN 1 ELSE 0 END) AS never_run,
        SUM(CASE WHEN pm.frequnit='WEEKS' AND pm.frequency IN (3,6,12) THEN 1 ELSE 0 END) AS odd_weeks
      FROM pm
      WHERE EXISTS (SELECT 1 FROM synonymdomain s WHERE s.domainid = 'PMSTATUS'
                    AND s.value = pm.status AND s.maxvalue = 'ACTIVE')
      GROUP BY pm.siteid;
  S13: {synthetic: true, sites: ["Centre A", "Centre B", "Centre C", "Centre D", "Centre E"], overdue: [410, 380, 1720, 450, 440], never_run: [90, 110, 420, 140, 140]}
  S17: {synthetic: true, review_days: 2, cleanup_weeks: 3}
  S20:
    code: |
      SELECT t.ticketid, t.status, t.reportdate, MAX(wl.createdate) AS last_activity
      FROM ticket t LEFT JOIN worklog wl ON wl.recordkey = t.ticketid AND wl.class = 'SR'
      WHERE t.class = 'SR' AND t.historyflag = 0 AND t.reportdate < DATEADD(day,-90,GETDATE())
      GROUP BY t.ticketid, t.status, t.reportdate
      HAVING MAX(wl.createdate) IS NULL OR MAX(wl.createdate) < DATEADD(day,-60,GETDATE());
  S29: {pairs: [["00412", "412"], ["3E10", "30000000000"], ["12-10-07", "12/10/2007"]]}
  S34: {synthetic: true, counters: [{label: "Work orders over limit", value: 1240}, {label: "Job tasks over limit", value: 312}, {label: "Longest (characters)", value: 4800}]}
```
