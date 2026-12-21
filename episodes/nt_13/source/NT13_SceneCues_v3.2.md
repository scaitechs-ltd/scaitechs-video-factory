---
clearance: public
title: NT13 scene-cue script v3.2 (Visual Standard v3)
source: NT13_Instruction_Sets_MRI_Evolution_Script_v1.1.md (new version, Drive id in INDEX_PeerReview_Ada_SUP_BSAD_NT_v1.0.md), narration identical to that script word for word
standard: SCAITECHS Video Visual Standard v3.0 (Google Doc 1BIXWjKjfh6n6vQV9igEocVCNI_J-6vxtkxPTyZ2a8DI)
job: J09, 20 Dec 2026; v3.1 upgrade 21 Dec 2026 (day-run worker D5)
upgrade: "v3.1 replaces every scene marked Derived from narration with a concrete visual (diagram, comparison, payload table, code or config window, timeline, checklist) built only from facts in the source script; upgraded scenes carry upgraded_v3.1=yes. Narration unchanged word for word. v3.0 is kept unchanged."
method: "Automated cue pre-pass (Claude, rule-based on the catalogue trigger column, Standard 3.2 'auto-cueing'), validated by j09_validate.py. Stored as a new version; the source script is not changed. The Gemini visual rubric and Claude frame check still apply before render."
version: v3.2
supersedes: NT13_SceneCues_v3.1.md | 1Ix59M85xk_jBmfY1HdvlpZItX43i8D9O
date: 2026-12-21
changes_p2: "narration aligned word for word with the new script version | spoken episode number removed (Episode thirteen) - house rule, no episode numbers in public content | series banner and end-card pointers: episode numbers removed | end card: MRI non-affiliation line added | 'Evolution Go' corrected to the app name 'M R I Evo GO app' (App Store listing MRI Evo GO) | est timings re-stamped; j09_validate.py presenter Ada 27/27 PASS"
---

# Instruction Sets in MRI Evolution: Designing the Library That Drives Every Task

**Episode:** NT13. **Source format:** v2 (NARRATION / ADA / CHALLENGER lines with ON SCREEN briefs).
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

[[T01 hook_burst | id=S01 | text="Why the library matters" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | sfx=whoosh | broll="Full-bleed B-roll: HVAC unit maintenance, hands and tools only" | kw="HVAC maintenance hands tools; facility maintenance" | src="Pexels or Pixabay video" | motion="full-bleed B-roll with Ken Burns from frame 1; kinetic headline punches in word by word; icon pop" | est="0:00.0-0:04.1 (4 s)"]]

**NARRATION:** M R I Evolution and M R I Concept.
[[TS title_slide | id=S02 | text="Instruction Sets in MRI Evolution: Designing the Library That Drives Every Task" | brief="House-style title slide. Series banner: 'MRI Evolution and MRI Concept'. Title: 'Instruction Sets in MRI Evolution'. Board in the London room shows the SCAITECHS logo and the topic title." | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | motion="house-style title slide; elements slide in staggered 0.1 s" | est="0:04.1-0:07.4 (3 s)"]]
Today: instruction sets, the library that drives every
[[KT kinetic | id=S03 | text="Planned and reactive task" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | motion="words punch in and stack; area-colour underline sweep" | est="0:07.4-0:09.1 (2 s)"]]
planned and reactive task.

---

## 1. Why the library matters

[[CW chapter_wipe | id=S04 | text="Chapter 1 - Why the library matters" | chapter=1 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="0:09.1-0:09.7 (1 s)"]]

[[T02 presenter | id=S05 | text="I'm Ada, an AI-generated presenter." | slot=[ADA ON SCREEN] | layout=split with photo | staging="Ada standing near her desk, tablet in hand; camera moves from full body to close-up; AI presenter label in the corner." | lower_third="Ada, AI presenter, SCAITECHS Academy + AI-presenter label (4 s)" | photo="Right half: abstract network of lights, slow drift" | kw="abstract network lights; circuit board macro" | src="Pexels, Pixabay or Unsplash" | keywords="Ask a facilities team what drives...; That's only half the answer.; The PPM says when...; The instruction set says what the..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | est="0:09.7-0:28.3 (19 s)"]]

**ADA:** I'm Ada, an AI-generated presenter.
[[+ step=2]]
Ask a facilities team what drives their planned maintenance,
[[+ step=3]]
and they'll say the P P Ms.
[[+ step=4]]
That's only half the answer.
[[+ step=5]]
The P P M says when,
[[+ step=6]]
and on what.
[[+ step=7]]
The instruction set says what the work actually is.

[[T04 architecture | id=S06 | text="One instruction set card in the centre..." | brief="One instruction set card in the centre; lines fan out to dozens, then hundreds of PPM cards." | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | hold=1.5 | est="0:28.3-0:33.9 (6 s)"]]

**NARRATION:** One instruction set can sit behind hundreds of planned
[[PH photo | id=X01 | text="Why the library matters" | photo="Full-bleed: empty hospital corridor, soft light, no people, no signage" | kw="empty hospital corridor; hospital plant room" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="0:33.9-0:39.7 (6 s)"]]
preventative maintenance records.
Get it right, and every one of them inherits good data.
[[T04 architecture | id=X02 | brief="previous visual returns and continues building" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | hold=1.5 | est="0:39.7-1:04.0 (24 s)"]]
Get it wrong, and the error repeats across the estate:
[[+ step=4]]
a wrong estimate inflates the resource plan, a missing step leaves an audit gap on every site.
[[+ step=5]]
And because the library is shared, nobody notices the error from inside a single task.
[[+ step=6]]
It only shows up when someone asks the whole estate the same question.

[[T15 challenger | id=S07 | text="So it's a template. Why does a template need a whole episode?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="1:04.0-1:09.3 (5 s)"]]

**[FRENCH CHALLENGER]:** So it's a template.
Why does a template need a whole episode?

[[T02 presenter | id=S08 | text="Because most libraries weren't designed." | slot=[ADA ON SCREEN] | layout=full frame | keywords="They grew.; Someone copied a record, a contract...; Today we'll design one properly." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="1:09.3-1:22.2 (13 s)"]]

**ADA:** Because most libraries weren't designed.
They grew.
[[+ step=2]]
Someone copied a record, a contract went live in a hurry, a spreadsheet was loaded "just for now".
[[+ step=3]]
Today we'll design one properly.

---

## 2. Anatomy of an instruction set

[[CW chapter_wipe | id=S09 | text="Chapter 2 - Anatomy of an instruction set" | chapter=2 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="1:22.2-1:22.8 (1 s)"]]

[[T08 metric | id=X20 | text="5 layers" | brief="Counter for the figure spoken here: '5 layers' (Think of an instruction set as five layers.)" | illustrative=true | sfx=tick | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | hold=1.6 | est="1:22.8-1:24.4 (2 s)"]]
[[T04 architecture | id=S10 | text="Five stacked layers build up: Identity, Control..." | brief="Five stacked layers build up: Identity, Control values, Scheduling hints, Estimates, Content and requirements." | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | hold=1.5 | est="1:24.4-1:48.2 (24 s)"]]

**NARRATION:** Think of an instruction set as five layers.
Identity: the description, code, category, discipline and group.
[[+ step=2]]
Control values: priority, compliance, the master instruction flag, version and version date.
Scheduling hints: an optional period and frequency.
[[+ step=3]]
Estimates: staff, time and costs.
And content: the instruction text, the steps, skills, stock, permits, regulations and documents.

[[T05 migration_path | id=S11 | text="Use For" | brief="'Use For' field highlighted, with four chips: Call Logging, PPM, Scheduled Tasks, At Your Service." | items="Use For" | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | hold=1.5 | est="1:48.2-2:04.2 (16 s)"]]

**NARRATION:** One field deserves attention straight away: use for.
It decides where the set can be chosen: call logging,
[[+ step=2]]
P P M, scheduled tasks, or the occupier service app.
Keep planned and reactive sets apart.
[[PH photo | id=X03 | text="Anatomy of an instruction set" | photo="Full-bleed: service desk with headsets and monitors, faces not identifiable" | kw="service desk headset office; IT support desk" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="2:04.2-2:10.4 (6 s)"]]
Otherwise call handlers scroll through long technical descriptions, and planned work picks up reactive priorities.

[[T07 comparison | id=S12 | text="AHU service" | brief="Two record cards side by side. Left, red: 'AHU service', code 'AHU1', Use For both, no steps, Master unticked. Right, green: 'Air handling unit: quarterly planned service', MEC-AHU-03M, Use For PPM, seven steps, Master ticked, version 2.1." | items="AHU service; AHU1; Air handling unit: quarterly planned service" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | hold=1.5 | est="2:10.4-2:26.7 (16 s)"]]

**NARRATION:** Here's the difference in practice.
On the left, a typical inherited record.
[[+ step=2 | text="AHU1"]]
On the right, a governed one: a readable description, a structured code,
[[+ step=3 | text="Air handling unit: quarterly planned service"]]
a single purpose, real steps, and a version you can audit.

[[T15 challenger | id=S13 | text="Does the code really matter if users search by description?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="2:26.7-2:31.3 (5 s)"]]

**[SPANISH CHALLENGER]:** Does the code really matter if users search by description?

[[T03 pip | id=S14 | text="It does." | main="answer keywords build beside the presenter" | keywords="Reports group by code, cross-references after...; A description can be improved tomorrow.; A code should never change meaning." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="2:31.3-2:44.1 (13 s)"]]

**NARRATION:** It does.
Reports group by code, cross-references after a migration depend on it, and auditors ask for it.
[[+ step=2]]
A description can be improved tomorrow.
A code should never change meaning.

---

## 3. Steps: where the evidence lives

[[CW chapter_wipe | id=S15 | text="Chapter 3 - Steps: where the evidence lives" | chapter=3 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="2:44.1-2:44.7 (1 s)"]]

[[T09 chart | id=S16 | text="Instruction Text tab shown as a grey..." | brief="Instruction Text tab shown as a grey paragraph; then the Steps tab slides over it with a structured grid." | illustrative=true | motion="bars grow from baseline / line draws left to right; highlight moves to the key mark; takeaway title types in" | hold=1.5 | est="2:44.7-2:54.0 (9 s)"]]

**NARRATION:** Instruction text is free text.
Useful for context, but you can't measure it.
Steps are the structured part.
[[T14 timeline | id=X21 | text="A step is a question with a type" | brief="Upgraded v3.1 (built from the script facts): a line of instruction-set steps draws left to right; each step pops with its feedback-type chip; the number step opens a range bar with minimum and maximum" | milestones="Step 10 Belt condition: Pass / Fail; Step 20 Guard refitted: Yes / No; Step 30 Belt tension reading: Number, min and max; Step 40 Bearing temperature: Temperature" | range="Step 30 range bar: minimum 4, maximum 6 (synthetic), a sample value 5 lands inside in green" | illustrative="Synthetic steps and values" | motion="line draws (linear); milestones pop as named; now marker slides" | upgraded_v3.1=yes | est="2:54.0-3:06.0 (12 s)"]]
Each step is a question with a feedback type: pass or fail, yes or no, a number, a temperature.
[[+ step=3]]
And a number can carry a minimum and a maximum.

[[T07 comparison | id=S17 | text="Check supply air temperature: free text OK" | brief="Side-by-side table. Weak: 'Check supply air temperature: free text OK'. Strong: 'Supply air temperature, numeric, 14 to 22 °C'. Caption: 'Synthetic values'." | items="Check supply air temperature: free text OK; Supply air temperature, numeric, 14 to 22 °C; Synthetic values" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | hold=1.5 | est="3:06.0-3:15.0 (9 s)"]]

**NARRATION:** "Checked?" proves only that someone ticked a box.
A value inside a range proves what was found.

[[T06 matrix | id=S18 | text="Belt condition acceptable?" | brief="Step grid for a synthetic quarterly air handling unit inspection. Step 30 'Belt condition acceptable?' answered Fail; child steps 31 and 32 drop open beneath it." | items="Belt condition acceptable?" | motion="grid builds row by row; ticks, crosses and warning icons pop per cell with stagger; key column highlights" | est="3:15.0-3:31.1 (16 s)"]]

**NARRATION:** Parent and child steps let you branch.
A fail on the belt check opens two child steps:
[[+ step=2]]
describe the defect, and say whether a new belt was fitted.
The normal path stays short.
[[+ step=3]]
The exception path is thorough.

[[T04 architecture | id=S19 | text="Padlock icon on steps 10, 20, 30..." | brief="Padlock icon on steps 10, 20, 30 and 50. Mobile phone mock-up with the Complete button greyed out until they are answered." | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="3:31.1-3:35.6 (5 s)"]]

**NARRATION:** Then the most powerful control in the record: compulsory steps.
[[PH photo | id=X04 | text="Steps: where the evidence lives" | photo="Full-bleed: clipboard with a blank inspection checklist on a plant-room surface" | kw="clipboard inspection checklist; building inspection" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="3:35.6-3:45.2 (10 s)"]]
They must be answered before the task can be completed in the M R I Evo GO app or signed off to history.

[[T15 challenger | id=S20 | text="So make everything compulsory and the data's perfect?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="3:45.2-3:48.9 (4 s)"]]

**[FRENCH CHALLENGER]:** So make everything compulsory and the data's perfect?

[[T02 presenter | id=S21 | text="The opposite." | slot=[ADA ON SCREEN] | layout=full frame | keywords="Make everything compulsory, and engineers type...; Make compulsory what proves safety, statutory...; Nothing else." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="3:48.9-4:00.9 (12 s)"]]

**ADA:** The opposite.
Make everything compulsory, and engineers type the first value that lets them close.
[[+ step=2]]
Make compulsory what proves safety, statutory evidence and the key measurements.
Nothing else.

[[T11 pitfall | id=S22 | text="Step period and frequency are informational only." | brief="Warning card: 'Step period and frequency are informational only.'" | items="Step period and frequency are informational only." | motion="warning icon shakes once; card flips from red-tinted Pitfall to area-colour Fix" | est="4:00.9-4:18.2 (17 s)"]]

**NARRATION:** One trap.
Steps have their own period and frequency fields, but the guide describes them as informational.
[[+ step=2]]
They don't hide a step on the monthly visit.
[[+ step=3]]
If the work differs by frequency, you need separate sets, or P P M families.

---

## 4. Estimates: small numbers, big plans

[[CW chapter_wipe | id=S23 | text="Chapter 4 - Estimates: small numbers, big plans" | chapter=4 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="4:18.2-4:18.8 (1 s)"]]

[[T04 architecture | id=S24 | text="Estimates panel: No. Staff, Est. Time, Total..." | brief="Estimates panel: No. Staff, Est. Time, Total Man Hours, labour, stock and plant costs, Est. Total Cost." | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="4:18.8-4:32.0 (13 s)"]]

**NARRATION:** Estimates look harmless: number of staff, estimated time, and costs.
Total man hours is staff multiplied by time.
[[+ step=2]]
But these values flow into every P P M that uses the set.

[[T13 checklist | id=S25 | text="2 staff × 1.5 h = 3.0 h per visit; 420 PPMs..." | brief="Synthetic calculation builds line by line: '2 staff × 1.5 h = 3.0 h per visit; 420 PPMs × 4 visits = 1,680 visits; 5,040 h a year'. Then the corrected line: '1 staff → 2,520 h a year'. Red label: '2,520 phantom hours'." | items="2 staff × 1.5 h = 3.0 h per visit; 420 PPMs × 4 visits = 1,680 visits; 5,040 h a year; 1 staff → 2,520 h a year; 2,520 phantom hours" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="4:32.0-4:41.8 (10 s)"]]

**NARRATION:** A synthetic example.
One set still carries two staff from the original tender, though one person does the work.
[[T08 metric | id=X18 | text="2,500 hours" | brief="Counter for the figure spoken here: '2,500 hours' (Four hundred and twenty quarterly P P Ms later, the plan shows two thousand five hundred hours a...)" | illustrative=true | sfx=tick | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="4:41.8-4:50.1 (8 s)"]]
Four hundred and twenty quarterly P P Ms later, the plan shows two thousand five hundred hours a year that
[[T13 checklist | id=X19 | brief="previous visual returns and continues building" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | est="4:50.1-4:55.0 (5 s)"]]
nobody will ever work.
More than one full-time engineer who doesn't exist.

[[T15 challenger | id=S26 | text="Where should estimates come from, then?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="4:55.0-4:57.9 (3 s)"]]

**[SPANISH CHALLENGER]:** Where should estimates come from, then?

[[T03 pip | id=S27 | text="From recorded actual times, reviewed every year." | main="answer keywords build beside the presenter" | keywords="Not from the tender.; Keep travel out of sets used...; And if a PPM..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="4:57.9-5:02.9 (5 s)"]]

**NARRATION:** From recorded actual times, reviewed every year.
Not from the tender.
[[PH photo | id=X05 | text="Estimates: small numbers, big plans" | photo="Full-bleed: HVAC unit maintenance, hands and tools only" | kw="HVAC maintenance hands tools; facility maintenance" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="5:02.9-5:07.0 (4 s)"]]
Keep travel out of sets used across very different sites.
[[T03 pip | id=X06 | brief="previous visual returns and continues building" | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="5:07.0-5:11.6 (5 s)"]]
And if a P P M multiplies estimates by asset quantity,
[[KT kinetic | id=X17 | text="Estimates: small numbers, big plans" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="5:11.6-5:15.3 (4 s)"]]
make sure the set's estimate really is per unit.

---

## 5. Requirements, documents and contracts

[[CW chapter_wipe | id=S28 | text="Chapter 5 - Requirements, documents and contracts" | chapter=5 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="5:15.3-5:15.9 (1 s)"]]

[[T04 architecture | id=S29 | text="Sub-tab icons appear in a row: Requirements..." | brief="Sub-tab icons appear in a row: Requirements, Stock, Permits, Regulations, Compulsory Documents, Master Rate Items." | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="5:15.9-5:39.9 (24 s)"]]

**NARRATION:** Beyond the steps, the set carries everything else the job needs.
Skills, so only qualified people are offered.
Stock.
[[+ step=2]]
Permits.
Regulations, so compliance reports can ask which open tasks carry a given rule.
And compulsory documents.
[[+ step=3]]
Link regulations here, once, rather than typing them on each task,
[[+ step=4]]
and keep that list short, current and owned by someone.

[[T05 migration_path | id=S30 | text="Test certificate" | brief="Task status bar: Issued, In progress, Complete. The Complete step stays locked until a 'Test certificate' document icon drops in." | items="Test certificate" | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | est="5:39.9-5:52.3 (12 s)"]]

**NARRATION:** Compulsory documents turn an after-the-event chase into a control.
[[+ step=2]]
If a statutory test produces a certificate, make the certificate compulsory.
[[+ step=3]]
The task can't reach complete or history without it.

[[PH photo | id=S31 | text="A logistics operator: new contract, three warehouses, no instruction set selectable." | brief="Scenario card: 'A logistics operator: new contract, three warehouses, no instruction set selectable.'" | items="A logistics operator: new contract, three warehouses, no instruction set selectable." | tag="Synthetic example" | photo="Full-bleed: service desk with headsets and monitors, faces not identifiable" | kw="service desk headset office; IT support desk" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="5:52.3-6:19.2 (27 s)"]]

**NARRATION:** And the support call everyone has seen.
[[+ step=2]]
In a synthetic example, a logistics company built a clean set of loading bay instruction sets for a new contract,
[[+ step=3]]
and none of them could be selected.
[[+ step=4]]
Instruction sets must be assigned to the contract before they can be used,
[[+ step=5]]
and for P P M actions they must be active
and have a compatible use for value.

[[T13 checklist | id=S32 | text="Assigned to contract view" | brief="Three ticks: 'Assigned to contract view', 'Active', 'Use For matches'." | items="Assigned to contract view; Active; Use For matches" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="6:19.2-6:29.8 (11 s)"]]

**NARRATION:** Three conditions, every time.
[[+ step=2 | text="Active"]]
In that synthetic case, the team also built a small report listing active sets with no contract,
[[KT kinetic | id=X15 | text="Requirements, documents and contracts" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="6:29.8-6:32.7 (3 s)"]]
and now runs it before every mobilisation.
[[T13 checklist | id=X16 | brief="previous visual returns and continues building" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | est="6:32.7-6:39.3 (7 s)"]]
Put contract assignment on the release checklist, not on the list of things to fix later.

---

## 6. From library to PPM and helpdesk

[[CW chapter_wipe | id=S33 | text="Chapter 6 - From library to PPM and helpdesk" | chapter=6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="6:39.3-6:39.9 (1 s)"]]

[[T07 comparison | id=S34 | text="Editable" | brief="Arrow from an instruction set card to a PPM form; fields fly across and land: Code, Priority, Compliance, Discipline, estimates, Regulations. 'Editable' tags appear on several." | items="Editable" | pip=Ada | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | est="6:39.9-6:53.9 (14 s)"]]

**NARRATION:** When a planner picks an instruction set on a P P M,
[[+ step=2]]
M R I Evolution copies code, priority, compliance, discipline, the estimates
and regulations.
[[+ step=3]]
Several are editable on the P P M.

[[T15 challenger | id=S35 | text="And if I change the set next month, do all the P..." | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="6:53.9-7:00.5 (7 s)"]]

**[FRENCH CHALLENGER]:** And if I change the set next month, do all the P P Ms follow?

[[T02 presenter | id=S36 | text="Test it on your release." | slot=[ADA ON SCREEN] | layout=full frame | keywords="Behaviour can differ by field, and...; Plan content changes between cycles, so..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="7:00.5-7:10.5 (10 s)"]]

**ADA:** Test it on your release.
[[+ step=2]]
Behaviour can differ by field, and tasks already issued usually keep what they had when they were issued.
[[PH photo | id=X07 | text="From library to PPM and helpdesk" | photo="Full-bleed: university campus buildings at dusk, no signage" | kw="university campus buildings; empty lecture hall" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="7:10.5-7:17.5 (7 s)"]]
Plan content changes between cycles, so a programme doesn't mix old and new steps without anyone noticing.

[[T04 architecture | id=S37 | text="AHU QTR INSP v3" | brief="Advanced Helpdesk drop-down. Bad entry: 'AHU QTR INSP v3'. Good entry: 'Air conditioning: no cooling in a room'. Instruction Text shown as triage prompts." | items="AHU QTR INSP v3; Air conditioning: no cooling in a room" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="7:17.5-7:33.2 (16 s)"]]

**NARRATION:** On the reactive side, the description becomes the problem code in the helpdesk,
[[+ step=2 | text="Air conditioning: no cooling in a room"]]
and the instruction text can prompt the call handler with questions.
[[+ step=3]]
So write descriptions for someone choosing under pressure, and keep the list short.
[[KT kinetic | id=X14 | text="From library to PPM and helpdesk" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="7:33.2-7:36.5 (3 s)"]]
A drop-down with six hundred entries isn't triage.

---

## 7. Designing and governing the library

[[CW chapter_wipe | id=S38 | text="Chapter 7 - Designing and governing the library" | chapter=7 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="7:36.5-7:37.1 (1 s)"]]

[[T02 presenter | id=S39 | text="Now the design decision that shapes..." | slot=[ADA ON SCREEN] | layout=full frame | staging="Ada seated at the meeting table; board with logo and topic title in focus behind her." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="7:37.1-7:42.9 (6 s)"]]

**ADA:** Now the design decision that shapes everything: how specific should each set be?

[[T04 architecture | id=S40 | text="drift" | brief="Four columns: Generic, Asset type plus frequency (highlighted green), Per model, Per site (red 'drift' label)." | items="drift" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="7:42.9-8:03.1 (20 s)"]]

**NARRATION:** Generic sets are easy to govern but too vague.
Per model explodes in size.
[[+ step=2]]
Per site copies drift apart until a fix made in one place is missing everywhere else.
[[+ step=3]]
Most mature libraries settle on asset type plus frequency, with variants only where the work is genuinely different.

[[T05 migration_path | id=S41 | text="Invented convention" | brief="Coding convention: Discipline, asset type, frequency, optional variant. Examples: MEC-AHU-03M, ELE-LTG-12M-STAT. Caption: 'Invented convention'." | items="Invented convention" | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | est="8:03.1-8:10.2 (7 s)"]]

**NARRATION:** Give every set a readable, stable code, and never reuse a retired code for different work.

[[T04 architecture | id=S42 | text="Five-step change flow: Request, Engineer and planner..." | brief="Five-step change flow: Request, Engineer and planner review, Test issue on mobile, Go live with new version, Brief supervisors." | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="8:10.2-8:20.5 (10 s)"]]

**NARRATION:** Then govern it.
Tick master instruction on every shared set, so only authorised people can edit it.
[[+ step=2]]
Use the version and version date fields.
[[KT kinetic | id=X13 | text="Designing and governing the library" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="8:20.5-8:25.9 (5 s)"]]
Test every change by issuing a task and completing it on a device.
[[PH photo | id=X08 | text="Designing and governing the library" | photo="Full-bleed: high-rise residential block exterior, looking up, no signage" | kw="high-rise residential building exterior; apartment tower" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="8:25.9-8:30.4 (5 s)"]]
And keep a short change log outside the system as well:
[[T04 architecture | id=X09 | brief="previous visual returns and continues building" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="8:30.4-8:39.9 (10 s)"]]
code, old and new version, date, reason and approver.
[[+ step=6]]
It answers the question every auditor asks: when did this step change, and why?

[[T05 migration_path | id=S43 | text="SFG20 module: Smart Words on steps, Schedule field (6.3.0.0, licensed)" | brief="Small panel: 'SFG20 module: Smart Words on steps, Schedule field (6.3.0.0, licensed)'. Lock icon over 'Do not copy licensed content'." | items="SFG20 module: Smart Words on steps, Schedule field (6.3.0.0, licensed); Do not copy licensed content" | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | est="8:39.9-8:59.8 (20 s)"]]

**NARRATION:** If you hold an S F G twenty licence and M R I's module,
[[+ step=2 | text="Do not copy licensed content"]]
let the integration manage the content it governs, and keep your local additions separate.
[[+ step=3]]
If you don't hold a licence, don't copy the standard into your sets.
Write your own, or license it.

---

## 8. The checklist

[[CW chapter_wipe | id=S44 | text="Chapter 8 - The checklist" | chapter=8 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="8:59.8-9:00.4 (1 s)"]]

[[T13 checklist | id=S45 | text="Checklist" | brief="Checklist ticks one by one, chapter bar shows 'Checklist'." | items="Checklist" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | est="9:00.4-9:14.9 (14 s)"]]

**NARRATION:** Reference lists agreed before loading.
One clear use for each set.
Planned sets split by frequency.
[[+ step=2]]
Key checks structured, with ranges.
Compulsory steps kept to safety, statutory evidence and key values.
Estimates from actuals.
[[PH photo | id=X10 | text="The checklist" | photo="Full-bleed: close-up of a fire door closer on a plain fire door" | kw="fire door closer detail; fire extinguisher on wall" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="9:14.9-9:21.9 (7 s)"]]
Skills, permits and regulations linked.
Compulsory documents for certificates.
Contract assignment done.
Master instruction ticked, version maintained.
[[T13 checklist | id=X11 | brief="previous visual returns and continues building" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | est="9:21.9-9:27.3 (5 s)"]]
And library reports, such as sets with no compulsory steps, reviewed every month.

[[T15 challenger | id=S46 | text="If I only fix one thing this month?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="9:27.3-9:31.0 (4 s)"]]

**[SPANISH CHALLENGER]:** If I only fix one thing this month?

[[T02 presenter | id=S47 | text="Run a report of planned sets..." | slot=[ADA ON SCREEN] | layout=full frame | keywords="That's where tasks close with nothing..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="9:31.0-9:38.4 (7 s)"]]

**ADA:** Run a report of planned sets with no compulsory steps.
That's where tasks close with nothing recorded.

---

## 9. Close and end card

[[CW chapter_wipe | id=S48 | text="Close" | chapter=9 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="9:38.4-9:39.0 (1 s)"]]

[[T13 checklist | id=S49 | text="Structure the evidence" | brief="Summary slide with three takeaways: 'Structure the evidence', 'Estimates from actuals', 'Govern the library'." | items="Structure the evidence; Estimates from actuals; Govern the library" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="9:39.0-9:53.3 (14 s)"]]

**NARRATION:** Structure the evidence.
Base estimates on actuals.
Govern the library like the asset it is.
[[+ step=2 | text="Estimates from actuals"]]
The full article, with every table from this video, is on the Sky Tecks website.
[[KT kinetic | id=X12 | text="Close" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="9:53.3-9:58.3 (5 s)"]]
Next in the series: planned preventive maintenance in M R I Evolution.

[[EC end_card | id=S50 | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | brief="End card: 'Flavio Negri, Director and Chief Architect, SCAITECHS LTD', info@scaitechs.com, pointers to the PPM in MRI Evolution video and the SFG20 episode in the Standards and Compliance track. Disclaimer: 'Indicative information only. Examples are synthetic. Validate with vendor documentation and your own testing. SCAITECHS LTD accepts no responsibility for errors or for decisions based on this content.' AI presenter notice: 'Ada is an AI-generated presenter. The voice is synthetic.'" | disclaimer="General information only, not professional advice. Examples are synthetic. SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice. SCAITECHS LTD is not affiliated with MRI Software." | ai_notice="Ada is an AI-generated presenter. The voice is synthetic." | beats=1.5;3.0;4.5 | motion="end card elements slide in staggered; disclaimer and AI-presenter label" | est="9:58.3-10:09.0 (11 s)"]]

**NARRATION:** Thanks for watching.
The presenter and voice in this video are AI-generated.
[[+ step=2]]
Examples are synthetic; always validate with the vendor's documentation and your own testing.



## Self-check against Visual Standard v3 (generated by j09_validate.py)

| # | Rule (Visual Standard v3, long format) | Required | This file | Result |
|---|---|---|---|---|
| 1 | Narration identical to source (turns, order, words) | 0 differences | 39/39 turns, 0 differences | PASS |
| 2 | Speaker labels use presenter / [FRENCH or SPANISH CHALLENGER] | 0 | 0 legacy labels | PASS |
| 3 | Runtime (long 10 to 14.5 min) | 10:00 to 14:30 | 10:09.0 | PASS |
| 4 | Max seconds with no visual change | <= 12 s | 9.8 s (at 4:32.0) | PASS |
| 5 | Max static seconds in first 30 s | <= 4 s | 1.7 s | PASS |
| 6 | Hook: first visual + spoken line within 5 s | T01 at 0 s, speech < 5 s | T01 at 0.0 s; speech at 0.0 s | PASS |
| 7 | Title slide within 5 to 8 s of start, max 4 s | start <= 8 s, <= 4 s | 0:04.1 3.3 s | PASS |
| 8 | Animated diagrams that build (T04, T05, T10) | >= 4 | 14 | PASS |
| 9 | Animated charts or counters (T08, T09) | >= 3 | 3 | PASS |
| 10 | Photos or B-roll (licence-safe) | >= 6 | 10 | PASS |
| 11 | Code / SQL highlight panels (T12) | >= 2 (technical topics) | 0 (N/A: non-code topic, source has no code/SQL on screen; none invented) | PASS |
| 12 | Comparison tables or matrices (T06, T07) | >= 2 | 4 | PASS |
| 13 | Timeline or process animations (T14) | >= 1 | 1 | PASS |
| 14 | Kinetic typography key points (KT) | >= 6 | 6 | PASS |
| 15 | Picture-in-picture presenter moments | >= 3 | 4 | PASS |
| 16 | Challenger question cards (T15) | >= 2 | 6 | PASS |
| 17 | Distinct layout templates (T01-T15) | >= 8 | 13 (T01, T02, T03, T04, T05, T06, T07, T08, T09, T11, T13, T14, T15) | PASS |
| 18 | Same template twice in a row (chapter wipes ignored) | 0 | 0 | PASS |
| 19 | Largest template share of runtime | < 25% | T04 24.8% | PASS |
| 20 | Visual changes per minute (worst minute) | >= 6 | 10 (average 14) | PASS |
| 21 | Max gap between pattern interrupts | <= 75 s | 40 s | PASS |
| 22 | Every scene on screen at least 1.5 s (no zero-length scenes) | 0 | 0 short | PASS |
| 23 | Kinetic typography scenes max 6 s | 0 | 0 over | PASS |
| 24 | Kinetic typography max 6 words on screen | 0 | 0 over | PASS |
| 25 | Full-bleed photo / B-roll per chapter (close excluded) | every content chapter | 8/8 chapters | PASS |
| 26 | Lint: product names in full, DB names in capitals | clean | clean | PASS |
| 27 | Lint: no retired names or unapproved challenger names | none | none | PASS |

Overall: **PASS** (27/27). Estimated runtime 10:09.0 (145 words a minute plus reading holds; the factory's word timestamps replace these estimates). Scenes: 71. Template share of runtime: T04 24.9%, PH 11.4%, T02 11.0%, T13 10.9%, T05 9.1%, T07 6.5%, T15 4.4%, T03 3.7%, KT 3.6%, T11 2.9%, T06 2.7%, T14 2.0%, EC 1.8%, T08 1.6%, T09 1.5%, CW 0.9%, T01 0.7%, TS 0.6%.

### Open points for this file
- Ada slide-narration voice: open decision (Flavio). Ada on camera = HeyGen Antonia, never cloned.
- Challenger names not approved: [FRENCH CHALLENGER] / [SPANISH CHALLENGER], provisional voices Gemini Puck / Leda.
- v3.1 upgrade: 1 of 1 former "Derived from narration" scenes now carry concrete visuals (upgraded_v3.1=yes). Gemini visual-check requests queued earlier were built on v3.0: re-queue for v3.1. The Gemini visual rubric and the Claude frame check still apply before render.

### Peer review P2 (21 Dec 2026)
- Re-validated after peer-review fixes: 27/27 PASS (j09_validate.py, presenter Ada). Changes: narration aligned word for word with the new script version; spoken episode number removed (Episode thirteen) - house rule, no episode numbers in public content; series banner and end-card pointers: episode numbers removed; end card: MRI non-affiliation line added; 'Evolution Go' corrected to the app name 'M R I Evo GO app' (App Store listing MRI Evo GO); est timings re-stamped; j09_validate.py presenter Ada 27/27 PASS
