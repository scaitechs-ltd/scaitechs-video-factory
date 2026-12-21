---
peer_review: "v3.1, peer review P3b 21 Dec 2026: supersedes MAS92_Ep06_SceneCues_v3.0.md (1uarVuW_7XNvae0VZ8mEdgimGUjwfl2eP). Narration matches MAS92_Ep06_Script_v2.1.md; code and SQL panels labelled 'Illustrative, confirm for your release'; worked sizing cards labelled as synthetic planning values; fixes listed in PeerReview_MAS92_Ep06_v1.0.md."
clearance: public
title: MAS92_Ep06 scene-cue script v3.1 (Visual Standard v3)
source: MAS92_Ep06_Script_v2.1.md (narration taken from it word for word; Drive id in INDEX_PeerReview_Mark_MAS92_v1.0.md)
standard: SCAITECHS Video Visual Standard v3.0 (Google Doc 1BIXWjKjfh6n6vQV9igEocVCNI_J-6vxtkxPTyZ2a8DI)
style_reference: MAS92_Ep03_SceneCues_v3.0.md (Drive 1n43EXg1inRGZGlRQnsbHjkm69FbmneID), hand-built pilot
job: Job Queue D1 (day-run worker), 21 Dec 2026
author: Flavio Negri
method: "Automated pre-pass (gen_cues.py) used as a scaffold, then hand-built cue by cue from the script's own facts (pilot style); checked with j09_validate.py (presenter Mark). Narration is taken from the source by tool, never retyped. Stored as a new file; the source script is not changed. The Gemini visual rubric and the Claude frame check still apply before render."
review: "Hand-built after an automated pre-pass. Every ON SCREEN brief of the source is used; [ADA ON SCREEN] slots become [MARK ON SCREEN]. Weights and scores are the script's own. Code panels are illustrative. All organisations are synthetic."
---

# Choosing the Maximo Database on AWS: DB2, ORACLE or SQL SERVER

**Series:** Moving to Maximo Application Suite 9.2 (scene-cue v3.0 of script v2.0). No episode numbers on screen: series pointers use episode titles only.
**Area:** Area 2, Solution Architecture, Migration and Modernisation. **Presenter:** Mark (AI-generated presenter, labelled as AI on screen). **Narration voice:** Mark, Gemini Charon (Flash TTS, free tier); Mark's lines are the same voice on camera.
**Challengers:** [FRENCH CHALLENGER] (young French man, provisional voice Gemini Puck) and [SPANISH CHALLENGER] (young Spanish woman, provisional voice Gemini Leda). Names not approved. First challenger in this episode: [SPANISH CHALLENGER] (J13 allocation); the two then alternate.
**Accent colour:** IBM Maximo blue #1F5FBF (light #5B8FE0). Technology tokens where items are compared: DB2 = Maximo blue, ORACLE = #C62828, SQL SERVER and items with no area colour = slate #8A99AD; Azure = #0078D4 outline only, AWS = #FF9900 outline only (no logos). Background deep navy #0B1726, off-white #F5F7FA. Fonts Inter / JetBrains Mono. Icons Lucide, 2 px line.
**Format:** long, 16:9 master 1920x1080. Short and reel are cut later from this scene plan.

## How to read this file

- Spoken lines are unchanged from script v2.0. Speaker labels: `NARRATION` = Mark's voice-over; `ADA` lines become `MARK`; `CHALLENGER` / `QUESTION` lines become `[FRENCH CHALLENGER]` or `[SPANISH CHALLENGER]`.
- Cues are on their own line in double square brackets (Standard 3.2) and are stripped before TTS. A scene cue opens a scene that lasts until the next scene cue. `[[+ ...]]` is a build step aligned to the first word after it. Where a cue line splits a sentence, the sentence is spoken as one.
- Keys: `id`; `text` on-screen text (max 7 words a line, max 3 lines); `motion`; `beats` in-scene changes in seconds from scene start; `hold` silent seconds at scene start; `pip` presenter picture-in-picture; `slot` presenter slot; `photo` / `broll` asset brief; `kw` stock search keywords; `src` licence-safe source; `sfx`; `illustrative=true` for numbers the script does not source; `tag="Synthetic example"` on every scenario; `est` estimated time (stamped by the validator at 145 words a minute). Data payloads for charts, matrices, code and counters are in the YAML block at the end, keyed by scene id.
- **Asset policy for every photo and B-roll brief (Standard 3.4):** Pexels, Pixabay or Unsplash only; log URL, author, licence and download date in assets/manifest.csv. No brand logos or trademarks, no recognisable people in endorsing or sensitive contexts, nothing that shows a real client site or name, no editorial-only images, no AI images that imitate product screens. Every photo moves (Ken Burns 100 to 108% or a gentle pan).
- Organisations named in scenarios are synthetic and carry the on-screen tag "Synthetic example"; no client names. Product names in full (Maximo Application Suite, never the abbreviation); ORACLE, DB2 and SQL SERVER in capitals on screen.
- Chapter bar on every frame except the title slide, full-frame presenter open and close, and end card. Chapter wipe = 0.6 s Maximo-blue wipe with whoosh.

---

## 0. Title and series banner

[[T01 hook_burst | id=S01 | text="Managed database. Supported?" | broll="Full-bleed B-roll: slow drift over a cloud data centre campus at dusk, no logos" | kw="data centre aerial dusk; cloud campus building" | src="Pexels or Pixabay video" | motion="B-roll push-in from frame 1; words punch in; a question mark pops over a database cylinder at 2.4 s" | beats=0.8;1.6;2.4;3.2 | sfx=whoosh | est="0:00.0-0:03.7 (4 s)"]]
**NARRATION:** Moving to Maximo Application Suite nine point two.
[[TS title_slide | id=S02 | text="Choosing the Maximo Database on AWS" | series="Moving to Maximo Application Suite 9.2" | subtitle="DB2, ORACLE or SQL SERVER" | motion="house-style title slide; elements slide in staggered 0.1 s; SCAITECHS logo" | beats=1.2;2.4 | est="0:03.7-0:07.0 (3 s)"]]
Choosing the Maximo database on A W S.
[[KT kinetic | id=S03 | text="DB2, ORACLE or SQL SERVER?" | motion="three words punch in, each in its technology colour" | beats=1.0 | est="0:07.0-0:09.9 (3 s)"]]
D B two, Oracle or SQL Server.

---

## 1. Managed services change the question

[[CW chapter_wipe | id=S04 | chapter=1 | text="Chapter 1 - Managed services change the question" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="0:09.9-0:10.5 (1 s)"]]
[[T02 presenter | id=S05 | slot=[MARK ON SCREEN] | layout=split, Mark left, standing by the desk, tablet in hand; right half: engine icons | lower_third="Mark, AI presenter, SCAITECHS Academy + AI-presenter label (4 s)" | text="Every engine has a managed flavour" | motion="camera zooms from full body to close-up; three engine icons on the right each split into 'Self-managed' and 'Amazon RDS'" | beats=0.5;2.0;4.0 | est="0:10.5-0:16.3 (6 s)"]]
**MARK:** On A W S,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
every Maximo database engine comes in a managed flavour.
[[T04 architecture | id=S06 | text="Supported on the engine, or on the service?" | motion="three engine icons DB2, ORACLE, SQL SERVER each split into 'Self-managed' and 'Amazon RDS'; a question mark hovers over every Amazon RDS box" | beats=1.5;3.0;4.5 | est="0:16.3-0:27.1 (11 s)"]]
That's attractive, and it raises a question public
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
documentation doesn't answer: does IBM support Maximo Manage
[[+ step=3 | motion="highlight moves to the element just named; next label slides in"]]
on that managed service,
[[+ step=4 | motion="highlight moves to the element just named; next label slides in"]]
or only on the engine itself?

[[T14 timeline | id=S07 | text="This episode" | steps="Every hosting option; Four realistic choices; Decision matrix; Four synthetic failures" | motion="line draws; milestones pop as named; 'now' marker slides" | beats=1.5;3.0;4.5;6.0 | est="0:27.1-0:44.0 (17 s)"]]
**NARRATION:** In this episode we list every hosting
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
option for the Manage database on A W S, cut it to four realistic choices, score them in a decision matrix,
[[+ step=3 | motion="highlight moves to the element just named; next label slides in"]]
and look at four synthetic failures that show where each choice breaks.

[[T15 challenger | id=S08 | who=[SPANISH CHALLENGER] | text="IBM supports ORACLE, so Amazon RDS for ORACLE is fine?" | voice="Gemini Leda (provisional)" | motion="avatar chip slides in from the left with speech bubble; music dips" | est="0:44.0-0:49.8 (6 s)"]]
**[SPANISH CHALLENGER]:** If IBM supports Oracle, surely Amazon R D S for Oracle is fine?

[[T03 pip | id=S09 | pip=Mark | main="'may well be' typed in grey, then struck out; 'design decision' stamp in blue" | text="'May well be' isn't a design decision" | motion="Mark PiP lower right; words type and strike through" | est="0:49.8-0:55.2 (5 s)"]]
**MARK:** It may well be. But "may well be" isn't a design decision.
[[PH photo | id=S10 | text="What to ask, and whom" | photo="Full-bleed: notepad with a handwritten list of questions beside a laptop, text unreadable" | kw="notepad questions laptop; handwritten list desk" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%; caption lower left" | est="0:55.2-0:59.7 (5 s)"]]
By the end, you'll know exactly what to ask, and whom.

---

## 2. Three families, one rule, and S3

[[CW chapter_wipe | id=S11 | chapter=2 | text="Chapter 2 - Three families, one rule, and Amazon S3" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="0:59.7-1:00.3 (1 s)"]]
[[T06 matrix | id=S12 | text="Three families. PostgreSQL is not one." | cols="Supported for Maximo Manage" | rows="DB2; ORACLE; SQL SERVER; Aurora PostgreSQL; RDS for PostgreSQL; MySQL; MariaDB" | motion="three database icons tick in; four engines below appear greyed and crossed" | beats=1.0;2.5 | est="1:00.3-1:16.0 (16 s)"]]
**NARRATION:** Maximo Manage supports three database families: D B two, Oracle and SQL Server. PostgreSQL is not among them, and that includes Amazon Aurora.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
If you see A W S material recommending PostgreSQL as an Oracle modernisation target,
[[KT kinetic | id=S13 | text="Not written for Maximo." | motion="document icon with a red 'not for Maximo' stamp; words stack" | sfx=tick | est="1:16.0-1:18.1 (2 s)"]]
it isn't written for Maximo.

[[T05 migration_path | id=S14 | text="No platform change inside the upgrade" | from="Maximo 7.6.1.x on ORACLE" | to="Maximo Manage 9.2 on DB2" | motion="arrow crossed out in red; two separate project paths draw: before (on Maximo 7.6.1) or after (on Manage 9.2)" | beats=1.5;3.0 | est="1:18.1-1:37.5 (19 s)"]]
**NARRATION:** The governing rule is the same as on any cloud. The upgrade can't change the database platform.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
A move to D B two is a separate project, either before the upgrade, on Maximo seven point six point one, or after it,
[[+ step=3 | motion="highlight moves to the element just named; next label slides in"]]
on Manage nine point two.

[[T04 architecture | id=S15 | text="Amazon S3: object storage, not a database" | motion="S3 bucket icon in the centre; a red bar across a database cylinder 'Not a database'; then four labelled arrows draw out: Attachments, Backups, Reporting data lake, Integration files" | beats=1.5;3.0;4.5 | est="1:37.5-1:45.8 (8 s)"]]
**NARRATION:** And one point that comes up in almost every workshop: Amazon S three is object storage, not a database.
[[KT kinetic | id=S15b | text="No SQL engine. No transactions." | motion="words punch in; database cylinder crossed out" | sfx=tick | est="1:45.8-1:49.1 (3 s)"]]
It has no SQL engine and no transactions.
[[T04 architecture | id=S15c | text="What Amazon S3 does well" | motion="S3 bucket returns; four labelled arrows draw out as named: Attachments, Backups, Reporting data lake, Integration files" | beats=1.0;2.0;3.0 | est="1:49.1-1:54.5 (5 s)"]]
What it does very well is hold Manage attachments, database and cluster backups,
[[PH photo | id=S16 | text="Amazon S3 holds files, not transactions" | photo="Full-bleed: archive boxes on shelving in a storage room, no labels" | kw="archive storage boxes shelves; storage room" | src="Pexels or Pixabay" | motion="slow pan; caption lower left" | est="1:54.5-1:57.4 (3 s)"]]
the reporting data lake, and integration files.

---

## 3. The shortlist on AWS

[[CW chapter_wipe | id=S17 | chapter=3 | text="Chapter 3 - The shortlist on AWS" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="1:57.4-1:58.0 (1 s)"]]
[[T07 comparison | id=S18 | text="Every hosting option on AWS" | cols="Option; IBM support for Manage 9.2" | rows="Amazon RDS for ORACLE; Amazon RDS for SQL SERVER; Amazon RDS for DB2; DB2U in OpenShift; Self-managed on Amazon EC2; Amazon RDS Custom" | motion="table builds row by row as named; support column fills in, most cells amber 'to confirm for your release'" | beats=1.0 | est="1:58.0-2:22.4 (24 s)"]]
**NARRATION:** Here's the full list. Amazon R D S for Oracle, for SQL Server and for D B two.
[[+ step=2 | text="DB2U in OpenShift; self-managed on Amazon EC2"]]
D B two inside the OpenShift cluster through the D B two U operator. Any of the three engines self-managed on Amazon E C two.
[[+ step=3 | text="Amazon RDS Custom: OS access on a managed service"]]
And R D S Custom, which gives you operating system access on a managed service.

[[T06 matrix | id=S19 | text="Support column" | cols="IBM support for Manage 9.2" | rows="DB2U in OpenShift; Amazon RDS for DB2; Amazon RDS for ORACLE; Amazon RDS for SQL SERVER" | motion="only one cell turns green: 'DB2U in OpenShift: documented by IBM'; the others pulse amber" | beats=1.5;3.0 | est="2:22.4-2:43.5 (21 s)"]]
**NARRATION:** Look at the support column. The D B two U operator is documented by IBM. For every R D S service,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
IBM's public position isn't stated. An IBM technote on cloud databases exists, but only logged-in customers can read it.
[[+ step=3 | motion="highlight moves to the element just named; next label slides in"]]
So each managed service is "to confirm for your release",
[[KT kinetic | id=S20 | text="The answer must be in writing." | motion="padlock icon on a technote card; words stack" | sfx=tick | est="2:43.5-2:46.4 (3 s)"]]
and the answer must be in writing.

[[T04 architecture | id=S21 | text="Four realistic options" | motion="four numbered cards drop into a 2x2 grid as named: 1 DB2U on Red Hat OpenShift Service on AWS; 2 DB2 on EC2 with HADR, or Amazon RDS for DB2; 3 ORACLE on RDS or EC2; 4 SQL SERVER on RDS or EC2, where supported" | beats=1.5;3.0;4.5;6.0 | est="2:46.4-3:07.4 (21 s)"]]
**NARRATION:** In practice, design workshops end up comparing four options. D B two in the cluster on Rosa.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
D B two on E C two with H A D R, or its managed twin, Amazon R D S for D B two.
[[+ step=3 | motion="highlight moves to the element just named; next label slides in"]]
Oracle on R D S or E C two.
[[PH photo | id=S22 | text="Four options on the workshop table" | photo="Full-bleed: four index cards laid out on a meeting table, hands not shown" | kw="index cards table meeting; workshop cards" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%" | est="3:07.4-3:14.1 (7 s)"]]
And SQL Server on R D S or E C two, where the version is supported.

---

## 4. DB2 in the cluster: the zone trap

[[CW chapter_wipe | id=S23 | chapter=4 | text="Chapter 4 - DB2 in the cluster: the zone trap" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="3:14.1-3:14.7 (1 s)"]]
[[T04 architecture | id=S24 | text="DB2U on Red Hat OpenShift Service on AWS" | motion="cluster draws across Availability Zones A, B and C; a dedicated DB2 machine pool in zone A; EBS disks for data and logs in zone A; EFS for metadata and backups spanning all zones" | beats=1.5;3.0;4.5 | est="3:14.7-3:26.2 (12 s)"]]
**NARRATION:** D B two U on Rosa is IBM's default, most automated path,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
and it can use the D B two entitlement in the suite. Check your contract.
[[T06 matrix | id=S25 | text="DB2 storage split on AWS" | cols="Amazon EBS (one zone); Amazon EFS (all zones)" | rows="Data; Logs; Temporary space; Metadata; Backups" | motion="grid builds row by row; ticks pop per cell; a red cross pops on 'Data on EFS'" | beats=1.0;2.0 | est="3:26.2-3:39.5 (13 s)"]]
The storage split is well documented: E B S for data, logs and temporary space, E F S for metadata and backups.
[[+ step=2 | text="Never put DB2 data on Amazon EFS" | motion="red cross pulses"]]
Never put D B two data on E F S.

[[T03 pip | id=S26 | pip=Mark | main="zone A greys out; the DB2 pod turns amber 'Pending'; its EBS volumes stay locked in zone A with a padlock" | text="An EBS volume lives in one zone" | motion="Mark PiP lower right; zone A fades; pod blinks amber" | beats=1.5;3.0 | est="3:39.5-3:51.0 (12 s)"]]
**NARRATION:** Now the trap. An E B S volume lives in one Availability Zone. If that zone goes,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
the D B two pod can't restart elsewhere. It waits.

[[PH photo | id=S27 | text="A transport operator: the game day" | tag="Synthetic example" | photo="Full-bleed: bus station at night, empty bays, no logos, no people" | kw="bus station night; empty bus bays" | src="Pexels or Pixabay" | motion="Ken Burns pan; scenario card slides up" | est="3:51.0-4:05.9 (15 s)"]]
**NARRATION:** In a synthetic example, a transport operator assumed that a cluster across three zones meant a database across three zones.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
In a planned game day they stopped one zone's worker nodes. The pod stayed pending.
[[T08 metric | id=S28 | text="Objective 1 hour. Restore 4 h 10 min." | motion="two counters: 'recovery objective 1:00' (blue) and 'measured restore 4:10' ticking up in red; delta bar grows" | beats=1.0;2.5 | sfx=tick | est="4:05.9-4:12.1 (6 s)"]]
Restoring from S three backup took four hours and ten minutes, against a one-hour objective.
[[T05 migration_path | id=S29 | text="The fix" | from="DB2U in one zone" | to="DB2U HADR across two zones" | steps="Build HADR across zones; Test a zone loss; IBM confirms the procedure for the operator version" | motion="chevrons appear in sequence; token travels; amber flag on 'IBM confirms'" | beats=1.5;3.0 | est="4:12.1-4:22.1 (10 s)"]]
They built D B two U H A D R across two zones and asked IBM to confirm the procedure for their operator version.

[[T15 challenger | id=S30 | who=[FRENCH CHALLENGER] | text="Doesn't the tooling set up HADR for me?" | voice="Gemini Puck (provisional)" | motion="avatar chip slides in from the right; speech bubble; music dips" | est="4:22.1-4:27.4 (5 s)"]]
**[FRENCH CHALLENGER]:** Doesn't the installation tooling set up H A D R for me?

[[T13 checklist | id=S31 | pip=Mark | text="Not by default" | items="Operator offers HADR; IBM's public install automation does not set it up; Build it, test it, confirm the procedure with IBM" | motion="Mark PiP lower right; items appear one by one; ticks draw on" | sfx=tick | est="4:27.4-4:39.8 (12 s)"]]
**NARRATION:** Not by default. The operator offers H A D R, but IBM's public install automation doesn't set it up. Build it,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
test it, and confirm the procedure with IBM.

---

## 5. DB2 on EC2 or Amazon RDS for DB2

[[CW chapter_wipe | id=S32 | chapter=5 | text="Chapter 5 - DB2 on EC2 or Amazon RDS for DB2" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="4:39.8-4:40.4 (1 s)"]]
[[T04 architecture | id=S33 | text="DB2 on Amazon EC2: HADR topology" | motion="DB2 primary on EC2 in zone A; principal standby in zone B (NEARSYNC); auxiliary standby in a second region (SUPERASYNC); Pacemaker icon; nodes draw as named" | beats=1.5;3.0;4.5 | est="4:40.4-4:55.3 (15 s)"]]
**NARRATION:** D B two on E C two takes the database out of the cluster. A primary in one zone, a standby in another,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
Pacemaker for automatic takeover, and an auxiliary standby in a second region.
[[T12 code | id=S34 | text="Overlay IP through the VPC route table (illustrative)" | lang=shell | motion="route-table panel slides in; the overlay IP route line highlights; on takeover the target flips from the zone A instance to the zone B instance" | illustrative=true | beats=2.0;4.0 | label="Illustrative, confirm for your release" | est="4:55.3-5:08.1 (13 s)"]]
One A W S detail: subnets don't span zones, so a classic floating address doesn't work. IBM documents an overlay I P,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
routed through the V P C route table, instead.

[[T07 comparison | id=S35 | text="Amazon RDS for DB2: the managed twin" | left="Amazon RDS for DB2" | right="IBM support for Manage 9.2" | rows="Patching, backups, Multi-AZ by AWS (tick); HADR managed through replicas (tick); No operating system access (cross) / to confirm" | motion="split card slides in; ticks and cross pop per row; right side amber 'to confirm'" | beats=1.5;3.0 | est="5:08.1-5:37.1 (29 s)"]]
**NARRATION:** Amazon R D S for D B two is the managed twin. A W S runs patching, backups and Multi-AZ.
[[+ step=2 | text="DB2 settings through parameter groups and admin procedures"]]
But there's no operating system access, so the D B two settings that IBM's automation applies from inside the database server must be reproduced
[[+ step=3 | motion="highlight moves to the element just named; next label slides in"]]
through parameter groups and admin procedures.
[[+ step=4 | text="Major version upgrade: rehearse it first" | motion="upgrade arrow gains a rehearsal checkmark"]]
And a major version upgrade follows the standard R D S upgrade path, so rehearse it with Manage connected.

[[PH photo | id=S36 | text="A housing association: a blog post as proof of support" | tag="Synthetic example" | photo="Full-bleed: modern apartment blocks from street level, no signage" | kw="apartment blocks street; housing estate modern" | src="Pexels or Unsplash" | motion="Ken Burns pan; scenario card slides up" | est="5:37.1-5:51.6 (14 s)"]]
**NARRATION:** In a synthetic example, a housing association planned R D S for D B two and cited an A W S blog as
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
proof of support. The design authority asked for IBM's written position.
[[T14 timeline | id=S37 | text="From blog post to IBM's position" | steps="Design cites a blog; Design authority asks for IBM's written position; Answer in 6 weeks, with conditions; Every setting mapped; Upgrade rehearsed on Amazon RDS" | motion="line draws; milestones pop as named; '6 weeks' duration bar fills" | beats=1.5;3.0 | est="5:51.6-6:03.2 (12 s)"]]
The answer took six weeks and came with conditions. The team kept the target, mapped every required setting,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
and rehearsed the upgrade on R D S before committing.

---

## 6. ORACLE and SQL SERVER: same engine, new home

[[CW chapter_wipe | id=S38 | chapter=6 | text="Chapter 6 - Same engine, new home" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="6:03.2-6:03.8 (1 s)"]]
[[T05 migration_path | id=S39 | text="Same engine, new home" | from="ORACLE; SQL SERVER" | to="Amazon RDS for ORACLE; Amazon RDS for SQL SERVER" | motion="two lanes draw; tokens travel; both labelled 'Lowest migration risk, subject to IBM confirmation'" | beats=1.5;3.0 | est="6:03.8-6:18.6 (15 s)"]]
**NARRATION:** For many estates, the lowest-risk path is the same engine in a new home: Oracle to R D S for Oracle,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
or SQL Server to R D S for SQL Server. Same SQL, same skills.
[[T07 comparison | id=S40 | text="Amazon RDS for ORACLE: gain and lose" | left="Gain" | right="Lose" | rows="Managed patching / operating system access; Zero-ETL into Amazon Redshift / scheduler jobs, file utilities, database links (inventory first)" | motion="columns slide in; gain cells blue, lose cells amber" | beats=1.5;3.0 | est="6:18.6-6:31.9 (13 s)"]]
On R D S for Oracle you gain managed patching and zero-ETL into Amazon Redshift for reporting. You lose operating system access,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
so inventory scheduler jobs, file utilities and database links first.

[[PH photo | id=S41 | text="A port authority: saves 3x slower" | tag="Synthetic example" | photo="Full-bleed: harbour with cranes and moored ships at dusk, no logos" | kw="harbour cranes dusk; port ships" | src="Pexels or Pixabay" | motion="Ken Burns pan; scenario card slides up" | est="6:31.9-6:41.8 (10 s)"]]
**NARRATION:** Two synthetic traps. A port authority moved Oracle to E C two on fast io two volumes, and saves ran three times slower.
[[T09 chart | id=S42 | text="The slower of volume and instance wins" | motion="two bars grow: 'io2 volume throughput' tall, 'instance bandwidth limit' shorter; a red ceiling line drops at the instance limit; second marker: primary in a different zone from most Manage pods" | illustrative=true | beats=1.5;3.0 | est="6:41.8-6:51.3 (10 s)"]]
The instance had a lower storage bandwidth limit than the volumes, and the primary sat in a different zone from most Manage pods.
[[T13 checklist | id=S43 | text="The fix" | items="Larger instance class; Primary next to Manage; Redo logs on their own volume" | motion="items tick one by one; progress ring fills" | sfx=tick | est="6:51.3-6:59.2 (8 s)"]]
The fix: a larger instance class, the primary moved next to Manage, and redo logs on their own volume.
[[KT kinetic | id=S44 | text="The slower one always wins." | motion="words stack; a bottleneck icon narrows" | sfx=tick | est="6:59.2-7:02.5 (3 s)"]]
The slower of volume and instance always wins.

[[T12 code | id=S45 | text="Collation: source vs target (illustrative)" | lang=sql | tag="Synthetic example: a water company" | motion="two editor panes side by side run the same query; values differ and highlight red; a duplicate supplier-code pair appears below" | illustrative=true | beats=2.0;4.0 | label="Illustrative, confirm for your release" | est="7:02.5-7:16.1 (14 s)"]]
**NARRATION:** And a water company created its SQL Server instance from a template with the default collation. Searches changed,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
and an integration that matched supplier codes without regard to case started creating duplicates.
[[T11 pitfall | id=S46 | text="Pitfall: default collation from a template" | fix="Fix: collation fixed at creation, so rebuild and write it into code" | motion="warning icon shakes once; card flips to blue 'Fix'" | est="7:16.1-7:24.0 (8 s)"]]
On R D S, collation is fixed at creation. They rebuilt the instance and wrote the collation into code.

[[T15 challenger | id=S47 | who=[SPANISH CHALLENGER] | text="Should I take the newest engine RDS offers?" | voice="Gemini Leda (provisional)" | motion="avatar chip slides in from the left; speech bubble; music dips" | est="7:24.0-7:28.5 (5 s)"]]
**[SPANISH CHALLENGER]:** Should I take the newest engine R D S offers?

[[T03 pip | id=S48 | pip=Mark | main="two cards: 'Amazon RDS console: newest releases' and 'IBM SPCR: certified for Manage 9.2'; the SPCR card highlights blue" | text="Certified in the SPCR, not the console" | motion="Mark PiP lower right; console card dims as the SPCR card lights" | beats=2.0 | est="7:28.5-7:44.6 (16 s)"]]
**NARRATION:** Not before you check. R D S offers newer Oracle and SQL Server releases than many Maximo estates run.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
Which ones IBM certifies for Manage nine point two is in the S P C R, not the console.

---

## 7. The decision matrix

[[CW chapter_wipe | id=S49 | chapter=7 | text="Chapter 7 - The decision matrix" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="7:44.6-7:45.2 (1 s)"]]
[[T02 presenter | id=S50 | slot=[MARK ON SCREEN] | layout=full frame, Mark seated at the meeting table; matrix appears on the board behind | text="Weights first. Evidence for every score." | motion="gentle push-in; keyword types under Mark" | beats=1.0;3.0 | est="7:45.2-7:53.5 (8 s)"]]
**MARK:** Agree the weights before anyone scores. Then score each option from one to five, with evidence for every number.

[[T09 chart | id=S51 | text="Weights (synthetic ORACLE estate, 1-hour objective)" | motion="horizontal weight bars grow: support certainty 25%, migration effort 20%, HA and DR fit 15%, operational effort 10%, licence position 10%, alignment with IBM tooling and future SaaS 8%, reporting 7%, skills now 5%; top two highlight" | beats=1.0;2.0;3.0 | est="7:53.5-8:07.2 (14 s)"]]
**NARRATION:** This example is a synthetic organisation that runs Oracle today, has a small database team and a one-hour recovery objective.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
Support certainty carries a quarter of the weight, migration effort a fifth.

[[T06 matrix | id=S52 | text="Weighted scores" | cols="ORACLE on RDS; ORACLE on EC2; DB2U on Red Hat OpenShift Service on AWS; DB2 on EC2 + HADR; Amazon RDS for DB2; SQL SERVER on RDS" | rows="Weighted score" | motion="columns appear; score cells fill pale to deep blue; ORACLE on RDS 3.73 and ORACLE on EC2 3.69 lead, DB2U 3.46 follows" | beats=1.5;3.0 | est="8:07.2-8:22.4 (15 s)"]]
**NARRATION:** Oracle on R D S scores three point seven three, Oracle on E C two three point six nine.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
They lead because the source is Oracle. D B two U follows at three point four six.

[[T11 pitfall | id=S53 | text="Gate: support certainty 1 or 2" | fix="Not a candidate until IBM answers in writing; keep it visible" | motion="red gate card drops; Amazon RDS for DB2 and SQL SERVER on RDS columns dim" | beats=2.0 | est="8:22.4-8:37.3 (15 s)"]]
**NARRATION:** The matrix also carries a gate. Any option scoring one or two on support certainty isn't a candidate until IBM answers in writing.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
Keep it visible, to show what a yes from IBM would change.

[[T15 challenger | id=S54 | who=[FRENCH CHALLENGER] | text="And if our strategy is to leave ORACLE?" | voice="Gemini Puck (provisional)" | motion="avatar chip slides in from the right; speech bubble; music dips" | est="8:37.3-8:41.0 (4 s)"]]
**[FRENCH CHALLENGER]:** And if our strategy is to leave Oracle?

[[T08 metric | id=S55 | pip=Mark | text="Raise alignment and licence weights" | motion="Mark PiP lower right; two weight counters tick up (alignment, licence position); DB2U and DB2 on EC2 bars rise to the top" | illustrative=true | beats=1.5;3.0 | sfx=tick | est="8:41.0-8:51.8 (11 s)"]]
**MARK:** Then raise the weights for alignment and licence position, and rescore.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
D B two U or D B two on E C two come first.
[[PH photo | id=S56 | text="Architecture decision record, IBM's answers attached" | photo="Full-bleed: binder with tabbed documents and a paperclip, top-down" | kw="binder documents tabs; paperwork folder top view" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%; caption slides in" | est="8:51.8-8:56.8 (5 s)"]]
Record the result in an architecture decision record, with IBM's answers attached.

---

## 8. Tooling gaps and the SaaS question

[[CW chapter_wipe | id=S57 | chapter=8 | text="Chapter 8 - Tooling gaps and the SaaS question" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="8:56.8-8:57.4 (1 s)"]]
[[T05 migration_path | id=S58 | text="No AWS DMS path to DB2" | from="ORACLE; SQL SERVER" | to="DB2" | motion="AWS DMS Schema Conversion and AWS DMS arrows towards DB2 draw and are crossed out in red; a green route draws below: empty Maximo schema on DB2 -> configuration -> ETL reload -> reset MAXSEQUENCE; token travels" | beats=1.5;3.0;4.5 | est="8:57.4-9:21.8 (24 s)"]]
**NARRATION:** If you do head for D B two, know the tooling gap.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
A W S D M S has no Oracle or SQL Server to D B two path.
[[+ step=3 | text="Empty schema -> configuration -> reload -> reset MAXSEQUENCE"]]
The sound approach is an empty Maximo schema on D B two at the same version, your configuration applied,
[[+ step=4 | motion="highlight moves to the element just named; next label slides in"]]
then the data reloaded table by table, and sequences reset.
[[T11 pitfall | id=S59 | text="Pitfall: DB2's ORACLE compatibility mode as a shortcut" | fix="Fix: not officially supported by IBM for Maximo, so reload properly" | motion="warning icon shakes once; card flips to blue 'Fix'" | est="9:21.8-9:29.2 (7 s)"]]
Don't use D B two's Oracle compatibility mode as a shortcut: IBM doesn't officially support it for Maximo.

[[T04 architecture | id=S60 | text="The question that settles it" | motion="decision tree draws; first node highlighted: 'Moving to Maximo Application Suite as a Service?'; Yes branch draws to 'Source must be DB2'" | beats=1.5;3.0 | est="9:29.2-9:42.4 (13 s)"]]
**NARRATION:** One question settles everything early. Are you heading for Maximo Application Suite as a Service? A W S guidance says the database must
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
then be supplied in D B two format.
[[KT kinetic | id=S61 | text="ORACLE now = conversion later." | motion="words stack; a delay clock icon" | sfx=tick | est="9:42.4-9:46.6 (4 s)"]]
Choosing Oracle or SQL Server now only postpones the conversion.

[[T13 checklist | id=S62 | text="Cost drivers (no figures)" | items="Instance size; Standbys; Licences under cloud rules; Storage performance; Backups; Rehearsals; People" | motion="cost icons appear in a grid; tick draws on as each is spoken" | sfx=tick | est="9:46.6-9:52.8 (6 s)"]]
**NARRATION:** We don't quote prices. Ask every vendor how standbys and test copies are counted,
[[PH photo | id=S63 | text="Ask every vendor how copies are counted" | photo="Full-bleed: calculator and printed spreadsheet on a desk, numbers unreadable" | kw="calculator spreadsheet desk; budget paperwork" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%" | est="9:52.8-10:00.2 (7 s)"]]
check Oracle's cloud licensing rules, and confirm what the D B two entitlement covers before anything is sized.

---

## 9. Close and end card

[[CW chapter_wipe | id=S64 | chapter=9 | text="Close" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="10:00.2-10:00.8 (1 s)"]]
[[T02 presenter | id=S65 | slot=[MARK ON SCREEN] | layout=full frame, Mark at the table, tablet raised | text="Multi-zone cluster is not a multi-zone database" | motion="gentle push-in; keyword types under Mark" | beats=1.0;2.5 | est="10:00.8-10:07.4 (7 s)"]]
**MARK:** A multi-zone cluster isn't a multi-zone database, and a blog post isn't a support statement.

[[T13 checklist | id=S66 | text="Three takeaways" | items="Same engine, new home: if IBM confirms; Test the zone, not the pod; Decide with IBM's answers and real quotes" | motion="summary card; each takeaway ticks as spoken; progress ring fills" | sfx=tick | est="10:07.4-10:21.1 (14 s)"]]
**NARRATION:** Same engine, new home is usually the lowest risk, if IBM confirms it.
[[+ step=2 | text="Test the zone, not the pod"]]
Test the loss of a zone, not just a pod.
[[+ step=3 | text="Decide with IBM's answers and real quotes"]]
And decide with IBM's written answers and real quotes.
[[T02 presenter | id=S67 | slot=[MARK ON SCREEN] | layout=full frame, call to action | text="scaitechs.com: table, decision tree, matrix, checklist" | next="Azure view: Choosing the Maximo Database on Azure" | motion="website card slides in; series card (title only, no episode number) slides in at 3.0 s" | beats=1.0;3.0 | est="10:21.1-10:35.1 (14 s)"]]
The full guide, with the comparison table, decision tree, matrix and selection checklist, is on the Sky Tecks website.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
For the Azure view of the same decision, watch the Azure video in this series.

[[EC end_card | id=S68 | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | contact="info@scaitechs.com; UK landline (house end card)" | pointers="Choosing the Maximo Database on Azure; Moving Maximo 7.6.1.2 from ORACLE to DB2: the pitfalls" | disclaimer="Indicative information only. Examples are synthetic. Support positions change: validate with the IBM SPCR, vendor documentation, your licence terms and your own testing. SCAITECHS LTD accepts no responsibility for errors or for decisions based on this content." | ai_notice="Mark is an AI-generated presenter. The voice is synthetic." | motion="end card elements slide in staggered; music rises after the last word" | beats=1.5;3.0 | est="10:35.1-10:45.9 (11 s)"]]
**NARRATION:** Thanks for watching. The presenter and voice in this video are AI-generated. Examples are synthetic;
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
always validate with the vendor's documentation and your own testing.

---

## Data payloads (YAML, keyed by scene id)

```yaml
data:
  S12:   # T06, from the script
    rows:
      - {engine: DB2, supported: yes}
      - {engine: ORACLE, supported: yes}
      - {engine: "SQL SERVER", supported: yes}
      - {engine: "Aurora PostgreSQL", supported: no}
      - {engine: "RDS for PostgreSQL", supported: no}
      - {engine: MySQL, supported: no}
      - {engine: MariaDB, supported: no}
  S18:   # T07, from the script
    columns: ["Option", "IBM support for Manage 9.2"]
    rows:
      - ["Amazon RDS for ORACLE", "to confirm for your release"]
      - ["Amazon RDS for SQL SERVER", "to confirm for your release"]
      - ["Amazon RDS for DB2", "to confirm for your release"]
      - ["DB2U in OpenShift", "documented by IBM"]
      - ["Self-managed on Amazon EC2", "engine supported; hosting to confirm"]
      - ["Amazon RDS Custom", "to confirm for your release"]
  S25:   # T06, from the script
    columns: ["Amazon EBS (one zone)", "Amazon EFS (all zones)"]
    rows:
      - {row: Data, EBS: yes, EFS: "never"}
      - {row: Logs, EBS: yes, EFS: "-"}
      - {row: "Temporary space", EBS: yes, EFS: "-"}
      - {row: Metadata, EBS: "-", EFS: yes}
      - {row: Backups, EBS: "-", EFS: yes}
  S28:   # T08, from the script (synthetic)
    counters:
      - {label: "Recovery objective", value: "1 h"}
      - {label: "Measured restore from Amazon S3", value: "4 h 10 min", colour: red}
  S34:   # T12, illustrative (IDs are placeholders)
    code: |
      # VPC route table: overlay IP -> current DB2 primary
      Destination           Target
      <overlay-ip>/32       <eni-db2-primary-zoneA>    # before takeover
      <overlay-ip>/32       <eni-db2-standby-zoneB>    # after Pacemaker takeover
  S42:   # T09, illustrative (relative)
    title: "Volume vs instance limit (illustrative, relative)"
    bars:
      - {label: "io2 volume throughput", value: 100}
      - {label: "Instance storage bandwidth limit", value: 35, colour: red}
  S45:   # T12, from the source brief
    code: |
      -- source (on premises)
      SELECT SERVERPROPERTY('Collation');   -- <case-insensitive collation>
      -- target (Amazon RDS, template default)
      SELECT SERVERPROPERTY('Collation');   -- <different default collation>
  S51:   # T09, weights from the script
    bars:
      - {label: "IBM support certainty", value: 25}
      - {label: "Migration effort from current source", value: 20}
      - {label: "HA and DR fit", value: 15}
      - {label: "Operational effort", value: 10}
      - {label: "Licence position", value: 10}
      - {label: "Alignment with IBM tooling and future SaaS", value: 8}
      - {label: "Reporting options", value: 7}
      - {label: "Skills available now", value: 5}
    unit: "%"
  S52:   # T06, scores from the script
    scores:
      - {option: "ORACLE on RDS", score: 3.73}
      - {option: "ORACLE on EC2", score: 3.69}
      - {option: "DB2U on Red Hat OpenShift Service on AWS", score: 3.46}
      - {option: "DB2 on EC2 + HADR", score: 3.38}
      - {option: "Amazon RDS for DB2", score: 2.98, gated: true}
      - {option: "SQL SERVER on RDS", score: 2.49, gated: true}
  S55:   # T08, illustrative: direction only, no new scores
    note: "show the two weights rising and the DB2 options moving to the top; no new numbers"
```

## Self-check against Visual Standard v3 (generated by j09_validate.py) - v3.1 re-run, presenter Mark

| # | Rule (Visual Standard v3, long format) | Required | This file | Result |
|---|---|---|---|---|
| 1 | Narration identical to source (turns, order, words) | 0 differences | 36/36 turns, 0 differences | PASS |
| 2 | Speaker labels use presenter / [FRENCH or SPANISH CHALLENGER] | 0 | 0 legacy labels | PASS |
| 3 | Runtime (long 10 to 14.5 min) | 10:00 to 14:30 | 10:45.9 | PASS |
| 4 | Max seconds with no visual change | <= 12 s | 10.3 s (at 2:05.8) | PASS |
| 5 | Max static seconds in first 30 s | <= 4 s | 2.5 s | PASS |
| 6 | Hook: first visual + spoken line within 5 s | T01 at 0 s, speech < 5 s | T01 at 0.0 s; speech at 0.0 s | PASS |
| 7 | Title slide within 5 to 8 s of start, max 4 s | start <= 8 s, <= 4 s | 0:03.7 3.3 s | PASS |
| 8 | Animated diagrams that build (T04, T05, T10) | >= 4 | 11 | PASS |
| 9 | Animated charts or counters (T08, T09) | >= 3 | 4 | PASS |
| 10 | Photos or B-roll (licence-safe) | >= 6 | 9 | PASS |
| 11 | Code / SQL highlight panels (T12) | >= 2 | 2 | PASS |
| 12 | Comparison tables or matrices (T06, T07) | >= 2 | 7 | PASS |
| 13 | Timeline or process animations (T14) | >= 1 | 2 | PASS |
| 14 | Kinetic typography key points (KT) | >= 6 | 6 | PASS |
| 15 | Picture-in-picture presenter moments | >= 3 | 5 | PASS |
| 16 | Challenger question cards (T15) | >= 2 | 4 | PASS |
| 17 | Distinct layout templates (T01-T15) | >= 8 | 14 (T01, T02, T03, T04, T05, T06, T07, T08, T09, T11, T12, T13, T14, T15) | PASS |
| 18 | Same template twice in a row (chapter wipes ignored) | 0 | 0 | PASS |
| 19 | Largest template share of runtime | < 25% | T04 13.2% | PASS |
| 20 | Visual changes per minute (worst minute) | >= 6 | 13 (average 18) | PASS |
| 21 | Max gap between pattern interrupts | <= 75 s | 46 s | PASS |
| 22 | Every scene on screen at least 1.5 s (no zero-length scenes) | 0 | 0 short | PASS |
| 23 | Kinetic typography scenes max 6 s | 0 | 0 over | PASS |
| 24 | Kinetic typography max 6 words on screen | 0 | 0 over | PASS |
| 25 | Full-bleed photo / B-roll per chapter (close excluded) | every content chapter | 8/8 chapters | PASS |
| 26 | Lint: product names in full, DB names in capitals | clean | clean | PASS |
| 27 | Lint: no retired names or unapproved challenger names | none | none | PASS |

### v3.1 status (peer review P3b, 21 Dec 2026)
- Resolved in v3.1: spoken 'Episode six' and 'watch episode five' removed; Amazon RDS for DB2 major version upgrade corrected (AWS documents a standard RDS major version upgrade path, not backup and restore); 'improvement is planned' removed (not verifiable); code panels labelled.
- Earlier OPEN POINT lines below are kept for history; where they conflict with this status, this status applies.

### Notes
- Every ON SCREEN brief of script v2.0 is used (S06, S12, S14, S15, S18, S19, S21, S24, S26, S27/S28, S33, S35, S36, S39, S41, S45, S51, S52, S53, S58, S60, S62, S66, S68). Episode numbers in the source briefs are replaced by titles; ROSA is written in full on screen (Red Hat OpenShift Service on AWS).
- "Derived from narration" scenes: none. S42 (relative bars), S34 / S45 (code panels) and S55 (direction only) are labelled illustrative.
- The spoken line "For the Azure view of the same decision, watch episode five" stays word for word; on screen the pointer shows the title only.
