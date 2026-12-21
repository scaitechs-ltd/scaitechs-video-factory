---
peer_review: PeerReview_EVO_Ep11_v1.0 (21 Dec 2026, Team account peer-review worker P1): script v2.0 unchanged; scene plan v3.2 supersedes EVO_Ep11_SceneCues_v3.1.md
clearance: public
title: EVO_Ep11 scene-cue script v3.2 (Visual Standard v3)
source: EVO_Ep11_Script_v2.0.md (Drive 1Mpm9LxpT4E1Zk4zipyaTxCAc9rM35l3Q, unchanged in peer review), narration identical word for word (validated)
standard: SCAITECHS Video Visual Standard v3.0 (Google Doc 1BIXWjKjfh6n6vQV9igEocVCNI_J-6vxtkxPTyZ2a8DI)
job: J09, 20 Dec 2026; v3.1 upgrade 21 Dec 2026 (day-run worker D5)
upgrade: "v3.1 replaces every scene marked Derived from narration with a concrete visual (diagram, comparison, payload table, code or config window, timeline, checklist) built only from facts in the source script; upgraded scenes carry upgraded_v3.1=yes. Narration unchanged word for word. v3.0 is kept unchanged."
method: "Automated cue pre-pass (Claude, rule-based on the catalogue trigger column, Standard 3.2 'auto-cueing'), validated by j09_validate.py. Stored as a new version; the source script is not changed. The Gemini visual rubric and Claude frame check still apply before render."
---

# Moving Data Into MRI Evolution From Any Source System

**Episode:** EVO_Ep11. **Source format:** R01 (paragraph narration, one SCREEN per chapter with word-for-word anchors).
**Area:** Area 1, CAFM / EAM. **Presenter:** Ada (AI-generated presenter, labelled as AI on screen; on camera HeyGen Antonia, never cloned). **Slide-narration voice:** OPEN DECISION for Flavio (Ada's narration voice is not chosen yet); any "Voice" line in the source header is history only.
**Challengers:** [FRENCH CHALLENGER] (young French man, provisional voice Gemini Puck) and [SPANISH CHALLENGER] (young Spanish woman, provisional voice Gemini Leda). Names not approved. The first challenger follows the J13 allocation; the two then alternate.
**Accent colour:** MRI Evolution dark green #1B5E3A (light #3E8E63). Neutrals: deep navy #0B1726, off-white #F5F7FA, mid grey #6B7785. Fonts Inter / JetBrains Mono. Icons Lucide, 2 px line.
**Format:** long, 16:9 master 1920x1080. **Code panels:** code_na=true (the source has 0 code/SQL visual(s); none invented, as the topic is not code-centred).

## How to read this file

- Spoken text is unchanged from the source. Labels: `NARRATION` = presenter voice-over; `ADA` lines keep the label `ADA`; challenger questions (`CHALLENGER` / `QUESTION`) become `[FRENCH CHALLENGER]` or `[SPANISH CHALLENGER]`. A paragraph or sentence may continue over several lines where a cue marks the trigger word; it is spoken as one.
- Cues are in double square brackets on their own line and are stripped before TTS (Standard 3.2). A scene cue opens a scene that lasts until the next one; `[[+ step=n]]` is a build step on the next word (for R01 sources, steps fire on the SCREEN anchor phrases). `brief` keeps the source's ON SCREEN / SCREEN content (its labels are the on-screen text); "Derived from narration" marks scenes added because the source had no visual there. `est` = estimated time at 145 words a minute plus reading holds.
- **v3.1:** scenes with `upgraded_v3.1=yes` replace the v3.0 placeholder scenes that were marked "Derived from narration". Their fields (nodes, edges, columns, rows, payload, code, milestones, items) are the on-screen content. Figures in them are either spoken in the script or labelled synthetic or illustrative on screen; names in payloads are fictional.
- Numbers on counters and charts are only figures spoken in the script or its synthetic scenarios, labelled "illustrative" on screen. No new figures are invented.
- **Asset policy for every photo and B-roll brief (Standard 3.4):** source from Pexels, Pixabay or Unsplash only (free licences, no attribution required; credit anyway in the description). Log URL, author, licence and download date in assets/manifest.csv. No logos or trademarks, no identifiable people in endorsing or sensitive contexts, no real client sites or names, no editorial-only images, no AI images that imitate product screens. Every photo moves (Ken Burns or gentle pan).
- Chapter bar on every frame except the title slide, full-frame presenter open and close, and end card.

---

## 1. Same method, any source

[[T01 hook_burst | id=S01 | text="Same method, any source" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | sfx=whoosh | broll="Full-bleed B-roll: laptop with a generic spreadsheet on screen, shallow focus" | kw="spreadsheet on laptop screen; data centre aisle" | src="Pexels or Pixabay video" | motion="full-bleed B-roll with Ken Burns from frame 1; kinetic headline punches in word by word; icon pop" | est="0:00.0-0:02.5 (2 s)"]]

**NARRATION:** I'm Ada, an AI-generated presenter.
[[TS title_slide | id=S02 | text="Moving Data Into MRI Evolution From Any Source System" | brief="House-style title slide (made by the factory): series banner, episode title, SCAITECHS logo" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | motion="house-style title slide; elements slide in staggered 0.1 s" | hold=1.6 | est="0:02.5-0:04.1 (2 s)"]]
[[CW chapter_wipe | id=S03 | text="Chapter 1 - Same method, any source" | chapter=1 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="0:04.1-0:04.7 (1 s)"]]
[[T02 presenter | id=S04 | text="Today's question: how do you move..." | slot=[ADA ON SCREEN] | layout=split with photo | lower_third="Ada, AI presenter, SCAITECHS Academy + AI-presenter label (4 s)" | photo="Right half: maintenance technician using a tablet beside plant equipment, face not shown" | kw="engineer with tablet; maintenance technician tablet" | src="Pexels, Pixabay or Unsplash" | keywords="Perhaps it sits in a set...; Perhaps it is in an older...; Or perhaps it comes from an..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | est="0:04.7-0:24.5 (20 s)"]]
Today's question: how do you move data into MRI
[[+ step=2]]
Evolution when it lives somewhere else?
[[+ step=3]]
Perhaps it sits in a set of spreadsheets.
[[+ step=4]]
Perhaps it is in an older CAFM product.
[[+ step=5]]
Or perhaps it comes from an enterprise asset management
[[+ step=6]]
platform built for engineering assets rather than buildings.

[[PH photo | id=S05 | text="Same method, any source" | photo="Full-bleed: empty office at night with city lights" | kw="office at night city lights; night shift control room" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | est="0:24.5-0:39.8 (15 s)"]]

**NARRATION:** The tools differ from source to source.
[[+ step=2]]
The risks do not.
Data that looks complete but is not.
Structures that do not line up.
[[+ step=3]]
And a cut-over weekend that runs out of time on Sunday afternoon.

[[T05 migration_path | id=S06 | text="Eight steps, any source system" | brief="flow screen, heading 'Eight steps, any source system': Scope and target: Decide what moves, then learn the target model; Profile and map: Measure the source, then write business-approved rules; Load and reconcile: Dependency order, three layers of checks; Cut-over: Rehearse first, with a fallback agreed" | items="Scope and target: Decide what moves, then learn the target model; Profile and map: Measure the source, then write business-approved rules; Load and reconcile: Dependency order, three layers of checks; Cut-over: Rehearse first, with a fallback agreed" | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | est="0:39.8-1:00.9 (21 s)"]]

**NARRATION:** So this episode sets out one platform-neutral method, in eight steps:
[[+ step=2 | text="Scope and target"]]
agree scope, understand the target,
[[+ step=3 | text="Profile and map"]]
profile the source, map and transform, cleanse in the right place,
[[+ step=4 | text="Load and reconcile"]]
load in dependency order, reconcile, and
[[+ step=5 | text="Cut-over"]]
rehearse the cut-over.
We will finish with a synthetic worked example, the common pitfalls and a checklist.

[[PH photo | id=S07 | text="Same method, any source" | photo="Full-bleed: service desk with headsets and monitors, faces not identifiable" | kw="service desk headset office; IT support desk" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="1:00.9-1:15.8 (15 s)"]]

**NARRATION:** One caution before we start.
Import formats, templates and supported routes vary by version, edition and hosting.
[[+ step=2]]
We stay at the level of method, and wherever a product detail matters, confirm it for your release.

---

## 2. Decide what to leave behind

[[CW chapter_wipe | id=S08 | text="Chapter 2 - Scope: what moves" | chapter=2 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="1:15.8-1:16.4 (1 s)"]]

[[T04 architecture | id=S09 | text="Scope: what moves" | photo="Full-bleed: railway tracks at dusk, no logos" | kw="railway tracks at dusk; bus depot" | src="Pexels, Pixabay or Unsplash" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="1:16.4-1:32.1 (16 s)"]]

**NARRATION:** Step one is deciding what to move and, just as important, what to leave behind.
[[+ step=2]]
Not everything in a source system deserves a place in the new one.
[[+ step=3]]
Agree scope with the business early, using three categories.

[[T05 migration_path | id=S10 | text="Three scope categories" | brief="cards screen, heading 'Three scope categories': Must migrate: Locations, live assets, PPM, open jobs, compliance evidence; History if feasible: Closed jobs for two to five years; Archive: Old history and obsolete assets, read-only export" | items="Must migrate: Locations, live assets, PPM, open jobs, compliance evidence; History if feasible: Closed jobs for two to five years; Archive: Old history and obsolete assets, read-only export" | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | est="1:32.1-1:51.5 (19 s)"]]

**NARRATION:** Must migrate: the location hierarchy, the active asset register, live PPM schedules
[[+ step=2]]
and their task content, open reactive jobs, the contacts and suppliers needed for live work,
[[+ step=3]]
and compliance evidence that must stay accessible.

**NARRATION:** Migrate as history, if feasible: closed jobs for a defined period,
[[PH photo | id=X01 | text="Scope: what moves" | photo="Full-bleed: empty hospital corridor, soft light, no people, no signage" | kw="empty hospital corridor; hospital plant room" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="1:51.5-1:55.7 (4 s)"]]
often two to five years, so that failure history survives.

[[T03 pip | id=S11 | text="Archive, do not migrate" | brief="Upgraded v3.1 (built from the script facts): beside the presenter, the three scope buckets; the third fills as spoken" | main="Three buckets left to right: Must migrate (already full: locations, active assets, live PPM and task content, open jobs, contacts and suppliers, compliance evidence); Migrate as history (closed jobs, two to five years); Archive, do not migrate: very old history, obsolete assets, data nobody uses. Under the third bucket a read-only archive box with a lock and a magnifier, captioned 'found when an auditor asks'" | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | upgraded_v3.1=yes | est="1:55.7-2:08.9 (13 s)"]]

**NARRATION:** Archive, do not migrate: very old history, obsolete assets, and data nobody uses.
[[+ step=2]]
Keep it in a read-only archive or export, so it can still be found when an auditor asks.

[[T15 challenger | id=S12 | text="Why not just move everything and sort it out later?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="2:08.9-2:13.4 (5 s)"]]

**[FRENCH CHALLENGER]:** Why not just move everything and sort it out later?

[[T03 pip | id=S13 | text="Because rubbish loaded is rubbish reported." | main="answer keywords build beside the presenter" | keywords="Inactive assets and dead schedules clutter...; Write the scope down, get it..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="2:13.4-2:32.5 (19 s)"]]

**NARRATION:** Because rubbish loaded is rubbish reported.
[[+ step=2]]
Inactive assets and dead schedules clutter the new system, distort compliance figures and generate work nobody needs.
[[+ step=3]]
Write the scope down, get it signed off by a named business owner,
[[+ step=4]]
and treat every later addition as a change request.

---

## 3. Understand the target model

[[CW chapter_wipe | id=S14 | text="Chapter 3 - Know the target model" | chapter=3 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="2:32.5-2:33.1 (1 s)"]]

[[PH photo | id=S15 | text="Know the target model" | photo="Full-bleed: abstract network of lights, slow drift" | kw="abstract network lights; circuit board macro" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="2:33.1-2:50.4 (17 s)"]]

**NARRATION:** Step two: understand how MRI Evolution models the data before you map a single field.
[[+ step=2]]
Work from MRI Software's documentation for your version and from the configured system itself,
[[+ step=3]]
because two installations of the same product can be configured very differently.

[[T13 checklist | id=S16 | text="Target data dictionary" | brief="check screen, heading 'Target data dictionary': Hierarchy: Levels and structure in this configuration; Mandatory fields: Per entity, confirmed in the configured system; Reference lists: Problem types, priorities, trades, statuses first; Load route: Agreed with the vendor for your release" | items="Hierarchy: Levels and structure in this configuration; Mandatory fields: Per entity, confirmed in the configured system; Reference lists: Problem types, priorities, trades, statuses first; Load route: Agreed with the vendor for your release" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | est="2:50.4-3:15.6 (25 s)"]]

**NARRATION:** Ask four questions.
How is the
[[+ step=2 | text="Hierarchy"]]
location hierarchy structured in this configuration, and how many levels deep does it go?
[[+ step=3]]
Which asset types and classifications exist, and
[[+ step=4 | text="Mandatory fields"]]
which fields are mandatory?
How are PPM schedules and their task instructions represented?
And which reference lists, such as
[[+ step=5 | text="Reference lists"]]
problem types, priorities, trades and statuses, must exist before any transactional data can load?

[[T07 comparison | id=S17 | text="Agree the load route" | brief="Upgraded v3.1 (built from the script facts): table of the routes MRI Software's public G-Cloud listing describes, with what to confirm for each" | columns="Route (G-Cloud listing); Direction; Confirm with MRI Software" | rows="CSV import / into MRI Evolution / templates for your version; XML import / into MRI Evolution / edition and hosting; CSV and Excel export from grids / out of MRI Evolution / which grids; Documented web services / both ways / availability for your hosting" | highlight="the third column highlights amber on 'agree the route with MRI Software before you design anything'" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | upgraded_v3.1=yes | est="3:15.6-3:38.8 (23 s)"]]

**NARRATION:** Then confirm the load routes.
MRI Software's public G-Cloud listing, for example, describes CSV and XML import,
[[+ step=2]]
CSV and Excel export from grids, and documented web services.
[[+ step=3]]
Which of those you can use, and with which templates,
[[+ step=4]]
depends on your version, edition and hosting, so agree the route with MRI Software before you design anything.

[[T04 architecture | id=S18 | text="The target data dictionary" | brief="Upgraded v3.1 (built from the script facts): entity cards in load order, each showing its mandatory fields and reference lists, joined by dependency arrows" | nodes="Reference lists (problem types, priorities, trades, statuses); Location (mandatory: code, name, parent; order 2); Asset (mandatory: asset type, location, description, status; order 4); PPM schedule (mandatory: asset or location, period, frequency, task content; order 6); Job (mandatory: location, problem type, priority, status; order 7)" | edges="Reference lists -> Location -> Asset -> PPM schedule; Asset -> Job" | highlight="each card expands into a dictionary row on 'one row per entity'; order badges pop on 'position in the load order'" | illustrative="Example fields; confirm against your configuration" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | upgraded_v3.1=yes | est="3:38.8-3:52.0 (13 s)"]]

**NARRATION:** The output of this step is a target data dictionary:
[[+ step=2]]
one row per entity you will load, with its mandatory fields,
[[+ step=3]]
its reference lists, and its position in the load order.

---

## 4. Profile the source

[[CW chapter_wipe | id=S19 | text="Chapter 4 - Profile before deciding" | chapter=4 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="3:52.0-3:52.6 (1 s)"]]

[[T05 migration_path | id=S20 | text="Five profiling measures" | brief="cards screen, heading 'Five profiling measures': Counts: Rows overall and by site; Completeness: Location, asset type, description, status populated; Duplicates and orphans: Same asset twice; assets without valid locations; Source character: Spreadsheets, legacy CAFM, engineering platforms differ" | items="Counts: Rows overall and by site; Completeness: Location, asset type, description, status populated; Duplicates and orphans: Same asset twice; assets without valid locations; Source character: Spreadsheets, legacy CAFM, engineering platforms differ" | pip=Ada | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | est="3:52.6-4:20.3 (28 s)"]]

**NARRATION:** Step three is profiling: measuring the source before deciding anything.
For every source entity, record five things.
[[+ step=2 | text="Counts"]]
Row counts, overall and by site.
[[+ step=3 | text="Completeness"]]
Completeness of the key fields, such as location, asset type, description and status.
[[+ step=4]]
Distinct values in every coded field, with counts.
Duplicates, like the same boiler listed twice with two descriptions.
[[+ step=5 | text="Duplicates and orphans"]]
And orphans, such as assets pointing at locations that do not exist.

[[PH photo | id=S21 | text="Profile before deciding" | photo="Full-bleed: empty hospital corridor, soft light, no people, no signage" | kw="empty hospital corridor; hospital plant room" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="4:20.3-4:49.7 (29 s)"]]

**NARRATION:** Each kind of source has its own character.
Spreadsheets need the most profiling.
[[+ step=2]]
Expect merged cells, mixed date formats, free-text categories, hidden rows and several versions of the same list.
[[+ step=3]]
Consolidate into one controlled workbook per entity before going any further.

[[+ step=4]]
**NARRATION:** Legacy CAFM products usually have a reasonable structure but years of accumulated inconsistency:
[[+ step=5]]
retired codes still in use, closed sites never deactivated, and PPM schedules nobody remembers creating.

[[T04 architecture | id=S22 | text="From engineering model to facilities model" | brief="Upgraded v3.1 (built from the script facts): translation diagram from typical enterprise asset management concepts to a facilities model" | nodes="EAM: location hierarchy; EAM: asset hierarchy (separate); EAM: job plans; EAM: maintenance schedules; EAM: work orders (history); Facilities: one location hierarchy with assets placed in it; Facilities: task content; Facilities: PPM schedules; Facilities: job history" | edges="EAM: location hierarchy -> Facilities: one location hierarchy; EAM: asset hierarchy -> Facilities: one location hierarchy; EAM: job plans -> Facilities: task content; EAM: maintenance schedules -> Facilities: PPM schedules; EAM: work orders -> Facilities: job history" | highlight="two amber flags pop on 'classifications and hierarchy depth': asset types to facilities classifications; hierarchy levels to the configured depth" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | upgraded_v3.1=yes | est="4:49.7-5:11.2 (22 s)"]]

**NARRATION:** Enterprise asset management platforms are usually well structured, but modelled for engineering.
[[+ step=2]]
Locations and assets often sit in separate hierarchies, planned maintenance lives in job plans
[[+ step=3]]
and maintenance schedules, and work orders carry the history.
[[+ step=4]]
The real effort is translating those concepts into a facilities model, especially classifications and hierarchy depth.

---

## 5. Map and transform

[[CW chapter_wipe | id=S23 | text="Chapter 5 - Map and transform" | chapter=5 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="5:11.2-5:11.8 (1 s)"]]

[[T05 migration_path | id=S24 | text="One row of the mapping specification" | brief="window screen, heading 'One row of the mapping specification': Source and rule: Source fields plus a plain-English transformation; Default and validation: What happens when blank, and how it is checked; Approver: A named business owner for every rule" | items="Source and rule: Source fields plus a plain-English transformation; Default and validation: What happens when blank, and how it is checked; Approver: A named business owner for every rule" | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | est="5:11.8-5:35.8 (24 s)"]]

**NARRATION:** Step four: mapping turns source structures into target structures.
[[+ step=2]]
Keep it in one version-controlled mapping specification that the business can actually read.
[[+ step=3]]
For every target field, record five columns: the source field or fields, the
[[+ step=4 | text="Source and rule"]]
transformation rule in plain English,
[[+ step=5 | text="Default and validation"]]
the default when the source is blank, the validation rule, and the
[[+ step=6 | text="Approver"]]
business owner who approved it.

[[PH photo | id=S25 | text="Map and transform" | photo="Full-bleed: clipboard with a blank inspection checklist on a plant-room surface" | kw="clipboard inspection checklist; building inspection" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="5:35.8-5:45.7 (10 s)"]]

**NARRATION:** Typical transformations include standardising names, splitting combined fields, converting dates,
[[+ step=2]]
mapping source categories to target reference lists, and deriving values such as criticality.

[[T15 challenger | id=S26 | text="Surely mapping codes is a technical job for the migration team?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="5:45.7-5:50.7 (5 s)"]]

**[SPANISH CHALLENGER]:** Surely mapping codes is a technical job for the migration team?

[[T03 pip | id=S27 | text="Not for reference data." | main="answer keywords build beside the presenter" | keywords="Mapping two hundred legacy problem codes...; So run short workshops with the...; A code used eleven thousand times..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="5:50.7-6:08.0 (17 s)"]]

**NARRATION:** Not for reference data.
Mapping two hundred legacy problem codes to forty new ones is a business decision,
[[+ step=2]]
because it changes how jobs are reported, prioritised and paid.
[[+ step=3]]
So run short workshops with the people who use the codes every day:
[[KT kinetic | id=X14 | text="Map and transform" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="6:08.0-6:10.9 (3 s)"]]
help desk staff, planners and engineering leads.
[[T03 pip | id=X15 | brief="previous visual returns and continues building" | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="6:10.9-6:17.1 (6 s)"]]
A code used eleven thousand times deserves a debate; a code used twice rarely does.

[[PH photo | id=S28 | text="Map and transform" | photo="Full-bleed: university campus buildings at dusk, no signage" | kw="university campus buildings; empty lecture hall" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="6:17.1-6:25.8 (9 s)"]]

**NARRATION:** And version the specification.
[[+ step=2]]
When a rule changes between rehearsals, the version number tells everyone which load used which rule.

---

## 6. Cleanse in the right place

[[CW chapter_wipe | id=S29 | text="Chapter 6 - Where to cleanse" | chapter=6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="6:25.8-6:26.4 (1 s)"]]

[[T14 timeline | id=S30 | text="Three places to fix" | brief="Upgraded v3.1 (built from the script facts): process line from source to staging to after load, with the rule for each place" | milestones="In the source: it stays in use a while and the fix helps it too; In staging: a rule applied every time you extract; After load: few records needing human judgement, with a plan, an owner and a date" | highlight="staging milestone pulses on 'a simple rule for each', setting up the examples in the next scene" | motion="line draws (linear); milestones pop as named; now marker slides" | upgraded_v3.1=yes | est="6:26.4-6:35.9 (10 s)"]]

**NARRATION:** Step five: for each data quality issue, decide where to fix it.
[[+ step=2]]
There are three places, and a simple rule for each.

[[T07 comparison | id=S31 | text="Three places to fix data" | brief="cards screen, heading 'Three places to fix data': Source: When the old system stays in use; Staging: Repeatable rules run on every load; After load: Small numbers, human judgement, owner and date" | items="Source: When the old system stays in use; Staging: Repeatable rules run on every load; After load: Small numbers, human judgement, owner and date" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | est="6:35.9-7:13.1 (37 s)"]]

**NARRATION:** Fix in the source when the source will stay in use for a
[[+ step=2]]
while and the fix benefits it too.

[[+ step=3]]
**NARRATION:** Fix in staging when the fix is a rule that can be applied consistently, every time you extract.
[[+ step=4]]
Here are some synthetic examples.
"GF", "Ground" and "Level 0" all become "Ground Floor".
[[+ step=5]]
Postcodes are validated against a pattern, and test records use ZZ postcodes such as ZZ1 1AA.
[[+ step=6]]
Contact emails that fail a format check are flagged, and test data uses addresses like demo dot contact at example
[[KT kinetic | id=X13 | text="Dot invalid" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | hold=0.8 | est="7:13.1-7:14.7 (2 s)"]]
dot invalid.

[[PH photo | id=S32 | text="Where to cleanse" | photo="Full-bleed: HVAC unit maintenance, hands and tools only" | kw="HVAC maintenance hands tools; facility maintenance" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="7:14.7-7:39.1 (24 s)"]]

**NARRATION:** Fix after load only for small numbers of records that need human judgement,
[[+ step=2]]
and only with a plan, an owner and a date.

**NARRATION:** Staging rules matter because of repeatability.
[[+ step=3]]
A rule held in staging runs identically on every rehearsal and on the final weekend.
[[+ step=4]]
A fix done by hand has to be remembered, and usually is not.

---

## 7. Load in dependency order

[[CW chapter_wipe | id=S33 | text="Chapter 7 - Load in dependency order" | chapter=7 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="7:39.1-7:39.7 (1 s)"]]

[[T14 timeline | id=S34 | text="Load in dependency order" | brief="Upgraded v3.1 (built from the script facts): dependency chain first, then nine stage slots on a line, ticked off in the next scene" | nodes_preview="Job -> needs Asset -> needs Location (red broken links if loaded out of order)" | milestones="1 Reference data; 2 Locations; 3 Suppliers, contacts, teams; 4 Assets; 5 Task content; 6 PPM schedules; 7 Open jobs; 8 History; 9 Documents" | highlight="on 'A job cannot point at an asset' a job card bounces off an empty asset slot; the nine slots draw as grey outlines on 'nine stages'" | motion="line draws (linear); milestones pop as named; now marker slides" | upgraded_v3.1=yes | est="7:39.7-7:58.3 (19 s)"]]

**NARRATION:** Step six: load in the right order, because entities depend on each other.
[[+ step=2]]
A job cannot point at an asset that does not exist yet,
[[+ step=3]]
and an asset cannot sit in a location that has not been created.
A typical order has nine stages.

[[T13 checklist | id=S35 | text="Typical load order" | brief="flow screen, heading 'Typical load order': Foundations: Reference data, then locations top level first; Parties and assets: Suppliers, contacts, teams, then the asset register; Planned work: Task content before PPM schedules; Live and history: Open jobs, history, then documents" | items="Foundations: Reference data, then locations top level first; Parties and assets: Suppliers, contacts, teams, then the asset register; Planned work: Task content before PPM schedules; Live and history: Open jobs, history, then documents" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | est="7:58.3-8:13.6 (15 s)"]]

**NARRATION:** One,
[[+ step=2 | text="Foundations"]]
reference data and lists.
Two, the location hierarchy, top level first.
Three, suppliers, contacts and teams.
Four,
[[+ step=3 | text="Parties and assets"]]
the asset register.
Five,
[[+ step=4 | text="Planned work"]]
task content for planned maintenance.
Six, PPM schedules.
Seven, open reactive and planned jobs.
[[PH photo | id=X02 | text="Load in dependency order" | photo="Full-bleed: laptop with a generic spreadsheet on screen, shallow focus" | kw="spreadsheet on laptop screen; data centre aisle" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="8:13.6-8:17.4 (4 s)"]]
Eight, history, if it is in scope.
And nine,
[[T13 checklist | id=X03 | brief="previous visual returns and continues building" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=0.4 | est="8:17.4-8:19.0 (2 s)"]]
documents and attachments.

[[T15 challenger | id=S36 | text="Can we load some of those in parallel to save time on..." | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="8:19.0-8:25.2 (6 s)"]]

**[FRENCH CHALLENGER]:** Can we load some of those in parallel to save time on the weekend?

[[T03 pip | id=S37 | text="Sometimes, where there is no dependency between..." | main="answer keywords build beside the presenter" | keywords="But prove it in rehearsal first..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="8:25.2-8:59.9 (35 s)"]]

**NARRATION:** Sometimes, where there is no dependency between them, for example documents for sites already loaded.
[[+ step=2]]
But prove it in rehearsal first, and confirm with MRI Software what your release
[[+ step=3]]
and hosting support for concurrent loads.

**NARRATION:** Run every stage in a test environment first.
[[+ step=4]]
Then repeat the whole sequence, with fresh data, in at least one full rehearsal before cut-over.
Time each stage.
[[+ step=5]]
Those timings become the backbone of the cut-over plan, and they tell you honestly whether the weekend is long enough.

---

## 8. Reconcile in three layers

[[CW chapter_wipe | id=S38 | text="Chapter 8 - Reconcile in three layers" | chapter=8 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="8:59.9-9:00.5 (1 s)"]]

[[T08 metric | id=S39 | text="3 layers" | brief="Counter for the figure spoken in the narration: '3 layers' (Step seven: validate and reconcile.)" | keywords="Validation proves the load did what..." | illustrative=true | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="9:00.5-9:08.8 (8 s)"]]

**NARRATION:** Step seven: validate and reconcile.
Validation proves the load did what you intended, and it works in three layers.

[[T13 checklist | id=S40 | text="Three layers of reconciliation" | brief="check screen, heading 'Three layers of reconciliation': Counts: Extracted equals excluded plus loaded plus rejected; Rules: Mandatory fields, valid references, no orphans; Business checks: Site managers review their own sites" | items="Counts: Extracted equals excluded plus loaded plus rejected; Rules: Mandatory fields, valid references, no orphans; Business checks: Site managers review their own sites" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | est="9:08.8-9:41.9 (33 s)"]]

**NARRATION:** Layer one is counts.
Records extracted, excluded by rule, loaded and rejected, by entity and by site.
[[+ step=2]]
The equation must balance every time:
[[+ step=3 | text="Counts"]]
extracted equals excluded plus loaded plus rejected.
If one hundred and twenty thousand asset rows are extracted,
[[+ step=4]]
eighteen thousand are excluded by agreed rules, one hundred and one thousand six hundred load
[[+ step=5]]
and four hundred are rejected, every record is accounted for.
[[+ step=6]]
If the sum comes out one short, you stop and find the missing row.

[[PH photo | id=S41 | text="Reconcile in three layers" | photo="Full-bleed: plant room pipes, valves and gauges, slow pan" | kw="plant room pipes and valves; HVAC plant room" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="9:41.9-10:06.7 (25 s)"]]

**NARRATION:** Layer two is rules.
Mandatory fields populated, reference values valid, and no orphans: no asset without a location,
[[+ step=2]]
no schedule without an asset or location.

**NARRATION:** Layer three is business checks.
[[+ step=3]]
Site managers and planners look at their own sites in the new system.
Do the assets look right?
[[+ step=4]]
Does next month's PPM match what they expect to do?

[[T07 comparison | id=S42 | text="Keep the reconciliation reports" | brief="Upgraded v3.1 (built from the script facts): the layer-one reconciliation report as a payload table, then what keeping it changes" | payload="Entity / Extracted / Excluded / Loaded / Rejected / Balances: Assets / 120,000 / 18,000 / 101,600 / 400 / yes; Locations / 2,450 / 130 / 2,312 / 8 / yes; PPM schedules / 9,800 / 1,150 / 8,610 / 40 / yes" | columns="Report not kept; Report kept" | rows="Go-live sign-off: based on opinion / based on evidence; Months later, 'where did this record come from?': a debate / an answer" | illustrative="Asset row as spoken; other rows synthetic" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | upgraded_v3.1=yes | est="10:06.7-10:15.8 (9 s)"]]

**NARRATION:** Keep every reconciliation report as evidence.
[[+ step=2]]
It supports go-live sign-off and, months later, when someone asks where a record came from,
[[KT kinetic | id=X12 | text="Reconcile in three layers" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="10:15.8-10:19.1 (3 s)"]]
you have an answer rather than a debate.

---

## 9. A synthetic worked example

[[CW chapter_wipe | id=S43 | text="Chapter 9 - A worked example" | chapter=9 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="10:19.1-10:19.7 (1 s)"]]

[[T08 metric | id=S44 | text="45 buildings" | brief="Counter for the figure spoken in the narration: '45 buildings' (Let's put the method to work on a synthetic case.)" | keywords="DEMO Campus Services is a fictional...; The outgoing system is a legacy..." | illustrative=true | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="10:19.7-10:41.2 (22 s)"]]

**NARRATION:** Let's put the method to work on a synthetic case.
[[+ step=2]]
DEMO Campus Services is a fictional provider looking after forty-five buildings for a fictional university, DEMO Northfield University.
[[+ step=3]]
The outgoing system is a legacy CAFM product, and there are also four spreadsheets of plant that never made it
[[+ step=4]]
into that system.

[[T13 checklist | id=S45 | text="Scope and profiling, DEMO Campus Services" | brief="Upgraded v3.1 (built from the script facts): checklist of the synthetic scope, then the first profiling finding" | items="Live sites (45 buildings); Active assets; Statutory and contractual PPM; Open jobs; Three years of closed reactive jobs as history; Everything older: read-only archive; Profiling: 110 problem codes, 38 unused in two years" | illustrative="Synthetic case" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | upgraded_v3.1=yes | est="10:41.2-11:02.7 (21 s)"]]

**NARRATION:** Scope comes first: live sites, active assets, statutory and contractual PPM,
[[+ step=2]]
open jobs, and three years of closed reactive jobs as history.
Everything older goes to a read-only archive.

[[+ step=3]]
**NARRATION:** Profiling finds the usual suspects.
[[+ step=4]]
One hundred and ten problem codes, of which thirty-eight have not been used in two years.
[[PH photo | id=X04 | text="A worked example" | photo="Full-bleed: construction site with crane at dusk, no logos" | kw="construction site crane; building handover" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="11:02.7-11:05.2 (2 s)"]]
Nine buildings closed but still active.
[[T13 checklist | id=X05 | brief="previous visual returns and continues building" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | est="11:05.2-11:12.6 (7 s)"]]
And about six per cent of assets in the spreadsheets duplicated in the CAFM product under different descriptions.

[[T08 metric | id=S46 | text="DEMO Campus Services (fictional)" | brief="cards screen, heading 'DEMO Campus Services (fictional)': Source: Legacy CAFM product plus four plant spreadsheets; Profiling: Unused codes, closed buildings, cross-source duplicates; Rehearsals: Rejections fall from three per cent to near zero; PPM test: Quarterly tasks bunched, start dates spread" | items="Source: Legacy CAFM product plus four plant spreadsheets; Profiling: Unused codes, closed buildings, cross-source duplicates; Rehearsals: Rejections fall from three per cent to near zero; PPM test: Quarterly tasks bunched, start dates spread" | illustrative=true | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="11:12.6-11:17.1 (5 s)"]]

**NARRATION:** The first rehearsal rejects three per cent of asset rows,
[[KT kinetic | id=X10 | text="A worked example" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="11:17.1-11:22.1 (5 s)"]]
almost all because two asset types were missing from the target configuration.
[[T08 metric | id=X11 | brief="previous visual returns and continues building" | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="11:22.1-11:41.1 (19 s)"]]
The second rehearsal rejects under a quarter of one per cent, and every rejected row has a named owner.
[[+ step=4]]
A PPM generation test for the first month then shows
[[+ step=5 | text="PPM test"]]
quarterly tasks bunched into the first week, which is fixed by spreading the start dates before go-live.

[[T04 architecture | id=S47 | text="Synthetic, not a benchmark" | brief="Upgraded v3.1 (built from the script facts): recap flow of the worked example's rehearsals, stamped synthetic" | nodes="Rehearsal 1: 3% of asset rows rejected; Cause: two asset types missing from the target configuration; Rehearsal 2: under 0.25% rejected, each row with a named owner; PPM generation test: quarterly tasks bunched in week one; Start dates spread before go-live" | edges="Rehearsal 1 -> Cause -> Rehearsal 2 -> PPM generation test -> Start dates spread before go-live" | highlight="a 'synthetic and illustrative, not a benchmark' stamp lands across the diagram on the spoken line" | illustrative="Synthetic case" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | upgraded_v3.1=yes | est="11:41.1-11:46.5 (5 s)"]]

**NARRATION:** All names and figures here are synthetic and illustrative, not a benchmark.

---

## 10. Plan the cut-over

[[CW chapter_wipe | id=S48 | text="Chapter 10 - Plan the cut-over" | chapter=10 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="11:46.5-11:47.1 (1 s)"]]

[[T08 metric | id=S49 | text="5 phases" | brief="Counter for the figure spoken in the narration: '5 phases' (Step eight: plan the cut-over hour by hour, with a named person against every line.)" | keywords="A typical plan has five phases." | illustrative=true | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="11:47.1-11:56.2 (9 s)"]]

**NARRATION:** Step eight: plan the cut-over hour by hour, with a named person against every line.
[[+ step=2]]
A typical plan has five phases.

[[T05 migration_path | id=S50 | text="Cut-over in five phases" | brief="flow screen, heading 'Cut-over in five phases': Freeze: Restrict changes in the source system; Final load: Extract, transform, load, validate to rehearsed timings; Go or no-go: Business verification with reconciliation evidence; Switch and catch up: Users, devices, integrations, freeze-period work" | items="Freeze: Restrict changes in the source system; Final load: Extract, transform, load, validate to rehearsed timings; Go or no-go: Business verification with reconciliation evidence; Switch and catch up: Users, devices, integrations, freeze-period work" | pip=Ada | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | est="11:56.2-12:13.1 (17 s)"]]

**NARRATION:** Freeze or restrict changes in the source system.
[[+ step=2 | text="Final load"]]
Run the final extract, transform, load and validation, using the timings from your rehearsals.
[[+ step=3]]
Hold a business verification and a formal
[[+ step=4 | text="Go or no-go"]]
go or no-go decision, with the reconciliation report on the table.
[[KT kinetic | id=X09 | text="Switch users, mobile devices and integrations" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="12:13.1-12:15.6 (2 s)"]]
Switch users, mobile devices and integrations.
[[PH photo | id=X06 | text="Plan the cut-over" | photo="Full-bleed: HVAC unit maintenance, hands and tools only" | kw="HVAC maintenance hands tools; facility maintenance" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="12:15.6-12:23.5 (8 s)"]]
And handle the work logged during the freeze, so that no reactive job is lost between the two systems.

[[T15 challenger | id=S51 | text="What happens if validation fails at two in the morning on Sunday?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="12:23.5-12:28.9 (5 s)"]]

**[SPANISH CHALLENGER]:** What happens if validation fails at two in the morning on Sunday?

[[T03 pip | id=S52 | text="Then you use the fallback you agreed..." | main="answer keywords build beside the presenter" | keywords="Always agree one: the conditions that..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="12:28.9-13:02.8 (34 s)"]]

**NARRATION:** Then you use the fallback you agreed in advance.
[[+ step=2]]
Always agree one: the conditions that trigger it, who makes the call,
[[+ step=3]]
and how users return to the source system for a few more days.

**NARRATION:** Two practical points.
[[+ step=4]]
Agree a decision deadline, a time after which you fall back rather than keep fixing.
[[+ step=5]]
And tell help desk staff exactly how to log work during the freeze,
[[+ step=6]]
on paper or a simple shared list, with a clear owner for entering it afterwards.

---

## 11. Pitfalls, checklist and close

[[CW chapter_wipe | id=S53 | text="Close" | chapter=11 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="13:02.8-13:03.4 (1 s)"]]

[[T11 pitfall | id=S54 | text="Five pitfalls" | brief="Upgraded v3.1 (built from the script facts): pitfall card flipping through the five pitfalls, each with its fix from the episode" | pitfall="1 Underestimating spreadsheets; 2 Reference data left to the end; 3 No rehearsal; 4 Migrating rubbish; 5 No sign-off evidence" | fix="1 Profile and consolidate one workbook per entity; 2 Load reference lists first; 3 Two timed rehearsals; 4 Scope in three categories, signed off; 5 Keep reconciliation reports" | motion="warning icon shakes once; card flips from red-tinted Pitfall to area-colour Fix" | upgraded_v3.1=yes | est="13:03.4-13:28.6 (25 s)"]]

**NARRATION:** Five pitfalls come up again and again.
Underestimating spreadsheets: they take longer than system-to-system loads.
[[+ step=2]]
Leaving reference data to the end, where it blocks everything else.
[[+ step=3]]
No rehearsal: the first full run should never be the live one.
[[+ step=4]]
Migrating rubbish, which clutters the new system and distorts reports.
[[+ step=5]]
And no sign-off evidence, which turns every later question into a debate.

[[T13 checklist | id=S55 | text="Migration checklist" | brief="check screen, heading 'Migration checklist': Scope and dictionary: Signed-off scope, target data dictionary, load order; Map and stage: Versioned specification, repeatable staging rules; Prove it: Two timed rehearsals, balanced reconciliation; Go live safely: Cut-over plan, fallback, decision deadline" | items="Scope and dictionary: Signed-off scope, target data dictionary, load order; Map and stage: Versioned specification, repeatable staging rules; Prove it: Two timed rehearsals, balanced reconciliation; Go live safely: Cut-over plan, fallback, decision deadline" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | est="13:28.6-13:51.7 (23 s)"]]

**NARRATION:** So here is the checklist.
[[+ step=2 | text="Scope and dictionary"]]
Scope signed off in three categories.
A target data dictionary with the load order.
Profiling counts for every entity.
[[+ step=3 | text="Map and stage"]]
A versioned mapping specification with named approvers.
Staging rules for every repeatable fix.
[[+ step=4 | text="Prove it"]]
Two timed rehearsals.
Reconciliation reports that balance.
And a cut-over plan with
[[+ step=5 | text="Go live safely"]]
a fallback and a decision deadline.

[[T14 timeline | id=S56 | text="Same discipline, any source" | brief="Upgraded v3.1 (built from the script facts): three source types converge on the same method line, which continues into the next episode" | milestones="Sources: spreadsheets, legacy CAFM, enterprise asset management; The method: scope, target model, profile, map, cleanse, load in order, reconcile; Next: a three-hundred-site asset register, week by week" | highlight="the three source chips merge into one line on 'the discipline stays the same'; now marker slides to 'Next'" | motion="line draws (linear); milestones pop as named; now marker slides" | upgraded_v3.1=yes | est="13:51.7-14:07.9 (16 s)"]]

**NARRATION:** The source system changes the detail; the discipline stays the same.
[[+ step=2]]
The article on the topic page at scaitechs.com has the full detail,
[[+ step=3]]
and the next episode follows a three-hundred-site asset register through this method,
week by week.

[[KT kinetic | id=X07 | text="Close" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="14:07.9-14:12.0 (4 s)"]]
**NARRATION:** This video is general information only, not professional advice.
[[T14 timeline | id=X08 | brief="previous visual returns and continues building" | motion="line draws (linear); milestones pop as named; now marker slides" | est="14:12.0-14:26.1 (14 s)"]]
SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice.
All companies, people, sites and figures are synthetic.
[[+ step=6 | text="MRI Evolution is a product of MRI Software. SCAITECHS LTD is independent and not affiliated with MRI Software."]]
MRI Evolution is a product of MRI Software, and SCAITECHS LTD is independent of it.



## Self-check against Visual Standard v3 (generated by j09_validate.py)

| # | Rule (Visual Standard v3, long format) | Required | This file | Result |
|---|---|---|---|---|
| 1 | Narration identical to source (turns, order, words) | 0 differences | 52/52 turns, 0 differences | PASS |
| 2 | Speaker labels use presenter / [FRENCH or SPANISH CHALLENGER] | 0 | 0 legacy labels | PASS |
| 3 | Runtime (long 10 to 14.5 min) | 10:00 to 14:30 | 14:26.1 | PASS |
| 4 | Max seconds with no visual change | <= 12 s | 8.3 s (at 10:31.7) | PASS |
| 5 | Max static seconds in first 30 s | <= 4 s | 1.6 s | PASS |
| 6 | Hook: first visual + spoken line within 5 s | T01 at 0 s, speech < 5 s | T01 at 0.0 s; speech at 0.0 s | PASS |
| 7 | Title slide within 5 to 8 s of start, max 4 s | start <= 8 s, <= 4 s | 0:02.5 1.6 s | PASS |
| 8 | Animated diagrams that build (T04, T05, T10) | >= 4 | 9 | PASS |
| 9 | Animated charts or counters (T08, T09) | >= 3 | 5 | PASS |
| 10 | Photos or B-roll (licence-safe) | >= 6 | 15 | PASS |
| 11 | Code / SQL highlight panels (T12) | >= 2 (technical topics) | 0 (N/A: non-code topic, source has no code/SQL on screen; none invented) | PASS |
| 12 | Comparison tables or matrices (T06, T07) | >= 2 | 3 | PASS |
| 13 | Timeline or process animations (T14) | >= 1 | 4 | PASS |
| 14 | Kinetic typography key points (KT) | >= 6 | 6 | PASS |
| 15 | Picture-in-picture presenter moments | >= 3 | 8 | PASS |
| 16 | Challenger question cards (T15) | >= 2 | 4 | PASS |
| 17 | Distinct layout templates (T01-T15) | >= 8 | 11 (T01, T02, T03, T04, T05, T07, T08, T11, T13, T14, T15) | PASS |
| 18 | Same template twice in a row (chapter wipes ignored) | 0 | 0 | PASS |
| 19 | Largest template share of runtime | < 25% | PH 18.8% | PASS |
| 20 | Visual changes per minute (worst minute) | >= 6 | 10 (average 14) | PASS |
| 21 | Max gap between pattern interrupts | <= 75 s | 65 s | PASS |
| 22 | Every scene on screen at least 1.5 s (no zero-length scenes) | 0 | 0 short | PASS |
| 23 | Kinetic typography scenes max 6 s | 0 | 0 over | PASS |
| 24 | Kinetic typography max 6 words on screen | 0 | 0 over | PASS |
| 25 | Full-bleed photo / B-roll per chapter (close excluded) | every content chapter | 10/10 chapters | PASS |
| 26 | Lint: product names in full, DB names in capitals | clean | clean | PASS |
| 27 | Lint: no retired names or unapproved challenger names | none | none | PASS |

Overall: **PASS** (27/27). Estimated runtime 14:26.1 (145 words a minute plus reading holds; the factory's word timestamps replace these estimates). Scenes: 71. Template share of runtime: PH 18.8%, T13 14.7%, T03 14.4%, T05 12.6%, T07 8.0%, T08 7.2%, T14 6.7%, T04 6.4%, T11 2.9%, T15 2.4%, T02 2.3%, KT 2.2%, CW 0.8%, T01 0.3%, TS 0.2%.

### Open points for this file
- Ada slide-narration voice: open decision (Flavio). Ada on camera = HeyGen Antonia, never cloned.
- Challenger names not approved: [FRENCH CHALLENGER] / [SPANISH CHALLENGER], provisional voices Gemini Puck / Leda.
- v3.1 upgrade: 11 of 11 former "Derived from narration" scenes now carry concrete visuals (upgraded_v3.1=yes). Gemini visual-check requests queued earlier were built on v3.0: re-queue for v3.1. The Gemini visual rubric and the Claude frame check still apply before render.
