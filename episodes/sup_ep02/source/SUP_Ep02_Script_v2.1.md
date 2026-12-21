---
clearance: public
title: SUP Ep02 long-video script v2.1
review: narration accuracy and confidentiality. All examples synthetic. Facts to check against the article v2.0 sources (integration framework sequential and continuous queues; Microsoft Power BI refresh behaviour and limits; Maximo 7.6.1.x base support end date).
version: v2.1
supersedes: SUP_Ep02_Script_v2.0.md | 1GNBIOQRjCpwj6x7WW1klfjKzWqTNJzfe
date: 2026-12-21
changes_p2: "spoken episode number removed (Episode two) - house rule, no episode numbers in public content | series banner and end-card pointers: episode numbers removed | end card: MRI non-affiliation line added | Ada's line 'Episode three shows...' now 'The next worked example shows...' | Go-Live capitalised where used as a noun"
---

# Hypercare After a CAFM or EAM Go-Live

**Series:** Support and Hypercare (remake v2.0)
**Source:** Article v2.0, "Hypercare After a CAFM or EAM Go-Live: A Practical Plan" (all sections)
**Target length:** 12 min 00 s (hard cap 15 min). Narration about 1,500 spoken words at about 135 words a minute, plus on-screen beats.
**Voice:** Antonia, calm British female, no background noise. Same voice over slides when no presenter is on screen.
**Theme:** MRI Evolution dark green (cross-platform episode; Maximo panels in blue). Chapter bar at the bottom of every frame.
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
| P1, P2 | "P one", "P two" | |
| Maximo 7.6.1.2 | "Maximo seven point six point one point two" | Never bare "7.6" in titles. |
| Maximo Application Suite 9.2 | "Maximo Application Suite nine point two" | Never "MAS" in titles or narration. |
| Go-Live | "go live" | Never "go leave". |

## Chapter plan

| # | Chapter (chapter bar label) | Start | Length |
|---|---|---|---|
| 0 | Title and series banner | 0:00 | 0:12 |
| 1 | Go-Live is not the finish line | 0:12 | 1:10 |
| 2 | Before Go-Live: exit criteria and team | 1:22 | 1:50 |
| 3 | The morning health check | 3:12 | 1:30 |
| 4 | Week one: stabilise | 4:42 | 1:20 |
| 5 | Weeks two and three: group by cause | 6:02 | 1:30 |
| 6 | The first month-end | 7:32 | 1:20 |
| 7 | Handover and the exit decision | 8:52 | 1:40 |
| 8 | Pitfalls and checklist | 10:32 | 0:50 |
| 9 | Close and end card | 11:22 | 0:38 |
| | **Total** | | **12:00** |

---

## 0. Title and series banner (0:00 to 0:12)

**ON SCREEN:** House-style title slide. Series banner: "Support and Hypercare". Title: "Hypercare After a CAFM or EAM Go-Live". Board in the London room shows the SCAITECHS logo and the topic title.

**NARRATION:** Support and Hypercare. Today: hypercare after a CAF M or E A M Go-Live, and a practical plan you can adapt.

---

## 1. Go-Live is not the finish line (0:12 to 1:22)

**[ADA ON SCREEN]** Ada standing by her desk, tablet in hand; camera moves from full body to close-up; AI presenter label in the corner.

**ADA:** I'm Ada, an AI-generated presenter. Go-Live is not the finish line. Whether you've moved to MRI Evolution, upgraded from Maximo seven point six point one point two to Maximo Application Suite nine point two, or moved a contract onto a new CAF M platform, the first weeks of live running are when the hidden problems surface.

**ON SCREEN:** Five icons appear one by one: database with a warning sign, interface plug with a rising counter, user path off the map, calendar with a clock, report with a question mark.

**NARRATION:** Data that passed every check behaves differently under real workloads. Interfaces meet volumes they never saw in testing. Users find paths nobody scripted. Scheduled jobs meet real calendars and real shifts. And reports built on test data meet a full month of live data for the first time.

**NARRATION:** Hypercare is the planned period of enhanced support that covers this window. Done well, it turns a nervous launch into a stable service within weeks. Skipped, it leaves months of workarounds, and users who've already decided the new system doesn't work.

---

## 2. Before Go-Live: exit criteria and team (1:22 to 3:12)

**ON SCREEN:** Side-by-side table builds. Left "Hypercare is": "Defined period", "Stabilisation", "Driven by exit criteria". Right "Hypercare is not": "Open-ended project", "Deferred scope", "Ended by a date regardless".

**NARRATION:** First, be clear what hypercare is not. It isn't an extension of the project, and it isn't the place to deliver the enhancements that were cut from scope. Every hour spent on a deferred enhancement is an hour not spent on stability.

**NARRATION:** Planning starts at least four weeks before cutover. Hypercare usually runs from two to eight weeks, and one rule helps: cover at least one full month-end, because that's when reports, finance interfaces and contract measures all run together.

**ON SCREEN:** Exit criteria card: "No open P1 or P2 for 10 working days", "Interface errors within tolerance for 2 weeks", "First month-end issued and reconciled", "Knowledge base and runbooks accepted", "Supervised ticket handling completed".

**NARRATION:** More important than the length are the exit criteria. Write them before Go-Live and have the service owner sign them. No open P one or P two for ten working days. Interface errors within tolerance for two weeks. First month-end issued and reconciled. Knowledge base and runbooks accepted by the team that will take over.

**CHALLENGER:** Who should actually be on the hypercare team?

**ADA:** The people who built the configuration and migrated the data, plus the steady-state support lead from day one. A small team with clear roles beats a big team where nobody owns anything.

---

## 3. The morning health check (3:12 to 4:42)

**ON SCREEN:** Health check sheet animates row by row with green, amber and red columns: "Interface errors", "Scheduled jobs", "Overnight loads", "Record counts vs baseline", "Report refresh", "New tickets".

**NARRATION:** Decide before Go-Live which checks run every morning, before users arrive, and who runs them. Interface queues and error lists. Scheduled jobs, including planned maintenance generation. Overnight loads and their exception files. Record counts against the cutover baseline. Report refreshes. And new tickets by priority.

**ON SCREEN:** Two panels. Left, Maximo blue: "Sequential queue: one failed message blocks the rest." Right, Power BI yellow: "Scheduled refresh disabled after consecutive failures; email to the owner." Source captions underneath.

**NARRATION:** Two product behaviours explain why. In Maximo's integration framework, one failed message on a sequential queue holds up everything behind it. In Microsoft Power BI, a scheduled refresh that keeps failing gets switched off, and the only warning is an email to the owner. In both cases, a problem can sit quietly until someone looks.

**CHALLENGER:** And the baseline? What do we compare against?

**ADA:** Counts and totals you captured at cutover: sites, locations, assets, active schedules, open work, people, stock. Without them, nobody can prove whether the data has drifted.

---

## 4. Week one: stabilise (4:42 to 6:02)

**ON SCREEN:** Chapter bar "Week 1". Five cards: "Daily stand-up", "Morning health check", "Same-day triage", "Watch the data", "Daily note".

**NARRATION:** The first week is about visibility and speed. A fifteen-minute stand-up every day, focused on decisions, not status. The health check done before users arrive, so you fix what's broken before it reaches the help desk. Every ticket logged, prioritised and assigned on the day it arrives.

**ON SCREEN:** Daily note example, eight lines: "Overall: amber", "Fixed since yesterday", "Open P1 / P2 with next update time", "Tickets against forecast", "Coming up", "How to raise an issue".

**NARRATION:** And a short note to stakeholders, at the same time every day. What's fixed, what's open, when the next update is, and how to raise an issue. Expect a spike of "how do I" questions. They aren't defects, but capture every answer. They become the knowledge base for steady-state support.

**ON SCREEN:** Synthetic scenario card: "A housing association. 1,900 repairs logged in week one; 230 never reached the contractors. Found on day four."

**NARRATION:** Here's why the health check matters. In a synthetic housing association, the contact centre logged nineteen hundred repairs in week one, exactly as forecast. But two hundred and thirty never reached the contractors. The contractor interface rejected repairs for two postcodes, because the migrated property data had no space in the postcode and the contractor's area mapping expected one.

**CHALLENGER:** How long did it take to spot?

**ADA:** Four days, because the interface error count was on the morning sheet with a red threshold. The mapping was fixed under emergency approval, the failed repairs were reprocessed in order, and every affected tenant got a phone call. Without that sheet, it would have surfaced at month-end, as a pile of complaints.

---

## 5. Weeks two and three: group by cause (6:02 to 7:32)

**[ADA ON SCREEN]** Ada seated at the meeting table; board behind her shows nineteen ticket cards collapsing into three boxes.

**ADA:** By week two, the pattern becomes clear. This is when you move from firefighting to root causes.

**ON SCREEN:** Side-by-side. Left "Grouped by symptom": 19 tickets, 6 symptoms. Right "Grouped by cause": "Frequency unit migrated as months, target expects weeks", "Inactive flag carried over", "Duplicated site code mapping". 3 causes, 3 fixes.

**NARRATION:** Group issues by cause, not by symptom. In this synthetic example, nineteen tickets with six different symptoms came down to three causes: a frequency unit migrated as months where the new system expected weeks, an inactive flag carried over for some engineers, and a duplicated site code mapping. Three fixes closed nineteen tickets.

**NARRATION:** Every data correction is scripted, tested on a copy, approved, backed up and reconciled. Real workloads also expose slow screens and locking. In one synthetic rail depot, a reporting extract inherited from the old system ran at two in the morning and slowed every night-shift work order close.

**CHALLENGER:** How did they find that one?

**ADA:** By asking the night shift how the system felt. Testing rarely reproduces real shift patterns, so ask every shift in week one, not just the day team.

---

## 6. The first month-end (7:32 to 8:52)

**ON SCREEN:** Five-step timeline: "Rehearse on partial data", "Check every lookup", "Reconcile three ways", "Staff the close window", "Data health panel = 0".

**NARRATION:** For most CAF M and E A M Go-Lives, the first month-end is the real test. Contract reports, dashboards, cost reports and finance interfaces all run together, often with customers waiting.

**NARRATION:** Treat it as a planned event. Rehearse the reports on partial data. Check that every lookup in the reporting layer includes any categories or codes added during migration. Reconcile totals three ways: platform, reports and finance. Keep the hypercare team on hand through the close window. And add a small data health panel to every contract report, counting records with missing targets or unknown categories. It should always say zero.

**NARRATION:** In regulated settings, go one step further. In a synthetic pharmaceutical plant, calibration work generated after Go-Live had target dates a week late, because a test tolerance had been migrated with the schedules. The scripted correction was approved by quality assurance, with before-and-after evidence attached, exactly like a validated change. Plan that approval route before Go-Live, not when the first problem appears.

**ADA:** A clean first month-end does more for user confidence than any number of status reports. The next worked example shows what happens when one lookup is missed.

---

## 7. Handover and the exit decision (8:52 to 10:32)

**ON SCREEN:** Handover list: "Close or transfer every issue", "Runbooks and diagrams as built", "Supervised ticket handling", "Short review".

**NARRATION:** From week four, the focus moves to handover. Every open issue is fixed, accepted as a known issue with a workaround and an owner, or transferred with full notes. Runbooks cover daily checks, reprocessing, common data fixes and month-end. And the steady-state team handles live tickets under supervision for at least a week before hypercare ends.

**ON SCREEN:** Exit decision table, synthetic. Six criteria; four "Yes", two "Partly": "First month-end issued one day late" and "Two runbooks in review".

**NARRATION:** Here's a synthetic exit decision. Four criteria met, two only partly: the month-end was a day late, and two runbooks are still in review.

**CHALLENGER:** So do they exit or not?

**ADA:** Either is fine, as long as it's honest. Exit with two named conditions and dates, or extend by one week with a new end condition. What you mustn't do is exit and quietly ignore the "partly" lines.

---

## 8. Pitfalls and checklist (10:32 to 11:22)

**ON SCREEN:** Pitfall cards flip one by one: "No exit criteria", "Scope creep", "Build team leaves on day one", "Uncontrolled fixes", "Nobody watching the queue", "Reports forgotten", "No baselines".

**NARRATION:** The pitfalls are predictable. No exit criteria. Deferred scope creeping in. The build team leaving on Go-Live day. Fixes made in production without control. An error queue nobody watches. Reports nobody re-tests until month-end. And no baselines to compare against.

**NARRATION:** One planning note for Maximo users. IBM ended regular base support for Maximo seven point six point one on the thirtieth of September twenty twenty-five. If you're upgrading, plan hypercare and the end of your old support contract together.

**ADA:** And before you sign the plan, ask five questions. Which month-end does it cover? Who decides the exit? Who approves a data fix at eight on day two? Which checks run every morning? And on which day does the support team start on live tickets? If any answer is "we'll work it out later", the plan isn't ready.

---

## 9. Close and end card (11:22 to 12:00)

**ON SCREEN:** Summary slide with three takeaways: "Exit criteria before Go-Live", "Same checks every morning", "Month-end as a planned event".

**NARRATION:** Exit criteria before Go-Live. The same checks every morning. And the first month-end as a planned event. The full article, with the health check sheet, the daily note, the exit table and three worked scenarios, is on the Sky Tecks website. Next: a month-end report failure, step by step.

**ON SCREEN:** End card: "Flavio Negri, Director and Chief Architect, SCAITECHS LTD", www.scaitechs.com, info@scaitechs.com, pointers to the Worked Example: Month-End Report Failure video and the A Six-Week Hypercare Plan video. Disclaimer: "General information only. Examples are synthetic. Validate with vendor documentation and your own testing. SCAITECHS LTD is not affiliated with MRI Software and accepts no responsibility for errors or for decisions based on this content." AI presenter notice: "Ada is an AI-generated presenter. The voice is synthetic."

**NARRATION:** Thanks for watching. The presenter and voice in this video are AI-generated. All examples are synthetic; always check the vendor's documentation and test in your own environment.

---

## Short (2 to 3 minutes) cut plan

Chapter 1 (Ada's opening and the five icons), chapter 2 (exit criteria card), chapter 5 (nineteen tickets collapse into three causes), and the three takeaways from chapter 9. Presenter only in the opening line and the group-by-cause line.

## Reel (40 to 60 seconds) cut plan

Ada on screen throughout: "Go-Live is not the finish line." Then "Write the exit criteria before Go-Live" with the exit card, then "Nineteen tickets, three causes, three fixes" with the collapse animation. End card with the article link.
