---
clearance: public
title: NT14 scene-cue script v3.1 (Visual Standard v3)
source: NT14_PPM_MRI_Evolution_Script_v1.1.md (new version, Drive id in INDEX_PeerReview_Ada_SUP_BSAD_NT_v1.0.md), narration identical to that script word for word
standard: SCAITECHS Video Visual Standard v3.0 (Google Doc 1BIXWjKjfh6n6vQV9igEocVCNI_J-6vxtkxPTyZ2a8DI)
job: J09, 20 Dec 2026
method: "Automated cue pre-pass (Claude, rule-based on the catalogue trigger column, Standard 3.2 'auto-cueing'), validated by j09_validate.py. Stored as a new version; the source script is not changed. The Gemini visual rubric and Claude frame check still apply before render."
version: v3.1
supersedes: NT14_SceneCues_v3.0.md | 1ESo2l8RQ9iybAPwZWQv3eU2oyt-x89gs
date: 2026-12-21
changes_p2: "narration aligned word for word with the new script version | spoken episode number removed (Episode fourteen) - house rule, no episode numbers in public content | series banner and end-card pointers: episode numbers removed | end card: MRI non-affiliation line added | est timings re-stamped; j09_validate.py presenter Ada 27/27 PASS"
---

# Planned Preventive Maintenance in MRI Evolution: Frequencies, Families and a Plan You Can Trust

**Episode:** NT14. **Source format:** v2 (NARRATION / ADA / CHALLENGER lines with ON SCREEN briefs).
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

[[T01 hook_burst | id=S01 | text="The quiet work that is..." | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | sfx=whoosh | broll="Full-bleed B-roll: HVAC unit maintenance, hands and tools only" | kw="HVAC maintenance hands tools; facility maintenance" | src="Pexels or Pixabay video" | motion="full-bleed B-roll with Ken Burns from frame 1; kinetic headline punches in word by word; icon pop" | est="0:00.0-0:04.1 (4 s)"]]

**NARRATION:** M R I Evolution and M R I Concept.
[[TS title_slide | id=S02 | text="Planned Preventive Maintenance in MRI Evolution: Frequencies, Families and a Plan You Can Trust" | brief="House-style title slide. Series banner: 'MRI Evolution and MRI Concept'. Title: 'Planned Preventive Maintenance in MRI Evolution'. Board in the London room shows the SCAITECHS logo and the topic title." | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | motion="house-style title slide; elements slide in staggered 0.1 s" | est="0:04.1-0:07.0 (3 s)"]]
Today: planned preventive maintenance, and how to
[[KT kinetic | id=S03 | text="Build a plan you can trust" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | motion="words punch in and stack; area-colour underline sweep" | est="0:07.0-0:09.5 (2 s)"]]
build a plan you can trust.

---

## 1. The quiet work that is measured hardest

[[CW chapter_wipe | id=S04 | text="Chapter 1 - The quiet work that is measured hardest" | chapter=1 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="0:09.5-0:10.1 (1 s)"]]

[[T02 presenter | id=S05 | text="I'm Ada, an AI-generated presenter." | slot=[ADA ON SCREEN] | layout=split with photo | staging="Ada standing near her desk, tablet in hand; camera moves from full body to close-up; AI presenter label in the corner." | lower_third="Ada, AI presenter, SCAITECHS Academy + AI-presenter label (4 s)" | photo="Right half: service desk with headsets and monitors, faces not identifiable" | kw="service desk headset office; IT support desk" | src="Pexels, Pixabay or Unsplash" | keywords="Reactive work is loud: something breaks...; Planned preventive maintenance is quiet, and...; It's the work that stops things..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | est="0:10.1-0:24.2 (14 s)"]]

**ADA:** I'm Ada, an AI-generated presenter.
[[+ step=2]]
Reactive work is loud: something breaks, someone calls.
[[+ step=3]]
Planned preventive maintenance is quiet,
[[+ step=4]]
and that's the point.
[[+ step=5]]
It's the work that stops things breaking
[[+ step=6]]
and keeps buildings legal.

[[T04 architecture | id=S06 | text="PPM compliance" | brief="Monthly report mock-up; 'PPM compliance' is the first, largest number." | items="PPM compliance" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | hold=1.5 | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | est="0:24.2-0:29.0 (5 s)"]]

**NARRATION:** It's also the work that's measured hardest.
[[PH photo | id=X01 | text="The quiet work that is measured hardest" | photo="Full-bleed: clipboard with a blank inspection checklist on a plant-room surface" | kw="clipboard inspection checklist; building inspection" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | est="0:29.0-0:32.7 (4 s)"]]
P P M compliance is often the first number
[[T04 architecture | id=X02 | brief="previous visual returns and continues building" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | hold=1.5 | est="0:32.7-0:42.5 (10 s)"]]
on a monthly report.
[[+ step=4]]
And that number is only as good as the way the records behind it fit together.

[[T15 challenger | id=S07 | text="Preventive or preventative? I hear both." | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="0:42.5-0:45.3 (3 s)"]]

**[SPANISH CHALLENGER]:** Preventive or preventative?
I hear both.

[[T02 presenter | id=S08 | text="Same thing." | slot=[ADA ON SCREEN] | layout=full frame | keywords="MRI's own guide says...; Both are PPM.; What matters is that the plan...; Today we'll build one that is..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="0:45.3-1:06.8 (22 s)"]]

**ADA:** Same thing.
M R I's own guide says preventative; many engineers say preventive.
Both are P P M.
[[+ step=2]]
What matters is that the plan behind the number is complete, efficient and auditable.
[[+ step=3]]
Today we'll build one that is, piece by piece, using M R I's public user guide and synthetic examples.

---

## 2. The moving parts

[[CW chapter_wipe | id=S09 | text="Chapter 2 - The moving parts" | chapter=2 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="1:06.8-1:07.4 (1 s)"]]

[[T04 architecture | id=S10 | text="Six linked boxes animate left to right..." | brief="Six linked boxes animate left to right: Asset, Instruction set, Contract, PPM, Dormant record, Issued task. Each shows its question: On what? What work? Under which terms? How often? Which future dates? What now?" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | hold=1.5 | est="1:07.4-1:34.2 (27 s)"]]

**NARRATION:** In M R I Evolution, the asset answers "on what".
The instruction set answers "what work".
[[+ step=2]]
The contract sets the commercial terms, the service weeks and how far ahead the plan is built.
[[+ step=3]]
The P P M says how often, from when and by whom.
It produces dormant records, the future occurrences.
[[+ step=4]]
And those become issued tasks for the engineer.

[[T05 migration_path | id=S11 | text="One asset with four PPM cards hanging..." | brief="One asset with four PPM cards hanging from it: monthly, quarterly, six-monthly, annual." | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | hold=1.5 | est="1:34.2-1:41.0 (7 s)"]]

**NARRATION:** An asset can have several P P Ms, one for each frequency.
[[PH photo | id=X03 | text="The moving parts" | photo="Full-bleed: plant room pipes, valves and gauges, slow pan" | kw="plant room pipes and valves; HVAC plant room" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="1:41.0-1:46.0 (5 s)"]]
And a P P M's scope doesn't have to be an asset.
[[T05 migration_path | id=X04 | brief="previous visual returns and continues building" | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | hold=1.5 | est="1:46.0-1:55.4 (9 s)"]]
It can be a building, a location or a classification level, which suits work such as a fabric inspection.

[[T15 challenger | id=S12 | text="So which record should I fix first when the plan looks wrong?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="1:55.4-2:00.7 (5 s)"]]

**[FRENCH CHALLENGER]:** So which record should I fix first when the plan looks wrong?

[[T02 presenter | id=S13 | text="Start at the left." | slot=[ADA ON SCREEN] | layout=full frame | keywords="A plan built on a poor..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="2:00.7-2:11.5 (11 s)"]]

**ADA:** Start at the left.
A plan built on a poor asset register is wrong from day one,
[[+ step=2]]
however clever the P P M settings are.

---

## 3. Frequency: period, seasonal, daily

[[CW chapter_wipe | id=S14 | text="Chapter 3 - Frequency: period, seasonal, daily" | chapter=3 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="2:11.5-2:12.1 (1 s)"]]

[[T05 migration_path | id=S15 | text="Period" | brief="Two dials, 'Period' and 'Frequency'. Period 6, Frequency Monthly → '6-monthly'." | items="Period; Frequency; 6-monthly" | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | hold=1.5 | est="2:12.1-2:27.6 (16 s)"]]

**NARRATION:** Frequency uses two values together.
Six-monthly is period six, frequency monthly.
[[+ step=2 | text="Frequency"]]
Pick one convention for each interval, and use it everywhere.
[[+ step=3 | text="6-monthly"]]
Mixed conventions make families and reports harder than they need to be.

[[T14 timeline | id=S16 | text="Seasonal PPM, synthetic dates" | brief="Calendar with irregular dates highlighted: heating start-up in late September, shut-down in May, gutter clearance in October and December. Caption: 'Seasonal PPM, synthetic dates'." | items="Seasonal PPM, synthetic dates" | motion="line draws (linear); milestones pop as named; now marker slides" | hold=1.5 | est="2:27.6-2:42.4 (15 s)"]]

**NARRATION:** Some work doesn't follow even intervals.
Heating start-up and shut-down, gutter clearance.
[[+ step=2]]
That's what seasonal P P Ms are for: set the number of occurrences a year, then add the dates.

[[T04 architecture | id=S17 | text="Daily frequency, from 6.3.0.0" | brief="Weekday picker, Monday to Friday ticked. Label: 'Daily frequency, from 6.3.0.0'." | items="Daily frequency, from 6.3.0.0" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="2:42.4-2:47.3 (5 s)"]]

**NARRATION:** Recent releases add a daily frequency, with a choice of weekdays.
[[PH photo | id=X05 | text="Frequency: period, seasonal, daily" | photo="Full-bleed: HVAC unit maintenance, hands and tools only" | kw="HVAC maintenance hands tools; facility maintenance" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="2:47.3-2:53.1 (6 s)"]]
Before that, teams used weekly P P Ms or scheduled tasks for daily rounds.
[[T04 architecture | id=X06 | brief="previous visual returns and continues building" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="2:53.1-3:04.3 (11 s)"]]
Check your release before you design around it.
[[+ step=4]]
And two more settings: active months, to suspend occurrences in months you untick, and default day, for monthly work.

---

## 4. Calendar or shiftable

[[CW chapter_wipe | id=S18 | text="Chapter 4 - Calendar or shiftable" | chapter=4 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="3:04.3-3:04.9 (1 s)"]]

[[T14 timeline | id=S19 | text="Four class chips: Calendar, Calendar PAT, Shiftable..." | brief="Four class chips: Calendar, Calendar PAT, Shiftable Calendar, Shiftable Family." | motion="line draws (linear); milestones pop as named; now marker slides" | est="3:04.9-3:15.2 (10 s)"]]

**NARRATION:** Every P P M has a class, and the class decides what happens to the next date when work is
[[+ step=2]]
done early or late.

[[T13 checklist | id=S20 | text="Side-by-side timelines. Calendar: due 15 March, done..." | brief="Side-by-side timelines. Calendar: due 15 March, done 13 March, next 15 April; done late 22 April, next 15 May. Shiftable: due 15 March, done 13 March, next 13 April; done 22 April, next 22 May." | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | est="3:15.2-3:21.0 (6 s)"]]

**NARRATION:** On a calendar P P M, the next date stays fixed, whatever happened.
[[KT kinetic | id=X21 | text="Calendar or shiftable" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="3:21.0-3:26.4 (5 s)"]]
On a shiftable P P M, the next date follows the actual completion.
[[T13 checklist | id=X22 | brief="previous visual returns and continues building" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | est="3:26.4-3:34.2 (8 s)"]]
The guide's example: due on the fifteenth, done on the thirteenth, so next month it's due on the thirteenth.

[[T15 challenger | id=S21 | text="Which one's right?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="3:34.2-3:35.9 (2 s)"]]

**[SPANISH CHALLENGER]:** Which one's right?

[[T02 presenter | id=S22 | text="It depends on what you must..." | slot=[ADA ON SCREEN] | layout=full frame | keywords="Calendar protects the calendar, which suits...; Shiftable protects the interval.; If a test must happen at...; Decide per regime, and write down..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="3:35.9-3:48.7 (13 s)"]]

**ADA:** It depends on what you must protect.
Calendar protects the calendar, which suits fixed contract visits.
[[+ step=2]]
Shiftable protects the interval.
If a test must happen at least every twelve months,
[[PH photo | id=X07 | text="Calendar or shiftable" | photo="Full-bleed: empty hospital corridor, soft light, no people, no signage" | kw="empty hospital corridor; hospital plant room" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="3:48.7-3:54.5 (6 s)"]]
a late visit on a calendar plan can leave a gap that's too long.
[[T03 pip | id=X08 | brief="previous visual returns and continues building" | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="3:54.5-3:57.4 (3 s)"]]
Decide per regime, and write down why.

[[T14 timeline | id=S23 | text="Calendar PAT: listed class; confirm its behaviour on your release." | brief="Small note: 'Calendar PAT: listed class; confirm its behaviour on your release.'" | items="Calendar PAT: listed class; confirm its behaviour on your release." | motion="line draws (linear); milestones pop as named; now marker slides" | est="3:57.4-4:22.2 (25 s)"]]

**NARRATION:** The guide also lists a calendar P A T class.
[[+ step=2]]
Its name suggests portable appliance testing, but confirm its behaviour on your own release before you rely on it.
[[+ step=3]]
Whatever you choose, test it: complete a P P M early,
[[+ step=4]]
complete one late, and check the next dates in the planner before you trust the design across the estate.

---

## 5. Families: one visit instead of four

[[CW chapter_wipe | id=S24 | text="Chapter 5 - Families: one visit instead of four" | chapter=5 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="4:22.2-4:22.8 (1 s)"]]

[[T08 metric | id=S25 | text="19 visits" | brief="Synthetic chiller with four PPMs. A twelve-month grid fills: monthly in every month, quarterly in March, June, September, December, six-monthly in June and December, annual in December. Counter reads '19 visits'." | items="19 visits" | illustrative=true | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="4:22.8-4:33.9 (11 s)"]]

**NARRATION:** Here's a synthetic chiller with monthly, quarterly, six-monthly and annual work.
[[+ step=2]]
Planned naively, December brings four tasks for the same machine.
Over the year, nineteen visits.

[[T09 chart | id=S26 | text="12 visits" | brief="The grid collapses: one task per month, labelled with the highest frequency due. Counter changes to '12 visits'." | items="12 visits" | illustrative=true | motion="bars grow from baseline / line draws left to right; highlight moves to the key mark; takeaway title types in" | est="4:33.9-4:45.5 (12 s)"]]

**NARRATION:** Family task override fixes that.
[[+ step=2]]
The higher-level task absorbs the lower ones, so the engineer gets one task with the right content.
[[+ step=3]]
Twelve visits instead of nineteen.

[[T13 checklist | id=S27 | text="Four conditions with ticks: Same asset, Same..." | brief="Four conditions with ticks: Same asset, Same family code, Same contract, Same service week." | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | est="4:45.5-5:04.1 (19 s)"]]

**NARRATION:** Four conditions must all be true: same asset, same family code, same contract, same service week.
[[+ step=2]]
Miss one, and the override silently doesn't happen.
[[+ step=3]]
The most common miss is the service week: P P Ms loaded at different times often land in different weeks,
[[PH photo | id=X09 | text="Families: one visit instead of four" | photo="Full-bleed: maintenance technician using a tablet beside plant equipment, face not shown" | kw="engineer with tablet; maintenance technician tablet" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="5:04.1-5:07.0 (3 s)"]]
and the engineer gets two tasks again.

[[T15 challenger | id=S28 | text="And the steps from the monthly check? Do they come along?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="5:07.0-5:12.0 (5 s)"]]

**[FRENCH CHALLENGER]:** And the steps from the monthly check?
Do they come along?

[[T02 presenter | id=S29 | text="Only if you put them there." | slot=[ADA ON SCREEN] | layout=full frame | keywords="The annual instruction set must include...; If it doesn't, the monthly evidence..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="5:12.0-5:24.0 (12 s)"]]

**ADA:** Only if you put them there.
The annual instruction set must include the monthly checks.
[[+ step=2]]
If it doesn't, the monthly evidence disappears in exactly the months they coincide.

[[T07 comparison | id=S30 | text="Shiftable family diagram: monthly, three-monthly (Controller), yearly..." | brief="Shiftable family diagram: monthly, three-monthly (Controller), yearly (Controller). Completing the monthly early: nothing moves. Completing the three-monthly early: all three shift together." | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | est="5:24.0-5:32.6 (9 s)"]]

**NARRATION:** Shiftable families go further.
[[+ step=2]]
Completing a controller P P M early or late shifts the whole family, keeping it aligned.
[[KT kinetic | id=X19 | text="Families: one visit instead of four" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="5:32.6-5:38.0 (5 s)"]]
At least one P P M must be a controller, or nothing shifts.
[[T07 comparison | id=X20 | brief="previous visual returns and continues building" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | est="5:38.0-5:45.5 (7 s)"]]
And the guide advises against mixing shiftable calendar and shiftable family P P Ms on the same asset.

---

## 6. Dormant records, issuing and child assets

[[CW chapter_wipe | id=S31 | text="Chapter 6 - Dormant records, issuing and child assets" | chapter=6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="5:45.5-5:46.1 (1 s)"]]

[[T14 timeline | id=S32 | text="Build Dormant PPMs [3] years in advance" | brief="Contract setting: 'Build Dormant PPMs [3] years in advance'. Rows of faded future tasks appear on a timeline." | items="Build Dormant PPMs [3] years in advance" | motion="line draws (linear); milestones pop as named; now marker slides" | est="5:46.1-6:20.4 (34 s)"]]

**NARRATION:** P P Ms build dormant records in advance, as far ahead as the contract setting says.
[[+ step=2]]
A long horizon gives you a lifecycle view.
[[+ step=3]]
But when a P P M changes, the dormant records must be rebuilt,
[[+ step=4]]
or the planner and the P P M disagree.
Agree when that happens, and test it on your release.
[[+ step=5]]
A short horizon keeps changes quick; a long one shows the five-yearly work.
[[+ step=6]]
Either can be right, as long as the rebuild rule is written down.

[[T13 checklist | id=S33 | text="From template" | brief="Auto issue options: 'From template', 'Days in advance: 21', 'No auto issue'." | items="From template; Days in advance: 21; No auto issue" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="6:20.4-6:32.2 (12 s)"]]

**NARRATION:** Dormant records become issued tasks, automatically or by hand.
[[+ step=2 | text="Days in advance: 21"]]
Set lead times per regime: work that needs a shutdown or a permit needs longer.
[[PH photo | id=X10 | text="Dormant records, issuing and child assets" | photo="Full-bleed: university campus buildings at dusk, no signage" | kw="university campus buildings; empty lecture hall" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="6:32.2-6:37.2 (5 s)"]]
Avoid manual issuing as a routine; it makes compliance hard to explain.

[[T07 comparison | id=S34 | text="Fire alarm panel with 240 detectors. Three..." | brief="Fire alarm panel with 240 detectors. Three options side by side: 240 PPMs; one PPM with 240 actions (highlighted); one PPM with no actions." | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | est="6:37.2-6:57.4 (20 s)"]]

**NARRATION:** For systems with many child assets, use P P M actions.
[[+ step=2]]
One task on the fire panel, with an action for each detector,
[[+ step=3]]
gives you one visit, one compliance result and detector-level evidence.
[[+ step=4]]
Before complete and before sign off can block the task until the actions are done.

[[T04 architecture | id=S35 | text="No access" | brief="Mobile mock-up: Evolution Go task, compulsory steps, a 'No access' outcome button." | items="No access" | pip=Ada | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="6:57.4-7:19.0 (22 s)"]]

**NARRATION:** On the device, record the real completion time; shiftable P P Ms depend on it.
[[+ step=2]]
And record no-access visits as exactly that.
A locked plant room closed as complete is a hidden risk.
[[+ step=3]]
Raise follow-on work from the task itself, so defects found during the visit stay linked to the asset.
[[KT kinetic | id=X18 | text="Dormant records, issuing and child assets" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="7:19.0-7:23.9 (5 s)"]]
And supervisors should sample completed tasks each month against what's physically there.

---

## 7. Compliance you can defend

[[CW chapter_wipe | id=S36 | text="Chapter 7 - Compliance you can defend" | chapter=7 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="7:23.9-7:24.5 (1 s)"]]

[[T02 presenter | id=S37 | text="Let's talk about the number everyone..." | slot=[ADA ON SCREEN] | layout=full frame | staging="Ada seated at the meeting table; board with logo and topic title in focus behind her." | keywords="PPM compliance sounds simple.; It isn't, until you agree what..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="7:24.5-7:34.4 (10 s)"]]

**ADA:** Let's talk about the number everyone reports.
P P M compliance sounds simple.
[[+ step=2]]
It isn't, until you agree what it means, in writing.

[[T08 metric | id=S38 | text="Synthetic month table: Statutory 120 due, 114..." | brief="Synthetic month table: Statutory 120 due, 114 on time, 95.0%; Business critical 300 due, 270 on time, 90.0%; Discretionary 580 due, 450 on time, 77.6%; All 1,000 due, 834 on time, 83.4%. The two overdue statutory tasks pulse red." | illustrative=true | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="7:34.4-7:53.9 (19 s)"]]

**NARRATION:** In this synthetic month, the headline is eighty-three point four percent.
Respectable.
[[+ step=2]]
But inside it are two overdue statutory tasks, and they may be the only items a regulator cares about.
[[+ step=3]]
Always report statutory work on its own line, and never average it with discretionary work.

[[T15 challenger | id=S39 | text="What else should sit next to the headline?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="7:53.9-7:57.6 (4 s)"]]

**[SPANISH CHALLENGER]:** What else should sit next to the headline?

[[T03 pip | id=S40 | text="An evidence measure: completed tasks where every..." | main="answer keywords build beside the presenter" | keywords="It shows whether 'complete' means anything.; And a monthly list of suspended...; In one synthetic case, a housing...; The block's safety checks quietly dropped..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="7:57.6-8:09.6 (12 s)"]]

**NARRATION:** An evidence measure: completed tasks where every compulsory step and document is present.
It shows whether "complete" means anything.
[[+ step=2]]
And a monthly list of suspended P P Ms.
[[PH photo | id=X11 | text="Compliance you can defend" | photo="Full-bleed: high-rise residential block exterior, looking up, no signage" | kw="high-rise residential building exterior; apartment tower" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="8:09.6-8:17.4 (8 s)"]]
In one synthetic case, a housing provider suspended boiler P P Ms for a refurbishment that slipped a year.
[[T03 pip | id=X12 | brief="previous visual returns and continues building" | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="8:17.4-8:26.5 (9 s)"]]
The block's safety checks quietly dropped out of the compliance base.
Nobody lied.
[[+ step=5]]
The number was simply measuring less than everyone thought.
[[KT kinetic | id=X17 | text="Compliance you can defend" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="8:26.5-8:31.9 (5 s)"]]
Suspend, don't delete, record why, and review every suspension older than sixty days.

---

## 8. Building and changing the plan

[[CW chapter_wipe | id=S41 | text="Chapter 8 - Building and changing the plan" | chapter=8 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="8:31.9-8:32.5 (1 s)"]]

[[T14 timeline | id=S42 | text="Bar chart, synthetic: 390 quarterly tasks in..." | brief="Bar chart, synthetic: 390 quarterly tasks in week 1, nothing in weeks 2 to 13; then re-staggered to 30 a week." | motion="line draws (linear); milestones pop as named; now marker slides" | est="8:32.5-8:58.6 (26 s)"]]

**NARRATION:** Build the plan in order.
Clean the asset register first.
[[+ step=2]]
Record the maintenance source for every regime, whether your own,
[[+ step=3]]
the manufacturer's or a licensed standard such as S F G twenty.
[[+ step=4]]
Choose a class per regime, design families, then stagger start weeks.
Same work, very different week for the engineers.
[[+ step=5]]
Before Go-Live, look at the planner the way an auditor would:
[[PH photo | id=X13 | text="Building and changing the plan" | photo="Full-bleed: construction site with crane at dusk, no logos" | kw="construction site crane; building handover" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="8:58.6-9:04.8 (6 s)"]]
assets with no P P M, assets covered twice, statutory regimes on the wrong class,
[[T14 timeline | id=X14 | brief="previous visual returns and continues building" | motion="line draws (linear); milestones pop as named; now marker slides" | est="9:04.8-9:08.1 (3 s)"]]
and weeks with more planned hours than people.

[[T13 checklist | id=S43 | text="Last completed date → every next due date" | brief="Migration callout: 'Last completed date → every next due date'. Reconciliation ticks: counts, next due dates, families, statutory flags." | items="Last completed date → every next due date" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | est="9:08.1-9:20.9 (13 s)"]]

**NARRATION:** If you're migrating, the most important field is the last completed date.
[[+ step=2]]
Get it wrong, and every next date is wrong, and day one is a flood of overdue tasks.
[[KT kinetic | id=X15 | text="Building and changing the plan" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="9:20.9-9:25.9 (5 s)"]]
Reconcile next due dates between old and new systems before you switch.
[[T13 checklist | id=X16 | brief="previous visual returns and continues building" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | est="9:25.9-9:33.7 (8 s)"]]
And for any change to a live regime, keep a record: old value, new value, reason, approver and date.

---

## 9. Close and end card

[[CW chapter_wipe | id=S44 | text="Close" | chapter=9 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="9:33.7-9:34.3 (1 s)"]]

[[T14 timeline | id=S45 | text="Choose the class on purpose" | brief="Summary slide with three takeaways: 'Choose the class on purpose', 'Families need complete content', 'Report statutory on its own'." | items="Choose the class on purpose; Families need complete content; Report statutory on its own" | motion="line draws (linear); milestones pop as named; now marker slides" | hold=1.5 | est="9:34.3-9:56.5 (22 s)"]]

**NARRATION:** Choose the class on purpose.
Give families complete content.
Report statutory work on its own.
[[+ step=2 | text="Families need complete content"]]
The full article, with every table and the plan review checklist, is on the Sky Tecks website.
[[+ step=3 | text="Report statutory on its own"]]
Next: S F G twenty, the U K planned maintenance standard, in the Standards and Compliance track.

[[EC end_card | id=S46 | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | brief="End card: 'Flavio Negri, Director and Chief Architect, SCAITECHS LTD', info@scaitechs.com, pointers to the Instruction Sets in MRI Evolution video and the SFG20 episode. Disclaimer: 'Indicative information only. Examples are synthetic. Validate with vendor documentation and your own testing. SCAITECHS LTD accepts no responsibility for errors or for decisions based on this content.' AI presenter notice: 'Ada is an AI-generated presenter. The voice is synthetic.'" | disclaimer="General information only, not professional advice. Examples are synthetic. SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice. SCAITECHS LTD is not affiliated with MRI Software." | ai_notice="Ada is an AI-generated presenter. The voice is synthetic." | beats=1.5;3.0;4.5 | motion="end card elements slide in staggered; disclaimer and AI-presenter label" | est="9:56.5-10:07.2 (11 s)"]]

**NARRATION:** Thanks for watching.
The presenter and voice in this video are AI-generated.
[[+ step=2]]
Examples are synthetic; always validate with the vendor's documentation and your own testing.



## Self-check against Visual Standard v3 (generated by j09_validate.py)

| # | Rule (Visual Standard v3, long format) | Required | This file | Result |
|---|---|---|---|---|
| 1 | Narration identical to source (turns, order, words) | 0 differences | 35/35 turns, 0 differences | PASS |
| 2 | Speaker labels use presenter / [FRENCH or SPANISH CHALLENGER] | 0 | 0 legacy labels | PASS |
| 3 | Runtime (long 10 to 14.5 min) | 10:00 to 14:30 | 10:07.2 | PASS |
| 4 | Max seconds with no visual change | <= 12 s | 9.4 s (at 1:46.0) | PASS |
| 5 | Max static seconds in first 30 s | <= 4 s | 1.5 s | PASS |
| 6 | Hook: first visual + spoken line within 5 s | T01 at 0 s, speech < 5 s | T01 at 0.0 s; speech at 0.0 s | PASS |
| 7 | Title slide within 5 to 8 s of start, max 4 s | start <= 8 s, <= 4 s | 0:04.1 2.9 s | PASS |
| 8 | Animated diagrams that build (T04, T05, T10) | >= 4 | 9 | PASS |
| 9 | Animated charts or counters (T08, T09) | >= 3 | 3 | PASS |
| 10 | Photos or B-roll (licence-safe) | >= 6 | 10 | PASS |
| 11 | Code / SQL highlight panels (T12) | >= 2 (technical topics) | 0 (N/A: non-code topic, source has no code/SQL on screen; none invented) | PASS |
| 12 | Comparison tables or matrices (T06, T07) | >= 2 | 3 | PASS |
| 13 | Timeline or process animations (T14) | >= 1 | 7 | PASS |
| 14 | Kinetic typography key points (KT) | >= 6 | 6 | PASS |
| 15 | Picture-in-picture presenter moments | >= 3 | 4 | PASS |
| 16 | Challenger question cards (T15) | >= 2 | 5 | PASS |
| 17 | Distinct layout templates (T01-T15) | >= 8 | 11 (T01, T02, T03, T04, T05, T07, T08, T09, T13, T14, T15) | PASS |
| 18 | Same template twice in a row (chapter wipes ignored) | 0 | 0 | PASS |
| 19 | Largest template share of runtime | < 25% | T14 22.4% | PASS |
| 20 | Visual changes per minute (worst minute) | >= 6 | 9 (average 14) | PASS |
| 21 | Max gap between pattern interrupts | <= 75 s | 47 s | PASS |
| 22 | Every scene on screen at least 1.5 s (no zero-length scenes) | 0 | 0 short | PASS |
| 23 | Kinetic typography scenes max 6 s | 0 | 0 over | PASS |
| 24 | Kinetic typography max 6 words on screen | 0 | 0 over | PASS |
| 25 | Full-bleed photo / B-roll per chapter (close excluded) | every content chapter | 8/8 chapters | PASS |
| 26 | Lint: product names in full, DB names in capitals | clean | clean | PASS |
| 27 | Lint: no retired names or unapproved challenger names | none | none | PASS |

Overall: **PASS** (27/27). Estimated runtime 10:07.2 (145 words a minute plus reading holds; the factory's word timestamps replace these estimates). Scenes: 59. Template share of runtime: T14 22.3%, T02 13.3%, T04 13.0%, T13 10.7%, PH 6.9%, T07 6.0%, T05 5.2%, T08 5.0%, KT 4.7%, T03 3.9%, T15 3.1%, T09 1.9%, EC 1.8%, CW 0.9%, T01 0.7%, TS 0.5%.

### Open points for this file
- Ada slide-narration voice: open decision (Flavio). Ada on camera = HeyGen Antonia, never cloned.
- Challenger names not approved: [FRENCH CHALLENGER] / [SPANISH CHALLENGER], provisional voices Gemini Puck / Leda.
- Automated pre-pass: scenes marked "Derived from narration" were added where the source had no visual brief, to meet the v3 counts; the counters only show figures spoken in the script. Check them in the Gemini visual rubric and the Claude frame check before render.

### Peer review P2 (21 Dec 2026)
- Re-validated after peer-review fixes: 27/27 PASS (j09_validate.py, presenter Ada). Changes: narration aligned word for word with the new script version; spoken episode number removed (Episode fourteen) - house rule, no episode numbers in public content; series banner and end-card pointers: episode numbers removed; end card: MRI non-affiliation line added; est timings re-stamped; j09_validate.py presenter Ada 27/27 PASS
