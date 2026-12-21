---
peer_review: PeerReview_AI92_Ep07_v1.0 (21 Dec 2026, Team account peer-review worker P1): v2.1 supersedes v2.0; changes listed in the peer-review file; scene plan v3.2 supersedes AI92_Ep07_SceneCues_v3.1.md
clearance: public
title: AI92_Ep07 scene-cue script v3.2 (Visual Standard v3)
source: AI92_Ep07_Script_v2.1.md (Drive folder PeerReview_Ada_AI92_EVO_v1), narration identical word for word (validated)
standard: SCAITECHS Video Visual Standard v3.0 (Google Doc 1BIXWjKjfh6n6vQV9igEocVCNI_J-6vxtkxPTyZ2a8DI)
job: J09, 20 Dec 2026; v3.1 upgrade 21 Dec 2026 (day-run worker D5)
upgrade: "v3.1 replaces every scene marked Derived from narration with a concrete visual (diagram, comparison, payload table, code or config window, timeline, checklist) built only from facts in the source script; upgraded scenes carry upgraded_v3.1=yes. Narration unchanged word for word. v3.0 is kept unchanged."
method: "Automated cue pre-pass (Claude, rule-based on the catalogue trigger column, Standard 3.2 'auto-cueing'), validated by j09_validate.py. Stored as a new version; the source script is not changed. The Gemini visual rubric and Claude frame check still apply before render."
---

# Scenario: Location Strategies and PM Rationalisation for a Healthcare Estate

**Episode:** AI92_Ep07. **Source format:** v2 (NARRATION / ADA / CHALLENGER lines with ON SCREEN briefs).
**Area:** Area 1, CAFM / EAM. **Presenter:** Ada (AI-generated presenter, labelled as AI on screen; on camera HeyGen Antonia, never cloned). **Slide-narration voice:** OPEN DECISION for Flavio (Ada's narration voice is not chosen yet); any "Voice" line in the source header is history only.
**Challengers:** [FRENCH CHALLENGER] (young French man, provisional voice Gemini Puck) and [SPANISH CHALLENGER] (young Spanish woman, provisional voice Gemini Leda). Names not approved. The first challenger follows the J13 allocation; the two then alternate.
**Accent colour:** IBM Maximo blue #1F5FBF (light #5B8FE0). Neutrals: deep navy #0B1726, off-white #F5F7FA, mid grey #6B7785. Fonts Inter / JetBrains Mono. Icons Lucide, 2 px line.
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

[[T01 hook_burst | id=S01 | text="An invented estate, a real..." | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | sfx=whoosh | broll="Full-bleed B-roll: empty hospital corridor, soft light, no people, no signage" | kw="empty hospital corridor; hospital plant room" | src="Pexels or Pixabay video" | motion="full-bleed B-roll with Ken Burns from frame 1; kinetic headline punches in word by word; icon pop" | est="0:00.0-0:04.1 (4 s)"]]

**NARRATION:** Maximo Application Suite nine point two and A I.
[[TS title_slide | id=S02 | text="Scenario: Location Strategies and PM Rationalisation for a Healthcare Estate" | brief="House-style title slide. Series banner: 'Maximo Application Suite 9.2 and AI'. Title: 'Scenario: Location Strategies and PM Rationalisation for a Healthcare Estate'. Label: 'Illustrative scenario. The estate is invented.' Board in the London room shows the SCAITECHS logo and the topic title." | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | motion="house-style title slide; elements slide in staggered 0.1 s" | est="0:04.1-0:07.4 (3 s)"]]
Today: location strategies and P M rationalisation for
[[KT kinetic | id=S03 | text="Healthcare estate" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | motion="words punch in and stack; area-colour underline sweep" | hold=0.4 | est="0:07.4-0:09.1 (2 s)"]]
a healthcare estate.

---

## 1. An invented estate, a real problem

[[CW chapter_wipe | id=S04 | text="Chapter 1 - An invented estate, a real problem" | chapter=1 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="0:09.1-0:09.7 (1 s)"]]

[[T02 presenter | id=S05 | text="I'm Ada, an AI-generated presenter." | slot=[ADA ON SCREEN] | layout=split with photo | staging="Ada standing close to her desk, tablet in hand; camera zooms from full body to close-up; AI presenter label in the corner." | lower_third="Ada, AI presenter, SCAITECHS Academy + AI-presenter label (4 s)" | photo="Right half: service desk with headsets and monitors, faces not identifiable" | kw="service desk headset office; IT support desk" | src="Pexels, Pixabay or Unsplash" | keywords="Today's estate is invented from top...; We call it Demo Estates: twenty-two..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | est="0:09.7-0:25.0 (15 s)"]]

**ADA:** I'm Ada, an AI-generated presenter.
[[+ step=2]]
Today's estate is invented from top to bottom.
[[+ step=3]]
We call it Demo Estates:
[[+ step=4]]
twenty-two sites, twelve thousand locations,
[[+ step=5]]
thirty thousand assets, all on Maximo seven point six
[[+ step=6]]
point one point two.

[[PH photo | id=S06 | text="DEMO Estates (fictional). 22 sites. 6,500 active PMs. 2,100 job plans. Upgrade..." | brief="Scenario card: 'DEMO Estates (fictional). 22 sites. 6,500 active PMs. 2,100 job plans. Upgrade date fixed.'" | items="DEMO Estates (fictional). 22 sites. 6,500 active PMs. 2,100 job plans. Upgrade date fixed." | tag="Synthetic example" | photo="Full-bleed: HVAC unit maintenance, hands and tools only" | kw="HVAC maintenance hands tools; facility maintenance" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | est="0:25.0-0:44.0 (19 s)"]]

**NARRATION:** Six and a half thousand active P Ms.
[[+ step=2]]
Two thousand one hundred job plans.
A fixed date for the move to Maximo Application Suite nine point two,
[[+ step=3]]
and a wish to adopt Reliability Strategies, with strategies on locations
and job plans generated from mitigation activities.

[[T07 comparison | id=S07 | text="Three symptom icons: a heavy and a..." | brief="Three symptom icons: a heavy and a light scale; two different job plans for the same unit; a planned-versus-booked hours gap." | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | pip=Ada | hold=1.5 | est="0:44.0-1:06.6 (23 s)"]]

**NARRATION:** The symptoms will sound familiar.
Engineers think the programme is too heavy in places and too thin in others.
[[+ step=2]]
An audit finds different job plans for the same plant at different sites.
[[+ step=3]]
Planned hours don't match the hours technicians book.
And nobody can quickly say which P Ms are statutory.

[[T15 challenger | id=S08 | text="And presumably no statutory date can be missed while all this changes?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="1:06.6-1:11.9 (5 s)"]]

**[FRENCH CHALLENGER]:** And presumably no statutory date can be missed while all this changes?

[[T02 presenter | id=S09 | text="Not one." | slot=[ADA ON SCREEN] | layout=full frame | keywords="That's the constraint that shapes everything..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="1:11.9-1:16.1 (4 s)"]]

**ADA:** Not one.
That's the constraint that shapes everything else.

---

## 2. Three options, one choice

[[CW chapter_wipe | id=S10 | text="Chapter 2 - Three options, one choice" | chapter=2 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="1:16.1-1:16.7 (1 s)"]]

[[T07 comparison | id=S11 | text="Like-for-like, review later" | brief="Options table builds: A 'Like-for-like, review later'; B 'Full rationalisation first'; C 'Migrate all, decide now, replace in waves' (highlighted)." | items="Like-for-like, review later; Full rationalisation first; Migrate all, decide now, replace in waves" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | hold=1.5 | pip=Ada | est="1:16.7-1:36.8 (20 s)"]]

**NARRATION:** Three options.
Move all six and a half thousand P Ms unchanged
[[+ step=2 | text="Full rationalisation first"]]
and review later: lowest technical risk, but the waste and gaps come with you,
[[+ step=3 | text="Migrate all, decide now, replace in waves"]]
and decisions get harder after go-live.
Review every P M against strategies before the upgrade: there isn't time.
[[PH photo | id=X01 | text="Three options, one choice" | photo="Full-bleed: laptop with a generic spreadsheet on screen, shallow focus" | kw="spreadsheet on laptop screen; data centre aisle" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="1:36.8-1:44.2 (7 s)"]]
Or the middle path.
Migrate everything unchanged.
Decide keep, replace or retire for every pilot P M now.
[[T07 comparison | id=X02 | brief="previous visual returns and continues building" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | hold=1.5 | est="1:44.2-1:48.2 (4 s)"]]
And replace in waves after go-live.

[[T14 timeline | id=S12 | text="Engineering time: 2 days a month." | brief="Calendar strip: 'Engineering time: 2 days a month.' 'Clinical access windows required.'" | items="Engineering time: 2 days a month.; Clinical access windows required." | motion="line draws (linear); milestones pop as named; now marker slides" | hold=1.5 | est="1:48.2-2:01.7 (13 s)"]]

**NARRATION:** The team chooses the middle path, knowing it has two engineering days a month,
[[+ step=2 | text="Clinical access windows required."]]
and that any new task in a clinical area needs an agreed access window.

---

## 3. What the profile showed

[[CW chapter_wipe | id=S13 | text="Chapter 3 - What the profile showed" | chapter=3 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="2:01.7-2:02.3 (1 s)"]]

[[T13 checklist | id=S14 | text="Air handling units (by position)" | brief="Three pilot class cards: 'Air handling units (by position)', 'Low-temperature hot water pumps (rotating spares)', 'Low-voltage distribution boards (many positions)'." | items="Air handling units (by position); Low-temperature hot water pumps (rotating spares); Low-voltage distribution boards (many positions)" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="2:02.3-2:19.1 (17 s)"]]

**NARRATION:** Three pilot classes, each behaving differently.
Air handling units, managed by plant room position.
[[+ step=2 | text="Low-temperature hot water pumps (rotating spares)"]]
Low-temperature hot water pumps, tracked by serial number with rotating spares.
[[+ step=3 | text="Low-voltage distribution boards (many positions)"]]
And low-voltage distribution boards: lots of positions, very little corrective work.

[[T12 code | id=S15 | text="Read-only, on a reporting replica." | brief="Code panel: P1 query counting locations, active PMs and distinct job plans per class. Caption: 'Read-only, on a reporting replica.'" | items="Read-only, on a reporting replica." | illustrative=true | motion="editor-style panel slides in; code types in; key lines highlight in sequence" | hold=1.5 | est="2:19.1-2:36.7 (18 s)"]]

**NARRATION:** Read-only queries on a reporting replica count locations, active P Ms,
[[+ step=2]]
distinct job plans, corrective work and failure coding for each class.
[[+ step=3]]
A fifth query turns job plan labour and P M intervals into planned hours a year.

[[T08 metric | id=S16 | text="46 distinct job plans" | brief="Synthetic profile table. '46 distinct job plans' on the air handling unit row pulses. Distribution board '18% with failure codes' highlighted amber." | items="46 distinct job plans; 18% with failure codes" | illustrative=true | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="2:36.7-2:38.8 (2 s)"]]

**NARRATION:** Two numbers jump out.
[[PH photo | id=X03 | text="What the profile showed" | photo="Full-bleed: HVAC unit maintenance, hands and tools only" | kw="HVAC maintenance hands tools; facility maintenance" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="2:38.8-2:46.2 (7 s)"]]
Forty-six distinct job plans for air handling units alone, a clear sign of copies made site by site.
[[T08 metric | id=X04 | brief="previous visual returns and continues building" | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="2:46.2-2:57.0 (11 s)"]]
And only eighteen percent of corrective work on distribution boards carries failure codes,
[[+ step=4]]
so the team can't yet test failure modes against its own history there.

[[T15 challenger | id=S17 | text="The database is still ORACLE. Will those queries survive the move to..." | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="2:57.0-3:03.6 (7 s)"]]

**[SPANISH CHALLENGER]:** The database is still Oracle.
Will those queries survive the move to D B two?

[[T02 presenter | id=S18 | text="Most will." | slot=[ADA ON SCREEN] | layout=full frame | keywords="But anything that subtracts two timestamps...; On DB2, compare the...; The article shows the forms for..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="3:03.6-3:15.2 (12 s)"]]

**ADA:** Most will.
But anything that subtracts two timestamps to count days late must be rewritten.
[[+ step=2]]
On D B two, compare the days function of each date instead.
[[KT kinetic | id=X15 | text="What the profile showed" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="3:15.2-3:18.5 (3 s)"]]
The article shows the forms for each database.

---

## 4. Asset or location, and the compliance line

[[CW chapter_wipe | id=S19 | text="Chapter 4 - Asset or location, and the compliance line" | chapter=4 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="3:18.5-3:19.1 (1 s)"]]

[[T07 comparison | id=S20 | text="Decision table: AHU → Location; LV distribution..." | brief="Decision table: AHU → Location; LV distribution board → Location; LTHW pump → Asset. Icons show a plant room position and a pump travelling to the spares store." | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | hold=1.5 | est="3:19.1-3:37.9 (19 s)"]]

**NARRATION:** Next, where each strategy lives.
Air handling units and distribution boards sit in fixed positions,
[[+ step=2]]
and units are replaced like for like, so their strategies go on locations.
[[+ step=3]]
Pumps move through a spares pool, so their strategies stay on the assets.

[[T02 presenter | id=S21 | text="Before a single PM is..." | slot=[ADA ON SCREEN] | layout=full frame | staging="Ada seated at the meeting table; board with logo and topic title in focus behind her." | keywords="Which PMs are statutory or...; Base Maximo has no standard flag..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="3:37.9-3:51.6 (14 s)"]]

**ADA:** Before a single P M is classified, the team draws a line.
[[+ step=2]]
Which P Ms are statutory or mandatory under the organisation's compliance framework?
[[+ step=3]]
Base Maximo has no standard flag for that.

[[T04 architecture | id=S22 | text="Rule: work type COMP-STAT (synthetic). Sample: 200 PMs. Wrongly typed: 31. Corrected..." | brief="Sample check card: 'Rule: work type COMP-STAT (synthetic). Sample: 200 PMs. Wrongly typed: 31. Corrected in the PM application.'" | items="Rule: work type COMP-STAT (synthetic). Sample: 200 PMs. Wrongly typed: 31. Corrected in the PM application." | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | hold=1.5 | est="3:51.6-4:03.0 (11 s)"]]

**NARRATION:** Demo Estates uses an existing work type.
[[+ step=2]]
It tests that rule on a sample of two hundred P Ms with the compliance lead,
[[PH photo | id=X05 | text="Asset or location, and the compliance line" | photo="Full-bleed: plant room pipes, valves and gauges, slow pan" | kw="plant room pipes and valves; HVAC plant room" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="4:03.0-4:10.9 (8 s)"]]
finds thirty-one with the wrong work type, and corrects them through the P M application before going any further.

[[T05 migration_path | id=S23 | text="Statutory PMs: keep, or replace only with written sign-off. Never retired in this programme." | brief="Rule card with a padlock: 'Statutory PMs: keep, or replace only with written sign-off. Never retired in this programme.'" | items="Statutory PMs: keep, or replace only with written sign-off. Never retired in this programme." | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | est="4:10.9-4:30.7 (20 s)"]]

**NARRATION:** And then a simple rule.
[[+ step=2]]
A statutory P M is kept, or replaced only by one that meets the same requirement,
[[+ step=3]]
with the compliance lead's written sign-off.
It is never retired here.
[[+ step=4]]
Which requirements apply to you, and how often, is a question for your compliance lead,
[[KT kinetic | id=X14 | text="Not for a strategy library" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="4:30.7-4:32.8 (2 s)"]]
not for a strategy library.

---

## 5. Keep, replace or retire

[[CW chapter_wipe | id=S24 | text="Chapter 5 - Keep, replace or retire" | chapter=5 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="4:32.8-4:33.4 (1 s)"]]

[[T07 comparison | id=S25 | text="Synthetic PM extract table; each row gets..." | brief="Synthetic PM extract table; each row gets a coloured decision badge as it is named." | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | est="4:33.4-4:44.5 (11 s)"]]

**NARRATION:** Now every pilot P M gets a decision and a reason.
[[+ step=2]]
A monthly air handling inspection: replace, because strategy mitigation activities cover it with condition checks.
[[T04 architecture | id=X16 | text="Two more pilot decisions" | brief="Upgraded v3.1 (built from the script facts): decision flow continuing the keep / replace / retire register: each pilot PM enters a decision gate and exits with a decision and its reason" | nodes="Pilot PM: three-monthly filter change; Pilot PM: fire damper drop test; Decision gate (keep / replace / retire); REPLACE: interval set by the strategy and differential-pressure readings; KEEP: compliance requirement outside strategy scope" | edges="Pilot PM: three-monthly filter change -> Decision gate -> REPLACE; Pilot PM: fire damper drop test -> Decision gate -> KEEP" | highlight="REPLACE node glows area colour on 'replace'; KEEP node shows a compliance shield on 'compliance requirement'" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | upgraded_v3.1=yes | est="4:44.5-4:56.5 (12 s)"]]
A three-monthly filter change: replace, with the interval set by the strategy and differential-pressure readings.
[[+ step=4]]
A fire damper drop test: keep, because it's a compliance requirement outside strategy scope.
[[PH photo | id=X06 | text="Keep, replace or retire" | photo="Full-bleed: empty hospital corridor, soft light, no people, no signage" | kw="empty hospital corridor; hospital plant room" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="4:56.5-5:03.6 (7 s)"]]
A weekly belt check on a unit that now has a direct-drive fan: retire.
There's no belt.

[[T09 chart | id=S26 | text="Synthetic." | brief="Donut chart: Keep 38%, Replace 47%, Retire 15%. Caption: 'Synthetic.'" | items="Synthetic." | illustrative=true | motion="bars grow from baseline / line draws left to right; highlight moves to the key mark; takeaway title types in" | est="5:03.6-5:18.0 (14 s)"]]

**NARRATION:** Across the three classes: thirty-eight percent keep, forty-seven percent replace, fifteen percent retire.
[[+ step=2]]
All of them still migrate unchanged, so nothing stops on go-live.
[[+ step=3]]
The decisions live in a programme register, with an owner,
[[KT kinetic | id=X13 | text="Keep, replace or retire" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="5:18.0-5:22.2 (4 s)"]]
a wave and a sign-off, not in a custom field.

---

## 6. Standards, waves and the switch-over

[[CW chapter_wipe | id=S27 | text="Chapter 6 - Standards, waves and the switch-over" | chapter=6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="5:22.2-5:22.8 (1 s)"]]

[[T04 architecture | id=S28 | text="DEMO-JP-AHU-VIBCHK-3M" | brief="Job plan standard card: naming 'DEMO-JP-AHU-VIBCHK-3M'; task structure from permit and isolation to reinstatement; crafts and durations from timesheets; safety, permits and access windows; every reading names its meter." | items="DEMO-JP-AHU-VIBCHK-3M" | pip=Ada | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="5:22.8-5:47.2 (24 s)"]]

**NARRATION:** Before anything is generated, the team agrees a job plan standard.
One naming convention.
[[+ step=2]]
One task structure, from permit and isolation to reinstatement.
Crafts and durations from real timesheets, not old job plans.
[[+ step=3]]
Safety, permits and clinical access windows by plant type and area.
[[+ step=4]]
And every reading task names its meter, so the data feeds condition analysis later.

[[T12 code | id=S29 | text="Generated PMs may start as Draft: to confirm for your release." | brief="Wave 1 flow: select library strategy → adjust and record why → apply to locations → generate job plans and PMs → review with site engineer → activate. Amber label: 'Generated PMs may start as Draft: to confirm for your release.'" | items="Generated PMs may start as Draft: to confirm for your release." | illustrative=true | motion="editor-style panel slides in; code types in; key lines highlight in sequence" | est="5:47.2-6:07.0 (20 s)"]]

**NARRATION:** After the upgrade, wave one covers air handling units at two sites.
[[+ step=2]]
Select the library strategy, adjust it where local studies differ,
[[+ step=3]]
apply it to the functional locations, generate job plans and P Ms from the mitigation activities,
[[+ step=4]]
and review them with the site engineer before activation.

[[T14 timeline | id=S30 | text="Runbook timeline: T minus 10, T minus..." | brief="Runbook timeline: T minus 10, T minus 5, T minus 1, T, T plus 7, T plus 90." | motion="line draws (linear); milestones pop as named; now marker slides" | est="6:07.0-6:17.4 (10 s)"]]

**NARRATION:** Then the switch-over runbook.
[[+ step=2]]
Ten working days out, align the first due dates of new P Ms with the next due dates of the
[[PH photo | id=X07 | text="Standards, waves and the switch-over" | photo="Full-bleed: clipboard with a blank inspection checklist on a plant-room surface" | kw="clipboard inspection checklist; building inspection" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="6:17.4-6:21.1 (4 s)"]]
old ones.
Five days out, compliance confirms the wave.
[[T14 timeline | id=X08 | brief="previous visual returns and continues building" | motion="line draws (linear); milestones pop as named; now marker slides" | est="6:21.1-6:46.7 (26 s)"]]
On the day, deactivate old and activate new in one session, and run a duplicate check.
[[+ step=5]]
A week later, check the first work orders on site.
[[+ step=6]]
And at ninety days, the first quarterly review: coverage, corrective trends, and hours booked against hours planned.
[[+ step=7]]
Waves two and three then take the same route to the other sites, and to pumps and distribution boards.

[[T15 challenger | id=S31 | text="Why does the same day matter so much? Surely a week of..." | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="6:46.7-6:53.3 (7 s)"]]

**[FRENCH CHALLENGER]:** Why does the same day matter so much?
Surely a week of overlap is safer?

[[T02 presenter | id=S32 | text="A week of overlap means two..." | slot=[ADA ON SCREEN] | layout=full frame | keywords="A gap is worse.; Same day, one session, with a..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="6:53.3-7:06.6 (13 s)"]]

**ADA:** A week of overlap means two sets of work orders for the same plant,
[[+ step=2]]
technicians picking one, and a compliance report that can't tell
which one counts.
A gap is worse.
[[KT kinetic | id=X12 | text="Standards, waves and the switch-over" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="7:06.6-7:10.3 (4 s)"]]
Same day, one session, with a check query afterwards.

---

## 7. Outcomes and three more cases

[[CW chapter_wipe | id=S33 | text="Chapter 7 - Outcomes and three more cases" | chapter=7 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="7:10.3-7:10.9 (1 s)"]]

[[T08 metric | id=S34 | text="Illustrative only" | brief="Outcome table labelled 'Illustrative only': job plans for AHUs 46 → 9; active PMs on pilot classes 3,430 → 2,610; planned hours 21,800 → 18,200; pilot locations with a strategy 0% → 85%; statutory PMs missed 0." | items="Illustrative only" | illustrative=true | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="7:10.9-7:33.2 (22 s)"]]

**NARRATION:** Our illustrative outcome, invented for teaching.
Job plans for air handling units fall from forty-six to nine.
[[+ step=2]]
Active P Ms on the pilot classes from three thousand four hundred
[[+ step=3]]
and thirty to two thousand six hundred and ten.
Eighty-five percent of pilot locations have a strategy.
[[+ step=4]]
And no statutory P M is missed.

[[PH photo | id=S35 | text="Fictional" | brief="Three scenario cards, each labelled 'Fictional': 'Clinics with a landlord', 'Ventilation that cannot stop', 'The permit that went missing'." | items="Fictional; Clinics with a landlord; Ventilation that cannot stop; The permit that went missing" | tag="Synthetic example" | photo="Full-bleed: university campus buildings at dusk, no signage" | kw="university campus buildings; empty lecture hall" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="7:33.2-8:07.6 (34 s)"]]

**NARRATION:** Three more invented cases.
A community provider in leased buildings still holds P Ms for plant its landlord maintains:
[[+ step=2 | text="Clinics with a landlord"]]
confirm who maintains what before applying any strategy.
[[+ step=3 | text="Ventilation that cannot stop"]]
A teaching campus finds generated job plans assume a two-hour ventilation shutdown that clinical teams can't give:
[[+ step=4 | text="The permit that went missing"]]
put access constraints in the standard.
[[+ step=5]]
And a specialist centre generates its first job plans in test, and none includes the permit and isolation steps.
[[+ step=6]]
A mitigation activity knows the failure mode.
It doesn't know your safety system.

[[T15 challenger | id=S36 | text="So generated job plans always need a human review?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="8:07.6-8:11.7 (4 s)"]]

**[SPANISH CHALLENGER]:** So generated job plans always need a human review?

[[T02 presenter | id=S37 | text="Always, before activation." | slot=[ADA ON SCREEN] | layout=full frame | keywords="The library gives you the reliability...; Your standard gives you the safety..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="8:11.7-8:16.2 (5 s)"]]

**ADA:** Always, before activation.
The library gives you the reliability logic.
[[KT kinetic | id=X11 | text="Outcomes and three more cases" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="8:16.2-8:20.8 (5 s)"]]
Your standard gives you the safety, the access and the format.

---

## 8. Five lessons

[[CW chapter_wipe | id=S38 | text="Chapter 8 - Five lessons" | chapter=8 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="8:20.8-8:21.4 (1 s)"]]

[[T13 checklist | id=S39 | text="Five lesson cards appear one at a..." | brief="Five lesson cards appear one at a time." | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | est="8:21.4-8:32.9 (12 s)"]]

**NARRATION:** Five lessons.
Decide before you migrate, and change after you migrate.
[[+ step=2]]
Use locations where the function matters more than the unit.
Set standards before you generate anything.
[[PH photo | id=X09 | text="Five lessons" | photo="Full-bleed: team at a whiteboard, faces not identifiable" | kw="office team meeting table; whiteboard planning" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="8:32.9-8:35.8 (3 s)"]]
Keep compliance separate, with its own governance.
[[T13 checklist | id=X10 | brief="previous visual returns and continues building" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | est="8:35.8-8:43.3 (7 s)"]]
And switch over on the same day, so old and new P Ms never run side by side.

[[T15 challenger | id=S40 | text="If I could only take one of those back to my team?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="8:43.3-8:48.6 (5 s)"]]

**[FRENCH CHALLENGER]:** If I could only take one of those back to my team?

[[T02 presenter | id=S41 | text="Draw the compliance line first." | slot=[ADA ON SCREEN] | layout=full frame | keywords="Every other decision gets easier once..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="8:48.6-8:56.1 (7 s)"]]

**ADA:** Draw the compliance line first.
Every other decision gets easier once everyone knows what can't be touched.

---

## 9. Close, series wrap and end card

[[CW chapter_wipe | id=S42 | text="Close" | chapter=9 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="8:56.1-8:56.7 (1 s)"]]

[[T02 presenter | id=S43 | text="That completes this series." | slot=[ADA ON SCREEN] | layout=full frame | staging="Ada at the table, facing camera; board shows the seven episode titles of the series." | keywords="We've covered the agentic Maximo Assistant...; The thread running through all seven..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="8:56.7-9:30.2 (34 s)"]]

**ADA:** That completes this series.
[[+ step=2]]
We've covered the agentic Maximo Assistant, external A I agents through the M C P server,
[[+ step=3]]
a governed agent pilot, Condition Insight, data readiness for pumps,
[[+ step=4]]
Reliability Strategies in nine point two, and now a full estate putting it into practice.
[[+ step=5]]
The thread running through all seven is the same: the A I is only as good as the records underneath
[[+ step=6]]
it, and the upgrade is the best moment you'll get to put those records right.

[[T12 code | id=S44 | text="Full article with profiling SQL, switch-over runbook, pitfalls and checklist: scaitechs.com, Insights." | brief="Article pointer: 'Full article with profiling SQL, switch-over runbook, pitfalls and checklist: scaitechs.com, Insights.'" | items="Full article with profiling SQL, switch-over runbook, pitfalls and checklist: scaitechs.com, Insights." | illustrative=true | motion="editor-style panel slides in; code types in; key lines highlight in sequence" | est="9:30.2-9:52.1 (22 s)"]]

**NARRATION:** The full article for this episode, with the profiling queries,
[[+ step=2]]
the switch-over runbook, the pitfalls and the checklist, is on the Sky Tecks website,
in Insights.
[[+ step=3]]
If you're still planning the platform move itself, the companion series,
[[+ step=4]]
Moving to Maximo Application Suite nine point two, starts with Oracle to D B two.

[[EC end_card | id=S45 | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | brief="End card: 'Flavio Negri, Director and Chief Architect, SCAITECHS LTD', info@scaitechs.com, pointers to the series playlist and to 'Moving to Maximo Application Suite 9.2' (first video: ORACLE to DB2). Disclaimer: 'Indicative information only. The estate and all figures are invented. Compliance categories are generic and not legal or regulatory advice. Validate with IBM documentation for your release and your own testing. SCAITECHS LTD accepts no responsibility for errors or for decisions based on this content.' AI presenter notice: 'Ada is an AI-generated presenter. The voice is synthetic.'" | disclaimer="General information only, not professional advice. Examples are synthetic. SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice." | ai_notice="Ada is an AI-generated presenter. The voice is synthetic." | beats=1.5;3.0;4.5 | motion="end card elements slide in staggered; disclaimer and AI-presenter label" | est="9:52.1-10:06.6 (14 s)"]]

**NARRATION:** Thanks for watching.
The presenter and voice in this video are A I generated.
[[+ step=2]]
The scenario is invented; always validate with I B M's documentation for your release,
[[+ step=3]]
and with your own compliance lead.



## Self-check against Visual Standard v3 (generated by j09_validate.py)

| # | Rule (Visual Standard v3, long format) | Required | This file | Result |
|---|---|---|---|---|
| 1 | Narration identical to source (turns, order, words) | 0 differences | 34/34 turns, 0 differences | PASS |
| 2 | Speaker labels use presenter / [FRENCH or SPANISH CHALLENGER] | 0 | 0 legacy labels | PASS |
| 3 | Runtime (long 10 to 14.5 min) | 10:00 to 14:30 | 10:06.6 | PASS |
| 4 | Max seconds with no visual change | <= 12 s | 9.8 s (at 0:44.0) | PASS |
| 5 | Max static seconds in first 30 s | <= 4 s | 1.7 s | PASS |
| 6 | Hook: first visual + spoken line within 5 s | T01 at 0 s, speech < 5 s | T01 at 0.0 s; speech at 0.0 s | PASS |
| 7 | Title slide within 5 to 8 s of start, max 4 s | start <= 8 s, <= 4 s | 0:04.1 3.3 s | PASS |
| 8 | Animated diagrams that build (T04, T05, T10) | >= 4 | 4 | PASS |
| 9 | Animated charts or counters (T08, T09) | >= 3 | 4 | PASS |
| 10 | Photos or B-roll (licence-safe) | >= 6 | 10 | PASS |
| 11 | Code / SQL highlight panels (T12) | >= 2 | 3 | PASS |
| 12 | Comparison tables or matrices (T06, T07) | >= 2 | 5 | PASS |
| 13 | Timeline or process animations (T14) | >= 1 | 3 | PASS |
| 14 | Kinetic typography key points (KT) | >= 6 | 6 | PASS |
| 15 | Picture-in-picture presenter moments | >= 3 | 3 | PASS |
| 16 | Challenger question cards (T15) | >= 2 | 5 | PASS |
| 17 | Distinct layout templates (T01-T15) | >= 8 | 11 (T01, T02, T04, T05, T07, T08, T09, T12, T13, T14, T15) | PASS |
| 18 | Same template twice in a row (chapter wipes ignored) | 0 | 0 | PASS |
| 19 | Largest template share of runtime | < 25% | T02 17.0% | PASS |
| 20 | Visual changes per minute (worst minute) | >= 6 | 10 (average 15) | PASS |
| 21 | Max gap between pattern interrupts | <= 75 s | 34 s | PASS |
| 22 | Every scene on screen at least 1.5 s (no zero-length scenes) | 0 | 0 short | PASS |
| 23 | Kinetic typography scenes max 6 s | 0 | 0 over | PASS |
| 24 | Kinetic typography max 6 words on screen | 0 | 0 over | PASS |
| 25 | Full-bleed photo / B-roll per chapter (close excluded) | every content chapter | 8/8 chapters | PASS |
| 26 | Lint: product names in full, DB names in capitals | clean | clean | PASS |
| 27 | Lint: no retired names or unapproved challenger names | none | none | PASS |

Overall: **PASS** (27/27). Estimated runtime 10:07.0 (145 words a minute plus reading holds; the factory's word timestamps replace these estimates). Scenes: 61. Template share of runtime: T02 17.0%, PH 14.8%, T07 12.6%, T12 9.8%, T14 8.2%, T04 7.9%, T13 5.9%, T08 5.8%, T15 4.6%, T05 3.3%, KT 3.2%, EC 2.4%, T09 2.4%, CW 0.9%, T01 0.7%, TS 0.6%.

### Open points for this file
- Ada slide-narration voice: open decision (Flavio). Ada on camera = HeyGen Antonia, never cloned.
- Challenger names not approved: [FRENCH CHALLENGER] / [SPANISH CHALLENGER], provisional voices Gemini Puck / Leda.
- v3.1 upgrade: 1 of 1 former "Derived from narration" scenes now carry concrete visuals (upgraded_v3.1=yes). Gemini visual-check requests queued earlier were built on v3.0: re-queue for v3.1. The Gemini visual rubric and the Claude frame check still apply before render.
