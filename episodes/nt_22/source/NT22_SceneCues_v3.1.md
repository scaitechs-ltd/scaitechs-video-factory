---
clearance: public
title: NT22 scene-cue script v3.1 (Visual Standard v3)
source: NT22_SFG20_in_CAFM_and_EAM_Script_v1.1.md (new version, Drive id in INDEX_PeerReview_Ada_SUP_BSAD_NT_v1.0.md), narration identical to that script word for word
standard: SCAITECHS Video Visual Standard v3.0 (Google Doc 1BIXWjKjfh6n6vQV9igEocVCNI_J-6vxtkxPTyZ2a8DI)
job: J09, 20 Dec 2026
method: "Automated cue pre-pass (Claude, rule-based on the catalogue trigger column, Standard 3.2 'auto-cueing'), validated by j09_validate.py. Stored as a new version; the source script is not changed. The Gemini visual rubric and Claude frame check still apply before render."
version: v3.1
supersedes: NT22_SceneCues_v3.0.md | 1BrO_kyyxj_r2XSwZCWn4v61-AF5YDe6M
date: 2026-12-21
changes_p2: "narration aligned word for word with the new script version | spoken episode number removed (Episode twenty-two) - house rule, no episode numbers in public content | series banner and end-card pointers: episode numbers removed | end card: MRI non-affiliation line added | est timings re-stamped; j09_validate.py presenter Ada 27/27 PASS"
---

# SFG20 in CAFM and EAM Systems: The UK Planned Maintenance Standard, Explained

**Episode:** NT22. **Source format:** v2 (NARRATION / ADA / CHALLENGER lines with ON SCREEN briefs).
**Area:** Area 1, CAFM / EAM. **Presenter:** Ada (AI-generated presenter, labelled as AI on screen; on camera HeyGen Antonia, never cloned). **Slide-narration voice:** OPEN DECISION for Flavio (Ada's narration voice is not chosen yet); any "Voice" line in the source header is history only.
**Challengers:** [FRENCH CHALLENGER] (young French man, provisional voice Gemini Puck) and [SPANISH CHALLENGER] (young Spanish woman, provisional voice Gemini Leda). Names not approved. The first challenger follows the J13 allocation; the two then alternate.
**Accent colour:** IBM Maximo blue #1F5FBF (light #5B8FE0). Neutrals: deep navy #0B1726, off-white #F5F7FA, mid grey #6B7785. Fonts Inter / JetBrains Mono. Icons Lucide, 2 px line.
**Format:** long, 16:9 master 1920x1080. **Code panels:** code_na=true (the source has 0 code/SQL visual(s); none invented, as the topic is not code-centred).

## How to read this file

- Spoken text is unchanged from the source. Labels: `NARRATION` = presenter voice-over; `ADA` lines keep the label `ADA`; challenger questions (`CHALLENGER` / `QUESTION`) become `[FRENCH CHALLENGER]` or `[SPANISH CHALLENGER]`. A paragraph or sentence may continue over several lines where a cue marks the trigger word; it is spoken as one.
- Cues are in double square brackets on their own line and are stripped before TTS (Standard 3.2). A scene cue opens a scene that lasts until the next one; `[[+ step=n]]` is a build step on the next word (for R01 sources, steps fire on the SCREEN anchor phrases). `brief` keeps the source's ON SCREEN / SCREEN content (its labels are the on-screen text); "Derived from narration" marks scenes added because the source had no visual there. `est` = estimated time at 145 words a minute plus reading holds.
- Numbers on counters and charts are only figures spoken in the script or its synthetic scenarios, labelled "illustrative" on screen. No new figures are invented.
- **Asset policy for every photo and B-roll brief (Standard 3.4):** source from Pexels, Pixabay or Unsplash only (free licences, no attribution required; credit anyway in the description). Log URL, author, licence and download date in assets/manifest.csv. No logos or trademarks, no identifiable people in endorsing or sensitive contexts, no real client sites or names, no editorial-only images, no AI images that imitate product screens. Every photo moves (Ken Burns or gentle pan).
- Chapter bar on every frame except the title slide, full-frame presenter open and close, and end card.

---

## 0. Title and series banner

[[T01 hook_burst | id=S01 | text="Three questions every plan answers" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | sfx=whoosh | broll="Full-bleed B-roll: clipboard with a blank inspection checklist on a plant-room surface" | kw="clipboard inspection checklist; building inspection" | src="Pexels or Pixabay video" | motion="full-bleed B-roll with Ken Burns from frame 1; kinetic headline punches in word by word; icon pop" | est="0:00.0-0:01.6 (2 s)"]]

**NARRATION:** Standards and Compliance.
[[TS title_slide | id=S02 | text="SFG20 in CAFM and EAM Systems: The UK Planned Maintenance Standard, Explained" | brief="House-style title slide. Series banner: 'Standards and Compliance'. Title: 'SFG20 in CAFM and EAM Systems'. Board in the London room shows the SCAITECHS logo and the topic title." | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | motion="house-style title slide; elements slide in staggered 0.1 s" | est="0:01.6-0:03.7 (2 s)"]]
Today: S F G twenty,
[[KT kinetic | id=S03 | text="Three questions every plan answers" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | motion="words punch in and stack; area-colour underline sweep" | est="0:03.7-0:09.1 (5 s)"]]
the U K planned maintenance standard, in CAFM and E A M systems.

---

## 1. Three questions every plan answers

[[CW chapter_wipe | id=S04 | text="Chapter 1 - Three questions every plan answers" | chapter=1 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="0:09.1-0:09.7 (1 s)"]]

[[T02 presenter | id=S05 | text="I'm Ada, an AI-generated presenter." | slot=[ADA ON SCREEN] | layout=split with photo | staging="Ada standing near her desk, tablet in hand; camera moves from full body to close-up; AI presenter label in the corner." | lower_third="Ada, AI presenter, SCAITECHS Academy + AI-presenter label (4 s)" | photo="Right half: plant room pipes, valves and gauges, slow pan" | kw="plant room pipes and valves; HVAC plant room" | src="Pexels, Pixabay or Unsplash" | keywords="Every planned maintenance programme answers three...; Which assets?; What work?; How often?" | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | est="0:09.7-0:23.3 (14 s)"]]

**ADA:** I'm Ada, an AI-generated presenter.
[[+ step=2]]
Every planned maintenance programme answers three questions.
[[+ step=3]]
Which assets?
What work?
How often?
[[+ step=4]]
The asset register answers the first.
[[+ step=5]]
The other two are where the arguments start.

[[T13 checklist | id=S06 | text="quarterly" | brief="Three tender envelopes. Bidder A: 'quarterly'. Bidder B: 'annual'. Bidder C: 'statutory tests excluded'. Question marks appear between them." | items="quarterly; annual; statutory tests excluded" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | pip=Ada | est="0:23.3-0:32.7 (9 s)"]]

**NARRATION:** Without a shared reference, every contractor
[[+ step=2 | text="annual"]]
and every in-house team writes its own answers.
Tenders can't be compared.
[[PH photo | id=X01 | text="Three questions every plan answers" | photo="Full-bleed: clipboard with a blank inspection checklist on a plant-room surface" | kw="clipboard inspection checklist; building inspection" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="0:32.7-0:36.0 (3 s)"]]
Audits become debates about what good looks like.
[[T13 checklist | id=X02 | brief="previous visual returns and continues building" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="0:36.0-0:56.5 (21 s)"]]
In the U K built environment, the most widely used shared reference is S F G twenty.
[[+ step=5]]
Today: what it is, how it classifies work, how it gets into M R I Evolution
[[+ step=6]]
and Maximo Application Suite, and how to adopt it without the usual mistakes.

[[T04 architecture | id=S07 | text="SFG20 is a licensed product. This video describes it from public material..." | brief="Notice card, amber border: 'SFG20 is a licensed product. This video describes it from public material only. No schedules are shown.'" | items="SFG20 is a licensed product. This video describes it from public material only. No schedules are shown." | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | hold=1.5 | est="0:56.5-1:10.8 (14 s)"]]

**NARRATION:** One point before we begin.
S F G twenty is a licensed, subscription product.
[[+ step=2]]
We'll describe it from its publisher's public material, and we won't show any of its schedules.

---

## 2. What SFG20 is, and is not

[[CW chapter_wipe | id=S08 | text="Chapter 2 - What SFG20 is, and is not" | chapter=2 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="1:10.8-1:11.4 (1 s)"]]

[[T14 timeline | id=S09 | text="1988: TR19 launched by the trade body" | brief="Timeline: '1988: TR19 launched by the trade body', '1990: SFG20 created', 'Today: SFG20 Ltd, linked to BESA'. Caption: 'Source: SFG20 public FAQ'." | items="1988: TR19 launched by the trade body; 1990: SFG20 created; Today: SFG20 Ltd, linked to BESA; Source: SFG20 public FAQ" | motion="line draws (linear); milestones pop as named; now marker slides" | hold=1.5 | est="1:11.4-1:34.9 (23 s)"]]

**NARRATION:** According to its own F A Q, S F G twenty was created in nineteen ninety,
[[+ step=2 | text="1990: SFG20 created"]]
and its parent organisation is BESA, the Building Engineering Services Association.
It's a library of maintenance schedules.
[[+ step=3 | text="Today: SFG20 Ltd, linked to BESA"]]
Each schedule covers a type of asset or system, and lists the tasks, frequencies and timings to maintain it.

[[T07 comparison | id=S10 | text="over 2,000 schedules (FAQ)" | brief="Two figures side by side: 'over 2,000 schedules (FAQ)' and 'over 1,500 schedules, 70+ equipment types (What is SFG20 page)'. Small label: 'Check the figure for your licence'." | items="over 2,000 schedules (FAQ); over 1,500 schedules, 70+ equipment types (What is SFG20 page); Check the figure for your licence" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | hold=1.5 | est="1:34.9-1:45.0 (10 s)"]]

**NARRATION:** The publisher quotes its size in different ways on different pages,
[[+ step=2 | text="over 1,500 schedules, 70+ equipment types (What is SFG20 page)"]]
so quote the figure that applies to your licence.
[[PH photo | id=X03 | text="What SFG20 is, and is not" | photo="Full-bleed: construction site with crane at dusk, no logos" | kw="construction site crane; building handover" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="1:45.0-1:50.0 (5 s)"]]
There are also specialist sets, such as building fabric, catering and security.

[[T06 matrix | id=S11 | text="SFG20: what work is needed." | brief="Two columns. 'SFG20: what work is needed.' 'CAFM or EAM system: plans, issues and records the work.' A connector arrow labelled 'API' joins them." | items="SFG20: what work is needed.; CAFM or EAM system: plans, issues and records the work.; API" | motion="grid builds row by row; ticks, crosses and warning icons pop per cell with stagger; key column highlights" | hold=1.5 | est="1:50.0-2:06.8 (17 s)"]]

**NARRATION:** And here's what it isn't.
It isn't a CAFM system.
It says what work is needed.
[[+ step=2 | text="CAFM or EAM system: plans, issues and records the work."]]
Your CAFM or E A M system plans it, issues it, and records the evidence.
[[+ step=3 | text="API"]]
The two connect through integration.

[[T15 challenger | id=S12 | text="So I still need the CAFM system even if I buy the..." | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="2:06.8-2:12.6 (6 s)"]]

**[SPANISH CHALLENGER]:** So I still need the CAFM system even if I buy the standard?

[[T02 presenter | id=S13 | text="Yes." | slot=[ADA ON SCREEN] | layout=full frame | keywords="The standard is the specification.; The system is where the work..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="2:12.6-2:21.2 (9 s)"]]

**ADA:** Yes.
The standard is the specification.
[[+ step=2]]
The system is where the work actually happens, and where you prove it happened.

---

## 3. Four colours of criticality

[[CW chapter_wipe | id=S14 | text="Chapter 3 - Four colours of criticality" | chapter=3 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="2:21.2-2:21.8 (1 s)"]]

[[T13 checklist | id=S15 | text="Statutory or legal" | brief="Four coloured bars appear one by one with the publisher's public descriptions: Red 'Statutory or legal', Pink 'Mandatory, business critical', Amber 'Optimal, best practice', Green 'Discretionary'." | items="Statutory or legal; Mandatory, business critical; Optimal, best practice; Discretionary" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="2:21.8-2:43.2 (21 s)"]]

**NARRATION:** The idea that makes S F G twenty more than a checklist is criticality.
[[+ step=2 | text="Mandatory, business critical"]]
The publisher's F A Q describes four colours.
Red: statutory or legal tasks.
[[+ step=3 | text="Optimal, best practice"]]
Pink: mandatory and business critical, for sector or organisation compliance.
Amber: optimal, function-critical and best practice.
[[+ step=4 | text="Discretionary"]]
Green: discretionary, non-critical work.

[[T08 metric | id=S16 | text="−1,600 h, about 13%. Synthetic figures." | brief="Synthetic budget table: Red 3,200 h, Pink 1,800 h, Amber 4,500 h, Green 2,500 h, total 12,000 h. Option B reduces only green to 900 h; total 10,400 h. Label: '−1,600 h, about 13%. Synthetic figures.'" | items="−1,600 h, about 13%. Synthetic figures." | illustrative=true | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="2:43.2-2:59.3 (16 s)"]]

**NARRATION:** That turns budget conversations into risk conversations.
In this synthetic example, a team saves sixteen hundred hours a year,
[[+ step=2]]
about thirteen percent, by reducing only discretionary work.
Red, pink and amber are untouched, and the decision is recorded.

[[T15 challenger | id=S17 | text="Compared with what?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="2:59.3-3:01.0 (2 s)"]]

**[FRENCH CHALLENGER]:** Compared with what?

[[T02 presenter | id=S18 | text="With the usual alternative: a cut..." | slot=[ADA ON SCREEN] | layout=full frame | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="3:01.0-3:08.0 (7 s)"]]

**ADA:** With the usual alternative: a cut across everything, where nobody knows which statutory test quietly slipped.

[[T13 checklist | id=S19 | text="Depends on circumstances" | brief="Three cards: 'Depends on circumstances', 'Interval may come from your written scheme', 'Needs evidence'." | items="Depends on circumstances; Interval may come from your written scheme; Needs evidence" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="3:08.0-3:15.7 (8 s)"]]

**NARRATION:** A word on "statutory".
Whether a duty applies depends on the building, its use
[[PH photo | id=X04 | text="Four colours of criticality" | photo="Full-bleed: empty hospital corridor, soft light, no people, no signage" | kw="empty hospital corridor; hospital plant room" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="3:15.7-3:19.8 (4 s)"]]
and the people exposed, so a competent person confirms it.
[[T13 checklist | id=X05 | brief="previous visual returns and continues building" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="3:19.8-3:41.6 (22 s)"]]
Some intervals come from a written scheme, not a fixed frequency.
[[+ step=4]]
And statutory work needs evidence: who, when, what result.
[[+ step=5]]
In the system, that means compulsory steps, compulsory documents and retained history,
[[+ step=6]]
with statutory work as its own stream, its own escalation,
and no deferral without a documented decision.

---

## 4. Facilities-iQ and updates

[[CW chapter_wipe | id=S20 | text="Chapter 4 - Facilities-iQ and updates" | chapter=4 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="3:41.6-3:42.2 (1 s)"]]

[[T04 architecture | id=S21 | text="Facilities-iQ represented as a generic platform tile..." | brief="Facilities-iQ represented as a generic platform tile (no screenshots): Library, Tailoring, Mobiliser matching, Update notifications, Sharing, API." | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | hold=1.5 | est="3:42.2-4:09.3 (27 s)"]]

**NARRATION:** The standard is delivered through the publisher's platform, Facilities I Q.
[[+ step=2]]
Publicly, it offers the library, tailoring by building, asset or risk,
[[+ step=3]]
a matching tool that pairs your asset register with schedules
[[+ step=4]]
and gives confidence scores, sharing with contractors, and an A P I for CAFM integration.
[[+ step=5]]
In short: it holds the specification, and helps you fit it to your estate.

[[T08 metric | id=S22 | text="700+ updates a year (publisher figure)" | brief="Update flow: Notification → Side-by-side comparison → Approve → Applied. Counter: '700+ updates a year (publisher figure)'." | items="700+ updates a year (publisher figure)" | illustrative=true | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="4:09.3-4:20.1 (11 s)"]]

**NARRATION:** The publisher cites more than seven hundred updates a year from its technical authoring team.
[[+ step=2]]
Each one arrives as a notification you compare and approve.
[[PH photo | id=X06 | text="Facilities-iQ and updates" | photo="Full-bleed: university campus buildings at dusk, no signage" | kw="university campus buildings; empty lecture hall" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="4:20.1-4:25.5 (5 s)"]]
That puts the decision with you, which is the right place for it.
[[T08 metric | id=X07 | brief="previous visual returns and continues building" | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="4:25.5-4:44.9 (19 s)"]]
Licensing is by subscription, priced by organisation size and product level.
[[+ step=5]]
And S F G twenty's integration page says that connecting to M R I Software needs the Facilities I Q
[[+ step=6]]
Professional tier, which includes A P I access.
Tiers change, so check them when you buy.

[[T15 challenger | id=S23 | text="Is it worth it for a small organisation?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="4:44.9-4:48.6 (4 s)"]]

**[SPANISH CHALLENGER]:** Is it worth it for a small organisation?

[[T02 presenter | id=S24 | text="Not automatically." | slot=[ADA ON SCREEN] | layout=full frame | keywords="A single site with simple plant...; A multi-site estate, or anyone tendering..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="4:48.6-4:56.9 (8 s)"]]

**ADA:** Not automatically.
A single site with simple plant and strong in-house engineers may do well with its own regime.
[[KT kinetic | id=X18 | text="Facilities-iQ and updates" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="4:56.9-5:02.3 (5 s)"]]
A multi-site estate, or anyone tendering maintenance, usually gains from a shared standard.

---

## 5. Into MRI Evolution and Maximo Application Suite

[[CW chapter_wipe | id=S25 | text="Chapter 5 - Into MRI Evolution and Maximo Application Suite" | chapter=5 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="5:02.3-5:02.9 (1 s)"]]

[[T07 comparison | id=S26 | text="Three-column mapping table animates row by row...." | brief="Three-column mapping table animates row by row. SFG20 schedule → MRI Evolution instruction set → Maximo Application Suite job plan. Task frequency → PPM period and frequency → preventive maintenance record frequency. Criticality → compliance and priority → priority or classification attribute." | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | hold=1.5 | est="5:02.9-5:23.4 (21 s)"]]

**NARRATION:** The integration idea is the same in any system.
[[+ step=2]]
The standard's content becomes your task templates, and your schedules apply them to assets.
[[+ step=3]]
In M R I Evolution, that's instruction sets and P P Ms.
[[+ step=4]]
In Maximo Application Suite, job plans and preventive maintenance records.

[[T04 architecture | id=S27 | text="SFG20 module (licensed): Smart Words on steps, Schedule field, daily PPM support (6.3.0.0)" | brief="MRI Evolution panel: 'SFG20 module (licensed): Smart Words on steps, Schedule field, daily PPM support (6.3.0.0)'." | items="SFG20 module (licensed): Smart Words on steps, Schedule field, daily PPM support (6.3.0.0)" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | hold=1.5 | est="5:23.4-5:41.8 (18 s)"]]

**NARRATION:** M R I's public user guide describes an S F G twenty module that integrates through Facilities I Q.
[[+ step=2]]
And S F G twenty's own site describes regimes flowing into M R I Software,
[[+ step=3]]
with updates reviewed and approved first.

[[T05 migration_path | id=S28 | text="Integration through the SFG20 API or a partner. Vendor connector: to confirm." | brief="Maximo Application Suite panel: 'Integration through the SFG20 API or a partner. Vendor connector: to confirm.'" | items="Integration through the SFG20 API or a partner. Vendor connector: to confirm." | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | hold=1.5 | est="5:41.8-5:58.2 (16 s)"]]

**NARRATION:** For Maximo Application Suite, we haven't found a public vendor connector equivalent to M R I's module.
[[+ step=2]]
Teams typically integrate through the A P I or a partner.
Confirm with the publisher and your integrator.

[[T15 challenger | id=S29 | text="What about schedules with tasks at several frequencies?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="5:58.2-6:01.9 (4 s)"]]

**[FRENCH CHALLENGER]:** What about schedules with tasks at several frequencies?

[[T14 timeline | id=S30 | text="Side by side: MRI Evolution family task..." | brief="Side by side: MRI Evolution family task override; Maximo Application Suite job plan sequence. Both show the annual visit absorbing the monthly checks." | pip=Ada | motion="line draws (linear); milestones pop as named; now marker slides" | hold=1.5 | est="6:01.9-6:09.2 (7 s)"]]

**NARRATION:** Both systems handle it.
M R I Evolution uses P P M families.
[[PH photo | id=X08 | text="Into MRI Evolution and Maximo Application Suite" | photo="Full-bleed: HVAC unit maintenance, hands and tools only" | kw="HVAC maintenance hands tools; facility maintenance" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="6:09.2-6:14.6 (5 s)"]]
Maximo Application Suite uses a job plan sequence on the preventive maintenance record.
[[T14 timeline | id=X09 | brief="previous visual returns and continues building" | motion="line draws (linear); milestones pop as named; now marker slides" | est="6:14.6-6:22.9 (8 s)"]]
Same rule in both: the longer-interval visit must contain the shorter-interval tasks,
[[+ step=4]]
or the monthly evidence disappears when they coincide.

[[T05 migration_path | id=S31 | text="Invented codes" | brief="Synthetic mapping card: Red → STAT, Pink → MAND, Amber → OPT, Green → DISC. Caption: 'Invented codes'." | items="Invented codes" | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | est="6:22.9-6:27.4 (5 s)"]]

**NARRATION:** And map criticality into a field you can report on.
[[KT kinetic | id=X16 | text="Into MRI Evolution and Maximo Application" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="6:27.4-6:31.9 (5 s)"]]
Agree it once, apply it through the integration, never by hand.
[[T05 migration_path | id=X17 | brief="previous visual returns and continues building" | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | est="6:31.9-6:44.8 (13 s)"]]
Then test it: pick ten templates of each colour and check the value that arrived.
[[+ step=4]]
If one schedule mixes colours, decide whether to split templates or hold criticality at step level.

---

## 6. Adopting it: register, matching, tailoring

[[CW chapter_wipe | id=S32 | text="Chapter 6 - Adopting it: register, matching, tailoring" | chapter=6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="6:44.8-6:45.4 (1 s)"]]

[[T02 presenter | id=S33 | text="Where does the effort really go?" | slot=[ADA ON SCREEN] | layout=full frame | staging="Ada seated at the meeting table; board with logo and topic title in focus behind her." | keywords="Not the licence.; The asset register." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="6:45.4-6:50.7 (5 s)"]]

**ADA:** Where does the effort really go?
Not the licence.
The asset register.

[[T07 comparison | id=S34 | text="Synthetic matching table for 6,000 assets: High..." | brief="Synthetic matching table for 6,000 assets: High 4,200, Medium 1,200, Low 450, None 150. Total effort 182.5 hours; the Low row glows." | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | est="6:50.7-7:13.9 (23 s)"]]

**NARRATION:** In a synthetic register of six thousand assets, high-confidence matches need only a sample check.
[[+ step=2]]
Medium ones need a review.
Low ones need the asset record fixed first.
[[+ step=3]]
Altogether, about five working weeks, most of it on the thirty percent with poor data.
[[+ step=4]]
Budget for it, and keep the clean register as a lasting benefit.

[[T04 architecture | id=S35 | text="Licensed standard content" | brief="Two stacks: 'Licensed standard content' (locked) and 'Local content: access, permits, manufacturer checks, contract requirements'." | items="Licensed standard content; Local content: access, permits, manufacturer checks, contract requirements" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="7:13.9-7:22.2 (8 s)"]]

**NARRATION:** Then tailor the regime, building by building, with each decision recorded.
And keep local content separate from standard content.
[[KT kinetic | id=X15 | text="Adopting it: register, matching, tailoring" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="7:22.2-7:27.5 (5 s)"]]
Type local changes into integrated templates, and the next update may overwrite them.

[[PH photo | id=S36 | text="A school trust: twelve sites, twelve regimes, one board report." | brief="Scenario card: 'A school trust: twelve sites, twelve regimes, one board report.'" | items="A school trust: twelve sites, twelve regimes, one board report." | tag="Synthetic example" | photo="Full-bleed: laptop showing an out-of-focus dashboard" | kw="dashboard on laptop blurred; analytics screen" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="7:27.5-7:46.1 (19 s)"]]

**NARRATION:** In a synthetic example, a school trust with twelve inherited regimes adopted one tailored standard.
[[+ step=2]]
For the first time, it could show statutory compliance across every school on a single page,
[[+ step=3]]
and its next tender was priced by every bidder against the same regime.

---

## 7. Contracts, licences and governance

[[CW chapter_wipe | id=S37 | text="Chapter 7 - Contracts, licences and governance" | chapter=7 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="7:46.1-7:46.7 (1 s)"]]

[[T04 architecture | id=S38 | text="SFG20" | brief="Two bids, synthetic. Bidder A: 'SFG20', lower price, scope unknown. Bidder B: shared tailored regime, version and date, criticalities stated." | items="SFG20" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="7:46.7-8:17.4 (31 s)"]]

**NARRATION:** "Maintain to S F G twenty" is a start, not a scope.
[[+ step=2]]
In a synthetic tender, five bids all said S F G twenty and spread forty percent on price.
[[+ step=3]]
Two priced statutory and mandatory only, two added optimal work, and one priced everything.
[[+ step=4]]
Reissued with the regime attached, the spread fell below ten percent.
[[+ step=5]]
Attach the tailored regime, state its version and which criticalities are in scope, and the comparison becomes real.

[[T15 challenger | id=S39 | text="And the licence? Who holds it?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="8:17.4-8:20.2 (3 s)"]]

**[SPANISH CHALLENGER]:** And the licence?
Who holds it?

[[T13 checklist | id=S40 | text="Contract checklist: version and update policy, criticalities..." | brief="Contract checklist: version and update policy, criticalities in scope, licence holder, evidence, reporting, data ownership." | pip=Ada | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | est="8:20.2-8:26.8 (7 s)"]]

**NARRATION:** Decide it in the contract: client, contractor or both.
Integration needs A P I access.
[[KT kinetic | id=X13 | text="Contracts, licences and governance" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="8:26.8-8:32.2 (5 s)"]]
Don't copy schedules into spreadsheets, tenders or training material outside your licence terms.
[[T13 checklist | id=X14 | brief="previous visual returns and continues building" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | est="8:32.2-8:38.0 (6 s)"]]
And check what the licence says about content already loaded when a contract ends.

[[PH photo | id=S41 | text="A food manufacturer: automatic updates, sudden workload spike." | brief="Scenario card: 'A food manufacturer: automatic updates, sudden workload spike.'" | items="A food manufacturer: automatic updates, sudden workload spike." | tag="Synthetic example" | photo="Full-bleed: service desk with headsets and monitors, faces not identifiable" | kw="service desk headset office; IT support desk" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="8:38.0-9:01.6 (24 s)"]]

**NARRATION:** Govern the updates too.
[[+ step=2]]
A synthetic food manufacturer applied updates automatically, and engineers were overloaded for weeks before anyone knew why.
[[+ step=3]]
Name an owner per discipline, assess impact, approve, and brief supervisors before changes go live.
Keep the decision log.
[[+ step=4]]
When an auditor asks why a frequency changed two years ago, it's the only reliable answer.

---

## 8. The checklist

[[CW chapter_wipe | id=S42 | text="Chapter 8 - The checklist" | chapter=8 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="9:01.6-9:02.2 (1 s)"]]

[[T13 checklist | id=S43 | text="Checklist" | brief="Checklist ticks one by one, chapter bar shows 'Checklist'." | items="Checklist" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | est="9:02.2-9:16.2 (14 s)"]]

**NARRATION:** Licence level agreed, with A P I access if you integrate.
Asset register cleaned.
Matches reviewed.
[[+ step=2]]
Regime tailored, decisions recorded.
Criticality mapped to a reportable field.
Multi-frequency work built with families or sequences.
[[PH photo | id=X10 | text="The checklist" | photo="Full-bleed: laptop showing an out-of-focus dashboard" | kw="dashboard on laptop blurred; analytics screen" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="9:16.2-9:22.4 (6 s)"]]
Local content kept separate.
Contracts referencing the tailored regime.
Statutory work reported on its own.
[[T13 checklist | id=X11 | brief="previous visual returns and continues building" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | est="9:22.4-9:25.3 (3 s)"]]
An update owner and a decision log.

[[T15 challenger | id=S44 | text="One habit to start with?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="9:25.3-9:27.8 (2 s)"]]

**[FRENCH CHALLENGER]:** One habit to start with?

[[T02 presenter | id=S45 | text="Report compliance by colour." | slot=[ADA ON SCREEN] | layout=full frame | keywords="The moment red sits on its..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="9:27.8-9:35.2 (7 s)"]]

**ADA:** Report compliance by colour.
The moment red sits on its own line, every other conversation gets easier.

---

## 9. Close and end card

[[CW chapter_wipe | id=S46 | text="Close" | chapter=9 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="9:35.2-9:35.8 (1 s)"]]

[[T13 checklist | id=S47 | text="Specification, not system" | brief="Summary slide with three takeaways: 'Specification, not system', 'Criticality makes risk visible', 'Govern every update'." | items="Specification, not system; Criticality makes risk visible; Govern every update" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="9:35.8-9:50.2 (14 s)"]]

**NARRATION:** A specification, not a system.
Criticality that makes risk visible.
Governance for every update.
[[+ step=2 | text="Criticality makes risk visible"]]
The full article, with the mapping tables and contract checklist, is on the Sky Tecks website.
[[KT kinetic | id=X12 | text="Close" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="9:50.2-9:55.5 (5 s)"]]
Related episodes: instruction sets, and planned preventive maintenance, in M R I Evolution.

[[EC end_card | id=S48 | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | brief="End card: 'Flavio Negri, Director and Chief Architect, SCAITECHS LTD', info@scaitechs.com, pointers to the Instruction Sets in MRI Evolution video and the PPM in MRI Evolution video. Disclaimer: 'Indicative information only. Examples are synthetic. SFG20 is a licensed product described from public material only. Validate with the publisher, your vendor and your own testing. SCAITECHS LTD accepts no responsibility for errors or for decisions based on this content.' AI presenter notice: 'Ada is an AI-generated presenter. The voice is synthetic.'" | disclaimer="General information only, not professional advice. Examples are synthetic. SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice. SCAITECHS LTD is not affiliated with MRI Software." | ai_notice="Ada is an AI-generated presenter. The voice is synthetic." | beats=1.5;3.0;4.5 | motion="end card elements slide in staggered; disclaimer and AI-presenter label" | est="9:55.5-10:06.7 (11 s)"]]

**NARRATION:** Thanks for watching.
The presenter and voice in this video are AI-generated.
[[+ step=2]]
Examples are synthetic; always validate with the publisher, your vendor and your own testing.



## Self-check against Visual Standard v3 (generated by j09_validate.py)

| # | Rule (Visual Standard v3, long format) | Required | This file | Result |
|---|---|---|---|---|
| 1 | Narration identical to source (turns, order, words) | 0 differences | 37/37 turns, 0 differences | PASS |
| 2 | Speaker labels use presenter / [FRENCH or SPANISH CHALLENGER] | 0 | 0 legacy labels | PASS |
| 3 | Runtime (long 10 to 14.5 min) | 10:00 to 14:30 | 10:06.7 | PASS |
| 4 | Max seconds with no visual change | <= 12 s | 9.8 s (at 5:23.4) | PASS |
| 5 | Max static seconds in first 30 s | <= 4 s | 1.6 s | PASS |
| 6 | Hook: first visual + spoken line within 5 s | T01 at 0 s, speech < 5 s | T01 at 0.0 s; speech at 0.0 s | PASS |
| 7 | Title slide within 5 to 8 s of start, max 4 s | start <= 8 s, <= 4 s | 0:01.6 2.1 s | PASS |
| 8 | Animated diagrams that build (T04, T05, T10) | >= 4 | 8 | PASS |
| 9 | Animated charts or counters (T08, T09) | >= 3 | 3 | PASS |
| 10 | Photos or B-roll (licence-safe) | >= 6 | 10 | PASS |
| 11 | Code / SQL highlight panels (T12) | >= 2 (technical topics) | 0 (N/A: non-code topic, source has no code/SQL on screen; none invented) | PASS |
| 12 | Comparison tables or matrices (T06, T07) | >= 2 | 4 | PASS |
| 13 | Timeline or process animations (T14) | >= 1 | 3 | PASS |
| 14 | Kinetic typography key points (KT) | >= 6 | 6 | PASS |
| 15 | Picture-in-picture presenter moments | >= 3 | 3 | PASS |
| 16 | Challenger question cards (T15) | >= 2 | 6 | PASS |
| 17 | Distinct layout templates (T01-T15) | >= 8 | 10 (T01, T02, T04, T05, T06, T07, T08, T13, T14, T15) | PASS |
| 18 | Same template twice in a row (chapter wipes ignored) | 0 | 0 | PASS |
| 19 | Largest template share of runtime | < 25% | T13 20.5% | PASS |
| 20 | Visual changes per minute (worst minute) | >= 6 | 10 (average 14) | PASS |
| 21 | Max gap between pattern interrupts | <= 75 s | 38 s | PASS |
| 22 | Every scene on screen at least 1.5 s (no zero-length scenes) | 0 | 0 short | PASS |
| 23 | Kinetic typography scenes max 6 s | 0 | 0 over | PASS |
| 24 | Kinetic typography max 6 words on screen | 0 | 0 over | PASS |
| 25 | Full-bleed photo / B-roll per chapter (close excluded) | every content chapter | 8/8 chapters | PASS |
| 26 | Lint: product names in full, DB names in capitals | clean | clean | PASS |
| 27 | Lint: no retired names or unapproved challenger names | none | none | PASS |

Overall: **PASS** (27/27). Estimated runtime 10:06.7 (145 words a minute plus reading holds; the factory's word timestamps replace these estimates). Scenes: 57. Template share of runtime: T13 20.5%, T04 16.3%, PH 11.8%, T07 8.9%, T02 8.3%, T08 7.6%, T14 6.4%, T05 5.6%, KT 5.2%, T15 3.3%, T06 2.8%, EC 1.8%, CW 0.9%, TS 0.4%, T01 0.3%.

### Open points for this file
- Ada slide-narration voice: open decision (Flavio). Ada on camera = HeyGen Antonia, never cloned.
- Challenger names not approved: [FRENCH CHALLENGER] / [SPANISH CHALLENGER], provisional voices Gemini Puck / Leda.
- Automated pre-pass: scenes marked "Derived from narration" were added where the source had no visual brief, to meet the v3 counts; the counters only show figures spoken in the script. Check them in the Gemini visual rubric and the Claude frame check before render.

### Peer review P2 (21 Dec 2026)
- Re-validated after peer-review fixes: 27/27 PASS (j09_validate.py, presenter Ada). Changes: narration aligned word for word with the new script version; spoken episode number removed (Episode twenty-two) - house rule, no episode numbers in public content; series banner and end-card pointers: episode numbers removed; end card: MRI non-affiliation line added; est timings re-stamped; j09_validate.py presenter Ada 27/27 PASS
