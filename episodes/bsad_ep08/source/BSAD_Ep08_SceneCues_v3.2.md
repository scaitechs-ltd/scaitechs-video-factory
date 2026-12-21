---
clearance: public
title: BSAD_Ep08 scene-cue script v3.2 (Visual Standard v3)
source: BSAD_Ep08_Script_v2.2.md (new version, Drive id in INDEX_PeerReview_Ada_SUP_BSAD_NT_v1.0.md), narration identical to that script word for word
standard: SCAITECHS Video Visual Standard v3.0 (Google Doc 1BIXWjKjfh6n6vQV9igEocVCNI_J-6vxtkxPTyZ2a8DI)
job: J09, 20 Dec 2026; v3.1 upgrade 21 Dec 2026 (day-run worker D5)
upgrade: "v3.1 replaces every scene marked Derived from narration with a concrete visual (diagram, comparison, payload table, code or config window, timeline, checklist) built only from facts in the source script; upgraded scenes carry upgraded_v3.1=yes. Narration unchanged word for word. v3.0 is kept unchanged."
method: "Automated cue pre-pass (Claude, rule-based on the catalogue trigger column, Standard 3.2 'auto-cueing'), validated by j09_validate.py. Stored as a new version; the source script is not changed. The Gemini visual rubric and Claude frame check still apply before render."
version: v3.2
supersedes: BSAD_Ep08_SceneCues_v3.1.md | 1YULeSQ6gBI9iD9el4CNr9l_1ud46T3Bo
date: 2026-12-21
changes_p2: "narration aligned word for word with the new script version | spoken episode number removed (episode eight) - house rule, no episode numbers in public content | est timings re-stamped; j09_validate.py presenter Ada 27/27 PASS"
---

# Worked Example: Handing Over a New Hospital Block into Maximo Application Suite 9.2

**Episode:** BSAD_Ep08. **Source format:** R01 (paragraph narration, one SCREEN per chapter with word-for-word anchors).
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

## 1. Not another folder of PDFs

[[T01 hook_burst | id=S01 | text="Not another folder of PDFs" | beats=0.8;1.6;2.4;3.2;4.0 | sfx=whoosh | broll="Full-bleed B-roll: empty hospital corridor, soft light, no people, no signage" | kw="empty hospital corridor; hospital plant room" | src="Pexels or Pixabay video" | motion="full-bleed B-roll with Ken Burns from frame 1; kinetic headline punches in word by word; icon pop" | est="0:00.0-0:02.5 (2 s)"]]

**NARRATION:** I'm Ada, an AI-generated presenter,
[[TS title_slide | id=S02 | text="Worked Example: Handing Over a New Hospital Block into Maximo Application Suite 9.2" | brief="House-style title slide (made by the factory): series banner, episode title, SCAITECHS logo" | beats=1.2;2.4 | motion="house-style title slide; elements slide in staggered 0.1 s" | est="0:02.5-0:04.1 (2 s)"]]
and you are watching
[[KT kinetic | id=S03 | text="Not another folder of PDFs" | beats=1.0 | motion="words punch in and stack; area-colour underline sweep" | est="0:04.1-0:07.8 (4 s)"]]
Building Safety and Asset Data, with a worked example.
[[CW chapter_wipe | id=S04 | text="Chapter 1 - Not another folder of PDFs" | chapter=1 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="0:07.8-0:08.4 (1 s)"]]
[[T02 presenter | id=S05 | text="Picture opening day of a brand-new..." | slot=[ADA ON SCREEN] | layout=split with photo | lower_third="Ada, AI presenter, SCAITECHS Academy + AI-presenter label (4 s)" | photo="Right half: service desk with headsets and monitors, faces not identifiable" | kw="service desk headset office; IT support desk" | src="Pexels, Pixabay or Unsplash" | keywords="There are shiny floors and new..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="0:08.4-0:23.3 (15 s)"]]
Picture opening day of a brand-new ward block.
[[+ step=2]]
There are shiny floors and new beds,
[[+ step=3]]
and somewhere there is a hard drive with eleven
[[+ step=4]]
thousand PDFs, called things like O
[[+ step=5]]
and M final, final, version three.

[[T04 architecture | id=S06 | text="The Larch Wing, synthetic" | brief="cards screen, heading 'The Larch Wing, synthetic': Site: Hollowfern General Hospital on Maximo Application Suite 9.2; Block: Nine storeys, about 7,500 assets; Goal: Day-one information in Maximo, not a folder" | items="Site: Hollowfern General Hospital on Maximo Application Suite 9.2; Block: Nine storeys, about 7,500 assets; Goal: Day-one information in Maximo, not a folder" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="0:23.3-0:49.0 (26 s)"]]

**NARRATION:** Our fictional estates team at
[[+ step=2 | text="Site"]]
Hollowfern General Hospital runs Maximo Application Suite 9.2 for
[[+ step=3]]
the whole site.
[[+ step=4]]
A new nine-storey ward block, the Larch Wing, is being built by a principal contractor called Quillfield Build.
[[+ step=5]]
It will hold
[[+ step=6 | text="Block"]]
about seven and a half thousand maintainable assets, and the handover date is fixed to the day the new wards
[[+ step=7]]
open to patients.

[[PH photo | id=S07 | text="Not another folder of PDFs" | photo="Full-bleed: plant room pipes, valves and gauges, slow pan" | kw="plant room pipes and valves; HVAC plant room" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="0:49.0-1:05.9 (17 s)"]]

**NARRATION:** The estates team's goal is simple to say.
[[+ step=2]]
On day one, the information it needs to maintain the building safely should be in Maximo,
[[+ step=3]]
linked to the right assets and spaces, and not sitting in a folder that nobody opens.

[[T15 challenger | id=S08 | text="Isn't that the contractor's job at handover?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="1:05.9-1:09.2 (3 s)"]]

**[SPANISH CHALLENGER]:** Isn't that the contractor's job at handover?

[[T03 pip | id=S09 | text="It is only the contractor's job if..." | main="answer keywords build beside the presenter" | keywords="That is what this episode is..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="1:09.2-1:23.3 (14 s)"]]

**NARRATION:** It is only the contractor's job if you told them, precisely, years before handover.
[[+ step=2]]
That is what this episode is about: how to ask early, check every delivery, and load the result cleanly.

---

## 2. Which rules apply

[[CW chapter_wipe | id=S10 | text="Chapter 2 - Which rules apply" | chapter=2 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="1:23.3-1:23.9 (1 s)"]]

[[PH photo | id=S11 | text="Which rules apply" | photo="Full-bleed: tidy desk with laptop and paperwork, top-down" | kw="office desk paperwork laptop; approval stamp desk" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="1:23.9-1:53.7 (30 s)"]]

**NARRATION:** First, be precise about the rules, because hospitals are where they are most often misunderstood.
[[+ step=2]]
Government guidance says that during design and construction, a hospital that meets the height threshold is treated as a higher-risk
[[+ step=3]]
building.
So the Larch Wing goes through the Building Safety Regulator's building control route,
[[+ step=4]]
with approval before work starts and a completion certificate at the end,
[[+ step=5]]
and the project keeps golden thread information about the work.

[[T07 comparison | id=S12 | text="As at December 2026, England" | brief="cards screen, heading 'As at December 2026, England': Construction: Higher-risk during design and construction; Occupation: Not in the accountable person regime; Choice: Golden thread principles as written good practice; HTMs: Assets by location, zone or compartment" | items="Construction: Higher-risk during design and construction; Occupation: Not in the accountable person regime; Choice: Golden thread principles as written good practice; HTMs: Assets by location, zone or compartment" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | hold=1.5 | est="1:53.7-2:25.4 (32 s)"]]

**NARRATION:** Once it is occupied, the position is different.
[[+ step=2]]
The accountable person regime, with registration and safety case reports, is for occupied residential buildings, and
[[+ step=3 | text="Occupation"]]
a hospital without homes is not in it.
So Hollowfern makes a deliberate choice.
[[+ step=4]]
It applies golden thread principles in operation as good practice, and
[[+ step=5 | text="Choice"]]
it writes that choice down.
[[+ step=6]]
That is not law, it is a decision, and recording it avoids both false assurance and wasted effort.

[[T04 architecture | id=S13 | text="What the HTMs mean for asset data" | brief="Upgraded v3.1 (built from the script facts): Health Technical Memoranda topics feeding one asset-data requirement for every critical service" | nodes="Health Technical Memoranda; Management and roles; Medical gases; Ventilation; Water; Fire safety; Electrical services; Lifts; Every critical service asset: identifiable by location, zone or compartment; clear owner; records you can find" | edges="Health Technical Memoranda -> Management and roles; Health Technical Memoranda -> Medical gases; Health Technical Memoranda -> Ventilation; Health Technical Memoranda -> Water; Health Technical Memoranda -> Fire safety; Health Technical Memoranda -> Electrical services; Health Technical Memoranda -> Lifts; each topic -> Every critical service asset" | highlight="the seven topic nodes pop as named, then all connectors converge on the requirement node on 'For asset data, they mean one thing'" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | upgraded_v3.1=yes | est="2:25.4-2:49.8 (24 s)"]]

**NARRATION:** Then there is NHS estates guidance.
Health Technical Memoranda cover the engineering services in healthcare buildings:
[[+ step=2]]
management and roles, medical gases, ventilation, water, fire safety, electrical services
and lifts.
[[+ step=3]]
For asset data, they mean one thing.
Every critical service needs assets you can identify by location,
[[+ step=4]]
zone or compartment, with a clear owner and records you can find.

[[T15 challenger | id=S14 | text="So which maintenance frequencies does the guidance set for us?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="2:49.8-2:54.3 (5 s)"]]

**[FRENCH CHALLENGER]:** So which maintenance frequencies does the guidance set for us?

[[T03 pip | id=S15 | text="We are not setting any frequencies in..." | main="answer keywords build beside the presenter" | keywords="They come from your task standard...; Our job is to make sure..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="2:54.3-3:20.8 (26 s)"]]

**NARRATION:** We are not setting any frequencies in this video.
[[+ step=2]]
They come from your task standard and the current guidance, confirmed by your authorising engineers.
[[+ step=3]]
Our job is to make sure the data can carry them,
[[+ step=4]]
with every task linked to the right asset, the right space
[[+ step=5]]
and the right compartment, so that whatever frequency your engineers confirm can be scheduled,
evidenced and reported.

---

## 3. Requirements, eighteen months early

[[CW chapter_wipe | id=S16 | text="Chapter 3 - Requirements, 18 months" | chapter=3 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="3:20.8-3:21.4 (1 s)"]]

[[T13 checklist | id=S17 | text="Asset information requirements" | brief="check screen, heading 'Asset information requirements': Classes: Sixty-four, each mapped to the task standard; Fire damper: Location, compartment, type, actuator, panel, certificate; Keys: Estate locations; contractor tag as attribute; Contract: Early, and tied to payment milestones" | items="Classes: Sixty-four, each mapped to the task standard; Fire damper: Location, compartment, type, actuator, panel, certificate; Keys: Estate locations; contractor tag as attribute; Contract: Early, and tied to payment milestones" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="3:21.4-3:53.9 (33 s)"]]

**NARRATION:** Eighteen months before handover, the estates team publishes its asset information requirements, and they go into the contract.
[[+ step=2]]
In ISO 19650 terms, they define what the asset information handed over at completion must contain.
There are
[[+ step=3 | text="Classes"]]
sixty-four maintainable classes, each mapped to the task standard, with mandatory fields for each class.
[[+ step=4]]
For a fire damper, that means the location,
[[+ step=5 | text="Fire damper"]]
the compartment reference, the damper type, the actuator, the access panel and a test certificate.

[[PH photo | id=S18 | text="Requirements, 18 months" | photo="Full-bleed: laptop with a generic spreadsheet on screen, shallow focus" | kw="spreadsheet on laptop screen; data centre aisle" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="3:53.9-4:15.4 (22 s)"]]

**NARRATION:** The contractor must use the estate's own location references.
[[+ step=2]]
Maximo assigns asset numbers on load, and the contractor's tag is kept as an attribute for traceability.
[[+ step=3]]
Each class lists the documents to be linked to it.
[[+ step=4]]
And there is a firm exclusion: no personal or patient data, anywhere in the delivery.

[[T04 architecture | id=S19 | text="In the contract, tied to payment" | brief="Upgraded v3.1 (built from the script facts): contract flow for the asset information requirements and the delivery template" | nodes="Asset information requirements, 18 months before handover; Contract; Payment milestones; One workbook template per drop: fixed column names, estate value lists built in; Every subcontractor fills the same structure; Asked for at practical completion" | edges="Asset information requirements -> Contract -> Payment milestones; Asset information requirements -> One workbook template per drop -> Every subcontractor fills the same structure; Asked for at practical completion -x Contract" | highlight="the struck path flashes red on 'almost never works'; a pound icon pins to Payment milestones on 'something the contractor is paid for'" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | upgraded_v3.1=yes | est="4:15.4-4:48.5 (33 s)"]]

**NARRATION:** Asking for this at practical completion almost never works, because by
[[+ step=2]]
then the data is already in the contractor's shape.
[[+ step=3]]
So put it in the contract, early, and tie it to payment milestones,
[[+ step=4]]
so that good data is something the contractor is paid for.

[[+ step=5]]
**NARRATION:** The requirements also say how data will be delivered: one workbook template per drop,
[[+ step=6]]
with fixed column names and the estate's value lists built in,
[[+ step=7]]
so that every subcontractor fills in the same structure.
[[T14 timeline | id=S20 | text="Without a template" | brief="Upgraded v3.1 (built from the script facts): two-lane timeline: drops with and without the shared template" | milestones="Lane 1, no template: drop arrives in each subcontractor's own format; weeks reshaping files; only then the checks start; Lane 2, template: drop arrives in one structure; staged and scored; exception list back within ten working days" | highlight="lane 1's reshaping bar stretches across several weeks; lane 2 reaches 'scored' while lane 1 is still reshaping" | motion="line draws (linear); milestones pop as named; now marker slides" | upgraded_v3.1=yes | est="4:48.5-4:56.7 (8 s)"]]
Without a template, each subcontractor sends its own format, and the estates team spends weeks reshaping files before it can
[[KT kinetic | id=X08 | text="Even check them" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | hold=0.4 | est="4:56.7-4:58.4 (2 s)"]]
even check them.

---

## 4. Locations first

[[CW chapter_wipe | id=S21 | text="Chapter 4 - Locations first" | chapter=4 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="4:58.4-4:59.0 (1 s)"]]

[[T05 migration_path | id=S22 | text="Locations before assets" | brief="flow screen, heading 'Locations before assets': Spaces: Floors and rooms created in advance; Compartments: Fire compartments and ventilation zones; Rule: Every asset points to an estate location" | items="Spaces: Floors and rooms created in advance; Compartments: Fire compartments and ventilation zones; Rule: Every asset points to an estate location" | pip=Ada | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | est="4:59.0-5:28.4 (29 s)"]]

**NARRATION:** Next, the estates team
[[+ step=2 | text="Spaces"]]
creates the Larch Wing's floors and spaces in Maximo Application Suite 9.2, in advance, under the hospital site.
[[+ step=3 | text="Compartments"]]
Fire compartments and ventilation zones are added too, so that any asset can be found by room,
[[+ step=4]]
and also by compartment or zone.
When a fire engineer asks for every damper in compartment four,
[[+ step=5]]
the answer is a query, not a walk round the building with a torch.

[[PH photo | id=S23 | text="Locations first" | photo="Full-bleed: construction site with crane at dusk, no logos" | kw="construction site crane; building handover" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="5:28.4-5:42.4 (14 s)"]]

**NARRATION:** The location list is then shared with the contractor as part of the requirements,
[[+ step=2]]
with a clear rule: every asset in every drop must point to one of these locations,
and nothing else.

[[T15 challenger | id=S24 | text="Why create locations before the contractor sends anything?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="5:42.4-5:46.1 (4 s)"]]

**[SPANISH CHALLENGER]:** Why create locations before the contractor sends anything?

[[T03 pip | id=S25 | text="Because a contractor will invent its own..." | main="answer keywords build beside the presenter" | keywords="Then you spend handover month translating...; Giving the contractor your codes on..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="5:46.1-6:11.8 (26 s)"]]

**NARRATION:** Because a contractor will invent its own codes if you do not give it yours.
[[+ step=2]]
Then you spend handover month translating level five, near the lifts,
[[+ step=3]]
into a real space, one asset at a time, while the wards are waiting to open.
[[+ step=4]]
Giving the contractor your codes on day one of the contract costs almost nothing and saves that whole month.

---

## 5. Score every drop

[[CW chapter_wipe | id=S26 | text="Chapter 5 - Score every drop" | chapter=5 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="6:11.8-6:12.4 (1 s)"]]

[[T08 metric | id=S27 | text="10 working days" | brief="Counter for the figure spoken in the narration: '10 working days' (The contractor delivers data at three milestones.)" | keywords="Each drop is staged, scored with..." | illustrative=true | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="6:12.4-6:26.8 (14 s)"]]

**NARRATION:** The contractor delivers data at three milestones.
[[+ step=2]]
Each drop is staged, scored with the same asset data quality scorecard used across this series,
[[+ step=3]]
and sent back within ten working days with an exception list.

[[T09 chart | id=S28 | text="Three drops, synthetic" | brief="cards screen, heading 'Three drops, synthetic': Drop one: 61% complete, 70% located, 15% certificates; Drop three: 98.7% complete, all located, 96% certificates; Exceptions: Locations, then compartments and duplicate tags; Feedback: Within ten working days" | items="Drop one: 61% complete, 70% located, 15% certificates; Drop three: 98.7% complete, all located, 96% certificates; Exceptions: Locations, then compartments and duplicate tags; Feedback: Within ten working days" | illustrative=true | motion="bars grow from baseline / line draws left to right; highlight moves to the key mark; takeaway title types in" | est="6:26.8-6:51.6 (25 s)"]]

**NARRATION:** Drop one held just over four thousand assets, with
[[+ step=2 | text="Drop one"]]
sixty-one per cent of mandatory fields complete, seventy per cent with a valid location,
[[+ step=3]]
and fifteen per cent of certificates linked.
Drop two was much better.
Drop three, two months before handover, reached
[[+ step=4 | text="Drop three"]]
ninety-eight point seven per cent complete, with every location valid and ninety-six per cent of certificates linked.

[[PH photo | id=S29 | text="Score every drop" | photo="Full-bleed: university campus buildings at dusk, no signage" | kw="university campus buildings; empty lecture hall" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="6:51.6-7:16.0 (24 s)"]]

**NARRATION:** The exception lists did the teaching.
[[+ step=2]]
Drop one failed on locations, with assets placed on level five rather than in a room.
[[+ step=3]]
Drop two failed on damper compartment references, and on duplicate tags from two subcontractors who had used the same numbering.
[[+ step=4]]
By drop three, the only exceptions left were serial numbers for items still to be delivered.

[[T07 comparison | id=S30 | text="Scorecard, not a stern letter" | brief="Upgraded v3.1 (built from the script facts): comparison of generic complaints and line-by-line scored feedback, with the drop scores spoken in this chapter" | columns="Stern letter; Scorecard and exception list" | rows="What the contractor sees: 'the data is poor' / exactly what to fix, line by line; Progress meetings: arguing about good enough / three numbers per drop and the exception list; Payment: separate from data quality / linked to the same numbers; Mandatory fields complete: - / drop one 61%, drop three 98.7%" | highlight="scorecard column wins; the 61% to 98.7% cell animates on 'Quality rose drop by drop'" | illustrative="Synthetic project" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | upgraded_v3.1=yes | est="7:16.0-7:44.6 (29 s)"]]

**NARRATION:** Fast, objective feedback beats a stern letter every time.
[[+ step=2]]
Quality rose drop by drop because the contractor could see exactly what to fix,
[[+ step=3]]
line by line, rather than being told the data was poor.

[[+ step=4]]
**NARRATION:** The scorecard also gave both sides a shared language.
Instead of arguing about whether the data was good enough,
[[+ step=5]]
the progress meetings discussed three numbers per drop and the exception list behind them,
[[KT kinetic | id=X07 | text="Score every drop" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="7:44.6-7:48.7 (4 s)"]]
and the payment milestones were linked to those same numbers.

---

## 6. Verify before the wards open

[[CW chapter_wipe | id=S31 | text="Chapter 6 - Verify before opening" | chapter=6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="7:48.7-7:49.3 (1 s)"]]

[[T13 checklist | id=S32 | text="Site verification before opening" | brief="check screen, heading 'Site verification before opening': Scope: Dampers, doors, detection, lighting, gases, lifts; Result: 3,741 assets; 98.6% as recorded; Corrections: Fifty-three, mostly damper references; Timing: A corridor and a ladder, not a ward" | items="Scope: Dampers, doors, detection, lighting, gases, lifts; Result: 3,741 assets; 98.6% as recorded; Corrections: Fifty-three, mostly damper references; Timing: A corridor and a ladder, not a ward" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="7:49.3-8:16.4 (27 s)"]]

**NARRATION:** Two months before opening, the safety-critical assets are verified on site against drop three,
[[+ step=2]]
while it is still a construction site and access is easy.
[[+ step=3]]
The list covers fire dampers, fire doors, detection, emergency lighting,
[[+ step=4 | text="Scope"]]
medical gas zone valves and alarms, and lifts.
That is three thousand seven hundred and forty-one assets.
[[+ step=5 | text="Result"]]
Ninety-eight point six per cent were exactly as recorded.
[[PH photo | id=X01 | text="Verify before opening" | photo="Full-bleed: empty hospital corridor, soft light, no people, no signage" | kw="empty hospital corridor; hospital plant room" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="8:16.4-8:22.7 (6 s)"]]
Fifty-three were corrected, most of them dampers with the wrong compartment or access panel reference.

[[T15 challenger | id=S33 | text="Couldn't that verification wait until after opening?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="8:22.7-8:25.9 (3 s)"]]

**[FRENCH CHALLENGER]:** Couldn't that verification wait until after opening?

[[T03 pip | id=S34 | text="Try opening a ceiling above a critical..." | main="answer keywords build beside the presenter" | keywords="After opening, every check competes with...; Before opening, it is a corridor..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="8:25.9-8:37.5 (12 s)"]]

**NARRATION:** Try opening a ceiling above a critical care bed to read a damper label.
[[+ step=2]]
After opening, every check competes with patient care, infection control and clinical access.
[[KT kinetic | id=X05 | text="Verify before opening" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="8:37.5-8:41.2 (4 s)"]]
Before opening, it is a corridor and a ladder.

[[T03 pip | id=X06 | brief="previous visual returns and continues building" | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="8:41.2-8:52.8 (12 s)"]]
**NARRATION:** The corrections went back into the staging data, not straight into Maximo,
[[+ step=5]]
so the production load would carry the verified values and the reconciliation would still balance.

---

## 7. Load through the integration framework

[[CW chapter_wipe | id=S35 | text="Chapter 7 - Load via the framework" | chapter=7 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="8:52.8-8:53.4 (1 s)"]]

[[T14 timeline | id=S36 | text="Framework load, in order" | brief="flow screen, heading 'Framework load, in order': Framework: Object structures, enterprise services, REST API; MxLoader: Bruno Portaluri's free Excel-based tool; Order: Classes, locations, assets, specs, documents; Dry run: Full rehearsal three months before handover" | items="Framework: Object structures, enterprise services, REST API; MxLoader: Bruno Portaluri's free Excel-based tool; Order: Classes, locations, assets, specs, documents; Dry run: Full rehearsal three months before handover" | motion="line draws (linear); milestones pop as named; now marker slides" | hold=1.5 | est="8:53.4-9:21.4 (28 s)"]]

**NARRATION:** The load goes through the standard Maximo Manage integration framework:
[[+ step=2 | text="Framework"]]
object structures, exposed as enterprise services, with file import or the REST API.
[[+ step=3]]
Typical installations include object structures for locations and assets, but confirm the names in your own environment and release.
[[+ step=4]]
Many teams also use MxLoader,
[[+ step=5 | text="MxLoader"]]
Bruno Portaluri's free Excel-based tool built on the same framework, for test loads and smaller corrections.

[[PH photo | id=S37 | text="Load via the framework" | photo="Full-bleed: server room aisle with blue status lights" | kw="server room aisle; data centre racks" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="9:21.4-9:46.2 (25 s)"]]

**NARRATION:** The order of the load steps matters.
[[+ step=2]]
Classifications and attributes go first, then any location changes, then assets, then specifications, and then documents.
[[+ step=3]]
Each step is reconciled before the next.
[[+ step=4]]
Three months before handover, a full dry run into a test environment proves the route,
[[+ step=5]]
the timing and the checks, and the production load repeats exactly the same steps.

[[T15 challenger | id=S38 | text="Why not just key the last few hundred assets in by hand?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="9:46.2-9:51.6 (5 s)"]]

**[SPANISH CHALLENGER]:** Why not just key the last few hundred assets in by hand?

[[T03 pip | id=S39 | text="Because a manual load leaves no evidence." | main="answer keywords build beside the presenter" | keywords="A framework load gives you counts..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="9:51.6-10:11.4 (20 s)"]]

**NARRATION:** Because a manual load leaves no evidence.
[[+ step=2]]
A framework load gives you counts, errors and a reconciliation you can show anyone who asks,
[[+ step=3]]
and the same route can be used again for the next building.

[[+ step=4]]
**NARRATION:** Each load step produces a small reconciliation: records sent, records accepted,
[[KT kinetic | id=X03 | text="Load via the framework" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="10:11.4-10:16.4 (5 s)"]]
records rejected with the reason, and a count check in Maximo afterwards.
[[T03 pip | id=X04 | brief="previous visual returns and continues building" | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="10:16.4-10:23.0 (7 s)"]]
Those reconciliations are kept with the project records, so the handover itself has an audit trail.

---

## 8. Maintenance, documents, audit

[[CW chapter_wipe | id=S40 | text="Chapter 8 - Maintenance, docs, audit" | chapter=8 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="10:23.0-10:23.6 (1 s)"]]

[[T04 architecture | id=S41 | text="Ready on day one" | brief="window screen, heading 'Ready on day one': Planned maintenance: From the task standard, first due from commissioning; Documents: Certificates on assets, manuals at system level; eAudit: On before any operational data" | items="Planned maintenance: From the task standard, first due from commissioning; Documents: Certificates on assets, manuals at system level; eAudit: On before any operational data" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="10:23.6-10:45.5 (22 s)"]]

**NARRATION:** Planned maintenance is built per class from the task standard,
[[+ step=2]]
with the version recorded and a criticality code on each.
Statutory and safety-critical tasks are flagged.
[[+ step=3 | text="Planned maintenance"]]
First due dates come from the commissioning dates in drop three,
[[+ step=4]]
so the new block does not open with every task overdue on its first morning.

[[PH photo | id=S42 | text="Maintenance, docs, audit" | photo="Full-bleed: laptop showing an out-of-focus dashboard" | kw="dashboard on laptop blurred; analytics screen" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="10:45.5-11:26.0 (41 s)"]]

**NARRATION:** Every commissioning certificate and test report is attached to its asset, with a controlled document type.
[[+ step=2]]
Bulky manuals are linked at system level instead of being copied onto every asset.
[[+ step=3]]
As a result, finding the commissioning certificate for any damper now takes about a minute.

[[+ step=4]]
**NARRATION:** And before any operational data is created, eAudit is switched on for the key objects
[[+ step=5]]
and attributes, so the building's history is complete from its very first day.
[[+ step=6]]
This is the one moment you can get a perfectly clean audit trail,
[[+ step=7]]
with no gap before it, so do not waste it.

---

## 9. Close

[[CW chapter_wipe | id=S43 | text="Close" | chapter=9 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="11:26.0-11:26.6 (1 s)"]]

[[T08 metric | id=S44 | text="96%" | brief="Counter for the figure spoken in the narration: '96%' (Opening day at the Larch Wing looked rather different from that hard drive full of PDFs.)" | keywords="Every asset had a valid location.; Mandatory fields were at ninety-eight point...; Every safety-critical asset was verified on...; Ninety-six per cent of certificates were..." | illustrative=true | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="11:26.6-11:51.9 (25 s)"]]

**NARRATION:** Opening day at the Larch Wing looked rather different from that hard drive full of PDFs.
[[+ step=2]]
Every asset had a valid location.
Mandatory fields were at ninety-eight point seven per cent.
[[+ step=3]]
Every safety-critical asset was verified on site.
Ninety-six per cent of certificates were linked.
[[+ step=4]]
Every statutory task was active on day one.
And the reconciliation showed no unexplained differences.

[[T04 architecture | id=S45 | text="Three takeaways" | brief="cards screen, heading 'Three takeaways': Contract: Requirements in the contract, early; Score: Every drop scored and returned; Before opening: Verify on site and switch on audit" | items="Contract: Requirements in the contract, early; Score: Every drop scored and returned; Before opening: Verify on site and switch on audit" | pip=Ada | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="11:51.9-12:14.2 (22 s)"]]

**NARRATION:** So
[[+ step=2 | text="Contract"]]
put your asset information requirements in the contract, early.
[[+ step=3 | text="Score"]]
Score every drop and send it back.
And verify on site, and switch on audit,
[[+ step=4 | text="Before opening"]]
before the doors open.
The article on the topic page at scaitechs.com has the full worked example,
[[+ step=5]]
including the requirements table, the scoring query and the guidance summary.
[[KT kinetic | id=X02 | text="Close" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="12:14.2-12:18.3 (4 s)"]]
That completes this run of worked examples in the series.

[[EC end_card | id=S46 | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | brief="End card (house style)" | disclaimer="General information only, not professional advice. Examples are synthetic. SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice." | ai_notice="Ada is an AI-generated presenter. The voice is synthetic." | beats=1.5;3.0;4.5 | motion="end card elements slide in staggered; disclaimer and AI-presenter label" | est="12:18.3-12:43.6 (25 s)"]]

**NARRATION:** Thank you for watching this episode.
[[+ step=2]]
The presenter and voice are AI-generated, and Hollowfern General Hospital, the Larch Wing and Quillfield Build are invented.
[[+ step=3]]
This video is general information only, not professional or legal advice, as at December twenty twenty-six.
[[+ step=4]]
SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice,
[[+ step=5]]
and all companies, people, sites and figures are synthetic.



## Self-check against Visual Standard v3 (generated by j09_validate.py)

| # | Rule (Visual Standard v3, long format) | Required | This file | Result |
|---|---|---|---|---|
| 1 | Narration identical to source (turns, order, words) | 0 differences | 38/38 turns, 0 differences | PASS |
| 2 | Speaker labels use presenter / [FRENCH or SPANISH CHALLENGER] | 0 | 0 legacy labels | PASS |
| 3 | Runtime (long 10 to 14.5 min) | 10:00 to 14:30 | 12:43.6 | PASS |
| 4 | Max seconds with no visual change | <= 12 s | 9.3 s (at 3:21.4) | PASS |
| 5 | Max static seconds in first 30 s | <= 4 s | 3.7 s | PASS |
| 6 | Hook: first visual + spoken line within 5 s | T01 at 0 s, speech < 5 s | T01 at 0.0 s; speech at 0.0 s | PASS |
| 7 | Title slide within 5 to 8 s of start, max 4 s | start <= 8 s, <= 4 s | 0:02.5 1.7 s | PASS |
| 8 | Animated diagrams that build (T04, T05, T10) | >= 4 | 6 | PASS |
| 9 | Animated charts or counters (T08, T09) | >= 3 | 3 | PASS |
| 10 | Photos or B-roll (licence-safe) | >= 6 | 10 | PASS |
| 11 | Code / SQL highlight panels (T12) | >= 2 (technical topics) | 0 (N/A: non-code topic, source has no code/SQL on screen; none invented) | PASS |
| 12 | Comparison tables or matrices (T06, T07) | >= 2 | 2 | PASS |
| 13 | Timeline or process animations (T14) | >= 1 | 2 | PASS |
| 14 | Kinetic typography key points (KT) | >= 6 | 6 | PASS |
| 15 | Picture-in-picture presenter moments | >= 3 | 9 | PASS |
| 16 | Challenger question cards (T15) | >= 2 | 5 | PASS |
| 17 | Distinct layout templates (T01-T15) | >= 8 | 11 (T01, T02, T03, T04, T05, T07, T08, T09, T13, T14, T15) | PASS |
| 18 | Same template twice in a row (chapter wipes ignored) | 0 | 0 | PASS |
| 19 | Largest template share of runtime | < 25% | PH 23.3% | PASS |
| 20 | Visual changes per minute (worst minute) | >= 6 | 10 (average 13) | PASS |
| 21 | Max gap between pattern interrupts | <= 75 s | 63 s | PASS |
| 22 | Every scene on screen at least 1.5 s (no zero-length scenes) | 0 | 0 short | PASS |
| 23 | Kinetic typography scenes max 6 s | 0 | 0 over | PASS |
| 24 | Kinetic typography max 6 words on screen | 0 | 0 over | PASS |
| 25 | Full-bleed photo / B-roll per chapter (close excluded) | every content chapter | 8/8 chapters | PASS |
| 26 | Lint: product names in full, DB names in capitals | clean | clean | PASS |
| 27 | Lint: no retired names or unapproved challenger names | none | none | PASS |

Overall: **PASS** (27/27). Estimated runtime 12:43.6 (145 words a minute plus reading holds; the factory's word timestamps replace these estimates). Scenes: 54. Template share of runtime: PH 23.3%, T04 16.7%, T03 15.2%, T07 7.9%, T13 7.8%, T08 5.2%, T14 4.7%, T05 3.8%, EC 3.3%, T09 3.2%, KT 2.9%, T15 2.6%, T02 1.9%, CW 0.7%, T01 0.3%, TS 0.3%.

### Open points for this file
- Ada slide-narration voice: open decision (Flavio). Ada on camera = HeyGen Antonia, never cloned.
- Challenger names not approved: [FRENCH CHALLENGER] / [SPANISH CHALLENGER], provisional voices Gemini Puck / Leda.
- v3.1 upgrade: 4 of 4 former "Derived from narration" scenes now carry concrete visuals (upgraded_v3.1=yes). Gemini visual-check requests queued earlier were built on v3.0: re-queue for v3.1. The Gemini visual rubric and the Claude frame check still apply before render.

### Peer review P2 (21 Dec 2026)
- Re-validated after peer-review fixes: 27/27 PASS (j09_validate.py, presenter Ada). Changes: narration aligned word for word with the new script version; spoken episode number removed (episode eight) - house rule, no episode numbers in public content; est timings re-stamped; j09_validate.py presenter Ada 27/27 PASS
