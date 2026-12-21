---
peer_review: PeerReview_EVO_Ep01_v1.0 (21 Dec 2026, Team account peer-review worker P1): v2.1 supersedes v2.0; changes listed in the peer-review file; scene plan v3.1 supersedes EVO_Ep01_SceneCues_v3.0.md
clearance: public
title: EVO_Ep01 scene-cue script v3.1 (Visual Standard v3)
source: EVO_Ep01_Script_v2.1.md (Drive folder PeerReview_Ada_AI92_EVO_v1), narration identical word for word (validated)
standard: SCAITECHS Video Visual Standard v3.0 (Google Doc 1BIXWjKjfh6n6vQV9igEocVCNI_J-6vxtkxPTyZ2a8DI)
job: J09, 20 Dec 2026
method: "Automated cue pre-pass (Claude, rule-based on the catalogue trigger column, Standard 3.2 'auto-cueing'), validated by j09_validate.py. Stored as a new version; the source script is not changed. The Gemini visual rubric and Claude frame check still apply before render."
---

# What Changes in MRI Evolution v7

**Episode:** EVO_Ep01. **Source format:** v2 (NARRATION / ADA / CHALLENGER lines with ON SCREEN briefs).
**Area:** Area 1, CAFM / EAM. **Presenter:** Ada (AI-generated presenter, labelled as AI on screen; on camera HeyGen Antonia, never cloned). **Slide-narration voice:** OPEN DECISION for Flavio (Ada's narration voice is not chosen yet); any "Voice" line in the source header is history only.
**Challengers:** [FRENCH CHALLENGER] (young French man, provisional voice Gemini Puck) and [SPANISH CHALLENGER] (young Spanish woman, provisional voice Gemini Leda). Names not approved. The first challenger follows the J13 allocation; the two then alternate.
**Accent colour:** MRI Evolution dark green #1B5E3A (light #3E8E63). Neutrals: deep navy #0B1726, off-white #F5F7FA, mid grey #6B7785. Fonts Inter / JetBrains Mono. Icons Lucide, 2 px line.
**Format:** long, 16:9 master 1920x1080.

## How to read this file

- Spoken text is unchanged from the source. Labels: `NARRATION` = presenter voice-over; `ADA` lines keep the label `ADA`; challenger questions (`CHALLENGER` / `QUESTION`) become `[FRENCH CHALLENGER]` or `[SPANISH CHALLENGER]`. A paragraph or sentence may continue over several lines where a cue marks the trigger word; it is spoken as one.
- Cues are in double square brackets on their own line and are stripped before TTS (Standard 3.2). A scene cue opens a scene that lasts until the next one; `[[+ step=n]]` is a build step on the next word (for R01 sources, steps fire on the SCREEN anchor phrases). `brief` keeps the source's ON SCREEN / SCREEN content (its labels are the on-screen text); "Derived from narration" marks scenes added because the source had no visual there. `est` = estimated time at 145 words a minute plus reading holds.
- Numbers on counters and charts are only figures spoken in the script or its synthetic scenarios, labelled "illustrative" on screen. No new figures are invented.
- **Asset policy for every photo and B-roll brief (Standard 3.4):** source from Pexels, Pixabay or Unsplash only (free licences, no attribution required; credit anyway in the description). Log URL, author, licence and download date in assets/manifest.csv. No logos or trademarks, no identifiable people in endorsing or sensitive contexts, no real client sites or names, no editorial-only images, no AI images that imitate product screens. Every photo moves (Ken Burns or gentle pan).
- Chapter bar on every frame except the title slide, full-frame presenter open and close, and end card.

---

## 0. Title and series banner

[[T01 hook_burst | id=S01 | text="Why upgrades hurt after the..." | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | sfx=whoosh | broll="Full-bleed B-roll: empty hospital corridor, soft light, no people, no signage" | kw="empty hospital corridor; hospital plant room" | src="Pexels or Pixabay video" | motion="full-bleed B-roll with Ken Burns from frame 1; kinetic headline punches in word by word; icon pop" | est="0:00.0-0:02.9 (3 s)"]]

**NARRATION:** M R I Evolution Deep Dives.
[[TS title_slide | id=S02 | hold=0.6 | text="What Changes in MRI Evolution v7" | brief="House-style title slide in MRI dark green. Series banner: 'MRI Evolution Deep Dives'. Title: 'What Changes in MRI Evolution v7'. Board in the London room shows the SCAITECHS logo and the topic title." | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | motion="house-style title slide; elements slide in staggered 0.1 s" | est="0:02.9-0:04.7 (2 s)"]]
Today: what changes
[[KT kinetic | id=S03 | text="Why upgrades hurt after the weekend" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | motion="words punch in and stack; area-colour underline sweep" | est="0:04.7-0:10.5 (6 s)"]]
in M R I Evolution version seven, and how to get ready for it.

---

## 1. Why upgrades hurt after the weekend

[[CW chapter_wipe | id=S04 | text="Chapter 1 - Why upgrades hurt after the weekend" | chapter=1 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="0:10.5-0:11.1 (1 s)"]]

[[T02 presenter | id=S05 | text="I'm Ada, an AI-generated presenter." | slot=[ADA ON SCREEN] | layout=split with photo | staging="Ada standing close to her desk, tablet in hand; camera zooms from full body to close-up; AI presenter label in the corner." | lower_third="Ada, AI presenter, SCAITECHS Academy + AI-presenter label (4 s)" | photo="Right half: laptop showing an out-of-focus dashboard" | kw="dashboard on laptop blurred; analytics screen" | src="Pexels, Pixabay or Unsplash" | keywords="Here's a pattern you may recognise.; The upgrade weekend goes well.; The following fortnight doesn't.; A saved filter behaves differently, a..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | est="0:11.1-0:27.7 (17 s)"]]

**ADA:** I'm Ada, an AI-generated presenter.
[[+ step=2]]
Here's a pattern you may recognise.
[[+ step=3]]
The upgrade weekend goes well.
[[+ step=4]]
The following fortnight doesn't.
[[+ step=5]]
A saved filter behaves differently,
[[+ step=6]]
a Monday report doesn't arrive,
[[+ step=7]]
and a new dashboard disagrees with the number in
[[PH photo | id=X01 | text="Why upgrades hurt after the weekend" | photo="Full-bleed: empty office at night with city lights" | kw="office at night city lights; night shift control room" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | hold=0.8 | est="0:27.7-0:29.3 (2 s)"]]
the grid.

[[T07 comparison | id=S06 | text="Three icons appear one by one: a..." | brief="Three icons appear one by one: a filter with a question mark, an envelope with a cross, two different numbers side by side." | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | est="0:29.3-0:50.8 (22 s)"]]

**NARRATION:** None of those is a disaster on its own.
[[+ step=2]]
Together, they cost trust in the new release before anyone has used the new features.
[[+ step=3]]
The cure is simple and slightly boring.
Know what you have.
Know what changes.
[[+ step=4]]
Test the journeys that run the business.
And compare numbers before and after.
[[T08 metric | id=X17 | text="10 minutes" | brief="Counter for the figure spoken here: '10 minutes' (That's the method for the next ten minutes.)" | illustrative=true | sfx=tick | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="0:50.8-0:54.1 (3 s)"]]
That's the method for the next ten minutes.

[[T15 challenger | id=S07 | text="Isn't this just a vendor upgrade? Doesn't MRI do the work?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="0:54.1-0:59.0 (5 s)"]]

**[FRENCH CHALLENGER]:** Isn't this just a vendor upgrade?
Doesn't MRI do the work?

[[T02 presenter | id=S08 | text="The vendor upgrades the software." | slot=[ADA ON SCREEN] | layout=full frame | keywords="Only you know your configuration, your...; That part is yours, whoever runs..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="0:59.0-1:09.0 (10 s)"]]

**ADA:** The vendor upgrades the software.
Only you know your configuration, your reports and your users.
[[+ step=2]]
That part is yours, whoever runs the upgrade.

---

## 2. What MRI Software has said publicly

[[CW chapter_wipe | id=S09 | text="Chapter 2 - What MRI Software has said publicly" | chapter=2 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="1:09.0-1:09.6 (1 s)"]]

[[T13 checklist | id=S10 | text="Look, feel and navigation" | brief="Four tiles animate in, one per area: 'Look, feel and navigation', 'Connected modules', 'Insight and AI assistance', 'Named modules'. Source line at the bottom: 'MRI Software blog, 31 March 2026. Accessed 20 December 2026.'" | items="Look, feel and navigation; Connected modules; Insight and AI assistance; Named modules; MRI Software blog, 31 March 2026. Accessed 20 December 2026." | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="1:09.6-1:27.6 (18 s)"]]

**NARRATION:** M R I Software published a blog post on the thirty-first of March twenty twenty-six,
[[+ step=2 | text="Connected modules"]]
describing version seven as a release about improved customisation, intuitive navigation
and integrations to the wider ecosystem.
[[+ step=3 | text="Insight and AI assistance"]]
We group the changes into four areas.

[[T14 timeline | id=S11 | text="Modernised interface" | brief="Tile one expands: 'Modernised interface', 'New navigation menu', 'Onboarding tutorials', 'In-app notifications'." | items="Modernised interface; New navigation menu; Onboarding tutorials; In-app notifications" | motion="line draws (linear); milestones pop as named; now marker slides" | hold=1.5 | est="1:27.6-1:40.3 (13 s)"]]

**NARRATION:** First, look, feel and navigation: a modernised interface with simplified branding,
[[+ step=2 | text="New navigation menu"]]
a new navigation menu, self-paced tutorials, and in-app notifications for releases
and what's new videos.

[[T13 checklist | id=S12 | text="Energy Management" | brief="Tile two expands: 'Energy Management', 'Footfall Analytics', 'IoT Hub', 'Starter packs via account manager'." | items="Energy Management; Footfall Analytics; IoT Hub; Starter packs via account manager" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="1:40.3-1:50.9 (11 s)"]]

**NARRATION:** Second, connected modules: Energy Management, Footfall Analytics and an I o T Hub,
[[+ step=2 | text="Footfall Analytics"]]
with starter packs arranged through an account manager.

[[T04 architecture | id=S13 | text="MRI Agora Insights dashboards" | brief="Tile three expands: 'MRI Agora Insights dashboards', 'MRI Agora Assistant'." | items="MRI Agora Insights dashboards; MRI Agora Assistant" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="1:50.9-1:55.8 (5 s)"]]

**NARRATION:** Third, insight and AI assistance: M R I Agora Insights dashboards,
[[PH photo | id=X02 | text="What MRI Software has said publicly" | photo="Full-bleed: service desk with headsets and monitors, faces not identifiable" | kw="service desk headset office; IT support desk" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="1:55.8-2:03.3 (7 s)"]]
and M R I Agora Assistant, which M R I describes as an intelligent helpdesk that answers queries,
[[T04 architecture | id=X03 | brief="previous visual returns and continues building" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="2:03.3-2:12.4 (9 s)"]]
supports data insights and automates everyday tasks.
[[+ step=4]]
Fourth, three named modules: Reach Dashboard, Time Sheets and Customer Satisfaction, named without much detail.

[[T05 migration_path | id=S14 | text="Not in the post" | brief="A 'Not in the post' card: 'Hosting', 'Architecture', 'Mobile apps', 'Upgrade steps', 'Licensing'. Stamp: 'Ask MRI in writing'." | items="Not in the post; Hosting; Architecture; Mobile apps; Upgrade steps; Licensing; Ask MRI in writing" | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | est="2:12.4-2:32.2 (20 s)"]]

**NARRATION:** Just as useful is what the post doesn't cover: hosting, architecture, mobile apps, upgrade steps and licensing.
[[+ step=2 | text="Hosting"]]
Our rule is simple.
If a planning decision depends on a detail that isn't in your licensed release notes,
[[+ step=3 | text="Architecture"]]
ask M R I in writing before you commit a date.

---

## 3. Who feels what

[[CW chapter_wipe | id=S15 | text="Chapter 3 - Who feels what" | chapter=3 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="2:32.2-2:32.8 (1 s)"]]

[[T04 architecture | id=S16 | text="Impact map: seven role cards in a..." | brief="Impact map: seven role cards in a row (Helpdesk operator, PPM planner, Engineer, CAFM administrator, FM manager, Portal user, Finance). A heat bar under each fills from green to amber." | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="2:32.8-2:58.0 (25 s)"]]

**NARRATION:** Before planning tests, map the change to the people who'll feel it.
[[+ step=2]]
Helpdesk operators feel a new menu first, because they log calls all day and rely on muscle memory.
[[+ step=3]]
P P M planners worry about saved views and filters.
[[+ step=4]]
Engineers on mobile may notice little on day one, but confirm app compatibility with M R I for your release.

[[PH photo | id=S17 | text="Who feels what" | photo="Full-bleed: small office meeting around a laptop, faces not identifiable" | kw="office meeting laptop; facilities manager laptop" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="2:58.0-3:15.8 (18 s)"]]

**NARRATION:** CAF M administrators carry the configuration, permissions and integrations.
[[+ step=2]]
F M managers get the new dashboards, and the questions that come with them.
[[+ step=3]]
Portal users see the look and feel change.
And finance notices first if an export or invoice template changes.

[[T15 challenger | id=S18 | text="So who do we train first?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="3:15.8-3:18.7 (3 s)"]]

**[SPANISH CHALLENGER]:** So who do we train first?

[[T03 pip | id=S19 | text="The heaviest users, hands-on, before go-live." | main="answer keywords build beside the presenter" | keywords="Managers can learn dashboards in a...; A helpdesk operator needs to log..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="3:18.7-3:31.5 (13 s)"]]

**NARRATION:** The heaviest users, hands-on, before go-live.
Managers can learn dashboards in a meeting.
[[+ step=2]]
A helpdesk operator needs to log ten real call types on the new screens before Monday morning.

---

## 4. Know what you have

[[CW chapter_wipe | id=S20 | text="Chapter 4 - Know what you have" | chapter=4 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="3:31.5-3:32.1 (1 s)"]]

[[T06 matrix | id=S21 | text="Configuration inventory table builds row by row..." | brief="Configuration inventory table builds row by row: user-defined fields, screen and grid layouts, reports, notifications, workflows, integrations, scheduled exports, security and data segregation, mobile, portal, lock and status settings." | motion="grid builds row by row; ticks, crosses and warning icons pop per cell with stagger; key column highlights" | est="3:32.1-3:53.2 (21 s)"]]

**NARRATION:** Most upgrade surprises come from configuration nobody remembered.
So build an inventory before you test.
User-defined fields.
[[+ step=2]]
Screen and grid layouts, with saved filters.
Reports and their schedules.
Notifications and emails.
Workflows and escalations.
[[+ step=3]]
Integrations, web services, scheduled imports and exports.
Security and data segregation rules.
Mobile configuration.
The portal.
[[PH photo | id=X04 | text="Know what you have" | photo="Full-bleed: clipboard with a blank inspection checklist on a plant-room surface" | kw="clipboard inspection checklist; building inspection" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="3:53.2-3:56.9 (4 s)"]]
And lock and status settings, because they protect compliance.

[[T12 code | id=S22 | text="KEEP / RETIRE / REBUILD / TEST-ONLY" | brief="Code panel with the naming convention: `CFG-RPT-014`, `CFG-INT-003`, `CFG-UDF-021`; status column 'KEEP / RETIRE / REBUILD / TEST-ONLY'." | items="KEEP / RETIRE / REBUILD / TEST-ONLY" | illustrative=true | motion="editor-style panel slides in; code types in; key lines highlight in sequence" | est="3:56.9-4:12.6 (16 s)"]]

**NARRATION:** Give every object a stable identifier, a named owner, and a status: keep, retire, rebuild, or test only.
[[+ step=2]]
The retire column is the hidden win.
Every report nobody opens is a report you don't need to test.

[[T15 challenger | id=S23 | text="Isn't an inventory a big job on a mature system?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="4:12.6-4:17.2 (5 s)"]]

**[FRENCH CHALLENGER]:** Isn't an inventory a big job on a mature system?

[[T03 pip | id=S24 | text="It's a few days for most teams..." | main="answer keywords build beside the presenter" | keywords="Start with what leaves the system...; Those are the failures outsiders notice..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="4:17.2-4:31.2 (14 s)"]]

**NARRATION:** It's a few days for most teams, and it pays back in every test cycle.
[[+ step=2]]
Start with what leaves the system: reports, exports, emails and integrations.
Those are the failures outsiders notice first.

---

## 5. Test journeys, not screens

[[CW chapter_wipe | id=S25 | text="Chapter 5 - Test journeys, not screens" | chapter=5 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="4:31.2-4:31.8 (1 s)"]]

[[T02 presenter | id=S26 | text="A screen test proves that pages..." | slot=[ADA ON SCREEN] | layout=full frame | staging="Ada seated at the meeting table; board with logo and topic title in focus behind her." | keywords="A journey test proves that work...; That difference decides how your first..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="4:31.8-4:41.3 (10 s)"]]

**ADA:** A screen test proves that pages open.
A journey test proves that work flows.
[[+ step=2]]
That difference decides how your first week goes.

[[T05 migration_path | id=S27 | text="Reactive call to closure" | brief="Seven journey cards, J1 to J7: 'Reactive call to closure', 'PPM planning cycle', 'Statutory compliance view', 'Portal request', 'Integration round trip', 'Asset change at point of work', 'Permissions and segregation'." | items="Reactive call to closure; PPM planning cycle; Statutory compliance view; Portal request; Integration round trip; Asset change at point of work; Permissions and segregation" | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | est="4:41.3-5:07.0 (26 s)"]]

**NARRATION:** Seven journeys cover most of the business.
A reactive call from logging to closure on mobile.
[[+ step=2 | text="PPM planning cycle"]]
A P P M planning cycle from dormant to issued.
The statutory compliance view.
A portal request.
[[+ step=3 | text="Statutory compliance view"]]
An integration round trip.
An asset replaced at the point of work.
[[+ step=4 | text="Portal request"]]
And a permissions check, where a user from one contract must see only that contract's data.

[[PH photo | id=S28 | text="J1-03 Reactive call, priority 2, out of hours" | brief="Worked test case card: 'J1-03 Reactive call, priority 2, out of hours'. Steps tick off; final line 'Expected: SLA targets identical to current version'." | items="J1-03 Reactive call, priority 2, out of hours; Expected: SLA targets identical to current version" | tag="Synthetic example" | photo="Full-bleed: service desk with headsets and monitors, faces not identifiable" | kw="service desk headset office; IT support desk" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="5:07.0-5:29.7 (23 s)"]]

**NARRATION:** Here's one worked test case.
Log a priority two call out of hours against a test location.
[[+ step=2 | text="Expected: SLA targets identical to current version"]]
Check the S L A targets.
[[+ step=3]]
Push it to mobile, attend, add a reading, complete with a photo, and close it.
[[+ step=4]]
The expected result is the same S L A outcome as today, for the same calendar.

[[T04 architecture | id=S29 | text="ZZ-TEST BLDG 01" | brief="Test site naming: 'ZZ-TEST BLDG 01'. Three cycle boxes: 'T1 Find', 'T2 Fix', 'T3 Time'." | items="ZZ-TEST BLDG 01; T1 Find; T2 Fix; T3 Time" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="5:29.7-5:45.8 (16 s)"]]

**NARRATION:** Use a clearly named test site, with a Z Z prefix, so test data never mixes with real records.
[[+ step=2 | text="T1 Find"]]
And run three cycles.
The first finds the problems.
The second proves the fixes.
The third proves the timing.

---

## 6. Baseline counts

[[CW chapter_wipe | id=S30 | text="Chapter 6 - Baseline counts" | chapter=6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="5:45.8-5:46.4 (1 s)"]]

[[T07 comparison | id=S31 | text="Synthetic reconciliation table, columns Before, After, Difference..." | brief="Synthetic reconciliation table, columns Before, After, Difference, Explanation. Rows: open reactive tasks, dormant PPMs next 90 days, active assets, active locations, live users. Two rows show small differences highlighted in amber." | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | est="5:46.4-5:54.7 (8 s)"]]

**NARRATION:** Take a set of counts immediately before the upgrade and repeat them immediately after.
Open reactive tasks by status.
[[T08 metric | id=X15 | text="90 days" | brief="Counter for the figure spoken here: '90 days' (Dormant P P Ms for the next ninety days. Active assets by site. Active locations. Live users by...)" | illustrative=true | sfx=tick | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="5:54.7-6:02.6 (8 s)"]]
Dormant P P Ms for the next ninety days.
Active assets by site.
Active locations.
Live users by role.

[[T07 comparison | id=X16 | brief="previous visual returns and continues building" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | est="6:02.6-6:12.5 (10 s)"]]
**NARRATION:** In this synthetic example, two numbers moved.
[[+ step=4]]
Twenty-five dormant P P M records were rebuilt after a contract setting was re-saved during testing.
[[PH photo | id=X05 | text="Baseline counts" | photo="Full-bleed: empty hospital corridor, soft light, no people, no signage" | kw="empty hospital corridor; hospital plant room" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="6:12.5-6:17.4 (5 s)"]]
Three user accounts were disabled by an account review the same day.
[[T07 comparison | id=X06 | brief="previous visual returns and continues building" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | est="6:17.4-6:22.0 (5 s)"]]
Both differences were explained, checked and accepted by a named owner.

[[T15 challenger | id=S32 | text="So everything has to match exactly?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="6:22.0-6:24.9 (3 s)"]]

**[SPANISH CHALLENGER]:** So everything has to match exactly?

[[T03 pip | id=S33 | text="No." | main="answer keywords build beside the presenter" | keywords="Every difference has to be explained.; A difference with a written reason...; A difference nobody can explain is..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="6:24.9-6:32.7 (8 s)"]]

**NARRATION:** No.
Every difference has to be explained.
A difference with a written reason and an owner is fine.
[[KT kinetic | id=X14 | text="Baseline counts" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="6:32.7-6:37.3 (5 s)"]]
A difference nobody can explain is a defect until proven otherwise.

---

## 7. Dashboards, AI and definitions

[[CW chapter_wipe | id=S34 | text="Chapter 7 - Dashboards, AI and definitions" | chapter=7 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="6:37.3-6:37.9 (1 s)"]]

[[T07 comparison | id=S35 | text="Attended on time" | brief="Measure dictionary table: 'Attended on time', 'Completed on time', 'First-time fix rate', 'Statutory PPM compliance', 'PPM backlog', 'Asset coverage', each with a one-line definition." | items="Attended on time; Completed on time; First-time fix rate; Statutory PPM compliance; PPM backlog; Asset coverage" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | hold=1.5 | est="6:37.9-6:58.8 (21 s)"]]

**NARRATION:** Dashboards and an AI assistant will attract senior attention.
[[+ step=2 | text="Completed on time"]]
Both depend on the quality and consistency of the underlying data.
[[+ step=3 | text="First-time fix rate"]]
Our inference, not M R I's statement: an assistant can only be as reliable as the records it reads.

[[+ step=4 | text="Statutory PPM compliance"]]
**NARRATION:** So write a measure dictionary first.
[[T08 metric | id=X18 | text="2 different measures" | brief="Counter for the figure spoken here: '2 different measures' (Attended on time and completed on time are two different measures.)" | illustrative=true | sfx=tick | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="6:58.8-7:03.4 (5 s)"]]
Attended on time and completed on time are two different measures.
[[T07 comparison | id=X19 | brief="previous visual returns and continues building" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | est="7:03.4-7:11.6 (8 s)"]]
Decide whether a dropped P P M counts against compliance.
[[+ step=6 | text="Asset coverage"]]
Decide whether suspended P P Ms are in or out.
[[KT kinetic | id=X13 | text="Dashboards, AI and definitions" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="7:11.6-7:16.2 (5 s)"]]
Then hold every dashboard, report and answer to the same definitions.

[[PH photo | id=S36 | text="A property management firm: dashboard compliance several points higher than the monthly..." | brief="Synthetic scenario card: 'A property management firm: dashboard compliance several points higher than the monthly report. Both 'right'.'" | items="A property management firm: dashboard compliance several points higher than the monthly report. Both 'right'." | tag="Synthetic example" | photo="Full-bleed: clipboard with a blank inspection checklist on a plant-room surface" | kw="clipboard inspection checklist; building inspection" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="7:16.2-7:34.4 (18 s)"]]

**NARRATION:** In one synthetic example, a property management firm saw a new dashboard report compliance several points higher than its monthly
[[+ step=2]]
report.
Both were right.
One excluded suspended P P Ms; the other counted them as missed.
[[+ step=3]]
One line in the dictionary settled it.

[[T06 matrix | id=S37 | text="Twenty questions test" | brief="'Twenty questions test': three columns 'Grid', 'Dashboard', 'Assistant'; a tick or a cross per question." | items="Twenty questions test; Grid; Dashboard; Assistant" | motion="grid builds row by row; ticks, crosses and warning icons pop per cell with stagger; key column highlights" | hold=1.5 | est="7:34.4-8:02.8 (28 s)"]]

**NARRATION:** Then run the twenty questions test.
Write down the questions managers really ask, and answer each one three ways:
[[+ step=2 | text="Grid"]]
the grid with filters, the dashboard, and the assistant if you're licensed for it.
[[+ step=3 | text="Dashboard"]]
Where two disagree, it's usually a filter or a definition.
Find it before a director does.
[[+ step=4 | text="Assistant"]]
And if you also report in Microsoft Power B I, the same dictionary applies there.

---

## 8. Connected modules: pilot before scale

[[CW chapter_wipe | id=S38 | text="Chapter 8 - Connected modules: pilot before scale" | chapter=8 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="8:02.8-8:03.4 (1 s)"]]

[[T13 checklist | id=S39 | text="Where will it attach?" | brief="Five question cards: 'Where will it attach?', 'Who owns thresholds?', 'How many tasks?', 'What if it stops?', 'Does it count against SLAs?'." | items="Where will it attach?; Who owns thresholds?; How many tasks?; What if it stops?; Does it count against SLAs?" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="8:03.4-8:24.3 (21 s)"]]

**NARRATION:** Energy, footfall and I o T data can drive real maintenance decisions.
Before switching anything on, answer five questions.
[[+ step=2 | text="Who owns thresholds?"]]
Where will the data attach in your hierarchy and register?
Who owns the thresholds?
[[+ step=3 | text="How many tasks?"]]
How many tasks will it create?
What happens when a feed goes silent?
[[KT kinetic | id=X12 | text="Connected modules: pilot before scale" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="8:24.3-8:29.3 (5 s)"]]
And, for service providers, does sensor-driven work count against contractual response times?

[[T12 code | id=S40 | text="Code panel: `NMC-B02-01.014-TEMP-01`, `NMC-B02-PLANT-ELEC-M01`, with arrows to..." | brief="Code panel: `NMC-B02-01.014-TEMP-01`, `NMC-B02-PLANT-ELEC-M01`, with arrows to Site, Building, Location number, Device type." | illustrative=true | pip=Ada | motion="editor-style panel slides in; code types in; key lines highlight in sequence" | est="8:29.3-8:44.1 (15 s)"]]

**NARRATION:** Tie every device to the hierarchy through its identifier: site, building, location number, device type and a sequence.
[[+ step=2]]
Keep a mapping table under the administrator's control, so the link survives when a sensor is replaced.

[[T15 challenger | id=S41 | text="What happens if we just switch it on everywhere?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="8:44.1-8:48.3 (4 s)"]]

**[FRENCH CHALLENGER]:** What happens if we just switch it on everywhere?

[[PH photo | id=S42 | text="A retail chain: twelve-store sensor pilot floods the helpdesk with chiller alerts during deliveries." | brief="Synthetic scenario card: 'A retail chain: twelve-store sensor pilot floods the helpdesk with chiller alerts during deliveries.'" | items="A retail chain: twelve-store sensor pilot floods the helpdesk with chiller alerts during deliveries." | tag="Synthetic example" | photo="Full-bleed: industrial pump and pipework, slow pan" | kw="industrial water pump; pump station pipes" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="8:48.3-9:14.3 (26 s)"]]

**NARRATION:** In one synthetic example, a retail chain piloted temperature sensors in twelve stores with default thresholds.
[[+ step=2]]
Within a week, chiller cabinets briefly warming during deliveries had filled the helpdesk queue.
[[+ step=3]]
A threshold owner, a short delay before a reading counts as a breach,
[[+ step=4]]
and a weekly false-positive review fixed it.
A pilot is for tuning rules, not for proving the technology works.

---

## 9. The readiness checklist

[[CW chapter_wipe | id=S43 | text="Chapter 9 - The readiness checklist" | chapter=9 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="9:14.3-9:14.9 (1 s)"]]

[[T02 presenter | id=S44 | text="Let's bring it together." | slot=[ADA ON SCREEN] | layout=full frame | staging="Ada at the table, tablet raised, presenting the list; slides return full screen after two lines." | keywords="Here's the checklist we'd want signed..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="9:14.9-9:21.9 (7 s)"]]

**ADA:** Let's bring it together.
Here's the checklist we'd want signed before the upgrade date is fixed.

[[T13 checklist | id=S45 | text="Checklist" | brief="Checklist ticks one by one; chapter bar shows 'Checklist'." | items="Checklist" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | est="9:21.9-9:34.8 (13 s)"]]

**NARRATION:** Release notes for your exact version and edition read and summarised.
[[+ step=2]]
Configuration inventory complete, with owners and a retire list.
Journey tests agreed.
Measure dictionary signed off.
Baseline counts rehearsed.
[[KT kinetic | id=X11 | text="The readiness checklist" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="9:34.8-9:40.1 (5 s)"]]
Heavy users trained first, hands-on.
Questions sent to M R I in writing.
[[PH photo | id=X07 | text="The readiness checklist" | photo="Full-bleed: university campus buildings at dusk, no signage" | kw="university campus buildings; empty lecture hall" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="9:40.1-9:45.5 (5 s)"]]
After go-live: counts repeated and every difference explained, floor walkers on the helpdesk,
[[T13 checklist | id=X08 | brief="previous visual returns and continues building" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | est="9:45.5-9:48.8 (3 s)"]]
and connected modules piloted one at a time.

[[T15 challenger | id=S46 | text="If I could only do one thing?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="9:48.8-9:52.1 (3 s)"]]

**[SPANISH CHALLENGER]:** If I could only do one thing?

[[T02 presenter | id=S47 | text="Reconcile." | slot=[ADA ON SCREEN] | layout=full frame | keywords="Count before, count after, and explain...; It's the cheapest insurance in any..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="9:52.1-9:59.1 (7 s)"]]

**ADA:** Reconcile.
Count before, count after, and explain every difference.
It's the cheapest insurance in any upgrade.

---

## 10. Close and end card

[[CW chapter_wipe | id=S48 | text="Close" | chapter=10 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="9:59.1-9:59.7 (1 s)"]]

[[T13 checklist | id=S49 | text="Know what you have" | brief="Summary slide with three takeaways: 'Know what you have', 'Test journeys, not screens', 'Agree definitions before dashboards'." | items="Know what you have; Test journeys, not screens; Agree definitions before dashboards" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="9:59.7-10:12.0 (12 s)"]]

**NARRATION:** Know what you have.
Test journeys, not screens.
Agree definitions before anyone presents a dashboard.
[[+ step=2 | text="Test journeys, not screens"]]
The full article, with the inventory template, the test cases
[[KT kinetic | id=X09 | text="Close" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="10:12.0-10:16.1 (4 s)"]]
and the measure dictionary, is on the Sky Tecks website.
[[T13 checklist | id=X10 | brief="previous visual returns and continues building" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | est="10:16.1-10:22.3 (6 s)"]]
Next in the series: building a location hierarchy in M R I Evolution that lasts.

[[EC end_card | id=S50 | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | brief="End card: 'Flavio Negri, Director and Chief Architect, SCAITECHS LTD', info@scaitechs.com, UK landline, pointers to the next video (Building a Location Hierarchy in MRI Evolution That Lasts) and the full article on the website. Disclaimer: 'Indicative information only. Examples are synthetic. Validate with MRI Software documentation, your licensed release notes and your own testing. SCAITECHS LTD accepts no responsibility for errors or for decisions based on this content. MRI Evolution is a product of MRI Software; SCAITECHS LTD is independent.' AI presenter notice: 'Ada is an AI-generated presenter. The voice is synthetic.'" | disclaimer="General information only, not professional advice. Examples are synthetic. SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice. SCAITECHS LTD is not affiliated with MRI Software." | ai_notice="Ada is an AI-generated presenter. The voice is synthetic." | beats=1.5;3.0;4.5 | motion="end card elements slide in staggered; disclaimer and AI-presenter label" | est="10:22.3-10:35.1 (13 s)"]]

**NARRATION:** Thanks for watching.
The presenter and voice in this video are AI-generated.
[[+ step=2]]
Examples are synthetic; always validate with M R I Software's documentation, your release notes and your own testing.



## Self-check against Visual Standard v3 (generated by j09_validate.py)

| # | Rule (Visual Standard v3, long format) | Required | This file | Result |
|---|---|---|---|---|
| 1 | Narration identical to source (turns, order, words) | 0 differences | 40/40 turns, 0 differences | PASS |
| 2 | Speaker labels use presenter / [FRENCH or SPANISH CHALLENGER] | 0 | 0 legacy labels | PASS |
| 3 | Runtime (long 10 to 14.5 min) | 10:00 to 14:30 | 10:35.1 | PASS |
| 4 | Max seconds with no visual change | <= 12 s | 9.8 s (at 8:03.4) | PASS |
| 5 | Max static seconds in first 30 s | <= 4 s | 1.6 s | PASS |
| 6 | Hook: first visual + spoken line within 5 s | T01 at 0 s, speech < 5 s | T01 at 0.0 s; speech at 0.0 s | PASS |
| 7 | Title slide within 5 to 8 s of start, max 4 s | start <= 8 s, <= 4 s | 0:02.9 1.8 s | PASS |
| 8 | Animated diagrams that build (T04, T05, T10) | >= 4 | 6 | PASS |
| 9 | Animated charts or counters (T08, T09) | >= 3 | 3 | PASS |
| 10 | Photos or B-roll (licence-safe) | >= 6 | 11 | PASS |
| 11 | Code / SQL highlight panels (T12) | >= 2 | 2 | PASS |
| 12 | Comparison tables or matrices (T06, T07) | >= 2 | 8 | PASS |
| 13 | Timeline or process animations (T14) | >= 1 | 1 | PASS |
| 14 | Kinetic typography key points (KT) | >= 6 | 6 | PASS |
| 15 | Picture-in-picture presenter moments | >= 3 | 4 | PASS |
| 16 | Challenger question cards (T15) | >= 2 | 6 | PASS |
| 17 | Distinct layout templates (T01-T15) | >= 8 | 12 (T01, T02, T03, T04, T05, T06, T07, T08, T12, T13, T14, T15) | PASS |
| 18 | Same template twice in a row (chapter wipes ignored) | 0 | 0 | PASS |
| 19 | Largest template share of runtime | < 25% | PH 17.0% | PASS |
| 20 | Visual changes per minute (worst minute) | >= 6 | 10 (average 15) | PASS |
| 21 | Max gap between pattern interrupts | <= 75 s | 47 s | PASS |
| 22 | Every scene on screen at least 1.5 s (no zero-length scenes) | 0 | 0 short | PASS |
| 23 | Kinetic typography scenes max 6 s | 0 | 0 over | PASS |
| 24 | Kinetic typography max 6 words on screen | 0 | 0 over | PASS |
| 25 | Full-bleed photo / B-roll per chapter (close excluded) | every content chapter | 9/9 chapters | PASS |
| 26 | Lint: product names in full, DB names in capitals | clean | clean | PASS |
| 27 | Lint: no retired names or unapproved challenger names | none | none | PASS |

Overall: **PASS**. Estimated runtime 10:35.4 (145 words a minute plus reading holds; the factory's word timestamps replace these estimates). Scenes: 59. Template share of runtime: PH 17.0%, T13 13.3%, T07 11.6%, T04 8.7%, T02 7.9%, T06 7.8%, T05 7.2%, T03 5.5%, T12 4.8%, KT 4.6%, T15 3.6%, T08 2.5%, EC 2.0%, T14 2.0%, CW 0.9%, T01 0.5%, TS 0.3%.

### Open points for this file
- Ada slide-narration voice: open decision (Flavio). Ada on camera = HeyGen Antonia, never cloned.
- Challenger names not approved: [FRENCH CHALLENGER] / [SPANISH CHALLENGER], provisional voices Gemini Puck / Leda.
- Automated pre-pass: scenes marked "Derived from narration" were added where the source had no visual brief, to meet the v3 counts; the counters only show figures spoken in the script. Check them in the Gemini visual rubric and the Claude frame check before render.
