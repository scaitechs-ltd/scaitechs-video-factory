---
clearance: public
title: SUP Ep01 long-video script v2.1
review: narration accuracy and confidentiality. All examples synthetic. Facts to check against the article v2.0 sources (Maximo 7.6.1.x base support end date; integration framework sequential and continuous queues; Microsoft Power BI refresh disabling after consecutive failures).
version: v2.1
supersedes: SUP_Ep01_Script_v2.0.md | 1R5ggVbC0o4G0_uOdsddQD8kLfe5tihFi
date: 2026-12-21
changes_p2: "spoken episode number removed (Episode one) - house rule, no episode numbers in public content | series banner and end-card pointers: episode numbers removed | end card: MRI non-affiliation line added"
---

# What Good Level 1 to Level 3 Support Looks Like

**Series:** Support and Hypercare (remake v2.0)
**Source:** Article v2.0, "What Good Level 1 to Level 3 Support Looks Like for IBM Maximo, Maximo Application Suite and MRI Evolution" (all sections)
**Target length:** 12 min 00 s (hard cap 15 min). Narration about 1,500 spoken words at about 135 words a minute, plus on-screen beats.
**Voice:** Antonia, calm British female, no background noise. Same voice over slides when no presenter is on screen.
**Theme:** MRI Evolution dark green (cross-platform episode; Maximo screens shown in blue panels). Chapter bar at the bottom of every frame.
**Presenter:** Ada (AI-generated presenter, labelled as AI on screen). Challenger avatar asks the questions marked CHALLENGER.
**Presenter slots** are marked [ADA ON SCREEN]. They are rendered with free placeholders until the HeyGen clips are approved (gate G2). Every ADA line also works as voice-over if the clip is not used.

## Pronunciation and text rules for this script

| Write / show | Say | Note |
|---|---|---|
| SCAITECHS | "Sky Tecks" (final S) | Never the first words of the narration. |
| CAFM | "CAF M" | |
| EAM | "E A M" | |
| DB2 | "D B two" | Always capitals on screen. |
| ORACLE | "Oracle" | Capitals on screen. |
| SQL SERVER | "sequel server" | Capitals on screen. |
| P1, P2 | "P one", "P two" | |
| Maximo 7.6.1.2 | "Maximo seven point six point one point two" | Never bare "7.6" in titles. |
| Maximo Application Suite 9.2 | "Maximo Application Suite nine point two" | Never "MAS" in titles or narration. |
| Go-Live | "go live" | Never "go leave". |

## Chapter plan

| # | Chapter (chapter bar label) | Start | Length |
|---|---|---|---|
| 0 | Title and series banner | 0:00 | 0:12 |
| 1 | One symptom, five causes | 0:12 | 1:20 |
| 2 | Level 1: triage that saves time | 1:32 | 1:50 |
| 3 | Level 2: reproduce, then fix | 3:22 | 1:40 |
| 4 | Level 3: root causes | 5:02 | 2:00 |
| 5 | Priorities and handovers | 7:02 | 1:30 |
| 6 | Data fixes under control | 8:32 | 1:20 |
| 7 | Measures and the checklist | 9:52 | 1:20 |
| 8 | Close and end card | 11:12 | 0:48 |
| | **Total** | | **12:00** |

---

## 0. Title and series banner (0:00 to 0:12)

**ON SCREEN:** House-style title slide. Series banner: "Support and Hypercare". Title: "What Good Level 1 to Level 3 Support Looks Like". Board in the London room shows the SCAITECHS logo and the topic title.

**NARRATION:** Support and Hypercare. Today: what good level one to level three support looks like, for IBM Maximo, Maximo Application Suite and MRI Evolution.

---

## 1. One symptom, five causes (0:12 to 1:32)

**[ADA ON SCREEN]** Ada standing by the window of the meeting room, tablet in hand; camera moves from mid shot to close-up; AI presenter label in the corner.

**ADA:** I'm Ada, an AI-generated presenter. Most organisations running Maximo or MRI Evolution have three levels of support on paper. A service desk, an application team, and specialists for the hard problems. And yet the same complaints come back: tickets bouncing between teams, fixes that cure the symptom but not the cause, and nobody who sees the whole picture.

**ON SCREEN:** One report tile with a wrong percentage in the centre. Five arrows fan out to five boxes: "Report logic", "Workflow stopped closing jobs", "Interface rejected a batch", "Load created duplicates", "Security change".

**NARRATION:** Here's why. These platforms sit in the middle of a web of processes: helpdesk, planned maintenance, stores, finance, mobile working and reporting. Take one symptom: the completion rate on the monthly report is wrong. It could be the report. It could be a workflow that stopped closing jobs, an interface that rejected a batch overnight, a data load that duplicated locations, or a security change that hides records from some users. Five causes, one symptom, and five different teams who might own the fix.

**CHALLENGER:** So whose job is it to work out which one?

**ADA:** Everyone's, in order. Good support is a chain of habits that gets from the symptom to the cause quickly. Let's walk the chain.

---

## 2. Level 1: triage that saves time (1:32 to 3:22)

**ON SCREEN:** Chapter bar "Level 1". Four cards build one by one: "Impact", "Evidence", "Resolve from knowledge", "Route as a case file".

**NARRATION:** Level one is where the quality of the whole service is decided. Everything that happens later depends on what was captured in the first ten minutes. A good level one does four things.

**NARRATION:** First, it captures impact, not just description. "Reports are wrong" is a description. "The monthly contract report for two regions shows zero completed jobs since Tuesday, and it's due to the customer on Friday" is an impact statement. Three questions get you there every time: who is affected, what can't they do, and by when does it matter?

**NARRATION:** Second, it collects evidence the first time. Record numbers, the exact error copied as text, the time, the site, the user's role, and what changed recently.

**ON SCREEN:** Side-by-side ticket comparison. Left, red header "Weak": "Maximo not working", forwarded email chain, priority "urgent". Right, green header "Strong": "PM work orders not generated for Site 04 since Monday", impact, three PM numbers, cron task history, recent change reference, priority P2 with reason.

**NARRATION:** Third, it resolves what it can, from a knowledge base kept up to date by the people who solve the problems. And a simple rule: if the same question reaches level three twice, the knowledge base has a gap. Fourth, it routes the ticket as a case file that another analyst can pick up without phoning the user.

**CHALLENGER:** Isn't that a lot to ask of a service desk on a busy morning?

**ADA:** It's about eight more minutes per ticket. Look at the two tickets on screen. The strong one probably saves two days of back and forth.

---

## 3. Level 2: reproduce, then fix (3:22 to 5:02)

**ON SCREEN:** Chapter bar "Level 2". Three habit cards: "Reproduce before you change", "Supported functions first", "Know when to escalate".

**NARRATION:** Level two is where people who understand how the application behaves take over. In Maximo, that's workflow, escalations, security groups, cron tasks and preventive maintenance generation. In MRI Evolution, it's helpdesk and task flows, contracts and sites, schedules and service levels.

**NARRATION:** Good level two has three habits. Reproduce before you change. A change made in production "to see if it helps" is how one ticket becomes three. If you can't reproduce it in test, that's evidence too: it points to production-only data, to timing, or to one user's settings.

**NARRATION:** Then fix through supported functions first: the screens and configuration tools, which respect business rules and leave an audit trail. Direct database updates are the exception, and they belong to level three.

**ON SCREEN:** Escalation trigger list: "Data created by an automated process", "Number of records unknown", "Fix needs a database or code change", "Crosses a system boundary", "Over the agreed time without a cause".

**NARRATION:** And know when to escalate. Holding a ticket at level two too long is one of the most common and expensive mistakes in this field. Agree the triggers in advance. If the data came from a load or an interface, if nobody knows how many records are affected, or if the fix needs a script, it goes up.

**CHALLENGER:** What if our test environment is months behind production?

**ADA:** Then that's your first improvement action. Without a recent copy of production, level two can't reproduce faults, and every fix becomes a guess made on the live system. Agree a refresh cycle with the infrastructure team and stick to it.

---

## 4. Level 3: root causes (5:02 to 7:02)

**[ADA ON SCREEN]** Ada seated at the meeting table; board behind her shows three icons: plug, database cylinder, bar chart.

**ADA:** Level three is where root causes are found, and they cluster in three places: integration, the database and reporting.

**NARRATION:** Integration first. Interfaces move work, assets, people and costs to and from finance, HR, stores and mobile systems. Level three must know how to reprocess safely, without posting a cost twice or sending a job to a contractor twice.

**ON SCREEN:** Animated diagram, Maximo blue. Top lane "Sequential queue": messages in a row, one turns red, all behind it stop. Bottom lane "Continuous queue (inbound)": one red message, the others keep flowing. Caption: "Source: IBM Documentation, queue-based error management, Maximo 7.6.1.2."

**NARRATION:** Here's a Maximo example. On a sequential queue, one failed message holds up everything behind it. On a continuous inbound queue, processing carries on and errors pile up side by side. Either way, the failures land in the Message Reprocessing application. Someone who deletes a "stuck" message to unblock a queue may have just thrown away a cost posting.

**NARRATION:** The database is next. Level three traces a bad record back to the process that created it, measures how far it spread, and writes a controlled correction. Audit data is gold here. In Maximo you can switch on electronic auditing per object and attribute, and Bruno Portaluri's blog has a clear walk-through.

**NARRATION:** Then reporting. A wrong figure might be the query, a relationship, a parameter, a lookup or a refresh. And note this: Microsoft Power BI switches off a scheduled refresh after repeated failures and emails the owner. If nobody reads that mailbox, the report quietly shows old data.

**CHALLENGER:** And when the fix is done, the ticket's closed?

**ADA:** Not quite. Good level three always ends with two outputs: the fix, and a short root cause note with a recommendation. That note is what turns support from a cost into an improvement programme.

---

## 5. Priorities and handovers (7:02 to 8:32)

**ON SCREEN:** Priority table builds row by row. P1: "No work reaching field engineers". P2: "Month-end report wrong on its due date". P3: "One report column wrong, workaround". P4: "Cosmetic, questions, enhancements". Footnote: "Targets illustrative. Agree your own."

**NARRATION:** Priorities should be tied to business impact, with examples everyone recognises. P one, critical: production down, or no work reaching field engineers. P two, high: a key deliverable failing on its due date, like the month-end report. P three, medium: limited impact, with a workaround. P four, low: cosmetic faults, questions and enhancements.

**NARRATION:** Two rules make this work. A priority can change as the impact becomes clear, and the reason is written on the ticket. And the word "urgent" from a user isn't a priority. It's a request to check the definitions.

**ON SCREEN:** Handover note template with five fields lighting up: "Known", "Ruled out", "Hypothesis", "Need from you", "User told".

**NARRATION:** Handovers are the weakest point in most support models. Fix them with one ticket reference for the life of the issue, a five-line summary at each handover, and ownership the user can always see.

---

## 6. Data fixes under control (8:32 to 9:52)

**ON SCREEN:** Six-step control strip: "Describe", "Script", "Test", "Approve", "Back up", "Reconcile", then a seventh box in gold: "Fix the cause".

**NARRATION:** Every production change to data needs the same control, however urgent it feels. A written description of what's wrong and who confirmed the right values. A tested, peer-reviewed script with a row-count check. Approval from the service owner. A backup of the affected rows. And a reconciliation afterwards that proves the fix did what it said, and nothing else.

**ON SCREEN:** Synthetic scenario card: "A regional airport. Maintenance costs 18% short at quarter-end. One rejected message on a sequential queue, eleven days of postings waiting behind it."

**NARRATION:** In one synthetic example, a regional airport found its maintenance costs eighteen per cent short at quarter-end. No errors on any screen. One message to finance had been rejected because a cost centre was closed, and every posting behind it had waited for eleven days. Level three corrected that one message, watched the backlog drain in order, and reconciled totals in both systems.

**CHALLENGER:** And the root cause note?

**ADA:** Cost centres were being closed in finance without a check against open work. The recommendation was a closure procedure, and the queue's error status on the daily health check.

---

## 7. Measures and the checklist (9:52 to 11:12)

**ON SCREEN:** Measures table: "Repeat incidents", "Resolved at first level able", "Escalations returned for missing evidence", "Root cause actions completed", "Data fixes with reconciliation evidence". Arrows show the healthy direction.

**NARRATION:** Ticket counts alone say very little. Measure repeat incidents on the same root cause, tickets resolved at the first level able to resolve them, escalations sent back for missing evidence, and root cause actions completed. A falling number of repeat incidents is the clearest single sign that support is working.

**[ADA ON SCREEN]** Ada at the table, tablet raised, presenting the list.

**ADA:** One more thing for anyone still on Maximo seven point six point one. IBM's regular base support for it ended on the thirtieth of September twenty twenty-five. If no new vendor fixes are coming, more of the level three work lands on your own team. Check what your contract still covers.

**ON SCREEN:** Checklist ticks one by one: "Impact and evidence on every ticket", "Knowledge base fed by solvers", "Reproduce before change", "Escalation triggers agreed", "Queues checked daily", "Every data fix reconciled", "Root cause note on every level three ticket", "P1 to P4 with examples".

**NARRATION:** Here's the checklist. Impact and evidence on every ticket. A knowledge base fed by the people who solve problems. Reproduce before you change. Escalation triggers agreed. Interface queues checked every day. Every data fix reconciled. And a root cause note at the end of every level three ticket.

---

## 8. Close and end card (11:12 to 12:00)

**ON SCREEN:** Summary slide with three takeaways: "Capture impact and evidence", "Reproduce, then fix", "Fix the cause, write it down".

**NARRATION:** Capture impact and evidence. Reproduce, then fix. Fix the cause, and write it down. The full article, with the side-by-side examples, the priority model, the data-fix control and three worked scenarios, is on the Sky Tecks website. Next in the series: hypercare after a CAFM or E A M Go-Live.

**ON SCREEN:** End card: "Flavio Negri, Director and Chief Architect, SCAITECHS LTD", www.scaitechs.com, info@scaitechs.com, pointers to the Hypercare After a CAFM or EAM Go-Live video. Disclaimer: "General information only. Examples are synthetic. Validate with vendor documentation and your own testing. SCAITECHS LTD is not affiliated with MRI Software and accepts no responsibility for errors or for decisions based on this content." AI presenter notice: "Ada is an AI-generated presenter. The voice is synthetic."

**NARRATION:** Thanks for watching. The presenter and voice in this video are AI-generated. All examples are synthetic; always check the vendor's documentation and test in your own environment.

---

## Short (2 to 3 minutes) cut plan

Chapter 1 (one symptom, five causes, first 40 s), chapter 2 (the weak versus strong ticket comparison), chapter 4 (sequential versus continuous queue animation and the "two outputs" line), and the three takeaways from chapter 8. Presenter only in the opening line and the "two outputs" line.

## Reel (40 to 60 seconds) cut plan

Ada on screen throughout: "One symptom, five possible causes." Then the weak versus strong ticket card in two lines ("eight more minutes saves two days"), then "Every level three ticket ends with two outputs: the fix, and the root cause note." End card with the article link.
