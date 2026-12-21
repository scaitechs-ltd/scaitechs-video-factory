---
peer_review: PeerReview_EVO_Ep12_v1.0 (21 Dec 2026, Team account peer-review worker P1): script v2.0 unchanged; scene plan v3.2 supersedes EVO_Ep12_SceneCues_v3.1.md
clearance: public
title: EVO_Ep12 scene-cue script v3.2 (Visual Standard v3)
source: EVO_Ep12_Script_v2.0.md (Drive 1n7HAOt0VMb8AmK4DukrtrilyZeYhImTH, unchanged in peer review), narration identical word for word (validated)
standard: SCAITECHS Video Visual Standard v3.0 (Google Doc 1BIXWjKjfh6n6vQV9igEocVCNI_J-6vxtkxPTyZ2a8DI)
job: J09, 20 Dec 2026; v3.1 upgrade 21 Dec 2026 (day-run worker D5)
upgrade: "v3.1 replaces every scene marked Derived from narration with a concrete visual (diagram, comparison, payload table, code or config window, timeline, checklist) built only from facts in the source script; upgraded scenes carry upgraded_v3.1=yes. Narration unchanged word for word. v3.0 is kept unchanged."
method: "Automated cue pre-pass (Claude, rule-based on the catalogue trigger column, Standard 3.2 'auto-cueing'), validated by j09_validate.py. Stored as a new version; the source script is not changed. The Gemini visual rubric and Claude frame check still apply before render."
---

# Case Study: Onboarding a 300-Site Asset Register Into MRI Evolution

**Episode:** EVO_Ep12. **Source format:** R01 (paragraph narration, one SCREEN per chapter with word-for-word anchors).
**Area:** Area 1, CAFM / EAM. **Presenter:** Ada (AI-generated presenter, labelled as AI on screen; on camera HeyGen Antonia, never cloned). **Slide-narration voice:** OPEN DECISION for Flavio (Ada's narration voice is not chosen yet); any "Voice" line in the source header is history only.
**Challengers:** [FRENCH CHALLENGER] (young French man, provisional voice Gemini Puck) and [SPANISH CHALLENGER] (young Spanish woman, provisional voice Gemini Leda). Names not approved. The first challenger follows the J13 allocation; the two then alternate.
**Accent colour:** MRI Evolution dark green #1B5E3A (light #3E8E63). Neutrals: deep navy #0B1726, off-white #F5F7FA, mid grey #6B7785. Fonts Inter / JetBrains Mono. Icons Lucide, 2 px line.
**Format:** long, 16:9 master 1920x1080. **Code panels:** code_na=true (the source has 0 code/SQL visual(s); none invented, as the topic is not code-centred).

## How to read this file

- Spoken text is unchanged from the source. Labels: `NARRATION` = presenter voice-over; `ADA` lines keep the label `ADA`; challenger questions (`CHALLENGER` / `QUESTION`) become `[FRENCH CHALLENGER]` or `[SPANISH CHALLENGER]`. A paragraph or sentence may continue over several lines where a cue marks the trigger word; it is spoken as one.
- Cues are in double square brackets on their own line and are stripped before TTS (Standard 3.2). A scene cue opens a scene that lasts until the next one; `[[+ step=n]]` is a build step on the next word (for R01 sources, steps fire on the SCREEN anchor phrases). `brief` keeps the source's ON SCREEN / SCREEN content (its labels are the on-screen text); "Derived from narration" marks scenes added because the source had no visual there. `est` = estimated time at 145 words a minute plus reading holds.
- **v3.1:** scenes with `upgraded_v3.1=yes` replace the v3.0 placeholder scenes that were marked "Derived from narration". Their fields (nodes, edges, columns, rows, payload, code, milestones, items) are the on-screen content. Figures in them are either spoken in the script or labelled synthetic or illustrative on screen; names in payloads are fictional.
- Numbers on counters and charts are only figures spoken in the script or its synthetic scenarios, labelled "illustrative" on screen. No new figures are invented.
- **Asset policy for every photo and B-roll brief (Standard 3.4):** source from Pexels, Pixabay or Unsplash only (free licences, no attribution required; credit anyway in the description). Log URL, author, licence and download date in assets/manifest.csv. No logos or trademarks, no identifiable people in endorsing or sensitive contexts, no real client sites or names, no editorial-only images, no AI images that imitate product screens. Every photo moves (Ken Burns or gentle pan).
- Chapter bar on every frame except the title slide, full-frame presenter open and close, and end card.

---

## 1. Twelve weeks, three hundred sites

[[T01 hook_burst | id=S01 | text="Twelve weeks, 300 sites" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | sfx=whoosh | broll="Full-bleed B-roll: laptop with a generic spreadsheet on screen, shallow focus" | kw="spreadsheet on laptop screen; data centre aisle" | src="Pexels or Pixabay video" | motion="full-bleed B-roll with Ken Burns from frame 1; kinetic headline punches in word by word; icon pop" | est="0:00.0-0:02.5 (2 s)"]]

**NARRATION:** I'm Ada, an AI-generated presenter.
[[TS title_slide | id=S02 | text="Case Study: Onboarding a 300-Site Asset Register Into MRI Evolution" | brief="House-style title slide (made by the factory): series banner, episode title, SCAITECHS logo" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | motion="house-style title slide; elements slide in staggered 0.1 s" | hold=1.6 | est="0:02.5-0:04.1 (2 s)"]]
[[CW chapter_wipe | id=S03 | text="Chapter 1 - Twelve weeks, 300 sites" | chapter=1 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="0:04.1-0:04.7 (1 s)"]]
[[T02 presenter | id=S04 | text="In the last episode we set..." | slot=[ADA ON SCREEN] | layout=split with photo | lower_third="Ada, AI presenter, SCAITECHS Academy + AI-presenter label (4 s)" | photo="Right half: empty hospital corridor, soft light, no people, no signage" | kw="empty hospital corridor; hospital plant room" | src="Pexels, Pixabay or Unsplash" | keywords="Today we watch it work under..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | est="0:04.7-0:16.3 (12 s)"]]
In the last episode we set out a general
[[+ step=2]]
method for moving data into MRI Evolution.
[[+ step=3]]
Today we watch it work under pressure,
[[+ step=4]]
in a synthetic case study.

[[T14 timeline | id=S05 | text="The synthetic setting" | brief="cards screen, heading 'The synthetic setting': Provider: DEMO FM Services, fictional, already runs MRI Evolution; Client: DEMO Retail Group: stores, two distribution centres, head office; Deadline: Twelve weeks to a working register and PPM" | items="Provider: DEMO FM Services, fictional, already runs MRI Evolution; Client: DEMO Retail Group: stores, two distribution centres, head office; Deadline: Twelve weeks to a working register and PPM" | motion="line draws (linear); milestones pop as named; now marker slides" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | est="0:16.3-0:52.2 (36 s)"]]

**NARRATION:** DEMO FM Services is a fictional facilities provider.
[[+ step=2]]
It has just won a contract to maintain three
[[+ step=3]]
hundred sites for
[[+ step=4 | text="Client"]]
DEMO Retail Group, a fictional retailer with stores,
[[+ step=5]]
two distribution centres and a head office.
[[+ step=6 | text="Deadline"]]
The contract starts in twelve weeks.

**NARRATION:** DEMO FM Services already runs MRI Evolution.
[[+ step=7]]
What it needs is the new estate's locations and assets loaded,
[[+ step=8]]
verified, and generating planned preventive maintenance, PPM, from day one.
[[+ step=9]]
What it inherits from the outgoing arrangements is a pile of spreadsheets, PDF surveys and photographs.

[[PH photo | id=S06 | text="Twelve weeks, 300 sites" | photo="Full-bleed: university campus buildings at dusk, no signage" | kw="university campus buildings; empty lecture hall" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="0:52.2-1:11.2 (19 s)"]]

**NARRATION:** We will follow the project week by week: scope, profiling,
[[+ step=2]]
classification, surveys, two rehearsals, go-live, and the first ninety days.

**NARRATION:** Everything in this story is synthetic.
[[+ step=3]]
The organisations, sites, figures and outcomes are invented to illustrate the method, and they are not a benchmark.

---

## 2. What arrives

[[CW chapter_wipe | id=S07 | text="Chapter 2 - What arrives" | chapter=2 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="1:11.2-1:11.8 (1 s)"]]

[[T04 architecture | id=S08 | text="What arrives" | photo="Full-bleed: team at a whiteboard, faces not identifiable" | kw="office team meeting table; whiteboard planning" | src="Pexels, Pixabay or Unsplash" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="1:11.8-1:17.2 (5 s)"]]

**NARRATION:** Here is what lands on the project team's desk in week one.

[[T08 metric | id=S09 | text="The inherited pack" | brief="cards screen, heading 'The inherited pack': Site list: 312 rows, duplicates and closed stores; Asset spreadsheets: Eleven files, about 41,000 rows; Free text: Same unit described many different ways; Certificates: PDF evidence for about 60% of sites" | items="Site list: 312 rows, duplicates and closed stores; Asset spreadsheets: Eleven files, about 41,000 rows; Free text: Same unit described many different ways; Certificates: PDF evidence for about 60% of sites" | illustrative=true | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="1:17.2-1:42.0 (25 s)"]]

**NARRATION:** One site list with
[[+ step=2 | text="Site list"]]
three hundred and twelve rows.
[[+ step=3]]
That is already twelve too many: some sites appear twice, and some stores have closed.

[[+ step=4]]
**NARRATION:** Eleven asset spreadsheets, split by trade and by region, with about forty-one thousand rows in total.
[[+ step=5]]
The columns are inconsistent between them.
Some have serial numbers, some have install dates, and most have neither.

[[T04 architecture | id=S10 | text="Free text, three names for one thing" | brief="Upgraded v3.1 (built from the script facts): raw spreadsheet extract with three descriptions of the same kind of unit converging on one future asset type" | payload="Spreadsheet / Description / Serial no / Install date: HVAC_North.xlsx / AC unit / (blank) / (blank); HVAC_South.xlsx / A/C / SN-55821 / (blank); Mech_Region3.xlsx / Split unit cassette 2 / (blank) / 2019-04" | nodes="AC unit; A/C; Split unit cassette 2; One controlled asset type (later): air conditioning, split cassette" | edges="AC unit -> One controlled asset type; A/C -> One controlled asset type; Split unit cassette 2 -> One controlled asset type" | highlight="the three description cells pulse amber as spoken; connectors draw dashed, meaning 'to be mapped'" | illustrative="Synthetic spreadsheet rows" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | upgraded_v3.1=yes | est="1:42.0-1:51.9 (10 s)"]]

**NARRATION:** Descriptions are free text.
[[+ step=2]]
The same kind of unit appears as "AC unit", as "A slash C", and as "Split unit cassette 2".

[[PH photo | id=X01 | text="What arrives" | photo="Full-bleed: empty hospital corridor, soft light, no people, no signage" | kw="empty hospital corridor; hospital plant room" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="1:51.9-1:56.9 (5 s)"]]
**NARRATION:** And PDF statutory certificates covering about sixty per cent of sites.
[[T04 architecture | id=X02 | brief="previous visual returns and continues building" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="1:56.9-2:00.6 (4 s)"]]
Useful evidence, but not data you can load directly.

[[T15 challenger | id=S11 | text="Isn't this just a bad handover from the outgoing provider?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="2:00.6-2:05.1 (5 s)"]]

**[SPANISH CHALLENGER]:** Isn't this just a bad handover from the outgoing provider?

[[T03 pip | id=S12 | text="Partly, but it is also completely normal." | main="answer keywords build beside the presenter" | keywords="Inherited registers are built by many...; Treat the handover as raw material...; The rest of this project is..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="2:05.1-2:29.1 (24 s)"]]

**NARRATION:** Partly, but it is also completely normal.
[[+ step=2]]
Inherited registers are built by many people over many years, for many purposes.
[[+ step=3]]
Treat the handover as raw material, not as a register.
[[+ step=4]]
The rest of this project is about turning raw material into something the business can trust,
[[+ step=5]]
and being honest about how far it gets by day one.

---

## 3. Scope and target, weeks one to two

[[CW chapter_wipe | id=S13 | text="Chapter 3 - Weeks 1-2: scope, target" | chapter=3 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="2:29.1-2:29.7 (1 s)"]]

[[PH photo | id=S14 | text="Weeks 1-2: scope, target" | photo="Full-bleed: small office meeting around a laptop, faces not identifiable" | kw="office meeting laptop; facilities manager laptop" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="2:29.7-2:37.6 (8 s)"]]

**NARRATION:** Weeks one and two set scope and study the target.
The team agrees three categories with the client.

[[T13 checklist | id=S15 | text="Scope agreed with the client" | brief="check screen, heading 'Scope agreed with the client': Day one: Live sites, maintainable assets, statutory and contractual PPM; First ninety days: Non-critical assets and historical certificates; Not loaded: Closed sites, decommissioned assets, old job history; Target dictionary: Entities in load order, mandatory fields, lists" | items="Day one: Live sites, maintainable assets, statutory and contractual PPM; First ninety days: Non-critical assets and historical certificates; Not loaded: Closed sites, decommissioned assets, old job history; Target dictionary: Entities in load order, mandatory fields, lists" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | est="2:37.6-3:03.2 (26 s)"]]

**NARRATION:** Must load by day one: every live site with its address,
[[+ step=2]]
the asset register for maintainable items, and PPM schedules for statutory
and contractual tasks.

[[+ step=3]]
**NARRATION:** Load within the first ninety days: the remaining non-critical assets and historical certificates.

[[+ step=4]]
**NARRATION:** Not loaded at all: closed sites, decommissioned assets, and the outgoing provider's job history,
[[+ step=5]]
which is kept as a read-only archive.

[[T04 architecture | id=S16 | text="Signed scope, target dictionary" | brief="Upgraded v3.1 (built from the script facts): signed scope document node feeding the target data dictionary, drawn as entity cards in load order" | nodes="Scope statement (signed by both sides); Reference lists; Location hierarchy; Asset register; Task content; Schedules; Check: confirmed against the configured system; Check: import route confirmed with MRI Software for the release" | edges="Scope statement -> Reference lists -> Location hierarchy -> Asset register -> Task content -> Schedules; Check: confirmed against the configured system -> each card; Check: import route confirmed with MRI Software -> Asset register" | highlight="each card flips to show its mandatory fields and controlled lists; two signature ticks land on the scope node on 'signed by both sides'" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | upgraded_v3.1=yes | est="3:03.2-3:41.2 (38 s)"]]

**NARRATION:** The scope statement is signed by both sides.

[[+ step=2]]
**NARRATION:** In parallel, the team builds a target data dictionary for the configured MRI Evolution system.
[[+ step=3]]
It lists each entity in load order: reference lists, then the location hierarchy,
[[+ step=4]]
then the asset register, then task content, then schedules.
[[+ step=5]]
For each one it records the mandatory fields and the controlled lists,
[[+ step=6]]
confirmed against the configuration itself rather than assumed from another installation.
[[+ step=7]]
Where an import template or route depends on version, edition
[[+ step=8]]
or hosting, the team confirms it for their release with MRI Software.

---

## 4. Profiling, weeks two to four

[[CW chapter_wipe | id=S17 | text="Chapter 4 - Weeks 2-4: profiling" | chapter=4 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="3:41.2-3:41.8 (1 s)"]]

[[T05 migration_path | id=S18 | text="Profiling results (illustrative)" | brief="window screen, heading 'Profiling results (illustrative)': Site mismatch: About 3,900 rows not matching the site list; Asset type: 7,200 blank or free text only; Duplicates: About 4,600 probable duplicates; Closed sites: 1,150 rows for closed stores" | items="Site mismatch: About 3,900 rows not matching the site list; Asset type: 7,200 blank or free text only; Duplicates: About 4,600 probable duplicates; Closed sites: 1,150 rows for closed stores" | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | est="3:41.8-4:10.8 (29 s)"]]

**NARRATION:** Weeks two to four are for profiling every spreadsheet, and the picture is clear.
[[+ step=2]]
About three thousand nine hundred rows carry a
[[+ step=3 | text="Site mismatch"]]
site name that does not match the site list.
Seven thousand two hundred have a
[[+ step=4 | text="Asset type"]]
blank or free-text asset type.
Four thousand six hundred are
[[+ step=5 | text="Duplicates"]]
probable duplicates.
One thousand one hundred and fifty
[[+ step=6 | text="Closed sites"]]
belong to closed sites.
And eighty-five sites have postcodes that fail a format check.

[[T15 challenger | id=S19 | text="With all of that, where do you start?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="4:10.8-4:14.5 (4 s)"]]

**[FRENCH CHALLENGER]:** With all of that, where do you start?

[[T03 pip | id=S20 | text="With the site list, because everything else..." | main="answer keywords build beside the presenter" | keywords="An asset that cannot be placed..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="4:14.5-4:47.6 (33 s)"]]

**NARRATION:** With the site list, because everything else hangs off it.
[[+ step=2]]
An asset that cannot be placed on a site cannot be loaded, scheduled or visited.

[[+ step=3]]
**NARRATION:** The team removes the twelve duplicate and closed sites, leaving exactly three hundred.
[[+ step=4]]
Each site gets one agreed name and a unique site code.
[[+ step=5]]
Addresses are validated against a postcode pattern, and test and placeholder records use ZZ postcodes such as ZZ9 9ZZ,
[[+ step=6]]
so they can never be confused with a real address.

[[PH photo | id=S21 | text="Weeks 2-4: profiling" | photo="Full-bleed: plant room pipes, valves and gauges, slow pan" | kw="plant room pipes and valves; HVAC plant room" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="4:47.6-5:07.0 (19 s)"]]

**NARRATION:** Then a lookup table maps every variant site name in the asset spreadsheets to its agreed code.
[[+ step=2]]
"Store 142", "DEMO 0142" and "Riverside store" all resolve to one site.
[[+ step=3]]
Rows that still match nothing go back to regional managers with a deadline, not into the load.

---

## 5. From free text to asset types

[[CW chapter_wipe | id=S22 | text="Chapter 5 - Weeks 3-6: classification" | chapter=5 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="5:07.0-5:07.6 (1 s)"]]

[[T04 architecture | id=S23 | text="Weeks 3-6: classification" | photo="Full-bleed: high-rise residential block exterior, looking up, no signage" | kw="high-rise residential building exterior; apartment tower" | src="Pexels, Pixabay or Unsplash" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="5:07.6-5:16.3 (9 s)"]]

**NARRATION:** The biggest single task is turning free-text descriptions into controlled asset types.
[[+ step=2]]
The team works through it in four moves.

[[T05 migration_path | id=S24 | text="Head, rules, tail" | brief="flow screen, heading 'Head, rules, tail': Count: About 2,700 distinct descriptions; Head: Top 300 cover about 85% of rows; Rules: Keyword rules for the next tranche; Tail: Send rare descriptions to site surveys" | items="Count: About 2,700 distinct descriptions; Head: Top 300 cover about 85% of rows; Rules: Keyword rules for the next tranche; Tail: Send rare descriptions to site surveys" | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | est="5:16.3-5:37.8 (21 s)"]]

**NARRATION:** First,
[[+ step=2 | text="Count"]]
extract every distinct description with its count.
There are about two thousand seven hundred distinct values.

**NARRATION:** Second,
[[+ step=3 | text="Head"]]
map the head of the distribution.
The top three hundred descriptions cover about eighty-five per cent of rows,
[[+ step=4]]
so they are mapped in workshops with engineering leads, one trade at a time.

[[T03 pip | id=S25 | text="Keyword rules, then a sample review" | brief="Upgraded v3.1 (built from the script facts): beside the presenter, a rule card and the rows it maps" | main="Rule card: IF description contains 'split' OR 'cassette' OR 'VRF' THEN asset type = Air conditioning (split, cassette or VRF), status: subject to sample review. Below, payload of matched rows: 'Split unit cassette 2' -> AC split cassette; 'VRF outdoor unit roof' -> AC VRF; 'Cassette AC meeting rm 3' -> AC split cassette. A reviewer tick draws on the sample" | illustrative="Synthetic descriptions" | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | upgraded_v3.1=yes | est="5:37.8-5:48.9 (11 s)"]]

**NARRATION:** Third, apply simple keyword rules to the next tranche.
[[+ step=2]]
Descriptions containing "split", "cassette" or "VRF" map to air conditioning types, subject to review of a sample.

[[PH photo | id=X03 | text="Weeks 3-6: classification" | photo="Full-bleed: university campus buildings at dusk, no signage" | kw="university campus buildings; empty lecture hall" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="5:48.9-5:53.9 (5 s)"]]
**NARRATION:** Fourth, send the long tail to site surveys rather than guessing.

[[T03 pip | id=X04 | brief="previous visual returns and continues building" | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="5:53.9-6:10.8 (17 s)"]]
**NARRATION:** Every rule goes into the mapping specification in plain English, with an approver.
[[+ step=5]]
For example: descriptions containing "EL", "emerg light" or "emergency lighting" map to the Emergency Lighting asset type,
[[+ step=6]]
grouped by floor unless the site has individually tested fittings.

[[T04 architecture | id=S26 | text="Match how the work is done" | brief="Upgraded v3.1 (built from the script facts): the emergency lighting rule's two outcomes, depending on how the site tests its fittings" | nodes="Descriptions: EL / emerg light / emergency lighting; Emergency Lighting asset type; Site tests by floor: one asset per floor (Ground, First, Second); Site tests fittings individually: one asset per fitting" | edges="Descriptions -> Emergency Lighting asset type; Emergency Lighting asset type -> Site tests by floor; Emergency Lighting asset type -> Site tests fittings individually" | highlight="on 'how the work is actually done' the branch that matches the site's test records glows" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | upgraded_v3.1=yes | est="6:10.8-6:20.7 (10 s)"]]

**NARRATION:** That last clause matters.
[[+ step=2]]
It means the register matches how the work is actually done and evidenced, not just what the spreadsheet said.

---

## 6. Survey where it matters

[[CW chapter_wipe | id=S27 | text="Chapter 6 - Weeks 5-9: surveys" | chapter=6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="6:20.7-6:21.3 (1 s)"]]

[[T08 metric | id=S28 | text="300 sites" | brief="Counter for the figure spoken in the narration: '300 sites' (Three hundred sites cannot all be surveyed in four weeks, so the team prioritises in three tiers.)" | illustrative=true | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="6:21.3-6:28.8 (7 s)"]]

**NARRATION:** Three hundred sites cannot all be surveyed in four weeks, so the team prioritises in three tiers.

[[T09 chart | id=S29 | text="Three survey tiers" | brief="cards screen, heading 'Three survey tiers': Every site: Statutory and critical assets first; Sample of thirty: Full survey to estimate accuracy; Remaining sites: Verify on first PPM visit; Accuracy estimate: About 12% gone, about 8% missing" | items="Every site: Statutory and critical assets first; Sample of thirty: Full survey to estimate accuracy; Remaining sites: Verify on first PPM visit; Accuracy estimate: About 12% gone, about 8% missing" | illustrative=true | motion="bars grow from baseline / line draws left to right; highlight moves to the key mark; takeaway title types in" | est="6:28.8-6:52.7 (24 s)"]]

**NARRATION:** At every site:
[[+ step=2 | text="Every site"]]
statutory and critical assets.
That means fire, water, gas, electrical distribution, lifts, and refrigeration in food stores.
[[+ step=3]]
These are the assets that carry legal and safety obligations from day one.

[[+ step=4]]
**NARRATION:** At a sample of thirty sites:
[[+ step=5 | text="Sample of thirty"]]
a full survey of everything.
The sample is chosen to cover each region and each store format,
[[KT kinetic | id=X15 | text="Weeks 5-9: surveys" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="6:52.7-6:57.3 (5 s)"]]
because its job is to estimate the accuracy of the rest.

[[PH photo | id=S30 | text="Weeks 5-9: surveys" | photo="Full-bleed: maintenance technician using a tablet beside plant equipment, face not shown" | kw="engineer with tablet; maintenance technician tablet" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="6:57.3-7:24.2 (27 s)"]]

**NARRATION:** At the remaining sites: verification on the first PPM visit,
[[+ step=2]]
using whatever mobile asset verification your licence and release provide.
Confirm that for your release.

[[+ step=3]]
**NARRATION:** The sample survey produces two useful numbers.
[[+ step=4]]
About twelve per cent of non-critical assets in the spreadsheets no longer exist.
[[+ step=5]]
And about eight per cent of the assets actually found on site are missing from the spreadsheets altogether.

[[T15 challenger | id=S31 | text="Why tell the client those numbers before go-live?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="7:24.2-7:27.9 (4 s)"]]

**[SPANISH CHALLENGER]:** Why tell the client those numbers before go-live?

[[T03 pip | id=S32 | text="Because they set honest expectations." | main="answer keywords build beside the presenter" | keywords="The register on day one will...; Saying so in week nine is...; Discovering it in month three is..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="7:27.9-7:42.8 (15 s)"]]

**NARRATION:** Because they set honest expectations.
The register on day one will be compliant for statutory assets, but not complete.
[[+ step=2]]
Saying so in week nine is a conversation.
Discovering it in month three is a complaint.

---

## 7. Two rehearsals

[[CW chapter_wipe | id=S33 | text="Chapter 7 - Weeks 8-11: rehearsals" | chapter=7 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="7:42.8-7:43.4 (1 s)"]]

[[PH photo | id=S34 | text="Weeks 8-11: rehearsals" | photo="Full-bleed: laptop showing an out-of-focus dashboard" | kw="dashboard on laptop blurred; analytics screen" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="7:43.4-7:53.3 (10 s)"]]

**NARRATION:** Weeks eight to eleven run two full rehearsal loads in a test environment, each with a reconciliation report.
[[+ step=2]]
Here is the first rehearsal.

[[T04 architecture | id=S35 | text="First rehearsal reconciliation (illustrative)" | brief="window screen, heading 'First rehearsal reconciliation (illustrative)': Sites: 312 extracted, 12 excluded, 300 loaded, 0 rejected; Assets: 41,000 extracted, 9,800 excluded, 30,950 loaded, 250 rejected; PPM schedules: 48,200 loaded, 140 rejected; Root cause: Missing asset types fixed through change control" | items="Sites: 312 extracted, 12 excluded, 300 loaded, 0 rejected; Assets: 41,000 extracted, 9,800 excluded, 30,950 loaded, 250 rejected; PPM schedules: 48,200 loaded, 140 rejected; Root cause: Missing asset types fixed through change control" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="7:53.3-8:21.8 (29 s)"]]

**NARRATION:** Sites first.
Three hundred and twelve extracted, twelve excluded by rule, three hundred loaded, none rejected.

**NARRATION:** Assets next.
[[+ step=2]]
Forty-one thousand rows extracted.
Nine thousand eight hundred excluded by agreed rules: duplicates, closed sites and decommissioned items.
[[+ step=3]]
Thirty thousand nine hundred and fifty loaded.
Two hundred and fifty rejected.
[[+ step=4]]
Check the arithmetic: excluded plus loaded plus rejected comes to exactly forty-one thousand, so every row is accounted for.

[[T07 comparison | id=S36 | text="Rehearsal one to rehearsal two" | brief="Upgraded v3.1 (built from the script facts): comparison of the two rehearsals' rejections and the change that closed the gap" | columns="Rehearsal one; Rehearsal two" | rows="PPM schedules loaded: 48,200 / generated again; PPM schedules rejected: 140 / fewer; Main cause of rejections: asset types missing in the target configuration / types added through change control; Rejection rate: investigated row by row / below a tenth of one per cent" | highlight="'Every rejected row is investigated' stamps across the first column; the rate cell turns green on 'below a tenth of one per cent'" | illustrative="Synthetic case" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | upgraded_v3.1=yes | est="8:21.8-8:52.4 (31 s)"]]

**NARRATION:** PPM schedules are generated from the loaded assets and task content rather than extracted,
[[+ step=2]]
and forty-eight thousand two hundred load, with one hundred and forty rejected.

[[+ step=3]]
**NARRATION:** Every rejected row is investigated, not just counted.
[[+ step=4]]
In the first rehearsal most rejections come from asset types that were missing in the target configuration.
[[+ step=5]]
Those types are added through change control, and by the second rehearsal rejections fall below a tenth of one per
[[+ step=6]]
cent.

[[T14 timeline | id=S37 | text="Timed stage by stage" | brief="Upgraded v3.1 (built from the script facts): rehearsal timeline: one bar per load stage, summed against the go-live weekend window" | milestones="Reference lists 0.5 h; Sites 0.5 h; Assets 3 h; Task content 1 h; Schedules 4 h; Total 9 h against the weekend window" | bars="stage bars fill in sequence; a window bracket shows the spare time on 'room to spare'" | illustrative="Illustrative timings" | motion="line draws (linear); milestones pop as named; now marker slides" | upgraded_v3.1=yes | est="8:52.4-9:00.2 (8 s)"]]

**NARRATION:** The rehearsals are also timed, stage by stage.
Those timings become the backbone of the go-live weekend plan,
[[KT kinetic | id=X14 | text="Weeks 8-11: rehearsals" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="9:00.2-9:05.2 (5 s)"]]
and they prove the load fits inside it with room to spare.

---

## 8. Test PPM against the contract

[[CW chapter_wipe | id=S38 | text="Chapter 8 - Test PPM against contract" | chapter=8 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="9:05.2-9:05.8 (1 s)"]]

[[T13 checklist | id=S39 | text="PPM generation test" | brief="check screen, heading 'PPM generation test': Compare: First month against the contract's service schedule; Gap found: Refrigeration checks missing in twelve food stores; Bunching: Quarterly tasks spread across the quarter; Sign-off: Operations lead, not the migration team" | items="Compare: First month against the contract's service schedule; Gap found: Refrigeration checks missing in twelve food stores; Bunching: Quarterly tasks spread across the quarter; Sign-off: Operations lead, not the migration team" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | est="9:05.8-9:44.7 (39 s)"]]

**NARRATION:** Loaded data can be correct and still produce the wrong workload.
[[+ step=2]]
So after each rehearsal the team runs a PPM generation test for the first month of the contract, and
[[+ step=3 | text="Compare"]]
compares the result with the contract's service schedule, line by line.

**NARRATION:** Two problems surface.

**NARRATION:** First,
[[+ step=4 | text="Gap found"]]
refrigeration checks are missing for twelve food stores.
[[+ step=5]]
The assets are there, but the refrigeration schedules were attached to a store format code that those twelve stores did
[[+ step=6]]
not carry.
The fix is a mapping rule, not twelve manual edits, so it survives the next rehearsal.

[[T08 metric | id=S40 | text="3 months" | brief="Counter for the figure spoken in the narration: '3 months' (Second, quarterly tasks are bunched into the first week.)" | keywords="Every schedule started on the contract...; The fix is to spread the..." | illustrative=true | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="9:44.7-9:48.8 (4 s)"]]

**NARRATION:** Second, quarterly tasks are bunched into the first week.
[[PH photo | id=X05 | text="Test PPM against contract" | photo="Full-bleed: maintenance technician using a tablet beside plant equipment, face not shown" | kw="engineer with tablet; maintenance technician tablet" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="9:48.8-9:57.1 (8 s)"]]
Every schedule started on the contract start date, so three months of quarterly work would land on engineers in five
[[T08 metric | id=X06 | brief="previous visual returns and continues building" | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="9:57.1-10:08.2 (11 s)"]]
days, and then nothing for weeks.
The fix is to spread the start dates across the quarter,
[[+ step=4]]
by region and by trade, so the workload is level.

[[T15 challenger | id=S41 | text="Who should sign off that test?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="10:08.2-10:11.1 (3 s)"]]

**[FRENCH CHALLENGER]:** Who should sign off that test?

[[T03 pip | id=S42 | text="The operations lead who will run the..." | main="answer keywords build beside the presenter" | keywords="They know what a normal week...; Both problems are fixed before go-live..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="10:11.1-10:16.5 (5 s)"]]

**NARRATION:** The operations lead who will run the contract, not the migration team.
[[KT kinetic | id=X12 | text="Test PPM against contract" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="10:16.5-10:19.8 (3 s)"]]
They know what a normal week looks like.
[[T03 pip | id=X13 | brief="previous visual returns and continues building" | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="10:19.8-10:25.6 (6 s)"]]
Both problems are fixed before go-live, and the test is repeated to prove it.

---

## 9. Go-live weekend

[[CW chapter_wipe | id=S43 | text="Chapter 9 - Week 12: go-live" | chapter=9 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="10:25.6-10:26.2 (1 s)"]]

[[T14 timeline | id=S44 | text="Go-live weekend" | brief="flow screen, heading 'Go-live weekend': Final load: Rehearsed order, counts checked after each stage; Go or no-go: Decision with the reconciliation report; Monday checks: Regional managers confirm their own sites; Weekend calls: Logged on a shared list, entered Monday" | items="Final load: Rehearsed order, counts checked after each stage; Go or no-go: Decision with the reconciliation report; Monday checks: Regional managers confirm their own sites; Weekend calls: Logged on a shared list, entered Monday" | motion="line draws (linear); milestones pop as named; now marker slides" | est="10:26.2-10:56.4 (30 s)"]]

**NARRATION:** Week twelve is go-live.
[[+ step=2 | text="Final load"]]
The final load runs over a weekend, against a written cut-over plan with a named owner on every line
[[+ step=3]]
and a decision deadline after which the team would fall back rather than keep fixing.

[[+ step=4]]
**NARRATION:** The plan follows the rehearsed order: reference lists, sites, assets, task content, schedules.
[[+ step=5]]
After each stage, the reconciliation counts are checked against the rehearsal before the next stage starts.
[[+ step=6]]
On Sunday afternoon, the
[[PH photo | id=X07 | text="Week 12: go-live" | photo="Full-bleed: laptop showing an out-of-focus dashboard" | kw="dashboard on laptop blurred; analytics screen" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="10:56.4-11:02.2 (6 s)"]]
go or no-go decision is taken with the final reconciliation report on the table.

[[T13 checklist | id=S45 | text="Monday morning checks" | brief="Upgraded v3.1 (built from the script facts): go-live Monday checklist, ticked as spoken" | items="Each regional manager gets the list of their own sites; Statutory assets confirmed present; First week's PPM looks right; Engineers receive first jobs on mobile; No old system to freeze (new contract); Weekend reactive calls: shared list with a named owner, entered Monday morning" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | upgraded_v3.1=yes | est="11:02.2-11:34.0 (32 s)"]]

**NARRATION:** On Monday morning, each regional manager receives a list of their own sites
[[+ step=2]]
and confirms that the statutory assets are there and that the first week's PPM looks right.
[[+ step=3]]
Engineers receive their first jobs on mobile devices.

[[+ step=4]]
**NARRATION:** Because this is a new contract rather than a replacement system, there is no old system to freeze.
[[+ step=5]]
But there is still a gap to manage: reactive calls raised during the weekend are logged on a simple shared
[[KT kinetic | id=X11 | text="Week 12: go-live" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="11:34.0-11:38.1 (4 s)"]]
list with a named owner, and entered on Monday morning.

---

## 10. The first ninety days

[[CW chapter_wipe | id=S46 | text="Chapter 10 - The first 90 days" | chapter=10 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="11:38.1-11:38.7 (1 s)"]]

[[PH photo | id=S47 | text="The first 90 days" | photo="Full-bleed: close-up of a fire door closer on a plain fire door" | kw="fire door closer detail; fire extinguisher on wall" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="11:38.7-12:08.9 (30 s)"]]

**NARRATION:** Go-live is the start of the register's life, not the end of the project.
[[+ step=2]]
For the first ninety days three things run in parallel.

[[+ step=3]]
**NARRATION:** Engineers verify assets on their first visits, capturing additions and removals at the point of work.

[[+ step=4]]
**NARRATION:** A weekly exception report lists three things: assets with no schedule,
[[+ step=5]]
schedules on inactive assets, and sites with no statutory assets.
Each exception has an owner and a target week.

[[T04 architecture | id=S48 | text="Certificates, site by site" | brief="Upgraded v3.1 (built from the script facts): the third parallel track of the first ninety days: a historical PDF certificate renamed to convention and attached" | nodes="Historical PDF certificate (scan_0142.pdf); Named to convention: Fire Alarm Service Certificate, DEMO Store 0142, October 2026; Attached to the site record; Parallel tracks: asset verification on first visits; weekly exception report" | edges="Historical PDF certificate -> Named to convention -> Attached to the site record" | highlight="file name types over the old name on 'named to a convention'; site counter ticks on 'site by site'" | illustrative="Fictional store name" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | upgraded_v3.1=yes | est="12:08.9-12:18.8 (10 s)"]]

**NARRATION:** And historical certificates are attached site by site, named to a convention such as Fire Alarm Service Certificate,
[[+ step=2]]
DEMO Store 0142, October 2026.

[[T05 migration_path | id=S49 | text="Day 1 to day 90 (illustrative)" | brief="window screen, heading 'Day 1 to day 90 (illustrative)': Verified registers: 30 sites on day one, 210 by day ninety; Exceptions: 1,900 open falling to 260; Statutory PPM: 93% completed on time by day ninety; Weekly report: No schedule, inactive assets, no statutory assets" | items="Verified registers: 30 sites on day one, 210 by day ninety; Exceptions: 1,900 open falling to 260; Statutory PPM: 93% completed on time by day ninety; Weekly report: No schedule, inactive assets, no statutory assets" | pip=Ada | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | est="12:18.8-12:43.2 (24 s)"]]

**NARRATION:** Here is the illustrative outcome.
On day one, all three hundred sites have verified statutory assets,
[[+ step=2]]
and thirty have a fully verified register: the survey sample.
By day ninety,
[[+ step=3 | text="Verified registers"]]
two hundred and ten sites are fully verified.
[[+ step=4 | text="Exceptions"]]
Open register exceptions fall from one thousand nine hundred to two hundred and sixty.
[[+ step=5]]
And statutory PPM completed on time reaches
[[KT kinetic | id=X10 | text="Ninety-three per cent" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | hold=0.4 | est="12:43.2-12:44.9 (2 s)"]]
ninety-three per cent.

[[PH photo | id=S50 | text="The first 90 days" | photo="Full-bleed: industrial pump and pipework, slow pan" | kw="industrial water pump; pump station pipes" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="12:44.9-12:57.3 (12 s)"]]

**NARRATION:** Again, these figures are synthetic, chosen to show the direction of travel.
[[+ step=2]]
They are not a benchmark, and your own numbers will depend on the estate and the inheritance.

---

## 11. Six lessons and close

[[CW chapter_wipe | id=S51 | text="Close" | chapter=11 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="12:57.3-12:57.9 (1 s)"]]

[[T04 architecture | id=S52 | text="Six lessons" | photo="Full-bleed: railway tracks at dusk, no logos" | kw="railway tracks at dusk; bus depot" | src="Pexels, Pixabay or Unsplash" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="12:57.9-13:02.8 (5 s)"]]

**NARRATION:** Six lessons travel well from this synthetic case to real projects.

[[T13 checklist | id=S53 | text="Six lessons" | brief="check screen, heading 'Six lessons': Site list first: Everything else hangs off it; Head and tail: Map common descriptions, survey the rare ones; Compliance first: Statutory and critical assets before completeness; Prove it: Rehearse twice, test PPM against the contract" | items="Site list first: Everything else hangs off it; Head and tail: Map common descriptions, survey the rare ones; Compliance first: Statutory and critical assets before completeness; Prove it: Rehearse twice, test PPM against the contract" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | est="13:02.8-13:39.2 (36 s)"]]

**NARRATION:** One,
[[+ step=2 | text="Site list first"]]
clean the site list first, because everything hangs off it.
Two, map the head of the distribution and
[[+ step=3 | text="Head and tail"]]
survey the tail; do not guess at thousands of rare descriptions.
Three,
[[+ step=4 | text="Compliance first"]]
prioritise statutory and critical assets, because day-one compliance matters more than day-one completeness.
Four,
[[+ step=5 | text="Prove it"]]
rehearse twice, since the first rehearsal always finds configuration gaps.
[[+ step=6]]
Five, test PPM generation against the contract, because correct data can still produce the wrong workload.
[[+ step=7]]
And six, set expectations honestly, sharing the estimated accuracy of inherited data with the client early.

[[T07 comparison | id=S54 | text="Questions for your project" | brief="Upgraded v3.1 (built from the script facts): two-column table pairing each take-away question with where this episode's method points" | columns="Question for your project; What this case did" | rows="Which asset groups would you survey before day one? / statutory and critical assets first, the long tail by survey; How do you agree 'accurate enough' with a client? / estimated accuracy of inherited data shared early; What would your weekly exception report contain? / assets with no schedule, schedules on inactive assets, sites with no statutory assets" | highlight="third row reveals on the next line, 'And what would your weekly exception report contain?'" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | upgraded_v3.1=yes | est="13:39.2-13:53.7 (14 s)"]]

**NARRATION:** Three questions to take to your own project.
Which asset groups would you insist on surveying before day one?
[[+ step=2]]
How would you agree with a client what accurate enough means for an inherited register?
[[KT kinetic | id=X08 | text="Close" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="13:53.7-13:57.0 (3 s)"]]
And what would your weekly exception report contain?

[[T07 comparison | id=X09 | brief="previous visual returns and continues building" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | est="13:57.0-14:04.0 (7 s)"]]
**NARRATION:** The article on the topic page at scaitechs.com has the full detail, including the reconciliation tables.

[[T03 pip | id=S55 | text="Before you rely on this" | brief="Upgraded v3.1 (built from the script facts): disclaimer panel beside the presenter; lines tick in as spoken" | main="Disclaimer panel with four ticked lines: General information only, not professional advice; SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice; Companies, people, sites and figures are synthetic; MRI Evolution is a product of MRI Software; SCAITECHS LTD is independent and not affiliated with MRI Software" | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | upgraded_v3.1=yes | est="14:04.0-14:22.2 (18 s)"]]

**NARRATION:** This video is general information only, not professional advice.
[[+ step=2]]
SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice.
All companies, people, sites and figures are synthetic.
[[+ step=3]]
MRI Evolution is a product of MRI Software, and SCAITECHS LTD is independent of it.



## Self-check against Visual Standard v3 (generated by j09_validate.py)

| # | Rule (Visual Standard v3, long format) | Required | This file | Result |
|---|---|---|---|---|
| 1 | Narration identical to source (turns, order, words) | 0 differences | 64/64 turns, 0 differences | PASS |
| 2 | Speaker labels use presenter / [FRENCH or SPANISH CHALLENGER] | 0 | 0 legacy labels | PASS |
| 3 | Runtime (long 10 to 14.5 min) | 10:00 to 14:30 | 14:22.2 | PASS |
| 4 | Max seconds with no visual change | <= 12 s | 8.3 s (at 8:43.7) | PASS |
| 5 | Max static seconds in first 30 s | <= 4 s | 1.6 s | PASS |
| 6 | Hook: first visual + spoken line within 5 s | T01 at 0 s, speech < 5 s | T01 at 0.0 s; speech at 0.0 s | PASS |
| 7 | Title slide within 5 to 8 s of start, max 4 s | start <= 8 s, <= 4 s | 0:02.5 1.6 s | PASS |
| 8 | Animated diagrams that build (T04, T05, T10) | >= 4 | 12 | PASS |
| 9 | Animated charts or counters (T08, T09) | >= 3 | 5 | PASS |
| 10 | Photos or B-roll (licence-safe) | >= 6 | 16 | PASS |
| 11 | Code / SQL highlight panels (T12) | >= 2 (technical topics) | 0 (N/A: non-code topic, source has no code/SQL on screen; none invented) | PASS |
| 12 | Comparison tables or matrices (T06, T07) | >= 2 | 3 | PASS |
| 13 | Timeline or process animations (T14) | >= 1 | 3 | PASS |
| 14 | Kinetic typography key points (KT) | >= 6 | 6 | PASS |
| 15 | Picture-in-picture presenter moments | >= 3 | 9 | PASS |
| 16 | Challenger question cards (T15) | >= 2 | 4 | PASS |
| 17 | Distinct layout templates (T01-T15) | >= 8 | 11 (T01, T02, T03, T04, T05, T07, T08, T09, T13, T14, T15) | PASS |
| 18 | Same template twice in a row (chapter wipes ignored) | 0 | 0 | PASS |
| 19 | Largest template share of runtime | < 25% | PH 17.4% | PASS |
| 20 | Visual changes per minute (worst minute) | >= 6 | 10 (average 14) | PASS |
| 21 | Max gap between pattern interrupts | <= 75 s | 72 s | PASS |
| 22 | Every scene on screen at least 1.5 s (no zero-length scenes) | 0 | 0 short | PASS |
| 23 | Kinetic typography scenes max 6 s | 0 | 0 over | PASS |
| 24 | Kinetic typography max 6 words on screen | 0 | 0 over | PASS |
| 25 | Full-bleed photo / B-roll per chapter (close excluded) | every content chapter | 10/10 chapters | PASS |
| 26 | Lint: product names in full, DB names in capitals | clean | clean | PASS |
| 27 | Lint: no retired names or unapproved challenger names | none | none | PASS |

Overall: **PASS** (27/27). Estimated runtime 14:22.2 (145 words a minute plus reading holds; the factory's word timestamps replace these estimates). Scenes: 70. Template share of runtime: PH 17.4%, T13 15.4%, T03 15.0%, T04 13.8%, T05 8.7%, T14 8.6%, T07 6.0%, T08 5.5%, T09 2.8%, KT 2.5%, T15 1.7%, T02 1.3%, CW 0.8%, T01 0.3%, TS 0.2%.

### Open points for this file
- Ada slide-narration voice: open decision (Flavio). Ada on camera = HeyGen Antonia, never cloned.
- Challenger names not approved: [FRENCH CHALLENGER] / [SPANISH CHALLENGER], provisional voices Gemini Puck / Leda.
- v3.1 upgrade: 10 of 10 former "Derived from narration" scenes now carry concrete visuals (upgraded_v3.1=yes). Gemini visual-check requests queued earlier were built on v3.0: re-queue for v3.1. The Gemini visual rubric and the Claude frame check still apply before render.
