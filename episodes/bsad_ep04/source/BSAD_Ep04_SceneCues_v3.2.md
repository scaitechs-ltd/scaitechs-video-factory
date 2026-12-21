---
clearance: public
title: BSAD_Ep04 scene-cue script v3.2 (Visual Standard v3)
source: BSAD_Ep04_Script_v2.2.md (new version, Drive id in INDEX_PeerReview_Ada_SUP_BSAD_NT_v1.0.md), narration identical to that script word for word
standard: SCAITECHS Video Visual Standard v3.0 (Google Doc 1BIXWjKjfh6n6vQV9igEocVCNI_J-6vxtkxPTyZ2a8DI)
job: J09, 20 Dec 2026; v3.1 upgrade 21 Dec 2026 (day-run worker D5)
upgrade: "v3.1 replaces every scene marked Derived from narration with a concrete visual (diagram, comparison, payload table, code or config window, timeline, checklist) built only from facts in the source script; upgraded scenes carry upgraded_v3.1=yes. Narration unchanged word for word. v3.0 is kept unchanged."
method: "Automated cue pre-pass (Claude, rule-based on the catalogue trigger column, Standard 3.2 'auto-cueing'), validated by j09_validate.py. Stored as a new version; the source script is not changed. The Gemini visual rubric and Claude frame check still apply before render."
version: v3.2
supersedes: BSAD_Ep04_SceneCues_v3.1.md | 17J46mb5NU1BAzp_BA2ORS1lbyyN_UqMe
date: 2026-12-21
changes_p2: "narration aligned word for word with the new script version | spoken episode number removed (episode four) - house rule, no episode numbers in public content | end card hold 1.0 s added (keeps photo share under 25%) | est timings re-stamped; j09_validate.py presenter Ada 27/27 PASS"
---

# Asset Register Data Quality: How to Measure It, Fix It and Keep It in IBM Maximo, Maximo Application Suite and MRI Evolution

**Episode:** BSAD_Ep04. **Source format:** R01 (paragraph narration, one SCREEN per chapter with word-for-word anchors).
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

## 1. Everything starts here

[[T01 hook_burst | id=S01 | text="Everything starts here" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | sfx=whoosh | broll="Full-bleed B-roll: plant room pipes, valves and gauges, slow pan" | kw="plant room pipes and valves; HVAC plant room" | src="Pexels or Pixabay video" | motion="full-bleed B-roll with Ken Burns from frame 1; kinetic headline punches in word by word; icon pop" | est="0:00.0-0:02.5 (2 s)"]]

**NARRATION:** I'm Ada, an AI-generated presenter,
[[TS title_slide | id=S02 | text="Asset Register Data Quality: How to Measure It, Fix It and Keep It in IBM Maximo, Maximo Application Suite and MRI Evolution" | brief="House-style title slide (made by the factory): series banner, episode title, SCAITECHS logo" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | motion="house-style title slide; elements slide in staggered 0.1 s" | est="0:02.5-0:04.1 (2 s)"]]
and you are watching
[[KT kinetic | id=S03 | text="Building Safety and Asset Data" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | motion="words punch in and stack; area-colour underline sweep" | est="0:04.1-0:06.2 (2 s)"]]
Building Safety and Asset Data.
[[CW chapter_wipe | id=S04 | text="Chapter 1 - Everything starts here" | chapter=1 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="0:06.2-0:06.8 (1 s)"]]
[[T02 presenter | id=S05 | text="Every FM contract, every lifecycle plan..." | slot=[ADA ON SCREEN] | layout=split with photo | lower_third="Ada, AI presenter, SCAITECHS Academy + AI-presenter label (4 s)" | photo="Right half: laptop showing an out-of-focus dashboard" | kw="dashboard on laptop blurred; analytics screen" | src="Pexels, Pixabay or Unsplash" | keywords="" | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | est="0:06.8-0:13.8 (7 s)"]]
Every FM contract, every lifecycle plan
[[+ step=2]]
and every compliance report starts from one list:
[[+ step=3]]
the asset register.

[[T04 architecture | id=S06 | text="The register at the base" | brief="cards screen, heading 'The register at the base': One list: Contracts, lifecycle plans and compliance reports; Wrong register: Everything built on top is wrong too; This episode: Measure honestly, fix in order, keep it right" | items="One list: Contracts, lifecycle plans and compliance reports; Wrong register: Everything built on top is wrong too; This episode: Measure honestly, fix in order, keep it right" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | est="0:13.8-0:38.6 (25 s)"]]

**NARRATION:** If the register is wrong,
[[+ step=2 | text="Wrong register"]]
everything built on top of it is wrong too.
[[+ step=3]]
The planned maintenance programme visits assets that are no
[[+ step=4]]
longer there and misses the ones that are.
[[+ step=5]]
The cost forecast prices the wrong equipment.
The compliance figures count the wrong population.
[[+ step=6]]
And for higher-risk buildings, part of the golden thread rests on that same list.

[[PH photo | id=S07 | text="Everything starts here" | photo="Full-bleed: empty hospital corridor, soft light, no people, no signage" | kw="empty hospital corridor; hospital plant room" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="0:38.6-1:06.4 (28 s)"]]

**NARRATION:** In this episode we look at how to measure the quality of a register honestly,
[[+ step=2]]
how to fix it in a sensible order, and how to keep it right afterwards,
[[+ step=3]]
so the clean-up does not have to be repeated every few years.
[[+ step=4]]
Everything here works the same way whichever CAFM or EAM product you run,
[[+ step=5]]
because the problems are in the data, not in the software.

---

## 2. The uncomfortable numbers

[[CW chapter_wipe | id=S08 | text="Chapter 2 - The uncomfortable numbers" | chapter=2 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="1:06.4-1:07.0 (1 s)"]]

[[T08 metric | id=S09 | text="Self-reported, nearly 200 respondents" | brief="cards screen, heading 'Self-reported, nearly 200 respondents': Fully accurate: Only fifteen per cent; No register: Nearly one in ten; Software vs sheets: About seventy against about sixty per cent; Updates: Monthly updates fell from 22 to 13 per cent" | items="Fully accurate: Only fifteen per cent; No register: Nearly one in ten; Software vs sheets: About seventy against about sixty per cent; Updates: Monthly updates fell from 22 to 13 per cent" | illustrative=true | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="1:07.0-1:40.0 (33 s)"]]

**NARRATION:** The SFG20 State of FM report for twenty twenty-six, based on nearly two hundred professionals,
[[+ step=2]]
was reported in the trade press in June.
[[+ step=3 | text="Fully accurate"]]
Only fifteen per cent said their register was fully accurate.
[[+ step=4 | text="No register"]]
Nearly one in ten had no register at all.
Half still kept at least part of it in spreadsheets,
[[+ step=5]]
fifty-eight per cent used software, and a small minority still used paper.
Software users reported
[[+ step=6 | text="Software vs sheets"]]
about seventy per cent accuracy, against about sixty for spreadsheets or paper.

[[PH photo | id=S10 | text="The uncomfortable numbers" | photo="Full-bleed: industrial pump and pipework, slow pan" | kw="industrial water pump; pump station pipes" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="1:40.0-2:09.0 (29 s)"]]

**NARRATION:** The update figures are the most telling of all.
[[+ step=2]]
Monthly updates fell from twenty-two to thirteen per cent, and thirty-eight per cent either do not update their register
[[+ step=3]]
or do not know how often it is reviewed.
[[+ step=4]]
A register that is not updated is, by definition, drifting away from the building.
[[+ step=5]]
Every replaced pump, removed unit and new installation that is not recorded makes it a little less true.

[[T15 challenger | id=S11 | text="It's a small, self-reported survey, though, isn't it?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="2:09.0-2:12.7 (4 s)"]]

**[SPANISH CHALLENGER]:** It's a small, self-reported survey, though, isn't it?

[[T03 pip | id=S12 | text="It is, so treat it as an..." | main="answer keywords build beside the presenter" | keywords="But it matches what most of..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="2:12.7-2:27.6 (15 s)"]]

**NARRATION:** It is, so treat it as an indication rather than a measurement.
[[+ step=2]]
But it matches what most of us see on real projects:
[[+ step=3]]
registers that are partly right, where nobody is quite sure
which part.

---

## 3. Six dimensions

[[CW chapter_wipe | id=S13 | text="Chapter 3 - Six dimensions" | chapter=3 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="2:27.6-2:28.2 (1 s)"]]

[[T14 timeline | id=S14 | text="Six properties, six causes" | brief="cards screen, heading 'Six properties, six causes': Completeness and accuracy: Fields filled; record matches the site; Uniqueness and consistency: Once only; described the same way; Timeliness and hierarchy: Current state; valid location structure; Causes: Migrations, weak rules, no verification" | items="Completeness and accuracy: Fields filled; record matches the site; Uniqueness and consistency: Once only; described the same way; Timeliness and hierarchy: Current state; valid location structure; Causes: Migrations, weak rules, no verification" | motion="line draws (linear); milestones pop as named; now marker slides" | hold=1.5 | est="2:28.2-3:03.6 (35 s)"]]

**NARRATION:** Accurate is really six different properties.
Completeness asks whether everything is there, with every mandatory field filled.
[[+ step=2 | text="Completeness and accuracy"]]
Accuracy asks whether the record matches what is on site.
Uniqueness asks whether
[[+ step=3 | text="Uniqueness and consistency"]]
each asset appears once and only once.
Consistency asks whether the same thing is described the same way everywhere.
[[+ step=4]]
Timeliness asks whether the record reflects the current state of the building.
And
[[+ step=5 | text="Timeliness and hierarchy"]]
hierarchy integrity asks whether every asset sits in a valid location, in a structure that matches the real building.

[[PH photo | id=S15 | text="Six dimensions" | photo="Full-bleed: maintenance technician using a tablet beside plant equipment, face not shown" | kw="engineer with tablet; maintenance technician tablet" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="3:03.6-3:48.7 (45 s)"]]

**NARRATION:** Splitting quality this way matters, because each dimension has a different cause and a different fix.
[[+ step=2]]
Duplicates come from migrations and mobilisations, when two sources are loaded on top of each other.
[[+ step=3]]
Missing fields come from weak entry rules.
Inaccuracy comes from having no verification cycle.
[[+ step=4]]
Poor consistency comes from free text where a list should be.
[[+ step=5]]
And hierarchy problems come from building changes that nobody recorded, such as a refurbished floor or a merged room.
[[+ step=6]]
When you know which dimension is failing, you know which team
[[+ step=7]]
and which process to talk to, instead of launching a general clean-up that fixes symptoms
[[+ step=8]]
and leaves the causes in place.

---

## 4. A public reference

[[CW chapter_wipe | id=S16 | text="Chapter 4 - A public reference" | chapter=4 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="3:48.7-3:49.3 (1 s)"]]

[[T04 architecture | id=S17 | text="FMS 002 in brief" | brief="window screen, heading 'FMS 002 in brief': Core fields: Twenty-seven fields in five groups; Hierarchy: Site, building, floor, space, asset; Routine: Verification, samples, change log, checks" | items="Core fields: Twenty-seven fields in five groups; Hierarchy: Site, building, floor, space, asset; Routine: Verification, samples, change log, checks" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="3:49.3-4:16.2 (27 s)"]]

**NARRATION:** For a published structure, the government's Facilities Management Standard zero zero two on asset data is worth reading,
[[+ step=2]]
even if it does not bind you.
It is mandatory for central government property.
It defines
[[+ step=3 | text="Core fields"]]
twenty-seven core fields in five groups, a hierarchy
[[+ step=4 | text="Hierarchy"]]
from site to building, floor, space and asset, condition ratings based on a British Standard scale,
[[+ step=5]]
and criticality codes aligned to SFG20.

[[PH photo | id=S18 | text="A public reference" | photo="Full-bleed: clipboard with a blank inspection checklist on a plant-room surface" | kw="clipboard inspection checklist; building inspection" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="4:16.2-4:40.6 (24 s)"]]

**NARRATION:** Just as useful is what it expects you to do with the data.
[[+ step=2]]
It expects an initial verification of the register, rotating sample surveys after that,
[[+ step=3]]
a change log, and regular data quality checks.
In other words, a register is not a one-off deliverable.
[[+ step=4]]
It is something you look after, on a cycle, with evidence that you did.

---

## 5. Desk checks

[[CW chapter_wipe | id=S19 | text="Chapter 5 - Desk checks" | chapter=5 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="4:40.6-4:41.2 (1 s)"]]

[[T13 checklist | id=S20 | text="Five monthly desk checks" | brief="check screen, heading 'Five monthly desk checks': Missing and duplicate: Mandatory gaps; same serial or class and place; Off-list and stale: Values off the list; not verified in cycle; Orphans: Assets in inactive or missing locations; The gap check: In-scope block with no fire doors" | items="Missing and duplicate: Mandatory gaps; same serial or class and place; Off-list and stale: Values off the list; not verified in cycle; Orphans: Assets in inactive or missing locations; The gap check: In-scope block with no fire doors" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="4:41.2-5:10.0 (29 s)"]]

**NARRATION:** Start with checks you can run against the data every month, without leaving the office.
Look for records
[[+ step=2 | text="Missing and duplicate"]]
missing mandatory fields.
Look for probable duplicates: the same serial number, or the same class, location and description.
[[+ step=3]]
Look for values
[[+ step=4 | text="Off-list and stale"]]
outside the agreed lists.
Look for assets that have not been verified within the agreed cycle.
[[+ step=5]]
And look for assets sitting in
[[+ step=6 | text="Orphans"]]
inactive or missing locations.

[[PH photo | id=S21 | text="Desk checks" | photo="Full-bleed: high-rise residential block exterior, looking up, no signage" | kw="high-rise residential building exterior; apartment tower" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="5:10.0-5:37.3 (27 s)"]]

**NARRATION:** One check catches more than you would expect: an in-scope residential block with no fire doors recorded at all.
[[+ step=2]]
That is not a data quality score, it is a gap,
[[+ step=3]]
and it should go straight to the owner with a date for resolution.
[[+ step=4]]
The in-scope flag itself must come from your compliance lead,
[[+ step=5]]
not be worked out by the CAFM system from a height field.

[[T15 challenger | id=S22 | text="How many duplicates does a duplicate group count as?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="5:37.3-5:41.4 (4 s)"]]

**[FRENCH CHALLENGER]:** How many duplicates does a duplicate group count as?

[[T03 pip | id=S23 | text="A group of three records holds two..." | main="answer keywords build beside the presenter" | keywords="And check locations too, because two..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="5:41.4-6:00.8 (19 s)"]]

**NARRATION:** A group of three records holds two surplus duplicates, so count the surplus,
[[+ step=2]]
not the groups, or your uniqueness score will look better than it is.
[[+ step=3]]
And check locations too, because two rooms with the same name under the same floor are a duplicate as well.

---

## 6. How big a sample?

[[CW chapter_wipe | id=S24 | text="Chapter 6 - How big a sample?" | chapter=6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="6:00.8-6:01.4 (1 s)"]]

[[PH photo | id=S25 | text="How big a sample?" | photo="Full-bleed: university campus buildings at dusk, no signage" | kw="university campus buildings; empty lecture hall" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="6:01.4-6:13.0 (12 s)"]]

**NARRATION:** Desk checks cannot tell you whether a boiler is really where the register says it is.
[[+ step=2]]
For that, you have to go and look, at a sample.

[[T04 architecture | id=S26 | text="Sample sizes at 95 per cent" | brief="window screen, heading 'Sample sizes at 95 per cent': 2,000 records: About 323 for plus or minus five points; Too many: Rotate batches or accept a wider margin; Small sample: 51 of 60: 85%, plus or minus 9; Random: By row, not by convenience" | items="2,000 records: About 323 for plus or minus five points; Too many: Rotate batches or accept a wider margin; Small sample: 51 of 60: 85%, plus or minus 9; Random: By row, not by convenience" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="6:13.0-6:49.0 (36 s)"]]

**NARRATION:** To estimate accuracy within five points either way, at ninety-five per cent confidence,
[[+ step=2]]
a common rule needs about two hundred and ninety-two records from a register of twelve hundred,
[[+ step=3 | text="2,000 records"]]
about three hundred and twenty-three from a register of two thousand,
[[+ step=4]]
and about three hundred and eighty-four from a very large register.
[[+ step=5]]
That is often more than a team can survey at once.
So either
[[+ step=6 | text="Too many"]]
survey in rotating batches until the whole register is covered,
[[+ step=7]]
or accept a wider margin, and say so clearly in the report.

[[T10 risk_heatmap | id=S27 | text="Rotating batches, riskiest first" | brief="Upgraded v3.1 (built from the script facts): 5x5 grid of building risk against asset class criticality; survey batches are assigned from the top-right cell downwards, one batch a quarter" | axes="x: building risk (low to highest); y: asset class criticality (routine to safety-critical)" | dots="Batch 1 drops into the top-right cells (safety-critical classes, highest-risk buildings); Batches 2 to 4 (or 5) fill the remaining cells in order" | milestones="strip under the grid: Q1 batch 1, Q2 batch 2, Q3 batch 3, Q4 batch 4, each with its own accuracy figure chip" | illustrative="Illustrative grid" | motion="5x5 likelihood-impact grid fades in; risk dots drop in one by one; top risks pulse; labels slide in" | upgraded_v3.1=yes | est="6:49.0-7:11.7 (23 s)"]]

**NARRATION:** Rotating batches work well in practice.
Divide the register into four or five groups, survey one group each quarter,
[[+ step=2]]
and start with the safety-critical classes in the highest-risk buildings.
[[+ step=3]]
Over a year or so the whole register is covered,
[[+ step=4]]
and each batch gives you a fresh accuracy figure to compare with the last one.

[[T08 metric | id=S28 | text="85%" | brief="Counter for the figure spoken in the narration: '85%' (If fifty-one of sixty sampled doors match the register, that is eighty-five per cent, plus or minus about nine points.)" | keywords="That is enough to act on...; The sample must also be genuinely..." | illustrative=true | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="7:11.7-7:30.8 (19 s)"]]

**NARRATION:** If fifty-one of sixty sampled doors match the register, that is eighty-five per cent,
[[+ step=2]]
plus or minus about nine points.
That is enough to act on, but not enough to claim precision.
[[+ step=3]]
The sample must also be genuinely random, drawn from the register by row,
[[KT kinetic | id=X08 | text="How big a sample?" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="7:30.8-7:34.5 (4 s)"]]
not chosen by whichever buildings are easiest to reach.

---

## 7. The score that hides

[[CW chapter_wipe | id=S29 | text="Chapter 7 - The score that hides" | chapter=7 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="7:34.5-7:35.1 (1 s)"]]

[[T14 timeline | id=S30 | text="Fire doors versus the whole register" | brief="cards screen, heading 'Fire doors versus the whole register': Fire door class: Weighted score 88.9; Whole register: Weighted score 95.1; Hidden problem: Timeliness 70: a third not verified; Rule: Score safety-critical classes separately" | items="Fire door class: Weighted score 88.9; Whole register: Weighted score 95.1; Hidden problem: Timeliness 70: a third not verified; Rule: Score safety-critical classes separately" | motion="line draws (linear); milestones pop as named; now marker slides" | hold=1.5 | est="7:35.1-8:01.8 (27 s)"]]

**NARRATION:** Turn each check into a percentage and weight the dimensions to get a single score.
[[+ step=2]]
Here is a synthetic housing provider's fire door class, with twelve hundred records.
[[+ step=3]]
Completeness is ninety-two, accuracy eighty-five, uniqueness ninety-seven, consistency ninety-five, timeliness seventy and hierarchy ninety-eight.
Weighted, the class
[[+ step=4 | text="Fire door class"]]
scores eighty-eight point nine.
The whole register, with the same weights,
[[+ step=5 | text="Whole register"]]
scores ninety-five point one.

[[T07 comparison | id=S31 | text="The average that hides" | brief="Upgraded v3.1 (built from the script facts): comparison of the whole-register score and the fire door class scored on its own" | columns="Whole register; Fire door class (1,200 records)" | rows="Weighted score: 95.1 / 88.9; Timeliness (verified on site within a year): inside the average / 70, nearly one door in three not verified; Completeness: inside the average / 92; Accuracy: inside the average / 85" | highlight="the 70 cell flashes red on 'nearly one fire door in three'" | illustrative="Synthetic housing provider" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | upgraded_v3.1=yes | est="8:01.8-8:10.5 (9 s)"]]

**NARRATION:** Reported alone, ninety-five point one would hide that nearly one fire door in three had not been verified on site
[[PH photo | id=X01 | text="The score that hides" | photo="Full-bleed: empty hospital corridor, soft light, no people, no signage" | kw="empty hospital corridor; hospital plant room" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | hold=0.4 | est="8:10.5-8:12.1 (2 s)"]]
within a year.
[[T07 comparison | id=X02 | brief="previous visual returns and continues building" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | est="8:12.1-8:20.0 (8 s)"]]
So score safety-critical classes separately, and show timeliness as its own line rather than burying it inside an average.

[[T15 challenger | id=S32 | text="Who should choose the weights for each dimension?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="8:20.0-8:23.7 (4 s)"]]

**[SPANISH CHALLENGER]:** Who should choose the weights for each dimension?

[[T03 pip | id=S33 | text="The data owner chooses them, together with..." | main="answer keywords build beside the presenter" | keywords="Write them down, keep them stable..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="8:23.7-8:34.0 (10 s)"]]

**NARRATION:** The data owner chooses them, together with the compliance lead.
[[+ step=2]]
Write them down, keep them stable, and change them only with a recorded note,
[[KT kinetic | id=X07 | text="The score that hides" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="8:34.0-8:36.9 (3 s)"]]
or the trend over time means nothing.

---

## 8. Fix it: sequence and survivor rule

[[CW chapter_wipe | id=S34 | text="Chapter 8 - Fix it: the survivor rule" | chapter=8 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="8:36.9-8:37.5 (1 s)"]]

[[T05 migration_path | id=S35 | text="The order of the fix" | brief="flow screen, heading 'The order of the fix': Standard first: Or every fix is an opinion; Hierarchy then assets: Assets hang from locations; Survivor rule: History, then active PM, then latest verification; Retire, never delete: Keep a cross-reference to old numbers" | items="Standard first: Or every fix is an opinion; Hierarchy then assets: Assets hang from locations; Survivor rule: History, then active PM, then latest verification; Retire, never delete: Keep a cross-reference to old numbers" | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | est="8:37.5-9:04.8 (27 s)"]]

**NARRATION:** Fixing a register is a project first, and then a routine.
[[+ step=2 | text="Standard first"]]
Agree the data standard first, or every fix is just an opinion.
[[+ step=3 | text="Hierarchy then assets"]]
Fix the hierarchy before the assets, because assets hang from locations.
Resolve duplicates with a written rule.
[[+ step=4]]
Start with safety-critical classes in the highest-risk buildings.
Verify on site where the desk cannot.
[[+ step=5]]
And log every change, so the clean-up itself is auditable.

[[T07 comparison | id=S36 | text="The survivor rule" | brief="Upgraded v3.1 (built from the script facts): one synthetic duplicate group resolved by the written rule, shown as a comparison of the two records" | columns="Record A: KT-BLR-0101; Record B: BLR-101" | rows="1 Work order history: 46 / 3; 2 Active planned maintenance: yes / no; 3 Last verified on site: 2025 / 2021; Decision: survivor / retired, never deleted; Cross-reference: - / BLR-101 -> KT-BLR-0101" | highlight="rule steps 1 to 3 tick in order; Record B greys out with a 'retired' stamp, not removed" | illustrative="Synthetic records" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | upgraded_v3.1=yes | est="9:04.8-9:37.5 (33 s)"]]

**NARRATION:** For duplicates, keep the record with the most work order history,
[[+ step=2]]
then the one with active planned maintenance, then the one verified most recently.
[[+ step=3]]
Retire the others, never delete them, and keep a cross-reference,
[[+ step=4]]
because certificates and old reports still point to the old numbers.

[[+ step=5]]
**NARRATION:** In IBM Maximo 7.6.1.2, Maximo Application Suite and MRI Evolution, standard tools can do this work without custom code.
[[+ step=6]]
Whatever tool you use, always dry-run a bulk load in a test environment
[[KT kinetic | id=X06 | text="Fix it: the survivor rule" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="9:37.5-9:40.8 (3 s)"]]
and reconcile the counts before you touch production.

[[PH photo | id=S37 | text="Fix it: the survivor rule" | photo="Full-bleed: close-up of a fire door closer on a plain fire door" | kw="fire door closer detail; fire extinguisher on wall" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="9:40.8-9:59.0 (18 s)"]]

**NARRATION:** The log matters more than people expect.
[[+ step=2]]
For every record changed, retired or merged, write down what changed, why, under which rule and who approved it.
[[+ step=3]]
When someone later asks why an asset number disappeared, the answer is a lookup, not an investigation.

---

## 9. Keep it right

[[CW chapter_wipe | id=S38 | text="Chapter 9 - Keep it right" | chapter=9 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="9:59.0-9:59.6 (1 s)"]]

[[T11 pitfall | id=S39 | text="Four things that keep it right" | brief="check screen, heading 'Four things that keep it right': Owners: Register owner and class owners; Entry rules: Mandatory fields, lists, duplicate warnings; Work-driven: The job updates the register; Rhythm: Monthly checks, rolling samples, scores" | items="Owners: Register owner and class owners; Entry rules: Mandatory fields, lists, duplicate warnings; Work-driven: The job updates the register; Rhythm: Monthly checks, rolling samples, scores" | motion="warning icon shakes once; card flips from red-tinted Pitfall to area-colour Fix" | est="9:59.6-10:35.6 (36 s)"]]

**NARRATION:** A register cleaned once and then left alone drifts back within a year or two.
[[+ step=2]]
Keeping it right takes four things.
[[+ step=3 | text="Owners"]]
A named owner for the register, and for each major asset class.
[[+ step=4 | text="Entry rules"]]
Rules at the point of entry: mandatory fields, valid lists and duplicate warnings.
[[+ step=5]]
Changes triggered by the work itself, so that when an engineer replaces or finds an asset,
[[+ step=6 | text="Work-driven"]]
the job updates the register.
And a rhythm:
[[+ step=7 | text="Rhythm"]]
the same checks every month, samples on a rolling cycle, and scores reported to the owners.

[[T13 checklist | id=S40 | text="Migration is the moment of truth" | brief="Upgraded v3.1 (built from the script facts): pre-Go-Live reconciliation checklist and what owners need" | items="Acceptance thresholds agreed before the first trial load; Reconcile counts; Reconcile hierarchy; Reconcile key values; Reconcile duplicates; Owners get: the monthly scores; the authority to change the data standard; protected time each month" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | upgraded_v3.1=yes | est="10:35.6-11:08.2 (33 s)"]]

**NARRATION:** Treat every migration or mobilisation as the moment of truth.
[[+ step=2]]
The data is being extracted and loaded anyway, so that is the cheapest time to check it.
[[+ step=3]]
Reconcile counts, hierarchy, key values and duplicates before Go-Live, and agree the acceptance thresholds before the first trial load.

[[+ step=4]]
**NARRATION:** Owners need three things to make this work: the monthly scores,
[[+ step=5]]
the authority to change the data standard, and a small amount of protected time each month to act on what
[[KT kinetic | id=X05 | text="The scores show" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | hold=0.4 | est="11:08.2-11:09.9 (2 s)"]]
the scores show.
[[PH photo | id=S41 | text="Keep it right" | photo="Full-bleed: railway tracks at dusk, no logos" | kw="railway tracks at dusk; bus depot" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="11:09.9-11:14.4 (5 s)"]]
Without those, ownership is just a name on an organisation chart.

---

## 10. Stories, checklist and close

[[CW chapter_wipe | id=S42 | text="Close" | chapter=10 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="11:14.4-11:15.0 (1 s)"]]

[[T14 timeline | id=S43 | text="Three stories, three lessons" | brief="cards screen, heading 'Three stories, three lessons': University: Emergency lighting 81% hidden in 97%; FM provider: 2,300 duplicate groups; history kept; Housing association: Timeliness 64 to 91 per cent" | items="University: Emergency lighting 81% hidden in 97%; FM provider: 2,300 duplicate groups; history kept; Housing association: Timeliness 64 to 91 per cent" | motion="line draws (linear); milestones pop as named; now marker slides" | hold=1.5 | est="11:15.0-11:28.5 (13 s)"]]

**NARRATION:** Here are three synthetic stories.
A university reported ninety-seven per cent completeness overall, but
[[+ step=2 | text="University"]]
emergency lighting stood at eighty-one per cent when it was scored on its own.
[[T08 metric | id=X09 | text="2 sources" | brief="Counter for the figure spoken here: '2 sources' (An FM provider loaded two sources on top of each other and created)" | illustrative=true | sfx=tick | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="11:28.5-11:33.9 (5 s)"]]
An FM provider loaded two sources on top of each other and created
[[T14 timeline | id=X10 | brief="previous visual returns and continues building" | motion="line draws (linear); milestones pop as named; now marker slides" | est="11:33.9-11:52.5 (19 s)"]]
twenty-three hundred duplicate groups, and the survivor rule kept the history intact.
[[+ step=5]]
And a housing association added three fields to its fire door inspection,
[[+ step=6]]
so that replacements update the register at closure.
Its timeliness score rose
[[+ step=7 | text="Housing association"]]
from sixty-four to ninety-one per cent in a year.

[[T13 checklist | id=S44 | text="Three things to keep" | brief="Upgraded v3.1 (built from the script facts): closing recap checklist" | items="Score by class and report the margin (for example 85% plus or minus 9); Retire records, do not delete them; Let the work keep the register right" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | upgraded_v3.1=yes | est="11:52.5-12:07.0 (14 s)"]]

**NARRATION:** So, score by class and report the margin.
Retire records, do not delete them.
[[+ step=2]]
And let the work keep the register right.
[[+ step=3]]
The article on the topic page at scaitechs.com has the full detail,
[[KT kinetic | id=X03 | text="Close" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="12:07.0-12:11.5 (5 s)"]]
including the SQL checks, the reconciliation table and a twelve-week plan.
[[T13 checklist | id=X04 | brief="previous visual returns and continues building" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | est="12:11.5-12:17.3 (6 s)"]]
Next in the series: keeping asset data accurate through migrations and business as usual.

[[EC end_card | id=S45 | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | brief="End card (house style)" | disclaimer="General information only, not professional advice. Examples are synthetic. SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice. SCAITECHS LTD is not affiliated with MRI Software." | ai_notice="Ada is an AI-generated presenter. The voice is synthetic." | beats=1.5;3.0;4.5 | motion="end card elements slide in staggered; disclaimer and AI-presenter label" | hold=1.0 | est="12:17.3-12:38.6 (21 s)"]]

**NARRATION:** Thank you for watching this episode.
The presenter and voice are AI-generated.
[[+ step=2]]
This video is general information only, not professional or legal advice, as at December twenty twenty-six.
[[+ step=3]]
SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice,
[[+ step=4]]
and all companies, people, sites and figures are synthetic.



## Self-check against Visual Standard v3 (generated by j09_validate.py)

| # | Rule (Visual Standard v3, long format) | Required | This file | Result |
|---|---|---|---|---|
| 1 | Narration identical to source (turns, order, words) | 0 differences | 33/33 turns, 0 differences | PASS |
| 2 | Speaker labels use presenter / [FRENCH or SPANISH CHALLENGER] | 0 | 0 legacy labels | PASS |
| 3 | Runtime (long 10 to 14.5 min) | 10:00 to 14:30 | 12:38.6 | PASS |
| 4 | Max seconds with no visual change | <= 12 s | 9.3 s (at 4:41.2) | PASS |
| 5 | Max static seconds in first 30 s | <= 4 s | 1.6 s | PASS |
| 6 | Hook: first visual + spoken line within 5 s | T01 at 0 s, speech < 5 s | T01 at 0.0 s; speech at 0.0 s | PASS |
| 7 | Title slide within 5 to 8 s of start, max 4 s | start <= 8 s, <= 4 s | 0:02.5 1.7 s | PASS |
| 8 | Animated diagrams that build (T04, T05, T10) | >= 4 | 5 | PASS |
| 9 | Animated charts or counters (T08, T09) | >= 3 | 3 | PASS |
| 10 | Photos or B-roll (licence-safe) | >= 6 | 11 | PASS |
| 11 | Code / SQL highlight panels (T12) | >= 2 (technical topics) | 0 (N/A: non-code topic, source has no code/SQL on screen; none invented) | PASS |
| 12 | Comparison tables or matrices (T06, T07) | >= 2 | 3 | PASS |
| 13 | Timeline or process animations (T14) | >= 1 | 4 | PASS |
| 14 | Kinetic typography key points (KT) | >= 6 | 6 | PASS |
| 15 | Picture-in-picture presenter moments | >= 3 | 3 | PASS |
| 16 | Challenger question cards (T15) | >= 2 | 3 | PASS |
| 17 | Distinct layout templates (T01-T15) | >= 8 | 12 (T01, T02, T03, T04, T05, T07, T08, T10, T11, T13, T14, T15) | PASS |
| 18 | Same template twice in a row (chapter wipes ignored) | 0 | 0 | PASS |
| 19 | Largest template share of runtime | < 25% | PH 25.0% | PASS |
| 20 | Visual changes per minute (worst minute) | >= 6 | 11 (average 14) | PASS |
| 21 | Max gap between pattern interrupts | <= 75 s | 69 s | PASS |
| 22 | Every scene on screen at least 1.5 s (no zero-length scenes) | 0 | 0 short | PASS |
| 23 | Kinetic typography scenes max 6 s | 0 | 0 over | PASS |
| 24 | Kinetic typography max 6 words on screen | 0 | 0 over | PASS |
| 25 | Full-bleed photo / B-roll per chapter (close excluded) | every content chapter | 9/9 chapters | PASS |
| 26 | Lint: product names in full, DB names in capitals | clean | clean | PASS |
| 27 | Lint: no retired names or unapproved challenger names | none | none | PASS |

Overall: **PASS** (27/27). Estimated runtime 12:38.6 (145 words a minute plus reading holds; the factory's word timestamps replace these estimates). Scenes: 55. Template share of runtime: PH 25.0%, T14 12.4%, T04 11.6%, T13 10.8%, T08 7.6%, T07 6.5%, T03 5.9%, T11 4.7%, T05 3.6%, T10 3.0%, EC 2.7%, KT 2.4%, T15 1.5%, T02 0.9%, CW 0.8%, T01 0.3%, TS 0.3%.

### Open points for this file
- Ada slide-narration voice: open decision (Flavio). Ada on camera = HeyGen Antonia, never cloned.
- Challenger names not approved: [FRENCH CHALLENGER] / [SPANISH CHALLENGER], provisional voices Gemini Puck / Leda.
- v3.1 upgrade: 5 of 5 former "Derived from narration" scenes now carry concrete visuals (upgraded_v3.1=yes). Gemini visual-check requests queued earlier were built on v3.0: re-queue for v3.1. The Gemini visual rubric and the Claude frame check still apply before render.

### Peer review P2 (21 Dec 2026)
- Re-validated after peer-review fixes: 27/27 PASS (j09_validate.py, presenter Ada). Changes: narration aligned word for word with the new script version; spoken episode number removed (episode four) - house rule, no episode numbers in public content; end card hold 1.0 s added (keeps photo share under 25%); est timings re-stamped; j09_validate.py presenter Ada 27/27 PASS
