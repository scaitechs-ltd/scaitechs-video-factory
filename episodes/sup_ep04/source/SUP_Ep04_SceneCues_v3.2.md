---
clearance: public
title: SUP_Ep04 scene-cue script v3.2 (Visual Standard v3)
source: SUP_Ep04_Script_v2.2.md (new version, Drive id in INDEX_PeerReview_Ada_SUP_BSAD_NT_v1.0.md), narration identical to that script word for word
standard: SCAITECHS Video Visual Standard v3.0 (Google Doc 1BIXWjKjfh6n6vQV9igEocVCNI_J-6vxtkxPTyZ2a8DI)
job: J09, 20 Dec 2026; v3.1 upgrade 21 Dec 2026 (day-run worker D5)
upgrade: "v3.1 replaces every scene marked Derived from narration with a concrete visual (diagram, comparison, payload table, code or config window, timeline, checklist) built only from facts in the source script; upgraded scenes carry upgraded_v3.1=yes. Narration unchanged word for word. v3.0 is kept unchanged."
method: "Automated cue pre-pass (Claude, rule-based on the catalogue trigger column, Standard 3.2 'auto-cueing'), validated by j09_validate.py. Stored as a new version; the source script is not changed. The Gemini visual rubric and Claude frame check still apply before render."
version: v3.2
supersedes: SUP_Ep04_SceneCues_v3.1.md | 1El-0590LB6CPe6jB3TXBx2HQROFtKoV9
date: 2026-12-21
changes_p2: "narration aligned word for word with the new script version | factual precision: IBM's paid extended and sustained support applies from release 7.6.1.3 (IBM end-of-support page), so Organisation C on 7.6.1.2 is not implied to qualify | 'sequel server' written as SQL SERVER (pronunciation table keeps the spoken form) | episode number removed from the title line | Go-Live capitalised where used as a noun | end card (EC) scene added for the closing disclaimer, with the MRI non-affiliation line; stray build steps over the closing photo removed | est timings re-stamped; j09_validate.py presenter Ada 27/27 PASS"
---

# Worked Example: Escalating a Data Corruption Issue in IBM Maximo 7.6.1.2 from Level 1 to Level 3

**Episode:** SUP_Ep04. **Source format:** R01 (paragraph narration, one SCREEN per chapter with word-for-word anchors).
**Area:** Area 1, CAFM / EAM. **Presenter:** Ada (AI-generated presenter, labelled as AI on screen; on camera HeyGen Antonia, never cloned). **Slide-narration voice:** OPEN DECISION for Flavio (Ada's narration voice is not chosen yet); any "Voice" line in the source header is history only.
**Challengers:** [FRENCH CHALLENGER] (young French man, provisional voice Gemini Puck) and [SPANISH CHALLENGER] (young Spanish woman, provisional voice Gemini Leda). Names not approved. The first challenger follows the J13 allocation; the two then alternate.
**Accent colour:** IBM Maximo blue #1F5FBF (light #5B8FE0). Neutrals: deep navy #0B1726, off-white #F5F7FA, mid grey #6B7785. Fonts Inter / JetBrains Mono. Icons Lucide, 2 px line.
**Format:** long, 16:9 master 1920x1080. **Code panels:** code_na=true (the source has 1 code/SQL visual(s); none invented, as the topic is not code-centred).

## How to read this file

- Spoken text is unchanged from the source. Labels: `NARRATION` = presenter voice-over; `ADA` lines keep the label `ADA`; challenger questions (`CHALLENGER` / `QUESTION`) become `[FRENCH CHALLENGER]` or `[SPANISH CHALLENGER]`. A paragraph or sentence may continue over several lines where a cue marks the trigger word; it is spoken as one.
- Cues are in double square brackets on their own line and are stripped before TTS (Standard 3.2). A scene cue opens a scene that lasts until the next one; `[[+ step=n]]` is a build step on the next word (for R01 sources, steps fire on the SCREEN anchor phrases). `brief` keeps the source's ON SCREEN / SCREEN content (its labels are the on-screen text); "Derived from narration" marks scenes added because the source had no visual there. `est` = estimated time at 145 words a minute plus reading holds.
- **v3.1:** scenes with `upgraded_v3.1=yes` replace the v3.0 placeholder scenes that were marked "Derived from narration". Their fields (nodes, edges, columns, rows, payload, code, milestones, items) are the on-screen content. Figures in them are either spoken in the script or labelled synthetic or illustrative on screen; names in payloads are fictional.
- Numbers on counters and charts are only figures spoken in the script or its synthetic scenarios, labelled "illustrative" on screen. No new figures are invented.
- **Asset policy for every photo and B-roll brief (Standard 3.4):** source from Pexels, Pixabay or Unsplash only (free licences, no attribution required; credit anyway in the description). Log URL, author, licence and download date in assets/manifest.csv. No logos or trademarks, no identifiable people in endorsing or sensitive contexts, no real client sites or names, no editorial-only images, no AI images that imitate product screens. Every photo moves (Ken Burns or gentle pan).
- Chapter bar on every frame except the title slide, full-frame presenter open and close, and end card.

---

## 1. Just five wrong records

[[T01 hook_burst | id=S01 | text="Just five wrong records" | beats=0.8;1.6;2.4;3.2;4.0 | sfx=whoosh | broll="Full-bleed B-roll: service desk with headsets and monitors, faces not identifiable" | kw="service desk headset office; IT support desk" | src="Pexels or Pixabay video" | motion="full-bleed B-roll with Ken Burns from frame 1; kinetic headline punches in word by word; icon pop" | est="0:00.0-0:04.5 (5 s)"]]

**NARRATION:** Some of the most damaging incidents in enterprise asset management
[[TS title_slide | id=S02 | text="Worked Example: Escalating a Data Corruption Issue in IBM Maximo 7.6.1.2 from Level 1 to Level 3" | brief="House-style title slide (made by the factory): series banner, episode title, SCAITECHS logo" | beats=1.2;2.4 | motion="house-style title slide; elements slide in staggered 0.1 s" | est="0:04.5-0:06.6 (2 s)"]]
start as the smallest tickets.
[[CW chapter_wipe | id=S03 | text="Chapter 1 - Just five wrong records" | chapter=1 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="0:06.6-0:07.2 (1 s)"]]
[[T02 presenter | id=S04 | text="A planner notices five assets in..." | slot=[ADA ON SCREEN] | layout=split with photo | lower_third="Ada, AI presenter, SCAITECHS Academy + AI-presenter label (4 s)" | photo="Right half: plant room pipes, valves and gauges, slow pan" | kw="plant room pipes and valves; HVAC plant room" | src="Pexels, Pixabay or Unsplash" | keywords="If it really is five records...; If it is not, five hand..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="0:07.2-0:31.6 (24 s)"]]
A planner notices five assets in the wrong building,
[[+ step=2]]
offers to fix them by hand,
[[+ step=3]]
and moves on.
[[+ step=4]]
If it really is five records,
[[+ step=5]]
that is the end of it.
[[+ step=6]]
If it is not, five hand fixes hide a
[[+ step=7]]
pattern that is still running every night,
[[+ step=8]]
and the damage surfaces weeks later as maintenance done
[[+ step=9]]
in the wrong place.

[[T04 architecture | id=S05 | text="Organisation C (fictional)" | brief="cards screen, heading 'Organisation C (fictional)': Platform: IBM Maximo 7.6.1.2 on SQL SERVER, 140 buildings; Nightly load: Survey updates at 02:00, including location changes; Support status: Base support for 7.6.1.x ended 30 September 2025" | items="Platform: IBM Maximo 7.6.1.2 on SQL SERVER, 140 buildings; Nightly load: Survey updates at 02:00, including location changes; Support status: Base support for 7.6.1.x ended 30 September 2025" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="0:31.6-1:04.7 (33 s)"]]

**NARRATION:** Here is our synthetic setting.
A fictional property services company, which we call Organisation C,
[[+ step=2]]
runs IBM Maximo seven point six point one point two on SQL SERVER for asset
[[+ step=3]]
and planned maintenance management across
[[+ step=4 | text="Platform"]]
a hundred and forty buildings it manages.
Every night at two o'clock,
[[+ step=5 | text="Nightly load"]]
a load brings in asset updates from a separate condition survey system:
[[+ step=6]]
condition scores, attributes, and occasionally a location change, when a surveyor finds an asset somewhere other than the register says.

[[PH photo | id=S06 | text="Just five wrong records" | photo="Full-bleed: small office meeting around a laptop, faces not identifiable" | kw="office meeting laptop; facilities manager laptop" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="1:04.7-1:36.6 (32 s)"]]

**NARRATION:** One more fact frames this story.
[[+ step=2]]
IBM's end of support announcement states that regular base support for IBM Maximo seven point six point one point x
[[+ step=3]]
ended on the thirtieth of September twenty twenty-five, with paid extended
[[+ step=4]]
and sustained support options, from release seven point six point one point three, for customers planning an upgrade.
[[+ step=5]]
Teams still on this release rely more and more on their own knowledge to find
[[+ step=6]]
and fix problems like this one.

---

## 2. Level one: route, do not fix

[[CW chapter_wipe | id=S07 | text="Chapter 2 - Level 1: route, don't fix" | chapter=2 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="1:36.6-1:37.2 (1 s)"]]

[[T04 architecture | id=S08 | text="Level 1: route, don't fix" | photo="Full-bleed: laptop with a generic spreadsheet on screen, shallow focus" | kw="spreadsheet on laptop screen; data centre aisle" | src="Pexels, Pixabay or Unsplash" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="1:37.2-1:54.9 (18 s)"]]

**NARRATION:** The ticket arrives as a P four: five assets in the wrong building, with a workaround available.
[[+ step=2]]
Level one collects the five asset numbers and opens each record's history.
[[+ step=3]]
All five were changed by the same overnight load, under the integration user.

[[T13 checklist | id=S09 | text="Level 1 decision" | brief="check screen, heading 'Level 1 decision': Check history: All five changed by the integration user; Knowledge base rule: Automated location changes go to Level 2; Route, not fix: Capture assets, change time and process name" | items="Check history: All five changed by the integration user; Knowledge base rule: Automated location changes go to Level 2; Route, not fix: Capture assets, change time and process name" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="1:54.9-2:17.5 (23 s)"]]

**NARRATION:** The knowledge base has a clear rule: location changes made by an automated process
[[+ step=2 | text="Knowledge base rule"]]
go to level two.
So
[[+ step=3 | text="Route, not fix"]]
the ticket is routed, not fixed by hand.
Level one also captures what level two will need straight away:
[[+ step=4]]
the asset numbers, the change time and the name of the process.

[[T15 challenger | id=S10 | text="It is only five records, so wouldn't fixing them by hand have..." | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="2:17.5-2:23.7 (6 s)"]]

**[SPANISH CHALLENGER]:** It is only five records, so wouldn't fixing them by hand have been quicker?

[[T03 pip | id=S11 | text="Quicker today, yes, but the ticket would..." | main="answer keywords build beside the presenter" | keywords="That routing decision is the most..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="2:23.7-2:28.7 (5 s)"]]

**NARRATION:** Quicker today, yes, but the ticket would have closed as resolved,
[[PH photo | id=X01 | text="Level 1: route, don't fix" | photo="Full-bleed: laptop with a generic spreadsheet on screen, shallow focus" | kw="spreadsheet on laptop screen; data centre aisle" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="2:28.7-2:32.4 (4 s)"]]
and the load would have run again that night.
[[T03 pip | id=X02 | brief="previous visual returns and continues building" | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="2:32.4-2:54.7 (22 s)"]]
That routing decision is the most important moment in the whole story.

[[+ step=4]]
**NARRATION:** Is five records ever genuinely just five records?
Yes, it is, when a person made the change.
[[+ step=5]]
The question is never how many, but who or what made it.
[[+ step=6]]
If the answer is a process and not a person, route it.

---

## 3. Level two: scale and priority

[[CW chapter_wipe | id=S12 | text="Chapter 3 - Level 2: scale and priority" | chapter=3 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="2:54.7-2:55.3 (1 s)"]]

[[PH photo | id=S13 | text="Level 2: scale and priority" | photo="Full-bleed: HVAC unit maintenance, hands and tools only" | kw="HVAC maintenance hands tools; facility maintenance" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="2:55.3-3:20.6 (25 s)"]]

**NARRATION:** Level two confirms the change came from the integration user, not a person.
[[+ step=2]]
One query in the application, filtering assets changed by that user in the last load window,
[[+ step=3]]
finds about six hundred assets moved, across thirty-eight buildings.
Then level two checks the records downstream.
[[+ step=4]]
Preventive maintenance had already generated work orders against the wrong buildings for the following week.

[[T05 migration_path | id=S14 | text="How the priority moved" | brief="flow screen, heading 'How the priority moved': 09:10 P4: Five assets, workaround available; 11:30 P2: About 600 assets, future work orders wrong; Written reason: Systematic, operational impact, recurs tonight" | items="09:10 P4: Five assets, workaround available; 11:30 P2: About 600 assets, future work orders wrong; Written reason: Systematic, operational impact, recurs tonight" | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | est="3:20.6-3:43.3 (23 s)"]]

**NARRATION:** So
[[+ step=2 | text="11:30 P2"]]
the priority goes up to P two, and
[[+ step=3 | text="Written reason"]]
the reason is written on the ticket: a systematic location change by the nightly load,
[[+ step=4]]
about six hundred assets, future work orders affected, and the load runs again tonight.
The priority was
[[+ step=5 | text="09:10 P4"]]
P four at ten past nine and P two by half past eleven.

[[T04 architecture | id=S15 | text="Priority changes with a written reason" | brief="Upgraded v3.1 (built from the script facts): triage flow from P4 to P2 as evidence arrives; the reason is written on the ticket; the unexplained path is struck through" | nodes="09:10 ticket at P4 (a few odd location changes); Evidence: integration user, about 600 assets, 38 buildings, next week's PM work orders affected, load runs again tonight; 11:30 ticket at P2; Written reason on the ticket; Priority changed with no reason" | edges="09:10 ticket at P4 -> Evidence -> 11:30 ticket at P2 -> Written reason on the ticket; Evidence -x Priority changed with no reason" | highlight="on 'not a failure of triage' the P4 to P2 path glows green; on 'without a written reason is' the struck-through path flashes red" | illustrative="Fictional organisation, synthetic figures" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | upgraded_v3.1=yes | est="3:43.3-3:51.6 (8 s)"]]

**NARRATION:** A priority that changes is not a failure of triage.
A priority that changes without a written reason is.

---

## 4. Contain before you fix

[[CW chapter_wipe | id=S16 | text="Chapter 4 - Contain before you fix" | chapter=4 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="3:51.6-3:52.2 (1 s)"]]

[[PH photo | id=S17 | text="Contain before you fix" | photo="Full-bleed: empty hospital corridor, soft light, no people, no signage" | kw="empty hospital corridor; hospital plant room" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="3:52.2-4:13.7 (22 s)"]]

**NARRATION:** Should level two have stopped the load straight away?
[[+ step=2]]
Pausing an interface has its own cost, so the decision belongs to the service owner,
[[+ step=3]]
on a recommendation from level two, with the reason recorded in the decision log.
[[+ step=4]]
Level two flagged it, and the service owner decided by quarter past twelve.

[[T13 checklist | id=S18 | text="Three containment questions" | brief="check screen, heading 'Three containment questions': Runs again?: Before a fix is ready: yes; Damage growing?: With each run: yes; Urgent dependency?: On tonight's data: no, so pause" | items="Runs again?: Before a fix is ready: yes; Damage growing?: With each run: yes; Urgent dependency?: On tonight's data: no, so pause" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="4:13.7-4:58.6 (45 s)"]]

**NARRATION:** Three questions decide it:
[[+ step=2 | text="Runs again?"]]
will the load run again before a fix is ready,
[[+ step=3 | text="Damage growing?"]]
is the damage growing with each run, and
[[+ step=4 | text="Urgent dependency?"]]
does anything urgent depend on tonight's data?
[[+ step=5]]
Here the answers were yes, yes and no, so the load was paused.

[[+ step=6]]
**NARRATION:** If a load can run in a safe mode, for example condition scores only with no location changes,
[[+ step=7]]
prefer that to a full pause, and agree how any backlog will be replayed in order.
[[+ step=8]]
That decision at quarter past twelve is what kept the whole incident to two working days,
[[+ step=9]]
because every night the load ran, the extent would have grown.

[[T15 challenger | id=S19 | text="Who actually has the authority to pause an interface?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="4:58.6-5:02.7 (4 s)"]]

**[FRENCH CHALLENGER]:** Who actually has the authority to pause an interface?

[[T03 pip | id=S20 | text="The service owner, every time." | main="answer keywords build beside the presenter" | keywords="Support recommends, the owner decides, and..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="5:02.7-5:09.7 (7 s)"]]

**NARRATION:** The service owner, every time.
Support recommends, the owner decides, and the decision log records why.

---

## 5. Level three: the partial match

[[CW chapter_wipe | id=S21 | text="Chapter 5 - Level 3: the partial match" | chapter=5 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="5:09.7-5:10.3 (1 s)"]]

[[PH photo | id=S22 | text="Level 3: the partial match" | photo="Full-bleed: construction site with crane at dusk, no logos" | kw="construction site crane; building handover" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="5:10.3-5:33.9 (24 s)"]]

**NARRATION:** Level three finds the root cause.
The survey system had changed its building reference format, adding a leading zero,
[[+ step=2]]
so a synthetic code like B zero seven became B zero zero seven.
[[+ step=3]]
The load matched building references with a partial match, so some new references now matched a different building whose code
[[+ step=4]]
contained the same characters.

[[T12 code | id=S23 | text="Fragile versus robust match" | brief="code2 screen, heading 'Fragile versus robust match': Fragile: LIKE on the building reference, first match wins; Robust: Exact normalised key, scoped by site; No match: Goes to an exception file for review" | items="Fragile: LIKE on the building reference, first match wins; Robust: Exact normalised key, scoped by site; No match: Goes to an exception file for review" | illustrative=true | motion="editor-style panel slides in; code types in; key lines highlight in sequence" | est="5:33.9-6:08.2 (34 s)"]]

**NARRATION:** Here is the difference in one comparison.
[[+ step=2]]
In the fragile version, any location whose code contains the reference can match, and
[[+ step=3 | text="Fragile"]]
the first one wins.
[[+ step=4]]
A format change silently changes which building matches, and records that match nothing are skipped without a word.
[[+ step=5]]
In the robust version, only
[[+ step=6 | text="Robust"]]
an exact match on a normalised code within the right site is accepted.
[[+ step=7]]
A format change then produces no match at all, and the record
[[+ step=8 | text="No match"]]
goes to an exception file for someone to review.

[[T15 challenger | id=S24 | text="Why would anyone write a partial match in the first place?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="6:08.2-6:13.2 (5 s)"]]

**[SPANISH CHALLENGER]:** Why would anyone write a partial match in the first place?

[[T03 pip | id=S25 | text="Usually for convenience, because the codes did..." | main="answer keywords build beside the presenter" | keywords="It works perfectly, until the day...; The leading zero did not cause...; It exposed a load that guessed..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="6:13.2-6:30.1 (17 s)"]]

**NARRATION:** Usually for convenience, because the codes did not quite line up on day one, so someone used like.
[[+ step=2]]
It works perfectly, until the day the source changes its format.
[[+ step=3]]
The leading zero did not cause this incident on its own.
[[KT kinetic | id=X13 | text="Level 3: the partial match" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="6:30.1-6:33.9 (4 s)"]]
It exposed a load that guessed instead of stopping.

---

## 6. Measuring the exact extent

[[CW chapter_wipe | id=S26 | text="Chapter 6 - Measuring the exact extent" | chapter=6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="6:33.9-6:34.5 (1 s)"]]

[[PH photo | id=S27 | text="Measuring the exact extent" | photo="Full-bleed: university campus buildings at dusk, no signage" | kw="university campus buildings; empty lecture hall" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="6:34.5-7:08.4 (34 s)"]]

**NARRATION:** Measuring the extent precisely is what turns a correction from guesswork into a controlled change.
[[+ step=2]]
Level three used two independent sources.

**NARRATION:** The first was audit records.
[[+ step=3]]
Organisation C had switched on Maximo's electronic audit for the asset location.
[[+ step=4]]
That writes each change to an audit table, A underscore asset,
[[+ step=5]]
with the user and the time of the change.
[[+ step=6]]
Bruno Portaluri's Maximo blog has a clear walk-through of setting this up.
[[+ step=7]]
Check the columns and audit behaviour in your own release.
[[T07 comparison | id=S28 | text="Two sources, one exact list" | brief="Upgraded v3.1 (built from the script facts): comparison of the two independent sources, then the joined result as a synthetic payload table" | columns="Audit records (A_ASSET); Last night's backup on a non-production copy" | rows="What it gives: who changed the location, and when / each asset's location before the load; Access: read-only query / read-only query; Joined result: asset, old location, new location, change time / same rows, cross-checked with the planners' list" | payload="ASSETNUM / Old location / New location / Change time / Changed by: AH-00412 / BLD-014-PLANT / BLD-041-PLANT / 02:07 / survey load user; AH-00413 / BLD-014-ROOF / BLD-041-ROOF / 02:07 / survey load user; FD-01188 / BLD-007-L1 / BLD-070-L1 / 02:08 / survey load user" | highlight="the two columns slide together into the payload table on 'Join the two'; second read-only query chip: PM work orders that inherited the wrong location" | illustrative="Synthetic assets and locations" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | upgraded_v3.1=yes | est="7:08.4-7:37.3 (29 s)"]]
The second source was the previous night's backup, restored to a non-production copy,
[[+ step=2]]
which gives each asset's location before the load.

[[+ step=3]]
**NARRATION:** Join the two with a read-only query and you get the exact list:
[[+ step=4]]
asset, old location, new location and change time.
[[+ step=5]]
A second read-only query finds the preventive maintenance work orders that inherited the wrong location.
[[+ step=6]]
Run both on the copy and cross-check against the planners' own list.

[[T04 architecture | id=S29 | text="Extent table (synthetic)" | brief="window screen, heading 'Extent table (synthetic)': Location changed: 612 of 1,940 assets updated that night; Buildings: 21 lost assets, 17 wrongly gained them; Work orders: 147 future PM work orders, none started; Legitimate moves: Zero, confirmed by the survey team" | items="Location changed: 612 of 1,940 assets updated that night; Buildings: 21 lost assets, 17 wrongly gained them; Work orders: 147 future PM work orders, none started; Legitimate moves: Zero, confirmed by the survey team" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="7:37.3-8:04.6 (27 s)"]]

**NARRATION:** The load updated nineteen hundred and forty assets that night, and
[[+ step=2 | text="Location changed"]]
six hundred and twelve had their location changed, in
[[+ step=3 | text="Buildings"]]
twenty-one buildings that lost assets and seventeen that wrongly gained them.
There were
[[+ step=4 | text="Work orders"]]
a hundred and forty-seven future work orders, and none had started.
One more row matters most.
[[+ step=5]]
Before reversing anything, level three asked the survey team
[[+ step=6 | text="Legitimate moves"]]
whether any of those moves were real.
[[KT kinetic | id=X12 | text="Measuring the exact extent" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="8:04.6-8:10.0 (5 s)"]]
None were, and if some had been, they would have been left alone.

---

## 7. Pause, correct, reconcile

[[CW chapter_wipe | id=S30 | text="Chapter 7 - Pause, correct, reconcile" | chapter=7 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="8:10.0-8:10.6 (1 s)"]]

[[T05 migration_path | id=S31 | text="The correction, in order" | brief="flow screen, heading 'The correction, in order': Contain: Load paused with the owner's agreement; Application route: Integration or MxLoader, rules and history kept; Regenerate: 147 work orders cancelled and regenerated; Reconcile: Counts per building, 140 of 140 match" | items="Contain: Load paused with the owner's agreement; Application route: Integration or MxLoader, rules and history kept; Regenerate: 147 work orders cancelled and regenerated; Reconcile: Counts per building, 140 of 140 match" | pip=Ada | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | est="8:10.6-8:44.5 (34 s)"]]

**NARRATION:** Now the fix, in the right order, and the first step is not the correction but
[[+ step=2 | text="Contain"]]
stopping the damage.
The nightly load was already paused.
[[+ step=3]]
The correction was prepared from the audit trail and the backup,
[[+ step=4]]
tested on a copy of production, and checked against the extent list.
[[+ step=5]]
A backup of the affected rows was taken, the change was approved
[[+ step=6]]
and run, and the hundred and forty-seven work orders were
[[+ step=7 | text="Regenerate"]]
cancelled with a recorded reason and regenerated against the right buildings.
[[T14 timeline | id=S32 | text="Correct, then prove it" | brief="Upgraded v3.1 (built from the script facts): timeline of the correction in the order it ran, ending on the reconciliation counter" | milestones="Nightly load paused; Correction built from audit trail and backup; Tested on a copy, checked against the extent list; Affected rows backed up; Change approved and run; 147 work orders cancelled with a reason and regenerated; Asset counts per building reconciled: 140 of 140 matched" | highlight="now marker slides to the last milestone; counter ticks to 140 of 140 with a green tick on 'all hundred and forty matched'" | illustrative="Fictional organisation, synthetic figures" | motion="line draws (linear); milestones pop as named; now marker slides" | upgraded_v3.1=yes | est="8:44.5-8:49.9 (5 s)"]]
Then asset counts per building were reconciled, and
[[+ step=2 | text="Reconcile"]]
all hundred and forty matched.

[[T15 challenger | id=S33 | text="Did they just run an update statement on the database?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="8:49.9-8:54.4 (5 s)"]]

**[FRENCH CHALLENGER]:** Did they just run an update statement on the database?

[[T03 pip | id=S34 | text="No, because for a few hundred assets..." | main="answer keywords build beside the presenter" | keywords="The application applies its business rules...; The database was used only to...; If you ever do choose a..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="8:54.4-9:06.0 (12 s)"]]

**NARRATION:** No, because for a few hundred assets, the safer default is the application route:
[[+ step=2]]
re-send the correct locations through a supported mechanism, such as an inbound integration
[[PH photo | id=X03 | text="Pause, correct, reconcile" | photo="Full-bleed: small office meeting around a laptop, faces not identifiable" | kw="office meeting laptop; facilities manager laptop" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="9:06.0-9:09.7 (4 s)"]]
or M X loader, the tool by Bruno Portaluri.
[[T03 pip | id=X04 | brief="previous visual returns and continues building" | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="9:09.7-9:31.7 (22 s)"]]
The application applies its business rules and keeps related data and history consistent.
[[+ step=5]]
The database was used only to build the list and prove the result.
[[+ step=6]]
If you ever do choose a direct update, follow the vendor's guidance,
[[+ step=7]]
test it exhaustively, and make sure every related table the application normally maintains stays consistent.

[[T08 metric | id=S35 | text="2 working days" | brief="Counter for the figure spoken in the narration: '2 working days' (Communication ran alongside, and planners got a four-sentence notice the same afternoon: which buildings were affected, do not issue next...)" | keywords="From first report to corrected data..." | illustrative=true | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="9:31.7-9:44.1 (12 s)"]]

**NARRATION:** Communication ran alongside, and planners got a four-sentence notice the same afternoon:
[[+ step=2]]
which buildings were affected, do not issue next week's planned work for them until it is regenerated,
[[KT kinetic | id=X10 | text="Pause, correct, reconcile" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="9:44.1-9:49.4 (5 s)"]]
reactive work is unaffected, and confirmation will follow by six the next evening.
[[T08 metric | id=X11 | brief="previous visual returns and continues building" | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="9:49.4-9:57.3 (8 s)"]]
From first report to corrected data took two working days, and no maintenance was done in the wrong place.

---

## 8. Loads that fail safely

[[CW chapter_wipe | id=S36 | text="Chapter 8 - Loads that fail safely" | chapter=8 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="9:57.3-9:57.9 (1 s)"]]

[[T07 comparison | id=S37 | text="Root cause in the process" | brief="Upgraded v3.1 (built from the script facts): five whys result as a two-column table: each process gap and the design rule that closes it" | columns="Process gap (five whys); Design rule that closes it" | rows="Partial match never reviewed after Go-Live / exact match on a normalised key, scoped by site; No volume threshold / more than twenty location changes in a run: stop and alert; No exception route / unmatched records to an exception file someone reviews; Format changes never agreed with the survey system owner / changes announced and tested before they arrive" | highlight="left cells reveal red as each gap is spoken; right column slides in at the end as a preview of the next scene" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | upgraded_v3.1=yes | est="9:57.9-10:19.4 (22 s)"]]

**NARRATION:** The deeper lesson is about design.
A five whys analysis put the root cause in the process,
[[+ step=2]]
not the data: the partial match was never reviewed after Go-Live,
[[+ step=3]]
the load had no volume threshold and no exception route,
[[+ step=4]]
and nobody had agreed with the survey system owner to announce format changes.

[[T04 architecture | id=S38 | text="Designing loads that fail safely" | brief="cards screen, heading 'Designing loads that fail safely': Exact matching: Normalised key scoped by site, exceptions reviewed; Volume threshold: Over 20 location changes stops and alerts; Dedicated identity: One integration user per interface; Root cause note: Five lines, kept in the knowledge base" | items="Exact matching: Normalised key scoped by site, exceptions reviewed; Volume threshold: Over 20 location changes stops and alerts; Dedicated identity: One integration user per interface; Root cause note: Five lines, kept in the knowledge base" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="10:19.4-10:42.1 (23 s)"]]

**NARRATION:** A load that meets something unexpected should stop or set it aside, not guess.
Use
[[+ step=2 | text="Exact matching"]]
exact matching on a normalised key, scoped by site.
Send unmatched records to an exception file that someone reviews.
[[+ step=3]]
Let the load change only the fields it owns, keep audit on every field it changes,
[[+ step=4]]
and give each interface
[[KT kinetic | id=X09 | text="Loads that fail safely" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="10:42.1-10:47.5 (5 s)"]]
a dedicated integration user, so history shows exactly which process made a change.

[[T08 metric | id=S39 | text="20 assets" | brief="Counter for the figure spoken in the narration: '20 assets' (And one simple rule would have turned this whole incident into a non-event.)" | keywords="If a run would change the...; The load would have stopped at..." | illustrative=true | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="10:47.5-11:26.4 (39 s)"]]

**NARRATION:** And one simple rule would have turned this whole incident into a non-event.
[[+ step=2]]
If a run would change the location of more than twenty assets, stop and alert.
[[+ step=3]]
The load would have stopped at two in the morning, and someone would have looked at it over coffee.

[[+ step=4]]
**NARRATION:** Level three also wrote a five-line root cause note: the symptom,
[[+ step=5]]
the leading zero and the partial match, the extent, the fix,
and recommendations with owners.
[[+ step=6]]
It went into the knowledge base, where the next analyst who sees an odd location change will find it.
[[PH photo | id=S40 | text="Loads that fail safely" | photo="Full-bleed: high-rise residential block exterior, looking up, no signage" | kw="high-rise residential building exterior; apartment tower" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="11:26.4-11:35.9 (10 s)"]]
Three months later the survey system changed format again, and this time it was announced,
[[+ step=2]]
tested and absorbed with no incident at all.

---

## 9. The same pattern elsewhere

[[CW chapter_wipe | id=S41 | text="Chapter 9 - The same pattern elsewhere" | chapter=9 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="11:35.9-11:36.5 (1 s)"]]

[[T04 architecture | id=S42 | text="Same pattern, other platforms" | brief="cards screen, heading 'Same pattern, other platforms': Highways contractor: Miles became metres; PMs fired early on 31 vehicles; Hospital group: HR sync merged 84 requesters; Tower operator: Script closed 12 live sites" | items="Highways contractor: Miles became metres; PMs fired early on 31 vehicles; Hospital group: HR sync merged 84 requesters; Tower operator: Script closed 12 live sites" | pip=Ada | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="11:36.5-12:07.1 (31 s)"]]

**NARRATION:** The pattern repeats across platforms and databases.
[[+ step=2]]
At a synthetic highways contractor on IBM Maximo seven point six point one point two with ORACLE,
[[+ step=3]]
a telematics feed quietly
[[+ step=4 | text="Highways contractor"]]
switched one batch of readings from miles to metres, and usage-based maintenance fired early on thirty-one vehicles.

[[+ step=5]]
**NARRATION:** In a fictional private hospital group on MRI Evolution, an HR sync matched on name
[[+ step=6]]
and date of birth after an export dropped the employee number,
and
[[PH photo | id=X05 | text="The same pattern elsewhere" | photo="Full-bleed: service desk with headsets and monitors, faces not identifiable" | kw="service desk headset office; IT support desk" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="12:07.1-12:13.7 (7 s)"]]
merged eighty-four requesters.
Job updates went to the wrong people, so it was a data incident
[[T04 architecture | id=X06 | brief="previous visual returns and continues building" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="12:13.7-12:17.4 (4 s)"]]
and a personal data incident at the same time.

[[T11 pitfall | id=S43 | text="Tidy-up scripts are automated processes" | brief="Upgraded v3.1 (built from the script facts): pitfall card for the fictional telecoms tower operator" | pitfall="Bulk decommissioning script run as a one-off tidy-up, with the wrong list: twelve live sites closed (fictional operator, Maximo Application Suite 9.2 on DB2)" | fix="Treat it like any load: reviewed list, volume threshold, tested on a copy, backup, approval, audit on every field it changes" | illustrative="Fictional organisation, synthetic figures" | motion="warning icon shakes once; card flips from red-tinted Pitfall to area-colour Fix" | upgraded_v3.1=yes | est="12:17.4-12:32.3 (15 s)"]]

**NARRATION:** And at a fictional telecoms tower operator on Maximo Application Suite nine point two with DB2,
[[+ step=2]]
a bulk decommissioning script used the wrong list and closed twelve live sites.
Tidy-up scripts are automated processes too.
[[KT kinetic | id=X08 | text="The same pattern elsewhere" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="12:32.3-12:36.5 (4 s)"]]
Every one of these began as a small, odd-looking ticket.

[[T15 challenger | id=S44 | text="So what is the one question level one should always ask?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="12:36.5-12:41.4 (5 s)"]]

**[SPANISH CHALLENGER]:** So what is the one question level one should always ask?

[[T03 pip | id=S45 | text="Who, or what, made this change?" | main="answer keywords build beside the presenter" | keywords="That single question is what saved..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="12:41.4-12:50.9 (10 s)"]]

**NARRATION:** Who, or what, made this change?
[[+ step=2]]
That single question is what saved Organisation C a week of maintenance in the wrong buildings.

---

## 10. Close

[[CW chapter_wipe | id=S46 | text="Close" | chapter=10 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="12:50.9-12:51.5 (1 s)"]]

[[T13 checklist | id=S47 | text="Three takeaways" | brief="check screen, heading 'Three takeaways': Ask who changed it: A process, not a person: route it; Measure extent: Audit records plus backup, read-only on a copy; Fail safely: Stop and ask on anything unexpected" | items="Ask who changed it: A process, not a person: route it; Measure extent: Audit records plus backup, read-only on a copy; Fail safely: Stop and ask on anything unexpected" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="12:51.5-13:28.2 (37 s)"]]

**NARRATION:** So here are the lessons to keep.
Five wrong records is a symptom.
[[+ step=2 | text="Ask who changed it"]]
Ask what process made the change, and route it if the answer is not a person.
[[+ step=3]]
Re-assess the priority as the impact becomes clear, and write the reason down.
Pause what is still causing damage.
[[+ step=4 | text="Measure extent"]]
Measure the extent from audit records and a backup, read-only
[[+ step=5]]
and on a copy, and confirm legitimate changes with the data owner.
[[+ step=6]]
Correct through the application route, reconcile, and then redesign the load so that it
[[+ step=7 | text="Fail safely"]]
[[T14 timeline | id=S48 | text="A load that stops and asks" | brief="Upgraded v3.1 (built from the script facts): night-run timeline of the redesigned load, then the platform strip it applies to" | milestones="02:00 nightly load starts; Unrecognised record: set aside to the exception file; Run would move more than twenty locations: stop and alert; Morning: someone reviews the exceptions over coffee" | platforms="IBM Maximo 7.6.1.2; Maximo Application Suite 9.2; MRI Evolution; each on SQL SERVER, ORACLE or DB2 (chips pop as named)" | motion="line draws (linear); milestones pop as named; now marker slides" | upgraded_v3.1=yes | est="13:28.2-13:57.1 (29 s)"]]
stops and asks the next time it meets something it does not recognise.
[[+ step=2]]
The pattern is the same on IBM Maximo seven point six point one point two,
[[+ step=3]]
Maximo Application Suite nine point two or MRI Evolution, and on SQL SERVER,
ORACLE or DB2.

[[+ step=4]]
**NARRATION:** The article on the topic page at scaitechs.com has the full detail,
[[+ step=5]]
including the evidence and decision log, the read-only queries for all three databases,
[[KT kinetic | id=X07 | text="Close" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="13:57.1-14:00.4 (3 s)"]]
the correction package and the safe-load design table.
[[PH photo | id=S49 | text="Close" | photo="Full-bleed: close-up of a fire door closer on a plain fire door" | kw="fire door closer detail; fire extinguisher on wall" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="14:00.4-14:13.7 (13 s)"]]
Next in the series, a worked example of a six-week hypercare plan.

[[+ step=2]]
**NARRATION:** This video is general information only, not professional advice.
Never correct production data without testing, a backup and approval.
[[EC end_card | id=S99 | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | brief="End card (house style), added by peer review P2: the closing disclaimer had been spoken over a chapter photo with stray build steps and no end card" | disclaimer="General information only, not professional advice. Examples are synthetic. SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice. SCAITECHS LTD is not affiliated with MRI Software." | ai_notice="Ada is an AI-generated presenter. The voice is synthetic." | beats=1.5;3.0;4.5 | motion="end card elements slide in staggered; disclaimer and AI-presenter label" | upgraded_p2=yes | est="14:13.7-14:24.8 (11 s)"]]
SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice.
[[+ step=2]]
All companies, people, sites and figures in it are synthetic.
The presenter and voice are AI-generated.



## Self-check against Visual Standard v3 (generated by j09_validate.py)

| # | Rule (Visual Standard v3, long format) | Required | This file | Result |
|---|---|---|---|---|
| 1 | Narration identical to source (turns, order, words) | 0 differences | 40/40 turns, 0 differences | PASS |
| 2 | Speaker labels use presenter / [FRENCH or SPANISH CHALLENGER] | 0 | 0 legacy labels | PASS |
| 3 | Runtime (long 10 to 14.5 min) | 10:00 to 14:30 | 14:24.8 | PASS |
| 4 | Max seconds with no visual change | <= 12 s | 8.3 s (at 1:07.6) | PASS |
| 5 | Max static seconds in first 30 s | <= 4 s | 3.7 s | PASS |
| 6 | Hook: first visual + spoken line within 5 s | T01 at 0 s, speech < 5 s | T01 at 0.0 s; speech at 0.0 s | PASS |
| 7 | Title slide within 5 to 8 s of start, max 4 s | start <= 8 s, <= 4 s | 0:04.5 2.1 s | PASS |
| 8 | Animated diagrams that build (T04, T05, T10) | >= 4 | 9 | PASS |
| 9 | Animated charts or counters (T08, T09) | >= 3 | 3 | PASS |
| 10 | Photos or B-roll (licence-safe) | >= 6 | 13 | PASS |
| 11 | Code / SQL highlight panels (T12) | >= 2 (technical topics) | 1 (N/A: non-code topic, source has no code/SQL on screen; none invented) | PASS |
| 12 | Comparison tables or matrices (T06, T07) | >= 2 | 2 | PASS |
| 13 | Timeline or process animations (T14) | >= 1 | 2 | PASS |
| 14 | Kinetic typography key points (KT) | >= 6 | 6 | PASS |
| 15 | Picture-in-picture presenter moments | >= 3 | 9 | PASS |
| 16 | Challenger question cards (T15) | >= 2 | 5 | PASS |
| 17 | Distinct layout templates (T01-T15) | >= 8 | 12 (T01, T02, T03, T04, T05, T07, T08, T11, T12, T13, T14, T15) | PASS |
| 18 | Same template twice in a row (chapter wipes ignored) | 0 | 0 | PASS |
| 19 | Largest template share of runtime | < 25% | PH 20.0% | PASS |
| 20 | Visual changes per minute (worst minute) | >= 6 | 11 (average 13) | PASS |
| 21 | Max gap between pattern interrupts | <= 75 s | 66 s | PASS |
| 22 | Every scene on screen at least 1.5 s (no zero-length scenes) | 0 | 0 short | PASS |
| 23 | Kinetic typography scenes max 6 s | 0 | 0 over | PASS |
| 24 | Kinetic typography max 6 words on screen | 0 | 0 over | PASS |
| 25 | Full-bleed photo / B-roll per chapter (close excluded) | every content chapter | 9/9 chapters | PASS |
| 26 | Lint: product names in full, DB names in capitals | clean | clean | PASS |
| 27 | Lint: no retired names or unapproved challenger names | none | none | PASS |

Overall: **PASS** (27/27). Estimated runtime 14:24.8 (145 words a minute plus reading holds; the factory's word timestamps replace these estimates). Scenes: 62. Template share of runtime: PH 20.9%, T04 16.7%, T13 12.1%, T03 10.9%, T08 6.9%, T05 6.6%, T07 5.9%, T12 4.0%, T14 4.0%, KT 3.2%, T15 2.9%, T02 2.8%, T11 1.7%, CW 0.7%, T01 0.5%, TS 0.2%.

### Open points for this file
- Ada slide-narration voice: open decision (Flavio). Ada on camera = HeyGen Antonia, never cloned.
- Challenger names not approved: [FRENCH CHALLENGER] / [SPANISH CHALLENGER], provisional voices Gemini Puck / Leda.
- v3.1 upgrade: 6 of 6 former "Derived from narration" scenes now carry concrete visuals (upgraded_v3.1=yes). Gemini visual-check requests queued earlier were built on v3.0: re-queue for v3.1. The Gemini visual rubric and the Claude frame check still apply before render.

### Peer review P2 (21 Dec 2026)
- Re-validated after peer-review fixes: 27/27 PASS (j09_validate.py, presenter Ada). Changes: narration aligned word for word with the new script version; factual precision: IBM's paid extended and sustained support applies from release 7.6.1.3 (IBM end-of-support page), so Organisation C on 7.6.1.2 is not implied to qualify; 'sequel server' written as SQL SERVER (pronunciation table keeps the spoken form); episode number removed from the title line; Go-Live capitalised where used as a noun; end card (EC) scene added for the closing disclaimer, with the MRI non-affiliation line; stray build steps over the closing photo removed; est timings re-stamped; j09_validate.py presenter Ada 27/27 PASS
