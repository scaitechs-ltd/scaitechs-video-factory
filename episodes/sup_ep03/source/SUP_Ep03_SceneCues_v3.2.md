---
clearance: public
title: SUP_Ep03 scene-cue script v3.2 (Visual Standard v3)
source: SUP_Ep03_Script_v2.2.md (new version, Drive id in INDEX_PeerReview_Ada_SUP_BSAD_NT_v1.0.md), narration identical to that script word for word
standard: SCAITECHS Video Visual Standard v3.0 (Google Doc 1BIXWjKjfh6n6vQV9igEocVCNI_J-6vxtkxPTyZ2a8DI)
job: J09, 20 Dec 2026; v3.1 upgrade 21 Dec 2026 (day-run worker D5)
upgrade: "v3.1 replaces every scene marked Derived from narration with a concrete visual (diagram, comparison, payload table, code or config window, timeline, checklist) built only from facts in the source script; upgraded scenes carry upgraded_v3.1=yes. Narration unchanged word for word. v3.0 is kept unchanged."
method: "Automated cue pre-pass (Claude, rule-based on the catalogue trigger column, Standard 3.2 'auto-cueing'), validated by j09_validate.py. Stored as a new version; the source script is not changed. The Gemini visual rubric and Claude frame check still apply before render."
version: v3.2
supersedes: SUP_Ep03_SceneCues_v3.1.md | 1qHKJ321aDhVmww5jMgpouXJfXYFI2ydK
date: 2026-12-21
changes_p2: "narration aligned word for word with the new script version | 'in episode one' replaced by a reference to the level one to level three support video | stray ',.' punctuation in the opening line fixed | 'sequel server' written as SQL SERVER (pronunciation table keeps the spoken form) | episode number removed from the title line | end card (EC) scene added for the closing disclaimer, with the MRI non-affiliation line; stray build steps over the closing photo removed | est timings re-stamped; j09_validate.py presenter Ada 27/27 PASS"
---

# Worked Example: Month-End Report Failure in MRI Evolution and Microsoft Power BI

**Episode:** SUP_Ep03. **Source format:** R01 (paragraph narration, one SCREEN per chapter with word-for-word anchors).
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

## 1. The morning it is due

[[T01 hook_burst | id=S01 | text="The morning it is due" | beats=0.8;1.6;2.4;3.2;4.0 | sfx=whoosh | broll="Full-bleed B-roll: service desk with headsets and monitors, faces not identifiable" | kw="service desk headset office; IT support desk" | src="Pexels or Pixabay video" | motion="full-bleed B-roll with Ken Burns from frame 1; kinetic headline punches in word by word; icon pop" | est="0:00.0-0:04.5 (5 s)"]]

**NARRATION:** Month-end is when a CAF M platform is judged by
[[TS title_slide | id=S02 | text="Worked Example: Month-End Report Failure in MRI Evolution and Microsoft Power BI" | brief="House-style title slide (made by the factory): series banner, episode title, SCAITECHS logo" | beats=1.2;2.4 | motion="house-style title slide; elements slide in staggered 0.1 s" | est="0:04.5-0:07.0 (2 s)"]]
people who never log into it.
[[CW chapter_wipe | id=S03 | text="Chapter 1 - The morning it is due" | chapter=1 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="0:07.0-0:07.6 (1 s)"]]
[[T02 presenter | id=S04 | text="Contract managers, finance teams and customers..." | slot=[ADA ON SCREEN] | layout=split with photo | lower_third="Ada, AI presenter, SCAITECHS Academy + AI-presenter label (4 s)" | photo="Right half: small office meeting around a laptop, faces not identifiable" | kw="office meeting laptop; facilities manager laptop" | src="Pexels, Pixabay or Unsplash" | keywords="If those numbers are wrong on..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="0:07.6-0:20.4 (13 s)"]]
Contract managers, finance teams and customers see the system
[[+ step=2]]
only through its reports.
[[+ step=3]]
If those numbers are wrong on the day they
[[+ step=4]]
are due, every screen working perfectly does not help.

[[T14 timeline | id=S05 | text="Organisation B, working day 3" | brief="cards screen, heading 'Organisation B, working day 3': Headline measure: Tasks completed within target, usual range 92 to 96%; The figure: 41% on the due date, review meeting next morning; Priority: P2: key deliverable failing, platform otherwise working" | items="Headline measure: Tasks completed within target, usual range 92 to 96%; The figure: 41% on the due date, review meeting next morning; Priority: P2: key deliverable failing, platform otherwise working" | motion="line draws (linear); milestones pop as named; now marker slides" | hold=1.5 | est="0:20.4-0:32.3 (12 s)"]]

**NARRATION:** Here is our synthetic setting.
[[+ step=2]]
A fictional facilities management provider,
[[+ step=3]]
Organisation B, uses MRI Evolution for helpdesk
[[+ step=4]]
and task management across a multi-site contract.
[[PH photo | id=X01 | text="The morning it is due" | photo="Full-bleed: small office meeting around a laptop, faces not identifiable" | kw="office meeting laptop; facilities manager laptop" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="0:32.3-0:40.1 (8 s)"]]
On the third working day of each month it sends a Microsoft Power BI contract report to its customer.
[[T14 timeline | id=X02 | brief="previous visual returns and continues building" | motion="line draws (linear); milestones pop as named; now marker slides" | est="0:40.1-0:58.3 (18 s)"]]
The headline measure is
[[+ step=7 | text="Headline measure"]]
tasks completed within target.
On the morning it is due, the contract manager opens the dashboard and
[[+ step=8 | text="The figure"]]
sees forty-one per cent, against a usual range of ninety-two to ninety-six.
[[+ step=9]]
The customer review meeting is at ten o'clock the next morning.

[[T15 challenger | id=S06 | text="So is that a P one, with the customer about to see..." | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="0:58.3-1:04.1 (6 s)"]]

**[FRENCH CHALLENGER]:** So is that a P one, with the customer about to see it?

[[T03 pip | id=S07 | text="It is a P two." | main="answer keywords build beside the presenter" | keywords="The platform works and engineers are...; That is exactly the example we..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="1:04.1-1:24.8 (21 s)"]]

**NARRATION:** It is a P two.
[[+ step=2]]
The platform works and engineers are working normally, but a key contractual deliverable is failing on its due date,
[[+ step=3]]
with no acceptable workaround.
That is exactly the example we used to define P two in the video on level one to level three support.

---

## 2. Protect the deadline

[[CW chapter_wipe | id=S08 | text="Chapter 2 - Protect the deadline" | chapter=2 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="1:24.8-1:25.4 (1 s)"]]

[[PH photo | id=S09 | text="Protect the deadline" | photo="Full-bleed: laptop showing an out-of-focus dashboard" | kw="dashboard on laptop blurred; analytics screen" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="1:25.4-1:40.3 (15 s)"]]

**NARRATION:** On a due date, support has two jobs pulling in opposite directions:
[[+ step=2]]
find the real cause, and get a correct report out on time.
[[+ step=3]]
A good P two response separates them in the first hour.

[[T04 architecture | id=S10 | text="Two tracks, one decision point" | brief="flow screen, heading 'Two tracks, one decision point': Deadline track: Three-sentence holding message, no causes guessed; Diagnosis track: Levels 2 and 3 find the cause without pressure; Decision at 13:00: Release reconciled, or mark the measure under review" | items="Deadline track: Three-sentence holding message, no causes guessed; Diagnosis track: Levels 2 and 3 find the cause without pressure; Decision at 13:00: Release reconciled, or mark the measure under review" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="1:40.3-2:03.4 (23 s)"]]

**NARRATION:** On the deadline track, the contract manager
[[+ step=2 | text="Deadline track"]]
sends a holding message of three sentences.
[[+ step=3]]
One figure is being validated against the source system, the report will follow this afternoon,
[[+ step=4]]
and nothing is needed from the customer.
It says nothing about causes, because none is known yet.
[[+ step=5]]
On the diagnosis track, level two and level three
[[T03 pip | id=X15 | text="work on the cause without any..." | pip=Ada | main="current visual continues; presenter PiP slides in" | sfx=tick | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="2:03.4-2:20.4 (17 s)"]]
work on the cause without any pressure to publish a guess.
And
[[+ step=7 | text="Decision at 13:00"]]
a decision point is agreed for one o'clock, when the service owner chooses between releasing a reconciled report
[[+ step=8]]
or releasing it with that measure clearly marked as under review.

[[PH photo | id=S11 | text="Protect the deadline" | photo="Full-bleed: empty hospital corridor, soft light, no people, no signage" | kw="empty hospital corridor; hospital plant room" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="2:20.4-2:29.9 (10 s)"]]

**NARRATION:** That decision point prevents the worst outcome of all: a rushed number at eleven that has to be corrected again
[[+ step=2]]
at four.

[[T15 challenger | id=S12 | text="Doesn't a holding message make us look as if we have lost..." | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="2:29.9-2:35.7 (6 s)"]]

**[SPANISH CHALLENGER]:** Doesn't a holding message make us look as if we have lost control?

[[T03 pip | id=S13 | text="It does the opposite, because a short..." | main="answer keywords build beside the presenter" | keywords="What damages trust is a second..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="2:35.7-2:48.9 (13 s)"]]

**NARRATION:** It does the opposite, because a short, calm message before the customer notices shows that you check your own work.
[[+ step=2]]
What damages trust is a second correction in the same week.

---

## 3. Level one in thirty-five minutes

[[CW chapter_wipe | id=S14 | text="Chapter 3 - Level 1: 35 minutes" | chapter=3 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="2:48.9-2:49.5 (1 s)"]]

[[T14 timeline | id=S15 | text="Level 1 triage" | brief="check screen, heading 'Level 1 triage': Ruled out refresh: Scheduled refresh succeeded at 02:14; Evidence log: Screenshot, refresh entry, last month's report; Recent change: New task category two weeks earlier; Routed with context: Level 2, Level 3 alerted, category first" | items="Ruled out refresh: Scheduled refresh succeeded at 02:14; Evidence log: Screenshot, refresh entry, last month's report; Recent change: New task category two weeks earlier; Routed with context: Level 2, Level 3 alerted, category first" | motion="line draws (linear); milestones pop as named; now marker slides" | hold=1.5 | est="2:49.5-3:12.1 (23 s)"]]

**NARRATION:** Level one did four useful things in thirty-five minutes.
It
[[+ step=2 | text="Ruled out refresh"]]
ruled out the obvious: the refresh history showed a successful scheduled refresh at fourteen minutes past two,
[[+ step=3]]
so this was not a refresh failure.
It
[[+ step=4 | text="Evidence log"]]
collected evidence into an evidence log: a screenshot of the measure with the filters visible,
[[T03 pip | id=X16 | text="the refresh history entry, and last..." | pip=Ada | main="current visual continues; presenter PiP slides in" | sfx=tick | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="3:12.1-3:29.1 (17 s)"]]
the refresh history entry, and last month's issued report at ninety-four point six per cent.
It
[[+ step=6 | text="Recent change"]]
asked about recent changes, and the contract manager mentioned a new task category added in MRI Evolution two weeks earlier
[[+ step=7]]
for a new service line.
[[PH photo | id=S16 | text="Level 1: 35 minutes" | photo="Full-bleed: university campus buildings at dusk, no signage" | kw="university campus buildings; empty lecture hall" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="3:29.1-3:38.2 (9 s)"]]
And it
[[+ step=2 | text="Routed with context"]]
routed the ticket to level two, with level three reporting alerted,
[[+ step=3]]
and that new category in the very first line.

[[T15 challenger | id=S17 | text="Why does the first line of the ticket matter so much?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="3:38.2-3:43.1 (5 s)"]]

**[FRENCH CHALLENGER]:** Why does the first line of the ticket matter so much?

[[T03 pip | id=S18 | text="Because the next person reads the first..." | main="answer keywords build beside the presenter" | keywords="A new category two weeks ago...; The evidence log also becomes the..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="3:43.1-3:48.9 (6 s)"]]

**NARRATION:** Because the next person reads the first line and decides where to look.
[[T08 metric | id=X12 | text="2 weeks" | brief="Counter for the figure spoken here: '2 weeks' (A new category two weeks ago points straight at the cause.)" | illustrative=true | sfx=tick | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="3:48.9-3:53.5 (5 s)"]]
A new category two weeks ago points straight at the cause.
[[T03 pip | id=X13 | brief="previous visual returns and continues building" | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="3:53.5-3:58.4 (5 s)"]]
The evidence log also becomes the appendix of the root cause note.

---

## 4. The missing target

[[CW chapter_wipe | id=S19 | text="Chapter 4 - The missing target" | chapter=4 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="3:58.4-3:59.0 (1 s)"]]

[[PH photo | id=S20 | text="The missing target" | photo="Full-bleed: high-rise residential block exterior, looking up, no signage" | kw="high-rise residential building exterior; apartment tower" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="3:59.0-4:32.1 (33 s)"]]

**NARRATION:** Level two checked the platform first.
The new category was set up correctly in MRI Evolution,
[[+ step=2]]
its tasks were being raised and completed, and most were finished well inside the target the contract manager expected.
[[+ step=3]]
So the platform was not the problem.

**NARRATION:** Level three opened the Microsoft Power BI semantic model.
[[+ step=4]]
The target for each task comes from a lookup table of categories
[[+ step=5]]
and target hours, maintained by hand by the reporting team,
outside the CAF M configuration.
[[T04 architecture | id=S21 | text="Where the target comes from" | brief="Upgraded v3.1 (built from the script facts): lineage diagram of the contract measure, with the gap in the hand-maintained lookup" | nodes="MRI Evolution tasks (new category raised and completed); Reporting store; Microsoft Power BI semantic model; Target lookup table: category and target hours (maintained by hand, outside the CAFM configuration); Measure: within target; Headline percentage" | edges="MRI Evolution tasks -> Reporting store -> Microsoft Power BI semantic model -> Measure: within target -> Headline percentage; Target lookup table -> Microsoft Power BI semantic model" | payload="Target lookup rows (synthetic): Reactive urgent / 4 h; Reactive routine / 72 h; Planned statutory / 168 h; NEW CATEGORY / (missing, red empty row)" | highlight="on 'missing from it' the empty lookup row flashes red; the measure node shows 'no target = not within target' in red" | illustrative="Synthetic categories and targets" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | upgraded_v3.1=yes | est="4:32.1-4:41.2 (9 s)"]]
The new category was missing from it.
[[+ step=2]]
Its tasks had no target, and the measure treated no target as not within target.

[[T12 code | id=S22 | text="Fragile versus robust measure" | brief="code2 screen, heading 'Fragile versus robust measure': Fragile: Compares against related target; no blank check; Robust: Blank target stays blank, excluded, counted separately; Lesson: Successful refresh proves data moved, not logic" | items="Fragile: Compares against related target; no blank check; Robust: Blank target stays blank, excluded, counted separately; Lesson: Successful refresh proves data moved, not logic" | illustrative=true | motion="editor-style panel slides in; code types in; key lines highlight in sequence" | est="4:41.2-5:06.0 (25 s)"]]

**NARRATION:** Here is the principle in one comparison.
In
[[+ step=2 | text="Fragile"]]
the fragile pattern, the measure compares hours taken with a related target
[[+ step=3]]
and never checks for a blank, so a missing target can turn silently into a fail,
[[+ step=4]]
or a pass, with no warning.
In the robust pattern,
[[+ step=5 | text="Robust"]]
a missing target stays blank, the task is left out of the percentage,
[[T03 pip | id=X18 | text="and it is counted on its..." | pip=Ada | main="current visual continues; presenter PiP slides in" | sfx=tick | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="5:06.0-5:20.1 (14 s)"]]
and it is counted on its own where everyone can see it.
[[+ step=7]]
How blanks behave depends on your expression and data types,
[[+ step=8]]
so test your own measures with a category that has no target.
[[T04 architecture | id=S23 | text="Refresh succeeded, logic failed" | brief="Upgraded v3.1 (built from the script facts): two lanes: what a successful refresh proves and what it does not" | nodes="Scheduled refresh at 2:14 succeeded; Data moved (proved); Logic still right? (not proved); Missing reference value; Silent pass or fail (never); Blank stays blank, left out of the percentage, counted on its own" | edges="Scheduled refresh at 2:14 succeeded -> Data moved (proved); Scheduled refresh at 2:14 succeeded -x Logic still right? (not proved); Missing reference value -x Silent pass or fail (never); Missing reference value -> Blank stays blank, left out of the percentage, counted on its own" | highlight="green tick on 'the refresh succeeded'; red question mark pulses on 'can still be wrong'" | illustrative="Fictional organisation" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | upgraded_v3.1=yes | est="5:20.1-5:38.3 (18 s)"]]
Never let a missing reference value turn silently into a pass or a fail.

[[+ step=2]]
**NARRATION:** And notice that the refresh succeeded.
[[+ step=3]]
A report that refreshes successfully can still be wrong, because the refresh proves the data moved,
[[+ step=4]]
not that the logic is still right.

---

## 5. Read-only queries

[[CW chapter_wipe | id=S24 | text="Chapter 5 - Read-only queries" | chapter=5 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="5:38.3-5:38.9 (1 s)"]]

[[PH photo | id=S25 | text="Read-only queries" | photo="Full-bleed: close-up of a fire door closer on a plain fire door" | kw="fire door closer detail; fire extinguisher on wall" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="5:38.9-6:13.6 (35 s)"]]

**NARRATION:** Level three confirmed the cause with three read-only queries against the reporting store.
[[+ step=2]]
The names belong to an invented reporting extract, so adapt them to yours.

[[+ step=3]]
**NARRATION:** The first query rebuilds the headline with separate counts: tasks completed,
[[+ step=4]]
tasks within target, tasks with no target and completions awaiting approval.
[[+ step=5]]
It uses a half-open date range, on or after the first day of the month
[[+ step=6]]
and before the first day of the next, so tasks completed late on the last day are never lost.
[[T12 code | id=S26 | text="Half-open month range, three dialects" | brief="Upgraded v3.1 (built from the script facts): editor panel with the same half-open date filter for the three databases the article covers; names belong to the invented reporting extract" | code="-- synthetic reporting extract: adapt names to yours\n-- SQL SERVER\nWHERE t.completed_on >= '2026-11-01' AND t.completed_on < '2026-12-01'\n-- ORACLE\nWHERE t.completed_on >= DATE '2026-11-01' AND t.completed_on < DATE '2026-12-01'\n-- DB2\nWHERE t.completed_on >= DATE('2026-11-01') AND t.completed_on < DATE('2026-12-01')" | highlight="the '>=' and '<' operators highlight on every line; a chip reads 'on or after the first, before the first of next month'" | illustrative="Synthetic table and column names" | motion="editor panel slides in; code types line by line; key lines highlight in sequence as named" | upgraded_v3.1=yes | est="6:13.6-6:18.6 (5 s)"]]
The article shows the date handling for SQL SERVER, ORACLE and DB2.

[[T05 migration_path | id=S27 | text="Three read-only queries" | brief="window screen, heading 'Three read-only queries': Headline rebuild: Completed, within target, no target, awaiting approval; No-target categories: One row: the new category, 2,300 tasks; Awaiting approval: 146 existing-category tasks completed on the last day" | items="Headline rebuild: Completed, within target, no target, awaiting approval; No-target categories: One row: the new category, 2,300 tasks; Awaiting approval: 146 existing-category tasks completed on the last day" | pip=Ada | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | est="6:18.6-6:43.4 (25 s)"]]

**NARRATION:** The second query lists
[[+ step=2 | text="No-target categories"]]
categories with no matching target.
It returned one row: the new category, with two thousand three hundred tasks.
[[+ step=3]]
The third query, using the same filter, looked for completions still
[[+ step=4 | text="Awaiting approval"]]
awaiting supervisor approval when the extract ran.
[[+ step=5]]
It found one hundred and forty-six tasks in existing categories, all completed on the last day of the month.
[[T03 pip | id=X19 | text="The model scores a task as..." | pip=Ada | main="current visual continues; presenter PiP slides in" | sfx=tick | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="6:43.4-6:55.8 (12 s)"]]
The model scores a task as within target only once a supervisor has approved its completion,
[[+ step=7]]
and those supervisors had approved them between eight and ten on the due date,
[[KT kinetic | id=X11 | text="Well after the two o'clock extract" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="6:55.8-6:58.3 (2 s)"]]
well after the two o'clock extract.

---

## 6. Why 94 became 41

[[CW chapter_wipe | id=S28 | text="Chapter 6 - Why 94 became 41" | chapter=6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="6:58.3-6:58.9 (1 s)"]]

[[PH photo | id=S29 | text="Why 94 became 41" | photo="Full-bleed: HVAC unit maintenance, hands and tools only" | kw="HVAC maintenance hands tools; facility maintenance" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="6:58.9-7:23.3 (24 s)"]]

**NARRATION:** Does the explanation account for the size of the error, and not just its direction?
[[+ step=2]]
That is always worth checking.
The month had four thousand three hundred and fifty completed tasks.
[[+ step=3]]
The existing categories had two thousand and fifty, and nineteen hundred
[[+ step=4]]
and thirty of them were completed within target: ninety-four point one per cent,
which is normal.

[[T05 migration_path | id=S30 | text="From 94% to 41% (synthetic)" | brief="flow screen, heading 'From 94% to 41% (synthetic)': Existing categories: 1,930 of 2,050 within target: 94.1%; Missing target: 2,300 tasks scored as failures: 44.4%; Awaiting approval: 146 unapproved completions: 1,784 of 4,350, 41.0%" | items="Existing categories: 1,930 of 2,050 within target: 94.1%; Missing target: 2,300 tasks scored as failures: 44.4%; Awaiting approval: 146 unapproved completions: 1,784 of 4,350, 41.0%" | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | est="7:23.3-7:44.0 (21 s)"]]

**NARRATION:** Now add the two thousand three hundred tasks in the new category, all scored as failures.
[[+ step=2]]
Nineteen hundred and thirty out of four thousand three hundred and fifty gives about forty-four per cent.
[[+ step=3 | text="Missing target"]]
That is the missing target.
The remaining three points come from the one hundred and forty-six
[[T03 pip | id=X17 | text="late-approved completions. At extract time they..." | pip=Ada | main="current visual continues; presenter PiP slides in" | sfx=tick | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="7:44.0-8:02.2 (18 s)"]]
late-approved completions.
At extract time they were not yet approved, so the existing categories showed only seventeen hundred
[[+ step=5]]
and eighty-four within target.
Seventeen hundred and eighty-four out of four thousand three hundred
[[+ step=6]]
and fifty is forty-one per cent, exactly the figure on the dashboard.

[[T15 challenger | id=S31 | text="Why bother with the arithmetic if you have already found the cause?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="8:02.2-8:07.5 (5 s)"]]

**[SPANISH CHALLENGER]:** Why bother with the arithmetic if you have already found the cause?

[[T03 pip | id=S32 | text="Because managers need to see that the..." | main="answer keywords build beside the presenter" | keywords="If the numbers had not closed..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="8:07.5-8:19.1 (12 s)"]]

**NARRATION:** Because managers need to see that the cause explains the whole gap.
[[+ step=2]]
If the numbers had not closed, there would have been a second problem still hiding,
[[KT kinetic | id=X10 | text="Why 94 became 41" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="8:19.1-8:22.8 (4 s)"]]
and the corrected report would have been wrong again.

---

## 7. Reconcile, then release

[[CW chapter_wipe | id=S33 | text="Chapter 7 - Reconcile, then release" | chapter=7 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="8:22.8-8:23.4 (1 s)"]]

[[T07 comparison | id=S34 | text="Lookup corrected, measure restored" | brief="Upgraded v3.1 (built from the script facts): before/after table of the headline measure once the written target was loaded" | columns="Due-date morning; After lookup update and on-demand refresh" | rows="Authority: none to change a contractual lookup / contract manager confirmed the target in writing; New category target: missing / agreed target loaded; Tasks scored without a target: 2,300 / 0; Headline: 41% / 94.1% (4,095 of 4,350)" | highlight="headline counter ticks from 41% to 94.1% on 'ninety-four point one per cent'" | illustrative="Fictional organisation, synthetic figures" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | upgraded_v3.1=yes | est="8:23.4-8:47.4 (24 s)"]]

**NARRATION:** The contract manager confirmed the agreed target for the new category in writing,
[[+ step=2]]
which gave level three the authority to change a lookup that drives a contractual measure.
[[+ step=3]]
The lookup was updated, an on-demand refresh was run, and the measure showed ninety-four point one per cent:
[[+ step=4]]
four thousand and ninety-five of four thousand three hundred and fifty.

[[T13 checklist | id=S35 | text="Three-way reconciliation" | brief="check screen, heading 'Three-way reconciliation': A: source count: 4,350 completed, 4,095 within target; B: report measure: Matches A exactly after the refresh; C: existing categories: 2,050 and 1,930, behaving normally; Correction note: Five plain sentences, no blame" | items="A: source count: 4,350 completed, 4,095 within target; B: report measure: Matches A exactly after the refresh; C: existing categories: 2,050 and 1,930, behaving normally; Correction note: Five plain sentences, no blame" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="8:47.4-9:08.4 (21 s)"]]

**NARRATION:** But it was not released yet.
First came a three-way reconciliation.
Check A was
[[+ step=2 | text="A: source count"]]
a direct count from the reporting store with the corrected lookup.
[[+ step=3]]
Check B was the Microsoft Power BI measure after the refresh.
[[+ step=4]]
Check C compared the existing categories with their usual behaviour.
[[PH photo | id=X03 | text="Reconcile, then release" | photo="Full-bleed: empty hospital corridor, soft light, no people, no signage" | kw="empty hospital corridor; hospital plant room" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="9:08.4-9:11.7 (3 s)"]]
A and B matched exactly, C showed that
[[T13 checklist | id=X04 | brief="previous visual returns and continues building" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | est="9:11.7-9:18.7 (7 s)"]]
nothing else had moved, and the no-target count was zero.
Only then did the report go out.

[[T07 comparison | id=S36 | text="Five sentences at three o'clock" | brief="Upgraded v3.1 (built from the script facts): the correction note as a two-column table: each sentence and the customer question it answers" | columns="Correction note, sent at 3 pm; Customer question it answers" | rows="The figure has been corrected / Is the number right now?; A new task category had not yet been added to the report's target table / What went wrong?; The category now has the agreed target / Is the cause fixed?; All figures have been reconciled with the source system / Can I trust the rest?; A check has been added so this cannot recur unnoticed / Will it happen again?" | highlight="each row reveals as its sentence is spoken; footer chip: no person named, no system blamed" | illustrative="Fictional organisation" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | upgraded_v3.1=yes | est="9:18.7-9:43.9 (25 s)"]]

**NARRATION:** It went out at three o'clock with a correction note of five plain sentences.
[[+ step=2]]
The figure has been corrected, a new task category had not yet been added to the report's target table,
[[+ step=3]]
the category now has the agreed target, all figures have been reconciled with the source system,
[[+ step=4]]
and a check has been added so this cannot recur unnoticed.
[[KT kinetic | id=X09 | text="Reconcile, then release" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="9:43.9-9:47.7 (4 s)"]]
The note names no person and blames no system.

---

## 8. Root cause and health panel

[[CW chapter_wipe | id=S37 | text="Chapter 8 - Root cause and health panel" | chapter=8 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="9:47.7-9:48.3 (1 s)"]]

[[PH photo | id=S38 | text="Root cause and health panel" | photo="Full-bleed: industrial pump and pipework, slow pan" | kw="industrial water pump; pump station pipes" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="9:48.3-10:03.1 (15 s)"]]

**NARRATION:** The fix closed the ticket.
The root cause actions stop the next one.
[[+ step=2]]
A five whys analysis shows the change checklist had no reporting step,
[[+ step=3]]
and nothing in the report showed tasks without a target.

[[T09 chart | id=S39 | text="Actions that stop the next one" | brief="cards screen, heading 'Actions that stop the next one': Derive targets: One source of truth in the platform; Close approvals first: Approvals closed by WD1, then final refresh; Monitored alerts: Owner notified by default; add other recipients; Health panel: No-target, awaiting approval, last refresh, row counts" | items="Derive targets: One source of truth in the platform; Close approvals first: Approvals closed by WD1, then final refresh; Monitored alerts: Owner notified by default; add other recipients; Health panel: No-target, awaiting approval, last refresh, row counts" | illustrative=true | motion="bars grow from baseline / line draws left to right; highlight moves to the key mark; takeaway title types in" | est="10:03.1-10:25.9 (23 s)"]]

**NARRATION:** So
[[+ step=2 | text="Derive targets"]]
derive targets from the platform's own configuration where you can;
[[+ step=3]]
whether your configuration exposes them in a reportable form is something to confirm for your release.
[[+ step=4]]
Add update reporting lookups to the change checklist for new categories, sites and contracts.
[[+ step=5 | text="Close approvals first"]]
Close supervisor approvals for the month by the end of working day one,
[[T03 pip | id=X14 | text="and run the final refresh after..." | pip=Ada | main="current visual continues; presenter PiP slides in" | sfx=tick | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="10:25.9-10:46.6 (21 s)"]]
and run the final refresh after that.
And make sure refresh alerts reach a mailbox someone reads.
[[+ step=7]]
Microsoft Learn says Microsoft Power BI notifies the semantic model owner by default when a scheduled refresh fails,
[[+ step=8]]
sends an email if the service disables the schedule after repeated failures,
and lets you
[[+ step=9 | text="Monitored alerts"]]
[[T04 architecture | id=S40 | text="Alerts that reach someone, panel on page one" | brief="Upgraded v3.1 (built from the script facts): alert routing for refresh failures plus the six-tile data health panel that gates sending the report" | nodes="Scheduled refresh fails; Owner notified (default); Email if the schedule is disabled after repeated failures; Other recipients added; Monitored team mailbox; Data health panel, first page: no target 0 / unknown sites 0 / awaiting approval 0 / negative durations 0 / last refresh time / row count vs last month; Green: send; Red: hold until someone has looked" | edges="Scheduled refresh fails -> Owner notified (default) -> Monitored team mailbox; Email if the schedule is disabled after repeated failures -> Other recipients added -> Monitored team mailbox; Data health panel -> Green: send; Data health panel -> Red: hold until someone has looked" | highlight="an 'unread owner mailbox' node greys out on 'defeats all of that'; panel tiles light one by one as named" | illustrative="Synthetic panel values" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | upgraded_v3.1=yes | est="10:46.6-11:16.3 (30 s)"]]
add other recipients.
An owner mailbox nobody reads defeats all of that.

[[+ step=2]]
**NARRATION:** Above all, put a small data health panel on the first page of every contract report:
[[+ step=3]]
tasks with no target, tasks on unknown sites, completions awaiting approval,
[[+ step=4]]
negative durations, last refresh time and row count against last month.
[[+ step=5]]
When it is green, the headline is probably right.
[[+ step=6]]
When it is red, nobody sends the report until someone has looked.

[[T15 challenger | id=S41 | text="Would the health panel have caught this one?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="11:16.3-11:20.1 (4 s)"]]

**[FRENCH CHALLENGER]:** Would the health panel have caught this one?

[[T03 pip | id=S42 | text="Mid-month it would have read tasks with..." | main="answer keywords build beside the presenter" | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="11:20.1-11:25.0 (5 s)"]]

**NARRATION:** Mid-month it would have read tasks with no target, eleven hundred
[[KT kinetic | id=X08 | text="Root cause and health panel" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="11:25.0-11:28.7 (4 s)"]]
and forty and rising, two weeks before the deadline.

---

## 9. The same failure elsewhere

[[CW chapter_wipe | id=S43 | text="Chapter 9 - The same failure elsewhere" | chapter=9 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="11:28.7-11:29.3 (1 s)"]]

[[T04 architecture | id=S44 | text="Same lesson, different tools" | brief="cards screen, heading 'Same lesson, different tools': Retail chain, SSRS: Relocated store missing from a hard-coded list; Hospital group: Response times doubled after a clock change; Leisure operator: Re-run extract appended a month; Eight questions: Same order every time; question 4 found it" | items="Retail chain, SSRS: Relocated store missing from a hard-coded list; Hospital group: Response times doubled after a clock change; Leisure operator: Re-run extract appended a month; Eight questions: Same order every time; question 4 found it" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="11:29.3-12:06.1 (37 s)"]]

**NARRATION:** The pattern is not specific to one product.
In a synthetic retail chain of two hundred and sixty stores,
[[+ step=2]]
a relocated store vanished from an S S R S contractor report
[[+ step=3]]
because its new site code was not in a hard-coded region list inside a stored procedure.
[[+ step=4 | text="Retail chain, SSRS"]]
Hard-coded lists are lookups too.
[[+ step=5]]
In a fictional private hospital group on Maximo Application Suite nine point two, urgent response times
[[+ step=6 | text="Hospital group"]]
appeared to double after a clock change, because one date column was in UTC
[[+ step=7]]
and the other in local time.
[[PH photo | id=S45 | text="The same failure elsewhere" | photo="Full-bleed: server room aisle with blue status lights" | kw="server room aisle; data centre racks" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="12:06.1-12:40.5 (34 s)"]]
And in a fictional leisure operator on IBM Maximo seven point six point one point two with SQL SERVER
[[+ step=2]]
and BIRT, a manually re-run extract
[[+ step=3 | text="Leisure operator"]]
appended a month instead of replacing it.

[[+ step=4]]
**NARRATION:** When any report number is wrong, ask the same eight questions in the same order.
[[+ step=5]]
Did it refresh, and when?
Is the row count plausible?
Do totals match a direct count from source?
[[+ step=6]]
Is every reference value matched?
Did reference data change this month?
Did the report or model change?
[[T03 pip | id=S46 | text="Eight questions, in order" | brief="Upgraded v3.1 (built from the script facts): beside the presenter, the eight-question checklist; the first six are already ticked from the previous scene, seven and eight tick as spoken" | main="Numbered checklist: 1 Did it refresh, and when? 2 Is the row count plausible? 3 Do totals match a direct count from source? 4 Is every reference value matched? 5 Did reference data change this month? 6 Did the report or model change? 7 Are dates and time zones consistent? 8 Wrong for everyone, or only for some users? Question 4 carries a small marker 'found the cause in Organisation B'" | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | upgraded_v3.1=yes | est="12:40.5-12:47.5 (7 s)"]]
Are dates and time zones consistent?
And is it wrong for everyone, or only for some users?
[[KT kinetic | id=X06 | text="The same failure elsewhere" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="12:47.5-12:51.2 (4 s)"]]
In Organisation B, the fourth question found the cause.
[[T03 pip | id=X07 | brief="previous visual returns and continues building" | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="12:51.2-12:57.9 (7 s)"]]
Without a sequence, people usually start at the sixth, and read every measure in the model.

---

## 10. Three months later

[[CW chapter_wipe | id=S47 | text="Close" | chapter=10 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="12:57.9-12:58.5 (1 s)"]]

[[T08 metric | id=S48 | text="3 months" | brief="Counter for the figure spoken in the narration: '3 months' (Three months later, the results showed whether the fix worked.)" | keywords="No further corrections were issued in...; The reports went out on the...; The health panel went red once..." | illustrative=true | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="12:58.5-13:28.7 (30 s)"]]

**NARRATION:** Three months later, the results showed whether the fix worked.
No further corrections were issued in the quarter.
[[+ step=2]]
The reports went out on the third working day in three months out of three,
[[+ step=3]]
and the hand-maintained lookups fell from four to two.
[[+ step=4]]
The health panel went red once at the rehearsal on the twenty-fifth,
[[+ step=5]]
for a new site, and the problem was fixed before working day one
and never reached the customer.

[[T13 checklist | id=S49 | text="Three takeaways" | brief="check screen, heading 'Three takeaways': Refresh is not truth: A successful refresh can still be wrong; Own every lookup: Owner and trigger in the change process; Health panel: On every contract report, red stops release" | items="Refresh is not truth: A successful refresh can still be wrong; Own every lookup: Owner and trigger in the change process; Health panel: On every contract report, red stops release" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="13:28.7-14:02.4 (34 s)"]]

**NARRATION:** So here are the lessons to keep.
[[+ step=2 | text="Refresh is not truth"]]
A successful refresh can still be wrong.
Every hand-maintained lookup
[[+ step=3 | text="Own every lookup"]]
needs an owner and a trigger in the change process.
[[+ step=4 | text="Health panel"]]
Put a health panel on every contract report, make sure the business has closed the month before the final refresh,
[[+ step=5]]
reconcile before you release a corrected figure, and explain corrections plainly.
[[+ step=6]]
The article on the topic page at scaitechs.com has the full detail, including the runbook and the lookup register.
[[KT kinetic | id=X05 | text="Close" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="14:02.4-14:07.8 (5 s)"]]
Next in the series, a worked example of escalating a data corruption issue.

[[PH photo | id=S50 | text="Three months later" | photo="Full-bleed: abstract network of lights, slow drift" | kw="abstract network lights; circuit board macro" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="14:07.8-14:11.9 (4 s)"]]

**NARRATION:** This video is general information only, not professional advice.
[[EC end_card | id=S99 | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | brief="End card (house style), added by peer review P2: the closing disclaimer had been spoken over a chapter photo with stray build steps and no end card" | disclaimer="General information only, not professional advice. Examples are synthetic. SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice. SCAITECHS LTD is not affiliated with MRI Software." | ai_notice="Ada is an AI-generated presenter. The voice is synthetic." | beats=1.5;3.0;4.5 | motion="end card elements slide in staggered; disclaimer and AI-presenter label" | upgraded_p2=yes | est="14:11.9-14:23.1 (11 s)"]]
SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice.
[[+ step=2]]
All companies, people, sites and figures in it are synthetic.
The presenter and voice are AI-generated.



## Self-check against Visual Standard v3 (generated by j09_validate.py)

| # | Rule (Visual Standard v3, long format) | Required | This file | Result |
|---|---|---|---|---|
| 1 | Narration identical to source (turns, order, words) | 0 differences | 36/36 turns, 0 differences | PASS |
| 2 | Speaker labels use presenter / [FRENCH or SPANISH CHALLENGER] | 0 | 0 legacy labels | PASS |
| 3 | Runtime (long 10 to 14.5 min) | 10:00 to 14:30 | 14:23.1 | PASS |
| 4 | Max seconds with no visual change | <= 12 s | 10.3 s (at 1:14.5) | PASS |
| 5 | Max static seconds in first 30 s | <= 4 s | 4.0 s | PASS |
| 6 | Hook: first visual + spoken line within 5 s | T01 at 0 s, speech < 5 s | T01 at 0.0 s; speech at 0.0 s | PASS |
| 7 | Title slide within 5 to 8 s of start, max 4 s | start <= 8 s, <= 4 s | 0:04.5 2.5 s | PASS |
| 8 | Animated diagrams that build (T04, T05, T10) | >= 4 | 7 | PASS |
| 9 | Animated charts or counters (T08, T09) | >= 3 | 3 | PASS |
| 10 | Photos or B-roll (licence-safe) | >= 6 | 13 | PASS |
| 11 | Code / SQL highlight panels (T12) | >= 2 | 2 | PASS |
| 12 | Comparison tables or matrices (T06, T07) | >= 2 | 2 | PASS |
| 13 | Timeline or process animations (T14) | >= 1 | 3 | PASS |
| 14 | Kinetic typography key points (KT) | >= 6 | 6 | PASS |
| 15 | Picture-in-picture presenter moments | >= 3 | 15 | PASS |
| 16 | Challenger question cards (T15) | >= 2 | 5 | PASS |
| 17 | Distinct layout templates (T01-T15) | >= 8 | 12 (T01, T02, T03, T04, T05, T07, T08, T09, T12, T13, T14, T15) | PASS |
| 18 | Same template twice in a row (chapter wipes ignored) | 0 | 0 | PASS |
| 19 | Largest template share of runtime | < 25% | PH 22.0% | PASS |
| 20 | Visual changes per minute (worst minute) | >= 6 | 9 (average 13) | PASS |
| 21 | Max gap between pattern interrupts | <= 75 s | 45 s | PASS |
| 22 | Every scene on screen at least 1.5 s (no zero-length scenes) | 0 | 0 short | PASS |
| 23 | Kinetic typography scenes max 6 s | 0 | 0 over | PASS |
| 24 | Kinetic typography max 6 words on screen | 0 | 0 over | PASS |
| 25 | Full-bleed photo / B-roll per chapter (close excluded) | every content chapter | 9/9 chapters | PASS |
| 26 | Lint: product names in full, DB names in capitals | clean | clean | PASS |
| 27 | Lint: no retired names or unapproved challenger names | none | none | PASS |

Overall: **PASS** (27/27). Estimated runtime 14:23.1 (145 words a minute plus reading holds; the factory's word timestamps replace these estimates). Scenes: 69. Template share of runtime: PH 23.4%, T03 19.9%, T04 13.6%, T13 7.2%, T14 6.1%, T07 5.7%, T05 5.3%, T08 4.0%, T12 3.5%, T15 3.0%, KT 2.6%, T09 2.6%, T02 1.5%, CW 0.7%, T01 0.5%, TS 0.3%.

### Open points for this file
- Ada slide-narration voice: open decision (Flavio). Ada on camera = HeyGen Antonia, never cloned.
- Challenger names not approved: [FRENCH CHALLENGER] / [SPANISH CHALLENGER], provisional voices Gemini Puck / Leda.
- v3.1 upgrade: 7 of 7 former "Derived from narration" scenes now carry concrete visuals (upgraded_v3.1=yes). Gemini visual-check requests queued earlier were built on v3.0: re-queue for v3.1. The Gemini visual rubric and the Claude frame check still apply before render.

### Peer review P2 (21 Dec 2026)
- Re-validated after peer-review fixes: 27/27 PASS (j09_validate.py, presenter Ada). Changes: narration aligned word for word with the new script version; 'in episode one' replaced by a reference to the level one to level three support video; stray ',.' punctuation in the opening line fixed; 'sequel server' written as SQL SERVER (pronunciation table keeps the spoken form); episode number removed from the title line; end card (EC) scene added for the closing disclaimer, with the MRI non-affiliation line; stray build steps over the closing photo removed; est timings re-stamped; j09_validate.py presenter Ada 27/27 PASS
