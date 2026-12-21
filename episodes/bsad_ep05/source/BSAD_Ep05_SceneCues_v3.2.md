---
clearance: public
title: BSAD_Ep05 scene-cue script v3.2 (Visual Standard v3)
source: BSAD_Ep05_Script_v2.2.md (new version, Drive id in INDEX_PeerReview_Ada_SUP_BSAD_NT_v1.0.md), narration identical to that script word for word
standard: SCAITECHS Video Visual Standard v3.0 (Google Doc 1BIXWjKjfh6n6vQV9igEocVCNI_J-6vxtkxPTyZ2a8DI)
job: J09, 20 Dec 2026; v3.1 upgrade 21 Dec 2026 (day-run worker D5)
upgrade: "v3.1 replaces every scene marked Derived from narration with a concrete visual (diagram, comparison, payload table, code or config window, timeline, checklist) built only from facts in the source script; upgraded scenes carry upgraded_v3.1=yes. Narration unchanged word for word. v3.0 is kept unchanged."
method: "Automated cue pre-pass (Claude, rule-based on the catalogue trigger column, Standard 3.2 'auto-cueing'), validated by j09_validate.py. Stored as a new version; the source script is not changed. The Gemini visual rubric and Claude frame check still apply before render."
version: v3.2
supersedes: BSAD_Ep05_SceneCues_v3.1.md | 1WhPgLLIuw_cqTNbX3tQebX8BNM5gdHWf
date: 2026-12-21
changes_p2: "narration aligned word for word with the new script version | spoken episode number removed (episode five) - house rule, no episode numbers in public content | Go-Live capitalised where used as a noun | est timings re-stamped; j09_validate.py presenter Ada 27/27 PASS"
---

# Keeping Asset Data Accurate Through Migrations and Business as Usual in IBM Maximo, Maximo Application Suite and MRI Evolution

**Episode:** BSAD_Ep05. **Source format:** R01 (paragraph narration, one SCREEN per chapter with word-for-word anchors).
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

## 1. Two ways data goes wrong

[[T01 hook_burst | id=S01 | text="Two ways data goes wrong" | beats=0.8;1.6;2.4;3.2;4.0 | sfx=whoosh | broll="Full-bleed B-roll: railway tracks at dusk, no logos" | kw="railway tracks at dusk; bus depot" | src="Pexels or Pixabay video" | motion="full-bleed B-roll with Ken Burns from frame 1; kinetic headline punches in word by word; icon pop" | est="0:00.0-0:02.5 (2 s)"]]

**NARRATION:** I'm Ada, an AI-generated presenter,
[[TS title_slide | id=S02 | text="Keeping Asset Data Accurate Through Migrations and Business as Usual in IBM Maximo, Maximo Application Suite and MRI Evolution" | brief="House-style title slide (made by the factory): series banner, episode title, SCAITECHS logo" | beats=1.2;2.4 | motion="house-style title slide; elements slide in staggered 0.1 s" | est="0:02.5-0:04.1 (2 s)"]]
and you are watching
[[KT kinetic | id=S03 | text="Building Safety and Asset Data" | beats=1.0 | motion="words punch in and stack; area-colour underline sweep" | est="0:04.1-0:06.2 (2 s)"]]
Building Safety and Asset Data.
[[CW chapter_wipe | id=S04 | text="Chapter 1 - Two ways data goes wrong" | chapter=1 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="0:06.2-0:06.8 (1 s)"]]
[[T02 presenter | id=S05 | text="Asset registers rarely fail in one..." | slot=[ADA ON SCREEN] | layout=split with photo | lower_third="Ada, AI presenter, SCAITECHS Academy + AI-presenter label (4 s)" | photo="Right half: plant room pipes, valves and gauges, slow pan" | kw="plant room pipes and valves; HVAC plant room" | src="Pexels, Pixabay or Unsplash" | keywords="They fail in two quite different..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="0:06.8-0:16.7 (10 s)"]]
Asset registers rarely fail in one dramatic moment.
[[+ step=2]]
They fail in two quite different ways,
[[+ step=3]]
and most organisations only guard against one of them.

[[T12 code | id=S06 | text="Sudden versus slow" | brief="code2 screen, heading 'Sudden versus slow': Sudden: Migration, upgrade or mobilisation in a weekend; Slow: Replacements and removals never recorded; Missing piece: An owner and a routine afterwards" | items="Sudden: Migration, upgrade or mobilisation in a weekend; Slow: Replacements and removals never recorded; Missing piece: An owner and a routine afterwards" | illustrative=true | motion="editor-style panel slides in; code types in; key lines highlight in sequence" | est="0:16.7-0:50.2 (34 s)"]]

**NARRATION:** The first way is sudden.
[[+ step=2]]
A migration, an upgrade or a contract mobilisation moves
[[+ step=3]]
thousands of records in a weekend,
[[+ step=4]]
and the errors arrive all at once:
[[+ step=5]]
duplicates, orphans and lost history.
[[+ step=6 | text="Slow"]]
The second way is slow.
An engineer replaces a pump and the register is not updated.
[[+ step=7]]
A unit is removed and nobody closes the record.
[[+ step=8]]
Year by year, the register drifts away from the building it describes,
[[+ step=9]]
and nobody notices until a survey or an incident exposes it.

[[PH photo | id=S07 | text="Two ways data goes wrong" | photo="Full-bleed: empty hospital corridor, soft light, no people, no signage" | kw="empty hospital corridor; hospital plant room" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="0:50.2-1:10.5 (20 s)"]]

**NARRATION:** Migrations get a project team and a cutover checklist, but often nobody is left to look after the data afterwards.
[[+ step=2]]
Business as usual teams can be diligent, but when a migration arrives with a fixed date,
[[+ step=3]]
the data work gets squeezed into the last few weeks before Go-Live.

[[T15 challenger | id=S08 | text="So which of the two problems should we fix first?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="1:10.5-1:15.0 (5 s)"]]

**[FRENCH CHALLENGER]:** So which of the two problems should we fix first?

[[T03 pip | id=S09 | text="Fix both of them, with the same..." | main="answer keywords build beside the presenter" | keywords="The checks that prove a migration..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="1:15.0-1:28.7 (14 s)"]]

**NARRATION:** Fix both of them, with the same tools, and that is the point of this episode.
[[+ step=2]]
The checks that prove a migration are the same checks that keep the register honest afterwards.

---

## 2. Why it matters now

[[CW chapter_wipe | id=S10 | text="Chapter 2 - Why it matters now" | chapter=2 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="1:28.7-1:29.3 (1 s)"]]

[[T04 architecture | id=S11 | text="As at December 2026, England" | brief="cards screen, heading 'As at December 2026, England': Golden thread: Keep and share specified information digitally; Scope: 18 m or 7 storeys, two or more homes; Regulator: Standalone since 27 January 2026; Risk: Migration can silently break the thread" | items="Golden thread: Keep and share specified information digitally; Scope: 18 m or 7 storeys, two or more homes; Regulator: Standalone since 27 January 2026; Risk: Migration can silently break the thread" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="1:29.3-2:02.8 (34 s)"]]

**NARRATION:** In England, building safety reform has raised the stakes.
[[+ step=2]]
Under the Building Safety Act twenty twenty-two and its regulations, the people responsible for a higher-risk building must
[[+ step=3 | text="Golden thread"]]
keep and share specified information about it, and that information is the golden thread.
[[+ step=4]]
Government guidance describes a higher-risk building in occupation as at least eighteen metres high, or
[[+ step=5 | text="Scope"]]
at least seven storeys, with at least two residential units.
[[+ step=6]]
During design and construction, hospitals and care homes of that height are included too.

[[PH photo | id=S12 | text="Why it matters now" | photo="Full-bleed: clipboard with a blank inspection checklist on a plant-room surface" | kw="clipboard inspection checklist; building inspection" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="2:02.8-2:25.5 (23 s)"]]

**NARRATION:** The guidance says the information must be digital, secure, available when needed,
[[+ step=2]]
usable, a single source of truth, accessible in plain English,
and compliant with data protection law.
[[+ step=3]]
And since the twenty-seventh of January twenty twenty-six, the Building Safety Regulator has been a standalone body,
[[+ step=4]]
no longer part of the Health and Safety Executive.

[[T15 challenger | id=S13 | text="But the golden thread doesn't cover all our buildings, does it?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="2:25.5-2:30.5 (5 s)"]]

**[SPANISH CHALLENGER]:** But the golden thread doesn't cover all our buildings, does it?

[[T03 pip | id=S14 | text="That is correct, because it is a..." | main="answer keywords build beside the presenter" | keywords="But the evidence that a fire...; Lose that history in a migration...; Always confirm your own duties with..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="2:30.5-2:54.0 (24 s)"]]

**NARRATION:** That is correct, because it is a legal duty for in-scope buildings only.
[[+ step=2]]
But the evidence that a fire door or a damper was inspected usually lives in your CAFM
[[+ step=3]]
or EAM system.
Lose that history in a migration, and you can break the thread without noticing.
[[+ step=4]]
Always confirm your own duties with your compliance lead.

---

## 3. Data is a workstream

[[CW chapter_wipe | id=S15 | text="Chapter 3 - Data is a workstream" | chapter=3 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="2:54.0-2:54.6 (1 s)"]]

[[PH photo | id=S16 | text="Data is a workstream" | photo="Full-bleed: laptop with a generic spreadsheet on screen, shallow focus" | kw="spreadsheet on laptop screen; data centre aisle" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="2:54.6-3:26.9 (32 s)"]]

**NARRATION:** The most common mistake is to treat data as something you load at the end.
[[+ step=2]]
Data is its own workstream, with design, build, test and acceptance stages, just like the software.
[[+ step=3]]
It needs a lead, a plan and a place on the risk register from the first week of the project.
[[+ step=4]]
The stages are easy to list: profile the source, agree the standard,
[[+ step=5]]
decide on history, cleanse, load, accept, and then a period of hypercare after Go-Live.

[[T14 timeline | id=S17 | text="A workstream, not a task" | brief="flow screen, heading 'A workstream, not a task': Stages: Profile, standard, history, cleanse, load, accept, hypercare; Data owner: Accountable for the standard; Compliance lead: Signs off history and safety-critical acceptance; Technical team: Builds and loads; does not define good" | items="Stages: Profile, standard, history, cleanse, load, accept, hypercare; Data owner: Accountable for the standard; Compliance lead: Signs off history and safety-critical acceptance; Technical team: Builds and loads; does not define good" | motion="line draws (linear); milestones pop as named; now marker slides" | hold=1.5 | est="3:26.9-3:58.6 (32 s)"]]

**NARRATION:** Be clear about who decides.
The future data owner is
[[+ step=2 | text="Data owner"]]
accountable for the data standard.
The compliance lead
[[+ step=3 | text="Compliance lead"]]
signs off history decisions and acceptance for safety-critical assets.
The technical team builds and loads the data, but it
[[+ step=4 | text="Technical team"]]
does not decide what good looks like.
Site teams provide the knowledge of what is actually installed.
[[+ step=5]]
Writing those roles into a simple responsibility grid at the start saves weeks of argument at the end.

---

## 4. Profile before you map

[[CW chapter_wipe | id=S18 | text="Chapter 4 - Profile before you map" | chapter=4 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="3:58.6-3:59.2 (1 s)"]]

[[PH photo | id=S19 | text="Profile before you map" | photo="Full-bleed: maintenance technician using a tablet beside plant equipment, face not shown" | kw="engineer with tablet; maintenance technician tablet" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="3:59.2-4:32.7 (34 s)"]]

**NARRATION:** Before you write a single mapping rule, profile the source.
Count records by status, site and class.
[[+ step=2]]
Measure how many mandatory fields are actually filled.
[[+ step=3]]
Look for duplicates, and for orphans, such as assets with no location and work orders with no asset.
[[+ step=4]]
Compare the value lists actually in use with the ones that should be in use.
[[+ step=5]]
And check for planned maintenance with no last-done date, because those records will generate the wrong first visit in the
[[+ step=6]]
new system.

[[T04 architecture | id=S20 | text="Synthetic profile result" | brief="window screen, heading 'Synthetic profile result': Volume: 38,600 assets in scope; Duplicates: Nearly 3,000 probable, for review; Orphans: 1,400 with no valid location; Rule: Profile a staging copy only" | items="Volume: 38,600 assets in scope; Duplicates: Nearly 3,000 probable, for review; Orphans: 1,400 with no valid location; Rule: Profile a staging copy only" | pip=Ada | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="4:32.7-4:60.0 (27 s)"]]

**NARRATION:** Profiling takes days, not weeks, and it changes the conversation.
[[+ step=2]]
Instead of saying we will migrate the asset register, you can say that there are
[[+ step=3 | text="Volume"]]
thirty-eight thousand six hundred assets,
[[+ step=4 | text="Duplicates"]]
nearly three thousand probable duplicates,
[[+ step=5 | text="Orphans"]]
fourteen hundred with no valid location, and six thousand two hundred unclassified,
[[+ step=6]]
and then explain what you propose to do with each group.
[[+ step=7 | text="Rule"]]
Always profile a staging copy, never production.

[[T15 challenger | id=S21 | text="And the duplicates, do we just delete them?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="4:60.0-5:03.7 (4 s)"]]

**[FRENCH CHALLENGER]:** And the duplicates, do we just delete them?

[[T03 pip | id=S22 | text="You should never delete them straight away..." | main="answer keywords build beside the presenter" | keywords="A duplicate query gives you a..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="5:03.7-5:19.8 (16 s)"]]

**NARRATION:** You should never delete them straight away, because four identical pumps in one plant room may really exist.
[[+ step=2]]
A duplicate query gives you a list to review with someone who knows the site,
[[+ step=3]]
not a list to delete.

---

## 5. Standard and history

[[CW chapter_wipe | id=S23 | text="Chapter 5 - Standard and history" | chapter=5 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="5:19.8-5:20.4 (1 s)"]]

[[PH photo | id=S24 | text="Standard and history" | photo="Full-bleed: close-up of a fire door closer on a plain fire door" | kw="fire door closer detail; fire extinguisher on wall" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="5:20.4-5:45.7 (25 s)"]]

**NARRATION:** A migration is your best chance to fix the data standard,
[[+ step=2]]
so agree it with the people who will own the data afterwards.
[[+ step=3]]
The standard covers classification, mandatory fields by class, naming, hierarchy levels,
[[+ step=4]]
the condition scale, criticality, the status model and granularity, such as one record per fire door,
[[+ step=5]]
never one record for all the doors on a floor.

[[T04 architecture | id=S25 | text="Decide the standard and the history" | brief="cards screen, heading 'Decide the standard and the history': Standard: Classes, fields, hierarchy, statuses, granularity; Upgrade: Retire unused classes; do not lift and shift; Source key: Kept on every target record; History: Last-done dates migrated, the rest archived" | items="Standard: Classes, fields, hierarchy, statuses, granularity; Upgrade: Retire unused classes; do not lift and shift; Source key: Kept on every target record; History: Last-done dates migrated, the rest archived" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="5:45.7-6:16.3 (31 s)"]]

**NARRATION:** When upgrading from IBM Maximo 7.6.1.2 to Maximo Application Suite 9.2,
[[+ step=2]]
the core objects carry across, which makes it tempting to lift
and shift everything.
Resist that for the standard.
[[+ step=3]]
An upgrade is a good moment to
[[+ step=4 | text="Upgrade"]]
retire unused classes and statuses, as long as the changes are planned and tested.
[[+ step=5]]
Between different products, map at field level and
[[+ step=6 | text="Source key"]]
keep the source key on every target record, so anything can be traced back.

[[T07 comparison | id=S26 | text="Decide what happens to history" | brief="Upgraded v3.1 (built from the script facts): comparison of the four history options, ending on the common combination" | columns="Full history; Recent window; Safety-critical only; Read-only archive" | rows="In the new system: all records / the last few years / safety-critical classes / none; Where the rest goes: - / archive / archive / searchable archive; Planned maintenance on day one: works / works / works if last-done dates carried / needs last-done dates carried" | highlight="a fifth column slides in on 'a combination': last-done dates carried, everything else archived where it can be searched" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | upgraded_v3.1=yes | est="6:16.3-6:32.0 (16 s)"]]

**NARRATION:** Then decide what happens to history: full history, a recent window, safety-critical history only, or a read-only archive.
[[+ step=2]]
The most common practical answer is a combination.
Carry the last-done dates so planned maintenance works on day one,
[[KT kinetic | id=X09 | text="Standard and history" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="6:32.0-6:35.7 (4 s)"]]
and archive the rest where it can be searched.
[[T10 risk_heatmap | id=X10 | brief="previous visual returns and continues building" | motion="5x5 likelihood-impact grid fades in; risk dots drop in one by one; top risks pulse; labels slide in" | est="6:35.7-6:48.9 (13 s)"]]
For higher-risk buildings, take that decision deliberately, write it down and get the compliance lead's agreement.
[[+ step=5]]
And do not forget audit history, because who changed what, and when, deserves the same decision.

---

## 6. Reconcile and accept

[[CW chapter_wipe | id=S27 | text="Chapter 6 - Reconcile and accept" | chapter=6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="6:48.9-6:49.5 (1 s)"]]

[[T13 checklist | id=S28 | text="Three layers and a threshold" | brief="check screen, heading 'Three layers and a threshold': Counts: Extracted, transformed, rejected, loaded; Sums and keys: Totals and key comparison both ways; Business checks: Fire doors, due dates, active assets; Thresholds: Agreed and signed before the first load" | items="Counts: Extracted, transformed, rejected, loaded; Sums and keys: Totals and key comparison both ways; Business checks: Fire doors, due dates, active assets; Thresholds: Agreed and signed before the first load" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="6:49.5-7:24.1 (35 s)"]]

**NARRATION:** Every trial load ends with a reconciliation, and every reconciliation must be repeatable.
[[+ step=2]]
Think of the reconciliation in three layers.
[[+ step=3 | text="Counts"]]
The first layer is counts: extracted, transformed, rejected and loaded, by object, site and status.
[[+ step=4]]
The second layer is sums and keys: totals of numeric fields, and
[[+ step=5 | text="Sums and keys"]]
a key-by-key comparison in both directions.
The third layer is business checks that a manager would recognise.
[[+ step=6 | text="Business checks"]]
Every in-scope block has its fire doors.
Every statutory task has a next due date.
[[PH photo | id=S29 | text="Reconcile and accept" | photo="Full-bleed: university campus buildings at dusk, no signage" | kw="university campus buildings; empty lecture hall" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="7:24.1-7:50.6 (26 s)"]]
Every open work order points to an active asset.

[[+ step=2]]
**NARRATION:** Write the balance as one line: extracted in scope equals loaded plus rejected plus excluded.
[[+ step=3]]
Store it for every trial load, and check it with one query,
[[+ step=4]]
where an empty result is the only acceptable answer.
[[+ step=5]]
Rejected records go back to a named owner, with a reason, and the list should shrink every time.

[[T15 challenger | id=S30 | text="Who decides when it's good enough to go live?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="7:50.6-7:54.7 (4 s)"]]

**[SPANISH CHALLENGER]:** Who decides when it's good enough to go live?

[[T03 pip | id=S31 | text="You decide, before the first trial load." | main="answer keywords build beside the presenter" | keywords="Agree measurable thresholds and sign them...; Then nobody argues about good enough..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="7:54.7-8:04.2 (10 s)"]]

**NARRATION:** You decide, before the first trial load.
[[+ step=2]]
Agree measurable thresholds and sign them, such as every safety-critical asset with a valid location,
[[KT kinetic | id=X07 | text="Reconcile and accept" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="8:04.2-8:08.8 (5 s)"]]
no duplicate serial numbers, and no unexplained differences in the ledger.
[[T03 pip | id=X08 | brief="previous visual returns and continues building" | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="8:08.8-8:28.2 (19 s)"]]
Then nobody argues about good enough at two in the morning on cutover weekend.

[[+ step=5]]
**NARRATION:** Then plan the first ninety days.
Run daily checks for two weeks, then twice a week,
[[+ step=6]]
then weekly, with a formal handover to the business as usual data owner at day ninety.

---

## 7. Stop bad data at the door

[[CW chapter_wipe | id=S32 | text="Chapter 7 - Stop bad data at the door" | chapter=7 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="8:28.2-8:28.8 (1 s)"]]

[[T12 code | id=S33 | text="Entry rules in both products" | brief="code2 screen, heading 'Entry rules in both products': IBM Maximo: Required fields, domains, classifications, eAudit; MRI Evolution: Mandatory fields, controlled lists, data fields; Restraint: Too many mandatory fields means junk" | items="IBM Maximo: Required fields, domains, classifications, eAudit; MRI Evolution: Mandatory fields, controlled lists, data fields; Restraint: Too many mandatory fields means junk" | illustrative=true | motion="editor-style panel slides in; code types in; key lines highlight in sequence" | est="8:28.8-9:02.7 (34 s)"]]

**NARRATION:** Now to the slow problem.
[[+ step=2]]
Every bad record you stop at entry is one you never have to find later.
[[+ step=3]]
Standard product features help here.
In IBM Maximo 7.6.1.2 and Maximo Application Suite,
[[+ step=4 | text="IBM Maximo"]]
required fields, domains, classifications with attributes and status rules can be configured without custom code,
[[+ step=5]]
and eAudit records who changed which field and when.
In MRI Evolution,
[[+ step=6 | text="MRI Evolution"]]
mandatory fields, controlled lists and asset types with data fields do the same job.
[[+ step=7]]
Confirm the exact options for your release.

[[PH photo | id=S34 | text="Stop bad data at the door" | photo="Full-bleed: high-rise residential block exterior, looking up, no signage" | kw="high-rise residential building exterior; apartment tower" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="9:02.7-9:22.6 (20 s)"]]

**NARRATION:** But use them with restraint.
[[+ step=2]]
Put twenty mandatory fields on a job card, and engineers will type whatever lets them close the job,
[[+ step=3]]
which gives you junk data that looks complete.
[[+ step=4]]
Make a field mandatory only if somebody actually uses it, and tell people why it matters.

[[T15 challenger | id=S35 | text="So does a short briefing matter as much as the configuration?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="9:22.6-9:27.5 (5 s)"]]

**[FRENCH CHALLENGER]:** So does a short briefing matter as much as the configuration?

[[T03 pip | id=S36 | text="It often matters more, because people fill..." | main="answer keywords build beside the presenter" | keywords="Ten minutes explaining that a damper's..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="9:27.5-9:35.0 (7 s)"]]

**NARRATION:** It often matters more, because people fill in fields properly when they understand who relies on them.
[[T07 comparison | id=X11 | text="A briefing beats an asterisk" | brief="Upgraded v3.1 (built from the script facts): comparison of a mandatory field with and without a ten-minute briefing, using the damper compartment reference" | columns="Red asterisk only; Ten-minute briefing" | rows="What the engineer knows: the field is required / the fire engineer searches dampers by compartment reference; What gets typed: whatever lets the job close / the real compartment reference; Sample record, damper KT-SCD-0031: compartment ref 'N/A' / compartment ref 'B4-C09'" | highlight="briefing column wins; the red asterisk shrinks on the next word" | illustrative="Synthetic record" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | upgraded_v3.1=yes | est="9:35.0-9:43.2 (8 s)"]]
Ten minutes explaining that a damper's compartment reference is what the fire engineer searches by will do more than another
[[KT kinetic | id=X06 | text="Red asterisk" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | hold=0.8 | est="9:43.2-9:44.9 (2 s)"]]
red asterisk.

---

## 8. Let the work update the register

[[CW chapter_wipe | id=S37 | text="Chapter 8 - Let work update the register" | chapter=8 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="9:44.9-9:45.5 (1 s)"]]

[[T05 migration_path | id=S38 | text="The work updates the register" | brief="Upgraded v3.1 (built from the script facts): from-to path: a change in the field becomes a traceable register update" | from="Engineer replaces a pump, removes a redundant unit, or finds an unregistered asset" | to="Register updated, change traceable" | steps="Job captures the change in a structured form; Defined process updates the register; History kept of where the asset has been (in IBM Maximo: move and modify)" | risk_flag="on the path that skips the job: register drifts" | motion="from card slides in left, to card right; step chevrons appear in sequence; token travels; risk flag pops on the risky step" | upgraded_v3.1=yes | est="9:45.5-10:21.9 (36 s)"]]

**NARRATION:** The most reliable source of asset changes is the work itself.
[[+ step=2]]
When an engineer replaces a pump, removes a redundant unit
[[+ step=3]]
or finds an asset that is not on the register,
[[+ step=4]]
the job should capture it in a structured form, and a defined process should update the register.
[[+ step=5]]
In IBM Maximo, the move and modify functions keep the history of where an asset has been.
[[+ step=6]]
In any product, the principle is the same: the register changes
[[+ step=7]]
because the work changed it, and the change can be traced.

[[T14 timeline | id=S39 | text="Measure every month" | brief="Upgraded v3.1 (built from the script facts): monthly measurement rhythm with the yearly survey cycle underneath" | milestones="Every month: same desk checks; Publish scores by site and asset class; Rolling sample survey through the year; Year end: every safety-critical asset in higher-risk buildings checked on site" | labels="desk check = complete; site visit = true (two chips that pop on the spoken contrast)" | motion="line draws (linear); milestones pop as named; now marker slides" | upgraded_v3.1=yes | est="10:21.9-10:38.0 (16 s)"]]

**NARRATION:** Then measure it every month.
Run the same desk checks and publish the scores by site and asset class.
[[+ step=2]]
But remember that desk checks prove a record is complete, while only a site visit proves it is true.
[[PH photo | id=X01 | text="Let work update the register" | photo="Full-bleed: plant room pipes, valves and gauges, slow pan" | kw="plant room pipes and valves; HVAC plant room" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="10:38.0-10:43.8 (6 s)"]]
A rolling sample survey, with every safety-critical asset in higher-risk buildings checked each year,
[[T14 timeline | id=X02 | brief="previous visual returns and continues building" | motion="line draws (linear); milestones pop as named; now marker slides" | est="10:43.8-10:46.3 (2 s)"]]
gives you a defensible accuracy figure.

[[T08 metric | id=S40 | text="Changes captured by the work" | brief="cards screen, heading 'Changes captured by the work': Work-driven: Replace, remove, find: captured on the job; Measure: Desk checks monthly, site samples yearly; Heritage trust: Fourteen per cent replaced, unrecorded; Ownership: Scores, authority and thirty minutes a month" | items="Work-driven: Replace, remove, find: captured on the job; Measure: Desk checks monthly, site samples yearly; Heritage trust: Fourteen per cent replaced, unrecorded; Ownership: Scores, authority and thirty minutes a month" | illustrative=true | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="10:46.3-11:16.5 (30 s)"]]

**NARRATION:** In a synthetic example, a heritage trust finished a clean migration and stopped measuring.
[[+ step=2]]
Two years later, a sample survey found that
[[+ step=3 | text="Heritage trust"]]
fourteen per cent of plant in two buildings had been replaced without a register update.
[[+ step=4]]
The fix was not another clean-up.
It was a monthly routine and a named owner.
[[+ step=5]]
So name a register owner and class owners, and give them the scores,
[[+ step=6]]
the authority to change the standard, and
[[KT kinetic | id=X05 | text="Thirty minutes a month" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="11:16.5-11:18.1 (2 s)"]]
thirty minutes a month.

---

## 9. Where it all meets, and close

[[CW chapter_wipe | id=S41 | text="Close" | chapter=9 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="11:18.1-11:18.7 (1 s)"]]

[[T06 matrix | id=S42 | text="Built once, reused monthly" | brief="cards screen, heading 'Built once, reused monthly': Profiling queries: Become monthly checks; Ledger: Becomes interface reconciliation; Thresholds: Become scorecard targets" | items="Profiling queries: Become monthly checks; Ledger: Becomes interface reconciliation; Thresholds: Become scorecard targets" | pip=Ada | motion="grid builds row by row; ticks, crosses and warning icons pop per cell with stagger; key column highlights" | hold=1.5 | est="11:18.7-11:47.9 (29 s)"]]

**NARRATION:** Here is where the two problems meet.
The best migrations leave behind more than clean data.
[[+ step=2]]
They leave the profiling queries, the reconciliation ledger, the business checks
[[+ step=3]]
and the thresholds, and every one of them can run each month afterwards.
[[+ step=4 | text="Profiling queries"]]
The profiling queries become monthly checks.
[[+ step=5 | text="Ledger"]]
The ledger becomes the interface reconciliation.
The business checks become a safety-critical exception report.
And
[[+ step=6 | text="Thresholds"]]
the thresholds become scorecard targets.

[[T08 metric | id=S43 | text="3 layers" | brief="Counter for the figure spoken in the narration: '3 layers' (So treat data as a workstream with an owner.)" | keywords="Reconcile every load at three layers...; And keep the checks running after...; The article on the topic page...; Next in the series is a..." | illustrative=true | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="11:47.9-12:04.5 (17 s)"]]

**NARRATION:** So treat data as a workstream with an owner.
[[+ step=2]]
Reconcile every load at three layers, against thresholds agreed in advance.
And keep the checks running after Go-Live.
[[+ step=3]]
The article on the topic page at scaitechs.com has the full detail,
[[KT kinetic | id=X03 | text="Close" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="12:04.5-12:09.0 (5 s)"]]
including the profiling checklist, the decision record and the acceptance table.
[[T08 metric | id=X04 | brief="previous visual returns and continues building" | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="12:09.0-12:16.1 (7 s)"]]
Next in the series is a worked example on building golden thread data for twelve high-rise blocks.

[[EC end_card | id=S44 | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | brief="End card (house style)" | disclaimer="General information only, not professional advice. Examples are synthetic. SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice. SCAITECHS LTD is not affiliated with MRI Software." | ai_notice="Ada is an AI-generated presenter. The voice is synthetic." | beats=1.5;3.0;4.5 | motion="end card elements slide in staggered; disclaimer and AI-presenter label" | est="12:16.1-12:36.3 (20 s)"]]

**NARRATION:** Thank you for watching this episode.
The presenter and voice are AI-generated.
[[+ step=2]]
This video is general information only, not professional or legal advice, as at December twenty twenty-six.
[[+ step=3]]
SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice,
[[+ step=4]]
and all companies, people, sites and figures are synthetic.



## Self-check against Visual Standard v3 (generated by j09_validate.py)

| # | Rule (Visual Standard v3, long format) | Required | This file | Result |
|---|---|---|---|---|
| 1 | Narration identical to source (turns, order, words) | 0 differences | 33/33 turns, 0 differences | PASS |
| 2 | Speaker labels use presenter / [FRENCH or SPANISH CHALLENGER] | 0 | 0 legacy labels | PASS |
| 3 | Runtime (long 10 to 14.5 min) | 10:00 to 14:30 | 12:36.3 | PASS |
| 4 | Max seconds with no visual change | <= 12 s | 8.7 s (at 0:50.2) | PASS |
| 5 | Max static seconds in first 30 s | <= 4 s | 3.7 s | PASS |
| 6 | Hook: first visual + spoken line within 5 s | T01 at 0 s, speech < 5 s | T01 at 0.0 s; speech at 0.0 s | PASS |
| 7 | Title slide within 5 to 8 s of start, max 4 s | start <= 8 s, <= 4 s | 0:02.5 1.7 s | PASS |
| 8 | Animated diagrams that build (T04, T05, T10) | >= 4 | 5 | PASS |
| 9 | Animated charts or counters (T08, T09) | >= 3 | 3 | PASS |
| 10 | Photos or B-roll (licence-safe) | >= 6 | 10 | PASS |
| 11 | Code / SQL highlight panels (T12) | >= 2 | 2 | PASS |
| 12 | Comparison tables or matrices (T06, T07) | >= 2 | 3 | PASS |
| 13 | Timeline or process animations (T14) | >= 1 | 3 | PASS |
| 14 | Kinetic typography key points (KT) | >= 6 | 6 | PASS |
| 15 | Picture-in-picture presenter moments | >= 3 | 8 | PASS |
| 16 | Challenger question cards (T15) | >= 2 | 5 | PASS |
| 17 | Distinct layout templates (T01-T15) | >= 8 | 13 (T01, T02, T03, T04, T05, T06, T07, T08, T10, T12, T13, T14, T15) | PASS |
| 18 | Same template twice in a row (chapter wipes ignored) | 0 | 0 | PASS |
| 19 | Largest template share of runtime | < 25% | PH 24.6% | PASS |
| 20 | Visual changes per minute (worst minute) | >= 6 | 10 (average 13) | PASS |
| 21 | Max gap between pattern interrupts | <= 75 s | 64 s | PASS |
| 22 | Every scene on screen at least 1.5 s (no zero-length scenes) | 0 | 0 short | PASS |
| 23 | Kinetic typography scenes max 6 s | 0 | 0 over | PASS |
| 24 | Kinetic typography max 6 words on screen | 0 | 0 over | PASS |
| 25 | Full-bleed photo / B-roll per chapter (close excluded) | every content chapter | 8/8 chapters | PASS |
| 26 | Lint: product names in full, DB names in capitals | clean | clean | PASS |
| 27 | Lint: no retired names or unapproved challenger names | none | none | PASS |

Overall: **PASS** (27/27). Estimated runtime 12:36.3 (145 words a minute plus reading holds; the factory's word timestamps replace these estimates). Scenes: 55. Template share of runtime: PH 24.6%, T04 12.1%, T03 11.8%, T12 8.9%, T08 7.1%, T14 6.6%, T05 4.8%, T13 4.6%, T06 3.9%, T07 3.2%, T15 2.9%, EC 2.7%, KT 2.4%, T10 1.7%, T02 1.3%, CW 0.7%, T01 0.3%, TS 0.3%.

### Open points for this file
- Ada slide-narration voice: open decision (Flavio). Ada on camera = HeyGen Antonia, never cloned.
- Challenger names not approved: [FRENCH CHALLENGER] / [SPANISH CHALLENGER], provisional voices Gemini Puck / Leda.
- v3.1 upgrade: 4 of 4 former "Derived from narration" scenes now carry concrete visuals (upgraded_v3.1=yes). Gemini visual-check requests queued earlier were built on v3.0: re-queue for v3.1. The Gemini visual rubric and the Claude frame check still apply before render.

### Peer review P2 (21 Dec 2026)
- Re-validated after peer-review fixes: 27/27 PASS (j09_validate.py, presenter Ada). Changes: narration aligned word for word with the new script version; spoken episode number removed (episode five) - house rule, no episode numbers in public content; Go-Live capitalised where used as a noun; est timings re-stamped; j09_validate.py presenter Ada 27/27 PASS
