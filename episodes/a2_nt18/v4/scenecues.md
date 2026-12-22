---
title: a2_nt18 scene-cue script v4.0 (Visual Standard v3 engine format)
episode_key: a2_nt18
clearance: public
author: Flavio Negri
presenter: Mark (AI-generated presenter)
next: "Contract Mobilisation and Data Gathering for CAFM and EAM: The First 90 Days"
identity: "hero diagram = THE LIVE SHEET (a simulated spreadsheet screen: rows stream to Maximo, a result column lights green or red per row, a counter climbs toward 4,000); opening = a Wednesday email countdown to Friday; accent spreadsheet green #1E7B45 and error red #C62828"
credit: "MxLoader is a free tool created and maintained by Bruno Portaluri (MaximoDev, bportaluri.com). Credited by name in the narration (sections 0B and 1), on screen (lower third S03b) and on the end card."
---

# 4,000 Assets by Friday: Loading Maximo Data With MxLoader, the Free Tool by Bruno Portaluri

**Series:** Contract Mobilisation and Data Gathering. **Presenter:** Mark, AI-generated, labelled on screen. **Challenger:** placeholder "Challenger".
**Look:** navy #0B1726, spreadsheet green #1E7B45 for success, red #C62828 for errors, Maximo blue #1F5FBF. Spreadsheet screens are simulated (no real product screenshots, no logos) and labelled "Simulated screen". Code and configuration panels carry "Illustrative, confirm for your version". Scenario figures carry "Synthetic example".
**Own identity:** the live sheet. A simulated spreadsheet fills the frame; rows stream out to a Maximo cylinder; the result column lights row by row; a counter climbs to 4,000. It opens the episode and returns in chapters 6, 8 and the close.
**Visual families (addendum 22 Dec 01:40):** every scene cue carries `family=drawn|photo|slide`. Never more than two scenes in a row from one family (chapter wipes, title and end card excluded); at least 8 photo and 6 slide scenes. Photo scenes carry a stock search query (`kw=` or `photo_kw=`, Pexels or Pixabay only (owner decision 22 Dec), no identifiable faces, no third-party logos) and a drawn fallback; slide scenes are version-1-style multi-box slides, animated (boxes enter one by one, highlight moves, boxes slide or scale).

---

## 0. Hook

[[T01 hook_burst | id=S01 | text="4,000 assets. By Friday." | broll="Full-bleed: office desk at dusk, laptop showing a blurred spreadsheet, wall clock, no faces" | kw="laptop spreadsheet dusk office; deadline desk clock" | src="Pexels or Pixabay" | motion="push-in; an email notification slides in 'need all 4,000 assets in Maximo by Friday'; a countdown 'Wed 16:40' starts" | beats=0.8;1.8;2.8;3.6 | sfx=whoosh | family=photo | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
**NARRATION:** Wednesday, twenty to five. An email: the new site's four thousand assets need to be in Maximo by Friday, with their locations and specifications. Typing them in would take weeks. A database insert would skip every business rule Maximo has.
[[TS title_slide | id=S02 | text="4,000 Assets by Friday" | subtitle="Loading Maximo data with MxLoader, the free tool by Bruno Portaluri" | motion="title slides in over the live sheet"]]
There's a third way, and it's free.

---

## 0B. Roadmap

[[T02 presenter | id=S03 | slot=[MARK ON SCREEN] | layout=split, Mark left, live sheet paused right | lower_third="Mark, AI-generated presenter, SCAITECHS Academy" | text="Excel in, business rules on" | motion="push-in; AI label" | beats=1.0;2.5 | family=drawn]]
**MARK:** I'm Mark, an AI-generated presenter. The tool is MxLoader, created and maintained by Bruno Portaluri, who gives it to the Maximo community for free. All credit for it is his. We'll cover:
[[T14 timeline | id=S04 | text="What you'll get" | steps="What it is; Connecting to Maximo Application Suite 9.2; Anatomy of a sheet; Load order; A location hierarchy; Traps and side effects; Reconcile; By Friday" | motion="line draws; eight milestones pop" | beats=0.6;1.2;1.8;2.4;3.0;3.6;4.2 | family=drawn]]
what it is, how to connect it to Maximo Application Suite 9.2 with an API key, how a load sheet works, the order to load things in, a location hierarchy load, the traps and side effects, how to reconcile, and how the Friday deadline actually plays out.

---

## 1. What it is

[[CW chapter_wipe | id=S05 | chapter=1 | text="What it is" | hold=0.6 | sfx=whoosh]]
[[T04 architecture | id=S06 | text="Excel in front, Maximo rules behind" | motion="a spreadsheet block on the left; an arrow into an 'object structure' gate; then into Maximo with rule icons: required, domain, status, field class; each lights as named" | beats=5.4;10.9;16.3;21.7;27.1;32.6 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
**NARRATION:** MxLoader is a macro-enabled Excel workbook that reads and writes Maximo data through Maximo's own integration layer. Bruno Portaluri has developed it for more than a decade, following Maximo from the old object structure services, to REST, to API keys in Maximo Application Suite. His recent releases added binary and text file handling, and, in October twenty twenty-six, saved query support.
[[+ step=2 | text="Every record passes Maximo's business rules"]]
The point is this: every record goes through the same rules as a record typed on screen. Required fields, value lists, status rules, field validation classes. A direct SQL insert skips all of them.
[[T07 comparison | id=S07 | text="Four ways to get data in" | cols="Business rules; Speed; Use" | rows="Typing: all / very slow / a handful; MxLoader: all / moderate / hundreds to tens of thousands; Integration file import: all / moderate / scheduled; SQL insert: none / fast / not for business data" | motion="rows build; the SQL row stamps 'not for business data' in red" | beats=1.5;3.0;4.5;6.0 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
That's why a spreadsheet tool can be the safe option. It's slower than SQL, and that's a feature: the time goes into validation you'd otherwise skip.
[[KT kinetic | id=S08 | text="Free. As-is. Community-supported." | motion="three stamps land in turn" | sfx=tick | family=drawn]]
It's free, as-is, and community-supported.
[[PH photo | id=S08b | text="Read the author's guide first" | photo="Full-bleed: open laptop beside a printed manual with bookmarks, warm desk light" | kw="laptop printed manual bookmarks; reading documentation desk" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%" | beats=4.5;9;13.5 | family=photo | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
Support comes from its author and the community forum, not from IBM. So read the author's user guide and examples for your version before any serious load. They answer most questions before you have them, and his site is where new versions and fixes appear. One practical note: it's a macro workbook, and Office on Windows blocks macros in files downloaded from the internet. Download it only from the author's site, then unblock that one file in its properties, rather than lowering macro security for everything.

---

## 2. Connecting to Maximo Application Suite 9.2

[[CW chapter_wipe | id=S09 | chapter=2 | text="Connecting to Maximo Application Suite 9.2" | hold=0.6 | sfx=whoosh]]
[[T05 migration_path | id=S10 | text="From password to API key" | from="Maximo 7.6 style: user and password" | to="Maximo Application Suite 9.2: API key on the REST service" | steps="Integration user; Security group with only the needed object structures; API key with an expiry; MxLoader: REST service, API authentication" | motion="a padlock key turns into an API key card; four steps light in turn" | beats=4.5;8.9;13.4;17.8;22.3;26.7 | family=drawn]]
**NARRATION:** Here's what changed with Maximo Application Suite. The old way, a Maximo user name and password sent with each request, doesn't apply to the suite's REST calls. You authenticate with an API key. So: create a dedicated integration user. Give it a security group with only the object structures the load needs. Create an API key for that user, with an expiry date. Then in MxLoader's configuration, choose the REST service and API authentication, and paste the key.
[[T11 pitfall | id=S11 | text="Pitfall: BMXAA9301E on a custom object structure" | fix="Fix: give the object structure an authorisation application and grant it to the user's group" | motion="a red error code types in; flips to a fix showing the authorisation field filled" | beats=4.3;8.7;13;17.3;21.7 | family=drawn]]
The first error most people meet in the suite is about object structure authorisation. Object structure security is switched on by default, and community reports describe custom or copied object structures failing until they're given an authorisation application, and the user's group is granted access to it. The standard API object structures, the ones beginning with MXAPI, work out of the box, subject to security.
[[T13 checklist | id=S12 | text="API key hygiene" | items="One integration user per purpose; Never a personal admin key; Key not stored in a shared workbook; Expiry date set; Revoked after the load" | motion="items tick; a key icon gets a timer" | sfx=tick | beats=1.5;3.0;4.5;6.0;7.5 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
And treat the key like a password, because it is one. One integration user per purpose. Never an administrator's personal key. Don't leave the key saved in a workbook you email around. Set an expiry. Revoke it when the load is done. And in Maximo Application Suite, practitioners report that object structure permissions are granted through the suite's security group pages, so involve whoever administers the suite, not only the Maximo administrator, a day before you need the access.
[[T15 challenger | id=S13 | who=Challenger | text="Can't I just use my own admin key? It's quicker." | motion="question card slides in; music dips" | family=drawn]]
**CHALLENGER:** Can't I just use my own administrator key? It's quicker.
[[T03 pip | id=S14 | pip=Mark | main="an audit trail: 4,000 changed records all stamped with one personal name; then the same trail stamped 'integration user: site load'" | text="Every change carries the key's identity" | motion="Mark picture-in-picture; stamps change" | beats=4.2;8.4;12.6 | family=photo | photo_kw="excel spreadsheet laptop close up" | layout_hint="text or presenter over a full-bleed real photo, Ken Burns 100 to 106%" | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
**MARK:** Every record you load will carry that key's identity in the audit trail. Four thousand changes signed with your personal name, done with rights far wider than the job needs. A dedicated user takes ten minutes and gives you a clean trail.

---

## 3. Anatomy of a load sheet

[[CW chapter_wipe | id=S15 | chapter=3 | text="Anatomy of a load sheet" | hold=0.6 | sfx=whoosh]]
[[T04 architecture | id=S16 | text="One sheet, one object structure" | motion="simulated sheet; the header rows highlight in turn: object structure and main object; action cell; where clause; attribute names; then data rows fill" | beats=1.0;2.0;3.0;4.0;5.0 | family=drawn]]
**NARRATION:** Each sheet is one load or one query against one object structure. The first row names the object structure and its main object. One cell holds the action. Another holds an optional where clause for queries. The next row holds the attribute names as column headers. And from there down, one record per line.
[[KT kinetic | id=S17 | text="Query first. Then load." | motion="a magnifier, then an upload arrow" | sfx=tick | family=photo | photo_kw="truck loading dock warehouse" | layout_hint="text or presenter over a full-bleed real photo, Ken Burns 100 to 106%" | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
The best habit: query first, load second.
[[T12 code | id=S18 | text="Children in dotted columns" | lang=text | motion="simulated sheet: parent columns repeat on three rows; dotted child columns ASSETSPEC.ASSETATTRID and ASSETSPEC.NUMVALUE fill; rows group under one parent bracket" | label="Simulated screen, illustrative" | beats=4.7;9.3;14;18.7;23.3 | family=drawn]]
Query a few existing records into a fresh sheet and you get the exact columns, formats and codes Maximo expects. Then copy that layout for your load. Query mode is also the safest way to learn: you can't break anything by reading. Child records, like asset specifications, use dotted column names, and the parent's columns repeat on every child line, sorted by the parent key, so the rows group correctly.
[[T07 comparison | id=S19 | text="Two actions people confuse" | cols="AddChange; Sync" | rows="Main record: create or update / create or update; Child rows not in the sheet: left alone / may be removed, depending on version and structure" | motion="split screen; a child spec row disappears on the Sync side" | beats=4.5;9;13.4;17.9 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
Of the actions, two cause most of the trouble. AddChange creates or updates. Sync does too, but treats child records differently, and depending on the version and the structure, children missing from your sheet can be removed. Read the author's guide for your version, and test both on a copy before you touch specifications in production.

---

## 4. Load order

[[CW chapter_wipe | id=S20 | chapter=4 | text="Load order" | hold=0.6 | sfx=whoosh]]
[[T14 timeline | id=S21 | text="Parents before children" | steps="Domains and classifications; Persons, labour, crafts; Locations, parents first; Assets; Specifications and meters; Items and inventory; Job plans; PMs" | motion="timeline draws; each block lights; arrows show dependencies" | beats=1.0;2.0;3.0;4.0;5.0;6.0;7.0 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
**NARRATION:** Maximo data has dependencies, so load in order. Reference data first: value lists and classifications. Then people and crafts. Then locations, top of the hierarchy first. Then assets, then their specifications and meters. Then items and inventory, job plans, and finally preventive maintenance, which needs almost everything else to exist.
[[PH photo | id=S22 | text="Rehearse every step" | photo="Full-bleed: warehouse with labelled shelves and boxes in rows, wide aisle, no logos" | kw="warehouse labelled shelves aisle; organised storage boxes" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%" | beats=4.1;8.3 | family=photo | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
Each step gets its own sheet, its own exceptions list, and its own reconciliation. And every step runs in a test system first, from the same files you'll use in production.

---

## 5. A location hierarchy

[[CW chapter_wipe | id=S23 | chapter=5 | text="A location hierarchy" | hold=0.6 | sfx=whoosh]]
[[T04 architecture | id=S24 | text="Synthetic site: 1 site location, 3 buildings, 41 floors, 612 rooms" | motion="a tree draws top-down: site, buildings, floors, rooms; a counter reaches 657 locations; the system name 'PRIMARY' labels the hierarchy" | beats=1.0;2.0;3.0;4.0 | family=drawn]]
**NARRATION:** Let's load a location hierarchy. A synthetic site: three buildings, forty-one floors, six hundred and twelve rooms. Six hundred and fifty-seven locations, with their parents.
[[T11 pitfall | id=S25 | text="Pitfall: children before parents" | fix="Fix: sort by level; load top-down; one level per pass if needed" | motion="room rows fail with 'parent does not exist'; flips to a level-sorted sheet" | beats=4.6;9.2;13.8 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
Sort them by level, and load top-down. If a room arrives before its floor, it fails because the parent doesn't exist yet. The safe way is one pass per level: buildings, then floors, then rooms. Each pass reads the result column before the next one starts.
[[T09 chart | id=S26 | text="Rehearsal passes (synthetic)" | motion="bars per pass: site and buildings 4 ok; floors 41 ok; rooms 612: 598 ok, 14 errors; rerun 14 ok" | illustrative=true | beats=1.0;2.0;3.0;4.0 | family=drawn]]
In our example, the first two passes load cleanly. The rooms pass loads five hundred and ninety-eight and rejects fourteen: twelve had a floor code with a trailing space, two had descriptions longer than the field. Fix the source, rerun just those fourteen, done.

---

## 6. Batches and errors

[[CW chapter_wipe | id=S27 | chapter=6 | text="Batches and errors" | hold=0.6 | sfx=whoosh]]
[[T04 architecture | id=S28 | text="The live sheet" | motion="simulated sheet streams rows to a Maximo cylinder; the result column lights green row by row; three rows turn red with messages; a counter climbs" | beats=1.0;2.0;3.0;4.0;5.0 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
**NARRATION:** Now the settings that decide whether one bad row ruins your evening. The service matters. With the older object structure service, one bad record in a batch can roll back the whole batch. With the REST service, good records are saved and bad ones report their own error, row by row.
[[KT kinetic | id=S29 | text="Batch of one for dirty data." | motion="a big batch splits into single rows" | sfx=tick | family=drawn]]
And the batch size matters.
[[T09 chart | id=S30 | text="Batch size vs time (synthetic, 4,000 rows)" | motion="bars: batch 1: 52 minutes; batch 50: 14 minutes; batch 200: 11 minutes; an amber note on batch 200 'one bad row hides others'" | illustrative=true | beats=4.7;9.4;14.2;18.9 | family=drawn]]
A batch size of one isolates every bad row, at the cost of speed. For a first pass of dirty data, that's what you want. Once the data is clean, batches of fifty to two hundred are much faster. In our synthetic test, four thousand rows took about fifty minutes at one per batch, and about fourteen at fifty.
[[T13 checklist | id=S31 | text="Error handling settings" | items="REST service for big loads; Stop on error off, with an error column; Batch of 1 for the first pass; Bigger batches once clean" | motion="items tick" | sfx=tick | beats=1.5;3.0;4.5;6.0 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
Turn stop-on-error off for bulk passes, and add an error column so every rejected row keeps its message beside it. Then sort by that column, fix the source, and rerun only the failures.
[[KT kinetic | id=S31b | text="Fix the source, not the sheet." | motion="an arrow points back from the sheet to the source file" | sfx=tick | family=drawn]]
Fix the source file, or the next rehearsal brings the error back.

---

## 7. Traps and side effects

[[CW chapter_wipe | id=S32 | chapter=7 | text="Traps and side effects" | hold=0.6 | sfx=whoosh]]
[[PH photo | id=S32b | text="Most failures start in preparation" | photo="Full-bleed: hands sorting paper forms into trays on a desk, no faces" | kw="sorting paperwork trays hands; office forms sorting" | src="Pexels or Pixabay" | motion="Ken Burns pan right" | beats=4.2;8.4;12.6;16.8;21 | family=photo | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
**NARRATION:** Most load failures are preparation failures. Keep three files apart: the source file in the business's own layout, a mapping sheet that says how each source column becomes a Maximo attribute, and the load sheet, generated by a script from the other two. Then every rehearsal produces exactly the same load sheet from the same input, and a corrected source flows straight through.
[[T07 comparison | id=S33 | text="Excel traps" | cols="What you typed; What Excel kept" | rows="00412 / 412; 03/04/2026 / 3 April or 4 March; 123456789012 / 1.23457E+11; 'PUMP ' / 'PUMP ' with a space" | motion="split screen; each value mutates as it crosses; red flags" | beats=1.5;3.0;4.5;6.0 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
And Excel has opinions. It strips leading zeros from codes that look like numbers. It reads dates in your computer's regional format. It turns long numeric codes into scientific notation. And it keeps trailing spaces nobody can see. Format code columns as text before pasting, use year-month-day dates, and trim everything in the preparation step.
[[T04 architecture | id=S34 | text="What else fires when you load" | motion="a loaded record in the centre; around it, five side effects light up as named: workflow starts; escalations pick it up; emails go out; numbers auto-generate; PMs generate work" | beats=1.0;2.0;3.0;4.0;5.0 | family=drawn]]
Then remember that loading through business rules means business behaviour too. Workflows can start automatically on new records. Escalations can pick them up overnight. Communication templates can email people about four thousand new assets. Autonumbering can override the keys you supplied. And active preventive maintenance can start generating work orders.
[[T11 pitfall | id=S35 | text="Pitfall: 4,000 emails at 2 a.m." | fix="Fix: list side effects; agree what to pause; load inactive, activate in a second pass" | motion="an envelope counter spins to 4,000; flips to fix" | beats=4.5;9.1;13.6;18.1;22.7 | family=drawn]]
So list them before the load, agree with the system owner what to pause, and switch it back on afterwards, in writing. Check the overnight jobs too: a cron task that recalculates something for every new asset can turn a ten-minute load into a slow Monday morning for everyone. A common pattern: load records in a non-active status, check them, then change the status in a second pass.

---

## 8. Reconcile

[[CW chapter_wipe | id=S36 | chapter=8 | text="Reconcile" | hold=0.6 | sfx=whoosh]]
[[T06 matrix | id=S37 | text="Three-way reconciliation" | cols="Source file; Load results; Query back from Maximo" | rows="Locations 657; Assets 4,000; Specifications 11,200" | motion="grid builds; each row's three counts land and tick green; one amber cell resolves" | beats=1.0;2.5;4.0;5.5 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
**NARRATION:** A load isn't finished when the macro stops. Reconcile three ways. Count the rows in the source file. Count the successes in the result column. Then use MxLoader in query mode to read the records back from Maximo and count them. All three numbers must agree, or have a written explanation.
[[PH photo | id=S38 | text="Field checks close the loop" | photo="Full-bleed: technician's hand pointing a tablet at an asset tag on a pump, no face, no logos" | kw="technician tablet asset tag pump; maintenance tablet hand" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 107%" | beats=4.2;8.4;12.6 | family=photo | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
Then go beyond counts. Compare a sample of records field by field between the source and the query-back sheet, and ask someone on site to check twenty assets against the system. Counts prove nothing was lost. Field checks prove nothing was changed.
[[KT kinetic | id=S38b | text="Keep the evidence." | motion="files drop into a folder labelled with the date" | sfx=tick | family=drawn]]
Keep the result sheets as evidence.
[[PH photo | id=S39 | text="Query back. Compare. Sign." | photo="Full-bleed: pen signing a printed report on a desk, hands only" | kw="signing document pen hands; sign off report" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%" | beats=4.2;8.4;12.6 | family=photo | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
The source file, the result sheets with their error columns, and the query-back sheet, dated and filed together, are the audit trail of the load. When someone asks in six months where an asset came from, that folder answers in a minute.

---

## 9. By Friday

[[CW chapter_wipe | id=S40 | chapter=9 | text="By Friday" | hold=0.6 | sfx=whoosh]]
[[T14 timeline | id=S41 | text="Wednesday to Friday (synthetic)" | steps="Wed 17:00 integration user and key; Wed evening prepare and validate; Thu 09:00 rehearsal in test; Thu 14:00 fixes; Fri 08:00 production load; Fri 13:00 reconciled and signed" | motion="timeline draws; each slot fills; the live sheet counter reaches 4,000 at Friday midday" | beats=1.0;2.0;3.0;4.0;5.0;6.0 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
**NARRATION:** So, back to Wednesday. By five, an integration user, a security group and an API key with an expiry. Wednesday evening: the source converted into load sheets by a repeatable script, with a validation pass that returns forty-three problems to the site team before anything is loaded. Thursday morning: a full rehearsal in the test system. Thursday afternoon: fixes. Friday at eight: the production load, with side effects paused. By one o'clock: reconciled three ways and signed.
[[T08 metric | id=S42 | text="Friday, 13:00 (synthetic)" | motion="counters: locations 657; assets 4,000; specifications 11,200; errors in production 0; emails sent 0" | sfx=tick | beats=1.0;2.0;3.0;4.0 | family=drawn]]
Six hundred and fifty-seven locations, four thousand assets, eleven thousand two hundred specifications. Zero errors in production, because every error happened on Thursday. And zero accidental emails.
[[T15 challenger | id=S43 | who=Challenger | text="When shouldn't I use MxLoader?" | motion="question card slides in from the left" | family=drawn]]
**CHALLENGER:** And when is MxLoader the wrong tool?
[[T03 pip | id=S44 | pip=Mark | main="three cards: very large volumes, hundreds of thousands of rows; recurring scheduled interfaces; data that bypasses rules on purpose, like history archives" | text="The right tool, not the only one" | motion="Mark picture-in-picture; cards deal in" | beats=4.8;9.6;14.4;19.2 | family=photo | photo_kw="engineer laptop on site hands" | layout_hint="text or presenter over a full-bleed real photo, Ken Burns 100 to 106%" | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
**MARK:** When the volume runs to hundreds of thousands of rows, use the integration framework's file import or a planned migration tool. When it has to run every night, build a proper interface; a spreadsheet someone runs weekly is an interface without monitoring. And history archives that must keep old statuses and dates belong in a migration design, not a spreadsheet.

---

## 10. Close

[[CW chapter_wipe | id=S45 | chapter=10 | text="Close" | hold=0.6 | sfx=whoosh]]
[[T08 metric | id=S45a | family=slide | text="MxLoader: free, by Bruno Portaluri" | motion="credit card: the MxLoader workbook icon; a counter ticks to 4,000 rows; caption 'free tool by Bruno Portaluri'" | beats=1.0;3.0 | sfx=tick]]
**MARK:** First, a word of thanks. MxLoader exists because Bruno Portaluri builds it and gives it away.
[[KT kinetic | id=S45b | text="Thank you, Bruno." | motion="a simple thank-you card flips in" | sfx=tick | family=photo | photo_kw="server room lights" | layout_hint="text or presenter over a full-bleed real photo, Ken Burns 100 to 106%" | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
Thank you, Bruno.
[[T03 pip | id=S46 | pip=Mark | main="the live sheet returns; the counter sits at 4,000; every result cell green" | text="Recap: key, sheet, order, side effects, reconcile" | motion="Mark picture-in-picture; cells glow" | beats=1.0;2.0;3.0;4.0 | family=drawn]]
So. A dedicated integration user and an expiring API key on the REST service. Query first to get the layout. Load parents before children. Batches of one for dirty data, an error column, and reruns of only the failures. Pause the side effects in writing. Reconcile three ways. And thank Bruno Portaluri, whose free tool makes Friday possible.
[[T02 presenter | id=S47 | slot=[MARK ON SCREEN] | layout=full frame, Mark at desk | text="Next: the first 90 days" | motion="push-in; next card slides in" | beats=3.9;7.8;11.7 | family=drawn]]
Next time: the first ninety days of a contract mobilisation, where loads like this one fit into a plan with gates. The full checklist is in the article on our website, with a link to the author's own site.
[[EC end_card | id=S48 | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | next="Contract Mobilisation and Data Gathering for CAFM and EAM: The First 90 Days" | credit="MxLoader is created and maintained by Bruno Portaluri (bportaluri.com). Free; provided as-is; community-supported." | disclaimer="General information only. Examples are synthetic; screens are simulated. Confirm settings for your MxLoader and Maximo versions. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice, or for decisions based on this content." | ai_notice="Mark is an AI-generated presenter. The voice is synthetic." | motion="end card elements slide in; music rises"]]
**NARRATION:** Thanks for watching.

---

## Data payloads (YAML, keyed by scene id)

```yaml
data:
  S07:
    columns: ["Business rules", "Speed", "Use"]
    rows:
      - ["Typing on screen", "all", "very slow", "a handful"]
      - ["MxLoader", "all, via object structures", "moderate", "hundreds to tens of thousands"]
      - ["Integration file import", "all", "moderate", "scheduled or scripted"]
      - ["SQL insert", "none", "fast", "not for business data"]
  S10:
    stages: ["Integration user", "Security group: only needed object structures", "API key with expiry", "MxLoader: REST service, API authentication"]
  S18:
    code: |
      MXAPIASSET | ASSET | AddChange
      ASSETNUM | SITEID | DESCRIPTION  | CLASSSTRUCTUREID | ASSETSPEC.ASSETATTRID | ASSETSPEC.NUMVALUE
      PMP-1001 | NORTH  | Feed pump 1  | 1204             | FLOWRATE              | 45
      PMP-1001 | NORTH  | Feed pump 1  | 1204             | HEAD                  | 32
      PMP-1002 | NORTH  | Feed pump 2  | 1204             | FLOWRATE              | 45
  S21:
    steps: ["Domains and classifications", "Persons, labour, crafts", "Locations (parents first)", "Assets", "Specifications and meters", "Items and inventory", "Job plans", "PMs"]
  S26:
    groups: ["Site and buildings", "Floors", "Rooms", "Rooms rerun"]
    series:
      - {name: "Loaded", values: [4, 41, 598, 14]}
      - {name: "Errors", values: [0, 0, 14, 0]}
  S30:
    groups: ["Batch 1", "Batch 50", "Batch 200"]
    series:
      - {name: "Minutes for 4,000 rows (synthetic)", values: [52, 14, 11]}
  S33:
    columns: ["Typed", "Kept by Excel"]
    rows:
      - ["00412", "412"]
      - ["03/04/2026", "3 April or 4 March"]
      - ["123456789012", "1.23457E+11"]
      - ["'PUMP '", "'PUMP ' (trailing space)"]
  S37:
    columns: ["Source file", "Load results", "Query back"]
    rows:
      - ["Locations", 657, 657, 657]
      - ["Assets", 4000, 4000, 4000]
      - ["Specifications", 11200, 11200, 11200]
  S42:
    counters:
      - {label: "Locations", value: 657}
      - {label: "Assets", value: 4000}
      - {label: "Specifications", value: 11200}
      - {label: "Errors in production", value: 0}
      - {label: "Accidental emails", value: 0}
```
