---
clearance: public
title: SUP_Ep05 scene-cue script v3.2 (Visual Standard v3)
source: SUP_Ep05_Script_v2.2.md (new version, Drive id in INDEX_PeerReview_Ada_SUP_BSAD_NT_v1.0.md), narration identical to that script word for word
standard: SCAITECHS Video Visual Standard v3.0 (Google Doc 1BIXWjKjfh6n6vQV9igEocVCNI_J-6vxtkxPTyZ2a8DI)
job: J09, 20 Dec 2026; v3.1 upgrade 21 Dec 2026 (day-run worker D5)
upgrade: "v3.1 replaces every scene marked Derived from narration with a concrete visual (diagram, comparison, payload table, code or config window, timeline, checklist) built only from facts in the source script; upgraded scenes carry upgraded_v3.1=yes. Narration unchanged word for word. v3.0 is kept unchanged."
method: "Automated cue pre-pass (Claude, rule-based on the catalogue trigger column, Standard 3.2 'auto-cueing'), validated by j09_validate.py. Stored as a new version; the source script is not changed. The Gemini visual rubric and Claude frame check still apply before render."
version: v3.2
supersedes: SUP_Ep05_SceneCues_v3.1.md | 1ZVBr58yPI4bbDE4zVfnwzpGKj86aatQk
date: 2026-12-21
changes_p2: "narration aligned word for word with the new script version | spoken episode number removed (episode five / episode two) - house rule, no episode numbers in public content | Go-Live capitalised where used as a noun | end card (EC) scene added for the closing disclaimer, with the MRI non-affiliation line; stray build steps over the closing photo removed | opening build step moved to keep the first 30 s under 4 s static | est timings re-stamped; j09_validate.py presenter Ada 27/27 PASS"
---

# Worked Example: A Six-Week Hypercare Plan After an MRI Evolution Go-Live, with Microsoft Power BI Reporting

**Episode:** SUP_Ep05. **Source format:** R01 (paragraph narration, one SCREEN per chapter with word-for-word anchors).
**Area:** Area 1, CAFM / EAM. **Presenter:** Ada (AI-generated presenter, labelled as AI on screen; on camera HeyGen Antonia, never cloned). **Slide-narration voice:** OPEN DECISION for Flavio (Ada's narration voice is not chosen yet); any "Voice" line in the source header is history only.
**Challengers:** [FRENCH CHALLENGER] (young French man, provisional voice Gemini Puck) and [SPANISH CHALLENGER] (young Spanish woman, provisional voice Gemini Leda). Names not approved. The first challenger follows the J13 allocation; the two then alternate.
**Accent colour:** MRI Evolution dark green #1B5E3A (light #3E8E63). Neutrals: deep navy #0B1726, off-white #F5F7FA, mid grey #6B7785. Fonts Inter / JetBrains Mono. Icons Lucide, 2 px line.
**Format:** long, 16:9 master 1920x1080. **Code panels:** code_na=true (the source has 1 code/SQL visual(s); none invented, as the topic is not code-centred).

## How to read this file

- Spoken text is unchanged from the source. Labels: `NARRATION` = presenter voice-over; `ADA` lines keep the label `ADA`; challenger questions (`CHALLENGER` / `QUESTION`) become `[FRENCH CHALLENGER]` or `[SPANISH CHALLENGER]`. A paragraph or sentence may continue over several lines where a cue marks the trigger word; it is spoken as one.
- Cues are in double square brackets on their own line and are stripped before TTS (Standard 3.2). A scene cue opens a scene that lasts until the next one; `[[+ step=n]]` is a build step on the next word (for R01 sources, steps fire on the SCREEN anchor phrases). `brief` keeps the source's ON SCREEN / SCREEN content (its labels are the on-screen text); "Derived from narration" marks scenes added because the source had no visual there. `est` = estimated time at 145 words a minute plus reading holds.
- **v3.1:** scenes with `upgraded_v3.1=yes` replace the v3.0 placeholder scenes that were marked "Derived from narration". Their fields (nodes, edges, columns, rows, payload, code, milestones, items) are the on-screen content. Figures in them are either spoken in the script or labelled synthetic or illustrative on screen; names in payloads are fictional.
- Numbers on counters and charts are only figures spoken in the script or its synthetic scenarios, labelled "illustrative" on screen. No new figures are invented.
- **Asset policy for every photo and B-roll brief (Standard 3.4):** source from Pexels, Pixabay or Unsplash only (free licences, no attribution required; credit anyway in the description). Log URL, author, licence and download date in assets/manifest.csv. No logos or trademarks, no identifiable people in endorsing or sensitive contexts, no real client sites or names, no editorial-only images, no AI images that imitate product screens. Every photo moves (Ken Burns or gentle pan).
- Chapter bar on every frame except the title slide, full-frame presenter open and close, and end card.

---

## 1. From principles to a plan

[[T01 hook_burst | id=S01 | text="From principles to a plan" | beats=0.8;1.6;2.4;3.2;4.0 | sfx=whoosh | broll="Full-bleed B-roll: service desk with headsets and monitors, faces not identifiable" | kw="service desk headset office; IT support desk" | src="Pexels or Pixabay video" | motion="full-bleed B-roll with Ken Burns from frame 1; kinetic headline punches in word by word; icon pop" | est="0:00.0-0:02.5 (2 s)"]]

**NARRATION:** I'm Ada, an AI-generated presenter,
[[TS title_slide | id=S02 | text="Worked Example: A Six-Week Hypercare Plan After an MRI Evolution Go-Live, with Microsoft Power BI Reporting" | brief="House-style title slide (made by the factory): series banner, episode title, SCAITECHS logo" | beats=1.2;2.4 | motion="house-style title slide; elements slide in staggered 0.1 s" | est="0:02.5-0:05.4 (3 s)"]]
and you are watching Support and Hypercare.
[[CW chapter_wipe | id=S03 | text="Chapter 1 - From principles to a plan" | chapter=1 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="0:05.4-0:06.0 (1 s)"]]
[[T02 presenter | id=S04 | text="In an earlier video we set out..." | slot=[ADA ON SCREEN] | layout=split with photo | lower_third="Ada, AI presenter, SCAITECHS Academy + AI-presenter label (4 s)" | photo="Right half: HVAC unit maintenance, hands and tools only" | kw="HVAC maintenance hands tools; facility maintenance" | src="Pexels, Pixabay or Unsplash" | keywords="Today we turn them into a...; Abstract advice like monitor the interfaces...; A table that says who runs..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="0:06.0-0:30.0 (24 s)"]]
In an earlier video we set out the principles
[[+ step=2]]
of hypercare.
Today we turn them into a plan,
[[+ step=3]]
week by week, for one synthetic Go-Live.
[[+ step=4]]
Abstract advice like monitor the interfaces is easy to
[[+ step=5]]
agree with and easy to skip.
[[+ step=6]]
A table that says who runs
[[+ step=7]]
which check at a quarter to eight,
[[+ step=8]]
and what turns it red,
[[PH photo | id=X01 | text="From principles to a plan" | photo="Full-bleed: HVAC unit maintenance, hands and tools only" | kw="HVAC maintenance hands tools; facility maintenance" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="0:30.0-0:32.0 (2 s)"]]
is much harder to ignore.

[[T04 architecture | id=S05 | text="Organisation D, synthetic" | brief="cards screen, heading 'Organisation D, synthetic': Scope: 120 sites, 4 regions, 38,000 assets; Schedules: 9,400 planned maintenance schedules migrated; Go-Live: Monday, first working day of the month" | items="Scope: 120 sites, 4 regions, 38,000 assets; Schedules: 9,400 planned maintenance schedules migrated; Go-Live: Monday, first working day of the month" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="0:32.0-1:08.8 (37 s)"]]

**NARRATION:** Our synthetic organisation, which we'll call Organisation D, is a facilities management company moving
[[+ step=2 | text="Scope"]]
a hundred and twenty sites in four regions onto MRI Evolution.
It's migrating thirty-eight thousand assets,
[[+ step=3 | text="Schedules"]]
nine thousand four hundred planned maintenance schedules and a year of task history,
[[+ step=4]]
with two hundred and forty mobile engineers, and reporting moving to Microsoft Power BI.
[[+ step=5 | text="Go-Live"]]
Go-Live is a Monday at the start of a month.
[[+ step=6]]
That gives a full week before the first weekend, and almost a full month of live data before the first
[[+ step=7]]
month-end.

---

## 2. Exit criteria signed early

[[CW chapter_wipe | id=S06 | text="Chapter 2 - Exit criteria signed early" | chapter=2 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="1:08.8-1:09.4 (1 s)"]]

[[T14 timeline | id=S07 | text="Four exit criteria" | brief="check screen, heading 'Four exit criteria': No P1 or P2: None open for ten working days; Interfaces: Errors below tolerance for two weeks; Month-end: First month-end issued and reconciled; Signed early: Service owner signs three weeks before Go-Live" | items="No P1 or P2: None open for ten working days; Interfaces: Errors below tolerance for two weeks; Month-end: First month-end issued and reconciled; Signed early: Service owner signs three weeks before Go-Live" | motion="line draws (linear); milestones pop as named; now marker slides" | hold=1.5 | est="1:09.4-1:37.0 (28 s)"]]

**NARRATION:** The plan runs for six weeks, so it covers the first month-end.
It has four exit criteria.
[[+ step=2]]
There must be no open priority one or priority two incident
[[+ step=3 | text="No P1 or P2"]]
for ten working days.
Interface errors must be
[[+ step=4 | text="Interfaces"]]
below tolerance for two weeks.
The first month-end must be
[[+ step=5 | text="Month-end"]]
issued and reconciled.
And the knowledge base and runbooks must be accepted by the steady-state team.

[[PH photo | id=S08 | text="Exit criteria signed early" | photo="Full-bleed: clipboard with a blank inspection checklist on a plant-room surface" | kw="clipboard inspection checklist; building inspection" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="1:37.0-2:03.1 (26 s)"]]

**NARRATION:** The service owner signed those criteria three weeks before Go-Live.
[[+ step=2]]
Deferred enhancements were out of scope, on a separate backlog with its own owner.
[[+ step=3]]
That signature is what turns the exit decision in week six into a matter of evidence, not opinion.
[[+ step=4]]
Without it, the exit meeting becomes a negotiation, and hypercare quietly extends
[[+ step=5]]
because nobody can say what done looks like.

---

## 3. A team that follows the risk

[[CW chapter_wipe | id=S09 | text="Chapter 3 - Staff to the risk" | chapter=3 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="2:03.1-2:03.7 (1 s)"]]

[[T05 migration_path | id=S10 | text="Staffing shape over six weeks" | brief="flow screen, heading 'Staffing shape over six weeks': Reporting lead: Ramps up towards month-end; Steady-state lead: Half time from day one, full time later; Migration lead: Kept while data questions arrive fastest" | items="Reporting lead: Ramps up towards month-end; Steady-state lead: Half time from day one, full time later; Migration lead: Kept while data questions arrive fastest" | pip=Ada | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | est="2:03.7-2:25.2 (22 s)"]]

**NARRATION:** Look at the shape of the team.
The reporting lead
[[+ step=2 | text="Reporting lead"]]
ramps up towards month-end, when the contract pack is at risk.
[[+ step=3]]
The functional and technical leads ramp down after it.
And the steady-state support lead is
[[+ step=4 | text="Steady-state lead"]]
there from day one, at half time, then full time for the last two weeks.
[[PH photo | id=X02 | text="Staff to the risk" | photo="Full-bleed: empty hospital corridor, soft light, no people, no signage" | kw="empty hospital corridor; hospital plant room" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="2:25.2-2:28.5 (3 s)"]]
Staffing should follow the risk, not stay flat.

[[T15 challenger | id=S11 | text="Why keep the data migration lead, when the migration is finished?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="2:28.5-2:33.4 (5 s)"]]

**[FRENCH CHALLENGER]:** Why keep the data migration lead, when the migration is finished?

[[T03 pip | id=S12 | text="The migration is finished on paper." | main="answer keywords build beside the presenter" | keywords="But the first two weeks are...; Keep that person for at least..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="2:33.4-2:54.5 (21 s)"]]

**NARRATION:** The migration is finished on paper.
But the first two weeks are when migrated-data questions arrive fastest,
[[+ step=2]]
and only the person who wrote the mappings can answer them in minutes instead of days.
[[+ step=3]]
Keep that person for at least the first fortnight, and release them once the questions slow down.

---

## 4. Six checks before half past eight

[[CW chapter_wipe | id=S13 | text="Chapter 4 - Checks before 08:30" | chapter=4 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="2:54.5-2:55.1 (1 s)"]]

[[T13 checklist | id=S14 | text="Morning health check" | brief="check screen, heading 'Morning health check': Interfaces and jobs: Finance and HR errors, PM generation; Counts: Record counts against the cutover baseline; Refresh owner: Unread project mailbox; move to a service account" | items="Interfaces and jobs: Finance and HR errors, PM generation; Counts: Record counts against the cutover baseline; Refresh owner: Unread project mailbox; move to a service account" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="2:55.1-3:35.9 (41 s)"]]

**NARRATION:** Every morning, before half past eight, the team runs six checks.
They look at
[[+ step=2 | text="Interfaces and jobs"]]
finance and HR interface errors, and at scheduled jobs, including planned maintenance generation.
They compare record counts
[[+ step=3 | text="Counts"]]
against the cutover baseline, check the Microsoft Power BI refresh status,
[[+ step=4]]
compare new tickets against the forecast, and check the subcontractor portal sync.
[[+ step=5]]
Each check has a written green and a written red, and every red becomes a ticket.
[[+ step=6]]
A refresh that failed overnight is red, and so is a count that has moved against the baseline with no
[[+ step=7]]
change to explain it.
[[PH photo | id=S15 | text="Checks before 08:30" | photo="Full-bleed: empty hospital corridor, soft light, no people, no signage" | kw="empty hospital corridor; hospital plant room" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="3:35.9-4:08.6 (33 s)"]]
Writing the thresholds down in advance means the person running the check at a quarter to eight doesn't have to
[[+ step=2]]
make a judgement call alone.

**NARRATION:** The refresh check has a story.
[[+ step=3]]
Microsoft Power BI switches off a scheduled refresh after repeated failures and emails the owner.
[[+ step=4]]
Here the owner was a project account whose mailbox nobody read.
[[+ step=5]]
So the team checked refresh history directly every morning, and moving ownership to a monitored service account became a handover
[[+ step=6]]
action.

---

## 5. A day in week one

[[CW chapter_wipe | id=S16 | text="Chapter 5 - A day in week one" | chapter=5 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="4:08.6-4:09.2 (1 s)"]]

[[T04 architecture | id=S17 | text="A day in week one" | photo="Full-bleed: university campus buildings at dusk, no signage" | kw="university campus buildings; empty lecture hall" | src="Pexels, Pixabay or Unsplash" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="4:09.2-4:48.9 (40 s)"]]

**NARRATION:** Here's a typical day in week one.
[[+ step=2]]
The health check at a quarter to eight finds three leavers rejected by the HR feed,
[[+ step=3]]
and it's a ticket before any user notices.
Stand-up is at nine, for fifteen minutes.
[[+ step=4]]
The fix is approved by half past ten.
[[+ step=5]]
There's a drop-in session for the helpdesk after lunch, the daily note goes out at half past four,
[[+ step=6]]
and the steady-state lead reviews the day's tickets at five.
[[+ step=7]]
The daily note is short on purpose: what was checked,
[[+ step=8]]
what turned red, what was fixed and what is still open,
[[PH photo | id=X03 | text="A day in week one" | photo="Full-bleed: university campus buildings at dusk, no signage" | kw="university campus buildings; empty lecture hall" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="4:48.9-4:53.0 (4 s)"]]
so the service owner can read it in two minutes.

[[T05 migration_path | id=S18 | text="Week one" | brief="window screen, heading 'Week one': 07:45: Health check finds three HR feed rejects; Tickets: 85 in week one, 62 per cent how do I; Standing rule: Under 50 records, scripted, backed up" | items="07:45: Health check finds three HR feed rejects; Tickets: 85 in week one, 62 per cent how do I; Standing rule: Under 50 records, scripted, backed up" | pip=Ada | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | est="4:53.0-5:22.8 (30 s)"]]

**NARRATION:** Week one brought eighty-five tickets, and
[[+ step=2 | text="Tickets"]]
sixty-two per cent of them were how do I questions.
[[+ step=3]]
The knowledge base grew from twelve articles to twenty-seven, because every repeated question became an article the same day.
[[+ step=4]]
And on day three, the service owner agreed a standing rule:
[[+ step=5 | text="Standing rule"]]
data fixes under fifty records, with a tested script and a backup,
[[+ step=6]]
could be approved by the hypercare lead and reported at the next stand-up.

[[T15 challenger | id=S19 | text="Isn't a standing approval rule just loosening control?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="5:22.8-5:26.5 (4 s)"]]

**[SPANISH CHALLENGER]:** Isn't a standing approval rule just loosening control?

[[T03 pip | id=S20 | text="It's moving control to where the risk..." | main="answer keywords build beside the presenter" | keywords="Small fixes still need a script...; It just stops a three-record fix..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="5:26.5-5:38.5 (12 s)"]]

**NARRATION:** It's moving control to where the risk is.
Small fixes still need a script, a backup and a reconciliation,
[[+ step=2]]
and big ones still go to the service owner.
[[KT kinetic | id=X12 | text="A day in week one" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="5:38.5-5:43.5 (5 s)"]]
It just stops a three-record fix waiting a day for a signature.

---

## 6. Week two: group by cause

[[CW chapter_wipe | id=S21 | text="Chapter 6 - Week two: group by cause" | chapter=6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="5:43.5-5:44.1 (1 s)"]]

[[PH photo | id=S22 | text="Week two: group by cause" | photo="Full-bleed: team at a whiteboard, faces not identifiable" | kw="office team meeting table; whiteboard planning" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="5:44.1-5:58.5 (14 s)"]]

**NARRATION:** In week two, the team stopped treating tickets one at a time and grouped them by cause.
[[+ step=2]]
That changes the question from who is next in the queue to what is producing these tickets.

[[T04 architecture | id=S23 | text="Group tickets by cause" | brief="cards screen, heading 'Group tickets by cause': Slow searches: Unfiltered default query replaced by a saved query; Security: Nine leftover administrator accounts removed; Fewer tickets: 85 down to 51 a week" | items="Slow searches: Unfiltered default query replaced by a saved query; Security: Nine leftover administrator accounts removed; Fewer tickets: 85 down to 51 a week" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="5:58.5-6:28.3 (30 s)"]]

**NARRATION:** Slow task searches turned out to come from an unfiltered default query, and
[[+ step=2 | text="Slow searches"]]
a filtered saved query fixed them for everyone at once.
A security review found
[[+ step=3 | text="Security"]]
nine users with administrator rights left over from testing, and those rights were removed the same day.
[[+ step=4]]
Grouping also showed which how do I questions kept coming back,
[[+ step=5]]
so the drop-in sessions moved from general questions to the three tasks that caused most calls.

[[T07 comparison | id=S24 | text="Week one to week two" | brief="Upgraded v3.1 (built from the script facts): before/after table of the week-two causes and their fixes, ending on the ticket count" | columns="Week one; End of week two" | rows="Slow task searches: unfiltered default query / filtered saved query, fixed for everyone; Administrator rights: nine users left over from testing / removed the same day; Drop-in sessions: general questions / the three tasks that caused most calls; New tickets: 85 a week / 51 a week" | highlight="the 51 cell counts down from 85 and highlights in area colour on 'fifty-one a week'" | illustrative="Fictional organisation, synthetic figures" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | upgraded_v3.1=yes | est="6:28.3-6:34.5 (6 s)"]]

**NARRATION:** By the end of week two, new tickets were down to fifty-one a week.
[[KT kinetic | id=X11 | text="Week two: group by cause" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="6:34.5-6:39.1 (5 s)"]]
The fall came from removing causes, not from closing tickets faster.

---

## 7. The frequency unit problem

[[CW chapter_wipe | id=S25 | text="Chapter 7 - The frequency unit problem" | chapter=7 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="6:39.1-6:39.7 (1 s)"]]

[[T12 code | id=S26 | text="Same value, different unit" | brief="code2 screen, heading 'Same value, different unit': Old CAFM: Value 3, unit months, implied by schedule type; MRI Evolution: Value 3, unit defaulted to weeks; Result: 1,120 schedules wrong in one region" | items="Old CAFM: Value 3, unit months, implied by schedule type; MRI Evolution: Value 3, unit defaulted to weeks; Result: 1,120 schedules wrong in one region" | illustrative=true | motion="editor-style panel slides in; code types in; key lines highlight in sequence" | est="6:39.7-6:54.1 (14 s)"]]

**NARRATION:** Now the most instructive issue of the six weeks, because it passed every check before Go-Live.
[[+ step=2]]
In one region, planned maintenance wasn't generating properly.
The frequency field held the number three in both systems.
[[T07 comparison | id=X13 | text="Same number, different unit" | brief="Upgraded v3.1 (built from the script facts): side-by-side of one migrated schedule in both systems, then the blast radius" | columns="Old system; MRI Evolution" | rows="Frequency value: 3 / 3; Frequency unit: months, implied by the schedule type / weeks, the field default; Meaning: every three months / every three weeks; Schedules affected: none / 1,120, one region only; Why only one region: only that region used the schedule type with an implicit unit / -" | highlight="the two '3' cells match and glow green, then the unit row flashes red on 'defaulted to weeks'; 1,120 counter ticks up on 'eleven hundred and twenty'" | illustrative="Fictional organisation, synthetic figures" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | upgraded_v3.1=yes | est="6:54.1-7:16.1 (22 s)"]]
In the old system
[[+ step=4 | text="Old CAFM"]]
the unit was months, implied by the schedule type, but in MRI Evolution
[[+ step=5 | text="MRI Evolution"]]
the field defaulted to weeks.
Every three months became every three weeks.
That affected
[[+ step=6 | text="Result"]]
eleven hundred and twenty schedules, in one region only, because only that region used the schedule type where the unit
[[+ step=7]]
was implicit.

[[PH photo | id=S27 | text="The frequency unit problem" | photo="Full-bleed: laptop with a generic spreadsheet on screen, shallow focus" | kw="spreadsheet on laptop screen; data centre aisle" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="7:16.1-7:51.6 (36 s)"]]

**NARRATION:** Why did the cutover reconciliation miss it?
It counted schedules, and the count was right.
[[+ step=2]]
It didn't compare next-due dates.
[[+ step=3]]
A behaviour check would have taken each migrated schedule, compared its next-due date in the old system with the first
[[+ step=4]]
date generated in MRI Evolution, and flagged any difference of more than a few days.
[[+ step=5]]
The fix was one scripted correction for all eleven hundred
[[+ step=6]]
and twenty, tested on a copy, approved, and checked against the old system's next-due dates for a sample of fifty.

[[T15 challenger | id=S28 | text="So what's the lesson for the next migration?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="7:51.6-7:55.4 (4 s)"]]

**[FRENCH CHALLENGER]:** So what's the lesson for the next migration?

[[T03 pip | id=S29 | text="Reconcile behaviour, not just counts." | main="answer keywords build beside the presenter" | keywords="For planned maintenance, that means next-due...; For costs, it means open balances.; A count that matches only proves..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="7:55.4-8:03.2 (8 s)"]]

**NARRATION:** Reconcile behaviour, not just counts.
For planned maintenance, that means next-due dates.
For costs, it means open balances.
[[KT kinetic | id=X10 | text="The frequency unit problem" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="8:03.2-8:06.9 (4 s)"]]
A count that matches only proves the records arrived.

---

## 8. Weeks three and four: rehearse, then close

[[CW chapter_wipe | id=S30 | text="Close" | chapter=8 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="8:06.9-8:07.5 (1 s)"]]

[[T14 timeline | id=S31 | text="Month-end, rehearsed first" | brief="flow screen, heading 'Month-end, rehearsed first': Rehearsal: Week three, on month-to-date data; Findings: Missing site, double-counted cost lines; Real month-end: Three-way reconciliation; pack on working day three" | items="Rehearsal: Week three, on month-to-date data; Findings: Missing site, double-counted cost lines; Real month-end: Three-way reconciliation; pack on working day three" | motion="line draws (linear); milestones pop as named; now marker slides" | hold=1.5 | est="8:07.5-8:38.0 (30 s)"]]

**NARRATION:** Week three was
[[+ step=2 | text="Rehearsal"]]
the month-end rehearsal: the full Microsoft Power BI contract pack, run on month-to-date data.
It found two real problems.
[[+ step=3]]
A site was missing from the regional breakdown, and a cost measure
[[+ step=4 | text="Findings"]]
double-counted tasks with two cost lines.
Both were fixed and re-tested by Friday.
[[+ step=5]]
The team also rehearsed the three-way reconciliation itself, so that on the real day it would take an hour,
[[+ step=6]]
not a morning.

[[T15 challenger | id=S32 | text="Would they really have found those problems on the due date anyway?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="8:38.0-8:43.3 (5 s)"]]

**[SPANISH CHALLENGER]:** Would they really have found those problems on the due date anyway?

[[T03 pip | id=S33 | text="Yes, and with the customer waiting." | main="answer keywords build beside the presenter" | keywords="A rehearsal in week three gives...; Skip it, and you find them..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="8:43.3-9:12.7 (29 s)"]]

**NARRATION:** Yes, and with the customer waiting.
[[+ step=2]]
A rehearsal in week three gives you five working days to fix structural problems calmly.
[[+ step=3]]
Skip it, and you find them on working day three.

**NARRATION:** Week four was the real thing.
[[+ step=4]]
A final refresh ran after the overnight extract, the data health panel was green,
[[+ step=5]]
and the team reconciled task counts and costs three ways,
across MRI Evolution, Microsoft Power BI and finance.
[[KT kinetic | id=X09 | text="Close" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="9:12.7-9:16.0 (3 s)"]]
One late purchase order explained the only difference.
[[PH photo | id=S34 | text="Rehearse, then close" | photo="Full-bleed: high-rise residential block exterior, looking up, no signage" | kw="high-rise residential building exterior; apartment tower" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="9:16.0-9:20.6 (5 s)"]]
The contract pack went out on working day three, as planned.

---

## 9. Weeks five and six: handover and exit

[[CW chapter_wipe | id=S35 | text="Chapter 9 - Handover and exit" | chapter=9 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="9:20.6-9:21.2 (1 s)"]]

[[T04 architecture | id=S36 | text="Six weeks of synthetic metrics" | brief="window screen, heading 'Six weeks of synthetic metrics': New tickets: 85, 51, 32, 24, 14, 9 a week; Level one: Resolution 48 to 70 per cent; Exit evidence: 41 articles and 3 runbooks accepted" | items="New tickets: 85, 51, 32, 24, 14, 9 a week; Level one: Resolution 48 to 70 per cent; Exit evidence: 41 articles and 3 runbooks accepted" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="9:21.2-9:52.2 (31 s)"]]

**NARRATION:** From week five, the steady-state team handled every new ticket under supervision, and ran the health check themselves.
[[+ step=2]]
They reviewed the runbooks and rewrote two sections in their own words.
The numbers tell the story.
[[+ step=3]]
New tickets fell from eighty-five in week one to fifty-one, then thirty-two, twenty-four, fourteen and
[[+ step=4 | text="New tickets"]]
finally nine a week.
Level one resolution rose
[[+ step=5 | text="Level one"]]
from forty-eight to seventy per cent, and interface errors fell from forty a day to two.

[[T08 metric | id=S37 | text="10 working days" | brief="Counter for the figure spoken in the narration: '10 working days' (At the exit meeting on the Thursday of week six, each criterion was assessed with evidence.)" | keywords="The last priority two incident had...; Interface errors had been under tolerance...; Month-end was issued and reconciled.; And the steady-state lead had signed..." | illustrative=true | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="9:52.2-9:59.2 (7 s)"]]

**NARRATION:** At the exit meeting on the Thursday of week six, each criterion was assessed with evidence.
[[PH photo | id=X04 | text="Handover and exit" | photo="Full-bleed: service desk with headsets and monitors, faces not identifiable" | kw="service desk headset office; IT support desk" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="9:59.2-10:03.7 (5 s)"]]
The last priority two incident had closed ten working days earlier.
[[T08 metric | id=X05 | brief="previous visual returns and continues building" | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="10:03.7-10:15.3 (12 s)"]]
Interface errors had been under tolerance for two weeks.
Month-end was issued and reconciled.
[[+ step=4]]
And the steady-state lead had signed acceptance of forty-one knowledge articles and three runbooks.

[[T15 challenger | id=S38 | text="And does anything still open just carry on?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="10:15.3-10:19.0 (4 s)"]]

**[FRENCH CHALLENGER]:** And does anything still open just carry on?

[[T03 pip | id=S39 | text="It carries on only if it has..." | main="answer keywords build beside the presenter" | keywords="Every open issue was fixed, accepted...; A known issue without an owner..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="10:19.0-10:37.2 (18 s)"]]

**NARRATION:** It carries on only if it has an owner.
[[+ step=2]]
Every open issue was fixed, accepted with a workaround and an owner, or transferred with notes.
[[+ step=3]]
A known issue without an owner and a review date is just a problem that's been forgotten politely.

---

## 10. Six lessons, each with an owner

[[CW chapter_wipe | id=S40 | text="Chapter 10 - Six lessons" | chapter=10 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="10:37.2-10:37.8 (1 s)"]]

[[PH photo | id=S41 | text="Six lessons" | photo="Full-bleed: close-up of a fire door closer on a plain fire door" | kw="fire door closer detail; fire extinguisher on wall" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="10:37.8-10:49.8 (12 s)"]]

**NARRATION:** Ahead of the exit, the team drafted the lessons for a one-hour review on the final Friday.
[[+ step=2]]
There were six lessons, each with an owner and a destination.

[[T13 checklist | id=S42 | text="Six lessons" | brief="check screen, heading 'Six lessons': Behaviour: Reconcile next-due dates, not just counts; Approvals and accounts: Standing rule early; service accounts at cutover; Design and rehearsal: Interface field limits; month-end rehearsal; Security: Remove test administrator rights before Go-Live" | items="Behaviour: Reconcile next-due dates, not just counts; Approvals and accounts: Standing rule early; service accounts at cutover; Design and rehearsal: Interface field limits; month-end rehearsal; Security: Remove test administrator rights before Go-Live" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="10:49.8-11:24.0 (34 s)"]]

**NARRATION:** The first is
[[+ step=2 | text="Behaviour"]]
to reconcile behaviour, such as next-due dates, and put that into the migration checklist.
[[+ step=3]]
The second is to agree the standing approval rule for small data fixes before Go-Live, not on day three.
[[+ step=4]]
The third is to move datasets and scheduled jobs to
[[+ step=5 | text="Approvals and accounts"]]
monitored service accounts at cutover, so that no refresh failure lands in an unread mailbox.
[[+ step=6]]
The fourth is to ask interface partners for their field limits during design.
The fifth is to
[[+ step=7 | text="Design and rehearsal"]]
[[T14 timeline | id=S43 | text="Where each lesson lands" | brief="Upgraded v3.1 (built from the script facts): hypercare timeline placing the six lessons at the moment each one acts" | milestones="Design: ask interface partners for field limits; Before Go-Live: agree the standing approval rule for small data fixes; Before Go-Live: remove administrator rights left over from testing; Cutover: datasets and scheduled jobs on monitored service accounts; Cutover checklist: reconcile behaviour such as next-due dates; Week 3: rehearse month-end on month-to-date data" | highlight="now marker slides to Week 3 on 'rehearse month-end'; then jumps back to 'Before Go-Live' on 'And the sixth'" | motion="line draws (linear); milestones pop as named; now marker slides" | upgraded_v3.1=yes | est="11:24.0-11:29.4 (5 s)"]]
rehearse month-end on month-to-date data in week three.
And the sixth is to
[[KT kinetic | id=X07 | text="Six lessons" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="11:29.4-11:34.8 (5 s)"]]
remove administrator rights left over from testing before Go-Live, not in week two.

[[T14 timeline | id=X08 | brief="previous visual returns and continues building" | motion="line draws (linear); milestones pop as named; now marker slides" | est="11:34.8-11:42.2 (7 s)"]]
**NARRATION:** Each lesson went into a template, so the next Go-Live starts with it rather than rediscovering it.

---

## 11. Adapting the template and close

[[CW chapter_wipe | id=S44 | text="Close" | chapter=11 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="11:42.2-11:42.8 (1 s)"]]

[[T08 metric | id=S45 | text="35 schools" | brief="Counter for the figure spoken in the narration: '35 schools' (The template adapts to the business.)" | keywords="A synthetic data centre operator moving...; A trust of thirty-five schools treated...; And a leisure resort moved its...; The lesson in each case is..." | illustrative=true | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="11:42.8-12:21.7 (39 s)"]]

**NARRATION:** The template adapts to the business.
[[+ step=2]]
A synthetic data centre operator moving from IBM Maximo 7.6.1.2 on ORACLE to Maximo Application Suite 9.2 on DB2 added
[[+ step=3]]
a check for approvals stuck on critical plant.
[[+ step=4]]
A trust of thirty-five schools treated the first week of term, not the Go-Live date, as week one.
[[+ step=5]]
And a leisure resort moved its health check to six in the morning,
[[+ step=6]]
because ride inspections had to sync before the gates opened.
[[+ step=7]]
The lesson in each case is to know the business's own clock, and make the plan follow it.

[[T04 architecture | id=S46 | text="Three takeaways" | brief="cards screen, heading 'Three takeaways': Exit criteria: Signed before Go-Live; Staffing: Staff to the risk, not flat; Reconcile: Behaviour, not just counts" | items="Exit criteria: Signed before Go-Live; Staffing: Staff to the risk, not flat; Reconcile: Behaviour, not just counts" | pip=Ada | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="12:21.7-12:37.8 (16 s)"]]

**NARRATION:** To sum up,
[[+ step=2 | text="Exit criteria"]]
sign the exit criteria before Go-Live,
[[+ step=3 | text="Staffing"]]
staff to the risk, and
[[+ step=4 | text="Reconcile"]]
reconcile behaviour, not just counts.
This closes the Support and Hypercare series.
[[+ step=5]]
The article on the topic page at scaitechs.com has the full detail,
[[KT kinetic | id=X06 | text="Close" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="12:37.8-12:42.4 (5 s)"]]
including the day-in-week-one timeline, the approval table and the exit pack.

[[PH photo | id=S47 | text="Adapt, then close" | photo="Full-bleed: abstract network of lights, slow drift" | kw="abstract network lights; circuit board macro" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="12:42.4-12:46.5 (4 s)"]]

**NARRATION:** This video is general information only, not professional advice.
[[EC end_card | id=S99 | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | brief="End card (house style), added by peer review P2: the closing disclaimer had been spoken over a chapter photo with stray build steps and no end card" | disclaimer="General information only, not professional advice. Examples are synthetic. SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice. SCAITECHS LTD is not affiliated with MRI Software." | ai_notice="Ada is an AI-generated presenter. The voice is synthetic." | beats=1.5;3.0;4.5 | motion="end card elements slide in staggered; disclaimer and AI-presenter label" | upgraded_p2=yes | est="12:46.5-12:58.5 (12 s)"]]
SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice.
[[+ step=2]]
All companies, people, sites and figures in the examples are synthetic.
The presenter and the voice are AI-generated.



## Self-check against Visual Standard v3 (generated by j09_validate.py)

| # | Rule (Visual Standard v3, long format) | Required | This file | Result |
|---|---|---|---|---|
| 1 | Narration identical to source (turns, order, words) | 0 differences | 34/34 turns, 0 differences | PASS |
| 2 | Speaker labels use presenter / [FRENCH or SPANISH CHALLENGER] | 0 | 0 legacy labels | PASS |
| 3 | Runtime (long 10 to 14.5 min) | 10:00 to 14:30 | 12:58.5 | PASS |
| 4 | Max seconds with no visual change | <= 12 s | 8.9 s (at 1:09.5) | PASS |
| 5 | Max static seconds in first 30 s | <= 4 s | 3.7 s | PASS |
| 6 | Hook: first visual + spoken line within 5 s | T01 at 0 s, speech < 5 s | T01 at 0.0 s; speech at 0.0 s | PASS |
| 7 | Title slide within 5 to 8 s of start, max 4 s | start <= 8 s, <= 4 s | 0:02.5 2.9 s | PASS |
| 8 | Animated diagrams that build (T04, T05, T10) | >= 4 | 7 | PASS |
| 9 | Animated charts or counters (T08, T09) | >= 3 | 3 | PASS |
| 10 | Photos or B-roll (licence-safe) | >= 6 | 14 | PASS |
| 11 | Code / SQL highlight panels (T12) | >= 2 (technical topics) | 1 (N/A: non-code topic, source has no code/SQL on screen; none invented) | PASS |
| 12 | Comparison tables or matrices (T06, T07) | >= 2 | 2 | PASS |
| 13 | Timeline or process animations (T14) | >= 1 | 4 | PASS |
| 14 | Kinetic typography key points (KT) | >= 6 | 6 | PASS |
| 15 | Picture-in-picture presenter moments | >= 3 | 8 | PASS |
| 16 | Challenger question cards (T15) | >= 2 | 5 | PASS |
| 17 | Distinct layout templates (T01-T15) | >= 8 | 11 (T01, T02, T03, T04, T05, T07, T08, T12, T13, T14, T15) | PASS |
| 18 | Same template twice in a row (chapter wipes ignored) | 0 | 0 | PASS |
| 19 | Largest template share of runtime | < 25% | T04 19.7% | PASS |
| 20 | Visual changes per minute (worst minute) | >= 6 | 11 (average 13) | PASS |
| 21 | Max gap between pattern interrupts | <= 75 s | 52 s | PASS |
| 22 | Every scene on screen at least 1.5 s (no zero-length scenes) | 0 | 0 short | PASS |
| 23 | Kinetic typography scenes max 6 s | 0 | 0 over | PASS |
| 24 | Kinetic typography max 6 words on screen | 0 | 0 over | PASS |
| 25 | Full-bleed photo / B-roll per chapter (close excluded) | every content chapter | 9/9 chapters | PASS |
| 26 | Lint: product names in full, DB names in capitals | clean | clean | PASS |
| 27 | Lint: no retired names or unapproved challenger names | none | none | PASS |

Overall: **PASS** (27/27). Estimated runtime 12:58.5 (145 words a minute plus reading holds; the factory's word timestamps replace these estimates). Scenes: 60. Template share of runtime: PH 20.0%, T04 19.7%, T03 11.4%, T13 9.6%, T14 9.1%, T08 7.4%, T05 6.6%, T07 3.6%, KT 3.4%, T02 3.0%, T15 2.8%, T12 1.9%, CW 0.8%, TS 0.5%, T01 0.3%.

### Open points for this file
- Ada slide-narration voice: open decision (Flavio). Ada on camera = HeyGen Antonia, never cloned.
- Challenger names not approved: [FRENCH CHALLENGER] / [SPANISH CHALLENGER], provisional voices Gemini Puck / Leda.
- v3.1 upgrade: 3 of 3 former "Derived from narration" scenes now carry concrete visuals (upgraded_v3.1=yes). Gemini visual-check requests queued earlier were built on v3.0: re-queue for v3.1. The Gemini visual rubric and the Claude frame check still apply before render.

### Peer review P2 (21 Dec 2026)
- Re-validated after peer-review fixes: 27/27 PASS (j09_validate.py, presenter Ada). Changes: narration aligned word for word with the new script version; spoken episode number removed (episode five / episode two) - house rule, no episode numbers in public content; Go-Live capitalised where used as a noun; end card (EC) scene added for the closing disclaimer, with the MRI non-affiliation line; stray build steps over the closing photo removed; opening build step moved to keep the first 30 s under 4 s static; est timings re-stamped; j09_validate.py presenter Ada 27/27 PASS
