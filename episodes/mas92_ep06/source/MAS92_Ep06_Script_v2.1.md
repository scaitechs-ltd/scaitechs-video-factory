---
peer_review: "Peer review P3b, 21 Dec 2026 (three independent reviews R1 facts, R2 house style and confidentiality, R3 video quality; see PeerReview_MAS92_Ep06_v1.0.md). Supersedes MAS92_Ep06_Script_v2.0.md (1SYxXo-zPLE-rDSIt6s8e0j3zViHoXnkx). Narration changes are listed in the peer review file; presenter is Mark (Gemini Charon)."
clearance: public
title: MAS92 Ep06 long-video script v2.1
review: narration accuracy against Guide 06 v2.0 (sections 2, 4, 5, 5A, 5B, 6, 7.1, 7.3, 8B, 13A, 15A, 17A); decision matrix weights and weighted scores (example organisation with an ORACLE source, small DBA team, one-hour recovery time objective); support wording for Amazon RDS services ("to confirm for your release"); AWS DMS and DB2 target statements; overlay IP statement. Author note: no prices quoted anywhere; the four scenarios from section 13A are used without their invented organisation names.
---

# Choosing the Maximo Database on AWS: DB2, ORACLE or SQL SERVER

**Series:** Moving to Maximo Application Suite 9.2, Episode 6 (remake v2.0)
**Source:** Guide 06 v2.0, "Choosing the Maximo Database on AWS" (sections 2, 4, 5, 5A, 5B, 6, 7.1, 7.3, 8B, 13A, 15A, 17A)
**Target length:** 13 min 15 s (hard cap 15 min). Spoken words about 1,500 at 145 words a minute, with visual pauses on the matrix and scenario cards.
**Voice:** Mark, Gemini Charon (Gemini Flash TTS, free tier), no background noise. Same voice over slides when no presenter is on screen.
**Theme:** IBM Maximo blue. Chapter bar at the bottom of every frame. AWS accents only on diagrams (no AWS logos beyond service names).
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
| AWS | "A W S" | |
| Amazon RDS | "Amazon R D S" | |
| Amazon EC2 | "Amazon E C two" | |
| Amazon S3 | "Amazon S three" | |
| Amazon EBS / EFS | "E B S" / "E F S" | |
| ROSA | "Rosa" | Red Hat OpenShift Service on AWS. |
| AWS DMS | "A W S D M S" | Database Migration Service. |
| HADR | "H A D R" | |
| Multi-AZ | "multi A Z" | Amazon RDS high-availability option. |
| VPC | "V P C" | |
| zero-ETL | "zero E T L" | |
| SPCR | "S P C R" | Software Product Compatibility Report. |
| PostgreSQL | "post-gress Q L" | |
| IOPS | "eye-ops" | |
| Go-Live | "go live" | Never "go leave". |
| Maximo 7.6.1.x | "Maximo seven point six point one" | Never bare "7.6" in titles or narration. |
| Maximo Application Suite 9.2 | "Maximo Application Suite nine point two" | Never "MAS" in titles or narration. |

## Chapter plan

| # | Chapter (chapter bar label) | Start | Length |
|---|---|---|---|
| 0 | Title and series banner | 0:00 | 0:12 |
| 1 | Managed services change the question | 0:12 | 1:03 |
| 2 | Three families, one rule, and S3 | 1:15 | 1:25 |
| 3 | The shortlist on AWS | 2:40 | 1:25 |
| 4 | DB2 in the cluster: the zone trap | 4:05 | 1:35 |
| 5 | DB2 on EC2 or Amazon RDS for DB2 | 5:40 | 1:35 |
| 6 | ORACLE and SQL SERVER: same engine, new home | 7:15 | 1:40 |
| 7 | The decision matrix | 8:55 | 1:50 |
| 8 | Tooling gaps and the SaaS question | 10:45 | 1:20 |
| 9 | Close and end card | 12:05 | 1:10 |
| | **Total** | | **13:15** |

---

## 0. Title and series banner (0:00 to 0:12)

**ON SCREEN:** House-style title slide. Series banner: "Moving to Maximo Application Suite 9.2". Title: "Choosing the Maximo Database on AWS: DB2, ORACLE or SQL SERVER". Board in the London room shows the SCAITECHS logo and the topic title.

**NARRATION:** Moving to Maximo Application Suite nine point two. Choosing the Maximo database on A W S. D B two, Oracle or SQL Server.

---

## 1. Managed services change the question (0:12 to 1:15)

**[MARK ON SCREEN]** Mark standing close to the desk, tablet in hand; camera zooms from full body to close-up; AI presenter label in the corner.

**ADA:** On A W S, every Maximo database engine comes in a managed flavour. That's attractive, and it raises a question public documentation doesn't answer: does IBM support Maximo Manage on that managed service, or only on the engine itself?

**ON SCREEN:** Three engine icons, each splitting into "Self-managed" and "Amazon RDS". A question mark hovers over every RDS box.

**NARRATION:** In this episode we list every hosting option for the Manage database on A W S, cut it to four realistic choices, score them in a decision matrix, and look at four synthetic failures that show where each choice breaks.

**CHALLENGER:** If IBM supports Oracle, surely Amazon R D S for Oracle is fine?

**ADA:** It may well be. But "may well be" isn't a design decision. By the end, you'll know exactly what to ask, and whom.

---

## 2. Three families, one rule, and S3 (1:15 to 2:40)

**ON SCREEN:** Three database icons: "DB2", "ORACLE", "SQL SERVER". Below, greyed and crossed: "Aurora PostgreSQL", "RDS for PostgreSQL", "MySQL", "MariaDB".

**NARRATION:** Maximo Manage supports three database families: D B two, Oracle and SQL Server. PostgreSQL is not among them, and that includes Amazon Aurora. If you see A W S material recommending PostgreSQL as an Oracle modernisation target, it isn't written for Maximo.

**ON SCREEN:** Rule card: "Maximo 7.6.1.x on ORACLE" → crossed arrow → "Maximo Manage 9.2 on DB2". Caption: "No platform change inside the upgrade".

**NARRATION:** The governing rule is the same as on any cloud. The upgrade can't change the database platform. A move to D B two is a separate project, either before the upgrade, on Maximo seven point six point one, or after it, on Manage nine point two.

**ON SCREEN:** S3 bucket icon with four labelled arrows: "Attachments", "Backups", "Reporting data lake", "Integration files". A red bar across a database cylinder: "Not a database".

**NARRATION:** And one point that comes up in almost every workshop: Amazon S three is object storage, not a database. It has no SQL engine and no transactions. What it does very well is hold Manage attachments, database and cluster backups, the reporting data lake, and integration files.

---

## 3. The shortlist on AWS (2:40 to 4:05)

**ON SCREEN:** Comparison table builds row by row (Guide 06, table 5.9): Amazon RDS for ORACLE, Amazon RDS for SQL SERVER, Amazon RDS for DB2, DB2U in OpenShift, self-managed on EC2, Amazon RDS Custom. A column "IBM support for Manage 9.2" fills in; most cells read "to confirm for your release".

**NARRATION:** Here's the full list. Amazon R D S for Oracle, for SQL Server and for D B two. D B two inside the OpenShift cluster through the D B two U operator. Any of the three engines self-managed on Amazon E C two. And R D S Custom, which gives you operating system access on a managed service.

**ON SCREEN:** Only one cell turns green: "DB2U in OpenShift: documented by IBM".

**NARRATION:** Look at the support column. The D B two U operator is documented by IBM. For every R D S service, IBM's public position isn't stated. An IBM technote on cloud databases exists, but only logged-in customers can read it. So each managed service is "to confirm for your release", and the answer must be in writing.

**ON SCREEN:** Four cards remain, numbered: "1 DB2U on ROSA", "2 DB2 on EC2 with HADR, or Amazon RDS for DB2", "3 ORACLE on RDS or EC2", "4 SQL SERVER on RDS or EC2, where supported".

**NARRATION:** In practice, design workshops end up comparing four options. D B two in the cluster on Rosa. D B two on E C two with H A D R, or its managed twin, Amazon R D S for D B two. Oracle on R D S or E C two. And SQL Server on R D S or E C two, where the version is supported.

---

## 4. DB2 in the cluster: the zone trap (4:05 to 5:40)

**ON SCREEN:** Diagram: a ROSA cluster across three Availability Zones. A dedicated DB2 machine pool in zone A. Data and log volumes drawn as EBS disks in zone A; metadata and backup volumes on EFS spanning all zones.

**NARRATION:** D B two U on Rosa is IBM's default, most automated path, and it can use the D B two entitlement in the suite. Check your contract. The storage split is well documented: E B S for data, logs and temporary space, E F S for metadata and backups. Never put D B two data on E F S.

**ON SCREEN:** Animation: zone A greys out. The DB2 pod icon turns amber with the label "Pending". Its EBS volumes stay locked in zone A.

**NARRATION:** Now the trap. An E B S volume lives in one Availability Zone. If that zone goes, the D B two pod can't restart elsewhere. It waits.

**ON SCREEN:** Synthetic scenario card: "A transport operator: recovery objective one hour. Measured restore: four hours ten minutes."

**NARRATION:** In a synthetic example, a transport operator assumed that a cluster across three zones meant a database across three zones. In a planned game day they stopped one zone's worker nodes. The pod stayed pending. Restoring from S three backup took four hours and ten minutes, against a one-hour objective. They built D B two U H A D R across two zones and asked IBM to confirm the procedure for their operator version.

**CHALLENGER:** Doesn't the installation tooling set up H A D R for me?

**NARRATION:** Not by default. The operator offers H A D R, but IBM's public install automation doesn't set it up. Build it, test it, and confirm the procedure with IBM.

---

## 5. DB2 on EC2 or Amazon RDS for DB2 (5:40 to 7:15)

**ON SCREEN:** Topology: DB2 primary on EC2 in zone A, principal standby in zone B (NEARSYNC), auxiliary standby in a second region (SUPERASYNC). Pacemaker icon. An "overlay IP" routed through the VPC route table points Manage to the primary.

**NARRATION:** D B two on E C two takes the database out of the cluster. A primary in one zone, a standby in another, Pacemaker for automatic takeover, and an auxiliary standby in a second region. One A W S detail: subnets don't span zones, so a classic floating address doesn't work. IBM documents an overlay I P, routed through the V P C route table, instead.

**ON SCREEN:** Split card. Left "Amazon RDS for DB2": "Patching, backups, Multi-AZ by AWS ✓", "HADR managed through replicas ✓", "No operating system access ✗". Right: "IBM support for Manage 9.2: to confirm".

**NARRATION:** Amazon R D S for D B two is the managed twin. A W S runs patching, backups and Multi-AZ. But there's no operating system access, so the D B two settings that IBM's automation applies from inside the database server must be reproduced through parameter groups and admin procedures. And a major version upgrade follows the standard R D S upgrade path, so rehearse it with Manage connected.

**ON SCREEN:** Synthetic scenario card: "A housing association: the design cited a blog post as proof of support."

**NARRATION:** In a synthetic example, a housing association planned R D S for D B two and cited an A W S blog as proof of support. The design authority asked for IBM's written position. The answer took six weeks and came with conditions. The team kept the target, mapped every required setting, and rehearsed the upgrade on R D S before committing.

---

## 6. ORACLE and SQL SERVER: same engine, new home (7:15 to 8:55)

**ON SCREEN:** Two lanes. "ORACLE → Amazon RDS for ORACLE" and "SQL SERVER → Amazon RDS for SQL SERVER", both labelled "Lowest migration risk, subject to IBM confirmation".

**NARRATION:** For many estates, the lowest-risk path is the same engine in a new home: Oracle to R D S for Oracle, or SQL Server to R D S for SQL Server. Same SQL, same skills. On R D S for Oracle you gain managed patching and zero-ETL into Amazon Redshift for reporting. You lose operating system access, so inventory scheduler jobs, file utilities and database links first.

**ON SCREEN:** Synthetic scenario card: "A port authority: saves three times slower than on premises."

**NARRATION:** Two synthetic traps. A port authority moved Oracle to E C two on fast io two volumes, and saves ran three times slower. The instance had a lower storage bandwidth limit than the volumes, and the primary sat in a different zone from most Manage pods. The fix: a larger instance class, the primary moved next to Manage, and redo logs on their own volume. The slower of volume and instance always wins.

**ON SCREEN:** Synthetic scenario card: "A water company: supplier codes start to duplicate." Code panel: `SELECT SERVERPROPERTY('Collation');` source and target side by side, values different.

**NARRATION:** And a water company created its SQL Server instance from a template with the default collation. Searches changed, and an integration that matched supplier codes without regard to case started creating duplicates. On R D S, collation is fixed at creation. They rebuilt the instance and wrote the collation into code.

**CHALLENGER:** Should I take the newest engine R D S offers?

**NARRATION:** Not before you check. R D S offers newer Oracle and SQL Server releases than many Maximo estates run. Which ones IBM certifies for Manage nine point two is in the S P C R, not the console.

---

## 7. The decision matrix (8:55 to 10:45)

**[MARK ON SCREEN]** Mark seated at the meeting table; board with logo and topic title in focus behind him; matrix appears on the board.

**ADA:** Agree the weights before anyone scores. Then score each option from one to five, with evidence for every number.

**ON SCREEN:** Decision matrix, animated (Guide 06, section 5B). Weights column first: IBM support certainty 25%; migration effort from current source 20%; HA and DR fit 15%; operational effort 10%; licence position 10%; alignment with IBM tooling and future SaaS 8%; reporting options 7%; skills available now 5%. Then six option columns: "DB2U on ROSA", "DB2 on EC2 + HADR", "Amazon RDS for DB2", "ORACLE on RDS", "ORACLE on EC2", "SQL SERVER on RDS". Cells fill, colour-coded from pale to deep blue.

**NARRATION:** This example is a synthetic organisation that runs Oracle today, has a small database team and a one-hour recovery objective. Support certainty carries a quarter of the weight, migration effort a fifth.

**ON SCREEN:** Weighted bars grow: "ORACLE on RDS 3.73", "ORACLE on EC2 3.69", "DB2U on ROSA 3.46", "DB2 on EC2 3.38", "Amazon RDS for DB2 2.98", "SQL SERVER on RDS 2.49".

**NARRATION:** Oracle on R D S scores three point seven three, Oracle on E C two three point six nine. They lead because the source is Oracle. D B two U follows at three point four six.

**ON SCREEN:** Gate card in red: "Support certainty 1 or 2 = not a candidate until IBM answers in writing". The RDS for DB2 and SQL SERVER on RDS columns dim.

**NARRATION:** The matrix also carries a gate. Any option scoring one or two on support certainty isn't a candidate until IBM answers in writing. Keep it visible, to show what a yes from IBM would change.

**CHALLENGER:** And if our strategy is to leave Oracle?

**ADA:** Then raise the weights for alignment and licence position, and rescore. D B two U or D B two on E C two come first. Record the result in an architecture decision record, with IBM's answers attached.

---

## 8. Tooling gaps and the SaaS question (10:45 to 12:05)

**ON SCREEN:** Tool map: AWS DMS Schema Conversion and AWS DMS, with arrows from ORACLE and SQL SERVER towards DB2 crossed out. A green route below: "Empty Maximo schema on DB2 → configuration → ETL reload → reset MAXSEQUENCE".

**NARRATION:** If you do head for D B two, know the tooling gap. A W S D M S has no Oracle or SQL Server to D B two path. The sound approach is an empty Maximo schema on D B two at the same version, your configuration applied, then the data reloaded table by table, and sequences reset. Don't use D B two's Oracle compatibility mode as a shortcut: IBM doesn't officially support it for Maximo.

**ON SCREEN:** Decision tree, first question highlighted: "Moving to Maximo Application Suite as a Service?" → "Yes: source must be DB2".

**NARRATION:** One question settles everything early. Are you heading for Maximo Application Suite as a Service? A W S guidance says the database must then be supplied in D B two format. Choosing Oracle or SQL Server now only postpones the conversion.

**ON SCREEN:** Cost driver icons, no figures: instance size, standbys, licences under cloud rules, storage performance, backups, rehearsals, people.

**NARRATION:** We don't quote prices. Ask every vendor how standbys and test copies are counted, check Oracle's cloud licensing rules, and confirm what the D B two entitlement covers before anything is sized.

---

## 9. Close and end card (12:05 to 13:15)

**[MARK ON SCREEN]** Mark at the table, tablet raised; slides return full screen after his line.

**ADA:** A multi-zone cluster isn't a multi-zone database, and a blog post isn't a support statement.

**ON SCREEN:** Summary slide with three takeaways: "Same engine, new home: if IBM confirms", "Test the zone, not the pod", "Decide with IBM's answers and real quotes".

**NARRATION:** Same engine, new home is usually the lowest risk, if IBM confirms it. Test the loss of a zone, not just a pod. And decide with IBM's written answers and real quotes. The full guide, with the comparison table, decision tree, matrix and selection checklist, is on the Sky Tecks website. For the Azure view of the same decision, watch the Azure video in this series.

**ON SCREEN:** End card: "Flavio Negri, Director and Chief Architect, SCAITECHS LTD", info@scaitechs.com, UK landline, pointers to Choosing the Maximo Database on Azure and ORACLE to DB2 pitfalls on the channel and website. Disclaimer: "Indicative information only. Examples are synthetic. Support positions change: validate with the IBM SPCR, vendor documentation, your licence terms and your own testing. SCAITECHS LTD accepts no responsibility for errors or for decisions based on this content." AI presenter notice: "Mark is an AI-generated presenter. The voice is synthetic."

**NARRATION:** Thanks for watching. The presenter and voice in this video are AI-generated. Examples are synthetic; always validate with the vendor's documentation and your own testing.

---

## Short (2 to 3 minutes) cut plan

Chapter 1 (Mark's opening line), chapter 2 (three families, PostgreSQL out, S3 is not a database), chapter 4 (the zone trap and the four-hour restore), chapter 5 (the blog-as-support scenario), and the matrix gate from chapter 7 with the closing takeaway "decide with IBM's answers and real quotes". Presenter only in the opening line; end card as in chapter 9.

## Reel (40 to 60 seconds) cut plan

Mark on screen throughout: "On AWS, every Maximo database engine comes in a managed flavour. Is it supported? Ask IBM." Then two fast cards: "Amazon S3 is not a database" and "A multi-zone cluster is not a multi-zone database". Close: "A blog post isn't a support statement." End card with the guide link.
