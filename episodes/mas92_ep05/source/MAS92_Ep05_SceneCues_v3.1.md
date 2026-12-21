---
peer_review: "v3.1, peer review P3b 21 Dec 2026: supersedes MAS92_Ep05_SceneCues_v3.0.md (1eUwlfiEPCV--504ZtXVuLVkUWOgwB458). Narration matches MAS92_Ep05_Script_v2.2.md; code and SQL panels labelled 'Illustrative, confirm for your release'; worked sizing cards labelled as synthetic planning values; fixes listed in PeerReview_MAS92_Ep05_v1.0.md."
clearance: public
title: MAS92_Ep05 scene-cue script v3.1 (Visual Standard v3)
source: MAS92_Ep05_Script_v2.2.md (narration taken from it word for word; Drive id in INDEX_PeerReview_Mark_MAS92_v1.0.md)
standard: SCAITECHS Video Visual Standard v3.0 (Google Doc 1BIXWjKjfh6n6vQV9igEocVCNI_J-6vxtkxPTyZ2a8DI)
style_reference: MAS92_Ep03_SceneCues_v3.0.md (Drive 1n43EXg1inRGZGlRQnsbHjkm69FbmneID), hand-built pilot
job: Job Queue D1 (day-run worker), 21 Dec 2026
author: Flavio Negri
method: "Automated pre-pass (gen_cues.py) used as a scaffold, then hand-built cue by cue from the script's own facts (pilot style); checked with j09_validate.py (presenter Mark). Narration is taken from the source by tool, never retyped. Stored as a new file; the source script is not changed. The Gemini visual rubric and the Claude frame check still apply before render."
review: "Hand-built after an automated pre-pass. Every ON SCREEN brief of the source is used; [ADA ON SCREEN] slots become [MARK ON SCREEN]. Matrix scores are the script's own; support labels follow the script. Code panels are illustrative with placeholders. All organisations are synthetic."
---

# Choosing the Maximo Database on Azure: DB2, ORACLE or SQL SERVER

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

## 0. Title and series banner

[[T01 hook_burst | id=S01 | text="The database decides first." | broll="Full-bleed B-roll: slow push along glowing storage arrays in a data centre, no logos" | kw="storage array lights; data centre storage" | src="Pexels or Pixabay video" | motion="B-roll push-in from frame 1; words punch in; three cylinder icons DB2 (blue), ORACLE (red), SQL SERVER (slate) pop in a row at 2.4 s" | beats=0.8;1.6;2.4;3.2 | sfx=whoosh | est="0:00.0-0:03.7 (4 s)"]]
**NARRATION:** Moving to Maximo Application Suite nine point two.
[[TS title_slide | id=S02 | text="Choosing the Maximo Database on Azure" | series="Moving to Maximo Application Suite 9.2" | subtitle="DB2, ORACLE or SQL SERVER" | motion="house-style title slide; elements slide in staggered 0.1 s; SCAITECHS logo" | beats=1.2;2.4 | est="0:03.7-0:06.2 (2 s)"]]
Choosing the Maximo database on Azure.
[[KT kinetic | id=S03 | text="DB2, ORACLE or SQL SERVER?" | motion="three words punch in, each in its technology colour" | beats=1.0 | est="0:06.2-0:09.1 (3 s)"]]
D B two, Oracle or SQL Server.

---

## 1. Why the database comes first

[[CW chapter_wipe | id=S04 | chapter=1 | text="Chapter 1 - Why the database comes first" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="0:09.1-0:09.7 (1 s)"]]
[[T02 presenter | id=S05 | slot=[MARK ON SCREEN] | layout=split, Mark left, standing by the desk, tablet in hand; right half: order cards | lower_third="Mark, AI presenter, SCAITECHS Academy + AI-presenter label (4 s)" | text="Cluster first, database later?" | motion="camera zooms from full body to close-up; on the right two cards 'Cluster' then 'Database' swap places on 'backwards'" | beats=0.5;2.0;4.0 | est="0:09.7-0:18.8 (9 s)"]]
**MARK:** Most cloud designs start with the cluster
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
and treat the database as a detail.
[[+ step=3 | text="Backwards: database first" | motion="cards swap with a flip"]]
For Maximo Manage, that order is backwards.
[[T04 architecture | id=S06 | text="What the database decides" | motion="central database icon; four tiles light up around it as named: Recovery, Licences, Reporting, Migration effort; connectors draw as flowing dashed lines" | beats=1.0;2.0;3.0;4.0 | est="0:18.8-0:26.6 (8 s)"]]
The database decides your recovery time,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
your licence bill, your reporting options and how
[[+ step=3 | motion="highlight moves to the element just named; next label slides in"]]
hard the migration will be.

[[T14 timeline | id=S07 | text="This episode" | steps="Every hosting option; Four realistic options; Decision matrix; Five synthetic failures" | motion="line draws; milestones pop as named; 'now' marker slides" | beats=1.5;3.0;4.5;6.0 | est="0:26.6-0:45.7 (19 s)"]]
**NARRATION:** In this episode we compare every way
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
to host the Maximo Manage database on Azure, narrow them to four realistic options, score them in a decision matrix,
[[+ step=3 | motion="highlight moves to the element just named; next label slides in"]]
and walk through five synthetic failures that show what goes wrong when the choice is made by default.

[[T15 challenger | id=S08 | who=[FRENCH CHALLENGER] | text="Microsoft shop: isn't it obviously Azure SQL?" | voice="Gemini Puck (provisional)" | motion="avatar chip slides in from the right with speech bubble; music dips" | est="0:45.7-0:50.2 (5 s)"]]
**[FRENCH CHALLENGER]:** We're a Microsoft shop. Isn't the answer obviously Azure SQL?

[[T03 pip | id=S09 | pip=Mark | main="three Azure SQL cards: Azure SQL Database, Azure SQL Managed Instance, SQL SERVER on VMs; one card gets a red 'not supported' stamp" | text="Which Azure SQL?" | motion="Mark PiP lower right; cards fan out; stamp lands on 'One of them isn't supported'" | beats=1.5;3.0 | est="0:50.2-0:56.4 (6 s)"]]
**MARK:** It depends which Azure SQL you mean. One of them isn't supported at all.
[[PH photo | id=S10 | text="Start with the rules" | photo="Full-bleed: open rulebook or binder on a desk with a pen, soft light" | kw="rule book desk; binder documents pen" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%; caption lower left" | est="0:56.4-0:58.5 (2 s)"]]
Let's start with the rules.

---

## 2. Two rules before any option

[[CW chapter_wipe | id=S11 | chapter=2 | text="Chapter 2 - Two rules before any option" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="0:58.5-0:59.1 (1 s)"]]
[[T05 migration_path | id=S12 | text="Rule 1: no platform change inside the upgrade" | from="Maximo 7.6.1.x on ORACLE" | to="Maximo Manage 9.2 on DB2" | motion="from card left, to card right; arrow draws and is crossed out in red; two separate migration paths then draw: before the upgrade (on Maximo 7.6.1) or after it (on Manage 9.2)" | beats=1.5;3.0 | est="0:59.1-1:21.0 (22 s)"]]
**NARRATION:** Rule one. IBM does not support changing the database platform during the upgrade. Its own example is Oracle to D B two.
[[+ step=2 | text="Different database = separate migration: before (Maximo 7.6.1) or after (Manage 9.2)"]]
If you want a different database, that's a separate migration, done either before the upgrade, on Maximo seven point six point one,
[[+ step=3 | motion="highlight moves to the element just named; next label slides in"]]
or after it, on Manage nine point two.

[[T06 matrix | id=S13 | text="Rule 2: same three database families" | cols="DB2; ORACLE; SQL SERVER" | rows="Maximo Asset Management; Maximo Manage 9.2" | motion="three database icons pop; ticks fill both rows with stagger" | beats=1.0;2.0 | est="1:21.0-1:33.0 (12 s)"]]
**NARRATION:** Rule two. Maximo Manage supports the same three database families as before: D B two, Oracle and SQL Server. So on Azure,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
the real question isn't which engine.
[[KT kinetic | id=S14 | text="Not which engine. Which hosting model." | motion="'which engine' crossed out; 'which hosting model' slides in blue" | sfx=tick | est="1:33.0-1:36.7 (4 s)"]]
It's which hosting model of each engine is supported.

[[T13 checklist | id=S15 | text="Four labels" | items="Supported (IBM); Tested and supported (per Microsoft); To confirm with IBM; Not supported" | motion="legend chips appear one by one in green, teal, amber and red; tick draws on each" | sfx=tick | est="1:36.7-1:52.0 (15 s)"]]
**NARRATION:** We use four labels throughout. Supported, where an IBM document says so.
[[+ step=2 | text="Tested and supported (per Microsoft)"]]
Tested and supported, where Microsoft states that it and IBM tested it.
[[+ step=3 | text="To confirm with IBM; Not supported"]]
To confirm with IBM, where no public statement exists. And not supported.
[[PH photo | id=S16 | text="The SPCR has the final word on versions" | photo="Full-bleed: printed compatibility report pages fanned on a desk, text unreadable" | kw="printed report pages desk; documents fanned" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 107%; caption 'Generate it for your exact release'" | est="1:52.0-2:01.1 (9 s)"]]
The Software Product Compatibility Report, the S P C R, has the final word on versions. Generate it for your exact release.

---

## 3. The shortlist: in and out

[[CW chapter_wipe | id=S17 | chapter=3 | text="Chapter 3 - The shortlist: in and out" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="2:01.1-2:01.7 (1 s)"]]
[[T07 comparison | id=S18 | text="Every way to host the Manage database on Azure" | rows="Azure SQL Database (single or elastic pool); SQL database in Microsoft Fabric; ORACLE Autonomous Database (Database@Azure); DB2U in the cluster; DB2 on Azure VMs; ORACLE on VMs or ORACLE Database@Azure; SQL SERVER: Managed Instance or VMs" | motion="table builds row by row; rows that leave slide off right with a red label" | beats=1.0 | est="2:01.7-2:38.5 (37 s)"]]
**NARRATION:** Here's the full list.
[[+ step=2 | text="Azure SQL Database: excluded (not supported for the suite)" | motion="row slides off right with red label"]]
Azure SQL Database, single or elastic pool: excluded. Microsoft's own architecture page says it isn't supported for the suite.
[[+ step=3 | motion="highlight moves to the element just named; next label slides in"]]
It's the most tempting option for a Microsoft shop, and the one to drop first.
[[+ step=4 | text="Keep it for reporting marts, not for Manage"]]
Keep it for reporting marts, not for Manage.

[[+ step=5 | text="SQL database in Microsoft Fabric: not a Manage database" | motion="row slides off right"]]
**NARRATION:** SQL database in Microsoft Fabric is out too. It shares the engine family Microsoft lists as unsupported, and it's built for small software-as-a-service apps.
[[+ step=6 | text="ORACLE Autonomous Database: avoid" | motion="row slides off right with amber label 'community reports: not supported'"]]
On Oracle Database at Azure, avoid Autonomous Database, which the community reports as not supported for Manage.

[[T04 architecture | id=S19 | text="Four realistic options" | motion="four numbered cards drop into a 2x2 grid as named: 1 DB2U in the cluster; 2 DB2 on Azure VMs; 3 ORACLE on VMs or ORACLE Database@Azure; 4 SQL SERVER: Managed Instance or VMs" | beats=1.5;3.0;4.5;6.0 | est="2:38.5-2:58.3 (20 s)"]]
**NARRATION:** That leaves four realistic options. D B two inside the OpenShift cluster through the D B two U operator.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
D B two on Azure virtual machines. Oracle, on virtual machines or Oracle Database at Azure. And SQL Server,
[[+ step=3 | motion="highlight moves to the element just named; next label slides in"]]
as Azure SQL Managed Instance or on virtual machines.

[[T15 challenger | id=S20 | who=[SPANISH CHALLENGER] | text="Which has the strongest support statement?" | voice="Gemini Leda (provisional)" | motion="avatar chip slides in from the left; speech bubble; music dips" | est="2:58.3-3:02.0 (4 s)"]]
**[SPANISH CHALLENGER]:** Which of those has the strongest support statement?

[[T06 matrix | id=S21 | pip=Mark | text="Support labels for the four options" | cols="DB2U in cluster; DB2 on VMs; ORACLE on VMs or Database@Azure; Managed Instance; SQL SERVER on VMs" | rows="Support label" | motion="Mark PiP lower right; cells pop with stagger: green 'Supported (IBM)', teal 'Tested and supported (per Microsoft)', amber 'To confirm with IBM'" | beats=1.5;3.0;4.5 | est="3:02.0-3:11.6 (10 s)"]]
**NARRATION:** Two. IBM documents the D B two U operator for Manage. Microsoft states that it and IBM tested and support Managed Instance.
[[PH photo | id=S22 | text="VM hosting models: confirm with IBM" | photo="Full-bleed: rows of identical server blades with amber lights, close-up" | kw="server blades close up; blade servers lights" | src="Pexels or Pixabay" | motion="slow pan; amber caption slides in" | est="3:11.6-3:19.8 (8 s)"]]
Every virtual machine option runs a supported engine, but the hosting model itself is still one to confirm with IBM.

---

## 4. DB2 in the cluster or on virtual machines

[[CW chapter_wipe | id=S23 | chapter=4 | text="Chapter 4 - DB2 in the cluster or on VMs" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="3:19.8-3:20.4 (1 s)"]]
[[T04 architecture | id=S24 | text="DB2U across three availability zones" | motion="OpenShift cluster draws across zones 1, 2 and 3; a dedicated DB2 worker pool appears in zone 1; disks attach to that node" | beats=1.5;3.0 | est="3:20.4-3:51.4 (31 s)"]]
**NARRATION:** D B two U is IBM's default path and the most automated.
[[+ step=2 | text="Uses the DB2 entitlement in the suite: check your contract"]]
It also uses the D B two entitlement in the suite, so check your contract. But it has one weakness that most designs miss.
[[+ step=3 | text="Node fails: the DB2 pod does not move" | motion="zone 1 node greys out; DB2 pod tries to move and bounces back"]]
When a node fails, the D B two pod doesn't move to another node, because of how stateful workloads and disk attachments behave.
[[+ step=4 | text="A zonal premium disk can't follow the pod" | motion="disk icon locks to zone 1 with a padlock"]]
And a premium disk on a zonal machine can't follow the pod into another zone.

[[PH photo | id=S25 | text="A light-rail operator: database node lost at 02:10" | tag="Synthetic example" | photo="Full-bleed: tram or light-rail depot at night under floodlights, no logos, no people" | kw="tram depot night; light rail night" | src="Pexels or Pixabay" | motion="Ken Burns pan; scenario card slides up" | est="3:51.4-3:58.5 (7 s)"]]
**NARRATION:** In one synthetic example, a database worker node failed at ten past two in the morning.
[[T08 metric | id=S26 | text="Down 02:10 to 05:40: 3 h 30 min" | motion="clock counter runs 02:10 to 05:40; outage bar grows to '3 h 30 min' in red" | beats=1.0;2.5 | sfx=tick | est="3:58.5-4:04.7 (6 s)"]]
Manage stayed down until twenty to six. The night shift couldn't close safety-critical work orders.
[[T11 pitfall | id=S27 | text="Pitfall: the test only deleted the pod" | fix="Fix: HADR standby in a second zone; tested takeover runbook; a test that powers off the node" | motion="warning icon shakes once; pod restarts on the same healthy node with a hollow green tick; card flips to blue 'Fix'" | beats=2.0;4.0 | est="4:04.7-4:24.1 (19 s)"]]
The resilience test before go-live had only deleted the pod, which restarted on the same healthy node, so it proved nothing.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
The fix was an H A D R standby in a second zone, a tested takeover runbook,
[[+ step=3 | motion="highlight moves to the element just named; next label slides in"]]
and a new test that powers off the node.

[[T04 architecture | id=S28 | text="DB2 on Azure VMs: HADR topology" | motion="primary DB2 VM in zone 1; principal standby in zone 2 (NEARSYNC); auxiliary standby in a second region (SUPERASYNC); Pacemaker icon; internal load balancer with a virtual IP feeding Manage; nodes draw as named" | beats=1.5;3.0;4.5;6.0 | est="4:24.1-4:42.7 (19 s)"]]
**NARRATION:** D B two on virtual machines takes the database out of the cluster. A primary in one zone, a standby in another,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
Pacemaker for automatic takeover, a load balancer holding the virtual address, and an auxiliary standby in a second region for disaster recovery.
[[T12 code | id=S29 | text="HADR roles and sync modes (illustrative)" | lang=shell | motion="terminal panel; HADR settings lines type in; NEARSYNC and SUPERASYNC highlight in turn" | illustrative=true | beats=2.0 | label="Illustrative, confirm for your release" | est="4:42.7-4:52.7 (10 s)"]]
It's proven, and its lifecycle is independent of OpenShift upgrades.
[[+ step=2 | text="The price: skills for Pacemaker, HADR and patching" | motion="three owner chips pop with question marks"]]
The price is skills: someone must own Pacemaker, H A D R and patching.

[[T15 challenger | id=S30 | who=[FRENCH CHALLENGER] | text="And the entitlement covers those VMs?" | voice="Gemini Puck (provisional)" | motion="avatar chip slides in from the right; speech bubble; music dips" | est="4:52.7-4:56.0 (3 s)"]]
**[FRENCH CHALLENGER]:** And the entitlement covers those virtual machines?

[[T03 pip | id=S31 | pip=Mark | main="licence document icon; 'DB2 Standard Edition: per-server cap (previous release)'; standby icons with question marks" | text="Standby counting: not stated" | motion="Mark PiP lower right; question marks pop on each standby" | est="4:56.0-5:07.5 (12 s)"]]
**NARRATION:** That's a question for IBM. The licensing document for the previous release caps D B two Standard Edition per server,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
and how standbys are counted isn't stated.
[[KT kinetic | id=S32 | text="Get it in writing." | motion="pen signs a line under the words" | sfx=tick | est="5:07.5-5:09.2 (2 s)"]]
Get it in writing.

---

## 5. ORACLE on Azure

[[CW chapter_wipe | id=S33 | chapter=5 | text="Chapter 5 - ORACLE on Azure" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="5:09.2-5:09.8 (1 s)"]]
[[T07 comparison | id=S34 | text="ORACLE on Azure: two routes" | left="ORACLE on Azure VMs" | right="ORACLE Database@Azure" | rows="High availability: Data Guard, observer in a third zone / Exadata or Base Database Service (tick); Autonomous (cross)" | motion="two panels slide in; Data Guard arrows animate; Autonomous row gets a red cross" | beats=1.5;3.0 | est="5:09.8-5:31.3 (22 s)"]]
**NARRATION:** For an Oracle estate, Oracle on Azure is the closest thing to a lift. No conversion, the same skills,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
and the upgrade stays the only big change.
[[+ step=3 | text="After IBM's written position" | motion="amber stamp lands on both panels"]]
Use virtual machines with Data Guard, or Oracle Database at Azure with the Exadata or Base Database services, after you have IBM's written position.

[[PH photo | id=S35 | text="A port operator: saving a work order takes 4 seconds" | tag="Synthetic example" | photo="Full-bleed: container port cranes at dusk, no logos" | kw="container port cranes dusk; shipping port" | src="Pexels or Pixabay" | motion="Ken Burns pan; scenario card slides up; spinner counts to 4 s" | est="5:31.3-5:40.8 (10 s)"]]
**NARRATION:** Two synthetic traps. A port operator bought fast disks with generous performance, and still waited four seconds to save a work order.
[[T09 chart | id=S36 | text="The VM cap, not the disks, set the speed" | motion="two bars grow: 'disk performance bought' tall, 'VM size disk cap' shorter; a red ceiling line drops at the VM cap; takeaway types in" | illustrative=true | beats=1.5;3.0 | est="5:40.8-5:49.1 (8 s)"]]
The virtual machine size had a lower disk cap than the disks, and redo logs shared a volume with data.
[[T13 checklist | id=S37 | text="The fix" | items="VM size with a higher disk cap; Constrained vCPU variant (no extra licences); Dedicated redo volume" | motion="items tick one by one; progress ring fills" | sfx=tick | est="5:49.1-5:59.0 (10 s)"]]
The fix: a size with a higher cap, a constrained V C P U variant to avoid extra licences, and a dedicated redo volume.

[[T08 metric | id=S38 | text="Two standbys. Zero licences budgeted." | motion="two counters: 'standbys built: 2' ticks up; 'standbys licensed: 0' stays red; delta arrow pulses" | beats=1.0;2.5 | sfx=tick | est="5:59.0-6:07.3 (8 s)"]]
**NARRATION:** And a food manufacturer passed technical review with two Oracle standbys, while the licence model counted only the primary.
[[T11 pitfall | id=S39 | text="Pitfall: licence model counted only the primary" | fix="Fix: count every standby and every non-production copy before sizing" | tag="Synthetic example: a food manufacturer" | motion="warning icon shakes once; calendar shows '3 months before go-live'; card flips to blue 'Fix'" | beats=2.0 | est="6:07.3-6:11.0 (4 s)"]]
The licence review caught it three months before go-live.
[[KT kinetic | id=S39b | text="Count every standby. Every copy." | motion="standby icons count up 1, 2, 3 beside the words" | sfx=tick | est="6:11.0-6:15.5 (5 s)"]]
Count every standby and every non-production copy before you size anything.

---

## 6. SQL SERVER and the update policy

[[CW chapter_wipe | id=S40 | chapter=6 | text="Chapter 6 - SQL SERVER and the update policy" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="6:15.5-6:16.1 (1 s)"]]
[[T04 architecture | id=S41 | text="Azure SQL Managed Instance for Manage" | motion="Managed Instance node in the centre; feature chips attach as named: managed patching, backups, zone redundancy, native mirroring into Microsoft Fabric" | beats=1.5;3.0;4.5 | est="6:16.1-6:25.6 (10 s)"]]
**NARRATION:** For a SQL Server estate, Managed Instance is the natural target: managed patching, backups, zone redundancy and native mirroring into Microsoft Fabric.
[[T06 matrix | id=S42 | text="Update policy: can you go back?" | cols="Can you go back?; Restore to boxed SQL SERVER?" | rows="SQL SERVER 2022 update policy; SQL SERVER 2025 update policy; Always-up-to-date update policy" | motion="table animates row by row; last row turns red" | beats=1.0;2.0 | est="6:25.6-6:40.1 (14 s)"]]
But one setting now matters more than any other: the update policy.
[[+ step=2 | text="Newer policy: one-way" | motion="one-way arrow draws down the rows"]]
Moving to a newer policy is one-way.
[[+ step=3 | text="Always-up-to-date: never to a boxed SQL SERVER" | motion="last row turns red"]]
And the Always-up-to-date policy restores only to another Always-up-to-date instance, never to a boxed SQL Server.

[[T12 code | id=S43 | text="Set the update policy in code (illustrative)" | lang=yaml | motion="editor panel; infrastructure-code snippet types in; the update-policy line highlights; a comment 'portal default: 2025; other tools: 2022' fades in" | illustrative=true | beats=2.0 | label="Illustrative, confirm for your release" | est="6:40.1-6:49.2 (9 s)"]]
**NARRATION:** The Azure portal now creates new instances with the twenty twenty-five policy by default, while other tools default to twenty twenty-two.
[[KT kinetic | id=S43b | text="Set the update policy in code." | motion="words punch in; code-brackets icon frames them" | sfx=tick | est="6:49.2-6:52.1 (3 s)"]]
Set it explicitly in your infrastructure code.

[[PH photo | id=S44 | text="A university estates team: no way back" | tag="Synthetic example" | photo="Full-bleed: university campus buildings at dusk, no signage" | kw="university campus dusk; campus buildings" | src="Pexels or Unsplash" | motion="Ken Burns pan; scenario card slides up" | est="6:52.1-6:57.9 (6 s)"]]
**NARRATION:** In a synthetic example, a university team chose Always-up-to-date to get Fabric mirroring.
[[T14 timeline | id=S45 | text="What happened" | steps="Chose Always-up-to-date for Fabric mirroring; IBM Support: reproduce on a certified version; No way back; Rebuilt the instance, reran the upgrade; Reporting via pipelines" | motion="line draws; milestones pop; the 'no way back' milestone pulses red" | beats=1.5;3.0;4.5 | est="6:57.9-7:12.4 (14 s)"]]
During acceptance, IBM Support asked for a defect to be reproduced on a certified version. There was no way back. They rebuilt the instance,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
reran the upgrade, and fed reporting through pipelines instead of mirroring.

[[T15 challenger | id=S46 | who=[SPANISH CHALLENGER] | text="So mirroring is risky?" | voice="Gemini Leda (provisional)" | motion="avatar chip slides in from the left; speech bubble; music dips" | est="7:12.4-7:14.4 (2 s)"]]
**[SPANISH CHALLENGER]:** So mirroring is risky?

[[T03 pip | id=S47 | pip=Mark | main="mirroring arrow from Managed Instance to Microsoft Fabric; two columns drop out of the stream: row-version columns, descriptions over 1 MB (truncated)" | text="Useful, but test it with your data" | motion="Mark PiP lower right; dropped items fall off the arrow in red" | beats=1.5;3.0 | est="7:14.4-7:24.8 (10 s)"]]
**NARRATION:** Mirroring is useful, but test it with your data. In another synthetic case, mirroring skipped row-version columns and truncated long descriptions over one megabyte.
[[T08 metric | id=S48 | text="50 key tables compared row by row" | motion="counter ticks 0 to 50; each tick fills a table icon; two mismatches flagged amber" | beats=1.0 | sfx=tick | est="7:24.8-7:30.1 (5 s)"]]
A row-by-row comparison of fifty key tables caught it during the reporting pilot.

---

## 7. The decision matrix

[[CW chapter_wipe | id=S49 | chapter=7 | text="Chapter 7 - The decision matrix" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="7:30.1-7:30.7 (1 s)"]]
[[T02 presenter | id=S50 | slot=[MARK ON SCREEN] | layout=full frame, Mark seated at the meeting table; matrix appears on the board behind | text="9 criteria. 6 options. Scores 1 to 5." | motion="gentle push-in; matrix outline draws on the board" | beats=1.0;3.0 | est="7:30.7-7:40.2 (10 s)"]]
**MARK:** The decision tree removes options that can't work. The matrix ranks what's left. Nine criteria, six options, scores from one to five.

[[T06 matrix | id=S51 | text="Decision matrix" | cols="DB2U in cluster; DB2 on VMs; ORACLE on VMs; ORACLE Database@Azure; Managed Instance; SQL SERVER on VMs" | rows="IBM support certainty; Low operations effort; HA and DR maturity; Low licence exposure; Reporting and Fabric integration; Lifecycle independent of OpenShift; Exit flexibility; Migration effort from SQL SERVER; Migration effort from ORACLE" | motion="columns appear one by one; criteria rows build top to bottom; cells fill pale to deep blue" | beats=1.0;2.0;3.0;4.0 | est="7:40.2-7:49.7 (10 s)"]]
**NARRATION:** The criteria are support certainty, operations effort, resilience, licence exposure, reporting, independence from OpenShift, exit flexibility, and migration effort from your source.

[[T09 chart | id=S52 | text="Profile A: Microsoft shop, SQL SERVER source" | motion="profile A weights slide in left; weighted bars grow; Managed Instance 4.35 rises clear; SQL SERVER on VMs 3.65 second" | beats=1.0;2.5 | est="7:49.7-8:00.1 (10 s)"]]
**NARRATION:** Profile A: a Microsoft shop with a SQL Server source. Managed Instance scores four point three five, well ahead of the rest. Clear answer.

[[T10 risk_heatmap | id=S53 | text="Profile B: ORACLE source, cost-driven" | motion="score band grid fades in; four option dots drop in one by one at 3.60, 3.50, 3.20 and 3.15; a bracket 'within half a point' draws around them and pulses" | beats=1.0;2.0;3.0;4.0 | est="8:00.1-8:24.5 (24 s)"]]
**NARRATION:** Profile B: an Oracle source, driven by cost. Now the top four options sit within half a point of each other.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
That's normal for an Oracle estate, and it means the matrix has done its job.
[[+ step=3 | text="Decide on: IBM's written support statement + real licence quotes"]]
The decision now rests on two facts you can obtain: IBM's written support statement for each hosting model, and real licence quotes.

[[T13 checklist | id=S54 | text="Three rules keep it honest" | items="No written IBM support: score 0, leave the matrix; No tested failover: resilience 2 at most; Licence scores from quotes, never list prices" | motion="rule cards appear one by one; tick draws on as spoken" | sfx=tick | est="8:24.5-8:40.6 (16 s)"]]
**NARRATION:** Three rules keep it honest. An option IBM won't confirm in writing leaves the matrix.
[[+ step=2 | text="No tested failover: resilience 2 at most"]]
An option without tested automatic failover scores two at most on resilience.
[[+ step=3 | text="Licence scores from quotes"]]
And licence scores come from quotes, never from prices found online.

[[T15 challenger | id=S55 | who=[FRENCH CHALLENGER] | text="Can I use your scores as they are?" | voice="Gemini Puck (provisional)" | motion="avatar chip slides in from the right; speech bubble; music dips" | est="8:40.6-8:44.3 (4 s)"]]
**[FRENCH CHALLENGER]:** Can I use your scores as they are?

[[PH photo | id=S56 | pip=Mark | text="Rescore with your own evidence" | photo="Full-bleed: design log notebook open beside a laptop, pen, shallow focus" | kw="notebook laptop pen desk; design notes" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%; caption lists: weights, scores, IBM answers" | est="8:44.3-8:54.6 (10 s)"]]
**MARK:** Use them as a starting point only. Rescore with your own evidence, and record the weights, scores and IBM answers in your design log.

---

## 8. Cost drivers and questions for IBM

[[CW chapter_wipe | id=S57 | chapter=8 | text="Chapter 8 - Cost drivers and questions for IBM" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="8:54.6-8:55.2 (1 s)"]]
[[KT kinetic | id=S58 | text="No prices. Only what drives them." | motion="price tag icon crossed out; words stack" | sfx=tick | est="8:55.2-9:00.2 (5 s)"]]
**NARRATION:** We don't quote prices. They change with region, agreement and negotiation.
[[T04 architecture | id=S59 | text="What drives the bill" | motion="cost driver icons appear in a grid, no figures: compute, standbys, licences, storage capacity, storage performance, backup retention, data transfer, DR environment, monitoring, reporting platform, rehearsal environments, people, extended support; each glows as named" | beats=1.0;2.0;3.0;4.0;5.0;6.0 | est="9:00.2-9:15.1 (15 s)"]]
What doesn't change is what drives the bill: compute sized for peaks, standby copies, licences counted under each vendor's cloud rules, storage performance,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
backup retention, rehearsal environments, people, and extended support while the decision drags on.

[[T07 comparison | id=S60 | text="Three habits for the cost model" | cols="Rehearsal; Steady state; DR test" | rows="One-off vs recurring; Exit price" | motion="three state columns slide in; one-off cells amber, recurring cells blue; 'price the exit' row slides in last" | beats=1.5;3.0 | est="9:15.1-9:28.7 (14 s)"]]
**NARRATION:** Model three states: rehearsal, steady state and a disaster recovery test. Separate one-off costs from recurring ones.
[[+ step=2 | text="Price the exit"]]
And price the exit, because an instance you can't restore elsewhere has a cost too.

[[T13 checklist | id=S61 | text="Written questions for IBM" | items="Entitlement scope; Per-server limits in 9.2; DB2 on VMs covered?; Standby counting; Non-production copies; Certified update policies; Mirroring and support; Hosting model in writing" | motion="questions tick one by one; progress ring fills" | sfx=tick | est="9:28.7-9:37.4 (9 s)"]]
**NARRATION:** Then send IBM the written questions: what the D B two entitlement covers, how standbys and test copies are counted,
[[PH photo | id=S62 | text="Hosting model: in writing" | photo="Full-bleed: envelope and signed letter on a desk, hands not shown" | kw="letter envelope desk; signed document" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%; caption slides in" | est="9:37.4-9:42.8 (5 s)"]]
which update policies are certified, and whether your exact hosting model is supported.

---

## 9. Close and end card

[[CW chapter_wipe | id=S63 | chapter=9 | text="Close" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="9:42.8-9:43.4 (1 s)"]]
[[T02 presenter | id=S64 | slot=[MARK ON SCREEN] | layout=full frame, Mark at the table, tablet raised | text="Evidence, not defaults" | motion="gentle push-in; keyword types under Mark" | beats=1.0;2.5 | est="9:43.4-9:49.2 (6 s)"]]
**MARK:** Choose the database before the cluster, and choose it with evidence, not defaults.

[[T13 checklist | id=S65 | text="Three takeaways" | items="Drop what is not supported; Test the failure, not the pod; Decide with IBM's answers and real quotes" | motion="summary card; each takeaway ticks as spoken; progress ring fills" | sfx=tick | est="9:49.2-10:00.3 (11 s)"]]
**NARRATION:** Drop what isn't supported.
[[+ step=2 | text="Test the failure, not the pod"]]
Test real failures: power off nodes and fail zones, don't just delete pods.
[[+ step=3 | text="Decide with IBM's answers and real quotes"]]
And decide with IBM's written answers and real quotes.
[[T02 presenter | id=S66 | slot=[MARK ON SCREEN] | layout=full frame, call to action | text="scaitechs.com: table, decision tree, matrix, checklist" | next="Next in the series: Choosing the Maximo Database on AWS" | motion="website card slides in; series card (title only, no episode number) slides in at 3.0 s" | beats=1.0;3.0 | est="10:00.3-10:13.2 (13 s)"]]
The full guide, with the comparison table, decision tree, matrix and selection checklist, is on the Sky Tecks website. Next in the series:
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
choosing the Maximo database on A W S.

[[EC end_card | id=S67 | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | contact="info@scaitechs.com; UK landline (house end card)" | pointers="Choosing the Maximo Database on AWS; Moving Maximo 7.6.1.2 from ORACLE to DB2: the pitfalls" | disclaimer="Indicative information only. Examples are synthetic. Support positions change: validate with the IBM SPCR, vendor documentation, your licence terms and your own testing. SCAITECHS LTD accepts no responsibility for errors or for decisions based on this content." | ai_notice="Mark is an AI-generated presenter. The voice is synthetic." | motion="end card elements slide in staggered; music rises after the last word" | beats=1.5;3.0 | est="10:13.2-10:23.9 (11 s)"]]
**NARRATION:** Thanks for watching. The presenter and voice in this video are AI-generated. Examples are synthetic;
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
always validate with the vendor's documentation and your own testing.

---

## Data payloads (YAML, keyed by scene id)

```yaml
data:
  S13:   # T06, from the script
    columns: [DB2, ORACLE, "SQL SERVER"]
    rows:
      - {row: "Maximo Asset Management", DB2: yes, ORACLE: yes, "SQL SERVER": yes}
      - {row: "Maximo Manage 9.2", DB2: yes, ORACLE: yes, "SQL SERVER": yes}
  S18:   # T07 shortlist, from the script
    rows:
      - {option: "Azure SQL Database (single or elastic pool)", status: "Excluded: not supported for the suite"}
      - {option: "SQL database in Microsoft Fabric", status: "Out: not a Manage database"}
      - {option: "ORACLE Autonomous Database (Database@Azure)", status: "Avoid: community reports not supported"}
      - {option: "DB2U in the cluster", status: "Shortlist"}
      - {option: "DB2 on Azure VMs", status: "Shortlist"}
      - {option: "ORACLE on VMs or ORACLE Database@Azure", status: "Shortlist"}
      - {option: "SQL SERVER: Managed Instance or VMs", status: "Shortlist"}
  S21:   # T06 support labels, from the script
    rows:
      - {option: "DB2U in cluster", label: "Supported (IBM)"}
      - {option: "Managed Instance", label: "Tested and supported (per Microsoft)"}
      - {option: "DB2 on VMs", label: "To confirm with IBM (hosting model)"}
      - {option: "ORACLE on VMs or Database@Azure", label: "To confirm with IBM (hosting model)"}
      - {option: "SQL SERVER on VMs", label: "To confirm with IBM (hosting model)"}
  S26:   # T08, from the script (synthetic)
    counters:
      - {label: "Node lost", value: "02:10"}
      - {label: "Manage back", value: "05:40"}
      - {label: "Outage", value: "3 h 30 min", colour: red}
  S29:   # T12 shell, illustrative (database name is a placeholder)
    code: |
      db2 get db cfg for <dbname> | grep -i HADR
        HADR_LOCAL_HOST   = <primary-zone1>
        HADR_TARGET_LIST  = <standby-zone2>|<aux-region2>
        HADR_SYNCMODE     = NEARSYNC      # principal standby, zone 2
      # auxiliary standby in a second region runs SUPERASYNC
  S36:   # T09, illustrative shape (no figures in the script)
    title: "VM disk cap vs disk performance bought (illustrative, relative)"
    bars:
      - {label: "Disk performance bought", value: 100}
      - {label: "VM size disk cap", value: 55, colour: red}
  S38:   # T08, from the script (synthetic)
    counters:
      - {label: "Standbys built", value: 2}
      - {label: "Standbys licensed", value: 0, colour: red}
  S42:   # T06, from the script
    columns: ["Can you go back?", "Restore to boxed SQL SERVER?"]
    rows:
      - {row: "SQL SERVER 2022 update policy", "Can you go back?": "n/a (baseline policy)", "Restore to boxed SQL SERVER?": "yes, to SQL SERVER 2022"}
      - {row: "SQL SERVER 2025 update policy", "Can you go back?": "no (one-way move)", "Restore to boxed SQL SERVER?": "yes, to SQL SERVER 2025"}
      - {row: "Always-up-to-date update policy", "Can you go back?": "no", "Restore to boxed SQL SERVER?": "no", colour: red}
    note: "cells checked against Microsoft Learn, Update policy in Azure SQL Managed Instance (peer review 21 Dec 2026)"
  S43:   # T12, illustrative pseudo infrastructure code (property name is a placeholder)
    code: |
      managedInstance:
        name: <mi-maximo-prod>
        updatePolicy: <SQLServer2022 | SQLServer2025 | AlwaysUpToDate>   # set explicitly
        # portal default: SQL SERVER 2025 policy; other tools default to SQL SERVER 2022
  S48:   # T08, from the script
    counters:
      - {label: "Key tables compared row by row", value: 50}
  S52:   # T09, scores from the script
    title: "Profile A: Microsoft shop with a SQL SERVER source"
    bars:
      - {label: "Managed Instance", value: 4.35, colour: blue}
      - {label: "SQL SERVER on VMs", value: 3.65}
    note: "other options lower; see the guide"
  S53:   # T10 used as a score-band plot, scores from the script
    title: "Profile B: ORACLE source, cost-driven"
    points:
      - {label: "Managed Instance", score: 3.60}
      - {label: "DB2U", score: 3.50}
      - {label: "DB2 on VMs", score: 3.20}
      - {label: "ORACLE on VMs", score: 3.15}
    bracket: "within half a point"
```

## Self-check against Visual Standard v3 (generated by j09_validate.py) - v3.1 re-run, presenter Mark

| # | Rule (Visual Standard v3, long format) | Required | This file | Result |
|---|---|---|---|---|
| 1 | Narration identical to source (turns, order, words) | 0 differences | 39/39 turns, 0 differences | PASS |
| 2 | Speaker labels use presenter / [FRENCH or SPANISH CHALLENGER] | 0 | 0 legacy labels | PASS |
| 3 | Runtime (long 10 to 14.5 min) | 10:00 to 14:30 | 10:23.9 | PASS |
| 4 | Max seconds with no visual change | <= 12 s | 10.3 s (at 2:21.1) | PASS |
| 5 | Max static seconds in first 30 s | <= 4 s | 2.9 s | PASS |
| 6 | Hook: first visual + spoken line within 5 s | T01 at 0 s, speech < 5 s | T01 at 0.0 s; speech at 0.0 s | PASS |
| 7 | Title slide within 5 to 8 s of start, max 4 s | start <= 8 s, <= 4 s | 0:03.7 2.5 s | PASS |
| 8 | Animated diagrams that build (T04, T05, T10) | >= 4 | 8 | PASS |
| 9 | Animated charts or counters (T08, T09) | >= 3 | 5 | PASS |
| 10 | Photos or B-roll (licence-safe) | >= 6 | 9 | PASS |
| 11 | Code / SQL highlight panels (T12) | >= 2 | 2 | PASS |
| 12 | Comparison tables or matrices (T06, T07) | >= 2 | 7 | PASS |
| 13 | Timeline or process animations (T14) | >= 1 | 2 | PASS |
| 14 | Kinetic typography key points (KT) | >= 6 | 6 | PASS |
| 15 | Picture-in-picture presenter moments | >= 3 | 5 | PASS |
| 16 | Challenger question cards (T15) | >= 2 | 5 | PASS |
| 17 | Distinct layout templates (T01-T15) | >= 8 | 15 (T01, T02, T03, T04, T05, T06, T07, T08, T09, T10, T11, T12, T13, T14, T15) | PASS |
| 18 | Same template twice in a row (chapter wipes ignored) | 0 | 0 | PASS |
| 19 | Largest template share of runtime | < 25% | T04 16.3% | PASS |
| 20 | Visual changes per minute (worst minute) | >= 6 | 13 (average 19) | PASS |
| 21 | Max gap between pattern interrupts | <= 75 s | 44 s | PASS |
| 22 | Every scene on screen at least 1.5 s (no zero-length scenes) | 0 | 0 short | PASS |
| 23 | Kinetic typography scenes max 6 s | 0 | 0 over | PASS |
| 24 | Kinetic typography max 6 words on screen | 0 | 0 over | PASS |
| 25 | Full-bleed photo / B-roll per chapter (close excluded) | every content chapter | 8/8 chapters | PASS |
| 26 | Lint: product names in full, DB names in capitals | clean | clean | PASS |
| 27 | Lint: no retired names or unapproved challenger names | none | none | PASS |

### v3.1 status (peer review P3b, 21 Dec 2026)
- Resolved in v3.1: spoken 'Episode five' removed; S42 update-policy cells checked against Microsoft Learn and corrected; code panels labelled.
- Earlier OPEN POINT lines below are kept for history; where they conflict with this status, this status applies.

### Notes
- Every ON SCREEN brief of script v2.1 is used (S06, S12, S13, S15, S18, S19, S24, S25, S28, S34, S35, S38/S39, S42, S43, S44, S51 to S54, S59, S60, S61, S65, S67). Episode numbers in the source briefs are replaced by titles.
- "Derived from narration" scenes: none. S36 (relative bar heights) and S29 / S43 (code panels) are labelled illustrative; S43 uses a placeholder property name, as the script only says "set it explicitly in your infrastructure code". S42 cell values other than the red last row should be checked against Guide 05, section 3A.4, before render.
- S53 uses the risk-heatmap template as a score-band plot to show the "within half a point" cluster; if Flavio prefers, swap it for a T09 bar chart with the same scores.
