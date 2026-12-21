---
peer_review: PeerReview_EVO_Ep02_v1.0 (21 Dec 2026, Team account peer-review worker P1): v2.1 supersedes v2.0; changes listed in the peer-review file
clearance: public
title: EVO Ep02 long-video script v2.1
review: "Narration accuracy against the public MRI Evolution online user guide (Building Register, Location Register) and MRI Software product page, accessed 20 December 2026, and against article EVO_Ep02_Article_v2.0. All codes and scenarios synthetic."
---

# Building a Location Hierarchy in MRI Evolution That Lasts

**Series:** MRI Evolution Deep Dives (internal order 2, never shown or spoken; remake v2.0; peer review v2.1)
**Source:** Article EVO_Ep02 v2.0, "Building a Location Hierarchy in MRI Evolution That Lasts" (core sections; the enlarged sections are article-only)
**Target length:** 13 min 30 s (hard cap 15 min). Narration 1,392 spoken words (about 105 words a minute), leaving room for animated diagrams and pauses.
**Voice:** Ada's slide-narration voice is an OPEN DECISION for Flavio (Gemini Flash TTS free tier only); Ada's on-camera HeyGen voice is never cloned. No background noise.
**Theme:** MRI Evolution dark green (#1f5c3a). Chapter bar at the bottom of every frame.
**Presenter:** Ada (AI-generated presenter, labelled as AI on screen). Challenger avatar asks the questions marked CHALLENGER.
**Presenter slots** are marked [ADA ON SCREEN]. They are rendered with free placeholders until the HeyGen clips are approved (gate G2). Every ADA line is written so that it also works as voice-over if the presenter clip is not used.
**Author:** Flavio Negri. All sites, codes and scenarios are synthetic.

## Pronunciation and text rules for this script

| Write / show | Say | Note |
|---|---|---|
| SCAITECHS | "Sky Tecks" (final S) | Never the first words of the narration. |
| MRI Evolution | "M R I Evolution" | Product name in full. |
| CAFM | "CAF M" | |
| PPM | "P P M" | |
| NMC-B02 | "N M C, B zero two" | Synthetic code. |
| 01.014 | "zero one, zero one four" | Location number. |
| GF / RF | "G F" / "R F" | Floor codes; say "ground floor" or "roof" where clearer. |
| IoT | "I o T" | |
| Go-Live | "go live" | Never "go leave". |

## Chapter plan

| # | Chapter (chapter bar label) | Start | Length |
|---|---|---|---|
| 0 | Title and series banner | 0:00 | 0:12 |
| 1 | Two lists behind everything | 0:12 | 1:05 |
| 2 | How MRI Evolution models the estate | 1:17 | 1:45 |
| 3 | Design from the questions people ask | 3:02 | 1:15 |
| 4 | One coding standard | 4:17 | 1:40 |
| 5 | A worked campus | 5:57 | 1:20 |
| 6 | Special cases | 7:17 | 1:35 |
| 7 | Designing for change | 8:52 | 1:30 |
| 8 | Owners and monthly checks | 10:22 | 1:05 |
| 9 | The hierarchy checklist | 11:27 | 1:15 |
| 10 | Close and end card | 12:42 | 0:48 |
| | **Total** | | **13:30** |

---

## 0. Title and series banner (0:00 to 0:12)

**ON SCREEN:** House-style title slide in MRI dark green. Series banner: "MRI Evolution Deep Dives". Title: "Building a Location Hierarchy in MRI Evolution That Lasts". Board in the London room shows the SCAITECHS logo and the topic title.

**NARRATION:** M R I Evolution Deep Dives. Today: building a location hierarchy in M R I Evolution that lasts.

---

## 1. Two lists behind everything (0:12 to 1:17)

**[ADA ON SCREEN]** Ada standing close to her desk, tablet in hand; camera zooms from full body to close-up; AI presenter label in the corner.

**ADA:** I'm Ada, an AI-generated presenter. Almost everything a CAF M platform does depends on two lists: where things are, and what things there are. Today is about the first list.

**ON SCREEN:** A tree diagram grows from one site node; reactive calls, PPM tasks, SLA clocks, certificates, sensors and reports attach to its branches.

**NARRATION:** Reactive calls are logged against locations. Planned maintenance attaches to assets that sit in locations. Costs, certificates, sensor readings, room bookings and client reports all group by the same structure. If the hierarchy is wrong, every report carries the same quiet error.

**CHALLENGER:** Can't we fix the reports later, in the dashboard layer?

**ADA:** You can hide the error in a dashboard. You can't fix it there. A hierarchy that lasts matches how people describe the estate, uses one coding standard, and has rules for change.

---

## 2. How MRI Evolution models the estate (1:17 to 3:02)

**ON SCREEN:** Animated structure: Site → Building → Floor → Location. Side panel lists related attributes: Areas, Location Types, Space Function, Location Status, Group Locations, Mobile Location. Source line: "MRI Evolution online user guide, accessed 20 December 2026."

**NARRATION:** M R I's public user guide describes the building blocks. Buildings are connected back to sites. A building can be a whole building, or a smaller area such as a wing, and it carries the code, the name, the address and the postcode.

**NARRATION:** Buildings can have floors, which must be created in advance. And every location is connected to a building, with a location number, a description, a floor and a location type. Adding a location type makes a location bookable.

**ON SCREEN:** Highlight card on Building: "Buildings must be associated with Contracts to be usable for Task logging."

**NARRATION:** One detail matters a lot. The guide says buildings must be associated with contracts to be usable for task logging. So the building is the anchor of the whole structure.

**ON SCREEN:** A crossed-out generic room tree beside the MRI Evolution structure; label "Design with the product's structure".

**NARRATION:** Notice what the guide doesn't describe: a deep parent and child tree of rooms inside a building. Instead it offers floors, areas, location types, space functions and group locations for combined rooms. Design with the structure the product gives you, not a generic tree drawn on a whiteboard. Extra levels above site, such as regions, are to confirm for your release.

---

## 3. Design from the questions people ask (3:02 to 4:17)

**ON SCREEN:** Speech bubbles from callers: "Second floor ladies' toilets, Science Block", "The car park barrier", "The plant room on the roof".

**NARRATION:** Before drawing anything, collect evidence. Listen to how callers describe places. List the reports managers actually use and how they group. Ask engineers how they find a room when they arrive.

**ON SCREEN:** Three test cards: "Logging: will anyone choose it?", "Reporting: will anyone group by it?", "Ownership: will anyone keep it right?".

**NARRATION:** Then apply three tests to every proposed level. Will a caller or operator ever choose it when logging work? Will anyone group reports by it? And is there a named person who'll keep it accurate? If the answer is no, make it an attribute, not a level.

**CHALLENGER:** So a retail estate and a campus get different hierarchies?

**NARRATION:** Yes. A store estate that reports at store level may need just a few key locations per building: sales floor, stockroom, plant and roof. A campus needs floors and rooms, because that's how callers speak.

---

## 4. One coding standard (4:17 to 5:57)

**ON SCREEN:** Coding standard table builds row by row: Site `NMC`; Building `NMC-B02`; External `NMC-X01`; Floor `GF`, `01`, `RF`; Location `01.014`; Plant `RF.P01`; Riser `02.R03`.

**NARRATION:** The single most valuable artefact in a hierarchy project is a one-page coding standard, agreed before any data is loaded. Here's a synthetic example. Three letters for the site. The site code plus B and two digits for each building. An X series for external areas. A controlled floor list. Then location numbers built from floor and sequence, with P for plant rooms and R for risers.

**ON SCREEN:** Three rules in large type: "Codes carry no meaning that can change", "Fixed width so they sort", "Names for humans, codes for joins".

**NARRATION:** Three rules make it last. Codes never carry meaning that can change, so no contract, client or department inside a code. Codes are fixed width, so they sort correctly. And names are for humans, codes are for joins. Never key a report on a name.

**ON SCREEN:** Four labels collide: "Ground", "GF", "Level 0", "00". They merge into one: "GF Ground Floor".

**NARRATION:** Load the floor list first. Ground, G F, level zero and double zero in the same register are the commonest cause of duplicate locations. In one synthetic college, floor reports showed four ground floors per campus, loaded from three old spreadsheets. A controlled list and a validation rule fixed it.

---

## 5. A worked campus (5:57 to 7:17)

**ON SCREEN:** Synthetic campus tree: `NMC` Northmere College Main Campus; `NMC-B01` Library; `NMC-B02` Science Block with floors GF, 01, 02, RF; locations 02.007 WC Female 2, 01.014 Laboratory 14, RF.P01 Roof Plant Room 1; `NMC-X01` External Grounds with EX.002 Main Gate and Barrier.

**NARRATION:** Here's how the standard turns a caller's words into a record, on a synthetic campus. A caller says the ladies' toilets on the second floor of the Science Block are flooding. The operator picks the Science Block, floor two, location type W C. One match: zero two, zero zero seven, W C Female 2. No ambiguity.

**NARRATION:** Another caller says the car park barrier is stuck. Because external areas are modelled as an external building with their own locations, the operator finds Main Gate and Barrier in seconds, and the cost lands in the right place.

**CHALLENGER:** Why describe it as "WC Female 2" and not by who uses it?

**NARRATION:** Because descriptions start with the function, then an identifier. People's names and client names go stale within months. Function plus identifier stays true until the room changes.

---

## 6. Special cases (7:17 to 8:52)

**ON SCREEN:** Grid of special-case cards: External areas, Roofs and plant rooms, Risers, Wings, Combined rooms, Vans, Multi-tenant buildings, Temporary buildings.

**NARRATION:** A few cases need a rule of their own. External areas become one external building per site. Plant rooms and roofs are locations, because they hold many assets and much of the P P M. Risers are locations on the floor of access.

**NARRATION:** A wing with its own entrance, address or meter becomes a building; the guide allows a building to be a wing, so use that deliberately. Combined rooms use group locations, not duplicates. A work van can be a mobile location, to confirm for your release. And in a multi-tenant building, tenancy is an attribute. Tenants change; the building doesn't.

**ON SCREEN:** Synthetic scenario card: "A leisure trust: new pool hall added as rooms inside the main centre. Then it got its own address and meter."

**NARRATION:** In one synthetic example, a leisure trust added a new pool hall as rooms inside its main centre. A year later the pool hall had its own entrance, its own address and its own energy meter, and nobody could report its costs separately. If a space has its own entrance, address or meter, model it as a building from the start. Temporary buildings get a clear suffix and a planned end state, so they can move to history cleanly.

---

## 7. Designing for change (8:52 to 10:22)

**[ADA ON SCREEN]** Ada seated at the meeting table; board with logo and topic title in focus behind her.

**ADA:** Estates change. They're bought, sold, split, merged and refurbished. A hierarchy that lasts has a written rule for each of those.

**ON SCREEN:** Change rules table: Acquisition, Disposal, Temporary closure, Split, Merge, Renumbering; each with a one-line rule. Building states shown as badges: Active, Suspended, History.

**NARRATION:** Code acquisitions to your standard, never to the seller's. Move disposed buildings to history; never delete them, or their past tasks lose their home. Suspend buildings that close temporarily, and check that P P Ms stop issuing. Map old room numbers to new ones before a refurbishment opens.

**ON SCREEN:** Synthetic scenario card: "A regional facilities provider: client contract used as the top level. One re-tender split it in two."

**NARRATION:** Above all, separate the physical from the commercial. In one synthetic example, a facilities provider used the client contract as the top level. When that contract was re-tendered and split, dozens of sites had to be restructured, and historic reports broke at the boundary. Keep contracts as associations and segregation settings. Never make something that can be re-tendered a structural level.

**CHALLENGER:** And when one building becomes two?

**NARRATION:** Keep the original code for the larger part and create a new building for the new part. Move its locations and assets, check their P P Ms, associate it with the contract so tasks can be logged, and write it in the change log. Then warn report owners to expect a step change.

---

## 8. Owners and monthly checks (10:22 to 11:27)

**ON SCREEN:** Ownership table: Hierarchy owner, Data owners per region or contract, Helpdesk lead, Engineers. A change log panel with columns date, object, old, new, reason, approver.

**NARRATION:** A hierarchy needs owners. The CAF M administrator owns the standard and approves structural changes. Data owners verify their part of the estate. The helpdesk lead reports places callers can't find. Engineers report missing rooms from site. And every change goes in a log, because it's the only way to explain a step in a report a year later.

**ON SCREEN:** Code panel, labelled "Illustrative staging extract, not the MRI Evolution schema": duplicate location numbers within a building; floor codes outside the list; active locations in inactive buildings.

**NARRATION:** Then run a few checks every month on an export. Locations with no floor. Duplicate location numbers within a building. Floor codes outside the list. Active locations in buildings that are no longer active. Buildings with no locations at all. And tasks logged only at building level where a room exists, which tells you operators can't find the room.

---

## 9. The hierarchy checklist (11:27 to 12:42)

**[ADA ON SCREEN]** Ada at the table, tablet raised, presenting the list; slides return full screen after two lines.

**ADA:** Let's bring it together. Here's the checklist we'd want signed before the first location is loaded.

**ON SCREEN:** Checklist ticks one by one; chapter bar shows "Checklist".

**NARRATION:** Evidence collected on how callers and reports describe the estate. Levels chosen with the three tests. Coding standard agreed. Floor list loaded first. Descriptions aligned with location types. Postcodes validated on buildings. Buildings associated with contracts. Rules written for every kind of change. Owners named, change log running, monthly checks scheduled.

**CHALLENGER:** If I only fix one thing this month?

**ADA:** Fix the floor list. It's small, it's cheap, and it removes the commonest source of duplicate locations.

---

## 10. Close and end card (12:42 to 13:30)

**ON SCREEN:** Summary slide with three takeaways: "Design from how people speak", "One coding standard, codes for joins", "Rules for change, never delete".

**NARRATION:** Design from how people describe the estate. One coding standard, with codes for joins and names for humans. Rules for change, and never delete history. The full article, with the coding standard, the worked campus and the monthly checks, is on the Sky Tecks website. Next in the series: an asset register you can trust in M R I Evolution.

**ON SCREEN:** End card: "Flavio Negri, Director and Chief Architect, SCAITECHS LTD", info@scaitechs.com, UK landline, pointers to the next video (An Asset Register You Can Trust in MRI Evolution) and the full article on the website. Disclaimer: "Indicative information only. Examples are synthetic. Validate with MRI Software documentation and your own testing. SCAITECHS LTD accepts no responsibility for errors or for decisions based on this content. MRI Evolution is a product of MRI Software; SCAITECHS LTD is independent and not affiliated with MRI Software." AI presenter notice: "Ada is an AI-generated presenter. The voice is synthetic."

**NARRATION:** Thanks for watching. The presenter and voice in this video are AI-generated. Examples are synthetic; always validate with M R I Software's documentation and your own testing.

---

## Short (2 to 3 minutes) cut plan

Chapter 1 (Ada's "two lists" opening, about 25 s), chapter 2 (structure diagram and the contract rule, about 40 s), chapter 4 (three coding rules and the four ground floors, about 45 s), chapter 7 (contract-as-level scenario, about 30 s) and the three takeaways from chapter 10. Presenter only in the opening line. End card with the article link.

## Reel (40 to 60 seconds) cut plan

Ada on screen throughout: "Ground, GF, Level 0 and 00. Four ground floors, one building." Then two lines on the controlled floor list with the merging-labels card, then "Never make something that can be re-tendered a structural level." End card with the article link and the AI presenter notice.
