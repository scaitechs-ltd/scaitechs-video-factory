---
peer_review: "v3.1, peer review P3b 21 Dec 2026: supersedes MAS92_Ep04_SceneCues_v3.0.md (1Yjs8Gqie7TuieMi8z2-4n_w3N7Af-yZU). Narration matches MAS92_Ep04_Script_v2.2.md; code and SQL panels labelled 'Illustrative, confirm for your release'; worked sizing cards labelled as synthetic planning values; fixes listed in PeerReview_MAS92_Ep04_v1.0.md."
clearance: public
title: MAS92_Ep04 scene-cue script v3.1 (Visual Standard v3)
source: MAS92_Ep04_Script_v2.2.md (narration taken from it word for word; Drive id in INDEX_PeerReview_Mark_MAS92_v1.0.md)
standard: SCAITECHS Video Visual Standard v3.0 (Google Doc 1BIXWjKjfh6n6vQV9igEocVCNI_J-6vxtkxPTyZ2a8DI)
style_reference: MAS92_Ep03_SceneCues_v3.0.md (Drive 1n43EXg1inRGZGlRQnsbHjkm69FbmneID), hand-built pilot
job: Job Queue D1 (day-run worker), 21 Dec 2026
author: Flavio Negri
method: "Automated pre-pass (gen_cues.py) used as a scaffold, then hand-built cue by cue from the script's own facts (pilot style); checked with j09_validate.py (presenter Mark). Narration is taken from the source by tool, never retyped. Stored as a new file; the source script is not changed. The Gemini visual rubric and the Claude frame check still apply before render."
review: "Hand-built after an automated pre-pass. Every ON SCREEN brief of the source is used; [ADA ON SCREEN] slots become [MARK ON SCREEN]. Commands are illustrative and use placeholders. All organisations are synthetic."
---

# OpenShift, Azure and DB2 for Maximo Teams: The Day-to-Day View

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

## 0. Title and series banner

[[T01 hook_burst | id=S01 | text="Maximo is still Maximo." | broll="Full-bleed B-roll: operations room at night, monitors glowing, faces not identifiable" | kw="operations room monitors night; control room screens" | src="Pexels or Pixabay video" | motion="B-roll push-in from frame 1; words punch in; WebSphere-cell icon morphs into an OpenShift-cluster icon at 2.4 s" | beats=0.8;1.6;2.4;3.2 | sfx=whoosh | est="0:00.0-0:03.7 (4 s)"]]
**NARRATION:** Moving to Maximo Application Suite nine point two.
[[TS title_slide | id=S02 | text="OpenShift, Azure and DB2 for Maximo Teams" | series="Moving to Maximo Application Suite 9.2" | subtitle="The day-to-day view for administrators and DBAs" | motion="house-style title slide; elements slide in staggered 0.1 s; SCAITECHS logo" | beats=1.2;2.4 | est="0:03.7-0:06.6 (3 s)"]]
Open Shift, Azure and D B two,
[[KT kinetic | id=S03 | text="For the people who run it." | motion="words stack; blue underline sweep" | beats=1.0 | est="0:06.6-0:10.3 (4 s)"]]
for the people who will run it every day.

---

## 1. Maximo is still Maximo

[[CW chapter_wipe | id=S04 | chapter=1 | text="Chapter 1 - Maximo is still Maximo" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="0:10.3-0:10.9 (1 s)"]]
[[T02 presenter | id=S05 | slot=[MARK ON SCREEN] | layout=split, Mark left, standing by the desk, tablet in hand; right half: keyword stack | lower_third="Mark, AI presenter, SCAITECHS Academy + AI-presenter label (4 s)" | text="Maximo is still Maximo" | motion="camera zooms from full body to close-up; keywords stack on the right as named" | beats=0.5;2.0;4.0 | est="0:10.9-0:22.5 (12 s)"]]
**MARK:** If you've run Maximo for years,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
here's the good news. Maximo is still Maximo.
[[+ step=3 | text="Same applications; same security model; same automation scripts; same integration framework; same BIRT reports"]]
Same applications, same security model, same automation scripts,
[[+ step=4 | motion="highlight moves to the element just named; next label slides in"]]
integration framework and BIRT reports.
[[PH photo | id=S05b | text="What changes: the platform underneath" | photo="Full-bleed: data centre floor with racks receding, cool blue light, no logos" | kw="data centre racks perspective; server hall" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 107%; caption lower left" | est="0:22.5-0:25.0 (2 s)"]]
What changes is the platform underneath.

[[T04 architecture | id=S06 | text="Two stacks, same Maximo" | top="Maximo 7.6.1.2: WebSphere cell; deployment manager; JVM servers; NFS share" | bottom="Maximo Application Suite 9.2 on Azure Red Hat OpenShift: Core; Manage bundles ui, cron, mea, report; DB2; MongoDB; RWO disks; RWX shares" | motion="top stack draws; each block slides down and morphs into its new counterpart as named; active block glows" | beats=2.0 | est="0:25.0-0:48.1 (23 s)"]]
**NARRATION:** Red Hat Open Shift replaces the WebSphere cell.
[[+ step=2 | text="Operators replace the install runbook"]]
Operators replace the install runbook.
[[+ step=3 | text="Core: login, licences, administration"]]
The suite has a front door, called Core, for login, licences and administration,
[[+ step=4 | text="Manage bundles: ui, cron, mea, report"]]
and applications such as Manage, which runs as separate bundles for users, cron, integration and reports.
[[+ step=5 | text="DB2 for data; MongoDB for Core settings"]]
Data lives in D B two, plus a small MongoDB for Core settings.

[[T15 challenger | id=S07 | who=[SPANISH CHALLENGER] | text="What do I actually need to learn first?" | voice="Gemini Leda (provisional)" | motion="avatar chip slides in from the left with speech bubble; kinetic text; music dips" | est="0:48.1-0:52.3 (4 s)"]]
**[SPANISH CHALLENGER]:** So what do I actually need to learn first?

[[T08 metric | id=S08 | pip=Mark | text="10 concepts. 3 habits. 1 conversation." | motion="Mark PiP lower right; three counters tick up in turn: 10, 3, 1; labels slide in" | beats=1.0;2.0;3.0 | sfx=tick | est="0:52.3-0:58.9 (7 s)"]]
**MARK:** Ten concepts, three habits, and one honest conversation about who owns what. That's this episode.

---

## 2. Ten concepts in ninety seconds

[[CW chapter_wipe | id=S10 | chapter=2 | text="Chapter 2 - Ten concepts in ninety seconds" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="0:58.9-0:59.5 (1 s)"]]
[[T04 architecture | id=S11 | text="How the ten fit together" | motion="tiles drop in as named; connectors draw as flowing dashed lines; everything finally sits inside a Namespace frame" | beats=1.0 | est="0:59.5-1:22.2 (23 s)"]]
**NARRATION:** A container is one packaged process, built from an image.
[[+ step=2 | text="Container image -> Pod (disposable)"]]
A pod runs one or more containers together, and it's disposable.
[[+ step=3 | text="Deployment: right number of pods"]]
A deployment keeps the right number of pods running.
[[+ step=4 | text="Service: one internal name"]]
A service gives those pods one internal name.
[[+ step=5 | text="Route: external URL"]]
A route gives them an outside address.
[[+ step=6 | text="Namespace: one environment's pieces" | motion="namespace frame draws around all tiles"]]
A namespace, or project, keeps one environment's pieces together.

[[T05 migration_path | id=S12 | text="From declaration to running pods" | from="Custom resource (what you want)" | to="Pods running" | steps="Operator (via OLM); Custom resource; Deployment; Pod" | motion="from card left, to card right; chevrons appear in sequence; a token travels and loops back from Pod to Custom resource as 'reconcile'" | beats=1.5;3.0 | est="1:22.2-1:30.9 (9 s)"]]
**NARRATION:** An operator reads a custom resource, which describes what you want, and keeps creating deployments until the cluster matches it.
[[T04 architecture | id=S13 | text="What feeds a pod" | motion="pod in the centre; PVC and Storage class attach below (disk); Config map and Secret slide in left (settings, passwords); MachineSet -> Node draws underneath the pod" | beats=1.5;3.0;4.5 | est="1:30.9-1:42.9 (12 s)"]]
A persistent volume claim asks a storage class for disk that survives restarts.
[[+ step=2 | text="Secret and Config map: passwords and settings"]]
Secrets and config maps carry passwords and settings.
[[+ step=3 | text="MachineSet -> Node: the servers"]]
And nodes, the servers, come from machine sets.

[[T13 checklist | id=S14 | text="Three habits" | items="1. The operator owns the running state; 2. Pods are disposable; 3. The platform is shared" | motion="habit cards appear one by one; tick draws on as each is spoken; progress ring fills" | sfx=tick | est="1:42.9-1:58.6 (16 s)"]]
**NARRATION:** Behind all ten sit three habits. The operator owns the running state, so you change the declaration, not the pod.
[[+ step=2 | text="2. Pods are disposable"]]
Pods are disposable, so nothing written inside a container survives a restart.
[[+ step=3 | text="3. The platform is shared"]]
And the platform is shared,
[[PH photo | id=S15 | text="Some decisions now belong to someone else" | photo="Full-bleed: shared office space with several desks, faces not identifiable" | kw="shared office desks; open plan office team" | src="Pexels or Unsplash" | motion="slow pan; caption lower left" | est="1:58.6-2:04.0 (5 s)"]]
so some decisions that used to be yours now belong to someone else.

---

## 3. Old world, new world

[[CW chapter_wipe | id=S16 | chapter=3 | text="Chapter 3 - Old world, new world" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="2:04.0-2:04.6 (1 s)"]]
[[T07 comparison | id=S17 | text="Old world, new world" | left="Maximo 7.6.1.2 on WebSphere" | right="Maximo Application Suite 9.2 on Azure Red Hat OpenShift" | rows="Restart a JVM -> oc rollout restart; Add capacity for month-end -> raise bundle replicas in the ManageWorkspace; Change heap size -> JVM options per bundle; Edit maximo.properties -> JDBC configuration in the suite admin dashboard; Run buildmaximoear -> customisation archive, operator builds images; Apply a fix pack -> mas update to a newer catalog; Read SystemOut.log -> oc logs -f; Collect logs for a case -> mas must-gather" | motion="rows animate in one at a time as named; right cells highlight blue" | hold=1.0 | beats=0.5 | est="2:04.6-2:32.5 (28 s)"]]
**NARRATION:** Here's the table worth pinning next to your desk for three months.
[[+ step=2 | text="Restart a JVM -> rollout restart (pods replaced one by one)"]]
Restarting a misbehaving server becomes a rollout restart, which replaces pods one by one.
[[+ step=3 | text="Month-end capacity -> replica count in the Manage workspace"]]
Adding capacity for month-end means raising the replica count in the Manage workspace.
[[+ step=4 | text="Heap, JDBC, customisations -> declared configuration"]]
Heap sizes, J D B C details and customisations all move into declared configuration.
[[+ step=5 | text="Fix pack -> newer operator catalog"]]
A fix pack becomes a move to a newer operator catalog.
[[T12 code | id=S18 | text="Logs, the new way (illustrative)" | lang=shell | motion="terminal panel slides in; oc logs line types; then the must-gather line; key tokens highlight" | illustrative=true | beats=2.0 | label="Illustrative, confirm for your release" | est="2:32.5-2:39.9 (7 s)"]]
And instead of tailing system out log, you read pod logs, or collect a must-gather for IBM Support.

[[T13 checklist | id=S19 | text="Still there" | items="Logging application; Cron Task Setup; DB2 backup commands; Tablespace queries" | motion="rows flash green one by one with a tick" | sfx=tick | est="2:39.9-2:49.4 (10 s)"]]
**NARRATION:** Some things don't change at all. The logging application, cron task setup, and your D B two backup commands are still there.

[[PH photo | id=S20 | text="A water utility: month-end logins slow" | tag="Synthetic example" | photo="Full-bleed: water pumping station pipes and valves, no signage" | kw="water pumping station; pipes valves" | src="Pexels or Pixabay" | motion="Ken Burns pan; scenario card slides up" | est="2:49.4-2:53.1 (4 s)"]]
**NARRATION:** In one synthetic example, logins slowed at month-end.
[[T08 metric | id=S21 | text="ui pods: 2 -> 4 -> 2" | motion="replica counter ticks 2 to 4 (green), holds, then drops back to 2 (red) with a clock showing '+20 min'" | beats=1.5;4.0;6.5 | sfx=tick | est="2:53.1-3:03.1 (10 s)"]]
An administrator scaled the user interface deployment from two pods to four, and the slowdown eased. Twenty minutes later, there were two pods again.

[[T15 challenger | id=S22 | who=[FRENCH CHALLENGER] | text="Who scaled it back down?" | voice="Gemini Puck (provisional)" | motion="avatar chip slides in from the right; speech bubble; music dips" | est="3:03.1-3:05.5 (2 s)"]]
**[FRENCH CHALLENGER]:** Who scaled it back down?

[[T03 pip | id=S23 | pip=Mark | main="reconcile loop: ManageWorkspace 'replicas: 2' -> operator -> deployment 'replicas: 4' reset to 2" | text="The operator reconciled it back" | motion="Mark PiP lower right; loop arrow sweeps once and the deployment counter resets" | est="3:05.5-3:12.6 (7 s)"]]
**NARRATION:** The Manage operator. It reconciled the deployment back to the two replicas declared in the workspace.
[[T11 pitfall | id=S24 | text="Pitfall: scaling the deployment" | fix="Fix: raise replicas in the workspace; runbook line: scale bundles there, never on the deployment" | motion="warning icon shakes once; card flips to blue 'Fix'" | beats=2.0 | est="3:12.6-3:22.1 (10 s)"]]
The fix was to raise the count in the workspace configuration, and add a runbook line: scale bundles there, never on the deployment.

---

## 4. Azure Red Hat OpenShift: managed, not hands-off

[[CW chapter_wipe | id=S25 | chapter=4 | text="Chapter 4 - Managed, not hands-off" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="3:22.1-3:22.7 (1 s)"]]
[[T06 matrix | id=S26 | text="Who runs what on Azure Red Hat OpenShift" | cols="Microsoft and Red Hat; Your organisation" | rows="Control plane; Worker nodes; Cluster upgrades; Monitoring; Logging; Network policies; Application data and backups" | motion="grid builds row by row; ticks pop per cell with stagger; 'Your organisation' column highlights blue" | beats=1.0 | est="3:22.7-3:39.6 (17 s)"]]
**NARRATION:** Azure Red Hat Open Shift is managed, but not hands-off. Microsoft and Red Hat run the control plane and the platform monitoring.
[[+ step=2 | text="Yours: add workers, start upgrades, test, back up your data"]]
You add worker nodes, start upgrades, test your applications on new versions, and back up your own data.
[[KT kinetic | id=S26b | text="Cluster kept alive for you." | motion="words stack; heartbeat line draws under them" | sfx=tick | est="3:39.6-3:43.3 (4 s)"]]
In practice, the cluster is kept alive for you.
[[T03 pip | id=S26c | pip=Mark | main="layer stack: cluster (Microsoft and Red Hat, grey) at the bottom; suite, Manage, DB2, MongoDB, backups and monitoring above it highlight blue with a 'yours' tag" | text="Everything above the cluster is yours" | motion="Mark PiP lower right; layers above the cluster light up one by one" | est="3:43.3-3:49.6 (6 s)"]]
The suite, Manage, D B two, MongoDB, their backups and their monitoring are all yours.

[[T15 challenger | id=S27 | who=[SPANISH CHALLENGER] | text="Can we switch the cluster off at night?" | voice="Gemini Leda (provisional)" | motion="avatar chip slides in from the left; speech bubble; music dips" | est="3:49.6-3:54.5 (5 s)"]]
**[SPANISH CHALLENGER]:** Can we switch the cluster off at night to save money?

[[T11 pitfall | id=S28 | text="Not supported on Azure Red Hat OpenShift" | fix="Savings: right-sizing and reserved capacity" | items="At least three workers and three control plane nodes; No scaling workers to zero, no shutdown, no deallocating VMs; All cluster operators stay Managed; No MachineConfig or KubeletConfig changes unless documented; Managed resource group: no blocking policies, at most ten user-defined tags" | motion="red-bordered warning card; five lines appear one by one; card flips to blue on 'Savings come from'" | beats=1.5;3.0;4.5 | est="3:54.5-4:19.3 (25 s)"]]
**NARRATION:** No. Microsoft's support policy says workers must not be scaled to zero, the cluster must not be shut down,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
and deallocating any virtual machine in the cluster resource group isn't supported.
[[+ step=3 | text="Savings: right-sizing and reserved capacity"]]
Savings come from right-sizing and reserved capacity.
[[+ step=4 | text="3 workers minimum; operators stay Managed"]]
The same policy keeps at least three workers, leaves cluster operators managed, and warns against configuration changes the documentation doesn't support.

[[T14 timeline | id=S29 | text="Upgrades are yours to start" | steps="Check IBM compatibility; Upgrade non-production; Manage smoke tests; Production in an agreed window" | motion="line draws; milestones pop as named; 'now' marker slides" | beats=1.5 | est="4:19.3-4:34.6 (15 s)"]]
**NARRATION:** Upgrades are yours to start. Check IBM's compatibility information first, upgrade non-production, then run the Manage smoke tests:
[[+ step=2 | text="Smoke tests: login; work order; cron task; integration each way; report"]]
login, one work order end to end, a cron task, an integration message each way, and a report.
[[T12 code | id=S30 | text="Cluster health checks (illustrative)" | lang=shell | pip=Mark | motion="terminal panel; three oc get lines type in; node list shows one node 'SchedulingDisabled' draining; a single-replica bundle icon blinks" | illustrative=true | beats=2.0;4.0 | label="Illustrative, confirm for your release" | est="4:34.6-4:41.2 (7 s)"]]
Nodes are drained one at a time, so bundles with two or more replicas stay available.
[[PH photo | id=S31 | hold=1.0 | text="Single-replica bundles blink" | photo="Full-bleed: server rack with one amber blinking light among blue ones, close-up" | kw="server rack blinking light; network switch lights" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 108%; amber light pulses in sync with the caption" | est="4:41.2-4:43.5 (2 s)"]]
Single-replica bundles blink.

---

## 5. How a request reaches Manage

[[CW chapter_wipe | id=S32 | chapter=5 | text="Chapter 5 - How a request reaches Manage" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="4:43.5-4:44.1 (1 s)"]]
[[T05 migration_path | id=S33 | text="Seven hops to a work order" | steps="1 Azure DNS; 2 Azure Load Balancer; 3 OpenShift router (TLS); 4 Service; 5 ui bundle pod; 6 Core login; 7 DB2 over JDBC with TLS" | checks="nslookup; firewall rules; oc get routes; oc get endpoints; oc get pods; Core logs; DB2 status" | motion="packet token travels left to right; each hop lights as named; a small check chip pops under each hop" | beats=1.0 | est="4:44.1-5:08.9 (25 s)"]]
**NARRATION:** Follow one user opening a work order. The name resolves through Azure DNS.
[[+ step=2 | text="Load balancer -> OpenShift router (host name, certificate)"]]
Traffic reaches the load balancer, then the Open Shift router, which matches the host name and handles the certificate.
[[+ step=3 | text="Service -> ready pods"]]
A service balances across ready pods.
[[+ step=4 | text="ui pod -> Core login -> DB2 (encrypted)"]]
A user interface pod serves the page, Core handles the login, and Manage queries D B two over an encrypted connection.
[[T06 matrix | id=S34 | text="The hop tells you where to look" | cols="Symptom; Hop; Check" | rows="'Application is not available' page; Service with no ready pod; oc get endpoints / Name resolution error; DNS, not OpenShift; nslookup" | motion="grid builds row by row; the failing hop in the S33 strip above flashes amber per row" | beats=1.5;3.0 | est="5:08.9-5:19.2 (10 s)"]]
When something fails, the hop tells you where to look. A router page saying the application isn't available means no ready pod behind the service.
[[KT kinetic | id=S34b | text="Name error? DNS, not OpenShift." | motion="words punch in; DNS chip glows amber" | sfx=tick | est="5:19.2-5:23.8 (5 s)"]]
A name resolution error is D N S, not Open Shift.

[[T04 architecture | id=S35 | text="Outbound: partners see the firewall" | motion="reverse arrow draws: Manage pod -> egress -> Azure Firewall -> partner endpoint; label 'firewall or load balancer IP, never a pod IP' slides in" | beats=1.5;3.0 | est="5:23.8-5:34.5 (11 s)"]]
**NARRATION:** Outbound traffic matters as much. Partners see your firewall or load balancer address, never a pod.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
Agree which one before you give out an address.

[[PH photo | id=S36 | text="A logistics business: every PO to a supplier fails at midnight" | tag="Synthetic example" | photo="Full-bleed: warehouse aisle with racking at night, no logos, no faces" | kw="warehouse aisle night; logistics racking" | src="Pexels or Pixabay" | motion="Ken Burns pan; scenario card slides up; clock icon ticks to 00:00" | est="5:34.5-5:41.1 (7 s)"]]
**NARRATION:** In one synthetic case, every outbound purchase order failed at midnight with a handshake error.
[[T07 comparison | id=S37 | text="Certificate chain: who owned it?" | left="Old world" | right="New world" | rows="Supplier's new certificate authority: WebSphere administrator imports the chain / nobody owned the task" | motion="columns slide in; the new-world cell stays empty and pulses red" | beats=2.0 | est="5:41.1-5:54.4 (13 s)"]]
The supplier had renewed its certificate under a new authority that Manage didn't trust. In the old world, the WebSphere administrator imported the chain.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
In the new world, nobody owned the task.
[[KT kinetic | id=S38 | text="One certificate register. One owner each." | motion="words stack; certificate icon with owner tag" | sfx=tick | est="5:54.4-5:58.5 (4 s)"]]
Keep one certificate register, with an owner for every entry.

---

## 6. DB2 choices and settings on Azure

[[CW chapter_wipe | id=S39 | chapter=6 | text="Chapter 6 - DB2 choices and settings on Azure" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="5:58.5-5:59.1 (1 s)"]]
[[T02 presenter | id=S40 | slot=[MARK ON SCREEN] | layout=full frame, Mark seated at the meeting table; board with logo and topic title in focus behind | text="Meet your recovery targets with the team you have" | motion="gentle push-in; keyword types under Mark" | beats=1.0;3.0 | est="5:59.1-6:10.7 (12 s)"]]
**MARK:** Now the database. There's no single right answer for where D B two runs.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
There's the answer that meets your recovery targets with the team you have.

[[T07 comparison | id=S41 | text="Where DB2 runs on Azure" | cols="In-cluster DB2 (Db2u operator); DB2 on Azure VMs; IBM DB2 Bring Your Own Cloud on Azure (greyed)" | rows="Install effort; Day-2 skills; High availability; Upgrades; Coupling; Best fit" | motion="columns slide in; rows reveal as named; third column greyed with amber stamp 'suite support to confirm'" | beats=1.0;2.0 | est="6:10.7-6:38.4 (28 s)"]]
**NARRATION:** In the cluster, D B two is installed automatically and upgraded by the operator, but a cluster outage takes the database with it.
[[+ step=2 | text="VMs: classic administration, HADR with Pacemaker, survives cluster rebuilds"]]
On Azure virtual machines, your D B As keep classic administration and mature H A D R with Pacemaker, and the database survives cluster rebuilds.
[[+ step=3 | text="Dev and test in-cluster; production by recovery objectives"]]
A sensible pattern is in-cluster for development and test, and for production whichever option meets your recovery objectives.

[[T12 code | id=S42 | text="DB2_WORKLOAD: ANALYTICS -> MAXIMO" | lang=shell | motion="settings card in editor style; red value 'ANALYTICS (tool default)' strikes through; green 'MAXIMO' slides in" | illustrative=true | beats=2.0 | label="Illustrative, confirm for your release" | est="6:38.4-6:54.9 (17 s)"]]
**NARRATION:** Check one setting before anything else. The automation's default workload value is analytics. For Manage, set it to Maximo:
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
that's what IBM's own D B two instance example for the suite uses, and what IBM's Manage performance guidance recommends.
[[T13 checklist | id=S43 | text="DB2 settings for Manage" | items="DB2_WORKLOAD = MAXIMO; Instance type: DB2 Warehouse (db2wh); Row-organised tables; Sequence cache 50; Same time zone for DB2 and the suite; One partition, no MPP" | motion="ticks draw on as each is spoken; progress ring fills" | sfx=tick | est="6:54.9-7:07.4 (12 s)"]]
Use the D B two Warehouse instance type, keep row-organised tables, raise the sequence cache to fifty,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
and set the same time zone for D B two and the suite.

[[PH photo | id=S44 | text="A housing association: 1.8 million historical work orders" | tag="Synthetic example" | photo="Full-bleed: rows of terraced houses from above, no signage" | kw="terraced houses aerial; housing estate" | src="Pexels or Unsplash" | motion="slow aerial drift; scenario card slides up" | est="7:07.4-7:16.4 (9 s)"]]
**NARRATION:** In one synthetic rehearsal, a load of one point eight million historical work orders failed after two hours: transaction log full.
[[T09 chart | id=S45 | text="Transaction log full after two hours" | motion="line draws: log usage rising over two hours to 100% of the 30 GB lab default; red SQL0964C code card pops at the top; markers 'commit every 50,000 rows' and 'archived logs on the same volume'" | illustrative=true | beats=1.5;3.0;4.5 | est="7:16.4-7:27.6 (11 s)"]]
D B two still had the laboratory default of thirty gigabytes for logs, the load committed every fifty thousand rows,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
and archived logs shared the same volume.

[[T15 challenger | id=S46 | who=[FRENCH CHALLENGER] | text="What changed after that?" | voice="Gemini Puck (provisional)" | motion="avatar chip slides in from the right; speech bubble; music dips" | est="7:27.6-7:29.7 (2 s)"]]
**[FRENCH CHALLENGER]:** What changed after that?

[[T07 comparison | id=S47 | pip=Mark | text="Before and after the rehearsal" | left="Before" | right="After" | rows="Commit every 50,000 rows -> every 1,000 rows; 30 GB log default -> primary and secondary logs reviewed; Archived logs on the same volume -> their own volume; No alert -> alert at 70%" | motion="Mark PiP lower right; divider wipe from before to after; rows reveal" | beats=1.5;3.0 | est="7:29.7-7:40.4 (11 s)"]]
**NARRATION:** Commits every thousand rows, primary and secondary logs reviewed, archived logs moved to their own volume,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
and a log usage alert at seventy per cent.
[[KT kinetic | id=S48 | text="Lab defaults are not production sizes." | motion="words punch in; 'not' in red" | sfx=tick | est="7:40.4-7:44.6 (4 s)"]]
Laboratory defaults are a starting point, never a production size.

---

## 7. Reading the cluster

[[CW chapter_wipe | id=S49 | chapter=7 | text="Chapter 7 - Reading the cluster" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="7:44.6-7:45.2 (1 s)"]]
[[T06 matrix | id=S50 | text="Pod status decoder" | cols="Status; Meaning; What the Maximo user notices" | rows="Pending; ImagePullBackOff; Running but not Ready; CrashLoopBackOff; OOMKilled; Evicted" | motion="rows highlight in turn as named; status chips coloured amber or red" | beats=1.0 | est="7:45.2-8:14.1 (29 s)"]]
**NARRATION:** Learn to read pod status the way you once read system out log.
[[+ step=2 | text="Pending: can't be placed"]]
Pending means the pod can't be placed: no room, a taint, or a storage claim not bound.
[[+ step=3 | text="Running but not Ready: starting, or can't reach DB2"]]
Running but not ready means Liberty is still starting, or Manage can't reach D B two.
[[+ step=4 | text="CrashLoopBackOff: starts and exits"]]
Crash loop back-off means it starts and exits, again and again.
[[+ step=5 | text="OOMKilled: heap larger than the container allows"]]
Out-of-memory killed means the heap was set larger than the container allows.

[[T12 code | id=S51 | text="Daily: is every operator healthy? (illustrative)" | lang=shell | motion="terminal panel; three pod lines appear one at a time, then the csv check line; one operator row 'Failed' highlights red" | illustrative=true | beats=1.5;3.0 | label="Illustrative, confirm for your release" | est="8:14.1-8:22.4 (8 s)"]]
**NARRATION:** And check the operators daily. A failing operator doesn't stop running pods, but it stops your changes being applied.

[[PH photo | id=S52 | text="A transport operator: no PM work orders all weekend" | tag="Synthetic example" | photo="Full-bleed: empty railway platform at night under lights, no logos, no people" | kw="empty railway platform night; train station night" | src="Pexels or Pixabay" | motion="Ken Burns pan; scenario card slides up" | est="8:22.4-8:32.3 (10 s)"]]
**NARRATION:** In one synthetic weekend, a heavy report and a D B two reorganisation ran on the same node as the only cron pod.
[[T04 architecture | id=S53 | text="One node, three heavy tenants" | motion="node box with DB2 reorg, heavy report and the only cron pod; memory gauge rises to red; cron pod evicted and fades; replacement pod shows 'Pending' with no node to land on" | beats=1.5;3.0;4.5 | est="8:32.3-8:44.3 (12 s)"]]
The node ran short of memory, the cron pod was evicted, and its replacement couldn't fit anywhere. Nobody noticed until Monday,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
when planners found no preventive maintenance work orders.

[[T15 challenger | id=S54 | who=[SPANISH CHALLENGER] | text="Wasn't the cluster monitoring green?" | voice="Gemini Leda (provisional)" | motion="avatar chip slides in from the left; speech bubble; music dips" | est="8:44.3-8:47.2 (3 s)"]]
**[SPANISH CHALLENGER]:** But wasn't the cluster monitoring green?

[[KT kinetic | id=S55 | text="Green cluster. Stopped cron. Outage." | motion="green status light, then a red cron icon; words stack" | sfx=tick | est="8:47.2-8:52.9 (6 s)"]]
**NARRATION:** It was. A green cluster with stopped cron tasks is still an outage.
[[T13 checklist | id=S56 | pip=Mark | text="The fix" | items="Tainted machine set for DB2; Realistic requests and limits; Alert: pod not ready for 10 minutes; Maximo check: key cron tasks have run" | motion="Mark PiP lower right; items tick one by one; progress ring fills" | sfx=tick | est="8:52.9-9:07.4 (14 s)"]]
The fix was a tainted machine set for D B two, realistic requests and limits,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
an alert for any pod not ready for ten minutes, and a Maximo-level check that key cron tasks have run.

---

## 8. Who does what

[[CW chapter_wipe | id=S57 | chapter=8 | text="Chapter 8 - Who does what" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="9:07.4-9:08.0 (1 s)"]]
[[T06 matrix | id=S58 | text="Who does what" | cols="Microsoft and Red Hat; Platform team; Maximo technical administrator; DBA; Security; Integration team; Maximo functional lead" | rows="Start cluster upgrades; Catalog updates; ManageWorkspace configuration; Customisation archive; DB2 backups and restores; Certificates and identity; Disaster recovery rehearsal" | motion="grid animates column by column; owner cells fill blue as each role is named" | beats=1.0 | est="9:08.0-9:33.7 (26 s)"]]
**NARRATION:** The biggest change for a Maximo administrator is the line between your work and the platform team's.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
You own everything declared in the suite and Manage resources, and everything inside Maximo.
[[+ step=3 | text="Platform team: cluster, nodes, storage classes, networking, access"]]
The platform team owns the cluster, nodes, storage classes, networking and access.
[[+ step=4 | text="DBA: DB2 configuration, backups, restores. Security: certificates, identity"]]
The D B A owns D B two configuration, backups and restores. Security signs off certificates and identity.

[[T02 presenter | id=S59 | slot=[MARK ON SCREEN] | layout=full frame, Mark at the table, tablet raised | text="Agree the line in writing" | motion="Mark raises the tablet; a signed RACI icon pops beside him" | beats=1.5 | est="9:33.7-9:40.7 (7 s)"]]
**MARK:** Agree that line in writing before go-live, including who may run a rollout restart in production.

[[T13 checklist | id=S60 | text="Checklist" | items="Changes in the workspace, never on a deployment; Nothing written inside a container; DB2 on tainted nodes; Workload MAXIMO, logs sized for real loads; One certificate register; Egress addresses confirmed with partners; Alerts: pods, volumes, certificates, backups, log usage; Maximo checks: cron tasks, integration queues; Timed DR rehearsal with Manage connected" | motion="slides return full screen; chapter bar shows 'Checklist'; items tick one by one as spoken" | sfx=tick | est="9:40.7-10:05.5 (25 s)"]]
**NARRATION:** Then work the checklist. Changes made in the workspace, never on a deployment. Nothing written inside a container.
[[+ step=2 | text="DB2 tainted; workload MAXIMO; logs sized"]]
D B two on tainted nodes. Workload set to Maximo, logs sized for real loads.
[[+ step=3 | text="Certificates; egress addresses"]]
One certificate register. Egress addresses confirmed with partners.
[[+ step=4 | text="Alerts and Maximo checks"]]
Alerts on pods, volumes, certificates, backups and log usage, plus Maximo checks for cron tasks and integration queues.
[[PH photo | id=S61 | text="A timed DR rehearsal, Manage connected" | photo="Full-bleed: stopwatch on a desk beside a laptop, shallow focus" | kw="stopwatch desk laptop; timer close up" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%; stopwatch hand sweeps" | est="10:05.5-10:09.2 (4 s)"]]
And a timed disaster recovery rehearsal with Manage connected.

[[T15 challenger | id=S62 | who=[FRENCH CHALLENGER] | text="If I had to pick one habit?" | voice="Gemini Puck (provisional)" | motion="avatar chip slides in from the right; speech bubble; music dips" | est="10:09.2-10:12.5 (3 s)"]]
**[FRENCH CHALLENGER]:** If I had to pick one habit?

[[T14 timeline | id=S63 | pip=Mark | text="Evidence first, then restart" | steps="Previous logs (oc logs --previous); must-gather; Restart" | motion="Mark PiP lower right; three milestones pop in order; a 'restart' button stays locked until the first two tick" | beats=1.5;3.0 | est="10:12.5-10:24.1 (12 s)"]]
**MARK:** Collect the evidence before you restart anything. A restart wipes the logs that explain what went wrong.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
Take the previous logs and a must-gather first, then restart.

---

## 9. Close and end card

[[CW chapter_wipe | id=S64 | chapter=9 | text="Close" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="10:24.1-10:24.7 (1 s)"]]
[[T13 checklist | id=S65 | text="Three takeaways" | items="Declare it, don't edit it; Know your hop, know your owner; Size for production, alert like the business" | motion="summary card; each takeaway ticks as spoken; progress ring fills" | sfx=tick | est="10:24.7-10:34.6 (10 s)"]]
**NARRATION:** Declare it, don't edit it.
[[+ step=2 | text="Know your hop, know your owner"]]
Know which hop failed, and who owns it.
[[+ step=3 | text="Size for production, alert like the business"]]
Size for production, and alert on what the business feels.
[[T02 presenter | id=S66 | slot=[MARK ON SCREEN] | layout=full frame, call to action | text="scaitechs.com: guide, oc command sheet, old world / new world table" | motion="gentle push-in; website card slides in; series card 'Moving to Maximo Application Suite 9.2' slides in at 3.0 s" | beats=1.0;3.0 | est="10:34.6-10:47.4 (13 s)"]]
The full guide, with the oc command sheet and the old-world, new-world table, is on the Sky Tecks website.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
The rest of the series is on the channel and the website.

[[EC end_card | id=S67 | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | contact="info@scaitechs.com; UK landline (house end card)" | pointers="Maximo Application Suite 9.2 on OpenShift with DB2; Moving Maximo 7.6.1.2 from ORACLE to DB2" | disclaimer="Indicative information only. Examples are synthetic. Commands are illustrative. Validate with vendor documentation, the support policies for your platform, your licence terms and your own testing. SCAITECHS LTD accepts no responsibility for errors or for decisions based on this content." | ai_notice="Mark is an AI-generated presenter. The voice is synthetic." | motion="end card elements slide in staggered; music rises after the last word" | beats=1.5;3.0 | est="10:47.4-10:56.9 (10 s)"]]
**NARRATION:** Thanks for watching. The presenter and voice are AI-generated. Examples are synthetic; always validate with the vendor's documentation and your own testing.

---

## Data payloads (YAML, keyed by scene id)

```yaml
data:
  S08:   # T08 counters, from the script
    counters:
      - {label: "Concepts", value: 10}
      - {label: "Habits", value: 3}
      - {label: "Honest conversation about ownership", value: 1}
  S17:   # T07, from the source ON SCREEN brief
    columns: ["Maximo 7.6.1.2 on WebSphere", "Maximo Application Suite 9.2 on Azure Red Hat OpenShift"]
    rows:
      - ["Restart a JVM", "oc rollout restart deployment/<bundle>"]
      - ["Add capacity for month-end", "Raise bundle replicas in the ManageWorkspace"]
      - ["Change heap size", "JVM options per bundle in the workspace"]
      - ["Edit maximo.properties", "JDBC configuration in the suite admin dashboard"]
      - ["Run buildmaximoear", "Customisation archive; operator builds images"]
      - ["Apply a fix pack", "mas update to a newer catalog"]
      - ["Read SystemOut.log", "oc logs -f <pod>"]
      - ["Collect logs for a case", "mas must-gather"]
  S18:   # T12 shell, illustrative
    code: |
      oc logs -f <pod> -n <manage-namespace>
      mas must-gather            # collect for IBM Support
  S21:   # T08, from the script (synthetic)
    counters:
      - {label: "ui pods", sequence: [2, 4, 2], note: "back to 2 after 20 minutes"}
  S26:   # T06, from the source ON SCREEN brief
    columns: ["Microsoft and Red Hat", "Your organisation"]
    rows:
      - {row: "Control plane", "Microsoft and Red Hat": "yes", "Your organisation": "-"}
      - {row: "Worker nodes", "Microsoft and Red Hat": "platform", "Your organisation": "add and size"}
      - {row: "Cluster upgrades", "Microsoft and Red Hat": "provide", "Your organisation": "start and test"}
      - {row: "Monitoring", "Microsoft and Red Hat": "platform monitoring", "Your organisation": "suite, Manage, DB2, MongoDB"}
      - {row: "Logging", "Microsoft and Red Hat": "platform", "Your organisation": "applications"}
      - {row: "Network policies", "Microsoft and Red Hat": "-", "Your organisation": "yes"}
      - {row: "Application data and backups", "Microsoft and Red Hat": "-", "Your organisation": "yes"}
  S30:   # T12 shell, from the source brief
    code: |
      oc get clusterversion
      oc get nodes
      oc get clusteroperators
  S34:   # T06, from the script
    columns: ["Symptom", "Hop", "Check"]
    rows:
      - ["Router page: application is not available", "Service with no ready pod", "oc get endpoints"]
      - ["Name resolution error", "DNS, not OpenShift", "nslookup"]
  S37:   # T07, from the script (synthetic)
    columns: ["Old world", "New world"]
    rows:
      - ["Supplier renews its certificate under a new authority", "WebSphere administrator imports the chain", "nobody owned the task"]
  S41:   # T07, qualitative, from the source brief
    columns: ["In-cluster DB2 (Db2u operator)", "DB2 on Azure VMs", "IBM DB2 Bring Your Own Cloud on Azure"]
    rows:
      - ["Install effort", "automatic", "DBA-led", "suite support to confirm"]
      - ["Day-2 skills", "OpenShift and operator", "classic DB2 administration", "-"]
      - ["High availability", "operator, in-cluster", "mature HADR with Pacemaker", "-"]
      - ["Upgrades", "by the operator", "by the DBA team", "-"]
      - ["Coupling", "cluster outage takes the database", "survives cluster rebuilds", "-"]
      - ["Best fit", "development and test", "production by recovery objectives", "-"]
  S42:   # T12, illustrative
    code: |
      - DB2_WORKLOAD = ANALYTICS      # tool default
      + DB2_WORKLOAD = MAXIMO         # IBM's suite example and Manage performance guidance
  S45:   # T09 line, illustrative shape (the script states 30 GB, 2 hours, 50,000-row commits)
    title: "Transaction log usage during the load (illustrative)"
    x_label: "Hours into the load"
    series:
      - {name: "Log used, % of 30 GB", points: [[0, 5], [0.5, 30], [1, 55], [1.5, 80], [2, 100]]}
    annotation: {x: 2, text: "SQL0964C: transaction log full"}
  S47:   # T07, from the script
    columns: ["Before", "After"]
    rows:
      - ["Commit every 50,000 rows", "Commit every 1,000 rows"]
      - ["30 GB laboratory log default", "Primary and secondary logs reviewed"]
      - ["Archived logs on the same volume", "Archived logs on their own volume"]
      - ["No alert", "Log usage alert at 70%"]
  S50:   # T06, from the source brief
    columns: ["Status", "Meaning", "What the Maximo user notices"]
    rows:
      - ["Pending", "can't be placed: no room, a taint, or an unbound claim", "nothing new starts"]
      - ["ImagePullBackOff", "registry or entitlement", "bundle never starts"]
      - ["Running but not Ready", "Liberty starting, or can't reach DB2", "router page: not available"]
      - ["CrashLoopBackOff", "starts and exits, again and again", "intermittent errors"]
      - ["OOMKilled", "heap larger than the container allows", "sessions dropped"]
      - ["Evicted", "node under pressure", "work silently stops"]
  S51:   # T12 shell, from the source brief
    code: |
      oc get pods -n mas-inst1-manage
      oc describe pod <pod>
      oc logs --previous <pod>
      oc get csv -A | grep -v Succeeded     # daily: is every operator healthy?
```

## Self-check against Visual Standard v3 (generated by j09_validate.py) - v3.1 re-run, presenter Mark

| # | Rule (Visual Standard v3, long format) | Required | This file | Result |
|---|---|---|---|---|
| 1 | Narration identical to source (turns, order, words) | 0 differences | 38/38 turns, 0 differences | PASS |
| 2 | Speaker labels use presenter / [FRENCH or SPANISH CHALLENGER] | 0 | 0 legacy labels | PASS |
| 3 | Runtime (long 10 to 14.5 min) | 10:00 to 14:30 | 10:56.9 | PASS |
| 4 | Max seconds with no visual change | <= 12 s | 10.3 s (at 6:20.6) | PASS |
| 5 | Max static seconds in first 30 s | <= 4 s | 3.3 s | PASS |
| 6 | Hook: first visual + spoken line within 5 s | T01 at 0 s, speech < 5 s | T01 at 0.0 s; speech at 0.0 s | PASS |
| 7 | Title slide within 5 to 8 s of start, max 4 s | start <= 8 s, <= 4 s | 0:03.7 2.9 s | PASS |
| 8 | Animated diagrams that build (T04, T05, T10) | >= 4 | 7 | PASS |
| 9 | Animated charts or counters (T08, T09) | >= 3 | 3 | PASS |
| 10 | Photos or B-roll (licence-safe) | >= 6 | 9 | PASS |
| 11 | Code / SQL highlight panels (T12) | >= 2 | 4 | PASS |
| 12 | Comparison tables or matrices (T06, T07) | >= 2 | 8 | PASS |
| 13 | Timeline or process animations (T14) | >= 1 | 2 | PASS |
| 14 | Kinetic typography key points (KT) | >= 6 | 6 | PASS |
| 15 | Picture-in-picture presenter moments | >= 3 | 7 | PASS |
| 16 | Challenger question cards (T15) | >= 2 | 6 | PASS |
| 17 | Distinct layout templates (T01-T15) | >= 8 | 14 (T01, T02, T03, T04, T05, T06, T07, T08, T09, T11, T12, T13, T14, T15) | PASS |
| 18 | Same template twice in a row (chapter wipes ignored) | 0 | 0 | PASS |
| 19 | Largest template share of runtime | < 25% | T13 13.2% | PASS |
| 20 | Visual changes per minute (worst minute) | >= 6 | 12 (average 17) | PASS |
| 21 | Max gap between pattern interrupts | <= 75 s | 44 s | PASS |
| 22 | Every scene on screen at least 1.5 s (no zero-length scenes) | 0 | 0 short | PASS |
| 23 | Kinetic typography scenes max 6 s | 0 | 0 over | PASS |
| 24 | Kinetic typography max 6 words on screen | 0 | 0 over | PASS |
| 25 | Full-bleed photo / B-roll per chapter (close excluded) | every content chapter | 8/8 chapters | PASS |
| 26 | Lint: product names in full, DB names in capitals | clean | clean | PASS |
| 27 | Lint: no retired names or unapproved challenger names | none | none | PASS |

### v3.1 status (peer review P3b, 21 Dec 2026)
- Resolved in v3.1: spoken 'Episode four' removed; code panels labelled.
- Earlier OPEN POINT lines below are kept for history; where they conflict with this status, this status applies.

### Notes
- Every ON SCREEN brief of script v2.1 is used (S06, S11 to S13, S14, S17, S19, S20/S21, S26, S28, S29/S30, S33, S35, S36, S41 to S43, S44/S45, S50/S51, S52/S53, S58, S60, S65, S67). Source episode numbers in the briefs (series banner, end-card pointers) are replaced by series and episode titles.
- "Derived from narration" scenes: none. Figures not stated in the script are only the line shape in S45 (labelled illustrative).
- The spoken line "Episode four: ..." stays word for word; nothing on screen shows the number.
