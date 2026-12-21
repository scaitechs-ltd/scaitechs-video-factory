---
peer_review: "Peer review P3b, 21 Dec 2026 (three independent reviews R1 facts, R2 house style and confidentiality, R3 video quality; see PeerReview_MAS92_Ep05_v1.0.md). Supersedes MAS92_Ep05_Script_v2.1.md (14Kmeyr2TJlTne19f7V_61XxJ5TWK9Lbj). Narration changes are listed in the peer review file; presenter is Mark (Gemini Charon)."
clearance: public
title: MAS92 Ep05 long-video script v2.2
review: "Script v2.1 (fix queue, 20 Dec 2026). What changed from v2.0, please check: chapter 6 on-screen text now shows Microsoft's update policy names exactly as Microsoft writes them ('SQL Server 2022', 'SQL Server 2025', 'Always-up-to-date' update policies; source https://learn.microsoft.com/en-us/azure/azure-sql/managed-instance/update-policy), matching Guide 05 v2.1, where quotations are verbatim again (house-style capitals apply to our own prose only). Narration unchanged. Everything else unchanged from v2.0."
---

# Choosing the Maximo Database on Azure: DB2, ORACLE or SQL SERVER

**Series:** Moving to Maximo Application Suite 9.2, Episode 5 (remake v2.1)
**Source:** Guide 05 v2.1, "Choosing the Maximo Database on Azure" (sections 2, 3.1, 3.10, 3A, 3B, 5A, 5B, 6A, 10A, 12A)
**Target length:** 13 min 00 s (hard cap 15 min). Spoken words about 1,500 at 145 words a minute, with visual pauses on the matrix and scenario cards.
**Voice:** Mark, Gemini Charon (Gemini Flash TTS, free tier), no background noise. Same voice over slides when no presenter is on screen.
**Theme:** IBM Maximo blue. Chapter bar at the bottom of every frame. Azure accents only on diagrams (no Microsoft logos beyond product names).
**Presenter:** Mark (AI-generated presenter, labelled as AI on screen; speaker label ADA in this file is read by Mark, J09 tool convention). Challenger avatar asks the questions marked CHALLENGER.
**Presenter slots** are marked [MARK ON SCREEN]. They are rendered with free placeholders until the HeyGen clips are approved (gate G2). Every ADA line is written to work unchanged as voice-over over slides, so a first release without presenter needs no rewrite.

## Pronunciation and text rules for this script

| Write / show | Say | Note |
|---|---|---|
| SCAITECHS | "Sky Tecks" (final S) | Never the first words of the narration. |
| DB2 | "D B two" | Always capitals on screen; never "Db2". |
| DB2U | "D B two U" | The containerised DB2 operator. |
| ORACLE | "Oracle" | Capitals on screen. |
| SQL SERVER | "sequel server" | Capitals on screen. |
| Azure SQL Managed Instance | "Azure sequel Managed Instance" | Short form on screen: "Managed Instance". |
| ORACLE Database@Azure | "Oracle Database at Azure" | |
| HADR | "H A D R" | |
| SPCR | "S P C R" | Software Product Compatibility Report; spell out on first use. |
| Pacemaker | "pace-maker" | |
| OpenShift | "open shift" | |
| Fabric | "Fabric" | Microsoft Fabric. |
| IOPS | "eye-ops" | |
| vCPU | "V C P U" | |
| Go-Live | "go live" | Never "go leave". |
| Maximo 7.6.1.x | "Maximo seven point six point one" | Never bare "7.6" in titles or narration. |
| Maximo Application Suite 9.2 | "Maximo Application Suite nine point two" | Never "MAS" in titles or narration. |

## Chapter plan

| # | Chapter (chapter bar label) | Start | Length |
|---|---|---|---|
| 0 | Title and series banner | 0:00 | 0:12 |
| 1 | Why the database comes first | 0:12 | 1:03 |
| 2 | Two rules before any option | 1:15 | 1:10 |
| 3 | The shortlist: in and out | 2:25 | 1:25 |
| 4 | DB2 in the cluster or on virtual machines | 3:50 | 1:55 |
| 5 | ORACLE on Azure | 5:45 | 1:25 |
| 6 | SQL SERVER and the update policy | 7:10 | 1:35 |
| 7 | The decision matrix | 8:45 | 1:50 |
| 8 | Cost drivers and questions for IBM | 10:35 | 1:20 |
| 9 | Close and end card | 11:55 | 1:05 |
| | **Total** | | **13:00** |

---

## 0. Title and series banner (0:00 to 0:12)

**ON SCREEN:** House-style title slide. Series banner: "Moving to Maximo Application Suite 9.2". Title: "Choosing the Maximo Database on Azure: DB2, ORACLE or SQL SERVER". Board in the London room shows the SCAITECHS logo and the topic title.

**NARRATION:** Moving to Maximo Application Suite nine point two. Choosing the Maximo database on Azure. D B two, Oracle or SQL Server.

---

## 1. Why the database comes first (0:12 to 1:15)

**[MARK ON SCREEN]** Mark standing close to the desk, tablet in hand; camera zooms from full body to close-up; AI presenter label in the corner.

**ADA:** Most cloud designs start with the cluster and treat the database as a detail. For Maximo Manage, that order is backwards. The database decides your recovery time, your licence bill, your reporting options and how hard the migration will be.

**ON SCREEN:** Four tiles light up around a central database icon: "Recovery", "Licences", "Reporting", "Migration effort".

**NARRATION:** In this episode we compare every way to host the Maximo Manage database on Azure, narrow them to four realistic options, score them in a decision matrix, and walk through five synthetic failures that show what goes wrong when the choice is made by default.

**CHALLENGER:** We're a Microsoft shop. Isn't the answer obviously Azure SQL?

**ADA:** It depends which Azure SQL you mean. One of them isn't supported at all. Let's start with the rules.

---

## 2. Two rules before any option (1:15 to 2:25)

**ON SCREEN:** Rule card 1, animated: "Maximo 7.6.1.x on ORACLE" → crossed arrow → "Maximo Manage 9.2 on DB2". Caption: "No platform change inside the upgrade".

**NARRATION:** Rule one. IBM does not support changing the database platform during the upgrade. Its own example is Oracle to D B two. If you want a different database, that's a separate migration, done either before the upgrade, on Maximo seven point six point one, or after it, on Manage nine point two.

**ON SCREEN:** Rule card 2: three database icons, "DB2", "ORACLE", "SQL SERVER", under the heading "Same families as Maximo Asset Management".

**NARRATION:** Rule two. Maximo Manage supports the same three database families as before: D B two, Oracle and SQL Server. So on Azure, the real question isn't which engine. It's which hosting model of each engine is supported.

**ON SCREEN:** Legend card with four labels: "Supported (IBM)", "Tested and supported (per Microsoft)", "To confirm with IBM", "Not supported".

**NARRATION:** We use four labels throughout. Supported, where an IBM document says so. Tested and supported, where Microsoft states that it and IBM tested it. To confirm with IBM, where no public statement exists. And not supported. The Software Product Compatibility Report, the S P C R, has the final word on versions. Generate it for your exact release.

---

## 3. The shortlist: in and out (2:25 to 3:50)

**ON SCREEN:** Comparison table builds row by row (Guide 05, table 3.1). Rows that leave the list slide off to the right with a red label.

**NARRATION:** Here's the full list. Azure SQL Database, single or elastic pool: excluded. Microsoft's own architecture page says it isn't supported for the suite. It's the most tempting option for a Microsoft shop, and the one to drop first. Keep it for reporting marts, not for Manage.

**ON SCREEN:** Row "SQL database in Microsoft Fabric" slides off: "Not a Manage database".

**NARRATION:** SQL database in Microsoft Fabric is out too. It shares the engine family Microsoft lists as unsupported, and it's built for small software-as-a-service apps. On Oracle Database at Azure, avoid Autonomous Database, which the community reports as not supported for Manage.

**ON SCREEN:** Four cards remain, numbered: "1 DB2U in the cluster", "2 DB2 on Azure VMs", "3 ORACLE on VMs or ORACLE Database@Azure", "4 SQL SERVER: Managed Instance or VMs".

**NARRATION:** That leaves four realistic options. D B two inside the OpenShift cluster through the D B two U operator. D B two on Azure virtual machines. Oracle, on virtual machines or Oracle Database at Azure. And SQL Server, as Azure SQL Managed Instance or on virtual machines.

**CHALLENGER:** Which of those has the strongest support statement?

**NARRATION:** Two. IBM documents the D B two U operator for Manage. Microsoft states that it and IBM tested and support Managed Instance. Every virtual machine option runs a supported engine, but the hosting model itself is still one to confirm with IBM.

---

## 4. DB2 in the cluster or on virtual machines (3:50 to 5:45)

**ON SCREEN:** Diagram: OpenShift cluster across three Azure availability zones. A dedicated DB2 worker pool in zone 1; volumes drawn as disks attached to that node.

**NARRATION:** D B two U is IBM's default path and the most automated. It also uses the D B two entitlement in the suite, so check your contract. But it has one weakness that most designs miss. When a node fails, the D B two pod doesn't move to another node, because of how stateful workloads and disk attachments behave. And a premium disk on a zonal machine can't follow the pod into another zone.

**ON SCREEN:** Synthetic scenario card: "A light-rail operator: database node lost at 02:10. Manage back at 05:40."

**NARRATION:** In one synthetic example, a database worker node failed at ten past two in the morning. Manage stayed down until twenty to six. The night shift couldn't close safety-critical work orders. The resilience test before go-live had only deleted the pod, which restarted on the same healthy node, so it proved nothing. The fix was an H A D R standby in a second zone, a tested takeover runbook, and a new test that powers off the node.

**ON SCREEN:** Topology: primary DB2 VM in zone 1, principal standby in zone 2 (NEARSYNC), auxiliary standby in a second region (SUPERASYNC); Pacemaker icon; internal load balancer with a virtual IP feeding Manage.

**NARRATION:** D B two on virtual machines takes the database out of the cluster. A primary in one zone, a standby in another, Pacemaker for automatic takeover, a load balancer holding the virtual address, and an auxiliary standby in a second region for disaster recovery. It's proven, and its lifecycle is independent of OpenShift upgrades. The price is skills: someone must own Pacemaker, H A D R and patching.

**CHALLENGER:** And the entitlement covers those virtual machines?

**NARRATION:** That's a question for IBM. The licensing document for the previous release caps D B two Standard Edition per server, and how standbys are counted isn't stated. Get it in writing.

---

## 5. ORACLE on Azure (5:45 to 7:10)

**ON SCREEN:** Two panels. Left: "ORACLE on Azure VMs" with Data Guard, observer in a third zone. Right: "ORACLE Database@Azure" with "Exadata or Base Database Service ✓", "Autonomous ✗".

**NARRATION:** For an Oracle estate, Oracle on Azure is the closest thing to a lift. No conversion, the same skills, and the upgrade stays the only big change. Use virtual machines with Data Guard, or Oracle Database at Azure with the Exadata or Base Database services, after you have IBM's written position.

**ON SCREEN:** Synthetic scenario card: "A port operator: saving a work order takes four seconds."

**NARRATION:** Two synthetic traps. A port operator bought fast disks with generous performance, and still waited four seconds to save a work order. The virtual machine size had a lower disk cap than the disks, and redo logs shared a volume with data. The fix: a size with a higher cap, a constrained V C P U variant to avoid extra licences, and a dedicated redo volume.

**ON SCREEN:** Synthetic scenario card: "A food manufacturer: two standbys, zero licences budgeted."

**NARRATION:** And a food manufacturer passed technical review with two Oracle standbys, while the licence model counted only the primary. The licence review caught it three months before go-live. Count every standby and every non-production copy before you size anything.

---

## 6. SQL SERVER and the update policy (7:10 to 8:45)

**ON SCREEN:** Update policy table animates in (Guide 05, section 3A.4): "SQL Server 2022 update policy", "SQL Server 2025 update policy", "Always-up-to-date update policy"; columns "Can you go back?" and "Restore to boxed SQL SERVER?". The last row turns red.

**NARRATION:** For a SQL Server estate, Managed Instance is the natural target: managed patching, backups, zone redundancy and native mirroring into Microsoft Fabric. But one setting now matters more than any other: the update policy. Moving to a newer policy is one-way. And the Always-up-to-date policy restores only to another Always-up-to-date instance, never to a boxed SQL Server.

**ON SCREEN:** Warning slide: "The portal now defaults new instances to the SQL Server 2025 update policy. Set the policy in code."

**NARRATION:** The Azure portal now creates new instances with the twenty twenty-five policy by default, while other tools default to twenty twenty-two. Set it explicitly in your infrastructure code.

**ON SCREEN:** Synthetic scenario card: "A university estates team: IBM asks for a certified version. There is no way back."

**NARRATION:** In a synthetic example, a university team chose Always-up-to-date to get Fabric mirroring. During acceptance, IBM Support asked for a defect to be reproduced on a certified version. There was no way back. They rebuilt the instance, reran the upgrade, and fed reporting through pipelines instead of mirroring.

**CHALLENGER:** So mirroring is risky?

**NARRATION:** Mirroring is useful, but test it with your data. In another synthetic case, mirroring skipped row-version columns and truncated long descriptions over one megabyte. A row-by-row comparison of fifty key tables caught it during the reporting pilot.

---

## 7. The decision matrix (8:45 to 10:35)

**[MARK ON SCREEN]** Mark seated at the meeting table; board with logo and topic title in focus behind him; matrix appears on the board.

**ADA:** The decision tree removes options that can't work. The matrix ranks what's left. Nine criteria, six options, scores from one to five.

**ON SCREEN:** Decision matrix, animated (Guide 05, section 3B). Columns appear one by one: "DB2U in cluster", "DB2 on VMs", "ORACLE on VMs", "ORACLE Database@Azure", "Managed Instance", "SQL SERVER on VMs". Criteria rows build top to bottom: IBM support certainty; low operations effort; HA and DR maturity; low licence exposure; reporting and Fabric integration; lifecycle independent of OpenShift; exit flexibility; migration effort from SQL SERVER; migration effort from ORACLE. Cells fill with scores, colour-coded from pale to deep blue.

**NARRATION:** The criteria are support certainty, operations effort, resilience, licence exposure, reporting, independence from OpenShift, exit flexibility, and migration effort from your source.

**ON SCREEN:** Profile A weights slide in on the left. Weighted bars grow for each option; "Managed Instance 4.35" rises clear of the rest; "SQL SERVER on VMs 3.65" second.

**NARRATION:** Profile A: a Microsoft shop with a SQL Server source. Managed Instance scores four point three five, well ahead of the rest. Clear answer.

**ON SCREEN:** Profile B weights replace profile A. Bars regrow: "Managed Instance 3.60", "DB2U 3.50", "DB2 on VMs 3.20", "ORACLE on VMs 3.15". A bracket marks "within half a point".

**NARRATION:** Profile B: an Oracle source, driven by cost. Now the top four options sit within half a point of each other. That's normal for an Oracle estate, and it means the matrix has done its job. The decision now rests on two facts you can obtain: IBM's written support statement for each hosting model, and real licence quotes.

**ON SCREEN:** Three rules as cards: "No written IBM support: score 0, leave the matrix", "No tested failover: resilience 2 at most", "Licence scores from quotes, never list prices".

**NARRATION:** Three rules keep it honest. An option IBM won't confirm in writing leaves the matrix. An option without tested automatic failover scores two at most on resilience. And licence scores come from quotes, never from prices found online.

**CHALLENGER:** Can I use your scores as they are?

**ADA:** Use them as a starting point only. Rescore with your own evidence, and record the weights, scores and IBM answers in your design log.

---

## 8. Cost drivers and questions for IBM (10:35 to 11:55)

**ON SCREEN:** Cost driver icons appear in a grid, no figures: compute, standbys, licences, storage capacity, storage performance, backup retention, data transfer, DR environment, monitoring, reporting platform, rehearsal environments, people, extended support.

**NARRATION:** We don't quote prices. They change with region, agreement and negotiation. What doesn't change is what drives the bill: compute sized for peaks, standby copies, licences counted under each vendor's cloud rules, storage performance, backup retention, rehearsal environments, people, and extended support while the decision drags on.

**ON SCREEN:** Three habits: "Model three states: rehearsal, steady state, DR test", "Separate one-off from recurring", "Price the exit".

**NARRATION:** Model three states: rehearsal, steady state and a disaster recovery test. Separate one-off costs from recurring ones. And price the exit, because an instance you can't restore elsewhere has a cost too.

**ON SCREEN:** Checklist of questions for IBM, ticking one by one: entitlement scope; per-server limits in 9.2; DB2 on VMs covered?; standby counting; non-production copies; certified update policies; mirroring and support; hosting model in writing.

**NARRATION:** Then send IBM the written questions: what the D B two entitlement covers, how standbys and test copies are counted, which update policies are certified, and whether your exact hosting model is supported.

---

## 9. Close and end card (11:55 to 13:00)

**[MARK ON SCREEN]** Mark at the table, tablet raised; slides return full screen after his line.

**ADA:** Choose the database before the cluster, and choose it with evidence, not defaults.

**ON SCREEN:** Summary slide with three takeaways: "Drop what is not supported", "Test the failure, not the pod", "Decide with IBM's answers and real quotes".

**NARRATION:** Drop what isn't supported. Test real failures: power off nodes and fail zones, don't just delete pods. And decide with IBM's written answers and real quotes. The full guide, with the comparison table, decision tree, matrix and selection checklist, is on the Sky Tecks website. Next in the series: choosing the Maximo database on A W S.

**ON SCREEN:** End card: "Flavio Negri, Director and Chief Architect, SCAITECHS LTD", info@scaitechs.com, UK landline, pointers to Choosing the Maximo Database on AWS and ORACLE to DB2 pitfalls on the channel and website. Disclaimer: "Indicative information only. Examples are synthetic. Support positions change: validate with the IBM SPCR, vendor documentation, your licence terms and your own testing. SCAITECHS LTD accepts no responsibility for errors or for decisions based on this content." AI presenter notice: "Mark is an AI-generated presenter. The voice is synthetic."

**NARRATION:** Thanks for watching. The presenter and voice in this video are AI-generated. Examples are synthetic; always validate with the vendor's documentation and your own testing.

---

## Short (2 to 3 minutes) cut plan

Chapter 1 (Mark's opening two lines), chapter 3 (Azure SQL Database excluded, four options remain), chapter 4 (the light-rail scenario: node lost, pod did not move), chapter 6 (Always-up-to-date, no way back), and the profile B half-point result from chapter 7 with the closing takeaway "decide with IBM's answers and real quotes". Presenter only in the opening line; end card as in chapter 9.

## Reel (40 to 60 seconds) cut plan

Mark on screen throughout: "For Maximo on Azure, the database decides your recovery time, your licence bill and your reporting." Then two fast cards: "Azure SQL Database: not supported for the suite" and "A multi-zone cluster is not a multi-zone database". Close: "Choose it with evidence, not defaults." End card with the guide link.
