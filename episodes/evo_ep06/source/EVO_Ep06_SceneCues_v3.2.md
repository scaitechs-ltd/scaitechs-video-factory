---
peer_review: PeerReview_EVO_Ep06_v1.0 (21 Dec 2026, Team account peer-review worker P1): v2.1 supersedes v2.0; changes listed in the peer-review file; scene plan v3.2 supersedes EVO_Ep06_SceneCues_v3.1.md
clearance: public
title: EVO_Ep06 scene-cue script v3.2 (Visual Standard v3)
source: EVO_Ep06_Script_v2.1.md (Drive folder PeerReview_Ada_AI92_EVO_v1), narration identical word for word (validated)
standard: SCAITECHS Video Visual Standard v3.0 (Google Doc 1BIXWjKjfh6n6vQV9igEocVCNI_J-6vxtkxPTyZ2a8DI)
job: J09, 20 Dec 2026; v3.1 upgrade 21 Dec 2026 (day-run worker D5)
upgrade: "v3.1 replaces every scene marked Derived from narration with a concrete visual (diagram, comparison, payload table, code or config window, timeline, checklist) built only from facts in the source script; upgraded scenes carry upgraded_v3.1=yes. Narration unchanged word for word. v3.0 is kept unchanged."
method: "Automated cue pre-pass (Claude, rule-based on the catalogue trigger column, Standard 3.2 'auto-cueing'), validated by j09_validate.py. Stored as a new version; the source script is not changed. The Gemini visual rubric and Claude frame check still apply before render."
---

# Helpdesk, Reactive Jobs and SLAs in MRI Evolution

**Episode:** EVO_Ep06. **Source format:** v2 (NARRATION / ADA / CHALLENGER lines with ON SCREEN briefs).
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

[[T01 hook_burst | id=S01 | text="Where FM is judged" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | sfx=whoosh | broll="Full-bleed B-roll: service desk with headsets and monitors, faces not identifiable" | kw="service desk headset office; IT support desk" | src="Pexels or Pixabay video" | motion="full-bleed B-roll with Ken Burns from frame 1; kinetic headline punches in word by word; icon pop" | est="0:00.0-0:02.9 (3 s)"]]

**NARRATION:** M R I Evolution Deep Dives.
[[TS title_slide | id=S02 | text="Helpdesk, Reactive Jobs and SLAs in MRI Evolution" | brief="House-style title slide in MRI dark green. Series banner: 'MRI Evolution Deep Dives'. Title: 'Helpdesk, Reactive Jobs and SLAs in MRI Evolution'. Board in the London room shows the SCAITECHS logo and the topic title." | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | motion="house-style title slide; elements slide in staggered 0.1 s" | est="0:02.9-0:04.5 (2 s)"]]
Today: helpdesk, reactive jobs
[[T04 architecture | id=S03 | text="Helpdesk, Reactive Jobs and SLAs in MRI..." | brief="Topic map: the episode's chapter titles build as nodes around the title" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | items="Where FM is judged; Timestamps, not statuses; Triage in under two minutes; Define the clock; Calculations: hours, holidays, pauses" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | hold=1.5 | est="0:04.5-0:12.2 (8 s)"]]
and S L As in M R I Evolution,
[[+ step=2]]
designed for speed and for proof.

---

## 1. Where FM is judged

[[CW chapter_wipe | id=S04 | text="Chapter 1 - Where FM is judged" | chapter=1 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="0:12.2-0:12.8 (1 s)"]]

[[T02 presenter | id=S05 | text="I'm Ada, an AI-generated presenter." | slot=[ADA ON SCREEN] | layout=split with photo | staging="Ada standing by the board, tablet in hand; camera zooms from full body to close-up; AI presenter label in the corner." | lower_third="Ada, AI presenter, SCAITECHS Academy + AI-presenter label (4 s)" | photo="Right half: abstract network of lights, slow drift" | kw="abstract network lights; circuit board macro" | src="Pexels, Pixabay or Unsplash" | keywords="Planned maintenance earns trust slowly.; Reactive maintenance can lose it in...; The helpdesk is where a facilities..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | est="0:12.8-0:24.4 (12 s)"]]

**ADA:** I'm Ada, an AI-generated presenter.
[[+ step=2]]
Planned maintenance earns trust slowly.
[[+ step=3]]
Reactive maintenance can lose it in an afternoon:
[[+ step=4]]
a ceiling leak, a trapped lift,
[[+ step=5]]
a failed freezer.
[[PH photo | id=X01 | text="Where FM is judged" | photo="Full-bleed: service desk with headsets and monitors, faces not identifiable" | kw="service desk headset office; IT support desk" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="0:24.4-0:28.1 (4 s)"]]
The helpdesk is where a facilities operation is judged.

[[T13 checklist | id=S06 | text="Caller: two minutes, under pressure" | brief="Three portraits appear: 'Caller: two minutes, under pressure', 'Engineer: what, where, how urgent, on a phone', 'Manager: figures that survive scrutiny'." | items="Caller: two minutes, under pressure; Engineer: what, where, how urgent, on a phone; Manager: figures that survive scrutiny" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | est="0:28.1-0:47.0 (19 s)"]]

**NARRATION:** The system behind reactive work has three customers at
[[+ step=2 | text="Engineer: what, where, how urgent, on a phone"]]
once.
The person logging the call, the engineer receiving it, and the manager who has to defend the figures.
[[+ step=3 | text="Manager: figures that survive scrutiny"]]
Most designs serve one of them well.
Today we design for all three.

[[T15 challenger | id=S07 | text="Isn't SLA reporting just a dashboard you switch on?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="0:47.0-0:52.0 (5 s)"]]

**[SPANISH CHALLENGER]:** Isn't S L A reporting just a dashboard you switch on?

[[T02 presenter | id=S08 | text="Only if the definitions are agreed..." | slot=[ADA ON SCREEN] | layout=full frame | keywords="Most SLA disputes aren't...; They're about a clock nobody defined." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="0:52.0-1:01.5 (10 s)"]]

**ADA:** Only if the definitions are agreed first.
Most S L A disputes aren't about bad data.
[[+ step=2]]
They're about a clock nobody defined.

---

## 2. Timestamps, not statuses

[[CW chapter_wipe | id=S09 | text="Chapter 2 - Timestamps, not statuses" | chapter=2 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="1:01.5-1:02.1 (1 s)"]]

[[T04 architecture | id=S10 | text="Lifecycle ribbon: Request, Triage, Dispatch, Attend, Make..." | brief="Lifecycle ribbon: Request, Triage, Dispatch, Attend, Make safe, Fix, Close, Feedback. A clock icon stamps each step." | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | hold=1.5 | est="1:02.1-1:19.3 (17 s)"]]

**NARRATION:** Every reactive job follows the same lifecycle.
Request, triage, dispatch, attend, make safe, fix, close, and feedback.
[[+ step=2]]
Each step needs a status, and each status change needs a timestamp,
[[+ step=3]]
because S L As are measured between timestamps.

[[T05 migration_path | id=S11 | text="automate escalation of business-critical help desk calls" | brief="Quote cards from MRI Software public pages, accessed 20 December 2026: 'automate escalation of business-critical help desk calls'; 'capture completion evidence to meet contractual commitments and reduce dispute risk'." | items="automate escalation of business-critical help desk calls; capture completion evidence to meet contractual commitments and reduce dispute risk" | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | hold=1.5 | est="1:19.3-1:55.9 (37 s)"]]

**NARRATION:** M R I Software's public material describes automated escalation of business-critical calls,
[[+ step=2 | text="capture completion evidence to meet contractual commitments and reduce dispute..."]]
locked S L A targets, real-time S L A monitoring,
and completion evidence that reduces dispute risk.
[[+ step=3]]
All of it depends on one habit: engineers record arrival
[[+ step=4]]
and completion on site, on the device, not from memory at the end of the day.
[[+ step=5]]
If arrival is typed in at five o'clock for a job attended at nine,
[[+ step=6]]
the response figure is a guess, and every report built on it inherits the guess.
[[PH photo | id=S12 | text="Timestamps, not statuses" | photo="Full-bleed: maintenance technician using a tablet beside plant equipment, face not shown" | kw="engineer with tablet; maintenance technician tablet" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="1:55.9-2:01.7 (6 s)"]]
Status discipline in the field is the foundation of every number in this video.

---

## 3. Triage in under two minutes

[[CW chapter_wipe | id=S13 | text="Chapter 3 - Triage in under two minutes" | chapter=3 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="2:01.7-2:02.3 (1 s)"]]

[[T04 architecture | id=S14 | text="Helpdesk form mock-up: location picker from the..." | brief="Helpdesk form mock-up: location picker from the hierarchy, asset field, problem type drop-down, suggested priority, contact details." | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | hold=1.5 | est="2:02.3-2:19.9 (18 s)"]]

**NARRATION:** Triage is the most important minute in reactive work.
Location picked from the hierarchy, never typed.
[[+ step=2]]
The asset linked where known, because that builds failure history.
A problem type from a controlled list.
[[+ step=3]]
And contact details for updates.

[[T06 matrix | id=S15 | text="Loss of heating" | brief="Priority matrix: default priority down the side, criticality across the top. 'Loss of heating' moves from P2 to P1 in a care home, and to P3 in a store." | items="Loss of heating" | motion="grid builds row by row; ticks, crosses and warning icons pop per cell with stagger; key column highlights" | hold=1.5 | est="2:19.9-2:37.6 (18 s)"]]

**NARRATION:** Priority shouldn't be a guess.
The problem type gives a default, and the criticality of the location adjusts it.
[[+ step=2]]
Loss of heating is urgent by default.
In a care home or a server room it becomes an emergency.
[[PH photo | id=X02 | text="Triage in under two minutes" | photo="Full-bleed: construction site with crane at dusk, no logos" | kw="construction site crane; building handover" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="2:37.6-2:40.5 (3 s)"]]
In a storage building it becomes routine.

[[T15 challenger | id=S16 | text="How many problem types is the right number?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="2:40.5-2:44.2 (4 s)"]]

**[FRENCH CHALLENGER]:** How many problem types is the right number?

[[T03 pip | id=S17 | text="About thirty." | main="answer keywords build beside the presenter" | keywords="Thirty well-chosen types beat three hundred...; Review them every six months against...; If it grows, a new type..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="2:44.2-3:00.3 (16 s)"]]

**NARRATION:** About thirty.
Thirty well-chosen types beat three hundred overlapping ones.
[[+ step=2]]
Review them every six months against real calls, and keep "other" below about three per cent.
[[+ step=3]]
If it grows, a new type is hiding in the free text.

---

## 4. Define the clock

[[CW chapter_wipe | id=S18 | text="Chapter 4 - Define the clock" | chapter=4 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="3:00.3-3:00.9 (1 s)"]]

[[T13 checklist | id=S19 | text="Response target" | brief="Four cards: 'Response target', 'Fix target', 'Clock hours', 'Clock pauses'." | items="Response target; Fix target; Clock hours; Clock pauses" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="3:00.9-3:25.1 (24 s)"]]

**NARRATION:** An S L A is a promise, and a promise needs a clock.
For each priority, agree four things.
[[+ step=2 | text="Fix target"]]
The response target.
The fix target.
[[+ step=3 | text="Clock hours"]]
The clock hours: around the clock, or working hours, with or without bank holidays.
[[+ step=4 | text="Clock pauses"]]
And the pauses: when the clock can stop, who can stop it, and who approves.

[[T07 comparison | id=S20 | text="Synthetic SLA table: P1 attend 2 h..." | brief="Synthetic SLA table: P1 attend 2 h, make safe 4 h, 24/7; P2 attend 4 h, fix 24 h, 24/7; P3 five working days; P4 twenty working days." | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | hold=1.5 | est="3:25.1-3:29.5 (4 s)"]]

**NARRATION:** Four or five priorities are enough.
[[PH photo | id=X03 | text="Define the clock" | photo="Full-bleed: small office meeting around a laptop, faces not identifiable" | kw="office meeting laptop; facilities manager laptop" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="3:29.5-3:35.3 (6 s)"]]
Write the table down and agree it with the client before you configure anything.
[[T07 comparison | id=X04 | brief="previous visual returns and continues building" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | hold=1.5 | est="3:35.3-3:56.7 (21 s)"]]
Then lock the targets, so they can't be quietly extended job by job.
[[+ step=4]]
One more rule people forget: a call logged at seven in the evening on a working-hours clock starts at eight
[[+ step=5]]
the next morning.
Write that down too, because it changes deadlines more than you'd expect.

---

## 5. Calculations: hours, holidays, pauses

[[CW chapter_wipe | id=S21 | text="Chapter 5 - Calculations: hours, holidays, pauses" | chapter=5 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="3:56.7-3:57.3 (1 s)"]]

[[T14 timeline | id=S22 | text="Calendar animation: Thursday 4 March 2027, 16:30...." | brief="Calendar animation: Thursday 4 March 2027, 16:30. Hours fill day by day: 1.5, 11.5, weekend greyed, 21.5, 31.5, 41.5, 50.0. Deadline pin: Thursday 11 March, 16:30." | motion="line draws (linear); milestones pop as named; now marker slides" | est="3:57.3-4:20.0 (23 s)"]]

**NARRATION:** Let's do the arithmetic.
A routine job, five working days, eight till six.
[[+ step=2]]
Logged on a Thursday at half past four.
[[+ step=3]]
One and a half hours on Thursday, ten on Friday, nothing at the weekend, ten a day after that.
[[+ step=4]]
The deadline is the following Thursday at half past four.
Exactly what you'd hope.

[[T13 checklist | id=S23 | text="bank holiday" | brief="Same calendar, starting Thursday 25 March 2027. Good Friday and Easter Monday shaded 'bank holiday'. Deadline pin: Monday 5 April, 16:30. A ghost pin at Thursday 1 April: 'if holidays are ignored'." | items="bank holiday; if holidays are ignored" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | est="4:20.0-4:41.1 (21 s)"]]

**NARRATION:** Now log it the day before Good Friday.
[[+ step=2 | text="if holidays are ignored"]]
Two bank holidays drop out, and the deadline moves to Monday the fifth of April.
[[+ step=3]]
A system that ignored bank holidays would say Thursday the first,
[[+ step=4]]
and a job finished on the Friday would look breached when the contract says it isn't.
[[PH photo | id=X05 | text="Calculations: hours, holidays, pauses" | photo="Full-bleed: empty hospital corridor, soft light, no people, no signage" | kw="empty hospital corridor; hospital plant room" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="4:41.1-4:49.0 (8 s)"]]
Decide which calendar applies, because England, Scotland and Northern Ireland differ, and name someone to update it every year.

[[T02 presenter | id=S24 | text="And now the one that causes..." | slot=[ADA ON SCREEN] | layout=full frame | staging="Ada at the meeting table, leaning in." | keywords="The clock pause." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="4:49.0-4:53.9 (5 s)"]]

**ADA:** And now the one that causes most arguments.
The clock pause.

[[T14 timeline | id=S25 | text="parts, approved by client" | brief="Timeline: logged Monday 08:00; arrived 10:30; paused 11:00 'parts, approved by client'; resumed Tuesday 14:00; completed 16:30. Sum: 32 h 30 min elapsed, minus 27 h paused, equals 5 h 30 min. Green 'Met'." | items="parts, approved by client; Met" | motion="line draws (linear); milestones pop as named; now marker slides" | est="4:53.9-5:19.6 (26 s)"]]

**NARRATION:** An urgent heating failure with a twenty-four-hour fix target.
[[+ step=2 | text="Met"]]
The engineer arrives, finds a failed part, and the clock is paused with the client's approval until the part arrives.
[[+ step=3]]
Thirty-two and a half hours elapsed.
Twenty-seven paused.
[[+ step=4]]
Five and a half hours on the S L A clock: met.
[[+ step=5]]
Without that approved pause, it breached by eight and a half hours.

[[T15 challenger | id=S26 | text="So who should be allowed to pause the clock?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="5:19.6-5:23.7 (4 s)"]]

**[SPANISH CHALLENGER]:** So who should be allowed to pause the clock?

[[T03 pip | id=S27 | text="Agree it in the contract." | main="answer keywords build beside the presenter" | keywords="Record a reason from a short...; A pause nobody approved shouldn't count." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="5:23.7-5:32.0 (8 s)"]]

**NARRATION:** Agree it in the contract.
Record a reason from a short list, who asked, who approved, and both timestamps.
[[KT kinetic | id=X17 | text="A pause nobody approved shouldn't count" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="5:32.0-5:34.4 (2 s)"]]
A pause nobody approved shouldn't count.

---

## 6. Escalate before the breach

[[CW chapter_wipe | id=S28 | text="Chapter 6 - Escalate before the breach" | chapter=6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="5:34.4-5:35.0 (1 s)"]]

[[T08 metric | id=S29 | text="Supervisor" | brief="Gauge for a P2 response, 4 hours: markers at 2 h 00 min (50%) and 3 h 12 min (80%), with names: 'Supervisor', 'Contract manager'." | items="Supervisor; Contract manager" | illustrative=true | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="5:35.0-5:45.8 (11 s)"]]

**NARRATION:** Escalation exists so someone senior knows before a breach, not after.
[[+ step=2 | text="Contract manager"]]
A simple pattern escalates at half and at eighty per cent of the target.
[[KT kinetic | id=X16 | text="Escalate before the breach" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="5:45.8-5:50.8 (5 s)"]]
For a four-hour response, that's two hours and three hours twelve minutes.

[[PH photo | id=S30 | text="DEMO Services (fictional): 140 escalation emails at 08:01 on Monday." | brief="Scenario card: 'DEMO Services (fictional): 140 escalation emails at 08:01 on Monday.'" | items="DEMO Services (fictional): 140 escalation emails at 08:01 on Monday." | tag="Synthetic example" | photo="Full-bleed: tidy desk with laptop and paperwork, top-down" | kw="office desk paperwork laptop; approval stamp desk" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="5:50.8-6:26.3 (36 s)"]]

**NARRATION:** In a synthetic example, a team switched on escalation at eighty per cent of the routine target.
[[+ step=2]]
On Monday morning, a hundred and forty emails arrived at one minute past eight.
[[+ step=3]]
The escalation counted elapsed hours over the weekend.
The S L A counted working hours.
[[+ step=4]]
Escalations and S L As must share one clock.
[[+ step=5]]
The fix was to recalculate the escalation points on the working calendar,
[[+ step=6]]
and to add test calls logged on a Thursday afternoon
and on the day before a bank holiday.
[[T03 pip | id=S31 | text="Every escalation has a name" | brief="Upgraded v3.1 (built from the script facts): escalation recipient table beside the presenter, using the four-hour example from this chapter" | main="Table builds row by row. Columns: Escalation point / Time on a 4-hour response / Receives it. Rows: 50% / 2 h 00 min / named helpdesk supervisor (role, with deputy); 80% / 3 h 12 min / named contract manager (role, with deputy); last row: any point / any time / shared mailbox, struck through in red with the tag 'a note to nobody'" | illustrative="Synthetic roles" | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | upgraded_v3.1=yes | est="6:26.3-6:34.2 (8 s)"]]
Name the people who receive each escalation, too.
An escalation to a shared mailbox is a note to nobody.

---

## 7. Reporting: the denominator

[[CW chapter_wipe | id=S32 | text="Chapter 7 - Reporting: the denominator" | chapter=7 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="6:34.2-6:34.8 (1 s)"]]

[[T08 metric | id=S33 | text="Completed basis: 371 ÷ 412 = 90.0%" | brief="Two calculations side by side. Left: 'Completed basis: 371 ÷ 412 = 90.0%'. Right: 'Target basis: 371 ÷ (412 + 23) = 85.3%'." | items="Completed basis: 371 ÷ 412 = 90.0%; Target basis: 371 ÷ (412 + 23) = 85.3%" | illustrative=true | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="6:34.8-6:53.8 (19 s)"]]

**NARRATION:** Four hundred and twelve routine jobs completed this month, three hundred and seventy-one on time.
Ninety per cent.
[[+ step=2 | text="Target basis: 371 ÷ (412 + 23) = 85.3%"]]
But twenty-three more are still open, already past target.
Count them, and compliance is eighty-five point three.
[[+ step=3]]
Both numbers are correct.
Only one belongs in the contract.

[[T02 presenter | id=S34 | text="Our recommendation is the target basis." | slot=[ADA ON SCREEN] | layout=full frame | staging="Ada at the table, calm, direct to camera." | keywords="A breach is reported when it..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="6:53.8-7:02.5 (9 s)"]]

**ADA:** Our recommendation is the target basis.
[[+ step=2]]
A breach is reported when it happens, not when someone finally closes the job.

[[T08 metric | id=S35 | text="without asset links: 90.4%" | brief="First-time fix calculation: (1,000 − 96 − 44) ÷ 1,000 = 86.0%. A second line greys out the 44 repeats: 'without asset links: 90.4%'." | items="without asset links: 90.4%" | illustrative=true | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="7:02.5-7:11.2 (9 s)"]]

**NARRATION:** First-time fix works the same way.
[[+ step=2]]
A thousand jobs, ninety-six follow-on visits, forty-four repeats within fourteen days: eighty-six per cent.
[[PH photo | id=X06 | text="Reporting: the denominator" | photo="Full-bleed: plant room pipes, valves and gauges, slow pan" | kw="plant room pipes and valves; HVAC plant room" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="7:11.2-7:16.1 (5 s)"]]
Without asset links, the repeats are invisible, and the figure flatters you.
[[T08 metric | id=X07 | brief="previous visual returns and continues building" | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="7:16.1-7:21.1 (5 s)"]]
Calculate the met flag once, in one place, and use it everywhere:
[[KT kinetic | id=X15 | text="Reporting: the denominator" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="7:21.1-7:26.1 (5 s)"]]
helpdesk, dashboards, the client portal, and any Microsoft Power B I layer.

[[T15 challenger | id=S36 | text="How do I know the headline figure is right before the meeting?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="7:26.1-7:31.4 (5 s)"]]

**[FRENCH CHALLENGER]:** How do I know the headline figure is right before the meeting?

[[T03 pip | id=S37 | text="Reconcile it every month with a plain..." | main="answer keywords build beside the presenter" | keywords="If you claim twenty-three breaches and..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="7:31.4-7:43.8 (12 s)"]]

**NARRATION:** Reconcile it every month with a plain list of breached jobs.
[[+ step=2]]
If you claim twenty-three breaches and the list has twenty-five rows, find the two before the client does.

---

## 8. Portals and three warnings

[[CW chapter_wipe | id=S38 | text="Chapter 8 - Portals and three warnings" | chapter=8 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="7:43.8-7:44.4 (1 s)"]]

[[T13 checklist | id=S39 | text="Too hot or too cold" | brief="Portal mock-up: plain-language choices 'Too hot or too cold', 'Something is leaking', and a red banner 'Urgent or unsafe? Call us now'." | items="Too hot or too cold; Something is leaking; Urgent or unsafe? Call us now" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="7:44.4-8:06.2 (22 s)"]]

**NARRATION:** Self-service portals cut helpdesk load.
M R I describes employee portals, and M R I Evolution Reach for clients.
[[+ step=2 | text="Something is leaking"]]
Use plain-language choices, default to the requester's own building, map each choice to a helpdesk problem type,
[[+ step=3 | text="Urgent or unsafe? Call us now"]]
and keep urgent and safety issues on a clearly signposted phone line.

[[T11 pitfall | id=S40 | text="Late status updates" | brief="Three warning cards: 'Late status updates', 'Priority inflation', 'Unapproved pauses'." | items="Late status updates; Priority inflation; Unapproved pauses" | motion="warning icon shakes once; card flips from red-tinted Pitfall to area-colour Fix" | est="8:06.2-8:24.8 (19 s)"]]

**NARRATION:** Three warnings from our synthetic scenarios.
Late status updates turn S L A reports into fiction.
[[+ step=2 | text="Priority inflation"]]
Priority inflation: in one fictional college, urgent volumes doubled in six months with no change in the estate,
[[+ step=3 | text="Unapproved pauses"]]
and urgent compliance fell from ninety-four to seventy-nine per cent.
[[PH photo | id=X08 | text="Portals and three warnings" | photo="Full-bleed: laptop showing an out-of-focus dashboard" | kw="dashboard on laptop blurred; analytics screen" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="8:24.8-8:30.6 (6 s)"]]
And unapproved pauses: a provider reported ninety-seven per cent, the client's audit found eighty-eight.
[[T11 pitfall | id=X09 | brief="previous visual returns and continues building" | motion="warning icon shakes once; card flips from red-tinted Pitfall to area-colour Fix" | est="8:30.6-8:39.7 (9 s)"]]
Sixty-one jobs had been paused for access with nobody's approval.
[[+ step=6]]
Each warning has the same cure: a written definition, a monthly review,
[[KT kinetic | id=X14 | text="Portals and three warnings" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="8:39.7-8:43.8 (4 s)"]]
and a short conversation before the numbers reach a client.

---

## 9. The SLA checklist

[[CW chapter_wipe | id=S41 | text="Chapter 9 - The SLA checklist" | chapter=9 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="8:43.8-8:44.4 (1 s)"]]

[[T13 checklist | id=S42 | text="Checklist" | brief="Checklist ticks one by one; chapter bar shows 'Checklist'." | items="Checklist" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | est="8:44.4-9:05.9 (22 s)"]]

**NARRATION:** Every step timestamped on the device.
Location from the hierarchy.
Thirty problem types and a priority matrix.
[[+ step=2]]
Response and fix targets in writing.
Clock hours, out-of-hours rule and bank holiday calendar agreed.
[[+ step=3]]
Pauses with reasons and approvals.
Targets locked.
Escalation on the same clock.
One met flag, target basis, reconciled monthly.
[[PH photo | id=X10 | text="The SLA checklist" | photo="Full-bleed: university campus buildings at dusk, no signage" | kw="university campus buildings; empty lecture hall" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="9:05.9-9:10.9 (5 s)"]]
And switch any new definitions at the start of a reporting month,
[[T13 checklist | id=X11 | brief="previous visual returns and continues building" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | est="9:10.9-9:16.3 (5 s)"]]
never in the middle, so no figure mixes old rules with new ones.

[[T15 challenger | id=S43 | text="If I could only fix one thing this month?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="9:16.3-9:20.4 (4 s)"]]

**[SPANISH CHALLENGER]:** If I could only fix one thing this month?

[[T02 presenter | id=S44 | text="Write down your clock." | slot=[ADA ON SCREEN] | layout=full frame | keywords="Hours, holidays and pauses, on one...; Everything else gets easier after that." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="9:20.4-9:27.0 (7 s)"]]

**ADA:** Write down your clock.
Hours, holidays and pauses, on one page, signed by both sides.
[[KT kinetic | id=X13 | text="Everything else gets easier after that" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="9:27.0-9:29.5 (2 s)"]]
Everything else gets easier after that.

---

## 10. Close and end card

[[CW chapter_wipe | id=S45 | text="Close" | chapter=10 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="9:29.5-9:30.1 (1 s)"]]

[[T13 checklist | id=S46 | text="Define the clock" | brief="Summary slide with three takeaways: 'Define the clock', 'Escalate on the same clock', 'One met flag, reconciled monthly'." | items="Define the clock; Escalate on the same clock; One met flag, reconciled monthly" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="9:30.1-9:49.4 (19 s)"]]

**NARRATION:** Define the clock.
Escalate on the same clock.
Calculate one met flag and reconcile it every month.
[[+ step=2 | text="Escalate on the same clock"]]
The full article, with all five worked S L A calculations,
[[+ step=3 | text="One met flag, reconciled monthly"]]
the priority matrix and a twelve-week rollout plan, is on the Sky Tecks website.
[[KT kinetic | id=X12 | text="Close" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="9:49.4-9:54.3 (5 s)"]]
Next in the series: mobile working with M R I Evolution Go.

[[EC end_card | id=S47 | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | brief="End card: 'Flavio Negri, Director and Chief Architect, SCAITECHS LTD', info@scaitechs.com, UK landline, pointers to the next video (Mobile Working With MRI Evolution Go) and the full article on the website. Disclaimer: 'Indicative information only. All organisations, targets and figures are synthetic. SLA calculations show method; your contract governs. Validate with MRI Software documentation, your licensed release notes and your own testing. SCAITECHS LTD accepts no responsibility for errors or for decisions based on this content. MRI Evolution is a product of MRI Software; SCAITECHS LTD is independent.' AI presenter notice: 'Ada is an AI-generated presenter. The voice is synthetic.'" | disclaimer="General information only, not professional advice. Examples are synthetic. SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice. SCAITECHS LTD is not affiliated with MRI Software." | ai_notice="Ada is an AI-generated presenter. The voice is synthetic." | beats=1.5;3.0;4.5 | motion="end card elements slide in staggered; disclaimer and AI-presenter label" | est="9:54.3-10:06.7 (12 s)"]]

**NARRATION:** Thanks for watching.
The presenter and voice in this video are AI-generated.
[[+ step=2]]
Examples are synthetic; always validate with M R I Software's documentation, your contract and your own testing.



## Self-check against Visual Standard v3 (generated by j09_validate.py)

| # | Rule (Visual Standard v3, long format) | Required | This file | Result |
|---|---|---|---|---|
| 1 | Narration identical to source (turns, order, words) | 0 differences | 33/33 turns, 0 differences | PASS |
| 2 | Speaker labels use presenter / [FRENCH or SPANISH CHALLENGER] | 0 | 0 legacy labels | PASS |
| 3 | Runtime (long 10 to 14.5 min) | 10:00 to 14:30 | 10:06.7 | PASS |
| 4 | Max seconds with no visual change | <= 12 s | 9.8 s (at 7:44.4) | PASS |
| 5 | Max static seconds in first 30 s | <= 4 s | 3.7 s | PASS |
| 6 | Hook: first visual + spoken line within 5 s | T01 at 0 s, speech < 5 s | T01 at 0.0 s; speech at 0.0 s | PASS |
| 7 | Title slide within 5 to 8 s of start, max 4 s | start <= 8 s, <= 4 s | 0:02.9 1.7 s | PASS |
| 8 | Animated diagrams that build (T04, T05, T10) | >= 4 | 4 | PASS |
| 9 | Animated charts or counters (T08, T09) | >= 3 | 4 | PASS |
| 10 | Photos or B-roll (licence-safe) | >= 6 | 11 | PASS |
| 11 | Code / SQL highlight panels (T12) | >= 2 (technical topics) | 0 (N/A: non-code topic, source has no code/SQL on screen; none invented) | PASS |
| 12 | Comparison tables or matrices (T06, T07) | >= 2 | 3 | PASS |
| 13 | Timeline or process animations (T14) | >= 1 | 2 | PASS |
| 14 | Kinetic typography key points (KT) | >= 6 | 6 | PASS |
| 15 | Picture-in-picture presenter moments | >= 3 | 4 | PASS |
| 16 | Challenger question cards (T15) | >= 2 | 5 | PASS |
| 17 | Distinct layout templates (T01-T15) | >= 8 | 12 (T01, T02, T03, T04, T05, T06, T07, T08, T11, T13, T14, T15) | PASS |
| 18 | Same template twice in a row (chapter wipes ignored) | 0 | 0 | PASS |
| 19 | Largest template share of runtime | < 25% | T13 21.8% | PASS |
| 20 | Visual changes per minute (worst minute) | >= 6 | 11 (average 15) | PASS |
| 21 | Max gap between pattern interrupts | <= 75 s | 54 s | PASS |
| 22 | Every scene on screen at least 1.5 s (no zero-length scenes) | 0 | 0 short | PASS |
| 23 | Kinetic typography scenes max 6 s | 0 | 0 over | PASS |
| 24 | Kinetic typography max 6 words on screen | 0 | 0 over | PASS |
| 25 | Full-bleed photo / B-roll per chapter (close excluded) | every content chapter | 9/9 chapters | PASS |
| 26 | Lint: product names in full, DB names in capitals | clean | clean | PASS |
| 27 | Lint: no retired names or unapproved challenger names | none | none | PASS |

Overall: **PASS** (27/27). Estimated runtime 10:07.1 (145 words a minute plus reading holds; the factory's word timestamps replace these estimates). Scenes: 64. Template share of runtime: T13 21.8%, PH 12.7%, T14 8.0%, T03 7.4%, T08 7.1%, T04 7.0%, T02 6.8%, T05 6.0%, T11 4.6%, T07 4.2%, KT 4.0%, T15 3.7%, T06 2.9%, EC 2.0%, CW 1.0%, T01 0.5%, TS 0.3%.

### Open points for this file
- Ada slide-narration voice: open decision (Flavio). Ada on camera = HeyGen Antonia, never cloned.
- Challenger names not approved: [FRENCH CHALLENGER] / [SPANISH CHALLENGER], provisional voices Gemini Puck / Leda.
- v3.1 upgrade: 1 of 1 former "Derived from narration" scenes now carry concrete visuals (upgraded_v3.1=yes). Gemini visual-check requests queued earlier were built on v3.0: re-queue for v3.1. The Gemini visual rubric and the Claude frame check still apply before render.
