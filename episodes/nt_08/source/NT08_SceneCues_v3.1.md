---
clearance: public
title: NT08 scene-cue script v3.1 (Visual Standard v3)
source: NT08_Workflow_Design_MRI_Concept_Script_v1.1.md (new version, Drive id in INDEX_PeerReview_Ada_SUP_BSAD_NT_v1.0.md), narration identical to that script word for word
standard: SCAITECHS Video Visual Standard v3.0 (Google Doc 1BIXWjKjfh6n6vQV9igEocVCNI_J-6vxtkxPTyZ2a8DI)
job: J09, 20 Dec 2026
method: "Automated cue pre-pass (Claude, rule-based on the catalogue trigger column, Standard 3.2 'auto-cueing'), validated by j09_validate.py. Stored as a new version; the source script is not changed. The Gemini visual rubric and Claude frame check still apply before render."
version: v3.1
supersedes: NT08_SceneCues_v3.0.md | 1WOX8A8zvYceWFbwHL8mGqwRd0mlK1Yzt
date: 2026-12-21
changes_p2: "narration aligned word for word with the new script version | spoken episode number removed (Episode two) - house rule, no episode numbers in public content | series banner and end-card pointers: episode numbers removed | end card: MRI non-affiliation line added | est timings re-stamped; j09_validate.py presenter Ada 27/27 PASS"
---

# Workflow Design and Optimisation in MRI Concept

**Episode:** NT08. **Source format:** v2 (NARRATION / ADA / CHALLENGER lines with ON SCREEN briefs).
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

[[T01 hook_burst | id=S01 | text="What we know, and what..." | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | sfx=whoosh | broll="Full-bleed B-roll: tidy desk with laptop and paperwork, top-down" | kw="office desk paperwork laptop; approval stamp desk" | src="Pexels or Pixabay video" | motion="full-bleed B-roll with Ken Burns from frame 1; kinetic headline punches in word by word; icon pop" | est="0:00.0-0:01.6 (2 s)"]]

**NARRATION:** Workflows and Automation.
[[TS title_slide | id=S02 | text="Workflow Design and Optimisation in MRI Concept" | brief="House-style title slide. Series banner: 'Workflows and Automation'. Title: 'Workflow Design and Optimisation in MRI Concept'. Board in the London room shows the SCAITECHS logo and the topic title." | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | motion="house-style title slide; elements slide in staggered 0.1 s" | est="0:01.6-0:03.7 (2 s)"]]
Today: designing and optimising workflow
[[KT kinetic | id=S03 | text="MRI Concept" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | motion="words punch in and stack; area-colour underline sweep" | est="0:03.7-0:05.8 (2 s)"]]
in M R I Concept.

---

## 1. What we know, and what we don't

[[CW chapter_wipe | id=S04 | text="Chapter 1 - What we know, and what we don't" | chapter=1 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="0:05.8-0:06.4 (1 s)"]]

[[T02 presenter | id=S05 | text="I'm Ada, an AI-generated presenter." | slot=[ADA ON SCREEN] | layout=split with photo | staging="Ada standing close to her desk, tablet in hand; camera zooms from full body to close-up; AI presenter label in the corner." | lower_third="Ada, AI presenter, SCAITECHS Academy + AI-presenter label (4 s)" | photo="Right half: service desk with headsets and monitors, faces not identifiable" | kw="service desk headset office; IT support desk" | src="Pexels, Pixabay or Unsplash" | keywords="Many facilities teams still call their...; Today we'll look at how to..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | est="0:06.4-0:20.8 (14 s)"]]

**ADA:** I'm Ada, an AI-generated presenter.
[[+ step=2]]
Many facilities teams still call their system "Concept".
[[+ step=3]]
Today we'll look at how to design workflow in
[[+ step=4]]
that product family so it runs a service,
[[+ step=5]]
not just a database.

[[T14 timeline | id=S06 | text="FSI Concept Evolution" | brief="Timeline: 'FSI Concept Evolution' → 'August 2021: MRI Software acquires FSI' → 'June 2022: Concept Evolution becomes MRI Evolution'." | items="FSI Concept Evolution; August 2021: MRI Software acquires FSI; June 2022: Concept Evolution becomes MRI Evolution" | motion="line draws (linear); milestones pop as named; now marker slides" | hold=1.5 | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | est="0:20.8-0:33.5 (13 s)"]]

**NARRATION:** The Concept family was developed by F S I.
[[+ step=2 | text="August 2021: MRI Software acquires FSI"]]
Its main product, Concept Evolution,
[[+ step=3 | text="June 2022: Concept Evolution becomes MRI Evolution"]]
came with Workflow Pro for automation,
[[+ step=4]]
and self-service portals called Concept Reach
[[PH photo | id=X01 | text="What we know, and what we don't" | photo="Full-bleed: empty hospital corridor, soft light, no people, no signage" | kw="empty hospital corridor; hospital plant room" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="0:33.5-0:39.3 (6 s)"]]
and Concept Connect.
M R I Software acquired F S I in twenty twenty-one,
[[T14 timeline | id=X02 | brief="previous visual returns and continues building" | motion="line draws (linear); milestones pop as named; now marker slides" | est="0:39.3-0:43.9 (5 s)"]]
and Concept Evolution is now known as M R I Evolution.

[[T12 code | id=S07 | text="Public" | brief="Two columns: 'Public' (helpdesk, business rules, SLA matrix, escalations, authorisation, permits, PPM planner, portals, mobile, XML export, web services) and 'To confirm for your release' (screens, branching, audit tables, database)." | items="Public; To confirm for your release" | illustrative=true | motion="editor-style panel slides in; code types in; key lines highlight in sequence" | est="0:43.9-1:09.9 (26 s)"]]

**NARRATION:** We'll be honest about the limits.
[[+ step=2 | text="To confirm for your release"]]
Public material describes the capabilities: helpdesk, business rules, an S L A matrix with escalations,
[[+ step=3]]
task authorisation, permits, a P P M planner, portals, mobile apps,
and configuration without programming.
[[+ step=4]]
It doesn't publish screen names, table structures or the database.
So anything release-specific is flagged on screen.
[[+ step=5]]
The design principles work whatever your screens are called.

[[T15 challenger | id=S08 | text="Then how can we optimise something we can't see inside?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="1:09.9-1:14.4 (5 s)"]]

**[SPANISH CHALLENGER]:** Then how can we optimise something we can't see inside?

[[T02 presenter | id=S09 | text="By measuring what it does, not..." | slot=[ADA ON SCREEN] | layout=full frame | keywords="You'll see how in chapter seven.; First, let's get the design right..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="1:14.4-1:28.9 (14 s)"]]

**ADA:** By measuring what it does, not how it's built.
You'll see how in chapter seven.
[[+ step=2]]
First, let's get the design right, because a clean design is far easier to measure than a tangled one.

---

## 2. Five layers of CAFM workflow

[[CW chapter_wipe | id=S10 | text="Chapter 2 - Five layers of CAFM workflow" | chapter=2 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="1:28.9-1:29.5 (1 s)"]]

[[T04 architecture | id=S11 | text="Five stacked layers build from the bottom..." | brief="Five stacked layers build from the bottom: Classification, Commitment, Routing, Control, Communication." | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="1:29.5-1:59.3 (30 s)"]]

**NARRATION:** In a C A F M system, the helpdesk is the centre of gravity.
[[+ step=2]]
A request arrives, gets classified, gets a priority and an S L A,
[[+ step=3]]
goes to a resource or a supplier, and is attended,
completed, verified and invoiced.
[[+ step=4]]
Think of it as five layers.
Classification: what is it, and how urgent?
Commitment: by when?
[[+ step=5]]
Routing: who does it?
Control: who must authorise?
And communication: who must be told?

[[T05 migration_path | id=S12 | text="Priority used for routing" | brief="Three red arrows crossing layers: 'Priority used for routing', 'SLA used as approval timer', 'Email used as control'." | items="Priority used for routing; SLA used as approval timer; Email used as control" | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | est="1:59.3-2:07.6 (8 s)"]]

**NARRATION:** Most problems come from mixing the layers.
Priorities used to drive routing.
S L As used as approval timers.
[[PH photo | id=X03 | text="Five layers of CAFM workflow" | photo="Full-bleed: tidy desk with laptop and paperwork, top-down" | kw="office desk paperwork laptop; approval stamp desk" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="2:07.6-2:09.6 (2 s)"]]
Emails used as a control.
[[T05 migration_path | id=X04 | brief="previous visual returns and continues building" | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | est="2:09.6-2:23.7 (14 s)"]]
Get each layer right on its own, and the whole thing becomes easy to change.

[[+ step=4]]
**NARRATION:** And it starts with classification.
If "other" is your biggest problem type, every rule downstream becomes an exception.
[[T08 metric | id=X17 | text="5%" | brief="Counter for the figure spoken here: '5%' (Keep it below five per cent, and review the list every quarter with the helpdesk team)" | illustrative=true | sfx=tick | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="2:23.7-2:30.3 (7 s)"]]
Keep it below five per cent, and review the list every quarter with the helpdesk team,
[[T05 migration_path | id=X18 | brief="previous visual returns and continues building" | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | est="2:30.3-2:32.8 (2 s)"]]
who see the misclassified calls first.

---

## 3. The SLA matrix is a contract

[[CW chapter_wipe | id=S13 | text="Chapter 3 - The SLA matrix is a contract" | chapter=3 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="2:32.8-2:33.4 (1 s)"]]

[[T14 timeline | id=S14 | text="Synthetic SLA matrix: priorities P1 to P4..." | brief="Synthetic SLA matrix: priorities P1 to P4 and PPM; columns Response, Attendance, Fix, Calendar." | motion="line draws (linear); milestones pop as named; now marker slides" | est="2:33.4-2:55.7 (22 s)"]]

**NARRATION:** Public material describes an advanced S L A matrix with user-definable K P Is and real-time escalations.
[[+ step=2]]
However your release presents it, the design is the same.
[[+ step=3]]
Every target must trace to a contract clause or an internal commitment.
[[+ step=4]]
If nobody can say where a two-hour response came from, nobody will respect it.

[[PH photo | id=S15 | text="The SLA matrix is a contract" | photo="Full-bleed: empty hospital corridor, soft light, no people, no signage" | kw="empty hospital corridor; hospital plant room" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="2:55.7-3:06.0 (10 s)"]]

**NARRATION:** Measure response, attendance and fix separately, if the contract does.
And use the right calendar.
[[+ step=2]]
Working-hours calendars for lower priorities, with bank holidays maintained.

[[T08 metric | id=S16 | text="Escalation ladder: 50 per cent, helpdesk supervisor..." | brief="Escalation ladder: 50 per cent, helpdesk supervisor; 75 per cent, supplier; 100 per cent, contract manager; 150 per cent, service manager. Each rung shows a role and an action." | illustrative=true | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="3:06.0-3:17.6 (12 s)"]]

**NARRATION:** Then design the escalation ladder.
Every rung names a role and an action, not just a mailbox.
[[+ step=2]]
An escalation that emails a shared inbox isn't an escalation.

[[PH photo | id=S17 | text="A leisure centre group: 18% reported breaches. Contract measure: about 6%." | brief="Synthetic scenario card: 'A leisure centre group: 18% reported breaches. Contract measure: about 6%.'" | items="A leisure centre group: 18% reported breaches. Contract measure: about 6%." | tag="Synthetic example" | photo="Full-bleed: plant room pipes, valves and gauges, slow pan" | kw="plant room pipes and valves; HVAC plant room" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="3:17.6-3:39.5 (22 s)"]]

**NARRATION:** In a synthetic leisure centre group, one round-the-clock calendar was used for every priority.
[[+ step=2]]
Pool plant faults logged on a Friday evening breached on Saturday, though the contract measured them in working hours.
[[+ step=3]]
Separate calendars cut reported breaches from eighteen per cent to about six, and exposed the real bottleneck: specialist parts.

[[T15 challenger | id=S18 | text="What about pausing the clock when we can't get access?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="3:39.5-3:44.1 (5 s)"]]

**[FRENCH CHALLENGER]:** What about pausing the clock when we can't get access?

[[T03 pip | id=S19 | text="Agree pause reasons and how they're evidenced..." | main="answer keywords build beside the presenter" | keywords="Check how your release supports pauses." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="3:44.1-3:54.0 (10 s)"]]

**NARRATION:** Agree pause reasons and how they're evidenced before the first monthly report, not after the first dispute.
[[+ step=2]]
Check how your release supports pauses.

---

## 4. Worked example: quote authorisation

[[CW chapter_wipe | id=S20 | text="Chapter 4 - Worked example: quote authorisation" | chapter=4 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="3:54.0-3:54.6 (1 s)"]]

[[T05 migration_path | id=S21 | text="Status names illustrative; confirm for your release." | brief="Ten-step status journey animates: Logged, Assigned, Accepted, Awaiting quote, Awaiting authorisation, Authorised, Attended, Completed, Verified, Closed. Footnote: 'Status names illustrative; confirm for your release.'" | items="Status names illustrative; confirm for your release." | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | est="3:54.6-4:11.1 (17 s)"]]

**NARRATION:** Here's a synthetic office portfolio.
Jobs above one thousand five hundred need a quote, authorised by the site manager.
[[+ step=2]]
Above seven thousand five hundred, the regional manager too.
[[+ step=3]]
Requesters are told when the job is assigned, attended and completed.

[[T07 comparison | id=S22 | text="Rules table, seven rows, each one line..." | brief="Rules table, seven rows, each one line: route fabric, route specialist, quote needed, first authorisation, second authorisation, requester update, verification sample." | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | est="4:11.1-4:30.1 (19 s)"]]

**NARRATION:** Write each rule as one line of business logic with one owner.
Route by trade and area.
[[+ step=2]]
Quote above a threshold.
Authorise by role.
Update the requester three times.
[[+ step=3]]
And keep the thresholds in data, so a change is a data change, not a redesign.

[[T06 matrix | id=S23 | text="Workflow per site, approval above 500, eight emails per job, helpdesk updates for suppliers" | brief="Side-by-side. Left, red: 'Workflow per site, approval above 500, eight emails per job, helpdesk updates for suppliers'. Right, teal: 'One rule, approval above 1,500, three updates, suppliers update on portal or mobile'." | items="Workflow per site, approval above 500, eight emails per job, helpdesk updates for suppliers; One rule, approval above 1,500, three updates, suppliers update on portal or mobile" | motion="grid builds row by row; ticks, crosses and warning icons pop per cell with stagger; key column highlights" | est="4:30.1-4:44.6 (14 s)"]]

**NARRATION:** Compare that with a typical first draft.
A separate workflow per site.
Authorisation on every job above five hundred.
[[+ step=2 | text="One rule, approval above 1,500, three updates, suppliers update on..."]]
Eight emails per job.
And the helpdesk phoning suppliers to update statuses on their behalf.

[[T15 challenger | id=S24 | text="Isn't authorising more jobs safer?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="4:44.6-4:47.1 (2 s)"]]

**[SPANISH CHALLENGER]:** Isn't authorising more jobs safer?

[[T02 presenter | id=S25 | text="Only if someone adds value at..." | slot=[ADA ON SCREEN] | layout=full frame | keywords="Authorisation costs time on every job.; Keep it for spend, safety and..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="4:47.1-4:59.5 (12 s)"]]

**ADA:** Only if someone adds value at each step.
Authorisation costs time on every job.
[[+ step=2]]
Keep it for spend, safety and compliance, and use a verification sample for the rest.

[[PH photo | id=S26 | text="A logistics park operator: 31 hours waiting for authorisation, cut to 6." | brief="Synthetic scenario card: 'A logistics park operator: 31 hours waiting for authorisation, cut to 6.'" | items="A logistics park operator: 31 hours waiting for authorisation, cut to 6." | tag="Synthetic example" | photo="Full-bleed: university campus buildings at dusk, no signage" | kw="university campus buildings; empty lecture hall" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="4:59.5-5:18.9 (19 s)"]]

**NARRATION:** In a synthetic logistics park, every job above two hundred and fifty went to the park manager.
[[+ step=2]]
Jobs waited longer for authorisation than for the repair.
Raising the threshold, using the warehouse supervisor as first approver,
[[+ step=3]]
and sampling lower-value work cut requests by about three quarters.

---

## 5. Notifications, portals and suppliers

[[CW chapter_wipe | id=S27 | text="Chapter 5 - Notifications, portals and suppliers" | chapter=5 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="5:18.9-5:19.5 (1 s)"]]

[[T02 presenter | id=S28 | text="Two tests keep notifications useful." | slot=[ADA ON SCREEN] | layout=full frame | staging="Ada seated at the meeting table; board with logo and topic title in focus behind her." | keywords="The 'so what' test: for every...; And the one-source test: the email..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="5:19.5-5:34.8 (15 s)"]]

**ADA:** Two tests keep notifications useful.
The "so what" test: for every message, name the action the recipient takes.
[[+ step=2]]
And the one-source test: the email and the portal must say the same thing at the same time.

[[T07 comparison | id=S29 | text="Notification table: keep, optional, remove, with ticks..." | brief="Notification table: keep, optional, remove, with ticks and crosses." | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | est="5:34.8-5:47.2 (12 s)"]]

**NARRATION:** Keep the job reference for the requester, the attendance booking, and the completion.
[[+ step=2]]
Keep the S L A warning for the supplier and the breach for the contract manager.
[[KT kinetic | id=X16 | text="Notifications, portals and suppliers" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="5:47.2-5:52.2 (5 s)"]]
Remove copies of every note, and replace daily lists with a dashboard.

[[PH photo | id=S30 | text="A commercial office landlord: tenants received up to ten emails per job." | brief="Synthetic scenario card: 'A commercial office landlord: tenants received up to ten emails per job.'" | items="A commercial office landlord: tenants received up to ten emails per job." | tag="Synthetic example" | photo="Full-bleed: small office meeting around a laptop, faces not identifiable" | kw="office meeting laptop; facilities manager laptop" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="5:52.2-6:29.0 (37 s)"]]

**NARRATION:** In a synthetic office landlord, tenants got up to ten emails per job,
[[+ step=2]]
and started phoning the helpdesk instead of using the portal.
[[+ step=3]]
Cutting to three meaningful messages brought them back to the portal.

[[+ step=4]]
**NARRATION:** And design for suppliers as well as the helpdesk.
[[+ step=5]]
When suppliers accept, attend and complete on the portal or mobile,
[[+ step=6]]
the response clock is honest and the phone stops ringing.
[[+ step=7]]
Agree with each supplier which statuses they may set, and
[[+ step=8]]
which remain with the helpdesk, so two parties never change the same step.

---

## 6. Planned maintenance leaks

[[CW chapter_wipe | id=S31 | text="Chapter 6 - Planned maintenance leaks" | chapter=6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="6:29.0-6:29.6 (1 s)"]]

[[T05 migration_path | id=S32 | text="Complete" | brief="PPM journey: Schedule, Plan, Issue, Complete, Exception, Report. A drop of water leaks from between 'Complete' and a reactive job icon." | items="Complete" | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | est="6:29.6-6:53.2 (24 s)"]]

**NARRATION:** Planned maintenance is a workflow too, and it's where compliance is won or lost.
[[+ step=2]]
The leak is usually between a P P M visit and the defect it finds.
[[+ step=3]]
If the defect is noted in free text, it never gets a priority or an S L A.
[[+ step=4]]
Make the follow-on job a rule, not a habit.
[[PH photo | id=X05 | text="Planned maintenance leaks" | photo="Full-bleed: plant room pipes, valves and gauges, slow pan" | kw="plant room pipes and valves; HVAC plant room" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="6:53.2-7:00.2 (7 s)"]]
Give missed tasks their own status and reason, and attach certificates to the task and the asset.

[[T15 challenger | id=S33 | text="And permits to work? Where do they fit?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="7:00.2-7:03.9 (4 s)"]]

**[FRENCH CHALLENGER]:** And permits to work?
Where do they fit?

[[T03 pip | id=S34 | text="Treat a permit as a gate, not..." | main="answer keywords build beside the presenter" | keywords="For high-risk categories, such as hot...; If your release can't enforce that..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="7:03.9-7:13.4 (10 s)"]]

**NARRATION:** Treat a permit as a gate, not a document.
[[+ step=2]]
For high-risk categories, such as hot works, confined spaces or work at height,
[[KT kinetic | id=X14 | text="Planned maintenance leaks" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="7:13.4-7:18.4 (5 s)"]]
the job shouldn't move to in progress without a valid permit reference.
[[T03 pip | id=X15 | brief="previous visual returns and continues building" | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="7:18.4-7:25.0 (7 s)"]]
If your release can't enforce that directly, use a mandatory field and a daily exception report.

---

## 7. Measure where time goes

[[CW chapter_wipe | id=S35 | text="Chapter 7 - Measure where time goes" | chapter=7 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="7:25.0-7:25.6 (1 s)"]]

[[T04 architecture | id=S36 | text="Your reporting extract, not the product schema." | brief="Dashboard first, then an illustrative extract: job fact, status history, authorisation fact. Caption: 'Your reporting extract, not the product schema.'" | items="Your reporting extract, not the product schema." | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="7:25.6-7:46.3 (21 s)"]]

**NARRATION:** Start with the S L A and K P I dashboards your release provides.
[[+ step=2]]
For deeper analysis, build a simple reporting extract: one row per job,
[[+ step=3]]
one row per status change, one row per authorisation.
[[+ step=4]]
Because the product schema isn't public, design the extract yourself and keep it stable.

[[T12 code | id=S37 | text="Awaiting authorisation" | brief="Time-in-status query using a window function; result bars with 'Awaiting authorisation' and 'Assigned' longest." | items="Awaiting authorisation; Assigned" | illustrative=true | motion="editor-style panel slides in; code types in; key lines highlight in sequence" | est="7:46.3-7:57.0 (11 s)"]]

**NARRATION:** Then ask three questions.
Where does time go, status by status?
Which approvers take longest?
[[+ step=2 | text="Assigned"]]
And how does each supplier perform against attendance and fix?
[[KT kinetic | id=X13 | text="Measure where time goes" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="7:57.0-8:02.0 (5 s)"]]
A single window function over the status history answers the first one.

[[T03 pip | id=S38 | text="Second query: authorisation delay by approver role..." | brief="Second query: authorisation delay by approver role and level, with a column for requests still open." | illustrative=true | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="8:02.0-8:16.9 (15 s)"]]

**NARRATION:** For approvals, group the delay by approver role and level, and count the requests that are still open.
[[+ step=2]]
A role with a long average and a long open list usually needs a lower first threshold
[[PH photo | id=X06 | text="Measure where time goes" | photo="Full-bleed: university campus buildings at dusk, no signage" | kw="university campus buildings; empty lecture hall" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="8:16.9-8:22.2 (5 s)"]]
or a deputy.

**NARRATION:** Long time in assigned usually means suppliers aren't accepting.
[[T03 pip | id=X07 | brief="previous visual returns and continues building" | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="8:22.2-8:30.1 (8 s)"]]
Long time awaiting authorisation means the threshold or the approver is wrong.
Breaches clustered on Mondays point to calendars.

[[T15 challenger | id=S39 | text="Changes are so easy to make. How do we stop people breaking..." | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="8:30.1-8:35.9 (6 s)"]]

**[SPANISH CHALLENGER]:** Changes are so easy to make.
How do we stop people breaking things?

[[T02 presenter | id=S40 | text="Treat configuration like code." | slot=[ADA ON SCREEN] | layout=full frame | keywords="Log every change, test it with...; The workflow module can export to...; Where your hosting gives you a..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="8:35.9-9:02.7 (27 s)"]]

**ADA:** Treat configuration like code.
[[+ step=2]]
Log every change, test it with a fixed set of synthetic jobs, and export the workflow before and after.
[[+ step=3]]
The workflow module can export to X M L, so keep those exports as evidence.
[[+ step=4]]
Where your hosting gives you a test environment, use it,
[[+ step=5]]
and plan integration tests carefully, because the public listing says there's no A P I sandbox.

---

## 8. Checklist

[[CW chapter_wipe | id=S41 | text="Chapter 8 - Checklist" | chapter=8 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="9:02.7-9:03.3 (1 s)"]]

[[T13 checklist | id=S42 | text="Checklist" | brief="Checklist ticks one by one; chapter bar shows 'Checklist'." | items="Checklist" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | est="9:03.3-9:07.9 (5 s)"]]

**ADA:** Let's bring it together.
Here's the checklist for a review.

[[T08 metric | id=X19 | text="5%" | brief="Counter for the figure spoken here: '5%' (Clear problem types, with 'other' below five per cent. Every S L A traced to a contract.)" | illustrative=true | sfx=tick | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="9:07.9-9:15.3 (7 s)"]]
**NARRATION:** Clear problem types, with "other" below five per cent.
Every S L A traced to a contract.
[[T13 checklist | id=X20 | brief="previous visual returns and continues building" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | est="9:15.3-9:20.7 (5 s)"]]
Response, attendance and fix measured separately.
The right calendars.
Routing driven by data.
[[PH photo | id=X08 | text="Checklist" | photo="Full-bleed: high-rise residential block exterior, looking up, no signage" | kw="high-rise residential building exterior; apartment tower" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="9:20.7-9:26.1 (5 s)"]]
Authorisation thresholds justified by risk, assigned to roles with deputies.
Permits as gates.
[[T13 checklist | id=X09 | brief="previous visual returns and continues building" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | est="9:26.1-9:33.5 (7 s)"]]
Every notification passes the "so what" test.
Suppliers working on portal or mobile.
Time in status measured monthly.
[[KT kinetic | id=X12 | text="Checklist" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="9:33.5-9:36.8 (3 s)"]]
And every configuration change logged, tested and exported.

---

## 9. Close and end card

[[CW chapter_wipe | id=S43 | text="Close" | chapter=9 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="9:36.8-9:37.4 (1 s)"]]

[[T14 timeline | id=S44 | text="Keep the five layers clean" | brief="Summary slide with three takeaways: 'Keep the five layers clean', 'Thresholds and roles in data', 'Measure time in status'." | items="Keep the five layers clean; Thresholds and roles in data; Measure time in status" | motion="line draws (linear); milestones pop as named; now marker slides" | hold=1.5 | est="9:37.4-9:50.1 (13 s)"]]

**NARRATION:** Keep the five layers clean.
Thresholds and roles in data.
Measure time in status.
[[+ step=2 | text="Thresholds and roles in data"]]
The full article, with the S L A matrix, the rules table
[[KT kinetic | id=X10 | text="Close" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="9:50.1-9:53.8 (4 s)"]]
and the queries, is on the Sky Tecks website.
[[T14 timeline | id=X11 | brief="previous visual returns and continues building" | motion="line draws (linear); milestones pop as named; now marker slides" | est="9:53.8-9:59.6 (6 s)"]]
Next in this track: migrating workflows from Maximo seven to M R I Evolution.

[[EC end_card | id=S45 | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | brief="End card: 'Flavio Negri, Director and Chief Architect, SCAITECHS LTD', info@scaitechs.com, UK landline, pointers to the Workflow Design and Optimisation in Maximo and Maximo Application Suite 9 video and the Migrating Workflows From IBM Maximo 7 to MRI Evolution video. Disclaimer: 'Indicative information only. Examples are synthetic. Product facts from public material; confirm details for your release. Validate with vendor documentation and your own testing. SCAITECHS LTD accepts no responsibility for errors or for decisions based on this content.' AI presenter notice: 'Ada is an AI-generated presenter. The voice is synthetic.'" | disclaimer="General information only, not professional advice. Examples are synthetic. SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice. SCAITECHS LTD is not affiliated with MRI Software." | ai_notice="Ada is an AI-generated presenter. The voice is synthetic." | beats=1.5;3.0;4.5 | motion="end card elements slide in staggered; disclaimer and AI-presenter label" | est="9:59.6-10:10.4 (11 s)"]]

**NARRATION:** Thanks for watching.
The presenter and voice in this video are AI-generated.
[[+ step=2]]
Examples are synthetic; always validate with the vendor's documentation and your own testing.



## Self-check against Visual Standard v3 (generated by j09_validate.py)

| # | Rule (Visual Standard v3, long format) | Required | This file | Result |
|---|---|---|---|---|
| 1 | Narration identical to source (turns, order, words) | 0 differences | 38/38 turns, 0 differences | PASS |
| 2 | Speaker labels use presenter / [FRENCH or SPANISH CHALLENGER] | 0 | 0 legacy labels | PASS |
| 3 | Runtime (long 10 to 14.5 min) | 10:00 to 14:30 | 10:10.4 | PASS |
| 4 | Max seconds with no visual change | <= 12 s | 8.3 s (at 1:59.3) | PASS |
| 5 | Max static seconds in first 30 s | <= 4 s | 1.6 s | PASS |
| 6 | Hook: first visual + spoken line within 5 s | T01 at 0 s, speech < 5 s | T01 at 0.0 s; speech at 0.0 s | PASS |
| 7 | Title slide within 5 to 8 s of start, max 4 s | start <= 8 s, <= 4 s | 0:01.6 2.1 s | PASS |
| 8 | Animated diagrams that build (T04, T05, T10) | >= 4 | 7 | PASS |
| 9 | Animated charts or counters (T08, T09) | >= 3 | 3 | PASS |
| 10 | Photos or B-roll (licence-safe) | >= 6 | 11 | PASS |
| 11 | Code / SQL highlight panels (T12) | >= 2 | 2 | PASS |
| 12 | Comparison tables or matrices (T06, T07) | >= 2 | 3 | PASS |
| 13 | Timeline or process animations (T14) | >= 1 | 5 | PASS |
| 14 | Kinetic typography key points (KT) | >= 6 | 6 | PASS |
| 15 | Picture-in-picture presenter moments | >= 3 | 5 | PASS |
| 16 | Challenger question cards (T15) | >= 2 | 5 | PASS |
| 17 | Distinct layout templates (T01-T15) | >= 8 | 12 (T01, T02, T03, T04, T05, T06, T07, T08, T12, T13, T14, T15) | PASS |
| 18 | Same template twice in a row (chapter wipes ignored) | 0 | 0 | PASS |
| 19 | Largest template share of runtime | < 25% | PH 18.7% | PASS |
| 20 | Visual changes per minute (worst minute) | >= 6 | 10 (average 14) | PASS |
| 21 | Max gap between pattern interrupts | <= 75 s | 39 s | PASS |
| 22 | Every scene on screen at least 1.5 s (no zero-length scenes) | 0 | 0 short | PASS |
| 23 | Kinetic typography scenes max 6 s | 0 | 0 over | PASS |
| 24 | Kinetic typography max 6 words on screen | 0 | 0 over | PASS |
| 25 | Full-bleed photo / B-roll per chapter (close excluded) | every content chapter | 8/8 chapters | PASS |
| 26 | Lint: product names in full, DB names in capitals | clean | clean | PASS |
| 27 | Lint: no retired names or unapproved challenger names | none | none | PASS |

Overall: **PASS** (27/27). Estimated runtime 10:10.4 (145 words a minute plus reading holds; the factory's word timestamps replace these estimates). Scenes: 56. Template share of runtime: PH 18.7%, T02 13.7%, T05 10.6%, T14 9.5%, T04 8.3%, T03 8.0%, T12 6.0%, T07 5.1%, T08 4.2%, KT 3.9%, T15 3.4%, T13 2.8%, T06 2.4%, EC 1.8%, CW 0.9%, TS 0.4%, T01 0.3%.

### Open points for this file
- Ada slide-narration voice: open decision (Flavio). Ada on camera = HeyGen Antonia, never cloned.
- Challenger names not approved: [FRENCH CHALLENGER] / [SPANISH CHALLENGER], provisional voices Gemini Puck / Leda.
- Automated pre-pass: scenes marked "Derived from narration" were added where the source had no visual brief, to meet the v3 counts; the counters only show figures spoken in the script. Check them in the Gemini visual rubric and the Claude frame check before render.

### Peer review P2 (21 Dec 2026)
- Re-validated after peer-review fixes: 27/27 PASS (j09_validate.py, presenter Ada). Changes: narration aligned word for word with the new script version; spoken episode number removed (Episode two) - house rule, no episode numbers in public content; series banner and end-card pointers: episode numbers removed; end card: MRI non-affiliation line added; est timings re-stamped; j09_validate.py presenter Ada 27/27 PASS
