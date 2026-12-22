---
title: NT_10 scene cues v4.0 (Visual Standard v3 engine, rewrite of 22 Dec 2026)
clearance: public
source: narration.md in this folder (narration below is identical, word for word)
author: Flavio Negri
presenter: Ada (AI-generated presenter, labelled as AI on screen)
method: "Written from the compact source with tools/build.py; est times at 150 wpm; checked with the pre-gate in this folder's review.md. Engine gate tools/gate_v3.py runs only after narration is recorded and rendered."
---

# MRI Evolution Configuration: Stop the Drift Before It Starts

**Series:** MRI Evolution and MRI Concept. No episode numbers on screen. **Presenter:** Ada (AI-generated, labelled on screen; no face). **Challenger:** placeholder voice `[CHALLENGER]`, name not approved.
**Accent colour:** MRI teal #00857C, drift red #C8553D. **Episode identity (must differ from siblings):** "layer cake of nine configuration layers; hero diagram = a drift meter that climbs with each administrator and year". **Opening:** "cold open on decay: a v1-style drop-down list slide where 14 of 23 statuses fade to grey one by one"
**Structure (own to this episode, see ../VARIETY.md):** opening type Decay (before/after list); hero visual: the nine-layer cake with a drift meter that climbs with each administrator and year; chapter card: workbook tab: a spreadsheet tab with the chapter number pulls forward from a stack of tabs; intro presenter first, title on 'N stops', roadmap; chapter openers QPQQPPK (P photo, K kinetic then photo, Q presenter PiP over photo, A presenter then photo), close: recap as an animated checklist slide, then presenter, then end card.
**Format:** 16:9 master 1920x1080, long format. Product names in full; DB2, ORACLE, SQL SERVER in capitals on screen; Microsoft product names as Microsoft writes them ("SQL Server Reporting Services": open house-style decision).

## How to read this file

- Same conventions as MAS92_Ep00_SceneCues_v3.1: cues in `[[...]]` on their own line, stripped before TTS; a scene lasts until the next scene cue; `[[+ ...]]` is a build step aligned to the next word; data payloads in the YAML block at the end, keyed by scene id.
- Asset policy: Pexels, Pixabay or Unsplash only, logged in assets/manifest.csv; no logos, no recognisable people, no real client sites, no AI images imitating product screens. Simulated product screens are drawn by the engine and labelled "Simulated screen". Every scenario number carries the tag "Synthetic example".
- Every scene carries `family=drawn|photo|slide` (addendum 22 Dec 01:40): drawn = new v3 engine scenes; photo = real stock photo or B-roll with slow Ken Burns, with a `stock` search query and a drawn `fallback`; slide = version-1-style multi-box slide, animated (boxes enter one by one, highlight moves, boxes slide or scale). Never more than two scenes in a row from one family; chapter wipes are furniture and not counted.
- `est` is an estimate at 150 words a minute; the engine re-times every scene against the recorded narration.

## Notes for the illustrator and the render

- Overlap with the workflow automation episode is removed: this episode stops at the foundation (layers, reference data, service level definitions, roles, fields, change control). Rules, escalations and notifications are only named as layer 7 and handed to the next episode.
- Hero diagram: the nine-layer cake with a drift meter beside it; used in the opening, chapter 2 and the clean-up path.
- MRI non-affiliation spoken in 0B and printed on the end card.
- Weekend test arithmetic: Fri 17:45 to 18:00 = 15 min; 3 h 45 min left; Sat, Sun off; Mon bank holiday; Tue 08:00 + 3:45 = 11:45. 24/7: 17:45 + 4 h = 21:45. Working hours without the bank holiday: Mon 08:00 + 3:45 = 11:45.

---

## 0. Hook

[[T01 hook_burst | id=S01 | family=slide | text="Twenty-three statuses. Nine in use." | broll="Version-1-style animated slide (no stock): a long drop-down list of job statuses scrolls; fourteen entries fade to grey one by one; a counter in the corner stops at 9" | kw="list scrolling screen abstract; filing cabinet drawers" | motion="drawn plate push-in from frame 1; words punch in" | beats=0.8;1.8;2.8;3.8 | sfx=whoosh | opening_style="decay: version-1-style list slide; entries grey out one by one until the counter stops at 9" | est="0:00.0-0:08.8 (9 s)"]]
**ADA:** Twenty-three job statuses. Nine were used last year. Nobody could say why the other fourteen existed, or which reports still counted them.
[[T02 presenter | id=S02 | family=drawn | slot=[ADA ON SCREEN] | lower_third="Ada, AI presenter, SCAITECHS Academy + AI-presenter label (4 s)" | text="Ada, AI-generated presenter" | motion="gentle push-in; AI-presenter label in the corner" | beats=0.5;2.0 | est="0:08.8-0:15.6 (7 s)"]]
That's configuration drift, and today we'll design an MRI Evolution set-up that can't quietly turn into it.

---

## 0B. What you'll get

**ADA:** I'm Ada, an AI-generated presenter. We're independent of MRI Software, and this is general practice, not vendor guidance.
[[TS title_slide | id=S03 | family=drawn | text="Stop the drift before it starts" | motion="title elements slide in staggered 0.1 s" | beats=1.0;2.0 | series="MRI Evolution and MRI Concept" | subtitle="Configuration that stays explainable" | est="0:22.8-0:23.6 (1 s)"]]
Seven stops.
[[T14 timeline | id=S04 | family=slide | layout="layer cake: seven stops stack bottom up as layers" | text="Seven stops" | steps="Why drift happens; Nine layers; Locations; The design workbook; The weekend test; Fields people hate; Clean-up, and the ten-minute drift check" | motion="roadmap as layer cake: seven stops stack bottom up as layers" | beats=0.5;1.5;2.5;3.5;4.5;5.5;6.5 | est="0:23.6-0:52.0 (28 s)"]]
Why a no-code product drifts. The nine layers and the order to build them. The location layer every job hangs from. A design workbook that answers every "why". A service level test you can do on paper. The fields that slow every user. And how to clean up a system that has already drifted, including a ten-minute monthly check that caught a response target quietly moved from four hours to eight.

---

## 1. Why a no-code system drifts

[[CW chapter_wipe | id=S05 | chapter=1 | text="Why a no-code system drifts" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: workbook tab: a spreadsheet tab with the chapter number pulls forward from a stack of tabs; chapter bar updates"]]
[[T03 pip | id=S06 | family=photo | pip=Ada | text="Configured, not customised" | kw="pegboard tools wall; workshop tool wall" | main="real stock photo plate, full-bleed, slow Ken Burns: Full-bleed: a tidy workshop pegboard where, over a time-lapse, tools are added in random places until it is cluttered" | motion="presenter picture-in-picture lower right; main panel animates" | beats=1.0;2.5;4.0 | stock="pegboard tools wall" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | layout_hint="presenter PiP lower left over the photo; chapter question as a caption" | est="0:52.6-1:02.6 (10 s)"]]
**ADA:** MRI Evolution promises configuration, not customisation. Administrators can rename fields, set field rules, change layouts, and add workflows, reports and dashboard measures, without writing code.
[[KT kinetic | id=S07 | family=drawn | text="Every change is small." | motion="words punch in on the spoken word; accent underline draws" | sfx=tick | est="1:02.6-1:05.8 (3 s)"]]
That's a real strength. Every change is small.
[[T09 chart | id=S08 | family=drawn | text="Synthetic example: the drift meter" | motion="line climbs year by year; each administrator handover adds a step; labels: statuses, fields, rules" | beats=1.0;2.0;3.0;4.0 | illustrative=true | tag="Synthetic example" | est="1:05.8-1:43.0 (37 s)"]]
But small changes add up. Five administrators over five years, each solving that week's problem. A status added for one contract. A field renamed for one client. A rule copied because it was faster than reading the old one. None of them is wrong. Together, they're a system nobody can explain. The symptoms are always the same: two fields that seem to mean the same thing, a report that counts a status nobody uses, a rule that fires on jobs it was never meant for, and an administrator who's afraid to delete anything.
[[T03 pip | id=S09 | family=slide | pip=Ada | text="Not locked down. Deliberate." | main="two cards: 'lock it down' crossed out; 'configure deliberately' ticked" | motion="presenter picture-in-picture lower right; main panel animates; rendered as a version-1-style multi-box slide, animated: boxes enter one by one, the highlight moves to the item being spoken" | beats=1.0;2.0;3.0;4.0 | est="1:43.0-2:09.8 (27 s)"]]
The answer isn't to lock configuration down. Teams that do that end up with spreadsheets beside the system. The answer is to configure deliberately: every value has a reason, an owner and a test. That sounds like bureaucracy. In practice it's a workbook and an hour a week, and it's the difference between a system you can hand over and one you have to explain in person.

---

## 2. Nine layers, built bottom up

[[CW chapter_wipe | id=S10 | chapter=2 | text="Nine layers, built bottom up" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: workbook tab: a spreadsheet tab with the chapter number pulls forward from a stack of tabs; chapter bar updates"]]
[[PH photo | id=S11 | family=photo | text="Foundations first" | photo="Full-bleed: building foundations with rebar and formwork, early morning, no people" | kw="construction foundations rebar; building foundation site" | src="Pexels or Pixabay" | motion="slow tilt up from the foundations" | beats=1.5;3.5 | stock="construction foundations rebar" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | est="2:10.4-2:15.6 (5 s)"]]
**ADA:** Think of the configuration as nine layers, each depending on the ones below.
[[T04 architecture | id=S12 | family=drawn | text="Nine configuration layers" | motion="layer cake builds bottom up as named; each new layer casts a thin dependency line to the one below" | beats=1.0;2.0;3.0;4.0;5.0;6.0 | est="2:15.6-2:34.0 (18 s)"]]
At the bottom, the organisation and location structure. Then reference data: priorities, statuses, problem codes. Then commercial rules and service levels. Then people and roles. Then assets and planned maintenance. Then screens and terminology. Then workflow. Then reporting. And on top, interfaces and the mobile app.
[[KT kinetic | id=S13 | family=drawn | text="Build up. Test down." | motion="words punch in on the spoken word; accent underline draws" | sfx=tick | est="2:34.0-2:40.0 (6 s)"]]
The rule is simple. Configure from the bottom up, and test from the top down.
[[T10 pitfall | id=S14 | family=slide | text="Changing a bottom layer late" | motion="a bottom layer card is pulled out; every layer above flashes amber 'retest'; card flips to 'decide the bottom three layers before Go-Live'" | beats=1.5;3.5 | est="2:40.0-3:01.6 (22 s)"]]
Change a bottom layer late and everything above it needs retesting, because every job, every report and every interface points at it. The bottom three layers are cheap before Go-Live and expensive afterwards. The top layers are where most change happens later, so they need the tightest control, even though each change looks tiny.

---

## 3. Locations: the layer every job hangs from

[[CW chapter_wipe | id=S15 | chapter=3 | text="Locations: the layer every job hangs from" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: workbook tab: a spreadsheet tab with the chapter number pulls forward from a stack of tabs; chapter bar updates"]]
[[T03 pip | id=S16 | family=photo | pip=Ada | text="Every job hangs from a location" | kw="floor plan drawing table; architectural plans ruler" | main="real stock photo plate, full-bleed, slow Ken Burns: Full-bleed: an architectural floor plan on a drawing table with a scale ruler, no names or addresses" | motion="presenter picture-in-picture lower right; main panel animates" | beats=1.0;2.5;4.0 | stock="floor plan drawing table" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | layout_hint="presenter PiP lower left over the photo; chapter question as a caption" | est="3:02.2-3:09.4 (7 s)"]]
**ADA:** Let's start at the bottom, because every job, every asset and every planned visit hangs from a location.
[[T04 architecture | id=S17 | family=drawn | text="One meaning per level" | motion="hierarchy tree builds: site, building, floor, space; a rogue branch puts 'Ground floor' at building level and turns red; it snaps down to the right level; car park and roof appear as zones" | beats=1.0;2.0;3.0;4.0;5.0 | est="3:09.4-3:37.4 (28 s)"]]
The rule is boring and it matters: every level means the same thing everywhere. Site, then building, then floor, then space. In a synthetic estate, one branch put a floor where a building should be, and the "jobs by building" report proudly listed Ground Floor as a building. Car parks, roofs and external areas need their own zones too, or they end up hanging from whichever building was typed first.
[[KT kinetic | id=S18 | family=drawn | text="Nothing clever. Just consistent." | motion="words punch in on the spoken word; accent underline draws" | sfx=tick | est="3:37.4-3:39.0 (2 s)"]]
Nothing clever. Just consistent.
[[T13 checklist | id=S19 | family=slide | text="Location checks before Go-Live" | items="Every level means one thing; External areas have zones; No duplicate names in one parent; Codes stable, names can change" | motion="items tick on the spoken word; progress ring fills" | beats=1.0;2.0;3.0;4.0 | sfx=tick | est="3:39.0-3:56.6 (18 s)"]]
Four checks before Go-Live. Every level means one thing. External areas have zones. No two children of the same parent share a name. And codes stay stable while names are allowed to change, because reports and interfaces join on codes, and people read names.

---

## 4. The design workbook

[[CW chapter_wipe | id=S20 | chapter=4 | text="The design workbook" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: workbook tab: a spreadsheet tab with the chapter number pulls forward from a stack of tabs; chapter bar updates"]]
[[T03 pip | id=S21 | family=photo | pip=Ada | text="Design before screens" | kw="spreadsheet tabs laptop; planning notebook laptop" | main="real stock photo plate, full-bleed, slow Ken Burns: Full-bleed: an open laptop with a spreadsheet of coloured tabs beside a paper notebook, no readable text" | motion="presenter picture-in-picture lower right; main panel animates" | beats=1.0;2.5;4.0 | stock="spreadsheet tabs laptop" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | layout_hint="presenter PiP lower left over the photo; chapter question as a caption" | est="3:57.2-4:08.0 (11 s)"]]
**ADA:** The most common mistake is to open the admin screens on day one and start typing. The second is to copy an old configuration without reading it.
[[T06 matrix | id=S22 | family=slide | text="Four questions for every value" | cols="Need and reason; Agreed by; Proven by; Changed by" | rows="Priority P2; Status On hold; Problem code Electrical > No power" | motion="grid fills one cell at a time as the questions are named" | beats=1.0;2.0;3.0;4.0 | est="4:08.0-4:27.6 (20 s)"]]
Before any screen, write a configuration design. Usually a workbook: one tab per layer, a decisions log and a change log. For every value, answer four questions. What do we need, and why? Who agreed it? How will we prove it works? And who may change it after Go-Live?
[[KT kinetic | id=S23 | family=drawn | text="No reason, no value." | motion="words punch in on the spoken word; accent underline draws" | sfx=tick | est="4:27.6-4:31.6 (4 s)"]]
If a value has no reason, it doesn't go in.
[[PH photo | id=S24 | family=photo | text="No owner, no value" | photo="Full-bleed: a row of labelled keys on hooks, one hook empty, soft light" | kw="keys on hooks; key cabinet" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%; the empty hook glows" | beats=1.5;3.5 | stock="keys on hooks" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | est="4:31.6-4:37.2 (6 s)"]]
And if nobody will own its changes after Go-Live, it doesn't go in either.
[[T07 comparison | id=S25 | family=slide | text="Problem codes: three designs" | motion="left: flat list of 180 codes scrolling; middle: three trades only; right: two levels, trade then symptom, cause captured at completion" | beats=1.0;2.0;3.0 | est="4:37.2-5:04.4 (27 s)"]]
Problem codes show why this matters. A flat list of a hundred and eighty codes is slow to use and reports badly. Three trades is fast but tells you nothing. Two levels, trade then symptom, with the engineer recording the cause at completion, is usually the best balance. If your release can't hold two levels in one list, model it with two fields. The design holds either way.
[[T12 code | id=S26 | family=slide | text="A flag that saves an interface" | motion="a workbook row gains a column 'used by interface: Finance'; a rename attempt on that row turns red" | beats=1.0;2.5 | label="Illustrative design column" | lang="text" | est="5:04.4-5:14.4 (10 s)"]]
One column worth adding to every list: used by interface. Once a finance system maps your codes, a harmless rename becomes a failed interface overnight.

---

## 5. The weekend test

[[CW chapter_wipe | id=S27 | chapter=5 | text="The weekend test" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: workbook tab: a spreadsheet tab with the chapter number pulls forward from a stack of tabs; chapter bar updates"]]
[[PH photo | id=S28 | family=photo | text="Friday, quarter to six" | photo="Full-bleed: an office corridor with lights switching off on a Friday evening, a clock on the wall at 17:45" | kw="office lights off evening; empty corridor night" | src="Pexels or Pixabay" | motion="Ken Burns push-in towards the clock" | beats=1.5;3.5 | stock="office lights off evening" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | est="5:15.0-5:35.0 (20 s)"]]
**ADA:** Service levels are where configuration meets money. So here's a test you can do on paper. An urgent job is logged at quarter to six on a Friday evening. The target is four working hours. Working hours are eight to six. Monday is a bank holiday. When is it due?
[[T08 metric | id=S29 | family=drawn | text="Three configurations, three answers" | motion="three counters reveal in turn: Friday 21:45, Monday 11:45, Tuesday 11:45; the matching contract clause lights the third" | beats=1.5;3.0;4.5 | est="5:35.0-5:51.4 (16 s)"]]
Three set-ups, three answers. With a round-the-clock calendar, it's due at quarter to ten on Friday night. With working hours but no bank holidays, quarter to twelve on Monday. With working hours and the bank holiday, quarter to twelve on Tuesday.
[[T15 challenger | id=S30 | family=drawn | who=[CHALLENGER] | text="Which one is right?" | motion="question card slides in from the right; words appear with the voice; music dips" | beats=1.5;3.5 | est="5:51.4-5:53.4 (2 s)"]]
**[CHALLENGER]:** So which one is right?
[[KT kinetic | id=S31 | family=photo | text="The one the contract says." | kw="office lights off evening; empty corridor night" | motion="words punch in on the spoken word; accent underline draws" | sfx=tick | stock="office lights off evening" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | layout_hint="kt_plate: words over a real stock photo plate, slow Ken Burns" | est="5:53.4-5:55.4 (2 s)"]]
**ADA:** The one the contract says.
[[T04 architecture | id=S32 | family=drawn | text="One row per target" | motion="a service level row builds as named: measured from, measured to, calendar, paused by; then a signature block stamps it" | beats=1.0;2.0;3.0;4.0;5.0 | est="5:55.4-6:41.8 (46 s)"]]
Write one row per priority and target. Measured from what: logging, or acknowledgement? Measured to what: attendance, or fix? On which calendar? Paused by which statuses and reasons? Get that table signed at mobilisation. When a client disputes a monthly figure, it's your evidence, and it tells your tester exactly what to test. Then prove it in the system: log a test job at quarter to six on a Friday before a bank holiday, and check the due time it shows. If it says Friday night or Monday, the calendar is wrong, whatever the configuration screen appears to say. Do it once for every priority and every calendar, and keep the screenshots with the signed table.
[[T15 challenger | id=S33 | family=drawn | who=[CHALLENGER] | text="Can't we copy the set-up from our other contract?" | motion="question card slides in from the right; words appear with the voice; music dips" | beats=1.5;3.5 | est="6:41.8-6:45.8 (4 s)"]]
**[CHALLENGER]:** We already run another contract. Can't we copy its set-up?
[[T03 pip | id=S34 | family=slide | pip=Ada | text="Copy structures, not assumptions" | main="two contract cards side by side; structure columns match, assumption columns differ in amber: 'measured from', 'calendar'" | motion="presenter picture-in-picture lower right; main panel animates; rendered as a version-1-style multi-box slide, animated: boxes enter one by one, the highlight moves to the item being spoken" | beats=1.0;2.0;3.0;4.0 | est="6:45.8-7:15.8 (30 s)"]]
**ADA:** Copy the structure, never the assumptions. A retail contract may measure attendance from when the store reported the fault, on trading hours, not office hours. A copy would miss both, and nobody would notice until the first disputed month. So copy the workbook layout, the test set and the role matrix from your other contract, then fill every row again from the new contract's schedules, line by line, with the new client in the room.

---

## 6. Statuses, roles and the fields people hate

[[CW chapter_wipe | id=S35 | chapter=6 | text="Statuses, roles and the fields people hate" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: workbook tab: a spreadsheet tab with the chapter number pulls forward from a stack of tabs; chapter bar updates"]]
[[PH photo | id=S36 | family=photo | text="One status, two meanings" | photo="Full-bleed: a locked plant room door with a handwritten 'no access' note taped to it, no building names" | kw="locked door note; plant room door" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 107%" | beats=1.5;3.5 | stock="locked door note" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | est="7:16.4-7:31.2 (15 s)"]]
**ADA:** Statuses need special care, because that's where the clock starts, pauses and stops. A common drift: a status called awaiting client approval is added for quotes, then reused for jobs waiting for access to a locked room.
[[T10 pitfall | id=S37 | family=slide | text="The reused status" | motion="card 'Awaiting client approval' shows two kinds of jobs inside; card shakes; flips to 'On hold + reason code; decisions log says which reasons pause the clock'" | beats=1.5;3.5 | est="7:31.2-7:47.6 (16 s)"]]
The contract allows a pause for quotes, not for access. Nobody notices until a client audit. The fix is a single on-hold status with a reason code underneath, and a line in the decisions log saying which reasons pause the clock.
[[KT kinetic | id=S38 | family=drawn | text="Roles, not people." | motion="words punch in on the spoken word; accent underline draws" | sfx=tick | est="7:47.6-7:51.2 (4 s)"]]
Then access. Grant it to roles, not to people.
[[T06 matrix | id=S39 | family=slide | text="A role matrix an auditor can read" | cols="Log calls; Approve quotes; Approve invoices; Change configuration" | rows="Helpdesk; Supervisor; Contract manager; Finance; Administrator" | motion="grid builds row by row; a red cell flags 'approve quotes and approve invoices' on the same role" | beats=1.0;2.0;3.0;4.0 | est="7:51.2-8:26.4 (35 s)"]]
Eight documented roles beat a hundred and forty hand-built users, especially when an auditor asks who can approve invoices. Separate duties where money is involved. And test restrictions by logging in with a test account for each role, never by reading the settings. Settings tell you what someone intended. A test login tells you what actually happens. Keep one test account per role for the life of the contract, review the role matrix every quarter, and remove leavers on the day they leave, not at the next audit.
[[T09 chart | id=S40 | family=drawn | text="What one mandatory field costs" | motion="bar builds: 40 seconds x 30,000 jobs = 333 hours a year; a second bar shows the conditional version at 80 hours" | beats=1.0;2.5;4.0 | illustrative=true | est="8:26.4-8:58.8 (32 s)"]]
Now the fields people hate. Every mandatory field slows every user, every time. If a field adds forty seconds to a job, and you log thirty thousand jobs a year, that's about three hundred and thirty hours of typing, and much of it will be full stops and "not applicable". Make a field mandatory only when a report, a contract clause or a downstream process needs it, write the reason down, and prefer a conditional rule where your release supports one.
[[KT kinetic | id=S41 | family=photo | text="One word, one meaning." | kw="locked door note; plant room door" | motion="words punch in on the spoken word; accent underline draws" | sfx=tick | stock="locked door note" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | layout_hint="kt_plate: words over a real stock photo plate, slow Ken Burns" | est="8:58.8-8:59.6 (1 s)"]]
Last, terminology.
[[T03 pip | id=S42 | family=drawn | pip=Ada | text="A terminology map" | main="a terminology map: contract term, screen label, mobile label, report label; one mismatch flashes amber" | motion="presenter picture-in-picture lower right; main panel animates" | beats=1.0;2.0;3.0;4.0 | est="8:59.6-9:18.4 (19 s)"]]
Renaming labels is easy, which is exactly why it needs a map. Use the contract's language, consistently, on screens, on the mobile app and in reports. And never reuse a field for a new meaning without moving the old data first, or last year's figures quietly change.

---

## 7. Change control and clean-up in reverse

[[CW chapter_wipe | id=S43 | chapter=7 | text="Change control and clean-up in reverse" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: workbook tab: a spreadsheet tab with the chapter number pulls forward from a stack of tabs; chapter bar updates"]]
[[KT kinetic | id=S44 | family=drawn | text="One row per change" | motion="chapter question punches in word by word; accent underline draws" | sfx=tick | est="9:19.0-9:21.8 (3 s)"]]
**ADA:** Change control doesn't have to be heavy.
[[PH photo | id=S45 | family=photo | text="One row per change" | photo="Full-bleed: a ledger-style notebook with ruled columns and a pen, no handwriting legible" | kw="ledger notebook pen; logbook desk" | src="Pexels or Pixabay" | motion="Ken Burns pan" | beats=1.5;3.5 | stock="ledger notebook pen" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | est="9:21.8-9:26.2 (4 s)"]]
One row in a spreadsheet: request, impact, approval, test, release, verify.
[[T15 challenger | id=S46 | family=drawn | who=[CHALLENGER] | text="Isn't that too much process for renaming a label?" | motion="question card slides in from the right; words appear with the voice; music dips" | beats=1.5;3.5 | est="9:26.2-9:29.8 (4 s)"]]
**[CHALLENGER]:** Isn't that too much process for renaming a label?
[[KT kinetic | id=S47 | family=drawn | text="For a label, it's one row." | motion="words punch in on the spoken word; accent underline draws" | sfx=tick | est="9:29.8-9:32.2 (2 s)"]]
**ADA:** For a label, it's one row.
[[T12 code | id=S48 | family=slide | text="The reconciliation report" | motion="pivot of jobs by status and month appears; after a change, one cell turns red where the total moved" | beats=1.0;2.5;4.0 | label="Illustrative report design" | lang="text" | est="9:32.2-10:17.0 (45 s)"]]
[[+ step=2 | text="A test set at the boundaries"]]
[[+ step=3 | text="Log in as every role"]]
[[+ step=4 | text="Ask about environments"]]
And one report protects every change: jobs by status and month. Run it before and after each release. If a total moves and you didn't expect it to, stop. Then keep a small test set that covers the boundaries: a job logged at the weekend, one on a bank holiday, one out of hours, a reopened job, and one job of each type completed end to end on the mobile app. Log in as every role and try something that role must not be able to do. Ask early which environments you have, and whether configuration moves between them or is re-keyed by hand, because that decides how much testing you need.
[[T05 migration_path | id=S49 | family=drawn | text="Clean-up is configuration in reverse" | steps="Inventory and usage counts; Target design agreed; Move open jobs off retired values; Retire in small batches; Rebuild the monthly report last" | motion="path draws; a status counter falls 23, 18, 13, 9 as the token passes each stage" | beats=1.0;2.0;3.0;4.0;5.0 | est="10:17.0-10:55.0 (38 s)"]]
And if you've inherited the twenty-three statuses from the opening, clean up in the same layers, in reverse. Count how often each value was used last year. Agree a target design with the head of estates. Move open jobs off the values you'll retire. Retire in small batches, re-running the reconciliation report after each one. Rebuild the monthly report last, on the clean lists. Retire values by making them inactive, or by whatever retirement your release supports, not by deleting them, so old jobs still show what they were, and history reports still add up.
[[T08 metric | id=S50 | family=drawn | text="Synthetic example: after the clean-up" | motion="counters roll: statuses 23 to 9; 'reference' fields 3 to 1; monthly report matches finance: no to yes" | beats=1.0;2.0;3.0 | tag="Synthetic example" | est="10:55.0-11:17.4 (22 s)"]]
In a synthetic healthcare property team, that took weeks, not days, and that was fine, because small batches meant every step could be checked and, if needed, undone. Twenty-three statuses became nine. Three fields that were all called some version of "reference" became one. And for the first time, the monthly report matched the finance figures.
[[T07 comparison | id=S51 | family=slide | text="Synthetic example: this month's lists against last month's" | motion="two exported lists side by side; six differences flash amber; one row, priority P2 target 4 h to 8 h, gets a red ring and the label 'no change log entry'" | beats=1.0;2.0;3.0;4.0 | illustrative=true | tag="Synthetic example" | est="11:17.4-11:54.2 (37 s)"]]
[[+ step=2 | text="Export and compare"]]
[[+ step=3 | text="Unlogged change found"]]
One habit keeps it that way. Once a month, export each controlled list, statuses, priorities, problem codes, service level targets and roles, to a dated file, and compare it with last month's. Any difference without a matching row in the change log is drift caught in the act. In the synthetic team, the first comparison found six unlogged changes. One was a priority whose target had moved from four hours to eight, and it had quietly flattered the response figures for two months. Ten minutes a month, and the workbook stays true.

---

## 8. Close

[[CW chapter_wipe | id=S52 | chapter=8 | text="Close" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: workbook tab: a spreadsheet tab with the chapter number pulls forward from a stack of tabs; chapter bar updates"]]
[[T13 checklist | id=S53 | family=slide | text="Four to keep" | motion="version-1-style checklist slide: four boxes enter one by one and tick on the spoken word; progress ring fills" | beats=1.0;2.0;3.0;4.0 | sfx=tick | est="11:54.8-12:11.2 (16 s)"]]
**ADA:** Pin these four to the front of the workbook. Configure bottom up, test top down. Every value gets a reason, an owner and a test. Service levels are a signed table, not a setting. And one reconciliation report guards every change.
[[T02 presenter | id=S54 | family=drawn | slot=[ADA ON SCREEN] | text="Article: the workbook template, service level table and test set" | motion="gentle push-in; AI-presenter label in the corner" | beats=1.0;2.5;4.0 | est="12:11.2-12:26.8 (16 s)"]]
The article on the Sky Tecks website has the workbook layout, the service level table and a test set you can copy. Next, we build on this foundation: the rules, escalations and notifications that run on top of it.
[[EC end_card | id=S55 | family=drawn | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | motion="end card elements slide in staggered; music rises after the last word" | beats=1.5;3.5 | disclaimer="General information only. Examples are synthetic. SCAITECHS LTD is not affiliated with MRI Software. Validate with your vendor and your own testing. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice." | ai_notice="Ada is an AI-generated presenter. The voice is synthetic." | next="Workflow automation in MRI Evolution: rules, escalations and notifications" | style="end card in this episode's motif: workbook tab" | est="12:26.8-12:33.2 (6 s)"]]
**NARRATION:** Thanks for watching. The presenter and voice are AI-generated. Always check behaviour on your own release.

---

## Data payloads (YAML, keyed by scene id)

```yaml
data:
  S08: {groups: ["Year 1", "Year 2", "Year 3", "Year 4", "Year 5"], series: [{name: "Statuses", values: [9, 12, 15, 19, 23]}, {name: "Custom labels", values: [20, 34, 51, 66, 80]}], note: "synthetic; one administrator handover per year"}
  S12: {layers: ["1 Organisation and locations", "2 Reference data (priorities, statuses, problem codes)", "3 Commercial rules and service levels", "4 People and roles", "5 Assets and planned maintenance", "6 Screens and terminology", "7 Workflow", "8 Reporting", "9 Interfaces and mobile"]}
  S17: {layers: ["Site", "Building", "Floor", "Space", "Zones: car park, roof, external"], note: "synthetic error: 'Ground floor' at building level"}
  S19: {items: ["Every level means one thing", "External areas have zones", "No duplicate names within one parent", "Codes stable, names may change"]}
  S22:
    columns: ["Need and reason", "Agreed by", "Proven by", "Changed by"]
    rows:
      - ["Priority P2", "4 h attend, contract schedule 3", "Client contract manager", "Test case SLA-02", "Contract manager"]
      - ["Status On hold", "Pause for agreed reasons only", "Head of estates", "Test case ST-05", "Administrator via change log"]
      - ["Problem code Electrical > No power", "Triage and trade routing", "Helpdesk lead", "Test case PC-11", "Helpdesk lead"]
  S26:
    code: |
      list: problem_code | value: ELEC-NOPWR | used_by_interface: Finance cost mapping | rename: change request required
  S29: {counters: [{label: "24/7 calendar", value: "Fri 21:45"}, {label: "Working hours, no bank holidays", value: "Mon 11:45"}, {label: "Working hours + bank holiday", value: "Tue 11:45"}], note: "logged Fri 17:45; 4 working hours; hours 08:00-18:00; Monday bank holiday"}
  S32: {layers: ["Priority and target", "Measured from (logged / acknowledged)", "Measured to (attended / fixed)", "Calendar", "Paused by (statuses and reasons)", "Signed: client and provider, date"]}
  S39:
    columns: ["Log calls", "Approve quotes", "Approve invoices", "Change configuration"]
    rows:
      - ["Helpdesk", yes, no, no, no]
      - ["Supervisor", yes, yes, no, no]
      - ["Contract manager", no, yes, no, no]
      - ["Finance", no, no, yes, no]
      - ["Administrator", no, no, no, yes]
  S40: {bars: [{label: "Always mandatory: 40 s x 30,000 jobs", value: "333 h/yr", colour: red}, {label: "Conditional (breakdowns only, ~25%)", value: "83 h/yr", colour: green}]}
  S48:
    code: |
      Jobs by status and month (count) | run before and after every release | any unexpected movement = stop
  S49: {stages: ["Inventory and usage counts", "Target design agreed", "Move open jobs off retired values", "Retire in small batches", "Rebuild the monthly report last"]}
  S50: {counters: [{label: "Statuses", value: "23 -> 9"}, {label: "'Reference' fields", value: "3 -> 1"}, {label: "Monthly report matches finance", value: "no -> yes"}]}
```

## Pre-gate self-check (tools/build.py, before recording)

| Rule | Need | This file | Result |
|---|---|---|---|
| Runtime incl. wipes and 20 s end card | 12:00-14:30 (cap 15:00) | 12:53.2 | PASS |
| Hook scene first, speech in 5 s | hook_burst first | hook_burst | PASS |
| Title slide in intro | >= 1 | 1 | PASS |
| Roadmap (timeline in chapter 0/0B) | True | True | PASS |
| Numbered chapters | >= 3 | 7 | PASS |
| Photo / B-roll with Ken Burns (+hook) | >= 6 | 6 | PASS |
| Building diagrams (architecture / migration_path, >= 3 events) | >= 4 | 4 | PASS |
| Animated charts or counters (chart, metric, checklist, heatmap) | >= 3 | 6 | PASS |
| Kinetic typography | >= 6 | 9 | PASS |
| Challenger cards | >= 2 | 3 | PASS |
| Presenter / PiP moments | >= 2 | 8 | PASS |
| Distinct layout templates | >= 8 | 18 | PASS |
| Same template twice in a row | 0 | 0 | PASS |
| Illustration scenes with motion (photo/B-roll, hook, drawn diagrams) | >= 6 | 10 | PASS |
| Recap (presenter/pip in Close) | True | True | PASS |
| End card with teaser | True | True | PASS |
| Lower thirds | >= 1 | 1 | PASS |
| Longest gap between visual events (est.) | <= 12 s (target 6) | 8.1 s (S40) | PASS |
| Mean time between visual changes (est.) | <= 6 s | 4.3 s | PASS |
| Kinetic scenes <= 6 words and <= 6 s | 0 over | 0 | PASS |
| YAML payload parses | True | True | PASS |
| Addendum: photo/B-roll scenes (family photo) | >= 8 | 10 | PASS |
| Addendum: version-1-style animated slides (family slide) | >= 6 | 14 | PASS |
| Addendum: never more than 2 scenes in a row from one family | 0 runs of 3 | 0 | PASS |

The engine gate (tools/gate_v3.py) can only run on shots.json after narration is recorded and rendered; this table predicts it from the cues.
