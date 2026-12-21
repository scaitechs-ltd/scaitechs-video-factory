---
peer_review: "Peer review P3b, 21 Dec 2026 (three independent reviews R1 facts, R2 house style and confidentiality, R3 video quality; see PeerReview_MAS92_Ep04_v1.0.md). Supersedes MAS92_Ep04_Script_v2.1.md (1Fp_YNIGWQasu81BgG4riarpcmuZwkrHn). Narration changes are listed in the peer review file; presenter is Mark (Gemini Charon)."
clearance: public
title: MAS92 Ep04 long-video script v2.2
review: "Script v2.1 (fix queue, 20 Dec 2026). What changed from v2.0, please check: (1) chapter 6 no longer cites an IBM technote about intermittent LDAP user deactivation when DB2_WORKLOAD is left at ANALYTICS; that technote could not be found in public IBM sources, so the DB2_WORKLOAD=MAXIMO point now rests on IBM Docs ('Creating the DB2 instance by using the stand-alone Db2U operator', Db2uInstance example with DB2_WORKLOAD MAXIMO, https://www.ibm.com/docs/en/SSRHPA_cd/appsuite/install/onprem/db2u_instance.html) and the ibm-mas Manage performance best practice (https://ibm-mas.github.io/mas-performance/mas/manage/bestpractice/); (2) the settings card and narration now name the recommended instance type, DB2 Warehouse (db2wh), matching Guide 03 v2.1 and Guide 04 v2.1 (also the mas CLI --db2-type default and the ibm-mas db2 role recommendation for Manage). Everything else unchanged from v2.0. All scenarios synthetic."
---

# OpenShift, Azure and DB2 for Maximo Teams: The Day-to-Day View

**Series:** Moving to Maximo Application Suite 9.2, Episode 4 (remake v2.1)
**Source:** Guide 04 v2.1, "OpenShift, Azure and DB2 for Maximo Teams" (sections 1, 1A, 3, 3A, 3B, 4, 6B, 6C, 6D, 6E, 7A, 7B, 9 and 9A)
**Target length:** 13 min 25 s (hard cap 15 min). Spoken words 1,530 (NARRATION + ADA + CHALLENGER), paced with pauses for animated diagrams and tables.
**Voice:** Mark, Gemini Charon (Gemini Flash TTS, free tier), no background noise. Same voice over slides when no presenter is on screen; Presenter lines are read as voice-over if the presenter clip is not yet approved.
**Theme:** IBM Maximo blue. Chapter bar at the bottom of every frame.
**Presenter:** Mark (AI-generated presenter, labelled as AI on screen; speaker label ADA in this file is read by Mark, J09 tool convention). Challenger avatar asks the questions marked CHALLENGER.
**Presenter slots** are marked [MARK ON SCREEN]. They are rendered with free placeholders until the HeyGen clips are approved (gate G2).

## Pronunciation and text rules for this script

| Write / show | Say | Note |
|---|---|---|
| SCAITECHS | "Sky Tecks" (final S) | Never the first words of the narration. |
| DB2 | "D B two" | Always capitals on screen; never "Db2" in our own text. |
| Db2u, db2uinstance | "D B two U" | IBM names: shown only inside code panels, spelled exactly as IBM spells them. |
| ORACLE | "Oracle" | Capitals on screen. |
| OpenShift | "Open Shift" | Red Hat OpenShift in full on the title card. |
| Azure Red Hat OpenShift | "Azure Red Hat Open Shift" | Short form ARO on screen only. |
| oc | "O C" | The OpenShift command line. |
| mas (command) | not spoken | Lower-case command name appears only inside code panels; narration says "the command line tool". |
| MachineSet | "machine set" | |
| ManageWorkspace | "Manage workspace" | |
| HADR | "H A D R" | |
| RWO / RWX | "read-write-once" / "read-write-many" | Show the short form on screen. |
| CrashLoopBackOff | "crash loop back-off" | |
| OOMKilled | "out-of-memory killed" | |
| DB2_WORKLOAD | "D B two workload" | |
| SystemOut.log | "system out log" | |
| Go-Live | "go live" | Never "go leave". |
| Maximo 7.6.1.2 | "Maximo seven point six point one point two" | Never bare "7.6" in titles or narration. |
| Maximo Application Suite 9.2 | "Maximo Application Suite nine point two" | Never "MAS" in titles or narration. |

## Chapter plan

| # | Chapter (chapter bar label) | Start | Length |
|---|---|---|---|
| 0 | Title and series banner | 0:00 | 0:12 |
| 1 | Maximo is still Maximo | 0:12 | 1:05 |
| 2 | Ten concepts in ninety seconds | 1:17 | 1:35 |
| 3 | Old world, new world | 2:52 | 1:40 |
| 4 | Azure Red Hat OpenShift: managed, not hands-off | 4:32 | 1:40 |
| 5 | How a request reaches Manage | 6:12 | 1:30 |
| 6 | DB2 choices and settings on Azure | 7:42 | 1:45 |
| 7 | Reading the cluster | 9:27 | 1:35 |
| 8 | Who does what | 11:02 | 1:35 |
| 9 | Close and end card | 12:37 | 0:48 |
| | **Total** | | **13:25** |

---

## 0. Title and series banner (0:00 to 0:12)

**ON SCREEN:** House-style title slide. Series banner: "Moving to Maximo Application Suite 9.2". Title: "OpenShift, Azure and DB2 for Maximo Teams". Subtitle: "The day-to-day view for administrators and DBAs". Board in the London room shows the SCAITECHS logo and the topic title.

**NARRATION:** Moving to Maximo Application Suite nine point two. Open Shift, Azure and D B two, for the people who will run it every day.

---

## 1. Maximo is still Maximo (0:12 to 1:17)

**[MARK ON SCREEN]** Mark standing close to the desk, tablet in hand; camera zooms from full body to close-up; AI presenter label in the corner.

**ADA:** If you've run Maximo for years, here's the good news. Maximo is still Maximo. Same applications, same security model, same automation scripts, integration framework and BIRT reports. What changes is the platform underneath.

**ON SCREEN:** Two stacked diagrams. Top: "Maximo 7.6.1.2": WebSphere cell, deployment manager, JVM servers, NFS share. Bottom: "Maximo Application Suite 9.2 on Azure Red Hat OpenShift": Core (login, licences, administration), Manage bundles (ui, cron, mea, report), DB2, MongoDB, RWO disks and RWX shares.

**NARRATION:** Red Hat Open Shift replaces the WebSphere cell. Operators replace the install runbook. The suite has a front door, called Core, for login, licences and administration, and applications such as Manage, which runs as separate bundles for users, cron, integration and reports. Data lives in D B two, plus a small MongoDB for Core settings.

**CHALLENGER:** So what do I actually need to learn first?

**ADA:** Ten concepts, three habits, and one honest conversation about who owns what. That's this episode.

---

## 2. Ten concepts in ninety seconds (1:17 to 2:52)

**ON SCREEN:** Animated build of the "how the ten fit together" diagram. Each tile drops in as named: MachineSet → Node; Operator (via OLM) → Custom resource → Deployment → Pod (from a container image); Config map and Secret feed the pod; PVC and Storage class give it storage; Service gives an internal name; Route gives an external URL; everything sits inside a Namespace.

**NARRATION:** A container is one packaged process, built from an image. A pod runs one or more containers together, and it's disposable. A deployment keeps the right number of pods running. A service gives those pods one internal name. A route gives them an outside address. A namespace, or project, keeps one environment's pieces together.

**NARRATION:** An operator reads a custom resource, which describes what you want, and keeps creating deployments until the cluster matches it. A persistent volume claim asks a storage class for disk that survives restarts. Secrets and config maps carry passwords and settings. And nodes, the servers, come from machine sets.

**ON SCREEN:** Three habit cards: "1. The operator owns the running state", "2. Pods are disposable", "3. The platform is shared".

**NARRATION:** Behind all ten sit three habits. The operator owns the running state, so you change the declaration, not the pod. Pods are disposable, so nothing written inside a container survives a restart. And the platform is shared, so some decisions that used to be yours now belong to someone else.

---

## 3. Old world, new world (2:52 to 4:32)

**ON SCREEN:** Side-by-side table, rows animating in one at a time. Left header "Maximo 7.6.1.2 on WebSphere", right header "Maximo Application Suite 9.2 on Azure Red Hat OpenShift". Rows: "Restart a JVM" → `oc rollout restart deployment/<bundle>`; "Add capacity for month-end" → "Raise bundle replicas in the ManageWorkspace"; "Change heap size" → "JVM options per bundle in the workspace"; "Edit maximo.properties" → "JDBC configuration in the suite admin dashboard"; "Run buildmaximoear" → "Customisation archive; operator builds images"; "Apply a fix pack" → `mas update` to a newer catalog; "Read SystemOut.log" → `oc logs -f <pod>`; "Collect logs for a case" → `mas must-gather`.

**NARRATION:** Here's the table worth pinning next to your desk for three months. Restarting a misbehaving server becomes a rollout restart, which replaces pods one by one. Adding capacity for month-end means raising the replica count in the Manage workspace. Heap sizes, J D B C details and customisations all move into declared configuration. A fix pack becomes a move to a newer operator catalog. And instead of tailing system out log, you read pod logs, or collect a must-gather for IBM Support.

**ON SCREEN:** Rows that stay the same flash green: "Logging application", "Cron Task Setup", "DB2 backup commands", "Tablespace queries".

**NARRATION:** Some things don't change at all. The logging application, cron task setup, and your D B two backup commands are still there.

**ON SCREEN:** Scenario card: "A water utility: four ui pods at month-end, back to two after twenty minutes." Animation: replica counter goes 2 → 4 → 2.

**NARRATION:** In one synthetic example, logins slowed at month-end. An administrator scaled the user interface deployment from two pods to four, and the slowdown eased. Twenty minutes later, there were two pods again.

**CHALLENGER:** Who scaled it back down?

**NARRATION:** The Manage operator. It reconciled the deployment back to the two replicas declared in the workspace. The fix was to raise the count in the workspace configuration, and add a runbook line: scale bundles there, never on the deployment.

---

## 4. Azure Red Hat OpenShift: managed, not hands-off (4:32 to 6:12)

**ON SCREEN:** Side-by-side responsibility table, two columns: "Microsoft and Red Hat" and "Your organisation". Rows animate in: Control plane; Worker nodes; Cluster upgrades; Monitoring; Logging; Network policies; Application data and backups.

**NARRATION:** Azure Red Hat Open Shift is managed, but not hands-off. Microsoft and Red Hat run the control plane and the platform monitoring. You add worker nodes, start upgrades, test your applications on new versions, and back up your own data. In practice, the cluster is kept alive for you. The suite, Manage, D B two, MongoDB, their backups and their monitoring are all yours.

**CHALLENGER:** Can we switch the cluster off at night to save money?

**ON SCREEN:** Warning slide, red border: "Not supported on Azure Red Hat OpenShift". Five lines appear: "At least three workers and three control plane nodes", "No scaling workers to zero, no shutdown, no deallocating VMs", "All cluster operators stay Managed", "No MachineConfig or KubeletConfig changes unless documented", "Managed resource group: no blocking policies, at most ten user-defined tags".

**NARRATION:** No. Microsoft's support policy says workers must not be scaled to zero, the cluster must not be shut down, and deallocating any virtual machine in the cluster resource group isn't supported. Savings come from right-sizing and reserved capacity. The same policy keeps at least three workers, leaves cluster operators managed, and warns against configuration changes the documentation doesn't support.

**ON SCREEN:** Upgrade timeline: "Check IBM compatibility" → "Upgrade non-production" → "Manage smoke tests" → "Production in an agreed window". Code panel: `oc get clusterversion`, `oc get nodes`, `oc get clusteroperators`.

**NARRATION:** Upgrades are yours to start. Check IBM's compatibility information first, upgrade non-production, then run the Manage smoke tests: login, one work order end to end, a cron task, an integration message each way, and a report. Nodes are drained one at a time, so bundles with two or more replicas stay available. Single-replica bundles blink.

---

## 5. How a request reaches Manage (6:12 to 7:42)

**ON SCREEN:** Animated packet travelling left to right through seven numbered hops: 1 Azure DNS → 2 Azure Load Balancer → 3 OpenShift router (TLS) → 4 Service → 5 ui bundle pod → 6 Core login → 7 DB2 over JDBC with TLS. Under each hop, a small "check" chip: `nslookup`, firewall rules, `oc get routes`, `oc get endpoints`, `oc get pods`, Core logs, DB2 status.

**NARRATION:** Follow one user opening a work order. The name resolves through Azure DNS. Traffic reaches the load balancer, then the Open Shift router, which matches the host name and handles the certificate. A service balances across ready pods. A user interface pod serves the page, Core handles the login, and Manage queries D B two over an encrypted connection. When something fails, the hop tells you where to look. A router page saying the application isn't available means no ready pod behind the service. A name resolution error is D N S, not Open Shift.

**ON SCREEN:** Reverse arrow: Manage pod → egress → Azure Firewall → partner endpoint. Label: "Partners see the firewall or load balancer IP, never a pod IP".

**NARRATION:** Outbound traffic matters as much. Partners see your firewall or load balancer address, never a pod. Agree which one before you give out an address.

**ON SCREEN:** Scenario card: "A logistics business: every purchase order to a supplier fails at midnight on the first of the month."

**NARRATION:** In one synthetic case, every outbound purchase order failed at midnight with a handshake error. The supplier had renewed its certificate under a new authority that Manage didn't trust. In the old world, the WebSphere administrator imported the chain. In the new world, nobody owned the task. Keep one certificate register, with an owner for every entry.

---

## 6. DB2 choices and settings on Azure (7:42 to 9:27)

**[MARK ON SCREEN]** Mark seated at the meeting table; board with logo and topic title in focus behind him.

**ADA:** Now the database. There's no single right answer for where D B two runs. There's the answer that meets your recovery targets with the team you have.

**ON SCREEN:** Side-by-side table, two columns: "In-cluster DB2 (Db2u operator)" and "DB2 on Azure VMs". Rows: Install effort, Day-2 skills, High availability, Upgrades, Coupling, Best fit. A third, greyed column: "IBM DB2 Bring Your Own Cloud on Azure: suite support to confirm".

**NARRATION:** In the cluster, D B two is installed automatically and upgraded by the operator, but a cluster outage takes the database with it. On Azure virtual machines, your D B As keep classic administration and mature H A D R with Pacemaker, and the database survives cluster rebuilds. A sensible pattern is in-cluster for development and test, and for production whichever option meets your recovery objectives.

**ON SCREEN:** Settings card. "DB2_WORKLOAD": a red value "ANALYTICS (tool default)" is struck through and replaced by green "MAXIMO". Further ticks: "Instance type: DB2 Warehouse (db2wh)", "Row-organised tables", "Sequence cache 50", "Same time zone for DB2 and the suite", "One partition, no MPP".

**NARRATION:** Check one setting before anything else. The automation's default workload value is analytics. For Manage, set it to Maximo: that's what IBM's own D B two instance example for the suite uses, and what IBM's Manage performance guidance recommends. Use the D B two Warehouse instance type, keep row-organised tables, raise the sequence cache to fifty, and set the same time zone for D B two and the suite.

**ON SCREEN:** Scenario card: "A housing association: 1.8 million historical work orders, transaction log full after two hours." Then a code card: `SQL0964C`.

**NARRATION:** In one synthetic rehearsal, a load of one point eight million historical work orders failed after two hours: transaction log full. D B two still had the laboratory default of thirty gigabytes for logs, the load committed every fifty thousand rows, and archived logs shared the same volume.

**CHALLENGER:** What changed after that?

**NARRATION:** Commits every thousand rows, primary and secondary logs reviewed, archived logs moved to their own volume, and a log usage alert at seventy per cent. Laboratory defaults are a starting point, never a production size.

---

## 7. Reading the cluster (9:27 to 11:02)

**ON SCREEN:** Pod status decoder table, rows highlighting in turn: "Pending: can't be placed", "ImagePullBackOff: registry or entitlement", "Running but not Ready: still starting or can't reach DB2", "CrashLoopBackOff: starts and exits", "OOMKilled: over its memory limit", "Evicted: node under pressure". Right column: "What the Maximo user notices".

**NARRATION:** Learn to read pod status the way you once read system out log. Pending means the pod can't be placed: no room, a taint, or a storage claim not bound. Running but not ready means Liberty is still starting, or Manage can't reach D B two. Crash loop back-off means it starts and exits, again and again. Out-of-memory killed means the heap was set larger than the container allows.

**ON SCREEN:** Code panel, three lines appearing one at a time: `oc get pods -n mas-inst1-manage`, `oc describe pod <pod>`, `oc logs --previous <pod>`. Then `oc get csv -A | grep -v Succeeded` with the caption "Daily: is every operator healthy?"

**NARRATION:** And check the operators daily. A failing operator doesn't stop running pods, but it stops your changes being applied.

**ON SCREEN:** Scenario card: "A transport operator: no preventive maintenance work orders generated over a weekend." Animation: DB2 and the single cron pod on one node; memory gauge turns red; cron pod evicted, replacement "Pending".

**NARRATION:** In one synthetic weekend, a heavy report and a D B two reorganisation ran on the same node as the only cron pod. The node ran short of memory, the cron pod was evicted, and its replacement couldn't fit anywhere. Nobody noticed until Monday, when planners found no preventive maintenance work orders.

**CHALLENGER:** But wasn't the cluster monitoring green?

**NARRATION:** It was. A green cluster with stopped cron tasks is still an outage. The fix was a tainted machine set for D B two, realistic requests and limits, an alert for any pod not ready for ten minutes, and a Maximo-level check that key cron tasks have run.

---

## 8. Who does what (11:02 to 12:37)

**ON SCREEN:** Responsibility grid animating column by column: Microsoft and Red Hat; Platform team; Maximo technical administrator; DBA; Security; Integration team; Maximo functional lead. Rows highlight: "Start cluster upgrades", "Catalog updates", "ManageWorkspace configuration", "Customisation archive", "DB2 backups and restores", "Certificates and identity", "Disaster recovery rehearsal".

**NARRATION:** The biggest change for a Maximo administrator is the line between your work and the platform team's. You own everything declared in the suite and Manage resources, and everything inside Maximo. The platform team owns the cluster, nodes, storage classes, networking and access. The D B A owns D B two configuration, backups and restores. Security signs off certificates and identity.

**[MARK ON SCREEN]** Mark at the table, tablet raised, presenting the list; slides return full screen after two lines.

**ADA:** Agree that line in writing before go-live, including who may run a rollout restart in production.

**ON SCREEN:** Checklist ticks one by one, chapter bar shows "Checklist".

**NARRATION:** Then work the checklist. Changes made in the workspace, never on a deployment. Nothing written inside a container. D B two on tainted nodes. Workload set to Maximo, logs sized for real loads. One certificate register. Egress addresses confirmed with partners. Alerts on pods, volumes, certificates, backups and log usage, plus Maximo checks for cron tasks and integration queues. And a timed disaster recovery rehearsal with Manage connected.

**CHALLENGER:** If I had to pick one habit?

**ADA:** Collect the evidence before you restart anything. A restart wipes the logs that explain what went wrong. Take the previous logs and a must-gather first, then restart.

---

## 9. Close and end card (12:37 to 13:25)

**ON SCREEN:** Summary slide with three takeaways: "Declare it, don't edit it", "Know your hop, know your owner", "Size for production, alert like the business".

**NARRATION:** Declare it, don't edit it. Know which hop failed, and who owns it. Size for production, and alert on what the business feels. The full guide, with the oc command sheet and the old-world, new-world table, is on the Sky Tecks website. The rest of the series is on the channel and the website.

**ON SCREEN:** End card: "Flavio Negri, Director and Chief Architect, SCAITECHS LTD", info@scaitechs.com, UK landline, pointers to Maximo Application Suite 9.2 on OpenShift with DB2 and Moving Maximo 7.6.1.2 from ORACLE to DB2 on the channel and website. Disclaimer: "Indicative information only. Examples are synthetic. Commands are illustrative. Validate with vendor documentation, the support policies for your platform, your licence terms and your own testing. SCAITECHS LTD accepts no responsibility for errors or for decisions based on this content." AI presenter notice: "Mark is an AI-generated presenter. The voice is synthetic."

**NARRATION:** Thanks for watching. The presenter and voice are AI-generated. Examples are synthetic; always validate with the vendor's documentation and your own testing.

---

## Short (2 to 3 minutes) cut plan

Chapter 1 (Mark's "Maximo is still Maximo" line, first 20 s), chapter 3 (the old-world, new-world table and the replica-count scenario), chapter 4 (the "switch it off at night" question and the red warning slide), chapter 6 (the DB2_WORKLOAD card), and the three takeaways from chapter 9. Presenter only in the opening line; everything else voice-over on slides.

## Reel (40 to 60 seconds) cut plan

Mark on screen throughout: "Maximo is still Maximo. What changes is the platform." Then the replica count that kept coming back, in two lines with the 2 → 4 → 2 counter card: "Scale in the workspace, never on the deployment." Close: "Collect the evidence before you restart." End card with the guide link.
