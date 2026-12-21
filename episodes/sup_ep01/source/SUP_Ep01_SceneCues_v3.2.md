---
clearance: public
title: SUP_Ep01 scene-cue script v3.2 (Visual Standard v3)
source: SUP_Ep01_Script_v2.1.md (new version, Drive id in INDEX_PeerReview_Ada_SUP_BSAD_NT_v1.0.md), narration identical to that script word for word
standard: SCAITECHS Video Visual Standard v3.0 (Google Doc 1BIXWjKjfh6n6vQV9igEocVCNI_J-6vxtkxPTyZ2a8DI)
job: J09, 20 Dec 2026; v3.1 upgrade 21 Dec 2026 (day-run worker D5)
upgrade: "v3.1 replaces every scene marked Derived from narration with a concrete visual (diagram, comparison, payload table, code or config window, timeline, checklist) built only from facts in the source script; upgraded scenes carry upgraded_v3.1=yes. Narration unchanged word for word. v3.0 is kept unchanged."
method: "Automated cue pre-pass (Claude, rule-based on the catalogue trigger column, Standard 3.2 'auto-cueing'), validated by j09_validate.py. Stored as a new version; the source script is not changed. The Gemini visual rubric and Claude frame check still apply before render."
version: v3.2
supersedes: SUP_Ep01_SceneCues_v3.1.md | 1llxvdUcBLI5fyJzpZ2u7bTpPVxJwJuxk
date: 2026-12-21
changes_p2: "narration aligned word for word with the new script version | spoken episode number removed (Episode one) - house rule, no episode numbers in public content | series banner and end-card pointers: episode numbers removed | end card: MRI non-affiliation line added | est timings re-stamped; j09_validate.py presenter Ada 27/27 PASS"
---

# What Good Level 1 to Level 3 Support Looks Like

**Episode:** SUP_Ep01. **Source format:** v2 (NARRATION / ADA / CHALLENGER lines with ON SCREEN briefs).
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

## 0. Title and series banner

[[T01 hook_burst | id=S01 | text="One symptom, five causes" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | sfx=whoosh | broll="Full-bleed B-roll: service desk with headsets and monitors, faces not identifiable" | kw="service desk headset office; IT support desk" | src="Pexels or Pixabay video" | motion="full-bleed B-roll with Ken Burns from frame 1; kinetic headline punches in word by word; icon pop" | est="0:00.0-0:01.6 (2 s)"]]

**NARRATION:** Support and Hypercare.
[[TS title_slide | id=S02 | text="What Good Level 1 to Level 3 Support Looks Like" | brief="House-style title slide. Series banner: 'Support and Hypercare'. Title: 'What Good Level 1 to Level 3 Support Looks Like'. Board in the London room shows the SCAITECHS logo and the topic title." | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | motion="house-style title slide; elements slide in staggered 0.1 s" | est="0:01.6-0:04.1 (2 s)"]]
Today: what good level one to
[[KT kinetic | id=S03 | text="One symptom, five causes" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | motion="words punch in and stack; area-colour underline sweep" | est="0:04.1-0:09.9 (6 s)"]]
level three support looks like, for IBM Maximo, Maximo Application Suite and MRI Evolution.

---

## 1. One symptom, five causes

[[CW chapter_wipe | id=S04 | text="Chapter 1 - One symptom, five causes" | chapter=1 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="0:09.9-0:10.5 (1 s)"]]

[[T02 presenter | id=S05 | text="I'm Ada, an AI-generated presenter." | slot=[ADA ON SCREEN] | layout=split with photo | staging="Ada standing by the window of the meeting room, tablet in hand; camera moves from mid shot to close-up; AI presenter label in the corner." | lower_third="Ada, AI presenter, SCAITECHS Academy + AI-presenter label (4 s)" | photo="Right half: abstract network of lights, slow drift" | kw="abstract network lights; circuit board macro" | src="Pexels, Pixabay or Unsplash" | keywords="Most organisations running Maximo or MRI...; A service desk, an application team...; And yet the same complaints come..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | est="0:10.5-0:34.1 (24 s)"]]

**ADA:** I'm Ada, an AI-generated presenter.
[[+ step=2]]
Most organisations running Maximo or MRI Evolution have three
[[+ step=3]]
levels of support on paper.
[[+ step=4]]
A service desk, an application team,
[[+ step=5]]
and specialists for the hard problems.
[[+ step=6]]
And yet the same complaints come back:
[[+ step=7]]
tickets bouncing between teams, fixes that cure the symptom
[[+ step=8]]
but not the cause, and nobody who sees the
[[PH photo | id=X01 | text="One symptom, five causes" | photo="Full-bleed: empty hospital corridor, soft light, no people, no signage" | kw="empty hospital corridor; hospital plant room" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | hold=0.8 | est="0:34.1-0:35.7 (2 s)"]]
whole picture.

[[T04 architecture | id=S06 | text="Report logic" | brief="One report tile with a wrong percentage in the centre. Five arrows fan out to five boxes: 'Report logic', 'Workflow stopped closing jobs', 'Interface rejected a batch', 'Load created duplicates', 'Security change'." | items="Report logic; Workflow stopped closing jobs; Interface rejected a batch; Load created duplicates; Security change" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | pip=Ada | est="0:35.7-1:10.9 (35 s)"]]

**NARRATION:** Here's why.
These platforms sit in the middle of a web of processes:
[[+ step=2 | text="Workflow stopped closing jobs"]]
helpdesk, planned maintenance, stores, finance, mobile working and reporting.
[[+ step=3 | text="Interface rejected a batch"]]
Take one symptom: the completion rate on the monthly report is wrong.
It could be the report.
[[+ step=4 | text="Load created duplicates"]]
It could be a workflow that stopped closing jobs, an interface that rejected a batch overnight,
[[+ step=5 | text="Security change"]]
a data load that duplicated locations, or a security change that hides records from some users.
[[+ step=6]]
Five causes, one symptom, and five different teams who might own the fix.

[[T15 challenger | id=S07 | text="So whose job is it to work out which one?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="1:10.9-1:15.4 (5 s)"]]

**[FRENCH CHALLENGER]:** So whose job is it to work out which one?

[[T02 presenter | id=S08 | text="Everyone's, in order." | slot=[ADA ON SCREEN] | layout=full frame | keywords="Good support is a chain of...; Let's walk the chain." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="1:15.4-1:25.3 (10 s)"]]

**ADA:** Everyone's, in order.
Good support is a chain of habits that gets from the symptom to the cause quickly.
[[+ step=2]]
Let's walk the chain.

---

## 2. Level 1: triage that saves time

[[CW chapter_wipe | id=S09 | text="Chapter 2 - Level 1: triage that saves time" | chapter=2 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="1:25.3-1:25.9 (1 s)"]]

[[T13 checklist | id=S10 | text="Level 1" | brief="Chapter bar 'Level 1'. Four cards build one by one: 'Impact', 'Evidence', 'Resolve from knowledge', 'Route as a case file'." | items="Level 1; Impact; Evidence; Resolve from knowledge; Route as a case file" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="1:25.9-1:32.8 (7 s)"]]

**NARRATION:** Level one is where the quality of the whole service is decided.
[[T08 metric | id=X13 | text="10 minutes" | brief="Counter for the figure spoken here: '10 minutes' (Everything that happens later depends on what was captured in the first ten minutes.)" | illustrative=true | sfx=tick | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="1:32.8-1:38.6 (6 s)"]]
Everything that happens later depends on what was captured in the first ten minutes.
[[T13 checklist | id=X14 | brief="previous visual returns and continues building" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | est="1:38.6-1:57.6 (19 s)"]]
A good level one does four things.

**NARRATION:** First, it captures impact, not just description.
[[+ step=4 | text="Resolve from knowledge"]]
"Reports are wrong" is a description.
"The monthly contract report for two regions shows zero completed jobs since Tuesday,
[[+ step=5 | text="Route as a case file"]]
and it's due to the customer on Friday" is an impact statement.
[[T08 metric | id=X10 | text="3 questions" | brief="Counter for the figure spoken here: '3 questions' (Three questions get you there every time: who is affected)" | illustrative=true | sfx=tick | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="1:57.6-2:01.7 (4 s)"]]
Three questions get you there every time: who is affected,
[[T13 checklist | id=X11 | brief="previous visual returns and continues building" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | est="2:01.7-2:05.9 (4 s)"]]
what can't they do, and by when does it matter?

[[PH photo | id=S11 | text="Level 1: triage that saves time" | photo="Full-bleed: clipboard with a blank inspection checklist on a plant-room surface" | kw="clipboard inspection checklist; building inspection" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="2:05.9-2:17.0 (11 s)"]]

**NARRATION:** Second, it collects evidence the first time.
[[+ step=2]]
Record numbers, the exact error copied as text, the time, the site, the user's role, and what changed recently.

[[T07 comparison | id=S12 | text="Weak" | brief="Side-by-side ticket comparison. Left, red header 'Weak': 'Maximo not working', forwarded email chain, priority 'urgent'. Right, green header 'Strong': 'PM work orders not generated for Site 04 since Monday', impact, three PM numbers, cron task history, recent change reference, priority P2 with reason." | items="Weak; Maximo not working; urgent; Strong; PM work orders not generated for Site 04 since Monday" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | hold=1.5 | est="2:17.0-2:42.9 (26 s)"]]

**NARRATION:** Third, it resolves what it can, from a knowledge base kept up to date by the people who solve the
[[+ step=2 | text="Maximo not working"]]
problems.
And a simple rule: if the same question reaches level three twice, the knowledge base has a gap.
[[+ step=3 | text="urgent"]]
Fourth, it routes the ticket as a case file that another analyst can pick up without phoning the user.

[[T15 challenger | id=S13 | text="Isn't that a lot to ask of a service desk on a..." | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="2:42.9-2:49.1 (6 s)"]]

**[SPANISH CHALLENGER]:** Isn't that a lot to ask of a service desk on a busy morning?

[[T02 presenter | id=S14 | text="It's about eight more minutes per..." | slot=[ADA ON SCREEN] | layout=full frame | keywords="Look at the two tickets on...; The strong one probably saves two..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="2:49.1-2:55.3 (6 s)"]]

**ADA:** It's about eight more minutes per ticket.
Look at the two tickets on screen.
[[T08 metric | id=X12 | text="2 days" | brief="Counter for the figure spoken here: '2 days' (The strong one probably saves two days of back and forth.)" | illustrative=true | sfx=tick | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="2:55.3-2:59.9 (5 s)"]]
The strong one probably saves two days of back and forth.

---

## 3. Level 2: reproduce, then fix

[[CW chapter_wipe | id=S15 | text="Chapter 3 - Level 2: reproduce, then fix" | chapter=3 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="2:59.9-3:00.5 (1 s)"]]

[[T13 checklist | id=S16 | text="Level 2" | brief="Chapter bar 'Level 2'. Three habit cards: 'Reproduce before you change', 'Supported functions first', 'Know when to escalate'." | items="Level 2; Reproduce before you change; Supported functions first; Know when to escalate" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="3:00.5-3:39.6 (39 s)"]]

**NARRATION:** Level two is where people who understand how the application behaves take over.
[[+ step=2 | text="Reproduce before you change"]]
In Maximo, that's workflow, escalations, security groups, cron tasks and preventive maintenance generation.
[[+ step=3 | text="Supported functions first"]]
In MRI Evolution, it's helpdesk and task flows, contracts and sites, schedules and service levels.

[[+ step=4 | text="Know when to escalate"]]
**NARRATION:** Good level two has three habits.
Reproduce before you change.
[[+ step=5]]
A change made in production "to see if it helps" is how one ticket becomes three.
[[+ step=6]]
If you can't reproduce it in test, that's evidence too:
[[+ step=7]]
it points to production-only data, to timing, or to one user's settings.

[[PH photo | id=S17 | text="Level 2: reproduce, then fix" | photo="Full-bleed: railway tracks at dusk, no logos" | kw="railway tracks at dusk; bus depot" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="3:39.6-3:53.3 (14 s)"]]

**NARRATION:** Then fix through supported functions first: the screens and configuration tools,
[[+ step=2]]
which respect business rules and leave an audit trail.
[[+ step=3]]
Direct database updates are the exception, and they belong to level three.

[[T13 checklist | id=S18 | text="Data created by an automated process" | brief="Escalation trigger list: 'Data created by an automated process', 'Number of records unknown', 'Fix needs a database or code change', 'Crosses a system boundary', 'Over the agreed time without a cause'." | items="Data created by an automated process; Number of records unknown; Fix needs a database or code change; Crosses a system boundary; Over the agreed time without a cause" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="3:53.3-4:11.7 (18 s)"]]

**NARRATION:** And know when to escalate.
Holding a ticket at level two too long is one of the most common
[[+ step=2 | text="Number of records unknown"]]
and expensive mistakes in this field.
Agree the triggers in advance.
[[+ step=3 | text="Fix needs a database or code change"]]
If the data came from a load or an interface,
[[T04 architecture | id=X16 | text="Escalation triggers, agreed in advance" | brief="Upgraded v3.1 (built from the script facts): routing diagram: a level-two ticket passes three trigger gates; any 'yes' sends it to level three" | nodes="Ticket at level two; Gate: data came from a load or an interface?; Gate: nobody knows how many records are affected?; Gate: the fix needs a script?; Level three; Stay at level two (supported functions)" | edges="Ticket at level two -> Gate: data came from a load or an interface? -> Gate: nobody knows how many records are affected? -> Gate: the fix needs a script? -> Stay at level two (supported functions); each gate -> Level three (labelled 'yes')" | highlight="each gate's 'yes' connector to Level three glows as named; on 'it goes up' the ticket token travels to Level three" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | upgraded_v3.1=yes | est="4:11.7-4:19.2 (7 s)"]]
if nobody knows how many records are affected, or if the fix needs a script,
it goes up.

[[T15 challenger | id=S19 | text="What if our test environment is months behind production?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="4:19.2-4:23.3 (4 s)"]]

**[FRENCH CHALLENGER]:** What if our test environment is months behind production?

[[T02 presenter | id=S20 | text="Then that's your first improvement action." | slot=[ADA ON SCREEN] | layout=full frame | keywords="Without a recent copy of production...; Agree a refresh cycle with the..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="4:23.3-4:30.7 (7 s)"]]

**ADA:** Then that's your first improvement action.
Without a recent copy of production, level two can't reproduce faults,
[[T04 architecture | id=X15 | text="Agree a refresh cycle" | brief="Upgraded v3.1 (built from the script facts): environment diagram: production copied to test on an agreed cycle so level two can reproduce; the stale path leads to guessing on live" | nodes="Production; Agreed refresh cycle (owner: infrastructure team); Test environment (recent copy); Level two reproduces the fault; Fix through supported functions; Stale test (months behind); Guess made on the live system" | edges="Production -> Agreed refresh cycle -> Test environment (recent copy) -> Level two reproduces the fault -> Fix through supported functions; Stale test (months behind) -x Level two reproduces the fault; Stale test (months behind) -> Guess made on the live system" | highlight="the stale path draws first in red on 'every fix becomes a guess'; then the refresh cycle node draws with a calendar icon on 'Agree a refresh cycle'" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | upgraded_v3.1=yes | est="4:30.7-4:40.2 (10 s)"]]
and every fix becomes a guess made on the live system.
[[+ step=3]]
Agree a refresh cycle with the infrastructure team and stick to it.

---

## 4. Level 3: root causes

[[CW chapter_wipe | id=S21 | text="Chapter 4 - Level 3: root causes" | chapter=4 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="4:40.2-4:40.8 (1 s)"]]

[[T02 presenter | id=S22 | text="Level three is where root causes..." | slot=[ADA ON SCREEN] | layout=full frame | staging="Ada seated at the meeting table; board behind her shows three icons: plug, database cylinder, bar chart." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="4:40.8-4:49.1 (8 s)"]]

**ADA:** Level three is where root causes are found, and they cluster in three places: integration, the database and reporting.

[[PH photo | id=S23 | text="Level 3: root causes" | photo="Full-bleed: maintenance technician using a tablet beside plant equipment, face not shown" | kw="engineer with tablet; maintenance technician tablet" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="4:49.1-5:05.6 (17 s)"]]

**NARRATION:** Integration first.
Interfaces move work, assets, people and costs to and from finance, HR, stores and mobile systems.
[[+ step=2]]
Level three must know how to reprocess safely, without posting a cost twice
[[+ step=3]]
or sending a job to a contractor twice.

[[T04 architecture | id=S24 | text="Sequential queue" | brief="Animated diagram, Maximo blue. Top lane 'Sequential queue': messages in a row, one turns red, all behind it stop. Bottom lane 'Continuous queue (inbound)': one red message, the others keep flowing. Caption: 'Source: IBM Documentation, queue-based error management, Maximo 7.6.1.2.'" | items="Sequential queue; Continuous queue (inbound); Source: IBM Documentation, queue-based error management, Maximo 7.6.1.2." | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="5:05.6-5:30.4 (25 s)"]]

**NARRATION:** Here's a Maximo example.
On a sequential queue, one failed message holds up everything behind it.
[[+ step=2 | text="Continuous queue (inbound)"]]
On a continuous inbound queue, processing carries on and errors pile up side by side.
[[+ step=3 | text="Source: IBM Documentation, queue-based error management, Maximo 7.6.1.2."]]
Either way, the failures land in the Message Reprocessing application.
[[+ step=4]]
Someone who deletes a "stuck" message to unblock a queue may have just thrown away a cost posting.

[[T03 pip | id=S25 | text="Trace, measure, correct" | brief="Upgraded v3.1 (built from the script facts): beside the presenter, a synthetic Maximo audit table shows how level three traces a bad record back to the process that created it" | main="three-step strip across the top: Trace origin / Measure spread / Controlled correction. Below, audit payload table (electronic auditing switched on for ASSET.STATUS). Columns: ASSETNUM / Attribute / Old value / New value / Changed by / Audit timestamp. Rows: PMP-1001 / STATUS / OPERATING / DECOMMISSIONED / MXINTADM (interface) / 03-Mar 02:14; PMP-1002 / STATUS / OPERATING / DECOMMISSIONED / MXINTADM (interface) / 03-Mar 02:14; PMP-1003 / STATUS / OPERATING / DECOMMISSIONED / MXINTADM (interface) / 03-Mar 02:15. Counter under the table: records affected, ticks up row by row" | highlight="on 'traces a bad record back' the Changed by column glows; on 'measures how far it spread' the counter ticks; on 'controlled correction' a tick appears on step 3" | illustrative="Synthetic audit data" | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | upgraded_v3.1=yes | est="5:30.4-5:52.4 (22 s)"]]

**NARRATION:** The database is next.
Level three traces a bad record back to the process that created it,
[[+ step=2]]
measures how far it spread, and writes a controlled correction.
Audit data is gold here.
[[+ step=3]]
In Maximo you can switch on electronic auditing per object
[[+ step=4]]
and attribute, and Bruno Portaluri's blog has a clear walk-through.

[[T14 timeline | id=S26 | text="When a report quietly goes stale" | brief="Upgraded v3.1 (built from the script facts): timeline of a scheduled refresh that fails repeatedly and is switched off, with the five suspects for a wrong figure listed above it" | milestones="Suspects strip: query, relationship, parameter, lookup, refresh; Refresh fails; Refresh fails again; Repeated failures: Microsoft Power BI switches the scheduled refresh off and emails the owner; Mailbox unread; Report keeps showing old data (last refreshed date frozen)" | highlight="on 'a refresh' the fifth suspect lights; failure milestones pop red; the now marker keeps moving while the 'last refreshed' stamp stays frozen" | illustrative="Synthetic dates" | motion="line draws (linear); milestones pop as named; now marker slides" | upgraded_v3.1=yes | est="5:52.4-6:12.2 (20 s)"]]

**NARRATION:** Then reporting.
A wrong figure might be the query, a relationship, a parameter, a lookup or a refresh.
[[+ step=2]]
And note this: Microsoft Power BI switches off a scheduled refresh after repeated failures and emails the owner.
[[+ step=3]]
If nobody reads that mailbox, the report quietly shows old data.

[[T15 challenger | id=S27 | text="And when the fix is done, the ticket's closed?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="6:12.2-6:16.3 (4 s)"]]

**[SPANISH CHALLENGER]:** And when the fix is done, the ticket's closed?

[[T02 presenter | id=S28 | text="Not quite." | slot=[ADA ON SCREEN] | layout=full frame | keywords="Good level three always ends with...; That note is what turns support..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="6:16.3-6:25.4 (9 s)"]]

**ADA:** Not quite.
[[+ step=2]]
Good level three always ends with two outputs: the fix, and a short root cause note with a recommendation.
[[KT kinetic | id=X09 | text="Level 3: root causes" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="6:25.4-6:30.8 (5 s)"]]
That note is what turns support from a cost into an improvement programme.

---

## 5. Priorities and handovers

[[CW chapter_wipe | id=S29 | text="Chapter 5 - Priorities and handovers" | chapter=5 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="6:30.8-6:31.4 (1 s)"]]

[[T07 comparison | id=S30 | text="No work reaching field engineers" | brief="Priority table builds row by row. P1: 'No work reaching field engineers'. P2: 'Month-end report wrong on its due date'. P3: 'One report column wrong, workaround'. P4: 'Cosmetic, questions, enhancements'. Footnote: 'Targets illustrative. Agree your own.'" | items="No work reaching field engineers; Month-end report wrong on its due date; One report column wrong, workaround; Cosmetic, questions, enhancements; Targets illustrative. Agree your own." | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | hold=1.5 | est="6:31.4-6:55.2 (24 s)"]]

**NARRATION:** Priorities should be tied to business impact, with examples everyone recognises.
[[+ step=2 | text="Month-end report wrong on its due date"]]
P one, critical: production down, or no work reaching field engineers.
[[+ step=3 | text="One report column wrong, workaround"]]
P two, high: a key deliverable failing on its due date, like the month-end report.
[[+ step=4 | text="Cosmetic, questions, enhancements"]]
P three, medium: limited impact, with a workaround.
P four, low: cosmetic faults, questions and enhancements.

[[PH photo | id=S31 | text="Priorities and handovers" | photo="Full-bleed: construction site with crane at dusk, no logos" | kw="construction site crane; building handover" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="6:55.2-7:11.8 (17 s)"]]

**NARRATION:** Two rules make this work.
[[+ step=2]]
A priority can change as the impact becomes clear, and the reason is written on the ticket.
[[+ step=3]]
And the word "urgent" from a user isn't a priority.
It's a request to check the definitions.

[[T13 checklist | id=S32 | text="Known" | brief="Handover note template with five fields lighting up: 'Known', 'Ruled out', 'Hypothesis', 'Need from you', 'User told'." | items="Known; Ruled out; Hypothesis; Need from you; User told" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="7:11.8-7:22.4 (11 s)"]]

**NARRATION:** Handovers are the weakest point in most support models.
[[+ step=2 | text="Ruled out"]]
Fix them with one ticket reference for the life of the issue,
[[KT kinetic | id=X08 | text="Priorities and handovers" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="7:22.4-7:27.7 (5 s)"]]
a five-line summary at each handover, and ownership the user can always see.

---

## 6. Data fixes under control

[[CW chapter_wipe | id=S33 | text="Chapter 6 - Data fixes under control" | chapter=6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="7:27.7-7:28.3 (1 s)"]]

[[T14 timeline | id=S34 | text="Describe" | brief="Six-step control strip: 'Describe', 'Script', 'Test', 'Approve', 'Back up', 'Reconcile', then a seventh box in gold: 'Fix the cause'." | items="Describe; Script; Test; Approve; Back up; Reconcile; Fix the cause" | motion="line draws (linear); milestones pop as named; now marker slides" | hold=1.5 | est="7:28.3-7:35.6 (7 s)"]]

**NARRATION:** Every production change to data needs the same control, however urgent it feels.
[[KT kinetic | id=X06 | text="Data fixes under control" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="7:35.6-7:40.6 (5 s)"]]
A written description of what's wrong and who confirmed the right values.
[[T14 timeline | id=X07 | brief="previous visual returns and continues building" | motion="line draws (linear); milestones pop as named; now marker slides" | est="7:40.6-7:54.7 (14 s)"]]
A tested, peer-reviewed script with a row-count check.
Approval from the service owner.
A backup of the affected rows.
[[+ step=4 | text="Approve"]]
And a reconciliation afterwards that proves the fix did what it said, and nothing else.

[[PH photo | id=S35 | text="A regional airport. Maintenance costs 18% short at quarter-end. One rejected message..." | brief="Synthetic scenario card: 'A regional airport. Maintenance costs 18% short at quarter-end. One rejected message on a sequential queue, eleven days of postings waiting behind it.'" | items="A regional airport. Maintenance costs 18% short at quarter-end. One rejected message on a sequential queue, eleven days of postings waiting behind it." | tag="Synthetic example" | photo="Full-bleed: empty hospital corridor, soft light, no people, no signage" | kw="empty hospital corridor; hospital plant room" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="7:54.7-8:21.1 (26 s)"]]

**NARRATION:** In one synthetic example, a regional airport found its maintenance costs eighteen per cent short at quarter-end.
[[+ step=2]]
No errors on any screen.
One message to finance had been rejected because a cost centre was closed,
[[+ step=3]]
and every posting behind it had waited for eleven days.
[[+ step=4]]
Level three corrected that one message, watched the backlog drain in order, and reconciled totals in both systems.

[[T15 challenger | id=S36 | text="And the root cause note?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="8:21.1-8:23.6 (2 s)"]]

**[FRENCH CHALLENGER]:** And the root cause note?

[[T02 presenter | id=S37 | text="Cost centres were being closed in..." | slot=[ADA ON SCREEN] | layout=full frame | keywords="The recommendation was a closure procedure..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="8:23.6-8:36.0 (12 s)"]]

**ADA:** Cost centres were being closed in finance without a check against open work.
[[+ step=2]]
The recommendation was a closure procedure, and the queue's error status on the daily health check.

---

## 7. Measures and the checklist

[[CW chapter_wipe | id=S38 | text="Chapter 7 - Measures and the checklist" | chapter=7 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="8:36.0-8:36.6 (1 s)"]]

[[T07 comparison | id=S39 | text="Repeat incidents" | brief="Measures table: 'Repeat incidents', 'Resolved at first level able', 'Escalations returned for missing evidence', 'Root cause actions completed', 'Data fixes with reconciliation evidence'. Arrows show the healthy direction." | items="Repeat incidents; Resolved at first level able; Escalations returned for missing evidence; Root cause actions completed; Data fixes with reconciliation evidence" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | hold=1.5 | est="8:36.6-8:59.2 (23 s)"]]

**NARRATION:** Ticket counts alone say very little.
[[+ step=2 | text="Resolved at first level able"]]
Measure repeat incidents on the same root cause, tickets resolved at the first level able to resolve them,
[[+ step=3 | text="Escalations returned for missing evidence"]]
escalations sent back for missing evidence, and root cause actions completed.
[[+ step=4 | text="Root cause actions completed"]]
A falling number of repeat incidents is the clearest single sign that support is working.

[[T02 presenter | id=S40 | text="One more thing for anyone still..." | slot=[ADA ON SCREEN] | layout=full frame | staging="Ada at the table, tablet raised, presenting the list." | keywords="IBM's regular base support for it...; If no new vendor fixes are...; Check what your contract still covers." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="8:59.2-9:10.8 (12 s)"]]

**ADA:** One more thing for anyone still on Maximo seven point six point one.
[[+ step=2]]
IBM's regular base support for it ended on the thirtieth of September twenty twenty-five.
[[PH photo | id=X02 | text="Measures and the checklist" | photo="Full-bleed: team at a whiteboard, faces not identifiable" | kw="office team meeting table; whiteboard planning" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="9:10.8-9:18.2 (7 s)"]]
If no new vendor fixes are coming, more of the level three work lands on your own team.
[[T03 pip | id=X03 | brief="previous visual returns and continues building" | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="9:18.2-9:20.7 (2 s)"]]
Check what your contract still covers.

[[T13 checklist | id=S41 | text="Impact and evidence on every ticket" | brief="Checklist ticks one by one: 'Impact and evidence on every ticket', 'Knowledge base fed by solvers', 'Reproduce before change', 'Escalation triggers agreed', 'Queues checked daily', 'Every data fix reconciled', 'Root cause note on every level three ticket', 'P1 to P4 with examples'." | items="Impact and evidence on every ticket; Knowledge base fed by solvers; Reproduce before change; Escalation triggers agreed; Queues checked daily; Every data fix reconciled; Root cause note on every level three ticket; P1 to P4 with examples" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="9:20.7-9:37.1 (16 s)"]]

**NARRATION:** Here's the checklist.
Impact and evidence on every ticket.
A knowledge base fed by the people who solve problems.
[[+ step=2 | text="Knowledge base fed by solvers"]]
Reproduce before you change.
Escalation triggers agreed.
Interface queues checked every day.
Every data fix reconciled.
[[KT kinetic | id=X05 | text="Measures and the checklist" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="9:37.1-9:42.4 (5 s)"]]
And a root cause note at the end of every level three ticket.

---

## 8. Close and end card

[[CW chapter_wipe | id=S42 | text="Close" | chapter=8 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="9:42.4-9:43.0 (1 s)"]]

[[T14 timeline | id=S43 | text="Capture impact and evidence" | brief="Summary slide with three takeaways: 'Capture impact and evidence', 'Reproduce, then fix', 'Fix the cause, write it down'." | items="Capture impact and evidence; Reproduce, then fix; Fix the cause, write it down" | motion="line draws (linear); milestones pop as named; now marker slides" | hold=1.5 | est="9:43.0-10:00.3 (17 s)"]]

**NARRATION:** Capture impact and evidence.
Reproduce, then fix.
Fix the cause, and write it down.
[[+ step=2 | text="Reproduce, then fix"]]
The full article, with the side-by-side examples, the priority model,
[[+ step=3 | text="Fix the cause, write it down"]]
the data-fix control and three worked scenarios, is on the Sky Tecks website.
[[KT kinetic | id=X04 | text="Close" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="10:00.3-10:05.6 (5 s)"]]
Next in the series: hypercare after a CAFM or E A M Go-Live.

[[EC end_card | id=S44 | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | brief="End card: 'Flavio Negri, Director and Chief Architect, SCAITECHS LTD', www.scaitechs.com, info@scaitechs.com, pointers to the Hypercare After a CAFM or EAM Go-Live video. Disclaimer: 'General information only. Examples are synthetic. Validate with vendor documentation and your own testing. SCAITECHS LTD accepts no responsibility for errors or for decisions based on this content.' AI presenter notice: 'Ada is an AI-generated presenter. The voice is synthetic.'" | disclaimer="General information only, not professional advice. Examples are synthetic. SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice. SCAITECHS LTD is not affiliated with MRI Software." | ai_notice="Ada is an AI-generated presenter. The voice is synthetic." | beats=1.5;3.0;4.5 | motion="end card elements slide in staggered; disclaimer and AI-presenter label" | est="10:05.6-10:17.2 (12 s)"]]

**NARRATION:** Thanks for watching.
The presenter and voice in this video are AI-generated.
[[+ step=2]]
All examples are synthetic; always check the vendor's documentation and test in your own environment.



## Self-check against Visual Standard v3 (generated by j09_validate.py)

| # | Rule (Visual Standard v3, long format) | Required | This file | Result |
|---|---|---|---|---|
| 1 | Narration identical to source (turns, order, words) | 0 differences | 36/36 turns, 0 differences | PASS |
| 2 | Speaker labels use presenter / [FRENCH or SPANISH CHALLENGER] | 0 | 0 legacy labels | PASS |
| 3 | Runtime (long 10 to 14.5 min) | 10:00 to 14:30 | 10:17.2 | PASS |
| 4 | Max seconds with no visual change | <= 12 s | 10.2 s (at 2:17.0) | PASS |
| 5 | Max static seconds in first 30 s | <= 4 s | 1.6 s | PASS |
| 6 | Hook: first visual + spoken line within 5 s | T01 at 0 s, speech < 5 s | T01 at 0.0 s; speech at 0.0 s | PASS |
| 7 | Title slide within 5 to 8 s of start, max 4 s | start <= 8 s, <= 4 s | 0:01.6 2.5 s | PASS |
| 8 | Animated diagrams that build (T04, T05, T10) | >= 4 | 4 | PASS |
| 9 | Animated charts or counters (T08, T09) | >= 3 | 3 | PASS |
| 10 | Photos or B-roll (licence-safe) | >= 6 | 9 | PASS |
| 11 | Code / SQL highlight panels (T12) | >= 2 (technical topics) | 0 (N/A: non-code topic, source has no code/SQL on screen; none invented) | PASS |
| 12 | Comparison tables or matrices (T06, T07) | >= 2 | 3 | PASS |
| 13 | Timeline or process animations (T14) | >= 1 | 4 | PASS |
| 14 | Kinetic typography key points (KT) | >= 6 | 6 | PASS |
| 15 | Picture-in-picture presenter moments | >= 3 | 3 | PASS |
| 16 | Challenger question cards (T15) | >= 2 | 5 | PASS |
| 17 | Distinct layout templates (T01-T15) | >= 8 | 9 (T01, T02, T03, T04, T07, T08, T13, T14, T15) | PASS |
| 18 | Same template twice in a row (chapter wipes ignored) | 0 | 0 | PASS |
| 19 | Largest template share of runtime | < 25% | T13 18.6% | PASS |
| 20 | Visual changes per minute (worst minute) | >= 6 | 10 (average 14) | PASS |
| 21 | Max gap between pattern interrupts | <= 75 s | 41 s | PASS |
| 22 | Every scene on screen at least 1.5 s (no zero-length scenes) | 0 | 0 short | PASS |
| 23 | Kinetic typography scenes max 6 s | 0 | 0 over | PASS |
| 24 | Kinetic typography max 6 words on screen | 0 | 0 over | PASS |
| 25 | Full-bleed photo / B-roll per chapter (close excluded) | every content chapter | 7/7 chapters | PASS |
| 26 | Lint: product names in full, DB names in capitals | clean | clean | PASS |
| 27 | Lint: no retired names or unapproved challenger names | none | none | PASS |

Overall: **PASS** (27/27). Estimated runtime 10:17.2 (145 words a minute plus reading holds; the factory's word timestamps replace these estimates). Scenes: 60. Template share of runtime: T13 18.6%, PH 15.1%, T02 14.3%, T04 12.5%, T07 11.7%, T14 9.5%, KT 5.2%, T03 4.0%, T15 3.5%, T08 2.3%, EC 1.9%, CW 0.8%, TS 0.5%, T01 0.3%.

### Open points for this file
- Ada slide-narration voice: open decision (Flavio). Ada on camera = HeyGen Antonia, never cloned.
- Challenger names not approved: [FRENCH CHALLENGER] / [SPANISH CHALLENGER], provisional voices Gemini Puck / Leda.
- v3.1 upgrade: 4 of 4 former "Derived from narration" scenes now carry concrete visuals (upgraded_v3.1=yes). Gemini visual-check requests queued earlier were built on v3.0: re-queue for v3.1. The Gemini visual rubric and the Claude frame check still apply before render.

### Peer review P2 (21 Dec 2026)
- Re-validated after peer-review fixes: 27/27 PASS (j09_validate.py, presenter Ada). Changes: narration aligned word for word with the new script version; spoken episode number removed (Episode one) - house rule, no episode numbers in public content; series banner and end-card pointers: episode numbers removed; end card: MRI non-affiliation line added; est timings re-stamped; j09_validate.py presenter Ada 27/27 PASS
