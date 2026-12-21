---
peer_review: PeerReview_EVO_Ep02_v1.0 (21 Dec 2026, Team account peer-review worker P1): v2.1 supersedes v2.0; changes listed in the peer-review file; scene plan v3.2 supersedes EVO_Ep02_SceneCues_v3.1.md
clearance: public
title: EVO_Ep02 scene-cue script v3.2 (Visual Standard v3)
source: EVO_Ep02_Script_v2.1.md (Drive folder PeerReview_Ada_AI92_EVO_v1), narration identical word for word (validated)
standard: SCAITECHS Video Visual Standard v3.0 (Google Doc 1BIXWjKjfh6n6vQV9igEocVCNI_J-6vxtkxPTyZ2a8DI)
job: J09, 20 Dec 2026; v3.1 upgrade 21 Dec 2026 (day-run worker D5)
upgrade: "v3.1 replaces every scene marked Derived from narration with a concrete visual (diagram, comparison, payload table, code or config window, timeline, checklist) built only from facts in the source script; upgraded scenes carry upgraded_v3.1=yes. Narration unchanged word for word. v3.0 is kept unchanged."
method: "Automated cue pre-pass (Claude, rule-based on the catalogue trigger column, Standard 3.2 'auto-cueing'), validated by j09_validate.py. Stored as a new version; the source script is not changed. The Gemini visual rubric and Claude frame check still apply before render."
---

# Building a Location Hierarchy in MRI Evolution That Lasts

**Episode:** EVO_Ep02. **Source format:** v2 (NARRATION / ADA / CHALLENGER lines with ON SCREEN briefs).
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

## 0. Title and series banner

[[T01 hook_burst | id=S01 | text="Two lists behind everything" | beats=0.8;1.6;2.4;3.2;4.0 | sfx=whoosh | broll="Full-bleed B-roll: construction site with crane at dusk, no logos" | kw="construction site crane; building handover" | src="Pexels or Pixabay video" | motion="full-bleed B-roll with Ken Burns from frame 1; kinetic headline punches in word by word; icon pop" | est="0:00.0-0:02.9 (3 s)"]]

**NARRATION:** M R I Evolution Deep Dives.
[[TS title_slide | id=S02 | text="Building a Location Hierarchy in MRI Evolution That Lasts" | brief="House-style title slide in MRI dark green. Series banner: 'MRI Evolution Deep Dives'. Title: 'Building a Location Hierarchy in MRI Evolution That Lasts'. Board in the London room shows the SCAITECHS logo and the topic title." | beats=1.2;2.4 | motion="house-style title slide; elements slide in staggered 0.1 s" | est="0:02.9-0:05.0 (2 s)"]]
Today: building a location hierarchy
[[KT kinetic | id=S03 | text="MRI Evolution that lasts" | beats=1.0 | motion="words punch in and stack; area-colour underline sweep" | est="0:05.0-0:07.8 (3 s)"]]
in M R I Evolution that lasts.

---

## 1. Two lists behind everything

[[CW chapter_wipe | id=S04 | text="Chapter 1 - Two lists behind everything" | chapter=1 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="0:07.8-0:08.4 (1 s)"]]

[[T02 presenter | id=S05 | text="I'm Ada, an AI-generated presenter." | slot=[ADA ON SCREEN] | layout=split with photo | staging="Ada standing close to her desk, tablet in hand; camera zooms from full body to close-up; AI presenter label in the corner." | lower_third="Ada, AI presenter, SCAITECHS Academy + AI-presenter label (4 s)" | photo="Right half: abstract network of lights, slow drift" | kw="abstract network lights; circuit board macro" | src="Pexels, Pixabay or Unsplash" | keywords="Almost everything a CAFM platform...; Today is about the first list." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="0:08.4-0:21.3 (13 s)"]]

**ADA:** I'm Ada, an AI-generated presenter.
[[+ step=2]]
Almost everything a CAF M platform does depends on
[[+ step=3]]
two lists: where things are,
[[+ step=4]]
and what things there are.
[[+ step=5]]
Today is about the first list.

[[T04 architecture | id=S06 | text="A tree diagram grows from one site..." | brief="A tree diagram grows from one site node; reactive calls, PPM tasks, SLA clocks, certificates, sensors and reports attach to its branches." | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="0:21.3-0:24.1 (3 s)"]]

**NARRATION:** Reactive calls are logged against locations.
[[PH photo | id=X01 | text="Two lists behind everything" | photo="Full-bleed: plant room pipes, valves and gauges, slow pan" | kw="plant room pipes and valves; HVAC plant room" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="0:24.1-0:27.9 (4 s)"]]
Planned maintenance attaches to assets that sit in locations.
[[T04 architecture | id=X02 | brief="previous visual returns and continues building" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="0:27.9-0:39.0 (11 s)"]]
Costs, certificates, sensor readings, room bookings
[[+ step=4]]
and client reports all group by the same structure.
[[+ step=5]]
If the hierarchy is wrong, every report carries the same quiet error.

[[T15 challenger | id=S07 | text="Can't we fix the reports later, in the dashboard layer?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="0:39.0-0:43.6 (5 s)"]]

**[SPANISH CHALLENGER]:** Can't we fix the reports later, in the dashboard layer?

[[T02 presenter | id=S08 | text="You can hide the error in..." | slot=[ADA ON SCREEN] | layout=full frame | keywords="You can't fix it there.; A hierarchy that lasts matches how..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="0:43.6-0:57.2 (14 s)"]]

**ADA:** You can hide the error in a dashboard.
You can't fix it there.
[[+ step=2]]
A hierarchy that lasts matches how people describe the estate, uses one coding standard, and has rules for change.

---

## 2. How MRI Evolution models the estate

[[CW chapter_wipe | id=S09 | text="Chapter 2 - How MRI Evolution models the estate" | chapter=2 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="0:57.2-0:57.8 (1 s)"]]

[[T13 checklist | id=S10 | text="Animated structure: Site → Building → Floor..." | brief="Animated structure: Site → Building → Floor → Location. Side panel lists related attributes: Areas, Location Types, Space Function, Location Status, Group Locations, Mobile Location. Source line: 'MRI Evolution online user guide, accessed 20 December 2026.'" | items="MRI Evolution online user guide, accessed 20 December 2026." | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | est="0:57.8-1:32.1 (34 s)"]]

**NARRATION:** M R I's public user guide describes the building blocks.
Buildings are connected back to sites.
[[+ step=2]]
A building can be a whole building, or a smaller area such as a wing,
[[+ step=3]]
and it carries the code, the name, the address and the postcode.

[[+ step=4]]
**NARRATION:** Buildings can have floors, which must be created in advance.
[[+ step=5]]
And every location is connected to a building, with a location number,
[[+ step=6]]
a description, a floor and a location type.
Adding a location type makes a location bookable.

[[T04 architecture | id=S11 | text="Buildings must be associated with Contracts to be usable for Task logging." | brief="Highlight card on Building: 'Buildings must be associated with Contracts to be usable for Task logging.'" | items="Buildings must be associated with Contracts to be usable for Task logging." | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="1:32.1-1:34.6 (2 s)"]]

**NARRATION:** One detail matters a lot.
[[PH photo | id=X03 | text="How MRI Evolution models the estate" | photo="Full-bleed: abstract network of lights, slow drift" | kw="abstract network lights; circuit board macro" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="1:34.6-1:40.8 (6 s)"]]
The guide says buildings must be associated with contracts to be usable for task logging.
[[T04 architecture | id=X04 | brief="previous visual returns and continues building" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="1:40.8-1:45.0 (4 s)"]]
So the building is the anchor of the whole structure.

[[T05 migration_path | id=S12 | text="Design with the product's structure" | brief="A crossed-out generic room tree beside the MRI Evolution structure; label 'Design with the product's structure'." | items="Design with the product's structure" | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | est="1:45.0-2:10.6 (26 s)"]]

**NARRATION:** Notice what the guide doesn't describe: a deep parent and child tree of rooms inside a building.
[[+ step=2]]
Instead it offers floors, areas, location types, space functions and group locations for combined rooms.
[[+ step=3]]
Design with the structure the product gives you, not a generic tree drawn on a whiteboard.
[[+ step=4]]
Extra levels above site, such as regions, are to confirm for your release.

---

## 3. Design from the questions people ask

[[CW chapter_wipe | id=S13 | text="Chapter 3 - Design from the questions people ask" | chapter=3 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="2:10.6-2:11.2 (1 s)"]]

[[T13 checklist | id=S14 | text="Second floor ladies' toilets, Science Block" | brief="Speech bubbles from callers: 'Second floor ladies' toilets, Science Block', 'The car park barrier', 'The plant room on the roof'." | items="Second floor ladies' toilets, Science Block; The car park barrier; The plant room on the roof" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="2:11.2-2:25.9 (15 s)"]]

**NARRATION:** Before drawing anything, collect evidence.
Listen to how callers describe places.
[[+ step=2 | text="The car park barrier"]]
List the reports managers actually use and how they group.
[[+ step=3 | text="The plant room on the roof"]]
Ask engineers how they find a room when they arrive.

[[T08 metric | id=X20 | text="3 tests" | brief="Counter for the figure spoken here: '3 tests' (Then apply three tests to every proposed level.)" | illustrative=true | sfx=tick | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | hold=1.6 | est="2:25.9-2:27.5 (2 s)"]]
[[T14 timeline | id=S15 | text="Logging: will anyone choose it?" | brief="Three test cards: 'Logging: will anyone choose it?', 'Reporting: will anyone group by it?', 'Ownership: will anyone keep it right?'." | items="Logging: will anyone choose it?; Reporting: will anyone group by it?; Ownership: will anyone keep it right?" | motion="line draws (linear); milestones pop as named; now marker slides" | hold=1.5 | est="2:27.5-2:37.3 (10 s)"]]

**NARRATION:** Then apply three tests to every proposed level.
Will a caller or operator ever choose it when logging work?
[[PH photo | id=X05 | text="Design from the questions people ask" | photo="Full-bleed: laptop showing an out-of-focus dashboard" | kw="dashboard on laptop blurred; analytics screen" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="2:37.3-2:43.9 (7 s)"]]
Will anyone group reports by it?
And is there a named person who'll keep it accurate?
[[T14 timeline | id=X06 | brief="previous visual returns and continues building" | motion="line draws (linear); milestones pop as named; now marker slides" | est="2:43.9-2:48.9 (5 s)"]]
If the answer is no, make it an attribute, not a level.

[[T15 challenger | id=S16 | text="So a retail estate and a campus get different hierarchies?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="2:48.9-2:53.4 (5 s)"]]

**[FRENCH CHALLENGER]:** So a retail estate and a campus get different hierarchies?

[[T03 pip | id=S17 | text="Yes." | main="answer keywords build beside the presenter" | keywords="A store estate that reports at...; A campus needs floors and rooms..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="2:53.4-3:08.3 (15 s)"]]

**NARRATION:** Yes.
A store estate that reports at store level may need just a few key locations per building:
[[+ step=2]]
sales floor, stockroom, plant and roof.
A campus needs floors and rooms, because that's how callers speak.

---

## 4. One coding standard

[[CW chapter_wipe | id=S18 | text="Chapter 4 - One coding standard" | chapter=4 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="3:08.3-3:08.9 (1 s)"]]

[[T12 code | id=S19 | text="Coding standard table builds row by row..." | brief="Coding standard table builds row by row: Site `NMC`; Building `NMC-B02`; External `NMC-X01`; Floor `GF`, `01`, `RF`; Location `01.014`; Plant `RF.P01`; Riser `02.R03`." | illustrative=true | motion="editor-style panel slides in; code types in; key lines highlight in sequence" | est="3:08.9-3:37.0 (28 s)"]]

**NARRATION:** The single most valuable artefact in a hierarchy project is a one-page coding standard,
[[+ step=2]]
agreed before any data is loaded.
Here's a synthetic example.
Three letters for the site.
[[+ step=3]]
The site code plus B and two digits for each building.
An X series for external areas.
[[+ step=4]]
A controlled floor list.
[[+ step=5]]
Then location numbers built from floor and sequence, with P for plant rooms and R for risers.

[[T08 metric | id=X22 | text="3 rules" | brief="Counter for the figure spoken here: '3 rules' (Three rules make it last.)" | illustrative=true | sfx=tick | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | hold=1.6 | est="3:37.0-3:38.6 (2 s)"]]
[[T13 checklist | id=S20 | text="Codes carry no meaning that can change" | brief="Three rules in large type: 'Codes carry no meaning that can change', 'Fixed width so they sort', 'Names for humans, codes for joins'." | items="Codes carry no meaning that can change; Fixed width so they sort; Names for humans, codes for joins" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="3:38.6-3:49.2 (11 s)"]]

**NARRATION:** Three rules make it last.
[[+ step=2 | text="Fixed width so they sort"]]
Codes never carry meaning that can change, so no contract, client or department inside a code.
[[PH photo | id=X07 | text="One coding standard" | photo="Full-bleed: clipboard with a blank inspection checklist on a plant-room surface" | kw="clipboard inspection checklist; building inspection" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="3:49.2-3:56.2 (7 s)"]]
Codes are fixed width, so they sort correctly.
And names are for humans, codes are for joins.
[[T13 checklist | id=X08 | brief="previous visual returns and continues building" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | est="3:56.2-3:59.1 (3 s)"]]
Never key a report on a name.

[[T14 timeline | id=S21 | text="Ground" | brief="Four labels collide: 'Ground', 'GF', 'Level 0', '00'. They merge into one: 'GF Ground Floor'." | items="Ground; GF; Level 0; 00; GF Ground Floor" | motion="line draws (linear); milestones pop as named; now marker slides" | hold=1.5 | est="3:59.1-4:18.0 (19 s)"]]

**NARRATION:** Load the floor list first.
[[+ step=2 | text="GF"]]
Ground, G F, level zero and double zero in the same register are the commonest cause of duplicate locations.
[[+ step=3 | text="Level 0"]]
In one synthetic college, floor reports showed four ground floors per campus, loaded from three old spreadsheets.
[[KT kinetic | id=X17 | text="One coding standard" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="4:18.0-4:21.7 (4 s)"]]
A controlled list and a validation rule fixed it.

---

## 5. A worked campus

[[CW chapter_wipe | id=S22 | text="Chapter 5 - A worked campus" | chapter=5 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="4:21.7-4:22.3 (1 s)"]]

[[T12 code | id=S23 | text="Synthetic campus tree: `NMC` Northmere College Main..." | brief="Synthetic campus tree: `NMC` Northmere College Main Campus; `NMC-B01` Library; `NMC-B02` Science Block with floors GF, 01, 02, RF; locations 02.007 WC Female 2, 01.014 Laboratory 14, RF.P01 Roof Plant Room 1; `NMC-X01` External Grounds with EX.002 Main Gate and Barrier." | illustrative=true | motion="editor-style panel slides in; code types in; key lines highlight in sequence" | est="4:22.3-4:45.9 (24 s)"]]

**NARRATION:** Here's how the standard turns a caller's words into a record, on a synthetic campus.
[[+ step=2]]
A caller says the ladies' toilets on the second floor of the Science Block are flooding.
[[+ step=3]]
The operator picks the Science Block, floor two, location type W C.
[[+ step=4]]
One match: zero two, zero zero seven, W C Female 2.
No ambiguity.

[[PH photo | id=S24 | text="A worked campus" | photo="Full-bleed: university campus buildings at dusk, no signage" | kw="university campus buildings; empty lecture hall" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="4:45.9-5:02.4 (17 s)"]]

**NARRATION:** Another caller says the car park barrier is stuck.
[[+ step=2]]
Because external areas are modelled as an external building with their own locations,
[[+ step=3]]
the operator finds Main Gate and Barrier in seconds, and the cost lands in the right place.

[[T15 challenger | id=S25 | text="Why describe it as 'WC Female 2' and not by who uses..." | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="5:02.4-5:08.2 (6 s)"]]

**[SPANISH CHALLENGER]:** Why describe it as "WC Female 2" and not by who uses it?

[[T03 pip | id=S26 | text="Because descriptions start with the function, then..." | main="answer keywords build beside the presenter" | keywords="People's names and client names go...; Function plus identifier stays true until..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="5:08.2-5:16.1 (8 s)"]]

**NARRATION:** Because descriptions start with the function, then an identifier.
People's names and client names go stale within months.
[[KT kinetic | id=X16 | text="A worked campus" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="5:16.1-5:19.8 (4 s)"]]
Function plus identifier stays true until the room changes.

---

## 6. Special cases

[[CW chapter_wipe | id=S27 | text="Chapter 6 - Special cases" | chapter=6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="5:19.8-5:20.4 (1 s)"]]

[[PH photo | id=S28 | text="Grid of special-case cards: External areas, Roofs..." | brief="Grid of special-case cards: External areas, Roofs and plant rooms, Risers, Wings, Combined rooms, Vans, Multi-tenant buildings, Temporary buildings." | tag="Synthetic example" | photo="Full-bleed: small office meeting around a laptop, faces not identifiable" | kw="office meeting laptop; facilities manager laptop" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="5:20.4-5:57.6 (37 s)"]]

**NARRATION:** A few cases need a rule of their own.
External areas become one external building per site.
[[+ step=2]]
Plant rooms and roofs are locations, because they hold many assets and much of the P P M.
[[+ step=3]]
Risers are locations on the floor of access.

[[+ step=4]]
**NARRATION:** A wing with its own entrance, address or meter becomes a building;
[[+ step=5]]
the guide allows a building to be a wing, so use that deliberately.
[[+ step=6]]
Combined rooms use group locations, not duplicates.
[[+ step=7]]
A work van can be a mobile location, to confirm for your release.
[[T04 architecture | id=S29 | text="Tenancy is an attribute" | brief="Upgraded v3.1 (built from the script facts): location hierarchy that stays fixed while a tenancy attribute card swaps tenants" | nodes="Site (synthetic); Building: Main Office (permanent location); Floor 1; Floor 2; Attribute card on Floor 2: Tenancy = Tenant A Ltd (fictional)" | edges="Site -> Building: Main Office -> Floor 1; Building: Main Office -> Floor 2; Floor 2 ... Attribute card (dotted link)" | highlight="on 'Tenants change' the attribute value flips from Tenant A Ltd to Tenant B Ltd (fictional) while the hierarchy nodes do not move; on 'the building doesn't' the Building node glows" | illustrative="Synthetic building, fictional tenants" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | upgraded_v3.1=yes | est="5:57.6-6:03.4 (6 s)"]]
And in a multi-tenant building, tenancy is an attribute.
Tenants change; the building doesn't.

[[PH photo | id=S30 | text="A leisure trust: new pool hall added as rooms inside the main..." | brief="Synthetic scenario card: 'A leisure trust: new pool hall added as rooms inside the main centre. Then it got its own address and meter.'" | items="A leisure trust: new pool hall added as rooms inside the main centre. Then it got its own address and meter." | tag="Synthetic example" | photo="Full-bleed: laptop showing an out-of-focus dashboard" | kw="dashboard on laptop blurred; analytics screen" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="6:03.4-6:36.5 (33 s)"]]

**NARRATION:** In one synthetic example, a leisure trust added a new pool hall as rooms inside its main centre.
[[+ step=2]]
A year later the pool hall had its own entrance,
[[+ step=3]]
its own address and its own energy meter, and nobody could report its costs separately.
[[+ step=4]]
If a space has its own entrance, address or meter, model it as a building from the start.
[[+ step=5]]
Temporary buildings get a clear suffix and a planned end state, so they can move to history cleanly.

---

## 7. Designing for change

[[CW chapter_wipe | id=S31 | text="Chapter 7 - Designing for change" | chapter=7 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="6:36.5-6:37.1 (1 s)"]]

[[T02 presenter | id=S32 | text="Estates change." | slot=[ADA ON SCREEN] | layout=full frame | staging="Ada seated at the meeting table; board with logo and topic title in focus behind her." | keywords="They're bought, sold, split, merged and...; A hierarchy that lasts has a..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="6:37.1-6:46.2 (9 s)"]]

**ADA:** Estates change.
They're bought, sold, split, merged and refurbished.
[[+ step=2]]
A hierarchy that lasts has a written rule for each of those.

[[T07 comparison | id=S33 | text="Change rules table: Acquisition, Disposal, Temporary closure..." | brief="Change rules table: Acquisition, Disposal, Temporary closure, Split, Merge, Renumbering; each with a one-line rule. Building states shown as badges: Active, Suspended, History." | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | est="6:46.2-7:06.4 (20 s)"]]

**NARRATION:** Code acquisitions to your standard, never to the seller's.
[[+ step=2]]
Move disposed buildings to history; never delete them, or their past tasks lose their home.
[[+ step=3]]
Suspend buildings that close temporarily, and check that P P Ms stop issuing.
[[+ step=4]]
Map old room numbers to new ones before a refurbishment opens.

[[PH photo | id=S34 | text="A regional facilities provider: client contract used as the top level. One..." | brief="Synthetic scenario card: 'A regional facilities provider: client contract used as the top level. One re-tender split it in two.'" | items="A regional facilities provider: client contract used as the top level. One re-tender split it in two." | tag="Synthetic example" | photo="Full-bleed: empty hospital corridor, soft light, no people, no signage" | kw="empty hospital corridor; hospital plant room" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="7:06.4-7:32.1 (26 s)"]]

**NARRATION:** Above all, separate the physical from the commercial.
[[+ step=2]]
In one synthetic example, a facilities provider used the client contract as the top level.
[[+ step=3]]
When that contract was re-tendered and split, dozens of sites had to be restructured,
[[+ step=4]]
and historic reports broke at the boundary.
Keep contracts as associations and segregation settings.
[[+ step=5]]
Never make something that can be re-tendered a structural level.

[[T15 challenger | id=S35 | text="And when one building becomes two?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="7:32.1-7:35.0 (3 s)"]]

**[FRENCH CHALLENGER]:** And when one building becomes two?

[[T03 pip | id=S36 | text="Keep the original code for the larger..." | main="answer keywords build beside the presenter" | keywords="Move its locations and assets, check...; Then warn report owners to expect..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="7:35.0-7:53.6 (19 s)"]]

**NARRATION:** Keep the original code for the larger part and create a new building for the new part.
[[+ step=2]]
Move its locations and assets, check their P P Ms,
[[+ step=3]]
associate it with the contract so tasks can be logged,
and write it in the change log.
[[KT kinetic | id=X15 | text="Designing for change" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="7:53.6-7:57.3 (4 s)"]]
Then warn report owners to expect a step change.

---

## 8. Owners and monthly checks

[[CW chapter_wipe | id=S37 | text="Chapter 8 - Owners and monthly checks" | chapter=8 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="7:57.3-7:57.9 (1 s)"]]

[[T07 comparison | id=S38 | text="Ownership table: Hierarchy owner, Data owners per..." | brief="Ownership table: Hierarchy owner, Data owners per region or contract, Helpdesk lead, Engineers. A change log panel with columns date, object, old, new, reason, approver." | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | est="7:57.9-8:21.9 (24 s)"]]

**NARRATION:** A hierarchy needs owners.
The CAF M administrator owns the standard and approves structural changes.
[[+ step=2]]
Data owners verify their part of the estate.
The helpdesk lead reports places callers can't find.
[[+ step=3]]
Engineers report missing rooms from site.
[[+ step=4]]
And every change goes in a log, because it's the only way to explain a step in a report a
[[PH photo | id=X09 | text="Owners and monthly checks" | photo="Full-bleed: empty hospital corridor, soft light, no people, no signage" | kw="empty hospital corridor; hospital plant room" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | hold=0.8 | est="8:21.9-8:23.5 (2 s)"]]
year later.

[[T12 code | id=S39 | text="Illustrative staging extract, not the MRI Evolution schema" | brief="Code panel, labelled 'Illustrative staging extract, not the MRI Evolution schema': duplicate location numbers within a building; floor codes outside the list; active locations in inactive buildings." | items="Illustrative staging extract, not the MRI Evolution schema" | illustrative=true | motion="editor-style panel slides in; code types in; key lines highlight in sequence" | est="8:23.5-8:29.7 (6 s)"]]

**NARRATION:** Then run a few checks every month on an export.
Locations with no floor.
[[KT kinetic | id=X13 | text="Owners and monthly checks" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="8:29.7-8:34.2 (5 s)"]]
Duplicate location numbers within a building.
Floor codes outside the list.
[[T12 code | id=X14 | brief="previous visual returns and continues building" | motion="editor-style panel slides in; code types in; key lines highlight in sequence" | est="8:34.2-8:48.3 (14 s)"]]
Active locations in buildings that are no longer active.
Buildings with no locations at all.
[[+ step=4]]
And tasks logged only at building level where a room exists, which tells you operators can't find the room.

---

## 9. The hierarchy checklist

[[CW chapter_wipe | id=S40 | text="Chapter 9 - The hierarchy checklist" | chapter=9 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="8:48.3-8:48.9 (1 s)"]]

[[T02 presenter | id=S41 | text="Let's bring it together." | slot=[ADA ON SCREEN] | layout=full frame | staging="Ada at the table, tablet raised, presenting the list; slides return full screen after two lines." | keywords="Here's the checklist we'd want signed..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="8:48.9-8:55.9 (7 s)"]]

**ADA:** Let's bring it together.
Here's the checklist we'd want signed before the first location is loaded.

[[T13 checklist | id=S42 | text="Checklist" | brief="Checklist ticks one by one; chapter bar shows 'Checklist'." | items="Checklist" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | est="8:55.9-9:00.5 (5 s)"]]

**NARRATION:** Evidence collected on how callers and reports describe the estate.
[[T08 metric | id=X18 | text="3 tests" | brief="Counter for the figure spoken here: '3 tests' (Levels chosen with the three tests. Coding standard agreed.)" | illustrative=true | sfx=tick | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="9:00.5-9:04.2 (4 s)"]]
Levels chosen with the three tests.
Coding standard agreed.
[[T13 checklist | id=X19 | brief="previous visual returns and continues building" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | est="9:04.2-9:11.2 (7 s)"]]
Floor list loaded first.
Descriptions aligned with location types.
Postcodes validated on buildings.
Buildings associated with contracts.
[[PH photo | id=X10 | text="The hierarchy checklist" | photo="Full-bleed: HVAC unit maintenance, hands and tools only" | kw="HVAC maintenance hands tools; facility maintenance" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="9:11.2-9:17.4 (6 s)"]]
Rules written for every kind of change.
Owners named, change log running, monthly checks scheduled.

[[T15 challenger | id=S43 | text="If I only fix one thing this month?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="9:17.4-9:21.2 (4 s)"]]

**[SPANISH CHALLENGER]:** If I only fix one thing this month?

[[T02 presenter | id=S44 | text="Fix the floor list." | slot=[ADA ON SCREEN] | layout=full frame | keywords="It's small, it's cheap, and it..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="9:21.2-9:28.6 (7 s)"]]

**ADA:** Fix the floor list.
It's small, it's cheap, and it removes the commonest source of duplicate locations.

---

## 10. Close and end card

[[CW chapter_wipe | id=S45 | text="Close" | chapter=10 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="9:28.6-9:29.2 (1 s)"]]

[[T13 checklist | id=S46 | text="Design from how people speak" | brief="Summary slide with three takeaways: 'Design from how people speak', 'One coding standard, codes for joins', 'Rules for change, never delete'." | items="Design from how people speak; One coding standard, codes for joins; Rules for change, never delete" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="9:29.2-9:45.6 (16 s)"]]

**NARRATION:** Design from how people describe the estate.
One coding standard, with codes for joins and names for humans.
[[+ step=2 | text="One coding standard, codes for joins"]]
Rules for change, and never delete history.
The full article, with the coding standard, the worked campus
[[KT kinetic | id=X11 | text="Close" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="9:45.6-9:49.7 (4 s)"]]
and the monthly checks, is on the Sky Tecks website.
[[T13 checklist | id=X12 | brief="previous visual returns and continues building" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | est="9:49.7-9:55.9 (6 s)"]]
Next in the series: an asset register you can trust in M R I Evolution.

[[EC end_card | id=S47 | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | brief="End card: 'Flavio Negri, Director and Chief Architect, SCAITECHS LTD', info@scaitechs.com, UK landline, pointers to the next video (An Asset Register You Can Trust in MRI Evolution) and the full article on the website. Disclaimer: 'Indicative information only. Examples are synthetic. Validate with MRI Software documentation and your own testing. SCAITECHS LTD accepts no responsibility for errors or for decisions based on this content. MRI Evolution is a product of MRI Software; SCAITECHS LTD is independent.' AI presenter notice: 'Ada is an AI-generated presenter. The voice is synthetic.'" | disclaimer="General information only, not professional advice. Examples are synthetic. SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice. SCAITECHS LTD is not affiliated with MRI Software." | ai_notice="Ada is an AI-generated presenter. The voice is synthetic." | beats=1.5;3.0;4.5 | motion="end card elements slide in staggered; disclaimer and AI-presenter label" | est="9:55.9-10:07.5 (12 s)"]]

**NARRATION:** Thanks for watching.
The presenter and voice in this video are AI-generated.
[[+ step=2]]
Examples are synthetic; always validate with M R I Software's documentation and your own testing.



## Self-check against Visual Standard v3 (generated by j09_validate.py)

| # | Rule (Visual Standard v3, long format) | Required | This file | Result |
|---|---|---|---|---|
| 1 | Narration identical to source (turns, order, words) | 0 differences | 36/36 turns, 0 differences | PASS |
| 2 | Speaker labels use presenter / [FRENCH or SPANISH CHALLENGER] | 0 | 0 legacy labels | PASS |
| 3 | Runtime (long 10 to 14.5 min) | 10:00 to 14:30 | 10:07.5 | PASS |
| 4 | Max seconds with no visual change | <= 12 s | 9.8 s (at 2:27.5) | PASS |
| 5 | Max static seconds in first 30 s | <= 4 s | 3.7 s | PASS |
| 6 | Hook: first visual + spoken line within 5 s | T01 at 0 s, speech < 5 s | T01 at 0.0 s; speech at 0.0 s | PASS |
| 7 | Title slide within 5 to 8 s of start, max 4 s | start <= 8 s, <= 4 s | 0:02.9 2.1 s | PASS |
| 8 | Animated diagrams that build (T04, T05, T10) | >= 4 | 6 | PASS |
| 9 | Animated charts or counters (T08, T09) | >= 3 | 3 | PASS |
| 10 | Photos or B-roll (licence-safe) | >= 6 | 12 | PASS |
| 11 | Code / SQL highlight panels (T12) | >= 2 | 4 | PASS |
| 12 | Comparison tables or matrices (T06, T07) | >= 2 | 2 | PASS |
| 13 | Timeline or process animations (T14) | >= 1 | 3 | PASS |
| 14 | Kinetic typography key points (KT) | >= 6 | 6 | PASS |
| 15 | Picture-in-picture presenter moments | >= 3 | 3 | PASS |
| 16 | Challenger question cards (T15) | >= 2 | 5 | PASS |
| 17 | Distinct layout templates (T01-T15) | >= 8 | 11 (T01, T02, T03, T04, T05, T07, T08, T12, T13, T14, T15) | PASS |
| 18 | Same template twice in a row (chapter wipes ignored) | 0 | 0 | PASS |
| 19 | Largest template share of runtime | < 25% | PH 23.7% | PASS |
| 20 | Visual changes per minute (worst minute) | >= 6 | 11 (average 13) | PASS |
| 21 | Max gap between pattern interrupts | <= 75 s | 43 s | PASS |
| 22 | Every scene on screen at least 1.5 s (no zero-length scenes) | 0 | 0 short | PASS |
| 23 | Kinetic typography scenes max 6 s | 0 | 0 over | PASS |
| 24 | Kinetic typography max 6 words on screen | 0 | 0 over | PASS |
| 25 | Full-bleed photo / B-roll per chapter (close excluded) | every content chapter | 9/9 chapters | PASS |
| 26 | Lint: product names in full, DB names in capitals | clean | clean | PASS |
| 27 | Lint: no retired names or unapproved challenger names | none | none | PASS |

Overall: **PASS** (27/27). Estimated runtime 10:07.9 (145 words a minute plus reading holds; the factory's word timestamps replace these estimates). Scenes: 68. Template share of runtime: PH 23.7%, T13 15.9%, T12 11.8%, T02 8.2%, T07 7.3%, T03 6.8%, T14 5.5%, T04 4.4%, T05 4.2%, KT 3.7%, T15 3.5%, EC 1.9%, T08 1.1%, CW 1.0%, T01 0.5%, TS 0.4%.

### Open points for this file
- Ada slide-narration voice: open decision (Flavio). Ada on camera = HeyGen Antonia, never cloned.
- Challenger names not approved: [FRENCH CHALLENGER] / [SPANISH CHALLENGER], provisional voices Gemini Puck / Leda.
- v3.1 upgrade: 1 of 1 former "Derived from narration" scenes now carry concrete visuals (upgraded_v3.1=yes). Gemini visual-check requests queued earlier were built on v3.0: re-queue for v3.1. The Gemini visual rubric and the Claude frame check still apply before render.
