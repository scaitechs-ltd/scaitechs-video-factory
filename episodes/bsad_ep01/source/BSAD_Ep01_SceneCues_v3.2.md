---
clearance: public
title: BSAD_Ep01 scene-cue script v3.2 (Visual Standard v3)
source: BSAD_Ep01_Script_v2.2.md (new version, Drive id in INDEX_PeerReview_Ada_SUP_BSAD_NT_v1.0.md), narration identical to that script word for word
standard: SCAITECHS Video Visual Standard v3.0 (Google Doc 1BIXWjKjfh6n6vQV9igEocVCNI_J-6vxtkxPTyZ2a8DI)
job: J09, 20 Dec 2026; v3.1 upgrade 21 Dec 2026 (day-run worker D5)
upgrade: "v3.1 replaces every scene marked Derived from narration with a concrete visual (diagram, comparison, payload table, code or config window, timeline, checklist) built only from facts in the source script; upgraded scenes carry upgraded_v3.1=yes. Narration unchanged word for word. v3.0 is kept unchanged."
method: "Automated cue pre-pass (Claude, rule-based on the catalogue trigger column, Standard 3.2 'auto-cueing'), validated by j09_validate.py. Stored as a new version; the source script is not changed. The Gemini visual rubric and Claude frame check still apply before render."
version: v3.2
supersedes: BSAD_Ep01_SceneCues_v3.1.md | 1lay-U-Hvg0IYsc0F3BSrYV5wIccfHWo6
date: 2026-12-21
changes_p2: "narration aligned word for word with the new script version | spoken episode number removed (first episode / episode two) - house rule, no episode numbers in public content | 'the subject of episode two' now 'the subject of the next video' | est timings re-stamped; j09_validate.py presenter Ada 27/27 PASS"
---

# The Golden Thread and Your CAFM Data: What IBM Maximo, Maximo Application Suite and MRI Evolution Teams Need to Know

**Episode:** BSAD_Ep01. **Source format:** R01 (paragraph narration, one SCREEN per chapter with word-for-word anchors).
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

## 1. The question at short notice

[[T01 hook_burst | id=S01 | text="The question at short notice" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | sfx=whoosh | broll="Full-bleed B-roll: plant room pipes, valves and gauges, slow pan" | kw="plant room pipes and valves; HVAC plant room" | src="Pexels or Pixabay video" | motion="full-bleed B-roll with Ken Burns from frame 1; kinetic headline punches in word by word; icon pop" | est="0:00.0-0:02.5 (2 s)"]]

**NARRATION:** I'm Ada, an AI-generated presenter,
[[TS title_slide | id=S02 | text="The Golden Thread and Your CAFM Data: What IBM Maximo, Maximo Application Suite and MRI Evolution Teams Need to Know" | brief="House-style title slide (made by the factory): series banner, episode title, SCAITECHS logo" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | motion="house-style title slide; elements slide in staggered 0.1 s" | est="0:02.5-0:04.1 (2 s)"]]
and you are watching
[[KT kinetic | id=S03 | text="Building Safety and Asset Data" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | motion="words punch in and stack; area-colour underline sweep" | est="0:04.1-0:06.2 (2 s)"]]
Building Safety and Asset Data.
[[CW chapter_wipe | id=S04 | text="Chapter 1 - The question at short notice" | chapter=1 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="0:06.2-0:06.8 (1 s)"]]
[[T02 presenter | id=S05 | text="Imagine someone asks you, this afternoon..." | slot=[ADA ON SCREEN] | layout=split with photo | lower_third="Ada, AI presenter, SCAITECHS Academy + AI-presenter label (4 s)" | photo="Right half: empty hospital corridor, soft light, no people, no signage" | kw="empty hospital corridor; hospital plant room" | src="Pexels, Pixabay or Unsplash" | keywords="" | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | est="0:06.8-0:22.1 (15 s)"]]
Imagine someone asks you, this afternoon,
[[+ step=2]]
to prove that one particular fire door on the
[[+ step=3]]
twelfth floor was inspected last quarter,
[[+ step=4]]
that the fault found during that inspection was fixed,
[[+ step=5]]
and that nobody changed the record afterwards.

[[T04 architecture | id=S06 | text="One door, one afternoon" | brief="cards screen, heading 'One door, one afternoon': The request: Inspected last quarter, fault fixed, record unchanged?; Who answers: System owners, not lawyers or fire engineers; Real gap: Data built for contracts and costs, not evidence" | items="The request: Inspected last quarter, fault fixed, record unchanged?; Who answers: System owners, not lawyers or fire engineers; Real gap: Data built for contracts and costs, not evidence" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | est="0:22.1-0:50.2 (28 s)"]]

**NARRATION:** The people who answer that question are rarely lawyers
[[+ step=2]]
or fire engineers.
[[+ step=3]]
They are the people who run the CAFM
[[+ step=4]]
or EAM system and
[[+ step=5 | text="Who answers"]]
own the asset register.
And in most organisations the software is rarely the problem.
The data was
[[+ step=6 | text="Real gap"]]
set up for contracts and costs, for counting visits and paying invoices,
[[+ step=7]]
not for a precise question about one door, on one floor,
on one date.

[[PH photo | id=S07 | text="The question at short notice" | photo="Full-bleed: clipboard with a blank inspection checklist on a plant-room surface" | kw="clipboard inspection checklist; building inspection" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="0:50.2-1:09.2 (19 s)"]]

**NARRATION:** In this episode we look at what the golden thread asks for,
[[+ step=2]]
which buildings it covers, who keeps what, and how the data you already hold in IBM Maximo 7.6.1.2,
[[+ step=3]]
Maximo Application Suite or MRI Evolution can answer that question in minutes rather than days.

---

## 2. What the golden thread is

[[CW chapter_wipe | id=S08 | text="Chapter 2 - What the golden thread is" | chapter=2 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="1:09.2-1:09.8 (1 s)"]]

[[T04 architecture | id=S09 | text="Seven principles, many systems" | brief="cards screen, heading 'Seven principles, many systems': Seven principles: Digital, secure, available, usable, single truth, plain, lawful; Many systems: The thread can sit on multiple systems; Shared keys: Same asset number in every system and document" | items="Seven principles: Digital, secure, available, usable, single truth, plain, lawful; Many systems: The thread can sit on multiple systems; Shared keys: Same asset number in every system and document" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="1:09.8-1:33.4 (24 s)"]]

**NARRATION:** Government guidance describes the information about a building, and the way it is kept, as the golden thread.
[[+ step=2]]
The guidance sets out principles.
The information
[[+ step=3 | text="Seven principles"]]
must be kept digitally, secure from unauthorised access, available when someone needs it,
[[+ step=4]]
usable, a single source of truth, written in plain English where possible,
and compliant with data protection law.

[[PH photo | id=S10 | text="What the golden thread is" | photo="Full-bleed: abstract network of lights, slow drift" | kw="abstract network lights; circuit board macro" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="1:33.4-1:59.9 (26 s)"]]

**NARRATION:** Two of those principles matter most to anyone who runs systems.
[[+ step=2]]
The Building Safety Regulator's own explainer says the thread must be digital, but it can sit on multiple systems.
[[+ step=3]]
So the golden thread is not a product you buy.
[[+ step=4]]
It is a property of the information you already hold,
[[+ step=5]]
spread across a CAFM system, a document store and perhaps a design model.

[[T03 pip | id=S11 | text="One door, two floors: broken thread" | brief="Upgraded v3.1 (built from the script facts): beside the presenter, a consistency check across three records about the same synthetic door" | main="Three record cards side by side with the shared key KT-FD-0412: Asset register says floor 4; Maintenance history says floor 5 (red mismatch line, label 'thread broken'); Certificate names door KT-FD-0499, not in the register (red 'unknown key' badge, second 'thread broken'). Footer: single source of truth = consistency and control" | illustrative="Synthetic records" | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | upgraded_v3.1=yes | est="1:59.9-2:22.2 (22 s)"]]

**NARRATION:** And single source of truth means consistency and control.
[[+ step=2]]
If the asset register says a door is on floor four
[[+ step=3]]
and the maintenance history says floor five, the thread is broken,
whatever software it lives in.
[[+ step=4]]
If a certificate names a door that the register does not know, the thread is broken again.

[[T15 challenger | id=S12 | text="So we don't need one big new system?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="2:22.2-2:25.9 (4 s)"]]

**[FRENCH CHALLENGER]:** So we don't need one big new system?

[[T03 pip | id=S13 | text="No, you need the systems you already..." | main="answer keywords build beside the presenter" | keywords="A shared key is simply the..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="2:25.9-2:44.5 (19 s)"]]

**NARRATION:** No, you need the systems you already have to agree with each other, and to share keys.
[[+ step=2]]
A shared key is simply the asset number or location code that appears,
[[+ step=3]]
unchanged, in every system and on every document that talks about the same thing.

---

## 3. Which buildings: two tests

[[CW chapter_wipe | id=S14 | text="Chapter 3 - Which buildings: two tests" | chapter=3 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="2:44.5-2:45.1 (1 s)"]]

[[T11 pitfall | id=S15 | text="Two tests, one trap" | brief="check screen, heading 'Two tests, one trap': In occupation: 18 m or 7 storeys, and 2 residential units; Design and construction: Wider test: tall hospitals and care homes included; Linden Court trap: 17 m but 7 storeys: in scope; CAFM role: Records the confirmed answer, never decides it" | items="In occupation: 18 m or 7 storeys, and 2 residential units; Design and construction: Wider test: tall hospitals and care homes included; Linden Court trap: 17 m but 7 storeys: in scope; CAFM role: Records the confirmed answer, never decides it" | motion="warning icon shakes once; card flips from red-tinted Pitfall to area-colour Fix" | est="2:45.1-3:10.4 (25 s)"]]

**NARRATION:** This is where confusion is most common.
[[+ step=2]]
In England, a building is a higher-risk building in occupation if it is at least eighteen metres high
[[+ step=3]]
or has at least seven storeys, and it contains
[[+ step=4 | text="In occupation"]]
at least two residential units.
Buildings used entirely as a hospital, care home, hotel, secure residential institution
[[+ step=5]]
or military barracks are excluded from the occupation regime.

[[PH photo | id=S16 | text="Which buildings: two tests" | photo="Full-bleed: construction site with crane at dusk, no logos" | kw="construction site crane; building handover" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="3:10.4-3:38.9 (29 s)"]]

**NARRATION:** During design and construction the test is wider.
[[+ step=2]]
Tall hospitals and care homes are in scope too, with the Building Safety Regulator acting as the building control authority.
[[+ step=3]]
Once they are in use, though, they are not under the occupation regime.
[[+ step=4]]
So the same building can be in scope on one date
[[+ step=5]]
and out of scope on another, and your data needs to record
which regime applied when.

[[T08 metric | id=S17 | text="5 buildings" | brief="Counter for the figure spoken in the narration: '5 buildings' (Here is a synthetic estate with five buildings: Kelmore Tower, Ashvale Medical Centre, Riverside Care Home, Brook Street Offices and...)" | keywords="Linden Court is the trap.; It is seventeen metres, so below...; If your CAFM system holds only..." | illustrative=true | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="3:38.9-4:08.7 (30 s)"]]

**NARRATION:** Here is a synthetic estate with five buildings: Kelmore Tower,
[[+ step=2]]
Ashvale Medical Centre, Riverside Care Home, Brook Street Offices and Linden Court.
Linden Court is the trap.
[[+ step=3]]
It is seventeen metres, so below the height line, but it has seven storeys, so it is in scope.
[[+ step=4]]
If your CAFM system holds only a height flag, it will under-count,
[[+ step=5]]
and the building that gets missed is exactly the one nobody is watching.

[[T15 challenger | id=S18 | text="Should the CAFM system decide which buildings are in scope?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="4:08.7-4:13.2 (5 s)"]]

**[SPANISH CHALLENGER]:** Should the CAFM system decide which buildings are in scope?

[[T03 pip | id=S19 | text="That should never happen, because scope is..." | main="answer keywords build beside the presenter" | keywords="The CAFM system records the answer...; Wales and Scotland have their own..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="4:13.2-4:32.7 (19 s)"]]

**NARRATION:** That should never happen, because scope is a legal question for your compliance lead.
[[+ step=2]]
The CAFM system records the answer, with the date it was confirmed and who confirmed it.
[[+ step=3]]
Wales and Scotland have their own arrangements, so check where each part of your estate sits.

---

## 4. Who keeps what

[[CW chapter_wipe | id=S20 | text="Chapter 4 - Who keeps what" | chapter=4 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="4:32.7-4:33.3 (1 s)"]]

[[T05 migration_path | id=S21 | text="From design to occupation" | brief="flow screen, heading 'From design to occupation': Construction: Client provides version-controlled record keeping; Handover: Information passes to the accountable person; Occupation: Principal accountable person leads where several exist; Retention: Follow actual limits, confirmed by compliance lead" | items="Construction: Client provides version-controlled record keeping; Handover: Information passes to the accountable person; Occupation: Principal accountable person leads where several exist; Retention: Follow actual limits, confirmed by compliance lead" | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | est="4:33.3-5:03.4 (30 s)"]]

**NARRATION:** Now to the people involved.
During design and construction, the client provides
[[+ step=2 | text="Construction"]]
a record-keeping system with version control, and the principal designer
[[+ step=3]]
and principal contractor keep it up to date as the building takes shape.
At completion, the information
[[+ step=4 | text="Handover"]]
passes to the accountable person.
[[+ step=5]]
In occupation, the accountable person is responsible for the thread for their part of the building,
[[+ step=6]]
and where there are several accountable persons,
[[+ step=7 | text="Occupation"]]
the principal accountable person leads.

[[PH photo | id=S22 | text="Who keeps what" | photo="Full-bleed: team at a whiteboard, faces not identifiable" | kw="office team meeting table; whiteboard planning" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="5:03.4-5:36.5 (33 s)"]]

**NARRATION:** For the systems team, that handover moment is critical.
[[+ step=2]]
Whatever format the information arrives in at completion becomes your starting point,
[[+ step=3]]
so the asset numbers, location codes and document references agreed during construction should match the ones your CAFM system will
[[+ step=4]]
use.

**NARRATION:** The 2024 information regulations list what must be kept: key building information
[[+ step=5]]
and registration details, fire safety management, structural risks, risk assessments,
[[+ step=6]]
design and plans, mandatory occurrence reports, resident engagement and complaints,
and certificates and notices.
[[T04 architecture | id=S23 | text="Retention follows the rules" | brief="Upgraded v3.1 (built from the script facts): retention flow from the 2024 information regulations to the settings in each system, confirmed by the compliance lead" | nodes="2024 information regulations; Several items: kept where no more than seven years have passed; Contravention notices: no more than five years; Compliance lead confirms; CAFM system retention setting; Document store retention setting; Blanket keep-everything; Old purge job nobody owns" | edges="2024 information regulations -> Several items; 2024 information regulations -> Contravention notices; Several items -> Compliance lead confirms; Contravention notices -> Compliance lead confirms; Compliance lead confirms -> CAFM system retention setting; Compliance lead confirms -> Document store retention setting; Blanket keep-everything -x CAFM system retention setting; Old purge job nobody owns -x Document store retention setting" | highlight="the two crossed-out inputs flash red on 'rather than a blanket keep-everything or a purge job'" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | upgraded_v3.1=yes | est="5:36.5-6:02.2 (26 s)"]]
They also set time limits on what is kept.
[[+ step=2]]
Several items are kept only where no more than seven years have passed,
[[+ step=3]]
and contravention notices no more than five.
[[+ step=4]]
So retention in your CAFM system and document store should follow the actual rules,
[[+ step=5]]
confirmed by your compliance lead, rather than a blanket keep-everything
or a purge job someone set up years ago.

---

## 5. The regulator, December 2026

[[CW chapter_wipe | id=S24 | text="Chapter 5 - The regulator, Dec 2026" | chapter=5 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="6:02.2-6:02.8 (1 s)"]]

[[T05 migration_path | id=S25 | text="As at December 2026" | brief="cards screen, heading 'As at December 2026': Standalone body: Since 27 January 2026, sponsored by the housing ministry; Single regulator: Listed as in progress; legislation planned; Duties unchanged: Scope, information and roles stay the same" | items="Standalone body: Since 27 January 2026, sponsored by the housing ministry; Single regulator: Listed as in progress; legislation planned; Duties unchanged: Scope, information and roles stay the same" | pip=Ada | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | est="6:02.8-6:26.4 (24 s)"]]

**NARRATION:** The Building Safety Regulator started life inside the Health and Safety Executive.
On the twenty-seventh of January twenty twenty-six
[[+ step=2 | text="Standalone body"]]
it became a standalone body, sponsored by the Ministry of Housing, Communities and Local Government.
[[+ step=3]]
The government's December twenty twenty-six progress report lists
[[+ step=4 | text="Single regulator"]]
a single construction regulator as in progress, with legislation planned later in this Parliament.

[[PH photo | id=S26 | text="The regulator, Dec 2026" | photo="Full-bleed: laptop with a generic spreadsheet on screen, shallow focus" | kw="spreadsheet on laptop screen; data centre aisle" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="6:26.4-6:55.7 (29 s)"]]

**NARRATION:** For your records, the important point is what did not change.
[[+ step=2]]
The duties we have just described did not change on that date.
[[+ step=3]]
The buildings in scope, the information to keep and the people responsible are the same.
[[+ step=4]]
What the change does mean for maintenance records is the subject of the next video,
[[+ step=5]]
so for now treat it as a reason to check your data,
not a reason to wait.

---

## 6. Where CAFM data fits

[[CW chapter_wipe | id=S27 | text="Chapter 6 - Where CAFM data fits" | chapter=6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="6:55.7-6:56.3 (1 s)"]]

[[T04 architecture | id=S28 | text="Seven layers you already hold" | brief="window screen, heading 'Seven layers you already hold': Where and what: Location hierarchy and asset register; Should and did: Planned maintenance against work order history; Proof and change: Documents, linked repairs and audit history; The real gap: Data rules missing, not product features" | items="Where and what: Location hierarchy and asset register; Should and did: Planned maintenance against work order history; Proof and change: Documents, linked repairs and audit history; The real gap: Data rules missing, not product features" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="6:56.3-7:23.2 (27 s)"]]

**NARRATION:** Much of what the thread needs already sits in systems you run.
[[+ step=2 | text="Where and what"]]
The location hierarchy says where.
The asset register says what.
Planned maintenance says what should happen.
[[+ step=3 | text="Should and did"]]
Work order history says what did happen.
Linked remedial work shows that defects were dealt with.
[[+ step=4]]
Documents hold the formal record, such as certificates and test reports.
And
[[+ step=5 | text="Proof and change"]]
audit history shows who changed what, and when.

[[PH photo | id=S29 | text="Where CAFM data fits" | photo="Full-bleed: maintenance technician using a tablet beside plant equipment, face not shown" | kw="engineer with tablet; maintenance technician tablet" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="7:23.2-7:46.4 (23 s)"]]

**NARRATION:** In IBM Maximo 7.6.1.2 and Maximo Application Suite, that means locations,
[[+ step=2]]
assets, job plans, preventive maintenance records, work orders, attachments and eAudit.
[[+ step=3]]
In MRI Evolution, it means the location structure, the asset register, planned maintenance schedules, job history and document storage.
[[+ step=4]]
Field names and options vary by release, so confirm the detail for your release.

[[T11 pitfall | id=S30 | text="The gap is in the data" | brief="Upgraded v3.1 (built from the script facts): pitfall card: what the products can hold versus what the data rules require" | pitfall="Gaps in the data, not the product: doors held as sets, results in free text, repairs not linked" | fix="Both product families can hold an individual fire door, a structured inspection result and a linked repair: add the rule that says they must" | motion="warning icon shakes once; card flips from red-tinted Pitfall to area-colour Fix" | upgraded_v3.1=yes | est="7:46.4-8:01.2 (15 s)"]]

**NARRATION:** The pattern we see again and again is that the gaps are in the data, not the product.
[[+ step=2]]
Both product families can hold an individual fire door, a structured inspection result and a linked repair.
[[KT kinetic | id=X09 | text="Where CAFM data fits" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="8:01.2-8:05.8 (5 s)"]]
What is often missing is the rule that says they must.

---

## 7. Tracing one fire door

[[CW chapter_wipe | id=S31 | text="Chapter 7 - Tracing one fire door" | chapter=7 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="8:05.8-8:06.4 (1 s)"]]

[[T08 metric | id=S32 | text="8 questions" | brief="Counter for the figure spoken in the narration: '8 questions' (Let's follow one door from the register to the evidence.)" | keywords="We call it a thread trace...; Is the door an individual asset?; It is, with its own number...; Is it in the right place?" | illustrative=true | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="8:06.4-8:33.3 (27 s)"]]

**NARRATION:** Let's follow one door from the register to the evidence.
[[+ step=2]]
We call it a thread trace, and it has eight questions about one synthetic door.
[[+ step=3]]
Is the door an individual asset?
[[+ step=4]]
It is, with its own number, K T, F D, zero four one two.
[[+ step=5]]
Is it in the right place?
It sits on floor four, flat four twelve, exactly where the register says.

[[T07 comparison | id=S33 | text="Thread trace: questions three to five" | brief="Upgraded v3.1 (built from the script facts): trace table for the synthetic door, continuing from the first two answers" | columns="Trace question; Door KT-FD-0412, flat 412, floor 4" | rows="1 Individual asset? / yes, KT-FD-0412; 2 Right place? / floor 4, flat 412; 3 Regime defined? / task standard and criticality code on the planned maintenance; 4 Last inspection on time? / 4 days after due, inside the agreed window; 5 Result structured? / fail, failure code, photo" | highlight="rows 1 and 2 arrive already ticked; rows 3 to 5 tick in green as answered" | illustrative="Synthetic door" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | upgraded_v3.1=yes | est="8:33.3-8:54.0 (21 s)"]]

**NARRATION:** Is the regime defined, with the task standard and a criticality code?
Both are recorded on the planned maintenance.
[[+ step=2]]
Was the last inspection on time, within its tolerance?
[[+ step=3]]
It was done four days after the due date, inside the agreed window.
[[+ step=4]]
Is the result recorded in a structured way?
[[PH photo | id=X01 | text="Tracing one fire door" | photo="Full-bleed: close-up of a fire door closer on a plain fire door" | kw="fire door closer detail; fire extinguisher on wall" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="8:54.0-9:01.4 (7 s)"]]
It is recorded as a fail, with a failure code and a photo, not buried in free text.

[[T13 checklist | id=S34 | text="Thread trace: eight questions" | brief="check screen, heading 'Thread trace: eight questions': Asset and place: Individual record, right floor and flat; Regime and timing: Task standard, criticality, inside tolerance; Result and repair: Structured fail, linked follow-up job; Evidence and audit: Certificate names asset; no change after closure" | items="Asset and place: Individual record, right floor and flat; Regime and timing: Task standard, criticality, inside tolerance; Result and repair: Structured fail, linked follow-up job; Evidence and audit: Certificate names asset; no change after closure" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="9:01.4-9:30.2 (29 s)"]]

**NARRATION:** Was the defect fixed under a follow-up job linked to the inspection?
The repair was
[[+ step=2 | text="Result and repair"]]
raised from the inspection and closed nine days later.
[[+ step=3]]
Is the report attached, and does it carry the asset number?
[[+ step=4]]
The certificate is on the asset and names it.
[[+ step=5]]
And does the audit show the completion date unchanged since closure?
The audit trail shows
[[+ step=6 | text="Evidence and audit"]]
no change after the job closed.

[[T15 challenger | id=S35 | text="And in a real register, which steps usually fail?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="9:30.2-9:34.3 (4 s)"]]

**[FRENCH CHALLENGER]:** And in a real register, which steps usually fail?

[[T03 pip | id=S36 | text="Usually three of them fail first: doors..." | main="answer keywords build beside the presenter" | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="9:34.3-9:44.2 (10 s)"]]

**NARRATION:** Usually three of them fail first: doors held as one set per floor,
[[+ step=2]]
repairs not linked to the inspection that found the fault,
[[KT kinetic | id=X08 | text="Tracing one fire door" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="9:44.2-9:48.4 (4 s)"]]
and audit never switched on for the fields that matter.

---

## 8. Six common gaps and three stories

[[CW chapter_wipe | id=S37 | text="Chapter 8 - Six gaps, three stories" | chapter=8 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="9:48.4-9:49.0 (1 s)"]]

[[T08 metric | id=S38 | text="6 common gaps" | brief="Counter for the figure spoken in the narration: '6 common gaps' (Those failures belong to six common gaps: the wrong asset level, locations that don't match between systems, jobs closed without...)" | keywords="None of them is exotic.; They build up quietly through contract..." | illustrative=true | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="9:49.0-10:14.2 (25 s)"]]

**NARRATION:** Those failures belong to six common gaps: the wrong asset level,
[[+ step=2]]
locations that don't match between systems, jobs closed without evidence,
[[+ step=3]]
repairs not linked to findings, no change history, and no shared keys with the document store.
[[+ step=4]]
None of them is exotic.
[[+ step=5]]
They build up quietly through contract changes, mobilisations, upgrades and local workarounds that made sense at the time.

[[T14 timeline | id=S39 | text="Gaps that build up quietly" | brief="cards screen, heading 'Gaps that build up quietly': Height-flag scope: Three seven-storey blocks missed; Doors per floor: Floor proven, individual door not proven; Unkeyed certificates: Three weeks to link riser certificates; The rule: Asset number on every file, both directions" | items="Height-flag scope: Three seven-storey blocks missed; Doors per floor: Floor proven, individual door not proven; Unkeyed certificates: Three weeks to link riser certificates; The rule: Asset number on every file, both directions" | motion="line draws (linear); milestones pop as named; now marker slides" | hold=1.5 | est="10:14.2-10:34.3 (20 s)"]]

**NARRATION:** Here are three synthetic stories.
A housing association built its compliance list from a height flag and
[[+ step=2 | text="Height-flag scope"]]
missed three seven-storey blocks, all just below eighteen metres.
An FM provider inherited fire doors
[[+ step=3 | text="Doors per floor"]]
held one record per floor, and could prove the floor was inspected,
[[KT kinetic | id=X07 | text="Six gaps, three stories" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="10:34.3-10:37.6 (3 s)"]]
but not the door a resident asked about.

[[PH photo | id=S40 | text="Six gaps, three stories" | photo="Full-bleed: university campus buildings at dusk, no signage" | kw="university campus buildings; empty lecture hall" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="10:37.6-10:59.1 (22 s)"]]

**NARRATION:** And a landlord kept riser certificates in folders named by contractor and month.
[[+ step=2]]
Linking them to assets took three weeks of manual work.
[[+ step=3]]
Now every file carries the CAFM asset number in its name
[[+ step=4]]
and metadata, and every CAFM record holds the document reference,
so the link works in both directions.

---

## 9. The retrieval test and checklist

[[CW chapter_wipe | id=S41 | text="Chapter 9 - Retrieval test, checklist" | chapter=9 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="10:59.1-10:59.7 (1 s)"]]

[[T13 checklist | id=S42 | text="Run it on Monday" | brief="check screen, heading 'Run it on Monday': Retrieval test: Three door traces by someone new; Target: Under thirty minutes, eight of eight steps; Checklist: Scope, classes, results, links, audit, retention; Rhythm: Repeat quarterly and record the trend" | items="Retrieval test: Three door traces by someone new; Target: Under thirty minutes, eight of eight steps; Checklist: Scope, classes, results, links, audit, retention; Rhythm: Repeat quarterly and record the trend" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="10:59.7-11:28.5 (29 s)"]]

**NARRATION:** Here is a test you can run on Monday.
[[+ step=2]]
Pick a building and a date, and ask someone who did not set up the data to produce
[[+ step=3 | text="Retrieval test"]]
three complete door traces.
Our suggested target is
[[+ step=4 | text="Target"]]
under thirty minutes, eight out of eight steps, no calls to contractors, and no documents without a key.
[[+ step=5]]
If the test fails, the failures tell you exactly where to start.

[[T07 comparison | id=S43 | text="Retrieval test, then the checklist" | brief="Upgraded v3.1 (built from the script facts): target scorecard for the retrieval test beside the first checklist line" | columns="Retrieval test target; Checklist, line one" | rows="Time: under 30 minutes for three door traces / Scope confirmed by the compliance lead; Score: 8 of 8 steps / storeys as well as height; Contractor calls: none / date of the decision recorded; Documents without a key: none / -" | highlight="right column reveals on 'Then work through the checklist'" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | upgraded_v3.1=yes | est="11:28.5-11:38.0 (10 s)"]]

**NARRATION:** Then work through the checklist.
[[+ step=2]]
Scope is confirmed by your compliance lead, with storeys as well as height, and the date recorded.
[[PH photo | id=X02 | text="Retrieval test, checklist" | photo="Full-bleed: plant room pipes, valves and gauges, slow pan" | kw="plant room pipes and valves; HVAC plant room" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="11:38.0-11:45.5 (7 s)"]]
Safety-critical classes are agreed with the people who own them.
Those assets are recorded individually, not as sets.
[[T07 comparison | id=X03 | brief="previous visual returns and continues building" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | est="11:45.5-12:03.3 (18 s)"]]
Results are mandatory before a statutory job can close.
Repairs are linked to the findings that caused them.
[[+ step=5]]
Audit is on for status, location, dates and results.
Retention follows the actual rules.
[[+ step=6]]
And the retrieval test is repeated every quarter, with the time
[[KT kinetic | id=X06 | text="Retrieval test, checklist" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="12:03.3-12:07.8 (5 s)"]]
and the score written down, so you can show the trend.

---

## 10. Close

[[CW chapter_wipe | id=S44 | text="Close" | chapter=10 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="12:07.8-12:08.4 (1 s)"]]

[[T04 architecture | id=S45 | text="Three takeaways" | brief="cards screen, heading 'Three takeaways': Scope is legal: Your CAFM system records the answer; Shared keys: Many systems, one thread; Act first: Trace one door before anyone asks" | items="Scope is legal: Your CAFM system records the answer; Shared keys: Many systems, one thread; Act first: Trace one door before anyone asks" | pip=Ada | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="12:08.4-12:31.6 (23 s)"]]

**NARRATION:** Here are the three takeaways from this episode.
[[+ step=2 | text="Scope is legal"]]
Scope is a legal question, and your CAFM system records the answer.
The golden thread can span many systems,
[[+ step=3 | text="Shared keys"]]
as long as they share keys.
And
[[+ step=4 | text="Act first"]]
trace one door before anyone else asks you to.
[[+ step=5]]
The article on the topic page at scaitechs.com has the full detail,
[[KT kinetic | id=X04 | text="Close" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="12:31.6-12:35.3 (4 s)"]]
including the minimum data set and a ninety-day plan.
[[T04 architecture | id=X05 | brief="previous visual returns and continues building" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="12:35.3-12:41.5 (6 s)"]]
Next in the series: what a standalone Building Safety Regulator means for your maintenance records.

[[EC end_card | id=S46 | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | brief="End card (house style)" | disclaimer="General information only, not professional advice. Examples are synthetic. SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice. SCAITECHS LTD is not affiliated with MRI Software." | ai_notice="Ada is an AI-generated presenter. The voice is synthetic." | beats=1.5;3.0;4.5 | motion="end card elements slide in staggered; disclaimer and AI-presenter label" | est="12:41.5-13:04.3 (23 s)"]]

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
| 1 | Narration identical to source (turns, order, words) | 0 differences | 33/33 turns, 0 differences | PASS |
| 2 | Speaker labels use presenter / [FRENCH or SPANISH CHALLENGER] | 0 | 0 legacy labels | PASS |
| 3 | Runtime (long 10 to 14.5 min) | 10:00 to 14:30 | 13:04.3 | PASS |
| 4 | Max seconds with no visual change | <= 12 s | 8.9 s (at 10:14.2) | PASS |
| 5 | Max static seconds in first 30 s | <= 4 s | 1.6 s | PASS |
| 6 | Hook: first visual + spoken line within 5 s | T01 at 0 s, speech < 5 s | T01 at 0.0 s; speech at 0.0 s | PASS |
| 7 | Title slide within 5 to 8 s of start, max 4 s | start <= 8 s, <= 4 s | 0:02.5 1.7 s | PASS |
| 8 | Animated diagrams that build (T04, T05, T10) | >= 4 | 8 | PASS |
| 9 | Animated charts or counters (T08, T09) | >= 3 | 3 | PASS |
| 10 | Photos or B-roll (licence-safe) | >= 6 | 11 | PASS |
| 11 | Code / SQL highlight panels (T12) | >= 2 (technical topics) | 0 (N/A: non-code topic, source has no code/SQL on screen; none invented) | PASS |
| 12 | Comparison tables or matrices (T06, T07) | >= 2 | 3 | PASS |
| 13 | Timeline or process animations (T14) | >= 1 | 1 | PASS |
| 14 | Kinetic typography key points (KT) | >= 6 | 6 | PASS |
| 15 | Picture-in-picture presenter moments | >= 3 | 6 | PASS |
| 16 | Challenger question cards (T15) | >= 2 | 3 | PASS |
| 17 | Distinct layout templates (T01-T15) | >= 8 | 11 (T01, T02, T03, T04, T05, T07, T08, T11, T13, T14, T15) | PASS |
| 18 | Same template twice in a row (chapter wipes ignored) | 0 | 0 | PASS |
| 19 | Largest template share of runtime | < 25% | PH 25.0% | PASS |
| 20 | Visual changes per minute (worst minute) | >= 6 | 10 (average 15) | PASS |
| 21 | Max gap between pattern interrupts | <= 75 s | 59 s | PASS |
| 22 | Every scene on screen at least 1.5 s (no zero-length scenes) | 0 | 0 short | PASS |
| 23 | Kinetic typography scenes max 6 s | 0 | 0 over | PASS |
| 24 | Kinetic typography max 6 words on screen | 0 | 0 over | PASS |
| 25 | Full-bleed photo / B-roll per chapter (close excluded) | every content chapter | 9/9 chapters | PASS |
| 26 | Lint: product names in full, DB names in capitals | clean | clean | PASS |
| 27 | Lint: no retired names or unapproved challenger names | none | none | PASS |

Overall: **PASS** (27/27). Estimated runtime 13:04.3 (145 words a minute plus reading holds; the factory's word timestamps replace these estimates). Scenes: 55. Template share of runtime: PH 24.9%, T04 17.0%, T08 10.4%, T03 9.0%, T13 7.3%, T05 6.8%, T07 6.1%, T11 5.1%, EC 2.9%, KT 2.8%, T14 2.6%, T02 2.0%, T15 1.6%, CW 0.8%, TS 0.4%, T01 0.3%.

### Open points for this file
- Ada slide-narration voice: open decision (Flavio). Ada on camera = HeyGen Antonia, never cloned.
- Challenger names not approved: [FRENCH CHALLENGER] / [SPANISH CHALLENGER], provisional voices Gemini Puck / Leda.
- v3.1 upgrade: 5 of 5 former "Derived from narration" scenes now carry concrete visuals (upgraded_v3.1=yes). Gemini visual-check requests queued earlier were built on v3.0: re-queue for v3.1. The Gemini visual rubric and the Claude frame check still apply before render.

### Peer review P2 (21 Dec 2026)
- Re-validated after peer-review fixes: 27/27 PASS (j09_validate.py, presenter Ada). Changes: narration aligned word for word with the new script version; spoken episode number removed (first episode / episode two) - house rule, no episode numbers in public content; 'the subject of episode two' now 'the subject of the next video'; est timings re-stamped; j09_validate.py presenter Ada 27/27 PASS
