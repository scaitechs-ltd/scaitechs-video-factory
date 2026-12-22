---
title: EVO_Ep11 scene cues v4.0 (Visual Standard v3, new engine) — Moving Data Into MRI Evolution: Load Order Is the Migration
presenter: Ada (AI-generated presenter)
series: MRI Evolution Deep Dives
next: "Case Study: 300 Sites in Twelve Weeks"
format: cue grammar of MAS92_Ep00_SceneCues_v3.1.md; "#### Part n" lines mark narration parts and are skipped by the parser.
clearance: public; all organisations and figures synthetic
---

# Moving Data Into MRI Evolution: Load Order Is the Migration

**Series:** MRI Evolution Deep Dives. **Presenter:** Ada (AI-generated, labelled). **Challenger:** placeholder "Challenger".
**Scope note:** this is the reusable method from any source (spreadsheets, another CAFM, an EAM system). The next episode applies it to a 300-site case; the Maximo-specific route is covered in the separate Maximo-to-Evolution series.
**Episode identity:** opening = a single asset record under a magnifier with a stopwatch: "where did this come from?"; hero diagram = a load-order dependency graph (DAG) that lights in sequence and rejects an out-of-order block; signature visual = a provenance stamp on every row (source, key, rule version, batch). Accent: pipeline orange #F28C28 on navy.

**Visual families (addendum 22 Dec 01:40):** every scene carries family=drawn | photo | slide (chapter wipes and the end card are family=transition). Never more than two scenes in a row from one family; at least 8 photo/B-roll and 6 slide scenes. Photo scenes carry a stock search query (kw=, Pexels/Pixabay/Unsplash, no faces, no logos) and a fallback drawn illustration (fallback=). Slide scenes are version-1-style multi-box slides, animated (slide_style=). Kinetic scenes tagged photo use the kt_plate layout (words over the photo); PiP scenes tagged photo put the presenter card over the photo backdrop — the engine may need a small change to honour family on those kinds (see report).

## 0. Cold open

#### Part 1
[[T01 hook_burst | id=S01 | text="Where did this record come from?" | broll="Close-up of an equipment rating plate under a magnifying glass, shallow focus, no brand legible" | kw="rating plate magnifying glass; equipment label close up" | src="Pexels or Unsplash" | motion="push-in on the plate; a stopwatch starts at 0:00 in the corner; a question mark stamps on at 2.4 s" | beats=0.8;1.6;2.4;3.2 | sfx=whoosh | fallback="drawn line-art illustration of: Where did this record come from?" | family=photo]]
**ADA:** Six months after go-live, an auditor points at one asset and asks: where did this record come from?
[[T08 metric | id=S02 | text="Answer in 10 seconds, or 2 days" | motion="two stopwatches: one stops at 0:10 with a provenance stamp; the other spins past two days among spreadsheets" | beats=1.0;2.5 | sfx=tick | family=drawn]]
One team answers in ten seconds. Another spends two days digging through old spreadsheets and emails.
[[T02 presenter | id=S03 | slot=[ADA ON SCREEN] | lower_third="Ada · AI-generated presenter · SCAITECHS Academy" | text="Ada · AI-generated presenter" | motion="presenter card right; a provenance stamp rotates on the card" | beats=1.5;3.0 | kw="data migration laptop spreadsheets" | src="Pexels, Pixabay or Unsplash (no faces, no logos)" | layout_hint="presenter PiP over the photo backdrop, Ken Burns 100 to 106%" | fallback="drawn line-art illustration of: Ada · AI-generated presenter" | family=photo]]
I'm Ada, an AI-generated presenter.
[[T06 matrix | id=S04 | text="What a record must be able to say" | cols="Question; Answer held on the row" | rows="Where from?; source system; Which record there?; source key; Which rule shaped it?; mapping version; When loaded?; load batch" | motion="rows build; each answer stamps like a passport entry" | beats=1.5;3.0;4.5;6.0 | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
The difference isn't the tool. It's the method. Filling an import template is the easy part. Today: a source-neutral method for moving data into MRI Evolution, so that every record can explain itself.

## 0B. The route

[[TS title_slide | id=S05 | text="Moving Data Into MRI Evolution: Load Order Is the Migration" | series="MRI Evolution Deep Dives" | subtitle="A method that works from any source" | motion="title blocks drop in dependency order; the eight steps stack beneath as numbered chapter stamps" | steps="Scope and leave-behind; The target model; Profile; Map, with versions; Cleanse in the right place; Load in order; Reconcile three ways; Rehearse the cut-over" | layout_hint="title_roadmap: title settles to the top, then the route items drop in one by one on the spoken word" | beats=1.0;2.5;4.0;5.5;7.0;8.5;10.0;11.5 | family=drawn]]
**ADA:** Eight steps, in six chapters. Decide what to leave behind. Understand the target. Profile and map, with versions. Load in dependency order. Four ways it usually goes wrong. And reconcile, rehearse, and cut over.

## 1. What to move, and what to leave

[[CW chapter_wipe | id=S06 | chapter=1 | text="What to move, and what to leave" | hold=0.6 | sfx=whoosh | family=transition]]
[[T06 matrix | id=S07 | text="Three buckets, signed by both sides" | cols="Bucket; Examples; Where it goes" | rows="Load by go-live; live sites, maintainable assets, statutory schedules; MRI Evolution; Load later; non-critical assets, historical certificates; Evolution, first 90 days; Leave behind; closed sites, disposed assets, old job history; read-only archive" | motion="three columns fill; a signature stamps the bottom" | beats=2.0;4.0;6.0 | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
**ADA:** Step one is deciding what not to move. Every source has years of records that would only clutter the new system. So agree three buckets with the business: what must load by go-live, what can load in the first ninety days, and what stays behind in a read-only archive. Closed sites, disposed assets, and the old job history usually belong in that last bucket. The signatures matter. Six weeks in, someone will ask why last year's jobs aren't in the new system, and the signed scope is the answer.
[[PH photo | id=S08 | text="Archive, don't migrate" | photo="Full-bleed: archive boxes on metal shelves in a storeroom, soft light, labels unreadable" | kw="archive boxes metal shelving; records storage room" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%" | beats=3.5;7.0;10.5;14.0;17.5 | fallback="drawn line-art illustration of: Archive, don't migrate" | family=photo]]
Leaving history behind doesn't mean losing it. A read-only archive, searchable by site and asset, answers the occasional what happened here in two thousand and nineteen, without loading ten years of closed jobs into a live system. Agree how long the archive is kept, and who can search it, with whoever owns your records policy.
[[KT kinetic | id=S09 | text="Rules, not opinions." | motion="a 'keep?' question mark becomes a numbered rule" | sfx=tick | family=drawn]]
And write every exclusion as a rule, not a choice.
[[T03 pip | id=S10 | pip=Ada | text="An exclusion rule you can re-run" | main="a rule card: 'Exclude assets with status Disposed before 1 Jan, unless statutory'; a counter shows 1,150 rows matched" | motion="Ada PiP lower right" | beats=2.5;5.0 | kw="server racks blue light data centre" | src="Pexels, Pixabay or Unsplash (no faces, no logos)" | layout_hint="presenter PiP over the photo backdrop, Ken Burns 100 to 106%" | fallback="drawn line-art illustration of: An exclusion rule you can re-run" | family=photo]]
A rule can be re-run on the next extract and gives the same answer every time. Exclude assets disposed before a cut-off date, unless they're statutory. Exclude sites closed before contract start. If the same rule runs in every rehearsal, the counts become predictable, and surprises become visible.

## 2. Know the target before you map

[[CW chapter_wipe | id=S11 | chapter=2 | text="Know the target before you map" | hold=0.6 | sfx=whoosh | family=transition]]
[[T05 migration_path | id=S12 | text="MRI's published route" | steps="Client extracts; Client cleanses; Load to MRI import templates; MRI uploads and validates" | motion="four stages draw; the hand-over point between client and MRI is marked with a handshake icon" | beats=2.0;4.0;6.0 | family=drawn]]
**ADA:** MRI's current government framework listing describes its route plainly: the client extracts and cleanses the data, loads it into MRI's import templates, and MRI uploads and validates it. So the templates are the contract between you and MRI. Get them early, for your configured system, not a generic set. Ask which fields MRI validates on upload, what a rejection report looks like, and how long a full upload takes, because those three answers shape your rehearsal plan.
[[T06 matrix | id=S13 | text="Target data dictionary (extract)" | cols="Entity; Mandatory fields; Controlled lists; Depends on" | rows="Sites; code, name, address, postcode; region; –; Buildings; code, site, contract link; building type; Sites; Locations; number, floor, type; floor list, location types; Buildings; Assets; code, class, location, status; classes, statuses; Locations, classes" | motion="rows build; the 'depends on' column draws arrows between rows" | beats=2.0;4.0;6.0;8.0 | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
Then build a target data dictionary for the configured system: each entity, its mandatory fields, the controlled lists it uses, and what it depends on. Confirm it with whoever configured Evolution, because a mandatory field you didn't know about is a rejected row in every rehearsal. And make sure the test environment you rehearse into is configured like production will be. A rehearsal against last month's configuration proves very little.
[[T11 pitfall | id=S14 | text="Pitfall: classifications from two sources" | fix="Fix: one source per class, decided before load one" | motion="two identical class lists, one from an SFG20 feed, one from a template, collide; one fades" | beats=3.0;6.0 | family=drawn]]
Here's one that bites. If your classifications and task templates arrive through an SFG20 interface, don't load them again through the migration templates. Two sources for one list means duplicates, and duplicate classes mean duplicate planned maintenance.

## 3. Profile, then map with versions

#### Part 2
[[CW chapter_wipe | id=S15 | chapter=3 | text="Profile, then map with versions" | hold=0.6 | sfx=whoosh | family=transition]]
[[T09 chart | id=S16 | text="Profile before deciding (synthetic source)" | motion="bars build per check: rows 18,400; blank asset type 2,150; site names not matching 640; probable duplicates 1,020; distinct descriptions 1,380" | beats=2.0;4.0;6.0;8.0 | tag="Synthetic example" | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
**ADA:** Step three: measure the source before deciding anything. In a synthetic source of eighteen thousand four hundred asset rows, two thousand one hundred and fifty had no asset type, six hundred and forty had site names that matched nothing, about a thousand looked like duplicates, and there were thirteen hundred and eighty distinct descriptions.
[[T12 code | id=S17 | text="Three profiling queries (illustrative)" | lang=sql | motion="three short queries type in; each result count lands beside it" | label="Illustrative; run on a staging copy" | beats=2.0;4.0;6.0 | family=drawn]]
Those numbers come from a handful of queries on a staging copy: counts of blanks per column, values that don't match a reference list, and distinct values with their frequency. An afternoon's work that sizes the next three months.
[[PH photo | id=S17b | text="Profile on a copy, never on live" | photo="Full-bleed: laptop showing blurred spreadsheet columns on a desk next to a printed checklist, no text legible" | kw="laptop spreadsheet desk checklist; data analysis laptop office" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%" | beats=3.5;7.0;10.5;14.0 | fallback="drawn line-art illustration of: Profile on a copy, never on live" | family=photo]]
Run it on a copy in staging, never on the live source, and keep the results. When the second extract arrives a month later, run the same queries again. If the blanks have doubled, someone in the business needs to know before you load anything.
[[T06 matrix | id=S18 | text="Mapping specification v1.3 (extract)" | cols="Rule; Source; Target; Approved by; Version" | rows="M-014; desc contains 'emerg light'; class Emergency Lighting; electrical lead; 1.1; M-022; floor 'GF', 'Ground'; floor 00; CAF-M admin; 1.2; M-031; status 'Scrapped'; excluded; contract manager; 1.3" | motion="rows type in; the version column ticks from 1.1 to 1.3; an approver signature appears on each" | beats=2.0;4.0;6.0 | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
Step four: the mapping specification. Every rule in plain English, with an identifier, an approver, and the version it arrived in. Descriptions containing emergency light map to the emergency lighting class, approved by the electrical lead, version one point one. Floor labels G F and ground map to floor double zero.
[[T09 chart | id=S18b | text="Head, middle, tail" | motion="Pareto curve of 1,380 descriptions: the top few hundred cover most rows (workshops), a middle band (keyword rules), a long tail (site checks)" | beats=3.5;7.0;10.5;14.0;17.5;21.0;24.5;28.0;31.5;35.0 | tag="Synthetic example" | family=drawn]]
Assets with status scrapped are excluded. Each rule is short enough to read aloud, and specific enough to run as code. With thirteen hundred and eighty distinct descriptions, don't write a rule for each. Map the most frequent ones in workshops with the trade leads, use keyword rules for the middle, and send the rare leftovers to a site check instead of guessing. The next episode shows how far that gets you. Keep every mapping decision in the specification, even the ones that seem obvious today, because in a year nobody will remember why boiler house became plant room.
[[KT kinetic | id=S19 | text="Version the rules too." | motion="a rulebook gains version tabs 1.1, 1.2, 1.3" | sfx=tick | kw="data migration laptop spreadsheets" | src="Pexels, Pixabay or Unsplash (no faces, no logos)" | layout_hint="kt_plate: words over the photo, Ken Burns 100 to 106%" | fallback="drawn line-art illustration of: Version the rules too." | family=photo]]
Version the rules, not just the data.
[[T03 pip | id=S20 | pip=Ada | text="Every row knows which rules shaped it" | main="a row with a small 'mapping v1.3' tag; changing a rule creates v1.4 and a re-run" | motion="Ada PiP lower left" | beats=2.5;5.0 | family=drawn]]
When a rule changes between rehearsals, the version number changes, and every row records which version shaped it. That's half of the ten-second answer from the opening.
[[T07 comparison | id=S21 | text="Step five: where to fix each problem" | cols="Fix in the source; Fix in staging; Fix after go-live" | rows="Still in daily use / one-off transformations / needs a site visit; e.g. live site names / e.g. floor labels, frequencies / e.g. unverified non-critical assets" | motion="three columns; problem cards drop into each" | beats=2.0;4.0;6.0 | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
Step five: decide where each problem gets fixed. In the source, if it's still being used every day. In staging, for one-off transformations like floor labels. Or after go-live, when only a site visit can settle it, with an owner and a date.
[[KT kinetic | id=S21b | text="Never fix it twice." | motion="a fix in the target is erased by a reload; a fix in staging survives" | sfx=tick | family=drawn]]
What you must never do is fix the same problem twice.
[[T11 pitfall | id=S21c | text="Pitfall: hand fixes in the test system" | fix="Fix: every correction becomes a rule or a source change" | motion="a hand-edited record vanishes when the test system is reloaded" | beats=3.0;6.0 | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
The classic trap is correcting records by hand in the test system after rehearsal one. They look fixed. Then rehearsal two reloads from source, and every hand fix disappears. Every correction has to become a rule, or a change in the source.

## 4. Load in dependency order

[[CW chapter_wipe | id=S22 | chapter=4 | text="Load in dependency order" | hold=0.6 | sfx=whoosh | family=transition]]
[[T04 architecture | id=S23 | text="The load-order graph" | motion="dependency graph lights node by node: reference lists → sites → buildings and floors → locations → classifications and instruction sets → assets → PPM schedules → open work; an 'assets' block tries to load before 'locations' and bounces red" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5 | family=drawn]]
**ADA:** Step six is the one that gives this episode its title. Entities depend on each other, so they load in order. Reference lists first: statuses, priorities, floor codes, location types. Then sites, buildings and floors. Then locations. Then classifications and instruction sets. Then assets, which need all of those. Then schedules, which need assets and instruction sets. And last, any open work.
[[KT kinetic | id=S24 | text="Out of order = rejected." | motion="a block lands early and turns red" | sfx=tick | kw="spreadsheet printout highlighter" | src="Pexels, Pixabay or Unsplash (no faces, no logos)" | layout_hint="kt_plate: words over the photo, Ken Burns 100 to 106%" | fallback="drawn line-art illustration of: Out of order = rejected." | family=photo]]
Load out of order, and rows are rejected.
[[T03 pip | id=S24b | pip=Ada | text="Rejected for the wrong reason" | main="a perfect asset row rejected because its location doesn't exist yet" | motion="Ada PiP lower left" | beats=2.5 | family=drawn]]
And the reasons have nothing to do with their quality: a perfect asset row fails because its room hasn't been loaded yet.
[[PH broll | id=S25 | text="One batch at a time, counted" | broll="Full-bleed: data centre aisle with blinking blue lights, slow dolly, no logos" | kw="server room aisle blue lights; data center corridor dolly" | src="Pexels or Pixabay video" | motion="slow dolly forward" | beats=3.5;7.0;10.5 | fallback="drawn line-art illustration of: One batch at a time, counted" | family=photo]]
Load each stage as a numbered batch, check its counts, and only then start the next stage. A failure in stage three is a two-hour fix. Discovered after stage seven, it's a full reload. Time each stage in rehearsal, so the cut-over plan uses measured durations, not hopes.
[[T12 code | id=S26 | text="Provenance on every row" | lang=text | motion="a row expands to show four extra columns: source system, source key, mapping version, load batch" | beats=2.0;4.0;6.0 | family=drawn]]
And stamp provenance on every row. Four fields: the source system, the key the record had there, the mapping version, and the load batch. Store them in user-defined fields or a cross-reference table that you keep. That's the other half of the ten-second answer.
[[T05 migration_path | id=S26b | text="One asset's journey (synthetic)" | steps="Source row AST-0004417; Rule M-014 classifies it; Rule M-022 sets floor 00; Batch R2-ASSETS-03 loads it; Auditor's question answered" | motion="a single row travels left to right, collecting stamps" | beats=2.0;4.0;6.0;8.0 | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
Follow one synthetic asset. In the old system it was row A S T four four one seven, described as emerg light, ground floor. Rule M fourteen made it emergency lighting. Rule M twenty-two set its floor to double zero. It loaded in batch three of rehearsal two. Six months later, when the auditor asks, one lookup shows all of that.
[[T15 challenger | id=S27 | who=CHALLENGER | text="Isn't that overkill for a few thousand rows?" | motion="card slides in from the right; music dips" | family=drawn]]
**CHALLENGER:** Four extra fields on every row? Isn't that overkill?
[[T03 pip | id=S28 | pip=Ada | text="Cheap now, priceless at the first dispute" | main="an auditor's question answered by one lookup; a spreadsheet hunt crossed out" | motion="Ada PiP lower right" | beats=2.5;5.0 | family=drawn]]
**ADA:** It costs a few columns in staging. The first time a client disputes an asset count, or an auditor asks why a schedule exists, it pays for itself many times over.

## 5. Four ways it goes wrong

[[CW chapter_wipe | id=S28b | chapter=5 | text="Four ways it goes wrong" | hold=0.6 | sfx=whoosh | family=transition]]
[[PH photo | id=S28c | text="Cleansing always takes longer" | photo="Full-bleed: tired desk late evening with stacks of printed spreadsheets and a cold coffee, no people" | kw="late night office desk papers coffee; overtime desk documents" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%" | beats=3.5;7.0;10.5;14.0;17.5 | fallback="drawn line-art illustration of: Cleansing always takes longer" | family=photo]]
**ADA:** Four failures turn up again and again, and industry write-ups on failed implementations list most of them. First, cleansing takes longer than planned. Teams plan two weeks and need six, because the business has to make decisions, not just the data team. Which of two conflicting addresses is right? Is this unit still on the contract? Only someone who owns the answer can say.
[[KT kinetic | id=S28d | text="Decisions, not data, take time." | motion="an hourglass labelled 'decisions' drains slower than one labelled 'data'" | sfx=tick | family=drawn]]
Data work is fast. Business decisions are slow.
[[T13 checklist | id=S28e | text="The other three" | items="Reference lists loaded after transactions; Mapping spec not versioned; No owner for post go-live fixes" | motion="items tick, each with a red warning icon" | beats=2.0;4.0;6.0 | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
Second, reference lists loaded after the records that need them, so whole batches fail. Third, a mapping specification kept in someone's head or in a file nobody versions, so rehearsal two doesn't behave like rehearsal one. And fourth, no owner for the fixes deferred to after go-live, so the after-go-live list quietly becomes permanent.
[[KT kinetic | id=S28f | text="Deferred needs an owner." | motion="a 'later' sticky note gets a name and a date" | sfx=tick | family=drawn]]
Every deferred fix gets a name and a date.
[[T03 pip | id=S28g | pip=Ada | text="Plan the slow parts first" | main="a project plan where decision workshops start in week one, before any loading" | motion="Ada PiP lower right" | beats=2.5;5.0 | kw="team workshop whiteboard data" | src="Pexels, Pixabay or Unsplash (no faces, no logos)" | layout_hint="presenter PiP over the photo backdrop, Ken Burns 100 to 106%" | fallback="drawn line-art illustration of: Plan the slow parts first" | family=photo]]
The cure for the first is to start the decision workshops in week one, before anyone has loaded anything, and to put a business owner, not a data analyst, in charge of each list.

## 6. Reconcile, rehearse, cut over

#### Part 3
[[CW chapter_wipe | id=S29 | chapter=6 | text="Reconcile, rehearse, cut over" | hold=0.6 | sfx=whoosh | family=transition]]
[[T08 metric | id=S30 | text="Extracted = excluded + loaded + rejected" | motion="equation builds: 18,400 = 3,050 + 15,210 + 140; the equals sign turns green" | beats=2.0;4.0;6.0 | tag="Synthetic example" | family=drawn]]
**ADA:** Step seven: reconcile in three layers. Layer one is counts. Every extracted row is either excluded by a rule, loaded, or rejected with a reason. Here: three thousand and fifty excluded, fifteen thousand two hundred and ten loaded, a hundred and forty rejected. Eighteen thousand four hundred. Every row accounted for.
[[T06 matrix | id=S31 | text="Three layers of reconciliation" | cols="Layer; Checks; Example" | rows="Counts; extracted = excluded + loaded + rejected; per entity, per site; Values; key fields compared row by row; class, location, status; Sample; records opened on screen and on site; 50 assets, 5 sites" | motion="three rows build; a tick lands on each" | beats=2.0;4.0;6.0 | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
Layer two is values: key fields compared row by row between staging and Evolution, like class, location and status. Counts can match while values don't. Layer three is a sample: fifty records opened on screen, and five sites checked on foot. Put all three layers in one reconciliation report per rehearsal, and compare rehearsals side by side, so a change in any number has to be explained.
[[T15 challenger | id=S32 | who=CHALLENGER | text="What about the 140 rejects?" | motion="card slides in from the left; music dips" | family=drawn]]
**CHALLENGER:** And the hundred and forty rejects? Do we just fix them by hand?
[[T09 chart | id=S33 | text="Rejects by reason, rehearsal 1 (synthetic)" | motion="bars: 62 missing mandatory field, 41 unknown location, 25 invalid class, 12 duplicate key; each bar gets a 'rule fix' tag" | beats=2.0;4.0;6.0 | tag="Synthetic example" | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
**ADA:** Group them by reason first. Sixty-two missing a mandatory field, forty-one pointing at unknown locations, twenty-five with invalid classes, twelve duplicate keys. Most can be fixed by a rule, which survives the next rehearsal. In our synthetic project, rule fixes took rehearsal two down to eleven rejects, each one a genuine question for a site visit rather than a data error.
[[T10 timeline | id=S34 | text="Step eight: the cut-over, hour by hour" | steps="Fri 18:00 final extract; Sat stage loads with counts; Sun 12:00 reconciliation; Sun 16:00 go or fall back; Mon 07:00 owners confirm their sites" | motion="weekend strip; each line gets an owner badge; a fall-back deadline flag at Sunday 16:00" | beats=2.0;4.0;6.0;8.0 | family=drawn]]
Step eight: rehearse at least twice, the second time against a fresh extract and at full volume, then write the cut-over hour by hour, with a named owner on every line, and a deadline after which you fall back rather than keep fixing. On Monday morning, each site or contract owner confirms their own statutory assets are there. And keep the source system read-only for a few weeks afterwards, so any question about a record can still be checked against where it came from.
[[T07 comparison | id=SR1 | text="Rehearsal two extract vs final extract" | cols="Change; Rows; What happens" | rows="New keys / 96 / same rules, no special handling; Keys gone / 31 / each needs a reason; Rows changed / 214 / check for bucket moves" | motion="split screen of two extracts; rows slide across and sort into three bins" | beats=2.0;4.0;6.0 | tag="Synthetic example" | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
**ADA:** Between the last rehearsal and the real weekend, the source keeps moving. Engineers still add assets, close sites and correct serial numbers. So compare the final extract with rehearsal two's, by source key. In our synthetic project: ninety-six new keys, thirty-one keys gone, and two hundred and fourteen rows where at least one mapped field had changed.
[[T13 checklist | id=SR2 | text="Delta review, in a morning" | items="New rows: same rules; Gone rows: a reason each; Changed rows: check for bucket moves" | motion="three bins fill with the sorted rows; each ticks" | beats=2.0;4.0;6.0 | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
**ADA:** That's three lists a person can review in a morning. New rows run through the same rules. Gone rows need a reason: disposed, merged, or deleted by mistake. Changed rows are checked for anything that moves a record between buckets, like a status that now excludes it.
[[KT kinetic | id=SR3 | text="Freeze the source." | motion="kt_block: a padlock closes on the source system" | beats=1.2 | sfx=tick | family=drawn]]
**ADA:** Then freeze the source for the final forty-eight hours.
[[T03 pip | id=SR4 | pip=Ada | text="Urgent changes on paper, keyed in later" | main="a short paper form; after go-live it gets its own batch number stamp and joins the provenance trail" | motion="Ada PiP lower left" | beats=2.5;5.0;7.5 | family=drawn]]
**ADA:** Anything urgent in those two days goes on a short paper form, and is keyed in after go-live with its own batch number, so even those records can explain where they came from.
[[PH photo | id=S35 | text="The method travels" | photo="Full-bleed: team whiteboard with sticky notes arranged in columns, no faces, writing unreadable" | kw="whiteboard sticky notes columns; project board planning" | src="Pexels or Unsplash" | motion="Ken Burns pan" | beats=3.5;7.0 | fallback="drawn line-art illustration of: The method travels" | family=photo]]
The same eight steps work from spreadsheets, from another CAF-M system, or from an E A M system. Only the extraction changes. If your source is IBM Maximo, the separate Maximo to Evolution series covers that extraction in detail; the load order, the provenance and the reconciliation are exactly the same.

## 7. Close

[[CW chapter_wipe | id=S36 | chapter=7 | text="Close" | hold=0.6 | sfx=whoosh | family=transition]]
[[T02 presenter | id=S37 | slot=[ADA ON SCREEN] | text="Recap" | motion="recap card: five takeaways tick in" | beats=1.5;3.0;4.5;6.0 | family=drawn]]
**ADA:** So: decide what to leave behind, by rule. Get the real templates and a target dictionary. Profile first, and version the mapping rules. Load in dependency order, with provenance on every row. And reconcile counts, values and a sample, twice, before the real weekend.
[[T09 chart | id=S38 | text="Next: 300 sites in 12 weeks" | motion="teaser: a UK outline with 300 dots appearing; a 12-week countdown" | beats=2.0 | family=drawn]]
Next time, the method under pressure: three hundred sites, forty-one thousand rows, and twelve weeks to go-live.
[[PH photo | id=S39 | text="Independent of MRI Software" | photo="Full-bleed: soft-focus network cables with blue light, no logos" | kw="network cables blue light blur; data cables bokeh" | src="Pexels or Unsplash" | motion="slow drift; small text block bottom left, no logos" | beats=3.5;7.0 | fallback="drawn line-art illustration of: Independent of MRI Software" | family=photo]]
MRI Evolution is a product of MRI Software. Sky Tecks is independent and not affiliated with MRI Software. Examples are synthetic, and nothing here is professional advice.
[[EC end_card | id=S40 | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | contact="info@scaitechs.com" | pointers="Article with the dictionary, mapping and reconciliation templates: scaitechs.com; Playlist: MRI Evolution Deep Dives" | disclaimer="General information only. Examples are synthetic. Validate with MRI Software documentation and your own testing. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice. MRI Evolution is a product of MRI Software; SCAITECHS LTD is not affiliated with MRI Software." | ai_notice="Ada is an AI-generated presenter. The voice is synthetic." | motion="elements slide in staggered; music rises" | family=transition]]
**ADA:** Thanks for watching.

---

## Data payloads (YAML, keyed by scene id)

```yaml
data:
  S16:
    rows: 18400
    blank_type: 2150
    site_name_unmatched: 640
    probable_duplicates: 1020
    distinct_descriptions: 1380
  S17:
    code: |
      -- blanks per column
      SELECT SUM(CASE WHEN asset_type IS NULL OR asset_type = '' THEN 1 ELSE 0 END) AS blank_type FROM stg_assets;
      -- values not in a reference list
      SELECT COUNT(*) FROM stg_assets a WHERE NOT EXISTS (SELECT 1 FROM ref_sites s WHERE s.site_name = a.site_name);
      -- distinct values with frequency
      SELECT description, COUNT(*) AS n FROM stg_assets GROUP BY description ORDER BY n DESC;
  S26:
    code: |
      src_system   = 'LEGACY-CAFM'
      src_key      = 'AST-0004417'
      map_version  = '1.3'
      load_batch   = 'R2-ASSETS-03'
  S30:
    extracted: 18400
    excluded: 3050
    loaded: 15210
    rejected: 140
    check: "3,050 + 15,210 + 140 = 18,400"
  S33:
    rejects: {missing_mandatory: 62, unknown_location: 41, invalid_class: 25, duplicate_key: 12}
    total: 140
```
