---
clearance: public
title: BSAD_Ep02 scene-cue script v3.2 (Visual Standard v3)
source: BSAD_Ep02_Script_v2.2.md (new version, Drive id in INDEX_PeerReview_Ada_SUP_BSAD_NT_v1.0.md), narration identical to that script word for word
standard: SCAITECHS Video Visual Standard v3.0 (Google Doc 1BIXWjKjfh6n6vQV9igEocVCNI_J-6vxtkxPTyZ2a8DI)
job: J09, 20 Dec 2026; v3.1 upgrade 21 Dec 2026 (day-run worker D5)
upgrade: "v3.1 replaces every scene marked Derived from narration with a concrete visual (diagram, comparison, payload table, code or config window, timeline, checklist) built only from facts in the source script; upgraded scenes carry upgraded_v3.1=yes. Narration unchanged word for word. v3.0 is kept unchanged."
method: "Automated cue pre-pass (Claude, rule-based on the catalogue trigger column, Standard 3.2 'auto-cueing'), validated by j09_validate.py. Stored as a new version; the source script is not changed. The Gemini visual rubric and Claude frame check still apply before render."
version: v3.2
supersedes: BSAD_Ep02_SceneCues_v3.1.md | 1jY3GY-fOYnwsRa6pkHPg5s3rlq7eU16d
date: 2026-12-21
changes_p2: "narration aligned word for word with the new script version | spoken episode number removed (episode two) - house rule, no episode numbers in public content | est timings re-stamped; j09_validate.py presenter Ada 27/27 PASS"
---

# A Standalone Building Safety Regulator: What It Means for Maintenance Records in IBM Maximo, Maximo Application Suite and MRI Evolution

**Episode:** BSAD_Ep02. **Source format:** R01 (paragraph narration, one SCREEN per chapter with word-for-word anchors).
**Area:** Area 1, CAFM / EAM. **Presenter:** Ada (AI-generated presenter, labelled as AI on screen; on camera HeyGen Antonia, never cloned). **Slide-narration voice:** OPEN DECISION for Flavio (Ada's narration voice is not chosen yet); any "Voice" line in the source header is history only.
**Challengers:** [FRENCH CHALLENGER] (young French man, provisional voice Gemini Puck) and [SPANISH CHALLENGER] (young Spanish woman, provisional voice Gemini Leda). Names not approved. The first challenger follows the J13 allocation; the two then alternate.
**Accent colour:** IBM Maximo blue #1F5FBF (light #5B8FE0). Neutrals: deep navy #0B1726, off-white #F5F7FA, mid grey #6B7785. Fonts Inter / JetBrains Mono. Icons Lucide, 2 px line.
**Format:** long, 16:9 master 1920x1080. **Code panels:** code_na=true (the source has 1 code/SQL visual(s); none invented, as the topic is not code-centred).

## How to read this file

- Spoken text is unchanged from the source. Labels: `NARRATION` = presenter voice-over; `ADA` lines keep the label `ADA`; challenger questions (`CHALLENGER` / `QUESTION`) become `[FRENCH CHALLENGER]` or `[SPANISH CHALLENGER]`. A paragraph or sentence may continue over several lines where a cue marks the trigger word; it is spoken as one.
- Cues are in double square brackets on their own line and are stripped before TTS (Standard 3.2). A scene cue opens a scene that lasts until the next one; `[[+ step=n]]` is a build step on the next word (for R01 sources, steps fire on the SCREEN anchor phrases). `brief` keeps the source's ON SCREEN / SCREEN content (its labels are the on-screen text); "Derived from narration" marks scenes added because the source had no visual there. `est` = estimated time at 145 words a minute plus reading holds.
- **v3.1:** scenes with `upgraded_v3.1=yes` replace the v3.0 placeholder scenes that were marked "Derived from narration". Their fields (nodes, edges, columns, rows, payload, code, milestones, items) are the on-screen content. Figures in them are either spoken in the script or labelled synthetic or illustrative on screen; names in payloads are fictional.
- Numbers on counters and charts are only figures spoken in the script or its synthetic scenarios, labelled "illustrative" on screen. No new figures are invented.
- **Asset policy for every photo and B-roll brief (Standard 3.4):** source from Pexels, Pixabay or Unsplash only (free licences, no attribution required; credit anyway in the description). Log URL, author, licence and download date in assets/manifest.csv. No logos or trademarks, no identifiable people in endorsing or sensitive contexts, no real client sites or names, no editorial-only images, no AI images that imitate product screens. Every photo moves (Ken Burns or gentle pan).
- Chapter bar on every frame except the title slide, full-frame presenter open and close, and end card.

---

## 1. A headline that disappeared

[[T01 hook_burst | id=S01 | text="A headline that disappeared" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | sfx=whoosh | broll="Full-bleed B-roll: plant room pipes, valves and gauges, slow pan" | kw="plant room pipes and valves; HVAC plant room" | src="Pexels or Pixabay video" | motion="full-bleed B-roll with Ken Burns from frame 1; kinetic headline punches in word by word; icon pop" | est="0:00.0-0:02.5 (2 s)"]]

**NARRATION:** I'm Ada, an AI-generated presenter,
[[TS title_slide | id=S02 | text="A Standalone Building Safety Regulator: What It Means for Maintenance Records in IBM Maximo, Maximo Application Suite and MRI Evolution" | brief="House-style title slide (made by the factory): series banner, episode title, SCAITECHS logo" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | motion="house-style title slide; elements slide in staggered 0.1 s" | est="0:02.5-0:04.1 (2 s)"]]
and you are watching
[[KT kinetic | id=S03 | text="Building Safety and Asset Data" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | motion="words punch in and stack; area-colour underline sweep" | est="0:04.1-0:06.2 (2 s)"]]
Building Safety and Asset Data.
[[CW chapter_wipe | id=S04 | text="Chapter 1 - A headline that disappeared" | chapter=1 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="0:06.2-0:06.8 (1 s)"]]
[[T02 presenter | id=S05 | text="In January twenty twenty-six the Building..." | slot=[ADA ON SCREEN] | layout=split with photo | lower_third="Ada, AI presenter, SCAITECHS Academy + AI-presenter label (4 s)" | photo="Right half: clipboard with a blank inspection checklist on a plant-room surface" | kw="clipboard inspection checklist; building inspection" | src="Pexels, Pixabay or Unsplash" | keywords="For many FM teams it was..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | est="0:06.8-0:25.8 (19 s)"]]
In January twenty twenty-six the Building Safety Regulator left
[[+ step=2]]
the Health and Safety Executive
[[+ step=3]]
and became a body of its own.
[[+ step=4]]
For many FM teams it was a headline for
[[+ step=5]]
a day, and then it disappeared,
[[+ step=6]]
because nothing changed overnight in the way buildings are
[[+ step=7]]
maintained.

[[T04 architecture | id=S06 | text="Why look now" | brief="cards screen, heading 'Why look now': The headline: Regulator became its own body in January 2026; The real question: How long to produce our evidence tomorrow?" | items="The headline: Regulator became its own body in January 2026; The real question: How long to produce our evidence tomorrow?" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | est="0:25.8-0:30.0 (4 s)"]]

**NARRATION:** Today we separate what changed from what did not,
[[PH photo | id=X01 | text="A headline that disappeared" | photo="Full-bleed: empty hospital corridor, soft light, no people, no signage" | kw="empty hospital corridor; hospital plant room" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="0:30.0-0:33.7 (4 s)"]]
and look at why this is still a good
[[T04 architecture | id=X02 | brief="previous visual returns and continues building" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="0:33.7-0:55.6 (22 s)"]]
moment to check your maintenance records,
[[+ step=4]]
your audit trails and the CAFM data underneath them.
[[+ step=5]]
A change of regulator is a natural point to ask a simple question:
[[+ step=6]]
if someone asked for our evidence tomorrow,
[[+ step=7 | text="The real question"]]
how long would it take us to produce it, and would we be comfortable with what we sent?

---

## 2. What changed, what did not

[[CW chapter_wipe | id=S07 | text="Chapter 2 - What changed, what did not" | chapter=2 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="0:55.6-0:56.2 (1 s)"]]

[[PH photo | id=S08 | text="What changed, what did not" | photo="Full-bleed: empty hospital corridor, soft light, no people, no signage" | kw="empty hospital corridor; hospital plant room" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="0:56.2-1:22.7 (26 s)"]]

**NARRATION:** On the twenty-seventh of January twenty twenty-six, the Building Safety Regulator became an executive non-departmental public body,
[[+ step=2]]
sponsored by the Ministry of Housing, Communities and Local Government.
[[+ step=3]]
It has its own board and a mandate that points towards a single construction regulator.
[[+ step=4]]
It remains the building control authority for higher-risk buildings, and it still regulates those who manage safety risks in occupied
[[+ step=5]]
ones.

[[T12 code | id=S09 | text="Changed versus not changed" | brief="code2 screen, heading 'Changed versus not changed': Changed: Own body, own board, ministry sponsor, single-regulator path; Not changed: Duties under the Act and its regulations; Scope: Higher-risk buildings in England only" | items="Changed: Own body, own board, ministry sponsor, single-regulator path; Not changed: Duties under the Act and its regulations; Scope: Higher-risk buildings in England only" | illustrative=true | motion="editor-style panel slides in; code types in; key lines highlight in sequence" | est="1:22.7-1:45.4 (23 s)"]]

**NARRATION:** What did not change were the duties.
They still come from the Building Safety Act and its regulations:
[[+ step=2]]
on managing safety risks, on keeping and providing information, and on design
and construction.
[[+ step=3]]
And they still apply to higher-risk buildings in England,
[[+ step=4 | text="Scope"]]
not to every building on a mixed estate of offices, schools and housing.

[[T15 challenger | id=S10 | text="So is there nothing for us to do?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="1:45.4-1:49.1 (4 s)"]]

**[SPANISH CHALLENGER]:** So is there nothing for us to do?

[[T03 pip | id=S11 | text="There is nothing new by law on..." | main="answer keywords build beside the presenter" | keywords="But there is plenty worth checking..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="1:49.1-2:01.9 (13 s)"]]

**NARRATION:** There is nothing new by law on that date.
[[+ step=2]]
But there is plenty worth checking, because the duties that were already there depend entirely on the quality of your
[[+ step=3]]
records.

---

## 3. The road to a single regulator

[[CW chapter_wipe | id=S12 | text="Chapter 3 - Road to a single regulator" | chapter=3 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="2:01.9-2:02.5 (1 s)"]]

[[T04 architecture | id=S13 | text="Timeline as at December 2026" | brief="flow screen, heading 'Timeline as at December 2026': December 2025: Prospectus for a single construction regulator; January 2026: Building Safety Regulator becomes standalone; December 2026: Progress report: in progress, legislation planned; Our stance: Plan for good records, not predictions" | items="December 2025: Prospectus for a single construction regulator; January 2026: Building Safety Regulator becomes standalone; December 2026: Progress report: in progress, legislation planned; Our stance: Plan for good records, not predictions" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="2:02.5-2:31.5 (29 s)"]]

**NARRATION:** In December twenty twenty-five the government published a prospectus for a single construction regulator.
[[+ step=2]]
It said the future regulator would take on the Building Safety Regulator's responsibilities as part of
[[+ step=3 | text="December 2025"]]
a carefully phased transition.
[[+ step=4 | text="January 2026"]]
The consultation outcome page was updated in July twenty twenty-six,
[[+ step=5]]
and the government's December twenty twenty-six progress report lists the single regulator as in progress,
[[+ step=6 | text="December 2026"]]
accepted in principle, with legislation planned later in this Parliament.

[[PH photo | id=S14 | text="Road to a single regulator" | photo="Full-bleed: high-rise residential block exterior, looking up, no signage" | kw="high-rise residential building exterior; apartment tower" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="2:31.5-2:56.7 (25 s)"]]

**NARRATION:** Our view, and it is only a view, is that a regulator built for coherence is more likely,
[[+ step=2]]
not less, to ask for records that are consistent and quick to produce.
[[+ step=3]]
We do not try to predict its priorities or its timetable.
[[+ step=4]]
We plan for good records, because good records serve any regulator, any insurer and any resident who asks.

---

## 4. Duties that make records matter

[[CW chapter_wipe | id=S15 | text="Chapter 4 - Duties that need records" | chapter=4 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="2:56.7-2:57.3 (1 s)"]]

[[T04 architecture | id=S16 | text="Duties that need records" | photo="Full-bleed: laptop showing an out-of-focus dashboard" | kw="dashboard on laptop blurred; analytics screen" | src="Pexels, Pixabay or Unsplash" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="2:57.3-3:18.8 (22 s)"]]

**NARRATION:** Four existing duties already depend on maintenance records.
The first is mandatory occurrence reporting.
[[+ step=2]]
Government guidance says a notice should be given as soon as you can,
[[+ step=3]]
and a report within ten calendar days of the occurrence being identified.
[[+ step=4]]
You cannot report quickly if you cannot find the asset's history quickly.

[[T14 timeline | id=S17 | text="Four duties, one dependency" | brief="cards screen, heading 'Four duties, one dependency': Occurrence reporting: Report within ten calendar days of identification; Safety case: Regimes, results and remedial actions shown; Residents: Specified information for residents aged sixteen plus; Golden thread: Seven-year and five-year limits on retention" | items="Occurrence reporting: Report within ten calendar days of identification; Safety case: Regimes, results and remedial actions shown; Residents: Specified information for residents aged sixteen plus; Golden thread: Seven-year and five-year limits on retention" | motion="line draws (linear); milestones pop as named; now marker slides" | hold=1.5 | est="3:18.8-3:38.1 (19 s)"]]

**NARRATION:** The second is the safety case report and the building assessment certificate.
They rely on showing
[[+ step=2 | text="Safety case"]]
how risks are managed: the inspection regimes, the results and the remedial actions.
The third is information for residents.
[[+ step=3]]
Accountable persons must give specified information to
[[PH photo | id=X03 | text="Duties that need records" | photo="Full-bleed: high-rise residential block exterior, looking up, no signage" | kw="high-rise residential building exterior; apartment tower" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="3:38.1-3:43.5 (5 s)"]]
residents aged sixteen or over.

**NARRATION:** The fourth is the golden thread itself.
[[T14 timeline | id=X04 | brief="previous visual returns and continues building" | motion="line draws (linear); milestones pop as named; now marker slides" | est="3:43.5-3:53.0 (10 s)"]]
The information regulations list what stays in the thread, with
[[+ step=6 | text="Golden thread"]]
limits of seven years for several items and five years for contravention notices.
[[T04 architecture | id=S18 | text="Retention settings follow the thread rules" | brief="Upgraded v3.1 (built from the script facts): the retention limits from the information regulations wired to the two places retention is set" | nodes="Golden thread items; Several items: no more than seven years; Contravention notices: no more than five years; Compliance lead confirms; CAFM system retention; Document store retention" | edges="Golden thread items -> Several items; Golden thread items -> Contravention notices; Several items -> Compliance lead confirms; Contravention notices -> Compliance lead confirms; Compliance lead confirms -> CAFM system retention; Compliance lead confirms -> Document store retention" | highlight="both retention nodes get a green 'confirmed' badge on 'confirmed by your compliance lead'" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | upgraded_v3.1=yes | est="3:53.0-4:01.7 (9 s)"]]
Your retention settings, in the CAFM system and in the document store,
[[+ step=2]]
should follow those rules, confirmed by your compliance lead.

[[T15 challenger | id=S19 | text="Does any of this apply to our offices and schools?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="4:01.7-4:06.2 (5 s)"]]

**[FRENCH CHALLENGER]:** Does any of this apply to our offices and schools?

[[T03 pip | id=S20 | text="Not as a legal duty, because these..." | main="answer keywords build beside the presenter" | keywords="Many teams still apply the same...; That is a sensible choice, but..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="4:06.2-4:26.1 (20 s)"]]

**NARRATION:** Not as a legal duty, because these duties apply to higher-risk buildings.
[[+ step=2]]
Many teams still apply the same discipline everywhere, so that they run one way of working across the estate.
[[+ step=3]]
That is a sensible choice, but describe it as a choice, not as a legal requirement.

---

## 5. The six-question record

[[CW chapter_wipe | id=S21 | text="Chapter 5 - The six-question record" | chapter=5 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="4:26.1-4:26.7 (1 s)"]]

[[PH photo | id=S22 | text="The six-question record" | photo="Full-bleed: construction site with crane at dusk, no logos" | kw="construction site crane; building handover" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="4:26.7-4:49.4 (23 s)"]]

**NARRATION:** Here is a simple test.
[[+ step=2]]
A safety record is good evidence when it answers six questions without anyone phoning a contractor.
[[+ step=3]]
The six questions are which asset, uniquely; where, down to the floor
[[+ step=4]]
or space; when it was due and when it was done;
[[+ step=5]]
who did it; what was found; and what happened next.

[[T06 matrix | id=S23 | text="Six questions, six fields" | brief="Upgraded v3.1 (built from the script facts): matrix mapping each evidence question to the data field to check and the weak substitute to reject" | columns="Question; Field to check; Not good enough" | rows="Which asset? / unique asset number / a description; Where? / floor or space code / the building only; When? / due date and actual finish / one date; Who? / operative and contractor / contractor only; What was found? / structured result and failure code / free text; What next? / linked follow-up job, open or closed / no link" | highlight="rows tick in as named; the last two rows preview the next scene" | motion="grid builds row by row; ticks, crosses and warning icons pop per cell with stagger; one column highlighted in area colour" | upgraded_v3.1=yes | est="4:49.4-5:10.9 (22 s)"]]

**NARRATION:** Each question maps to a field you can check in the data.
[[+ step=2]]
The asset is a unique asset number, not a description.
[[+ step=3]]
The location is a floor or space code, not a building.
[[+ step=4]]
The dates are the due date and the actual finish.
The person is the operative and the contractor.
[[T03 pip | id=X20 | text="The finding is a structured result..." | pip=Ada | main="current visual continues; presenter PiP slides in" | sfx=tick | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="5:10.9-5:20.0 (9 s)"]]
The finding is a structured result and a failure code.
[[+ step=6]]
And the next step is a linked follow-up job, closed or open.

[[T13 checklist | id=S24 | text="Six questions per record" | brief="check screen, heading 'Six questions per record': The questions: What, where, when, who, found, next; Smoke vent test: All six answered; Floor of doors: One record, fourteen doors, no repair; Routine: Thirty random records per building per quarter" | items="The questions: What, where, when, who, found, next; Smoke vent test: All six answered; Floor of doors: One record, fourteen doors, no repair; Routine: Thirty random records per building per quarter" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="5:20.0-5:44.3 (24 s)"]]

**NARRATION:** Score some synthetic records against those six.
A smoke vent test with a unique asset, a floor-level location,
[[+ step=2]]
due and done dates, a named contractor, a structured result
and a closed follow-up
[[+ step=3 | text="Smoke vent test"]]
scores six out of six.
[[+ step=4]]
A single record for fourteen doors on a floor, with the words two failed in the text
[[T03 pip | id=X18 | text="and no linked repair" | pip=Ada | main="current visual continues; presenter PiP slides in" | sfx=tick | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="5:44.3-5:53.0 (9 s)"]]
and no linked repair,
[[+ step=6 | text="Floor of doors"]]
scores two.
A dry riser test with everything except the certificate and the linked repair scores four.

[[T08 metric | id=S25 | text="30 records" | brief="Counter for the figure spoken in the narration: '30 records' (Now make it a routine.)" | keywords="Score thirty records per building each...; The trend tells you whether your..." | illustrative=true | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="5:53.0-6:14.0 (21 s)"]]

**NARRATION:** Now make it a routine.
Score thirty records per building each quarter, pick them at random,
[[+ step=2]]
and track the average over time, by building and by asset class.
[[+ step=3]]
The trend tells you whether your process is improving, and the low scores tell you exactly
[[+ step=4]]
which question your records cannot answer.

---

## 6. Audit trails

[[CW chapter_wipe | id=S26 | text="Chapter 6 - Audit trails" | chapter=6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="6:14.0-6:14.6 (1 s)"]]

[[T04 architecture | id=S27 | text="Audit what changes the evidence" | brief="window screen, heading 'Audit what changes the evidence': eAudit: Per object and per attribute, user and time; Four questions: Fields, retention, closed changes, migration; Purge trap: Nightly job deleted audit older than two years" | items="eAudit: Per object and per attribute, user and time; Four questions: Fields, retention, closed changes, migration; Purge trap: Nightly job deleted audit older than two years" | pip=Ada | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="6:14.6-6:35.7 (21 s)"]]

**NARRATION:** The golden thread principles include accountability, and a record of who changed what.
[[+ step=2]]
In IBM Maximo 7.6.1.2 and Maximo Application Suite, eAudit records changes to selected fields,
[[+ step=3]]
with the user and the time.
It is switched on
[[+ step=4 | text="eAudit"]]
per object and per attribute in Database Configuration, which is why it is
[[T03 pip | id=X17 | text="so often never switched on at..." | pip=Ada | main="current visual continues; presenter PiP slides in" | sfx=tick | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="6:35.7-6:47.7 (12 s)"]]
so often never switched on at all.
Work order status history is kept as standard.
[[+ step=6]]
In MRI Evolution, change history depends on configuration, so confirm it for your release.

[[PH photo | id=S28 | text="Audit trails" | photo="Full-bleed: railway tracks at dusk, no logos" | kw="railway tracks at dusk; bus depot" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="6:47.7-7:13.0 (25 s)"]]

**NARRATION:** There is one more thing to understand about audit.
It cannot reconstruct the past.
[[+ step=2]]
If audit was switched on last month, you have one month of change history,
[[+ step=3]]
and earlier changes are simply not recorded.
So write down the date audit was switched on for each object,
[[+ step=4]]
and make sure that date travels with the evidence when you produce it.

[[T08 metric | id=S29 | text="4 questions" | brief="Counter for the figure spoken in the narration: '4 questions' (Ask four questions about your own system.)" | keywords="Which fields are audited today?; How long is the audit kept?; Can a closed result be changed...; And what happens to the audit..." | illustrative=true | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="7:13.0-7:30.3 (17 s)"]]

**NARRATION:** Ask four questions about your own system.
Which fields are audited today?
How long is the audit kept?
[[+ step=2]]
Can a closed result be changed, and if so, is the change recorded?
[[+ step=3]]
And what happens to the audit history in a migration?

[[T15 challenger | id=S30 | text="Why not audit every field?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="7:30.3-7:32.8 (2 s)"]]

**[SPANISH CHALLENGER]:** Why not audit every field?

[[T03 pip | id=S31 | text="Auditing every field creates noise and uses..." | main="answer keywords build beside the presenter" | keywords="Audit the fields that change the...; Then make sure nobody is purging..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="7:32.8-7:53.0 (20 s)"]]

**NARRATION:** Auditing every field creates noise and uses storage.
[[+ step=2]]
Audit the fields that change the meaning of the evidence: status, location, completion dates, results and failure codes.
[[+ step=3]]
Then make sure nobody is purging them.

[[+ step=4]]
**NARRATION:** One synthetic university found a nightly job deleting audit records older than two years,
[[KT kinetic | id=X12 | text="Audit trails" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="7:53.0-7:55.9 (3 s)"]]
set up long ago to save space.
[[T03 pip | id=X13 | brief="previous visual returns and continues building" | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="7:55.9-8:02.6 (7 s)"]]
Safety-critical audit now has its own retention rule, agreed with the compliance lead and written down.

---

## 7. History through upgrades

[[CW chapter_wipe | id=S32 | text="Chapter 7 - History through upgrades" | chapter=7 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="8:02.6-8:03.2 (1 s)"]]

[[T05 migration_path | id=S33 | text="Four options for history" | brief="flow screen, heading 'Four options for history': Carry across: Recent safety-critical history in the new system; Readable archive: Queryable by a compliance manager; Last resort: Backup only technical teams can read; Cross-reference: Old numbers mapped to new ones" | items="Carry across: Recent safety-critical history in the new system; Readable archive: Queryable by a compliance manager; Last resort: Backup only technical teams can read; Cross-reference: Old numbers mapped to new ones" | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | est="8:03.2-8:20.5 (17 s)"]]

**NARRATION:** An upgrade from IBM Maximo 7.6.1.2 to Maximo Application Suite,
[[+ step=2]]
or a move to another CAFM product, is exactly when history disappears.
Think of four options as a ladder.
[[+ step=3 | text="Carry across"]]
Carry recent safety-critical history across into the new system.
Archive older history
[[T03 pip | id=X19 | text="where a compliance manager can query..." | pip=Ada | main="current visual continues; presenter PiP slides in" | sfx=tick | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="8:20.5-8:35.0 (14 s)"]]
where a compliance manager can query it, for example through Microsoft Power BI.
[[+ step=5 | text="Last resort"]]
A backup that only a technical team can read is a last resort.
[[+ step=6]]
And losing it is never acceptable for safety-critical assets.

[[T07 comparison | id=S34 | text="Keep a cross-reference" | brief="Upgraded v3.1 (built from the script facts): old-to-new number cross-reference table kept through the upgrade" | columns="Old number (IBM Maximo 7.6.1.2); New number (Maximo Application Suite)" | rows="Asset FD-1203 / KT-FD-0412; Asset SCD-0077 / KT-SCD-0031; Work order 4471203 / WO-2026-018840; Work order 4471988 / WO-2026-019102" | highlight="a certificate card citing FD-1203 slides in and resolves to KT-FD-0412 through the table" | illustrative="Synthetic numbers" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | upgraded_v3.1=yes | est="8:35.0-8:40.8 (6 s)"]]

**NARRATION:** Keep a cross-reference from old asset and work order numbers to new ones,
[[PH photo | id=X05 | text="History through upgrades" | photo="Full-bleed: laptop showing an out-of-focus dashboard" | kw="dashboard on laptop blurred; analytics screen" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="8:40.8-8:46.2 (5 s)"]]
because certificates and reports will keep pointing to the old numbers for years.
[[T07 comparison | id=X06 | brief="previous visual returns and continues building" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | est="8:46.2-8:51.1 (5 s)"]]
And test the retrieval of an old record before Go-Live, not after.

[[KT kinetic | id=X10 | text="History through upgrades" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="8:51.1-8:56.1 (5 s)"]]
**NARRATION:** A synthetic local authority planned to migrate only open work orders.
[[T07 comparison | id=X11 | brief="previous visual returns and continues building" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | est="8:56.1-9:09.7 (14 s)"]]
A late review added five years of closed safety-critical jobs to a read-only archive,
[[+ step=6]]
with a reporting view on top.
Closed work is the evidence, and open work is only the to-do list.

---

## 8. The ten-day test

[[CW chapter_wipe | id=S35 | text="Chapter 8 - The ten-day test" | chapter=8 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="9:09.7-9:10.3 (1 s)"]]

[[PH photo | id=S36 | text="The ten-day test" | photo="Full-bleed: close-up of a fire door closer on a plain fire door" | kw="fire door closer detail; fire extinguisher on wall" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="9:10.3-9:36.8 (26 s)"]]

**NARRATION:** A synthetic housing provider picked a smoke control damper at random and tried to produce its full record.
[[+ step=2]]
Finding the asset took four minutes.
Three years of planned maintenance took twenty-five minutes.
[[+ step=3]]
Certificates took two days, chased from the contractor, and two of the six were missing.
[[+ step=4]]
The repair for a failed test took a day to find, because it was not linked.
[[T03 pip | id=X16 | text="And nobody could show that the..." | pip=Ada | main="current visual continues; presenter PiP slides in" | sfx=tick | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="9:36.8-9:48.0 (11 s)"]]
And nobody could show that the completion dates were unchanged.
[[+ step=6]]
The total was about three and a half days: inside ten, but only just, and with gaps.

[[T04 architecture | id=S37 | text="One damper, two attempts" | brief="window screen, heading 'One damper, two attempts': First attempt: About three and a half days, with gaps; Four fixes: Floors, certificates at closure, linked repairs, audit; Re-test: Forty minutes, no gaps" | items="First attempt: About three and a half days, with gaps; Four fixes: Floors, certificates at closure, linked repairs, audit; Re-test: Forty minutes, no gaps" | pip=Ada | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="9:48.0-10:04.5 (17 s)"]]

**NARRATION:** They fixed locations to floor level,
[[+ step=2 | text="Four fixes"]]
made contractors upload certificates at job closure, created repairs from the inspection that found the fault,
[[+ step=3]]
and switched on audit for the key fields.
Three months later, the same test on another damper
[[T08 metric | id=X14 | text="40 minutes" | brief="Counter for the figure spoken here: '40 minutes' (took forty minutes, with no gaps. Notice that none of the fixes needed new software.)" | illustrative=true | sfx=tick | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="10:04.5-10:11.1 (7 s)"]]
took forty minutes, with no gaps.

**NARRATION:** Notice that none of the fixes needed new software.
[[T04 architecture | id=X15 | brief="previous visual returns and continues building" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="10:11.1-10:17.7 (7 s)"]]
Every one of them was a rule or a setting in the system they already had,
[[KT kinetic | id=X09 | text="The ten-day test" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="10:17.7-10:20.6 (3 s)"]]
plus a clear instruction to the contractor.
[[T14 timeline | id=S38 | text="Borrowing the ten-day window" | brief="Upgraded v3.1 (built from the script facts): timeline of the ten-day occurrence reporting window used as a benchmark, with both synthetic test results placed on it" | milestones="Day 0: record requested; About 3.5 days: first test, inside ten but with gaps; Day 10: occurrence report window; Three months later: second test, 40 minutes, no gaps" | highlight="label on the day-10 marker: practical benchmark, not a legal target for this test" | illustrative="Synthetic tests" | motion="line draws (linear); milestones pop as named; now marker slides" | upgraded_v3.1=yes | est="10:20.6-10:32.6 (12 s)"]]
The ten-day figure is not a legal target for this test;
[[+ step=2]]
it simply borrows the occurrence reporting window as a practical benchmark for how quickly evidence should be found.

---

## 9. Evidence pack and checklist

[[CW chapter_wipe | id=S39 | text="Chapter 9 - Evidence pack, checklist" | chapter=9 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="10:32.6-10:33.2 (1 s)"]]

[[T13 checklist | id=S40 | text="Eight-step evidence pack" | brief="check screen, heading 'Eight-step evidence pack': Log and identify: Request, deadline, assets and locations; Extract: History, documents and audit trail; Check and review: Six questions, compliance review, keep a copy; Next quarter: Scope, individual assets, audit, links, test" | items="Log and identify: Request, deadline, assets and locations; Extract: History, documents and audit trail; Check and review: Six questions, compliance review, keep a copy; Next quarter: Scope, individual assets, audit, links, test" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="10:33.2-11:00.8 (28 s)"]]

**NARRATION:** When someone asks, do not scramble, have a playbook.
[[+ step=2 | text="Log and identify"]]
Log the request, with the date and the deadline.
Identify the assets and locations it covers.
[[+ step=3]]
Extract the history, attach the documents and
[[+ step=4 | text="Extract"]]
extract the audit trail.
[[+ step=5]]
Check the result against the six questions, and note any gaps honestly rather than hiding them.
[[+ step=6]]
Review with your compliance lead before anything is sent, and
[[KT kinetic | id=X08 | text="Evidence pack, checklist" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="11:00.8-11:04.1 (3 s)"]]
keep a copy of exactly what was sent.

[[PH photo | id=S41 | text="Evidence pack, checklist" | photo="Full-bleed: maintenance technician using a tablet beside plant equipment, face not shown" | kw="engineer with tablet; maintenance technician tablet" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="11:04.1-11:29.3 (25 s)"]]

**NARRATION:** For the next quarter, the checklist is short.
Confirm scope with your compliance lead.
[[+ step=2]]
Record safety-critical assets individually, not as sets.
Audit the key fields, and check retention and purge rules.
[[+ step=3]]
Link repairs to the inspections that found them.
Run a ten-day test on a random asset.
[[+ step=4]]
And if an upgrade is planned, put history retention in its scope now.

[[T15 challenger | id=S42 | text="And what should we watch next year?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="11:29.3-11:32.6 (3 s)"]]

**[FRENCH CHALLENGER]:** And what should we watch next year?

[[T03 pip | id=S43 | text="Watch for a consultation on the higher-risk..." | main="answer keywords build beside the presenter" | keywords="None of them changes your records..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="11:32.6-11:48.3 (16 s)"]]

**NARRATION:** Watch for a consultation on the higher-risk regime, decisions on Approved Document B, and the single regulator's legislation.
[[+ step=2]]
None of them changes your records duty today, so confirm each one with your legal adviser when it lands.

---

## 10. Close

[[CW chapter_wipe | id=S44 | text="Close" | chapter=10 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="11:48.3-11:48.9 (1 s)"]]

[[T04 architecture | id=S45 | text="Three takeaways" | brief="cards screen, heading 'Three takeaways': Same duties: New body, duties unchanged; Six questions: Score every safety record; Protect history: Decide before you migrate" | items="Same duties: New body, duties unchanged; Six questions: Score every safety record; Protect history: Decide before you migrate" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="11:48.9-12:05.9 (17 s)"]]

**NARRATION:** A new body, with the same duties.
[[+ step=2 | text="Six questions"]]
Six questions for every safety record.
And
[[+ step=3 | text="Protect history"]]
protect history before you migrate.
The article on the topic page at scaitechs.com has the full detail,
[[+ step=4]]
including the duty-to-evidence map and the audit scope table.
[[KT kinetic | id=X07 | text="Close" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="12:05.9-12:11.3 (5 s)"]]
Next in the series: task standards, audit trails and maintenance evidence in CAFM.

[[EC end_card | id=S46 | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | brief="End card (house style)" | disclaimer="General information only, not professional advice. Examples are synthetic. SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice. SCAITECHS LTD is not affiliated with MRI Software." | ai_notice="Ada is an AI-generated presenter. The voice is synthetic." | beats=1.5;3.0;4.5 | motion="end card elements slide in staggered; disclaimer and AI-presenter label" | est="12:11.3-12:34.0 (23 s)"]]

**NARRATION:** Thank you for watching this episode.
The presenter and voice are AI-generated.
[[+ step=2]]
This video is general information only, not professional or legal advice,
[[+ step=3]]
and reflects the position in England as at December twenty twenty-six.
[[+ step=4]]
SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice,
[[+ step=5]]
and all companies, people, sites and figures are synthetic.



## Self-check against Visual Standard v3 (generated by j09_validate.py)

| # | Rule (Visual Standard v3, long format) | Required | This file | Result |
|---|---|---|---|---|
| 1 | Narration identical to source (turns, order, words) | 0 differences | 35/35 turns, 0 differences | PASS |
| 2 | Speaker labels use presenter / [FRENCH or SPANISH CHALLENGER] | 0 | 0 legacy labels | PASS |
| 3 | Runtime (long 10 to 14.5 min) | 10:00 to 14:30 | 12:34.0 | PASS |
| 4 | Max seconds with no visual change | <= 12 s | 9.4 s (at 5:20.0) | PASS |
| 5 | Max static seconds in first 30 s | <= 4 s | 3.7 s | PASS |
| 6 | Hook: first visual + spoken line within 5 s | T01 at 0 s, speech < 5 s | T01 at 0.0 s; speech at 0.0 s | PASS |
| 7 | Title slide within 5 to 8 s of start, max 4 s | start <= 8 s, <= 4 s | 0:02.5 1.7 s | PASS |
| 8 | Animated diagrams that build (T04, T05, T10) | >= 4 | 10 | PASS |
| 9 | Animated charts or counters (T08, T09) | >= 3 | 3 | PASS |
| 10 | Photos or B-roll (licence-safe) | >= 6 | 12 | PASS |
| 11 | Code / SQL highlight panels (T12) | >= 2 (technical topics) | 1 (N/A: non-code topic, source has no code/SQL on screen; none invented) | PASS |
| 12 | Comparison tables or matrices (T06, T07) | >= 2 | 4 | PASS |
| 13 | Timeline or process animations (T14) | >= 1 | 3 | PASS |
| 14 | Kinetic typography key points (KT) | >= 6 | 6 | PASS |
| 15 | Picture-in-picture presenter moments | >= 3 | 12 | PASS |
| 16 | Challenger question cards (T15) | >= 2 | 4 | PASS |
| 17 | Distinct layout templates (T01-T15) | >= 8 | 12 (T01, T02, T03, T04, T05, T06, T07, T08, T12, T13, T14, T15) | PASS |
| 18 | Same template twice in a row (chapter wipes ignored) | 0 | 0 | PASS |
| 19 | Largest template share of runtime | < 25% | PH 22.0% | PASS |
| 20 | Visual changes per minute (worst minute) | >= 6 | 11 (average 14) | PASS |
| 21 | Max gap between pattern interrupts | <= 75 s | 41 s | PASS |
| 22 | Every scene on screen at least 1.5 s (no zero-length scenes) | 0 | 0 short | PASS |
| 23 | Kinetic typography scenes max 6 s | 0 | 0 over | PASS |
| 24 | Kinetic typography max 6 words on screen | 0 | 0 over | PASS |
| 25 | Full-bleed photo / B-roll per chapter (close excluded) | every content chapter | 9/9 chapters | PASS |
| 26 | Lint: product names in full, DB names in capitals | clean | clean | PASS |
| 27 | Lint: no retired names or unapproved challenger names | none | none | PASS |

Overall: **PASS** (27/27). Estimated runtime 12:34.0 (145 words a minute plus reading holds; the factory's word timestamps replace these estimates). Scenes: 66. Template share of runtime: PH 22.0%, T04 19.4%, T03 17.3%, T13 6.9%, T08 6.0%, T14 5.4%, T07 3.2%, EC 3.0%, T12 3.0%, KT 2.8%, T06 2.8%, T02 2.5%, T05 2.3%, T15 1.9%, CW 0.8%, T01 0.3%, TS 0.3%.

### Open points for this file
- Ada slide-narration voice: open decision (Flavio). Ada on camera = HeyGen Antonia, never cloned.
- Challenger names not approved: [FRENCH CHALLENGER] / [SPANISH CHALLENGER], provisional voices Gemini Puck / Leda.
- v3.1 upgrade: 4 of 4 former "Derived from narration" scenes now carry concrete visuals (upgraded_v3.1=yes). Gemini visual-check requests queued earlier were built on v3.0: re-queue for v3.1. The Gemini visual rubric and the Claude frame check still apply before render.

### Peer review P2 (21 Dec 2026)
- Re-validated after peer-review fixes: 27/27 PASS (j09_validate.py, presenter Ada). Changes: narration aligned word for word with the new script version; spoken episode number removed (episode two) - house rule, no episode numbers in public content; est timings re-stamped; j09_validate.py presenter Ada 27/27 PASS
