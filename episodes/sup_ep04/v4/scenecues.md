---
title: "Worked Example: Escalating a Data Corruption Issue in IBM Maximo 7.6.1.x"
series: "Support and Hypercare"
episode_key: sup_ep04
presenter: Ada
version: "v4.0 rewrite draft, 22 Dec 2026"
clearance: public
standard: "SCAITECHS Video Visual Standard v3 (cue format of MAS92_Ep00_SceneCues_v3.1)"
next: "Worked Example: A Six-Week Hypercare Plan After an MRI Evolution Go-Live"
identity: {motif: "map contour lines", hook_style: "odometer counter spinning from 5 to 612", chapter_card: "map pin drops and ripples", accent: "#C62828 red with slate", hero_diagram: "S31 estate map: 38 property pins light up, 21 losing assets (red) and 17 gaining (amber), with arrows between them"}
parts: {1: ["0", "0B", "1"], 2: ["2", "3"], 3: ["4"], 4: ["5"], 5: ["6"], 6: ["7", "8"]}
---

# Worked Example: Escalating a Data Corruption Issue in IBM Maximo 7.6.1.x

**Series:** Support and Hypercare. **Presenter:** Ada (AI-generated, labelled on screen). Challenger lines use the placeholder `CHALLENGER` (no voice chosen).
**Setting (synthetic, generalised in v4):** a fictional heritage trust that cares for 140 historic properties, running IBM Maximo 7.6.1.x (a release below 7.6.1.3) on SQL SERVER, with a nightly load from a separate condition survey system. No property-services company, no FM provider in the story.
**Accent:** red #C62828 with slate #8A99AD on deep navy #0B1726. Map and buildings drawn, no real places. SQL panels labelled "Illustrative, read-only, adapt to your release". Photos: Pexels or Pixabay only; no recognisable buildings or people.
**Video vs article:** queries appear on screen briefly and are not read aloud; full SQL for SQL SERVER, ORACLE and DB2 is in the article.

## Visual families (addendum 22 Dec 01:40)
- Every scene cue carries `family=drawn | photo | slide`. drawn = new v3 engine scenes; photo = real stock photo or B-roll with slow Ken Burns (no identifiable faces, no logos), each with `query=` (stock search) and `fallback=` (drawn illustration if no licence-safe image is found); slide = version-1-style multi-box slide, animated (boxes enter one by one, highlight moves, boxes slide or scale).
- Never more than 2 scenes in a row from one family (chapter wipes and the end card are ignored); at least 8 photo and 6 slide scenes. `[ADA ON SCREEN]` presenter shots tagged photo sit Ada's PiP over a real photo plate.

---

## 0. Hook

[[T01 hook_burst | id=S01 | style=odometer | text="5 wrong records." | broll="Drawn plate: stone country house at dawn, mist, scaffolding on one wing, no signage" | kw="historic house mist dawn; stately home scaffolding" | src="Pexels or Pixabay" | motion="push-in; an odometer counter reads 5; on the last beat it spins and lands on 612 with a red flash" | beats=0.6;1.4;2.4;3.4 | sfx=whoosh | family=drawn]]
**ADA:** Five assets in the wrong building. A planner offers to fix them by hand.
[[TS title_slide | id=S02 | text="Escalating a Data Corruption Issue" | series="Support and Hypercare" | subtitle="IBM Maximo 7.6.1.x, worked example" | motion="title drops; a map pin lands behind it and ripples" | beats=0.8;1.8 | family=drawn]]
The real number was six hundred and twelve.

## 0B. Roadmap

[[T02 presenter | id=S03 | slot=[ADA ON SCREEN] | layout=Ada PiP over a real photo plate (historic house corridor with stone floor, no people); the odometer frozen at 612 on the right | lower_third="Ada, AI-generated presenter, SCAITECHS Academy" | text="AI-generated presenter" | motion="gentle push-in" | beats=0.5;4.0 | family=photo | query="historic house stone corridor" | fallback="drawn v3 line illustration of the same subject (historic house stone corridor), slow parallax; caption: AI-generated presenter"]]
**ADA:** I'm Ada, an AI-generated presenter. This is a synthetic worked example of the smallest kind of ticket turning into a serious data incident, and how each support level handled it.
[[T14 timeline | id=S04 | text="Two working days" | steps="Level one routes; Level two measures; Contain; Level three finds the cause; Exact extent; Correct and reconcile; Loads that fail safely" | motion="timeline draws across two working days; seven milestones pop with clock times" | beats=0.5;1.1;1.7;2.3;2.9;3.5;4.1 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
Level one routes it. Level two measures it. The service owner contains it. Level three finds the cause and the exact extent. Then the correction, and a load redesigned so it fails safely.

## 1. Level one: route, don't fix

[[CW chapter_wipe | id=S05 | chapter=1 | text="Level one: route, don't fix" | hold=0.6 | sfx=whoosh | motion="0.6 s pin-drop wipe; chapter bar updates" | family=drawn]]
[[PH photo | id=S06 | text="140 historic properties" | tag="Synthetic example" | photo="Full-bleed: surveyor's tablet resting on an old stone windowsill, no screen content readable" | kw="tablet stone windowsill; surveyor tablet old building" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 107%" | beats=1.0;5.0 | family=photo | query="tablet stone windowsill" | fallback="drawn v3 line illustration of the same subject (surveyor's tablet resting on an old stone windowsill, no screen content readable), slow parallax; caption: 140 historic properties"]]
**ADA:** Our synthetic setting is a heritage trust that looks after a hundred and forty historic properties, on IBM Maximo seven point six point one with SQL SERVER.
[[T04 architecture | id=S07 | text="The nightly load" | nodes="Condition survey system; 02:00 load (integration user); Maximo assets; Locations; Preventive maintenance" | motion="data flows left to right; condition scores, attributes and the occasional location change travel as coloured tokens" | beats=1.0;2.0;3.0;4.0;5.0 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
Every night at two, a load brings in asset updates from a separate condition survey system: condition scores, attributes, and sometimes a new location, when a surveyor finds an asset somewhere the register doesn't expect.
[[PH photo | id=S07a | text="Work goes where the register says" | photo="Full-bleed: maintenance van on a narrow country lane between stone walls, no logos or plates" | kw="van country lane stone walls; maintenance vehicle rural road" | src="Pexels or Pixabay" | motion="slow pan following the lane" | beats=1.0;5.0 | family=photo | query="van country lane stone walls" | fallback="drawn v3 line illustration of the same subject (maintenance van on a narrow country lane between stone walls, no logos or plates), slow parallax; caption: Work goes where the register says"]]
Location matters here more than anywhere. Preventive maintenance creates work against each asset's current location, and engineers drive to wherever the register says. At a heritage property that can be an hour down a country lane.
[[T08 metric | id=S08 | text="The ticket" | motion="ticket card: priority P4; 5 assets; workaround: yes; logged 09:10" | beats=1.0;2.5;4.0 | sfx=tick | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
At ten past nine, a planner logs a P4: five assets showing in the wrong property. There's a workaround, and they'll happily fix them by hand.
[[T12 code | id=S09 | text="Record history (mock-up)" | lang=text | label="Mock-up" | motion="history panel for each of the five assets; the 'changed by' column highlights the same user five times" | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
Level one opens each record's history. All five were changed by the same overnight load, under the integration user.
[[KT kinetic | id=S10 | text="Who, or what, changed it?" | motion="a person icon and a gear icon; the gear lights" | sfx=tick | family=drawn]]
That's the question that matters: who, or what, made the change?
[[T13 checklist | id=S11 | text="Route with what level two needs" | items="Asset numbers; Change time; Process name: nightly survey load; Knowledge-base rule cited" | motion="items tick; the ticket slides up one rung" | sfx=tick | beats=1.0;2.5;4.0;5.5 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
The knowledge base has a clear rule: location changes made by an automated process go to level two. So level one routes it, with the asset numbers, the change time, the process name, and a link to the rule it followed.
[[T15 challenger | id=S12 | who=CHALLENGER | text="Five records. Wouldn't a hand fix be quicker?" | motion="question card from the right; music dips" | family=drawn]]
**CHALLENGER:** It's only five records. Wouldn't fixing them by hand have been quicker?
[[T03 pip | id=S13 | pip=Ada | main="split timeline: 'hand fix' path closes the ticket at 09:20, then the load runs again at 02:00 with a red pulse" | text="Quicker today. Worse tonight." | motion="Ada PiP lower right" | beats=1.0;5.0;9.0 | family=drawn]]
**ADA:** Quicker today. But the ticket would have closed as resolved, and the load would have run again that night. When a person makes a wrong change, five is five. When a process does, five is a sample. And a hand fix destroys evidence too: the history then shows two changes, and the pattern gets harder to see.

## 2. Level two: scale and priority

[[CW chapter_wipe | id=S14 | chapter=2 | text="Level two: scale and priority" | hold=0.6 | sfx=whoosh | motion="0.6 s pin-drop wipe; chapter bar updates" | family=drawn]]
[[T09 chart | id=S15 | text="Filter, then compare" | motion="bar for 'assets changed by the integration user last night whose location moved' grows past 5, 50, 500 and settles near 600" | beats=1.0;2.5;4.0 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
**ADA:** Level two confirms the change came from the integration user, then filters the asset list in the application: assets that user changed in last night's load window. It compares their locations with the last asset export. About six hundred had moved, across thirty-eight properties. No database access needed.
[[T05 migration_path | id=S16 | text="Downstream already" | steps="Asset location wrong; PM generates next week's work; Work orders point at the wrong property" | motion="the wrong location flows into a PM gear, which prints work-order cards with the wrong property" | beats=1.0;3.0;5.0 | family=drawn]]
Then level two looks downstream. Preventive maintenance had already generated next week's work orders against the wrong properties.
[[T07 comparison | id=S17 | text="P4 at 09:10. P2 at 11:30." | left="P4: 5 assets, workaround" | right="P2: systematic, ~600 assets, future work affected, runs again tonight" | motion="priority chip flips from P4 to P2; the reason types underneath" | beats=1.0;4.0;8.0 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
So the priority goes up to P2, with the reason on the ticket: a systematic location change by the nightly load, about six hundred assets, future work orders affected, and the load runs again tonight.
[[KT kinetic | id=S18 | text="Change it. Write why." | motion="P4 chip flips to P2; a pen writes 'reason'" | sfx=tick | family=drawn]]
Changing a priority isn't a triage failure. Changing it silently is.

## 3. Contain before you fix

[[CW chapter_wipe | id=S19 | chapter=3 | text="Contain before you fix" | hold=0.6 | sfx=whoosh | motion="0.6 s pin-drop wipe; chapter bar updates" | family=drawn]]
[[T10 risk_heatmap | id=S19b | text="Three questions decide it" | rows="Runs again before a fix?; Damage grows each run?; Anything urgent needs tonight's data?" | motion="three questions land on a grid; answers stamp: yes, yes, no; the 'pause' cell lights" | beats=1.0;3.0;5.0;7.0 | family=drawn]]
**ADA:** Should level two have stopped the load straight away? Pausing an interface has its own cost, so the service owner decides, on level two's recommendation. Three questions settle it. Will the load run again before a fix is ready? Is the damage growing with each run? Does anything urgent depend on tonight's data? Yes, yes and no. So the load was paused at quarter past twelve, and the decision log got one line: time, decision, decider, reason, and when it will be reviewed.
[[PH photo | id=S20a | text="Safe mode beats full stop" | photo="Full-bleed: old brass valve wheel on a pipe in a historic boiler room, soft light" | kw="brass valve wheel pipe; old boiler room valve" | src="Pexels or Pixabay" | motion="slow push-in; the wheel turns a quarter" | beats=1.0;5.0 | family=photo | query="brass valve wheel pipe" | fallback="drawn v3 line illustration of the same subject (old brass valve wheel on a pipe in a historic boiler room, soft light), slow parallax; caption: Safe mode beats full stop"]]
If a load can run in a safe mode, say condition scores only with no location changes, prefer that to a full pause, and agree how the backlog will be replayed in order.
[[T15 challenger | id=S20b | who=CHALLENGER | text="Who has the authority to pause it?" | motion="card slides up from the bottom" | family=drawn]]
**CHALLENGER:** Who actually has the authority to pause an interface?
[[T02 presenter | id=S20c | slot=[ADA ON SCREEN] | layout=full frame; a decision-log card beside Ada: '12:15, pause, service owner, reason' | text="Support recommends. The owner decides." | motion="slow push-in" | beats=1.0;5.0 | family=drawn]]
**ADA:** The service owner, every time. Support recommends, the owner decides, and the decision log records why. That pause is what kept this to two working days. Every extra night would have added more.

## 4. Level three: the partial match

[[CW chapter_wipe | id=S21 | chapter=4 | text="Level three: the partial match" | hold=0.6 | sfx=whoosh | motion="0.6 s pin-drop wipe; chapter bar updates" | family=drawn]]
[[T07 comparison | id=S22 | text="B07 became B7" | left="Before: survey code B07" | right="After: survey code B7" | motion="the zero slides out of the code; the search box reads B7; property B70 lights up first and takes the asset" | beats=1.0;3.5;6.0 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
**ADA:** Level three finds the root cause. The survey system had changed its property reference format, dropping a leading zero. A synthetic code like B07 became B7.
[[T12 code | id=S23 | text="Fragile vs robust match (illustrative)" | lang=sql | label="Illustrative, read-only" | motion="left: LIKE '%' + ref + '%' highlights red and B7 finds B70 to B79 but never B07, first one wins; right: exact match on normalised codes within the site finds B07 only, and an unknown code returns no row and goes to an exception file" | beats=1.0;4.0;8.0 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
The load matched property references with a partial match. B7 now matched B70, a different property whose code contains the same characters, and the first match won. Records that matched nothing were skipped without a word.
[[T11 pitfall | id=S24 | text="'Contains' and 'first one wins'" | fix="Exact match on a normalised code, within the site; no match goes to an exception file" | motion="card shakes, flips to the fix" | beats=1.0;5.0 | family=drawn]]
The robust version accepts only an exact match on a normalised code, within the right site.
[[PH photo | id=P01 | text="Exception file, reviewed" | photo="Full-bleed real photo: paper documents in office inbox tray; no identifiable faces, no logos" | kw="paper documents in office inbox tray" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 107%" | beats=1.0;4.0 | family=photo | query="paper documents in office inbox tray" | fallback="drawn: an exception folder catching unmatched records"]]
Normalise both sides, and B7 and B07 are the same property. A change normalisation can't absorb produces no match at all, and the record goes to an exception file for someone to review.
[[T15 challenger | id=S25 | who=CHALLENGER | text="Why write a partial match at all?" | motion="question card from the left; music dips" | family=drawn]]
**CHALLENGER:** Why would anyone write a partial match in the first place?
[[T03 pip | id=S26 | pip=Ada | main="day-one codes almost lining up; someone types LIKE; years of quiet success; then the missing zero" | text="It worked, until the source changed" | motion="Ada PiP lower right" | beats=1.0;5.0 | family=drawn]]
**ADA:** Usually for convenience, because the codes didn't quite line up on day one. It works perfectly, until the source changes its format.
[[PH photo | id=P02 | text="Test data used the old codes" | photo="Full-bleed real photo: surveyor hands measuring old stone wall; no identifiable faces, no logos" | kw="surveyor hands measuring old stone wall" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 107%" | beats=1.0;4.0 | family=photo | query="surveyor hands measuring old stone wall" | fallback="drawn: test sheet with B07, live sheet with B7"]]
And testing didn't catch it, because the test data still used the old codes.
[[KT kinetic | id=S27 | text="The load guessed instead of stopping." | motion="a question mark sits where a stop sign should be" | sfx=tick | family=drawn]]
The missing zero didn't cause this. It exposed a load that guessed instead of stopping.

## 5. Measuring the exact extent

[[CW chapter_wipe | id=S28 | chapter=5 | text="Measuring the exact extent" | hold=0.6 | sfx=whoosh | motion="0.6 s pin-drop wipe; chapter bar updates" | family=drawn]]
[[T04 architecture | id=S29 | text="Two independent sources" | nodes="Electronic audit: A_ASSET; Last night's backup, restored to a copy; Read-only join; Extent list" | motion="two sources draw in from left and right; a join node pulses; the extent list prints" | beats=1.0;2.5;4.0;5.5 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
**ADA:** Measuring the extent exactly is what turns a correction from guesswork into a controlled change. Level three used two independent sources.
[[+ step=2 | text="Source 1: electronic audit"]]
First, audit records. The trust had switched on Maximo's electronic audit for the asset location, so each change was written to an audit table with the user and the time. Bruno Portaluri's Maximo blog has a clear walk-through of setting this up.
[[+ step=3 | text="A_ASSET: user and time of every change"]]
[[+ step=4 | text="Source 2: the previous night's backup, on a copy"]]
Second, the previous night's backup, restored to a non-production copy, which shows every asset's location before the load. Join the two, read-only, and you get the exact list: asset, old location, new location, and time of change. A second read-only query finds the planned work orders that inherited a wrong location. Both run on the copy, and both are cross-checked against the planners' own list. Don't rely on the asset move history alone: whether a direct location update writes it depends on how the change was made and on your release. Audit records are the safer independent source.
[[PH photo | id=S29b | text="Yesterday, restored" | photo="Full-bleed: rows of labelled archive boxes on metal shelving, soft light" | kw="archive boxes shelves; records storage boxes" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 107%" | beats=1.0;4.0 | family=photo | query="archive boxes shelves" | fallback="drawn v3 line illustration of the same subject (rows of labelled archive boxes on metal shelving, soft light), slow parallax; caption: Yesterday, restored"]]
The backup matters because audit only shows what changed. The restored copy shows what was true before, independently.
[[T08 metric | id=S30 | text="The extent" | tag="Synthetic example" | motion="counters tick: updated 1,940; moved 612; properties losing assets 21; gaining 17; future work orders 147; started 0" | beats=1.0;2.0;3.0;4.0;5.0;6.0 | sfx=tick | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
The load updated nineteen hundred and forty assets that night, and six hundred and twelve had their location changed. Twenty-one properties lost assets, seventeen wrongly gained them, and a hundred and forty-seven future work orders pointed at the wrong place. None had started.
[[T05 migration_path | id=S31 | text="The map lights up" | steps="21 properties lose assets; 17 properties gain them; 612 arrows between them; 147 work orders follow the arrows" | motion="estate map: 38 pins light up, red for losing and amber for gaining; arrows draw between pins; work-order icons slide along them" | beats=1.0;3.0;5.0;7.0 | family=drawn]]
Thirty-eight properties in all. And here's the step people skip.
[[KT kinetic | id=S32 | text="Were any of the moves real?" | motion="a magnifier hovers over the arrows; all turn grey: 'none real'" | sfx=tick | family=drawn]]
Before reversing anything, level three asked the survey team whether any moves were real.
[[T13 checklist | id=S33 | text="Confirm with the data owner" | items="612 moves reviewed by the survey team; 0 confirmed genuine; If any were: leave them alone" | motion="items tick; a 'confirmed by data owner' stamp lands" | sfx=tick | beats=1.0;3.0;5.0 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
None were. If some had been, they would have been left exactly where they were. Putting a real move back is corruption too.

## 6. Correct, reconcile, communicate

[[CW chapter_wipe | id=S34 | chapter=6 | text="Correct, reconcile, communicate" | hold=0.6 | sfx=whoosh | motion="0.6 s pin-drop wipe; chapter bar updates" | family=drawn]]
[[T14 timeline | id=S35 | text="The order matters" | steps="Load paused; Correction built from audit and backup; Tested on a copy; Affected rows exported; Approved and applied; 147 work orders cancelled and regenerated; Counts reconciled" | motion="timeline draws; seven milestones tick in order" | beats=1.0;2.0;3.0;4.0;5.0;6.0;7.0 | family=drawn]]
**ADA:** Now the fix, in order. The load was already paused. The correction was built from the audit trail and the backup, tested on a copy, and checked against the extent list. The affected rows were exported, the change was approved and applied, and the hundred and forty-seven work orders were cancelled with a recorded reason and regenerated against the right properties. Cancelling with a reason, rather than quietly editing, keeps the trail honest: anyone looking later can see what happened and why.
[[T15 challenger | id=S36 | who=CHALLENGER | text="So they ran an UPDATE on the database?" | motion="card slides in from the right" | family=drawn]]
**CHALLENGER:** So they just ran an update statement on the database?
[[T07 comparison | id=S37 | text="Application route by default" | left="Inbound integration or MxLoader: business rules, history, related data" | right="Direct UPDATE: only if unavoidable, vendor guidance, every related table" | motion="left side glows green; right side gets an amber 'exception' badge" | beats=1.0;4.0;8.0 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
**ADA:** No. For a few hundred assets, the safer default is the application route: re-send the correct locations through a supported mechanism, such as an inbound integration or MxLoader, the tool by Bruno Portaluri. The application applies its business rules and keeps related data and history consistent. The database was used only to build the list and to prove the result.
[[T09 chart | id=S38 | text="Reconciled: 140 of 140" | motion="per-property bars: backup count vs after-fix count; all pairs match; a counter reaches 140/140 in green" | beats=1.0;3.0;5.0 | family=drawn]]
Then asset counts per property were reconciled against the backup, and all hundred and forty matched.
[[PH photo | id=S39 | text="Four sentences to planners" | photo="Full-bleed: planner's desk with a printed weekly schedule and a mug, hands only" | kw="desk weekly schedule print; planner desk paper" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%" | beats=1.0;5.0;9.0 | family=photo | query="desk weekly schedule print" | fallback="drawn v3 line illustration of the same subject (planner's desk with a printed weekly schedule and a mug, hands only), slow parallax; caption: Four sentences to planners"]]
Communication ran alongside. Planners got four sentences the same afternoon: which properties were affected, don't issue next week's planned work for them until it's regenerated, reactive work is unaffected, and confirmation follows by six tomorrow. From first report to corrected data took two working days. Day one: routing, scale, containment and cause. Day two: extent, correction and reconciliation. And no maintenance was done in the wrong place.
[[T13 checklist | id=S39b | text="The correction package" | items="Description and the 612-row list; Survey team's confirmation; Method and load file; Test evidence from the copy; Export before the change; Approvals; Reconciliation and 20 spot checks" | motion="seven documents stack into a change record; it seals" | sfx=tick | beats=1.0;2.0;3.0;4.0;5.0;6.0;7.0 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
Everything went into one correction package on the change record: the description and the six-hundred-and-twelve-row list, the survey team's confirmation, the method and the load file, test evidence from the copy, the export taken before the change, the approvals, and the reconciliation, with twenty assets spot-checked in the application.

## 7. Loads that fail safely

[[CW chapter_wipe | id=S40 | chapter=7 | text="Loads that fail safely" | hold=0.6 | sfx=whoosh | motion="0.6 s pin-drop wipe; chapter bar updates" | family=drawn]]
[[T04 architecture | id=S41 | text="Five whys: the process, not the data" | nodes="Wrong locations; Partial match; Never reviewed after Go-Live; No volume threshold, no exception route; No agreement to announce format changes" | motion="five boxes drop in a chain; the last three glow as root causes" | beats=1.0;2.0;3.0;4.0;5.0 | family=drawn]]
**ADA:** The five whys put the root cause in the process, not the data. The partial match was never reviewed after Go-Live. The load had no volume threshold and no exception route. And nobody had agreed with the survey system's owner to announce format changes. That's now a written agreement: format changes are announced, with sample files, before they go live.
[[T06 matrix | id=S42 | text="Fails dangerously vs fails safely" | cols="Dangerous; Safe" | rows="Matching; Unmatched records; Volume; Field scope; Identity" | motion="grid builds row by row; the 'Safe' column ticks green" | beats=1.0;2.0;3.0;4.0;5.0 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
A load that meets something unexpected should stop or set it aside, not guess. Exact matching on a normalised key, scoped by site. Unmatched records to an exception file that someone reviews. The load changes only the fields it owns, with audit on each of them. And every interface gets its own integration user, so history shows exactly which process made a change.
[[KT kinetic | id=S43 | text="More than 20 moves? Stop." | motion="a counter hits 21; a stop sign slams down" | sfx=tick | family=drawn]]
One rule would have made this a non-event.
[[T09 chart | id=S43b | text="A volume threshold" | motion="bar chart of location changes per nightly run for 60 nights: all under 8; then one bar shoots to 612 through a red line at 20" | beats=1.0;3.0;5.0 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
More than twenty location changes in one run? Stop and alert. On a normal night this load moved fewer than ten.
[[T03 pip | id=S44 | pip=Ada | main="02:00: the load stops at move 21; 07:30: an analyst reads the alert with a coffee" | text="Stopped at 02:00. Read over coffee." | motion="Ada PiP lower left" | beats=1.0;5.0 | family=drawn]]
**ADA:** The load would have stopped at two in the morning, and someone would have looked at it over coffee. Level three's five-line root cause note went into the knowledge base: symptom, cause, extent, fix, and recommendations with owners. The next analyst who sees an odd location change will find it in seconds.
[[T08 metric | id=S45 | text="Three months later" | tag="Synthetic example" | motion="counters: format change announced: yes; tested: yes; incidents: 0" | beats=1.0;2.5;4.0 | sfx=tick | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
Three months later, the survey system changed format again. This time it was announced, tested, and absorbed with no incident at all.
[[PH photo | id=S45b | text="Same pattern, any platform" | photo="Full-bleed: fleet of parked service vehicles at dusk, plates and logos not visible" | kw="parked vans dusk; fleet vehicles depot evening" | src="Pexels or Pixabay" | motion="slow push-in" | beats=1.0;5.0;9.0 | family=photo | query="parked vans dusk" | fallback="drawn v3 line illustration of the same subject (fleet of parked service vehicles at dusk, plates and logos not visible), slow parallax; caption: Same pattern, any platform"]]
The pattern turns up everywhere. A telematics feed that quietly switches from miles to metres and fires usage-based maintenance early. An HR sync that loses the employee number, matches on name and date of birth, and merges people, which makes it a personal data incident as well. Every one of them starts as a small, odd-looking ticket.

## 8. Close

[[CW chapter_wipe | id=S46 | chapter=8 | text="Close" | hold=0.6 | sfx=whoosh | motion="0.6 s pin-drop wipe; chapter bar updates" | family=drawn]]
[[T02 presenter | id=S47 | slot=[ADA ON SCREEN] | layout=full frame; recap cards beside Ada | text="Key takeaways" | motion="four recap cards stack: Who or what changed it?; Re-prioritise with a reason; Pause, measure, confirm; Correct via the application, then redesign the load" | beats=1.0;3.5;6.0;8.5 | family=drawn]]
**ADA:** So: five wrong records is a symptom. Ask who or what made the change, and route it if it wasn't a person. Re-prioritise as the impact becomes clear, and write the reason down. Pause what's still causing damage. Measure the extent from audit and a backup, read-only, and confirm real changes with the data owner. Correct through the application, reconcile, then redesign the load so it stops and asks.
[[T14 timeline | id=S48 | text="Why this matters more on 7.6.1.x" | steps="Base support ended 30 Sep 2025; Extended year ended Sep 2026; Sustained: no new fixes, your team is level three" | motion="three milestones pop; the last one glows" | beats=1.0;3.0;5.0;8.0;11.0 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
On Maximo seven point six point one, it matters even more. IBM's base support ended in September twenty twenty-five, and the paid extension year ended in September twenty twenty-six. Sustained support brings no new fixes, so your own team is the last line. The same pattern applies on Maximo Application Suite and MRI Evolution, and on SQL SERVER, ORACLE or DB2. One thing to try this week: list every automated load that can change a location, and check that each one has a threshold and an exception file.
[[KT kinetic | id=S49 | text="Next: six weeks, week by week." | motion="six calendar tiles flip in a row" | sfx=tick | family=drawn]]
Next: a six-week hypercare plan, week by week.
[[EC end_card | id=S99 | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | pointers="Article on scaitechs.com; Playlist: Support and Hypercare" | disclaimer="General information only, not professional advice. Never correct production data without testing, a backup and approval. All examples are synthetic. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice." | ai_notice="Ada is an AI-generated presenter. The voice is synthetic." | affiliation="SCAITECHS is independent and not affiliated with IBM or MRI Software." | motion="end card elements slide in staggered; music rises after the last word" | family=drawn]]
**NARRATION:** Thanks for watching. Ada and her voice are AI-generated, and every example is synthetic. SCAITECHS is independent and not affiliated with IBM or MRI Software.

---

## Data payloads (YAML, keyed by scene id)

```yaml
data:
  S08:
    counters:
      - {label: "Priority", value: "P4"}
      - {label: "Assets reported", value: 5}
      - {label: "Logged", value: "09:10"}
  S09:   # mock history, illustrative
    code: |
      Asset 300412  LOCATION  B07-GF-PLANT -> B70-1F-STORE  changed by INTEG_SURVEY  02:07
      Asset 300415  LOCATION  B07-GF-PLANT -> B70-1F-STORE  changed by INTEG_SURVEY  02:07
      ... (3 more, same user, same window)
  S15:
    series: [{name: "Assets changed by integration user, last load window, location changed", value: 600}]
  S19b:
    rows:
      - ["Runs again before a fix is ready?", "Yes"]
      - ["Damage grows with each run?", "Yes"]
      - ["Anything urgent needs tonight's data?", "No"]
    decision: "Pause (service owner, 12:15)"
  S23:   # illustrative fragile vs robust match
    code: |
      -- fragile: partial match, first one wins
      SELECT TOP 1 l.location FROM locations l
      WHERE  l.location LIKE '%' + @survey_ref + '%';
      -- robust: exact match on a normalised code, within the site; no row -> exception file
      SELECT l.location FROM locations l
      WHERE  l.siteid = @siteid
        AND  l.propcode_norm = UPPER(LTRIM(RTRIM(@survey_ref_norm)));
  S30:
    counters:
      - {label: "Assets updated", value: 1940}
      - {label: "Location changed", value: 612}
      - {label: "Properties losing assets", value: 21}
      - {label: "Properties gaining assets", value: 17}
      - {label: "Future work orders affected", value: 147}
      - {label: "Started", value: 0}
  S38:
    counters: [{label: "Properties reconciled", value: "140 / 140", colour: green}]
  S42:
    columns: ["Dangerous", "Safe"]
    rows:
      - ["Matching", "Partial, first one wins", "Exact on normalised key, within site"]
      - ["Unmatched records", "Skipped or nearest match", "Exception file, reviewed"]
      - ["Volume", "No limit", "Threshold stops the run and alerts"]
      - ["Field scope", "Any field", "Only the fields it owns, audited"]
      - ["Identity", "Shared generic user", "One integration user per interface"]
  S43b:   # synthetic: location changes per nightly run
    series: [{name: "Location changes per run", values: [3, 5, 2, 7, 4, 6, 1, 3, 612]}]
    threshold: 20
  S39b:
    items: ["Description and 612-row list", "Survey team confirmation", "Method and load file", "Test evidence (copy)", "Export before change", "Service owner and data owner approvals", "Reconciliation, 20 spot checks"]
  S45:
    counters:
      - {label: "Format change announced", value: "yes"}
      - {label: "Tested before go-live", value: "yes"}
      - {label: "Incidents", value: 0}
```
