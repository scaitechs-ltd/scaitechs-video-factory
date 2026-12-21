---
clearance: public
title: SUP_Ep02 scene-cue script v3.2 (Visual Standard v3)
source: SUP_Ep02_Script_v2.1.md (new version, Drive id in INDEX_PeerReview_Ada_SUP_BSAD_NT_v1.0.md), narration identical to that script word for word
standard: SCAITECHS Video Visual Standard v3.0 (Google Doc 1BIXWjKjfh6n6vQV9igEocVCNI_J-6vxtkxPTyZ2a8DI)
job: J09, 20 Dec 2026; v3.1 upgrade 21 Dec 2026 (day-run worker D5)
upgrade: "v3.1 replaces every scene marked Derived from narration with a concrete visual (diagram, comparison, payload table, code or config window, timeline, checklist) built only from facts in the source script; upgraded scenes carry upgraded_v3.1=yes. Narration unchanged word for word. v3.0 is kept unchanged."
method: "Automated cue pre-pass (Claude, rule-based on the catalogue trigger column, Standard 3.2 'auto-cueing'), validated by j09_validate.py. Stored as a new version; the source script is not changed. The Gemini visual rubric and Claude frame check still apply before render."
version: v3.2
supersedes: SUP_Ep02_SceneCues_v3.1.md | 1lpCuru4Hhmtw0ktN6E1WPk9xdctMFOKH
date: 2026-12-21
changes_p2: "narration aligned word for word with the new script version | spoken episode number removed (Episode two) - house rule, no episode numbers in public content | series banner and end-card pointers: episode numbers removed | end card: MRI non-affiliation line added | Ada's line 'Episode three shows...' now 'The next worked example shows...' | Go-Live capitalised where used as a noun | est timings re-stamped; j09_validate.py presenter Ada 27/27 PASS"
---

# Hypercare After a CAFM or EAM Go-Live

**Episode:** SUP_Ep02. **Source format:** v2 (NARRATION / ADA / CHALLENGER lines with ON SCREEN briefs).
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

[[T01 hook_burst | id=S01 | text="Go-Live is not the finish..." | beats=0.8;1.6;2.4;3.2;4.0 | sfx=whoosh | broll="Full-bleed B-roll: service desk with headsets and monitors, faces not identifiable" | kw="service desk headset office; IT support desk" | src="Pexels or Pixabay video" | motion="full-bleed B-roll with Ken Burns from frame 1; kinetic headline punches in word by word; icon pop" | est="0:00.0-0:01.6 (2 s)"]]

**NARRATION:** Support and Hypercare.
[[TS title_slide | id=S02 | text="Hypercare After a CAFM or EAM Go-Live" | brief="House-style title slide. Series banner: 'Support and Hypercare'. Title: 'Hypercare After a CAFM or EAM Go-Live'. Board in the London room shows the SCAITECHS logo and the topic title." | beats=1.2;2.4 | motion="house-style title slide; elements slide in staggered 0.1 s" | est="0:01.6-0:03.3 (2 s)"]]
Today: hypercare after a
[[T04 architecture | id=S03 | text="Hypercare After a CAFM or EAM Go-Live" | brief="Topic map: the episode's chapter titles build as nodes around the title" | beats=1.5;3.0;4.5 | items="Go-Live is not the finish line; Before Go-Live: exit criteria and team; The morning health check; Week one: stabilise; Weeks two and three: group by cause" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | pip=Ada | est="0:03.3-0:09.1 (6 s)"]]
CAF M or E A M Go-Live,
[[+ step=2]]
and a practical plan you can adapt.

---

## 1. Go-Live is not the finish line

[[CW chapter_wipe | id=S04 | text="Chapter 1 - Go-Live is not the finish line" | chapter=1 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="0:09.1-0:09.7 (1 s)"]]

[[T02 presenter | id=S05 | text="I'm Ada, an AI-generated presenter." | slot=[ADA ON SCREEN] | layout=split with photo | staging="Ada standing by her desk, tablet in hand; camera moves from full body to close-up; AI presenter label in the corner." | lower_third="Ada, AI presenter, SCAITECHS Academy + AI-presenter label (4 s)" | photo="Right half: abstract network of lights, slow drift" | kw="abstract network lights; circuit board macro" | src="Pexels, Pixabay or Unsplash" | keywords="Go live is not the finish...; Whether you've moved to MRI Evolution..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="0:09.7-0:33.3 (24 s)"]]

**ADA:** I'm Ada, an AI-generated presenter.
[[+ step=2]]
Go-Live is not the finish line.
[[+ step=3]]
Whether you've moved to MRI Evolution,
[[+ step=4]]
upgraded from Maximo seven point six point one point
[[+ step=5]]
two to Maximo Application Suite nine point two,
[[+ step=6]]
or moved a contract onto a new CAF M
[[+ step=7]]
platform, the first weeks of live running are when
[[+ step=8]]
the hidden problems surface.

[[T11 pitfall | id=S06 | text="Five icons appear one by one: database..." | brief="Five icons appear one by one: database with a warning sign, interface plug with a rising counter, user path off the map, calendar with a clock, report with a question mark." | motion="warning icon shakes once; card flips from red-tinted Pitfall to area-colour Fix" | est="0:33.3-0:53.5 (20 s)"]]

**NARRATION:** Data that passed every check behaves differently under real workloads.
Interfaces meet volumes they never saw in testing.
[[+ step=2]]
Users find paths nobody scripted.
Scheduled jobs meet real calendars and real shifts.
[[+ step=3]]
And reports built on test data meet a full month of live data for the first time.

[[PH photo | id=S07 | text="Go-Live is not the finish line" | photo="Full-bleed: HVAC unit maintenance, hands and tools only" | kw="HVAC maintenance hands tools; facility maintenance" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="0:53.5-1:10.9 (17 s)"]]

**NARRATION:** Hypercare is the planned period of enhanced support that covers this window.
[[+ step=2]]
Done well, it turns a nervous launch into a stable service within weeks.
[[+ step=3]]
Skipped, it leaves months of workarounds, and users who've already decided the new system doesn't work.

---

## 2. Before Go-Live: exit criteria and team

[[CW chapter_wipe | id=S08 | text="Chapter 2 - Before Go-Live: exit criteria and team" | chapter=2 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="1:10.9-1:11.5 (1 s)"]]

[[T07 comparison | id=S09 | text="Hypercare is" | brief="Side-by-side table builds. Left 'Hypercare is': 'Defined period', 'Stabilisation', 'Driven by exit criteria'. Right 'Hypercare is not': 'Open-ended project', 'Deferred scope', 'Ended by a date regardless'." | items="Hypercare is; Defined period; Stabilisation; Driven by exit criteria; Hypercare is not; Open-ended project; Deferred scope; Ended by a date regardless" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | hold=1.5 | est="1:11.5-1:34.5 (23 s)"]]

**NARRATION:** First, be clear what hypercare is not.
[[+ step=2 | text="Defined period"]]
It isn't an extension of the project, and it isn't the place to deliver the enhancements that were cut from
[[+ step=3 | text="Stabilisation"]]
scope.
Every hour spent on a deferred enhancement is an hour not spent on stability.

[[+ step=4 | text="Driven by exit criteria"]]
**NARRATION:** Planning starts at least four weeks before cutover.
[[T08 metric | id=X15 | text="2 to 8 weeks" | brief="Counter for the figure spoken here: '2 to 8 weeks' (Hypercare usually runs from two to eight weeks, and one rule helps)" | illustrative=true | sfx=tick | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="1:34.5-1:39.4 (5 s)"]]
Hypercare usually runs from two to eight weeks, and one rule helps:
[[PH photo | id=X01 | text="Before Go-Live: exit criteria and team" | photo="Full-bleed: laptop showing an out-of-focus dashboard" | kw="dashboard on laptop blurred; analytics screen" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="1:39.4-1:46.9 (7 s)"]]
cover at least one full month-end, because that's when reports,
finance interfaces and contract measures all run together.

[[T14 timeline | id=S10 | text="No open P1 or P2 for 10 working days" | brief="Exit criteria card: 'No open P1 or P2 for 10 working days', 'Interface errors within tolerance for 2 weeks', 'First month-end issued and reconciled', 'Knowledge base and runbooks accepted', 'Supervised ticket handling completed'." | items="No open P1 or P2 for 10 working days; Interface errors within tolerance for 2 weeks; First month-end issued and reconciled; Knowledge base and runbooks accepted; Supervised ticket handling completed" | motion="line draws (linear); milestones pop as named; now marker slides" | hold=1.5 | est="1:46.9-1:57.1 (10 s)"]]

**NARRATION:** More important than the length are the exit criteria.
[[+ step=2 | text="Interface errors within tolerance for 2 weeks"]]
Write them before Go-Live and have the service owner sign them.
[[T08 metric | id=X13 | text="10 working days" | brief="Counter for the figure spoken here: '10 working days' (No open P one or P two for ten working days. Interface errors within tolerance for two weeks.)" | illustrative=true | sfx=tick | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="1:57.1-2:04.5 (7 s)"]]
No open P one or P two for ten working days.
Interface errors within tolerance for two weeks.
[[T14 timeline | id=X14 | brief="previous visual returns and continues building" | motion="line draws (linear); milestones pop as named; now marker slides" | est="2:04.5-2:11.6 (7 s)"]]
First month-end issued and reconciled.
Knowledge base and runbooks accepted by the team that will take over.

[[T15 challenger | id=S11 | text="Who should actually be on the hypercare team?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="2:11.6-2:15.3 (4 s)"]]

**[SPANISH CHALLENGER]:** Who should actually be on the hypercare team?

[[T02 presenter | id=S12 | text="The people who built the configuration..." | slot=[ADA ON SCREEN] | layout=full frame | keywords="A small team with clear roles..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="2:15.3-2:28.9 (14 s)"]]

**ADA:** The people who built the configuration and migrated the data, plus the steady-state support lead from day one.
[[+ step=2]]
A small team with clear roles beats a big team where nobody owns anything.

---

## 3. The morning health check

[[CW chapter_wipe | id=S13 | text="Chapter 3 - The morning health check" | chapter=3 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="2:28.9-2:29.5 (1 s)"]]

[[T07 comparison | id=S14 | text="Interface errors" | brief="Health check sheet animates row by row with green, amber and red columns: 'Interface errors', 'Scheduled jobs', 'Overnight loads', 'Record counts vs baseline', 'Report refresh', 'New tickets'." | items="Interface errors; Scheduled jobs; Overnight loads; Record counts vs baseline; Report refresh; New tickets" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | hold=1.5 | est="2:29.5-2:50.0 (21 s)"]]

**NARRATION:** Decide before Go-Live which checks run every morning, before users arrive, and who runs them.
[[+ step=2 | text="Scheduled jobs"]]
Interface queues and error lists.
Scheduled jobs, including planned maintenance generation.
Overnight loads and their exception files.
[[+ step=3 | text="Overnight loads"]]
Record counts against the cutover baseline.
Report refreshes.
And new tickets by priority.

[[T04 architecture | id=S15 | text="Sequential queue: one failed message blocks the rest." | brief="Two panels. Left, Maximo blue: 'Sequential queue: one failed message blocks the rest.' Right, Power BI yellow: 'Scheduled refresh disabled after consecutive failures; email to the owner.' Source captions underneath." | items="Sequential queue: one failed message blocks the rest.; Scheduled refresh disabled after consecutive failures; email to the owner." | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="2:50.0-2:59.1 (9 s)"]]

**NARRATION:** Two product behaviours explain why.
[[+ step=2 | text="Scheduled refresh disabled after consecutive failures; email to the owner."]]
In Maximo's integration framework, one failed message on a sequential queue holds up everything behind it.
[[PH photo | id=X02 | text="The morning health check" | photo="Full-bleed: HVAC unit maintenance, hands and tools only" | kw="HVAC maintenance hands tools; facility maintenance" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="2:59.1-3:04.5 (5 s)"]]
In Microsoft Power BI, a scheduled refresh that keeps failing gets switched off,
[[T04 architecture | id=X03 | brief="previous visual returns and continues building" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="3:04.5-3:13.2 (9 s)"]]
and the only warning is an email to the owner.
[[+ step=5]]
In both cases, a problem can sit quietly until someone looks.

[[T15 challenger | id=S16 | text="And the baseline? What do we compare against?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="3:13.2-3:16.9 (4 s)"]]

**[FRENCH CHALLENGER]:** And the baseline?
What do we compare against?

[[T02 presenter | id=S17 | text="Counts and totals you captured at..." | slot=[ADA ON SCREEN] | layout=full frame | keywords="Without them, nobody can prove whether..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="3:16.9-3:23.9 (7 s)"]]

**ADA:** Counts and totals you captured at cutover: sites, locations, assets, active schedules, open work, people, stock.
[[KT kinetic | id=X12 | text="The morning health check" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="3:23.9-3:28.1 (4 s)"]]
Without them, nobody can prove whether the data has drifted.

---

## 4. Week one: stabilise

[[CW chapter_wipe | id=S18 | text="Chapter 4 - Week one: stabilise" | chapter=4 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="3:28.1-3:28.7 (1 s)"]]

[[T14 timeline | id=S19 | text="Week 1" | brief="Chapter bar 'Week 1'. Five cards: 'Daily stand-up', 'Morning health check', 'Same-day triage', 'Watch the data', 'Daily note'." | items="Week 1; Daily stand-up; Morning health check; Same-day triage; Watch the data; Daily note" | motion="line draws (linear); milestones pop as named; now marker slides" | hold=1.5 | est="3:28.7-3:50.0 (21 s)"]]

**NARRATION:** The first week is about visibility and speed.
A fifteen-minute stand-up every day, focused on decisions, not status.
[[+ step=2 | text="Daily stand-up"]]
The health check done before users arrive, so you fix what's broken before it reaches the help desk.
[[+ step=3 | text="Morning health check"]]
Every ticket logged, prioritised and assigned on the day it arrives.

[[T13 checklist | id=S20 | text="Overall: amber" | brief="Daily note example, eight lines: 'Overall: amber', 'Fixed since yesterday', 'Open P1 / P2 with next update time', 'Tickets against forecast', 'Coming up', 'How to raise an issue'." | items="Overall: amber; Fixed since yesterday; Open P1 / P2 with next update time; Tickets against forecast; Coming up; How to raise an issue" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="3:50.0-4:09.3 (19 s)"]]

**NARRATION:** And a short note to stakeholders, at the same time every day.
[[+ step=2 | text="Fixed since yesterday"]]
What's fixed, what's open, when the next update is, and how to raise an issue.
[[+ step=3 | text="Open P1 / P2 with next update time"]]
Expect a spike of "how do I" questions.
They aren't defects, but capture every answer.
[[T04 architecture | id=X16 | text="From questions to a knowledge base" | brief="Upgraded v3.1 (built from the script facts): flow turning week-one 'how do I' questions into steady-state knowledge" | nodes="Week-one spike of 'how do I' questions (not defects); Answer captured on the ticket; Short knowledge article; Knowledge base for steady-state support" | edges="Week-one spike of 'how do I' questions -> Answer captured on the ticket -> Short knowledge article -> Knowledge base for steady-state support" | highlight="question tokens flow along the connectors and stack as article cards in the knowledge base node on 'They become the knowledge base'" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | upgraded_v3.1=yes | est="4:09.3-4:12.6 (3 s)"]]
They become the knowledge base for steady-state support.

[[PH photo | id=S21 | text="A housing association. 1,900 repairs logged in week one; 230 never reached..." | brief="Synthetic scenario card: 'A housing association. 1,900 repairs logged in week one; 230 never reached the contractors. Found on day four.'" | items="A housing association. 1,900 repairs logged in week one; 230 never reached the contractors. Found on day four." | tag="Synthetic example" | photo="Full-bleed: high-rise residential block exterior, looking up, no signage" | kw="high-rise residential building exterior; apartment tower" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="4:12.6-4:37.4 (25 s)"]]

**NARRATION:** Here's why the health check matters.
[[+ step=2]]
In a synthetic housing association, the contact centre logged nineteen hundred repairs in week one, exactly as forecast.
[[+ step=3]]
But two hundred and thirty never reached the contractors.
[[+ step=4]]
The contractor interface rejected repairs for two postcodes, because the migrated property data had no space in the postcode
[[+ step=5]]
and the contractor's area mapping expected one.

[[T15 challenger | id=S22 | text="How long did it take to spot?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="4:37.4-4:40.7 (3 s)"]]

**[SPANISH CHALLENGER]:** How long did it take to spot?

[[T02 presenter | id=S23 | text="Four days, because the interface error..." | slot=[ADA ON SCREEN] | layout=full frame | keywords="The mapping was fixed under emergency...; Without that sheet, it would have..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="4:40.7-4:53.5 (13 s)"]]

**ADA:** Four days, because the interface error count was on the morning sheet with a red threshold.
[[+ step=2]]
The mapping was fixed under emergency approval, the failed repairs were reprocessed in order,
[[KT kinetic | id=X10 | text="Week one: stabilise" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="4:53.5-4:56.8 (3 s)"]]
and every affected tenant got a phone call.
[[T03 pip | id=X11 | brief="previous visual returns and continues building" | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="4:56.8-5:02.6 (6 s)"]]
Without that sheet, it would have surfaced at month-end, as a pile of complaints.

---

## 5. Weeks two and three: group by cause

[[CW chapter_wipe | id=S24 | text="Chapter 5 - Weeks two and three: group by cause" | chapter=5 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="5:02.6-5:03.2 (1 s)"]]

[[T02 presenter | id=S25 | text="By week two, the pattern becomes..." | slot=[ADA ON SCREEN] | layout=full frame | staging="Ada seated at the meeting table; board behind her shows nineteen ticket cards collapsing into three boxes." | keywords="This is when you move from..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="5:03.2-5:10.7 (7 s)"]]

**ADA:** By week two, the pattern becomes clear.
This is when you move from firefighting to root causes.

[[T14 timeline | id=S26 | text="Grouped by symptom" | brief="Side-by-side. Left 'Grouped by symptom': 19 tickets, 6 symptoms. Right 'Grouped by cause': 'Frequency unit migrated as months, target expects weeks', 'Inactive flag carried over', 'Duplicated site code mapping'. 3 causes, 3 fixes." | items="Grouped by symptom; Grouped by cause; Frequency unit migrated as months, target expects weeks; Inactive flag carried over; Duplicated site code mapping" | motion="line draws (linear); milestones pop as named; now marker slides" | hold=1.5 | est="5:10.7-5:34.5 (24 s)"]]

**NARRATION:** Group issues by cause, not by symptom.
[[+ step=2 | text="Grouped by cause"]]
In this synthetic example, nineteen tickets with six different symptoms came down to three causes:
[[+ step=3 | text="Frequency unit migrated as months, target expects weeks"]]
a frequency unit migrated as months where the new system expected weeks,
[[+ step=4 | text="Inactive flag carried over"]]
an inactive flag carried over for some engineers, and a duplicated site code mapping.
Three fixes closed nineteen tickets.

[[PH photo | id=S27 | text="Weeks two and three: group by cause" | photo="Full-bleed: railway tracks at dusk, no logos" | kw="railway tracks at dusk; bus depot" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="5:34.5-5:54.7 (20 s)"]]

**NARRATION:** Every data correction is scripted, tested on a copy, approved, backed up and reconciled.
[[+ step=2]]
Real workloads also expose slow screens and locking.
[[+ step=3]]
In one synthetic rail depot, a reporting extract inherited from the old system ran at two in the morning
[[+ step=4]]
and slowed every night-shift work order close.

[[T15 challenger | id=S28 | text="How did they find that one?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="5:54.7-5:57.6 (3 s)"]]

**[FRENCH CHALLENGER]:** How did they find that one?

[[T02 presenter | id=S29 | text="By asking the night shift how..." | slot=[ADA ON SCREEN] | layout=full frame | keywords="Testing rarely reproduces real shift patterns..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="5:57.6-6:09.2 (12 s)"]]

**ADA:** By asking the night shift how the system felt.
[[+ step=2]]
Testing rarely reproduces real shift patterns, so ask every shift in week one, not just the day team.

---

## 6. The first month-end

[[CW chapter_wipe | id=S30 | text="Chapter 6 - The first month-end" | chapter=6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="6:09.2-6:09.8 (1 s)"]]

[[T14 timeline | id=S31 | text="Rehearse on partial data" | brief="Five-step timeline: 'Rehearse on partial data', 'Check every lookup', 'Reconcile three ways', 'Staff the close window', 'Data health panel = 0'." | items="Rehearse on partial data; Check every lookup; Reconcile three ways; Staff the close window; Data health panel = 0" | motion="line draws (linear); milestones pop as named; now marker slides" | hold=1.5 | est="6:09.8-6:44.0 (34 s)"]]

**NARRATION:** For most CAF M and E A M Go-Lives, the first month-end is the real test.
[[+ step=2 | text="Check every lookup"]]
Contract reports, dashboards, cost reports and finance interfaces all run together, often with customers waiting.

[[+ step=3 | text="Reconcile three ways"]]
**NARRATION:** Treat it as a planned event.
Rehearse the reports on partial data.
[[+ step=4 | text="Staff the close window"]]
Check that every lookup in the reporting layer includes any categories or codes added during migration.
[[+ step=5 | text="Data health panel = 0"]]
Reconcile totals three ways: platform, reports and finance.
Keep the hypercare team on hand through the close window.
[[PH photo | id=S32 | text="The first month-end" | photo="Full-bleed: laptop showing an out-of-focus dashboard" | kw="dashboard on laptop blurred; analytics screen" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="6:44.0-7:19.9 (36 s)"]]
And add a small data health panel to every contract report, counting records with missing targets or unknown categories.
[[+ step=2]]
It should always say zero.

**NARRATION:** In regulated settings, go one step further.
[[+ step=3]]
In a synthetic pharmaceutical plant, calibration work generated after Go-Live had target dates a week late,
[[+ step=4]]
because a test tolerance had been migrated with the schedules.
[[+ step=5]]
The scripted correction was approved by quality assurance, with before-and-after evidence attached, exactly like a validated change.
[[+ step=6]]
Plan that approval route before Go-Live, not when the first problem appears.

[[T03 pip | id=S33 | text="A clean first month-end" | brief="Upgraded v3.1 (built from the script facts): beside the presenter, the month-end result the chapter describes: data health panel at zero and totals reconciled three ways" | main="Left: data health panel with two counters, records with missing targets 0, records with unknown categories 0 (both green). Right: three-way reconciliation, Platform total = Reports total = Finance total, each with a tick drawing on. Footer chip: hypercare team on hand through the close window" | illustrative="Synthetic month-end" | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | upgraded_v3.1=yes | est="7:19.9-7:26.6 (7 s)"]]

**ADA:** A clean first month-end does more for user confidence than any number of status reports.
[[KT kinetic | id=X09 | text="The first month-end" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="7:26.6-7:31.5 (5 s)"]]
The next worked example shows what happens when one lookup is missed.

---

## 7. Handover and the exit decision

[[CW chapter_wipe | id=S34 | text="Chapter 7 - Handover and the exit decision" | chapter=7 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="7:31.5-7:32.1 (1 s)"]]

[[T13 checklist | id=S35 | text="Close or transfer every issue" | brief="Handover list: 'Close or transfer every issue', 'Runbooks and diagrams as built', 'Supervised ticket handling', 'Short review'." | items="Close or transfer every issue; Runbooks and diagrams as built; Supervised ticket handling; Short review" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="7:32.1-7:57.2 (25 s)"]]

**NARRATION:** From week four, the focus moves to handover.
[[+ step=2 | text="Runbooks and diagrams as built"]]
Every open issue is fixed, accepted as a known issue with a workaround
[[+ step=3 | text="Supervised ticket handling"]]
and an owner, or transferred with full notes.
Runbooks cover daily checks, reprocessing, common data fixes and month-end.
[[+ step=4 | text="Short review"]]
And the steady-state team handles live tickets under supervision for at least a week before hypercare ends.

[[T07 comparison | id=S36 | text="Yes" | brief="Exit decision table, synthetic. Six criteria; four 'Yes', two 'Partly': 'First month-end issued one day late' and 'Two runbooks in review'." | items="Yes; Partly; First month-end issued one day late; Two runbooks in review" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | hold=1.5 | est="7:57.2-8:01.2 (4 s)"]]

**NARRATION:** Here's a synthetic exit decision.
[[PH photo | id=X04 | text="Handover and the exit decision" | photo="Full-bleed: construction site with crane at dusk, no logos" | kw="construction site crane; building handover" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="8:01.2-8:09.0 (8 s)"]]
Four criteria met, two only partly: the month-end was a day late, and two runbooks are still in review.

[[T15 challenger | id=S37 | text="So do they exit or not?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="8:09.0-8:11.9 (3 s)"]]

**[SPANISH CHALLENGER]:** So do they exit or not?

[[T02 presenter | id=S38 | text="Either is fine, as long as..." | slot=[ADA ON SCREEN] | layout=full frame | keywords="Exit with two named conditions and...; What you mustn't do is exit..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="8:11.9-8:22.7 (11 s)"]]

**ADA:** Either is fine, as long as it's honest.
[[+ step=2]]
Exit with two named conditions and dates, or extend by one week with a new end condition.
[[KT kinetic | id=X08 | text="Handover and the exit decision" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="8:22.7-8:27.6 (5 s)"]]
What you mustn't do is exit and quietly ignore the "partly" lines.

---

## 8. Pitfalls and checklist

[[CW chapter_wipe | id=S39 | text="Chapter 8 - Pitfalls and checklist" | chapter=8 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="8:27.6-8:28.2 (1 s)"]]

[[T11 pitfall | id=S40 | text="No exit criteria" | brief="Pitfall cards flip one by one: 'No exit criteria', 'Scope creep', 'Build team leaves on day one', 'Uncontrolled fixes', 'Nobody watching the queue', 'Reports forgotten', 'No baselines'." | items="No exit criteria; Scope creep; Build team leaves on day one; Uncontrolled fixes; Nobody watching the queue; Reports forgotten; No baselines" | motion="warning icon shakes once; card flips from red-tinted Pitfall to area-colour Fix" | est="8:28.2-8:55.9 (28 s)"]]

**NARRATION:** The pitfalls are predictable.
No exit criteria.
Deferred scope creeping in.
The build team leaving on Go-Live day.
[[+ step=2 | text="Scope creep"]]
Fixes made in production without control.
An error queue nobody watches.
Reports nobody re-tests until month-end.
[[+ step=3 | text="Build team leaves on day one"]]
And no baselines to compare against.

**NARRATION:** One planning note for Maximo users.
[[+ step=4 | text="Uncontrolled fixes"]]
IBM ended regular base support for Maximo seven point six point one on the thirtieth of September twenty twenty-five.
[[PH photo | id=X05 | text="Pitfalls and checklist" | photo="Full-bleed: service desk with headsets and monitors, faces not identifiable" | kw="service desk headset office; IT support desk" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="8:55.9-9:01.7 (6 s)"]]
If you're upgrading, plan hypercare and the end of your old support contract together.

[[T08 metric | id=S41 | text="5 questions" | brief="Counter for the figure spoken in the narration: '5 questions' (And before you sign the plan, ask five questions.)" | keywords="Which month-end does it cover?; Who decides the exit?; Who approves a data fix at...; Which checks run every morning?" | illustrative=true | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="9:01.7-9:20.7 (19 s)"]]

**ADA:** And before you sign the plan, ask five questions.
Which month-end does it cover?
Who decides the exit?
[[+ step=2]]
Who approves a data fix at eight on day two?
Which checks run every morning?
[[+ step=3]]
And on which day does the support team start on live tickets?
[[KT kinetic | id=X07 | text="Pitfalls and checklist" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="9:20.7-9:26.1 (5 s)"]]
If any answer is "we'll work it out later", the plan isn't ready.

---

## 9. Close and end card

[[CW chapter_wipe | id=S42 | text="Close" | chapter=9 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="9:26.1-9:26.7 (1 s)"]]

[[T13 checklist | id=S43 | text="Exit criteria before Go-Live" | brief="Summary slide with three takeaways: 'Exit criteria before Go-Live', 'Same checks every morning', 'Month-end as a planned event'." | items="Exit criteria before Go-Live; Same checks every morning; Month-end as a planned event" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="9:26.7-9:45.6 (19 s)"]]

**NARRATION:** Exit criteria before Go-Live.
The same checks every morning.
And the first month-end as a planned event.
[[+ step=2 | text="Same checks every morning"]]
The full article, with the health check sheet, the daily note,
[[+ step=3 | text="Month-end as a planned event"]]
the exit table and three worked scenarios, is on the Sky Tecks website.
[[KT kinetic | id=X06 | text="Close" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="9:45.6-9:48.9 (3 s)"]]
Next: a month-end report failure, step by step.

[[EC end_card | id=S44 | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | brief="End card: 'Flavio Negri, Director and Chief Architect, SCAITECHS LTD', www.scaitechs.com, info@scaitechs.com, pointers to the Worked Example: Month-End Report Failure video and the A Six-Week Hypercare Plan video. Disclaimer: 'General information only. Examples are synthetic. Validate with vendor documentation and your own testing. SCAITECHS LTD accepts no responsibility for errors or for decisions based on this content.' AI presenter notice: 'Ada is an AI-generated presenter. The voice is synthetic.'" | disclaimer="General information only, not professional advice. Examples are synthetic. SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice. SCAITECHS LTD is not affiliated with MRI Software." | ai_notice="Ada is an AI-generated presenter. The voice is synthetic." | beats=1.5;3.0;4.5 | motion="end card elements slide in staggered; disclaimer and AI-presenter label" | est="9:48.9-10:00.5 (12 s)"]]

**NARRATION:** Thanks for watching.
The presenter and voice in this video are AI-generated.
[[+ step=2]]
All examples are synthetic; always check the vendor's documentation and test in your own environment.



## Self-check against Visual Standard v3 (generated by j09_validate.py)

| # | Rule (Visual Standard v3, long format) | Required | This file | Result |
|---|---|---|---|---|
| 1 | Narration identical to source (turns, order, words) | 0 differences | 36/36 turns, 0 differences | PASS |
| 2 | Speaker labels use presenter / [FRENCH or SPANISH CHALLENGER] | 0 | 0 legacy labels | PASS |
| 3 | Runtime (long 10 to 14.5 min) | 10:00 to 14:30 | 10:00.5 | PASS |
| 4 | Max seconds with no visual change | <= 12 s | 9.3 s (at 3:28.7) | PASS |
| 5 | Max static seconds in first 30 s | <= 4 s | 3.7 s | PASS |
| 6 | Hook: first visual + spoken line within 5 s | T01 at 0 s, speech < 5 s | T01 at 0.0 s; speech at 0.0 s | PASS |
| 7 | Title slide within 5 to 8 s of start, max 4 s | start <= 8 s, <= 4 s | 0:01.6 1.7 s | PASS |
| 8 | Animated diagrams that build (T04, T05, T10) | >= 4 | 4 | PASS |
| 9 | Animated charts or counters (T08, T09) | >= 3 | 3 | PASS |
| 10 | Photos or B-roll (licence-safe) | >= 6 | 10 | PASS |
| 11 | Code / SQL highlight panels (T12) | >= 2 (technical topics) | 0 (N/A: non-code topic, source has no code/SQL on screen; none invented) | PASS |
| 12 | Comparison tables or matrices (T06, T07) | >= 2 | 3 | PASS |
| 13 | Timeline or process animations (T14) | >= 1 | 5 | PASS |
| 14 | Kinetic typography key points (KT) | >= 6 | 6 | PASS |
| 15 | Picture-in-picture presenter moments | >= 3 | 3 | PASS |
| 16 | Challenger question cards (T15) | >= 2 | 5 | PASS |
| 17 | Distinct layout templates (T01-T15) | >= 8 | 10 (T01, T02, T03, T04, T07, T08, T11, T13, T14, T15) | PASS |
| 18 | Same template twice in a row (chapter wipes ignored) | 0 | 0 | PASS |
| 19 | Largest template share of runtime | < 25% | PH 20.8% | PASS |
| 20 | Visual changes per minute (worst minute) | >= 6 | 10 (average 13) | PASS |
| 21 | Max gap between pattern interrupts | <= 75 s | 45 s | PASS |
| 22 | Every scene on screen at least 1.5 s (no zero-length scenes) | 0 | 0 short | PASS |
| 23 | Kinetic typography scenes max 6 s | 0 | 0 over | PASS |
| 24 | Kinetic typography max 6 words on screen | 0 | 0 over | PASS |
| 25 | Full-bleed photo / B-roll per chapter (close excluded) | every content chapter | 8/8 chapters | PASS |
| 26 | Lint: product names in full, DB names in capitals | clean | clean | PASS |
| 27 | Lint: no retired names or unapproved challenger names | none | none | PASS |

Overall: **PASS** (27/27). Estimated runtime 10:00.5 (145 words a minute plus reading holds; the factory's word timestamps replace these estimates). Scenes: 60. Template share of runtime: PH 20.9%, T14 16.1%, T02 14.5%, T13 10.6%, T11 8.0%, T07 7.9%, T08 5.2%, T04 4.5%, KT 4.2%, T15 2.7%, T03 2.1%, EC 1.9%, CW 0.9%, T01 0.3%, TS 0.3%.

### Open points for this file
- Ada slide-narration voice: open decision (Flavio). Ada on camera = HeyGen Antonia, never cloned.
- Challenger names not approved: [FRENCH CHALLENGER] / [SPANISH CHALLENGER], provisional voices Gemini Puck / Leda.
- v3.1 upgrade: 2 of 2 former "Derived from narration" scenes now carry concrete visuals (upgraded_v3.1=yes). Gemini visual-check requests queued earlier were built on v3.0: re-queue for v3.1. The Gemini visual rubric and the Claude frame check still apply before render.

### Peer review P2 (21 Dec 2026)
- Re-validated after peer-review fixes: 27/27 PASS (j09_validate.py, presenter Ada). Changes: narration aligned word for word with the new script version; spoken episode number removed (Episode two) - house rule, no episode numbers in public content; series banner and end-card pointers: episode numbers removed; end card: MRI non-affiliation line added; Ada's line 'Episode three shows...' now 'The next worked example shows...'; Go-Live capitalised where used as a noun; est timings re-stamped; j09_validate.py presenter Ada 27/27 PASS
