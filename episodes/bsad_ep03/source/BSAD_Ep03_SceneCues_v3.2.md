---
clearance: public
title: BSAD_Ep03 scene-cue script v3.2 (Visual Standard v3)
source: BSAD_Ep03_Script_v2.2.md (new version, Drive id in INDEX_PeerReview_Ada_SUP_BSAD_NT_v1.0.md), narration identical to that script word for word
standard: SCAITECHS Video Visual Standard v3.0 (Google Doc 1BIXWjKjfh6n6vQV9igEocVCNI_J-6vxtkxPTyZ2a8DI)
job: J09, 20 Dec 2026; v3.1 upgrade 21 Dec 2026 (day-run worker D5)
upgrade: "v3.1 replaces every scene marked Derived from narration with a concrete visual (diagram, comparison, payload table, code or config window, timeline, checklist) built only from facts in the source script; upgraded scenes carry upgraded_v3.1=yes. Narration unchanged word for word. v3.0 is kept unchanged."
method: "Automated cue pre-pass (Claude, rule-based on the catalogue trigger column, Standard 3.2 'auto-cueing'), validated by j09_validate.py. Stored as a new version; the source script is not changed. The Gemini visual rubric and Claude frame check still apply before render."
version: v3.2
supersedes: BSAD_Ep03_SceneCues_v3.1.md | 1VCDfzuziMKusWrNlCVMpZS3WR9DJjdRY
date: 2026-12-21
changes_p2: "narration aligned word for word with the new script version | spoken episode number removed (episode three) - house rule, no episode numbers in public content | est timings re-stamped; j09_validate.py presenter Ada 27/27 PASS"
---

# Task Standards, Audit Trails and Maintenance Evidence in CAFM: IBM Maximo, Maximo Application Suite and MRI Evolution

**Episode:** BSAD_Ep03. **Source format:** R01 (paragraph narration, one SCREEN per chapter with word-for-word anchors).
**Area:** Area 1, CAFM / EAM. **Presenter:** Ada (AI-generated presenter, labelled as AI on screen; on camera HeyGen Antonia, never cloned). **Slide-narration voice:** OPEN DECISION for Flavio (Ada's narration voice is not chosen yet); any "Voice" line in the source header is history only.
**Challengers:** [FRENCH CHALLENGER] (young French man, provisional voice Gemini Puck) and [SPANISH CHALLENGER] (young Spanish woman, provisional voice Gemini Leda). Names not approved. The first challenger follows the J13 allocation; the two then alternate.
**Accent colour:** IBM Maximo blue #1F5FBF (light #5B8FE0). Neutrals: deep navy #0B1726, off-white #F5F7FA, mid grey #6B7785. Fonts Inter / JetBrains Mono. Icons Lucide, 2 px line.
**Format:** long, 16:9 master 1920x1080. **Code panels:** code_na=true (the source has 0 code/SQL visual(s); none invented, as the topic is not code-centred).

## How to read this file

- Spoken text is unchanged from the source. Labels: `NARRATION` = presenter voice-over; `ADA` lines keep the label `ADA`; challenger questions (`CHALLENGER` / `QUESTION`) become `[FRENCH CHALLENGER]` or `[SPANISH CHALLENGER]`. A paragraph or sentence may continue over several lines where a cue marks the trigger word; it is spoken as one.
- Cues are in double square brackets on their own line and are stripped before TTS (Standard 3.2). A scene cue opens a scene that lasts until the next one; `[[+ step=n]]` is a build step on the next word (for R01 sources, steps fire on the SCREEN anchor phrases). `brief` keeps the source's ON SCREEN / SCREEN content (its labels are the on-screen text); "Derived from narration" marks scenes added because the source had no visual there. `est` = estimated time at 145 words a minute plus reading holds.
- **v3.1:** scenes with `upgraded_v3.1=yes` replace the v3.0 placeholder scenes that were marked "Derived from narration". Their fields (nodes, edges, columns, rows, payload, code, milestones, items) are the on-screen content. Figures in them are either spoken in the script or labelled synthetic or illustrative on screen; names in payloads are fictional.
- Numbers on counters and charts are only figures spoken in the script or its synthetic scenarios, labelled "illustrative" on screen. No new figures are invented.
- **Asset policy for every photo and B-roll brief (Standard 3.4):** source from Pexels, Pixabay or Unsplash only (free licences, no attribution required; credit anyway in the description). Log URL, author, licence and download date in assets/manifest.csv. No logos or trademarks, no identifiable people in endorsing or sensitive contexts, no real client sites or names, no editorial-only images, no AI images that imitate product screens. Every photo moves (Ken Burns or gentle pan).
- Chapter bar on every frame except the title slide, full-frame presenter open and close, and end card.

---

## 1. We did it, we can show it

[[T01 hook_burst | id=S01 | text="We did it, we can..." | beats=0.8;1.6;2.4;3.2;4.0 | sfx=whoosh | broll="Full-bleed B-roll: railway tracks at dusk, no logos" | kw="railway tracks at dusk; bus depot" | src="Pexels or Pixabay video" | motion="full-bleed B-roll with Ken Burns from frame 1; kinetic headline punches in word by word; icon pop" | est="0:00.0-0:02.5 (2 s)"]]

**NARRATION:** I'm Ada, an AI-generated presenter,
[[TS title_slide | id=S02 | text="Task Standards, Audit Trails and Maintenance Evidence in CAFM: IBM Maximo, Maximo Application Suite and MRI Evolution" | brief="House-style title slide (made by the factory): series banner, episode title, SCAITECHS logo" | beats=1.2;2.4 | motion="house-style title slide; elements slide in staggered 0.1 s" | est="0:02.5-0:04.1 (2 s)"]]
and you are watching
[[KT kinetic | id=S03 | text="Building Safety and Asset Data" | beats=1.0 | motion="words punch in and stack; area-colour underline sweep" | est="0:04.1-0:06.2 (2 s)"]]
Building Safety and Asset Data.
[[CW chapter_wipe | id=S04 | text="Chapter 1 - We did it, we can show it" | chapter=1 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="0:06.2-0:06.8 (1 s)"]]
[[T02 presenter | id=S05 | text="Most FM teams do the work." | slot=[ADA ON SCREEN] | layout=split with photo | lower_third="Ada, AI presenter, SCAITECHS Academy + AI-presenter label (4 s)" | photo="Right half: close-up of a fire door closer on a plain fire door" | kw="fire door closer detail; fire extinguisher on wall" | src="Pexels, Pixabay or Unsplash" | keywords="The alarms get tested, the lifts...; The hard part comes later, when..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="0:06.8-0:19.2 (12 s)"]]
Most FM teams do the work.
[[+ step=2]]
The alarms get tested, the lifts get serviced
[[+ step=3]]
and the fire doors get checked.
[[+ step=4]]
The hard part comes later,
[[+ step=5]]
when someone asks for proof.

[[PH photo | id=S06 | text="We did it, we can show it" | photo="Full-bleed: high-rise residential block exterior, looking up, no signage" | kw="high-rise residential building exterior; apartment tower" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="0:19.2-0:39.9 (21 s)"]]

**NARRATION:** That someone might be a regulator,
[[+ step=2]]
an insurer, an internal auditor,
[[+ step=3]]
a resident or a new contractor taking over the
[[+ step=4]]
contract.
[[+ step=5]]
The question then is not whether the work was
[[+ step=6]]
done, but whether the record shows it clearly enough
[[+ step=7]]
to be trusted by a person who was not
[[+ step=8]]
there.

[[T04 architecture | id=S07 | text="Three ingredients of evidence" | brief="cards screen, heading 'Three ingredients of evidence': Task standard: One consistent definition of the work; Disciplined record: Work orders that capture the proof; Audit trail: Changes recorded and trusted" | items="Task standard: One consistent definition of the work; Disciplined record: Work orders that capture the proof; Audit trail: Changes recorded and trusted" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="0:39.9-1:06.4 (26 s)"]]

**NARRATION:** Three ingredients make the difference between we did it and we can show it:
[[+ step=2 | text="Task standard"]]
a consistent task standard,
[[+ step=3 | text="Disciplined record"]]
a disciplined work order record, and
[[+ step=4 | text="Audit trail"]]
an audit trail you can trust.
[[+ step=5]]
In this episode we take each one in turn, show where it lives in IBM Maximo 7.6.1.2,
[[+ step=6]]
Maximo Application Suite and MRI Evolution, and finish with five measures you can run every month.

---

## 2. A consistent task standard

[[CW chapter_wipe | id=S08 | text="Chapter 2 - A consistent task standard" | chapter=2 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="1:06.4-1:07.0 (1 s)"]]

[[T05 migration_path | id=S09 | text="One standard, graded by criticality" | brief="cards screen, heading 'One standard, graded by criticality': Many versions: Same task, different frequencies and detail; SFG20: Over 1,500 schedules, over 700 updates a year; Four codes: Red, pink, amber, green; Why bother: Statutory work reported separately and first" | items="Many versions: Same task, different frequencies and detail; SFG20: Over 1,500 schedules, over 700 updates a year; Four codes: Red, pink, amber, green; Why bother: Statutory work reported separately and first" | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | est="1:07.0-1:32.6 (26 s)"]]

**NARRATION:** If every site writes its own instructions, you get
[[+ step=2 | text="Many versions"]]
dozens of versions of the same task, with different frequencies and different levels of detail.
[[+ step=3]]
One site tests the fire alarm weekly with a written log,
[[+ step=4]]
another monthly with a tick box, and a third has no instruction at all.
[[+ step=5]]
When someone asks what your standard is, there is no single answer.

[[PH photo | id=S10 | text="A consistent task standard" | photo="Full-bleed: maintenance technician using a tablet beside plant equipment, face not shown" | kw="engineer with tablet; maintenance technician tablet" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="1:32.6-2:00.7 (28 s)"]]

**NARRATION:** Many UK organisations use SFG20, a maintenance specification for building services.
[[+ step=2]]
Its publisher says it was created in nineteen ninety by the Building Engineering Services Association,
[[+ step=3]]
holds more than fifteen hundred schedules, and receives more than seven hundred updates a year.
[[+ step=4]]
Other organisations use their own engineering standards.
[[+ step=5]]
The data rules are the same either way: one standard per task, and a record of which revision applied.

[[T08 metric | id=S11 | text="4 codes" | brief="Counter for the figure spoken in the narration: '4 codes' (Tasks are also graded by criticality.)" | keywords="The government's Facilities Management Standard zero..." | illustrative=true | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="2:00.7-2:19.7 (19 s)"]]

**NARRATION:** Tasks are also graded by criticality.
[[+ step=2]]
The government's Facilities Management Standard zero zero two, which is mandatory for central government property,
[[+ step=3]]
uses four codes: red for statutory or legal, pink for mandatory
[[+ step=4]]
and business critical, amber for optimal and function critical, and green for discretionary.

[[T15 challenger | id=S12 | text="We're not central government, so why bother with criticality codes?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="2:19.7-2:24.3 (5 s)"]]

**[FRENCH CHALLENGER]:** We're not central government, so why bother with criticality codes?

[[T03 pip | id=S13 | text="Because a criticality code on every task..." | main="answer keywords build beside the presenter" | keywords="It also lets you prove that..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="2:24.3-2:42.1 (18 s)"]]

**NARRATION:** Because a criticality code on every task lets you report statutory work separately from everything else,
[[+ step=2]]
and show that it came first when resources were tight.
[[+ step=3]]
It also lets you prove that a missed green task was a decision, not an accident.

---

## 3. What, when and proof

[[CW chapter_wipe | id=S14 | text="Chapter 3 - What, when and proof" | chapter=3 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="2:42.1-2:42.7 (1 s)"]]

[[T05 migration_path | id=S15 | text="Three layers" | brief="flow screen, heading 'Three layers': Task standard: The what: steps and results to capture; Regime: The when and which assets; Work order: The proof of one visit; Revisions: Change once; history keeps the old revision" | items="Task standard: The what: steps and results to capture; Regime: The when and which assets; Work order: The proof of one visit; Revisions: Change once; history keeps the old revision" | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | est="2:42.7-3:12.0 (29 s)"]]

**NARRATION:** Evidence problems often start because information sits on the wrong record.
[[+ step=2]]
A frequency typed into a job description, or a result written into a planned maintenance note,
[[+ step=3]]
cannot be reported on and is easily lost.
So think in three layers.
[[+ step=4 | text="Task standard"]]
The task standard says what to do and which results to capture.
[[+ step=5 | text="Regime"]]
The regime says when, and to which assets.
And each work order is
[[+ step=6 | text="Work order"]]
the proof of one visit.

[[PH photo | id=S16 | text="What, when and proof" | photo="Full-bleed: clipboard with a blank inspection checklist on a plant-room surface" | kw="clipboard inspection checklist; building inspection" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="3:12.0-3:40.1 (28 s)"]]

**NARRATION:** In IBM Maximo 7.6.1.2 and Maximo Application Suite, that means job plans for the standard,
[[+ step=2]]
preventive maintenance records for the regime, routes for rounds such as a floor of fire doors,
[[+ step=3]]
and work orders for the proof.
[[+ step=4]]
In MRI Evolution, it means planned maintenance schedules and task definitions, with the results recorded on the job.
[[+ step=5]]
Field options vary by release, so confirm yours before you design anything.

[[T07 comparison | id=S17 | text="Change the standard once" | brief="Upgraded v3.1 (built from the script facts): before/after of a task-standard revision: one edit, recorded revision, old proof untouched" | columns="Before the revision; After the revision" | rows="Task standard: FD-INSP-01 revision 3 / FD-INSP-01 revision 4, edited once; Regime (preventive maintenance or schedule): unchanged / unchanged; Past work orders show: revision 3, as it applied that day / still revision 3; Future work orders show: - / revision 4, picked up automatically" | highlight="the revision badge ticks from 3 to 4 on 'record the new revision'; past work order cards keep their rev 3 stamp" | illustrative="Synthetic task standard" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | upgraded_v3.1=yes | est="3:40.1-3:59.6 (19 s)"]]

**NARRATION:** Keeping the layers separate pays off later.
When the standard is revised, you change one job plan
[[+ step=2]]
or task definition, record the new revision, and every future work order picks it up,
[[+ step=3]]
while the old work orders still show the revision that applied at the time.

---

## 4. On time, and structured results

[[CW chapter_wipe | id=S18 | text="Chapter 4 - On time, structured results" | chapter=4 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="3:59.6-4:00.2 (1 s)"]]

[[T14 timeline | id=S19 | text="Timeliness and results" | brief="check screen, heading 'Timeliness and results': Tolerance: Due 14 October, plus or minus seven days; Late pass: Done on the 24th is still late; Result fields: List result, readings with units, failure code; No access: Reason required, so missed visits show" | items="Tolerance: Due 14 October, plus or minus seven days; Late pass: Done on the 24th is still late; Result fields: List result, readings with units, failure code; No access: Reason required, so missed visits show" | motion="line draws (linear); milestones pop as named; now marker slides" | hold=1.5 | est="4:00.2-4:27.3 (27 s)"]]

**NARRATION:** Quarterly is not precise enough for evidence.
Define both the frequency and the tolerance.
[[+ step=2]]
A task due on the fourteenth of October,
[[+ step=3 | text="Tolerance"]]
with seven days either side, done on the sixteenth, is on time.
Done on the twenty-fourth,
[[+ step=4 | text="Late pass"]]
it is late, even if the result was a pass.
[[+ step=5]]
Timeliness and outcome are separate facts, and your reports should show them separately.

[[PH photo | id=S20 | text="On time, structured results" | photo="Full-bleed: HVAC unit maintenance, hands and tools only" | kw="HVAC maintenance hands tools; facility maintenance" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="4:27.3-5:00.8 (34 s)"]]

**NARRATION:** Capture results as fields, not as free text.
[[+ step=2]]
A job plan that says record the pressure is not the same as one that needs a number before the
[[+ step=3]]
job can close.
Use a result chosen from a list, such as pass, fail or no access.
[[+ step=4]]
Record readings with their units.
Require a failure code whenever the result is not a pass.
[[+ step=5]]
And require a reason when there was no access, so that missed visits are visible rather than silently closed.

[[T03 pip | id=S21 | text="Text you read, fields you count" | brief="Upgraded v3.1 (built from the script facts): beside the presenter, free-text notes on the left turn into a counted estate-wide result on the right" | main="Left: three free-text notes stacked, 'riser tested ok', 'DR test failed - valve', 'riser ok see sheet', with a reading-glass icon: one by one. Right: structured result fields (Result = FAIL, Failure code = VALVE-SEIZED) feeding a counter 'Failed dry riser tests, whole estate' and a twelve-month bar trend that grows in seconds" | illustrative="Synthetic notes and counts" | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | upgraded_v3.1=yes | est="5:00.8-5:17.8 (17 s)"]]

**NARRATION:** Structured results also change what you can report.
With text, you can only read records one by one.
[[+ step=2]]
With fields, you can count every failed dry riser test across the estate in seconds,
[[+ step=3]]
and show the trend over a year.

---

## 5. The minimum evidence set

[[CW chapter_wipe | id=S22 | text="Chapter 5 - The minimum evidence set" | chapter=5 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="5:17.8-5:18.4 (1 s)"]]

[[T13 checklist | id=S23 | text="Ten elements per statutory job" | brief="check screen, heading 'Ten elements per statutory job': Who and where: Asset, location, operative, contractor; What happened: Dates, result, readings, failure code; What next: Linked follow-up, certificate, standard revision; Closure rule: Cannot close without the evidence" | items="Who and where: Asset, location, operative, contractor; What happened: Dates, result, readings, failure code; What next: Linked follow-up, certificate, standard revision; Closure rule: Cannot close without the evidence" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="5:18.4-5:45.9 (28 s)"]]

**NARRATION:** Here is the minimum we would want on every statutory work order, and none of it needs custom development.
[[+ step=2]]
The list is a unique asset,
[[+ step=3 | text="Who and where"]]
a location to floor or space,
[[+ step=4 | text="What happened"]]
due and completed dates, the operative and the contractor, the result, the readings and a failure code when needed,
[[+ step=5 | text="What next"]]
linked follow-up work, the certificate, and the task standard with its revision.

[[PH photo | id=S24 | text="The minimum evidence set" | photo="Full-bleed: plant room pipes, valves and gauges, slow pan" | kw="plant room pipes and valves; HVAC plant room" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="5:45.9-6:18.6 (33 s)"]]

**NARRATION:** Each element answers a question someone will eventually ask.
The asset and location answer which door, and where.
[[+ step=2]]
The dates answer whether it was on time.
The operative and contractor answer who is accountable for the visit.
[[+ step=3]]
The result, readings and failure code answer what was found.
The follow-up answers whether it was fixed.
[[+ step=4]]
The certificate is the formal record.
[[+ step=5]]
And the standard with its revision answers what the engineer was actually asked to do on that day.

[[T04 architecture | id=S25 | text="The closure rule" | brief="Upgraded v3.1 (built from the script facts): gate diagram for closing a statutory job; configuration, not code" | nodes="Statutory work order; Close requested; Gate: result recorded?; Gate: completion date?; Gate: operative?; Gate: failure code if it failed?; Closed; Blocked, back to the engineer" | edges="Statutory work order -> Close requested -> Gate: result recorded? -> Gate: completion date? -> Gate: operative? -> Gate: failure code if it failed? -> Closed; any gate 'no' -> Blocked, back to the engineer" | highlight="tag 'configuration, not code' pins to the gates on the spoken phrase; Closed node glows on 'single biggest improvement'" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | upgraded_v3.1=yes | est="6:18.6-6:40.5 (22 s)"]]

**NARRATION:** Both product families provide these fields as standard.
[[+ step=2]]
What is usually missing is the rule: a statutory job cannot close without a result,
[[+ step=3]]
a completion date, an operative, and a failure code if it failed.
[[+ step=4]]
That rule is configuration, not code, and it is the single biggest improvement most teams can make.

[[T15 challenger | id=S26 | text="Won't mandatory fields just slow the engineers down?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="6:40.5-6:44.2 (4 s)"]]

**[SPANISH CHALLENGER]:** Won't mandatory fields just slow the engineers down?

[[T03 pip | id=S27 | text="They only slow people down if they..." | main="answer keywords build beside the presenter" | keywords="Explain why each field matters, keep...; A placeholder value is worse than...; If the readings field fills up..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="6:44.2-7:09.0 (25 s)"]]

**NARRATION:** They only slow people down if they are added without training.
[[+ step=2]]
Explain why each field matters, keep the list short, and validate the values.
[[+ step=3]]
A placeholder value is worse than an empty field, because it looks like evidence when it is not.
[[+ step=4]]
If the readings field fills up with zeros, that is a training problem, not a data problem.

---

## 6. Closing the defect loop

[[CW chapter_wipe | id=S28 | text="Chapter 6 - Closing the defect loop" | chapter=6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="7:09.0-7:09.6 (1 s)"]]

[[T08 metric | id=S29 | text="2 records" | brief="Counter for the figure spoken in the narration: '2 records' (The weakest point in most maintenance histories is the link between a failed inspection and the repair.)" | keywords="The inspection closes with a note...; Someone raises a reactive job, perhaps...; And the two records never meet.; Six months later, nobody can show..." | illustrative=true | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="7:09.6-7:35.3 (26 s)"]]

**NARRATION:** The weakest point in most maintenance histories is the link between a failed inspection and the repair.
[[+ step=2]]
The inspection closes with a note saying door closer faulty.
[[+ step=3]]
Someone raises a reactive job, perhaps days later, perhaps from a resident's phone call.
[[+ step=4]]
And the two records never meet.
[[+ step=5]]
Six months later, nobody can show that the defect found was the defect fixed.

[[T05 migration_path | id=S30 | text="Failure to repair, linked" | brief="flow screen, heading 'Failure to repair, linked': The gap: Inspection and repair never meet; The fix: Repair created from the inspection; Monthly reports: Unlinked failures and overdue repairs" | items="The gap: Inspection and repair never meet; The fix: Repair created from the inspection; Monthly reports: Unlinked failures and overdue repairs" | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | est="7:35.3-7:39.4 (4 s)"]]

**NARRATION:** The fix is simple to state: every repair is
[[KT kinetic | id=X08 | text="Closing the defect loop" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="7:39.4-7:44.0 (5 s)"]]
created from, or linked to, the inspection that found the problem.
[[T05 migration_path | id=X09 | brief="previous visual returns and continues building" | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | est="7:44.0-8:02.6 (19 s)"]]
In IBM Maximo and Maximo Application Suite, follow-up work orders keep a reference to the originating work order.
[[+ step=4]]
In MRI Evolution, use linked or follow-on jobs.
Then report, every month,
[[+ step=5 | text="Monthly reports"]]
every failure without a linked repair, and every repair still open past its target date.

[[PH photo | id=S31 | text="Closing the defect loop" | photo="Full-bleed: laptop showing an out-of-focus dashboard" | kw="dashboard on laptop blurred; analytics screen" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="8:02.6-8:19.1 (17 s)"]]

**NARRATION:** Those two reports turn an invisible problem into a short list with owners.
[[+ step=2]]
They are also the two numbers an auditor is most likely to ask about,
[[+ step=3]]
so it is far better to know them before the auditor does.

---

## 7. An audit trail you can trust

[[CW chapter_wipe | id=S32 | text="Chapter 7 - An audit trail you can trust" | chapter=7 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="8:19.1-8:19.7 (1 s)"]]

[[T04 architecture | id=S33 | text="An audit trail you can trust" | photo="Full-bleed: empty hospital corridor, soft light, no people, no signage" | kw="empty hospital corridor; hospital plant room" | src="Pexels, Pixabay or Unsplash" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="8:19.7-8:43.3 (24 s)"]]

**NARRATION:** The golden thread principles ask for information that is accurate and trusted, with changes recorded.
[[+ step=2]]
Even where there is no legal duty, that is what makes records credible.
[[+ step=3]]
Audit the fields that change the meaning of the evidence:
[[+ step=4]]
status, location, completion dates, results, readings, and changes to the regime such as frequency
and next due date.

[[T05 migration_path | id=S34 | text="Audit what changes the evidence" | brief="window screen, heading 'Audit what changes the evidence': Fields: Status, location, dates, results, regime; eAudit: Chosen fields, with user and time; Fragile moments: Purges, upgrades and migrations; Archive: Readable by compliance, not only DBAs" | items="Fields: Status, location, dates, results, regime; eAudit: Chosen fields, with user and time; Fragile moments: Purges, upgrades and migrations; Archive: Readable by compliance, not only DBAs" | pip=Ada | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | est="8:43.3-8:55.3 (12 s)"]]

**NARRATION:** In IBM Maximo and Maximo Application Suite,
[[+ step=2 | text="eAudit"]]
eAudit records changes to chosen fields with the user and the time,
[[+ step=3]]
and work order status history is kept as standard.
[[PH photo | id=X01 | text="An audit trail you can trust" | photo="Full-bleed: railway tracks at dusk, no logos" | kw="railway tracks at dusk; bus depot" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="8:55.3-9:00.2 (5 s)"]]
In MRI Evolution, check what your configuration records, and for how long.
[[T05 migration_path | id=X02 | brief="previous visual returns and continues building" | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | est="9:00.2-9:07.3 (7 s)"]]
And watch the three fragile moments when audit history is most often lost:
[[+ step=6 | text="Fragile moments"]]
purges, upgrades and migrations.

[[T15 challenger | id=S35 | text="And what if the history ends up in an archive?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="9:07.3-9:11.8 (5 s)"]]

**[FRENCH CHALLENGER]:** And what if the history ends up in an archive?

[[T03 pip | id=S36 | text="Then make the archive readable." | main="answer keywords build beside the presenter" | keywords="An archive that only a database...; A Microsoft Power BI view that..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="9:11.8-9:25.5 (14 s)"]]

**NARRATION:** Then make the archive readable.
An archive that only a database administrator can open is better than nothing.
[[+ step=2]]
A Microsoft Power BI view that a compliance manager can query is far better,
[[KT kinetic | id=X07 | text="An audit trail you can trust" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="9:25.5-9:30.0 (5 s)"]]
because the people who need the evidence can find it themselves.

---

## 8. Five measures, one quarter

[[CW chapter_wipe | id=S37 | text="Chapter 8 - Five measures, one quarter" | chapter=8 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="9:30.0-9:30.6 (1 s)"]]

[[T08 metric | id=S38 | text="Fernhill House, synthetic" | brief="cards screen, heading 'Fernhill House, synthetic': M1 on time: 108 of 120 statutory jobs: 90%; M2 unlinked: 4 of 11, then 0 of 9; M4 incomplete: Seven closures, then two; M5 changes: Three unexplained, then one with reason" | items="M1 on time: 108 of 120 statutory jobs: 90%; M2 unlinked: 4 of 11, then 0 of 9; M4 incomplete: Seven closures, then two; M5 changes: Three unexplained, then one with reason" | illustrative=true | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="9:30.6-10:02.0 (31 s)"]]

**NARRATION:** Five measures cover most needs: statutory tasks done on time;
[[+ step=2]]
failures with no linked repair; overdue repairs; jobs closed without the required evidence;
and changes made after closure.
[[+ step=3]]
Here is one synthetic quarter for one block, called Fernhill House.
[[+ step=4]]
A hundred and eight of a hundred and twenty statutory jobs were on time,
[[+ step=5 | text="M1 on time"]]
which is ninety per cent.
[[+ step=6 | text="M2 unlinked"]]
Four of eleven failures had no linked repair.
Two repairs were still open past their target date.
[[PH photo | id=X03 | text="Five measures, one quarter" | photo="Full-bleed: clipboard with a blank inspection checklist on a plant-room surface" | kw="clipboard inspection checklist; building inspection" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="10:02.0-10:04.1 (2 s)"]]
Seven closures were missing evidence.
[[T13 checklist | id=S39 | text="Fernhill House, quarter one" | brief="Upgraded v3.1 (built from the script facts): five-measure checklist for the synthetic block, each measure ticking in with its value" | items="Statutory jobs on time: 108 of 120 (90%); Failures with no linked repair: 4 of 11; Repairs open past target: 2; Closures missing evidence: 7; Completion dates changed after closure: 3, no reason recorded" | highlight="the last item reveals in red as the sentence continues into the next scene" | illustrative="Synthetic block" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | upgraded_v3.1=yes | est="10:04.1-10:06.2 (2 s)"]]
And three completion dates were
[[T07 comparison | id=X10 | text="Fix, then measure again" | brief="Upgraded v3.1 (built from the script facts): quarter-on-quarter comparison after the three fixes" | columns="Quarter one; Fix applied; Next quarter" | rows="Failures with no linked repair: 4 of 11 / repairs linked / 0 of 9; Closures missing evidence: 7 / certificate upload made a closure condition / 2; Changes after closure: 3, no reason / reason required for any change after closure / 1, reason recorded" | highlight="next-quarter column fills as spoken; each improved cell highlights in area colour" | illustrative="Synthetic block" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | upgraded_v3.1=yes | est="10:06.2-10:21.9 (16 s)"]]
changed after closure, with no reason recorded.

**NARRATION:** The team linked the repairs, made certificate upload a closure condition,
[[+ step=3]]
and required a reason for any change after closure.
The next quarter showed no unlinked failures out of nine,
[[KT kinetic | id=X06 | text="Five measures, one quarter" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="10:21.9-10:26.9 (5 s)"]]
two incomplete closures, and one change after closure, with its reason recorded.

[[T08 metric | id=S40 | text="5 measures" | brief="Counter for the figure spoken in the narration: '5 measures' (The point is not the exact numbers.)" | keywords="It is that each measure points...; Publish the five measures to the..." | illustrative=true | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="10:26.9-10:45.5 (19 s)"]]

**NARRATION:** The point is not the exact numbers.
[[+ step=2]]
It is that each measure points to a specific fix, and the next quarter shows whether the fix worked.
[[+ step=3]]
Publish the five measures to the people who can act on them, not only to the data team.

---

## 9. Three stories and a checklist

[[CW chapter_wipe | id=S41 | text="Chapter 9 - Stories and a checklist" | chapter=9 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="10:45.5-10:46.1 (1 s)"]]

[[T13 checklist | id=S42 | text="Three synthetic stories" | brief="Upgraded v3.1 (built from the script facts): checklist-style reveal of the three stories, each with the gap it exposed" | items="College: task library loaded in 2019, revision never recorded, so no one knows which standard applied (red cross); Contractor: readings made mandatory without training, 18% of pressure readings came back as zero (red cross); Landlord: door closer repair raised from a resident's call, never linked to the inspection, so the fix cannot be proved (red cross)" | illustrative="Synthetic stories" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | upgraded_v3.1=yes | est="10:46.1-11:18.7 (33 s)"]]

**NARRATION:** Here are three synthetic stories.
A college loaded its task library in twenty nineteen and never recorded the revision,
[[+ step=2]]
so nobody could say which version of a standard applied to any job.
[[+ step=3]]
A contractor made readings mandatory without training, and eighteen per cent of pressure readings came back as zero.
[[+ step=4]]
And a landlord could not prove a fire door closer was fixed,
[[+ step=5]]
because the repair came in as a resident's call and was never linked to the inspection.
[[PH photo | id=S43 | text="Stories and a checklist" | photo="Full-bleed: university campus buildings at dusk, no signage" | kw="university campus buildings; empty lecture hall" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="11:18.7-11:22.9 (4 s)"]]
Now a failed inspection there cannot close without a follow-up.

[[T13 checklist | id=S44 | text="Checklist" | brief="check screen, heading 'Checklist': Standard: Revision and criticality on every task; Timing and results: Tolerance and structured fields; Closure: Rules, follow-ups, audit on key fields; Measures: Five measures, every month" | items="Standard: Revision and criticality on every task; Timing and results: Tolerance and structured fields; Closure: Rules, follow-ups, audit on key fields; Measures: Five measures, every month" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="11:22.9-11:48.0 (25 s)"]]

**NARRATION:** So here is the checklist.
[[+ step=2 | text="Standard"]]
Record the standard and its revision on every planned task.
Give every task a criticality code.
[[+ step=3 | text="Timing and results"]]
Set a frequency with a tolerance.
Capture results as structured fields.
Apply closure rules to statutory work.
[[+ step=4 | text="Closure"]]
Create a follow-up for every failure.
Switch audit on for the fields that matter, with retention agreed.
And
[[KT kinetic | id=X05 | text="Run the five measures every month" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="11:48.0-11:50.4 (2 s)"]]
run the five measures every month.

---

## 10. Close

[[CW chapter_wipe | id=S45 | text="Close" | chapter=10 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="11:50.4-11:51.0 (1 s)"]]

[[T04 architecture | id=S46 | text="Three takeaways" | brief="cards screen, heading 'Three takeaways': Standard: One standard, with its revision; Results: Fields, and repairs linked; Audit: What changes the evidence" | items="Standard: One standard, with its revision; Results: Fields, and repairs linked; Audit: What changes the evidence" | pip=Ada | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="11:51.0-12:13.0 (22 s)"]]

**NARRATION:** One standard, with its revision.
[[+ step=2 | text="Results"]]
Results as fields, and repairs linked to the failures that caused them.
And
[[+ step=3 | text="Audit"]]
audit what changes the meaning of the evidence.
[[+ step=4]]
The article on the topic page at scaitechs.com has the full detail,
[[+ step=5]]
including the data model, the SQL for the five measures
and a rollout plan.
[[KT kinetic | id=X04 | text="Close" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="12:13.0-12:16.3 (3 s)"]]
Next in the series: asset register data quality.

[[EC end_card | id=S47 | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | brief="End card (house style)" | disclaimer="General information only, not professional advice. Examples are synthetic. SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice. SCAITECHS LTD is not affiliated with MRI Software." | ai_notice="Ada is an AI-generated presenter. The voice is synthetic." | beats=1.5;3.0;4.5 | motion="end card elements slide in staggered; disclaimer and AI-presenter label" | est="12:16.3-12:39.8 (24 s)"]]

**NARRATION:** Thank you for watching this episode.
[[+ step=2]]
The presenter and voice are AI-generated, and SFG20 is described in our own words.
[[+ step=3]]
This video is general information only, not professional or legal advice, as at December twenty twenty-six.
[[+ step=4]]
SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice,
[[+ step=5]]
and all companies, people, sites and figures are synthetic.



## Self-check against Visual Standard v3 (generated by j09_validate.py)

| # | Rule (Visual Standard v3, long format) | Required | This file | Result |
|---|---|---|---|---|
| 1 | Narration identical to source (turns, order, words) | 0 differences | 33/33 turns, 0 differences | PASS |
| 2 | Speaker labels use presenter / [FRENCH or SPANISH CHALLENGER] | 0 | 0 legacy labels | PASS |
| 3 | Runtime (long 10 to 14.5 min) | 10:00 to 14:30 | 12:39.8 | PASS |
| 4 | Max seconds with no visual change | <= 12 s | 9.8 s (at 5:18.4) | PASS |
| 5 | Max static seconds in first 30 s | <= 4 s | 3.7 s | PASS |
| 6 | Hook: first visual + spoken line within 5 s | T01 at 0 s, speech < 5 s | T01 at 0.0 s; speech at 0.0 s | PASS |
| 7 | Title slide within 5 to 8 s of start, max 4 s | start <= 8 s, <= 4 s | 0:02.5 1.7 s | PASS |
| 8 | Animated diagrams that build (T04, T05, T10) | >= 4 | 10 | PASS |
| 9 | Animated charts or counters (T08, T09) | >= 3 | 4 | PASS |
| 10 | Photos or B-roll (licence-safe) | >= 6 | 12 | PASS |
| 11 | Code / SQL highlight panels (T12) | >= 2 (technical topics) | 0 (N/A: non-code topic, source has no code/SQL on screen; none invented) | PASS |
| 12 | Comparison tables or matrices (T06, T07) | >= 2 | 2 | PASS |
| 13 | Timeline or process animations (T14) | >= 1 | 1 | PASS |
| 14 | Kinetic typography key points (KT) | >= 6 | 6 | PASS |
| 15 | Picture-in-picture presenter moments | >= 3 | 6 | PASS |
| 16 | Challenger question cards (T15) | >= 2 | 3 | PASS |
| 17 | Distinct layout templates (T01-T15) | >= 8 | 10 (T01, T02, T03, T04, T05, T07, T08, T13, T14, T15) | PASS |
| 18 | Same template twice in a row (chapter wipes ignored) | 0 | 0 | PASS |
| 19 | Largest template share of runtime | < 25% | PH 22.5% | PASS |
| 20 | Visual changes per minute (worst minute) | >= 6 | 10 (average 13) | PASS |
| 21 | Max gap between pattern interrupts | <= 75 s | 55 s | PASS |
| 22 | Every scene on screen at least 1.5 s (no zero-length scenes) | 0 | 0 short | PASS |
| 23 | Kinetic typography scenes max 6 s | 0 | 0 over | PASS |
| 24 | Kinetic typography max 6 words on screen | 0 | 0 over | PASS |
| 25 | Full-bleed photo / B-roll per chapter (close excluded) | every content chapter | 9/9 chapters | PASS |
| 26 | Lint: product names in full, DB names in capitals | clean | clean | PASS |
| 27 | Lint: no retired names or unapproved challenger names | none | none | PASS |

Overall: **PASS** (27/27). Estimated runtime 12:39.8 (145 words a minute plus reading holds; the factory's word timestamps replace these estimates). Scenes: 57. Template share of runtime: PH 22.5%, T05 12.7%, T08 12.5%, T04 12.3%, T13 11.5%, T03 9.6%, T07 4.6%, T14 3.6%, EC 3.1%, KT 2.9%, T15 1.7%, T02 1.6%, CW 0.8%, T01 0.3%, TS 0.3%.

### Open points for this file
- Ada slide-narration voice: open decision (Flavio). Ada on camera = HeyGen Antonia, never cloned.
- Challenger names not approved: [FRENCH CHALLENGER] / [SPANISH CHALLENGER], provisional voices Gemini Puck / Leda.
- v3.1 upgrade: 6 of 6 former "Derived from narration" scenes now carry concrete visuals (upgraded_v3.1=yes). Gemini visual-check requests queued earlier were built on v3.0: re-queue for v3.1. The Gemini visual rubric and the Claude frame check still apply before render.

### Peer review P2 (21 Dec 2026)
- Re-validated after peer-review fixes: 27/27 PASS (j09_validate.py, presenter Ada). Changes: narration aligned word for word with the new script version; spoken episode number removed (episode three) - house rule, no episode numbers in public content; est timings re-stamped; j09_validate.py presenter Ada 27/27 PASS
