---
clearance: public
title: NT24 scene-cue script v3.0 (Visual Standard v3)
source: NT24_Script_v1.0.md (Drive 1XOpia0fZM7JMTG54nrwx9r4KnVdBNDuT), narration unchanged word for word
standard: SCAITECHS Video Visual Standard v3.0 (Google Doc 1BIXWjKjfh6n6vQV9igEocVCNI_J-6vxtkxPTyZ2a8DI)
job: Job Queue D4, day run 21 Dec 2026 (J09 tools)
author: Flavio Negri
date: 2026-12-21
method: "Rule-based cue pre-pass (gen_cues.py + enforce.py), then every scene hand-curated by Claude into concrete visuals (diagrams, flows, code windows with synthetic data, charts, matrices, licence-safe photo briefs). Validated by j09_validate.py. New file; the source script is not changed. The Gemini visual rubric and Claude frame check still apply before render."
review: "Day-run D4 draft for review. Presenter Ada (validator presenter arg Ada). Generic method only: no frame may read as a real contract, client, sector engagement, site or date; all organisations, portfolios, staging tables, column names and figures are synthetic. UK GDPR wording on screen is limited to the script's ICO summary plus 'not legal advice'. Other Academy topics named by title only; no episode numbers on screen."
---

# Contract Mobilisation and Data Gathering for CAFM and EAM: The First 90 Days

**Working code:** NT24 (file reference only; never shown on screen or spoken). **Source format:** R01 (paragraph narration, one SCREEN per chapter with word-for-word anchors).
**Area:** Area 1, CAFM / EAM. **Presenter:** Ada (AI-generated presenter, labelled as AI on screen; on camera HeyGen look, never cloned). **Slide-narration voice:** OPEN DECISION for Flavio (Ada's narration voice is not chosen yet; blind Gemini voice comparison in progress).
**Challengers:** [FRENCH CHALLENGER] (young French man, provisional voice Gemini Puck) and [SPANISH CHALLENGER] (young Spanish woman, provisional voice Gemini Leda). Names not approved. The first challenger follows the source script's placeholder; the two then alternate. Questions are read in the challenger voice with a question card.
**Accent colour:** Area 1 default IBM Maximo blue #1F5FBF (light #5B8FE0) as the neutral CAFM / EAM accent (the script names no product; MRI Evolution green #1B5E3A is not used). Red #C62828 only for statutory-risk highlights. Technology tokens in the profiling chapter: DB2 = blue, ORACLE = red, SQL SERVER = slate #8A99AD. Neutrals: deep navy #0B1726, off-white #F5F7FA, mid grey #6B7785. Fonts Inter / JetBrains Mono. Icons Lucide, 2 px line.
**Format:** long, 16:9 master 1920x1080. Short and reel narration are in NT24_ShortReel_v1.md (same folder); cut plans at the end of this file.

## How to read this file

- Spoken text is unchanged from the source, word for word. `NARRATION` = Ada's voice-over; challenger questions (`QUESTION` in the source) become `[FRENCH CHALLENGER]` or `[SPANISH CHALLENGER]`. A paragraph may continue over several lines where a cue marks the trigger word; it is spoken as one.
- Cues are in double square brackets on their own line and are stripped before TTS (Standard 3.2). A scene cue opens a scene that lasts until the next one; `[[+ step=n | text=...]]` is a build step on the next word, and its `text` is the on-screen label it adds. Keys: `id`, `text` (on-screen text), `brief` (what the frame shows), `items`, `motion`, `beats`, `hold`, `pip`, `slot`, `photo` / `broll`, `kw`, `src`, `sfx`, `illustrative=true`, `est` (estimated time at 145 words a minute plus reading holds, stamped by the validator). Data payloads for charts, matrices and code windows are in the YAML block at the end, keyed by scene id.
- Numbers on counters and charts are only figures spoken in the script or its synthetic example, labelled "illustrative" or "synthetic" on screen. Code windows use synthetic names and values only, and say "confirm for your release" where the script does.
- **Asset policy for every photo and B-roll brief (Standard 3.4):** Pexels, Pixabay or Unsplash only (free licences; credit anyway in the description). Log URL, author, licence and download date in assets/manifest.csv. No logos or trademarks, no identifiable people in endorsing or sensitive contexts, no real client sites or names, no editorial-only images, no AI images that imitate product screens. Every photo moves (Ken Burns or gentle pan).
- Chapter bar on every frame except the title slide, full-frame presenter open and close, and end card. No episode numbers anywhere on screen.

---

## 1. From award to steady state

[[T01 hook_burst | id=S01 | text="Ninety days to steady state" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | sfx=whoosh | broll="Full-bleed B-roll: facilities engineer walking along a plant-room corridor, back view, no logos" | kw="facilities engineer plant room walking; maintenance corridor engineer" | src="Pexels or Pixabay video" | motion="B-roll push-in from frame 1; a day counter flips 0 -> 30 -> 90 as the words punch in; contract icon pops at 2.4 s" | est="0:00.0-0:02.5 (2 s)"]]

**NARRATION:** A contract has been awarded.
[[TS title_slide | id=S02 | text="Contract Mobilisation and Data Gathering for CAFM and EAM" | brief="House-style title slide (made by the factory): series banner, title, subtitle, SCAITECHS logo; no episode number" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | motion="house-style title slide; elements slide in staggered 0.1 s" | hold=1.6 | series="CAFM and EAM operations" | subtitle="The First 90 Days" | est="0:02.5-0:04.1 (2 s)"]]
[[CW chapter_wipe | id=S03 | text="Chapter 1 - From award to steady state" | chapter=1 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="0:04.1-0:04.7 (1 s)"]]
[[T02 presenter | id=S04 | text="From award to steady state" | slot=[ADA ON SCREEN] | layout=split with photo | lower_third="Ada, AI presenter, SCAITECHS Academy + AI-presenter label (4 s)" | photo="Right half: modern office building exterior in morning light, no signage" | kw="office building exterior morning; commercial building facade" | src="Pexels, Pixabay or Unsplash" | motion="Ada split left; on the right a CAFM or EAM system icon fills with five data chips as named: assets, locations, planned maintenance, people, suppliers; a 'commencement date' pin drops" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | est="0:04.7-0:28.3 (24 s)"]]
A service provider, or an in-house team taking work
[[+ step=2 | text="Provider or in-house team"]]
back, must deliver maintenance and facilities services from a
[[+ step=3 | text="Fixed commencement date"]]
fixed service commencement date, with a CAFM
[[+ step=4 | text="A CAFM or EAM system"]]
or EAM system that knows the assets,
[[+ step=5 | text="Assets, locations, planned maintenance"]]
the locations, the planned maintenance,
[[+ step=6 | text="People and suppliers"]]
the people and the suppliers.
[[+ step=7 | text="Award to steady state"]]
The time between award and full steady state is
[[+ step=8 | text="About 90 days"]]
usually about ninety days, sometimes less.

[[T05 migration_path | id=S05 | text="Where this plan sits" | brief="Plan path: 'Before award: first meetings, discovery, feasibility' -> 'Day 0: contract award' -> 'Day 30: service commencement (adjust to your contract)' -> 'About Day 90: full steady state'. Tag 'Generic method: no real contract, organisation or date'." | items="Before award: First meetings, discovery and feasibility; Day 0: Contract award starts the count; Day 30: Service commencement, adjusted to your contract; About Day 90: Full steady state" | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | est="0:28.3-0:54.3 (26 s)"]]

**NARRATION:** This video is a practical plan for those ninety days, with data gathering at its centre.
[[+ step=2 | text="Generic method"]]
It is deliberately generic, and it does not describe any real contract, organisation or date.
We count days from
[[+ step=3 | text="Day 0: contract award"]]
contract award as Day 0, and we show
[[+ step=4 | text="Day 30: adjust to your contract"]]
service commencement as Day 30, which is common but not universal, so adjust every number to your own contract.

[[PH photo | id=S06 | text="Three companion topics" | photo="Full-bleed: empty office lobby in morning light, no signage" | kw="office lobby empty morning; building reception empty" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="0:54.3-1:03.4 (9 s)"]]

**NARRATION:** It complements three other Academy topics: From First Meetings to Feasibility,
[[+ step=2 | text="Feasibility / Master Data and Metadata / Mobilisation Toolkit"]]
Gathering Maximo Master Data and Metadata, and The Mobilisation Toolkit.

---

## 2. Why the first ninety days matter

[[CW chapter_wipe | id=S07 | text="Chapter 2 - Why the first 90 days matter" | chapter=2 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="1:03.4-1:04.0 (1 s)"]]

[[T11 pitfall | id=S08 | text="Pattern 1: register as received" | photo="Full-bleed: laptop with a generic spreadsheet on screen, shallow focus" | kw="spreadsheet on laptop screen; data centre aisle" | src="Pexels, Pixabay or Unsplash" | motion="warning icon shakes once; card flips from red Pitfall to blue Fix; ghost and missing asset icons animate on a schematic floor plan" | brief="Pitfall card 'Asset register accepted as received: loaded, never checked against the buildings' flips to Fix 'Verify on site before it drives planned maintenance'; a ghost asset icon fades from a floor plan while a missing one appears." | est="1:04.0-1:28.0 (24 s)"]]

**NARRATION:** Most of the pain in a maintenance contract can be traced back to mobilisation, and three patterns repeat.
[[+ step=2 | text="Accepted as received"]]
First, the asset register is accepted as received.
[[+ step=3 | text="Never checked against the buildings"]]
The outgoing provider's export is loaded, nobody checks it against the buildings,
[[+ step=4 | text="Ghost assets visited, real ones missed"]]
and for the next three years planned maintenance visits assets that no longer exist
and misses ones that do.

[[T09 chart | id=S09 | text="Pattern 2: maintenance too early" | brief="Column chart of work orders raised per day in Week 1 (illustrative shape, no values): one tall spike on the first day; red tags 'wrong assets', 'wrong frequencies'." | motion="columns grow from baseline; the first-day spike overshoots and wobbles; red tags pop on it" | illustrative=true | est="1:28.0-1:32.9 (5 s)"]]

**NARRATION:** Second,
[[+ step=2 | text="Maintenance too early"]]
planned maintenance is generated before the asset data is trusted.
[[PH photo | id=X01 | text="Engineers stop trusting the system" | photo="Full-bleed: engineer looking at a tablet beside plant equipment, face not shown" | kw="engineer tablet plant equipment; technician tablet" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="1:32.9-1:38.7 (6 s)"]]
Hundreds of work orders appear in the first week, many for the wrong assets
[[T11 pitfall | id=X02 | brief="Pitfall card: certificates 'in a box, an email, a portal that closes on the last day' flips to Fix 'evidence in the system before it is needed'." | motion="warning icon shakes once; card flips from red-tinted Pitfall to area-colour Fix" | text="Pattern 3: compliance assumed" | est="1:38.7-1:57.8 (19 s)"]]
or the wrong frequencies, and engineers stop trusting the system.
Third,
[[+ step=5 | text="Compliance assumed"]]
statutory compliance is assumed rather than evidenced.
Certificates for inspections due in the first months are in a box,
[[+ step=6 | text="A box, an email, a closing portal"]]
an email, or the outgoing provider's portal that closes on the last day of their contract.

[[T15 challenger | id=S10 | text="Are these really software problems?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="1:57.8-2:00.2 (2 s)"]]

**[FRENCH CHALLENGER]:** Are these really software problems?

[[T03 pip | id=S11 | text="Not software: discipline" | main="beside Ada: four question chips build: who asks for which data; by when; how it is checked; who signs it off" | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="2:00.2-2:13.9 (14 s)"]]

**NARRATION:** None of them is a software problem.
All three are mobilisation discipline: who asks for which data,
[[+ step=2 | text="By when, checked how, signed by whom"]]
by when, how it is checked, and who signs it off before it is used.

---

## 3. Four phases, four gates

[[CW chapter_wipe | id=S12 | text="Chapter 3 - Four phases, four gates" | chapter=3 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="2:13.9-2:14.5 (1 s)"]]

[[T14 timeline | id=S13 | text="The ninety days" | brief="Ninety-day line, Day 0 to Day 90: four phase bands build as named: Phase 0 Set-up (Day 0-7) -> Gate A; Phase 1 Gather and baseline (Day 8-30) -> Gate B; Phase 2 Verify and correct (Day 31-60) -> Gate C; Phase 3 Stabilise and hand over (Day 61-90) -> Gate D." | items="Gate A: Requests issued, data terms signed; Gate B: Ready for service commencement; Gate C: Asset register baseline signed; Gate D: Mobilisation closed" | motion="line draws (linear); phase bands fill as named; gate diamonds pop at Day 7, 30, 60 and 90" | est="2:14.5-2:37.6 (23 s)"]]

**NARRATION:** The ninety days fall into four phases, each ending at a gate.
[[+ step=2 | text="Phase 0: Day 0 to 7, set-up"]]
Phase 0, from Day 0 to Day 7, is set-up.
[[+ step=3 | text="Gate A: requests issued, terms signed"]]
It ends at Gate A, when data requests are issued and data terms are signed.
[[+ step=4 | text="Phase 1: Day 8 to 30, gather"]]
Phase 1, from Day 8 to Day 30, is gather and baseline, and it ends at Gate B,
[[T03 pip | id=X17 | text="Gate B: ready for commencement" | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | main="the phase line stays at 75% width; Ada PiP lower right; Gate B and Gate C light as named" | est="2:37.6-2:49.2 (12 s)"]]
service commencement readiness.
[[+ step=6 | text="Phase 2: Day 31 to 60, verify"]]
Phase 2, from Day 31 to Day 60, is verify and correct, and it ends at Gate C, when
[[+ step=7 | text="Gate C: baseline signed"]]
the asset register baseline is signed.
[[PH photo | id=S14 | text="Gate D: mobilisation closed" | photo="Full-bleed: service desk with headsets and monitors, faces not identifiable" | kw="service desk headset office; help desk call centre" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="2:49.2-3:03.3 (14 s)"]]
Phase 3, from Day 61 to Day 90, is stabilise and hand over, and it ends at Gate D,
[[+ step=2 | text="Gate D: mobilisation closed"]]
when mobilisation is closed.

**NARRATION:** The important idea is the minimum viable configuration for commencement.
[[T13 checklist | id=N01 | text="Enough for Day 30" | brief="Day 30 capability checklist ticks as named: take calls; raise reactive work; track statutory inspections that fall due; record what engineers do." | motion="items appear one by one; tick draws on as each is spoken" | est="3:03.3-3:14.0 (11 s)"]]
On Day 30 you need enough in the system to take calls,
[[+ step=4 | text="Reactive work, statutory, engineer records"]]
raise reactive work, track statutory inspections that fall due, and record what engineers do.
[[KT kinetic | id=N02 | text="Not the perfect hierarchy" | motion="words punch in and stack; area-colour underline sweep" | est="3:14.0-3:17.3 (3 s)"]]
You do not need the perfect asset hierarchy.
[[T11 pitfall | id=N03 | text="Why mobilisations slip" | brief="Pitfall card 'Load everything perfectly before commencement' flips to Fix 'Minimum viable configuration on Day 30'." | motion="warning icon shakes once; card flips from red Pitfall to blue Fix" | est="3:17.3-3:23.1 (6 s)"]]
Trying to load everything perfectly before commencement is the most common reason mobilisations slip.

---

## 4. Set-up: roles and data terms

[[CW chapter_wipe | id=S15 | text="Chapter 4 - Set-up: roles and data terms" | chapter=4 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="3:23.1-3:23.7 (1 s)"]]

[[T04 architecture | id=S16 | text="Set-up: roles and data terms" | photo="Full-bleed: small office meeting around a laptop, faces not identifiable" | kw="office meeting laptop; facilities manager laptop" | src="Pexels, Pixabay or Unsplash" | motion="centre node draws; role nodes pop one by one with connectors; RAID log chip expands to Risks, Assumptions, Issues, Dependencies" | brief="Role map: 'Mobilisation lead' in the centre (owns the plan, the gates, the RAID log); six roles around it draw on as named: client contract manager, data lead, system lead, compliance lead, operations lead, outgoing provider contact. Footer: 'Named in writing by Day 3' and 'Weekly board, Week 1 to Week 13, one page'." | est="3:23.7-3:53.5 (30 s)"]]

**NARRATION:** Phase 0 starts with governance.
By Day 3, name seven roles in writing: the mobilisation lead,
[[+ step=2 | text="Plan, gates, RAID log"]]
who owns the plan, the gates and the RAID log of risks,
[[+ step=3 | text="Contract manager, data lead"]]
assumptions, issues and dependencies; the client contract manager; the data lead;
[[+ step=4 | text="System, compliance, operations, outgoing contact"]]
the system lead; the compliance lead; the operations lead; and the outgoing provider contact.
[[+ step=5 | text="Weekly board, Week 1 to 13"]]
Then hold a short weekly mobilisation board from Week 1 to Week 13, with one page of status.

[[T07 comparison | id=S17 | text="Personal data inside asset data" | brief="Two columns: 'Data set' vs 'Personal data inside': room schedules -> occupants; contact lists -> contact names; work order history -> engineer names. Banner: 'Data terms before any data moves'." | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | est="3:53.5-4:07.2 (14 s)"]]

**NARRATION:** Before any data moves, the data terms must be clear,
[[+ step=2 | text="Occupants in room schedules"]]
because asset data usually contains some personal data, such as occupants in room schedules,
[[+ step=3 | text="Contact and engineer names"]]
contact names and engineer names on history records.
[[PH photo | id=X03 | text="Controller-processor contract" | photo="Full-bleed: hands signing a printed agreement with a pen, no legible text" | kw="signing contract pen hands; signature document desk" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="4:07.2-4:13.0 (6 s)"]]
In the UK, the Information Commissioner's Office lists what a controller-processor contract must cover,
[[T13 checklist | id=X04 | brief="Checklist from the Information Commissioner's Office summary as quoted in the script: documented instructions; confidentiality; security measures; sub-processors; deletion or return at the end; audits. Footer: 'Not legal advice: check with the data protection officers involved'." | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | text="What the contract must cover (UK)" | est="4:13.0-4:25.4 (12 s)"]]
including documented instructions, confidentiality, security measures, sub-processors, deletion or return at the end,
and audits.
[[+ step=6 | text="Not legal advice: ask the DPOs"]]
This is not legal advice, so check the position with the data protection officers involved.

[[T14 timeline | id=S18 | text="Phase 0, Days 0 to 7" | brief="Phase 0 strip, Day 0 to Day 7: Day 0 award; Day 1 access requests (accounts, VPN, building passes, system roles); Day 3 roles named; Day 7 Gate A. 'Minimum data per purpose' tag." | items="Seven roles: Named in writing by Day 3; Data terms: Agreed before any data moves; Minimum data: Only what each purpose needs; Access on Day 1: Accounts, VPN, passes and roles" | motion="line draws (linear); milestones pop as named; now marker slides" | est="4:25.4-4:41.5 (16 s)"]]

**NARRATION:** Two more habits save time.
[[+ step=2 | text="Minimum data"]]
Ask for the minimum data needed for each purpose, and
[[+ step=3 | text="Access on Day 1"]]
request accounts, VPN access, building passes and system roles on Day 1,
[[+ step=4 | text="Often longer than Phase 0"]]
because they often take longer than the whole of Phase 0.

---

## 5. The data request list

[[CW chapter_wipe | id=S19 | text="Chapter 5 - The data request list" | chapter=5 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="4:41.5-4:42.1 (1 s)"]]

[[PH photo | id=S20 | text="One request per data area" | photo="Full-bleed: row of binders and folders on an office shelf, no legible labels" | kw="binders shelf office; document folders shelf" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="4:42.1-4:53.2 (11 s)"]]

**NARRATION:** Issue one structured data request per data area, each with an owner on the receiving side,
[[+ step=2 | text="Owner, format, due date, definition of complete"]]
a format, a due date and a definition of complete.
[[T06 matrix | id=N04 | text="The data request list: 14 areas" | brief="Request matrix: 14 rows build as named (locations, asset register, classification and attributes, planned maintenance schedules, statutory inspection register, open work orders, work order history, contract scope and service levels, people, supply chain, spare parts, documents, access and site rules, existing integrations); columns Owner (receiving side), Format, Due, Definition of complete. Data in the YAML block." | motion="grid builds row by row in quick stagger; the statutory row highlights red; due-day cells fill where the script gives them" | est="4:53.2-5:12.3 (19 s)"]]
The standard list has fourteen areas: locations, the asset register,
[[+ step=4 | text="Classification, PM schedules, statutory register"]]
asset classification and attributes, planned maintenance schedules, the statutory inspection register,
[[+ step=5 | text="Open work, history, scope and service levels"]]
open work orders, work order history, contract scope and service levels,
[[+ step=6 | text="People, supply chain, parts, documents, access"]]
people, the supply chain, spare parts, documents, access and site rules,
and existing integrations.

[[T12 code | id=S21 | text="A specific request" | brief="Split frame: left a greyed vague request 'Send us the asset register'; right an editor panel with the specific request: one row per maintainable asset, 18 named columns (synthetic header), your template, due Day 10, assets decommissioned in the last 12 months flagged. Spec in the YAML block." | illustrative=true | motion="vague card greys out; editor panel slides in; the 18-column header types in; due-date and decommissioned lines highlight" | est="5:12.3-5:35.4 (23 s)"]]

**NARRATION:** The request must be specific.
Ask for the asset register, and you will get whatever is easiest to export.
[[+ step=2 | text="One row per asset, 18 named columns"]]
Ask for one row per maintainable asset, with eighteen named columns,
[[+ step=3 | text="Your template, due Day 10"]]
in your template, by Day 10, including assets decommissioned in the last twelve months marked as such,
[[+ step=4 | text="Something you can profile"]]
and you will get something you can profile.

[[T14 timeline | id=S22 | text="Fourteen data areas, two rules" | brief="Request timeline: Day 7 statutory inspection register (items due in 90 days) first, pulsing red; Day 10 asset register; Day 28 open work orders, rehearsal extract; handover day: open work orders, real extract." | items="Specific requests: Columns, template, due date, definition of complete; Compliance first: Items due in ninety days, by Day 7; Open work twice: Once to rehearse, once for real" | motion="line draws (linear); milestones pop as named; now marker slides" | est="5:35.4-5:57.4 (22 s)"]]

**NARRATION:** Two rules make the list work.
The compliance register for items due in the first ninety days
[[+ step=2 | text="Compliance first: Day 7"]]
comes before everything else, due on Day 7, because that is the risk that cannot wait.
And
[[+ step=3 | text="Open work twice: Day 28 and handover"]]
open work orders are requested twice: once on Day 28 for rehearsal, and once for real at handover.

---

## 6. Profile on arrival

[[CW chapter_wipe | id=S23 | text="Chapter 6 - Profile on arrival" | chapter=6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="5:57.4-5:58.0 (1 s)"]]

[[PH photo | id=S24 | text="Do not load it because it arrived" | photo="Full-bleed: cardboard boxes arriving on a loading dock, no logos" | kw="loading dock boxes; delivery boxes warehouse" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="5:58.0-6:05.8 (8 s)"]]

**NARRATION:** Do not load a file because it arrived.
Load it into a staging area first and profile it.
[[T04 architecture | id=N05 | text="What a staging area is" | brief="Flow diagram: received file -> staging tables (data exactly as received + load timestamp + source file name, in any database you have) -> profiling queries -> quality gate -> live CAFM or EAM system." | motion="file icon drops in; staging table draws with two extra columns glowing; arrows animate through profiling and the gate to the live system" | est="6:05.8-6:18.2 (12 s)"]]
A staging area is simply a set of tables, in any database you have,
[[+ step=3 | text="Load timestamp, source file name"]]
that hold the data exactly as received, with a load timestamp
and a source file name.

[[T12 code | id=S25 | text="Five profiling questions" | brief="Editor panel: five read-only profiling queries on synthetic staging tables (completeness with NULL and empty string, duplicates, orphans, values outside agreed lists, statutory items due in 90 days); date-arithmetic tabs DB2 / ORACLE / SQL SERVER on the last query. Code in the YAML block." | items="Completeness: Mandatory columns counted for NULL and empty; Duplicates and orphans: Repeated references and unknown locations; Empty strings: ORACLE stores them as NULL; DB2 and SQL SERVER do not; Keep the trend: Same queries on every file version" | illustrative=true | pip=Ada | motion="editor panel slides in; each query types in as its question is spoken; dialect tabs flip on the date line" | est="6:18.2-6:53.0 (35 s)"]]

**NARRATION:** The profiling questions are always the same.
How many rows are there, and how many are
[[+ step=2 | text="Completeness"]]
complete for each mandatory column?
[[+ step=3 | text="Duplicates and orphans"]]
How many duplicate references, and how many orphans, meaning assets pointing at locations that do not exist?
[[+ step=4 | text="Outside the agreed lists"]]
How many values fall outside the agreed lists, such as asset classes?
[[+ step=5 | text="Statutory due in 90 days"]]
And how many statutory inspections are due in the next ninety days?
[[+ step=6 | text="Read-only, on DB2, ORACLE, SQL SERVER"]]
Simple read-only queries answer each one, and they run on DB2,
[[+ step=7 | text="Only the date arithmetic changes"]]
ORACLE and SQL SERVER with only the date arithmetic changing.

[[T07 comparison | id=S26 | text="Counting missing values" | brief="Two columns: 'ORACLE' (empty string stored as NULL: testing for '' is redundant but harmless) vs 'DB2 and SQL SERVER' (empty string and NULL differ: count both). ORACLE in red, DB2 in blue, SQL SERVER in slate." | motion="columns slide in; rows reveal as named; the 'count both' cell highlights" | est="6:53.0-7:11.2 (18 s)"]]

**NARRATION:** One detail matters when you count missing values.
[[+ step=2 | text="ORACLE: '' stored as NULL"]]
On ORACLE, an empty string is stored as NULL, so testing for an empty string is redundant but harmless.
[[+ step=3 | text="DB2, SQL SERVER: count both"]]
On DB2 and SQL SERVER, empty strings and NULLs are different, and both must be counted.
[[T09 chart | id=N06 | text="Keep the trend" | brief="Line chart of completeness by file version from the synthetic example in chapter 11: version 1 = 88%, version 3 = 96% (version 2 not given, shown as a dashed segment); caption 'same queries, every version'." | illustrative=true | motion="axis draws; points drop in as named; dashed segment joins them; caption types in" | est="7:11.2-7:21.9 (11 s)"]]
Run the same queries on every new version of a file,
[[+ step=5 | text="Your best evidence of improvement"]]
and keep the results, because the trend is your best evidence that quality is improving.

---

## 7. The gate and the Day 30 minimum

[[CW chapter_wipe | id=S27 | text="Chapter 7 - The gate and Day 30 minimum" | chapter=7 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="7:21.9-7:22.5 (1 s)"]]

[[T08 metric | id=S28 | text="Example quality gate, Day 30 load" | brief="Counter tiles for the example thresholds in the script: '>= 95% complete' (mandatory columns); '< 2% orphans, each listed'." | items="Quality gate: Thresholds agreed per data area before loading; Never relaxed: Statutory items need last-done evidence; Minimum assets: Statutory, critical and open-work assets first; Workarounds: Manual steps for missing integrations, documented" | motion="counters tick up with ease-out; labels slide in; a 'set your own numbers' tag fades in" | illustrative=true | sfx=tick | est="7:22.5-7:35.7 (13 s)"]]

**NARRATION:** For each data area,
[[+ step=2 | text="Agree a quality gate per data area"]]
agree a simple quality gate before loading into the live system.
[[+ step=3 | text=">= 95% complete"]]
As an example, for the Day 30 load: mandatory columns at least ninety-five per cent complete,
[[T13 checklist | id=X19 | text="The rest of the gate" | brief="Checklist continues: no unexplained duplicates; orphans under two per cent and listed; values outside agreed lists mapped or listed; statutory items due in 90 days backed by last-done evidence (padlocked: never relaxed); Day 60 thresholds tighten." | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | est="7:35.7-7:54.4 (19 s)"]]
no unexplained duplicates, orphans under two per cent and each one listed,
[[+ step=5 | text="Mapped or listed; statutory evidence"]]
values outside the agreed lists mapped or listed, and every statutory item due in ninety days backed by last-done evidence.
[[+ step=6 | text="Day 60: thresholds tighten"]]
For the Day 60 baseline the thresholds tighten.
Set your own numbers, but
[[PH photo | id=X05 | text="The statutory line is never relaxed" | photo="Full-bleed: padlock on a plant-room cabinet, close-up" | kw="padlock cabinet close up; locked plant room" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="7:54.4-7:59.3 (5 s)"]]
the statutory line is the only one that should never be relaxed.

[[T04 architecture | id=S29 | text="Minimum viable configuration, Day 30" | brief="Layered diagram builds bottom-up: Sites, buildings, floors (+ spaces for the help desk) -> Assets: statutory, critical, open work (full register greyed 'later') -> Statutory and mandatory schedules due in 90 days -> Priorities and response times -> Engineers and subcontractors -> All open work at handover." | illustrative=true | motion="layers stack bottom-up as named; the greyed 'full register' block slides aside; a Day 30 flag lands on top" | est="7:59.3-8:29.1 (30 s)"]]

**NARRATION:** The minimum viable configuration for Day 30 is then clear.
[[+ step=2 | text="Sites, buildings, floors, spaces"]]
Load sites, buildings and floors, plus spaces where the help desk needs them.
[[+ step=3 | text="Statutory, critical, open-work assets"]]
Load every asset with statutory inspections, every critical asset and every asset with open work,
[[+ step=4 | text="Statutory schedules due in 90 days"]]
but not yet the full register.
Load the statutory and mandatory schedules due in the first ninety days,
[[+ step=5 | text="Priorities, engineers, all open work"]]
the priorities and response times, all engineers and subcontractors, and all open work at handover.
[[KT kinetic | id=X16 | text="Manual workarounds, documented" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="8:29.1-8:31.6 (2 s)"]]
Missing integrations get documented manual workarounds.

---

## 8. Gate B and the open work handover

[[CW chapter_wipe | id=S30 | text="Chapter 8 - Gate B and open work" | chapter=8 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="8:31.6-8:32.2 (1 s)"]]

[[T14 timeline | id=S31 | text="Gate B, Day 27 or 28" | brief="Handover timeline: Day 28 rehearsal with a test extract -> last day of the outgoing service: raising stops -> real extract loaded -> reconciliation by count and by reference (loaded / closed by agreement / exception) -> Day 31 published to the client." | items="Rehearse on Day 28: Test extract before the real handover; Reconcile by reference: Loaded, closed by agreement, or an exception; Contingency: Named owner and a removal date" | motion="line draws (linear); milestones pop as named; now marker slides" | est="8:32.2-9:00.3 (28 s)"]]

**NARRATION:** Rehearse the open work load on Day 28 with a test extract.
[[+ step=2 | text="Real extract after the last day"]]
Then load the real extract after the outgoing provider stops raising work on the last day of their service.
[[+ step=3 | text="Reconcile by reference"]]
Reconcile by count and by reference: every open work order in the outgoing list is either loaded,
[[+ step=4 | text="Published to the client on Day 31"]]
closed by agreement, or listed as an exception, and the reconciliation is published to the client on Day 31.

[[T13 checklist | id=S32 | text="Gate B, Day 27 or 28" | brief="Yes / no checklist, evidence-based: help desk can log a call against every building with the right priorities and clocks; statutory items due in 90 days in the system with last-done evidence; every engineer and subcontractor can receive work; open work load rehearsed; manual workarounds documented and staffed." | motion="items appear one by one; a yes/no toggle flips to yes on each; progress ring fills" | est="9:00.3-9:09.0 (9 s)"]]

**NARRATION:** Gate B is a short meeting on Day 27 or 28 with a yes
[[+ step=2 | text="Yes or no, on evidence"]]
or no decision, based on evidence.
[[PH photo | id=X06 | text="Can the help desk log every building?" | photo="Full-bleed: help desk operator with a headset at a desk, face not identifiable" | kw="help desk headset operator; call centre agent desk" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="9:09.0-9:15.6 (7 s)"]]
Can the help desk log a call against every building, with the right priorities and clocks?
[[T13 checklist | id=X07 | brief="Gate B checklist returns: items 2 to 5 tick as named" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | est="9:15.6-9:28.0 (12 s)"]]
Are all statutory items due in the first ninety days in the system, with last-done evidence?
[[+ step=5 | text="Engineers reachable; load rehearsed"]]
Can every engineer and subcontractor receive work?
Has the open work load been rehearsed?
[[KT kinetic | id=X15 | text="Workarounds documented and staffed?" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="9:28.0-9:30.9 (3 s)"]]
Are the manual workarounds documented and staffed?

[[T15 challenger | id=S33 | text="What if one answer is no on Day 28?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="9:30.9-9:35.9 (5 s)"]]

**[SPANISH CHALLENGER]:** What if one of those answers is no on Day 28?

[[T03 pip | id=S34 | text="A no with a plan is a decision" | main="beside Ada: contingency card builds: 'temporary spreadsheet for one building' / 'owner: a named person' / 'removal date'" | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="9:35.9-9:49.5 (14 s)"]]

**NARRATION:** Then the gate records a contingency, such as a temporary spreadsheet for one building,
[[+ step=2 | text="Named owner, removal date"]]
owned by a named person, with a removal date.
A no with a plan is still a decision.

---

## 9. Verify and correct

[[CW chapter_wipe | id=S35 | text="Chapter 9 - Verify and correct" | chapter=9 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="9:49.5-9:50.1 (1 s)"]]

[[T05 migration_path | id=S36 | text="Phase 2, Days 31 to 60" | brief="Verification flow: 'Received register: what someone believed' -> 'Survey: what is actually there' -> 'Delta file' -> staging -> profiling -> gate. Building cards sort by risk: critical plant and statutory first, low-risk offices last." | items="Survey by risk: Critical plant and statutory items first; Same gate: Survey deltas go through staging and profiling; Stagger schedules: Avoid hundreds of work orders on one day; Gate C: Client signs the baseline register" | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | est="9:50.1-10:18.7 (29 s)"]]

**NARRATION:** Phase 2 runs from Day 31 to Day 60.
[[+ step=2 | text="Believed vs actually there"]]
The received asset register describes what someone believed was there, and a verification survey checks what is actually there.
[[+ step=3 | text="Building by building"]]
Plan surveys building by building,
[[+ step=4 | text="Survey by risk"]]
prioritised by risk, so buildings with critical plant and statutory items come first and low-risk offices last.
[[+ step=5 | text="Delta file"]]
Surveys produce a delta file that goes through
[[+ step=6 | text="Same gate"]]
the same staging, profiling and gate as any other file.

[[T09 chart | id=S37 | text="Avoid the first Monday spike" | brief="Two small column charts (illustrative shapes, no values): 'All schedules start on one date' = one tall Monday spike; 'Staggered start dates' = an even spread. Tags: 'only surveyed buildings', 'frequencies checked against the contract', 'task library licence covers the new provider'." | motion="left chart spikes; right chart columns redistribute evenly; tags pop as named" | illustrative=true | est="10:18.7-10:42.2 (24 s)"]]

**NARRATION:** From Day 45, extend planned maintenance from the statutory minimum to the full schedule,
[[+ step=2 | text="Only surveyed buildings"]]
but only for buildings whose survey is complete.
[[+ step=3 | text="Frequencies against the contract"]]
Check frequencies against the contract, and if a licensed task library is used,
[[+ step=4 | text="Task library licence covers you"]]
make sure the licence covers the new provider.
[[+ step=5 | text="The first Monday spike"]]
Avoid the first Monday spike: if every schedule starts on the same date,
[[KT kinetic | id=X14 | text="Stagger the start dates" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="10:42.2-10:47.6 (5 s)"]]
hundreds of work orders appear on one day, so stagger the start dates.

[[PH photo | id=S38 | text="Day 60: baseline signed" | photo="Full-bleed: hand signing a printed register with a pen, no legible text" | kw="signing document pen; signature paper desk" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="10:47.6-11:00.0 (12 s)"]]

**NARRATION:** On Day 60, the client signs the asset register for surveyed buildings as the baseline.
[[+ step=2 | text="The reference for scope, cost, compliance"]]
That signature is the reference for every later discussion about scope, cost and compliance.

---

## 10. Stabilise and hand over

[[CW chapter_wipe | id=S39 | text="Chapter 10 - Stabilise and hand over" | chapter=10 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="11:00.0-11:00.6 (1 s)"]]

[[T08 metric | id=S40 | text="What stable means (example targets)" | brief="Counter tiles for the example targets in the script: '100% statutory inspections on time'; '> 90% calls logged against an asset or location'; tiles without numbers: 'PM from the baseline register', 'reactive work within response times', 'monthly report from the system, no rework'." | items="What stable means: Compliance on time, reports from the system; Gate D: Formal close and handover pack; Risk weeks: Week 2 and Week 4 need your best people" | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | illustrative=true | sfx=tick | est="11:00.6-11:26.7 (26 s)"]]

**NARRATION:** Phase 3 runs from Day 61 to Day 90, and it needs a clear idea of stable.
[[+ step=2 | text="Example targets by Day 90"]]
Example targets by Day 90 are
[[+ step=3 | text="100% statutory on time"]]
statutory inspections completed on time at one hundred per cent,
[[+ step=4 | text="PM from the baseline register"]]
planned maintenance generated from the baseline register for all surveyed buildings,
[[+ step=5 | text="> 90% calls against an asset or location"]]
reactive work within the agreed response times, more than ninety per cent of calls logged against an asset
[[PH photo | id=X08 | text="The monthly report, straight from the system" | photo="Full-bleed: printed monthly report with charts on a desk beside a laptop, no legible text" | kw="printed report charts desk; business report laptop" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="11:26.7-11:34.5 (8 s)"]]
or location rather than a general entry, and the monthly contract report produced from the system without manual rework.

[[T13 checklist | id=S41 | text="Gate D handover pack" | brief="Handover pack checklist ticks as named: RAID log with every open item; data quality history; baseline register; manual workarounds; integration plan; lessons note. Then 'lessons session while memories are fresh'." | motion="pack folder opens; items drop in one by one with ticks; progress ring fills" | est="11:34.5-11:55.6 (21 s)"]]

**NARRATION:** Then close mobilisation formally at Gate D.
Hand the steady-state contract team the RAID log with every open item,
[[+ step=2 | text="Quality history, register, workarounds"]]
the data quality history, the baseline register, the list of manual workarounds,
[[+ step=3 | text="Integration plan, lessons note"]]
the integration plan and a short lessons note.
Run the lessons session while people still remember what took longest,
[[KT kinetic | id=X13 | text="Lessons while memories are fresh" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="11:55.6-11:59.3 (4 s)"]]
which data arrived late and which assumptions were wrong.

[[T14 timeline | id=S42 | text="Two weeks carry the risk" | brief="Week strip, Week 1 to Week 13: Week 2 ('compliance gaps first visible') and Week 4 ('commencement decision') glow red; an 'experienced people here' marker drops on both." | illustrative=true | motion="week strip draws; Week 2 and Week 4 pulse red as named; markers drop in" | est="11:59.3-12:12.2 (13 s)"]]

**NARRATION:** Two weeks carry most of the risk: Week 2, when compliance gaps first become visible,
[[+ step=2 | text="Week 4: the commencement decision"]]
and Week 4, when the commencement decision is taken.
Put your most experienced people there.

---

## 11. A synthetic mobilisation

[[CW chapter_wipe | id=S43 | text="Chapter 11 - A synthetic mobilisation" | chapter=11 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="12:12.2-12:12.8 (1 s)"]]

[[T08 metric | id=S44 | text="Westerley, first profile (synthetic)" | brief="Counter tiles from the synthetic example tick in turn: 46 buildings; 11,480 rows (arrived Day 9); 88% complete; 212 duplicate rows; 640 orphan assets; 1,134 statutory items due in 90 days; 61 with no last-done evidence (red). Tag 'Invented provider and portfolio'." | items="First profile: 88 per cent complete, 640 orphans; Top risk: 61 statutory items without evidence; Day 90: Full compliance, 14 owned exceptions" | motion="tiles count up one by one; the 61 tile turns red and pulses" | illustrative=true | sfx=tick | est="12:12.8-12:40.5 (28 s)"]]

**NARRATION:** Here is a synthetic example.
[[+ step=2 | text="46 buildings, invented portfolio"]]
Westerley Facilities Partners, an invented provider, is mobilising a service for an invented portfolio of 46 buildings,
[[+ step=3 | text="11,480 rows on Day 9"]]
starting on Day 30.
The asset register arrives on Day 9 with 11,480 rows.
First profiling finds
[[+ step=4 | text="88% complete, 212 duplicates, 640 orphans"]]
88 per cent completeness, 212 duplicate rows, 640 orphan assets,
[[+ step=5 | text="1,134 statutory items due"]]
and 1,134 statutory items due in ninety days, of
which
[[+ step=6 | text="61 without evidence"]]
61 have no last-done evidence.

[[T10 risk_heatmap | id=S45 | text="Those 61 go straight to the mobilisation..." | brief="Likelihood-impact grid (qualitative placement, labelled illustrative): '61 statutory items without evidence' top right, pulsing; '640 orphan assets' middle; '212 duplicate rows' lower; arrow to 'mobilisation board: top risk'." | illustrative=true | motion="5x5 likelihood-impact grid fades in; risk dots drop in one by one; top risks pulse; labels slide in" | est="12:40.5-12:45.8 (5 s)"]]

**NARRATION:** Those 61 go straight to the mobilisation board as the top risk.
[[PH photo | id=X09 | text="44 certificates found, 17 inspected early" | photo="Full-bleed: inspection tag on a fire extinguisher being checked, hands only" | kw="inspection tag fire extinguisher; safety inspection tag" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | tag="Synthetic example" | est="12:45.8-12:53.3 (7 s)"]]
The client compliance team finds certificates for 44, and the remaining 17 are inspected early, as a precaution.
[[T09 chart | id=X10 | brief="Line from version 1 (88%) to version 3 (96%, Day 24, passes the gate); then a stacked bar of survey results: confirmed 79%, corrected 13%, not found 3%, unrecorded 5%. Data in the YAML block." | motion="line draws from v1 to v3 with a gate tick at 96%; stacked bar grows segment by segment as named" | text="Register quality and survey results" | illustrative=true | est="12:53.3-13:14.4 (21 s)"]]
Version three of the register, on Day 24, passes the gate at 96 per cent completeness.

[[+ step=4 | text="Survey: 79% confirmed, 13% corrected"]]
**NARRATION:** Surveys confirm 79 per cent of assets as recorded, correct 13 per cent,
[[+ step=5 | text="3% not found, 5% unrecorded"]]
cannot find three per cent and find five per cent unrecorded.
[[+ step=6 | text="Day 90: 100% statutory compliance"]]
By Day 90 statutory compliance is one hundred per cent,
[[KT kinetic | id=X12 | text="Gate D: 14 owned exceptions" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="13:14.4-13:19.3 (5 s)"]]
and Gate D closes with 14 open exceptions, each with an owner.

---

## 12. Close

[[CW chapter_wipe | id=S46 | text="Close" | chapter=12 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="13:19.3-13:19.9 (1 s)"]]

[[T13 checklist | id=S47 | text="Three things to remember" | brief="cards screen, heading 'Three things to remember': Compliance first: Evidence before any other data; Minimum for Day 30: Viable, not perfect; Sign and close: Baseline signed, mobilisation closed" | items="Compliance first: Evidence before any other data; Minimum for Day 30: Viable, not perfect; Sign and close: Baseline signed, mobilisation closed" | motion="takeaway cards appear one by one; tick draws on each; progress ring fills" | est="13:19.9-13:41.8 (22 s)"]]

**NARRATION:** To sum up, plan the ninety days as four phases with four gates: set-up, gather, verify and stabilise.
[[+ step=2 | text="Compliance first"]]
Put statutory and mandatory compliance first, with evidence, before any other data.
[[+ step=3 | text="Profile in staging, keep results"]]
Profile every file in staging before it reaches the live system, and keep the results.
[[+ step=4 | text="Day 30: minimum viable"]]
Go live on Day 30 with a
[[T03 pip | id=X18 | text="Viable, not perfect" | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | main="takeaway cards continue beside Ada: verify assets on site; baseline signed; mobilisation closed" | est="13:41.8-13:54.3 (12 s)"]]
minimum viable configuration, not a perfect one.
[[+ step=6 | text="Verify on site before full PM"]]
Verify assets on site before you switch on the full planned maintenance schedule.
And
[[+ step=7 | text="Sign and close"]]
get the baseline register signed, then close mobilisation formally.

[[T04 architecture | id=S48 | text="Topic page" | brief="Card map: scaitechs.com topic page in the centre; four cards build as named: data request list, profiling queries, week-by-week plan, checklist. Then the AI-presenter label." | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="13:54.3-14:12.9 (19 s)"]]

**NARRATION:** The full article on the topic page at scaitechs.com has the data request list,
[[+ step=2 | text="Queries, week-by-week plan, checklist"]]
the profiling queries, the week-by-week plan and the checklist.

**NARRATION:** The presenter and voice in this video are AI-generated.
[[+ step=3 | text="Generic method, synthetic figures"]]
This is a generic method and general information only, not legal
[[EC end_card | id=X11 | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | motion="end card elements slide in staggered; disclaimer and AI-presenter label" | brief="End card (house style): scaitechs.com topic page link, subscribe, related topic tiles (From First Meetings to Feasibility; Gathering Maximo Master Data and Metadata; The Mobilisation Toolkit)" | disclaimer="Generic method and general information only, not legal, contractual or professional advice. Every organisation and figure is synthetic. SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice." | ai_notice="Ada is an AI-generated presenter. The voice is synthetic." | est="14:12.9-14:17.8 (5 s)"]]
or contractual advice, and every organisation and figure in it is synthetic.

## Data payloads (YAML, keyed by scene id)

```yaml
data:
  N04:   # T06 data request list (S20 step 3); areas from the script, due days only where the script gives them
    columns: ["Owner (receiving side)", "Format", "Due", "Definition of complete"]
    rows:
      - {row: "Locations"}
      - {row: "Asset register", Due: "Day 10", "Definition of complete": "one row per maintainable asset, 18 named columns, your template"}
      - {row: "Asset classification and attributes"}
      - {row: "Planned maintenance schedules"}
      - {row: "Statutory inspection register", Due: "Day 7 (items due in 90 days)", highlight: red}
      - {row: "Open work orders", Due: "Day 28 (rehearsal) and handover (real)"}
      - {row: "Work order history"}
      - {row: "Contract scope and service levels"}
      - {row: "People"}
      - {row: "Supply chain"}
      - {row: "Spare parts"}
      - {row: "Documents"}
      - {row: "Access and site rules"}
      - {row: "Existing integrations"}
    note: "empty cells are filled per contract; no values invented"
  S21:   # T12 request spec; synthetic column names (the script says 18 named columns, not which)
    language: text
    code: |
      Request: asset register        Due: Day 10        Template: AssetRegister_v1 (yours)
      Grain:   one row per maintainable asset
      Include: assets decommissioned in the last 12 months, marked as such
      Columns (18):
        asset_ref, description, site_ref, building_ref, floor_ref, location_ref,
        asset_class, asset_type, manufacturer, model, serial_no, install_date,
        criticality, status, statutory_flag, last_service_date, maintainer, decommissioned_date
    highlight_order: [1, 3, 5]
  S25:   # T12 profiling queries on synthetic staging tables, read-only
    language: sql
    code: |
      -- 1. rows and completeness (count NULL and empty string)
      SELECT COUNT(*) AS total_rows,
             SUM(CASE WHEN asset_class IS NULL OR asset_class = '' THEN 1 ELSE 0 END) AS missing_class
        FROM stg_asset;
      -- 2. duplicate references
      SELECT asset_ref, COUNT(*) AS n FROM stg_asset GROUP BY asset_ref HAVING COUNT(*) > 1;
      -- 3. orphans: assets pointing at locations that do not exist
      SELECT COUNT(*) AS orphans
        FROM stg_asset a
       WHERE NOT EXISTS (SELECT 1 FROM stg_location l WHERE l.location_ref = a.location_ref);
      -- 4. values outside the agreed lists
      SELECT a.asset_class, COUNT(*) AS n
        FROM stg_asset a LEFT JOIN ref_asset_class r ON r.code = a.asset_class
       WHERE r.code IS NULL GROUP BY a.asset_class;
      -- 5. statutory inspections due in the next 90 days (DB2 shown)
      SELECT COUNT(*) AS due_90 FROM stg_statutory s
       WHERE s.next_due < CURRENT DATE + 90 DAYS;
    dialect_tabs:
      DB2: "WHERE s.next_due < CURRENT DATE + 90 DAYS"
      ORACLE: "WHERE s.next_due < TRUNC(SYSDATE) + 90"
      SQL SERVER: "WHERE s.next_due < DATEADD(day, 90, CAST(GETDATE() AS date))"
    note: "On ORACLE the test asset_class = '' is redundant but harmless (empty string is stored as NULL)"
  N06:   # T09 line (S26 step 4), from the synthetic example
    title: "Completeness by file version (synthetic)"
    points: [{version: 1, value: 88}, {version: 3, value: 96, note: "Day 24, passes the gate"}]
    unit: "%"
  S28:   # T08 example thresholds, from the script
    counters:
      - {label: "Mandatory columns complete (example)", value: ">= 95", unit: "%"}
      - {label: "Orphans, each listed (example)", value: "< 2", unit: "%"}
  S40:   # T08 example targets, from the script
    counters:
      - {label: "Statutory inspections on time", value: "100", unit: "%"}
      - {label: "Calls logged against an asset or location", value: "> 90", unit: "%"}
  S44:   # T08 counters, from the synthetic example
    counters:
      - {label: "Buildings (invented portfolio)", value: 46}
      - {label: "Rows on Day 9", value: "11,480"}
      - {label: "Completeness", value: 88, unit: "%"}
      - {label: "Duplicate rows", value: 212}
      - {label: "Orphan assets", value: 640}
      - {label: "Statutory items due in 90 days", value: "1,134"}
      - {label: "No last-done evidence", value: 61, colour: red}
  S45:   # T10 qualitative placement, labelled illustrative
    risks:
      - {label: "61 statutory items without evidence", x: 5, y: 4, pulse: true}
      - {label: "640 orphan assets", x: 3, y: 3}
      - {label: "212 duplicate rows", x: 2, y: 3}
    follow_up: "client finds certificates for 44; 17 inspected early"
  X10:   # T09, from the synthetic example
    line: [{version: 1, value: 88}, {version: 3, value: 96}]
    stacked_bar:
      title: "Survey results (synthetic)"
      segments: [{label: Confirmed, value: 79}, {label: Corrected, value: 13}, {label: "Not found", value: 3}, {label: Unrecorded, value: 5}]
    footer: "Day 90: statutory compliance 100%; Gate D with 14 open exceptions, each with an owner"
```

## Short (2 to 3 min) and reel (40 to 60 s) cut plans from this scene plan

- **Short**, target 2:30, Ada: S01 hook / S04 Ada split / S08 pattern 1 pitfall flip / S13 ninety-day phase line / N04 data request list (statutory row) / N05 staging flow / S25 profiling queries / S29 Day 30 layered diagram / S31 handover timeline / S38 baseline signed photo / end card X11. Templates T01, T02, T11, T14, T06, T04, T12, PH: 7 distinct templates plus photo; narration from NT24_ShortReel_v1.md (SHORT).
- **Reel**, target 50 s, 9:16, Ada on screen most of the time: T02 Ada with the hook "Do not load a file just because it arrived." / S22 request timeline (Day 7 statutory first) / N05 staging flow (vertical) / KT "Viable, not perfect" / S38 Day 60 signed photo strip / end card with the full-video link. Narration from NT24_ShortReel_v1.md (REEL).

## Self-check against Visual Standard v3 (generated by j09_validate.py)

| # | Rule (Visual Standard v3, long format) | Required | This file | Result |
|---|---|---|---|---|
| 1 | Narration identical to source (turns, order, words) | 0 differences | 36/36 turns, 0 differences | PASS |
| 2 | Speaker labels use presenter / [FRENCH or SPANISH CHALLENGER] | 0 | 0 legacy labels | PASS |
| 3 | Runtime (long 10 to 14.5 min) | 10:00 to 14:30 | 14:17.8 | PASS |
| 4 | Max seconds with no visual change | <= 12 s | 8.3 s (at 7:40.7) | PASS |
| 5 | Max static seconds in first 30 s | <= 4 s | 1.6 s | PASS |
| 6 | Hook: first visual + spoken line within 5 s | T01 at 0 s, speech < 5 s | T01 at 0.0 s; speech at 0.0 s | PASS |
| 7 | Title slide within 5 to 8 s of start, max 4 s | start <= 8 s, <= 4 s | 0:02.5 1.6 s | PASS |
| 8 | Animated diagrams that build (T04, T05, T10) | >= 4 | 7 | PASS |
| 9 | Animated charts or counters (T08, T09) | >= 3 | 7 | PASS |
| 10 | Photos or B-roll (licence-safe) | >= 6 | 15 | PASS |
| 11 | Code / SQL highlight panels (T12) | >= 2 | 2 | PASS |
| 12 | Comparison tables or matrices (T06, T07) | >= 2 | 3 | PASS |
| 13 | Timeline or process animations (T14) | >= 1 | 5 | PASS |
| 14 | Kinetic typography key points (KT) | >= 6 | 6 | PASS |
| 15 | Picture-in-picture presenter moments | >= 3 | 5 | PASS |
| 16 | Challenger question cards (T15) | >= 2 | 2 | PASS |
| 17 | Distinct layout templates (T01-T15) | >= 8 | 15 (T01, T02, T03, T04, T05, T06, T07, T08, T09, T10, T11, T12, T13, T14, T15) | PASS |
| 18 | Same template twice in a row (chapter wipes ignored) | 0 | 0 | PASS |
| 19 | Largest template share of runtime | < 25% | T13 12.3% | PASS |
| 20 | Visual changes per minute (worst minute) | >= 6 | 10 (average 14) | PASS |
| 21 | Max gap between pattern interrupts | <= 75 s | 64 s | PASS |
| 22 | Every scene on screen at least 1.5 s (no zero-length scenes) | 0 | 0 short | PASS |
| 23 | Kinetic typography scenes max 6 s | 0 | 0 over | PASS |
| 24 | Kinetic typography max 6 words on screen | 0 | 0 over | PASS |
| 25 | Full-bleed photo / B-roll per chapter (close excluded) | every content chapter | 11/11 chapters | PASS |
| 26 | Lint: product names in full, DB names in capitals | clean | clean | PASS |
| 27 | Lint: no retired names or unapproved challenger names | none | none | PASS |

Overall: **PASS**. Estimated runtime 14:17.8 (145 words a minute plus reading holds; the factory's word timestamps replace these estimates). Scenes: 73. Template share of runtime: T13 12.3%, T14 11.9%, PH 10.8%, T04 10.6%, T08 7.8%, T09 7.0%, T12 6.8%, T05 6.4%, T03 6.0%, T11 5.7%, T07 3.7%, KT 2.7%, T02 2.7%, T06 2.2%, T15 0.9%, CW 0.8%, EC 0.6%, T10 0.6%, T01 0.3%, TS 0.2%.

### Notes on the self-check
- **Spoken hook:** the first spoken line is the script's own ("A contract has been awarded."), which works as a cold open; the visual hook (day counter 0 -> 30 -> 90) starts at frame 1.
- **Runtime:** 14:17.8 by the 145 words-a-minute model, inside the 14:30 cap (script WORDS 2015).
- **Code panels:** two (the specific asset register request with a synthetic 18-column header, and five profiling queries on synthetic staging tables with DB2 / ORACLE / SQL SERVER date tabs). The script does not name the 18 columns, so the header is a synthetic example and is labelled as such.
- **Accent colour:** the script is product-neutral; Maximo blue is used as the Area 1 default. Open point for Flavio if a neutral CAFM / EAM accent is preferred.
- **Ada voice:** still an open decision; nothing in this file depends on it.

