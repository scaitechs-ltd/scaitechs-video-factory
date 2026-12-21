---
peer_review: "v3.1, peer review P3b 21 Dec 2026: supersedes MAS92_Ep10_SceneCues_v3.0.md (1_scExun2RpMoi3xtVySj0B2JcDUX_lr6). Narration matches MAS92_Ep10_Script_v2.2.md; code and SQL panels labelled 'Illustrative, confirm for your release'; worked sizing cards labelled as synthetic planning values; fixes listed in PeerReview_MAS92_Ep10_v1.0.md."
clearance: public
title: MAS92_Ep10 scene-cue script v3.1 (Visual Standard v3)
source: MAS92_Ep10_Script_v2.2.md (narration taken from it word for word; Drive id in INDEX_PeerReview_Mark_MAS92_v1.0.md)
standard: SCAITECHS Video Visual Standard v3.0 (Google Doc 1BIXWjKjfh6n6vQV9igEocVCNI_J-6vxtkxPTyZ2a8DI)
style_reference: MAS92_Ep03_SceneCues_v3.0.md (Drive 1n43EXg1inRGZGlRQnsbHjkm69FbmneID), hand-built pilot
job: Job Queue D1 (day-run worker), 21 Dec 2026
author: Flavio Negri
method: "Automated pre-pass (gen_cues.py) used as a scaffold, then hand-built cue by cue from the script's own facts (pilot style); checked with j09_validate.py (presenter Mark). Narration is taken from the source by tool, never retyped. Stored as a new file; the source script is not changed. The Gemini visual rubric and the Claude frame check still apply before render."
review: "Hand-built after an automated pre-pass. Every SCREEN card of the source is used. SQL panels follow the script's own descriptions (MAXATTRIBUTE a joined to MAXOBJECT o, a.USERDEFINED, MAXSEQUENCE, REPORTUSAGELOG, ORACLE data dictionary) and are labelled illustrative. All organisations and figures are synthetic."
---

# Pre-Migration Discovery: Before You Move to Maximo Application Suite 9.2

**Series:** Moving to Maximo Application Suite 9.2 (scene-cue v3.0 of script v2.1). No episode numbers on screen: series pointers use episode titles only.
**Area:** Area 2, Solution Architecture, Migration and Modernisation. **Presenter:** Mark (AI-generated presenter, labelled as AI on screen). **Narration voice:** Mark, Gemini Charon (Flash TTS, free tier); Mark's lines are the same voice on camera.
**Challengers:** [FRENCH CHALLENGER] (young French man, provisional voice Gemini Puck) and [SPANISH CHALLENGER] (young Spanish woman, provisional voice Gemini Leda). Names not approved. First challenger in this episode: [SPANISH CHALLENGER] (J13 allocation); the two then alternate.
**Accent colour:** IBM Maximo blue #1F5FBF (light #5B8FE0). Technology tokens where items are compared: DB2 = Maximo blue, ORACLE = #C62828, SQL SERVER and items with no area colour = slate #8A99AD; Azure = #0078D4 outline only, AWS = #FF9900 outline only (no logos). Background deep navy #0B1726, off-white #F5F7FA. Fonts Inter / JetBrains Mono. Icons Lucide, 2 px line.
**Format:** long, 16:9 master 1920x1080. Short and reel are cut later from this scene plan.

## How to read this file

- Spoken lines are unchanged from script v2.1. Speaker labels: `NARRATION` = Mark's voice-over; `ADA` lines become `MARK`; `CHALLENGER` / `QUESTION` lines become `[FRENCH CHALLENGER]` or `[SPANISH CHALLENGER]`.
- Cues are on their own line in double square brackets (Standard 3.2) and are stripped before TTS. A scene cue opens a scene that lasts until the next scene cue. `[[+ ...]]` is a build step aligned to the first word after it. Where a cue line splits a sentence, the sentence is spoken as one.
- Keys: `id`; `text` on-screen text (max 7 words a line, max 3 lines); `motion`; `beats` in-scene changes in seconds from scene start; `hold` silent seconds at scene start; `pip` presenter picture-in-picture; `slot` presenter slot; `photo` / `broll` asset brief; `kw` stock search keywords; `src` licence-safe source; `sfx`; `illustrative=true` for numbers the script does not source; `tag="Synthetic example"` on every scenario; `est` estimated time (stamped by the validator at 145 words a minute). Data payloads for charts, matrices, code and counters are in the YAML block at the end, keyed by scene id.
- **Asset policy for every photo and B-roll brief (Standard 3.4):** Pexels, Pixabay or Unsplash only; log URL, author, licence and download date in assets/manifest.csv. No brand logos or trademarks, no recognisable people in endorsing or sensitive contexts, nothing that shows a real client site or name, no editorial-only images, no AI images that imitate product screens. Every photo moves (Ken Burns 100 to 108% or a gentle pan).
- Organisations named in scenarios are synthetic and carry the on-screen tag "Synthetic example"; no client names. Product names in full (Maximo Application Suite, never the abbreviation); ORACLE, DB2 and SQL SERVER in capitals on screen.
- Chapter bar on every frame except the title slide, full-frame presenter open and close, and end card. Chapter wipe = 0.6 s Maximo-blue wipe with whoosh.

---

## 1. The plan that died in week one

[[T01 hook_burst | id=S01 | text="Signed Friday. Dead Monday." | broll="Full-bleed B-roll: hand signing a document, then a slow push-in on the signature, no faces" | kw="signing document hand; signature close up" | src="Pexels or Pixabay video" | motion="B-roll push-in from frame 1; words punch in; calendar flips Friday -> Monday at 2.4 s" | beats=0.8;1.6;2.4;3.2 | sfx=whoosh | est="0:00.0-0:04.1 (4 s)"]]
**NARRATION:** Picture a migration plan signed off on a Friday.
[[TS title_slide | id=S02 | text="Pre-Migration Discovery" | series="Moving to Maximo Application Suite 9.2" | subtitle="Before you move to Maximo Application Suite 9.2" | motion="house-style title slide; elements slide in staggered 0.1 s; SCAITECHS logo" | beats=1.2;2.4 | est="0:04.1-0:05.8 (2 s)"]]
On Monday, someone finds
[[T08 metric | id=S03 | text="40,000 lines nobody mentioned" | motion="line counter ticks 0 to 40,000 in under 1 s; code lines scroll behind in a blur" | beats=0.8;1.6;2.4 | sfx=tick | est="0:05.8-0:09.9 (4 s)"]]
forty thousand lines of database code that nobody
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
had mentioned,
[[KT kinetic | id=S04 | text="Dead before the first sprint." | motion="plan card tears in two; words stack" | beats=1.0 | est="0:09.9-0:14.1 (4 s)"]]
and the plan is dead before the first
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
sprint starts.

[[CW chapter_wipe | id=S05 | chapter=1 | text="Chapter 1 - The plan that died in week one" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="0:14.1-0:14.7 (1 s)"]]
[[T02 presenter | id=S06 | slot=[MARK ON SCREEN] | layout=split, Mark left, head fully in frame; right half: three hidden-item cards | lower_third="Mark, AI presenter, SCAITECHS Academy + AI-presenter label (4 s)" | text="What sinks a plan in week one" | motion="gentle push-in; cards flip face-up on the right as named" | beats=0.5;2.0 | est="0:14.7-0:31.2 (17 s)"]]
**NARRATION:** Most Maximo migrations do not fail on
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
the hard technical problems.
[[+ step=3 | motion="highlight moves to the element just named; next label slides in"]]
They fail on the things nobody knew were there:
[[+ step=4 | text="Unknown jobs: a nightly job; a yearly regulator report"]]
a nightly job, a report that runs once
[[+ step=5 | motion="highlight moves to the element just named; next label slides in"]]
a year for a regulator,
[[+ step=6 | text="Direct readers: outside systems reading Maximo tables"]]
an outside system reading tables directly.
[[T09 chart | id=S07 | text="Cheap to fix early, costly late" | motion="cost-to-fix curve draws, rising steeply over the project timeline; a 'discovery' marker sits at the low left end and glows blue; a 'written into the budget' marker sits high right in red" | illustrative=true | beats=1.5;3.0 | est="0:31.2-0:42.0 (11 s)"]]
Discovery is how you find those things while they are still cheap to fix,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
and before they are written into a budget that cannot absorb them.

[[T15 challenger | id=S08 | who=[SPANISH CHALLENGER] | text="Twelve years running it. Why discovery?" | voice="Gemini Leda (provisional)" | motion="avatar chip slides in from the left with speech bubble; music dips" | est="0:42.0-0:50.2 (8 s)"]]
**[SPANISH CHALLENGER]:** We know our system well, because we have run it for twelve years, so why do we need discovery?

[[PH photo | id=S09 | pip=Mark | text="Twelve years of small, undocumented decisions" | photo="Full-bleed: stack of old binders and folders on a shelf, dusty light" | kw="old binders shelf; archive folders" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%; caption lower left" | est="0:50.2-1:00.5 (10 s)"]]
**NARRATION:** That is exactly why you need it. Twelve years means twelve years of small, undocumented decisions, made by people who may have moved on.
[[T14 timeline | id=S10 | text="This episode" | steps="Read-only SQL pack; Ten conversations; Watch-list; Three discovery stories; One decision" | motion="line draws; milestones pop as named" | beats=1.5;3.0;4.5 | est="1:00.5-1:12.5 (12 s)"]]
In this episode we look at the read-only SQL pack, the ten conversations no query replaces, the watch-list, three discovery stories,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
and the one decision all of it feeds.

---

## 2. Three changes at once

[[CW chapter_wipe | id=S11 | chapter=2 | text="Chapter 2 - Three changes at once" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="1:12.5-1:13.1 (1 s)"]]
[[T05 migration_path | id=S12 | text="Three changes at once" | from="ORACLE; Maximo 7.6.1.2; servers on premises" | to="DB2; Maximo Application Suite 9.2 on containers; cloud platform" | motion="three lanes draw left to right in sequence as named; a 'newer Java runtime: confirm for your release' flag pops on lane 2" | beats=1.5;3.0;4.5 | est="1:13.1-1:37.1 (24 s)"]]
**NARRATION:** This move changes three things at once. The database changes from ORACLE to DB2.
[[+ step=2 | text="Maximo 7.6.1.2 -> Maximo Application Suite 9.2 on containers"]]
The application platform changes from Maximo 7.6.1.2 to Maximo Application Suite 9.2 on containers, with a much newer Java runtime,
[[+ step=3 | motion="highlight moves to the element just named; next label slides in"]]
so confirm the exact version for your release.
[[+ step=4 | text="On premises -> cloud platform"]]
And the hosting model often changes too, from servers on premises to a cloud platform.

[[T10 risk_heatmap | id=S13 | text="Together: where delays come from" | motion="5x5 likelihood-impact grid fades in; three dots (database, platform, hosting) sit low-middle on their own; then they merge into one dot that slides to the top right and pulses" | illustrative=true | beats=1.5;3.0 | est="1:37.1-1:49.5 (12 s)"]]
**NARRATION:** Each change is manageable on its own. Together, on a system customised for years and documented only in parts,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
they are where the delays and the overruns come from.

[[T14 timeline | id=S14 | text="Five weeks of discovery" | steps="Weeks 1-2: agree access, run the read-only SQL pack; Weeks 2-3: short interviews with ten roles; Weeks 3-5: classify, decide, design" | motion="Gantt bars fill in sequence as named; 'now' marker slides" | beats=1.5 | est="1:49.5-2:09.4 (20 s)"]]
**NARRATION:** Discovery comes first, and it has a shape. In weeks one and two you agree access and run a read-only SQL pack.
[[+ step=2 | text="Weeks 2-3: interviews"]]
In weeks two and three you hold a set of short interviews.
[[+ step=3 | text="Weeks 3-5: classify, decide, design"]]
In weeks three to five you classify what you found, decide, and design.
[[PH photo | id=S15 | text="Every item: a decision, an estimate, an owner" | photo="Full-bleed: wall of sticky notes in columns on a glass board, faces not shown" | kw="sticky notes board columns; kanban wall" | src="Pexels or Unsplash" | motion="slow pan; caption lower left" | est="2:09.4-2:17.7 (8 s)"]]
About five weeks later you have a migration backlog where every item has a decision, an estimate and an owner.

---

## 3. The read-only SQL pack

[[CW chapter_wipe | id=S16 | chapter=3 | text="Chapter 3 - The read-only SQL pack" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="2:17.7-2:18.3 (1 s)"]]
[[T13 checklist | id=S17 | text="Nine read-only scripts" | items="Pre-flight check; BIRT reports; Cognos reports; Data dictionary; Relationships; Physical objects; Database code; Volumetrics; Customisations" | motion="nine script tiles appear with a padlock 'read-only' badge; tick draws on as each is named" | sfx=tick | est="2:18.3-2:29.4 (11 s)"]]
**NARRATION:** The pack is nine read-only scripts. They cover a pre-flight check, BIRT reports, Cognos reports, the data dictionary, relationships, physical objects, database code,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
volumetrics and customisations.
[[KT kinetic | id=S18 | text="Read-only. One question each." | motion="padlock closes; words stack" | sfx=tick | est="2:29.4-2:34.8 (5 s)"]]
Nothing is changed on the source system, and each script answers one question.
[[T08 metric | id=S18b | text="6 of the 9 in this episode" | motion="counter ticks 0 to 6; six of the nine tiles light blue" | sfx=tick | est="2:34.8-2:38.9 (4 s)"]]
We will look at six of them in this episode.

[[T12 code | id=S19 | text="How much of the model is custom? (illustrative)" | lang=sql | motion="editor panel; join types in; the a.USERDEFINED token highlights; an ORACLE error 'column ambiguously defined' flashes for the unqualified version, then disappears" | illustrative=true | beats=2.0;4.0 | label="Illustrative, confirm for your release" | est="2:38.9-2:56.7 (18 s)"]]
**NARRATION:** The first question is how much of the data model is custom. The script joins MAXATTRIBUTE to MAXOBJECT,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
and because both tables carry a USERDEFINED column, the query qualifies it with the table alias, as a.USERDEFINED, or ORACLE rejects it as ambiguous.
[[T09 chart | id=S20 | text="Normal vs a module built inside Maximo" | motion="two bars: 'custom attributes on standard objects: a handful' short and blue; 'custom objects: hundreds' tall and amber with a 'needs its own test plan and owner' tag" | illustrative=true | beats=1.5;3.0 | est="2:56.7-3:11.2 (14 s)"]]
A handful of custom attributes on standard objects is normal. Hundreds of custom objects usually means someone built a whole module inside Maximo,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
and that module needs its own test plan and its own owner.

[[T13 checklist | id=S21 | text="Pre-flight first" | items="Read-only account; Schema owner; Database version; Character set" | motion="checks tick one by one; a 'trusted and repeatable' seal stamps at the end" | sfx=tick | est="3:11.2-3:21.5 (10 s)"]]
**NARRATION:** Run the pre-flight script before any of the others. It confirms the read-only account, the schema owner, the database version and the character set,
[[PH photo | id=S22 | text="Every later result: trusted and repeatable" | photo="Full-bleed: pre-flight checklist on an aircraft clipboard, close-up, no logos" | kw="preflight checklist clipboard; checklist close up" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 107%" | est="3:21.5-3:25.2 (4 s)"]]
so every later result can be trusted and repeated.

---

## 4. Stored SQL and database code

[[CW chapter_wipe | id=S23 | chapter=4 | text="Chapter 4 - Stored SQL and database code" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="3:25.2-3:25.8 (1 s)"]]
[[T12 code | id=S24 | text="ORACLE-only syntax in stored SQL (illustrative)" | lang=sql | motion="editor panel; search across relationships, saved queries, conditions and escalations; the construct list highlights token by token: NVL, DECODE, SYSDATE, ROWNUM, (+), CONNECT BY" | illustrative=true | beats=2.0;4.0 | label="Illustrative, confirm for your release" | est="3:25.8-3:39.9 (14 s)"]]
**NARRATION:** The second question is how much stored SQL uses syntax that only ORACLE understands. The script searches relationships, saved queries,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
conditions and escalations for NVL, DECODE, SYSDATE, ROWNUM, plus-sign joins and CONNECT BY.
[[T06 matrix | id=S25 | text="Hits by source and construct" | cols="NVL; DECODE; SYSDATE; ROWNUM; (+); CONNECT BY" | rows="Relationships; Saved queries; Conditions; Escalations" | motion="heat grid builds row by row; cell shades deepen with hit counts; row and column totals tick up" | illustrative=true | beats=1.5;3.0 | est="3:39.9-3:50.7 (11 s)"]]
Count the hits by source and by construct, and you have the most reliable early estimate of conversion effort,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
long before anyone opens a report designer.

[[T04 architecture | id=S26 | text="Code Maximo does not know about" | motion="Maximo application box on top with 'logic lives here'; below, in the Maximo schema, packages, triggers and procedures draw in amber, each tagged 'customisation'; scheduled database jobs icon with owner and run time" | beats=1.5;3.0 | est="3:50.7-4:05.1 (14 s)"]]
**NARRATION:** The third question is about database code that Maximo does not know about. Standard Maximo keeps its logic in the application,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
so every package, trigger and procedure in the Maximo schema is a customisation.
[[T12 code | id=S27 | text="Lines of source by object type (illustrative)" | lang=sql | motion="editor panel; data-dictionary query types in; result grid fills by object type; then the scheduler-jobs query types with owner and next run" | illustrative=true | beats=2.0;4.0 | label="Illustrative, confirm for your release" | est="4:05.1-4:15.9 (11 s)"]]
The ORACLE data dictionary lets you count the lines of source by object type,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
and list the scheduled database jobs with their owners and run times.
[[T08 metric | id=S28 | text="Hundreds of lines vs tens of thousands" | motion="two counters: 'a few hundred: small job' (blue) and 'tens of thousands: changes the plan' (red) tick up side by side" | beats=1.0;2.5 | sfx=tick | est="4:15.9-4:25.8 (10 s)"]]
A few hundred lines is a small job. Tens of thousands of lines change the whole plan, as we will see in the stories.

[[T15 challenger | id=S29 | who=[FRENCH CHALLENGER] | text="Do triggers matter if the application works?" | voice="Gemini Puck (provisional)" | motion="avatar chip slides in from the right; speech bubble; music dips" | est="4:25.8-4:30.4 (5 s)"]]
**[FRENCH CHALLENGER]:** Do the triggers really matter if the application still works?

[[T11 pitfall | id=S30 | pip=Mark | text="Pitfall: a business rule that lives only in a trigger" | fix="Fix: rebuild every trigger on DB2, or the rule simply stops and nothing tells you" | motion="Mark PiP lower right; insert/update events pass a trigger icon that fires silently; on DB2 the trigger icon is missing and the rule light goes out; card flips to blue 'Fix'" | beats=2.0;4.0 | est="4:30.4-4:40.3 (10 s)"]]
**NARRATION:** They matter because a trigger runs silently on every insert or update, so it can be the only place a business rule lives.
[[PH photo | id=S31 | text="Not rebuilt on DB2: the rule simply stops" | photo="Full-bleed: unplugged power cable lying on a desk, shallow focus" | kw="unplugged cable desk; disconnected plug" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%" | est="4:40.3-4:46.5 (6 s)"]]
If it is not rebuilt on DB2, the rule simply stops, and nothing tells you.

---

## 5. Growth, sequences, report usage

[[CW chapter_wipe | id=S32 | chapter=5 | text="Chapter 5 - Growth, sequences, report usage" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="4:46.5-4:47.1 (1 s)"]]
[[T09 chart | id=S33 | text="Work orders by year of REPORTDATE" | motion="bars grow year by year; older years shade grey 'archive before you move'; a projection line extends five years for DB2 storage" | illustrative=true | beats=1.5;3.0;4.5 | est="4:47.1-5:07.8 (21 s)"]]
**NARRATION:** The fourth question is growth by year. Count work orders by the year of the report date,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
and the same for the other large transaction tables. The curve shows what you can archive before you move,
[[+ step=3 | motion="highlight moves to the element just named; next label slides in"]]
and how much DB2 storage you will need for the next five years.

[[T12 code | id=S34 | text="Sequences behind their own data (illustrative)" | lang=sql | motion="editor panel; comparison of MAXSEQUENCE value vs the column's highest key types in; one row returns with 'sequence lower' highlighted red" | illustrative=true | beats=2.0;4.0 | label="Illustrative, confirm for your release" | est="5:07.8-5:24.3 (17 s)"]]
**NARRATION:** The fifth question is whether any sequence sits behind its own data. MAXSEQUENCE tells you the table and the column each sequence feeds,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
so you can compare the sequence's current value with the highest value already in that column.
[[T11 pitfall | id=S35 | text="Pitfall: data loaded around Maximo" | fix="Fix it before the migration, not after" | motion="duplicate-key collision icon pulses; card flips to blue 'Fix'" | est="5:24.3-5:41.7 (17 s)"]]
When a sequence is lower, someone loaded data around Maximo at some point.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
That is an existing defect waiting to cause a duplicate key error, so fix it before the migration, not after,
[[+ step=3 | motion="highlight moves to the element just named; next label slides in"]]
or you carry it straight into the new system.

[[T09 chart | id=S36 | text="12 months of REPORTUSAGELOG" | motion="long-tail bar chart draws: a few reports run often, a long tail never; the tail shades amber 'retirement candidates'; one tiny 'runs once a year' bar gets a shield icon" | illustrative=true | beats=1.5;3.0 | est="5:41.7-5:59.9 (18 s)"]]
**NARRATION:** The sixth question is which reports actually run. If report usage logging is switched on,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
twelve months of REPORTUSAGELOG history shows the long tail of reports nobody opens any more. Those are retirement candidates,
[[+ step=3 | motion="highlight moves to the element just named; next label slides in"]]
but only after you check with the reporting lead,
[[KT kinetic | id=S37 | text="Check the annual reports first." | motion="calendar icon with one date circled; words stack" | sfx=tick | est="5:59.9-6:04.4 (5 s)"]]
because some audit and regulatory reports run just once a year.

[[T15 challenger | id=S38 | who=[SPANISH CHALLENGER] | text="Can we run this whole pack ourselves?" | voice="Gemini Leda (provisional)" | motion="avatar chip slides in from the left; speech bubble; music dips" | est="6:04.4-6:07.7 (3 s)"]]
**[SPANISH CHALLENGER]:** Can we run this whole pack ourselves?

[[PH photo | id=S39 | pip=Mark | text="Yes: every script is read-only" | photo="Full-bleed: laptop on a desk showing a blurred terminal, coffee cup, no logos" | kw="laptop terminal desk; coding laptop coffee" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%; caption: all nine scripts described on scaitechs.com" | est="6:07.7-6:18.0 (10 s)"]]
**NARRATION:** Yes, because every script is read-only. The article on the topic page at scaitechs.com describes all nine scripts and how to read every result.

---

## 6. Ten conversations

[[CW chapter_wipe | id=S40 | chapter=6 | text="Chapter 6 - Ten conversations" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="6:18.0-6:18.6 (1 s)"]]
[[T02 presenter | id=S41 | slot=[MARK ON SCREEN] | layout=full frame, Mark seated at the meeting table | text="Queries show what. People explain why." | motion="gentle push-in; keyword types under Mark" | beats=1.0;3.0 | est="6:18.6-6:26.1 (7 s)"]]
**NARRATION:** Queries show what exists, while people explain why it exists, and who would notice if it stopped.

[[T04 architecture | id=S42 | text="Ten roles, 30 to 45 minutes each" | motion="ten role chips arrange in a ring as named: administrator, DBA, integration owner, reporting lead, finance, planning, mobile lead, security, service desk, business owner; a '2 weeks' clock in the centre" | beats=1.0;2.0;3.0;4.0 | est="6:26.1-6:43.0 (17 s)"]]
**NARRATION:** Plan ten short interviews, thirty to forty-five minutes each, in the first two weeks. The roles are the administrator, the DBA,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
the integration owner, the reporting lead, finance, planning, the mobile lead, security, the service desk and the business owner.
[[T07 comparison | id=S43 | text="Conversations no query replaces" | cols="Role; Ask" | rows="Administrator / what was ever changed directly in the database?; DBA / which outside systems log in, which jobs run at night?; Integration owner / who reads Maximo tables directly?; Finance / which monthly figures come out of Maximo, who checks them?; Business owner / what must be true on the first Monday after go-live?" | motion="rows reveal one by one as asked; question cells type in" | beats=1.0 | est="6:43.0-7:14.9 (32 s)"]]
Ask the administrator what was ever changed directly in the database.
[[+ step=2 | text="DBA: outside logins, night jobs"]]
Ask the DBA which outside systems log in, and which jobs run at night.
[[+ step=3 | text="Integration owner: direct table readers"]]
Ask the integration owner who reads Maximo tables directly instead of using the integration framework.
[[+ step=4 | text="Finance: monthly figures and who checks them"]]
Ask finance which monthly figures come out of Maximo, and who checks them.
[[+ step=5 | text="Business owner: the first Monday after go-live"]]
And ask the business owner what has to be true on the first Monday after go-live.

**NARRATION:** End every interview with the same question:
[[KT kinetic | id=S44 | text="What nobody else knows?" | motion="words punch in; question mark glows blue" | sfx=tick | est="7:14.9-7:19.8 (5 s)"]]
what do you know about Maximo that you think nobody else knows?
[[PH photo | id=S45 | text="The most valuable line in the backlog costs nothing" | photo="Full-bleed: two coffee cups on a small meeting table, notebook open, no faces" | kw="coffee meeting table notebook; interview table" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%" | est="7:19.8-7:26.5 (7 s)"]]
It regularly produces the most valuable line in the backlog, and it costs nothing to ask.

---

## 7. The twenty-item watch-list

[[CW chapter_wipe | id=S46 | chapter=7 | text="Chapter 7 - The twenty-item watch-list" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="7:26.5-7:27.1 (1 s)"]]
[[T06 matrix | id=S47 | text="The twenty-item watch-list" | cols="Severity; Found by; Fix explained in" | rows="Empty strings; Date arithmetic; Text search; Locking; Database code; Sequences; System properties; Report SQL" | motion="grid builds row by row; severity chips red for the first three, amber for the rest" | beats=1.0;2.0 | est="7:27.1-7:39.1 (12 s)"]]
**NARRATION:** Discovery feeds a twenty-item watch-list. For each item you know three things: how severe it is, which script or interview finds it,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
and where the fix is explained.
[[T13 checklist | id=S48 | text="The silent killers" | items="Empty strings: labels joined to NULL vanish on DB2; Date arithmetic: wrong rows, no error; Text search: ORACLE Text searches fail on day one" | motion="three red cards appear one by one; tick draws on as spoken" | sfx=tick | est="7:39.1-7:52.3 (13 s)"]]
The red items are the silent killers. Empty strings turn labels into NULLs.
[[+ step=2 | text="Date arithmetic: wrong rows, no error"]]
Date arithmetic returns the wrong rows without an error.
[[+ step=3 | text="Text search: fails on day one"]]
Searches that worked on ORACLE Text fail on day one.

[[T07 comparison | id=S49 | text="Red vs amber" | cols="Red: silent; Amber: visible" | rows="Behaviour: no error, wrong result / visible problem if unplanned; Examples: empty strings, dates, text search / locking, database code, sequences, system properties, report SQL" | motion="two columns slide in; amber items drop into their column as named" | beats=1.5;3.0 | est="7:52.3-8:03.0 (11 s)"]]
**NARRATION:** The amber items include locking behaviour, database code, sequences, system properties and report SQL. They cause visible problems,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
but only if nobody plans for them.

[[T15 challenger | id=S50 | who=[FRENCH CHALLENGER] | text="Where are the fixes explained?" | voice="Gemini Puck (provisional)" | motion="avatar chip slides in from the right; speech bubble; music dips" | est="8:03.0-8:06.8 (4 s)"]]
**[FRENCH CHALLENGER]:** Where are the fixes for each item explained?

[[T04 architecture | id=S51 | pip=Mark | text="The watch-list is the bridge" | motion="Mark PiP lower right; watch-list on the left; links draw to two series cards (titles only): 'Moving Maximo 7.6.1.2 from ORACLE to DB2' (ORACLE and DB2 code side by side) and 'BIRT and Cognos reports to DB2' (SQL dialect cookbook); bridge arc to 'build team'" | beats=1.5;3.0;4.5 | est="8:06.8-8:23.7 (17 s)"]]
**NARRATION:** Every item links to the video and guide on moving from ORACLE to DB2, with ORACLE and DB2 code side by side,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
and the report items link to the video on BIRT and Cognos reports, with its SQL dialect cookbook.
[[PH photo | id=S52 | text="From what discovery finds to what the build team changes" | photo="Full-bleed: footbridge over a river at dusk, no people, no signage" | kw="footbridge river dusk; pedestrian bridge" | src="Pexels or Pixabay" | motion="slow pan" | est="8:23.7-8:30.3 (7 s)"]]
The watch-list is the bridge between what discovery finds and what the build team must change.

---

## 8. Three discovery stories

[[CW chapter_wipe | id=S53 | chapter=8 | text="Chapter 8 - Three discovery stories" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="8:30.3-8:30.9 (1 s)"]]
[[T04 architecture | id=S54 | text="A rail maintenance company: 410 reports" | tag="Synthetic example" | motion="report library draws as a grid of 410 small report icons; a rail-track motif runs along the bottom; scenario card slides up" | beats=1.5 | est="8:30.9-8:39.6 (9 s)"]]
**NARRATION:** The first story is about a rail maintenance company in our synthetic example, which has four hundred and ten reports.
[[T08 metric | id=S55 | text="410 reports. 260 idle. 259 retired." | motion="counter 410; a block of 260 turns grey; 259 drop away; one stays and turns blue with an owner tag" | beats=1.0;2.5;4.0 | sfx=tick | est="8:39.6-8:47.0 (7 s)"]]
Two hundred and sixty have not run in a year, and the team wants to retire them all.
[[T11 pitfall | id=S56 | text="Pitfall: retire all 260" | fix="Fix: one yearly regulator report (CONNECT BY over locations) rewritten with LOCANCESTOR and given an owner" | motion="warning icon shakes once; safety-report card lifts out of the retire pile; card flips to blue 'Fix'" | beats=2.0;4.0 | est="8:47.0-9:05.7 (19 s)"]]
One interview stops them: a safety compliance report runs once a year for the regulator, has no owner,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
and uses CONNECT BY over the location hierarchy. Two hundred and fifty-nine reports are retired,
[[+ step=3 | motion="highlight moves to the element just named; next label slides in"]]
and the last one is rewritten with LOCANCESTOR and gets an owner.
[[KT kinetic | id=S57 | text="Report work: down by half." | motion="bar halves; words stack" | sfx=tick | est="9:05.7-9:08.6 (3 s)"]]
Report work falls by more than half.

[[PH photo | id=S58a | text="The 02:00 job nobody knew" | tag="Synthetic example" | photo="Full-bleed: warehouse at night with racking and a single light, no logos, no people" | kw="warehouse night racking; empty warehouse night" | src="Pexels or Pixabay" | motion="Ken Burns pan; clock icon at 02:00" | est="9:08.6-9:15.6 (7 s)"]]
**NARRATION:** The second story starts with a database job the pack finds running every night at two.
[[T14 timeline | id=S58 | text="The 02:00 job nobody knew" | tag="Synthetic example" | steps="Pack finds a job at 02:00 every night; DBA interview traces it; Writes stock levels to a file; Warehouse system collects it; Becomes a Maximo publish channel before the move" | motion="night timeline draws; milestones pop as named; a 'first night after go-live' ghost marker shows the feed going dark, then is cancelled by the publish channel" | beats=1.5;3.0;4.5;6.0 | est="9:15.6-9:40.4 (25 s)"]]
Nobody on the project knows it, but the DBA interview traces it: it writes stock levels to a file that a warehouse system collects.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
The warehouse team thought Maximo sent it. Without discovery, the warehouse would have stopped getting stock levels on the first night after go-live,
[[+ step=3 | motion="highlight moves to the element just named; next label slides in"]]
and instead the feed becomes a proper Maximo publish channel before the move.

[[T08 metric | id=S59 | text="41,000 lines. 18 packages. 8-14 weeks." | tag="Synthetic example" | motion="three counters tick in turn: lines 41,000; packages 18; conversion estimate 8 to 14 weeks (range bar)" | beats=1.0;2.0;3.0 | sfx=tick | est="9:40.4-9:53.6 (13 s)"]]
**NARRATION:** The third story is forty-one thousand lines of database code in eighteen packages, a cost allocation engine built over a decade.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
Estimates to convert it range from eight to fourteen weeks,
[[T05 migration_path | id=S60 | text="Change the order, protect go-live" | from="Maximo 7.6.1.2 on ORACLE" | to="Maximo Application Suite 9.2 on DB2" | steps="Upgrade on ORACLE first; Cost engine runs unchanged; Move to DB2: a separate project" | motion="chevrons appear in sequence; token travels; go-live date badge locks green" | beats=1.5;3.0 | est="9:53.6-10:06.5 (13 s)"]]
so the team changes the order. They upgrade on ORACLE first, keep the engine running unchanged,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
and plan the move to DB2 as a separate project, which protects the go-live date.

---

## 9. What discovery produces

[[CW chapter_wipe | id=S61 | chapter=9 | text="Chapter 9 - What discovery produces" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="10:06.5-10:07.1 (1 s)"]]
[[T07 comparison | id=S62 | text="The discovery backlog: one line per item" | cols="Item; Origin; Decision; Effort; Owner" | rows="Report; Custom object; Database package; Integration" | motion="backlog rows slide in; origin chips (standard, industry add-on, custom) pop; decision column fills" | beats=1.5;3.0 | est="10:07.1-10:26.9 (20 s)"]]
**NARRATION:** So what do you actually get at the end of five weeks? You get a migration backlog. Every report, every custom object,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
every piece of database code and every integration becomes one line. Each line has an origin, which is standard Maximo, an industry add-on, or custom.
[[T13 checklist | id=S63 | text="Four decisions" | items="Retire; Migrate as is; Migrate and retest; Rework" | motion="decision chips appear one by one; 'Retire' glows blue as the most valuable" | sfx=tick | est="10:26.9-10:48.0 (21 s)"]]
Each line has one of four decisions: retire, migrate as is, migrate and retest, or rework.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
Then it gets an effort estimate and a named owner.

[[+ step=3 | text="Retire: one less thing to convert, test and support"]]
**NARRATION:** The most valuable decision is usually retire, because every item you retire before the move is one less thing to convert, test and support.
[[T04 architecture | id=S64 | text="Architecture before and after, and the data flows" | motion="before/after architecture diagrams draw side by side; data flows animate; flows that go straight to the database (bypassing the integration framework) turn red and break when the database swaps" | beats=1.5;3.0;4.5 | est="10:48.0-11:05.0 (17 s)"]]
Discovery also produces two pictures every steering group needs: the architecture before and after, and the data flows.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
The flows that touch the database directly, instead of going through the integration framework, are the ones that break when the database changes.

[[T13 checklist | id=S65 | text="AI in discovery: three rules" | items="No client data or proprietary schema in public AI services; A human reviews every rewrite; Accepted only when results match the original on real data, in a controlled environment" | motion="rule cards appear one by one; tick draws on as spoken" | sfx=tick | est="11:05.0-11:19.9 (15 s)"]]
**NARRATION:** A word on artificial intelligence, which can speed up discovery by classifying reports, drafting SQL rewrites and summarising long packages.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
Three rules keep it safe: no client data or proprietary schema in public AI services,
[[PH photo | id=S66 | text="A human reviews every rewrite" | photo="Full-bleed: person reviewing printed code with a red pen, hands only" | kw="reviewing printout red pen; code review paper" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%" | est="11:19.9-11:30.2 (10 s)"]]
a human reviews every rewrite, and nothing is accepted until it produces the same results as the original on real data, in a controlled environment.

---

## 10. From findings to the decision

[[CW chapter_wipe | id=S67 | chapter=10 | text="Chapter 10 - From findings to the decision" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="11:30.2-11:30.8 (1 s)"]]
[[KT kinetic | id=S68 | text="One decision, made well." | motion="words punch in; gavel icon" | sfx=tick | est="11:30.8-11:35.8 (5 s)"]]
**NARRATION:** And that is the point of discovery: one decision, made well.
[[T05 migration_path | id=S69 | text="Which order?" | motion="decision flow draws: evidence on the left splits into three routes: DB2 first (little database code, portable SQL, ORACLE licence renewal soon); Upgrade on ORACLE first (large code estate, many direct readers); Retire and rationalise first (reports nobody owns); each route lights as named" | beats=1.5;3.0;4.5 | est="11:35.8-12:06.0 (30 s)"]]
In which order do you change the database and the application? Little database code and mostly portable SQL point to moving to DB2 first,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
on the same version, and then upgrading. An ORACLE licence renewal coming soon points the same way.
[[+ step=3 | text="Upgrade first: large code estate or many direct readers"]]
A large database code estate, or many systems reading the database directly, points to upgrading on ORACLE first.
[[+ step=4 | text="Retire first: reports nobody owns"]]
A library full of reports nobody owns says retire and rationalise before either step.

[[T15 challenger | id=S70 | who=[SPANISH CHALLENGER] | text="Five weeks still sounds long. Worth it?" | voice="Gemini Leda (provisional)" | motion="avatar chip slides in from the left; speech bubble; music dips" | est="12:06.0-12:10.9 (5 s)"]]
**[SPANISH CHALLENGER]:** Five weeks still sounds long, so is it really worth it?

[[T07 comparison | id=S71 | pip=Mark | text="Five weeks now vs re-planning in month three" | cols="Discovery, 5 weeks; Re-plan in month 3" | rows="Team: not yet hired / already hired; Date: not yet announced / already announced" | motion="Mark PiP lower right; two columns slide in; right column red-tinted" | beats=1.5 | est="12:10.9-12:23.3 (12 s)"]]
**NARRATION:** Compare it with re-planning in month three, with a team already hired and a date already announced.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
Five weeks of discovery is the cheapest insurance a migration can buy.
[[PH photo | id=S72 | text="A page of evidence, not an opinion" | photo="Full-bleed: single printed page with a date stamp on a clean desk, top-down" | kw="document date stamp desk; single page desk" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%" | est="12:23.3-12:35.3 (12 s)"]]
Write the decision down with its evidence and the date, so that when a sponsor asks why this order,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
you answer with a page of evidence, not an opinion.

---

## 11. Close

[[CW chapter_wipe | id=S73 | chapter=11 | text="Close" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="12:35.3-12:35.9 (1 s)"]]
[[T13 checklist | id=S74 | text="Three takeaways" | items="Run the read-only pack first; Have the ten conversations, end each with the same question; Let the evidence decide the order" | motion="summary card; each takeaway ticks as spoken; progress ring fills" | sfx=tick | est="12:35.9-12:49.1 (13 s)"]]
**NARRATION:** Three takeaways close this episode. Run the read-only pack first.
[[+ step=2 | text="Ten conversations, one closing question"]]
Have the ten conversations, and end each one with the same question.
[[+ step=3 | text="Evidence decides the order"]]
Let the evidence decide the order of the move.
[[T02 presenter | id=S75 | slot=[MARK ON SCREEN] | layout=full frame, call to action | text="scaitechs.com: full guide, sample queries, watch-list" | next="Next: moving your BIRT and Cognos reports to DB2" | motion="gentle push-in; website card slides in; series card (title only, no episode number) at 3.0 s" | beats=1.0;3.0;5.5 | est="12:49.1-13:03.6 (14 s)"]]
The article on the topic page at scaitechs.com has the full guide, with the sample queries and the watch-list,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
and SCAITECHS will cover moving your BIRT and Cognos reports to DB2 in the next episode.

[[EC end_card | id=S76 | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | contact="info@scaitechs.com; UK landline (house end card)" | pointers="BIRT and Cognos reports to DB2; Moving Maximo 7.6.1.2 from ORACLE to DB2" | disclaimer="General information only, not professional advice. SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice. All companies, people, sites and figures are synthetic." | ai_notice="Mark is an AI-generated presenter. The voice is synthetic." | motion="end card elements slide in staggered; music rises after the last word" | beats=1.5;3.0 | est="13:03.6-13:26.8 (23 s)"]]
**NARRATION:** This video gives general information only, not professional advice. SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice. All companies, people,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
sites and figures are synthetic. The presenter and voice are AI-generated, so always validate with the vendor's documentation and your own testing.
[[+ step=3 | motion="highlight moves to the element just named; next label slides in"]]
Thanks for watching, and see you in the next episode.

---

## Data payloads (YAML, keyed by scene id)

```yaml
data:
  S03:   # T08, from the script
    counters: [{label: "Lines of database code nobody mentioned", value: 40000}]
  S07:   # T09, qualitative curve, illustrative
    title: "Cost to fix over the project (illustrative)"
    points: [[0, 1], [1, 2], [2, 4], [3, 8], [4, 16]]
  S19:   # T12 SQL, illustrative; the qualified alias is the script's point
    code: |
      SELECT o.objectname, COUNT(*) AS custom_attributes
        FROM maxattribute a
        JOIN maxobject o ON o.objectname = a.objectname
       WHERE a.userdefined = 1          -- unqualified USERDEFINED: ORA-00918 ambiguous
       GROUP BY o.objectname
       ORDER BY 2 DESC;
    highlight_order: [4]
  S24:   # T12 SQL, illustrative
    code: |
      SELECT 'MAXRELATIONSHIP' src, name, whereclause sqltext FROM maxrelationship
      UNION ALL SELECT 'QUERY', name, clause FROM query
      UNION ALL SELECT 'CONDITION', conditionnum, expression FROM condition
      UNION ALL SELECT 'ESCALATION', escalation, condition FROM escalation
      -- flag NVL, DECODE, SYSDATE, ROWNUM, (+), CONNECT BY per row
  S25:   # T06 heat grid, illustrative counts
    columns: ["NVL", "DECODE", "SYSDATE", "ROWNUM", "(+)", "CONNECT BY"]
    rows:
      - {row: Relationships, values: [38, 12, 9, 0, 21, 2]}
      - {row: "Saved queries", values: [17, 6, 14, 3, 4, 1]}
      - {row: Conditions, values: [11, 9, 7, 0, 1, 0]}
      - {row: Escalations, values: [3, 1, 12, 0, 0, 0]}
    note: "illustrative"
  S27:   # T12 SQL, illustrative (ORACLE data dictionary; schema is a placeholder)
    code: |
      SELECT type, COUNT(*) AS lines
        FROM all_source
       WHERE owner = '<MAXIMO_SCHEMA>'
       GROUP BY type;
      SELECT job_name, owner, next_run_date, last_run_duration
        FROM all_scheduler_jobs
       WHERE owner = '<MAXIMO_SCHEMA>';
  S33:   # T09, illustrative volumes
    title: "Work orders by year of REPORTDATE (illustrative)"
    bars: [{year: 2015, value: 41000}, {year: 2017, value: 52000}, {year: 2019, value: 60000}, {year: 2021, value: 66000}, {year: 2023, value: 71000}, {year: 2025, value: 76000}]
    projection_years: 5
  S34:   # T12 SQL, illustrative (one table shown; repeat per MAXSEQUENCE row)
    code: |
      SELECT s.tbname, s.name, s.sequencename, q.last_number,
             (SELECT MAX(workorderid) FROM workorder) AS max_key
        FROM maxsequence s
        JOIN all_sequences q ON q.sequence_name = s.sequencename
                            AND q.sequence_owner = '<MAXIMO_SCHEMA>'
       WHERE s.tbname = 'WORKORDER' AND s.name = 'WORKORDERID';
      -- last_number lower than max_key  ->  fix before the migration
  S36:   # T09 long tail, illustrative
    title: "Report runs, last 12 months (illustrative)"
    note: "long tail of reports never run; one annual regulator report kept"
  S55:   # T08, from the script (synthetic)
    counters:
      - {label: Reports, value: 410}
      - {label: "Not run in a year", value: 260}
      - {label: Retired, value: 259}
      - {label: "Rewritten with LOCANCESTOR, owner assigned", value: 1}
  S59:   # T08, from the script (synthetic)
    counters:
      - {label: "Lines of database code", value: 41000}
      - {label: Packages, value: 18}
      - {label: "Conversion estimate (weeks)", value: "8-14"}
```

## Self-check against Visual Standard v3 (generated by j09_validate.py) - v3.1 re-run, presenter Mark

| # | Rule (Visual Standard v3, long format) | Required | This file | Result |
|---|---|---|---|---|
| 1 | Narration identical to source (turns, order, words) | 0 differences | 37/37 turns, 0 differences | PASS |
| 2 | Speaker labels use presenter / [FRENCH or SPANISH CHALLENGER] | 0 | 0 legacy labels | PASS |
| 3 | Runtime (long 10 to 14.5 min) | 10:00 to 14:30 | 13:26.8 | PASS |
| 4 | Max seconds with no visual change | <= 12 s | 10.3 s (at 10:16.6) | PASS |
| 5 | Max static seconds in first 30 s | <= 4 s | 3.7 s | PASS |
| 6 | Hook: first visual + spoken line within 5 s | T01 at 0 s, speech < 5 s | T01 at 0.0 s; speech at 0.0 s | PASS |
| 7 | Title slide within 5 to 8 s of start, max 4 s | start <= 8 s, <= 4 s | 0:04.1 1.7 s | PASS |
| 8 | Animated diagrams that build (T04, T05, T10) | >= 4 | 9 | PASS |
| 9 | Animated charts or counters (T08, T09) | >= 3 | 9 | PASS |
| 10 | Photos or B-roll (licence-safe) | >= 6 | 11 | PASS |
| 11 | Code / SQL highlight panels (T12) | >= 2 | 4 | PASS |
| 12 | Comparison tables or matrices (T06, T07) | >= 2 | 6 | PASS |
| 13 | Timeline or process animations (T14) | >= 1 | 3 | PASS |
| 14 | Kinetic typography key points (KT) | >= 6 | 6 | PASS |
| 15 | Picture-in-picture presenter moments | >= 3 | 5 | PASS |
| 16 | Challenger question cards (T15) | >= 2 | 5 | PASS |
| 17 | Distinct layout templates (T01-T15) | >= 8 | 14 (T01, T02, T04, T05, T06, T07, T08, T09, T10, T11, T12, T13, T14, T15) | PASS |
| 18 | Same template twice in a row (chapter wipes ignored) | 0 | 0 | PASS |
| 19 | Largest template share of runtime | < 25% | T13 10.4% | PASS |
| 20 | Visual changes per minute (worst minute) | >= 6 | 11 (average 17) | PASS |
| 21 | Max gap between pattern interrupts | <= 75 s | 38 s | PASS |
| 22 | Every scene on screen at least 1.5 s (no zero-length scenes) | 0 | 0 short | PASS |
| 23 | Kinetic typography scenes max 6 s | 0 | 0 over | PASS |
| 24 | Kinetic typography max 6 words on screen | 0 | 0 over | PASS |
| 25 | Full-bleed photo / B-roll per chapter (close excluded) | every content chapter | 10/10 chapters | PASS |
| 26 | Lint: product names in full, DB names in capitals | clean | clean | PASS |
| 27 | Lint: no retired names or unapproved challenger names | none | none | PASS |

### v3.1 status (peer review P3b, 21 Dec 2026)
- Resolved in v3.1: spoken 'episode one' and 'episode two' replaced by video titles; S34 sequence check rewritten to read the ORACLE sequence (ALL_SEQUENCES.LAST_NUMBER via MAXSEQUENCE.SEQUENCENAME) instead of MAXRESERVED; code panels labelled.
- Earlier OPEN POINT lines below are kept for history; where they conflict with this status, this status applies.

### Notes
- Every SCREEN card of script v2.1 is used (S06, S12/S14, S17/S19/S21, S24 to S30, S33 to S36, S42 to S44, S47/S48, S54 to S60, S62 to S65, S69, S74).
- "Derived from narration" scenes: none. Figures not in the script are labelled illustrative (S07 curve, S25 hit counts, S33 volumes, S36 long tail, S13 placement).
- The spoken "episode one" and "episode two" stay word for word; on screen the pointers show episode titles only.
- The SQL panels are illustrative and should be checked in the Gemini technical review before render (for example the scheduler view and column names for the source ORACLE release).
