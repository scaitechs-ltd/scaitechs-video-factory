---
clearance: public
title: Workflow Design and Optimisation in MRI Concept, long-video script v1.1
review: narration accuracy. Product statements limited to public material (FSI Concept Evolution product sheet, MRI Software rename announcement, G-Cloud listing). Screen names, data structures and database engine are not stated; anything release-specific is flagged on screen as "to confirm for your release". All scenarios synthetic.
version: v1.1
supersedes: NT08_Workflow_Design_MRI_Concept_Script_v1.0.md | 1qvQoea21TSLaXSkhrmOtvaQ1x5ckeG4_
date: 2026-12-21
changes_p2: "spoken episode number removed (Episode two) - house rule, no episode numbers in public content | series banner and end-card pointers: episode numbers removed | end card: MRI non-affiliation line added"
---

# Workflow Design and Optimisation in MRI Concept

**Series:** Workflows and Automation
**Source:** Article "Workflow Design and Optimisation in MRI Concept" v1.0 (sections 1 to 13)
**Target length:** 12 min 40 s (hard cap 14 min 30 s). Narration about 1,500 words at about 120 words a minute, with visual pauses.
**Voice:** Antonia, calm British female, no background noise. Same voice over slides when no presenter is on screen.
**Theme:** SCAITECHS house theme with MRI Evolution teal accents. Chapter bar at the bottom of every frame.
**Presenter:** Ada (AI-generated presenter, labelled as AI on screen). Challenger avatar asks the questions marked CHALLENGER.
**Presenter slots** are marked [ADA ON SCREEN]. They are rendered with free placeholders until the HeyGen clips are approved (gate G2).

## Pronunciation and text rules for this script

| Write / show | Say | Note |
|---|---|---|
| SCAITECHS | "Sky Tecks" (final S) | Never the first words of the narration. |
| MRI Concept | "M R I Concept" | Always in full. |
| MRI Evolution | "M R I Evolution" | Always in full. |
| FSI | "F S I" | |
| SLA | "S L A"; plural "S L As" | |
| KPI | "K P I" | |
| PPM | "P P M" | |
| P1, P2, P3 | "priority one", "priority two", "priority three" | |
| CAFM | "C A F M" | |
| XML | "X M L" | |
| SQL | "sequel" | |
| SQL SERVER | "sequel server" | Capitals on screen. |

## Chapter plan

| # | Chapter (chapter bar label) | Start | Length |
|---|---|---|---|
| 0 | Title and series banner | 0:00 | 0:12 |
| 1 | What we know, and what we don't | 0:12 | 1:20 |
| 2 | Five layers of CAFM workflow | 1:32 | 1:25 |
| 3 | The SLA matrix is a contract | 2:57 | 1:50 |
| 4 | Worked example: quote authorisation | 4:47 | 2:05 |
| 5 | Notifications, portals and suppliers | 6:52 | 1:25 |
| 6 | Planned maintenance leaks | 8:17 | 1:00 |
| 7 | Measure where time goes | 9:17 | 1:40 |
| 8 | Checklist | 10:57 | 1:05 |
| 9 | Close and end card | 12:02 | 0:38 |
| | **Total** | | **12:40** |

---

## 0. Title and series banner (0:00 to 0:12)

**ON SCREEN:** House-style title slide. Series banner: "Workflows and Automation". Title: "Workflow Design and Optimisation in MRI Concept". Board in the London room shows the SCAITECHS logo and the topic title.

**NARRATION:** Workflows and Automation. Today: designing and optimising workflow in M R I Concept.

---

## 1. What we know, and what we don't (0:12 to 1:32)

**[ADA ON SCREEN]** Ada standing close to her desk, tablet in hand; camera zooms from full body to close-up; AI presenter label in the corner.

**ADA:** I'm Ada, an AI-generated presenter. Many facilities teams still call their system "Concept". Today we'll look at how to design workflow in that product family so it runs a service, not just a database.

**ON SCREEN:** Timeline: "FSI Concept Evolution" → "August 2021: MRI Software acquires FSI" → "June 2022: Concept Evolution becomes MRI Evolution".

**NARRATION:** The Concept family was developed by F S I. Its main product, Concept Evolution, came with Workflow Pro for automation, and self-service portals called Concept Reach and Concept Connect. M R I Software acquired F S I in twenty twenty-one, and Concept Evolution is now known as M R I Evolution.

**ON SCREEN:** Two columns: "Public" (helpdesk, business rules, SLA matrix, escalations, authorisation, permits, PPM planner, portals, mobile, XML export, web services) and "To confirm for your release" (screens, branching, audit tables, database).

**NARRATION:** We'll be honest about the limits. Public material describes the capabilities: helpdesk, business rules, an S L A matrix with escalations, task authorisation, permits, a P P M planner, portals, mobile apps, and configuration without programming. It doesn't publish screen names, table structures or the database. So anything release-specific is flagged on screen. The design principles work whatever your screens are called.

**CHALLENGER:** Then how can we optimise something we can't see inside?

**ADA:** By measuring what it does, not how it's built. You'll see how in chapter seven. First, let's get the design right, because a clean design is far easier to measure than a tangled one.

---

## 2. Five layers of CAFM workflow (1:32 to 2:57)

**ON SCREEN:** Five stacked layers build from the bottom: Classification, Commitment, Routing, Control, Communication.

**NARRATION:** In a C A F M system, the helpdesk is the centre of gravity. A request arrives, gets classified, gets a priority and an S L A, goes to a resource or a supplier, and is attended, completed, verified and invoiced. Think of it as five layers. Classification: what is it, and how urgent? Commitment: by when? Routing: who does it? Control: who must authorise? And communication: who must be told?

**ON SCREEN:** Three red arrows crossing layers: "Priority used for routing", "SLA used as approval timer", "Email used as control".

**NARRATION:** Most problems come from mixing the layers. Priorities used to drive routing. S L As used as approval timers. Emails used as a control. Get each layer right on its own, and the whole thing becomes easy to change.

**NARRATION:** And it starts with classification. If "other" is your biggest problem type, every rule downstream becomes an exception. Keep it below five per cent, and review the list every quarter with the helpdesk team, who see the misclassified calls first.

---

## 3. The SLA matrix is a contract (2:57 to 4:47)

**ON SCREEN:** Synthetic SLA matrix: priorities P1 to P4 and PPM; columns Response, Attendance, Fix, Calendar.

**NARRATION:** Public material describes an advanced S L A matrix with user-definable K P Is and real-time escalations. However your release presents it, the design is the same. Every target must trace to a contract clause or an internal commitment. If nobody can say where a two-hour response came from, nobody will respect it.

**NARRATION:** Measure response, attendance and fix separately, if the contract does. And use the right calendar. Working-hours calendars for lower priorities, with bank holidays maintained.

**ON SCREEN:** Escalation ladder: 50 per cent, helpdesk supervisor; 75 per cent, supplier; 100 per cent, contract manager; 150 per cent, service manager. Each rung shows a role and an action.

**NARRATION:** Then design the escalation ladder. Every rung names a role and an action, not just a mailbox. An escalation that emails a shared inbox isn't an escalation.

**ON SCREEN:** Synthetic scenario card: "A leisure centre group: 18% reported breaches. Contract measure: about 6%."

**NARRATION:** In a synthetic leisure centre group, one round-the-clock calendar was used for every priority. Pool plant faults logged on a Friday evening breached on Saturday, though the contract measured them in working hours. Separate calendars cut reported breaches from eighteen per cent to about six, and exposed the real bottleneck: specialist parts.

**CHALLENGER:** What about pausing the clock when we can't get access?

**NARRATION:** Agree pause reasons and how they're evidenced before the first monthly report, not after the first dispute. Check how your release supports pauses.

---

## 4. Worked example: quote authorisation (4:47 to 6:52)

**ON SCREEN:** Ten-step status journey animates: Logged, Assigned, Accepted, Awaiting quote, Awaiting authorisation, Authorised, Attended, Completed, Verified, Closed. Footnote: "Status names illustrative; confirm for your release."

**NARRATION:** Here's a synthetic office portfolio. Jobs above one thousand five hundred need a quote, authorised by the site manager. Above seven thousand five hundred, the regional manager too. Requesters are told when the job is assigned, attended and completed.

**ON SCREEN:** Rules table, seven rows, each one line: route fabric, route specialist, quote needed, first authorisation, second authorisation, requester update, verification sample.

**NARRATION:** Write each rule as one line of business logic with one owner. Route by trade and area. Quote above a threshold. Authorise by role. Update the requester three times. And keep the thresholds in data, so a change is a data change, not a redesign.

**ON SCREEN:** Side-by-side. Left, red: "Workflow per site, approval above 500, eight emails per job, helpdesk updates for suppliers". Right, teal: "One rule, approval above 1,500, three updates, suppliers update on portal or mobile".

**NARRATION:** Compare that with a typical first draft. A separate workflow per site. Authorisation on every job above five hundred. Eight emails per job. And the helpdesk phoning suppliers to update statuses on their behalf.

**CHALLENGER:** Isn't authorising more jobs safer?

**ADA:** Only if someone adds value at each step. Authorisation costs time on every job. Keep it for spend, safety and compliance, and use a verification sample for the rest.

**ON SCREEN:** Synthetic scenario card: "A logistics park operator: 31 hours waiting for authorisation, cut to 6."

**NARRATION:** In a synthetic logistics park, every job above two hundred and fifty went to the park manager. Jobs waited longer for authorisation than for the repair. Raising the threshold, using the warehouse supervisor as first approver, and sampling lower-value work cut requests by about three quarters.

---

## 5. Notifications, portals and suppliers (6:52 to 8:17)

**[ADA ON SCREEN]** Ada seated at the meeting table; board with logo and topic title in focus behind her.

**ADA:** Two tests keep notifications useful. The "so what" test: for every message, name the action the recipient takes. And the one-source test: the email and the portal must say the same thing at the same time.

**ON SCREEN:** Notification table: keep, optional, remove, with ticks and crosses.

**NARRATION:** Keep the job reference for the requester, the attendance booking, and the completion. Keep the S L A warning for the supplier and the breach for the contract manager. Remove copies of every note, and replace daily lists with a dashboard.

**ON SCREEN:** Synthetic scenario card: "A commercial office landlord: tenants received up to ten emails per job."

**NARRATION:** In a synthetic office landlord, tenants got up to ten emails per job, and started phoning the helpdesk instead of using the portal. Cutting to three meaningful messages brought them back to the portal.

**NARRATION:** And design for suppliers as well as the helpdesk. When suppliers accept, attend and complete on the portal or mobile, the response clock is honest and the phone stops ringing. Agree with each supplier which statuses they may set, and which remain with the helpdesk, so two parties never change the same step.

---

## 6. Planned maintenance leaks (8:17 to 9:17)

**ON SCREEN:** PPM journey: Schedule, Plan, Issue, Complete, Exception, Report. A drop of water leaks from between "Complete" and a reactive job icon.

**NARRATION:** Planned maintenance is a workflow too, and it's where compliance is won or lost. The leak is usually between a P P M visit and the defect it finds. If the defect is noted in free text, it never gets a priority or an S L A. Make the follow-on job a rule, not a habit. Give missed tasks their own status and reason, and attach certificates to the task and the asset.

**CHALLENGER:** And permits to work? Where do they fit?

**NARRATION:** Treat a permit as a gate, not a document. For high-risk categories, such as hot works, confined spaces or work at height, the job shouldn't move to in progress without a valid permit reference. If your release can't enforce that directly, use a mandatory field and a daily exception report.

---

## 7. Measure where time goes (9:17 to 10:57)

**ON SCREEN:** Dashboard first, then an illustrative extract: job fact, status history, authorisation fact. Caption: "Your reporting extract, not the product schema."

**NARRATION:** Start with the S L A and K P I dashboards your release provides. For deeper analysis, build a simple reporting extract: one row per job, one row per status change, one row per authorisation. Because the product schema isn't public, design the extract yourself and keep it stable.

**ON SCREEN:** Time-in-status query using a window function; result bars with "Awaiting authorisation" and "Assigned" longest.

**NARRATION:** Then ask three questions. Where does time go, status by status? Which approvers take longest? And how does each supplier perform against attendance and fix? A single window function over the status history answers the first one.

**ON SCREEN:** Findings table: long "Assigned" → supplier acceptance; long "Awaiting authorisation" → threshold or deputy; Monday breaches → calendar.

**ON SCREEN:** Second query: authorisation delay by approver role and level, with a column for requests still open.

**NARRATION:** For approvals, group the delay by approver role and level, and count the requests that are still open. A role with a long average and a long open list usually needs a lower first threshold or a deputy.

**NARRATION:** Long time in assigned usually means suppliers aren't accepting. Long time awaiting authorisation means the threshold or the approver is wrong. Breaches clustered on Mondays point to calendars.

**CHALLENGER:** Changes are so easy to make. How do we stop people breaking things?

**ADA:** Treat configuration like code. Log every change, test it with a fixed set of synthetic jobs, and export the workflow before and after. The workflow module can export to X M L, so keep those exports as evidence. Where your hosting gives you a test environment, use it, and plan integration tests carefully, because the public listing says there's no A P I sandbox.

---

## 8. Checklist (10:57 to 12:02)

**ON SCREEN:** Checklist ticks one by one; chapter bar shows "Checklist".

**ADA:** Let's bring it together. Here's the checklist for a review.

**NARRATION:** Clear problem types, with "other" below five per cent. Every S L A traced to a contract. Response, attendance and fix measured separately. The right calendars. Routing driven by data. Authorisation thresholds justified by risk, assigned to roles with deputies. Permits as gates. Every notification passes the "so what" test. Suppliers working on portal or mobile. Time in status measured monthly. And every configuration change logged, tested and exported.

---

## 9. Close and end card (12:02 to 12:40)

**ON SCREEN:** Summary slide with three takeaways: "Keep the five layers clean", "Thresholds and roles in data", "Measure time in status".

**NARRATION:** Keep the five layers clean. Thresholds and roles in data. Measure time in status. The full article, with the S L A matrix, the rules table and the queries, is on the Sky Tecks website. Next in this track: migrating workflows from Maximo seven to M R I Evolution.

**ON SCREEN:** End card: "Flavio Negri, Director and Chief Architect, SCAITECHS LTD", info@scaitechs.com, UK landline, pointers to the Workflow Design and Optimisation in Maximo and Maximo Application Suite 9 video and the Migrating Workflows From IBM Maximo 7 to MRI Evolution video. Disclaimer: "Indicative information only. Examples are synthetic. Product facts from public material; confirm details for your release. Validate with vendor documentation and your own testing. SCAITECHS LTD is not affiliated with MRI Software and accepts no responsibility for errors or for decisions based on this content." AI presenter notice: "Ada is an AI-generated presenter. The voice is synthetic."

**NARRATION:** Thanks for watching. The presenter and voice in this video are AI-generated. Examples are synthetic; always validate with the vendor's documentation and your own testing.

---

## Short (2 to 3 minutes) cut plan

Chapters 1 (first 20 s), 2 (five layers and the three red arrows), 4 (side-by-side and the logistics park example) and the three takeaways from chapter 9. Presenter only in the opening line.

## Reel (40 to 60 seconds) cut plan

Ada on screen throughout: "An escalation that emails a shared inbox isn't an escalation." Then the escalation ladder card in two lines, then "Thresholds and roles in data." End card with the article link.
