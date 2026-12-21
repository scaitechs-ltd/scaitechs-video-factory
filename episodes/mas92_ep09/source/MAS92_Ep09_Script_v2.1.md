---
peer_review: "Peer review P3b, 21 Dec 2026 (three independent reviews R1 facts, R2 house style and confidentiality, R3 video quality; see PeerReview_MAS92_Ep09_v1.0.md). Supersedes MAS92_Ep09_Script_v2.0.md (1ixNWaJOVJ9YTSwWf9E6o60TuBxTcijqe). Narration changes are listed in the peer review file; presenter is Mark (Gemini Charon)."
clearance: public
title: MAS92 Ep09 long-video script v2.1
review: narration accuracy and arithmetic. Source is Guide 09 v2.0 (review copy, 20 Dec 2026), sections 2, 4.1, 5.2.1, 5.4.2, 5.4.3, 5.8, 5.9, 6.1, 6.2.6, 8A, 8B, 8C, 9B. Every figure on screen is copied from the guide's synthetic medium estate (Kestrel Rail Maintenance, invented) and re-checked; all figures are illustrative planning values, not IBM sizing figures. No prices. Points still marked "to confirm for your release" in the guide (IBM support for Amazon RDS for DB2 as the Manage database; shared MongoDB across instances) are said as such in narration. Every Ada line also works as voice-over for a presenter-free first release.
---

# Sizing Maximo Application Suite 9.2 on AWS: From Measured Users to Nodes, Database and Storage

**Series:** Moving to Maximo Application Suite 9.2, Episode 9 (remake v2.0)
**Source:** Guide 09 v2.0, "Sizing Maximo Application Suite 9.2 on AWS" (sections 4.1, 5.2.1, 5.4, 5.8, 5.9, 6.1, 6.2, 8A, 8B, 8C, 9B)
**Target length:** 13 min 00 s (hard cap 15 min). Spoken words 1,525 at a slower 125 words a minute, with on-screen holds of 3 to 5 seconds on every worked calculation so viewers can read the arithmetic.
**Voice:** Mark, Gemini Charon (Gemini Flash TTS, free tier), no background noise. Same voice over slides when no presenter is on screen.
**Theme:** IBM Maximo blue. Chapter bar at the bottom of every frame. Calculation panels use a white "worksheet" card with the result in bold blue.
**Presenter:** Mark (AI-generated presenter, labelled as AI on screen; speaker label ADA in this file is read by Mark, J09 tool convention). Challenger avatar asks the questions marked CHALLENGER.
**Presenter slots** are marked [MARK ON SCREEN]. They are rendered with free placeholders until the HeyGen clips are approved (gate G2). If the first release has no presenter, every ADA line is read by the same voice over the slide named under it; the only change is the first ADA line in chapter 1, where the voice-over reads the alternative given there.
**Data:** One synthetic medium estate is followed through the whole video: 600 peak concurrent users, 30% heavy users, DB2 database. All organisations, figures and scenarios are invented. No prices are shown or spoken.

## Pronunciation and text rules for this script

| Write / show | Say | Note |
|---|---|---|
| SCAITECHS | "Sky Tecks" (final S) | Never the first words of the narration. |
| DB2 | "D B two" | Always capitals on screen; never "Db2". |
| ORACLE | "Oracle" | Capitals on screen. |
| SQL SERVER | "sequel server" | Capitals on screen. |
| AWS | "A W S" | |
| ROSA | "Rosa" | Red Hat OpenShift Service on AWS; say the full name once in chapter 4. |
| Amazon RDS | "Amazon R D S" | |
| Amazon EC2 | "Amazon E C two" | |
| Amazon EBS / EFS / S3 | "E B S" / "E F S" / "S three" | |
| gp3 / io2 | "G P three" / "I O two" | |
| IOPS | "eye-ops" | |
| I/O | "I O" | |
| vCPU | "virtual CPUs" | On screen: vCPU. |
| GiB, MiB/s | "gigabytes", "megabytes a second" | On screen keep GiB and MiB/s. |
| m6i.4xlarge | "M six I, four X large" | |
| db.r6i.4xlarge | "R six I, four X large" | Drop "db" when spoken. |
| HADR | "H A D R" | |
| ui, cron, mea | "U I", "cron", "M E A" | Manage server bundle names, lower case on screen. |
| Go-Live | "go live" | Never "go leave". |
| Maximo 7.6.1.2 | "Maximo seven point six point one point two" | Never bare "7.6" in titles or narration. |
| Maximo Application Suite 9.2 | "Maximo Application Suite nine point two" | Never "MAS" in titles or narration. |

## Chapter plan

| # | Chapter (chapter bar label) | Start | Length |
|---|---|---|---|
| 0 | Title and series banner | 0:00 | 0:12 |
| 1 | Why sizing goes wrong | 0:12 | 1:03 |
| 2 | Measure before you size | 1:15 | 1:20 |
| 3 | Sizing each Manage bundle | 2:35 | 1:30 |
| 4 | From pods to worker nodes | 4:05 | 1:45 |
| 5 | Losing a zone, keeping the service | 5:50 | 1:10 |
| 6 | Sizing the DB2 database | 7:00 | 1:50 |
| 7 | Storage thresholds that bite | 8:50 | 1:30 |
| 8 | Non-production and growth | 10:20 | 1:30 |
| 9 | Close and end card | 11:50 | 1:10 |
| | **Total** | | **13:00** |

---

## 0. Title and series banner (0:00 to 0:12)

**ON SCREEN:** House-style title slide. Series banner: "Moving to Maximo Application Suite 9.2". Title: "Sizing Maximo Application Suite 9.2 on AWS". Subtitle: "From measured users to nodes, database and storage". Board in the London room shows the SCAITECHS logo and the topic title.

**NARRATION:** Moving to Maximo Application Suite nine point two. Sizing Maximo Application Suite nine point two on A W S.

---

## 1. Why sizing goes wrong (0:12 to 1:15)

**[MARK ON SCREEN]** Mark standing close to the desk, tablet in hand; camera zooms from full body to close-up; AI presenter label in the corner.

**ADA:** I'm Mark, an AI-generated presenter. Most sizing mistakes are made in the first fortnight. Someone copies the number of named users from a licence report, multiplies it by a rule of thumb, and turns it into a node count before anyone has looked at what the system actually does.

*Voice-over alternative for a presenter-free release (same word count band):* "Most sizing mistakes are made in the first fortnight. Someone copies the number of named users from a licence report, multiplies it by a rule of thumb, and turns it into a node count before anyone has looked at what the system actually does."

**ON SCREEN:** Two outcomes side by side: an oversized cluster with half the nodes greyed out ("twice the size it needs"), and a database gauge pinned in the red under a "Month-end" label ("out of I/O on the first close").

**NARRATION:** The result is either a cluster twice the size it needs to be, or a database that runs out of I/O on the first month-end. Today we follow one synthetic estate from measurement to nodes, database and storage, and we show every multiplication on screen.

**CHALLENGER:** Can't I just use IBM's sizing figures and be done?

**ADA:** Use them, but feed them the right input. IBM's own figures are published for reference only, and they only work if you start from peak concurrent users measured on your own system.

---

## 2. Measure before you size (1:15 to 2:35)

**ON SCREEN:** Sizing flow diagram (Guide 09, figure 2): Measure, Translate, Size the database, Measure again. "Measure" box lights up.

**NARRATION:** A baseline is a set of measurements taken over a defined window. Three rules make it useful. Capture a full business cycle, a month at least, including month-end. Capture at one to fifteen minute intervals, because hourly averages hide the bursts that cause time-outs. And label every peak with its business cause, or you will size the wrong tier.

**ON SCREEN:** Baseline table builds row by row: "Peak concurrent users → ui bundle", "Heavy-application share → users per pod", "Cron instances and overlap → cron bundle", "Integration messages per hour → mea bundle", "Report runs per hour → report bundle", "Database CPU, memory, IOPS, data size → database class and storage", "Attachments and growth → shared storage".

**NARRATION:** Each measurement drives one part of the design. Concurrent users drive the user interface pods. Cron, integration and report activity drive their own bundles. Database CPU, memory and I/O drive the instance class and storage.

**ON SCREEN:** Input card for the synthetic medium estate: "600 peak concurrent users (95th percentile)", "30% heavy users", "Extra bundles: cron 2, mea 2, report 2, standalonejms 1", "DB2 host: 16 vCPU at 55%", "DB2 memory in use: 64 GiB", "Data and indexes: 900 GiB", "Peak 6,000 IOPS / 180 MiB/s". Footer: "Synthetic estate. Illustrative figures."

**NARRATION:** Here is the estate we'll size: six hundred peak concurrent users, thirty per cent of them heavy users in work orders and scheduling, on a D B two database. Every number on this card was measured, not assumed.

---

## 3. Sizing each Manage bundle (2:35 to 4:05)

**ON SCREEN:** Six bundle tiles appear: ui, cron, mea, report, standalonejms, all. The "all" tile carries a label "Development and small test only".

**NARRATION:** Maximo Manage lets you split the work into server bundles: user interface, cron, integration, reports and a stand-alone message server. Size each one from its own measurement, not from one blended number. The all-in-one bundle is for development and small test environments.

**ON SCREEN:** Rule card: "ui pods = round up (standard users ÷ 60 + heavy users ÷ 35) + 10% spare". Footnote: "60 and 35 are mid-points of IBM's published reference ranges of 50 to 75 and 30 to 40 users. Replace with your load-test figures."

**NARRATION:** For the user interface, IBM's performance team publishes reference ranges of fifty to seventy-five users per pod for a standard workload, and thirty to forty for heavy work order or scheduler use. We plan with the mid-points: sixty and thirty-five.

**ON SCREEN:** Worked calculation card, lines appearing one at a time (hold 5 s on the last line):
- Standard users: 600 × 70% = 420; heavy users: 600 × 30% = 180
- 420 ÷ 60 = 7.00 pods
- 180 ÷ 35 = 5.14 pods
- 7.00 + 5.14 = 12.14 → round up to **13**
- Spare: 13 × 10% = 1.3 → round up to **2**
- ui replicas = 13 + 2 = **15**

**NARRATION:** Four hundred and twenty standard users need seven pods. A hundred and eighty heavy users need just over five. Twelve point one four rounds up to thirteen, and ten per cent spare rounds up to two. Fifteen user interface pods.

**CHALLENGER:** Fifteen pods for six hundred users? That sounds like a lot.

**NARRATION:** Heavy users are the reason. Thirty per cent of the users take almost half the pods. Measure that share honestly; it moves the answer more than any other input. Add the other bundles from their own baselines, two cron, two integration, two report and one message server, and the estate runs twenty-two Manage pods.

---

## 4. From pods to worker nodes (4:05 to 5:50)

**ON SCREEN:** Diagram: Red Hat OpenShift Service on AWS (ROSA) with hosted control planes; worker machine pools in three Availability Zones; Manage pods as blue squares.

**NARRATION:** The pods run on Red Hat OpenShift Service on A W S, Rosa for short. Pods are placed on worker nodes by their requests, so we plan each Manage pod at two virtual CPUs and eight gigabytes, close to what it really uses in steady state.

**ON SCREEN:** Worked calculation card (hold 5 s on the result):
- Manage requests: 22 × 2 = 44 vCPU; 22 × 8 = 176 GiB
- Foundation overhead: + 12 vCPU; + 48 GiB (suite core, MongoDB, licensing service, OpenShift platform)
- Total requests: **56 vCPU; 224 GiB**
- Gross capacity = requests ÷ (0.9 allocatable × 0.7 target) = ÷ 0.63
- 56 ÷ 0.63 = 88.89 vCPU; 224 ÷ 0.63 = 355.56 GiB

**NARRATION:** Twenty-two pods ask for forty-four virtual CPUs and a hundred and seventy-six gigabytes. Then add the foundation: the suite core, MongoDB, the licensing service, and the OpenShift platform components that run on workers when the control plane is hosted. That brings us to fifty-six and two hundred and twenty-four. Only about ninety per cent of a node can be allocated, and we plan to run at seventy per cent of that, so we divide by nought point six three.

**ON SCREEN:** Instance family table: "m6i, m7i, m6a, m7a: 1 vCPU : 4 GiB, Manage bundles"; "r6i, r7i: 1 : 8, in-cluster DB2 and MongoDB". Then node calculation:
- Node: m6i.4xlarge = 16 vCPU, 64 GiB
- CPU: 88.89 ÷ 16 = 5.56 → 6 nodes
- Memory: 355.56 ÷ 64 = 5.56 → 6 nodes
- Plus 1 spare = **7 worker nodes**

**NARRATION:** On M six I, four X large nodes, sixteen virtual CPUs and sixty-four gigabytes each, both CPU and memory give five point five six, so six nodes, plus one spare. Seven worker nodes. Notice that CPU and memory agree exactly. That's what happens when the pod ratio, one to four, matches the node family ratio. Mismatch them and you pay for capacity nobody can use.

**CHALLENGER:** Can I let the autoscaler deal with peaks instead?

**ADA:** Not for user interface pods. Manage sessions are stateful, and scaling in disconnects users. Treat replicas as a planned setting, and use node autoscaling only to give room for planned changes and failures.

---

## 5. Losing a zone, keeping the service (5:50 to 7:00)

**[MARK ON SCREEN]** Mark seated at the meeting table; board with logo and topic title in focus behind him.

**ADA:** One spare node protects you from losing one node. It doesn't protect you from losing an Availability Zone. That needs a second check.

**ON SCREEN:** Three zone columns with nodes: Zone A 3, Zone B 2, Zone C 2. Zone A turns grey and crosses out. Calculation card:
- Nodes left: 4 × (16 vCPU, 64 GiB) = 64 vCPU, 256 GiB
- Need: requests ÷ 0.9 = 56 ÷ 0.9 = 62.2 vCPU; 224 ÷ 0.9 = 248.9 GiB
- Result: **pass, narrowly** (1.8 vCPU and 7.1 GiB to spare)

**NARRATION:** Spread the seven nodes three, two and two. Remove the biggest zone. Four nodes remain: sixty-four virtual CPUs and two hundred and fifty-six gigabytes. A zone failure is a short, accepted period of high load, so we drop the seventy per cent target and only divide by nought point nine. We need sixty-two point two and two hundred and forty-eight point nine. It passes, by less than two virtual CPUs.

**ON SCREEN:** Scenario card: "A transport operator: OpenShift upgrade stalls at 80%. Three nodes, one per zone, planned at 92% of requests." Footer: "Synthetic scenario."

**NARRATION:** In one synthetic example, a team ran exactly three nodes at ninety-two per cent of requests. During an OpenShift upgrade the first node drained, the new node arrived in the wrong zone, pods stayed pending, and the maintenance window ran out. The fix was two nodes per zone, planned at seventy per cent.

---

## 6. Sizing the DB2 database (7:00 to 8:50)

**ON SCREEN:** Method card: "CPU = vCPU × 95th-percentile use × 1.2 safety × growth", "Memory = memory in use × 1.2 ÷ 0.7", "Storage = data × growth × 1.3", "Growth: 10% a year for 3 years = 1.1³ = 1.331".

**NARRATION:** The database method is the same for every engine. Measured use, times a safety factor of one point two, times growth. We assume ten per cent growth a year for three years: one point three three one.

**ON SCREEN:** Worked calculation card (hold 5 s):
- vCPU: 16 × 0.55 = 8.80 → × 1.2 = 10.56 → × 1.331 = **14.06 vCPU**
- Memory: 64 × 1.2 = 76.8 → ÷ 0.7 = **109.7 GiB**
- Class: db.r6i.4xlarge = 16 vCPU, 128 GiB → covers both
- Storage: 900 × 1.331 = 1,197.9 → × 1.3 = **1,558 GiB**
- IOPS: 6,000 × 1.3 × 1.331 = **10,382**; throughput 180 → **312 MiB/s**

**NARRATION:** Sixteen virtual CPUs at fifty-five per cent is eight point eight busy. With safety and growth, fourteen. Memory in use of sixty-four gigabytes becomes a hundred and nine point seven once we leave thirty per cent for the operating system and agents. R six I, four X large covers both. Storage grows to fifteen hundred and fifty-eight gigabytes, and peak I/O to about ten thousand four hundred eye-ops.

**CHALLENGER:** So that's the database done?

**ON SCREEN:** Warning card, red border: "Amazon RDS for DB2 Standard Edition: largest db.r6i class is 4xlarge." Below: "Options when growth arrives: db.r7i (Standard, up to 8xlarge) or Advanced Edition (licence change)."

**NARRATION:** Not quite. On Amazon R D S for D B two Standard Edition, four X large is the largest R six I class on offer. This estate lands exactly on the ceiling. Any further growth means a newer class or a different edition, and that's a licence conversation. Find it at sizing time, not at the first capacity alarm. And note that IBM's support for Amazon R D S for D B two as the Manage database is still to be confirmed in writing for your release.

---

## 7. Storage thresholds that bite (8:50 to 10:20)

**ON SCREEN:** Step chart: Amazon RDS for DB2 gp3 baseline. Below 400 GiB: 3,000 IOPS / 125 MiB/s. At 400 GiB and above: 12,000 IOPS / 500 MiB/s. A marker at 350 GiB sits on the low step.

**NARRATION:** Storage on A W S has thresholds, and they differ by engine. On Amazon R D S for D B two, G P three gives three thousand eye-ops below four hundred gigabytes, and twelve thousand from four hundred upwards.

**ON SCREEN:** Scenario card: "A housing maintenance organisation: 310 GiB database, 350 GiB allocated. First month-end: screens take 20 to 30 seconds. Volume flat at 3,000 IOPS." Fix line: "450 GiB allocated → 12,000 IOPS baseline. Sizing re-based on the 95th percentile of the peak window." Footer: "Synthetic scenario."

**NARRATION:** In a synthetic example, a team allocated three hundred and fifty gigabytes to keep a margin. On the first month-end, cron and close reports ran together and screens took half a minute. The volume sat flat at three thousand eye-ops. Moving to four hundred and fifty fixed it. Size I/O to the peak window, and know the threshold for your engine.

**ON SCREEN:** Instance limit table: "r6i.2xlarge: EBS baseline 312.5 MB/s, 12,000 IOPS"; "r6i.4xlarge: 625 MB/s, 20,000 IOPS". Tick: "Medium estate needs 312 MiB/s, 10,382 IOPS → covered by r6i.4xlarge".

**NARRATION:** There's a second ceiling: the instance itself. Every class has its own storage bandwidth limit, and small classes only reach their maximum in short bursts. Size month-end against the baseline figure. Our estate needs about three hundred and twelve megabytes a second, comfortably inside the four X large baseline.

**ON SCREEN:** Shared storage card: "Attachments 800 GiB + 15 GiB × 36 months = 1,340 GiB → Amazon EFS, Regional, Elastic throughput". Warning line: "Never put database data or active logs on EFS."

**NARRATION:** For attachments, use Amazon E F S with elastic throughput and a regional file system. Bursting mode can run out of credits during a bulk load. And never put database files on E F S.

---

## 8. Non-production and growth (10:20 to 11:50)

**[MARK ON SCREEN]** Mark at the table, tablet raised; slides return full screen after his first line.

**ADA:** Non-production is often a third to a half of the bill, because it gets copied from production. Size each environment for its purpose instead.

**ON SCREEN:** Calculation card for development, test and user acceptance on one shared non-production cluster:
- Manage: 3 + 8 + 14 = 25 vCPU; 12 + 32 + 56 = 100 GiB
- Foundation (three instances plus platform): 22 vCPU; 88 GiB
- Total 47 vCPU; 188 GiB → ÷ 0.63 = 74.6; 298.4 → 5 nodes + 1 spare = **6 nodes**
- Sharing MongoDB and licensing (to confirm for your release): **5 nodes**

**NARRATION:** Development, test and user acceptance together come to six nodes, against seven in production. Sharing one MongoDB and one licensing service across the three, if IBM's support statement allows it, brings that to five. Scaling the pools down outside working hours cuts node hours by about seventy per cent.

**ON SCREEN:** Growth card (year three):
- Users: 600 × 1.08³ = **756**
- ui pods: 529.2 ÷ 60 + 226.8 ÷ 35 = 8.82 + 6.48 = 15.30 → 16, + 2 spare = 18
- Manage pods: 18 + 7 = 25 → requests 62 vCPU, 248 GiB
- Gross: 98.4 vCPU → 98.4 ÷ 16 = 6.15 → 7 + 1 spare = **8 nodes**

**NARRATION:** Now growth. At eight per cent more users a year, six hundred becomes seven hundred and fifty-six in year three. Rerun the same steps and the cluster needs an eighth node.

**CHALLENGER:** Then why not build eight nodes now, to be safe?

**NARRATION:** Because adding a node takes minutes, and changing a database class means a failover. Grow what is hard to change; measure what is easy to change. Size the database for three years, size the cluster for today plus margin, and write down the year each component reaches its limit. Apply each headroom layer once: utilisation target, spare node, safety factor and growth. Stack them twice and the cluster ends up thirty to fifty per cent too big.

---

## 9. Close and end card (11:50 to 13:00)

**ON SCREEN:** Summary slide with three takeaways: "Measure concurrency, not licences", "Do the arithmetic per bundle, per node, per zone", "Record every ceiling and the year you'll hit it". Small summary table: "7 × m6i.4xlarge", "db.r6i.4xlarge, 1,558 GiB gp3, Multi-AZ", "EFS Regional, Elastic". Footer: "Synthetic estate. Illustrative figures."

**NARRATION:** Measure concurrency, not licences. Do the arithmetic per bundle, per node and per zone. And record every ceiling with the year you expect to reach it. The full guide, with three estates sized end to end and the arithmetic for each, is on the Sky Tecks website. Rerun every step there with your own measurements. Next in the series: pre-migration discovery, before you move to Maximo Application Suite nine point two.

**ON SCREEN:** End card: "Flavio Negri, Director and Chief Architect, SCAITECHS LTD", info@scaitechs.com, UK landline, pointers to Sizing Maximo Application Suite 9.2 on Azure and Pre-Migration Discovery on the channel and website. Disclaimer: "Indicative information only. Examples and figures are synthetic and are not IBM sizing figures. Validate with vendor documentation, your licence terms and your own load testing. SCAITECHS LTD accepts no responsibility for errors or for decisions based on this content." AI presenter notice: "Mark is an AI-generated presenter. The voice is synthetic."

**NARRATION:** Thanks for watching. The presenter and voice in this video are AI-generated. Examples and figures are synthetic; always validate with the vendor's documentation and your own load testing.

---

## Short (2 to 3 minutes) cut plan

Chapter 1 opening line (first 20 s), chapter 3 worked ui calculation (600 users to 15 replicas), chapter 5 zone-loss check with the pass-narrowly result, chapter 7 storage threshold scenario (350 GiB month-end cliff), and the three takeaways from chapter 9. Presenter only in the opening line. Keep every calculation card on screen for at least 4 s.

## Reel (40 to 60 seconds) cut plan

Mark on screen throughout: "Most sizing mistakes are made in the first fortnight." Then the storage threshold in two lines with the step chart ("Below 400 gigabytes, three thousand eye-ops. Above, twelve thousand."), then "Measure concurrency, not licences." End card with the guide link.

## Word count (spoken)

1,525 spoken words, counted by script over all NARRATION, ADA and CHALLENGER lines in chapters 0 to 9 (the chapter 1 voice-over alternative is excluded; it replaces an ADA line and is five words shorter). Per chapter: 0: 21, 1: 136, 2: 132, 3: 187, 4: 232, 5: 144, 6: 197, 7: 184, 8: 191, 9: 101. At 125 words a minute plus calculation holds this fits 13 min 00 s. Challenger questions: 5.
