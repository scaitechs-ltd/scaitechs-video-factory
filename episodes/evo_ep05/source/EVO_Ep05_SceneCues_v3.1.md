---
peer_review: PeerReview_EVO_Ep05_v1.0 (21 Dec 2026, Team account peer-review worker P1): v2.1 supersedes v2.0; changes listed in the peer-review file; scene plan v3.1 supersedes EVO_Ep05_SceneCues_v3.0.md
clearance: public
title: EVO_Ep05 scene-cue script v3.1 (Visual Standard v3)
source: EVO_Ep05_Script_v2.1.md (Drive folder PeerReview_Ada_AI92_EVO_v1), narration identical word for word (validated)
standard: SCAITECHS Video Visual Standard v3.0 (Google Doc 1BIXWjKjfh6n6vQV9igEocVCNI_J-6vxtkxPTyZ2a8DI)
job: J09, 20 Dec 2026
method: "Automated cue pre-pass (Claude, rule-based on the catalogue trigger column, Standard 3.2 'auto-cueing'), validated by j09_validate.py. Stored as a new version; the source script is not changed. The Gemini visual rubric and Claude frame check still apply before render."
---

# Case Study: A University Sets Up Planned Maintenance in MRI Evolution

**Episode:** EVO_Ep05. **Source format:** v2 (NARRATION / ADA / CHALLENGER lines with ON SCREEN briefs).
**Area:** Area 1, CAFM / EAM. **Presenter:** Ada (AI-generated presenter, labelled as AI on screen; on camera HeyGen Antonia, never cloned). **Slide-narration voice:** OPEN DECISION for Flavio (Ada's narration voice is not chosen yet); any "Voice" line in the source header is history only.
**Challengers:** [FRENCH CHALLENGER] (young French man, provisional voice Gemini Puck) and [SPANISH CHALLENGER] (young Spanish woman, provisional voice Gemini Leda). Names not approved. The first challenger follows the J13 allocation; the two then alternate.
**Accent colour:** MRI Evolution dark green #1B5E3A (light #3E8E63). Neutrals: deep navy #0B1726, off-white #F5F7FA, mid grey #6B7785. Fonts Inter / JetBrains Mono. Icons Lucide, 2 px line.
**Format:** long, 16:9 master 1920x1080. **Code panels:** code_na=true (the source has 0 code/SQL visual(s); none invented, as the topic is not code-centred).

## How to read this file

- Spoken text is unchanged from the source. Labels: `NARRATION` = presenter voice-over; `ADA` lines keep the label `ADA`; challenger questions (`CHALLENGER` / `QUESTION`) become `[FRENCH CHALLENGER]` or `[SPANISH CHALLENGER]`. A paragraph or sentence may continue over several lines where a cue marks the trigger word; it is spoken as one.
- Cues are in double square brackets on their own line and are stripped before TTS (Standard 3.2). A scene cue opens a scene that lasts until the next one; `[[+ step=n]]` is a build step on the next word (for R01 sources, steps fire on the SCREEN anchor phrases). `brief` keeps the source's ON SCREEN / SCREEN content (its labels are the on-screen text); "Derived from narration" marks scenes added because the source had no visual there. `est` = estimated time at 145 words a minute plus reading holds.
- Numbers on counters and charts are only figures spoken in the script or its synthetic scenarios, labelled "illustrative" on screen. No new figures are invented.
- **Asset policy for every photo and B-roll brief (Standard 3.4):** source from Pexels, Pixabay or Unsplash only (free licences, no attribution required; credit anyway in the description). Log URL, author, licence and download date in assets/manifest.csv. No logos or trademarks, no identifiable people in endorsing or sensitive contexts, no real client sites or names, no editorial-only images, no AI images that imitate product screens. Every photo moves (Ken Burns or gentle pan).
- Chapter bar on every frame except the title slide, full-frame presenter open and close, and end card.

---

## 0. Title and series banner

[[T01 hook_burst | id=S01 | text="Schedules are the last ten..." | beats=0.8;1.6;2.4;3.2;4.0 | sfx=whoosh | broll="Full-bleed B-roll: university campus buildings at dusk, no signage" | kw="university campus buildings; empty lecture hall" | src="Pexels or Pixabay video" | motion="full-bleed B-roll with Ken Burns from frame 1; kinetic headline punches in word by word; icon pop" | est="0:00.0-0:02.9 (3 s)"]]

**NARRATION:** M R I Evolution Deep Dives.
[[TS title_slide | id=S02 | text="Case Study: A University Sets Up Planned Maintenance in MRI Evolution" | brief="House-style title slide in MRI dark green. Series banner: 'MRI Evolution Deep Dives'. Title: 'Case Study: A University Sets Up Planned Maintenance in MRI Evolution'. Label: 'Illustrative case study. All names and figures are synthetic.' Board in the London room shows the SCAITECHS logo and the topic title." | beats=1.2;2.4 | motion="house-style title slide; elements slide in staggered 0.1 s" | est="0:02.9-0:05.0 (2 s)"]]
Today: a case study in
[[T04 architecture | id=S03 | text="Case Study: A University Sets Up Planned..." | brief="Topic map: the episode's chapter titles build as nodes around the title" | beats=1.5;3.0;4.5 | items="Schedules are the last ten per cent; Meet DEMO University; Profile before you plan; Hierarchy and register; One task library, eight frequencies" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="0:05.0-0:11.6 (7 s)"]]
how a university sets up planned maintenance in M
[[+ step=2]]
R I Evolution, from spreadsheets to proof.

---

## 1. Schedules are the last ten per cent

[[CW chapter_wipe | id=S04 | text="Chapter 1 - Schedules are the last ten per cent" | chapter=1 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="0:11.6-0:12.2 (1 s)"]]

[[T02 presenter | id=S05 | text="I'm Ada, an AI-generated presenter." | slot=[ADA ON SCREEN] | layout=split with photo | staging="Ada standing near the board, tablet in hand; camera moves from full body to medium shot; AI presenter label in the corner." | lower_third="Ada, AI presenter, SCAITECHS Academy + AI-presenter label (4 s)" | photo="Right half: plant room pipes, valves and gauges, slow pan" | kw="plant room pipes and valves; HVAC plant room" | src="Pexels, Pixabay or Unsplash" | keywords="When people say 'let's set up...; But in every successful set-up we've...; The first ninety was the hierarchy..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="0:12.2-0:27.5 (15 s)"]]

**ADA:** I'm Ada, an AI-generated presenter.
[[+ step=2]]
When people say "let's set up P P M",
[[+ step=3]]
they usually mean "let's create schedules".
[[+ step=4]]
But in every successful set-up we've seen,
[[+ step=5]]
the schedules were the last ten per cent of
[[PH photo | id=X01 | text="Schedules are the last ten per cent" | photo="Full-bleed: HVAC unit maintenance, hands and tools only" | kw="HVAC maintenance hands tools; facility maintenance" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="0:27.5-0:30.8 (3 s)"]]
the work.
The first ninety was the hierarchy,
[[T03 pip | id=X02 | brief="previous visual returns and continues building" | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="0:30.8-0:33.3 (2 s)"]]
the register and the task library.

[[T09 chart | id=S06 | text="Schedules" | brief="Iceberg graphic: 'Schedules' above the waterline; 'Hierarchy', 'Register', 'Task library' below." | items="Schedules; Hierarchy; Register; Task library" | illustrative=true | motion="bars grow from baseline / line draws left to right; highlight moves to the key mark; takeaway title types in" | est="0:33.3-0:46.1 (13 s)"]]

**NARRATION:** Today we follow an invented university, step by step, through six months.
[[+ step=2 | text="Hierarchy"]]
Every name and number is synthetic, but the method is the one we'd use on a real estate.

[[T15 challenger | id=S07 | text="Why a university? Most of us don't run campuses." | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="0:46.1-0:50.2 (4 s)"]]

**[FRENCH CHALLENGER]:** Why a university?
Most of us don't run campuses.

[[T02 presenter | id=S08 | text="Because a campus squeezes every P..." | slot=[ADA ON SCREEN] | layout=full frame | keywords="If the method works there, it..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="0:50.2-1:05.9 (16 s)"]]

**ADA:** Because a campus squeezes every P P M problem into one place:
[[+ step=2]]
laboratories, residences, a pool, listed buildings, and a calendar that changes the whole estate three times a year.
[[+ step=3]]
If the method works there, it travels.

---

## 2. Meet DEMO University

[[CW chapter_wipe | id=S09 | text="Chapter 2 - Meet DEMO University" | chapter=2 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="1:05.9-1:06.5 (1 s)"]]

[[T04 architecture | id=S10 | text="Animated campus map: two sites, DEMO Main..." | brief="Animated campus map: two sites, DEMO Main Campus (29 buildings) and DEMO Riverside Campus (13 buildings). Icons for labs, residences, sports centre, library." | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="1:06.5-1:27.6 (21 s)"]]

**NARRATION:** DEMO University has forty-two buildings on two campuses.
[[+ step=2]]
Twenty-four in-house engineers, plus specialist subcontractors for lifts, fire alarms, water hygiene and fume cupboards.
[[+ step=3]]
Planned maintenance runs from seven spreadsheets, one per trade, and paper logbooks in plant rooms.
[[+ step=4]]
Nobody can say, with confidence, how many statutory checks are overdue today.

[[T05 migration_path | id=S11 | text="Lock SLA targets, tasks and PPM schedules to ensure they can't be edited" | brief="Quote card from MRI Software's public product page: 'Lock SLA targets, tasks and PPM schedules to ensure they can't be edited'. Source line: 'MRI Software, accessed 20 December 2026'." | items="Lock SLA targets, tasks and PPM schedules to ensure they can't be edited; MRI Software, accessed 20 December 2026" | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | est="1:27.6-1:31.7 (4 s)"]]

**NARRATION:** The estates team has licensed M R I Evolution.
[[PH photo | id=X03 | text="Meet DEMO University" | photo="Full-bleed: university campus buildings at dusk, no signage" | kw="university campus buildings; empty lecture hall" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="1:31.7-1:37.5 (6 s)"]]
M R I Software's public material describes locking tasks and P P M schedules,
[[T05 migration_path | id=X04 | brief="previous visual returns and continues building" | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | est="1:37.5-1:51.2 (14 s)"]]
industry-standard P P M content, and a mobile workforce hub that works offline.
[[+ step=4]]
The brief from the director: one auditable regime within six months,
[[+ step=5]]
and a monthly compliance pack the committee can trust.

---

## 3. Profile before you plan

[[CW chapter_wipe | id=S12 | text="Chapter 3 - Profile before you plan" | chapter=3 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="1:51.2-1:51.8 (1 s)"]]

[[T07 comparison | id=S13 | text="Profiling table builds row by row: 6,800..." | brief="Profiling table builds row by row: 6,800 rows; about 1,100 duplicates; 610 with no usable location; 23 frequency spellings; 1,240 statutory rows; 380 rows with no asset." | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | est="1:51.8-2:05.0 (13 s)"]]

**NARRATION:** The temptation is to import on day one.
The team spends a week counting instead.
[[+ step=2]]
Six thousand eight hundred rows.
About eleven hundred duplicates, because two trades listed the same asset.
[[T08 metric | id=X23 | text="610 rows" | brief="Counter for the figure spoken here: '610 rows' (Six hundred and ten rows say 'main plant room', and nine buildings have one.)" | illustrative=true | sfx=tick | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="2:05.0-2:10.8 (6 s)"]]
Six hundred and ten rows say "main plant room", and nine buildings have one.
[[T07 comparison | id=X24 | brief="previous visual returns and continues building" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | est="2:10.8-2:13.3 (2 s)"]]
Twenty-three ways of writing a frequency.

[[T04 architecture | id=S14 | text="Statutory flag = cell colour" | brief="A spreadsheet row with a red fill colour; a label appears: 'Statutory flag = cell colour'." | items="Statutory flag = cell colour" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="2:13.3-2:19.9 (7 s)"]]

**NARRATION:** And the most important finding: some trades marked statutory work with a red fill colour.
[[PH photo | id=X05 | text="Profile before you plan" | photo="Full-bleed: laptop with a generic spreadsheet on screen, shallow focus" | kw="spreadsheet on laptop screen; data centre aisle" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="2:19.9-2:25.7 (6 s)"]]
An automated import would have dropped the most important attribute in the file, silently.
[[T04 architecture | id=X06 | brief="previous visual returns and continues building" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="2:25.7-2:37.3 (12 s)"]]
Three hundred and eighty rows had no asset at all,
[[+ step=4]]
just a task such as checking the gutters on a block.
Those become location-based tasks, not fake assets.

[[T15 challenger | id=S15 | text="So profiling is really about finding what an import would lose?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="2:37.3-2:42.2 (5 s)"]]

**[SPANISH CHALLENGER]:** So profiling is really about finding what an import would lose?

[[T02 presenter | id=S16 | text="Exactly." | slot=[ADA ON SCREEN] | layout=full frame | keywords="Count it, classify it, and decide..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="2:42.2-2:48.4 (6 s)"]]

**ADA:** Exactly.
Count it, classify it, and decide what every column means before anything moves.

---

## 4. Hierarchy and register

[[CW chapter_wipe | id=S17 | text="Chapter 4 - Hierarchy and register" | chapter=4 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="2:48.4-2:49.0 (1 s)"]]

[[T04 architecture | id=S18 | text="Four-level tree: Site, Building, Floor, Room, with..." | brief="Four-level tree: Site, Building, Floor, Room, with codes DEMO-S1, DEMO-B07, DEMO-B07-F00, DEMO-B07-F00-R012." | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="2:49.0-3:04.3 (15 s)"]]

**NARRATION:** Phase one lays foundations.
Four levels: site, building, floor, room.
[[+ step=2]]
Building codes are neutral, because buildings change use and universities rename them after donors.
[[+ step=3]]
Rooms go in by priority: plant rooms, laboratories, kitchens and residences first.

[[T07 comparison | id=S19 | text="Register individually" | brief="Two-column card: 'Register individually' (boilers, lifts, fire alarm panels, emergency lighting circuits, sentinel outlets, fume cupboards) versus 'Group by location' (toilet extract fans, door closers, signage)." | items="Register individually; Group by location" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | est="3:04.3-3:20.8 (17 s)"]]

**NARRATION:** Then a written rule for the register.
[[+ step=2 | text="Group by location"]]
An item gets its own record if it has its own statutory duty,
[[+ step=3]]
a failure history worth tracking, or a replacement cost above the agreed threshold.
Everything else is grouped by room.

[[T13 checklist | id=S20 | text="Four-row de-duplication example: AHU 2 listed by..." | brief="Four-row de-duplication example: AHU 2 listed by mechanical, electrical and controls; AHU 3 marked removed." | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | est="3:20.8-3:27.0 (6 s)"]]

**NARRATION:** De-duplication runs in two passes.
A strong match on building, type and serial number.
[[PH photo | id=X07 | text="Hierarchy and register" | photo="Full-bleed: plant room pipes, valves and gauges, slow pan" | kw="plant room pipes and valves; HVAC plant room" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="3:27.0-3:34.5 (7 s)"]]
Then a weak match, checked by a person.
In our example, one air handling unit appears three times,
[[T13 checklist | id=X08 | brief="previous visual returns and continues building" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | est="3:34.5-3:40.3 (6 s)"]]
once per trade, and a fourth row describes a unit removed two years ago.
[[KT kinetic | id=X22 | text="Hierarchy and register" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="3:40.3-3:44.8 (5 s)"]]
Without the survey, it would have generated maintenance on fresh air.

[[T07 comparison | id=S21 | text="Before and after table: 6,800 rows to..." | brief="Before and after table: 6,800 rows to 4,950; assets with no location 610 to 0; 210 assets found on survey." | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | est="3:44.8-3:58.9 (14 s)"]]

**NARRATION:** After a three-week survey, six thousand eight hundred rows become four thousand nine hundred
[[+ step=2]]
and fifty assets, every one located, scored for criticality, and reconciled back to the source with every difference explained.

---

## 5. One task library, eight frequencies

[[CW chapter_wipe | id=S22 | text="Chapter 5 - One task library, eight frequencies" | chapter=5 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="3:58.9-3:59.5 (1 s)"]]

[[T04 architecture | id=S23 | text="pass / fail per circuit" | brief="Emergency lighting task card with five single-action steps; 'pass / fail per circuit' highlighted as a data field." | items="pass / fail per circuit" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="3:59.5-4:18.9 (19 s)"]]

**NARRATION:** Phase three is the task library.
One controlled instruction set per asset type.
[[+ step=2]]
One verb per step, so an engineer can tick it on a phone.
[[+ step=3]]
Readings captured as data, not buried in notes.
Statutory steps flagged.
[[+ step=4]]
And one owner, so there are no local copies.

[[T07 comparison | id=S24 | text="Bi-annual" | brief="Mapping table animates: 23 spellings collapse into 8 controlled frequencies. 'Bi-annual' flashes amber." | items="Bi-annual" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | est="4:18.9-4:28.8 (10 s)"]]

**NARRATION:** Twenty-three spellings of frequency become eight controlled values, and the mapping table is kept
[[+ step=2]]
so anyone can see how a row was read.
[[PH photo | id=X09 | text="One task library, eight frequencies" | photo="Full-bleed: empty hospital corridor, soft light, no people, no signage" | kw="empty hospital corridor; hospital plant room" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="4:28.8-4:35.0 (6 s)"]]
Watch "bi-annual": in one sheet it meant twice a year, in another every two years.

[[T04 architecture | id=S25 | text="Examples only. Confirm with your competent persons and current guidance." | brief="Statutory anchors card: lifts six-monthly (LOLER), LEV at least every 14 months (COSHH), sentinel outlets monthly, fire alarm weekly test, emergency lighting monthly. Footnote: 'Examples only. Confirm with your competent persons and current guidance.'" | items="Examples only. Confirm with your competent persons and current guidance." | pip=Ada | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="4:35.0-4:47.0 (12 s)"]]

**NARRATION:** Statutory frequencies are anchored to published guidance and to S F G twenty,
[[+ step=2]]
then confirmed by the university's competent persons.
They're examples for teaching, not a rule book.
[[KT kinetic | id=X20 | text="One task library, eight frequencies" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="4:47.0-4:52.4 (5 s)"]]
Your written schemes and risk assessments can set different intervals, and those win.
[[T04 architecture | id=X21 | brief="previous visual returns and continues building" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="4:52.4-4:59.9 (7 s)"]]
Every change to the library is dated, so an auditor can see which instruction applied on which day.

---

## 6. Fixed or floating, and the stagger

[[CW chapter_wipe | id=S26 | text="Chapter 6 - Fixed or floating, and the stagger" | chapter=6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="4:59.9-5:00.5 (1 s)"]]

[[T02 presenter | id=S27 | text="Here's the decision that quietly breaks..." | slot=[ADA ON SCREEN] | layout=full frame | staging="Ada seated at the meeting table; board behind her shows a calendar." | keywords="Does the next visit count from..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="5:00.5-5:10.8 (10 s)"]]

**ADA:** Here's the decision that quietly breaks compliance.
[[+ step=2]]
Does the next visit count from the due date, or from the day the work was done?

[[T14 timeline | id=S28 | text="maximum interval" | brief="Timeline: fume cupboard due 10 March 2026, done 2 April 2026. Fixed: next due 10 May 2027. Floating: next due 2 June 2027. Three cycles drawn; the floating line drifts past a red 'maximum interval' marker." | items="maximum interval" | motion="line draws (linear); milestones pop as named; now marker slides" | est="5:10.8-5:36.4 (26 s)"]]

**NARRATION:** A fume cupboard on a fourteen-month cycle was due on the tenth of March,
[[+ step=2]]
and tested late, on the second of April.
[[+ step=3]]
With a fixed interval, the next one is due on the tenth of May next year.
[[+ step=4]]
With a floating interval, the second of June.
[[+ step=5]]
Do that three times and the cycle drifts past the legal maximum without anyone noticing.

[[PH photo | id=S29 | text="Fixed or floating, and the stagger" | photo="Full-bleed: industrial pump and pipework, slow pan" | kw="industrial water pump; pump station pipes" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="5:36.4-5:49.7 (13 s)"]]

**NARRATION:** The rule in the case: fixed intervals for statutory work, floating for condition-based tasks like filter changes.
[[+ step=2]]
How your release names those options is something to confirm with M R I.

[[T15 challenger | id=S30 | text="And staggering? Isn't that just spreading things out?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="5:49.7-5:53.4 (4 s)"]]

**[FRENCH CHALLENGER]:** And staggering?
Isn't that just spreading things out?

[[T14 timeline | id=S31 | text="Bar chart: before, a tall bar in..." | brief="Bar chart: before, a tall bar in week one; after, twelve even bars of about 130 jobs and a small catch-up week 13." | pip=Ada | motion="line draws (linear); milestones pop as named; now marker slides" | est="5:53.4-6:14.5 (21 s)"]]

**NARRATION:** It's arithmetic.
Fifteen hundred and sixty quarterly jobs over twelve start weeks is a target of a hundred
[[+ step=2]]
and thirty a week.
Sort buildings largest first, and drop each into the week with the lowest running total.
[[+ step=3]]
The peak week falls from thirty-one per cent of the quarter to twelve.
[[KT kinetic | id=X19 | text="Fixed or floating, and the stagger" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="6:14.5-6:17.4 (3 s)"]]
Engineers notice that on the first Monday.

[[PH photo | id=S32 | text="Fixed or floating, and the stagger" | photo="Full-bleed: HVAC unit maintenance, hands and tools only" | kw="HVAC maintenance hands tools; facility maintenance" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="6:17.4-6:27.3 (10 s)"]]

**NARRATION:** Then statutory schedules are locked, and only the P P M coordinator can unlock them,
[[+ step=2]]
with a log of who, when and why.

---

## 7. Pilot with real generation runs

[[CW chapter_wipe | id=S33 | text="Chapter 7 - Pilot with real generation runs" | chapter=7 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="6:27.3-6:27.9 (1 s)"]]

[[T07 comparison | id=S34 | text="old regime wrong" | brief="Reconciliation table for six pilot buildings: expected 296, generated 300, difference plus 4; each row gets a reason chip: 'old regime wrong', 'new regime wrong', 'agreed change'." | items="old regime wrong; new regime wrong; agreed change" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | hold=1.5 | est="6:27.9-6:55.4 (28 s)"]]

**NARRATION:** Phase four pilots six buildings for a month.
[[+ step=2 | text="new regime wrong"]]
Each week the team generates the next period's work and compares it with what the spreadsheets would have produced.
[[+ step=3 | text="agreed change"]]
Two hundred and ninety-six expected, three hundred generated.
A difference is fine.
An unexplained difference is not.

[[+ step=4]]
**NARRATION:** Every row gets a reason.
Eight fume cupboards found on the survey: the old regime was wrong.
[[PH photo | id=X10 | text="Pilot with real generation runs" | photo="Full-bleed: high-rise residential block exterior, looking up, no signage" | kw="high-rise residential building exterior; apartment tower" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="6:55.4-7:00.8 (5 s)"]]
Four sentinel outlets with no schedule: the new regime was wrong, and fixed.
[[T07 comparison | id=X11 | brief="previous visual returns and continues building" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | est="7:00.8-7:04.5 (4 s)"]]
Pool plant split into three assets: an agreed change.

[[T15 challenger | id=S35 | text="What did the pilot actually catch?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="7:04.5-7:07.4 (3 s)"]]

**[SPANISH CHALLENGER]:** What did the pilot actually catch?

[[T03 pip | id=S36 | text="Fourteen schedules on removed assets." | main="answer keywords build beside the presenter" | keywords="Nine statutory asset types missing schedules...; And monthly emergency lighting tests landing...; All fixed before three go-live waves..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="7:07.4-7:13.6 (6 s)"]]

**NARRATION:** Fourteen schedules on removed assets.
Nine statutory asset types missing schedules on some assets.
[[KT kinetic | id=X17 | text="Pilot with real generation runs" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="7:13.6-7:19.0 (5 s)"]]
And monthly emergency lighting tests landing on the same day in every building.
[[T03 pip | id=X18 | brief="previous visual returns and continues building" | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="7:19.0-7:25.2 (6 s)"]]
All fixed before three go-live waves of twelve buildings, each with its own first-run reconciliation.

---

## 8. Proving compliance

[[CW chapter_wipe | id=S37 | text="Chapter 8 - Proving compliance" | chapter=8 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="7:25.2-7:25.8 (1 s)"]]

[[T07 comparison | id=S38 | text="Compliance pack definitions table: on-time rate, overdue..." | brief="Compliance pack definitions table: on-time rate, overdue at month end, completed late, remedials open more than 30 days, statutory assets with no schedule (target zero)." | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | est="7:25.8-7:33.2 (7 s)"]]

**NARRATION:** Phase five defines the monthly compliance pack, with one written definition per measure and a named owner.

[[T08 metric | id=S39 | text="Worked calculation: 640 due; 608 on time..." | brief="Worked calculation: 640 due; 608 on time; 18 late; 14 open. On-time rate 608 ÷ 640 = 95.0%. Overdue at month end 14 + 8 carried = 22." | illustrative=true | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="7:33.2-7:54.7 (22 s)"]]

**NARRATION:** In month six, six hundred and forty statutory tasks fall due.
[[+ step=2]]
Six hundred and eight are done on time: ninety-five per cent.
[[+ step=3]]
But overdue at month end is twenty-two, not fourteen, because eight were carried from earlier months.
[[+ step=4]]
Say so on the slide, or the committee will draw the wrong conclusion.

[[T02 presenter | id=S40 | text="And here's the scenario that matters..." | slot=[ADA ON SCREEN] | layout=full frame | staging="Ada at the table, turning to the camera." | keywords="In month three the pack showed...; Then someone asked how many faults...; Thirty-one emergency lighting failures had been..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="7:54.7-8:07.5 (13 s)"]]

**ADA:** And here's the scenario that matters most.
In month three the pack showed ninety-six per cent on time.
[[+ step=2]]
Then someone asked how many faults those inspections found, and nobody knew.
[[KT kinetic | id=X16 | text="Proving compliance" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="8:07.5-8:12.1 (5 s)"]]
Thirty-one emergency lighting failures had been open for over two months.

[[PH photo | id=S41 | text="Proving compliance" | photo="Full-bleed: laptop showing an out-of-focus dashboard" | kw="dashboard on laptop blurred; analytics screen" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="8:12.1-8:24.9 (13 s)"]]

**NARRATION:** The fix: raise remedials from the inspection, so the link is kept, and report remedials open over thirty days.
[[+ step=2]]
An inspection that finds a fault nobody fixes is not compliance.

[[T15 challenger | id=S42 | text="Where should the pack be built?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="8:24.9-8:27.8 (3 s)"]]

**[FRENCH CHALLENGER]:** Where should the pack be built?

[[T03 pip | id=S43 | text="Supervisors use the built-in dashboards." | main="answer keywords build beside the presenter" | keywords="The committee gets a Microsoft Power...; Either way, the definition table is..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="8:27.8-8:46.4 (19 s)"]]

**NARRATION:** Supervisors use the built-in dashboards.
[[+ step=2]]
The committee gets a Microsoft Power B I heatmap on a read-only feed, which a later video in this series covers.
[[+ step=3]]
Either way, the definition table is the contract: the slide and the grid must return the same number.

---

## 9. The set-up checklist

[[CW chapter_wipe | id=S44 | text="Chapter 9 - The set-up checklist" | chapter=9 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="8:46.4-8:47.0 (1 s)"]]

[[T13 checklist | id=S45 | text="Checklist" | brief="Checklist ticks one by one; chapter bar shows 'Checklist'." | items="Checklist" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | est="8:47.0-9:06.8 (20 s)"]]

**NARRATION:** Source data profiled.
Hierarchy loaded where the maintenance happens.
Registration rule written.
De-duplication reviewed, survey complete, totals reconciled.
[[+ step=2]]
One task library with readings as data.
Frequencies mapped.
Statutory intervals confirmed and fixed.
[[+ step=3]]
Start weeks staggered around the calendar.
Statutory schedules locked.
Every pilot run reconciled.
Remedials linked.
[[PH photo | id=X12 | text="The set-up checklist" | photo="Full-bleed: laptop showing an out-of-focus dashboard" | kw="dashboard on laptop blurred; analytics screen" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="9:06.8-9:08.9 (2 s)"]]
Compliance defined before it's reported.
[[T13 checklist | id=X13 | brief="previous visual returns and continues building" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | est="9:08.9-9:15.9 (7 s)"]]
And a monthly control report for statutory assets with no active schedule, with a target of zero.

[[T15 challenger | id=S46 | text="If I could only do one thing?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="9:15.9-9:19.2 (3 s)"]]

**[SPANISH CHALLENGER]:** If I could only do one thing?

[[T02 presenter | id=S47 | text="Reconcile the first generation run." | slot=[ADA ON SCREEN] | layout=full frame | keywords="Expected against generated, every difference explained.; It catches more errors than any..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="9:19.2-9:27.5 (8 s)"]]

**ADA:** Reconcile the first generation run.
Expected against generated, every difference explained.
It catches more errors than any review meeting.

---

## 10. Close and end card

[[CW chapter_wipe | id=S48 | text="Close" | chapter=10 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="9:27.5-9:28.1 (1 s)"]]

[[T13 checklist | id=S49 | text="Foundations before schedules" | brief="Summary slide with three takeaways: 'Foundations before schedules', 'Fixed intervals for statutory work', 'Reconcile every first run'." | items="Foundations before schedules; Fixed intervals for statutory work; Reconcile every first run" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="9:28.1-9:39.5 (11 s)"]]

**NARRATION:** Foundations before schedules.
Fixed intervals for statutory work.
Reconcile every first run.
[[+ step=2 | text="Fixed intervals for statutory work"]]
The full case study, with the de-duplication rule, the stagger calculation
[[KT kinetic | id=X14 | text="Close" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="9:39.5-9:43.6 (4 s)"]]
and the compliance definitions, is on the Sky Tecks website.
[[T13 checklist | id=X15 | brief="previous visual returns and continues building" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | est="9:43.6-9:50.3 (7 s)"]]
Next in the series: helpdesk, reactive jobs and S L As in M R I Evolution.

[[EC end_card | id=S50 | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | brief="End card: 'Flavio Negri, Director and Chief Architect, SCAITECHS LTD', info@scaitechs.com, UK landline, pointers to the next video (Helpdesk, Reactive Jobs and SLAs in MRI Evolution) and the full article on the website. Disclaimer: 'Indicative information only. DEMO University and all figures are synthetic. Statutory frequencies are examples; confirm with your competent persons and current guidance. Validate with MRI Software documentation, your licensed release notes and your own testing. SCAITECHS LTD accepts no responsibility for errors or for decisions based on this content. MRI Evolution is a product of MRI Software; SCAITECHS LTD is independent.' AI presenter notice: 'Ada is an AI-generated presenter. The voice is synthetic.'" | disclaimer="General information only, not professional advice. Examples are synthetic. SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice. SCAITECHS LTD is not affiliated with MRI Software." | ai_notice="Ada is an AI-generated presenter. The voice is synthetic." | beats=1.5;3.0;4.5 | motion="end card elements slide in staggered; disclaimer and AI-presenter label" | est="9:50.3-10:03.1 (13 s)"]]

**NARRATION:** Thanks for watching.
The presenter and voice in this video are AI-generated.
[[+ step=2]]
Examples are synthetic; always validate with M R I Software's documentation, your competent persons and your own testing.



## Self-check against Visual Standard v3 (generated by j09_validate.py)

| # | Rule (Visual Standard v3, long format) | Required | This file | Result |
|---|---|---|---|---|
| 1 | Narration identical to source (turns, order, words) | 0 differences | 39/39 turns, 0 differences | PASS |
| 2 | Speaker labels use presenter / [FRENCH or SPANISH CHALLENGER] | 0 | 0 legacy labels | PASS |
| 3 | Runtime (long 10 to 14.5 min) | 10:00 to 14:30 | 10:03.1 | PASS |
| 4 | Max seconds with no visual change | <= 12 s | 8.7 s (at 8:30.2) | PASS |
| 5 | Max static seconds in first 30 s | <= 4 s | 3.7 s | PASS |
| 6 | Hook: first visual + spoken line within 5 s | T01 at 0 s, speech < 5 s | T01 at 0.0 s; speech at 0.0 s | PASS |
| 7 | Title slide within 5 to 8 s of start, max 4 s | start <= 8 s, <= 4 s | 0:02.9 2.1 s | PASS |
| 8 | Animated diagrams that build (T04, T05, T10) | >= 4 | 10 | PASS |
| 9 | Animated charts or counters (T08, T09) | >= 3 | 3 | PASS |
| 10 | Photos or B-roll (licence-safe) | >= 6 | 12 | PASS |
| 11 | Code / SQL highlight panels (T12) | >= 2 (technical topics) | 0 (N/A: non-code topic, source has no code/SQL on screen; none invented) | PASS |
| 12 | Comparison tables or matrices (T06, T07) | >= 2 | 8 | PASS |
| 13 | Timeline or process animations (T14) | >= 1 | 2 | PASS |
| 14 | Kinetic typography key points (KT) | >= 6 | 6 | PASS |
| 15 | Picture-in-picture presenter moments | >= 3 | 6 | PASS |
| 16 | Challenger question cards (T15) | >= 2 | 6 | PASS |
| 17 | Distinct layout templates (T01-T15) | >= 8 | 11 (T01, T02, T03, T04, T05, T07, T08, T09, T13, T14, T15) | PASS |
| 18 | Same template twice in a row (chapter wipes ignored) | 0 | 0 | PASS |
| 19 | Largest template share of runtime | < 25% | T04 16.6% | PASS |
| 20 | Visual changes per minute (worst minute) | >= 6 | 11 (average 13) | PASS |
| 21 | Max gap between pattern interrupts | <= 75 s | 28 s | PASS |
| 22 | Every scene on screen at least 1.5 s (no zero-length scenes) | 0 | 0 short | PASS |
| 23 | Kinetic typography scenes max 6 s | 0 | 0 over | PASS |
| 24 | Kinetic typography max 6 words on screen | 0 | 0 over | PASS |
| 25 | Full-bleed photo / B-roll per chapter (close excluded) | every content chapter | 9/9 chapters | PASS |
| 26 | Lint: product names in full, DB names in capitals | clean | clean | PASS |
| 27 | Lint: no retired names or unapproved challenger names | none | none | PASS |

Overall: **PASS**. Estimated runtime 10:01.8 (145 words a minute plus reading holds; the factory's word timestamps replace these estimates). Scenes: 64. Template share of runtime: T04 16.6%, T07 15.8%, PH 12.0%, T02 11.4%, T13 9.5%, T14 7.8%, T03 5.3%, KT 4.5%, T08 4.5%, T15 3.6%, T05 3.0%, EC 2.1%, T09 2.1%, CW 1.0%, T01 0.5%, TS 0.4%.

### Open points for this file
- Ada slide-narration voice: open decision (Flavio). Ada on camera = HeyGen Antonia, never cloned.
- Challenger names not approved: [FRENCH CHALLENGER] / [SPANISH CHALLENGER], provisional voices Gemini Puck / Leda.
- Automated pre-pass: scenes marked "Derived from narration" were added where the source had no visual brief, to meet the v3 counts; the counters only show figures spoken in the script. Check them in the Gemini visual rubric and the Claude frame check before render.
