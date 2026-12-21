---
peer_review: "Peer review P3b, 21 Dec 2026 (three independent reviews R1 facts, R2 house style and confidentiality, R3 video quality; see PeerReview_MAS92_Ep00_v1.0.md). Supersedes MAS92_Ep00_Script_v2.0.md (1StCmoFuqtepcb-lyAnvJtPOSNoYI-3m6). Narration changes are listed in the peer review file; presenter is Mark (Gemini Charon)."
clearance: public
title: MAS92 Ep00 series overview script v2.1
review: narration accuracy and consistency with the ten episode titles. One takeaway per episode, drawn from the v2.0 guides (Guide 01 v2.2, Guides 03 to 09 v2.0, Guide 10 v3.1) and, for Episode 2, from the BIRT guide (latest v1.5). Points still marked "to confirm" in the guides (IBM support for managed database services) are said as "confirm in writing". Every Ada line also works as voice-over for a presenter-free first release.
---

# Moving to Maximo Application Suite 9.2: The Series in Under 4 Minutes

**Series:** Moving to Maximo Application Suite 9.2, Episode 0 (series overview, remake v2.0)
**Source:** Episodes 1 to 10 and their guides on the SCAITECHS website.
**Target length:** 3 min 45 s (range 3 min 30 s to 4 min). Spoken words 500 at about 140 words a minute, plus short card transitions.
**Voice:** Mark, Gemini Charon (Gemini Flash TTS, free tier), no background noise. Same voice over slides when no presenter is on screen.
**Theme:** IBM Maximo blue. Chapter bar at the bottom of every frame shows the title of the episode being described (no episode numbers).
**Presenter:** Mark (AI-generated presenter, labelled as AI on screen; speaker label ADA in this file is read by Mark, J09 tool convention). Challenger avatar asks the question marked CHALLENGER.
**Presenter slots** are marked [MARK ON SCREEN]. They are rendered with free placeholders until the HeyGen clips are approved (gate G2). If the first release has no presenter, every ADA line is read by the same voice over the slide named under it; the only change is the first ADA line in chapter 0B, where the voice-over reads the alternative given there.
**Visual pattern for chapters 1 to 10:** each episode gets one card: episode number, title, the episode's thumbnail on the left, and its one key takeaway in a highlighted box on the right. A route bar across the top ("Maximo 7.6.1.2 on ORACLE → Maximo 7.6.1.2 on DB2 → Maximo Application Suite 9.2 on DB2") lights up the stage each episode belongs to.

## Pronunciation and text rules for this script

| Write / show | Say | Note |
|---|---|---|
| SCAITECHS | "Sky Tecks" (final S) | Never the first words of the narration. |
| DB2 | "D B two" | Always capitals on screen; never "Db2". |
| ORACLE | "Oracle" | Capitals on screen. |
| SQL SERVER | "sequel server" | Capitals on screen. |
| SQL | "sequel" | |
| BIRT | "burt" | |
| Cognos | "COG-noss" | |
| AWS | "A W S" | |
| OpenShift | "open shift" | |
| Go-Live | "go live" | Never "go leave". |
| Maximo 7.6.1.2 | "Maximo seven point six point one point two" | Never bare "7.6" in titles or narration. |
| Maximo Application Suite 9.2 | "Maximo Application Suite nine point two" | Never "MAS" in titles or narration. |

## Chapter plan

| # | Chapter (chapter bar label) | Start | Length |
|---|---|---|---|
| 0 | Title and series banner | 0:00 | 0:08 |
| 0B | Why this series | 0:08 | 0:20 |
| 1 | Moving Maximo 7.6.1.2 from ORACLE to DB2 | 0:28 | 0:19 |
| 2 | BIRT and Cognos reports to DB2 | 0:47 | 0:16 |
| 3 | Maximo Application Suite 9.2 on OpenShift with DB2 | 1:03 | 0:18 |
| 4 | OpenShift, Azure and DB2 for Maximo teams | 1:21 | 0:17 |
| 5 | Choosing the Maximo database on Azure | 1:38 | 0:19 |
| 6 | Choosing the Maximo database on AWS | 1:57 | 0:18 |
| 7 | Choosing the right platform | 2:15 | 0:16 |
| 8 | Sizing on Azure | 2:31 | 0:15 |
| 9 | Sizing on AWS | 2:46 | 0:17 |
| 10 | Pre-migration discovery | 3:03 | 0:17 |
| 11 | Close and end card | 3:20 | 0:25 |
| | **Total** | | **3:45** |

---

## 0. Title and series banner (0:00 to 0:08)

**ON SCREEN:** House-style title slide. Series banner: "Moving to Maximo Application Suite 9.2". Title: "The Series in Under 4 Minutes". Board in the London room shows the SCAITECHS logo and the series title.

**NARRATION:** Moving to Maximo Application Suite nine point two. The whole series, in under four minutes.

---

## 0B. Why this series (0:08 to 0:28)

**[MARK ON SCREEN]** Mark standing close to the desk, tablet in hand; camera zooms from full body to close-up; AI presenter label in the corner.

**ADA:** I'm Mark, an AI-generated presenter. Ten episodes, one route: from Maximo seven point six point one point two on Oracle, to Maximo Application Suite nine point two on D B two, in the cloud. Here is the one thing to remember from each.

*Voice-over alternative for a presenter-free release:* "Ten episodes, one route: from Maximo seven point six point one point two on Oracle, to Maximo Application Suite nine point two on D B two, in the cloud. Here is the one thing to remember from each."

**ON SCREEN:** Route bar animates left to right; ten episode thumbnails drop into place beneath it.

---

## 1. Moving Maximo 7.6.1.2 from ORACLE to DB2 (0:28 to 0:47)

**ON SCREEN:** Episode card. Takeaway box: "Same version first. Find the SQL stored as data." Route bar: second stage lit.

**NARRATION:** Moving Maximo seven point six point one point two from Oracle to D B two. Change the database first, on the same release. What breaks go-live isn't the data copy; it's the Oracle SQL stored as data in queries, conditions and scripts.

---

## 2. BIRT and Cognos reports to DB2 (0:47 to 1:03)

**ON SCREEN:** Episode card. Takeaway box: "Scan every report. Compare totals, not just layouts."

**NARRATION:** BIRT and Cognos reports to D B two. Every report data set is Oracle SQL in disguise. Scan every design, rewrite what needs it, and compare report totals between the old and new systems.

---

## 3. Maximo Application Suite 9.2 on OpenShift with DB2 (1:03 to 1:21)

**ON SCREEN:** Episode card. Takeaway box: "Operators run the platform. Design DB2 storage, HADR and backup on day one." Route bar: last stage lit.

**NARRATION:** Maximo Application Suite nine point two on OpenShift with D B two. Operators now run the platform. Design D B two storage, high availability and backups on day one, not after the first incident.

---

## 4. OpenShift, Azure and DB2 for Maximo teams (1:21 to 1:38)

**ON SCREEN:** Episode card. Takeaway box: "Same jobs, new tools. Never edit inside a pod."

**NARRATION:** OpenShift, Azure and D B two for Maximo teams. The jobs stay the same; the tools change. Restarting a server becomes rolling a deployment, adding capacity becomes raising a replica count, and you never edit files inside a pod.

---

## 5. Choosing the Maximo database on Azure (1:38 to 1:57)

**ON SCREEN:** Episode card. Takeaway box: "DB2, ORACLE or SQL SERVER. The upgrade can't change engines. Managed services: confirm with IBM in writing."

**NARRATION:** Choosing the Maximo database on Azure. Manage supports D B two, Oracle and sequel server, and the upgrade itself can't change engines. For any managed database service, get IBM's support in writing.

---

## 6. Choosing the Maximo database on AWS (1:57 to 2:15)

**ON SCREEN:** Episode card. Takeaway box: "Same engine, new home is the lowest-risk path. AWS tools don't convert ORACLE to DB2."

**NARRATION:** Choosing the Maximo database on A W S. Same engine, new home, is usually the lowest-risk path; a move to D B two is a conversion project of its own. And A W S migration tools won't convert Oracle or sequel server to D B two for you.

---

## 7. Choosing the right platform (2:15 to 2:31)

**ON SCREEN:** Episode card. Takeaway box: "Two decisions, not one: the database engine and where OpenShift runs."

**NARRATION:** Choosing the right platform. There are two decisions, not one: the database engine, and where OpenShift runs. Each has its own costs and risks, so score them separately, then combine.

---

## 8. Sizing on Azure (2:31 to 2:46)

**ON SCREEN:** Episode card. Takeaway box: "Measure concurrency, not licences."

**NARRATION:** Sizing on Azure. Measure peak concurrent users on your own system, over a full business cycle, not named licences. Then size each server bundle from its own baseline, never from one blended number.

---

## 9. Sizing on AWS (2:46 to 3:03)

**ON SCREEN:** Episode card. Takeaway box: "Do the arithmetic per bundle, node and zone. Record every ceiling."

**NARRATION:** Sizing on A W S. Do the arithmetic per bundle, per node and per zone, and record every ceiling, such as a database edition limit, with the year you'll reach it.

---

## 10. Pre-migration discovery (3:03 to 3:20)

**ON SCREEN:** Episode card. Takeaway box: "Evidence before design: a read-only inventory of the source."

**NARRATION:** Pre-migration discovery. Before any design decision, run a read-only inventory of the source system: customisations, stored SQL, integrations, reports and data volumes. Evidence first, so the plan rests on facts, not memories.

**CHALLENGER:** Ten episodes is a lot. Where should I start?

---

## 11. Close and end card (3:20 to 3:45)

**[MARK ON SCREEN]** Mark at the meeting table; board with logo and series title in focus behind him.

**ADA:** Start with discovery, then follow the route in order. Watch the full series, and read the guides on the Sky Tecks website; each one has the detail, the checklists and the worked examples behind these takeaways.

**ON SCREEN:** End card: "Flavio Negri, Director and Chief Architect, SCAITECHS LTD", info@scaitechs.com, UK landline, playlist link to Episodes 1 to 10 and the guides page on the website. Disclaimer: "Indicative information only. Examples are synthetic. Validate with vendor documentation and your own testing. SCAITECHS LTD accepts no responsibility for errors or for decisions based on this content." AI presenter notice: "Mark is an AI-generated presenter. The voice is synthetic."

**NARRATION:** Thanks for watching. The presenter and voice in this video are AI-generated. Always validate with the vendor's documentation and your own testing.

---

## Reel (40 to 60 seconds) cut plan

Mark on screen throughout: "Ten episodes, one route: from Maximo seven point six point one point two on Oracle, to Maximo Application Suite nine point two on D B two." Then a fast montage of the ten episode cards (about 3 s each), each showing only its takeaway box, with music bed and no narration; then Mark: "Watch the full series, and read the guides on the Sky Tecks website." End card with the playlist and guides link.

## Word count (spoken)

480 spoken words in v2.1 (v2.0 had 500; the ten spoken 'Episode one' to 'Episode ten' lead-ins, two words each, were removed under the no-episode-numbers rule). At about 140 words a minute this is about 3 min 26 s of speech; the v3.1 scene plan estimates 3:32 at 145 words a minute plus holds.
