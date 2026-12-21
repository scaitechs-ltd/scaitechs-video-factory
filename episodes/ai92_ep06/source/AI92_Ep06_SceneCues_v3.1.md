---
peer_review: PeerReview_AI92_Ep06_v1.0 (21 Dec 2026, Team account peer-review worker P1): v2.1 supersedes v2.0; changes listed in the peer-review file; scene plan v3.1 supersedes AI92_Ep06_SceneCues_v3.0.md
clearance: public
title: AI92_Ep06 scene-cue script v3.1 (Visual Standard v3)
source: AI92_Ep06_Script_v2.1.md (Drive folder PeerReview_Ada_AI92_EVO_v1), narration identical word for word (validated)
standard: SCAITECHS Video Visual Standard v3.0 (Google Doc 1BIXWjKjfh6n6vQV9igEocVCNI_J-6vxtkxPTyZ2a8DI)
job: J09, 20 Dec 2026
method: "Automated cue pre-pass (Claude, rule-based on the catalogue trigger column, Standard 3.2 'auto-cueing'), validated by j09_validate.py. Stored as a new version; the source script is not changed. The Gemini visual rubric and Claude frame check still apply before render."
---

# Reliability Strategies 9.2: Location Strategies and Job Plans

**Episode:** AI92_Ep06. **Source format:** v2 (NARRATION / ADA / CHALLENGER lines with ON SCREEN briefs).
**Area:** Area 1, CAFM / EAM. **Presenter:** Ada (AI-generated presenter, labelled as AI on screen; on camera HeyGen Antonia, never cloned). **Slide-narration voice:** OPEN DECISION for Flavio (Ada's narration voice is not chosen yet); any "Voice" line in the source header is history only.
**Challengers:** [FRENCH CHALLENGER] (young French man, provisional voice Gemini Puck) and [SPANISH CHALLENGER] (young Spanish woman, provisional voice Gemini Leda). Names not approved. The first challenger follows the J13 allocation; the two then alternate.
**Accent colour:** IBM Maximo blue #1F5FBF (light #5B8FE0). Neutrals: deep navy #0B1726, off-white #F5F7FA, mid grey #6B7785. Fonts Inter / JetBrains Mono. Icons Lucide, 2 px line.
**Format:** long, 16:9 master 1920x1080.

## How to read this file

- Spoken text is unchanged from the source. Labels: `NARRATION` = presenter voice-over; `ADA` lines keep the label `ADA`; challenger questions (`CHALLENGER` / `QUESTION`) become `[FRENCH CHALLENGER]` or `[SPANISH CHALLENGER]`. A paragraph or sentence may continue over several lines where a cue marks the trigger word; it is spoken as one.
- Cues are in double square brackets on their own line and are stripped before TTS (Standard 3.2). A scene cue opens a scene that lasts until the next one; `[[+ step=n]]` is a build step on the next word (for R01 sources, steps fire on the SCREEN anchor phrases). `brief` keeps the source's ON SCREEN / SCREEN content (its labels are the on-screen text); "Derived from narration" marks scenes added because the source had no visual there. `est` = estimated time at 145 words a minute plus reading holds.
- Numbers on counters and charts are only figures spoken in the script or its synthetic scenarios, labelled "illustrative" on screen. No new figures are invented.
- **Asset policy for every photo and B-roll brief (Standard 3.4):** source from Pexels, Pixabay or Unsplash only (free licences, no attribution required; credit anyway in the description). Log URL, author, licence and download date in assets/manifest.csv. No logos or trademarks, no identifiable people in endorsing or sensitive contexts, no real client sites or names, no editorial-only images, no AI images that imitate product screens. Every photo moves (Ken Burns or gentle pan).
- Chapter bar on every frame except the title slide, full-frame presenter open and close, and end card.

---

## 0. Title and series banner

[[T01 hook_burst | id=S01 | text="Maintenance by accumulation" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | sfx=whoosh | broll="Full-bleed B-roll: HVAC unit maintenance, hands and tools only" | kw="HVAC maintenance hands tools; facility maintenance" | src="Pexels or Pixabay video" | motion="full-bleed B-roll with Ken Burns from frame 1; kinetic headline punches in word by word; icon pop" | est="0:00.0-0:04.1 (4 s)"]]

**NARRATION:** Maximo Application Suite nine point two and A I.
[[TS title_slide | id=S02 | text="Reliability Strategies 9.2: Location Strategies and Job Plans" | brief="House-style title slide. Series banner: 'Maximo Application Suite 9.2 and AI'. Title: 'Reliability Strategies 9.2: Location Strategies and Job Plans'. Board in the London room shows the SCAITECHS logo and the topic title." | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | motion="house-style title slide; elements slide in staggered 0.1 s" | est="0:04.1-0:05.8 (2 s)"]]
Today: Reliability Strategies in
[[KT kinetic | id=S03 | text="9.2, location strategies and job plans" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | motion="words punch in and stack; area-colour underline sweep" | est="0:05.8-0:09.1 (3 s)"]]
nine point two, location strategies and job plans.

---

## 1. Maintenance by accumulation

[[CW chapter_wipe | id=S04 | text="Chapter 1 - Maintenance by accumulation" | chapter=1 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="0:09.1-0:09.7 (1 s)"]]

[[T02 presenter | id=S05 | text="I'm Ada, an AI-generated presenter." | slot=[ADA ON SCREEN] | layout=split with photo | staging="Ada standing close to her desk, tablet in hand; camera zooms from full body to close-up; AI presenter label in the corner." | lower_third="Ada, AI presenter, SCAITECHS Academy + AI-presenter label (4 s)" | photo="Right half: abstract network of lights, slow drift" | kw="abstract network lights; circuit board macro" | src="Pexels, Pixabay or Unsplash" | keywords="Let's talk about how preventive maintenance...; A job plan written for one...; APM is added after...; And nobody ever retires the P..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | est="0:09.7-0:27.5 (18 s)"]]

**ADA:** I'm Ada, an AI-generated presenter.
[[+ step=2]]
Let's talk about how preventive maintenance really grows.
[[+ step=3]]
A job plan written for one site is copied
[[+ step=4]]
to the next.
[[+ step=5]]
A P M is added after a failure.
[[+ step=6]]
And nobody ever retires the P M that stopped
[[PH photo | id=X01 | text="Maintenance by accumulation" | photo="Full-bleed: empty hospital corridor, soft light, no people, no signage" | kw="empty hospital corridor; hospital plant room" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | hold=0.8 | est="0:27.5-0:29.1 (2 s)"]]
making sense.

[[T08 metric | id=X18 | text="10 years" | brief="Counter for the figure spoken here: '10 years' (After ten years on Maximo seven point six point)" | illustrative=true | sfx=tick | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | hold=1.6 | est="0:29.1-0:30.7 (2 s)"]]
[[T14 timeline | id=S06 | text="Timeline from year 1 to year 10..." | brief="Timeline from year 1 to year 10; PM icons multiply and overlap; three near-identical job plan cards stack up." | motion="line draws (linear); milestones pop as named; now marker slides" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | est="0:30.7-0:51.0 (20 s)"]]

**NARRATION:** After ten years on Maximo seven point six point
[[+ step=2]]
one point two, the programme reflects history more than
[[+ step=3]]
reliability analysis.
Reliability Strategies is I B M's answer inside Maximo Application Suite.
[[+ step=4]]
And the nine point two release added two things that change how you should plan the upgrade.

[[T15 challenger | id=S07 | text="Why does that matter before the upgrade? Can't we just move everything..." | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="0:51.0-0:57.6 (7 s)"]]

**[SPANISH CHALLENGER]:** Why does that matter before the upgrade?
Can't we just move everything and look later?

[[T02 presenter | id=S08 | text="You can, and it's often the..." | slot=[ADA ON SCREEN] | layout=full frame | keywords="But if you don't decide what..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="0:57.6-1:12.9 (15 s)"]]

**ADA:** You can, and it's often the right first step.
[[+ step=2]]
But if you don't decide what you'll do with each P M before you move,
[[+ step=3]]
you carry the waste across, and the decisions get harder after go-live.

---

## 2. What Reliability Strategies is

[[CW chapter_wipe | id=S09 | text="Chapter 2 - What Reliability Strategies is" | chapter=2 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="1:12.9-1:13.5 (1 s)"]]

[[T04 architecture | id=S10 | text="Library: hundreds of assets, tens of thousands of possible failures." | brief="IBM documentation card: 'Library: hundreds of assets, tens of thousands of possible failures.' Then a licence badge: 'Separately licensed library data.'" | items="Library: hundreds of assets, tens of thousands of possible failures.; Separately licensed library data." | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="1:13.5-1:40.8 (27 s)"]]

**NARRATION:** I B M's documentation describes a library containing hundreds of assets
[[+ step=2 | text="Separately licensed library data."]]
and tens of thousands of possible failures, across operating contexts.
[[+ step=3]]
For each asset type you see failure modes, mitigation activities and boundaries.
[[+ step=4]]
You can also build custom strategies from your own studies.
Two practical points.
The library data is separately licensed.
[[+ step=5]]
And from Maximo Manage nine point zero, no extra integration set-up is needed.

[[T08 metric | id=X20 | text="30 seconds" | brief="Counter for the figure spoken here: '30 seconds' (The vocabulary is worth thirty seconds.)" | illustrative=true | sfx=tick | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | hold=1.6 | est="1:40.8-1:42.4 (2 s)"]]
[[T05 migration_path | id=S11 | text="Failure mode" | brief="Vocabulary ladder builds bottom to top: 'Failure mode' → 'Action' → 'Mitigation activity' → 'Job plan and PM'." | items="Failure mode; Action; Mitigation activity; Job plan and PM" | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | est="1:42.4-1:49.8 (7 s)"]]

**NARRATION:** The vocabulary is worth thirty seconds.
A failure mode is a component, a mechanism and an influence.
[[PH photo | id=X02 | text="What Reliability Strategies is" | photo="Full-bleed: HVAC unit maintenance, hands and tools only" | kw="HVAC maintenance hands tools; facility maintenance" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="1:49.8-1:57.7 (8 s)"]]
An action is a task with a time-based or meter-based frequency.
A mitigation activity groups actions you'd schedule together.
[[T05 migration_path | id=X03 | brief="previous visual returns and continues building" | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | est="1:57.7-2:01.8 (4 s)"]]
And that's where job plans and P Ms come from.

[[T04 architecture | id=S12 | text="Four security group badges: RELIABILITYSTRATEGIES, STRATEGYBUILDER, STRATEGYIMPLEMENTER..." | brief="Four security group badges: RELIABILITYSTRATEGIES, STRATEGYBUILDER, STRATEGYIMPLEMENTER, STRATEGYVIEWER. Status strip: Draft → Ready for review → Complete (padlock)." | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="2:01.8-2:24.5 (23 s)"]]

**NARRATION:** Access uses security groups.
Builders create strategies; implementers can't edit them.
[[+ step=2]]
Strategies move from draft to ready for review to complete, and a complete strategy is locked.
[[+ step=3]]
Your normal site security still applies.
So if a central reliability team will build strategies for every site,
[[+ step=4]]
check now that it can actually see every site.

---

## 3. What changed on 25 June 2026

[[CW chapter_wipe | id=S13 | text="Chapter 3 - What changed on 25 June 2026" | chapter=3 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="2:24.5-2:25.1 (1 s)"]]

[[T13 checklist | id=S14 | text="Reliability Strategies 9.2 released 25 June 2026." | brief="Date card: 'Reliability Strategies 9.2 released 25 June 2026.' Two feature cards slide in: 'Locations support' and 'Job plan and PM support'." | items="Reliability Strategies 9.2 released 25 June 2026.; Locations support; Job plan and PM support" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="2:25.1-2:50.6 (25 s)"]]

**NARRATION:** I B M released Reliability Strategies nine point two on the twenty-fifth of June twenty twenty-six.
[[+ step=2 | text="Locations support"]]
Its product overview lists two changes that matter here.
[[+ step=3 | text="Job plan and PM support"]]
First, you can apply strategies to Maximo locations, and track implementation against them.
[[+ step=4]]
Second, you can create, manage and link job plans, P Ms and master P Ms directly from mitigation activities.

[[T04 architecture | id=S15 | text="Illustrative" | brief="Implementation Dashboard mock-up with coverage bars and gaps, labelled 'Illustrative'." | items="Illustrative" | pip=Ada | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="2:50.6-3:02.6 (12 s)"]]

**NARRATION:** An implementation dashboard shows coverage and gaps.
And the overview adds A I to generate mitigation activities
[[+ step=2]]
and maintenance actions, with the Maximo A I Service listing boundary
[[PH photo | id=X04 | text="What changed on 25 June 2026" | photo="Full-bleed: abstract network of lights, slow drift" | kw="abstract network lights; circuit board macro" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="3:02.6-3:07.2 (5 s)"]]
and failure list recommendations on an I B M Granite model.

[[T05 migration_path | id=S16 | text="To confirm for your release: which Manage release, and which strategy status..." | brief="Amber label: 'To confirm for your release: which Manage release, and which strategy status, generates job plans and PMs.'" | items="To confirm for your release: which Manage release, and which strategy status, generates job plans and PMs." | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | est="3:07.2-3:30.3 (23 s)"]]

**NARRATION:** One honest caveat.
A practitioner's lab published in November reports that I B M's documentation places job plan
[[+ step=2]]
and P M generation in Manage nine point three, on a complete strategy,
[[+ step=3]]
while the author ran it on nine point two with a draft.
[[+ step=4]]
Confirm the behaviour for your release before you plan around a button.

[[T15 challenger | id=S17 | text="So which matters more, locations or job plans?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="3:30.3-3:34.0 (4 s)"]]

**[FRENCH CHALLENGER]:** So which matters more, locations or job plans?

[[T02 presenter | id=S18 | text="Job plans close the gap between..." | slot=[ADA ON SCREEN] | layout=full frame | keywords="Locations decide whether the strategy survives...; You need both." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="3:34.0-3:43.9 (10 s)"]]

**ADA:** Job plans close the gap between analysis and scheduled work.
[[+ step=2]]
Locations decide whether the strategy survives the next equipment swap.
You need both.

---

## 4. Asset or location?

[[CW chapter_wipe | id=S19 | text="Chapter 4 - Asset or location?" | chapter=4 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="3:43.9-3:44.5 (1 s)"]]

[[T04 architecture | id=S20 | text="AHU-01" | brief="Split screen. Left: plant room position 'AHU-01' with three different units replacing each other over time. Right: a circuit breaker travelling to a repair shop and back to a different bay." | items="AHU-01" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="3:44.5-4:05.2 (21 s)"]]

**NARRATION:** Here's the decision in one picture.
On the left, an air handling position in a plant room.
[[+ step=2]]
Units are replaced like for like, and what carries the risk is the function at that position.
[[+ step=3]]
That's a location strategy.
On the right, a breaker that travels through a repair shop.
[[PH photo | id=X05 | text="Asset or location?" | photo="Full-bleed: plant room pipes, valves and gauges, slow pan" | kw="plant room pipes and valves; HVAC plant room" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="4:05.2-4:09.4 (4 s)"]]
The risk travels with the unit.
That's an asset strategy.

[[T07 comparison | id=S21 | text="Decision table: what carries the risk; how..." | brief="Decision table: what carries the risk; how units are replaced; where history is read; where PMs are planned today; who owns the decision." | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | est="4:09.4-4:21.8 (12 s)"]]

**NARRATION:** Five questions settle most cases.
What carries the risk?
How are units replaced?
Where do you read history?
[[+ step=2]]
Where are P Ms planned today?
And who owns the decision?

[[T04 architecture | id=S22 | text="Put the strategy where the work order would be raised if it failed tomorrow." | brief="Rule of thumb card: 'Put the strategy where the work order would be raised if it failed tomorrow.'" | items="Put the strategy where the work order would be raised if it failed tomorrow." | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="4:21.8-4:36.6 (15 s)"]]

**NARRATION:** Our rule of thumb: put the strategy where the work order would be raised if the equipment failed tomorrow.
[[+ step=2]]
If the answer changes from site to site, fix the hierarchy before you build the strategy.

---

## 5. Profiling the PM programme

[[CW chapter_wipe | id=S23 | text="Chapter 5 - Profiling the PM programme" | chapter=5 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="4:36.6-4:37.2 (1 s)"]]

[[T12 code | id=S24 | text="Code panel: Q1, active PMs by class..." | brief="Code panel: Q1, active PMs by class and target type (asset, location, route)." | illustrative=true | motion="editor-style panel slides in; code types in; key lines highlight in sequence" | est="4:37.2-4:50.5 (13 s)"]]

**NARRATION:** Before deciding anything, profile what you have, with read-only queries on a replica.
[[+ step=2]]
First: active P Ms by class, and whether each sits on an asset, a location, or a route.

[[T03 pip | id=S25 | text="Synthetic" | brief="Code panel: Q2, distinct job plans per class. Bar chart: one class with 46 job plans highlighted. Caption: 'Synthetic'." | items="Synthetic" | illustrative=true | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="4:50.5-5:09.1 (19 s)"]]

**NARRATION:** Store the results with the date, because they become your baseline.
[[+ step=2]]
Second: how many distinct job plans each class uses.
[[+ step=3]]
More than five for one plant type usually means copies made site by site.
[[+ step=4]]
Third: job plans with the same description and different numbers.

[[T12 code | id=S26 | text="Code panel: Q4, PMs with no work..." | brief="Code panel: Q4, PMs with no work in 24 months. Three-column date table: DB2 `CURRENT TIMESTAMP - 24 MONTHS`; ORACLE `ADD_MONTHS(SYSDATE, -24)`; SQL SERVER `DATEADD(month, -24, GETDATE())`." | illustrative=true | motion="editor-style panel slides in; code types in; key lines highlight in sequence" | est="5:09.1-5:14.9 (6 s)"]]

**NARRATION:** Fourth: active P Ms that generated no work at all in two years.
[[PH photo | id=X06 | text="Profiling the PM programme" | photo="Full-bleed: university campus buildings at dusk, no signage" | kw="university campus buildings; empty lecture hall" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="5:14.9-5:20.2 (5 s)"]]
Fifth: intervals normalised to days, so you can compare them with library frequencies.
[[T12 code | id=X07 | brief="previous visual returns and continues building" | motion="editor-style panel slides in; code types in; key lines highlight in sequence" | est="5:20.2-5:27.7 (7 s)"]]
The date logic differs between D B two, Oracle and sequel server; the article has all three forms.

[[T04 architecture | id=S27 | text="Orphan operating locations in the primary system." | brief="Location tree; many locations float with no parent. Caption: 'Orphan operating locations in the primary system.'" | items="Orphan operating locations in the primary system." | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="5:27.7-5:43.8 (16 s)"]]

**NARRATION:** Then the foundations.
Operating locations with no parent in the primary hierarchy.
Assets and locations with no classification.
[[+ step=2]]
And how much corrective work carries failure codes, because without that you can't check a failure mode against your own
[[KT kinetic | id=X17 | text="History" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | hold=1.2 | est="5:43.8-5:45.4 (2 s)"]]
history.

[[T15 challenger | id=S28 | text="We don't flag statutory PMs at all. How do we find..." | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="5:45.4-5:51.2 (6 s)"]]

**[SPANISH CHALLENGER]:** We don't flag statutory P Ms at all.
How do we find them?

[[T02 presenter | id=S29 | text="Most organisations don't, in base Maximo." | slot=[ADA ON SCREEN] | layout=full frame | keywords="Find the rule they actually use..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="5:51.2-6:05.7 (14 s)"]]

**ADA:** Most organisations don't, in base Maximo.
Find the rule they actually use, a work type, a specification
[[+ step=2]]
or a naming convention, and test it on a sample with your compliance lead before anything else.

---

## 6. Keep, replace or retire

[[CW chapter_wipe | id=S30 | text="Chapter 6 - Keep, replace or retire" | chapter=6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="6:05.7-6:06.3 (1 s)"]]

[[T07 comparison | id=S31 | text="Keep" | brief="Three columns build: 'Keep' (statutory, contractual, already aligned), 'Replace' (by strategy-driven job plans and PMs after Go-Live), 'Retire' (no credible failure mode)." | items="Keep; Replace; Retire" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | hold=1.5 | est="6:06.3-6:26.8 (21 s)"]]

**NARRATION:** Now the decision that protects go-live.
[[+ step=2 | text="Replace"]]
Every P M in the pilot class is marked keep, replace or retire, with a reason.
[[+ step=3 | text="Retire"]]
Keep what's statutory, contractual or already aligned.
Replace what strategy-driven job plans will cover.
[[+ step=4]]
Retire what no longer addresses a credible failure mode.

[[T04 architecture | id=S32 | text="custom field" | brief="Register spreadsheet; a red cross over 'custom field'." | items="custom field" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="6:26.8-6:35.9 (9 s)"]]

**NARRATION:** Record the decisions in a programme register, not a new custom field.
[[+ step=2]]
Migrate everything unchanged, then replace in waves after go-live.

[[T05 migration_path | id=S33 | text="Job plan standard card: naming, task structure..." | brief="Job plan standard card: naming, task structure, crafts and durations, materials, safety and permits." | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | est="6:35.9-6:40.8 (5 s)"]]

**NARRATION:** And before anyone generates a single job plan, agree the standard:
[[PH photo | id=X08 | text="Keep, replace or retire" | photo="Full-bleed: high-rise residential block exterior, looking up, no signage" | kw="high-rise residential building exterior; apartment tower" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="6:40.8-6:44.6 (4 s)"]]
naming, task structure, crafts, durations, materials and safety content.
[[T05 migration_path | id=X09 | brief="previous visual returns and continues building" | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | est="6:44.6-6:49.5 (5 s)"]]
Generating job plans quickly only helps if they all look the same.

[[T15 challenger | id=S34 | text="Who should make the keep, replace or retire call? Planners or engineers?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="6:49.5-6:54.9 (5 s)"]]

**[FRENCH CHALLENGER]:** Who should make the keep, replace or retire call?
Planners or engineers?

[[T02 presenter | id=S35 | text="The reliability engineer is responsible, the..." | slot=[ADA ON SCREEN] | layout=full frame | keywords="Write that down before the first..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="6:54.9-7:00.3 (5 s)"]]

**ADA:** The reliability engineer is responsible, the planner and site engineer are consulted,
[[KT kinetic | id=X15 | text="Keep, replace or retire" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="7:00.3-7:04.0 (4 s)"]]
and the compliance lead is accountable for anything statutory.
[[T03 pip | id=X16 | brief="previous visual returns and continues building" | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="7:04.0-7:10.2 (6 s)"]]
Write that down before the first workshop, so nobody argues about it in the third.

---

## 7. Three invented cases

[[CW chapter_wipe | id=S36 | text="Chapter 7 - Three invented cases" | chapter=7 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="7:10.2-7:10.8 (1 s)"]]

[[PH photo | id=S37 | text="Fictional" | brief="Three scenario cards, each labelled 'Fictional'. Card one: 'DEMO Rail: 48 tunnel fans, no library match'." | items="Fictional; DEMO Rail: 48 tunnel fans, no library match" | tag="Synthetic example" | photo="Full-bleed: railway tracks at dusk, no logos" | kw="railway tracks at dusk; bus depot" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="7:10.8-7:31.5 (21 s)"]]

**NARRATION:** Three invented cases.
[[+ step=2 | text="DEMO Rail: 48 tunnel fans, no library match"]]
A metro operator maintains forty-eight reversible tunnel fans by position, and the library has no exact match.
[[+ step=3]]
It duplicates the closest strategy as a custom one, adds the reversing duty,
[[+ step=4]]
and applies it to the fan locations.
No match is a starting point, not a blocker.

[[T06 matrix | id=S38 | text="DEMO Grid: breakers travel, bays don't" | brief="Card two: 'DEMO Grid: breakers travel, bays don't'." | items="DEMO Grid: breakers travel, bays don't" | motion="grid builds row by row; ticks, crosses and warning icons pop per cell with stagger; key column highlights" | est="7:31.5-7:43.0 (12 s)"]]

**NARRATION:** An electricity distributor rotates breakers through a repair shop.
[[+ step=2]]
Breaker strategies stay on assets, with master P Ms, while transformer bays, which never move, get location strategies.
[[KT kinetic | id=X14 | text="Three invented cases" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="7:43.0-7:48.4 (5 s)"]]
One organisation, both answers.
Decide per class, never once for the whole company.

[[T08 metric | id=S39 | text="DEMO Ports: 11% silent PMs" | brief="Card three: 'DEMO Ports: 11% silent PMs'." | items="DEMO Ports: 11% silent PMs" | illustrative=true | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="7:48.4-8:10.3 (22 s)"]]

**NARRATION:** And a ports authority finds that eleven percent of its active P Ms generated no work in two years.
[[+ step=2]]
Many were route P Ms, but a hundred and forty belonged to cranes that no longer exist.
[[+ step=3]]
Retire those before the migration, or they'll distort every coverage figure on the dashboard after go-live.

---

## 8. The checklist

[[CW chapter_wipe | id=S40 | text="Chapter 8 - The checklist" | chapter=8 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="8:10.3-8:10.9 (1 s)"]]

[[T02 presenter | id=S41 | text="Let's bring it together." | slot=[ADA ON SCREEN] | layout=full frame | staging="Ada at the table, tablet raised, presenting the list; slides return full screen after two lines." | keywords="Here's what we'd want ticked before..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="8:10.9-8:17.5 (7 s)"]]

**ADA:** Let's bring it together.
Here's what we'd want ticked before you build your first strategy.

[[T13 checklist | id=S42 | text="Checklist" | brief="Checklist ticks one by one, chapter bar shows 'Checklist'." | items="Checklist" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | est="8:17.5-8:42.8 (25 s)"]]

**NARRATION:** Library licence confirmed.
Release behaviour for job plans and P Ms confirmed.
[[+ step=2]]
A pilot class chosen, and its baseline stored.
The statutory rule agreed with compliance.
[[+ step=3]]
Keep, replace or retire decided for every pilot P M.
Classifications mapped to library asset types.
[[+ step=4]]
Asset or location decided per class.
The hierarchy fixed where locations will carry strategies.
Job plan standards approved.
[[PH photo | id=X10 | text="The checklist" | photo="Full-bleed: close-up of a fire door closer on a plain fire door" | kw="fire door closer detail; fire extinguisher on wall" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="8:42.8-8:50.2 (7 s)"]]
Security designed, including cross-site access.
And a same-day switch-over, so old and new P Ms never run together.

[[T15 challenger | id=S43 | text="Does Maximo check the risk scores and intervals we enter?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="8:50.2-8:54.8 (5 s)"]]

**[SPANISH CHALLENGER]:** Does Maximo check the risk scores and intervals we enter?

[[T02 presenter | id=S44 | text="Not against your history, according to..." | slot=[ADA ON SCREEN] | layout=full frame | keywords="That's the engineer's job, and it's...; Review coverage and corrective work trends..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="8:54.8-9:11.3 (17 s)"]]

**ADA:** Not against your history, according to that same lab.
That's the engineer's job, and it's why failure codes matter.
[[+ step=2]]
Review coverage and corrective work trends every quarter, and adjust a strategy whenever failure history shows a gap it didn't
[[KT kinetic | id=X13 | text="Predict" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | hold=1.2 | est="9:11.3-9:12.9 (2 s)"]]
predict.

---

## 9. Close and end card

[[CW chapter_wipe | id=S45 | text="Close" | chapter=9 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="9:12.9-9:13.5 (1 s)"]]

[[T13 checklist | id=S46 | text="Decide before you migrate" | brief="Summary slide with three takeaways: 'Decide before you migrate', 'Put strategies where the work is raised', 'Standards before generation'." | items="Decide before you migrate; Put strategies where the work is raised; Standards before generation" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="9:13.5-9:41.1 (28 s)"]]

**NARRATION:** Three things to take away.
Decide before you migrate, and change after you migrate.
[[+ step=2 | text="Put strategies where the work is raised"]]
Put each strategy where the work order would be raised.
And agree standards before you generate anything.
[[+ step=3 | text="Standards before generation"]]
Nine point two closes a long gap between reliability analysis and the work that actually gets scheduled.
[[+ step=4]]
The upgrade is the moment to clean up the programme, not just move it.

[[T12 code | id=S47 | text="Full article with eight profiling queries, DB2, ORACLE and SQL SERVER date..." | brief="Article pointer: 'Full article with eight profiling queries, DB2, ORACLE and SQL SERVER date forms, classification mapping template and checklist: scaitechs.com, Insights.'" | items="Full article with eight profiling queries, DB2, ORACLE and SQL SERVER date forms, classification mapping template and checklist: scaitechs.com, Insights." | illustrative=true | motion="editor-style panel slides in; code types in; key lines highlight in sequence" | est="9:41.1-9:46.4 (5 s)"]]

**NARRATION:** The full article, with every query, the mapping template and the checklist,
[[KT kinetic | id=X11 | text="Close" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="9:46.4-9:49.7 (3 s)"]]
is on the Sky Tecks website, in Insights.
[[T12 code | id=X12 | brief="previous visual returns and continues building" | motion="editor-style panel slides in; code types in; key lines highlight in sequence" | est="9:49.7-9:55.1 (5 s)"]]
Next in the series: a healthcare estate puts all of this into practice.

[[EC end_card | id=S48 | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | brief="End card: 'Flavio Negri, Director and Chief Architect, SCAITECHS LTD', info@scaitechs.com, pointer to the next video 'Scenario: Location Strategies and PM Rationalisation for a Healthcare Estate'. Disclaimer: 'Indicative information only. Examples are synthetic. Validate with IBM documentation for your release and your own testing. SCAITECHS LTD accepts no responsibility for errors or for decisions based on this content.' AI presenter notice: 'Ada is an AI-generated presenter. The voice is synthetic.'" | disclaimer="General information only, not professional advice. Examples are synthetic. SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice." | ai_notice="Ada is an AI-generated presenter. The voice is synthetic." | beats=1.5;3.0;4.5 | motion="end card elements slide in staggered; disclaimer and AI-presenter label" | est="9:55.1-10:06.7 (12 s)"]]

**NARRATION:** Thanks for watching.
The presenter and voice in this video are A I generated.
[[+ step=2]]
Examples are synthetic; always validate with I B M's documentation for your release.



## Self-check against Visual Standard v3 (generated by j09_validate.py)

| # | Rule (Visual Standard v3, long format) | Required | This file | Result |
|---|---|---|---|---|
| 1 | Narration identical to source (turns, order, words) | 0 differences | 37/37 turns, 0 differences | PASS |
| 2 | Speaker labels use presenter / [FRENCH or SPANISH CHALLENGER] | 0 | 0 legacy labels | PASS |
| 3 | Runtime (long 10 to 14.5 min) | 10:00 to 14:30 | 10:06.7 | PASS |
| 4 | Max seconds with no visual change | <= 12 s | 8.5 s (at 2:25.1) | PASS |
| 5 | Max static seconds in first 30 s | <= 4 s | 1.7 s | PASS |
| 6 | Hook: first visual + spoken line within 5 s | T01 at 0 s, speech < 5 s | T01 at 0.0 s; speech at 0.0 s | PASS |
| 7 | Title slide within 5 to 8 s of start, max 4 s | start <= 8 s, <= 4 s | 0:04.1 1.7 s | PASS |
| 8 | Animated diagrams that build (T04, T05, T10) | >= 4 | 12 | PASS |
| 9 | Animated charts or counters (T08, T09) | >= 3 | 3 | PASS |
| 10 | Photos or B-roll (licence-safe) | >= 6 | 10 | PASS |
| 11 | Code / SQL highlight panels (T12) | >= 2 | 5 | PASS |
| 12 | Comparison tables or matrices (T06, T07) | >= 2 | 3 | PASS |
| 13 | Timeline or process animations (T14) | >= 1 | 1 | PASS |
| 14 | Kinetic typography key points (KT) | >= 6 | 6 | PASS |
| 15 | Picture-in-picture presenter moments | >= 3 | 3 | PASS |
| 16 | Challenger question cards (T15) | >= 2 | 5 | PASS |
| 17 | Distinct layout templates (T01-T15) | >= 8 | 12 (T01, T02, T03, T04, T05, T06, T07, T08, T12, T13, T14, T15) | PASS |
| 18 | Same template twice in a row (chapter wipes ignored) | 0 | 0 | PASS |
| 19 | Largest template share of runtime | < 25% | T04 20.2% | PASS |
| 20 | Visual changes per minute (worst minute) | >= 6 | 10 (average 15) | PASS |
| 21 | Max gap between pattern interrupts | <= 75 s | 38 s | PASS |
| 22 | Every scene on screen at least 1.5 s (no zero-length scenes) | 0 | 0 short | PASS |
| 23 | Kinetic typography scenes max 6 s | 0 | 0 over | PASS |
| 24 | Kinetic typography max 6 words on screen | 0 | 0 over | PASS |
| 25 | Full-bleed photo / B-roll per chapter (close excluded) | every content chapter | 8/8 chapters | PASS |
| 26 | Lint: product names in full, DB names in capitals | clean | clean | PASS |
| 27 | Lint: no retired names or unapproved challenger names | none | none | PASS |

Overall: **PASS**. Estimated runtime 10:07.9 (145 words a minute plus reading holds; the factory's word timestamps replace these estimates). Scenes: 58. Template share of runtime: T04 20.2%, T02 14.1%, T13 12.9%, PH 9.1%, T05 7.3%, T12 6.3%, T07 5.4%, T15 4.3%, T03 4.1%, T08 4.1%, T14 3.3%, KT 3.1%, EC 1.9%, T06 1.9%, CW 0.9%, T01 0.7%, TS 0.3%.

### Open points for this file
- Ada slide-narration voice: open decision (Flavio). Ada on camera = HeyGen Antonia, never cloned.
- Challenger names not approved: [FRENCH CHALLENGER] / [SPANISH CHALLENGER], provisional voices Gemini Puck / Leda.
- Automated pre-pass: scenes marked "Derived from narration" were added where the source had no visual brief, to meet the v3 counts; the counters only show figures spoken in the script. Check them in the Gemini visual rubric and the Claude frame check before render.
