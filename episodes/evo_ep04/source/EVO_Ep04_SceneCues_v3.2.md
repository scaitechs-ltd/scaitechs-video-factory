---
peer_review: PeerReview_EVO_Ep04_v1.0 (21 Dec 2026, Team account peer-review worker P1): v2.2 supersedes v2.1; changes listed in the peer-review file; scene plan v3.2 supersedes EVO_Ep04_SceneCues_v3.1.md
clearance: public
title: EVO_Ep04 scene-cue script v3.2 (Visual Standard v3)
source: EVO_Ep04_Script_v2.2.md (Drive folder PeerReview_Ada_AI92_EVO_v1), narration identical word for word (validated)
standard: SCAITECHS Video Visual Standard v3.0 (Google Doc 1BIXWjKjfh6n6vQV9igEocVCNI_J-6vxtkxPTyZ2a8DI)
job: J09, 20 Dec 2026; v3.1 upgrade 21 Dec 2026 (day-run worker D5)
upgrade: "v3.1 replaces every scene marked Derived from narration with a concrete visual (diagram, comparison, payload table, code or config window, timeline, checklist) built only from facts in the source script; upgraded scenes carry upgraded_v3.1=yes. Narration unchanged word for word. v3.0 is kept unchanged."
method: "Automated cue pre-pass (Claude, rule-based on the catalogue trigger column, Standard 3.2 'auto-cueing'), validated by j09_validate.py. Stored as a new version; the source script is not changed. The Gemini visual rubric and Claude frame check still apply before render."
---

# Planned Preventive Maintenance in MRI Evolution: The Three Layers of Instruction Sets, Schedules and Generated Work

**Episode:** EVO_Ep04. **Source format:** R01 (paragraph narration, one SCREEN per chapter with word-for-word anchors).
**Area:** Area 1, CAFM / EAM. **Presenter:** Ada (AI-generated presenter, labelled as AI on screen; on camera HeyGen Antonia, never cloned). **Slide-narration voice:** OPEN DECISION for Flavio (Ada's narration voice is not chosen yet); any "Voice" line in the source header is history only.
**Challengers:** [FRENCH CHALLENGER] (young French man, provisional voice Gemini Puck) and [SPANISH CHALLENGER] (young Spanish woman, provisional voice Gemini Leda). Names not approved. The first challenger follows the J13 allocation; the two then alternate.
**Accent colour:** MRI Evolution dark green #1B5E3A (light #3E8E63). Neutrals: deep navy #0B1726, off-white #F5F7FA, mid grey #6B7785. Fonts Inter / JetBrains Mono. Icons Lucide, 2 px line.
**Format:** long, 16:9 master 1920x1080.

## How to read this file

- Spoken text is unchanged from the source. Labels: `NARRATION` = presenter voice-over; `ADA` lines keep the label `ADA`; challenger questions (`CHALLENGER` / `QUESTION`) become `[FRENCH CHALLENGER]` or `[SPANISH CHALLENGER]`. A paragraph or sentence may continue over several lines where a cue marks the trigger word; it is spoken as one.
- Cues are in double square brackets on their own line and are stripped before TTS (Standard 3.2). A scene cue opens a scene that lasts until the next one; `[[+ step=n]]` is a build step on the next word (for R01 sources, steps fire on the SCREEN anchor phrases). `brief` keeps the source's ON SCREEN / SCREEN content (its labels are the on-screen text); "Derived from narration" marks scenes added because the source had no visual there. `est` = estimated time at 145 words a minute plus reading holds.
- **v3.1:** scenes with `upgraded_v3.1=yes` replace the v3.0 placeholder scenes that were marked "Derived from narration". Their fields (nodes, edges, columns, rows, payload, code, milestones, items) are the on-screen content. Figures in them are either spoken in the script or labelled synthetic or illustrative on screen; names in payloads are fictional.
- Numbers on counters and charts are only figures spoken in the script or its synthetic scenarios, labelled "illustrative" on screen. No new figures are invented.
- **Asset policy for every photo and B-roll brief (Standard 3.4):** source from Pexels, Pixabay or Unsplash only (free licences, no attribution required; credit anyway in the description). Log URL, author, licence and download date in assets/manifest.csv. No logos or trademarks, no identifiable people in endorsing or sensitive contexts, no real client sites or names, no editorial-only images, no AI images that imitate product screens. Every photo moves (Ken Burns or gentle pan).
- Chapter bar on every frame except the title slide, full-frame presenter open and close, and end card.

---

## 1. Why PPM goes wrong

[[T01 hook_burst | id=S01 | text="Why PPM goes wrong" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | sfx=whoosh | broll="Full-bleed B-roll: abstract network of lights, slow drift" | kw="abstract network lights; circuit board macro" | src="Pexels or Pixabay video" | motion="full-bleed B-roll with Ken Burns from frame 1; kinetic headline punches in word by word; icon pop" | est="0:00.0-0:02.5 (2 s)"]]

**NARRATION:** I'm Ada, an AI-generated presenter,
[[TS title_slide | id=S02 | hold=0.6 | text="Planned Preventive Maintenance in MRI Evolution: The Three Layers of Instruction Sets, Schedules and Generated Work" | brief="House-style title slide (made by the factory): series banner, episode title, SCAITECHS logo" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | motion="house-style title slide; elements slide in staggered 0.1 s" | est="0:02.5-0:04.3 (2 s)"]]
and welcome to
[[KT kinetic | id=S03 | text="MRI Evolution Deep Dives" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | motion="words punch in and stack; area-colour underline sweep" | est="0:04.3-0:06.0 (2 s)"]]
MRI Evolution Deep Dives.
[[CW chapter_wipe | id=S04 | text="Chapter 1 - Why PPM goes wrong" | chapter=1 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="0:06.0-0:06.6 (1 s)"]]
[[T02 presenter | id=S05 | text="Planned maintenance is where a CAFM..." | slot=[ADA ON SCREEN] | layout=split with photo | lower_third="Ada, AI presenter, SCAITECHS Academy + AI-presenter label (4 s)" | photo="Right half: maintenance technician using a tablet beside plant equipment, face not shown" | kw="engineer with tablet; maintenance technician tablet" | src="Pexels, Pixabay or Unsplash" | keywords="Done well, it keeps buildings safe...; Done badly, it sends engineers on..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | est="0:06.6-0:22.7 (16 s)"]]
Planned maintenance is where a CAFM platform earns its
[[+ step=2]]
keep.
[[+ step=3]]
Done well, it keeps buildings safe and legal.
[[+ step=4]]
Done badly, it sends engineers on duplicate visits,
[[+ step=5]]
misses statutory checks, and leaves managers unable to prove
[[+ step=6]]
anything to an auditor.

[[T04 architecture | id=S06 | text="When planned maintenance fails" | brief="cards screen, heading 'When planned maintenance fails': Duplicate visits: Two engineers at the same door; Missed statutory checks: A missed date nobody saw; No proof: Managers cannot show what was done" | items="Duplicate visits: Two engineers at the same door; Missed statutory checks: A missed date nobody saw; No proof: Managers cannot show what was done" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | est="0:22.7-0:26.8 (4 s)"]]

**NARRATION:** Most of those failures have the same root cause.
[[PH photo | id=X01 | text="Why PPM goes wrong" | photo="Full-bleed: HVAC unit maintenance, hands and tools only" | kw="HVAC maintenance hands tools; facility maintenance" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="0:26.8-0:30.1 (3 s)"]]
Three different things, which change at different speeds,
[[T04 architecture | id=X02 | brief="previous visual returns and continues building" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="0:30.1-0:33.9 (4 s)"]]
get mixed together.
Separate them, and PPM becomes manageable.

[[T15 challenger | id=S07 | text="Isn't PPM just a list of tasks with dates?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="0:33.9-0:38.0 (4 s)"]]

**[SPANISH CHALLENGER]:** Isn't PPM just a list of tasks with dates?

[[T03 pip | id=S08 | text="That list is the generated work, and..." | main="answer keywords build beside the presenter" | keywords="Underneath it sit two more: what...; In this episode we'll take the..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="0:38.0-0:59.5 (22 s)"]]

**NARRATION:** That list is the generated work, and it's only the last layer.
[[+ step=2]]
Underneath it sit two more: what each type of asset needs, and which actual assets get it.
[[+ step=3]]
In this episode we'll take the three layers apart, map them to MRI Evolution,
[[+ step=4]]
and finish with the checks that prove compliance.

---

## 2. Three layers, three speeds

[[CW chapter_wipe | id=S09 | text="Chapter 2 - Three layers, three speeds" | chapter=2 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="0:59.5-1:00.1 (1 s)"]]

[[T04 architecture | id=S10 | text="Three layers, three owners" | brief="flow screen, heading 'Three layers, three owners': Task library: Changes with standards; technical lead; Schedules: Changes with assets; CAFM administrator; Generated work: Changes every cycle; planners" | items="Task library: Changes with standards; technical lead; Schedules: Changes with assets; CAFM administrator; Generated work: Changes every cycle; planners" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="1:00.1-1:36.5 (36 s)"]]

**NARRATION:** Layer one is the task library: what must be done to a type of asset, and how often.
[[+ step=2]]
It changes when a standard or regulation changes, and a technical lead owns it.
[[+ step=3 | text="Schedules"]]
Layer two is the schedules: which actual assets get which tasks, from when, and by whom.
[[+ step=4]]
It changes when assets are added, removed or re-contracted, and the CAFM administrator owns it.
[[+ step=5 | text="Generated work"]]
Layer three is the generated work: what's due this period, and who'll do it.
[[+ step=6]]
It changes every planning cycle, and the planners own it.

[[PH photo | id=S11 | text="Three layers, three speeds" | photo="Full-bleed: clipboard with a blank inspection checklist on a plant-room surface" | kw="clipboard inspection checklist; building inspection" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="1:36.5-2:02.5 (26 s)"]]

**NARRATION:** Keep the layers apart and a change in a standard is one edit in layer one,
[[+ step=2]]
which flows down to every schedule that uses it.
[[+ step=3]]
Mix them, and the same change becomes hundreds of edits to copied schedules,
[[+ step=4]]
and some of them always get missed.
[[+ step=5]]
The missed ones are rarely obvious, because the copies still generate work, just to the old standard.

---

## 3. How the layers map to MRI Evolution

[[CW chapter_wipe | id=S12 | text="Chapter 3 - Mapping to MRI Evolution" | chapter=3 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="2:02.5-2:03.1 (1 s)"]]

[[T04 architecture | id=S13 | text="The layers in MRI Evolution" | brief="window screen, heading 'The layers in MRI Evolution': Layer one: Instruction set fills code, priority, compliance, estimates; Layer two: PPM on an asset: period, frequency, contract; Layer three: Dormant, issued, auto issue; Controls: Locking SLA targets, tasks and PPM schedules" | items="Layer one: Instruction set fills code, priority, compliance, estimates; Layer two: PPM on an asset: period, frequency, contract; Layer three: Dormant, issued, auto issue; Controls: Locking SLA targets, tasks and PPM schedules" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="2:03.1-2:41.2 (38 s)"]]

**NARRATION:** MRI Software's public user guide for MRI Evolution maps neatly onto the layers.
[[+ step=2 | text="Layer one"]]
Layer one is the instruction set.
[[+ step=3]]
When you select one on a PPM, it fills the code, priority, compliance, discipline and estimates.

[[+ step=4]]
**NARRATION:** Layer two is the PPM itself, which the guide calls
[[+ step=5 | text="Layer two"]]
a frequency-based work instance, set on an asset.
Building and location fill in from the asset.
[[+ step=6]]
Period and frequency work together, so six-monthly is period six, frequency monthly.
[[+ step=7]]
You choose the contract, optionally a resource, and the last issued date drives the next issue date.

[[PH photo | id=S14 | text="Mapping to MRI Evolution" | photo="Full-bleed: laptop with a generic spreadsheet on screen, shallow focus" | kw="spreadsheet on laptop screen; data centre aisle" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="2:41.2-3:02.7 (22 s)"]]

**NARRATION:** Layer three is dormant and issued work.
[[+ step=2]]
Dormant tasks are built for planning, as many years ahead as the contract setting says.
[[+ step=3]]
Issuing moves them to active tasks, assigns resources, and generates permits and mobile audits.
[[+ step=4]]
Auto issue can do that on a template, or a number of days in advance.

[[T03 pip | id=S15 | text="Locked so they can't drift" | brief="Upgraded v3.1 (built from the script facts): beside the presenter, three padlocked cards for the items MRI Software's product page describes locking" | main="Three cards with padlock icons: SLA targets; Tasks; PPM schedules. Under each, three struck-through actions: edit, cancel, deprioritise. Amber badge: features vary by build, confirm for your release" | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | upgraded_v3.1=yes | est="3:02.7-3:15.5 (13 s)"]]

**NARRATION:** And MRI Software's product page describes locking SLA targets, tasks
[[+ step=2]]
and PPM schedules so they can't be edited, cancelled or deprioritised.
[[+ step=3]]
Features vary by build, so confirm for your release.

---

## 4. Layer one: instruction sets

[[CW chapter_wipe | id=S16 | text="Chapter 4 - Instruction sets" | chapter=4 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="3:15.5-3:16.1 (1 s)"]]

[[PH photo | id=S17 | text="Instruction sets" | photo="Full-bleed: empty hospital corridor, soft light, no people, no signage" | kw="empty hospital corridor; hospital plant room" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="3:16.1-3:39.3 (23 s)"]]

**NARRATION:** A good instruction set tells a competent engineer exactly what to check and record.
[[+ step=2]]
Each step is a single action with an expected result.
[[+ step=3]]
Readings are captured as data, not buried in free text.
[[+ step=4]]
Statutory steps are clearly marked, safety prerequisites come first, and the governing standard is referenced,
[[+ step=5]]
so an auditor can trace it.

[[T12 code | id=S18 | text="Naming and controlling instruction sets" | brief="code2 screen, heading 'Naming and controlling instruction sets': Naming pattern: Discipline, asset type, frequency, variant; One controlled set: Per asset type and frequency; local notes apart; Update owner: One person decides and applies each update" | items="Naming pattern: Discipline, asset type, frequency, variant; One controlled set: Per asset type and frequency; local notes apart; Update owner: One person decides and applies each update" | illustrative=true | motion="editor-style panel slides in; code types in; key lines highlight in sequence" | est="3:39.3-4:18.6 (39 s)"]]

**NARRATION:** Name them to a standard:
[[+ step=2 | text="Naming pattern"]]
discipline, asset type, frequency and variant.
A gas boiler's annual service and an emergency light's monthly functional test
[[+ step=3]]
then sort and filter cleanly, in every report and every check.
Just as important, control the variants.
[[+ step=4]]
If every site has its own slightly edited boiler service,
[[+ step=5]]
one change in the standard means editing all of them.
Keep
[[+ step=6 | text="One controlled set"]]
one controlled set per asset type and frequency, with local notes held separately.
[[+ step=7]]
When the standard changes, the owner edits one instruction set,
[[+ step=8]]
and every schedule that uses it follows that one change.

[[T07 comparison | id=S19 | text="One owner, one update" | brief="Upgraded v3.1 (built from the script facts): comparison of uncontrolled and owned updates to instruction sets" | columns="No owner; One named owner" | rows="Standard update arrives (for example SFG20): applied as found / reviewed and approved before applying; Who decides: whoever edits first / one named owner; Where it is applied: every site's edited copy / the one controlled set per asset type and frequency; Schedules: drift between sites / every schedule follows one change" | highlight="One named owner column wins every row" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | upgraded_v3.1=yes | est="4:18.6-4:31.0 (12 s)"]]

**NARRATION:** If you use SFG20, its partner page describes reviewing and approving updates before applying them.
[[+ step=2]]
Whatever the source, name one owner who decides each update and applies it once.

---

## 5. Layer two: schedules on assets

[[CW chapter_wipe | id=S20 | text="Chapter 5 - Schedules on assets" | chapter=5 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="4:31.0-4:31.6 (1 s)"]]

[[T13 checklist | id=S21 | text="Schedule rules" | brief="check screen, heading 'Schedule rules': On the asset: Never on the room; Standard frequencies: One representation per interval; Locked: Statutory schedules locked, every unlock logged" | items="On the asset: Never on the room; Standard frequencies: One representation per interval; Locked: Statutory schedules locked, every unlock logged" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="4:31.6-4:59.9 (28 s)"]]

**NARRATION:** Hold schedules on the asset, not the room.
[[+ step=2]]
A schedule on a room loses the asset's history, and it weakens compliance evidence,
[[+ step=3]]
because nobody can show which boiler or which light was actually serviced.

**NARRATION:** Frequencies need a standard as well.
[[+ step=4 | text="Standard frequencies"]]
Pick one representation for each interval, such as always twelve monthly for annual
[[+ step=5]]
and never a mix of twelve monthly and one yearly,
[[PH photo | id=X03 | text="Schedules on assets" | photo="Full-bleed: plant room pipes, valves and gauges, slow pan" | kw="plant room pipes and valves; HVAC plant room" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="4:59.9-5:04.1 (4 s)"]]
so every report and every check can rely on it.
[[T13 checklist | id=X04 | brief="previous visual returns and continues building" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | est="5:04.1-5:11.9 (8 s)"]]
A quarterly task is always period three, frequency monthly, and a weekly task is always period one, frequency weekly.

[[T15 challenger | id=S22 | text="And who actually does the work on each schedule?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="5:11.9-5:16.1 (4 s)"]]

**[FRENCH CHALLENGER]:** And who actually does the work on each schedule?

[[T03 pip | id=S23 | text="The deliverer must match reality: in-house, subcontractor..." | main="answer keywords build beside the presenter" | keywords="The guide recommends naming a resource...; Otherwise leave it to issue time.; Lock statutory schedules, and log every..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="5:16.1-5:36.7 (21 s)"]]

**NARRATION:** The deliverer must match reality: in-house, subcontractor or specialist, on the right contract.
[[+ step=2]]
The guide recommends naming a resource on the PPM only when the same resource always does it.
[[+ step=3]]
Otherwise leave it to issue time.
Lock statutory schedules, and log every unlock, with the reason and the person.

---

## 6. Staggering the load

[[CW chapter_wipe | id=S24 | text="Chapter 6 - Stagger the load" | chapter=6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="5:36.7-5:37.3 (1 s)"]]

[[T04 architecture | id=S25 | text="Same work, a third of the peak" | brief="window screen, heading 'Same work, a third of the peak': Bunched: 120 tasks in month one: 240 hours; Staggered: 40 a month: 80 hours; How: Move last issued date for a third of assets" | items="Bunched: 120 tasks in month one: 240 hours; Staggered: 40 a month: 80 hours; How: Move last issued date for a third of assets" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="5:37.3-6:06.3 (29 s)"]]

**NARRATION:** The next step is to stagger the load.
[[+ step=2]]
Take a synthetic site with a hundred and twenty quarterly tasks of two hours each.
[[+ step=3]]
Putting them all in the first month of the quarter means
[[+ step=4 | text="Bunched"]]
a peak of two hundred and forty hours, then two idle months.
Spread them forty a month, and
[[+ step=5 | text="Staggered"]]
the peak falls to eighty hours.
It's the same annual work at a third of the peak.

[[PH photo | id=S26 | text="Stagger the load" | photo="Full-bleed: plant room pipes, valves and gauges, slow pan" | kw="plant room pipes and valves; HVAC plant room" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="6:06.3-6:34.8 (29 s)"]]

**NARRATION:** You do it by moving the last issued date for a third of the assets to month two,
[[+ step=2]]
and a third to month three.
Choose the thirds by building or by route, not at random,
[[+ step=3]]
so an engineer still visits one building once a month rather than three times.
[[+ step=4]]
Then check the result in the dormant work for the next year, month by month, before anyone issues it.

[[T08 metric | id=S27 | text="240 hours" | brief="Counter for the figure spoken in the narration: '240 hours' (A flat profile matters for more than planners.)" | keywords="Subcontractors price peaks, and a contract..." | illustrative=true | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="6:34.8-6:49.7 (15 s)"]]

**NARRATION:** A flat profile matters for more than planners.
[[+ step=2]]
Subcontractors price peaks, and a contract that has to staff for two hundred
[[+ step=3]]
and forty hours in one month will charge for it in the other two.

---

## 7. Fixed or shiftable

[[CW chapter_wipe | id=S28 | text="Chapter 7 - Fixed or shiftable" | chapter=7 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="6:49.7-6:50.3 (1 s)"]]

[[T05 migration_path | id=S29 | text="The 33-day gap" | brief="flow screen, heading 'The 33-day gap': Fixed: Done 13 January, next 15 February: 33 days; Shiftable: Next date from actual completion; Decide per regime: Record the rule on the instruction set" | items="Fixed: Done 13 January, next 15 February: 33 days; Shiftable: Next date from actual completion; Decide per regime: Record the rule on the instruction set" | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | est="6:50.3-7:13.9 (24 s)"]]

**NARRATION:** When a task is done early or late, should the next one move?
With a fixed pattern, it doesn't.
[[+ step=2]]
With a shiftable PPM, the guide says the next date is
[[+ step=3 | text="Shiftable"]]
calculated from the actual completion.
Its example is due on the fifteenth, done on the thirteenth,
[[+ step=4]]
and next due on the thirteenth of the following month.

[[PH photo | id=S30 | text="Fixed or shiftable" | photo="Full-bleed: university campus buildings at dusk, no signage" | kw="university campus buildings; empty lecture hall" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="7:13.9-7:38.7 (25 s)"]]

**NARRATION:** Here's why that difference matters.
A monthly check must never exceed a month between visits.
[[+ step=2]]
On a fixed pattern, done early on the thirteenth of January
[[+ step=3]]
and next due on the fifteenth of February, the gap is thirty-three days.
[[+ step=4]]
That's a breach, and the system would show both tasks as on time.
[[+ step=5]]
Shiftable keeps the gap within a month.

[[T15 challenger | id=S31 | text="So is shiftable always the better choice?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="7:38.7-7:42.0 (3 s)"]]

**[SPANISH CHALLENGER]:** So is shiftable always the better choice?

[[T03 pip | id=S32 | text="It isn't, and the reason is drift." | main="answer keywords build beside the presenter" | keywords="For a regime measured against calendar...; Decide per regime which rule the..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="7:42.0-7:58.1 (16 s)"]]

**NARRATION:** It isn't, and the reason is drift.
[[+ step=2]]
For a regime measured against calendar windows, shiftable can drift later and later through the year.
[[+ step=3]]
Decide per regime which rule the standard actually requires, record it on the instruction set,
[[KT kinetic | id=X12 | text="Fixed or shiftable" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="7:58.1-8:03.5 (5 s)"]]
and test the behaviour on one family of assets before using it widely.

---

## 8. Layer three: the control total

[[CW chapter_wipe | id=S33 | text="Chapter 8 - The control total" | chapter=8 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="8:03.5-8:04.1 (1 s)"]]

[[PH photo | id=S34 | text="The control total" | photo="Full-bleed: high-rise residential block exterior, looking up, no signage" | kw="high-rise residential building exterior; apartment tower" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="8:04.1-8:14.8 (11 s)"]]

**NARRATION:** Now the layer everyone sees.
The question isn't whether the system generates work.
[[+ step=2]]
It's whether anyone checks what it generated before engineers drive to site.

[[T12 code | id=S35 | text="Synthetic control total" | brief="code2 screen, heading 'Synthetic control total': Emergency lighting: 20 × 12 + 20 annual = 260; Total: 4 + 24 + 260 + 52 + 60 = 400 a year; Dormant: Two years ahead: about 800" | items="Emergency lighting: 20 × 12 + 20 annual = 260; Total: 4 + 24 + 260 + 52 + 60 = 400 a year; Dormant: Two years ahead: about 800" | illustrative=true | motion="editor-style panel slides in; code types in; key lines highlight in sequence" | est="8:14.8-8:41.7 (27 s)"]]

**NARRATION:** Start with a control total.
In this synthetic building, four boilers serviced annually give four tasks.
[[+ step=2]]
Six air handling units, quarterly, give twenty-four.
Twenty emergency lights tested monthly give two hundred and forty,
[[+ step=3 | text="Emergency lighting"]]
plus twenty annual duration tests.
[[+ step=4]]
A weekly fire alarm test gives fifty-two, and thirty mixing valves at six-monthly give sixty.
[[+ step=5]]
Altogether, the schedules add up to
[[+ step=6 | text="Total"]]
four hundred tasks a year.

[[T08 metric | id=S36 | text="2 years" | brief="Counter for the figure spoken in the narration: '2 years' (If the contract builds dormant PPMs two years ahead, expect about eight hundred dormant records.)" | keywords="Count them straight after loading.; A big gap means missing schedules...; Work the difference back to the...; If the count is low by..." | illustrative=true | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="8:41.7-8:54.9 (13 s)"]]

**NARRATION:** If the contract builds dormant PPMs two years ahead, expect about eight hundred dormant records.
[[+ step=2]]
Count them straight after loading.
A big gap means missing schedules, wrong frequencies or suspended months,
[[T07 comparison | id=X13 | text="Work the difference back" | brief="Upgraded v3.1 (built from the script facts): control-total table for the synthetic building: expected tasks a year against what loaded, with the gap traced to one line" | columns="Schedule line; Expected a year; Found after load" | rows="4 boilers, annual: 4 / 4; 6 air handling units, quarterly: 24 / 0; 20 emergency lights, monthly: 240 / 240; 20 emergency lights, annual duration test: 20 / 20; Fire alarm, weekly: 52 / 52; 30 mixing valves, six-monthly: 60 / 60; Total: 400 / 376 (low by 24)" | highlight="Total row flags red 'low by 24'; on 'look for the air handling units first' the 24 / 0 row pulses and a link draws from the gap to it" | illustrative="Synthetic building, illustrative count" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | upgraded_v3.1=yes | est="8:54.9-9:14.8 (20 s)"]]
and it's far cheaper to find that in the dormant layer than on site.
[[+ step=4]]
Work the difference back to the schedules.
If the count is low by about twenty-four a year,
[[+ step=5]]
look for the air handling units first, because one missing quarterly schedule per unit explains it exactly.
[[T04 architecture | id=S37 | text="High count: look for copies" | brief="Upgraded v3.1 (built from the script facts): diagram for a high dormant count and for keeping the control total current" | nodes="Dormant count high; Duplicate check: same asset, same instruction set, same frequency twice; Remove the copy; Control total kept with the contract (400 tasks a year); Asset added or removed; Next year's comparison" | edges="Dormant count high -> Duplicate check -> Remove the copy; Asset added or removed -> Control total kept with the contract -> Next year's comparison" | highlight="two identical schedule cards overlap and one fades out on 'look for copies'; control total badge updates on 'whenever assets are added'" | illustrative="Synthetic building" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | upgraded_v3.1=yes | est="9:14.8-9:23.5 (9 s)"]]
If it is high, look for copies.
[[+ step=2]]
Keep the control total with the contract, and update it whenever assets are added
[[KT kinetic | id=X11 | text="The control total" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="9:23.5-9:28.0 (5 s)"]]
or removed, so next year's comparison starts from the right number.

---

## 9. The monthly generation check

[[CW chapter_wipe | id=S38 | text="Chapter 9 - Monthly generation check" | chapter=9 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="9:28.0-9:28.6 (1 s)"]]

[[T13 checklist | id=S39 | text="Count, compare, explain" | brief="check screen, heading 'Count, compare, explain': Count: Due by site and discipline; Compare: Last year and last month, ten per cent tolerance; Exceptions: Inactive assets, missing statutory PPMs, duplicates; Synthetic case: 372 versus 310: 62 duplicates" | items="Count: Due by site and discipline; Compare: Last year and last month, ten per cent tolerance; Exceptions: Inactive assets, missing statutory PPMs, duplicates; Synthetic case: 372 versus 310: 62 duplicates" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="9:28.6-9:55.0 (26 s)"]]

**NARRATION:** Then, every month, run the same routine.
[[+ step=2 | text="Count"]]
Count what's due by site and discipline.
Compare it with last year and last month, with
[[+ step=3 | text="Compare"]]
a tolerance such as ten per cent.
Check the exceptions: PPMs on inactive assets,
[[+ step=4 | text="Exceptions"]]
statutory assets with no PPM, and duplicates.
[[+ step=5]]
Issue, and then record what you found, with the explanation for every difference outside tolerance.
[[PH photo | id=X05 | text="Monthly generation check" | photo="Full-bleed: clipboard with a blank inspection checklist on a plant-room surface" | kw="clipboard inspection checklist; building inspection" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="9:55.0-9:58.7 (4 s)"]]
That record is what an auditor will ask for.

[[T08 metric | id=S40 | text="20%" | brief="Counter for the figure spoken in the narration: '20%' (In one synthetic example, a site showed three hundred and seventy-two PPMs due instead of the usual three hundred and...)" | keywords="That's sixty-two more, or twenty per...; A bulk copy had duplicated sixty-two...; The count caught sixty-two wasted visits..." | illustrative=true | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="9:58.7-10:21.4 (23 s)"]]

**NARRATION:** In one synthetic example, a site showed three hundred and seventy-two PPMs due instead of the usual three hundred
[[+ step=2]]
and ten.
That's sixty-two more, or twenty per cent, which is outside a ten per cent tolerance.
[[+ step=3]]
A bulk copy had duplicated sixty-two emergency lighting checks.
The count caught sixty-two wasted visits before they happened.

[[T15 challenger | id=S41 | text="If I only start one habit, which should it be?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="10:21.4-10:26.0 (5 s)"]]

**[FRENCH CHALLENGER]:** If I only start one habit, which should it be?

[[T03 pip | id=S42 | text="Make it the monthly generation check, where..." | main="answer keywords build beside the presenter" | keywords="It catches duplicates, gaps and drift..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="10:26.0-10:31.3 (5 s)"]]

**NARRATION:** Make it the monthly generation check, where you count, compare and explain.
[[KT kinetic | id=X10 | text="Monthly generation check" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="10:31.3-10:36.7 (5 s)"]]
It catches duplicates, gaps and drift before your engineers or your auditor do.

---

## 10. Proving compliance

[[CW chapter_wipe | id=S43 | text="Chapter 10 - Proving compliance" | chapter=10 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="10:36.7-10:37.3 (1 s)"]]

[[T04 architecture | id=S44 | text="Five measures" | brief="cards screen, heading 'Five measures': Statutory compliance: On time, defined once; Remedial closure: Linked tasks from the inspection; Evidence: Readings, audits and certificates attached" | items="Statutory compliance: On time, defined once; Remedial closure: Linked tasks from the inspection; Evidence: Readings, audits and certificates attached" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="10:37.3-11:02.1 (25 s)"]]

**NARRATION:** Compliance isn't only doing the work.
[[+ step=2]]
It's showing it was done, on time, to the right standard, by a competent person.
Define five measures once:
[[+ step=3 | text="Statutory compliance"]]
statutory compliance, overdue statutory tasks, coverage of statutory assets, remedial closure, and evidence completeness.
[[+ step=4]]
And write down how dropped and suspended PPMs count, because a dropped statutory task isn't compliant without a documented reason.

[[T14 timeline | id=S45 | text="Agree the method before the first report" | brief="Upgraded v3.1 (built from the script facts): process line showing what each compliance measure needs, in order, before the first client report" | milestones="Written definition; Data source; Named owner; Agreed with the client; First report, no argument about the method" | measures="chip row above the line: statutory compliance; overdue statutory tasks; coverage of statutory assets; remedial closure; evidence completeness" | motion="line draws (linear); milestones pop as named; now marker slides" | upgraded_v3.1=yes | est="11:02.1-11:14.5 (12 s)"]]

**NARRATION:** Each measure needs a written definition, a data source and an owner,
[[+ step=2]]
agreed before the first report, so that nobody argues about the method in front of a client.
[[PH photo | id=X06 | text="Proving compliance" | photo="Full-bleed: empty hospital corridor, soft light, no people, no signage" | kw="empty hospital corridor; hospital plant room" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="11:14.5-11:16.6 (2 s)"]]
Remedials are the weak link.
[[T14 timeline | id=X07 | brief="previous visual returns and continues building" | motion="line draws (linear); milestones pop as named; now marker slides" | est="11:16.6-11:36.0 (19 s)"]]
In one synthetic example, a university's fire door inspections showed a hundred per cent on time.
[[+ step=5]]
An audit then found dozens of defects written in inspection notes, with no follow-up task.
[[+ step=6]]
Raise remedials as linked tasks from the inspection, and report remedial closure next to PPM compliance.

[[T15 challenger | id=S46 | text="And what actually counts as evidence?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="11:36.0-11:38.9 (3 s)"]]

**[SPANISH CHALLENGER]:** And what actually counts as evidence?

[[T03 pip | id=S47 | text="Readings captured as data, mobile audits completed..." | main="answer keywords build beside the presenter" | keywords="A task closed with no readings..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="11:38.9-11:46.4 (7 s)"]]

**NARRATION:** Readings captured as data, mobile audits completed, and the certificate attached to the task or the asset.
[[KT kinetic | id=X09 | text="Proving compliance" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="11:46.4-11:50.9 (5 s)"]]
A task closed with no readings is a claim, not proof.

---

## 11. Checklist and close

[[CW chapter_wipe | id=S48 | text="Close" | chapter=11 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="11:50.9-11:51.5 (1 s)"]]

[[T13 checklist | id=S49 | text="The PPM checklist" | brief="check screen, heading 'The PPM checklist': Layer one: Named, controlled, one update owner; Layer two: On assets, standard, locked, staggered; Layer three: Monthly count, compare and exceptions" | items="Layer one: Named, controlled, one update owner; Layer two: On assets, standard, locked, staggered; Layer three: Monthly count, compare and exceptions" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="11:51.5-12:24.4 (33 s)"]]

**NARRATION:** Here's the checklist we'd want signed before the next planning cycle.
For layer one,
[[+ step=2 | text="Layer one"]]
instruction sets are named and controlled, with an update owner.
For layer two,
[[+ step=3 | text="Layer two"]]
schedules sit on assets, frequencies are standard, fixed or shiftable is chosen per regime,
[[+ step=4]]
deliverers are correct, statutory schedules are locked, the load is staggered,
and control totals are known.
For layer three,
[[+ step=5 | text="Layer three"]]
the dormant horizon is understood, and the monthly count, compare and exceptions check is running.
[[KT kinetic | id=X08 | text="Close" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="12:24.4-12:28.6 (4 s)"]]
For compliance, measures are defined, remedials linked and evidence complete.

[[PH photo | id=S50 | text="Checklist and close" | photo="Full-bleed: HVAC unit maintenance, hands and tools only" | kw="HVAC maintenance hands tools; facility maintenance" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="12:28.6-13:05.0 (36 s)"]]

**NARRATION:** The article on the topic page at scaitechs.com has the naming standard, the workload arithmetic and the compliance measures.
[[+ step=2]]
Next in the series: a case study of a synthetic university setting up planned maintenance in MRI
[[+ step=3]]
Evolution.

**NARRATION:** This video is general information only, not professional or legal advice.
[[+ step=4]]
SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice.
[[+ step=5]]
All companies, people, sites and figures in the examples are synthetic.
[[+ step=6]]
Confirm statutory requirements with the relevant standards and competent persons, and validate with MRI Software's documentation.
[[T04 architecture | id=S51 | text="Credits" | brief="Upgraded v3.1 (built from the script facts): closing attribution card: product ownership, SCAITECHS LTD independence (not affiliated with MRI Software) and AI disclosure, as spoken" | nodes="MRI Evolution; MRI Software (product owner); SCAITECHS LTD (independent, not affiliated with MRI Software); Presenter; Voice; AI-generated" | edges="MRI Evolution -> MRI Software (product owner); SCAITECHS LTD (independent, not affiliated with MRI Software) -> MRI Evolution; Presenter -> AI-generated; Voice -> AI-generated" | highlight="nodes draw in two short lines; no logos" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | upgraded_v3.1=yes | est="13:05.0-13:13.7 (9 s)"]]
MRI Evolution is a product of MRI Software, SCAITECHS LTD is independent of it, and the presenter and voice are AI-generated.



## Self-check against Visual Standard v3 (generated by j09_validate.py)

| # | Rule (Visual Standard v3, long format) | Required | This file | Result |
|---|---|---|---|---|
| 1 | Narration identical to source (turns, order, words) | 0 differences | 38/38 turns, 0 differences | PASS |
| 2 | Speaker labels use presenter / [FRENCH or SPANISH CHALLENGER] | 0 | 0 legacy labels | PASS |
| 3 | Runtime (long 10 to 14.5 min) | 10:00 to 14:30 | 13:13.7 | PASS |
| 4 | Max seconds with no visual change | <= 12 s | 8.7 s (at 13:05.0) | PASS |
| 5 | Max static seconds in first 30 s | <= 4 s | 3.3 s | PASS |
| 6 | Hook: first visual + spoken line within 5 s | T01 at 0 s, speech < 5 s | T01 at 0.0 s; speech at 0.0 s | PASS |
| 7 | Title slide within 5 to 8 s of start, max 4 s | start <= 8 s, <= 4 s | 0:02.5 1.8 s | PASS |
| 8 | Animated diagrams that build (T04, T05, T10) | >= 4 | 9 | PASS |
| 9 | Animated charts or counters (T08, T09) | >= 3 | 3 | PASS |
| 10 | Photos or B-roll (licence-safe) | >= 6 | 13 | PASS |
| 11 | Code / SQL highlight panels (T12) | >= 2 | 2 | PASS |
| 12 | Comparison tables or matrices (T06, T07) | >= 2 | 2 | PASS |
| 13 | Timeline or process animations (T14) | >= 1 | 2 | PASS |
| 14 | Kinetic typography key points (KT) | >= 6 | 6 | PASS |
| 15 | Picture-in-picture presenter moments | >= 3 | 6 | PASS |
| 16 | Challenger question cards (T15) | >= 2 | 5 | PASS |
| 17 | Distinct layout templates (T01-T15) | >= 8 | 11 (T01, T02, T03, T04, T05, T07, T08, T12, T13, T14, T15) | PASS |
| 18 | Same template twice in a row (chapter wipes ignored) | 0 | 0 | PASS |
| 19 | Largest template share of runtime | < 25% | PH 23.2% | PASS |
| 20 | Visual changes per minute (worst minute) | >= 6 | 10 (average 13) | PASS |
| 21 | Max gap between pattern interrupts | <= 75 s | 52 s | PASS |
| 22 | Every scene on screen at least 1.5 s (no zero-length scenes) | 0 | 0 short | PASS |
| 23 | Kinetic typography scenes max 6 s | 0 | 0 over | PASS |
| 24 | Kinetic typography max 6 words on screen | 0 | 0 over | PASS |
| 25 | Full-bleed photo / B-roll per chapter (close excluded) | every content chapter | 10/10 chapters | PASS |
| 26 | Lint: product names in full, DB names in capitals | clean | clean | PASS |
| 27 | Lint: no retired names or unapproved challenger names | none | none | PASS |

Overall: **PASS** (27/27). Estimated runtime 13:13.1 (145 words a minute plus reading holds; the factory's word timestamps replace these estimates). Scenes: 64. Template share of runtime: PH 23.4%, T04 19.0%, T13 12.0%, T03 10.6%, T12 8.3%, T08 6.4%, T07 4.1%, T14 4.0%, KT 3.2%, T05 3.0%, T15 2.4%, T02 2.0%, CW 0.8%, T01 0.3%, TS 0.3%.

### Open points for this file
- Ada slide-narration voice: open decision (Flavio). Ada on camera = HeyGen Antonia, never cloned.
- Challenger names not approved: [FRENCH CHALLENGER] / [SPANISH CHALLENGER], provisional voices Gemini Puck / Leda.
- v3.1 upgrade: 6 of 6 former "Derived from narration" scenes now carry concrete visuals (upgraded_v3.1=yes). Gemini visual-check requests queued earlier were built on v3.0: re-queue for v3.1. The Gemini visual rubric and the Claude frame check still apply before render.
