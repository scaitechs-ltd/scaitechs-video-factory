---
clearance: public
title: NT10 scene-cue script v3.1 (Visual Standard v3)
source: NT10_MRI_Evolution_Configuration_Script_v1.1.md (new version, Drive id in INDEX_PeerReview_Ada_SUP_BSAD_NT_v1.0.md), narration identical to that script word for word
standard: SCAITECHS Video Visual Standard v3.0 (Google Doc 1BIXWjKjfh6n6vQV9igEocVCNI_J-6vxtkxPTyZ2a8DI)
job: J09, 20 Dec 2026
method: "Automated cue pre-pass (Claude, rule-based on the catalogue trigger column, Standard 3.2 'auto-cueing'), validated by j09_validate.py. Stored as a new version; the source script is not changed. The Gemini visual rubric and Claude frame check still apply before render."
version: v3.1
supersedes: NT10_SceneCues_v3.0.md | 1jgznbkMWWxovZ88BXEn6t7YnUgjEnteS
date: 2026-12-21
changes_p2: "narration aligned word for word with the new script version | series banner and end-card pointers: episode numbers removed | Go-Live capitalised where used as a noun | est timings re-stamped; j09_validate.py presenter Ada 27/27 PASS"
---

# MRI Evolution Configuration: Building a Clean, Supportable System Without Writing Code

**Episode:** NT10. **Source format:** v2 (NARRATION / ADA / CHALLENGER lines with ON SCREEN briefs).
**Area:** Area 1, CAFM / EAM. **Presenter:** Ada (AI-generated presenter, labelled as AI on screen; on camera HeyGen Antonia, never cloned). **Slide-narration voice:** OPEN DECISION for Flavio (Ada's narration voice is not chosen yet); any "Voice" line in the source header is history only.
**Challengers:** [FRENCH CHALLENGER] (young French man, provisional voice Gemini Puck) and [SPANISH CHALLENGER] (young Spanish woman, provisional voice Gemini Leda). Names not approved. The first challenger follows the J13 allocation; the two then alternate.
**Accent colour:** MRI Evolution dark green #1B5E3A (light #3E8E63). Neutrals: deep navy #0B1726, off-white #F5F7FA, mid grey #6B7785. Fonts Inter / JetBrains Mono. Icons Lucide, 2 px line.
**Format:** long, 16:9 master 1920x1080. **Code panels:** code_na=true (the source has 0 code/SQL visual(s); none invented, as the topic is not code-centred).

## How to read this file

- Spoken text is unchanged from the source. Labels: `NARRATION` = presenter voice-over; `ADA` lines keep the label `ADA`; challenger questions (`CHALLENGER` / `QUESTION`) become `[FRENCH CHALLENGER]` or `[SPANISH CHALLENGER]`. A paragraph or sentence may continue over several lines where a cue marks the trigger word; it is spoken as one.
- Cues are in double square brackets on their own line and are stripped before TTS (Standard 3.2). A scene cue opens a scene that lasts until the next one; `[[+ step=n]]` is a build step on the next word (for R01 sources, steps fire on the SCREEN anchor phrases). `brief` keeps the source's ON SCREEN / SCREEN content (its labels are the on-screen text); "Derived from narration" marks scenes added because the source had no visual there. `est` = estimated time at 145 words a minute plus reading holds.
- Numbers on counters and charts are only figures spoken in the script or its synthetic scenarios, labelled "illustrative" on screen. No new figures are invented.
- **Asset policy for every photo and B-roll brief (Standard 3.4):** source from Pexels, Pixabay or Unsplash only (free licences, no attribution required; credit anyway in the description). Log URL, author, licence and download date in assets/manifest.csv. No logos or trademarks, no identifiable people in endorsing or sensitive contexts, no real client sites or names, no editorial-only images, no AI images that imitate product screens. Every photo moves (Ken Burns or gentle pan).
- Chapter bar on every frame except the title slide, full-frame presenter open and close, and end card.

---

## 0. Title and series banner

[[T01 hook_burst | id=S01 | text="Configured, not customised" | beats=0.8;1.6;2.4;3.2;4.0 | sfx=whoosh | broll="Full-bleed B-roll: service desk with headsets and monitors, faces not identifiable" | kw="service desk headset office; IT support desk" | src="Pexels or Pixabay video" | motion="full-bleed B-roll with Ken Burns from frame 1; kinetic headline punches in word by word; icon pop" | est="0:00.0-0:02.5 (2 s)"]]

**NARRATION:** M R I Evolution configuration.
[[TS title_slide | id=S02 | text="MRI Evolution Configuration: Building a Clean, Supportable System Without Writing Code" | brief="House-style title slide. Series banner: 'MRI Evolution and MRI Concept'. Title: 'MRI Evolution Configuration'. Board in the London room shows the SCAITECHS logo and the topic title." | beats=1.2;2.4 | motion="house-style title slide; elements slide in staggered 0.1 s" | est="0:02.5-0:04.5 (2 s)"]]
How to build a clean,
[[KT kinetic | id=S03 | text="Configured, not customised" | beats=1.0 | motion="words punch in and stack; area-colour underline sweep" | est="0:04.5-0:08.3 (4 s)"]]
supportable system without writing a single line of code.

---

## 1. Configured, not customised

[[CW chapter_wipe | id=S04 | text="Chapter 1 - Configured, not customised" | chapter=1 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="0:08.3-0:08.9 (1 s)"]]

[[T02 presenter | id=S05 | text="I'm Ada, an AI-generated presenter." | slot=[ADA ON SCREEN] | layout=split with photo | staging="Ada standing by her desk, tablet in hand; camera eases from mid-shot to close-up; AI presenter label in the corner." | lower_third="Ada, AI presenter, SCAITECHS Academy + AI-presenter label (4 s)" | photo="Right half: abstract network of lights, slow drift" | kw="abstract network lights; circuit board macro" | src="Pexels, Pixabay or Unsplash" | keywords="MRI Evolution makes a...; No programming needed.; That's great news for facilities teams..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="0:08.9-0:25.4 (17 s)"]]

**ADA:** I'm Ada, an AI-generated presenter.
[[+ step=2]]
M R I Evolution makes a clear promise:
[[+ step=3]]
it's configured, not customised.
No programming needed.
[[+ step=4]]
That's great news for facilities teams,
[[+ step=5]]
and it's also how systems quietly drift into a
[[+ step=6]]
mess nobody can explain.

[[T14 timeline | id=S06 | text="Concept Evolution (FSI)" | brief="Timeline: 'Concept Evolution (FSI)' → 'MRI Software acquires FSI, August 2021' → 'Renamed MRI Evolution, June 2022'." | items="Concept Evolution (FSI); MRI Software acquires FSI, August 2021; Renamed MRI Evolution, June 2022" | motion="line draws (linear); milestones pop as named; now marker slides" | hold=1.5 | est="0:25.4-0:29.0 (4 s)"]]

**NARRATION:** A little history first.
[[PH photo | id=X01 | text="Configured, not customised" | photo="Full-bleed: empty hospital corridor, soft light, no people, no signage" | kw="empty hospital corridor; hospital plant room" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="0:29.0-0:31.4 (2 s)"]]
The product began as Concept Evolution,
[[T14 timeline | id=X02 | brief="previous visual returns and continues building" | motion="line draws (linear); milestones pop as named; now marker slides" | hold=1.5 | est="0:31.4-0:49.1 (18 s)"]]
from F S I, a UK facilities software company.
[[+ step=4]]
M R I Software acquired F S I in August twenty twenty-one
[[+ step=5]]
and renamed the product M R I Evolution the following June.
You'll still hear people call it Concept.

[[T13 checklist | id=S07 | text="Priority with no service level" | brief="Three symptom cards: 'Priority with no service level', 'Two labels, one meaning', 'Different form on mobile'." | items="Priority with no service level; Two labels, one meaning; Different form on mobile" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="0:49.1-1:03.0 (14 s)"]]

**NARRATION:** Administrators can rename fields, set field rules, change layouts, add workflows, reports and dashboard measures.
Every change is small.
[[+ step=2 | text="Two labels, one meaning"]]
Together, over five years and five administrators, they add up.

[[T15 challenger | id=S08 | text="So is the answer to lock configuration down?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="1:03.0-1:06.7 (4 s)"]]

**[SPANISH CHALLENGER]:** So is the answer to lock configuration down?

[[T02 presenter | id=S09 | text="No." | slot=[ADA ON SCREEN] | layout=full frame | keywords="The answer is to configure deliberately.; Let's see what that looks like." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="1:06.7-1:12.5 (6 s)"]]

**ADA:** No.
The answer is to configure deliberately.
Let's see what that looks like.

---

## 2. Nine layers, bottom up

[[CW chapter_wipe | id=S10 | text="Chapter 2 - Nine layers, bottom up" | chapter=2 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="1:12.5-1:13.1 (1 s)"]]

[[T13 checklist | id=S11 | text="Stacked layer diagram builds from the bottom..." | brief="Stacked layer diagram builds from the bottom: Organisation and structure; Reference data; Commercial rules; People and access; Assets and maintenance; Screens and terminology; Workflow and automation; Reporting and dashboards; Interfaces and mobile." | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="1:13.1-1:34.4 (21 s)"]]

**NARRATION:** Think of configuration as nine layers.
At the bottom, your organisation and location structure.
[[+ step=2]]
Then reference data: priorities, statuses, problem codes.
Then commercial rules and service levels.
[[+ step=3]]
Then people and roles, assets and planned maintenance, screens and terminology,
[[+ step=4]]
workflow, reporting, and finally interfaces and the mobile app.

[[T04 architecture | id=S12 | text="Configure" | brief="Arrow up the stack labelled 'Configure'. Arrow down the stack labelled 'Test'." | items="Configure; Test" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | hold=1.5 | est="1:34.4-1:45.4 (11 s)"]]

**NARRATION:** Each layer depends on the ones below.
[[+ step=2 | text="Test"]]
So the rule is simple: configure from the bottom up, test from the top down.
[[PH photo | id=X03 | text="Nine layers, bottom up" | photo="Full-bleed: university campus buildings at dusk, no signage" | kw="university campus buildings; empty lecture hall" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="1:45.4-1:50.0 (5 s)"]]
Change a lower layer late, and everything above it needs retesting.

[[T05 migration_path | id=S13 | text="Cheap before Go-Live, expensive after" | brief="Layers one and two glow amber: 'Cheap before Go-Live, expensive after'. Layers six to eight glow red: 'Most change after Go-Live'." | items="Cheap before Go-Live, expensive after; Most change after Go-Live" | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | hold=1.5 | est="1:50.0-2:12.6 (23 s)"]]

**NARRATION:** Two things follow.
The bottom layers are cheap to get right before Go-Live
[[+ step=2 | text="Most change after Go-Live"]]
and painful to fix afterwards, because every job and every report points at them.
[[+ step=3]]
And the upper layers are where most change happens after Go-Live,
[[+ step=4]]
so they need the tightest control, even though each change looks tiny.

---

## 3. Design before screens

[[CW chapter_wipe | id=S14 | text="Chapter 3 - Design before screens" | chapter=3 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="2:12.6-2:13.2 (1 s)"]]

[[T04 architecture | id=S15 | text="Decisions" | brief="Workbook mock-up: tabs named for each layer, plus 'Decisions' and 'Change log'." | items="Decisions; Change log" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | hold=1.5 | est="2:13.2-2:34.9 (22 s)"]]

**NARRATION:** The most common mistake is to open the admin screens on day one and start typing.
[[+ step=2 | text="Change log"]]
The second is to copy an old configuration without reading it.
Before any screen, write a configuration design.
[[+ step=3]]
Usually a workbook: one tab per layer, a decisions log and a change log.

[[T13 checklist | id=S16 | text="What and why?" | brief="Four questions appear: 'What and why?', 'Who agreed, when?', 'How will we prove it?', 'Who can change it later?'" | items="What and why?; Who agreed, when?; How will we prove it?; Who can change it later?" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="2:34.9-2:55.0 (20 s)"]]

**NARRATION:** For every value, answer four questions.
What do we need, and why?
Who agreed it?
[[+ step=2 | text="Who agreed, when?"]]
How will we prove it works?
And who can change it after Go-Live?
[[+ step=3 | text="How will we prove it?"]]
If a priority has no service level, or a problem code never appears in a report,
[[PH photo | id=X04 | text="Design before screens" | photo="Full-bleed: high-rise residential block exterior, looking up, no signage" | kw="high-rise residential building exterior; apartment tower" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="2:55.0-2:56.7 (2 s)"]]
ask why it exists.

[[T07 comparison | id=S17 | text="Side-by-side table of problem code designs: flat..." | brief="Side-by-side table of problem code designs: flat long list, flat short list, two-level, two-level plus cause at completion." | pip=Ada | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | hold=1.5 | est="2:56.7-3:01.1 (4 s)"]]

**NARRATION:** Problem codes are a good example.
[[T08 metric | id=X15 | text="180 codes" | brief="Counter for the figure spoken here: '180 codes' (A flat list of a hundred and eighty codes is slow to use and reports badly.)" | illustrative=true | sfx=tick | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="3:01.1-3:07.7 (7 s)"]]
A flat list of a hundred and eighty codes is slow to use and reports badly.
[[T07 comparison | id=X16 | brief="previous visual returns and continues building" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | hold=1.5 | est="3:07.7-3:21.6 (14 s)"]]
A list of three trades is fast but tells you nothing.
[[+ step=4]]
A two-level design, trade then symptom, with the engineer recording the cause at completion, is usually the best balance.

[[T15 challenger | id=S18 | text="Does every release support a two-level list?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="3:21.6-3:24.9 (3 s)"]]

**[FRENCH CHALLENGER]:** Does every release support a two-level list?

[[T03 pip | id=S19 | text="Confirm that for your release." | main="answer keywords build beside the presenter" | keywords="The design principle holds either way..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="3:24.9-3:33.2 (8 s)"]]

**NARRATION:** Confirm that for your release.
The design principle holds either way, even if you model it with two fields.

---

## 4. Locations and reference data

[[CW chapter_wipe | id=S20 | text="Chapter 4 - Locations and reference data" | chapter=4 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="3:33.2-3:33.8 (1 s)"]]

[[T07 comparison | id=S21 | text="Design A" | brief="Side-by-side location trees. Left: 'Design A', with 'Ground Floor' sitting at building level. Right: 'Design B': Site, Building, Floor, Room or zone, plus external zones 'EXT-CARPARK' and 'EXT-ROOF'." | items="Design A; Ground Floor; Design B; EXT-CARPARK; EXT-ROOF" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | hold=1.5 | est="3:33.8-4:04.2 (30 s)"]]

**NARRATION:** Every job hangs from a location, so the hierarchy has to be consistent.
[[+ step=2 | text="Ground Floor"]]
On the left, a synthetic estate where one branch puts a floor where a building should be.
[[+ step=3 | text="Design B"]]
The "jobs by building" report now lists "Ground Floor" as a building.
[[+ step=4 | text="EXT-CARPARK"]]
On the right, the same estate with every level meaning the same thing everywhere,
[[+ step=5 | text="EXT-ROOF"]]
and car parks and roofs given their own zones.
Nothing clever.
Just consistent.

[[T04 architecture | id=S22 | text="Status lifecycle: Logged, Assigned, On site, On..." | brief="Status lifecycle: Logged, Assigned, On site, On hold, Completed, Closed, Cancelled. Clock icons on each: running, paused or stopped." | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="4:04.2-4:20.3 (16 s)"]]

**NARRATION:** Statuses deserve special care, because that's where service level clocks start, pause and stop.
[[+ step=2]]
Decide which statuses pause the clock, which ones the mobile app can set,
[[+ step=3]]
and whether completed and closed mean different things.
Usually they do.

[[PH photo | id=S23 | text="A synthetic team: one status, two meanings. Quotes and locked rooms both..." | brief="Scenario card: 'A synthetic team: one status, two meanings. Quotes and locked rooms both pause the clock.'" | items="A synthetic team: one status, two meanings. Quotes and locked rooms both pause the clock." | tag="Synthetic example" | photo="Full-bleed: empty hospital corridor, soft light, no people, no signage" | kw="empty hospital corridor; hospital plant room" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="4:20.3-4:40.6 (20 s)"]]

**NARRATION:** In one synthetic example, a status called "awaiting client approval" was added for quotes,
[[+ step=2]]
then reused for jobs waiting for access to a locked room.
[[+ step=3]]
The contract allowed a pause for quotes, not for access.
Nobody noticed until a client audit.
[[+ step=4]]
One list, two purposes, one awkward meeting.

[[T15 challenger | id=S24 | text="So what should they have done instead?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="4:40.6-4:43.9 (3 s)"]]

**[SPANISH CHALLENGER]:** So what should they have done instead?

[[T03 pip | id=S25 | text="Keep one 'on hold' status if you..." | main="answer keywords build beside the presenter" | keywords="Then add a 'used by interface'..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="4:43.9-5:05.4 (22 s)"]]

**NARRATION:** Keep one "on hold" status if you like, but add a reason code underneath it,
[[+ step=2]]
and record in the decisions log which reasons pause the clock.
[[+ step=3]]
Then add a "used by interface" flag to every list,
[[+ step=4]]
because once a finance system maps your codes, a harmless rename becomes an interface failure.

---

## 5. Service levels: the weekend test

[[CW chapter_wipe | id=S26 | text="Chapter 5 - Service levels: the weekend test" | chapter=5 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="5:05.4-5:06.0 (1 s)"]]

[[T02 presenter | id=S27 | text="Service levels are where configuration meets..." | slot=[ADA ON SCREEN] | layout=full frame | staging="Ada seated at the meeting table; board with logo and topic title in focus behind her." | keywords="So let's try a quick test." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="5:06.0-5:11.8 (6 s)"]]

**ADA:** Service levels are where configuration meets money.
So let's try a quick test.

[[T14 timeline | id=S28 | text="Urgent job, logged Friday 16:30. Target: complete in five working days. Working..." | brief="Card: 'Urgent job, logged Friday 16:30. Target: complete in five working days. Working hours 08:00 to 18:00. Monday is a bank holiday.'" | items="Urgent job, logged Friday 16:30. Target: complete in five working days. Working hours 08:00 to 18:00. Monday is a bank holiday." | motion="line draws (linear); milestones pop as named; now marker slides" | est="5:11.8-5:26.2 (14 s)"]]

**NARRATION:** An urgent job is logged at half past four on a Friday.
The target is five working days.
[[+ step=2]]
Working hours are eight to six, and Monday is a bank holiday.
When is it due?

[[T13 checklist | id=S29 | text="Table builds row by row: five calendar..." | brief="Table builds row by row: five calendar days, Wednesday 16:30; five working days ignoring the holiday, next Friday 16:30; five working days honouring the holiday, next Monday 16:30; fifty working hours, next Monday 16:30." | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | est="5:26.2-5:39.9 (14 s)"]]

**NARRATION:** Four reasonable answers.
Two of them land on the same time purely by coincidence.
[[+ step=2]]
The contract must say which one applies, the configuration must implement it, and a test must prove it.

[[T14 timeline | id=S30 | text="Service level design table: contract, priority, target..." | brief="Service level design table: contract, priority, target, measured from, measured to, calendar, pauses on, reported as." | motion="line draws (linear); milestones pop as named; now marker slides" | est="5:39.9-5:50.6 (11 s)"]]

**NARRATION:** Write one row per priority and target.
[[+ step=2]]
Measured from what, measured to what, on which calendar, paused by which statuses.
Get it signed at mobilisation.
[[PH photo | id=X05 | text="Service levels: the weekend test" | photo="Full-bleed: small office meeting around a laptop, faces not identifiable" | kw="office meeting laptop; facilities manager laptop" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="5:50.6-5:55.6 (5 s)"]]
When the client disputes a monthly figure, that table is your evidence,
[[T14 timeline | id=X06 | brief="previous visual returns and continues building" | motion="line draws (linear); milestones pop as named; now marker slides" | est="5:55.6-5:59.3 (4 s)"]]
and it tells your tester exactly what to test.

[[T15 challenger | id=S31 | text="We already have a contract running. Can't we copy its setup for..." | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="5:59.3-6:05.9 (7 s)"]]

**[FRENCH CHALLENGER]:** We already have a contract running.
Can't we copy its setup for the new one?

[[T02 presenter | id=S32 | text="Copy structures, never assumptions." | slot=[ADA ON SCREEN] | layout=full frame | keywords="In one synthetic retail contract, attendance...; A copy would have missed both." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="6:05.9-6:14.2 (8 s)"]]

**ADA:** Copy structures, never assumptions.
In one synthetic retail contract, attendance was measured from when the store reported the fault,
[[KT kinetic | id=X14 | text="Service levels: the weekend test" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="6:14.2-6:19.2 (5 s)"]]
and trading hours set the calendar.
A copy would have missed both.

---

## 6. Roles, terminology and mandatory fields

[[CW chapter_wipe | id=S33 | text="Chapter 6 - Roles, terminology and mandatory fields" | chapter=6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="6:19.2-6:19.8 (1 s)"]]

[[T09 chart | id=S34 | text="140 users, hand-picked permissions; new starter copied from Sam" | brief="Side-by-side. Left: '140 users, hand-picked permissions; new starter copied from Sam'. Right: '8 roles; new starter gets Helpdesk operator'." | items="140 users, hand-picked permissions; new starter copied from Sam; 8 roles; new starter gets Helpdesk operator" | illustrative=true | motion="bars grow from baseline / line draws left to right; highlight moves to the key mark; takeaway title types in" | est="6:19.8-6:42.1 (22 s)"]]

**NARRATION:** Grant access to roles, not to people.
Eight documented roles beat a hundred and forty hand-built users every time,
[[+ step=2 | text="8 roles; new starter gets Helpdesk operator"]]
especially when an auditor asks who can approve invoices.
Keep a role matrix, separate duties where money is involved,
[[+ step=3]]
and test restrictions by logging in with a test account,
never by reading the settings.

[[T04 architecture | id=S35 | text="Terminology map: original label, new label, screens..." | brief="Terminology map: original label, new label, screens affected, date, approved by." | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="6:42.1-7:01.5 (19 s)"]]

**NARRATION:** Renaming fields and menus is easy, which is exactly why it needs a terminology map.
[[+ step=2]]
Use the contract's language, consistently.
Never reuse a field for a new meaning without moving the old data.
[[+ step=3]]
And check that the new label reaches the mobile app and the reports.

[[T07 comparison | id=S36 | text="Reason recorded" | brief="Mandatory field table with a 'Reason recorded' column; the 'Caller phone number' row turns grey; the 'Asset: conditional' row highlights." | items="Reason recorded; Caller phone number; Asset: conditional" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | hold=1.5 | est="7:01.5-7:11.3 (10 s)"]]

**NARRATION:** Every mandatory field slows every user, every time.
Make a field mandatory only when a report, a contract clause
[[PH photo | id=X07 | text="Roles, terminology and mandatory fields" | photo="Full-bleed: maintenance technician using a tablet beside plant equipment, face not shown" | kw="engineer with tablet; maintenance technician tablet" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="7:11.3-7:15.8 (5 s)"]]
or a downstream process needs it, and write the reason down.
[[T07 comparison | id=X08 | brief="previous visual returns and continues building" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | est="7:15.8-7:25.8 (10 s)"]]
Otherwise you'll get full stops and "not applicable" in every record.
[[+ step=4]]
Where a field matters only sometimes, such as an asset on breakdown jobs,
[[KT kinetic | id=X13 | text="Roles, terminology and mandatory fields" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="7:25.8-7:29.9 (4 s)"]]
prefer a conditional rule, if your release supports one natively.

---

## 7. Testing and change control

[[CW chapter_wipe | id=S37 | text="Chapter 7 - Testing and change control" | chapter=7 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="7:29.9-7:30.5 (1 s)"]]

[[T04 architecture | id=S38 | text="Six test types as tiles: data-driven, boundary..." | brief="Six test types as tiles: data-driven, boundary, role, mobile, report, interface." | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="7:30.5-7:55.7 (25 s)"]]

**NARRATION:** Clicking around the screens catches typos, not logic.
[[+ step=2]]
A proper test set covers each layer with data, then the boundaries: weekends, bank holidays, out-of-hours logging, re-opened jobs.
[[+ step=3]]
Log in as every role and try something that role must not be able to do.
[[+ step=4]]
Complete a job end-to-end on the mobile app for each job type.
Compare reports with hand-calculated answers.

[[T05 migration_path | id=S39 | text="before" | brief="Reconciliation report mock-up: jobs by status by month, with a 'before' and 'after' column." | items="before; after" | pip=Ada | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | est="7:55.7-8:03.2 (7 s)"]]

**NARRATION:** Then build one reconciliation report: jobs by status and month.
Run it before and after every change.
[[PH photo | id=X09 | text="Testing and change control" | photo="Full-bleed: close-up of a fire door closer on a plain fire door" | kw="fire door closer detail; fire extinguisher on wall" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="8:03.2-8:07.3 (4 s)"]]
If totals move and you didn't expect them to, stop.

[[T04 architecture | id=S40 | text="Change control strip: Request, Impact, Approve, Build..." | brief="Change control strip: Request, Impact, Approve, Build in test, Test, Release, Verify." | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="8:07.3-8:20.5 (13 s)"]]

**NARRATION:** Change control can be one row in a spreadsheet.
Request, impact, approval, test, release, verify.
[[+ step=2]]
Ask which environments you have, and whether configuration moves between them or is re-keyed by hand.
[[KT kinetic | id=X12 | text="Testing and change control" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="8:20.5-8:24.3 (4 s)"]]
That depends on your setup, so confirm it early.

[[T15 challenger | id=S41 | text="Isn't that too much process for renaming a label?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="8:24.3-8:28.4 (4 s)"]]

**[SPANISH CHALLENGER]:** Isn't that too much process for renaming a label?

[[T03 pip | id=S42 | text="For a label, it's a single row." | main="answer keywords build beside the presenter" | keywords="The point isn't paperwork.; It's that in six months someone..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="8:28.4-8:33.3 (5 s)"]]

**NARRATION:** For a label, it's a single row.
The point isn't paperwork.
[[T08 metric | id=X17 | text="6 months" | brief="Counter for the figure spoken here: '6 months' (It's that in six months someone can answer 'why is this field mandatory?' without guessing.)" | illustrative=true | sfx=tick | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="8:33.3-8:39.5 (6 s)"]]
It's that in six months someone can answer "why is this field mandatory?" without guessing.

---

## 8. A five-year clean-up

[[CW chapter_wipe | id=S43 | text="Chapter 8 - A five-year clean-up" | chapter=8 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="8:39.5-8:40.1 (1 s)"]]

[[PH photo | id=S44 | text="A synthetic healthcare property team: 23 statuses, 9 used. Three fields called..." | brief="Scenario card: 'A synthetic healthcare property team: 23 statuses, 9 used. Three fields called 'Reference'. A monthly report nobody trusts.'" | items="A synthetic healthcare property team: 23 statuses, 9 used. Three fields called 'Reference'. A monthly report nobody trusts." | tag="Synthetic example" | photo="Full-bleed: maintenance technician using a tablet beside plant equipment, face not shown" | kw="engineer with tablet; maintenance technician tablet" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="8:40.1-8:54.6 (14 s)"]]

**NARRATION:** A synthetic healthcare property team inherits a system shaped by five administrators over five years.
[[+ step=2]]
Twenty-three statuses, nine actually used.
Three fields all called some version of "reference".
And a monthly report nobody trusts.

[[T04 architecture | id=S45 | text="Five steps animate: Inventory, Design, Migrate, Retire..." | brief="Five steps animate: Inventory, Design, Migrate, Retire, Reconcile." | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="8:54.6-9:21.1 (26 s)"]]

**NARRATION:** The clean-up follows the same layers.
Inventory every list and count how often each value was used last year.
[[+ step=2]]
Agree a target design with the head of estates.
Move open jobs off retired values.
[[+ step=3]]
Retire in small batches, re-running the reconciliation report after each one.
[[+ step=4]]
Rebuild the monthly report last, on the clean lists.
For the first time, it matches the finance figures.

[[T15 challenger | id=S46 | text="How long does something like that take?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="9:21.1-9:24.4 (3 s)"]]

**[FRENCH CHALLENGER]:** How long does something like that take?

[[T02 presenter | id=S47 | text="Weeks, not days, and that's fine." | slot=[ADA ON SCREEN] | layout=full frame | keywords="Small batches mean every step can...; Clean-up is simply configuration in reverse." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="9:24.4-9:32.2 (8 s)"]]

**ADA:** Weeks, not days, and that's fine.
Small batches mean every step can be checked and, if needed, undone.
[[KT kinetic | id=X11 | text="Clean-up is simply configuration in reverse" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="9:32.2-9:34.7 (2 s)"]]
Clean-up is simply configuration in reverse.

---

## 9. Checklist, close and end card

[[CW chapter_wipe | id=S48 | text="Close" | chapter=9 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="9:34.7-9:35.3 (1 s)"]]

[[T13 checklist | id=S49 | text="Design before screens" | brief="Summary slide with three takeaways: 'Design before screens', 'Bottom up, test top down', 'Every value has a reason'." | items="Design before screens; Bottom up, test top down; Every value has a reason" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="9:35.3-9:50.9 (16 s)"]]

**NARRATION:** Design before screens.
Configure bottom up and test top down.
Give every value a reason.
[[+ step=2 | text="Bottom up, test top down"]]
The full article, with the checklist, design tables and test case format, is on the Sky Tecks website.
[[KT kinetic | id=X10 | text="Close" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="9:50.9-9:56.2 (5 s)"]]
Next in the series: workflow automation and optimisation in M R I Evolution.

[[EC end_card | id=S50 | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | brief="End card: 'Flavio Negri, Director and Chief Architect, SCAITECHS LTD', info@scaitechs.com, pointers to the Workflow Automation and Optimisation in MRI Evolution video and the Mobilisation Toolkit video on the channel and website. Disclaimer: 'Indicative information only. Examples are synthetic. Validate with vendor documentation and your own testing. SCAITECHS LTD is not affiliated with MRI Software and accepts no responsibility for errors or for decisions based on this content.' AI presenter notice: 'Ada is an AI-generated presenter. The voice is synthetic.'" | disclaimer="General information only, not professional advice. Examples are synthetic. SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice. SCAITECHS LTD is not affiliated with MRI Software." | ai_notice="Ada is an AI-generated presenter. The voice is synthetic." | beats=1.5;3.0;4.5 | motion="end card elements slide in staggered; disclaimer and AI-presenter label" | est="9:56.2-10:07.0 (11 s)"]]

**NARRATION:** Thanks for watching.
The presenter and voice in this video are AI-generated.
[[+ step=2]]
Examples are synthetic; always validate with the vendor's documentation and your own testing.



## Self-check against Visual Standard v3 (generated by j09_validate.py)

| # | Rule (Visual Standard v3, long format) | Required | This file | Result |
|---|---|---|---|---|
| 1 | Narration identical to source (turns, order, words) | 0 differences | 39/39 turns, 0 differences | PASS |
| 2 | Speaker labels use presenter / [FRENCH or SPANISH CHALLENGER] | 0 | 0 legacy labels | PASS |
| 3 | Runtime (long 10 to 14.5 min) | 10:00 to 14:30 | 10:07.0 | PASS |
| 4 | Max seconds with no visual change | <= 12 s | 9.8 s (at 0:49.1) | PASS |
| 5 | Max static seconds in first 30 s | <= 4 s | 3.7 s | PASS |
| 6 | Hook: first visual + spoken line within 5 s | T01 at 0 s, speech < 5 s | T01 at 0.0 s; speech at 0.0 s | PASS |
| 7 | Title slide within 5 to 8 s of start, max 4 s | start <= 8 s, <= 4 s | 0:02.5 2.1 s | PASS |
| 8 | Animated diagrams that build (T04, T05, T10) | >= 4 | 9 | PASS |
| 9 | Animated charts or counters (T08, T09) | >= 3 | 3 | PASS |
| 10 | Photos or B-roll (licence-safe) | >= 6 | 10 | PASS |
| 11 | Code / SQL highlight panels (T12) | >= 2 (technical topics) | 0 (N/A: non-code topic, source has no code/SQL on screen; none invented) | PASS |
| 12 | Comparison tables or matrices (T06, T07) | >= 2 | 5 | PASS |
| 13 | Timeline or process animations (T14) | >= 1 | 5 | PASS |
| 14 | Kinetic typography key points (KT) | >= 6 | 6 | PASS |
| 15 | Picture-in-picture presenter moments | >= 3 | 5 | PASS |
| 16 | Challenger question cards (T15) | >= 2 | 6 | PASS |
| 17 | Distinct layout templates (T01-T15) | >= 8 | 11 (T01, T02, T03, T04, T05, T07, T08, T09, T13, T14, T15) | PASS |
| 18 | Same template twice in a row (chapter wipes ignored) | 0 | 0 | PASS |
| 19 | Largest template share of runtime | < 25% | T04 22.0% | PASS |
| 20 | Visual changes per minute (worst minute) | >= 6 | 9 (average 12) | PASS |
| 21 | Max gap between pattern interrupts | <= 75 s | 42 s | PASS |
| 22 | Every scene on screen at least 1.5 s (no zero-length scenes) | 0 | 0 short | PASS |
| 23 | Kinetic typography scenes max 6 s | 0 | 0 over | PASS |
| 24 | Kinetic typography max 6 words on screen | 0 | 0 over | PASS |
| 25 | Full-bleed photo / B-roll per chapter (close excluded) | every content chapter | 8/8 chapters | PASS |
| 26 | Lint: product names in full, DB names in capitals | clean | clean | PASS |
| 27 | Lint: no retired names or unapproved challenger names | none | none | PASS |

Overall: **PASS** (27/27). Estimated runtime 10:07.0 (145 words a minute plus reading holds; the factory's word timestamps replace these estimates). Scenes: 58. Template share of runtime: T04 22.0%, T13 13.9%, T07 11.3%, PH 9.4%, T14 8.3%, T02 7.3%, T03 5.7%, T05 4.9%, KT 4.0%, T15 4.0%, T09 3.7%, T08 2.1%, EC 1.8%, CW 0.9%, T01 0.4%, TS 0.3%.

### Open points for this file
- Ada slide-narration voice: open decision (Flavio). Ada on camera = HeyGen Antonia, never cloned.
- Challenger names not approved: [FRENCH CHALLENGER] / [SPANISH CHALLENGER], provisional voices Gemini Puck / Leda.
- Automated pre-pass: scenes marked "Derived from narration" were added where the source had no visual brief, to meet the v3 counts; the counters only show figures spoken in the script. Check them in the Gemini visual rubric and the Claude frame check before render.

### Peer review P2 (21 Dec 2026)
- Re-validated after peer-review fixes: 27/27 PASS (j09_validate.py, presenter Ada). Changes: narration aligned word for word with the new script version; series banner and end-card pointers: episode numbers removed; Go-Live capitalised where used as a noun; est timings re-stamped; j09_validate.py presenter Ada 27/27 PASS
