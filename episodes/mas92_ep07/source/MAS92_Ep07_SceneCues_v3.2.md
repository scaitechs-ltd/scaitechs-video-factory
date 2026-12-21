---
peer_review: "v3.2, 21 Dec 2026: supersedes MAS92_Ep07_SceneCues_v3.1.md (kept in source/_deprecated); narration matches MAS92_Ep07_Script_v2.3.md (trimmed for the 15:00 cap); cues re-placed inside the rewritten sentences. v3.1, peer review P3b 21 Dec 2026: supersedes MAS92_Ep07_SceneCues_v3.0.md (1t8dmLBzsPGWzkNRolGPlaRcgt19GlzQF). Narration matches MAS92_Ep07_Script_v2.2.md; code and SQL panels labelled 'Illustrative, confirm for your release'; worked sizing cards labelled as synthetic planning values; fixes listed in PeerReview_MAS92_Ep07_v1.0.md."
clearance: public
title: MAS92_Ep07 scene-cue script v3.2 (Visual Standard v3)
source: MAS92_Ep07_Script_v2.3.md (narration taken from it word for word; Drive id in INDEX_PeerReview_Mark_MAS92_v1.0.md)
standard: SCAITECHS Video Visual Standard v3.0 (Google Doc 1BIXWjKjfh6n6vQV9igEocVCNI_J-6vxtkxPTyZ2a8DI)
style_reference: MAS92_Ep03_SceneCues_v3.0.md (Drive 1n43EXg1inRGZGlRQnsbHjkm69FbmneID), hand-built pilot
job: Job Queue D1 (day-run worker), 21 Dec 2026
author: Flavio Negri
method: "Automated pre-pass (gen_cues.py) used as a scaffold, then hand-built cue by cue from the script's own facts (pilot style); checked with j09_validate.py (presenter Mark). Narration is taken from the source by tool, never retyped. Stored as a new file; the source script is not changed. The Gemini visual rubric and the Claude frame check still apply before render."
review: "Hand-built after an automated pre-pass. Every SCREEN card of the source is used. Weights, products and scores are the script's own; organisations are synthetic. OPEN POINT - the first spoken line still says "I'm Ada"; narration is word for word, so a script revision is needed before Mark records it."
---

# Choosing the Right Platform for Maximo Application Suite 9.2

**Series:** Moving to Maximo Application Suite 9.2 (scene-cue v3.0 of script v2.1). No episode numbers on screen: series pointers use episode titles only.
**Area:** Area 2, Solution Architecture, Migration and Modernisation. **Presenter:** Mark (AI-generated presenter, labelled as AI on screen). **Narration voice:** Mark, Gemini Charon (Flash TTS, free tier); Mark's lines are the same voice on camera.
**Challengers:** [FRENCH CHALLENGER] (young French man, provisional voice Gemini Puck) and [SPANISH CHALLENGER] (young Spanish woman, provisional voice Gemini Leda). Names not approved. First challenger in this episode: [FRENCH CHALLENGER] (J13 allocation); the two then alternate.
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

## 1. Two decisions, not one

[[T01 hook_burst | id=S01 | text="Two decisions, not one." | broll="Full-bleed B-roll: two roads diverging seen from above, slow drone drift, no vehicles' plates" | kw="road fork aerial; crossroads drone" | src="Pexels or Pixabay video" | motion="B-roll push-in from frame 1; words punch in; a database icon and a cluster icon split apart at 2.4 s" | beats=0.8;1.6;2.4;3.2 | sfx=whoosh | est="0:00.0-0:03.7 (4 s)"]]
**NARRATION:** I'm Mark, an AI-generated presenter,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
and this is
[[TS title_slide | id=S02 | text="Choosing the Right Platform for Maximo Application Suite 9.2" | series="Moving to Maximo Application Suite 9.2" | subtitle="Database engine and hosting model, scored separately" | motion="house-style title slide; elements slide in staggered 0.1 s; SCAITECHS logo" | beats=1.2;2.4 | est="0:03.7-0:06.2 (2 s)"]]
Moving to Maximo Application Suite 9.2.
[[KT kinetic | id=S03 | text="Wrong in the first five minutes." | motion="words punch in; a stopwatch icon at 5:00" | beats=1.0 | est="0:06.2-0:10.3 (4 s)"]]
Most platform debates go wrong in the first
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
five minutes,
[[CW chapter_wipe | id=S04 | chapter=1 | text="Chapter 1 - Two decisions, not one" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="0:10.3-0:10.9 (1 s)"]]
[[T02 presenter | id=S05 | slot=[MARK ON SCREEN] | layout=split, Mark left, head fully in frame; right half: two decision cards | lower_third="Mark, AI presenter, SCAITECHS Academy + AI-presenter label (4 s)" | text="Two decisions, scored separately" | motion="gentle push-in; two cards drop on the right as named" | beats=0.5;2.0 | est="0:10.9-0:24.2 (13 s)"]]
because people argue about one decision when there
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
are really two.
[[+ step=3 | text="1 Database engine: DB2, ORACLE or SQL SERVER"]]
The first is which database engine runs Maximo Manage.
[[+ step=4 | text="2 Hosting model: where OpenShift runs, who operates it"]]
The second is where Red Hat OpenShift runs,
[[+ step=5 | motion="highlight moves to the element just named; next label slides in"]]
and who operates it.

[[T05 migration_path | id=S06 | text="Score each alone, then combine" | from="Database engine; Hosting model" | to="Short-listed combinations" | motion="two from-cards on the left score separately (score chips pop); arrows merge into the to-card; token travels" | beats=1.5;3.0;4.5;8.0;10.5 | est="0:24.2-0:36.2 (12 s)"]]
**NARRATION:** The two choices interact,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
but carry different costs and risks.
[[+ step=3 | motion="highlight moves to the element just named; next label slides in"]]
So we score each one on its own first, and only then score the short-listed combinations.
[[T14 timeline | id=S07 | text="This episode" | steps="Option space; Line of responsibility; Weighted scoring; Three synthetic organisations" | motion="line draws; milestones pop as named" | beats=1.5;3.0;4.5 | est="0:36.2-0:49.8 (14 s)"]]
In this episode we'll build the option space, draw the line of responsibility,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
and run a weighted scoring method on three synthetic organisations.

[[T15 challenger | id=S08 | who=[FRENCH CHALLENGER] | text="We're Azure first, so doesn't that decide it?" | voice="Gemini Puck (provisional)" | motion="avatar chip slides in from the right with speech bubble; music dips" | est="0:49.8-0:56.8 (7 s)"]]
**[FRENCH CHALLENGER]:** Isn't this just a cloud strategy question, so if we're Azure first, surely that decides it?

[[T03 pip | id=S09 | pip=Mark | main="'Cloud first' signal card feeds two score rows: Integration and Cost; it does not touch the final answer box" | text="A strong signal, not the answer" | motion="Mark PiP lower right; signal arrows draw into two rows only" | beats=1.5 | est="0:56.8-1:06.8 (10 s)"]]
**NARRATION:** A cloud strategy is a strong signal, and it belongs in the integration and cost scores. It isn't the answer on its own.
[[PH photo | id=S10 | text="Cloud first, read without its exceptions" | photo="Full-bleed: signpost with blank arrows pointing in different directions against the sky" | kw="blank signpost sky; direction sign arrows" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%; caption lower left" | est="1:06.8-1:15.0 (8 s)"]]
Later we'll meet an organisation where a cloud first policy, read without its exceptions, points the wrong way.

---

## 2. The database options

[[CW chapter_wipe | id=S11 | chapter=2 | text="Chapter 2 - The database options" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="1:15.0-1:15.6 (1 s)"]]
[[T04 architecture | id=S12 | text="Database options for Maximo Manage" | motion="three family icons DB2, ORACLE, SQL SERVER; DB2 branches into 'in the cluster (IBM operator)' and 'on VMs'; Azure SQL branches into Managed Instance (tick) and Azure SQL Database (cross); Amazon RDS for ORACLE idea card 'delivered'" | beats=1.5;3.0;4.5 | est="1:15.6-1:49.5 (34 s)"]]
**NARRATION:** Maximo Manage supports three database families: DB2, ORACLE and SQL SERVER. DB2 can run inside the OpenShift cluster through IBM's operator,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
or on virtual machines.
[[+ step=3 | text="Azure SQL Managed Instance: tested and supported; Azure SQL Database: not supported"]]
Microsoft's Azure guidance lists Azure SQL Managed Instance as tested and supported with IBM, and states that Azure SQL Database is not supported.
[[+ step=4 | text="Amazon RDS for ORACLE idea: delivered"]]
An IBM idea for Amazon RDS for ORACLE with Manage is marked as delivered.
[[+ step=5 | text="Managed services: confirm versions in writing" | motion="amber stamp lands on each managed node"]]
For every managed database service, the exact versions still need written confirmation from IBM, so confirm for your release.

[[T06 matrix | id=S13 | text="The combination matrix" | cols="On premises; Azure Red Hat OpenShift; Red Hat OpenShift Service on AWS; Self-managed OpenShift in a public cloud; IBM-managed" | rows="DB2 in cluster; DB2 on VMs; ORACLE; SQL SERVER" | motion="grid builds row by row; cells pop green (documented by a public source) or amber (ask IBM in writing) with stagger" | beats=1.0;2.0;3.0 | est="1:49.5-2:23.5 (34 s)"]]
**NARRATION:** Put the two decisions together and you get a combination matrix. The rows are the database options, and the columns are the hosting options, from on premises
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
to the IBM-managed offerings.
[[+ step=3 | text="Green: a public source describes it (not every version, not your scale)"]]
Green means a public vendor source describes the combination. It doesn't mean every version is supported at your scale.
[[+ step=4 | text="Amber: ask IBM in writing, file the answer"]]
Amber means you ask IBM in writing, and file the answer with the decision.

[[KT kinetic | id=S14 | text="Manage isn't the whole suite." | motion="words stack; suite icon splits into application tiles" | sfx=tick | est="2:23.5-2:28.0 (5 s)"]]
**NARRATION:** Manage isn't the whole suite.
[[T04 architecture | id=S15 | text="The rest of the suite uses DB2 Warehouse" | motion="Manage tile on ORACLE or SQL SERVER; Maximo Monitor and IoT tiles draw connectors to a DB2 Warehouse cylinder; '+ DB2 as well' badge pops" | beats=1.5;3.0 | est="2:28.0-2:40.0 (12 s)"]]
Maximo Monitor and the IoT applications use DB2 Warehouse, so an organisation that keeps Manage on ORACLE or SQL SERVER, and plans those applications,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
will run DB2 as well.
[[PH photo | id=S16 | text="List every application for the next three years" | photo="Full-bleed: wall planner with sticky notes, faces not shown" | kw="sticky notes wall planning; planning board" | src="Pexels or Unsplash" | motion="slow pan; '3 years' caption" | est="2:40.0-2:47.9 (8 s)"]]
List every application and add-on you expect to use in the next three years before settling the engine.

---

## 3. Five hosting models

[[CW chapter_wipe | id=S17 | chapter=3 | text="Chapter 3 - Five hosting models" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="2:47.9-2:48.5 (1 s)"]]
[[T07 comparison | id=S18 | text="Five hosting models" | cols="H1 IBM-managed; H2 Azure Red Hat OpenShift; H3 Red Hat OpenShift Service on AWS; H4 On premises; H5 Partner-hosted" | rows="Runs the platform; Runs the suite" | motion="five columns slide in as named; cells fill: IBM / IBM; Microsoft and Red Hat / you; AWS and Red Hat / you; you / you; partner / partner" | beats=1.0 | est="2:48.5-3:23.2 (35 s)"]]
**NARRATION:** Most steering groups short-list five hosting models. H1 is IBM-managed: IBM runs the platform and the suite, and you consume it as a service.
[[+ step=2 | text="H2: Microsoft and Red Hat run the cluster, you run the suite"]]
H2 is Azure Red Hat OpenShift, where Microsoft and Red Hat run the cluster and you run the suite.
[[+ step=3 | text="H3: the same idea on AWS"]]
H3 is Red Hat OpenShift Service on AWS, the same idea on AWS.
[[+ step=4 | text="H4: you run everything"]]
H4 is OpenShift in your own data centres, where you run everything.
[[+ step=5 | text="H5: a partner hosts and operates, under contract"]]
And H5 is partner-hosted, where a partner operates it for you under contract.

[[T06 matrix | id=S19 | text="The differences that decide most cases" | cols="H1 IBM-managed; H4 On premises; H5 Partner-hosted" | rows="Custom Java and direct DB integrations; Air-gapped installation; Your control" | motion="grid builds row by row; cross on H1 custom Java; tick on H4 air-gapped only; H5 control cell reads 'contractual: check the exit clause'" | beats=1.5;3.0;4.5 | est="3:23.2-3:48.4 (25 s)"]]
**NARRATION:** Three differences decide most cases. The IBM-managed service is user interface and API driven,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
so custom Java and direct database integrations don't carry over.
[[+ step=3 | text="Only on premises: fully disconnected, air-gapped"]]
Only on premises gives you a fully disconnected, air-gapped installation.
[[+ step=4 | text="Partner: control is contractual; the exit clause matters"]]
And in the partner model, your control is contractual, not technical, so the exit clause matters as much as the service levels.

[[T14 timeline | id=S20 | text="The upgrade treadmill" | steps="OpenShift minor release (about 3 a year); Suite patches (frequent); At least 2 OpenShift upgrades a year; Regression test each time" | motion="12-month line draws; OpenShift release markers pop about every four months, each with its own end-of-life bar; frequent suite patch ticks fill between" | beats=1.5;3.0;4.5 | est="3:48.4-4:08.3 (20 s)"]]
**NARRATION:** Every customer-managed model also puts you on a treadmill. OpenShift minor releases arrive roughly three times a year,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
each with its own end-of-life date, and suite patches are frequent. Plan for at least two OpenShift upgrades and several suite patches a year,
[[+ step=3 | motion="highlight moves to the element just named; next label slides in"]]
each with a regression test.

[[T15 challenger | id=S21 | who=[SPANISH CHALLENGER] | text="What if we fall behind on those upgrades?" | voice="Gemini Leda (provisional)" | motion="avatar chip slides in from the left; speech bubble; music dips" | est="4:08.3-4:12.8 (5 s)"]]
**[SPANISH CHALLENGER]:** And what happens if we fall behind on those upgrades?

[[T11 pitfall | id=S22 | pip=Mark | text="Pitfall: cluster outside support" | fix="Fix: plot both release calendars across 24 months before signing" | motion="Mark PiP lower right; three items fade out: proactive monitoring, SLA, regular patching ('best effort'); card flips to blue 'Fix'" | beats=2.0;4.0 | est="4:12.8-4:23.6 (11 s)"]]
**NARRATION:** On Azure Red Hat OpenShift, a cluster outside support loses proactive monitoring and the service level agreement,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
and is patched only on a best-effort basis.
[[PH photo | id=S23 | text="Plot both calendars across 24 months" | photo="Full-bleed: two wall calendars side by side, pages blank" | kw="wall calendar planning; calendar pages" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%" | est="4:23.6-4:28.5 (5 s)"]]
So plot both release calendars across twenty-four months before you sign anything.

---

## 4. Who owns what

[[CW chapter_wipe | id=S24 | chapter=4 | text="Chapter 4 - Who owns what" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="4:28.5-4:29.1 (1 s)"]]
[[T02 presenter | id=S24b | slot=[MARK ON SCREEN] | layout=full frame, Mark seated at the meeting table | text="The line that surprises steering groups" | motion="gentle push-in; keyword types under Mark" | est="4:29.1-4:32.8 (4 s)"]]
**NARRATION:** Here's the line that surprises steering groups most.
[[KT kinetic | id=S25 | text="Managed OpenShift isn't managed Maximo." | motion="words punch in; a dividing line draws under 'OpenShift'" | sfx=tick | est="4:32.8-4:37.4 (5 s)"]]
A managed OpenShift service is not a managed Maximo Application Suite.

[[T06 matrix | id=S26 | text="The responsibility line" | cols="Provider (Microsoft / AWS with Red Hat); Customer" | rows="Cluster platform; Applications; Third-party operators (incl. the DB2 operator); Maximo Application Suite; Customer data and backups; Restore tests" | motion="grid builds row by row; a thick line draws under 'Cluster platform'; everything below it fills in the customer column" | beats=1.5;3.0;4.5 | est="4:37.4-4:52.7 (15 s)"]]
**NARRATION:** Both Microsoft and AWS publish responsibility matrices for their managed OpenShift services. Both leave applications, third-party operators and customer data with the customer.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
The suite and its DB2 operator sit on your side of that line.
[[T08 metric | id=S27 | text="Only a timed full-size restore proves RPO and RTO" | motion="stopwatch counter ticks up while a full-size copy restores; RPO and RTO markers lock in when it finishes" | illustrative=true | beats=1.5;3.0 | sfx=tick | est="4:52.7-5:10.1 (17 s)"]]
So do backups: you back up and restore your own data, and test the restore. Every model claims backups,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
but only a timed restore of a full-size copy, in the target model, proves your recovery point and recovery time objectives.

[[T07 comparison | id=S28 | text="Upgrades: a shared job" | cols="Azure Red Hat OpenShift; Red Hat OpenShift Service on AWS" | rows="Upgrades: you initiate / you schedule; Testing: you / you" | motion="columns slide in; testing row highlights blue on both" | beats=1.5 | est="5:10.1-5:20.4 (10 s)"]]
**NARRATION:** Upgrades are a shared job as well. On one service you initiate them, on the other you schedule them, and on both you test.
[[T11 pitfall | id=S29 | text="Pitfall: one platform engineer" | fix="Fix: budget a team, not a key person" | motion="single person icon wobbles; card flips to blue 'Fix' and the icon becomes a small team" | est="5:20.4-5:26.6 (6 s)"]]
Budget the people accordingly, because one platform engineer is a key-person risk, not a team.

[[PH photo | id=S30 | text="UK region: primary data only" | photo="Full-bleed: map pins on a printed map of Europe, shallow focus, no labels readable" | kw="map pins europe; pinned map" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%; pins for backups, logs, DR copies and support access drop in with question marks" | est="5:26.6-5:38.6 (12 s)"]]
**NARRATION:** And a UK region tells you where the primary data sits, not where backups, logs, disaster recovery copies and support access sit.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
Ask for each location in writing.
[[T13 checklist | id=S31 | text="Before anyone scores" | items="Ask for each data location in writing; Turn the table into your own RACI; Agree it with the provider" | motion="items tick one by one; progress ring fills" | sfx=tick | est="5:38.6-5:45.6 (7 s)"]]
Turn the responsibility table into your own RACI chart, agreed with the provider, before scoring starts.

---

## 5. Constraints before scores

[[CW chapter_wipe | id=S32 | chapter=5 | text="Chapter 5 - Constraints before scores" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="5:45.6-5:46.2 (1 s)"]]
[[T05 migration_path | id=S33 | text="The upgrade keeps the database platform" | from="IBM Maximo 7.6.1.2 on ORACLE" | to="Maximo Manage on DB2" | motion="direct arrow crossed out in red; a separate 'engine change project' box with its own test cycle and budget slides in before or after the upgrade" | beats=1.5;3.0 | est="5:46.2-6:09.4 (23 s)"]]
**NARRATION:** Some facts can't be weighted away. IBM documents that the upgrade to Maximo Manage keeps the database platform.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
You can't upgrade an IBM Maximo 7.6.1.2 deployment on ORACLE straight into a DB2 Manage deployment. An engine change is a separate project,
[[+ step=3 | motion="highlight moves to the element just named; next label slides in"]]
before or after the upgrade, with its own test cycle and budget.

[[T11 pitfall | id=S34 | text="Pitfall: DB2's ORACLE compatibility mode" | fix="Fix: not officially supported for Manage, so count and rewrite every PL/SQL object" | motion="shortcut arrow breaks; card flips to blue 'Fix'" | est="6:09.4-6:24.3 (15 s)"]]
**NARRATION:** And DB2's ORACLE compatibility mode isn't a shortcut. IBM has said it is not officially supported for Manage.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
So every piece of PL/SQL around Maximo must be counted and rewritten if you leave ORACLE.
[[T12 code | id=S35 | text="Count every engine-specific object (illustrative)" | lang=sql | motion="editor panel; count query types in; result grid fills: procedures, triggers, views, saved queries, integration SQL; each row becomes a line in an estimate card" | illustrative=true | beats=2.0;4.0 | label="Illustrative, confirm for your release" | est="6:24.3-6:31.7 (7 s)"]]
Count procedures, triggers, views, saved queries and integration SQL, because each one becomes a line in the estimate.

[[T13 checklist | id=S36 | text="Hard constraints: remove before scoring" | items="Not supported for your release, no written route; Fails a mandatory security or residency control; Can't meet a fixed legal or contract date; Breaches a licence term you can't renegotiate" | motion="filter funnel at the top; items tick one by one; failing option cards fall out of the funnel" | sfx=tick | est="6:31.7-6:53.2 (22 s)"]]
**NARRATION:** Then apply the hard constraints, before anyone scores. Remove any option that is not supported for your release with no written route to support.
[[+ step=2 | text="Security / residency; fixed date; licence term"]]
Remove any option that fails a mandatory security or residency control, can't meet a legally or contractually fixed date,
[[+ step=3 | motion="highlight moves to the element just named; next label slides in"]]
or breaches a licence term you can't renegotiate.
[[T07 comparison | id=S37 | text="Typical removals" | cols="Constraint; Removed option" | rows="Custom Java must be kept / IBM-managed service; Data must stay in own accredited data centres / hyperscaler services" | motion="rows reveal; removed option chips slide off with red labels" | beats=2.0 | est="6:53.2-7:04.0 (11 s)"]]
Typical removals are the IBM-managed service when custom Java must be kept,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
and the hyperscaler services when data must stay in your own accredited data centres.
[[PH photo | id=S38 | text="A high score can't buy back a fail" | photo="Full-bleed: balance scale on a desk, one side empty, soft light" | kw="balance scale desk; justice scales" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%; caption lower left" | est="7:04.0-7:12.3 (8 s)"]]
Skip this step and a high score elsewhere can quietly compensate for a failure that should have been final.

---

## 6. The weighted scoring method

[[CW chapter_wipe | id=S39 | chapter=6 | text="Chapter 6 - The weighted scoring method" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="7:12.3-7:12.9 (1 s)"]]
[[T14 timeline | id=S40 | text="Six steps" | steps="1 Agree options; 2 Agree weights (total 100) before scoring; 3 Score 1 to 5 with evidence on screen; 4 Calculate totals; 5 Test sensitivity; 6 Record the decision and a review date" | motion="line draws; milestones pop as named; 'now' marker slides" | beats=1.0 | est="7:12.9-7:33.1 (20 s)"]]
**NARRATION:** The method has six steps. Agree the options, then agree the weights before anyone scores, adding up to a hundred.
[[+ step=2 | text="3 Score 1-5 in a workshop, evidence on screen"]]
Score each option from one to five in a workshop, with the evidence on screen.
[[+ step=3 | text="4-6 Totals, sensitivity, record with review date"]]
Calculate the totals, test sensitivity, and record the decision with a review date.

[[T09 chart | id=S41 | text="Seven hosting criteria, default weights" | motion="horizontal weight bars grow: control 15, cost profile 15, skills 15, compliance 15, upgrade cadence 10, integration 15, data residency 15; upgrade cadence bar shorter with note 'overlaps with skills'" | beats=1.0;2.0;3.0 | est="7:33.1-7:47.2 (14 s)"]]
**NARRATION:** For hosting there are seven criteria: control, cost profile, skills, compliance, upgrade cadence, integration and data residency. The default weights are fifteen each,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
except upgrade cadence at ten, because it overlaps with skills.
[[T12 code | id=S42 | text="The arithmetic for H2 (illustrative baseline)" | lang=text | motion="worksheet panel; weight x score products fill row by row; sum ticks to 360; '/ 100 = 3.60' types in and highlights" | illustrative=true | beats=1.5;3.0;4.5 | label="Synthetic estate: illustrative planning values" | est="7:47.2-8:04.6 (17 s)"]]
Here they are, scored for a generic mid-sized organisation. Multiply each weight by its score, add them up, and divide by a hundred.
[[+ step=2 | text="Sum 360 / 100 = 3.60" | motion="total highlights blue"]]
For Azure Red Hat OpenShift, the products add up to three hundred and sixty, so the score is 3.60.
[[T08 metric | id=S43 | text="H4 3.65 vs H2 3.60: almost a tie" | motion="two counters tick up to 3.65 and 3.60; delta '0.05' pulses; label 'almost a tie'" | beats=1.0;2.0 | sfx=tick | est="8:04.6-8:09.9 (5 s)"]]
On premises edges ahead at 3.65. The honest result is almost a tie.

[[T15 challenger | id=S44 | who=[FRENCH CHALLENGER] | text="So the method doesn't pick a winner?" | voice="Gemini Puck (provisional)" | motion="avatar chip slides in from the right; speech bubble; music dips" | est="8:09.9-8:13.6 (4 s)"]]
**[FRENCH CHALLENGER]:** So the method doesn't actually pick a winner?

[[T03 pip | id=S45 | pip=Mark | main="H2 and H3 bars at identical height 3.60; four tie-breaker chips drop below them: landing zone, identity, analytics platform, commercial agreements -> integration and cost scores" | text="Your weights break the tie" | motion="Mark PiP lower right; chips drop as named" | beats=2.0;4.0 | est="8:13.6-8:38.9 (25 s)"]]
**NARRATION:** Not for a generic organisation, and that's the point. Your own weights and constraints break the tie.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
The two hyperscaler services score identically here, because at this level they are equivalent services. What separates them is your landing zone,
[[+ step=3 | motion="highlight moves to the element just named; next label slides in"]]
identity, analytics platform and commercial agreements, which you score under integration and cost.

[[T09 chart | id=S46 | text="Sensitivity: top three weights +/- 5 points" | motion="tornado chart draws: three weight bars swing left and right by five points; ranking labels re-order on one swing and flash amber" | illustrative=true | beats=1.5;3.0 | est="8:38.9-8:45.5 (7 s)"]]
**NARRATION:** Then test sensitivity: move each of the top three weights by five points either way.
[[PH photo | id=S47 | text="If the ranking changes, discuss that weight" | photo="Full-bleed: steering group meeting table with papers and laptops, faces not identifiable" | kw="meeting table papers laptops; boardroom meeting" | src="Pexels or Unsplash" | motion="slow push-in; caption lower left" | est="8:45.5-8:52.9 (7 s)"]]
If the ranking changes, the decision depends on that weight, and the steering group should discuss it.

---

## 7. Three organisations, three answers

[[CW chapter_wipe | id=S48 | chapter=7 | text="Chapter 7 - Three organisations, three answers" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="8:52.9-8:53.5 (1 s)"]]
[[KT kinetic | id=S49 | text="Ten criteria. Three organisations." | motion="numerals 10 and 3 flick in; words stack" | sfx=tick | est="8:53.5-8:59.3 (6 s)"]]
**NARRATION:** Now the full ten criteria, on three synthetic organisations, with five combined options.

[[PH photo | id=S50 | text="Northbrook Water: ORACLE, 900 users, 9 months" | tag="Synthetic example" | photo="Full-bleed: reservoir and dam at dusk, no signage" | kw="reservoir dam dusk; water reservoir" | src="Pexels or Pixabay" | motion="Ken Burns pan; scenario card slides up with facts: PL/SQL for regulatory returns; 3 ORACLE administrators" | est="8:59.3-9:11.3 (12 s)"]]
**NARRATION:** Northbrook Water runs ORACLE, with about nine hundred users, several thousand lines of PL/SQL feeding regulatory returns, three experienced ORACLE administrators,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
and nine months to go live.
[[T09 chart | id=S51 | text="Northbrook Water: keep ORACLE 4.00" | motion="bars grow for five combined options; 'Keep ORACLE on OpenShift in a public cloud' rises to 4.00, well clear; an amber flag 'support score 3: written IBM position needed' pins to it" | beats=1.5;3.0 | est="9:11.3-9:31.2 (20 s)"]]
With the default weights, keeping ORACLE on OpenShift in a public cloud scores 4.00, well clear of the rest,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
because it avoids a rewrite on the critical path. Its support score is only three,
[[+ step=3 | motion="highlight moves to the element just named; next label slides in"]]
because the exact ORACLE hosting service on Azure still needs a written IBM position.
[[T14 timeline | id=S52 | text="Northbrook Water's plan" | steps="Upgrade on ORACLE now; Re-run the scoring in 2 years" | motion="line draws; two milestones pop; '2 years' bar fills" | beats=1.5 | est="9:31.2-9:37.8 (7 s)"]]
A sensible plan is to upgrade on ORACLE now and re-run the scoring in two years.

[[T04 architecture | id=S53 | text="Kestrel Moor Networks (synthetic)" | tag="Synthetic example" | motion="profile card: regulated energy network operator; 600 users; on DB2; own accredited data centres; vetted administrators; security weight raised to 25 with a dial animation" | beats=1.5;3.0 | est="9:37.8-9:51.0 (13 s)"]]
**NARRATION:** Kestrel Moor Networks is an invented regulated energy network operator with about six hundred users, already on DB2.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
Its data must stay in its own accredited data centres, with vetted administrators.
[[T08 metric | id=S54 | text="DB2 on premises 4.40. Public cloud 3.05." | motion="lead counter ticks to 4.40 (blue); two public cloud counters tick to 3.05 each and flash 'tie'" | beats=1.0;2.5 | sfx=tick | est="9:51.0-10:05.9 (15 s)"]]
Security is raised to a weight of twenty-five, and DB2 in its own cluster on premises scores 4.40.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
The two public cloud options tie lower down, at 3.05, and that's where sensitivity testing earns its keep.
[[KT kinetic | id=S55 | text="Cloud first points the wrong way." | motion="arrow icon spins and points away; words stack" | sfx=tick | est="10:05.9-10:11.3 (5 s)"]]
This is the organisation where a cloud first policy points the wrong way.

[[T09 chart | id=S56 | text="Calder Vale Facilities: IBM-managed 3.90" | tag="Synthetic example" | motion="profile chip: 250 users, 2 people in IT, no DBA; skills weight 20, timeline 15; bars grow: IBM-managed 3.90 first, SQL SERVER on a Microsoft-managed database 3.50 second" | beats=1.5;3.0 | est="10:11.3-10:29.9 (19 s)"]]
**NARRATION:** Calder Vale Facilities has about two hundred and fifty users and two people in IT, with no database administrator.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
Skills weigh twenty and timeline fifteen. The IBM-managed service comes first at 3.90, with SQL SERVER on a Microsoft-managed database a credible fallback at 3.50.

[[T15 challenger | id=S57 | who=[SPANISH CHALLENGER] | text="Three different winners. Which one is right?" | voice="Gemini Leda (provisional)" | motion="avatar chip slides in from the left; speech bubble; music dips" | est="10:29.9-10:33.6 (4 s)"]]
**[SPANISH CHALLENGER]:** Three different winners, so which one is right?

[[T07 comparison | id=S58 | pip=Mark | text="Three organisations, three answers" | cols="Northbrook Water; Kestrel Moor Networks; Calder Vale Facilities" | rows="First choice: keep ORACLE 4.00 / DB2 on premises 4.40 / IBM-managed 3.90; Open item: Azure ORACLE hosting / public cloud tie at 3.05 / written IBM confirmation" | motion="Mark PiP lower right; three columns slide in; every first-choice cell carries an amber 'to confirm' pin" | beats=1.5;3.0 | est="10:33.6-10:49.7 (16 s)"]]
**NARRATION:** All three are right, each for its own organisation.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
And every first choice still carried an open item that needed written confirmation from IBM.

---

## 8. Bad reasons and pitfalls

[[CW chapter_wipe | id=S59 | chapter=8 | text="Chapter 8 - Bad reasons and pitfalls" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="10:49.7-10:50.3 (1 s)"]]
[[T13 checklist | id=S60 | text="Reasons that are not enough" | items="We have always used it: scores on skills and migration only; It comes free with the suite: an entitlement is not a zero cost; Managed services mean no DBA: tuning, indexes, restore tests remain yours" | motion="reason cards appear one by one, each stamped 'not enough' in amber" | sfx=tick | est="10:50.3-11:27.5 (37 s)"]]
**NARRATION:** Some reasons for choosing a platform come up often, and none is sufficient on its own.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
We have always used it is a real advantage, and it scores on skills and migration,
[[+ step=3 | motion="highlight moves to the element just named; next label slides in"]]
but it doesn't replace scoring the rest.
[[+ step=4 | text="Free with the suite: an entitlement is not a zero cost"]]
It comes free with the suite confuses an entitlement with a zero cost, because operating, skilling and recovery all cost money,
[[+ step=5 | motion="highlight moves to the element just named; next label slides in"]]
and entitlements carry conditions in your contract.

[[+ step=6 | text="No DBA needed: ownership stays with you"]]
**NARRATION:** Managed services mean no database administrator is another. Managed services remove infrastructure tasks, not database ownership.
[[PH photo | id=S61 | text="Tuning, indexes, data quality, restore tests: yours" | photo="Full-bleed: database administrator's hands on a keyboard, monitor blurred" | kw="hands keyboard database; dba typing" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%" | est="11:27.5-11:32.1 (5 s)"]]
Query tuning, indexes, data quality, security and restore testing remain yours.

[[T10 risk_heatmap | id=S62 | text="Pitfalls after sign-off" | motion="5x5 likelihood-impact grid fades in; three risk dots drop in as named: IBM-managed without a customisation inventory; database in a data centre, OpenShift in a public cloud (latency); non-production left out of the cost model; dots pulse" | illustrative=true | beats=1.5;3.0;4.5 | est="11:32.1-11:53.2 (21 s)"]]
**NARRATION:** After sign-off, the same pitfalls keep surfacing. Teams choose the IBM-managed service without a customisation inventory.
[[+ step=2 | text="Split sites: measure round-trip latency first"]]
They put the database in a data centre and OpenShift in a public cloud, and only then measure the round-trip latency.
[[+ step=3 | text="Non-production missing: flatters customer-managed options"]]
They leave non-production out of the cost model, which flatters the customer-managed options.
[[KT kinetic | id=S63 | text="Cheap to prevent before signing." | motion="words stack; pen icon" | sfx=tick | est="11:53.2-11:56.9 (4 s)"]]
Each is cheap to prevent before signing.

---

## 9. Questions for the steering group

[[CW chapter_wipe | id=S64 | chapter=9 | text="Chapter 9 - Questions for the steering group" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="11:56.9-11:57.5 (1 s)"]]
[[T13 checklist | id=S65 | text="Ready to sign?" | items="Compatibility report for our exact versions, saved on decision day; Engine change: a separate, budgeted project?; Engine-specific objects counted; Full-size trial migration, timed; Recovery objectives proved in a timed test; Where every copy of our data sits; What it would take to leave in five years" | motion="questions appear one by one; evidence ticks draw on as each is asked" | sfx=tick | est="11:57.5-12:42.2 (45 s)"]]
**NARRATION:** Before anyone signs, the steering group should answer these questions with evidence, not opinion.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
Where is the compatibility report for our exact versions, saved on the day we decided?
[[+ step=3 | text="Engine change: separate project?"]]
Does the plan change the database engine, and if so, is that a separate, budgeted project?
[[+ step=4 | text="Objects counted; trial migration timed"]]
How many engine-specific objects and stored queries have we counted? Have we migrated a full-size copy in a trial, and how long did it take?
[[+ step=5 | text="Recovery proved; data locations; exit in five years"]]
Have we proved our recovery objectives in a timed test? Where does every copy of our data sit? And what would it take to
[[+ step=6 | motion="highlight moves to the element just named; next label slides in"]]
leave in five years?

[[T08 metric | id=S66 | text="More than 3 unanswered = not ready" | motion="counter of unanswered questions ticks 1, 2, 3, 4; at 4 the 'sign' button greys out" | beats=1.0;2.0 | sfx=tick | est="12:42.2-12:48.8 (7 s)"]]
**NARRATION:** If more than three of those questions have no evidence-based answer, the decision isn't ready.

[[T15 challenger | id=S67 | who=[FRENCH CHALLENGER] | text="Already chosen. Too late to check?" | voice="Gemini Puck (provisional)" | motion="avatar chip slides in from the right; speech bubble; music dips" | est="12:48.8-12:54.1 (5 s)"]]
**[FRENCH CHALLENGER]:** We've already chosen a platform, so is it too late to check?

[[PH photo | id=S68 | pip=Mark | text="Explain why to the board" | photo="Full-bleed: empty boardroom with long table and chairs, soft light" | kw="empty boardroom; board room table" | src="Pexels or Unsplash" | motion="slow push-in; caption: every 'to confirm' item gets an owner and a date" | est="12:54.1-13:12.3 (18 s)"]]
**NARRATION:** It's never too late to check. Applied honestly, the method either confirms your decision or overturns it,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
and either way you can explain why to the board. Then give every item marked to confirm an owner and a date.

---

## 10. Close

[[CW chapter_wipe | id=S69 | chapter=10 | text="Close" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="13:12.3-13:12.9 (1 s)"]]
[[T13 checklist | id=S70 | text="Three takeaways" | items="Two decisions, scored separately; Constraints first; Weights first, evidence for every number" | motion="summary card; each takeaway ticks as spoken; progress ring fills" | sfx=tick | est="13:12.9-13:24.9 (12 s)"]]
**NARRATION:** There are two decisions, and you score them separately.
[[+ step=2 | text="Constraints first"]]
Apply the constraints before the scores.
[[+ step=3 | text="Weights first, evidence for every number"]]
Agree the weights first, and show evidence for every number.
[[T02 presenter | id=S71 | slot=[MARK ON SCREEN] | layout=full frame, call to action | text="The guide: Choosing the Right Platform for Maximo Application Suite 9.2" | next="Next in the series: Sizing Maximo Application Suite 9.2 on Azure" | motion="gentle push-in; guide card (title only) slides in; website card 'scaitechs.com'; series card (title only, no episode number) at 3.0 s" | beats=1.0;3.0;5.5 | est="13:24.9-13:44.0 (19 s)"]]
The guide Choosing the Right Platform for Maximo Application Suite 9.2 has the combination matrix, the responsibility table and every scoring example.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
The article on the topic page at scaitechs.com has the full detail.

[[EC end_card | id=S72 | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | contact="info@scaitechs.com; UK landline (house end card)" | pointers="Sizing Maximo Application Suite 9.2 on Azure; Choosing the Maximo Database on Azure" | disclaimer="General information only, not professional advice. SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice. All companies, people, sites and figures in the examples are synthetic." | ai_notice="Mark is an AI-generated presenter. The voice is synthetic." | motion="end card elements slide in staggered; music rises after the last word" | beats=1.5;3.0 | est="13:44.0-14:04.6 (21 s)"]]
**NARRATION:** This video is general information only, not professional advice. SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice. All companies, people,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
sites and figures in the examples are synthetic. The presenter and the voice are AI-generated,
[[+ step=3 | motion="highlight moves to the element just named; next label slides in"]]
so always validate with the vendor's documentation and your own testing.

---

## Data payloads (YAML, keyed by scene id)

```yaml
data:
  S13:   # T06, colours as in the guide's combination matrix (check exact cells in Guide 07 v2.1)
    columns: ["On premises", "Azure Red Hat OpenShift", "Red Hat OpenShift Service on AWS", "Self-managed OpenShift in a public cloud", "IBM-managed"]
    rows: ["DB2 in cluster", "DB2 on VMs", "ORACLE", "SQL SERVER"]
    legend: {green: "a public IBM, Microsoft, AWS or Red Hat source describes the combination", amber: "ask IBM in writing; file the answer"}
  S18:   # T07, from the script
    columns: ["H1 IBM-managed", "H2 Azure Red Hat OpenShift", "H3 Red Hat OpenShift Service on AWS", "H4 On premises", "H5 Partner-hosted"]
    rows:
      - ["Runs the platform", "IBM", "Microsoft and Red Hat", "AWS and Red Hat", "You", "Partner"]
      - ["Runs the suite", "IBM", "You", "You", "You", "Partner (under contract)"]
  S26:   # T06, from the script
    columns: ["Provider", "Customer"]
    rows:
      - ["Cluster platform", "yes", "-"]
      - ["Applications and third-party operators (incl. DB2 operator)", "-", "yes"]
      - ["Maximo Application Suite", "-", "yes"]
      - ["Customer data and backups", "-", "yes"]
      - ["Restore tests", "-", "yes"]
  S35:   # T12, illustrative ORACLE data-dictionary count (schema is a placeholder)
    code: |
      SELECT object_type, COUNT(*)
        FROM all_objects
       WHERE owner = '<MAXIMO_SCHEMA>'
         AND object_type IN ('PROCEDURE','FUNCTION','PACKAGE','TRIGGER','VIEW')
       GROUP BY object_type;
      -- plus saved queries and integration SQL stored in Maximo tables
  S41:   # T09, weights from the script
    bars:
      - {label: Control, value: 15}
      - {label: "Cost profile", value: 15}
      - {label: Skills, value: 15}
      - {label: Compliance, value: 15}
      - {label: "Upgrade cadence", value: 10}
      - {label: Integration, value: 15}
      - {label: "Data residency", value: 15}
  S42:   # T12 worksheet; per-criterion scores are illustrative, the total 360 and 3.60 are the script's
    code: |
      criterion         weight  score  product
      control             15      3      45
      cost profile        15      4      60
      skills              15      4      60
      compliance          15      4      60
      upgrade cadence     10      3      30
      integration         15      4      60
      data residency      15      3      45
      total              100            360   ->  360 / 100 = 3.60
    note: "individual scores illustrative; sum and result from the script"
  S43:   # T08, from the script
    counters:
      - {label: "H4 On premises", value: 3.65}
      - {label: "H2 Azure Red Hat OpenShift", value: 3.60}
      - {label: "H3 Red Hat OpenShift Service on AWS", value: 3.60}
  S51:   # T09, from the script (synthetic)
    bars:
      - {label: "Keep ORACLE on OpenShift in a public cloud", value: 4.00, colour: blue, flag: "support score 3: written IBM position needed"}
    note: "other four options lower; values in the guide"
  S54:   # T08, from the script (synthetic)
    counters:
      - {label: "DB2 in own cluster on premises", value: 4.40}
      - {label: "Public cloud option A", value: 3.05}
      - {label: "Public cloud option B", value: 3.05}
  S56:   # T09, from the script (synthetic)
    bars:
      - {label: "IBM-managed service", value: 3.90, colour: blue}
      - {label: "SQL SERVER on a Microsoft-managed database", value: 3.50}
  S62:   # T10, qualitative placement, illustrative
    risks:
      - {label: "IBM-managed without a customisation inventory", x: 5, y: 3}
      - {label: "Database in a data centre, OpenShift in a public cloud", x: 4, y: 4}
      - {label: "Non-production left out of the cost model", x: 3, y: 4}
```

## Self-check against Visual Standard v3 (generated by j09_validate.py) - v3.1 re-run, presenter Mark

| # | Rule (Visual Standard v3, long format) | Required | This file | Result |
|---|---|---|---|---|
| 1 | Narration identical to source (turns, order, words) | 0 differences | 39/39 turns, 0 differences | PASS |
| 2 | Speaker labels use presenter / [FRENCH or SPANISH CHALLENGER] | 0 | 0 legacy labels | PASS |
| 3 | Runtime (long 10 to 14.5 min) | 10:00 to 14:30 | 14:04.6 | PASS |
| 4 | Max seconds with no visual change | <= 12 s | 10.4 s (at 12:20.2) | PASS |
| 5 | Max static seconds in first 30 s | <= 4 s | 3.7 s | PASS |
| 6 | Hook: first visual + spoken line within 5 s | T01 at 0 s, speech < 5 s | T01 at 0.0 s; speech at 0.0 s | PASS |
| 7 | Title slide within 5 to 8 s of start, max 4 s | start <= 8 s, <= 4 s | 0:03.7 2.5 s | PASS |
| 8 | Animated diagrams that build (T04, T05, T10) | >= 4 | 6 | PASS |
| 9 | Animated charts or counters (T08, T09) | >= 3 | 8 | PASS |
| 10 | Photos or B-roll (licence-safe) | >= 6 | 10 | PASS |
| 11 | Code / SQL highlight panels (T12) | >= 2 | 2 | PASS |
| 12 | Comparison tables or matrices (T06, T07) | >= 2 | 7 | PASS |
| 13 | Timeline or process animations (T14) | >= 1 | 4 | PASS |
| 14 | Kinetic typography key points (KT) | >= 6 | 6 | PASS |
| 15 | Picture-in-picture presenter moments | >= 3 | 5 | PASS |
| 16 | Challenger question cards (T15) | >= 2 | 5 | PASS |
| 17 | Distinct layout templates (T01-T15) | >= 8 | 15 (T01, T02, T03, T04, T05, T06, T07, T08, T09, T10, T11, T12, T13, T14, T15) | PASS |
| 18 | Same template twice in a row (chapter wipes ignored) | 0 | 0 | PASS |
| 19 | Largest template share of runtime | < 25% | T13 14.5% | PASS |
| 20 | Visual changes per minute (worst minute) | >= 6 | 10 (average 16) | PASS |
| 21 | Max gap between pattern interrupts | <= 75 s | 60 s | PASS |
| 22 | Every scene on screen at least 1.5 s (no zero-length scenes) | 0 | 0 short | PASS |
| 23 | Kinetic typography scenes max 6 s | 0 | 0 over | PASS |
| 24 | Kinetic typography max 6 words on screen | 0 | 0 over | PASS |
| 25 | Full-bleed photo / B-roll per chapter (close excluded) | every content chapter | 9/9 chapters | PASS |
| 26 | Lint: product names in full, DB names in capitals | clean | clean | PASS |
| 27 | Lint: no retired names or unapproved challenger names | none | none | PASS |

### v3.2 status (21 Dec 2026)
- Narration replaced word for word by script v2.3 (trimmed: v3.1 measured 15:01 with Azure, over the 15:00 cap; repo builder estimate now 13:58 incl. 8 s hold, was 14:44). Cue changes: S07 step 2 moved before "and run a weighted scoring method" and its "every step of the arithmetic" tag dropped; S13 step 2 now sits before "to the IBM-managed offerings"; S14 opens on "Manage isn't the whole suite"; S71 step 3 removed with the spoken next-video pointer (the S71 series card and the end card still show the next title). The self-check table below is the v3.1 run; its runtime row is superseded by the builder estimate.

### v3.1 status (peer review P3b, 21 Dec 2026)
- Resolved in v3.1: Mark introduces himself as Mark; spoken episode numbers and 'Guide 07 v2.1' removed; S06 gets two extra beats to keep the first 30 seconds moving; code panels labelled.
- Earlier OPEN POINT lines below are kept for history; where they conflict with this status, this status applies.

### Notes
- Every SCREEN card of script v2.1 is used (S05/S06, S12/S13/S15, S18/S19, S25/S26/S28/S30, S33/S34/S36, S40 to S46, S50 to S58, S60 to S62, S65/S66/S68, S70).
- "Derived from narration" scenes: none. Figures not in the script are labelled illustrative: per-criterion scores in S42 (the sum 360 and the result 3.60 are the script's), S27, S46, S62.
- OPEN POINT for Flavio: the first spoken line is "I'm Ada, an AI-generated presenter, and this is episode seven ...". The presenter is Mark, and narration must stay word for word, so this line needs a script revision (for example "I'm Mark, an AI-generated presenter, ...") before recording. The spoken episode number also stays in the audio; nothing on screen shows it. The spoken "Guide 07 v2.1" is shown on screen as the guide's title only.
