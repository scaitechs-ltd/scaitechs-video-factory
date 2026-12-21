---
clearance: public
title: BSAD_Ep07 scene-cue script v3.2 (Visual Standard v3)
source: BSAD_Ep07_Script_v2.2.md (new version, Drive id in INDEX_PeerReview_Ada_SUP_BSAD_NT_v1.0.md), narration identical to that script word for word
standard: SCAITECHS Video Visual Standard v3.0 (Google Doc 1BIXWjKjfh6n6vQV9igEocVCNI_J-6vxtkxPTyZ2a8DI)
job: J09, 20 Dec 2026; v3.1 upgrade 21 Dec 2026 (day-run worker D5)
upgrade: "v3.1 replaces every scene marked Derived from narration with a concrete visual (diagram, comparison, payload table, code or config window, timeline, checklist) built only from facts in the source script; upgraded scenes carry upgraded_v3.1=yes. Narration unchanged word for word. v3.0 is kept unchanged."
method: "Automated cue pre-pass (Claude, rule-based on the catalogue trigger column, Standard 3.2 'auto-cueing'), validated by j09_validate.py. Stored as a new version; the source script is not changed. The Gemini visual rubric and Claude frame check still apply before render."
version: v3.2
supersedes: BSAD_Ep07_SceneCues_v3.1.md | 1ZMsOKGWMxYHmbCOg6I56uypuoIyuL-kq
date: 2026-12-21
changes_p2: "narration aligned word for word with the new script version | spoken episode number removed (episode seven) - house rule, no episode numbers in public content | Go-Live capitalised where used as a noun | est timings re-stamped; j09_validate.py presenter Ada 27/27 PASS"
---

# Worked Example: Asset Register Verification During an FM Mobilisation in MRI Evolution

**Episode:** BSAD_Ep07. **Source format:** R01 (paragraph narration, one SCREEN per chapter with word-for-word anchors).
**Area:** Area 1, CAFM / EAM. **Presenter:** Ada (AI-generated presenter, labelled as AI on screen; on camera HeyGen Antonia, never cloned). **Slide-narration voice:** OPEN DECISION for Flavio (Ada's narration voice is not chosen yet); any "Voice" line in the source header is history only.
**Challengers:** [FRENCH CHALLENGER] (young French man, provisional voice Gemini Puck) and [SPANISH CHALLENGER] (young Spanish woman, provisional voice Gemini Leda). Names not approved. The first challenger follows the J13 allocation; the two then alternate.
**Accent colour:** MRI Evolution dark green #1B5E3A (light #3E8E63). Neutrals: deep navy #0B1726, off-white #F5F7FA, mid grey #6B7785. Fonts Inter / JetBrains Mono. Icons Lucide, 2 px line.
**Format:** long, 16:9 master 1920x1080. **Code panels:** code_na=true (the source has 1 code/SQL visual(s); none invented, as the topic is not code-centred).

## How to read this file

- Spoken text is unchanged from the source. Labels: `NARRATION` = presenter voice-over; `ADA` lines keep the label `ADA`; challenger questions (`CHALLENGER` / `QUESTION`) become `[FRENCH CHALLENGER]` or `[SPANISH CHALLENGER]`. A paragraph or sentence may continue over several lines where a cue marks the trigger word; it is spoken as one.
- Cues are in double square brackets on their own line and are stripped before TTS (Standard 3.2). A scene cue opens a scene that lasts until the next one; `[[+ step=n]]` is a build step on the next word (for R01 sources, steps fire on the SCREEN anchor phrases). `brief` keeps the source's ON SCREEN / SCREEN content (its labels are the on-screen text); "Derived from narration" marks scenes added because the source had no visual there. `est` = estimated time at 145 words a minute plus reading holds.
- **v3.1:** scenes with `upgraded_v3.1=yes` replace the v3.0 placeholder scenes that were marked "Derived from narration". Their fields (nodes, edges, columns, rows, payload, code, milestones, items) are the on-screen content. Figures in them are either spoken in the script or labelled synthetic or illustrative on screen; names in payloads are fictional.
- Numbers on counters and charts are only figures spoken in the script or its synthetic scenarios, labelled "illustrative" on screen. No new figures are invented.
- **Asset policy for every photo and B-roll brief (Standard 3.4):** source from Pexels, Pixabay or Unsplash only (free licences, no attribution required; credit anyway in the description). Log URL, author, licence and download date in assets/manifest.csv. No logos or trademarks, no identifiable people in endorsing or sensitive contexts, no real client sites or names, no editorial-only images, no AI images that imitate product screens. Every photo moves (Ken Burns or gentle pan).
- Chapter bar on every frame except the title slide, full-frame presenter open and close, and end card.

---

## 1. Twelve weeks, seventeen spreadsheets

[[T01 hook_burst | id=S01 | text="12 weeks, 17 spreadsheets" | beats=0.8;1.6;2.4;3.2;4.0 | sfx=whoosh | broll="Full-bleed B-roll: laptop with a generic spreadsheet on screen, shallow focus" | kw="spreadsheet on laptop screen; data centre aisle" | src="Pexels or Pixabay video" | motion="full-bleed B-roll with Ken Burns from frame 1; kinetic headline punches in word by word; icon pop" | est="0:00.0-0:02.5 (2 s)"]]

**NARRATION:** I'm Ada, an AI-generated presenter,
[[TS title_slide | id=S02 | text="Worked Example: Asset Register Verification During an FM Mobilisation in MRI Evolution" | brief="House-style title slide (made by the factory): series banner, episode title, SCAITECHS logo" | beats=1.2;2.4 | motion="house-style title slide; elements slide in staggered 0.1 s" | est="0:02.5-0:04.1 (2 s)"]]
and you are watching
[[KT kinetic | id=S03 | text="12 weeks, 17 spreadsheets" | beats=1.0 | motion="words punch in and stack; area-colour underline sweep" | est="0:04.1-0:07.8 (4 s)"]]
Building Safety and Asset Data, with a worked example.
[[CW chapter_wipe | id=S04 | text="Chapter 1 - 12 weeks, 17 spreadsheets" | chapter=1 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="0:07.8-0:08.4 (1 s)"]]
[[T02 presenter | id=S05 | text="Imagine you have just won a..." | slot=[ADA ON SCREEN] | layout=split with photo | lower_third="Ada, AI presenter, SCAITECHS Academy + AI-presenter label (4 s)" | photo="Right half: plant room pipes, valves and gauges, slow pan" | kw="plant room pipes and valves; HVAC plant room" | src="Pexels, Pixabay or Unsplash" | keywords="The champagne is still cold, and..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="0:08.4-0:20.0 (12 s)"]]
Imagine you have just won a five-year FM contract.
[[+ step=2]]
The champagne is still cold,
[[+ step=3]]
and someone hands you the outgoing provider's asset register,
[[+ step=4]]
delivered as seventeen separate spreadsheets.

[[T14 timeline | id=S06 | text="Tamsin Quay Estates, synthetic" | brief="cards screen, heading 'Tamsin Quay Estates, synthetic': Portfolio: 72 buildings including two mixed-use towers; Timescale: Twelve weeks; maintenance from day one; Handover: Seventeen inconsistent spreadsheets; Risk: Day one, every error is yours" | items="Portfolio: 72 buildings including two mixed-use towers; Timescale: Twelve weeks; maintenance from day one; Handover: Seventeen inconsistent spreadsheets; Risk: Day one, every error is yours" | motion="line draws (linear); milestones pop as named; now marker slides" | hold=1.5 | est="0:20.0-0:48.8 (29 s)"]]

**NARRATION:** Our fictional provider, Corvel Facilities,
[[+ step=2]]
has won a hard FM contract for a fictional
[[+ step=3]]
property owner, Tamsin Quay Estates.
There are
[[+ step=4 | text="Portfolio"]]
seventy-two buildings: forty-one offices, twenty-six retail units, a logistics shed,
[[+ step=5]]
two ancillary buildings, and two mixed-use towers with flats above commercial floors.
[[+ step=6]]
Corvel runs MRI Evolution as its CAFM system.
It has
[[+ step=7 | text="Timescale"]]
twelve weeks to be ready, with planned maintenance running from day one.

[[PH photo | id=S07 | text="12 weeks, 17 spreadsheets" | photo="Full-bleed: clipboard with a blank inspection checklist on a plant-room surface" | kw="clipboard inspection checklist; building inspection" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="0:48.8-1:10.7 (22 s)"]]

**NARRATION:** The handover spreadsheets are inconsistent, partly out of date, and classified in a different way from Corvel's standard.
[[+ step=2]]
Some columns are blank, colours mean different things on different tabs,
[[+ step=3]]
and some cells simply say see notes, with no notes anywhere.
[[+ step=4]]
Nobody at the outgoing provider is available to explain any of it.

[[T15 challenger | id=S08 | text="Can't we just load it and tidy up after Go-Live?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="1:10.7-1:15.3 (5 s)"]]

**[FRENCH CHALLENGER]:** Can't we just load it and tidy up after Go-Live?

[[T03 pip | id=S09 | text="You could do that, and many providers..." | main="answer keywords build beside the presenter" | keywords="But on day one you would..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="1:15.3-1:31.4 (16 s)"]]

**NARRATION:** You could do that, and many providers do.
[[+ step=2]]
But on day one you would own every duplicate, every missing asset
[[+ step=3]]
and every wrong date as if they were your own mistakes,
because from day one, contractually, they are.

---

## 2. Who is responsible for what

[[CW chapter_wipe | id=S10 | text="Chapter 2 - Who is responsible for what" | chapter=2 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="1:31.4-1:32.0 (1 s)"]]

[[T07 comparison | id=S11 | text="As at December 2026, England" | brief="cards screen, heading 'As at December 2026, England': Towers: Higher-risk: 18 m or 7 storeys, with homes; Owner: Principal accountable person for each tower; Corvel: Contractor whose records support the thread; Other buildings: Same standard, effort scaled to risk" | items="Towers: Higher-risk: 18 m or 7 storeys, with homes; Owner: Principal accountable person for each tower; Corvel: Contractor whose records support the thread; Other buildings: Same standard, effort scaled to risk" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | hold=1.5 | est="1:32.0-2:08.3 (36 s)"]]

**NARRATION:** First, the roles, because they shape everything else.
[[+ step=2 | text="Towers"]]
Both towers are over eighteen metres with flats inside, so they are higher-risk buildings.
In this synthetic scenario,
[[+ step=3 | text="Owner"]]
the owner is the principal accountable person for each tower.
[[+ step=4 | text="Corvel"]]
Corvel is a contractor, not an accountable person.
[[+ step=5]]
But the owner will rely on Corvel's records for its golden thread information,
[[+ step=6]]
which must be kept digitally, securely, and be available on request.
[[+ step=7]]
The Building Safety Regulator, a standalone body since January twenty twenty-six, can ask for it.

[[PH photo | id=S12 | text="Who is responsible for what" | photo="Full-bleed: high-rise residential block exterior, looking up, no signage" | kw="high-rise residential building exterior; apartment tower" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="2:08.3-2:38.0 (30 s)"]]

**NARRATION:** So the two towers set the standard of evidence for the whole mobilisation.
[[+ step=2]]
And the contract should say exactly what the owner receives from Corvel,
[[+ step=3]]
in what format, and how often, so that nobody discovers the gap on the day the regulator asks.
[[+ step=4]]
In this example the contract schedule names the extract, the fields in it,
[[+ step=5]]
the frequency, and the format of the final export at the end of the contract.

[[T15 challenger | id=S13 | text="And what about the other seventy buildings?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="2:38.0-2:41.3 (3 s)"]]

**[SPANISH CHALLENGER]:** And what about the other seventy buildings?

[[T03 pip | id=S14 | text="Those buildings are outside that regime, but..." | main="answer keywords build beside the presenter" | keywords="They get the same data standard..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="2:41.3-3:02.8 (22 s)"]]

**NARRATION:** Those buildings are outside that regime, but fire safety law still applies to every one of them.
[[+ step=2]]
They get the same data standard as the towers, with the verification effort scaled to the risk,
[[+ step=3]]
and that distinction is written into the mobilisation plan so it is a decision,
not an accident.

---

## 3. Profile in week one

[[CW chapter_wipe | id=S15 | text="Chapter 3 - Profile in week one" | chapter=3 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="3:02.8-3:03.4 (1 s)"]]

[[T04 architecture | id=S16 | text="Week-one profile, synthetic" | brief="window screen, heading 'Week-one profile, synthetic': Volume: 21,600 rows; nearly 1,000 with no building; Types: 1,720 different descriptions; Duplicates and age: About 3,000 identical; 5,000 stale; Personal data: 212 rows cleansed in staging" | items="Volume: 21,600 rows; nearly 1,000 with no building; Types: 1,720 different descriptions; Duplicates and age: About 3,000 identical; 5,000 stale; Personal data: 212 rows cleansed in staging" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="3:03.4-3:31.1 (28 s)"]]

**NARRATION:** In week one, every spreadsheet goes into one staging table, and it gets profiled before anyone designs a load.
[[+ step=2]]
The results are sobering for everyone involved.
There are
[[+ step=3 | text="Volume"]]
twenty-one thousand six hundred rows.
Nearly a thousand have no building at all.
There are
[[+ step=4 | text="Types"]]
seventeen hundred and twenty different ways of describing asset types.
[[+ step=5 | text="Duplicates and age"]]
Almost three thousand rows look identical, with the same description, building and floor.
[[T08 metric | id=X09 | text="2 years" | brief="Counter for the figure spoken here: '2 years' (And more than five thousand have a last service date over two years old.)" | illustrative=true | sfx=tick | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="3:31.1-3:36.9 (6 s)"]]
And more than five thousand have a last service date over two years old.

[[PH photo | id=S17 | text="Profile in week one" | photo="Full-bleed: empty hospital corridor, soft light, no people, no signage" | kw="empty hospital corridor; hospital plant room" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="3:36.9-4:04.6 (28 s)"]]

**NARRATION:** The profile also finds two hundred and twelve rows with a resident's name
[[+ step=2]]
or flat number typed into a description, such as a note that a named resident's door sticks.
[[+ step=3]]
Those are cleansed in staging, before anything goes near the target system.
[[+ step=4]]
Personal data has no place in an asset register.
[[+ step=5]]
Locations stay at floor or space level, and nobody's name travels into the new system.

[[T15 challenger | id=S18 | text="How long does all that profiling take?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="4:04.6-4:07.9 (3 s)"]]

**[FRENCH CHALLENGER]:** How long does all that profiling take?

[[T03 pip | id=S19 | text="It takes a couple of days, with..." | main="answer keywords build beside the presenter" | keywords="It is the cheapest week of..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="4:07.9-4:40.2 (32 s)"]]

**NARRATION:** It takes a couple of days, with a few queries on a staging copy.
[[+ step=2]]
It is the cheapest week of the whole mobilisation, and it shapes every decision that comes after it,
[[+ step=3]]
from the class mapping to the survey plan.

**NARRATION:** The profile also tells you where to send people first.
[[+ step=4]]
The buildings with the most missing locations and the oldest service dates go to the top of the survey list,
[[+ step=5]]
and the towers go there regardless.

---

## 4. Map to the standard, build locations first

[[CW chapter_wipe | id=S20 | text="Chapter 4 - Map, then locations first" | chapter=4 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="4:40.2-4:40.8 (1 s)"]]

[[T14 timeline | id=S21 | text="Classes, then locations" | brief="flow screen, heading 'Classes, then locations': Mapping: Four fire door spellings become one class; Not assets: Taps and basins as space-level tasks; Trace back: Old type text kept as attribute; Locations first: Common parts separable in the towers" | items="Mapping: Four fire door spellings become one class; Not assets: Taps and basins as space-level tasks; Trace back: Old type text kept as attribute; Locations first: Common parts separable in the towers" | motion="line draws (linear); milestones pop as named; now marker slides" | hold=1.5 | est="4:40.8-5:15.4 (35 s)"]]

**NARRATION:** Next, the seventeen hundred and twenty descriptions are mapped to Corvel's standard classes.
[[+ step=2 | text="Mapping"]]
Four different spellings of fire door become one class, with the fire rating held as an attribute.
[[+ step=3 | text="Not assets"]]
Taps and basins are not assets at all, because they are covered by tasks at space level.
[[+ step=4]]
Every class carries a task standard reference and a criticality code.
[[+ step=5]]
Anything that cannot be mapped goes to an engineer for review,
[[+ step=6]]
with a target of zero unmapped rows by week four.

[[T15 challenger | id=S22 | text="Why not keep the old provider's classes, since it would be faster?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="5:15.4-5:20.7 (5 s)"]]

**[SPANISH CHALLENGER]:** Why not keep the old provider's classes, since it would be faster?

[[T03 pip | id=S23 | text="It would be faster this week, but..." | main="answer keywords build beside the presenter" | keywords="Your task standard, your reports and...; Keep the old type text as..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="5:20.7-5:41.0 (20 s)"]]

**NARRATION:** It would be faster this week, but slower for five years.
[[+ step=2]]
Your task standard, your reports and your pricing all hang off your own classes.
[[+ step=3]]
Keep the old type text as a reference attribute, so you can always trace a record back to the spreadsheet
[[+ step=4]]
it came from.

[[PH photo | id=S24 | text="Map, then locations first" | photo="Full-bleed: construction site with crane at dusk, no logos" | kw="construction site crane; building handover" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="5:41.0-6:09.5 (29 s)"]]

**NARRATION:** Then comes the location structure, built before a single asset is loaded.
[[+ step=2]]
Sites, buildings and floors come first, and for the towers, individual spaces as well.
[[+ step=3]]
The common parts are kept separable from the commercial floors,
[[+ step=4]]
so the owner can see exactly the parts it is accountable for.
[[+ step=5]]
Assets hang from locations, so if the locations go in first
[[+ step=6]]
and reconcile cleanly, half your asset problems never happen.

---

## 5. Verify by risk

[[CW chapter_wipe | id=S25 | text="Chapter 5 - Verify by risk" | chapter=5 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="6:09.5-6:10.1 (1 s)"]]

[[T08 metric | id=S26 | text="2 towers" | brief="Counter for the figure spoken in the narration: '2 towers' (Now the site work begins.)" | keywords="Every safety-critical asset in the two...; MRI Software's public product listing mentions...; Everywhere else, the team checks a..." | illustrative=true | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="6:10.1-6:35.0 (25 s)"]]

**NARRATION:** Now the site work begins.
[[+ step=2]]
Every safety-critical asset in the two towers is checked on site for existence, location, identity and condition.
[[+ step=3]]
MRI Software's public product listing mentions native mobile apps, including one for asset verification,
[[+ step=4]]
so confirm what your own licence and release include.
[[+ step=5]]
Everywhere else, the team checks a ten per cent random sample of register rows.

[[PH photo | id=S27 | text="Verify by risk" | photo="Full-bleed: university campus buildings at dusk, no signage" | kw="university campus buildings; empty lecture hall" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="6:35.0-6:52.7 (18 s)"]]

**NARRATION:** In the towers, eleven hundred records were checked.
Nine hundred and thirty-eight were exactly as recorded.
[[+ step=2]]
A hundred and two were in the wrong place, sixty-four could not be found,
[[+ step=3]]
and seventy-six assets were on site but missing from the register altogether.

[[T12 code | id=S28 | text="Two numbers, not one" | brief="code2 screen, heading 'Two numbers, not one': Record accuracy: 938 of about 1,100 checked: 85%; Register completeness: Assets on site the register knew: 93.2%; Missing assets: 76 found on site, not on register" | items="Record accuracy: 938 of about 1,100 checked: 85%; Register completeness: Assets on site the register knew: 93.2%; Missing assets: 76 found on site, not on register" | illustrative=true | motion="editor-style panel slides in; code types in; key lines highlight in sequence" | est="6:52.7-7:13.8 (21 s)"]]

**NARRATION:** That gives two different numbers, and both matter.
[[+ step=2 | text="Record accuracy"]]
Record accuracy asks, of the records we checked, how many were right, and the answer is eighty-five per cent.
[[+ step=3 | text="Register completeness"]]
Register completeness asks, of the assets actually there, how many the register knew about,
[[+ step=4]]
and the answer is ninety-three point two per cent.

[[T15 challenger | id=S29 | text="Why not just report one accuracy figure?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="7:13.8-7:17.1 (3 s)"]]

**[FRENCH CHALLENGER]:** Why not just report one accuracy figure?

[[T03 pip | id=S30 | text="Because one number hides the assets you..." | main="answer keywords build beside the presenter" | keywords="An accurate list that is missing..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="7:17.1-7:30.4 (13 s)"]]

**NARRATION:** Because one number hides the assets you have never heard of.
[[+ step=2]]
An accurate list that is missing seventy-six fire safety assets is not a list you want to defend in front
[[KT kinetic | id=X08 | text="Of an owner or a regulator" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="7:30.4-7:32.8 (2 s)"]]
of an owner or a regulator.

---

## 6. How sure is the sample?

[[CW chapter_wipe | id=S31 | text="Chapter 6 - How sure is the sample?" | chapter=6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="7:32.8-7:33.4 (1 s)"]]

[[T04 architecture | id=S32 | text="Sampling the rest" | brief="window screen, heading 'Sampling the rest': Estimate: 88.2% accurate from 1,770 records; Margin: About plus or minus 1.5 points; Warning: Random by row, not by convenience; Towers: Full check, no interval needed" | items="Estimate: 88.2% accurate from 1,770 records; Margin: About plus or minus 1.5 points; Warning: Random by row, not by convenience; Towers: Full check, no interval needed" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="7:33.4-8:08.6 (35 s)"]]

**NARRATION:** For the other buildings, the sample says
[[+ step=2 | text="Estimate"]]
eighty-eight point two per cent of records are accurate.
But how sure can we be of that figure?
[[+ step=3]]
With a simple random sample of seventeen hundred and seventy records, the ninety-five per cent margin is about
[[+ step=4 | text="Margin"]]
plus or minus one and a half points.
[[+ step=5]]
So the true figure is somewhere between about eighty-seven and ninety per cent.
[[+ step=6]]
That is good enough to plan the corrections, and to tell the owner honestly how far to trust the rest
[[KT kinetic | id=X07 | text="Of the register" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | hold=0.4 | est="8:08.6-8:10.2 (2 s)"]]
of the register.

[[PH photo | id=S33 | text="How sure is the sample?" | photo="Full-bleed: close-up of a fire door closer on a plain fire door" | kw="fire door closer detail; fire extinguisher on wall" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="8:10.2-8:33.4 (23 s)"]]

**NARRATION:** There is one important warning.
[[+ step=2]]
The formula only works if the sample is genuinely random, drawn by row from the register.
[[+ step=3]]
If the surveyors only visit the buildings near the car park,
[[+ step=4]]
the maths still produces a number, but it is the wrong number,
[[+ step=5]]
and it will look just as convincing as the right one.

[[T10 risk_heatmap | id=S34 | text="Certainty where the stakes are highest" | brief="Upgraded v3.1 (built from the script facts): grid of building risk against asset criticality: the tower safety-critical cells are fully verified, everything else carries the sampled estimate" | axes="x: building risk (other buildings to towers); y: asset criticality (routine to safety-critical)" | dots="Top-right cells (towers, safety-critical): every record checked on site, labelled 'no interval needed'; all other cells: random sample, labelled '88.2%, plus or minus about 1.5 points'" | highlight="top-right cells pulse solid area colour on 'every safety-critical record was checked'; the rest fill with a lighter hatched tone on 'an honest estimate everywhere else'" | illustrative="Synthetic estate" | motion="5x5 likelihood-impact grid fades in; risk dots drop in one by one; top risks pulse; labels slide in" | upgraded_v3.1=yes | est="8:33.4-8:47.0 (14 s)"]]

**NARRATION:** In the towers, no interval is needed, because every safety-critical record was checked.
[[+ step=2]]
That is the point of risk-based verification: certainty where the stakes are highest, and an honest estimate everywhere else.

---

## 7. Load in waves, generate the maintenance

[[CW chapter_wipe | id=S35 | text="Chapter 7 - Load in waves" | chapter=7 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="8:47.0-8:47.6 (1 s)"]]

[[T05 migration_path | id=S36 | text="Five waves and a dry run" | brief="flow screen, heading 'Five waves and a dry run': Waves: 1 locations, 2 towers, 3 to 5 the rest; Reconcile: Counts, keys and business checks per wave; Generated PM: From the task standard, not copied; Peak: 1,140 tasks in week one became 310" | items="Waves: 1 locations, 2 towers, 3 to 5 the rest; Reconcile: Counts, keys and business checks per wave; Generated PM: From the task standard, not copied; Peak: 1,140 tasks in week one became 310" | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | est="8:47.6-9:14.5 (27 s)"]]

**NARRATION:** Loading runs in five waves, numbered consecutively.
[[+ step=2 | text="Waves"]]
Wave one is the locations.
Wave two is the verified tower assets.
[[+ step=3]]
Waves three, four and five cover the rest of the estate: offices, then retail and logistics, then late finds.
[[+ step=4 | text="Reconcile"]]
Each wave is reconciled before the next one starts, with counts,
[[+ step=5]]
keys, and business checks such as every tower having its dry riser inlets
and outlets.

[[T07 comparison | id=S37 | text="Generate, don't copy" | brief="Upgraded v3.1 (built from the script facts): comparison of copying the outgoing provider's schedules and generating planned maintenance per class" | columns="Copied from the outgoing provider; Generated per class" | rows="Source of the schedule: the outgoing provider's schedules / the task standard for each class; Last-done dates: carried as found / carried only where verified; Unverified asset: first visit as the old schedule says / baseline inspection that records condition and confirms the asset" | highlight="Generated per class column wins; 'baseline inspection' cell glows as the sentence runs into the next scene" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | upgraded_v3.1=yes | est="9:14.5-9:31.1 (17 s)"]]

**NARRATION:** Planned maintenance is generated per class from the task standard, not copied from the outgoing provider's schedules.
[[+ step=2]]
Last-done dates are carried across only where they were verified.
[[+ step=3]]
Otherwise, the first visit is a baseline inspection, which records the condition
[[PH photo | id=X01 | text="Load in waves" | photo="Full-bleed: laptop with a generic spreadsheet on screen, shallow focus" | kw="spreadsheet on laptop screen; data centre aisle" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="9:31.1-9:34.8 (4 s)"]]
and confirms the asset before the regular cycle begins.

[[T08 metric | id=S38 | text="1,140 tasks" | brief="Counter for the figure spoken in the narration: '1,140 tasks' (Then the team ran a dry run of the first month's work.)" | keywords="The first run put eleven hundred...; Spreading the baseline inspections over eight..." | illustrative=true | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="9:34.8-9:54.2 (19 s)"]]

**NARRATION:** Then the team ran a dry run of the first month's work.
[[+ step=2]]
The first run put eleven hundred and forty tasks into week one, because so many dates were stale.
[[+ step=3]]
Spreading the baseline inspections over eight weeks brought the peak down to three hundred and ten.

[[T15 challenger | id=S39 | text="Isn't spreading them out a compliance risk?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="9:54.2-9:57.5 (3 s)"]]

**[SPANISH CHALLENGER]:** Isn't spreading them out a compliance risk?

[[T03 pip | id=S40 | text="It is a decision, and it should..." | main="answer keywords build beside the presenter" | keywords="A wall of overdue tasks that..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="9:57.5-10:12.4 (15 s)"]]

**NARRATION:** It is a decision, and it should be agreed with the owner
[[+ step=2]]
and the engineering lead, with the safety-critical baselines scheduled first.
[[+ step=3]]
A wall of overdue tasks that nobody can deliver is the bigger risk,
[[KT kinetic | id=X06 | text="Load in waves" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="10:12.4-10:15.7 (3 s)"]]
because it hides the work that really matters.

---

## 8. Day one and the owner's pack

[[CW chapter_wipe | id=S41 | text="Chapter 8 - Day one, owner's pack" | chapter=8 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="10:15.7-10:16.3 (1 s)"]]

[[T13 checklist | id=S42 | text="Day-one rules" | brief="check screen, heading 'Day-one rules': Results: Pass, fail or no access required; Follow-on: Every failure creates a linked task; Found assets: Weekly reviewed request, no free text; Owner's pack: Monthly extract and summary, no personal data" | items="Results: Pass, fail or no access required; Follow-on: Every failure creates a linked task; Found assets: Weekly reviewed request, no free text; Owner's pack: Monthly extract and summary, no personal data" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="10:16.3-10:43.0 (27 s)"]]

**NARRATION:** Day-one rules keep the register clean from the start.
Statutory and safety-critical tasks need a result:
[[+ step=2 | text="Results"]]
pass, fail or no access.
Every failed inspection
[[+ step=3 | text="Follow-on"]]
creates a linked follow-on task.
Certificates are attached to the task or the asset.
[[+ step=4]]
And there is no free-text asset creation on site, because new finds go through a
[[+ step=5 | text="Found assets"]]
found-asset request that is reviewed every week.

[[PH photo | id=S43 | text="Day one, owner's pack" | photo="Full-bleed: industrial pump and pipework, slow pan" | kw="industrial water pump; pump station pipes" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="10:43.0-11:12.0 (29 s)"]]

**NARRATION:** Finally, there is the owner's pack.
[[+ step=2]]
Every month, Corvel sends a CSV extract and a Microsoft Power BI summary for the towers,
[[+ step=3]]
covering statutory task status, failures and remedial work, and data quality measures,
with no personal data.
[[+ step=4]]
At the end of the contract there is a full export, in an open format.
[[+ step=5]]
The owner stays responsible for its own duties, and Corvel makes sure the evidence is there.

[[T15 challenger | id=S44 | text="What if the owner asks for something that isn't in the pack?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="11:12.0-11:17.4 (5 s)"]]

**[FRENCH CHALLENGER]:** What if the owner asks for something that isn't in the pack?

[[T03 pip | id=S45 | text="Then you agree it with the owner..." | main="answer keywords build beside the presenter" | keywords="The pack is a living schedule...; That way, the evidence the owner..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="11:17.4-11:27.3 (10 s)"]]

**NARRATION:** Then you agree it with the owner, and add it.
[[+ step=2]]
The pack is a living schedule in the contract, not a one-off report,
[[KT kinetic | id=X04 | text="Day one, owner's pack" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="11:27.3-11:31.0 (4 s)"]]
and it should be reviewed at every contract meeting.
[[T03 pip | id=X05 | brief="previous visual returns and continues building" | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="11:31.0-11:36.8 (6 s)"]]
That way, the evidence the owner needs grows with the questions it is asked.

---

## 9. Close

[[CW chapter_wipe | id=S46 | text="Close" | chapter=9 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="11:36.8-11:37.4 (1 s)"]]

[[T04 architecture | id=S47 | text="Go-Live, synthetic" | brief="cards screen, heading 'Go-Live, synthetic': Locations: Every asset with a valid location; Classes: 1,720 descriptions to 196 classes; Takeaways: Profile early, verify by risk, two numbers" | items="Locations: Every asset with a valid location; Classes: 1,720 descriptions to 196 classes; Takeaways: Profile early, verify by risk, two numbers" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="11:37.4-12:03.0 (26 s)"]]

**NARRATION:** Twelve weeks later, Corvel went live with a register it could stand behind.
[[+ step=2 | text="Locations"]]
Every asset had a valid location.
Every safety-critical asset in the towers was verified on site.
[[+ step=3]]
Seventeen hundred and twenty descriptions were reduced to
[[+ step=4 | text="Classes"]]
a hundred and ninety-six standard classes.
Duplicates were down to fourteen still open for review.
[[+ step=5]]
And there was no personal data in the register.

[[T13 checklist | id=S48 | text="Three things to keep" | brief="Upgraded v3.1 (built from the script facts): closing checklist with the episode's evidence beside each line" | items="Profile in week one; Verify by risk (every safety-critical record in the towers) and sample at random (1,770 records); Report accuracy (88.2%, plus or minus about 1.5) and completeness separately" | illustrative="Synthetic figures" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | upgraded_v3.1=yes | est="12:03.0-12:16.3 (13 s)"]]

**NARRATION:** So profile in week one.
Verify by risk, and sample at random.
And report accuracy and completeness separately.
[[+ step=2]]
The article on the topic page at scaitechs.com has the full worked example,
[[KT kinetic | id=X02 | text="Close" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="12:16.3-12:19.6 (3 s)"]]
including the survey tables and the sampling maths.
[[T13 checklist | id=X03 | brief="previous visual returns and continues building" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | est="12:19.6-12:25.8 (6 s)"]]
Next in the series: handing over a new hospital block into Maximo Application Suite 9.2.

[[EC end_card | id=S49 | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | brief="End card (house style)" | disclaimer="General information only, not professional advice. Examples are synthetic. SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice. SCAITECHS LTD is not affiliated with MRI Software." | ai_notice="Ada is an AI-generated presenter. The voice is synthetic." | beats=1.5;3.0;4.5 | motion="end card elements slide in staggered; disclaimer and AI-presenter label" | est="12:25.8-12:49.8 (24 s)"]]

**NARRATION:** Thank you for watching this episode.
[[+ step=2]]
The presenter and voice are AI-generated, and Corvel Facilities and Tamsin Quay Estates are invented.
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
| 3 | Runtime (long 10 to 14.5 min) | 10:00 to 14:30 | 12:49.8 | PASS |
| 4 | Max seconds with no visual change | <= 12 s | 8.5 s (at 10:16.3) | PASS |
| 5 | Max static seconds in first 30 s | <= 4 s | 4.0 s | PASS |
| 6 | Hook: first visual + spoken line within 5 s | T01 at 0 s, speech < 5 s | T01 at 0.0 s; speech at 0.0 s | PASS |
| 7 | Title slide within 5 to 8 s of start, max 4 s | start <= 8 s, <= 4 s | 0:02.5 1.7 s | PASS |
| 8 | Animated diagrams that build (T04, T05, T10) | >= 4 | 5 | PASS |
| 9 | Animated charts or counters (T08, T09) | >= 3 | 3 | PASS |
| 10 | Photos or B-roll (licence-safe) | >= 6 | 10 | PASS |
| 11 | Code / SQL highlight panels (T12) | >= 2 (technical topics) | 1 (N/A: non-code topic, source has no code/SQL on screen; none invented) | PASS |
| 12 | Comparison tables or matrices (T06, T07) | >= 2 | 2 | PASS |
| 13 | Timeline or process animations (T14) | >= 1 | 2 | PASS |
| 14 | Kinetic typography key points (KT) | >= 6 | 6 | PASS |
| 15 | Picture-in-picture presenter moments | >= 3 | 8 | PASS |
| 16 | Challenger question cards (T15) | >= 2 | 7 | PASS |
| 17 | Distinct layout templates (T01-T15) | >= 8 | 12 (T01, T02, T03, T04, T05, T07, T08, T10, T12, T13, T14, T15) | PASS |
| 18 | Same template twice in a row (chapter wipes ignored) | 0 | 0 | PASS |
| 19 | Largest template share of runtime | < 25% | PH 23.6% | PASS |
| 20 | Visual changes per minute (worst minute) | >= 6 | 10 (average 13) | PASS |
| 21 | Max gap between pattern interrupts | <= 75 s | 39 s | PASS |
| 22 | Every scene on screen at least 1.5 s (no zero-length scenes) | 0 | 0 short | PASS |
| 23 | Kinetic typography scenes max 6 s | 0 | 0 over | PASS |
| 24 | Kinetic typography max 6 words on screen | 0 | 0 over | PASS |
| 25 | Full-bleed photo / B-roll per chapter (close excluded) | every content chapter | 8/8 chapters | PASS |
| 26 | Lint: product names in full, DB names in capitals | clean | clean | PASS |
| 27 | Lint: no retired names or unapproved challenger names | none | none | PASS |

Overall: **PASS** (27/27). Estimated runtime 12:49.8 (145 words a minute plus reading holds; the factory's word timestamps replace these estimates). Scenes: 58. Template share of runtime: PH 23.6%, T03 17.4%, T04 11.5%, T14 8.2%, T07 6.9%, T08 6.5%, T13 6.0%, T15 3.7%, T05 3.5%, EC 3.1%, T12 2.7%, KT 2.3%, T10 1.8%, T02 1.5%, CW 0.7%, T01 0.3%, TS 0.3%.

### Open points for this file
- Ada slide-narration voice: open decision (Flavio). Ada on camera = HeyGen Antonia, never cloned.
- Challenger names not approved: [FRENCH CHALLENGER] / [SPANISH CHALLENGER], provisional voices Gemini Puck / Leda.
- v3.1 upgrade: 3 of 3 former "Derived from narration" scenes now carry concrete visuals (upgraded_v3.1=yes). Gemini visual-check requests queued earlier were built on v3.0: re-queue for v3.1. The Gemini visual rubric and the Claude frame check still apply before render.

### Peer review P2 (21 Dec 2026)
- Re-validated after peer-review fixes: 27/27 PASS (j09_validate.py, presenter Ada). Changes: narration aligned word for word with the new script version; spoken episode number removed (episode seven) - house rule, no episode numbers in public content; Go-Live capitalised where used as a noun; est timings re-stamped; j09_validate.py presenter Ada 27/27 PASS
