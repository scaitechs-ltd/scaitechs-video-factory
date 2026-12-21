---
clearance: public
title: BSAD_Ep06 scene-cue script v3.2 (Visual Standard v3)
source: BSAD_Ep06_Script_v2.2.md (new version, Drive id in INDEX_PeerReview_Ada_SUP_BSAD_NT_v1.0.md), narration identical to that script word for word
standard: SCAITECHS Video Visual Standard v3.0 (Google Doc 1BIXWjKjfh6n6vQV9igEocVCNI_J-6vxtkxPTyZ2a8DI)
job: J09, 20 Dec 2026; v3.1 upgrade 21 Dec 2026 (day-run worker D5)
upgrade: "v3.1 replaces every scene marked Derived from narration with a concrete visual (diagram, comparison, payload table, code or config window, timeline, checklist) built only from facts in the source script; upgraded scenes carry upgraded_v3.1=yes. Narration unchanged word for word. v3.0 is kept unchanged."
method: "Automated cue pre-pass (Claude, rule-based on the catalogue trigger column, Standard 3.2 'auto-cueing'), validated by j09_validate.py. Stored as a new version; the source script is not changed. The Gemini visual rubric and Claude frame check still apply before render."
version: v3.2
supersedes: BSAD_Ep06_SceneCues_v3.1.md | 1dRQ0a7pgczkDPXwOhxumXzjuPUEwKhFw
date: 2026-12-21
changes_p2: "narration aligned word for word with the new script version | spoken episode number removed (episode six) - house rule, no episode numbers in public content | Go-Live capitalised where used as a noun | est timings re-stamped; j09_validate.py presenter Ada 27/27 PASS"
---

# Worked Example: Golden Thread Data for Twelve High-Rise Blocks in IBM Maximo 7.6.1.2 and Maximo Application Suite 9.2

**Episode:** BSAD_Ep06. **Source format:** R01 (paragraph narration, one SCREEN per chapter with word-for-word anchors).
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

## 1. The trial request

[[T01 hook_burst | id=S01 | text="The trial request" | beats=0.8;1.6;2.4;3.2;4.0 | sfx=whoosh | broll="Full-bleed B-roll: high-rise residential block exterior, looking up, no signage" | kw="high-rise residential building exterior; apartment tower" | src="Pexels or Pixabay video" | motion="full-bleed B-roll with Ken Burns from frame 1; kinetic headline punches in word by word; icon pop" | est="0:00.0-0:02.5 (2 s)"]]

**NARRATION:** I'm Ada, an AI-generated presenter,
[[TS title_slide | id=S02 | text="Worked Example: Golden Thread Data for Twelve High-Rise Blocks in IBM Maximo 7.6.1.2 and Maximo Application Suite 9.2" | brief="House-style title slide (made by the factory): series banner, episode title, SCAITECHS logo" | beats=1.2;2.4 | motion="house-style title slide; elements slide in staggered 0.1 s" | est="0:02.5-0:04.1 (2 s)"]]
and you are watching
[[KT kinetic | id=S03 | text="The trial request" | beats=1.0 | motion="words punch in and stack; area-colour underline sweep" | est="0:04.1-0:07.8 (4 s)"]]
Building Safety and Asset Data, with a worked example.
[[CW chapter_wipe | id=S04 | text="Chapter 1 - The trial request" | chapter=1 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="0:07.8-0:08.4 (1 s)"]]
[[T02 presenter | id=S05 | text="Today we follow a fictional housing..." | slot=[ADA ON SCREEN] | layout=split with photo | lower_third="Ada, AI presenter, SCAITECHS Academy + AI-presenter label (4 s)" | photo="Right half: empty hospital corridor, soft light, no people, no signage" | kw="empty hospital corridor; hospital plant room" | src="Pexels, Pixabay or Unsplash" | keywords="" | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="0:08.4-0:17.6 (9 s)"]]
Today we follow a fictional housing provider,
[[+ step=2]]
Saltmere Homes, from one awkward question to records it
[[+ step=3]]
can produce in under an hour.

[[PH photo | id=S06 | text="The trial request" | photo="Full-bleed: HVAC unit maintenance, hands and tools only" | kw="HVAC maintenance hands tools; facility maintenance" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="0:17.6-0:35.7 (18 s)"]]

**NARRATION:** Saltmere manages about seven thousand four hundred homes.
[[+ step=2]]
Twelve of its blocks are between eight
[[+ step=3]]
and seventeen storeys, so all twelve are higher-risk buildings.
[[+ step=4]]
Maintenance runs in IBM Maximo 7.6.1.2,
[[+ step=5]]
and an upgrade to Maximo Application Suite 9.2 is
[[+ step=6]]
planned for next year.

[[T04 architecture | id=S07 | text="Saltmere Homes, synthetic" | brief="cards screen, heading 'Saltmere Homes, synthetic': Estate: About 7,400 homes; twelve blocks of 8-17 storeys; Trial: Floor nine of Block four, all fire doors; Result: Three people, four days, still gaps; Five causes: Shared records, no results, unlinked repairs" | items="Estate: About 7,400 homes; twelve blocks of 8-17 storeys; Trial: Floor nine of Block four, all fire doors; Result: Three people, four days, still gaps; Five causes: Shared records, no results, unlinked repairs" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="0:35.7-0:59.7 (24 s)"]]

**NARRATION:** The board asked a simple question: would our records stand up to a request from the regulator,
[[+ step=2]]
or from a resident?
So the team ran a trial.
They tried to produce the full maintenance history of
[[+ step=3 | text="Trial"]]
the fire doors on floor nine of Block four.
[[+ step=4 | text="Result"]]
It took three people four days, and the answer still had gaps.

[[T15 challenger | id=S08 | text="Four days for one floor, so what went wrong?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="0:59.7-1:03.9 (4 s)"]]

**[SPANISH CHALLENGER]:** Four days for one floor, so what went wrong?

[[T03 pip | id=S09 | text="Five separate things went wrong at once." | main="answer keywords build beside the presenter" | keywords="Eight doors shared one asset record.; Inspections were closed with no result.; Repairs were not linked to the...; Certificates lived in a separate document..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="1:03.9-1:23.3 (19 s)"]]

**NARRATION:** Five separate things went wrong at once.
Eight doors shared one asset record.
Inspections were closed with no result.
[[+ step=2]]
Repairs were not linked to the failures that caused them.
Certificates lived in a separate document library.
[[+ step=3]]
And nobody could see who had changed what, or when.

---

## 2. The rules, as at December 2026

[[CW chapter_wipe | id=S10 | text="Chapter 2 - The rules, December 2026" | chapter=2 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="1:23.3-1:23.9 (1 s)"]]

[[T07 comparison | id=S11 | text="As at December 2026, England" | brief="cards screen, heading 'As at December 2026, England': Duty holders: Accountable persons and one principal; Golden thread: Kept digitally, provided on request; Fire doors: Communal quarterly, flat entrance yearly; Maximo's role: Holds the evidence; people hold the duty" | items="Duty holders: Accountable persons and one principal; Golden thread: Kept digitally, provided on request; Fire doors: Communal quarterly, flat entrance yearly; Maximo's role: Holds the evidence; people hold the duty" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | hold=1.5 | est="1:23.9-1:56.0 (32 s)"]]

**NARRATION:** Let's start with the rules that apply.
In England, every occupied higher-risk building has accountable persons and
[[+ step=2 | text="Duty holders"]]
one principal accountable person.
They must assess and manage building safety risks, mainly fire spread and structural failure.
[[+ step=3]]
They must keep golden thread information digitally, and
[[+ step=4 | text="Golden thread"]]
provide it on request to the regulator, to other accountable persons and to residents.
[[+ step=5]]
The Building Safety Regulator has been a standalone body since the twenty-seventh of January twenty twenty-six.

[[PH photo | id=S12 | text="The rules, December 2026" | photo="Full-bleed: close-up of a fire door closer on a plain fire door" | kw="fire door closer detail; fire extinguisher on wall" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="1:56.0-2:09.6 (14 s)"]]

**NARRATION:** Fire safety law adds specific checks.
[[+ step=2]]
In multi-occupied residential buildings with storeys over eleven metres, communal fire doors are checked every quarter,
[[+ step=3]]
and flat entrance doors every year, on a best-endeavours basis.

[[T15 challenger | id=S13 | text="So if a resident asks for this information, how fast do we..." | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="2:09.6-2:16.2 (7 s)"]]

**[FRENCH CHALLENGER]:** So if a resident asks for this information, how fast do we have to answer?

[[T03 pip | id=S14 | text="Check the regulations and your legal adviser..." | main="answer keywords build beside the presenter" | keywords="The practical point is simpler: if..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="2:16.2-2:49.3 (33 s)"]]

**NARRATION:** Check the regulations and your legal adviser for the exact rules that apply to you.
[[+ step=2]]
The practical point is simpler: if it takes four days to find, you are not in control of it.

[[+ step=3]]
**NARRATION:** And one more point that matters for the whole episode.
[[+ step=4]]
Maximo does not discharge any of those duties, because people do.
[[+ step=5]]
But Maximo can hold the evidence that the duties were carried out,
[[+ step=6]]
and our job is to make that evidence findable in minutes.

---

## 3. Constraints and plan

[[CW chapter_wipe | id=S15 | text="Chapter 3 - Constraints and plan" | chapter=3 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="2:49.3-2:49.9 (1 s)"]]

[[T14 timeline | id=S16 | text="Sixteen weeks, four constraints" | brief="flow screen, heading 'Sixteen weeks, four constraints': Constraints: No new software, survive the upgrade; Standard only: No custom code; contractor unchanged; The plan: Profile, fix, configure, report, re-test" | items="Constraints: No new software, survive the upgrade; Standard only: No custom code; contractor unchanged; The plan: Profile, fix, configure, report, re-test" | motion="line draws (linear); milestones pop as named; now marker slides" | hold=1.5 | est="2:49.9-3:15.8 (26 s)"]]

**NARRATION:** The constraints on the team were tight.
There was
[[+ step=2 | text="Constraints"]]
no budget for new software.
[[+ step=3]]
An upgrade was already fixed for next year, so every change had to survive it.
[[+ step=4 | text="Standard only"]]
Only standard product features could be used, with no custom code.
[[+ step=5]]
And the maintenance contractor could not be asked for major process changes in the middle of its contract.

[[PH photo | id=S17 | text="Constraints and plan" | photo="Full-bleed: railway tracks at dusk, no logos" | kw="railway tracks at dusk; bus depot" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="3:15.8-3:34.4 (19 s)"]]

**NARRATION:** The plan ran for sixteen weeks: agree the scope and the safety-critical classes,
[[+ step=2]]
profile the data, fix the hierarchy, split the door sets,
[[+ step=3]]
resolve duplicates and orphans, configure evidence capture and audit, build the report,
[[+ step=4]]
and finish with the same trial request, timed again.

[[T15 challenger | id=S18 | text="Why plan the end test at the very start?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="3:34.4-3:38.6 (4 s)"]]

**[SPANISH CHALLENGER]:** Why plan the end test at the very start?

[[T03 pip | id=S19 | text="Because a trial request is a test..." | main="answer keywords build beside the presenter" | keywords="The board does not need a...; It needs to know that the..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="3:38.6-3:57.6 (19 s)"]]

**NARRATION:** Because a trial request is a test everyone understands.
[[+ step=2]]
The board does not need a lecture on data quality, completeness percentages or hierarchy rules.
[[+ step=3]]
It needs to know that the answer now takes minutes,
[[+ step=4]]
not days, and the same test before and after proves it.

---

## 4. What the data said

[[CW chapter_wipe | id=S20 | text="Chapter 4 - What the data said" | chapter=4 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="3:57.6-3:58.2 (1 s)"]]

[[PH photo | id=S21 | text="What the data said" | photo="Full-bleed: maintenance technician using a tablet beside plant equipment, face not shown" | kw="engineer with tablet; maintenance technician tablet" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="3:58.2-4:33.3 (35 s)"]]

**NARRATION:** The team agreed nine safety-critical classes, from fire doors and dampers to dry risers
[[+ step=2]]
and firefighting lifts, with mandatory fields for each.
[[+ step=3]]
Then it profiled the data, read-only, on a reporting copy, never on production.

[[+ step=4]]
**NARRATION:** The queries used standard Maximo tables.
[[+ step=5]]
Assets joined to the location ancestor table found the fire door records per block.
[[+ step=6]]
Work orders joined to their specifications found inspections with a fail result.
[[+ step=7]]
And a not-exists check on the originating record found failures with no follow-up work at all.

[[T04 architecture | id=S22 | text="Profile on a reporting copy" | brief="window screen, heading 'Profile on a reporting copy': Doors: 1,610 expected, 993 individual records; Sets: 71 records stood for groups of doors; Evidence: Quarter closed without result; 146 unlinked; Method: Read-only, never on production" | items="Doors: 1,610 expected, 993 individual records; Sets: 71 records stood for groups of doors; Evidence: Quarter closed without result; 146 unlinked; Method: Read-only, never on production" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="4:33.3-4:38.7 (5 s)"]]

**NARRATION:** The numbers told the story.
Three blocks had no complete floor levels.
[[T08 metric | id=X15 | text="1,610 fire doors" | brief="Counter for the figure spoken here: '1,610 fire doors' (Sixteen hundred and ten fire doors were expected, but only nine hundred and ninety-three had their own record.)" | illustrative=true | sfx=tick | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="4:38.7-4:46.1 (7 s)"]]
Sixteen hundred and ten fire doors were expected, but only nine hundred and ninety-three had their own record.
[[T09 chart | id=X13 | text="71 records" | brief="Counter for the figure spoken here: '71 records' (Seventy-one records each stood for a whole set of doors. Thirty-eight safety-critical assets had no location.)" | illustrative=true | sfx=tick | motion="bars grow from baseline / line draws left to right; highlight moves to the key mark; takeaway title types in" | est="4:46.1-4:52.8 (7 s)"]]
Seventy-one records each stood for a whole set of doors.
Thirty-eight safety-critical assets had no location.
[[T04 architecture | id=X14 | brief="previous visual returns and continues building" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="4:52.8-5:01.4 (9 s)"]]
Almost a quarter of inspections were closed with no result.
And
[[+ step=5 | text="Evidence"]]
a hundred and forty-six failed inspections had no linked repair.

[[PH photo | id=S23 | text="What the data said" | photo="Full-bleed: laptop with a generic spreadsheet on screen, shallow focus" | kw="spreadsheet on laptop screen; data centre aisle" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="5:01.4-5:27.9 (26 s)"]]

**NARRATION:** None of this was anyone's fault.
[[+ step=2]]
The doors were loaded as sets years ago, when nobody asked for evidence per door.
[[+ step=3]]
Data reflects the questions people asked at the time, and the questions have changed.
[[+ step=4]]
That framing mattered, because it turned a blame conversation into a plan,
[[+ step=5]]
and it kept the contractor and the site teams on side for the work that followed.

---

## 5. Hierarchy first, then split the sets

[[CW chapter_wipe | id=S24 | text="Chapter 5 - Hierarchy, then the sets" | chapter=5 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="5:27.9-5:28.5 (1 s)"]]

[[T04 architecture | id=S25 | text="Hierarchy, then the sets" | photo="Full-bleed: plant room pipes, valves and gauges, slow pan" | kw="plant room pipes and valves; HVAC plant room" | src="Pexels, Pixabay or Unsplash" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="5:28.5-5:50.8 (22 s)"]]

**NARRATION:** The first fix was the hierarchy, always the hierarchy, because if an asset's location is wrong,
[[+ step=2]]
nothing else about it can be trusted.
Missing floors were added to the three incomplete blocks.
[[+ step=3]]
Duplicate locations were not deleted.
[[+ step=4]]
They were made inactive, with a cross-reference to the survivor, so old reports still make sense.

[[T05 migration_path | id=S26 | text="From sets to single doors" | brief="flow screen, heading 'From sets to single doors': Hierarchy: Floors added; duplicates inactive, cross-referenced; Arithmetic: 993 + 512 - 24 + 97 = 1,578; Coverage: Ninety-eight per cent of expected doors; History kept: Set decommissioned, not deleted" | items="Hierarchy: Floors added; duplicates inactive, cross-referenced; Arithmetic: 993 + 512 - 24 + 97 = 1,578; Coverage: Ninety-eight per cent of expected doors; History kept: Set decommissioned, not deleted" | pip=Ada | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | est="5:50.8-5:54.1 (3 s)"]]

**NARRATION:** Then the team tackled the door sets.
[[KT kinetic | id=X11 | text="Hierarchy, then the sets" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="5:54.1-5:59.5 (5 s)"]]
Each grouped record was replaced by one record per door, tagged on site.
[[T05 migration_path | id=X12 | brief="previous visual returns and continues building" | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | est="5:59.5-6:04.5 (5 s)"]]
The arithmetic was nine hundred and ninety-three individual records, plus five hundred
[[PH photo | id=X01 | text="Hierarchy, then the sets" | photo="Full-bleed: empty hospital corridor, soft light, no people, no signage" | kw="empty hospital corridor; hospital plant room" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="6:04.5-6:11.5 (7 s)"]]
and twelve doors from the sets, minus twenty-four duplicates, plus ninety-seven doors found on site.
That makes
[[T05 migration_path | id=X02 | brief="previous visual returns and continues building" | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | est="6:11.5-6:13.6 (2 s)"]]
fifteen hundred and seventy-eight, or
[[T08 metric | id=X16 | text="98%" | brief="Counter for the figure spoken here: '98%' (ninety-eight per cent of the doors expected, and the remaining gap went onto a survey list with a...)" | illustrative=true | sfx=tick | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="6:13.6-6:21.4 (8 s)"]]
ninety-eight per cent of the doors expected, and the remaining gap went onto a survey list with a date.

[[T15 challenger | id=S27 | text="And the old inspection history on the set records, does that disappear?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="6:21.4-6:26.8 (5 s)"]]

**[FRENCH CHALLENGER]:** And the old inspection history on the set records, does that disappear?

[[T03 pip | id=S28 | text="The history does not disappear, because the..." | main="answer keywords build beside the presenter" | keywords="Its work orders stay on it...; Anyone asking about floor nine can..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="6:26.8-6:46.2 (19 s)"]]

**NARRATION:** The history does not disappear, because the set record is decommissioned, not deleted.
[[+ step=2]]
Its work orders stay on it, and every new door carries a reference back to the set.
[[+ step=3]]
Anyone asking about floor nine can still see the whole story, before and after the split.

---

## 6. Duplicates, orphans and evidence

[[CW chapter_wipe | id=S29 | text="Chapter 6 - Duplicates and evidence" | chapter=6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="6:46.2-6:46.8 (1 s)"]]

[[T05 migration_path | id=S30 | text="Survivor rule and survivor log" | brief="Upgraded v3.1 (built from the script facts): from a duplicate pair to one surviving record, with every decision logged; then the orphans placed" | from="Duplicate pair of door records" | to="One survivor, the other decommissioned with a cross-reference" | steps="Keep the record with the most work history; Move open work and planned maintenance across; Decommission the other, cross-reference kept; Survivor log: rule applied, records involved, approver; 38 orphans matched to survey data, dampers and dry riser outlets in the tallest blocks first" | payload="Survivor log row: rule SR-1 / FD-09-04-A kept, FD-09-04-B decommissioned / approved by data owner" | illustrative="Synthetic records" | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | upgraded_v3.1=yes | est="6:46.8-7:21.2 (34 s)"]]

**NARRATION:** Duplicates followed a simple survivor rule: keep the record with the most work history,
[[+ step=2]]
move open work and planned maintenance across, and decommission the other with a cross-reference.
[[+ step=3]]
Every decision went into a survivor log, with the rule applied,
[[+ step=4]]
the records involved and the person who approved it, so the clean-up itself can be audited later.
[[+ step=5]]
The thirty-eight orphans were matched to survey data and placed in the right location,
[[+ step=6]]
starting with the dampers and dry riser outlets in the tallest blocks.

[[T13 checklist | id=S31 | text="Evidence capture, standard features" | brief="check screen, heading 'Evidence capture, standard features': Survivor rule: Most history wins; others decommissioned; Result required: Pass, fail or no access; Follow-up: Repair raised from the inspection; No access: Re-visit triggered, attempts recorded" | items="Survivor rule: Most history wins; others decommissioned; Result required: Pass, fail or no access; Follow-up: Repair raised from the inspection; No access: Re-visit triggered, attempts recorded" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="7:21.2-7:35.5 (14 s)"]]

**NARRATION:** Then came evidence capture, using standard configuration only.
[[+ step=2]]
On safety-critical inspections, a result became required before completion, chosen from a list of
[[+ step=3 | text="Result required"]]
pass, fail or no access.
Remedial work was
[[PH photo | id=X03 | text="Duplicates and evidence" | photo="Full-bleed: service desk with headsets and monitors, faces not identifiable" | kw="service desk headset office; IT support desk" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="7:35.5-7:42.5 (7 s)"]]
raised as follow-up work from the inspection, so the link to the failure is kept automatically.
And
[[T13 checklist | id=X04 | brief="previous visual returns and continues building" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | est="7:42.5-7:55.8 (13 s)"]]
no access triggers a re-visit, with each attempt recorded.
[[+ step=6]]
That matters for flat entrance doors, where the duty is best endeavours,
[[+ step=7]]
because the evidence of each attempt is part of the record.

[[T15 challenger | id=S32 | text="Won't required fields slow the engineers down?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="7:55.8-7:59.1 (3 s)"]]

**[SPANISH CHALLENGER]:** Won't required fields slow the engineers down?

[[T03 pip | id=S33 | text="They only slow people down if you..." | main="answer keywords build beside the presenter" | keywords="The rule applies to safety-critical inspection...; The contractor's engineers also got a..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="7:59.1-8:17.7 (19 s)"]]

**NARRATION:** They only slow people down if you require too much.
[[+ step=2]]
The rule applies to safety-critical inspection work types only, and reactive jobs,
[[+ step=3]]
such as a dripping tap, close exactly as before.
[[+ step=4]]
The contractor's engineers also got a fifteen-minute briefing on why each field matters,
[[KT kinetic | id=X10 | text="Duplicates and evidence" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="8:17.7-8:21.8 (4 s)"]]
and honestly, that briefing did as much as the configuration.

---

## 7. Audit and documents

[[CW chapter_wipe | id=S34 | text="Chapter 7 - Audit and documents" | chapter=7 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="8:21.8-8:22.4 (1 s)"]]

[[T04 architecture | id=S35 | text="Audit what you would defend" | brief="window screen, heading 'Audit what you would defend': eAudit: Assets and work orders, safety attributes; Fields: Status, location, actual finish, result; Start date: Audit cannot reconstruct the past; Certificates: Tagged by asset; controlled document type" | items="eAudit: Assets and work orders, safety attributes; Fields: Status, location, actual finish, result; Start date: Audit cannot reconstruct the past; Certificates: Tagged by asset; controlled document type" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="8:22.4-8:44.7 (22 s)"]]

**NARRATION:** Next, the team turned to audit.
The standard eAudit feature was
[[+ step=2 | text="eAudit"]]
switched on in Database Configuration for assets and work orders, and only on the attributes that evidence safety:
[[+ step=3 | text="Fields"]]
status, location, actual finish and the result.
[[+ step=4]]
Every change to those fields now writes a row recording what changed, who changed it, and when.

[[T15 challenger | id=S36 | text="Why not audit everything, just to be safe?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="8:44.7-8:48.5 (4 s)"]]

**[FRENCH CHALLENGER]:** Why not audit everything, just to be safe?

[[T03 pip | id=S37 | text="Because huge audit tables slow the system..." | main="answer keywords build beside the presenter" | keywords="Audit what you would need to...; And remember that audit cannot reconstruct..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="8:48.5-9:09.9 (21 s)"]]

**NARRATION:** Because huge audit tables slow the system and bury the signal.
Audit what you would need to defend.
[[+ step=2]]
And remember that audit cannot reconstruct the past, so record the date you switched it on,
[[+ step=3]]
and state that date whenever you produce evidence.

**NARRATION:** Documents were the last piece of the evidence.
[[PH photo | id=X05 | text="Audit and documents" | photo="Full-bleed: plant room pipes, valves and gauges, slow pan" | kw="plant room pipes and valves; HVAC plant room" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="9:09.9-9:14.5 (5 s)"]]
Certificates in the old document library were tagged with the asset
[[T03 pip | id=X06 | brief="previous visual returns and continues building" | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="9:14.5-9:32.3 (18 s)"]]
or location reference, so each one can be found from the record it proves.
[[+ step=6]]
New certificates are attached straight to the work order or the asset,
[[+ step=7]]
with a controlled document type, so nobody has to guess what a file called scan twelve contains.
[[T07 comparison | id=S38 | text="Certificates arrive with the job" | brief="Upgraded v3.1 (built from the script facts): before/after of how certificates reach the record" | columns="Before; After" | rows="When the certificate arrives: a batch at the end of the month / uploaded by the contractor as part of closing the job; Where it lives: old document library, files such as 'scan twelve' / on the work order or the asset, controlled document type; How it is found: guesswork / from the record it proves" | highlight="After column wins; the batch envelope icon fades out on 'rather than a batch'" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | upgraded_v3.1=yes | est="9:32.3-9:37.3 (5 s)"]]
The contractor now uploads the certificate as part of closing the job,
[[KT kinetic | id=X09 | text="Audit and documents" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="9:37.3-9:41.8 (5 s)"]]
rather than sending a batch at the end of the month.

---

## 8. Report, score and the second trial

[[CW chapter_wipe | id=S39 | text="Chapter 8 - Report and second trial" | chapter=8 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="9:41.8-9:42.4 (1 s)"]]

[[PH photo | id=S40 | text="Report and second trial" | photo="Full-bleed: laptop showing an out-of-focus dashboard" | kw="dashboard on laptop blurred; analytics screen" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="9:42.4-9:57.3 (15 s)"]]

**NARRATION:** A Microsoft Power BI report, built on a read-only copy,
[[+ step=2]]
now shows every block on one page: safety-critical completeness, statutory tasks due against done,
[[+ step=3]]
failures without a repair link, overdue remedial work, and no-access re-visits.

[[T04 architecture | id=S41 | text="Week fifteen re-test" | brief="cards screen, heading 'Week fifteen re-test': Report: Five measures per block, read-only copy; Sub-score: About 77 rose to about 97; Rolling measures: Rise slowly; say so to the board; Re-test: Forty minutes instead of four days" | items="Report: Five measures per block, read-only copy; Sub-score: About 77 rose to about 97; Rolling measures: Rise slowly; say so to the board; Re-test: Forty minutes instead of four days" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="9:57.3-10:32.4 (35 s)"]]

**NARRATION:** To keep the headline honest, the safety-critical sub-score is a weighted average of five measures you can check.
[[+ step=2]]
Over the sixteen weeks it rose
[[+ step=3 | text="Sub-score"]]
from about seventy-seven to about ninety-seven, and every one of the five inputs can be traced back to a query
[[+ step=4]]
anyone can rerun.
[[+ step=5 | text="Rolling measures"]]
The rolling measures rise more slowly, because they still include the months before the change.
[[+ step=6]]
That is expected, and it is worth saying out loud to the board.
[[+ step=7]]
The new-work figures tell you the process is fixed.
[[T07 comparison | id=S42 | text="The same trial, week fifteen" | brief="Upgraded v3.1 (built from the script facts): comparison of the first trial request and the repeat in week fifteen, for floor nine of Block four" | columns="First trial request; Week fifteen" | rows="Request: fire doors, floor nine, Block four / same request; Produced: a partial answer with gaps / eight individual doors, each with inspections, results, linked repairs, certificates and audit trail, plus a note explaining the split; Effort: three people, four days / forty minutes" | highlight="time cell counts down from four days to forty minutes on the next line" | illustrative="Fictional landlord" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | upgraded_v3.1=yes | est="10:32.4-10:53.1 (21 s)"]]
The rolling figures tell you how much old evidence is still weak.

[[+ step=2]]
**NARRATION:** In week fifteen, the team repeated the trial request for floor nine of Block four.
[[+ step=3]]
They produced eight individual doors, each with its inspections, results,
[[+ step=4]]
linked repairs, certificates and audit trail, plus a note explaining the split.
[[KT kinetic | id=X08 | text="Report and second trial" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="10:53.1-10:56.4 (3 s)"]]
It took forty minutes, instead of four days.

---

## 9. Upgrade and close

[[CW chapter_wipe | id=S43 | text="Close" | chapter=9 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="10:56.4-10:57.0 (1 s)"]]

[[T13 checklist | id=S44 | text="Carry it through the upgrade" | brief="check screen, heading 'Carry it through the upgrade': Requirements: Every setting written into the upgrade scope; Re-test: Trial request repeated before Go-Live; Takeaways: Hierarchy, one door per record, audit early" | items="Requirements: Every setting written into the upgrade scope; Re-test: Trial request repeated before Go-Live; Takeaways: Hierarchy, one door per record, audit early" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="10:57.0-11:26.2 (29 s)"]]

**NARRATION:** There is one last step, and it is the one most teams forget.
Everything was
[[+ step=2 | text="Requirements"]]
written into the requirements for the upgrade to Maximo Application Suite 9.2:
[[+ step=3]]
the hierarchy rules, the result domains, the follow-up behaviour, the audit settings
and the report.
[[+ step=4]]
Maximo Manage keeps the same core applications, but every setting is re-tested after the upgrade, and
[[+ step=5 | text="Re-test"]]
the trial request is repeated there before Go-Live.

[[PH photo | id=S45 | text="Upgrade and close" | photo="Full-bleed: clipboard with a blank inspection checklist on a plant-room surface" | kw="clipboard inspection checklist; building inspection" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="11:26.2-11:54.4 (28 s)"]]

**NARRATION:** That matters because an upgrade is exactly when settings quietly change.
[[+ step=2]]
A result field that was required can become optional again,
[[+ step=3]]
an audit flag can be missed in a configuration export,
[[+ step=4]]
or a report can point at a table that has moved.
[[+ step=5]]
Writing the settings down as requirements turns them into test cases,
[[+ step=6]]
and the trial request becomes the final acceptance test for the upgrade as well.

[[T14 timeline | id=S46 | text="Three things to keep" | brief="Upgraded v3.1 (built from the script facts): closing timeline: the three lessons in the order the project applied them" | milestones="First: fix the hierarchy; Then: one record per door, history linked; Before you need it: switch on audit, and record the date it went on" | motion="line draws (linear); milestones pop as named; now marker slides" | upgraded_v3.1=yes | est="11:54.4-12:12.6 (18 s)"]]

**NARRATION:** So fix the hierarchy first.
Keep one record per door, with the history linked.
[[+ step=2]]
And switch on audit before you need it.
[[+ step=3]]
The article on the topic page at scaitechs.com has the full worked example,
[[+ step=4]]
including the profiling queries and the scoring table.
[[KT kinetic | id=X07 | text="Close" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="12:12.6-12:17.5 (5 s)"]]
Next in the series: verifying an asset register during an FM mobilisation.

[[EC end_card | id=S47 | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | brief="End card (house style)" | disclaimer="General information only, not professional advice. Examples are synthetic. SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice." | ai_notice="Ada is an AI-generated presenter. The voice is synthetic." | beats=1.5;3.0;4.5 | motion="end card elements slide in staggered; disclaimer and AI-presenter label" | est="12:17.5-12:39.9 (22 s)"]]

**NARRATION:** Thank you for watching this episode.
The presenter and voice are AI-generated, and Saltmere Homes is invented.
[[+ step=2]]
This video is general information only, not professional or legal advice, as at December twenty twenty-six.
[[+ step=3]]
SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice,
[[+ step=4]]
and all companies, people, sites and figures are synthetic.



## Self-check against Visual Standard v3 (generated by j09_validate.py)

| # | Rule (Visual Standard v3, long format) | Required | This file | Result |
|---|---|---|---|---|
| 1 | Narration identical to source (turns, order, words) | 0 differences | 37/37 turns, 0 differences | PASS |
| 2 | Speaker labels use presenter / [FRENCH or SPANISH CHALLENGER] | 0 | 0 legacy labels | PASS |
| 3 | Runtime (long 10 to 14.5 min) | 10:00 to 14:30 | 12:39.9 | PASS |
| 4 | Max seconds with no visual change | <= 12 s | 8.9 s (at 1:23.9) | PASS |
| 5 | Max static seconds in first 30 s | <= 4 s | 3.7 s | PASS |
| 6 | Hook: first visual + spoken line within 5 s | T01 at 0 s, speech < 5 s | T01 at 0.0 s; speech at 0.0 s | PASS |
| 7 | Title slide within 5 to 8 s of start, max 4 s | start <= 8 s, <= 4 s | 0:02.5 1.7 s | PASS |
| 8 | Animated diagrams that build (T04, T05, T10) | >= 4 | 10 | PASS |
| 9 | Animated charts or counters (T08, T09) | >= 3 | 3 | PASS |
| 10 | Photos or B-roll (licence-safe) | >= 6 | 13 | PASS |
| 11 | Code / SQL highlight panels (T12) | >= 2 (technical topics) | 0 (N/A: non-code topic, source has no code/SQL on screen; none invented) | PASS |
| 12 | Comparison tables or matrices (T06, T07) | >= 2 | 3 | PASS |
| 13 | Timeline or process animations (T14) | >= 1 | 2 | PASS |
| 14 | Kinetic typography key points (KT) | >= 6 | 6 | PASS |
| 15 | Picture-in-picture presenter moments | >= 3 | 8 | PASS |
| 16 | Challenger question cards (T15) | >= 2 | 6 | PASS |
| 17 | Distinct layout templates (T01-T15) | >= 8 | 11 (T01, T02, T03, T04, T05, T07, T08, T09, T13, T14, T15) | PASS |
| 18 | Same template twice in a row (chapter wipes ignored) | 0 | 0 | PASS |
| 19 | Largest template share of runtime | < 25% | PH 22.9% | PASS |
| 20 | Visual changes per minute (worst minute) | >= 6 | 11 (average 13) | PASS |
| 21 | Max gap between pattern interrupts | <= 75 s | 50 s | PASS |
| 22 | Every scene on screen at least 1.5 s (no zero-length scenes) | 0 | 0 short | PASS |
| 23 | Kinetic typography scenes max 6 s | 0 | 0 over | PASS |
| 24 | Kinetic typography max 6 words on screen | 0 | 0 over | PASS |
| 25 | Full-bleed photo / B-roll per chapter (close excluded) | every content chapter | 8/8 chapters | PASS |
| 26 | Lint: product names in full, DB names in capitals | clean | clean | PASS |
| 27 | Lint: no retired names or unapproved challenger names | none | none | PASS |

Overall: **PASS** (27/27). Estimated runtime 12:39.9 (145 words a minute plus reading holds; the factory's word timestamps replace these estimates). Scenes: 63. Template share of runtime: PH 22.8%, T03 19.6%, T04 15.5%, T07 7.6%, T13 7.5%, T05 5.9%, T14 5.8%, T15 3.6%, KT 3.4%, EC 2.9%, T08 2.0%, T02 1.2%, T09 0.9%, CW 0.7%, T01 0.3%, TS 0.3%.

### Open points for this file
- Ada slide-narration voice: open decision (Flavio). Ada on camera = HeyGen Antonia, never cloned.
- Challenger names not approved: [FRENCH CHALLENGER] / [SPANISH CHALLENGER], provisional voices Gemini Puck / Leda.
- v3.1 upgrade: 4 of 4 former "Derived from narration" scenes now carry concrete visuals (upgraded_v3.1=yes). Gemini visual-check requests queued earlier were built on v3.0: re-queue for v3.1. The Gemini visual rubric and the Claude frame check still apply before render.

### Peer review P2 (21 Dec 2026)
- Re-validated after peer-review fixes: 27/27 PASS (j09_validate.py, presenter Ada). Changes: narration aligned word for word with the new script version; spoken episode number removed (episode six) - house rule, no episode numbers in public content; Go-Live capitalised where used as a noun; est timings re-stamped; j09_validate.py presenter Ada 27/27 PASS
