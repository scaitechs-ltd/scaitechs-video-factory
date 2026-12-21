---
clearance: public
title: NT11 scene-cue script v3.1 (Visual Standard v3)
source: NT11_MRI_Evolution_Workflow_Automation_Script_v1.1.md (new version, Drive id in INDEX_PeerReview_Ada_SUP_BSAD_NT_v1.0.md), narration identical to that script word for word
standard: SCAITECHS Video Visual Standard v3.0 (Google Doc 1BIXWjKjfh6n6vQV9igEocVCNI_J-6vxtkxPTyZ2a8DI)
job: J09, 20 Dec 2026
method: "Automated cue pre-pass (Claude, rule-based on the catalogue trigger column, Standard 3.2 'auto-cueing'), validated by j09_validate.py. Stored as a new version; the source script is not changed. The Gemini visual rubric and Claude frame check still apply before render."
version: v3.1
supersedes: NT11_SceneCues_v3.0.md | 1bJotLUXIQ5fzPrtz4jrGXPWdYQfUXXeZ
date: 2026-12-21
changes_p2: "narration aligned word for word with the new script version | series banner and end-card pointers: episode numbers removed | est timings re-stamped; j09_validate.py presenter Ada 27/27 PASS"
---

# Workflow Automation and Optimisation in MRI Evolution: From Busy Helpdesk to Predictable Process

**Episode:** NT11. **Source format:** v2 (NARRATION / ADA / CHALLENGER lines with ON SCREEN briefs).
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

[[T01 hook_burst | id=S01 | text="Where the value is, and..." | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | sfx=whoosh | broll="Full-bleed B-roll: railway tracks at dusk, no logos" | kw="railway tracks at dusk; bus depot" | src="Pexels or Pixabay video" | motion="full-bleed B-roll with Ken Burns from frame 1; kinetic headline punches in word by word; icon pop" | est="0:00.0-0:04.1 (4 s)"]]

**NARRATION:** Workflow automation and optimisation in M R I Evolution.
[[TS title_slide | id=S02 | text="Workflow Automation and Optimisation in MRI Evolution: From Busy Helpdesk to Predictable Process" | brief="House-style title slide. Series banner: 'MRI Evolution and MRI Concept'. Title: 'Workflow Automation and Optimisation in MRI Evolution'. Board in the London room shows the SCAITECHS logo and the topic title." | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | motion="house-style title slide; elements slide in staggered 0.1 s" | est="0:04.1-0:07.4 (3 s)"]]
From a busy helpdesk to a predictable process.

---

## 1. Where the value is, and the risk

[[CW chapter_wipe | id=S03 | text="Chapter 1 - Where the value is, and the risk" | chapter=1 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="0:07.4-0:08.0 (1 s)"]]

[[T02 presenter | id=S04 | text="I'm Ada, an AI-generated presenter." | slot=[ADA ON SCREEN] | layout=split with photo | staging="Ada standing by her desk, tablet in hand; camera eases from mid-shot to close-up; AI presenter label in the corner." | lower_third="Ada, AI presenter, SCAITECHS Academy + AI-presenter label (4 s)" | photo="Right half: service desk with headsets and monitors, faces not identifiable" | kw="service desk headset office; IT support desk" | src="Pexels, Pixabay or Unsplash" | keywords="In a facilities helpdesk, workflow is...; Fewer calls chasing engineers, fewer missed..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | est="0:08.0-0:20.8 (13 s)"]]

**ADA:** I'm Ada, an AI-generated presenter.
[[+ step=2]]
In a facilities helpdesk, workflow is where the biggest
[[+ step=3]]
gains live.
[[+ step=4]]
Fewer calls chasing engineers, fewer missed service levels,
[[+ step=5]]
fewer quotes stuck in somebody's inbox.

[[T04 architecture | id=S05 | text="Three problem icons: duplicate emails, a job..." | brief="Three problem icons: duplicate emails, a job jumping status, an alert at 03:00." | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | hold=1.5 | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | est="0:20.8-0:26.9 (6 s)"]]

**NARRATION:** It's also where the most confusing problems live.
[[+ step=2]]
Duplicate emails.
[[PH photo | id=X01 | text="Where the value is, and the risk" | photo="Full-bleed: empty hospital corridor, soft light, no people, no signage" | kw="empty hospital corridor; hospital plant room" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | est="0:26.9-0:29.8 (3 s)"]]
Jobs that jump to the wrong status.
[[T04 architecture | id=X02 | brief="previous visual returns and continues building" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | hold=1.5 | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | est="0:29.8-0:56.1 (26 s)"]]
Escalations at three in the morning.
[[+ step=5]]
And a helpdesk that no longer trusts what the system does on its own.

[[+ step=6]]
**NARRATION:** In M R I Evolution, administrators can add and edit workflows without programming,
[[+ step=7]]
and workflow definitions can be exported as X M L.
[[+ step=8]]
The editor and the options depend on your release, so we'll focus on design, which doesn't.

[[T15 challenger | id=S06 | text="So where do we start? With the editor?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="0:56.1-0:59.8 (4 s)"]]

**[FRENCH CHALLENGER]:** So where do we start?
With the editor?

[[T02 presenter | id=S07 | text="Never with the editor." | slot=[ADA ON SCREEN] | layout=full frame | keywords="Start with what the word workflow..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="0:59.8-1:05.2 (5 s)"]]

**ADA:** Never with the editor.
Start with what the word workflow actually means.

---

## 2. Three kinds of workflow

[[CW chapter_wipe | id=S08 | text="Chapter 2 - Three kinds of workflow" | chapter=2 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="1:05.2-1:05.8 (1 s)"]]

[[T07 comparison | id=S09 | text="Process flow" | brief="Three columns: 'Process flow', 'Automation', 'Notification and escalation', each with an example and a red 'main risk' label." | items="Process flow; Automation; Notification and escalation; main risk" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | hold=1.5 | est="1:05.8-1:35.8 (30 s)"]]

**NARRATION:** People use one word for three things.
[[+ step=2 | text="Automation"]]
Process flow moves a record through defined states, like the life of a reactive job or a quote approval.
[[+ step=3 | text="Notification and escalation"]]
Its risk is steps that don't match real practice, so users work around them.

[[+ step=4 | text="main risk"]]
**NARRATION:** Automation is the system acting without a person: assigning an engineer, setting a priority, creating a follow-on job.
[[+ step=5]]
Its risk is hidden behaviour that nobody remembers configuring.

[[PH photo | id=S10 | text="Three kinds of workflow" | photo="Full-bleed: tidy desk with laptop and paperwork, top-down" | kw="office desk paperwork laptop; approval stamp desk" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="1:35.8-1:51.1 (15 s)"]]

**NARRATION:** And notifications and escalations tell someone something.
Their risk is noise.
[[+ step=2]]
Once people stop reading them, they're worse than useless.
[[+ step=3]]
A good design uses all three, sparingly, and every piece has an owner and a reason.

[[T15 challenger | id=S11 | text="Who should that owner be? The system administrator?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="1:51.1-1:54.8 (4 s)"]]

**[SPANISH CHALLENGER]:** Who should that owner be?
The system administrator?

[[T02 presenter | id=S12 | text="The administrator builds and documents the..." | slot=[ADA ON SCREEN] | layout=full frame | keywords="The process owner, usually the helpdesk..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="1:54.8-2:07.6 (13 s)"]]

**ADA:** The administrator builds and documents the rules.
[[+ step=2]]
The process owner, usually the helpdesk or service manager, decides what they should do,
[[+ step=3]]
and chairs a short monthly review of the measures.

---

## 3. Write the rule before you build it

[[CW chapter_wipe | id=S13 | text="Chapter 3 - Write the rule before you build it" | chapter=3 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="2:07.6-2:08.2 (1 s)"]]

[[T09 chart | id=S14 | text="Five-part rule card: Trigger, Condition, Action, Recipient..." | brief="Five-part rule card: Trigger, Condition, Action, Recipient, Exit or repeat." | illustrative=true | motion="bars grow from baseline / line draws left to right; highlight moves to the key mark; takeaway title types in" | hold=1.5 | est="2:08.2-2:29.6 (21 s)"]]

**NARRATION:** Whatever your editor looks like, almost every rule has five parts.
A trigger: when does it wake up?
[[+ step=2]]
A condition: does it apply to this record?
An action: what happens?
A recipient: who or what is affected?
[[+ step=3]]
And an exit: does it run once, repeat, or stop?

[[T04 architecture | id=S15 | text="Emergency: attend within 1 hour. Duty supervisor told if no engineer on..." | brief="Contract clause: 'Emergency: attend within 1 hour. Duty supervisor told if no engineer on site within 45 minutes.' The rule card fills in, field by field." | items="Emergency: attend within 1 hour. Duty supervisor told if no engineer on site within 45 minutes." | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | hold=1.5 | est="2:29.6-2:50.9 (21 s)"]]

**NARRATION:** Here's a synthetic contract clause.
[[+ step=2]]
Emergency jobs attended within an hour, and the duty supervisor told if nobody's on site within forty-five minutes.
[[+ step=3]]
Written as a rule: trigger at forty-five minutes after logging.
[[+ step=4]]
Condition: priority emergency, and status not on site, completed, closed or cancelled.
Action: notify.
[[PH photo | id=X03 | text="Write the rule before you build it" | photo="Full-bleed: construction site with crane at dusk, no logos" | kw="construction site crane; building handover" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="2:50.9-2:55.9 (5 s)"]]
Recipient: the duty supervisor for that site, from the rota.
Run once.

[[T05 migration_path | id=S16 | text="Three question marks appear beside the card." | brief="Three question marks appear beside the card." | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | hold=1.5 | est="2:55.9-3:18.9 (23 s)"]]

**NARRATION:** Written down, three hidden questions jump out.
How do we find the duty supervisor out of hours?
[[+ step=2]]
What if the job is downgraded at forty minutes?
[[+ step=3]]
And what if it's logged at ten to midnight, and the email arrives when nobody reads email?
[[+ step=4]]
Each needs an answer before anyone builds anything.

[[T15 challenger | id=S17 | text="Isn't that slower than just building it?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="3:18.9-3:22.2 (3 s)"]]

**[FRENCH CHALLENGER]:** Isn't that slower than just building it?

[[T02 presenter | id=S18 | text="By about ten minutes." | slot=[ADA ON SCREEN] | layout=full frame | keywords="And it saves the week you'd..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="3:22.2-3:30.9 (9 s)"]]

**ADA:** By about ten minutes.
[[+ step=2]]
And it saves the week you'd spend explaining why the rule woke up the wrong person.

---

## 4. Process first: what not to automate

[[CW chapter_wipe | id=S19 | text="Chapter 4 - Process first: what not to automate" | chapter=4 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="3:30.9-3:31.5 (1 s)"]]

[[T04 architecture | id=S20 | text="Hand-drawn process map of a reactive job..." | brief="Hand-drawn process map of a reactive job, with phone and spreadsheet icons outside the system. Queues, re-keying and chasing marked in three colours." | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | hold=1.5 | est="3:31.5-3:55.3 (24 s)"]]

**NARRATION:** Most workflow failures are process failures.
[[+ step=2]]
The rule did exactly what it was told; it was told the wrong thing.
[[+ step=3]]
So sit with the helpdesk, a supervisor and an engineer,
[[+ step=4]]
and draw what really happens, including the phone calls and spreadsheets.
[[+ step=5]]
Then mark where work waits, where people re-key, and where they chase.

[[T07 comparison | id=S21 | text="Decision table: pain point, automate yes, partly..." | brief="Decision table: pain point, automate yes, partly or no, better fix." | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | hold=1.5 | est="3:55.3-4:03.8 (9 s)"]]

**NARRATION:** Not every pain point deserves automation.
Engineers forgetting cause codes?
Make the field mandatory at completion.
[[PH photo | id=X04 | text="Process first: what not to automate" | photo="Full-bleed: team at a whiteboard, faces not identifiable" | kw="office team meeting table; whiteboard planning" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="4:03.8-4:09.6 (6 s)"]]
Two teams arguing over who owns roof leaks?
That's a decision, not a rule.
[[T07 comparison | id=X05 | brief="previous visual returns and continues building" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | est="4:09.6-4:18.7 (9 s)"]]
A monthly report compiled by hand?
That's a scheduled report.
Automate the waiting and the chasing.
[[+ step=4]]
Fix the rest where it belongs.

[[T15 challenger | id=S22 | text="And once we know what to automate?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="4:18.7-4:22.0 (3 s)"]]

**[SPANISH CHALLENGER]:** And once we know what to automate?

[[T03 pip | id=S23 | text="Draw the target process, and label every..." | main="answer keywords build beside the presenter" | keywords="That one page becomes your documentation.; When someone asks why a job..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="4:22.0-4:34.4 (12 s)"]]

**NARRATION:** Draw the target process, and label every automated step with its rule number.
That one page becomes your documentation.
[[+ step=2]]
When someone asks why a job was reassigned at midnight,
[[KT kinetic | id=X15 | text="Process first: what not to automate" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="4:34.4-4:38.5 (4 s)"]]
the answer is on the drawing, not in somebody's memory.

---

## 5. Patterns: assignment and escalation

[[CW chapter_wipe | id=S24 | text="Chapter 5 - Patterns: assignment and escalation" | chapter=5 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="4:38.5-4:39.1 (1 s)"]]

[[T05 migration_path | id=S25 | text="Assignment flow: Problem code → Trade; Location..." | brief="Assignment flow: Problem code → Trade; Location → Patch; Time → In hours or on-call rota; No resource → Approved supplier; Helpdesk override with reason." | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | est="4:39.1-4:59.4 (20 s)"]]

**NARRATION:** Two patterns appear in almost every contract.
First, intelligent assignment.
[[+ step=2]]
Derive the trade from the problem code, the team from the location, and in-hours or on-call from the time.
[[+ step=3]]
If nobody internal is available, go to the approved supplier.
And always let the helpdesk override, with a reason.

[[T13 checklist | id=S26 | text="team" | brief="Red cross over a single named engineer; green tick over 'team', 'rota', 'role'." | items="team; rota; role" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="4:59.4-5:12.1 (13 s)"]]

**NARRATION:** The classic mistake is assigning to named people.
[[+ step=2 | text="rota"]]
When someone goes on holiday, jobs disappear into an inbox nobody reads.
Assign to teams, rotas and roles.

[[T08 metric | id=S27 | text="Escalation ladder: 50% team leader, on screen..." | brief="Escalation ladder: 50% team leader, on screen; 75% duty supervisor, email and SMS; 100% contract manager, daily digest; statutory failure, head of service." | illustrative=true | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="5:12.1-5:20.7 (9 s)"]]

**NARRATION:** Second, the escalation ladder.
[[+ step=2]]
At half the target time with no engineer accepted, the team leader sees it on screen.
[[PH photo | id=X06 | text="Patterns: assignment and escalation" | photo="Full-bleed: tidy desk with laptop and paperwork, top-down" | kw="office desk paperwork laptop; approval stamp desk" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="5:20.7-5:26.1 (5 s)"]]
At three quarters, the duty supervisor gets an email and a text message.
[[T08 metric | id=X07 | brief="previous visual returns and continues building" | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="5:26.1-5:33.6 (7 s)"]]
Only then, at failure, the contract manager, ideally in a daily digest.
The first two steps prevent failures.
[[KT kinetic | id=X14 | text="The third only reports one" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="5:33.6-5:35.6 (2 s)"]]
The third only reports one.

[[T15 challenger | id=S28 | text="And quotes?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | hold=0.4 | est="5:35.6-5:37.3 (2 s)"]]

**[FRENCH CHALLENGER]:** And quotes?

[[T03 pip | id=S29 | text="Reminder to the approver at forty-eight hours..." | main="answer keywords build beside the presenter" | keywords="And keep approval limits in one..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="5:37.3-5:48.8 (12 s)"]]

**NARRATION:** Reminder to the approver at forty-eight hours, escalation at five working days.
[[+ step=2]]
And keep approval limits in one table, not in a separate rule for every approver.

---

## 6. Notifications: less is more

[[CW chapter_wipe | id=S30 | text="Chapter 6 - Notifications: less is more" | chapter=6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="5:48.8-5:49.4 (1 s)"]]

[[T02 presenter | id=S31 | text="Let's talk about the inbox." | slot=[ADA ON SCREEN] | layout=full frame | staging="Ada seated at the meeting table; board with logo and topic title in focus behind her." | keywords="Every notification should ask the reader...; If it doesn't, it belongs on..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="5:49.4-5:58.9 (10 s)"]]

**ADA:** Let's talk about the inbox.
Every notification should ask the reader to do something.
[[+ step=2]]
If it doesn't, it belongs on a dashboard.

[[T09 chart | id=S32 | text="Job logged" | brief="Bar chart: 410 emails a week, split by rule. Bars for 'Job logged' and 'Job completed' fade out; 'Target failed' becomes 'Daily digest'; two bars remain." | items="Job logged; Job completed; Target failed; Daily digest" | illustrative=true | motion="bars grow from baseline / line draws left to right; highlight moves to the key mark; takeaway title types in" | est="5:58.9-6:21.3 (22 s)"]]

**NARRATION:** A synthetic contract manager receives four hundred and ten workflow emails a week.
[[+ step=2 | text="Job completed"]]
Three hundred of them are "job logged" and "job completed".
[[+ step=3 | text="Target failed"]]
No action needed, so they move to a dashboard and a weekly report.
[[+ step=4 | text="Daily digest"]]
Seventy individual failure emails become one daily digest.
What's left, around fifty-five a week, all need action.
[[KT kinetic | id=X13 | text="Notifications: less is more" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="6:21.3-6:24.6 (3 s)"]]
And the contract manager starts reading them again.

[[T04 architecture | id=S33 | text="EMERGENCY – North Park N-B 02 – no engineer on site – 45 min" | brief="Example subject line: 'EMERGENCY – North Park N-B 02 – no engineer on site – 45 min'." | items="EMERGENCY – North Park N-B 02 – no engineer on site – 45 min" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="6:24.6-6:52.7 (28 s)"]]

**NARRATION:** Write subject lines that say what, where, how late, and what to do.
Send to roles, not names.
[[+ step=2]]
And respect the hour: out-of-hours alerts go by text to the person on call,
[[+ step=3]]
not by email to an empty office.

**NARRATION:** Count notifications per recipient every month, and agree a threshold.
[[+ step=4]]
When someone crosses it, review the rules that feed them, before they set up an inbox filter.

[[PH photo | id=S34 | text="Notifications: less is more" | photo="Full-bleed: small office meeting around a laptop, faces not identifiable" | kw="office meeting laptop; facilities manager laptop" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="6:52.7-7:06.3 (14 s)"]]

**NARRATION:** One more rule: never test on real people.
Point test notifications at a test mailbox.
[[+ step=2]]
Forty escalation emails to a client's head of estates is a story that gets told for years.

---

## 7. Optimising what's already live

[[CW chapter_wipe | id=S35 | text="Chapter 7 - Optimising what's already live" | chapter=7 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="7:06.3-7:06.9 (1 s)"]]

[[T07 comparison | id=S36 | text="last fired" | brief="Rule inventory table with a 'last fired' column; rows unused for twelve months greyed out." | items="last fired" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | est="7:06.9-7:22.2 (15 s)"]]

**NARRATION:** Most of you inherit workflow rather than design it.
Optimisation is a loop.
[[+ step=2]]
First, inventory every active rule, with its owner and the last time it fired.
[[+ step=3]]
Rules silent for a year are candidates for retirement.

[[T13 checklist | id=S37 | text="Two rules set priority" | brief="Conflict cards: 'Two rules set priority', 'Auto-assign undoes helpdesk', 'Chain reaction', 'Old and new escalation both live'." | items="Two rules set priority; Auto-assign undoes helpdesk; Chain reaction; Old and new escalation both live" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="7:22.2-7:36.1 (14 s)"]]

**NARRATION:** Second, look for conflicts.
Two rules setting the same field.
[[+ step=2 | text="Auto-assign undoes helpdesk"]]
An auto-assign rule that re-fires and undoes the helpdesk's reassignment.
Chain reactions.
Old and new escalations both still live.

[[T04 architecture | id=S38 | text="Measures: time to assign, time to accept..." | brief="Measures: time to assign, time to accept, escalation rate, override rate, quote approval time, re-open rate." | pip=Ada | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="7:36.1-7:48.1 (12 s)"]]

**NARRATION:** Third, measure.
Time to assign, override rate, escalation rate, quote approval time.
[[+ step=2]]
If you report in Power B I, extract the status history, not just the current status.
[[PH photo | id=X08 | text="Optimising what's already live" | photo="Full-bleed: university campus buildings at dusk, no signage" | kw="university campus buildings; empty lecture hall" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="7:48.1-7:53.1 (5 s)"]]
Then change one thing, and measure again, for two to four weeks,
[[T04 architecture | id=X09 | brief="previous visual returns and continues building" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="7:53.1-7:56.4 (3 s)"]]
so you know which change made the difference.

[[T08 metric | id=S39 | text="Override rate by trade: electrical 70%, others..." | brief="Override rate by trade: electrical 70%, others under 15%; after the fix, electrical 12%." | illustrative=true | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="7:56.4-8:12.5 (16 s)"]]

**NARRATION:** In one synthetic team, thirty-eight per cent of auto-assignments were overridden.
By trade, electrical stood at seventy per cent.
[[+ step=2]]
The team had split into small power and high voltage specialists, but the rule still knew one electrical trade.
[[KT kinetic | id=X12 | text="Optimising what's already live" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="8:12.5-8:17.5 (5 s)"]]
One new problem code split, and overrides fell to twelve per cent.

---

## 8. Out of hours and the mobile app

[[CW chapter_wipe | id=S40 | text="Chapter 8 - Out of hours and the mobile app" | chapter=8 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="8:17.5-8:18.1 (1 s)"]]

[[T14 timeline | id=S41 | text="Out-of-hours path: calendar check → on-call rota..." | brief="Out-of-hours path: calendar check → on-call rota → app task and SMS → 15 min second on-call → 30 min phone call to duty manager → 07:00 filtered list for the helpdesk." | motion="line draws (linear); milestones pop as named; now marker slides" | est="8:18.1-8:44.5 (26 s)"]]

**NARRATION:** Out of hours is where rules are tested for real.
Check the contract's working calendar.
[[+ step=2]]
Assign from the on-call rota.
Tell the engineer by app task and text.
[[+ step=3]]
No acceptance in fifteen minutes, try the second on call.
At thirty, a phone call to the duty manager.
[[+ step=4]]
And at seven in the morning, the helpdesk sees a list of everything that happened overnight.

[[PH photo | id=S42 | text="Out of hours and the mobile app" | photo="Full-bleed: maintenance technician using a tablet beside plant equipment, face not shown" | kw="engineer with tablet; maintenance technician tablet" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="8:44.5-8:59.4 (15 s)"]]

**NARRATION:** In our synthetic example, the weakest link wasn't the rule.
It was the rota.
[[+ step=2]]
A perfect rule pointing at an out-of-date rota is worse than no rule,
[[+ step=3]]
because everyone assumes the system has it covered.

[[T11 pitfall | id=S43 | text="Jobs with 'On site' set by engineer: 72%" | brief="Gauge: 'Jobs with 'On site' set by engineer: 72%'. Warning label: 'Fix adoption first'." | items="Jobs with 'On site' set by engineer: 72%; Fix adoption first" | motion="warning icon shakes once; card flips from red-tinted Pitfall to area-colour Fix" | est="8:59.4-9:18.9 (19 s)"]]

**NARRATION:** Many rules depend on engineers updating status on the mobile app.
[[+ step=2 | text="Fix adoption first"]]
If adoption is poor, escalations fire on jobs that are actually progressing.
So measure app adoption first.
[[+ step=3]]
If fewer than about nine in ten jobs have an on site status, fix that before adding rules.

[[T15 challenger | id=S44 | text="What about alarms from the building management system?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="9:18.9-9:22.6 (4 s)"]]

**[SPANISH CHALLENGER]:** What about alarms from the building management system?

[[T02 presenter | id=S45 | text="Make sure the same alarm arriving..." | slot=[ADA ON SCREEN] | layout=full frame | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="9:22.6-9:27.5 (5 s)"]]

**ADA:** Make sure the same alarm arriving twice can't create two jobs,
[[KT kinetic | id=X11 | text="Out of hours and the mobile" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="9:27.5-9:31.7 (4 s)"]]
and that failed messages land somewhere visible, with an owner.

---

## 9. Checklist, close and end card

[[CW chapter_wipe | id=S46 | text="Close" | chapter=9 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="9:31.7-9:32.3 (1 s)"]]

[[T13 checklist | id=S47 | text="Process before rules" | brief="Summary slide with three takeaways: 'Process before rules', 'Roles, not names', 'Escalate before failure, then measure'." | items="Process before rules; Roles, not names; Escalate before failure, then measure" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="9:32.3-9:51.5 (19 s)"]]

**NARRATION:** Process before rules.
Roles, not names.
Escalate before failure, then measure and refine.
[[+ step=2 | text="Roles, not names"]]
The full article, with the workflow register, the patterns and the checklist, is on the Sky Tecks website.
[[+ step=3 | text="Escalate before failure, then measure"]]
Coming up on the channel: the mobilisation toolkit, and how Excel
[[KT kinetic | id=X10 | text="Close" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="9:51.5-9:56.5 (5 s)"]]
and Word templates get a new contract off to a clean start.

[[EC end_card | id=S48 | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | brief="End card: 'Flavio Negri, Director and Chief Architect, SCAITECHS LTD', info@scaitechs.com, pointers to the MRI Evolution Configuration video and the Mobilisation Toolkit video on the channel and website. Disclaimer: 'Indicative information only. Examples and figures are synthetic. Validate with vendor documentation and your own testing. SCAITECHS LTD is not affiliated with MRI Software and accepts no responsibility for errors or for decisions based on this content.' AI presenter notice: 'Ada is an AI-generated presenter. The voice is synthetic.'" | disclaimer="General information only, not professional advice. Examples are synthetic. SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice. SCAITECHS LTD is not affiliated with MRI Software." | ai_notice="Ada is an AI-generated presenter. The voice is synthetic." | beats=1.5;3.0;4.5 | motion="end card elements slide in staggered; disclaimer and AI-presenter label" | est="9:56.5-10:07.3 (11 s)"]]

**NARRATION:** Thanks for watching.
The presenter and voice in this video are AI-generated.
[[+ step=2]]
Examples are synthetic; always validate with the vendor's documentation and your own testing.



## Self-check against Visual Standard v3 (generated by j09_validate.py)

| # | Rule (Visual Standard v3, long format) | Required | This file | Result |
|---|---|---|---|---|
| 1 | Narration identical to source (turns, order, words) | 0 differences | 41/41 turns, 0 differences | PASS |
| 2 | Speaker labels use presenter / [FRENCH or SPANISH CHALLENGER] | 0 | 0 legacy labels | PASS |
| 3 | Runtime (long 10 to 14.5 min) | 10:00 to 14:30 | 10:07.3 | PASS |
| 4 | Max seconds with no visual change | <= 12 s | 9.3 s (at 2:08.2) | PASS |
| 5 | Max static seconds in first 30 s | <= 4 s | 1.5 s | PASS |
| 6 | Hook: first visual + spoken line within 5 s | T01 at 0 s, speech < 5 s | T01 at 0.0 s; speech at 0.0 s | PASS |
| 7 | Title slide within 5 to 8 s of start, max 4 s | start <= 8 s, <= 4 s | 0:04.1 3.3 s | PASS |
| 8 | Animated diagrams that build (T04, T05, T10) | >= 4 | 9 | PASS |
| 9 | Animated charts or counters (T08, T09) | >= 3 | 5 | PASS |
| 10 | Photos or B-roll (licence-safe) | >= 6 | 10 | PASS |
| 11 | Code / SQL highlight panels (T12) | >= 2 (technical topics) | 0 (N/A: non-code topic, source has no code/SQL on screen; none invented) | PASS |
| 12 | Comparison tables or matrices (T06, T07) | >= 2 | 4 | PASS |
| 13 | Timeline or process animations (T14) | >= 1 | 1 | PASS |
| 14 | Kinetic typography key points (KT) | >= 6 | 6 | PASS |
| 15 | Picture-in-picture presenter moments | >= 3 | 3 | PASS |
| 16 | Challenger question cards (T15) | >= 2 | 6 | PASS |
| 17 | Distinct layout templates (T01-T15) | >= 8 | 12 (T01, T02, T03, T04, T05, T07, T08, T09, T11, T13, T14, T15) | PASS |
| 18 | Same template twice in a row (chapter wipes ignored) | 0 | 0 | PASS |
| 19 | Largest template share of runtime | < 25% | T04 19.9% | PASS |
| 20 | Visual changes per minute (worst minute) | >= 6 | 10 (average 16) | PASS |
| 21 | Max gap between pattern interrupts | <= 75 s | 34 s | PASS |
| 22 | Every scene on screen at least 1.5 s (no zero-length scenes) | 0 | 0 short | PASS |
| 23 | Kinetic typography scenes max 6 s | 0 | 0 over | PASS |
| 24 | Kinetic typography max 6 words on screen | 0 | 0 over | PASS |
| 25 | Full-bleed photo / B-roll per chapter (close excluded) | every content chapter | 8/8 chapters | PASS |
| 26 | Lint: product names in full, DB names in capitals | clean | clean | PASS |
| 27 | Lint: no retired names or unapproved challenger names | none | none | PASS |

Overall: **PASS** (27/27). Estimated runtime 10:07.3 (145 words a minute plus reading holds; the factory's word timestamps replace these estimates). Scenes: 54. Template share of runtime: T04 19.9%, PH 11.2%, T07 10.4%, T02 8.9%, T13 7.5%, T09 7.2%, T05 7.1%, T08 5.3%, T14 4.4%, KT 3.9%, T03 3.9%, T11 3.2%, T15 3.2%, EC 1.8%, CW 0.9%, T01 0.7%, TS 0.5%.

### Open points for this file
- Ada slide-narration voice: open decision (Flavio). Ada on camera = HeyGen Antonia, never cloned.
- Challenger names not approved: [FRENCH CHALLENGER] / [SPANISH CHALLENGER], provisional voices Gemini Puck / Leda.
- Automated pre-pass: scenes marked "Derived from narration" were added where the source had no visual brief, to meet the v3 counts; the counters only show figures spoken in the script. Check them in the Gemini visual rubric and the Claude frame check before render.

### Peer review P2 (21 Dec 2026)
- Re-validated after peer-review fixes: 27/27 PASS (j09_validate.py, presenter Ada). Changes: narration aligned word for word with the new script version; series banner and end-card pointers: episode numbers removed; est timings re-stamped; j09_validate.py presenter Ada 27/27 PASS
