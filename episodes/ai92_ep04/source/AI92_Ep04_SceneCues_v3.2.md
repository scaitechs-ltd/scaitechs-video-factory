---
peer_review: PeerReview_AI92_Ep04_v1.0 (21 Dec 2026, Team account peer-review worker P1): v2.2 supersedes v2.1; changes listed in the peer-review file; scene plan v3.2 supersedes AI92_Ep04_SceneCues_v3.1.md
clearance: public
title: AI92_Ep04 scene-cue script v3.2 (Visual Standard v3)
source: AI92_Ep04_Script_v2.2.md (Drive folder PeerReview_Ada_AI92_EVO_v1), narration identical word for word (validated)
standard: SCAITECHS Video Visual Standard v3.0 (Google Doc 1BIXWjKjfh6n6vQV9igEocVCNI_J-6vxtkxPTyZ2a8DI)
job: J09, 20 Dec 2026; v3.1 upgrade 21 Dec 2026 (day-run worker D5)
upgrade: "v3.1 replaces every scene marked Derived from narration with a concrete visual (diagram, comparison, payload table, code or config window, timeline, checklist) built only from facts in the source script; upgraded scenes carry upgraded_v3.1=yes. Narration unchanged word for word. v3.0 is kept unchanged."
method: "Automated cue pre-pass (Claude, rule-based on the catalogue trigger column, Standard 3.2 'auto-cueing'), validated by j09_validate.py. Stored as a new version; the source script is not changed. The Gemini visual rubric and Claude frame check still apply before render."
---

# Maximo Condition Insight and the Maximo AI Service Explained, for Maximo Application Suite 9.2

**Episode:** AI92_Ep04. **Source format:** R01 (paragraph narration, one SCREEN per chapter with word-for-word anchors).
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

## 1. Pieces of evidence, one explanation

[[T01 hook_burst | id=S01 | text="One explanation" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | sfx=whoosh | broll="Full-bleed B-roll: industrial pump and pipework, slow pan" | kw="industrial water pump; pump station pipes" | src="Pexels or Pixabay video" | motion="full-bleed B-roll with Ken Burns from frame 1; kinetic headline punches in word by word; icon pop" | est="0:00.0-0:02.5 (2 s)"]]

**NARRATION:** I'm Ada, an AI-generated presenter,
[[TS title_slide | id=S02 | hold=0.6 | text="Maximo Condition Insight and the Maximo AI Service Explained, for Maximo Application Suite 9.2" | brief="House-style title slide (made by the factory): series banner, episode title, SCAITECHS logo" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | motion="house-style title slide; elements slide in staggered 0.1 s" | est="0:02.5-0:04.3 (2 s)"]]
and welcome to
[[KT kinetic | id=S03 | text="Maximo Application Suite 9.2 and AI" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | motion="words punch in and stack; area-colour underline sweep" | est="0:04.3-0:06.8 (2 s)"]]
Maximo Application Suite 9.2 and AI.
[[CW chapter_wipe | id=S04 | text="Chapter 1 - One explanation" | chapter=1 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="0:06.8-0:07.4 (1 s)"]]
[[T02 presenter | id=S05 | text="Most maintenance teams already have the..." | slot=[ADA ON SCREEN] | layout=split with photo | lower_third="Ada, AI presenter, SCAITECHS Academy + AI-presenter label (4 s)" | photo="Right half: laptop with a generic spreadsheet on screen, shallow focus" | kw="spreadsheet on laptop screen; data centre aisle" | src="Pexels, Pixabay or Unsplash" | keywords="Meter readings are in one place...; Failure history lives in work orders..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | est="0:07.4-0:24.4 (17 s)"]]
Most maintenance teams already have the evidence they need,
[[+ step=2]]
but it sits in five different places.
[[+ step=3]]
Meter readings are in one place
[[+ step=4]]
and inspections in another.
[[+ step=5]]
Failure history lives in work orders,
[[+ step=6]]
reliability analysis in spreadsheets, and alerts somewhere else again.

[[T04 architecture | id=S06 | text="Evidence in five places" | brief="cards screen, heading 'Evidence in five places': Scattered evidence: Meters, inspections, work orders, spreadsheets, alerts; One explanation: Read together, explained in plain language; Why, not how: A score says how; insight aims at why" | items="Scattered evidence: Meters, inspections, work orders, spreadsheets, alerts; One explanation: Read together, explained in plain language; Why, not how: A score says how; insight aims at why" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | est="0:24.4-0:28.5 (4 s)"]]

**NARRATION:** With release 9.2, IBM positions Maximo Condition Insight as
[[PH photo | id=X01 | text="One explanation" | photo="Full-bleed: HVAC unit maintenance, hands and tools only" | kw="HVAC maintenance hands tools; facility maintenance" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="0:28.5-0:31.4 (3 s)"]]
the capability that reads them together
and
[[T04 architecture | id=X02 | brief="previous visual returns and continues building" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="0:31.4-0:34.3 (3 s)"]]
explains what they mean, in plain language.

[[T15 challenger | id=S07 | text="Isn't that what health scores already do?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="0:34.3-0:37.6 (3 s)"]]

**[SPANISH CHALLENGER]:** Isn't that what health scores already do?

[[T03 pip | id=S08 | text="Not quite, and the difference matters." | main="answer keywords build beside the presenter" | keywords="A score tells you how an...; Condition Insight aims to tell you...; In this episode we'll unpack what..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="0:37.6-1:01.1 (24 s)"]]

**NARRATION:** Not quite, and the difference matters.
A score tells you how an asset is.
[[+ step=2]]
Condition Insight aims to tell you why, and what to do next.
[[+ step=3]]
In this episode we'll unpack what it is, the Maximo AI Service behind it,
[[+ step=4]]
the controls you'd want, and the data work that decides whether any of it is right.

---

## 2. What Condition Insight is

[[CW chapter_wipe | id=S09 | text="Chapter 2 - What Condition Insight is" | chapter=2 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="1:01.1-1:01.7 (1 s)"]]

[[PH photo | id=S10 | text="What Condition Insight is" | photo="Full-bleed: plant room pipes, valves and gauges, slow pan" | kw="plant room pipes and valves; HVAC plant room" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="1:01.7-1:20.4 (19 s)"]]

**NARRATION:** IBM introduced Condition Insight in December 2025 as an agentic AI capability within Maximo Asset Performance Management,
[[+ step=2]]
powered by watsonx.
The 9.2 announcement describes it bringing together work orders, inspections,
[[+ step=3]]
meter readings and reliability strategies to find patterns and recommend what to do next.

[[T05 migration_path | id=S11 | text="Inputs to outputs" | brief="flow screen, heading 'Inputs to outputs': Inputs: Work orders, meters, time series, alerts, FMEA, inspections; Outputs: Plain-language condition, trends, recommended actions; Future tense: Automatic work orders: confirm for your release" | items="Inputs: Work orders, meters, time series, alerts, FMEA, inspections; Outputs: Plain-language condition, trends, recommended actions; Future tense: Automatic work orders: confirm for your release" | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | est="1:20.4-1:51.4 (31 s)"]]

**NARRATION:** The inputs IBM names are work orders, meter readings, time-series data,
[[+ step=2]]
alerts, failure mode and effects analysis, inspections and reliability strategies.
[[+ step=3]]
The outputs are a plain-language explanation of condition, emerging trends, and
[[+ step=4 | text="Outputs"]]
recommended corrective actions.

**NARRATION:** There's one phrase to read carefully.
[[+ step=5]]
IBM says these capabilities will soon be able to create or update work orders automatically, and
[[+ step=6 | text="Future tense"]]
soon is a future tense.
Check the documentation for your release before you plan around it.

[[PH photo | id=S12 | text="What Condition Insight is" | photo="Full-bleed: railway tracks at dusk, no logos" | kw="railway tracks at dusk; bus depot" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="1:51.4-2:09.1 (18 s)"]]

**NARRATION:** Users meet condition insights as a built-in tool of the Maximo Assistant,
[[+ step=2]]
and a partner reports it can be published as a tool for external agents too.
[[+ step=3]]
One community tracker, writing in October, still listed Condition Insight as announced rather than documented.
[[T04 architecture | id=X15 | text="Confirm before the business case" | brief="Upgraded v3.1 (built from the script facts): decision path from the announced capability to a business case; two question-mark gates must turn green first" | nodes="Condition Insight (announced December 2025, watsonx); Maximo Assistant (built-in tool); Entitlement? (which licence delivers it); Application? (which application in your release); Release documentation (check 'soon' = future tense); Business case (written last)" | edges="Condition Insight -> Maximo Assistant; Condition Insight -> Entitlement?; Entitlement? -> Application?; Application? -> Release documentation; Release documentation -> Business case" | highlight="Entitlement? and Application? glow amber on 'entitlement' and 'application', turn green on 'before you write it'; Business case node draws last" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | upgraded_v3.1=yes | est="2:09.1-2:17.4 (8 s)"]]
So confirm which entitlement and which application deliver it in your release,
[[+ step=5]]
before you write it into a business case.

---

## 3. Score, probability, explanation

[[CW chapter_wipe | id=S13 | text="Chapter 3 - Score and explanation" | chapter=3 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="2:17.4-2:18.0 (1 s)"]]

[[T05 migration_path | id=S14 | text="Three questions" | brief="window screen, heading 'Three questions': Maximo Health: How is this asset? Score 0 to 100; Maximo Predict: How likely is failure, and when?; Condition Insight: Why, and what should we do?" | items="Maximo Health: How is this asset? Score 0 to 100; Maximo Predict: How likely is failure, and when?; Condition Insight: Why, and what should we do?" | pip=Ada | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | est="2:18.0-2:51.9 (34 s)"]]

**NARRATION:** There are three capabilities here, and each answers a different question.
Maximo Health
[[+ step=2 | text="Maximo Health"]]
answers how this asset is, with a number.
[[+ step=3]]
A community post on the 9.2 industry models describes transparent health scores from zero to a hundred,
[[+ step=4]]
with effective age and end of life, for more than thirty asset types.
Maximo Predict, where licensed, answers
[[+ step=5 | text="Maximo Predict"]]
how likely failure is, and when.
And Condition Insight
[[+ step=6 | text="Condition Insight"]]
aims to answer why, and what we should do, in words a planner can act on.

[[PH photo | id=S15 | text="Score and explanation" | photo="Full-bleed: laptop showing an out-of-focus dashboard" | kw="dashboard on laptop blurred; analytics screen" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="2:51.9-3:25.4 (34 s)"]]

**NARRATION:** They stack like a pyramid.
Data capture is at the bottom, with reliability content above it,
[[+ step=2]]
then scores and predictions, then the AI Service, then Condition Insight,
and the assistant and dashboards on top.
[[+ step=3]]
Weak data at the base weakens every layer, and no amount of work at the top can make up for
[[+ step=4]]
it.
If a meter feed stops, the health score drifts, the prediction loses its signal,
[[+ step=5]]
and the explanation fills the gap with whatever evidence is left.

[[T04 architecture | id=S16 | text="Weak base, confident top" | brief="Upgraded v3.1 (built from the script facts): the six-layer stack from the previous scene redrawn as a build; the meter feed at the base fails and the error travels upwards" | nodes="Data capture (meter feed); Reliability content; Health score; Prediction; Maximo AI Service; Condition Insight explanation; Assistant and dashboards" | edges="Data capture -> Reliability content -> Health score -> Prediction -> Maximo AI Service -> Condition Insight explanation -> Assistant and dashboards" | highlight="on 'missing meter readings' the Data capture node greys out with a 'no readings' badge; connectors above turn red-dashed one by one; the explanation node gets a polished speech bubble stamped 'wrong, convincingly'; side chip compares 'Blank score: visibly empty' with 'Fluent explanation: wrong, hidden'; on 'spends so long on data' the camera zooms back to the base layer" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | upgraded_v3.1=yes | est="3:25.4-3:41.6 (16 s)"]]

**NARRATION:** An eloquent explanation built on missing meter readings is still wrong.
[[+ step=2]]
It's simply wrong more convincingly, which makes it more dangerous than a blank score.
[[+ step=3]]
That's why the second half of this episode spends so long on data.

---

## 4. The Maximo AI Service

[[CW chapter_wipe | id=S17 | text="Chapter 4 - The Maximo AI Service" | chapter=4 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="3:41.6-3:42.2 (1 s)"]]

[[T05 migration_path | id=S18 | text="Features of the Maximo AI Service" | brief="cards screen, heading 'Features of the Maximo AI Service': Recommendations: Problem codes, field values, Reliability Strategies; Assistant and search: Natural-language queries, similar work orders; Record the model: Model per feature, per build" | items="Recommendations: Problem codes, field values, Reliability Strategies; Assistant and search: Natural-language queries, similar work orders; Record the model: Model per feature, per build" | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | est="3:42.2-4:18.1 (36 s)"]]

**NARRATION:** Behind all of this sits one platform component, the Maximo AI Service.
[[+ step=2]]
IBM's deployment guide lists the features it delivers:
[[+ step=3 | text="Recommendations"]]
problem code recommendations, field value recommendations, the assistant's natural-language queries,
[[+ step=4 | text="Assistant and search"]]
similar work order search, and recommendations in Reliability Strategies.

[[+ step=5]]
**NARRATION:** Each feature has a model template, and the guide pairs each with an IBM Granite model.
[[+ step=6]]
Community sources report that default models changed during 2026.
So
[[+ step=7 | text="Record the model"]]
record which model sits behind each feature in the build you install,
[[+ step=8]]
and keep that record with the release notes.
[[PH photo | id=S19 | text="The Maximo AI Service" | photo="Full-bleed: abstract network of lights, slow drift" | kw="abstract network lights; circuit board macro" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="4:18.1-4:25.2 (7 s)"]]
When a recommendation changes behaviour after an update, that record is the first thing you'll look for.

[[T15 challenger | id=S20 | text="And what does it cost to run?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="4:25.2-4:28.5 (3 s)"]]

**[FRENCH CHALLENGER]:** And what does it cost to run?

[[T03 pip | id=S21 | text="Community sources report usage metered in app..." | main="answer keywords build beside the presenter" | keywords="That's a community report, not an...; Then monitor usage from day one..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="4:28.5-4:50.4 (22 s)"]]

**NARRATION:** Community sources report usage metered in app points by tokens consumed.
[[+ step=2]]
That's a community report, not an IBM price list, so confirm the commercial terms with IBM
[[+ step=3]]
or your business partner.
[[+ step=4]]
Then monitor usage from day one, so you know your real consumption before the first renewal conversation rather than after
[[+ step=5]]
it.

---

## 5. Prerequisites and connection

[[CW chapter_wipe | id=S22 | text="Chapter 5 - Prerequisites" | chapter=5 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="4:50.4-4:51.0 (1 s)"]]

[[T13 checklist | id=S23 | text="Before you connect" | brief="check screen, heading 'Before you connect': Platform: watsonx.ai and OpenShift 4.16 or later; Nodes: Three primary and six secondary, even one tenant; Connection: Three properties, live refresh, health check; Tenants: One per environment; check after refreshes" | items="Platform: watsonx.ai and OpenShift 4.16 or later; Nodes: Three primary and six secondary, even one tenant; Connection: Three properties, live refresh, health check; Tenants: One per environment; check after refreshes" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="4:51.0-5:26.4 (35 s)"]]

**NARRATION:** For customer-managed estates, the prerequisites are real.
You need a watsonx.ai instance, on premises or as a service, and
[[+ step=2 | text="Platform"]]
OpenShift 4.16 or later.
The guide publishes a minimum of
[[+ step=3 | text="Nodes"]]
three primary and six secondary nodes, even for one tenant.
Add object storage, DB2, and IBM's licensing services.

[[+ step=4]]
**NARRATION:** Manage connects through
[[+ step=5 | text="Connection"]]
three system properties, for the service address, its key and the tenant, followed by a live refresh.
[[+ step=6]]
You then check health in the AI configuration application.
Community sources add that
[[+ step=7 | text="Tenants"]]
[[PH photo | id=S24 | text="Prerequisites" | photo="Full-bleed: small office meeting around a laptop, faces not identifiable" | kw="office meeting laptop; facilities manager laptop" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="5:26.4-5:34.2 (8 s)"]]
each environment needs its own tenant, so plan development, test and production separately, and confirm that for your release.

[[T05 migration_path | id=X20 | text="One tenant per environment" | brief="Added in peer review v3.2 (built from the script facts): connection record as a path. Development Manage -> development tenant; Test Manage -> test tenant; Production Manage -> production tenant. Under each arrow: key holder, rotation. Risk flag on the step 'test refreshed from production': check it has not kept the production connection." | items="Record the tenant per environment; Name the key holder; Rotate the key; Test refreshed from production: check the connection" | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | upgraded_v3.2=yes | est="5:34.2-5:59.5 (25 s)"]]
**NARRATION:** Treat the connection like any other integration.
[[+ step=3]]
Record which tenant each Manage environment points to, who holds the key, and how the key is rotated.
[[+ step=4]]
When a test environment is refreshed from production, check that it hasn't quietly kept production's connection.
[[+ step=5]]
A test system calling the production tenant mixes evaluation data with live usage, and makes both harder to trust.

---

## 6. A platform that moves every month

[[CW chapter_wipe | id=S25 | text="Chapter 6 - Monthly release stream" | chapter=6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="5:59.5-6:00.1 (1 s)"]]

[[T04 architecture | id=S26 | text="Release stream, verified 20 December 2026" | brief="flow screen, heading 'Release stream, verified 20 December 2026': Feature release: December 2025; With the suite: 9.2.0 in June 2026; Fix level: A release criterion; re-evaluate after updates" | items="Feature release: December 2025; With the suite: 9.2.0 in June 2026; Fix level: A release criterion; re-evaluate after updates" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="6:00.1-6:12.5 (12 s)"]]

**NARRATION:** The AI Service has its own release stream.
There was
[[+ step=2 | text="Feature release"]]
a feature release in December 2025, then
[[+ step=3 | text="With the suite"]]
9.2.0 with the suite in June 2026, and by early December, 9.2.6.

[[T07 comparison | id=S27 | text="Static product or living platform" | brief="Upgraded v3.1 (built from the script facts): two-column comparison of how to treat the Maximo AI Service, using the release stream dates spoken in the chapter" | columns="Treated as a static product; Treated as a living platform" | rows="Releases: one upgrade, then frozen / feature release December 2025, 9.2.0 with the suite June 2026, 9.2.6 by early December; Security fixes: patched separately, when convenient / arrive in the same release stream; Fix level: noted after go-live / a release criterion; Models and prompts: assumed stable / can change, so re-run the evaluation after every update" | highlight="Living platform column wins every row; 'fix level' row pulses on 'release criterion'" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | upgraded_v3.1=yes | est="6:12.5-6:21.6 (9 s)"]]

**NARRATION:** Treat it as a living platform.
[[+ step=2]]
Security fixes arrive in the same stream, so the fix level becomes a release criterion.
[[PH photo | id=X03 | text="Monthly release stream" | photo="Full-bleed: abstract network of lights, slow drift" | kw="abstract network lights; circuit board macro" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="6:21.6-6:26.9 (5 s)"]]
And because models and prompts can change, re-run your evaluation after every update.

[[T15 challenger | id=S28 | text="Monthly updates on top of Manage updates, isn't that a lot of..." | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="6:26.9-6:32.7 (6 s)"]]

**[SPANISH CHALLENGER]:** Monthly updates on top of Manage updates, isn't that a lot of testing?

[[T03 pip | id=S29 | text="It is, which is why the evaluation..." | main="answer keywords build beside the presenter" | keywords="Use a set of known assets...; Run it in an hour, not...; Automate what you can, such as..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="6:32.7-7:01.3 (29 s)"]]

**NARRATION:** It is, which is why the evaluation should be small and fixed.
[[+ step=2]]
Use a set of known assets, known evidence and expected recommendations.
Run it in an hour, not a week.
[[+ step=3]]
Automate what you can, such as loading the evidence and comparing the answers,
[[+ step=4]]
and keep the results with each release, so you can compare one month with the next
[[+ step=5]]
and see drift as soon as it starts.

---

## 7. Controls for advice you can trust

[[CW chapter_wipe | id=S30 | text="Chapter 7 - Controls you can trust" | chapter=7 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="7:01.3-7:01.9 (1 s)"]]

[[T13 checklist | id=S31 | text="Controls" | brief="check screen, heading 'Controls': Advice, not decision: Show evidence and let an engineer decide; Manual work creation: Until automatic creation is documented and approved; Safety: Never the only input to a safety deferral; Data flow: Where data is processed and kept, approved" | items="Advice, not decision: Show evidence and let an engineer decide; Manual work creation: Until automatic creation is documented and approved; Safety: Never the only input to a safety deferral; Data flow: Where data is processed and kept, approved" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="7:01.9-7:24.9 (23 s)"]]

**NARRATION:** Here are the controls we'd want.
Show recommendations as advice, with the evidence they used, and
[[+ step=2 | text="Advice, not decision"]]
let an engineer decide.
[[+ step=3 | text="Manual work creation"]]
Keep work creation manual until automatic creation is documented, tested and approved for your release.
[[+ step=4]]
Record the model per build.
Know where data is processed and kept, and write it into
[[KT kinetic | id=X12 | text="Controls you can trust" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="7:24.9-7:29.0 (4 s)"]]
a data-flow record that your data protection lead has approved.

[[PH photo | id=S32 | text="Controls you can trust" | photo="Full-bleed: maintenance technician using a tablet beside plant equipment, face not shown" | kw="engineer with tablet; maintenance technician tablet" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="7:29.0-7:47.2 (18 s)"]]

**NARRATION:** Give access through role-based security groups, so only the people who act on recommendations can see them.
[[+ step=2]]
Keep the AI Service patched, and watch usage, with an alert when consumption jumps after an update
[[+ step=3]]
or a new group of users is given access.
[[T04 architecture | id=X14 | text="Watch usage, keep the engineer" | brief="Upgraded v3.1 (built from the script facts): two short flows: a usage-monitoring loop that catches a jump in the first week, and the safety rule that routes every critical deferral through a named engineer" | nodes="AI Service update or new user group; Usage monitor; Alert: consumption jumps; Configuration check in week one (cheap); First invoice (expensive); Condition insight recommendation; Named engineer judgement; Safety-critical deferral decision" | edges="AI Service update or new user group -> Usage monitor -> Alert: consumption jumps -> Configuration check in week one (cheap); Alert: consumption jumps -x First invoice (expensive); Condition insight recommendation -> Named engineer judgement -> Safety-critical deferral decision; Condition insight recommendation -x Safety-critical deferral decision" | highlight="'-x' paths draw as red crossed-out connectors; week one node glows on 'first week'; the direct insight-to-deferral path is struck through on 'never let an insight be the only input'" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | upgraded_v3.1=yes | est="7:47.2-8:09.5 (22 s)"]]
A sudden rise is usually a configuration change, and it is cheaper to find it in the first week than
[[+ step=5]]
at the first invoice.
And never let an insight be the only input to a safety-critical deferral,
[[+ step=6]]
because a deferred inspection on a critical asset needs a named engineer's judgement,
not just a recommendation.

---

## 8. Measuring honestly

[[CW chapter_wipe | id=S33 | text="Chapter 8 - Measuring honestly" | chapter=8 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="8:09.5-8:10.1 (1 s)"]]

[[T05 migration_path | id=S34 | text="Evaluation loop" | brief="window screen, heading 'Evaluation loop': Outcomes: Accepted, adjusted or rejected; Evidence quality: Right evidence, not just plausible evidence; Fixed set: Known assets, expected answers written first" | items="Outcomes: Accepted, adjusted or rejected; Evidence quality: Right evidence, not just plausible evidence; Fixed set: Known assets, expected answers written first" | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | est="8:10.1-8:24.2 (14 s)"]]

**NARRATION:** Once the controls are in place, measure honestly.
Track which recommendations are
[[+ step=2 | text="Outcomes"]]
accepted, adjusted or rejected.
Rejections are useful, because they show where the data or the strategies need work.
[[+ step=3]]
Check that explanations
[[KT kinetic | id=X10 | text="Measuring honestly" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="8:24.2-8:27.9 (4 s)"]]
cite the right evidence, and not just plausible evidence.
[[T04 architecture | id=X11 | brief="previous visual returns and continues building" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="8:27.9-8:34.1 (6 s)"]]
Measure lead time before failures, coverage of critical assets, and planner time saved or spent.

[[T08 metric | id=S35 | text="20 assets" | brief="Counter for the figure spoken in the narration: '20 assets' (A simple way to start is a fixed evaluation set.)" | keywords="Pick perhaps twenty assets from two...; Write the expected answer down before...; Then compare what the service says..." | illustrative=true | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="8:34.1-8:38.7 (5 s)"]]

**NARRATION:** A simple way to start is a fixed evaluation set.
[[PH photo | id=X04 | text="Measuring honestly" | photo="Full-bleed: plant room pipes, valves and gauges, slow pan" | kw="plant room pipes and valves; HVAC plant room" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="8:38.7-8:44.5 (6 s)"]]
Pick perhaps twenty assets from two critical classes, where you already know the history
[[T08 metric | id=X05 | brief="previous visual returns and continues building" | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="8:44.5-8:58.1 (14 s)"]]
and what a good engineer would recommend.
Write the expected answer down before you switch anything on.
[[+ step=4]]
Then compare what the service says with what you expected, and record why each difference happened.

[[T15 challenger | id=S36 | text="What if engineers just ignore it?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="8:58.1-9:01.0 (3 s)"]]

**[FRENCH CHALLENGER]:** What if engineers just ignore it?

[[T03 pip | id=S37 | text="Then your rejection data will tell you..." | main="answer keywords build beside the presenter" | keywords="Ignored advice is a finding, not...; It may mean the explanation is..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="9:01.0-9:20.4 (19 s)"]]

**NARRATION:** Then your rejection data will tell you why, if you collect it.
[[+ step=2]]
Ignored advice is a finding, not a failure.
It may mean the explanation is unclear, the evidence is stale,
[[+ step=3]]
or the strategy behind it is wrong, and each of those has a different owner.

---

## 9. Data readiness

[[CW chapter_wipe | id=S38 | text="Chapter 9 - Data readiness" | chapter=9 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="9:20.4-9:21.0 (1 s)"]]

[[T13 checklist | id=S39 | text="Data readiness" | brief="check screen, heading 'Data readiness': Meters: Retire duplicates, standardise units, check gaps; Failure codes: Class, problem, cause and remedy, by asset class; Language: English-only inferencing reported: confirm" | items="Meters: Retire duplicates, standardise units, check gaps; Failure codes: Class, problem, cause and remedy, by asset class; Language: English-only inferencing reported: confirm" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="9:21.0-9:52.3 (31 s)"]]

**NARRATION:** Condition insight is only as good as the records it reads.
[[+ step=2 | text="Meters"]]
Make meters trustworthy: retire duplicates, standardise units, and check reading gaps,
[[+ step=3]]
because a model can't see a trend in a meter read twice in three years.

[[+ step=4]]
**NARRATION:** The next job is failure reporting.
Ask what share of closed corrective work carries
[[+ step=5 | text="Failure codes"]]
failure class, problem, cause and remedy, and profile that by asset class, because averages hide the classes that matter.
[[KT kinetic | id=X09 | text="Data readiness" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="9:52.3-9:56.0 (4 s)"]]
Move inspections out of free text into structured results.
[[PH photo | id=S40 | text="Data readiness" | photo="Full-bleed: empty hospital corridor, soft light, no people, no signage" | kw="empty hospital corridor; hospital plant room" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="9:56.0-10:17.1 (21 s)"]]
Clean the asset hierarchy, so a pump's history doesn't sit under the wrong system.
[[+ step=2]]
And bring failure mode and effects analysis studies out of spreadsheets into Reliability Strategies.

[[+ step=3]]
**NARRATION:** If your work logs are in several languages, test early.
[[+ step=4]]
Community sources report English-only inferencing in 9.2, so confirm for your release.

[[T11 pitfall | id=S41 | text="Not an AI side project" | brief="Upgraded v3.1 (built from the script facts): pitfall-to-fix card about where data readiness sits in the programme" | pitfall="Data readiness run as an AI side project: shelved the day AI plans change" | fix="Data readiness is part of the upgrade: clean meters and complete failure codes" | payoff="three icons appear under the Fix side as named: every report; every health score; every migration" | motion="warning icon shakes once; card flips from red-tinted Pitfall to area-colour Fix" | upgraded_v3.1=yes | est="10:17.1-10:35.7 (19 s)"]]

**NARRATION:** None of this work is wasted if your AI plans change.
[[+ step=2]]
Clean meters and complete failure codes make every report, every health score and every migration better.
[[+ step=3]]
That's why we treat data readiness as part of the upgrade, not as an AI side project.

---

## 10. Three invented scenarios

[[CW chapter_wipe | id=S42 | text="Chapter 10 - Three invented scenarios" | chapter=10 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="10:35.7-10:36.3 (1 s)"]]

[[T08 metric | id=S43 | text="Synthetic scenarios" | brief="cards screen, heading 'Synthetic scenarios': DEMO Rail: 35 per cent of temperature meters silent; DEMO Airport: Accepted recommendations 22 to 64 per cent; DEMO Water South: Insights draft, engineers decide" | items="DEMO Rail: 35 per cent of temperature meters silent; DEMO Airport: Accepted recommendations 22 to 64 per cent; DEMO Water South: Insights draft, engineers decide" | illustrative=true | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="10:36.3-10:45.0 (9 s)"]]

**NARRATION:** Here are three invented scenarios.
[[+ step=2]]
A fictional rail maintainer piloted insights on four hundred traction motors, and got vague answers.
[[T07 comparison | id=X13 | text="Fictional rail maintainer: before and after" | brief="Upgraded v3.1 (built from the script facts): before/after table for the fictional rail maintainer pilot (four hundred traction motors), figures as spoken" | columns="Before the feed fix; After the feed fix" | rows="Temperature meters with no reading in a year: 35% (after a gateway swap) / feeds fixed; What insights said: vague answers / cite temperature trends and earlier bearing failures; Best output of the first quarter: none expected / a list of broken data feeds; Who benefited: AI pilot only / reporting for everyone" | highlight="35% cell pulses red; 'list of broken data feeds' cell highlights in area colour on 'valued it more'" | illustrative="Fictional scenario, synthetic figures" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | upgraded_v3.1=yes | est="10:45.0-11:09.0 (24 s)"]]
Thirty-five per cent of temperature meters had no reading in a year, after a gateway swap.
[[+ step=4]]
Once the feeds were fixed, insights began citing temperature trends and earlier bearing failures.
[[+ step=5]]
The first quarter's best output was
[[+ step=6 | text="DEMO Rail"]]
a list of broken data feeds, and the maintenance team valued it more than any recommendation,
[[+ step=7]]
because it fixed reporting for everyone.

[[T14 timeline | id=S44 | text="Fictional airport: eight weeks" | brief="Upgraded v3.1 (built from the script facts): timeline for the fictional airport, then a closing chip for the fictional water company" | milestones="Start: failure mode studies in two engineers' spreadsheets, insights cannot link symptoms to failure modes; Weeks 1 to 8: one conveyor family loaded into Reliability Strategies; Week 8: accepted recommendations 22% -> 64%; Next: fictional water company, automatic work creation OFF for critical pumps" | bars="accepted recommendations bar fills from 22% to 64% at the week-8 milestone" | illustrative="Fictional scenarios, synthetic figures" | motion="line draws (linear); milestones pop as named; now marker slides" | upgraded_v3.1=yes | est="11:09.0-11:31.3 (22 s)"]]

**NARRATION:** A fictional airport held its conveyor failure mode studies in two engineers' spreadsheets,
[[+ step=2]]
so insights couldn't link symptoms to failure modes.
[[+ step=3]]
After eight weeks loading one conveyor family into Reliability Strategies, accepted recommendations rose from twenty-two to sixty-four per cent.

[[+ step=4]]
**NARRATION:** A fictional water company kept automatic work creation off for critical pumps.
[[KT kinetic | id=X07 | text="Three invented scenarios" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="11:31.3-11:35.4 (4 s)"]]
Its rule was simple: insights can draft, and engineers decide.
[[T14 timeline | id=X08 | brief="previous visual returns and continues building" | motion="line draws (linear); milestones pop as named; now marker slides" | est="11:35.4-11:41.7 (6 s)"]]
Automatic creation would be considered only for low-criticality assets after six months of evaluation data.
[[PH photo | id=S45 | text="Three invented scenarios" | photo="Full-bleed: service desk with headsets and monitors, faces not identifiable" | kw="service desk headset office; IT support desk" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="11:41.7-11:51.6 (10 s)"]]
When an AI Service update changed how recommendations were ranked,
[[+ step=2]]
its evaluation loop caught it within a week, and nothing had been raised automatically.

---

## 11. Checklist and close

[[CW chapter_wipe | id=S46 | text="Close" | chapter=11 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="11:51.6-11:52.2 (1 s)"]]

[[T13 checklist | id=S47 | text="Checklist" | brief="check screen, heading 'Checklist': Entitlement: Which application delivers Condition Insight; Start small: Two or three critical asset classes; Monday: One asset class and its meters; Next: Pump data ready for Condition Insight" | items="Entitlement: Which application delivers Condition Insight; Start small: Two or three critical asset classes; Monday: One asset class and its meters; Next: Pump data ready for Condition Insight" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="11:52.2-12:26.8 (35 s)"]]

**NARRATION:** Here's the checklist to work through before go-live.
[[+ step=2 | text="Entitlement"]]
Confirm which entitlement delivers Condition Insight in your release.
[[+ step=3]]
Size or subscribe to the AI Service, check its fix level and record the model per feature.
[[+ step=4]]
Connect Manage and check health.
Pick
[[+ step=5 | text="Start small"]]
two or three critical asset classes with good data, and profile their meters, failure codes, inspections and hierarchy.
[[+ step=6]]
Load the failure mode content, set up the evaluation loop,
[[+ step=7]]
approve the data flow, monitor usage, and update the safety procedure.

[[PH photo | id=S48 | text="Checklist and close" | photo="Full-bleed: university campus buildings at dusk, no signage" | kw="university campus buildings; empty lecture hall" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="12:26.8-12:52.0 (25 s)"]]

**NARRATION:** If you start on Monday, start with one critical asset class
[[+ step=2]]
and its meters, because if the readings aren't there, nothing above them can be right.

[[+ step=3]]
**NARRATION:** The article on the topic page at scaitechs.com has every table and dated source.
[[+ step=4]]
Next in the series Maximo Application Suite 9.2 and AI: getting Maximo 7.6.1.2 pump data ready for Condition Insight.

[[T03 pip | id=S49 | text="Before you rely on this" | brief="Upgraded v3.1 (built from the script facts): disclaimer panel beside the presenter; four lines with icons tick in as spoken" | main="Disclaimer panel with four ticked lines: General information only, not professional advice (info icon); SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice (shield icon); Companies, people, sites and figures in the examples are synthetic (flask icon); Features, models and dates change: validate with IBM documentation for your release (calendar icon)" | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | upgraded_v3.1=yes | est="12:52.0-13:11.0 (19 s)"]]

**NARRATION:** This video is general information only, not professional advice.
[[+ step=2]]
SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice.
[[+ step=3]]
All companies, people, sites and figures in the examples are synthetic.
[[+ step=4]]
Features, models and dates change often, so validate with IBM's documentation for your release.
[[KT kinetic | id=X06 | text="Close" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="13:11.0-13:13.9 (3 s)"]]
The presenter and the voice are AI-generated.



## Self-check against Visual Standard v3 (generated by j09_validate.py)

| # | Rule (Visual Standard v3, long format) | Required | This file | Result |
|---|---|---|---|---|
| 1 | Narration identical to source (turns, order, words) | 0 differences | 39/39 turns, 0 differences | PASS |
| 2 | Speaker labels use presenter / [FRENCH or SPANISH CHALLENGER] | 0 | 0 legacy labels | PASS |
| 3 | Runtime (long 10 to 14.5 min) | 10:00 to 14:30 | 13:13.9 | PASS |
| 4 | Max seconds with no visual change | <= 12 s | 9.8 s (at 4:51.0) | PASS |
| 5 | Max static seconds in first 30 s | <= 4 s | 2.9 s | PASS |
| 6 | Hook: first visual + spoken line within 5 s | T01 at 0 s, speech < 5 s | T01 at 0.0 s; speech at 0.0 s | PASS |
| 7 | Title slide within 5 to 8 s of start, max 4 s | start <= 8 s, <= 4 s | 0:02.5 1.8 s | PASS |
| 8 | Animated diagrams that build (T04, T05, T10) | >= 4 | 12 | PASS |
| 9 | Animated charts or counters (T08, T09) | >= 3 | 3 | PASS |
| 10 | Photos or B-roll (licence-safe) | >= 6 | 14 | PASS |
| 11 | Code / SQL highlight panels (T12) | >= 2 (technical topics) | 0 (N/A: non-code topic, source has no code/SQL on screen; none invented) | PASS |
| 12 | Comparison tables or matrices (T06, T07) | >= 2 | 2 | PASS |
| 13 | Timeline or process animations (T14) | >= 1 | 2 | PASS |
| 14 | Kinetic typography key points (KT) | >= 6 | 6 | PASS |
| 15 | Picture-in-picture presenter moments | >= 3 | 6 | PASS |
| 16 | Challenger question cards (T15) | >= 2 | 4 | PASS |
| 17 | Distinct layout templates (T01-T15) | >= 8 | 11 (T01, T02, T03, T04, T05, T07, T08, T11, T13, T14, T15) | PASS |
| 18 | Same template twice in a row (chapter wipes ignored) | 0 | 0 | PASS |
| 19 | Largest template share of runtime | < 25% | PH 21.8% | PASS |
| 20 | Visual changes per minute (worst minute) | >= 6 | 11 (average 14) | PASS |
| 21 | Max gap between pattern interrupts | <= 75 s | 50 s | PASS |
| 22 | Every scene on screen at least 1.5 s (no zero-length scenes) | 0 | 0 short | PASS |
| 23 | Kinetic typography scenes max 6 s | 0 | 0 over | PASS |
| 24 | Kinetic typography max 6 words on screen | 0 | 0 over | PASS |
| 25 | Full-bleed photo / B-roll per chapter (close excluded) | every content chapter | 10/10 chapters | PASS |
| 26 | Lint: product names in full, DB names in capitals | clean | clean | PASS |
| 27 | Lint: no retired names or unapproved challenger names | none | none | PASS |

Overall: **PASS** (27/27). Estimated runtime 13:21.2 (145 words a minute plus reading holds; the factory's word timestamps replace these estimates). Scenes: 64. Template share of runtime: PH 24.5%, T13 15.5%, T05 14.3%, T03 14.0%, T04 10.2%, T07 4.1%, T14 3.6%, T08 3.4%, KT 2.6%, T11 2.3%, T02 2.1%, T15 1.9%, CW 0.8%, T01 0.3%, TS 0.3%.

### Open points for this file
- Ada slide-narration voice: open decision (Flavio). Ada on camera = HeyGen Antonia, never cloned.
- Challenger names not approved: [FRENCH CHALLENGER] / [SPANISH CHALLENGER], provisional voices Gemini Puck / Leda.
- v3.1 upgrade: 8 of 8 former "Derived from narration" scenes now carry concrete visuals (upgraded_v3.1=yes). Gemini visual-check requests queued earlier were built on v3.0: re-queue for v3.1. The Gemini visual rubric and the Claude frame check still apply before render.
