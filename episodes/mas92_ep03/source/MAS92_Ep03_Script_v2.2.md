---
peer_review: "Peer review P3b, 21 Dec 2026 (three independent reviews R1 facts, R2 house style and confidentiality, R3 video quality; see PeerReview_MAS92_Ep03_v1.0.md). Supersedes MAS92_Ep03_Script_v2.1.md (1i09akEXNoxNHCTKMqWDmea8bThgMWAnm). Narration changes are listed in the peer review file; presenter is Mark (Gemini Charon)."
clearance: public
title: MAS92 Ep03 long-video script v2.2
review: "Script v2.1 (fix queue, 20 Dec 2026). What changed from v2.0, please check: (1) chapter 4 now names the recommended in-cluster instance type, DB2 Warehouse (db2wh), on the settings card and in narration, matching Guide 03 v2.1 and Guide 04 v2.1 (sources: IBM Docs 'Creating the DB2 instance by using the stand-alone Db2U operator' example with dbType db2wh and DB2_WORKLOAD MAXIMO; mas CLI install guide --db2-type default db2wh; ibm-mas db2 role recommends db2wh for Manage); (2) the routingMode trap is now attributed to IBM technote 7280506 (https://www.ibm.com/support/pages/node/7280506, last modified 22 July 2026) rather than a community report, and the narration says the home page cannot be reached, as the technote states. Everything else unchanged from v2.0. All scenarios synthetic."
---

# Maximo Application Suite 9.2 on OpenShift with DB2: Operators, Storage, HADR and Backup

**Series:** Moving to Maximo Application Suite 9.2, Episode 3 (remake v2.1)
**Source:** Guide 03 v2.1, "Maximo Application Suite 9.2 on OpenShift with DB2" (Decision-Maker Summary, Upgrade Path, Deep Dives on operators and the DB2 Universal Operator, Storage Classes in Practice, DB2 High Availability and HADR, Backup and Recovery in Depth, Upgrade Paths in Depth, Where to Run DB2, Six Synthetic Scenarios)
**Target length:** 13 min 20 s (hard cap 15 min). Spoken words 1,580 (NARRATION + ADA + CHALLENGER), paced with pauses for animated diagrams and tables.
**Voice:** Mark, Gemini Charon (Gemini Flash TTS, free tier), no background noise. Same voice over slides when no presenter is on screen; Presenter lines are read as voice-over if the presenter clip is not yet approved.
**Theme:** IBM Maximo blue. Chapter bar at the bottom of every frame.
**Presenter:** Mark (AI-generated presenter, labelled as AI on screen; speaker label ADA in this file is read by Mark, J09 tool convention). Challenger avatar asks the questions marked CHALLENGER.
**Presenter slots** are marked [MARK ON SCREEN]. They are rendered with free placeholders until the HeyGen clips are approved (gate G2).

## Pronunciation and text rules for this script

| Write / show | Say | Note |
|---|---|---|
| SCAITECHS | "Sky Tecks" (final S) | Never the first words of the narration. |
| DB2 | "D B two" | Always capitals on screen; never "Db2" in our own text. |
| Db2uInstance, Db2uCluster | "D B two U instance", "D B two U cluster" | IBM API kind names: shown only inside code panels and tables, spelled exactly as IBM spells them. |
| ORACLE / SQL SERVER | "Oracle" / "sequel server" | Capitals on screen. |
| OpenShift | "Open Shift" | Red Hat OpenShift in full on first title card. |
| HADR | "H A D R" | |
| RWO / RWX | "read-write-once" / "read-write-many" | Show the short form on screen. |
| SYNC, NEARSYNC, SUPERASYNC | "sync", "near sync", "super async" | |
| CR | "custom resource" | Never say "C R". |
| InstallPlan | "install plan" | |
| doclinks | "doc links" | |
| ARO / ROSA | "Azure Red Hat OpenShift" / "Red Hat OpenShift Service on A W S" | Say in full; short forms on screen only. |
| mas (command) | not spoken | Lower-case command name appears only inside code panels; narration says "the command line tool". |
| Go-Live | "go live" | Never "go leave". |
| Maximo 7.6.1.2 | "Maximo seven point six point one point two" | Never bare "7.6" in titles or narration. |
| Maximo Application Suite 9.2 | "Maximo Application Suite nine point two" | Never "MAS" in titles or narration. |

## Chapter plan

| # | Chapter (chapter bar label) | Start | Length |
|---|---|---|---|
| 0 | Title and series banner | 0:00 | 0:12 |
| 1 | Not a fix pack | 0:12 | 1:10 |
| 2 | The upgrade route and its preconditions | 1:22 | 1:35 |
| 3 | Operators: change the resource, not the pod | 2:57 | 1:35 |
| 4 | DB2 in the cluster | 4:32 | 1:45 |
| 5 | Storage classes: five rules | 6:17 | 1:35 |
| 6 | HADR: the standby you can trust | 7:52 | 1:45 |
| 7 | Backup layers and upgrade order | 9:37 | 1:30 |
| 8 | Where to run DB2 | 11:07 | 1:25 |
| 9 | Close and end card | 12:32 | 0:48 |
| | **Total** | | **13:20** |

---

## 0. Title and series banner (0:00 to 0:12)

**ON SCREEN:** House-style title slide. Series banner: "Moving to Maximo Application Suite 9.2". Title: "Maximo Application Suite 9.2 on OpenShift with DB2". Subtitle: "Operators, storage, HADR and backup on Azure and AWS". Board in the London room shows the SCAITECHS logo and the topic title.

**NARRATION:** Moving to Maximo Application Suite nine point two. Running it on Red Hat Open Shift, with D B two underneath.

---

## 1. Not a fix pack (0:12 to 1:22)

**[MARK ON SCREEN]** Mark standing close to the desk, tablet in hand; camera zooms from full body to close-up; AI presenter label in the corner.

**ADA:** Here's the first thing to accept. Moving from Maximo seven point six point one point two to Maximo Application Suite nine point two is not a fix pack. Your business data survives almost intact. Nearly everything around it changes.

**ON SCREEN:** Animated split diagram. Left column "Maximo 7.6.1.2" with WebSphere cell, deployment manager, EAR file, VMM. Right column "Maximo Application Suite 9.2" with Liberty containers, operators, customisation archive, suite identity, AppPoints. A single DB2 cylinder in the middle stays still while everything else slides across.

**NARRATION:** The database is upgraded in place when Maximo Manage is activated against it. Around it, the runtime, platform, identity, licensing, customisation build and patching are all new. Manage nine point two also runs on Java twenty-five, so every custom class must be recompiled and retested.

**CHALLENGER:** So where does the time actually go on these programmes? The cluster?

**ADA:** Usually not. The cluster is a few weeks of work. The biggest schedule risk is the customisation estate and the integrations. For a mid-sized estate, plan five to eight months, and at least two full rehearsals on a production-sized copy.

---

## 2. The upgrade route and its preconditions (1:22 to 2:57)

**ON SCREEN:** Route diagram, animated. Source box: "Maximo 7.6.0.10, 7.6.1.2 or 7.6.1.3". Arrow to "Maximo Manage 9.2". A red barrier drops across a second arrow labelled "ORACLE → DB2 in the same step": "Not supported".

**NARRATION:** The direct sources are Maximo seven point six point zero point ten, seven point six point one point two, or seven point six point one point three. And the database platform must stay the same. D B two to D B two, Oracle to Oracle, sequel server to sequel server. If you're on Oracle and want D B two, that's a separate project first, and an earlier video in this series covers it.

**ON SCREEN:** Precondition checklist builds line by line: "Integrity Checker clean", "No pending MAXOBJECTCFG / MAXSYSINDEXES changes", "Custom triggers and views documented and disabled", "Crypto property values kept", "Customisation archive reachable by URL", "Java 25 rebuild".

**NARRATION:** Before the first rehearsal, run the Integrity Checker and fix every error. Document and disable custom triggers, procedures and views, then reapply them. Keep the crypto property values from the old system, because Manage needs them to read encrypted data. And build the customisation archive from source control, not from a copy of the old installation folder.

**ON SCREEN:** Eight-step sequence as a horizontal timeline, each step lighting up: Cluster and storage → Dependencies → Core 9.2 → Restore database copy → Install Manage pointing at it → Activate → Integrity Checker and checks → Smoke and regression tests. A padlock icon on "Activate": "One way".

**NARRATION:** Then the sequence: cluster and storage, dependencies, Core, a restored copy of production on the target D B two, and Manage activated against it. Activation upgrades the schema, one way. Always rehearse on a copy, and keep the original backup.

---

## 3. Operators: change the resource, not the pod (2:57 to 4:32)

**ON SCREEN:** Animated chain, left to right: CatalogSource → Subscription (channel 9.2.x) → InstallPlan → ClusterServiceVersion → Custom resource → Deployments and pods. A loop arrow from pods back to the custom resource, labelled "reconcile".

**NARRATION:** Everything in the cluster is installed and kept in shape by operators. A catalog source points at IBM's Maximo Operator Catalog, refreshed roughly monthly. A subscription asks for one operator on a named channel. An install plan lists what will change. And the custom resource describes what you want: the suite, the Manage workspace, the D B two instance. The operator keeps reconciling the cluster back to that description.

**ON SCREEN:** Side-by-side table. Left header "Maximo 7.6.1.2 habit", right header "Maximo Application Suite 9.2 rule". Rows: "Edit the server, restart" → "Change the custom resource"; "Fix pack on a planned weekend" → "Pinned catalog, promoted test → production"; "Restart to fix it" → "Collect evidence, then restart".

**NARRATION:** So the first working rule is simple. Change the custom resource, never the child. An edit to a deployment the operator owns will be put back at the next reconcile.

**ON SCREEN:** Scenario card: "A logistics company: production moved to a new patch level at 11:20 on a Tuesday."

**NARRATION:** In one synthetic example, production Manage moved to a newer patch level in the middle of a working Tuesday, and users were logged out mid-transaction. Nobody had planned it.

**CHALLENGER:** How does that happen without anyone pressing a button?

**NARRATION:** Automatic install plan approval, and a catalog source pointing at a moving tag. A routine catalog refresh did the rest. The fix: manual approval for every production subscription, and a catalog pinned to a dated version and promoted from test through change control.

---

## 4. DB2 in the cluster (4:32 to 6:17)

**ON SCREEN:** Side-by-side table, two columns. "Db2uCluster": "Older API, deprecated in the ibm-mas db2 role", "Archive logs RWO by default". "Db2uInstance": "Recommended for new deployments", "Archive logs RWX by default". Bottom row across both: "Cannot be switched in place: moving between them is a migration".

**NARRATION:** Most clusters built with IBM's tooling run D B two inside the cluster, through the D B two Universal Operator. There are two kinds of custom resource. The older D B two U cluster is marked deprecated. Start new deployments on D B two U instance. You can't switch between them in place; that's a migration.

**ON SCREEN:** Animated DB2 pod with seven volumes snapping on. Blue disks (RWO): data, activelogs, tempts, auditlogs. Teal shares (RWX): meta, archivelogs, backup. A size badge flips from "role default 30Gi" to "sized from rehearsal" on archivelogs.

**NARRATION:** Each D B two pod needs several volumes, and the access mode can't be changed later without rebuilding the volume. Data, active logs and temporary space go on read-write-once block storage. Metadata, backups and archived logs go on read-write-many shares. The tool defaults are laboratory sizes. Size data at two and a half to three times your current database, and size archived logs from what you measure in rehearsal.

**ON SCREEN:** Settings card, ticks appearing: "Instance type: DB2 Warehouse (db2wh)", "DB2_WORKLOAD = MAXIMO", "Row-organised tables", "One partition: no DB2 MPP", "Memory requests = limits", "Dedicated, tainted node", "Archive logging on (LOGARCHMETH1)", "sslConnection=true".

**NARRATION:** Then the settings that matter. The D B two Warehouse instance type, as in IBM's own example. Workload set to Maximo. Row-organised tables. One partition, because no suite application supports partitioned D B two. Memory requests equal to limits, on a dedicated, tainted node. And archive logging switched on, because the default is circular logging, which allows offline backups only.

**CHALLENGER:** Is circular logging really that bad for a test environment?

**NARRATION:** For a sandbox, it's fine. For anything needing online backup, point-in-time recovery or H A D R, it's a blocker. Decide per environment.

---

## 5. Storage classes: five rules (6:17 to 7:52)

**ON SCREEN:** Side-by-side mapping table, three columns: "Azure", "AWS", "OpenShift Data Foundation". Row RWO: "Premium SSD managed disks" / "EBS gp3" / "Ceph RBD". Row RWX: "Azure Files Premium (NFS) or Azure NetApp Files" / "Amazon EFS or FSx for NetApp ONTAP" / "CephFS". Row "Avoid": "Blob CSI (no hard links)" / "Object storage mounted as a file system" / –.

**NARRATION:** On both clouds the pattern is the same. Block disks for databases, network file shares for anything shared, and no object storage pretending to be a file system.

**ON SCREEN:** Scenario card: "A water utility: attachments worked on one pod, failed on three."

**NARRATION:** In a synthetic example, attachments worked with one user interface pod. Scaled to three, two pods stayed pending with a volume attach error. The doc links claim sat on the cluster's default class, which was read-write-once. The fix was a read-write-many claim, a checksum-verified copy of over a terabyte, and a rule that no Manage claim uses the default class without review.

**ON SCREEN:** Five rules appear as numbered cards: "1. WaitForFirstConsumer, a DB2 node in every zone", "2. reclaimPolicy: Retain", "3. Size RWX for throughput", "4. allowVolumeExpansion: true", "5. Test permissions, hard links, locking".

**NARRATION:** Five rules prevent most incidents. Bind the volume where the pod first lands, and keep a D B two node in every zone. Set reclaim to retain, so deleting a namespace doesn't delete the database. Size shared storage for throughput. Allow expansion. And test permissions, hard links and locking on every share.

**CHALLENGER:** Why does the zone matter so much?

**ON SCREEN:** Animated map: three zones; DB2 disk in zone 1; the only tainted DB2 node after an upgrade sits in zone 2; pod status "Pending".

**NARRATION:** Because a block disk lives in one zone. In one synthetic case, a node pool upgrade left the only D B two node in zone two, while the disks sat in zone one. Every Manage pod came back. D B two stayed pending.

---

## 6. HADR: the standby you can trust (7:52 to 9:37)

**[MARK ON SCREEN]** Mark seated at the meeting table; board with logo and topic title in focus behind him.

**ADA:** Now resilience. A standby that has never been tested is a theory. Let's look at four patterns, and two ways they quietly fail.

**ON SCREEN:** Side-by-side table, four columns: "A. Single pod, operator restart", "B. In-cluster HADR across zones", "C. HADR to a second region", "D. External DB2 on VMs with HADR and Pacemaker". Rows: recovery after zone loss, data loss, effort, best fit. Figures marked "indicative, synthetic".

**NARRATION:** A single pod restarts in minutes, but can't survive losing its zone. H A D R across zones survives that, with no committed work lost in normal operation. H A D R to a second region covers a regional disaster. External D B two on virtual machines gives your D B As a familiar model that outlives any cluster rebuild.

**ON SCREEN:** Sync-mode ladder animates top to bottom: SYNC → NEARSYNC → ASYNC → SUPERASYNC, with a "data safety" arrow falling and a "response time" arrow improving. NEARSYNC highlighted: "Default choice across zones in one region".

**NARRATION:** Near sync is the usual choice across zones in one region. Super async is for a distant recovery region.

**ON SCREEN:** Scenario card: "A hospital estates provider: takeover in two minutes, users down for forty."

**NARRATION:** Now the failures. In one synthetic test, takeover finished in under two minutes, but users saw errors for forty. Manage still pointed at the old primary. The fix was a stable service name that always selects the current primary, and a runbook check of Manage connections after every takeover.

**ON SCREEN:** Scenario card: "A housing maintenance group: six months of green dashboards, three tablespaces unusable on the standby." Then a code card: `BLOCKNONLOGGED = YES`.

**NARRATION:** In another, six months of green dashboards hid a broken standby. A nightly job used a non-logged load, which a standby can't replay. Set block non-logged to yes, and check tablespace state on the standby every month.

**CHALLENGER:** Can we at least run reports on the standby?

**NARRATION:** Technically, yes. But reads on a standby are a licence question as well as a setting. Check your entitlement first. And remember: H A D R protects D B two only. MongoDB, Core, Manage and attachments need their own recovery plan.

---

## 7. Backup layers and upgrade order (9:37 to 11:07)

**ON SCREEN:** Animated stack of eight layers, building upwards: Cluster definition, Operator state, Suite Core (MongoDB), Licensing, Manage database (DB2), Attachments, Customisation archive, Secrets and keys. A cloud icon lifts copies off the cluster.

**NARRATION:** A complete backup has eight layers, from the cluster definition in Git to the keys in a vault. D B two is only one. Keep copies outside the cluster, or a cluster loss takes them too.

**ON SCREEN:** Scenario card: "A rail maintenance organisation: archive log share 100 per cent full at 02:00 during rehearsal."

**NARRATION:** In one synthetic rehearsal, the database upgrade stopped five hours in. Archive logging was on, but the archive log share kept its thirty gigabyte default, and the upgrade wrote many times the daily volume. Size it from rehearsal, add a margin, and alert at seventy per cent.

**ON SCREEN:** Numbered order of operations, each line ticking: "1. Verified backup of every layer", "2. MongoDB to a certified version", "3. OpenShift to a supported EUS release", "4. Newest catalog for the current release", "5. DB2, if the target needs it", "6. Core, then each application", "7. Integrity Checker, smoke and regression tests". Warning chip: "Check Suite routingMode = subdomain before 9.2 (IBM technote 7280506)".

**NARRATION:** For later upgrades, order matters. Back up everything. Bring MongoDB and Open Shift to versions supported at both levels. Adopt the newest catalog, upgrade D B two if needed, then Core, then each application. One trap IBM has confirmed in a technote: some versions of its install tooling set the suite routing mode to path, and after the upgrade to nine point two the home page can't be reached. Check it's set to subdomain first.

---

## 8. Where to run DB2 (11:07 to 12:32)

**ON SCREEN:** Side-by-side decision table, three columns: "In-cluster DB2 (Universal Operator)", "External DB2 on VMs", "Managed DB2 service". Rows: Installed by, Patching, High availability, Survives cluster rebuild, Typical fit. The managed column carries an amber stamp: "Manage support: to confirm for your release".

**NARRATION:** So where should D B two run? In the cluster, it's the standard IBM pattern, and a good fit for new estates. On virtual machines, your D B As keep a familiar model with H A D R and Pacemaker, and the database survives any cluster rebuild. Managed services exist on A W S, but support for Manage is still to confirm. On Azure there's no Microsoft-managed D B two service, so plan on the cluster or on virtual machines.

**[MARK ON SCREEN]** Mark at the table, tablet raised, presenting the list; slides return full screen after two lines.

**ADA:** Here's the checklist we'd want signed before the first production build.

**ON SCREEN:** Checklist ticks one by one, chapter bar shows "Checklist".

**NARRATION:** Same database platform. Integrity Checker clean. Archive built from source on Java twenty-five. Manual approval in production, catalog pinned. D B two U instance with the right access mode on every volume. Workload set to Maximo, archive logging on. A storage class named for every claim, set to retain. A D B two node in every zone. Takeover rehearsed with users connected. Backups off the cluster, and a timed restore drill.

**CHALLENGER:** If I had to pick one habit?

**ADA:** Test the production shape. None of the six scenarios was a product defect. Each came from a platform default or an untested assumption, and each was caught by a test that scaled, failed over, restored or patched the way production will.

---

## 9. Close and end card (12:32 to 13:20)

**ON SCREEN:** Summary slide with three takeaways: "Change the resource, not the pod", "Right access mode, right zone, retained", "Rehearse takeover and restore".

**NARRATION:** Change the resource, not the pod. Put every volume on the right access mode, in the right zone, and keep it. Rehearse takeover and restore before you need them. The full guide, with every table from this video, is on the Sky Tecks website. Next in the series: Open Shift, Azure and D B two for Maximo teams, the day-to-day view.

**ON SCREEN:** End card: "Flavio Negri, Director and Chief Architect, SCAITECHS LTD", info@scaitechs.com, UK landline, pointers to Moving Maximo 7.6.1.2 from ORACLE to DB2 and OpenShift, Azure and DB2 for Maximo Teams on the channel and website. Disclaimer: "Indicative information only. Examples are synthetic. Validate with vendor documentation, the IBM Software Product Compatibility Report for your patch level, your licence terms and your own testing. SCAITECHS LTD accepts no responsibility for errors or for decisions based on this content." AI presenter notice: "Mark is an AI-generated presenter. The voice is synthetic."

**NARRATION:** Thanks for watching. The presenter and voice are AI-generated. Examples are synthetic; always validate with the vendor's documentation and your own testing.

---

## Short (2 to 3 minutes) cut plan

Chapter 1 (Mark's opening line and the split diagram, first 30 s), chapter 3 (the Tuesday upgrade scenario and its fix), chapter 4 (the volume animation and settings card), chapter 6 (the forty-minute takeover scenario), and the three takeaways from chapter 9. Presenter only in the opening line; everything else voice-over on slides.

## Reel (40 to 60 seconds) cut plan

Mark on screen throughout: "Moving to Maximo Application Suite nine point two is not a fix pack." Then the operator rule in two lines with the reconcile-loop card: "Change the custom resource, never the child." Then the takeover scenario in one line: "Two minutes to take over, forty minutes of errors." Close: "Test the production shape." End card with the guide link.
