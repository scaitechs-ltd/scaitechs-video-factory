---
peer_review: PeerReview_EVO_Ep10_v1.0 (21 Dec 2026, Team account peer-review worker P1): v2.1 supersedes v2.0; changes listed in the peer-review file; scene plan v3.2 supersedes EVO_Ep10_SceneCues_v3.1.md
clearance: public
title: EVO_Ep10 scene-cue script v3.2 (Visual Standard v3)
source: EVO_Ep10_Script_v2.1.md (Drive folder PeerReview_Ada_AI92_EVO_v1), narration identical word for word (validated)
standard: SCAITECHS Video Visual Standard v3.0 (Google Doc 1BIXWjKjfh6n6vQV9igEocVCNI_J-6vxtkxPTyZ2a8DI)
job: J09, 20 Dec 2026; v3.1 upgrade 21 Dec 2026 (day-run worker D5)
upgrade: "v3.1 replaces every scene marked Derived from narration with a concrete visual (diagram, comparison, payload table, code or config window, timeline, checklist) built only from facts in the source script; upgraded scenes carry upgraded_v3.1=yes. Narration unchanged word for word. v3.0 is kept unchanged."
method: "Automated cue pre-pass (Claude, rule-based on the catalogue trigger column, Standard 3.2 'auto-cueing'), validated by j09_validate.py. Stored as a new version; the source script is not changed. The Gemini visual rubric and Claude frame check still apply before render."
---

# CAFM vs IWMS: Choosing the Right Facilities Platform and Evaluating MRI Evolution Fairly

**Episode:** EVO_Ep10. **Source format:** R01 (paragraph narration, one SCREEN per chapter with word-for-word anchors).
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

## 1. A once-a-decade decision

[[T01 hook_burst | id=S01 | text="A once-a-decade decision" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | sfx=whoosh | broll="Full-bleed B-roll: empty hospital corridor, soft light, no people, no signage" | kw="empty hospital corridor; hospital plant room" | src="Pexels or Pixabay video" | motion="full-bleed B-roll with Ken Burns from frame 1; kinetic headline punches in word by word; icon pop" | est="0:00.0-0:04.1 (4 s)"]]

**NARRATION:** Most organisations choose facilities software about once a decade.
[[TS title_slide | id=S02 | text="CAFM vs IWMS: Choosing the Right Facilities Platform and Evaluating MRI Evolution Fairly" | brief="House-style title slide (made by the factory): series banner, episode title, SCAITECHS logo" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | motion="house-style title slide; elements slide in staggered 0.1 s" | hold=3.5 | est="0:04.1-0:07.6 (4 s)"]]
[[CW chapter_wipe | id=S03 | text="Chapter 1 - A once-a-decade decision" | chapter=1 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="0:07.6-0:08.2 (1 s)"]]
[[T02 presenter | id=S04 | text="That's long enough for everyone who..." | slot=[ADA ON SCREEN] | layout=split with photo | lower_third="Ada, AI presenter, SCAITECHS Academy + AI-presenter label (4 s)" | photo="Right half: university campus buildings at dusk, no signage" | kw="university campus buildings; empty lecture hall" | src="Pexels, Pixabay or Unsplash" | keywords="" | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | est="0:08.2-0:18.6 (10 s)"]]
That's long enough for everyone who ran the last
[[+ step=2]]
selection to have moved on,
[[+ step=3]]
and short enough for the wrong choice to hurt
[[+ step=4]]
for years.

[[PH photo | id=S05 | text="A once-a-decade decision" | photo="Full-bleed: high-rise residential block exterior, looking up, no signage" | kw="high-rise residential building exterior; apartment tower" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | est="0:18.6-0:32.2 (14 s)"]]

**NARRATION:** The shortlist is crowded, and the vocabulary doesn't help.
[[+ step=2]]
Vendors use CAFM, CMMS, IWMS
[[+ step=3]]
and EAM in overlapping ways,
[[+ step=4]]
and every demo looks good,
[[+ step=5]]
because every demo follows the vendor's best path.

[[T04 architecture | id=S06 | text="What this episode covers" | brief="cards screen, heading 'What this episode covers': Plain terms: CAFM and IWMS explained without vendor jargon; Neutral framework: Same weighted tests for every platform; Synthetic case: One invented organisation, start to finish" | items="Plain terms: CAFM and IWMS explained without vendor jargon; Neutral framework: Same weighted tests for every platform; Synthetic case: One invented organisation, start to finish" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="0:32.2-0:52.5 (20 s)"]]

**NARRATION:** In this episode we do three things.
We explain the difference between CAFM and IWMS
[[+ step=2 | text="Plain terms"]]
in plain terms.
We set out
[[+ step=3 | text="Neutral framework"]]
a neutral, weighted way to evaluate MRI Evolution alongside any other platform.
And we
[[+ step=4 | text="Synthetic case"]]
follow a synthetic organisation through the whole decision, from problem list to recommendation.

[[PH photo | id=S07 | text="A once-a-decade decision" | photo="Full-bleed: abstract network of lights, slow drift" | kw="abstract network lights; circuit board macro" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="0:52.5-1:05.3 (13 s)"]]

**NARRATION:** We won't rank products.
The right answer depends on your estate, your operating model
[[+ step=2]]
and your data, and a framework you can defend is worth more than anyone's league table.

[[T15 challenger | id=S08 | text="So is this a sales pitch for MRI Evolution?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="1:05.3-1:09.4 (4 s)"]]

**[SPANISH CHALLENGER]:** So is this a sales pitch for MRI Evolution?

[[T03 pip | id=S09 | text="No." | main="answer keywords build beside the presenter" | keywords="MRI Evolution is our worked example..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="1:09.4-1:20.6 (11 s)"]]

**NARRATION:** No.
MRI Evolution is our worked example because this series is about it,
[[+ step=2]]
but every test we describe applies equally to every product on your shortlist.

---

## 2. The terms in plain English

[[CW chapter_wipe | id=S10 | text="Chapter 2 - The terms in plain English" | chapter=2 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="1:20.6-1:21.2 (1 s)"]]

[[T04 architecture | id=S11 | text="Four overlapping labels" | brief="cards screen, heading 'Four overlapping labels': CAFM: Day-to-day building operations and service levels; IWMS: Adds leases, capital, energy and portfolio analytics; CMMS and EAM: Equipment maintenance and full asset lifecycle; Labels blur: Treat labels as a starting point" | items="CAFM: Day-to-day building operations and service levels; IWMS: Adds leases, capital, energy and portfolio analytics; CMMS and EAM: Equipment maintenance and full asset lifecycle; Labels blur: Treat labels as a starting point" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="1:21.2-1:55.1 (34 s)"]]

**NARRATION:** CAFM, computer-aided facilities management, supports the day-to-day running of buildings:
[[+ step=2]]
the helpdesk, reactive jobs, planned maintenance, the asset register, space
and room booking, and service-level tracking.
[[+ step=3]]
MRI Software's own public guide describes CAFM as software designed to support
[[+ step=4 | text="CAFM"]]
day-to-day facilities operations.

**NARRATION:** IWMS, an integrated workplace management system, is broader.
[[+ step=5]]
MRI's guide describes it as building on CAFM to provide
[[+ step=6 | text="IWMS"]]
a strategic, enterprise-level solution, adding areas such as real estate
[[+ step=7]]
and lease management, capital projects, energy and sustainability, and portfolio analytics.
[[PH photo | id=S12 | text="The terms in plain English" | photo="Full-bleed: service desk with headsets and monitors, faces not identifiable" | kw="service desk headset office; IT support desk" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="1:55.1-2:19.5 (24 s)"]]
In short, CAFM handles operational execution, and IWMS supports strategic planning at scale.

**NARRATION:** Two neighbours complete the picture.
[[+ step=2]]
CMMS, computerised maintenance management, focuses on equipment maintenance, often in industrial settings.
[[+ step=3]]
EAM, enterprise asset management, such as IBM Maximo 7.6.1.2 or Maximo Application Suite 9.2,
[[+ step=4]]
covers the full lifecycle of complex assets, with deep work management,
inventory and reliability.

[[T04 architecture | id=S13 | text="Labels blur" | brief="Upgraded v3.1 (built from the script facts): category map: four product categories as nodes, with MRI Evolution connected to three of them as its UK G-Cloud listing states" | nodes="CAFM: day-to-day operations; CMMS: equipment maintenance; IWMS: strategic portfolio, leases, capital, energy; EAM: full asset lifecycle (IBM Maximo 7.6.1.2, Maximo Application Suite 9.2); MRI Evolution" | edges="MRI Evolution -> CAFM; MRI Evolution -> CMMS; MRI Evolution -> IWMS (connectors labelled 'UK G-Cloud listing')" | highlight="category borders soften and overlap on 'The boundaries blur'; footer chip: labels are a starting point, not a decision" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | upgraded_v3.1=yes | est="2:19.5-2:31.5 (12 s)"]]

**NARRATION:** The boundaries blur.
MRI Evolution is listed on the UK G-Cloud framework as a CAFM, CMMS and IWMS platform.
[[+ step=2]]
Treat labels as a starting point, not a decision.

---

## 3. When CAFM is usually enough

[[CW chapter_wipe | id=S14 | text="Chapter 3 - When CAFM is enough" | chapter=3 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="2:31.5-2:32.1 (1 s)"]]

[[PH photo | id=S15 | text="When CAFM is enough" | photo="Full-bleed: close-up of a fire door closer on a plain fire door" | kw="fire door closer detail; fire extinguisher on wall" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="2:32.1-2:44.5 (12 s)"]]

**NARRATION:** MRI's guide notes that CAFM typically has a lower upfront cost
[[+ step=2]]
and faster implementation, because of its narrower scope, and that it suits small to mid-sized
or single-site operations.

[[T13 checklist | id=S16 | text="Signs CAFM is enough" | brief="check screen, heading 'Signs CAFM is enough': Operational pain: Jobs, planned maintenance, compliance, service levels; Strategy elsewhere: Leases and capital handled outside, or simple; Service providers: Clients own the strategic decisions; Speed to value: Faster delivery matters more than breadth" | items="Operational pain: Jobs, planned maintenance, compliance, service levels; Strategy elsewhere: Leases and capital handled outside, or simple; Service providers: Clients own the strategic decisions; Speed to value: Faster delivery matters more than breadth" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="2:44.5-3:14.1 (30 s)"]]

**NARRATION:** In our view, CAFM is often the right choice when
[[+ step=2 | text="Operational pain"]]
the main pain is operational: jobs, planned maintenance, compliance and service levels.
[[+ step=3]]
It suits organisations whose leases, capital planning and portfolio strategy are
[[+ step=4 | text="Strategy elsewhere"]]
handled well elsewhere, or are simply not complex.
It suits service providers, whose
[[+ step=5 | text="Service providers"]]
clients own the strategic decisions about their buildings.
And it suits anyone for whom
[[+ step=6 | text="Speed to value"]]
speed to value matters more than breadth.

[[T07 comparison | id=S17 | text="Narrower platform, narrower model" | brief="Upgraded v3.1 (built from the script facts): comparison of the governance load of a narrower CAFM and a broader platform" | columns="Narrower CAFM; Broader platform" | rows="Data model to govern: narrower / broader; Configuration decisions: fewer modules, fewer decisions / more; Interfaces to maintain: fewer / more; People to train before go-live: fewer / more" | highlight="Narrower CAFM column highlights row by row as each 'fewer' is spoken" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | upgraded_v3.1=yes | est="3:14.1-3:28.1 (14 s)"]]

**NARRATION:** There's a hidden advantage too.
A narrower platform means a narrower data model to govern.
[[+ step=2]]
Fewer modules means fewer configuration decisions, fewer interfaces to maintain, and fewer people who need training before go-live.

---

## 4. When IWMS is worth it

[[CW chapter_wipe | id=S18 | text="Chapter 4 - When IWMS is worth it" | chapter=4 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="3:28.1-3:28.7 (1 s)"]]

[[PH photo | id=S19 | text="When IWMS is worth it" | photo="Full-bleed: industrial pump and pipework, slow pan" | kw="industrial water pump; pump station pipes" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="3:28.7-3:32.4 (4 s)"]]

**NARRATION:** IWMS tends to make sense in four situations.

[[T13 checklist | id=S20 | text="Signs IWMS is worth it" | brief="check screen, heading 'Signs IWMS is worth it': Large portfolio: Leases, space and capital alongside operations; Sustainability: Energy and carbon need joined-up data; Portfolio analytics: Leadership wants strategic, not operational, views; Capacity: People and time for a longer programme" | items="Large portfolio: Leases, space and capital alongside operations; Sustainability: Energy and carbon need joined-up data; Portfolio analytics: Leadership wants strategic, not operational, views; Capacity: People and time for a longer programme" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="3:32.4-4:02.1 (30 s)"]]

**NARRATION:** When the organisation owns or leases
[[+ step=2 | text="Large portfolio"]]
a large, multi-site portfolio, and needs lease, space and capital planning in the same place as operations.
When
[[+ step=3 | text="Sustainability"]]
sustainability reporting and energy management are strategic priorities that need joined-up data.
When senior leadership wants
[[+ step=4 | text="Portfolio analytics"]]
portfolio-level analytics, not operational reports.
And when there is real capacity to run a larger,
[[+ step=5]]
longer implementation, and to govern a broader data model for years afterwards.

[[T03 pip | id=S21 | text="Bigger licence, bigger programme" | brief="Upgraded v3.1 (built from the script facts): beside the presenter, the hidden cost of the fourth condition drawn as three growing stacks" | main="Two stacks side by side, labelled CAFM programme and IWMS programme. Each stack has three blocks: owners, data, decisions. The IWMS stack grows taller block by block on 'more owners, more data and more decisions'. A licence tag sits on top of both and stays the same size, captioned 'not only a bigger licence'" | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | upgraded_v3.1=yes | est="4:02.1-4:15.3 (13 s)"]]

**NARRATION:** That last condition is the one most often skipped.
An IWMS is not only a bigger licence.
[[+ step=2]]
It is a bigger change programme, with more owners, more data and more decisions.

[[T15 challenger | id=S22 | text="So which is better, CAFM or IWMS?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="4:15.3-4:18.6 (3 s)"]]

**[FRENCH CHALLENGER]:** So which is better, CAFM or IWMS?

[[T03 pip | id=S23 | text="Neither, universally." | main="answer keywords build beside the presenter" | keywords="Many organisations do well with a...; Others genuinely benefit from a single...; The evidence for which one you..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="4:18.6-4:38.0 (19 s)"]]

**NARRATION:** Neither, universally.
Many organisations do well with a strong CAFM platform plus specialist tools for leases
[[+ step=2]]
or energy, joined by integration and a shared reporting layer.
Others genuinely benefit from a single IWMS.
[[+ step=3]]
The evidence for which one you need is in your own problem list.

---

## 5. Size the problems first

[[CW chapter_wipe | id=S24 | text="Chapter 5 - Size the problems first" | chapter=5 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="4:38.0-4:38.6 (1 s)"]]

[[T08 metric | id=S25 | text="140 properties" | brief="Counter for the figure spoken in the narration: '140 properties' (Let's meet our synthetic organisation.)" | keywords="DEMO Community Trust is a fictional...; Maintenance runs on an ageing CAFM...; Leases live in spreadsheets, capital projects..." | illustrative=true | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="4:38.6-5:03.9 (25 s)"]]

**NARRATION:** Let's meet our synthetic organisation.
DEMO Community Trust is a fictional not-for-profit that owns and leases one hundred
[[+ step=2]]
and forty properties: community centres, offices, care facilities and a few retail units.
[[+ step=3]]
Maintenance runs on an ageing CAFM product reaching end of support.
[[+ step=4]]
Leases live in spreadsheets, capital projects in a separate project tool, and energy data in a supplier portal.

[[PH photo | id=S26 | text="Size the problems first" | photo="Full-bleed: railway tracks at dusk, no logos" | kw="railway tracks at dusk; bus depot" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="5:03.9-5:32.0 (28 s)"]]

**NARRATION:** The board asks a simple question: replace the CAFM with another CAFM, or move to an IWMS?

[[+ step=2]]
**NARRATION:** The project lead starts by writing down what the board needs to know.
[[+ step=3]]
What problems are we solving, and how big are they?
[[+ step=4]]
Do they need an IWMS, or a CAFM plus better integration?
[[+ step=5]]
And what will each option cost over five years, and how long will it take?

[[T04 architecture | id=S27 | text="Synthetic problem list" | brief="window screen, heading 'Synthetic problem list': Operational, high: Compliance evidence and no mobile working; Strategic, high: Lease break dates missed twice; Strategic, medium: Capital plan and energy reporting; The pattern: Three high-impact operational, one strategic" | items="Operational, high: Compliance evidence and no mobile working; Strategic, high: Lease break dates missed twice; Strategic, medium: Capital plan and energy reporting; The pattern: Three high-impact operational, one strategic" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="5:32.0-5:54.7 (23 s)"]]

**NARRATION:** Interviews and a short data review produce six problems.
Statutory compliance is hard to evidence.
[[+ step=2]]
Reactive jobs arrive only by phone and email.
Engineers have
[[+ step=3 | text="Operational, high"]]
no mobile working.
[[+ step=4 | text="Strategic, high"]]
Lease break dates were missed twice in two years.
The capital plan isn't linked to asset condition.
And
[[+ step=5 | text="Strategic, medium"]]
energy reporting is assembled by hand every quarter.

[[T06 matrix | id=S28 | text="Six problems, classified" | brief="Upgraded v3.1 (built from the script facts): classification grid of the six synthetic problems: operational or strategic, and impact" | columns="Problem; Operational; Strategic; Impact" | rows="Statutory compliance hard to evidence / tick / - / high; Reactive jobs only by phone and email / tick / - / high; No mobile working for engineers / tick / - / high; Lease break dates missed twice in two years / - / tick / high; Capital plan not linked to asset condition / - / tick / medium; Energy reporting assembled by hand every quarter / - / tick / medium" | highlight="Operational column highlights on 'Three high-impact problems are operational'; the lease row pulses on 'Only one is strategic'" | illustrative="Synthetic organisation" | motion="grid builds row by row; ticks, crosses and warning icons pop per cell with stagger; one column highlighted in area colour" | upgraded_v3.1=yes | est="5:54.7-6:00.1 (5 s)"]]

**NARRATION:** Three high-impact problems are operational.
Only one is strategic.
That pattern matters.

---

## 6. Options and weights before demos

[[CW chapter_wipe | id=S29 | text="Chapter 6 - Options and weights first" | chapter=6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="6:00.1-6:00.7 (1 s)"]]

[[T07 comparison | id=S30 | text="Three options" | brief="Upgraded v3.1 (built from the script facts): three-column options table for the fictional trust" | columns="Option A: CAFM only; Option B: CAFM plus targeted tools; Option C: single IWMS" | rows="Operations: replacement CAFM / replacement CAFM / IWMS; Leases: spreadsheets kept / dedicated lease management tool / IWMS; Energy: supplier portal, unchanged / energy data connected / IWMS; Capital projects: separate project tool, unchanged / separate project tool, unchanged / IWMS; Reporting: built-in / one shared Microsoft Power BI layer / IWMS" | highlight="columns slide in as each option is named; no winner highlighted yet" | illustrative="Synthetic organisation" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | upgraded_v3.1=yes | est="6:00.7-6:22.6 (22 s)"]]

**NARRATION:** The team defines three options.
Option A: CAFM only, replacing the old product and keeping spreadsheets for leases.
[[+ step=2]]
Option B: CAFM plus targeted tools, adding a dedicated lease management tool,
[[+ step=3]]
connecting energy data, and sharing one Microsoft Power BI reporting layer.
[[+ step=4]]
Option C: a single IWMS covering operations, leases, capital and energy.

[[T08 metric | id=S31 | text="Weights agreed before any demo" | brief="cards screen, heading 'Weights agreed before any demo': Operational fit: 25 per cent of the score; Mobile, lease, reporting: 15 per cent each; Integration, risk, cost: 10 per cent each; Locked in: Signed off before vendors present" | items="Operational fit: 25 per cent of the score; Mobile, lease, reporting: 15 per cent each; Integration, risk, cost: 10 per cent each; Locked in: Signed off before vendors present" | illustrative=true | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="6:22.6-6:27.1 (5 s)"]]

**NARRATION:** Then,
[[+ step=2 | text="Locked in"]]
before any vendor walks in, the team agrees weights.
[[PH photo | id=X01 | text="Options and weights first" | photo="Full-bleed: empty hospital corridor, soft light, no people, no signage" | kw="empty hospital corridor; hospital plant room" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="6:27.1-6:30.0 (3 s)"]]
Fit to operational scenarios, twenty-five per cent.
[[T08 metric | id=X02 | brief="previous visual returns and continues building" | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="6:30.0-6:40.0 (10 s)"]]
Mobile working, fifteen.
Lease and portfolio capability, fifteen.
Reporting and data access, fifteen.
[[+ step=5 | text="Integration, risk, cost"]]
Integration, ten.
Implementation risk and time, ten.
Five-year total cost, ten.

[[KT kinetic | id=X10 | text="Options and weights first" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="6:40.0-6:44.9 (5 s)"]]
**NARRATION:** Agreeing weights first protects the process from the most impressive presentation.
[[T08 metric | id=X11 | brief="previous visual returns and continues building" | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="6:44.9-6:53.2 (8 s)"]]
Once the weights are signed off, nobody can quietly move them to favour a product they liked in the demo.

---

## 7. Scenarios, assets and mobile

[[CW chapter_wipe | id=S32 | text="Chapter 7 - Scenarios, assets, mobile" | chapter=7 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="6:53.2-6:53.8 (1 s)"]]

[[PH photo | id=S33 | text="Scenarios, assets, mobile" | photo="Full-bleed: maintenance technician using a tablet beside plant equipment, face not shown" | kw="engineer with tablet; maintenance technician tablet" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="6:53.8-6:60.0 (6 s)"]]

**NARRATION:** Now the framework itself: eight areas, applied identically to every vendor, MRI Evolution included.

[[T05 migration_path | id=S34 | text="Areas one to three" | brief="flow screen, heading 'Areas one to three': Core processes: Your scenarios, your sample data, every vendor; Asset model: Hierarchy, classification, maintenance libraries; Mobile: Engineers test in real buildings for a day" | items="Core processes: Your scenarios, your sample data, every vendor; Asset model: Hierarchy, classification, maintenance libraries; Mobile: Engineers test in real buildings for a day" | pip=Ada | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | est="6:60.0-7:33.1 (33 s)"]]

**NARRATION:** One: fit to core processes.
Write
[[+ step=2 | text="Core processes"]]
five to eight real scenarios from your own operation, and ask every vendor to demonstrate them with your sample data.
[[+ step=3]]
Log an urgent reactive call, dispatch it, complete it on a mobile device, close it and report it.
[[+ step=4]]
Set up a statutory planned maintenance schedule for a new asset type and generate a month of work.
[[+ step=5]]
Show compliance across twenty sites.
Give one client or business unit visibility of only their own sites.
[[T04 architecture | id=S35 | text="Area two: asset and location model" | brief="Upgraded v3.1 (built from the script facts): hierarchy diagram used to test each vendor's asset and location model" | nodes="Site; Building; Floor; Room; Asset; Asset type classification; Maintenance library alignment (for example SFG20)" | edges="Site -> Building -> Floor -> Room -> Asset; Asset -> Asset type classification -> Maintenance library alignment" | highlight="on 'Scripted scenarios' a scenario card stamps 'your data'; on 'How flexible is the hierarchy' an extra level slots in and out; classification node glows on 'how are asset types classified'" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | upgraded_v3.1=yes | est="7:33.1-7:44.2 (11 s)"]]
Scripted scenarios reveal far more than a standard demo.

**NARRATION:** Two: the asset and location model.
[[+ step=2]]
How flexible is the hierarchy, and how are asset types classified?
[[KT kinetic | id=X08 | text="Scenarios, assets, mobile" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="7:44.2-7:48.0 (4 s)"]]
Can it align with maintenance libraries such as SFG20?
[[T04 architecture | id=X09 | brief="previous visual returns and continues building" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="7:48.0-7:55.0 (7 s)"]]
SFG20 publicly lists MRI Software as a digital partner; check partner lists for every platform you consider.

[[T14 timeline | id=S36 | text="Area three: mobile in real buildings" | brief="Upgraded v3.1 (built from the script facts): one-day field-test plan per app, then the review-reading step" | milestones="Morning: two or three engineers get the app; Real jobs in real buildings; Basement with poor signal; End of day: what failed, what was slow; Then: public reviews read for every product, recurring themes listed as vendor questions" | highlight="signal-strength icon drops to zero at the basement milestone; review chips tagged 'few, self-selected, sometimes out of date'" | motion="line draws (linear); milestones pop as named; now marker slides" | upgraded_v3.1=yes | est="7:55.0-8:16.5 (22 s)"]]

**NARRATION:** Three: mobile.
Put each app in the hands of two or three engineers for a day in real buildings,
[[+ step=2]]
including basements with poor signal.
Read public reviews for every product with the same critical eye:
[[+ step=3]]
they are few, self-selected and sometimes out of date, but recurring themes are worth asking about.

---

## 8. Data, integration, assurance, cost

[[CW chapter_wipe | id=S37 | text="Chapter 8 - Data, assurance and cost" | chapter=8 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="8:16.5-8:17.1 (1 s)"]]

[[T13 checklist | id=S38 | text="Areas four to eight" | brief="check screen, heading 'Areas four to eight': Reporting: Built-in dashboards and supported data routes; Integration: Evidence of supported methods for every system; Assurance: Current certifications covering the service bought; Five-year cost: Itemised: licences, migration, training, upgrades" | items="Reporting: Built-in dashboards and supported data routes; Integration: Evidence of supported methods for every system; Assurance: Current certifications covering the service bought; Five-year cost: Itemised: licences, migration, training, upgrades" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="8:17.1-8:42.2 (25 s)"]]

**NARRATION:** Four: reporting and analytics.
Check built-in dashboards against your list of management questions.
[[+ step=2]]
Then check how easily data reaches tools such as Microsoft Power BI through supported routes: exports,
[[+ step=3 | text="Reporting"]]
documented web services or APIs.
[[+ step=4]]
MRI's G-Cloud listing describes CSV and Excel export, CSV and XML import, and documented web services.
[[+ step=5]]
Ask every vendor the same questions.

[[PH photo | id=S39 | text="Data, assurance and cost" | photo="Full-bleed: clipboard with a blank inspection checklist on a plant-room surface" | kw="clipboard inspection checklist; building inspection" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="8:42.2-9:09.4 (27 s)"]]

**NARRATION:** Five: integration.
List every system the platform must talk to, from finance
[[+ step=2]]
and HR to building management and IoT sensors, and ask for evidence of supported methods,
with effort and cost.

[[+ step=3]]
**NARRATION:** Six: self-service.
If you're a service provider, client portals matter.
[[+ step=4]]
MRI publicly describes MRI Evolution Reach as a client engagement portal;
[[+ step=5]]
test equivalent capability everywhere, as we covered in the client portal video.

[[T13 checklist | id=S40 | text="Areas seven and eight" | brief="Upgraded v3.1 (built from the script facts): checklist for security and hosting evidence, then the five-year cost lines" | items="Hosting locations; Certifications with evidence (example from the G-Cloud listing: ISO 27001, Cyber Essentials Plus); Current, and covering the service you will buy; Five-year cost: licences per module; mobile users; implementation; migration; training; integrations; upgrades" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | upgraded_v3.1=yes | est="9:09.4-9:34.2 (25 s)"]]

**NARRATION:** Seven: security, hosting and assurance.
Ask for hosting locations, certifications and evidence.
[[+ step=2]]
MRI's G-Cloud listing, for example, states ISO 27001 certification and Cyber Essentials Plus.
[[+ step=3]]
Make sure what you rely on is current, and covers the service you'll actually buy.

[[+ step=4]]
**NARRATION:** Eight: total cost over five years, including licences per module, mobile users, implementation, migration, training, integrations and upgrades.
[[KT kinetic | id=X07 | text="Data, assurance and cost" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="9:34.2-9:37.6 (3 s)"]]
Ask every vendor for a full, itemised view.

[[T15 challenger | id=S41 | text="Why five years and not the first-year price?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="9:37.6-9:41.3 (4 s)"]]

**[SPANISH CHALLENGER]:** Why five years and not the first-year price?

[[T03 pip | id=S42 | text="Because licences are often the smallest line." | main="answer keywords build beside the presenter" | keywords="Implementation, migration and upgrades decide the..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="9:41.3-9:50.4 (9 s)"]]

**NARRATION:** Because licences are often the smallest line.
[[+ step=2]]
Implementation, migration and upgrades decide the real cost, and they land after year one.

---

## 9. The synthetic result

[[CW chapter_wipe | id=S43 | text="Chapter 9 - The synthetic result" | chapter=9 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="9:50.4-9:51.0 (1 s)"]]

[[T13 checklist | id=S44 | text="Same scenarios, synthetic data" | brief="Upgraded v3.1 (built from the script facts): test set-up checklist with a sample row of the synthetic data every vendor received" | items="Products: MRI Evolution plus three anonymised alternatives (two CAFM-led, one IWMS-led); The same six scripted scenarios; Synthetic data only: DEMO sites, ZZ postcodes, example.invalid email addresses; Each mobile app tested in two real buildings" | payload="Sample site row: DEMO Westfield Community Centre / ZZ1 4QT / facilities@example.invalid" | illustrative="Synthetic data" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | upgraded_v3.1=yes | est="9:51.0-10:09.6 (19 s)"]]

**NARRATION:** Back to DEMO Community Trust.
MRI Evolution and three anonymised alternatives, two CAFM-led and one IWMS-led,
[[+ step=2]]
demonstrate the same six scripted scenarios with synthetic data: DEMO sites,
ZZ postcodes and example dot invalid email addresses.
[[+ step=3]]
Engineers test each mobile app in two real buildings.

[[T04 architecture | id=S45 | text="Illustrative weighted scores" | brief="window screen, heading 'Illustrative weighted scores': Option A: CAFM only: 3.4, six months, index 100; Option B: CAFM plus tools: 4.0, eight months, index 125; Option C: IWMS: 3.8, fourteen months, index 170; Recommendation: Option B, reviewed in three years" | items="Option A: CAFM only: 3.4, six months, index 100; Option B: CAFM plus tools: 4.0, eight months, index 125; Option C: IWMS: 3.8, fourteen months, index 170; Recommendation: Option B, reviewed in three years" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="10:09.6-10:36.9 (27 s)"]]

**NARRATION:** The illustrative weighted scores, out of five: Option A, CAFM only,
[[+ step=2 | text="Option A"]]
three point four, with six months to value.
Option B, CAFM plus targeted tools,
[[+ step=3 | text="Option B"]]
four point zero, with eight months, and a five-year cost index of one hundred
[[+ step=4]]
and twenty-five against one hundred for Option A.
Option C, IWMS,
[[+ step=5 | text="Option C"]]
three point eight, with fourteen months and a cost index of one hundred and seventy.

[[T08 metric | id=S46 | text="3 years" | brief="Counter for the figure spoken in the narration: '3 years' (The team recommends Option B.)" | keywords="The biggest problems are operational, and...; The one high-impact strategic problem, missed...; A shared Microsoft Power BI layer...; And the decision is revisited in..." | illustrative=true | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="10:36.9-11:00.4 (24 s)"]]

**NARRATION:** The team recommends Option B.
The biggest problems are operational, and a CAFM platform fixes them fastest.
[[+ step=2]]
The one high-impact strategic problem, missed lease events, is solved by a dedicated lease tool at lower cost
[[+ step=3]]
and risk.
[[+ step=4]]
A shared Microsoft Power BI layer, with agreed definitions, gives the board one view of compliance, leases and energy.
[[KT kinetic | id=X06 | text="The synthetic result" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="11:00.4-11:03.7 (3 s)"]]
And the decision is revisited in three years.

[[PH photo | id=S47 | text="The synthetic result" | photo="Full-bleed: small office meeting around a laptop, faces not identifiable" | kw="office meeting laptop; facilities manager laptop" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="11:03.7-11:10.8 (7 s)"]]

**NARRATION:** These scores are synthetic.
A larger portfolio, or heavier lease complexity, could easily reverse the result.

---

## 10. A fair process and checklist

[[CW chapter_wipe | id=S48 | text="Chapter 10 - Fair process and checklist" | chapter=10 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="11:10.8-11:11.4 (1 s)"]]

[[T07 comparison | id=S49 | text="Habits of a fair process" | brief="Upgraded v3.1 (built from the script facts): comparison of a demo-led shortcut and a fair process, using the habits listed in the script" | columns="Demo-led shortcut; Fair process" | rows="Who is involved: a small selection panel / helpdesk operators, planners, engineers, finance, IT, a client representative; References: whoever the vendor offers / organisations similar to yours; Evidence: the presentation / a short paid pilot on a few sites; Data migration: after signing / source data profiled before you sign" | highlight="Fair process column wins every row; migration row pulses on 'often decides the timeline'" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | upgraded_v3.1=yes | est="11:11.4-11:44.0 (33 s)"]]

**NARRATION:** A fair process has a few habits.
[[+ step=2]]
Involve the right people: helpdesk operators, planners, engineers, finance, IT, and a client representative if you serve clients.
[[+ step=3]]
Take references from organisations similar to yours.
[[+ step=4]]
Pilot if you can, because a short paid pilot on a few sites is worth more than any presentation.
[[+ step=5]]
And plan data migration early, because moving data from the old system often decides the timeline more than configuration does.
[[+ step=6]]
Profile the source data before you sign.

[[T11 pitfall | id=S50 | text="Avoid these mistakes" | brief="Upgraded v3.1 (built from the script facts): pitfall card that flips through the mistakes as spoken" | pitfall="1 Buying IWMS breadth you won't use: unused modules still cost money and add complexity; 2 Buying CAFM and expecting portfolio strategy; 3 Judging on the demo" | fix="1 Buy for the problems you sized; 2 Pair CAFM with targeted tools where strategy needs them; 3 Judge on your own scenarios" | motion="warning icon shakes once; card flips from red-tinted Pitfall to area-colour Fix" | upgraded_v3.1=yes | est="11:44.0-11:58.5 (14 s)"]]

**NARRATION:** Avoid four mistakes.
Buying IWMS breadth you won't use, because unused modules still cost money and add complexity.
[[+ step=2]]
Buying CAFM and expecting portfolio strategy.
Judging on the demo, when your scenarios show your path.
[[PH photo | id=X03 | text="Fair process and checklist" | photo="Full-bleed: plant room pipes, valves and gauges, slow pan" | kw="plant room pipes and valves; HVAC plant room" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="11:58.5-12:04.7 (6 s)"]]
And ignoring data quality, because no platform fixes a poor asset register on its own.

[[T13 checklist | id=S51 | text="Selection checklist" | brief="check screen, heading 'Selection checklist': Problems first: Sized and classed operational or strategic; Weights first: Signed off before any demo; Same scripts: Identical scenarios and data for all vendors; Review point: Revisit the decision as needs change" | items="Problems first: Sized and classed operational or strategic; Weights first: Signed off before any demo; Same scripts: Identical scenarios and data for all vendors; Review point: Revisit the decision as needs change" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="12:04.7-12:24.4 (20 s)"]]

**NARRATION:** The checklist.
[[+ step=2 | text="Problems first"]]
Problems sized and classed as operational or strategic.
Options defined.
[[+ step=3 | text="Weights first"]]
Weights signed off before demos.
[[+ step=4 | text="Same scripts"]]
The same scripts and synthetic data for every vendor.
Mobile tested in real buildings.
[[+ step=5]]
Data routes and integrations confirmed in writing.
Five-year costs itemised.
Migration profiled.
[[KT kinetic | id=X05 | text="A review point in the calendar" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="12:24.4-12:26.9 (2 s)"]]
A review point in the calendar.

---

## 11. Close

[[CW chapter_wipe | id=S52 | text="Close" | chapter=11 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="12:26.9-12:27.5 (1 s)"]]

[[T04 architecture | id=S53 | text="Three takeaways" | brief="cards screen, heading 'Three takeaways': Fit over labels: Many platforms span categories; Weights first: Agree weights before demos; Plan migration: From the outset, not after signing" | items="Fit over labels: Many platforms span categories; Weights first: Agree weights before demos; Plan migration: From the outset, not after signing" | pip=Ada | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="12:27.5-12:47.8 (20 s)"]]

**NARRATION:** To sum up.
CAFM supports daily operations.
IWMS adds strategic portfolio, lease, capital and sustainability capability.
[[+ step=2]]
Many platforms, MRI Evolution included, span categories, so
[[+ step=3 | text="Fit over labels"]]
labels matter less than fit.
Size your problems first,
[[+ step=4 | text="Weights first"]]
agree weights before demos, test every product against the same scenarios, compare five-year costs, and
[[KT kinetic | id=X04 | text="Plan migration from the outset" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="12:47.8-12:49.8 (2 s)"]]
plan migration from the outset.

[[PH photo | id=S54 | text="Close" | photo="Full-bleed: laptop with a generic spreadsheet on screen, shallow focus" | kw="spreadsheet on laptop screen; data centre aisle" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="12:49.8-13:26.2 (36 s)"]]

**NARRATION:** The article and the full synthetic scenario are on the topic page at scaitechs.com,
[[+ step=2]]
with links to every public source we used.
[[+ step=3]]
Product capabilities, licensing and certifications change, so confirm for your release and your contract.

[[+ step=4]]
**NARRATION:** This video is general information only, not professional advice.
[[+ step=5]]
SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice.
[[+ step=6]]
All companies, people, sites and figures are synthetic, and the scores describe no real product.
[[+ step=7 | text="MRI Evolution is a product of MRI Software. SCAITECHS LTD is independent and not affiliated with MRI Software."]]
MRI Evolution is a product of MRI Software, and Sky Tecks is independent of it.
[[T04 architecture | id=S55 | text="AI disclosure" | brief="Upgraded v3.1 (built from the script facts): closing disclosure card" | nodes="Presenter; Voice; AI-generated" | edges="Presenter -> AI-generated; Voice -> AI-generated" | highlight="both connectors draw together; no logos" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | upgraded_v3.1=yes | est="13:26.2-13:28.7 (2 s)"]]
The presenter and voice are AI-generated.



## Self-check against Visual Standard v3 (generated by j09_validate.py)

| # | Rule (Visual Standard v3, long format) | Required | This file | Result |
|---|---|---|---|---|
| 1 | Narration identical to source (turns, order, words) | 0 differences | 47/47 turns, 0 differences | PASS |
| 2 | Speaker labels use presenter / [FRENCH or SPANISH CHALLENGER] | 0 | 0 legacy labels | PASS |
| 3 | Runtime (long 10 to 14.5 min) | 10:00 to 14:30 | 13:28.7 | PASS |
| 4 | Max seconds with no visual change | <= 12 s | 8.3 s (at 6:44.9) | PASS |
| 5 | Max static seconds in first 30 s | <= 4 s | 1.5 s | PASS |
| 6 | Hook: first visual + spoken line within 5 s | T01 at 0 s, speech < 5 s | T01 at 0.0 s; speech at 0.0 s | PASS |
| 7 | Title slide within 5 to 8 s of start, max 4 s | start <= 8 s, <= 4 s | 0:04.1 3.5 s | PASS |
| 8 | Animated diagrams that build (T04, T05, T10) | >= 4 | 10 | PASS |
| 9 | Animated charts or counters (T08, T09) | >= 3 | 5 | PASS |
| 10 | Photos or B-roll (licence-safe) | >= 6 | 14 | PASS |
| 11 | Code / SQL highlight panels (T12) | >= 2 (technical topics) | 0 (N/A: non-code topic, source has no code/SQL on screen; none invented) | PASS |
| 12 | Comparison tables or matrices (T06, T07) | >= 2 | 4 | PASS |
| 13 | Timeline or process animations (T14) | >= 1 | 1 | PASS |
| 14 | Kinetic typography key points (KT) | >= 6 | 6 | PASS |
| 15 | Picture-in-picture presenter moments | >= 3 | 6 | PASS |
| 16 | Challenger question cards (T15) | >= 2 | 3 | PASS |
| 17 | Distinct layout templates (T01-T15) | >= 8 | 12 (T01, T02, T03, T04, T05, T06, T07, T08, T11, T13, T14, T15) | PASS |
| 18 | Same template twice in a row (chapter wipes ignored) | 0 | 0 | PASS |
| 19 | Largest template share of runtime | < 25% | PH 22.4% | PASS |
| 20 | Visual changes per minute (worst minute) | >= 6 | 9 (average 14) | PASS |
| 21 | Max gap between pattern interrupts | <= 75 s | 52 s | PASS |
| 22 | Every scene on screen at least 1.5 s (no zero-length scenes) | 0 | 0 short | PASS |
| 23 | Kinetic typography scenes max 6 s | 0 | 0 over | PASS |
| 24 | Kinetic typography max 6 words on screen | 0 | 0 over | PASS |
| 25 | Full-bleed photo / B-roll per chapter (close excluded) | every content chapter | 10/10 chapters | PASS |
| 26 | Lint: product names in full, DB names in capitals | clean | clean | PASS |
| 27 | Lint: no retired names or unapproved challenger names | none | none | PASS |

Overall: **PASS** (27/27). Estimated runtime 13:27.9 (145 words a minute plus reading holds; the factory's word timestamps replace these estimates). Scenes: 66. Template share of runtime: PH 22.3%, T04 19.5%, T13 18.2%, T08 8.9%, T07 8.5%, T03 6.5%, T05 4.1%, T14 2.7%, KT 2.5%, T11 1.8%, T15 1.4%, T02 1.3%, CW 0.8%, T06 0.7%, T01 0.5%, TS 0.4%.

### Open points for this file
- Ada slide-narration voice: open decision (Flavio). Ada on camera = HeyGen Antonia, never cloned.
- Challenger names not approved: [FRENCH CHALLENGER] / [SPANISH CHALLENGER], provisional voices Gemini Puck / Leda.
- v3.1 upgrade: 12 of 12 former "Derived from narration" scenes now carry concrete visuals (upgraded_v3.1=yes). Gemini visual-check requests queued earlier were built on v3.0: re-queue for v3.1. The Gemini visual rubric and the Claude frame check still apply before render.
