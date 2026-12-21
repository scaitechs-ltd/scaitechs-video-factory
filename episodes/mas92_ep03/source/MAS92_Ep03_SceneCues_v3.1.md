---
peer_review: "v3.1, peer review P3b 21 Dec 2026: supersedes MAS92_Ep03_SceneCues_v3.0.md (1n43EXg1inRGZGlRQnsbHjkm69FbmneID). Narration matches MAS92_Ep03_Script_v2.2.md; code and SQL panels labelled 'Illustrative, confirm for your release'; worked sizing cards labelled as synthetic planning values; fixes listed in PeerReview_MAS92_Ep03_v1.0.md."
clearance: public
title: MAS92 Ep03 scene-cue script v3.1 (Visual Standard v3 pilot)
source: MAS92_Ep03_Script_v2.2.md (narration taken from it word for word; Drive id in INDEX_PeerReview_Mark_MAS92_v1.0.md)
standard: SCAITECHS Video Visual Standard v3.0 (Google Doc 1BIXWjKjfh6n6vQV9igEocVCNI_J-6vxtkxPTyZ2a8DI)
job: J09, 20 Dec 2026
review: "v3 pilot. Presenter remapped from Ada to MARK (Flavio, 20 Dec 19:35). The storyboard in Standard section 5 (Ada with a named challenger, working title 'Planning the upgrade path') is superseded: its template rhythm is kept and remapped to the real Ep03 script, as section 5 allows. Narration voice = Mark's voice (Gemini Charon, Flash TTS free tier). Challengers written as [FRENCH CHALLENGER] / [SPANISH CHALLENGER]; names not approved. All scenarios synthetic. Numbers that the script does not source are labelled 'illustrative' on screen."
---

# Maximo Application Suite 9.2 on OpenShift with DB2: Operators, Storage, HADR and Backup

**Series:** Moving to Maximo Application Suite 9.2, Episode 3 (scene-cue v3.0 of script v2.1)
**Area:** Area 2, Solution Architecture, Migration and Modernisation. **Presenter:** Mark (AI-generated presenter, labelled as AI on screen). **Narration voice:** Mark, Gemini Charon (Flash TTS, free tier). Mark's lines are the same voice on camera.
**Challengers:** [FRENCH CHALLENGER] (young French man, provisional voice Gemini Puck) and [SPANISH CHALLENGER] (young Spanish woman, provisional voice Gemini Leda). Names to be chosen by Flavio after the voice samples.
**Accent colour:** IBM Maximo blue #1F5FBF (light #5B8FE0). Technology tokens where items are compared: DB2 = Maximo blue, ORACLE = #C62828, SQL SERVER and items with no area colour = slate #8A99AD. Background deep navy #0B1726. Fonts Inter / JetBrains Mono. Icons Lucide, 2 px line.
**Format:** long, 16:9 master 1920x1080. Short and reel are cut later from this scene plan (cut plans at the end).

## How to read this file

- Spoken lines are unchanged from script v2.1. Speaker labels are remapped: `ADA` becomes `MARK`, and `CHALLENGER` becomes `[FRENCH CHALLENGER]` or `[SPANISH CHALLENGER]`. `NARRATION` is Mark's voice-over.
- Cues are on their own line in double square brackets, as in Standard 3.2, and are stripped before TTS. A scene cue opens a scene that lasts until the next scene cue. `[[+ ...]]` is a build step aligned to the first word of the text after it. Where a cue line splits a sentence, the sentence is spoken as one: the split only marks the word that triggers the visual.
- Keys: `id` scene id; `text` on-screen text (max 7 words a line, max 3 lines); `motion`; `beats` in-scene visual changes in seconds from scene start; `hold` silent seconds at scene start (reading pause, music bed only); `pip` presenter picture-in-picture; `slot` presenter slot; `photo` / `broll` asset brief; `kw` stock search keywords; `src` licence-safe source; `sfx`; `illustrative=true` for numbers the script does not source; `est` estimated time in the video (stamped by the validator at 145 words a minute). Data payloads for charts, matrices and the heatmap are in the YAML block at the end, keyed by scene id.
- **Asset policy for every photo and B-roll brief (Standard 3.4):** source from Pexels, Pixabay or Unsplash only (free licences, no attribution required; credit anyway as "Photos: Pexels / Pixabay / Unsplash contributors" in the description). Log URL, author, licence and download date in assets/manifest.csv. No brand logos or trademarks, no recognisable people in endorsing or sensitive contexts, nothing that shows a real client site or name, no editorial-only images, no AI images that imitate product screens. Every photo moves (Ken Burns 100 to 108% or a gentle pan).
- Chapter bar on every frame except the title slide, full-frame presenter open and close, and end card. Chapter wipe = 0.6 s Maximo-blue wipe with whoosh; the chapter bar updates on the same frame.

---

## 0. Title and series banner

[[T01 hook_burst | id=S01 | text="Same data. New platform." | motion=B-roll push-in from frame 1; blue light sweep; words punch in one by one; DB2 cylinder icon pops at 2.4 s | beats=0.8;1.6;2.4 | broll=Slow dolly along a dark server-room aisle with blue status lights, no logos | kw=server room aisle; data centre corridor | src=Pexels or Pixabay video | sfx=whoosh | est="0:00.0-0:03.7 (4 s)"]]

**NARRATION:** Moving to Maximo Application Suite nine point two.
[[TS title_slide | id=S02 | text="Maximo Application Suite 9.2 on OpenShift with DB2" | series="Moving to Maximo Application Suite 9.2" | subtitle="Operators, storage, HADR and backup on Azure and AWS" | motion=house-style title slide; elements slide in staggered 0.1 s; SCAITECHS logo | beats=1.2;2.4 | est="0:03.7-0:06.6 (3 s)"]]
Running it on Red Hat Open Shift,
[[KT kinetic | id=S03 | text="Red Hat OpenShift. DB2 underneath." | motion="Red Hat OpenShift" holds top; "DB2 underneath" slides up from below with blue underline sweep | beats=1.0 | est="0:06.6-0:08.7 (2 s)"]]
with D B two underneath.

---

## 1. Not a fix pack

[[CW chapter_wipe | id=S04 | chapter=1 | text="Chapter 1 - Not a fix pack" | hold=0.6 | sfx=whoosh | est="0:08.7-0:09.3 (1 s)"]]

[[T02 presenter | id=S05 | slot=[MARK ON SCREEN] | layout=split, Mark left, head fully in frame | photo=Right half: engineer with a tablet beside industrial equipment, slow pan | kw=engineer tablet plant room; maintenance engineer tablet | src=Pexels or Unsplash | motion=camera push from mid-shot to close-up starts at 2.0 s; lower third slides in from the left at 0.5 s: "Mark, AI presenter, SCAITECHS Academy" + AI-presenter label (4 s) | beats=0.5;2.0;4.5 | est="0:09.3-0:25.8 (17 s)"]]

**MARK:** Here's the first thing to accept.
[[+ step=2 | text="Maximo 7.6.1.2" | motion=version card types in on the right half]]
Moving from Maximo seven point six point one point two
[[+ step=3 | text="-> Maximo Application Suite 9.2" | motion=arrow draws, target card slides in under it]]
to Maximo Application Suite nine point two
[[+ step=4 | text="Not a fix pack." | motion=both cards fold into the keyword, blue underline sweep]]
is not a fix pack.
[[+ step=5 | text="Data: survives." | motion=keyword stack starts]]
Your business data survives almost intact.
[[+ step=6 | text="Everything else: changes." | motion=second keyword line builds]]
Nearly everything around it changes.

[[T04 architecture | id=S06 | text="Same data. New everything else." | motion=split diagram; DB2 cylinder fixed in the centre; left column "Maximo 7.6.1.2" (WebSphere cell, deployment manager, EAR file, VMM) builds, then each block slides right and morphs into its 9.2 counterpart (Liberty containers, operators, customisation archive, suite identity, AppPoints); active block glows as named | beats=2.0;4.0;6.0 | est="0:25.8-0:44.8 (19 s)"]]

**NARRATION:** The database is upgraded in place when Maximo Manage is activated against it.
[[+ step=2 | motion=left blocks slide across in stagger 0.12 s: runtime, platform, identity, licensing, customisation build, patching; each lands as its 9.2 block]]
Around it, the runtime, platform, identity, licensing, customisation build and patching are all new.
[[+ step=3 | text="Manage 9.2 runs on Java 25: recompile and retest every custom class" | motion=Java 25 badge pops on the customisation archive block; concept lower third]]
Manage nine point two also runs on Java twenty-five, so every custom class must be recompiled and retested.

[[T15 challenger | id=S07 | who=[FRENCH CHALLENGER] | text="Where does the time actually go? The cluster?" | motion=avatar chip slides in from the right with speech bubble, kinetic text; music dips | voice=Gemini Puck (provisional) | est="0:44.8-0:50.2 (5 s)"]]

**[FRENCH CHALLENGER]:** So where does the time actually go on these programmes? The cluster?

[[PH photo | id=S08 | text="The cluster: a few weeks of work" | photo=Full-bleed: wide shot of server racks with cabling, cool blue light | kw=server racks cabling; data centre racks | src=Pexels or Pixabay | motion=Ken Burns 100 to 106%, caption lower left | pip=Mark | sfx=tick | est="0:50.2-0:54.7 (5 s)"]]

**MARK:** Usually not. The cluster is a few weeks of work.
[[T10 risk_heatmap | id=S09 | text="Where the schedule risk sits" | motion=5x5 likelihood-impact grid fades in; risk dots drop one by one (cluster build low; data upgrade medium; customisation estate and integrations top right, pulsing) | beats=1.0;2.0;3.0 | illustrative=true | pip=Mark | est="0:54.7-0:59.3 (5 s)"]]
The biggest schedule risk is the customisation estate and the integrations.
[[T08 metric | id=S10 | text="Mid-sized estate: plan 5 to 8 months" | motion=counter ticks 0 to "5-8 months" over 1.0 s; second counter "2+ full rehearsals"; mini bar "production-sized copy" grows | beats=1.2;2.4;4.0 | pip=Mark | sfx=tick | est="0:59.3-1:07.2 (8 s)"]]
For a mid-sized estate, plan five to eight months, and at least two full rehearsals on a production-sized copy.

---

## 2. The upgrade route and its preconditions

[[CW chapter_wipe | id=S11 | chapter=2 | text="Chapter 2 - The upgrade route and its preconditions" | hold=0.6 | sfx=whoosh | est="1:07.2-1:07.8 (1 s)"]]

[[T05 migration_path | id=S12 | from="Maximo 7.6.0.10; Maximo 7.6.1.2; Maximo 7.6.1.3" | to="Maximo Manage 9.2" | motion=three source cards slide in left one by one, "to" card slides in right; token travels along the arrow | beats=1.2;2.4;3.6 | est="1:07.8-1:38.4 (31 s)"]]

**NARRATION:** The direct sources are Maximo seven point six point zero point ten, seven point six point one point two, or seven point six point one point three.
[[+ step=2 | text="Same database platform" | motion=three lanes draw: DB2 -> DB2 (blue), ORACLE -> ORACLE (red), SQL SERVER -> SQL SERVER (slate); each lane labelled]]
And the database platform must stay the same. D B two to D B two, Oracle to Oracle, sequel server to sequel server.
[[+ step=3 | text="ORACLE -> DB2 in the same step: Not supported" | motion=second arrow draws, red barrier drops across it with a short sting; risk flag pops]]
If you're on Oracle and want D B two, that's a separate project first,
[[+ step=4 | text="Moving Maximo 7.6.1.2 from ORACLE to DB2" | motion=series pointer card slides up]]
and an earlier video in this series covers it.

[[T13 checklist | id=S13 | text="Before the first rehearsal" | motion=items appear one by one, tick draws on as each is spoken, progress ring fills | items="Integrity Checker clean; No pending MAXOBJECTCFG / MAXSYSINDEXES changes; Custom triggers and views documented and disabled" | sfx=tick | est="1:38.4-1:48.3 (10 s)"]]

**NARRATION:** Before the first rehearsal, run the Integrity Checker and fix every error.
[[+ step=2 | motion=item 2 ticks; item 3 appears]]
Document and disable custom triggers, procedures and views, then reapply them.
[[PH photo | id=S14 | text="Keep the crypto property values" | photo=Full-bleed: close-up of a metal key and padlock on a dark desk, shallow focus | kw=padlock key close up; security key | src=Pixabay or Unsplash | motion=Ken Burns 100 to 107%; caption slides in; concept lower third "Crypto properties: needed to read encrypted data" | est="1:48.3-1:55.3 (7 s)"]]
Keep the crypto property values from the old system, because Manage needs them to read encrypted data.
[[T11 pitfall | id=S15 | text="Pitfall: archive copied from the old folder" | fix="Fix: build the archive from source control (reachable by URL; Java 25 rebuild)" | motion=warning icon shakes once; card flips from red-tinted "Pitfall" to blue "Fix" on "from source control" | est="1:55.3-2:02.3 (7 s)"]]
And build the customisation archive from source control, not from a copy of the old installation folder.

[[T14 timeline | id=S16 | text="Eight steps, one way" | steps="Cluster and storage; Dependencies; Core 9.2; Restore database copy; Install Manage pointing at it; Activate; Integrity Checker and checks; Smoke and regression tests" | motion=horizontal line draws left to right (linear), milestones pop as named, "now" marker slides along | beats=1.5;3.0;4.5;6.0;7.5 | est="2:02.3-2:12.7 (10 s)"]]

**NARRATION:** Then the sequence: cluster and storage, dependencies, Core, a restored copy of production on the target D B two, and Manage activated against it.
[[KT kinetic | id=S17 | text="Activation: one way." | motion=padlock icon draws on over "Activate"; words stack with blue underline sweep | sfx=tick | est="2:12.7-2:15.2 (2 s)"]]
Activation upgrades the schema, one way.
[[T03 pip | id=S18 | pip=Mark | main=timeline from S16 returns, camera zooms on "Restore database copy" | text="Rehearse on a copy. Keep the original backup." | motion=Mark PiP slides in lower right (25% width, head never cropped); two keyword chips pop under the zoomed milestone | beats=1.0;2.5 | est="2:15.2-2:19.3 (4 s)"]]
Always rehearse on a copy, and keep the original backup.

---

## 3. Operators: change the resource, not the pod

[[CW chapter_wipe | id=S19 | chapter=3 | text="Chapter 3 - Operators: change the resource, not the pod" | hold=0.6 | sfx=whoosh | est="2:19.3-2:19.9 (1 s)"]]

[[T04 architecture | id=S20 | text="How operators keep the cluster in shape" | nodes="CatalogSource; Subscription (channel 9.2.x); InstallPlan; ClusterServiceVersion; Custom resource; Deployments and pods" | motion=chain draws left to right, node by node, connectors as flowing dashed lines; active node glows as narration names it; loop arrow "reconcile" draws from pods back to the custom resource | beats=2.0 | est="2:19.9-2:48.8 (29 s)"]]

**NARRATION:** Everything in the cluster is installed and kept in shape by operators.
[[+ step=2 | motion=CatalogSource node glows; sub-label "IBM Maximo Operator Catalog, about monthly"]]
A catalog source points at IBM's Maximo Operator Catalog, refreshed roughly monthly.
[[+ step=3 | motion=Subscription node glows; channel badge "9.2.x"]]
A subscription asks for one operator on a named channel.
[[+ step=4 | motion=InstallPlan node glows; diff list icon]]
An install plan lists what will change.
[[+ step=5 | motion=Custom resource node glows; three child chips pop: suite, Manage workspace, DB2 instance]]
And the custom resource describes what you want: the suite, the Manage workspace, the D B two instance.
[[+ step=6 | motion=reconcile loop arrow animates continuously around pods and custom resource]]
The operator keeps reconciling the cluster back to that description.

[[T07 comparison | id=S21 | left="Maximo 7.6.1.2 habit" | right="Maximo Application Suite 9.2 rule" | rows="Edit the server, restart -> Change the custom resource; Fix pack on a planned weekend -> Pinned catalog, promoted test -> production; Restart to fix it -> Collect evidence, then restart" | motion=columns slide in, rows reveal with 0.12 s stagger during the reading pause, right cells highlight blue | hold=3.5 | beats=0.8;1.6;2.4 | est="2:48.8-2:55.6 (7 s)"]]

**NARRATION:** So the first working rule is simple.
[[KT kinetic | id=S22 | text="Change the resource, never the child." | motion=words punch in, "never" underlined in blue | sfx=tick | est="2:55.6-2:58.5 (3 s)"]]
Change the custom resource, never the child.
[[T04 architecture | id=S23 | text="Edits to owned objects are put back" | motion=camera zooms on the reconcile loop from S20; a hand-edited deployment turns amber, then the loop sweeps and resets it to blue | beats=1.5;3.0 | est="2:58.5-3:05.2 (7 s)"]]
An edit to a deployment the operator owns will be put back at the next reconcile.

[[PH photo | id=S24 | text="A logistics company: production moved to a new patch level at 11:20 on a Tuesday." | tag="Synthetic example" | photo=Full-bleed: warehouse aisle with racking and forklift, no people's faces, no signage | kw=warehouse aisle racking; logistics warehouse | src=Pexels or Pixabay | motion=Ken Burns pan left to right; scenario card slides up; clock icon ticks to 11:20 at 3.0 s | beats=3.0;6.0 | sfx=tick | est="3:05.2-3:17.6 (12 s)"]]

**NARRATION:** In one synthetic example, production Manage moved to a newer patch level in the middle of a working Tuesday, and users were logged out mid-transaction.
[[+ step=2 | text="Nobody had planned it." | motion=card text swaps; photo desaturates slightly]]
Nobody had planned it.

[[T15 challenger | id=S25 | who=[SPANISH CHALLENGER] | text="Without anyone pressing a button?" | motion=avatar chip slides in from the left with speech bubble; music dips | voice=Gemini Leda (provisional) | est="3:17.6-3:21.7 (4 s)"]]

**[SPANISH CHALLENGER]:** How does that happen without anyone pressing a button?

[[T12 code_diff | id=S26 | pip=Mark | text="Subscription and catalog source (illustrative)" | lang=yaml | motion=editor panel slides in; lines highlight in sequence; then diff mode: removed lines red-strike, added lines green-slide | illustrative=true | beats=2.0 | label="Illustrative, confirm for your release" | est="3:21.7-3:39.9 (18 s)"]]

**NARRATION:** Automatic install plan approval, and a catalog source pointing at a moving tag.
[[+ step=2 | motion=highlight moves to the catalog image line; small refresh icon spins once]]
A routine catalog refresh did the rest.
[[+ step=3 | motion=diff plays: installPlanApproval Automatic -> Manual; image moving tag -> dated tag; badge "promoted test -> production via change control"]]
The fix: manual approval for every production subscription, and a catalog pinned to a dated version and promoted from test through change control.

---

## 4. DB2 in the cluster

[[CW chapter_wipe | id=S27 | chapter=4 | text="Chapter 4 - DB2 in the cluster" | hold=0.6 | sfx=whoosh | est="3:39.9-3:40.5 (1 s)"]]

[[PH photo | id=S28 | text="DB2 in the cluster: the DB2 Universal Operator" | photo=Full-bleed: close-up of server front panels with blinking blue lights, shallow depth of field | kw=server lights close up; storage array | src=Pexels or Pixabay | motion=Ken Burns 100 to 108%, caption lower left | beats=2.5 | est="3:40.5-3:49.2 (9 s)"]]

**NARRATION:** Most clusters built with IBM's tooling run D B two inside the cluster, through the D B two Universal Operator.
[[T06 matrix | id=S29 | text="Two kinds of custom resource" | cols="Db2uCluster; Db2uInstance" | motion=grid builds row by row, icons pop per cell with stagger; Db2uInstance column highlights blue on "Start new deployments"; bottom row spans both | beats=1.0 | est="3:49.2-4:04.1 (15 s)"]]
There are two kinds of custom resource.
[[+ step=2 | motion=row "Status" fills: Db2uCluster warning icon "Older API, deprecated in the ibm-mas db2 role"]]
The older D B two U cluster is marked deprecated.
[[+ step=3 | motion=Db2uInstance tick "Recommended for new deployments"; row "Archive logs" fills RWO vs RWX; column highlight]]
Start new deployments on D B two U instance.
[[+ step=4 | text="Cannot be switched in place: moving between them is a migration" | motion=bottom row wipes across both columns, red-tinted]]
You can't switch between them in place; that's a migration.

[[T04 architecture | id=S30 | text="One DB2 pod, seven volumes" | motion=DB2 pod in the centre; volumes snap on one by one; blue disks (RWO): data, activelogs, tempts, auditlogs; teal shares (RWX): meta, archivelogs, backup; access-mode label locks with a padlock | beats=2.0;4.0 | est="4:04.1-4:23.5 (19 s)"]]

**NARRATION:** Each D B two pod needs several volumes, and the access mode can't be changed later without rebuilding the volume.
[[+ step=2 | motion=blue RWO disks snap on in stagger: data, activelogs, tempts]]
Data, active logs and temporary space go on read-write-once block storage.
[[+ step=3 | motion=teal RWX shares snap on: meta, backup, archivelogs]]
Metadata, backups and archived logs go on read-write-many shares.
[[+ step=4 | text="Role default 30Gi = laboratory size" | motion=size badge on archivelogs pulses]]
The tool defaults are laboratory sizes.
[[T09 chart | id=S31 | text="Size data at 2.5 to 3x today's database" | motion=bars grow from baseline: "Current database" slate, "Data volume to provision" blue with range bracket 2.5x to 3x; archivelogs badge flips from "role default 30Gi" to "sized from rehearsal"; takeaway title types in | beats=1.2;2.4;4.0 | illustrative=true | est="4:23.5-4:33.0 (10 s)"]]
Size data at two and a half to three times your current database, and size archived logs from what you measure in rehearsal.

[[T13 checklist | id=S32 | text="The settings that matter" | items="Instance type: DB2 Warehouse (db2wh); DB2_WORKLOAD = MAXIMO; Row-organised tables; One partition: no DB2 MPP; Memory requests = limits; Dedicated, tainted node; Archive logging on (LOGARCHMETH1); sslConnection=true" | motion=settings card; ticks draw on as each is spoken; progress ring fills | sfx=tick | est="4:33.0-4:51.6 (19 s)"]]

**NARRATION:** Then the settings that matter.
[[+ step=2 | motion=tick "Instance type: DB2 Warehouse (db2wh)" with note "as in IBM's own example"]]
The D B two Warehouse instance type, as in IBM's own example.
[[+ step=3 | motion=ticks "DB2_WORKLOAD = MAXIMO" and "Row-organised tables"]]
Workload set to Maximo. Row-organised tables.
[[+ step=4 | motion=tick "One partition: no DB2 MPP"]]
One partition, because no suite application supports partitioned D B two.
[[+ step=5 | motion=ticks "Memory requests = limits" and "Dedicated, tainted node"]]
Memory requests equal to limits, on a dedicated, tainted node.
[[T12 code | id=S33 | text="Circular logging is the default (illustrative)" | lang=shell | motion=terminal panel types the check; LOGARCHMETH1 = OFF line highlights red; update line slides in green; comment line about backup pending fades in | illustrative=true | beats=1.5;3.0 | label="Illustrative, confirm for your release" | est="4:51.6-4:58.2 (7 s)"]]
And archive logging switched on, because the default is circular logging, which allows offline backups only.

[[T15 challenger | id=S34 | who=[FRENCH CHALLENGER] | text="Circular logging: that bad for test?" | motion=avatar chip slides in from the right; speech bubble; music dips | voice=Gemini Puck (provisional) | est="4:58.2-5:02.8 (5 s)"]]

**[FRENCH CHALLENGER]:** Is circular logging really that bad for a test environment?

[[T07 comparison | id=S35 | pip=Mark | left="Circular logging" | right="Archive logging" | rows="Sandbox: fine -> fine; Online backup: no -> yes; Point-in-time recovery: no -> yes; HADR: blocker -> yes" | motion=columns slide in; rows reveal as named; blocker cells pulse red, archive column highlights blue | beats=1.5;3.0;4.5 | est="5:02.8-5:11.4 (9 s)"]]

**NARRATION:** For a sandbox, it's fine.
[[+ step=2 | motion=rows 2 to 4 reveal in stagger]]
For anything needing online backup, point-in-time recovery or H A D R, it's a blocker.
[[KT kinetic | id=S36 | text="Decide per environment." | motion=words stack with blue underline sweep | sfx=tick | hold=1.0 | est="5:11.4-5:13.7 (2 s)"]]
Decide per environment.

---

## 5. Storage classes: five rules

[[CW chapter_wipe | id=S37 | chapter=5 | text="Chapter 5 - Storage classes: five rules" | hold=0.6 | sfx=whoosh | est="5:13.7-5:14.3 (1 s)"]]

[[T06 matrix | id=S38 | text="Same pattern on both clouds" | cols="Azure; AWS; OpenShift Data Foundation" | rows="RWO; RWX; Avoid" | motion=grid builds row by row; cells pop with stagger; "Avoid" row red-tinted with cross icons | hold=1.5 | beats=0.5;1.5 | est="5:14.3-5:27.8 (13 s)"]]

**NARRATION:** On both clouds the pattern is the same.
[[+ step=2 | motion=RWO row highlights]]
Block disks for databases,
[[+ step=3 | motion=RWX row highlights]]
network file shares for anything shared,
[[+ step=4 | motion=Avoid row highlights; cross icons pop]]
and no object storage pretending to be a file system.

[[PH photo | id=S39 | text="A water utility: attachments worked on one pod, failed on three." | tag="Synthetic example" | photo=Full-bleed: water treatment basins or pipework at a treatment works, no signage | kw=water treatment plant; pipes valves industrial | src=Pexels or Pixabay | motion=Ken Burns 100 to 106%; scenario card slides up | beats=2.0 | est="5:27.8-5:32.7 (5 s)"]]

**NARRATION:** In a synthetic example, attachments worked with one user interface pod.
[[T04 architecture | id=S40 | text="One pod fine. Three pods: two pending." | motion=one UI pod with doc links claim (RWO) attached; scale to three; pods 2 and 3 turn amber "Pending: volume attach error"; claim badge "default class: RWO" glows | beats=1.5;3.0 | est="5:32.7-5:43.1 (10 s)"]]
Scaled to three, two pods stayed pending with a volume attach error.
[[+ step=2 | motion=claim badge "doc links claim: default class, read-write-once" pulses]]
The doc links claim sat on the cluster's default class, which was read-write-once.
[[T11 pitfall | id=S41 | text="Pitfall: doc links on the default class (RWO)" | fix="Fix: RWX claim; checksum-verified copy of 1 TB+; no Manage claim on the default class without review" | motion=warning icon shakes once; card flips from red-tinted "Pitfall" to blue "Fix"; three fix items reveal | beats=2.0;4.0;6.0 | est="5:43.1-5:53.8 (11 s)"]]
The fix was a read-write-many claim, a checksum-verified copy of over a terabyte, and a rule that no Manage claim uses the default class without review.

[[KT kinetic | id=S42 | text="Five rules. Most incidents prevented." | motion=numerals 1 to 5 flick past, words stack | sfx=tick | est="5:53.8-5:56.3 (2 s)"]]

**NARRATION:** Five rules prevent most incidents.
[[T13 checklist | id=S43 | text="Storage class: five rules" | items="1. WaitForFirstConsumer, a DB2 node in every zone; 2. reclaimPolicy: Retain; 3. Size RWX for throughput; 4. allowVolumeExpansion: true; 5. Test permissions, hard links, locking" | motion=numbered cards appear one by one, tick draws on as each is spoken; progress ring fills | sfx=tick | est="5:56.3-6:15.7 (19 s)"]]
Bind the volume where the pod first lands, and keep a D B two node in every zone.
[[+ step=2 | motion=card 2 ticks]]
Set reclaim to retain, so deleting a namespace doesn't delete the database.
[[+ step=3 | motion=cards 3 and 4 tick]]
Size shared storage for throughput. Allow expansion.
[[+ step=4 | motion=card 5 ticks; ring completes]]
And test permissions, hard links and locking on every share.

[[T15 challenger | id=S44 | who=[SPANISH CHALLENGER] | text="Why does the zone matter so much?" | motion=avatar chip slides in from the left; speech bubble | voice=Gemini Leda (provisional) | est="6:15.7-6:19.0 (3 s)"]]

**[SPANISH CHALLENGER]:** Why does the zone matter so much?

[[T03 pip | id=S45 | pip=Mark | main=Animated map: three zones; DB2 disk in zone 1; after a node pool upgrade the only tainted DB2 node sits in zone 2; DB2 pod status "Pending" | text="A block disk lives in one zone" | motion=Mark PiP slides in lower right; zones draw; disk drops into zone 1; node slides to zone 2; Manage pods turn green one by one; DB2 pod stays amber "Pending" | beats=2.0;4.0;6.0;8.5 | est="6:19.0-6:37.2 (18 s)"]]

**NARRATION:** Because a block disk lives in one zone.
[[+ step=2 | motion=node pool upgrade sweep; DB2 node lands in zone 2]]
In one synthetic case, a node pool upgrade left the only D B two node in zone two, while the disks sat in zone one.
[[+ step=3 | motion=Manage pods return green; DB2 pod pulses amber "Pending"]]
Every Manage pod came back. D B two stayed pending.

---

## 6. HADR: the standby you can trust

[[CW chapter_wipe | id=S46 | chapter=6 | text="Chapter 6 - HADR: the standby you can trust" | hold=0.6 | sfx=whoosh | est="6:37.2-6:37.8 (1 s)"]]

[[T02 presenter | id=S47 | slot=[MARK ON SCREEN] | layout=full frame, Mark seated at the meeting table; board with logo and topic title in focus behind | motion=gentle push-in starts at 1.0 s; keyword types under Mark | beats=1.0;3.0;6.0 | est="6:37.8-6:47.8 (10 s)"]]

**MARK:** Now resilience.
[[+ step=2 | text="An untested standby is a theory." | motion=keyword under Mark, blue underline sweep]]
A standby that has never been tested is a theory.
[[+ step=3 | text="4 patterns. 2 quiet failures." | motion=keyword swaps]]
Let's look at four patterns, and two ways they quietly fail.

[[T06 matrix | id=S48 | text="Four HADR patterns (indicative, synthetic)" | cols="A. Single pod, operator restart; B. In-cluster HADR across zones; C. HADR to a second region; D. External DB2 on VMs with HADR and Pacemaker" | rows="Recovery after zone loss; Data loss; Effort; Best fit" | motion=columns slide in as each is named; cells pop with stagger; the column being spoken highlights blue | beats=1.0 | est="6:47.8-7:13.0 (25 s)"]]

**NARRATION:** A single pod restarts in minutes, but can't survive losing its zone.
[[+ step=2 | motion=column B reveals, zone-loss cell ticks]]
H A D R across zones survives that, with no committed work lost in normal operation.
[[+ step=3 | motion=column C reveals]]
H A D R to a second region covers a regional disaster.
[[+ step=4 | motion=column D reveals; "Survives cluster rebuild" tick pulses]]
External D B two on virtual machines gives your D B As a familiar model that outlives any cluster rebuild.

[[T09 chart | id=S49 | text="NEARSYNC: default choice across zones in one region" | motion=sync-mode ladder SYNC -> NEARSYNC -> ASYNC -> SUPERASYNC builds top to bottom; "data safety" line draws falling, "response time" line draws improving; NEARSYNC mark turns blue and pulses; SUPERASYNC labelled "distant recovery region" | beats=1.0;2.0;3.0;4.5 | illustrative=true | est="7:13.0-7:21.2 (8 s)"]]

**NARRATION:** Near sync is the usual choice across zones in one region. Super async is for a distant recovery region.

[[PH photo | id=S50 | text="A hospital estates provider: takeover in two minutes, users down for forty." | tag="Synthetic example" | photo=Full-bleed: empty hospital corridor at night, soft light, no people, no signage | kw=empty hospital corridor; hospital hallway night | src=Pexels or Unsplash | motion=slow push-in; scenario card slides up | sfx=tick | est="7:21.2-7:22.9 (2 s)"]]

**NARRATION:** Now the failures.
[[T08 metric | id=S51 | text="Takeover 2 min. Users down 40 min." | motion=two counters tick up over 1.0 s: "Takeover: under 2 min" (blue), "User errors: 40 min" (red); delta arrow animates; mini bars grow | beats=1.2;2.4 | sfx=tick | est="7:22.9-7:29.5 (7 s)"]]
In one synthetic test, takeover finished in under two minutes, but users saw errors for forty.
[[T04 architecture | id=S52 | text="Point Manage at the current primary" | motion=Manage node with connection line to "old primary" (amber); takeover swaps roles; line stays on old primary and flashes red; then a "stable service name" node draws between Manage and DB2 and the line re-routes to the new primary; runbook icon pops | beats=1.5;3.0;5.0 | est="7:29.5-7:41.9 (12 s)"]]
Manage still pointed at the old primary.
[[+ step=2 | motion=service node draws; connection re-routes; runbook check icon pops]]
The fix was a stable service name that always selects the current primary, and a runbook check of Manage connections after every takeover.

[[T11 pitfall | id=S53 | text="A housing maintenance group: six months of green dashboards, three tablespaces unusable on the standby." | tag="Synthetic example" | fix="Fix: BLOCKNONLOGGED = YES; monthly tablespace check on the standby" | photo=Thin photo strip: rows of dashboards on monitors, out of focus | kw=monitoring dashboards screens blurred | src=Pexels | motion=warning icon shakes once; green status lights flip to red one by one on the strip; card flips to "Fix" on "Set block non-logged" | beats=2.0;4.0 | est="7:41.9-7:51.8 (10 s)"]]

**NARRATION:** In another, six months of green dashboards hid a broken standby.
[[+ step=2 | motion=non-logged load icon slides in; arrow to standby breaks]]
A nightly job used a non-logged load, which a standby can't replay.
[[T12 code | id=S54 | text="Block non-logged loads; check the standby (illustrative)" | lang=shell | motion=terminal panel types the update line, highlight; then the standby check line types and its tablespace-state output fades in with one row highlighted | illustrative=true | beats=1.5;3.0 | label="Illustrative, confirm for your release" | est="7:51.8-7:57.6 (6 s)"]]
Set block non-logged to yes, and check tablespace state on the standby every month.

[[T15 challenger | id=S55 | who=[FRENCH CHALLENGER] | text="Reports on the standby?" | motion=avatar chip slides in from the right; speech bubble | voice=Gemini Puck (provisional) | est="7:57.6-8:01.8 (4 s)"]]

**[FRENCH CHALLENGER]:** Can we at least run reports on the standby?

[[T03 pip | id=S56 | pip=Mark | main=Standby node with a "reads on standby" switch and a licence document icon | text="A setting AND a licence question" | motion=Mark PiP slides in; switch flips on at "Technically, yes"; licence icon pops with amber outline on "licence question"; "Check your entitlement first" chip types in | beats=1.0;3.0;5.5 | est="8:01.8-8:10.4 (9 s)"]]

**NARRATION:** Technically, yes. But reads on a standby are a licence question as well as a setting. Check your entitlement first.
[[KT kinetic | id=S57 | text="HADR protects DB2 only." | motion=words punch in; "DB2" in blue | sfx=tick | est="8:10.4-8:15.0 (5 s)"]]
And remember: H A D R protects D B two only.
[[T13 checklist | id=S58 | text="Needs its own recovery plan" | items="MongoDB; Core; Manage; Attachments" | motion=items appear one by one with amber "own plan" badges; progress ring fills | est="8:15.0-8:19.1 (4 s)"]]
MongoDB, Core, Manage and attachments need their own recovery plan.

---

## 7. Backup layers and upgrade order

[[CW chapter_wipe | id=S59 | chapter=7 | text="Chapter 7 - Backup layers and upgrade order" | hold=0.6 | sfx=whoosh | est="8:19.1-8:19.7 (1 s)"]]

[[T04 architecture | id=S60 | text="Eight layers of a complete backup" | layers="Cluster definition; Operator state; Suite Core (MongoDB); Licensing; Manage database (DB2); Attachments; Customisation archive; Secrets and keys" | motion=stack builds upwards layer by layer with 0.1 s stagger; DB2 layer glows on "D B two is only one"; a cloud icon lifts copies off the cluster | beats=1.0;2.0;3.0;4.0;5.5;7.5 | est="8:19.7-8:35.0 (15 s)"]]

**NARRATION:** A complete backup has eight layers, from the cluster definition in Git to the keys in a vault. D B two is only one.
[[+ step=2 | motion=cloud icon lifts copies of each layer outside the cluster boundary]]
Keep copies outside the cluster, or a cluster loss takes them too.

[[PH photo | id=S61 | text="A rail maintenance organisation: archive log share 100 per cent full at 02:00 during rehearsal." | tag="Synthetic example" | photo=Full-bleed: railway depot or tracks at night under floodlights, no logos, no people | kw=railway depot night; train tracks night lights | src=Pexels or Pixabay | motion=Ken Burns pan; scenario card slides up | beats=2.5 | est="8:35.0-8:40.0 (5 s)"]]

**NARRATION:** In one synthetic rehearsal, the database upgrade stopped five hours in.
[[T09 chart | id=S62 | text="Size from rehearsal. Alert at 70%." | motion=line draws left to right: archive log share usage over the rehearsal, rising to 100% at 02:00 (5 h in); horizontal line "30Gi role default" ; amber alert line at 70% draws; takeaway types in | beats=1.5;3.0;5.0;7.0 | illustrative=true | est="8:40.0-8:54.9 (15 s)"]]
Archive logging was on, but the archive log share kept its thirty gigabyte default, and the upgrade wrote many times the daily volume.
[[+ step=2 | motion=margin band appears above the measured peak; 70% alert marker pulses]]
Size it from rehearsal, add a margin, and alert at seventy per cent.

[[T14 timeline | id=S63 | text="Order of operations for later upgrades" | steps="1. Verified backup of every layer; 2. MongoDB to a certified version; 3. OpenShift to a supported EUS release; 4. Newest catalog for the current release; 5. DB2, if the target needs it; 6. Core, then each application; 7. Integrity Checker, smoke and regression tests" | motion=process line draws; milestones pop and tick in order as named | beats=1.5 | est="8:54.9-9:09.3 (14 s)"]]

**NARRATION:** For later upgrades, order matters. Back up everything.
[[+ step=2 | motion=milestones 2 and 3 tick]]
Bring MongoDB and Open Shift to versions supported at both levels.
[[+ step=3 | motion=milestones 4 to 6 tick in sequence]]
Adopt the newest catalog, upgrade D B two if needed, then Core, then each application.
[[T11 pitfall | id=S64 | text="Pitfall: suite routingMode = path" | fix="Fix: check routingMode = subdomain before 9.2 (IBM technote 7280506)" | motion=warning chip shakes once; card shows "after upgrade to 9.2: home page cannot be reached"; flips to blue "Fix" on "Check it's set to subdomain" | beats=3.0;6.0;9.0 | est="9:09.3-9:26.3 (17 s)"]]
One trap IBM has confirmed in a technote: some versions of its install tooling set the suite routing mode to path, and after the upgrade to nine point two the home page can't be reached.
[[+ step=2 | motion=card flips to Fix]]
Check it's set to subdomain first.

---

## 8. Where to run DB2

[[CW chapter_wipe | id=S65 | chapter=8 | text="Chapter 8 - Where to run DB2" | hold=0.6 | sfx=whoosh | est="9:26.3-9:26.9 (1 s)"]]

[[T07 comparison | id=S66 | text="Where should DB2 run?" | cols="In-cluster DB2 (Universal Operator); External DB2 on VMs; Managed DB2 service" | rows="Installed by; Patching; High availability; Survives cluster rebuild; Typical fit" | motion=three columns slide in; rows reveal as each column is discussed; amber stamp "Manage support: to confirm for your release" thumps onto the managed column | beats=1.0;2.0 | est="9:26.9-9:53.0 (26 s)"]]

**NARRATION:** So where should D B two run?
[[+ step=2 | motion=in-cluster column highlights blue]]
In the cluster, it's the standard IBM pattern, and a good fit for new estates.
[[+ step=3 | motion=VM column highlights; "Survives cluster rebuild" tick pulses]]
On virtual machines, your D B As keep a familiar model with H A D R and Pacemaker, and the database survives any cluster rebuild.
[[+ step=4 | motion=managed column highlights; amber stamp lands]]
Managed services exist on A W S, but support for Manage is still to confirm.
[[PH photo | id=S67 | text="Azure: plan on the cluster or on virtual machines" | photo=Full-bleed: aerial view of a large data centre building or cloud-region campus, no logos | kw=data center aerial; cloud data centre building | src=Pexels or Pixabay | motion=slow aerial drift; caption lower left | est="9:53.0-10:00.4 (7 s)"]]
On Azure there's no Microsoft-managed D B two service, so plan on the cluster or on virtual machines.

[[T02 presenter | id=S68 | slot=[MARK ON SCREEN] | layout=full frame, Mark at the table, tablet raised | motion=Mark raises the tablet; checklist icon pops beside him at 1.5 s | beats=1.5 | est="10:00.4-10:05.4 (5 s)"]]

**MARK:** Here's the checklist we'd want signed before the first production build.

[[T13 checklist | id=S69 | text="Checklist" | items="Same database platform; Integrity Checker clean; Archive from source, Java 25; Manual approval, catalog pinned; Db2uInstance, right access mode per volume; Workload MAXIMO, archive logging on; Named storage class per claim, Retain; A DB2 node in every zone; Takeover rehearsed with users connected; Backups off the cluster, timed restore drill" | motion=slides return full screen; chapter bar shows "Checklist"; items tick one by one as spoken; progress ring fills | sfx=tick | est="10:05.4-10:35.1 (30 s)"]]

**NARRATION:** Same database platform. Integrity Checker clean. Archive built from source on Java twenty-five.
[[+ step=2 | motion=items 4 and 5 tick]]
Manual approval in production, catalog pinned. D B two U instance with the right access mode on every volume.
[[+ step=3 | motion=items 6 and 7 tick]]
Workload set to Maximo, archive logging on. A storage class named for every claim, set to retain.
[[+ step=4 | motion=items 8 and 9 tick]]
A D B two node in every zone. Takeover rehearsed with users connected.
[[+ step=5 | motion=item 10 ticks; ring completes]]
Backups off the cluster, and a timed restore drill.

[[T15 challenger | id=S70 | who=[SPANISH CHALLENGER] | text="If I had to pick one habit?" | motion=avatar chip slides in from the left; speech bubble | voice=Gemini Leda (provisional) | est="10:35.1-10:38.4 (3 s)"]]

**[SPANISH CHALLENGER]:** If I had to pick one habit?

[[KT kinetic | id=S71 | text="Test the production shape." | motion=words punch in one by one; blue underline sweep; Mark's voice | sfx=tick | est="10:38.4-10:40.5 (2 s)"]]

**MARK:** Test the production shape.
[[T02 presenter | id=S72 | slot=[MARK ON SCREEN] | layout=split, Mark left; right half animated keyword stack | motion=keywords build as spoken: "Scaled", "Failed over", "Restored", "Patched" | beats=2.0;4.5;7.0;9.5 | est="10:40.5-10:55.8 (15 s)"]]
None of the six scenarios was a product defect.
[[+ step=2 | text="Platform defaults. Untested assumptions." | motion=keyword stack header changes]]
Each came from a platform default or an untested assumption, and each was caught by a test that scaled, failed over, restored or patched the way production will.

---

## 9. Close and end card

[[CW chapter_wipe | id=S73 | chapter=9 | text="Close" | hold=0.6 | sfx=whoosh | est="10:55.8-10:56.4 (1 s)"]]

[[T13 checklist | id=S74 | text="Three takeaways" | items="Change the resource, not the pod; Right access mode, right zone, retained; Rehearse takeover and restore" | motion=summary card; each takeaway ticks as spoken; progress ring fills | sfx=tick | est="10:56.4-11:08.8 (12 s)"]]

**NARRATION:** Change the resource, not the pod.
[[+ step=2]]
Put every volume on the right access mode, in the right zone, and keep it.
[[+ step=3]]
Rehearse takeover and restore before you need them.
[[T02 presenter | id=S75 | slot=[MARK ON SCREEN] | layout=full frame, call to action; series card slides in at 3.0 s: "Next: OpenShift, Azure and DB2 for Maximo Teams" | motion=gentle push-in; website card "scaitechs.com: full guide with every table" | beats=1.0;3.0;5.5 | est="11:08.8-11:22.0 (13 s)"]]
The full guide, with every table from this video, is on the Sky Tecks website. Next in the series: Open Shift, Azure and D B two for Maximo teams, the day-to-day view.

[[EC end_card | id=S76 | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | contact="info@scaitechs.com; UK landline (house end card)" | pointers="Moving Maximo 7.6.1.2 from ORACLE to DB2; OpenShift, Azure and DB2 for Maximo Teams" | disclaimer="General information only. Indicative information; examples are synthetic. Validate with vendor documentation, the IBM Software Product Compatibility Report for your patch level, your licence terms and your own testing. SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice, or for decisions based on this content." | ai_notice="Mark is an AI-generated presenter. The voice is synthetic." | motion=end card elements slide in staggered; music rises to -22 LUFS after the last word | beats=1.5;3.0 | est="11:22.0-11:31.5 (10 s)"]]

**NARRATION:** Thanks for watching. The presenter and voice are AI-generated. Examples are synthetic; always validate with the vendor's documentation and your own testing.

---

## Data payloads (YAML, keyed by scene id)

```yaml
data:
  S09:   # T10 risk heatmap, illustrative, labelled on screen
    title: "Where the schedule risk sits (illustrative)"
    axes: {x: "Impact 1-5", y: "Likelihood 1-5"}
    risks:
      - {label: "Cluster build", x: 2, y: 2}
      - {label: "Database upgrade on activation", x: 3, y: 2}
      - {label: "Customisation estate (Java 25 rebuild)", x: 5, y: 4, pulse: true}
      - {label: "Integrations", x: 4, y: 5, pulse: true}
      - {label: "Identity and licensing", x: 3, y: 3}
  S10:   # T08 counters, from the script
    counters:
      - {label: "Mid-sized estate", value: "5-8", unit: "months"}
      - {label: "Full rehearsals, production-sized copy", value: "2+", unit: ""}
    note: "Indicative planning range, from the guide"
  S26:   # T12 YAML diff, illustrative (names and tag pattern are placeholders)
    code: |
      # Subscription (production)
      spec:
        channel: 9.2.x
        name: ibm-mas
        source: ibm-operator-catalog
      - installPlanApproval: Automatic
      + installPlanApproval: Manual
      # CatalogSource
      - image: icr.io/cpopen/ibm-maximo-operator-catalog:<moving-tag>
      + image: icr.io/cpopen/ibm-maximo-operator-catalog:<dated-tag>   # promoted test -> production
    highlight_order: [installPlanApproval, image]
  S29:   # T06 matrix, from the script
    columns: [Db2uCluster, Db2uInstance]
    rows:
      - {row: "Status", Db2uCluster: "Older API, deprecated in the ibm-mas db2 role", Db2uInstance: "Recommended for new deployments"}
      - {row: "Archive logs", Db2uCluster: "RWO by default", Db2uInstance: "RWX by default"}
      - {row: "Switch", span: "Cannot be switched in place: moving between them is a migration"}
  S31:   # T09 bar chart, illustrative
    title: "Size data at 2.5 to 3x today's database (illustrative)"
    unit: "GB"
    bars:
      - {label: "Current database", value: 400, colour: slate}
      - {label: "Data volume to provision (2.5x to 3x)", value_range: [1000, 1200], colour: blue}
    badge: {from: "role default 30Gi", to: "archivelogs: sized from rehearsal"}
  S33:   # T12 shell, illustrative (database name and path are placeholders)
    code: |
      db2 get db cfg for <dbname> | grep LOGARCHMETH1
        First log archive method (LOGARCHMETH1) = OFF      # circular logging
      db2 update db cfg for <dbname> using LOGARCHMETH1 DISK:<archive-log-path>
      # the database then needs a full backup before use (backup pending)
    highlight_order: [2, 3]
  S35:   # T07, from the script
    columns: ["Circular logging", "Archive logging"]
    rows:
      - ["Sandbox", "fine", "fine"]
      - ["Online backup", "no", "yes"]
      - ["Point-in-time recovery", "no", "yes"]
      - ["HADR", "blocker", "yes"]
  S38:   # T06, from the script
    columns: [Azure, AWS, "OpenShift Data Foundation"]
    rows:
      - {row: RWO, Azure: "Premium SSD managed disks", AWS: "EBS gp3", "OpenShift Data Foundation": "Ceph RBD"}
      - {row: RWX, Azure: "Azure Files Premium (NFS) or Azure NetApp Files", AWS: "Amazon EFS or FSx for NetApp ONTAP", "OpenShift Data Foundation": "CephFS"}
      - {row: Avoid, Azure: "Blob CSI (no hard links)", AWS: "Object storage mounted as a file system", "OpenShift Data Foundation": "-"}
  S48:   # T06, qualitative, labelled "indicative, synthetic"
    columns: ["A. Single pod, operator restart", "B. In-cluster HADR across zones", "C. HADR to a second region", "D. External DB2 on VMs with HADR and Pacemaker"]
    rows:
      - {row: "Recovery after zone loss", A: "not survived", B: "takeover in minutes", C: "survives regional loss", D: "takeover in minutes"}
      - {row: "Data loss", A: "restore point", B: "none in normal operation (NEARSYNC/SYNC)", C: "possible, mode dependent", D: "mode dependent"}
      - {row: "Effort", A: "low", B: "medium", C: "high", D: "high"}
      - {row: "Best fit", A: "sandbox and test", B: "production in one region", C: "regional disaster recovery", D: "DBA-led estates, survives cluster rebuild"}
  S49:   # T09 two-line chart, illustrative ranking (no numbers shown)
    title: "Sync modes: safety vs response time (illustrative)"
    x: [SYNC, NEARSYNC, ASYNC, SUPERASYNC]
    series:
      - {name: "Data safety", values: [5, 4, 3, 1]}
      - {name: "Response time", values: [1, 3, 4, 5]}
    highlight: NEARSYNC
  S51:   # T08 counters, from the script
    counters:
      - {label: "Takeover", value: "< 2", unit: "min", colour: blue}
      - {label: "User errors", value: "40", unit: "min", colour: red}
  S54:   # T12 shell, illustrative
    code: |
      db2 update db cfg for <dbname> using BLOCKNONLOGGED YES
      # monthly, on the standby:
      db2pd -db <dbname> -tablespaces
    highlight_order: [1, 3]
  S62:   # T09 line chart, illustrative
    title: "Archive log share during rehearsal (illustrative)"
    x_label: "Hours into the upgrade"
    y_label: "% of share used"
    series:
      - {name: "Share used (30Gi default)", points: [[0, 5], [1, 22], [2, 41], [3, 63], [4, 84], [5, 100]]}
    lines:
      - {label: "Alert at 70%", y: 70, colour: amber}
    annotation: {x: 5, text: "02:00, upgrade stops"}
  S66:   # T07, from the script
    columns: ["In-cluster DB2 (Universal Operator)", "External DB2 on VMs", "Managed DB2 service"]
    rows:
      - ["Installed by", "IBM tooling, operator", "DBA team", "Cloud provider"]
      - ["Patching", "Operator, with the catalog", "DBA team", "Provider"]
      - ["High availability", "HADR across zones", "HADR and Pacemaker", "Provider feature"]
      - ["Survives cluster rebuild", "No", "Yes", "Yes"]
      - ["Typical fit", "New estates, standard IBM pattern", "Existing DBA model", "AWS only; Manage support to confirm"]
    stamp: {column: 3, text: "Manage support: to confirm for your release"}
```

## Short (2 to 3 min) and reel (40 to 60 s) cut plans from this scene plan

- **Short**, target 2:30, presenter Mark: S01 hook (0:00 to 0:03) / S05 Mark split, first two lines / S06 split diagram / S24 logistics scenario photo / S26 subscription diff (pip=Mark) / S30 DB2 pod with seven volumes / S32 settings checklist (first three ticks) / S50 hospital photo then S51 counters "2 min vs 40 min" / S52 service-name fix / S74 three takeaways / end card. Templates used: T01, T02, T04, PH, T12, T13, T08: 7 distinct, 2 PiP moments (S26, S52 with pip=Mark), counters 1, photos 3.
- **Reel**, target 50 s, 9:16, Mark on screen most of the time: "Moving to Maximo Application Suite nine point two is not a fix pack." (T02 with kinetic words) / reconcile-loop card S20 with "Change the custom resource, never the child." (KT) / S51 counters "Two minutes to take over, forty minutes of errors." / "Test the production shape." (KT) / end card with guide link. Counter 1, photo 1 (S50 strip), KT 2, 3 templates. Reel narration needs its own short script (J07); this file only fixes the visuals.

## Self-check against Visual Standard v3 (generated by j09_validate.py) - v3.1 re-run, presenter Mark

| # | Rule (Visual Standard v3, long format) | Required | This file | Result |
|---|---|---|---|---|
| 1 | Narration identical to source (turns, order, words) | 0 differences | 40/40 turns, 0 differences | PASS |
| 2 | Speaker labels use presenter / [FRENCH or SPANISH CHALLENGER] | 0 | 0 legacy labels | PASS |
| 3 | Runtime (long 10 to 14.5 min) | 10:00 to 14:30 | 11:31.5 | PASS |
| 4 | Max seconds with no visual change | <= 12 s | 10.3 s (at 9:36.4) | PASS |
| 5 | Max static seconds in first 30 s | <= 4 s | 2.9 s | PASS |
| 6 | Hook: first visual + spoken line within 5 s | T01 at 0 s, speech < 5 s | T01 at 0.0 s; speech at 0.0 s | PASS |
| 7 | Title slide within 5 to 8 s of start, max 4 s | start <= 8 s, <= 4 s | 0:03.7 2.9 s | PASS |
| 8 | Animated diagrams that build (T04, T05, T10) | >= 4 | 9 | PASS |
| 9 | Animated charts or counters (T08, T09) | >= 3 | 5 | PASS |
| 10 | Photos or B-roll (licence-safe) | >= 6 | 11 | PASS |
| 11 | Code / SQL highlight panels (T12) | >= 2 | 3 | PASS |
| 12 | Comparison tables or matrices (T06, T07) | >= 2 | 6 | PASS |
| 13 | Timeline or process animations (T14) | >= 1 | 2 | PASS |
| 14 | Kinetic typography key points (KT) | >= 6 | 7 | PASS |
| 15 | Picture-in-picture presenter moments | >= 3 | 8 | PASS |
| 16 | Challenger question cards (T15) | >= 2 | 6 | PASS |
| 17 | Distinct layout templates (T01-T15) | >= 8 | 15 (T01, T02, T03, T04, T05, T06, T07, T08, T09, T10, T11, T12, T13, T14, T15) | PASS |
| 18 | Same template twice in a row (chapter wipes ignored) | 0 | 0 | PASS |
| 19 | Largest template share of runtime | < 25% | T04 16.2% | PASS |
| 20 | Visual changes per minute (worst minute) | >= 6 | 14 (average 21) | PASS |
| 21 | Max gap between pattern interrupts | <= 75 s | 33 s | PASS |
| 22 | Every scene on screen at least 1.5 s (no zero-length scenes) | 0 | 0 short | PASS |
| 23 | Kinetic typography scenes max 6 s | 0 | 0 over | PASS |
| 24 | Kinetic typography max 6 words on screen | 0 | 0 over | PASS |
| 25 | Full-bleed photo / B-roll per chapter (close excluded) | every content chapter | 8/8 chapters | PASS |
| 26 | Lint: product names in full, DB names in capitals | clean | clean | PASS |
| 27 | Lint: no retired names or unapproved challenger names | none | none | PASS |

### v3.1 status (peer review P3b, 21 Dec 2026)
- Resolved in v3.1: spoken 'Episode three' and 'Episode one covers it' removed; on-screen 'Episode 3', 'Episode 1', 'Episode 4' removed from the title slide, series pointer, next card and end card; code panels labelled. Still open for Flavio: the spoken hook (see notes below).
- Earlier OPEN POINT lines below are kept for history; where they conflict with this status, this status applies.

### Notes on the self-check
- **Spoken hook:** the first spoken line is still the series line ("Moving to Maximo Application Suite nine point two."), because the narration must stay word for word. The visual hook ("Same data. New platform.", B-roll, DB2 icon) starts at frame 1. **Open point for Flavio:** a stronger spoken hook would need a script v2.2 cold open, e.g. moving Mark's line "Moving from Maximo seven point six point one point two to Maximo Application Suite nine point two is not a fix pack." to 0:00.
- **Runtime:** the timing model uses about 145 words a minute plus the reading holds. That is the measured pace of the v2 narration in RECONCILIATION_20Dec, so the estimate is about 11 to 12 minutes, not the script's 13:20 target (which assumed about 120 words a minute). The word-timestamp pass in the factory replaces these estimates.
- **Pattern interrupts** counted: template family change, presenter cut, PiP entry, challenger card, photo, counter, chapter wipe, sound accent (Standard 1.12).
- **Presenter appearances:** Mark full or split at S05, S47, S68, S72 and S75. PiP at S08 to S10, S18, S26, S35, S45 and S56. The lower third appears on his first appearance (S05) only.
- **Code panels** (S26, S33, S54) use placeholders (`<dbname>`, `<moving-tag>`, `<dated-tag>`, `<archive-log-path>`) and are labelled illustrative. Please have them checked in the Gemini technical review before render.
- **Legacy items not carried over:** the script header's "Voice: Antonia" and "[ADA ON SCREEN]" are replaced by Mark and Charon. The end card AI notice now names Mark.
