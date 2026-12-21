---
clearance: public
title: Workflow Automation and Optimisation in MRI Evolution long-video script v1.1
review: narration accuracy against Article v1.0. Product facts (administrators add and edit workflows; XML export of workflow; workflow automation listed as a feature; native mobile apps) from the G-Cloud listing and public profiles. Editor, trigger and action names deliberately generic. All scenarios and figures synthetic.
version: v1.1
supersedes: NT11_MRI_Evolution_Workflow_Automation_Script_v1.0.md | 1N_mNyoIwnIq2LI4Sqmd78rgxoTlUyvJ2
date: 2026-12-21
changes_p2: "series banner and end-card pointers: episode numbers removed"
---

# Workflow Automation and Optimisation in MRI Evolution: From Busy Helpdesk to Predictable Process

**Series:** MRI Evolution and MRI Concept
**Source:** Article v1.0, "Workflow Automation and Optimisation in MRI Evolution" (sections 2 to 10, 12 to 15)
**Target length:** 13 min 30 s (hard cap 15 min). Narration about 1,380 words at 100 to 105 words a minute, with pauses for on-screen tables.
**Voice:** Antonia, calm British female, no background noise. Same voice over slides when no presenter is on screen.
**Theme:** SCAITECHS facilities green on dark navy. Chapter bar at the bottom of every frame.
**Presenter:** Ada (AI-generated presenter, labelled as AI on screen). Challenger avatar asks the questions marked CHALLENGER.
**Presenter slots** are marked [ADA ON SCREEN]. They are rendered with free placeholders until the HeyGen clips are approved (gate G2).

## Pronunciation and text rules for this script

| Write / show | Say | Note |
|---|---|---|
| SCAITECHS | "Sky Tecks" (final S) | Never the first words of the narration. |
| MRI Evolution | "M R I Evolution" | Always in full; never "Evo" in narration. |
| XML | "X M L" | |
| SMS | "text message" | Show "SMS" on screen. |
| SLA | "service level" | Avoid the acronym in narration. |
| WF-RJ-012 | "rule twelve" | Rule identifiers shown on screen only. |
| Power BI | "Power B I" | |

## Chapter plan

| # | Chapter (chapter bar label) | Start | Length |
|---|---|---|---|
| 0 | Title and series banner | 0:00 | 0:12 |
| 1 | Where the value is, and the risk | 0:12 | 1:08 |
| 2 | Three kinds of workflow | 1:20 | 1:10 |
| 3 | Write the rule before you build it | 2:30 | 1:45 |
| 4 | Process first: what not to automate | 4:15 | 1:25 |
| 5 | Patterns: assignment and escalation | 5:40 | 1:50 |
| 6 | Notifications: less is more | 7:30 | 1:30 |
| 7 | Optimising what's already live | 9:00 | 1:45 |
| 8 | Out of hours and the mobile app | 10:45 | 1:30 |
| 9 | Checklist, close and end card | 12:15 | 1:15 |
| | **Total** | | **13:30** |

---

## 0. Title and series banner (0:00 to 0:12)

**ON SCREEN:** House-style title slide. Series banner: "MRI Evolution and MRI Concept". Title: "Workflow Automation and Optimisation in MRI Evolution". Board in the London room shows the SCAITECHS logo and the topic title.

**NARRATION:** Workflow automation and optimisation in M R I Evolution. From a busy helpdesk to a predictable process.

---

## 1. Where the value is, and the risk (0:12 to 1:20)

**[ADA ON SCREEN]** Ada standing by her desk, tablet in hand; camera eases from mid-shot to close-up; AI presenter label in the corner.

**ADA:** I'm Ada, an AI-generated presenter. In a facilities helpdesk, workflow is where the biggest gains live. Fewer calls chasing engineers, fewer missed service levels, fewer quotes stuck in somebody's inbox.

**ON SCREEN:** Three problem icons: duplicate emails, a job jumping status, an alert at 03:00.

**NARRATION:** It's also where the most confusing problems live. Duplicate emails. Jobs that jump to the wrong status. Escalations at three in the morning. And a helpdesk that no longer trusts what the system does on its own.

**NARRATION:** In M R I Evolution, administrators can add and edit workflows without programming, and workflow definitions can be exported as X M L. The editor and the options depend on your release, so we'll focus on design, which doesn't.

**CHALLENGER:** So where do we start? With the editor?

**ADA:** Never with the editor. Start with what the word workflow actually means.

---

## 2. Three kinds of workflow (1:20 to 2:30)

**ON SCREEN:** Three columns: "Process flow", "Automation", "Notification and escalation", each with an example and a red "main risk" label.

**NARRATION:** People use one word for three things. Process flow moves a record through defined states, like the life of a reactive job or a quote approval. Its risk is steps that don't match real practice, so users work around them.

**NARRATION:** Automation is the system acting without a person: assigning an engineer, setting a priority, creating a follow-on job. Its risk is hidden behaviour that nobody remembers configuring.

**NARRATION:** And notifications and escalations tell someone something. Their risk is noise. Once people stop reading them, they're worse than useless. A good design uses all three, sparingly, and every piece has an owner and a reason.

**CHALLENGER:** Who should that owner be? The system administrator?

**ADA:** The administrator builds and documents the rules. The process owner, usually the helpdesk or service manager, decides what they should do, and chairs a short monthly review of the measures.

---

## 3. Write the rule before you build it (2:30 to 4:15)

**ON SCREEN:** Five-part rule card: Trigger, Condition, Action, Recipient, Exit or repeat.

**NARRATION:** Whatever your editor looks like, almost every rule has five parts. A trigger: when does it wake up? A condition: does it apply to this record? An action: what happens? A recipient: who or what is affected? And an exit: does it run once, repeat, or stop?

**ON SCREEN:** Contract clause: "Emergency: attend within 1 hour. Duty supervisor told if no engineer on site within 45 minutes." The rule card fills in, field by field.

**NARRATION:** Here's a synthetic contract clause. Emergency jobs attended within an hour, and the duty supervisor told if nobody's on site within forty-five minutes. Written as a rule: trigger at forty-five minutes after logging. Condition: priority emergency, and status not on site, completed, closed or cancelled. Action: notify. Recipient: the duty supervisor for that site, from the rota. Run once.

**ON SCREEN:** Three question marks appear beside the card.

**NARRATION:** Written down, three hidden questions jump out. How do we find the duty supervisor out of hours? What if the job is downgraded at forty minutes? And what if it's logged at ten to midnight, and the email arrives when nobody reads email? Each needs an answer before anyone builds anything.

**CHALLENGER:** Isn't that slower than just building it?

**ADA:** By about ten minutes. And it saves the week you'd spend explaining why the rule woke up the wrong person.

---

## 4. Process first: what not to automate (4:15 to 5:40)

**ON SCREEN:** Hand-drawn process map of a reactive job, with phone and spreadsheet icons outside the system. Queues, re-keying and chasing marked in three colours.

**NARRATION:** Most workflow failures are process failures. The rule did exactly what it was told; it was told the wrong thing. So sit with the helpdesk, a supervisor and an engineer, and draw what really happens, including the phone calls and spreadsheets. Then mark where work waits, where people re-key, and where they chase.

**ON SCREEN:** Decision table: pain point, automate yes, partly or no, better fix.

**NARRATION:** Not every pain point deserves automation. Engineers forgetting cause codes? Make the field mandatory at completion. Two teams arguing over who owns roof leaks? That's a decision, not a rule. A monthly report compiled by hand? That's a scheduled report. Automate the waiting and the chasing. Fix the rest where it belongs.

**CHALLENGER:** And once we know what to automate?

**NARRATION:** Draw the target process, and label every automated step with its rule number. That one page becomes your documentation. When someone asks why a job was reassigned at midnight, the answer is on the drawing, not in somebody's memory.

---

## 5. Patterns: assignment and escalation (5:40 to 7:30)

**ON SCREEN:** Assignment flow: Problem code → Trade; Location → Patch; Time → In hours or on-call rota; No resource → Approved supplier; Helpdesk override with reason.

**NARRATION:** Two patterns appear in almost every contract. First, intelligent assignment. Derive the trade from the problem code, the team from the location, and in-hours or on-call from the time. If nobody internal is available, go to the approved supplier. And always let the helpdesk override, with a reason.

**ON SCREEN:** Red cross over a single named engineer; green tick over "team", "rota", "role".

**NARRATION:** The classic mistake is assigning to named people. When someone goes on holiday, jobs disappear into an inbox nobody reads. Assign to teams, rotas and roles.

**ON SCREEN:** Escalation ladder: 50% team leader, on screen; 75% duty supervisor, email and SMS; 100% contract manager, daily digest; statutory failure, head of service.

**NARRATION:** Second, the escalation ladder. At half the target time with no engineer accepted, the team leader sees it on screen. At three quarters, the duty supervisor gets an email and a text message. Only then, at failure, the contract manager, ideally in a daily digest. The first two steps prevent failures. The third only reports one.

**CHALLENGER:** And quotes?

**NARRATION:** Reminder to the approver at forty-eight hours, escalation at five working days. And keep approval limits in one table, not in a separate rule for every approver.

---

## 6. Notifications: less is more (7:30 to 9:00)

**[ADA ON SCREEN]** Ada seated at the meeting table; board with logo and topic title in focus behind her.

**ADA:** Let's talk about the inbox. Every notification should ask the reader to do something. If it doesn't, it belongs on a dashboard.

**ON SCREEN:** Bar chart: 410 emails a week, split by rule. Bars for "Job logged" and "Job completed" fade out; "Target failed" becomes "Daily digest"; two bars remain.

**NARRATION:** A synthetic contract manager receives four hundred and ten workflow emails a week. Three hundred of them are "job logged" and "job completed". No action needed, so they move to a dashboard and a weekly report. Seventy individual failure emails become one daily digest. What's left, around fifty-five a week, all need action. And the contract manager starts reading them again.

**ON SCREEN:** Example subject line: "EMERGENCY – North Park N-B 02 – no engineer on site – 45 min".

**NARRATION:** Write subject lines that say what, where, how late, and what to do. Send to roles, not names. And respect the hour: out-of-hours alerts go by text to the person on call, not by email to an empty office.

**NARRATION:** Count notifications per recipient every month, and agree a threshold. When someone crosses it, review the rules that feed them, before they set up an inbox filter.

**NARRATION:** One more rule: never test on real people. Point test notifications at a test mailbox. Forty escalation emails to a client's head of estates is a story that gets told for years.

---

## 7. Optimising what's already live (9:00 to 10:45)

**ON SCREEN:** Rule inventory table with a "last fired" column; rows unused for twelve months greyed out.

**NARRATION:** Most of you inherit workflow rather than design it. Optimisation is a loop. First, inventory every active rule, with its owner and the last time it fired. Rules silent for a year are candidates for retirement.

**ON SCREEN:** Conflict cards: "Two rules set priority", "Auto-assign undoes helpdesk", "Chain reaction", "Old and new escalation both live".

**NARRATION:** Second, look for conflicts. Two rules setting the same field. An auto-assign rule that re-fires and undoes the helpdesk's reassignment. Chain reactions. Old and new escalations both still live.

**ON SCREEN:** Measures: time to assign, time to accept, escalation rate, override rate, quote approval time, re-open rate.

**NARRATION:** Third, measure. Time to assign, override rate, escalation rate, quote approval time. If you report in Power B I, extract the status history, not just the current status. Then change one thing, and measure again, for two to four weeks, so you know which change made the difference.

**ON SCREEN:** Override rate by trade: electrical 70%, others under 15%; after the fix, electrical 12%.

**NARRATION:** In one synthetic team, thirty-eight per cent of auto-assignments were overridden. By trade, electrical stood at seventy per cent. The team had split into small power and high voltage specialists, but the rule still knew one electrical trade. One new problem code split, and overrides fell to twelve per cent.

---

## 8. Out of hours and the mobile app (10:45 to 12:15)

**ON SCREEN:** Out-of-hours path: calendar check → on-call rota → app task and SMS → 15 min second on-call → 30 min phone call to duty manager → 07:00 filtered list for the helpdesk.

**NARRATION:** Out of hours is where rules are tested for real. Check the contract's working calendar. Assign from the on-call rota. Tell the engineer by app task and text. No acceptance in fifteen minutes, try the second on call. At thirty, a phone call to the duty manager. And at seven in the morning, the helpdesk sees a list of everything that happened overnight.

**NARRATION:** In our synthetic example, the weakest link wasn't the rule. It was the rota. A perfect rule pointing at an out-of-date rota is worse than no rule, because everyone assumes the system has it covered.

**ON SCREEN:** Gauge: "Jobs with 'On site' set by engineer: 72%". Warning label: "Fix adoption first".

**NARRATION:** Many rules depend on engineers updating status on the mobile app. If adoption is poor, escalations fire on jobs that are actually progressing. So measure app adoption first. If fewer than about nine in ten jobs have an on site status, fix that before adding rules.

**CHALLENGER:** What about alarms from the building management system?

**ADA:** Make sure the same alarm arriving twice can't create two jobs, and that failed messages land somewhere visible, with an owner.

---

## 9. Checklist, close and end card (12:15 to 13:30)

**ON SCREEN:** Summary slide with three takeaways: "Process before rules", "Roles, not names", "Escalate before failure, then measure".

**NARRATION:** Process before rules. Roles, not names. Escalate before failure, then measure and refine. The full article, with the workflow register, the patterns and the checklist, is on the Sky Tecks website. Coming up on the channel: the mobilisation toolkit, and how Excel and Word templates get a new contract off to a clean start.

**ON SCREEN:** End card: "Flavio Negri, Director and Chief Architect, SCAITECHS LTD", info@scaitechs.com, pointers to the MRI Evolution Configuration video and the Mobilisation Toolkit video on the channel and website. Disclaimer: "Indicative information only. Examples and figures are synthetic. Validate with vendor documentation and your own testing. SCAITECHS LTD is not affiliated with MRI Software and accepts no responsibility for errors or for decisions based on this content." AI presenter notice: "Ada is an AI-generated presenter. The voice is synthetic."

**NARRATION:** Thanks for watching. The presenter and voice in this video are AI-generated. Examples are synthetic; always validate with the vendor's documentation and your own testing.

---

## Short (2 to 3 minutes) cut plan

Chapter 1 (Ada's opening two lines), chapter 3 (five-part rule card and the forty-five-minute example), chapter 6 (the 410-email chart), and the three takeaways from chapter 9. Presenter only in the opening line.

## Reel (40 to 60 seconds) cut plan

Ada on screen throughout: "Four hundred and ten workflow emails a week. Three hundred needed no action." Then the bar chart collapsing to fifty-five, then "Every notification should ask the reader to do something." End card with the article link.
