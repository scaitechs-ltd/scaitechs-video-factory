---
clearance: public
title: EVO Ep08 long-video script v2.1
version: v2.1
supersedes: EVO_Ep08_Script_v2.0.md | 1erOeF3B6KLbznziS4d20gNgErOvoIjI8 (DO NOT USE the two older v2.0 copies 1kaYUIbYq-rXGzTMRX3e34KRDz1pGf_c4 and 1pd3ZA6gbDkHDersKEqhDAhk8zIEGI2l4)
presenter: Mei (Area 3, data, analytics and reporting)
author: Flavio Negri
date: 2026-12-21
review: "Peer review P4 (facts vs Microsoft Learn, MRI Software and the MRI Evolution G-Cloud listing, accessed 21 December 2026; house style; video quality). Presenter is Mei. All data synthetic; report design generic."
---

# A Microsoft Power BI Technician Dashboard for MRI Evolution Users

**Series:** MRI Evolution Deep Dives (remake v2.1; no episode numbers in public text)
**Source:** Article EVO_Ep08 v2.0, "A Microsoft Power BI Technician Dashboard for MRI Evolution Users" (sections 1 to 14)
**Target length:** about 10 to 11 min (scene plan v3.1 estimate at 145 words a minute; the factory's word timestamps decide; hard cap 15 min). The chapter starts below are the original plan; the scene plan v3.1 est stamps replace them.
**Voice:** Mei, Gemini Aoede (Gemini Flash TTS, free tier), no background noise. Same voice over slides when no presenter is on screen.
**Theme:** Microsoft Power BI dark yellow (#9a7b00), with an MRI Evolution dark green series strip in the title banner only. Chapter bar at the bottom of every frame.
**Presenter:** Mei, the Academy's AI presenter for data, analytics and reporting (AI-generated, labelled as AI on screen). Challenger placeholders ([FRENCH CHALLENGER] / [SPANISH CHALLENGER]) ask the questions marked CHALLENGER.
**Presenter slots** are marked [MEI ON SCREEN]. They are rendered with free placeholders until the HeyGen clips are approved (gate G2). Every MEI line is written so that it also works as voice-over if the presenter clip is not used.
**Author:** Flavio Negri. All data, people and figures are synthetic; the report design is generic.

## Pronunciation and text rules for this script

| Write / show | Say | Note |
|---|---|---|
| SCAITECHS | "Sky Tecks" (final S) | Never the first words of the narration. |
| Microsoft Power BI | "Microsoft Power B I" | Full name on first use in each chapter. |
| MRI Evolution | "M R I Evolution" | Product name in full. |
| DAX | "dacks" | |
| RLS | "row-level security" | Say in full. |
| USERPRINCIPALNAME | "user principal name" | Code on screen only. |
| UPN | "U P N" | |
| UTC | "U T C" | |
| PPM | "P P M" | |
| SLA | "S L A" | |
| Microsoft Fabric | "Microsoft Fabric" | |
| Go-Live | "go live" | Never "go leave". |

## Chapter plan

| # | Chapter (chapter bar label) | Start | Length |
|---|---|---|---|
| 0 | Title and series banner | 0:00 | 0:12 |
| 1 | Alongside the app, never instead | 0:12 | 1:05 |
| 2 | Built-in first, then five principles | 1:17 | 1:15 |
| 3 | Questions and definitions | 2:32 | 1:20 |
| 4 | Data route and refresh arithmetic | 3:52 | 1:25 |
| 5 | A star-shaped model | 5:17 | 1:15 |
| 6 | DAX, checked by hand | 6:32 | 2:05 |
| 7 | Row-level security | 8:37 | 1:35 |
| 8 | Pages for the phone | 10:12 | 1:10 |
| 9 | Pilot, pitfalls and checklist | 11:22 | 1:35 |
| 10 | Close and end card | 12:57 | 0:48 |
| | **Total** | | **13:45** |

---

## 0. Title and series banner (0:00 to 0:12)

**ON SCREEN:** House-style title slide in Power BI dark yellow, series strip in MRI dark green. Series banner: "MRI Evolution Deep Dives" (no episode number). Title: "A Microsoft Power BI Technician Dashboard for MRI Evolution Users". Board in the London room shows the SCAITECHS logo and the topic title.

**NARRATION:** M R I Evolution Deep Dives. Today: a Microsoft Power B I technician dashboard for M R I Evolution users.

---

## 1. Alongside the app, never instead (0:12 to 1:17)

**[MEI ON SCREEN]** Mei standing, phone in one hand; the board behind shows a phone mock-up with three cards; AI presenter label in the corner.

**MEI:** I'm Mei, the Academy's AI presenter for data, analytics and reporting. A mobile app is built for doing one job at a time. But engineers ask questions across many jobs. What's on my list this week? What's overdue? How am I doing? Today we build a small report that answers those in seconds.

**ON SCREEN:** Two phones side by side. Left: "App: receive, update, complete". Right: "Dashboard: see, plan, improve". A line between them: "Read-only. Never writes back."

**NARRATION:** One rule first. The dashboard is read-only. It never writes back to M R I Evolution. Jobs are still received, updated and completed in the app. The dashboard sits alongside it, never instead of it.

**CHALLENGER:** Why not just use the dashboards M R I already provides?

**MEI:** Good question, and you should look at those first. Let's start there.

---

## 2. Built-in first, then five principles (1:17 to 2:32)

**ON SCREEN:** Card: "MRI Evolution v7 public material: MRI Agora Insights dashboards, MRI Agora Assistant. Product page: 'Tailor dashboards and reports'." Source line: "MRI Software, accessed 20 December 2026".

**NARRATION:** M R I's public material on M R I Evolution version seven mentions M R I Agora Insights dashboards and the M R I Agora assistant. If they meet your engineers' needs within your licence, use them. An external report makes sense where you already run Microsoft Power B I, need to combine other data, or want one definition shared with existing management reports. Write down why you chose to build, and revisit that decision at every upgrade.

**ON SCREEN:** Five principles build as cards: "Read-only", "Personal by default", "Few visuals, clear numbers", "One definition per measure", "Fresh enough to trust".

**NARRATION:** Then five principles. Read-only. Personal by default: engineers see their own work, supervisors their team. Few visuals and clear numbers. One definition per measure, matching management reporting. And fresh enough to trust, with the last refresh time on every page.

---

## 3. Questions and definitions (2:32 to 3:52)

**ON SCREEN:** Synthetic team card: "DEMO Property Services (fictional): 85 buildings, 38 engineers, 5 supervisors." Seven questions appear, each tagged with a page name.

**NARRATION:** Our synthetic team has thirty-eight engineers and five supervisors. Workshops produce seven questions. Engineers ask what's on my list, what's overdue, which statutory tasks are due, how am I doing, and which assets keep failing. Supervisors ask who's overloaded, and which jobs are about to breach. Anything else waits for version two.

**ON SCREEN:** Measure dictionary table: Overdue, Response compliance, First-time fix, Repeat failure asset, Breach watch.

**NARRATION:** Then the definitions, on one page, before anyone opens Power B I Desktop. Overdue: open, with the target date before today. First-time fix: no follow-on job, and no repeat on the same asset and problem within fourteen days. Repeat failure: three or more reactive jobs in ninety days. Breach watch: the next target falls within two hours. They're the same definitions as the management reports.

---

## 4. Data route and refresh arithmetic (3:52 to 5:17)

**ON SCREEN:** Flow diagram: "MRI Evolution" → "Supported export or web service (read-only)" → "Staging" → "Microsoft Power BI semantic model" → "Phones". Card: "G-Cloud listing: CSV and Excel export, XML, documented web services."

**NARRATION:** The report needs regular job, asset, location and engineer data. M R I's public G Cloud listing describes grid exports to C S V and Excel, X M L export, and documented web services. Agree a supported, read-only route with M R I and your own I T team, land the extracts in a staging area, and document who owns it and what happens when it fails.

**ON SCREEN:** Refresh table: "Shared capacity: up to 8 scheduled refreshes a day"; "Premium, PPU or Fabric capacity: up to 48". Timeline: 07:00, 09:00, 11:00, 13:00, 15:00, 17:00 = 6.

**NARRATION:** Now the arithmetic. Microsoft documents up to eight scheduled refreshes a day on shared capacity, and up to forty-eight on Premium, Premium Per User or Fabric capacity. Two-hourly in working hours is six refreshes: it fits, with two spare. Hourly from seven till six is twelve, and needs the bigger capacity.

**CHALLENGER:** Is two-hourly fresh enough?

**NARRATION:** For planning, yes. For emergencies, no. That's why every page says: use the app for live job updates.

---

## 5. A star-shaped model (5:17 to 6:32)

**ON SCREEN:** Star diagram: Jobs fact in the centre; Sites, Assets, Engineers and Calendar around it; arrows one-way into Jobs. Two small tables to one side: "UserTeam (security mapping)", "TeamWeeklySummary (team averages)", "LastRefresh".

**NARRATION:** A star-shaped model keeps it fast and easy to maintain. One jobs fact table, one row per job. Sites, assets, engineers and a calendar around it, each filtering jobs in one direction only. Bidirectional filters make security and performance much harder to reason about. Add a one-row table stamped at every refresh, so each page can say how fresh the data is. And mark the calendar as a date table, with weeks starting on a Monday, because that's how supervisors plan.

**ON SCREEN:** Synthetic sample rows scroll: J-09870 to J-10032, engineers eng01 and eng07, assets A-118 lift, A-301 pump, A-205 air handling unit. Caption: "Synthetic data. Reference time: Wednesday 10 March 2027, 12:00."

**NARRATION:** We'll test everything against eleven synthetic jobs, frozen at noon on a Wednesday. Two engineers, a lift with a history, a pump with a repeat call, and one urgent job about to hit its target. Small enough to check with a pencil, and awkward enough to catch the usual mistakes.

---

## 6. DAX, checked by hand (6:32 to 8:37)

**ON SCREEN:** Code card:
`Overdue Jobs = CALCULATE ( COUNTROWS ( Jobs ), Jobs[IsCompleted] = FALSE (), Jobs[TargetDate] < _today, REMOVEFILTERS ( 'Calendar' ) )`

**NARRATION:** The measures are short. Overdue counts open jobs with a target date before today, ignoring any calendar filter on the page. Due today, emergency and urgent, and breach watch follow the same pattern.

**ON SCREEN:** Code card: `Response Compliance %` with `_due` and `_met` variables; then `Has Repeat 14d` calculated column with `ALL ( Jobs[JobRef], Jobs[AssetKey], ... )` highlighted.

**NARRATION:** Response compliance counts only jobs whose target has already passed, so a job that arrived early but isn't due yet doesn't count until its target falls. First-time fix uses two helper columns: has follow-on, and has repeat within fourteen days. One technical tip: in those columns, scan named columns, not the whole table. Two columns that each scan the whole table depend on each other, and you get a circular dependency.

**[MEI ON SCREEN]** Mei at the meeting table, a printed validation table in front of her.

**MEI:** Now the habit that saves you. Before publishing, work the answers out by hand, and compare.

**ON SCREEN:** Validation table: Open 4; Overdue 1; Due today 1; Emergency and urgent 1; Response compliance 3 ÷ 4 = 75.0%; First-time fix 3 ÷ 5 = 60.0%; Repeat failure assets 1; Breach watch 1.

**NARRATION:** For engineer one: four open jobs, one overdue, one due today. Response compliance: four targets have passed, three were met, seventy-five per cent. First-time fix: five completed reactive jobs; the pump job had a repeat call a week later, and the lift job needed a follow-on. Three out of five, sixty per cent. One repeat-failure asset: the lift. One job on breach watch.

**CHALLENGER:** What about time zones? We're in the U K.

**NARRATION:** In the Power B I service, today and now run on U T C. In summer, a report opened at half past midnight still thinks it's yesterday. Convert timestamps in staging, and test at midnight and on both clock-change weekends.

---

## 7. Row-level security (8:37 to 10:12)

**ON SCREEN:** Code card: `[UPN] = USERPRINCIPALNAME ()` for role Engineer; `[SupervisorUPN] = USERPRINCIPALNAME ()` for role Supervisor. Arrow: Engineers filters Jobs.

**NARRATION:** Microsoft Power B I's row-level security restricts what each user sees. Dynamic security, which Microsoft calls the most common approach, uses the user principal name to filter the engineers table to the person signed in, and the relationship carries that filter to their jobs. Supervisors are filtered by the supervisor column instead.

**ON SCREEN:** Two phones: "eng01 sees 10 jobs", "eng07 sees 1 job". Then "sup01 sees 5 open jobs".

**NARRATION:** Test every role with view as role before publishing. Engineer seven should see one job. Their supervisor should see five open jobs across the team.

**ON SCREEN:** Warning card, yellow border, quoting Microsoft Learn: "RLS only restricts data access for users with Viewer permissions. It doesn't apply to workspace Admin, Member, or Contributor roles."

**NARRATION:** And read this line twice. Row-level security applies to viewers only. In one synthetic case, a team added all forty-three users as workspace members "to make access easier", and every engineer could see everyone's performance. Distribute through an app, as viewers, and keep the workspace for the people who build and maintain the report.

**CHALLENGER:** But engineers asked to see the team average. Doesn't security hide it?

**NARRATION:** It does, if you calculate it from secured rows. Use a small pre-aggregated table of team figures, secured by team, so engineers see the team average and never a named colleague.

---

## 8. Pages for the phone (10:12 to 11:22)

**ON SCREEN:** Phone mock-up, portrait. Top: three cards (Due today 1, Overdue 1, Emergency and urgent 1). Below: job list. Refresh stamp at the very top: "Data as of 10 Mar 2027 11:05 UTC. Use the app for live job updates."

**NARRATION:** Microsoft's guidance for mobile layouts is clear. Put the most important visuals at the top. Don't place visuals side by side, except cards, K P Is and buttons. Keep fonts at nine points or larger, and drop gridlines and legends that add nothing.

**ON SCREEN:** Six page tiles: My Work Today, My Statutory PPM, My Performance, Repeat Failures, Team Workload, Breach Watch.

**NARRATION:** Four pages for engineers: my work today, my statutory P P M, my performance, and repeat failures. Two more for supervisors: team workload, and breach watch. Each page is built in the mobile layout at the same time as the desktop one, not squeezed afterwards. On the today page, the job list is sorted by priority, then by target time, and each row shows the site, the room and the asset. One small touch engineers loved in the pilot: tapping the address opens their maps app.

---

## 9. Pilot, pitfalls and checklist (11:22 to 12:57)

**ON SCREEN:** Pilot results card (synthetic): "Today page used every morning by 7 of 8 engineers"; "Performance page: team averages added, coaching not discipline"; "Address opens in maps app".

**NARRATION:** A four-week pilot with one supervisor and eight engineers. Seven of eight opened the today page every morning. The performance page caused anxiety, so team averages were added, and everyone agreed it's for coaching, not discipline. After eight weeks across the team, in this synthetic example, real-time status updates rose from sixty-eight to eighty-three per cent. That's the real prize, because it improves every S L A report, not just this one.

**ON SCREEN:** Checklist ticks one by one; chapter bar shows "Checklist".

**NARRATION:** Built-in options evaluated. Questions and definitions first. Read-only route documented. Refresh within capacity. Star schema, one-way filters. Measures validated by hand. Time zones tested. Roles tested, viewers only. Phone layout on every page. And success measures agreed before launch, checked again after eight weeks.

**[MEI ON SCREEN]** Mei standing by the board, which shows the validation table.

**MEI:** If you do one thing, keep the validation table, and run it after every change.

---

## 10. Close and end card (12:57 to 13:45)

**ON SCREEN:** Summary slide with three takeaways: "Definitions before visuals", "Validate DAX by hand", "Viewers only, every role tested".

**NARRATION:** Definitions before visuals. Validate your dax by hand. Viewers only, and every role tested. The full article, with the data model, every measure in dax, and the validation table, is on the Sky Tecks website. Next in the series: client portals with M R I Evolution Reach.

**ON SCREEN:** End card: "Flavio Negri, Director and Chief Architect, SCAITECHS LTD", info@scaitechs.com, UK landline, pointers to "Client Portals With MRI Evolution Reach" (title only) and the full article on the website. Disclaimer: "Indicative information only. All data and figures are synthetic; the design is generic. DAX is illustrative; test it in your own model. Validate with Microsoft and MRI Software documentation and your own testing. SCAITECHS LTD accepts no responsibility for errors or for decisions based on this content. Microsoft Power BI is a product of Microsoft; MRI Evolution is a product of MRI Software; SCAITECHS LTD is independent and not affiliated with MRI Software." AI presenter notice: "Mei is an AI-generated presenter. The voice is synthetic."

**NARRATION:** Thanks for watching. The presenter and voice in this video are AI-generated. Examples are synthetic; always validate with Microsoft's and M R I Software's documentation and your own testing.

---

## Short (2 to 3 minutes) cut plan

Chapter 1 (Mei's opening and "read-only" rule, about 30 s), chapter 4 (refresh arithmetic, about 30 s), chapter 6 (validation table, about 45 s), chapter 7 (the viewers-only warning and the workspace scenario, about 30 s) and the three takeaways from chapter 10. Presenter only in the opening line and the validation line. End card with the article link.

## Reel (40 to 60 seconds) cut plan

Presenter on screen throughout: "Row-level security only applies to viewers." Then the forty-three workspace members scenario in two lines with the Microsoft Learn quote card, then "Viewers only, every role tested." End card with the article link and the AI presenter notice.

## CHANGES (peer review P4, 2026-12-21)
- Presenter changed to Mei: header, voice (Gemini Aoede), slots [MEI ON SCREEN], speaker label MEI, end-card AI notice; self-introduction now "I'm Mei, the Academy's AI presenter for data, analytics and reporting."
- Episode numbers removed from narration (title line, "In episode seven", "episode six"), the series banner and the end-card pointer (title only)
- Facts: MRI Agora assistant named as MRI's public material names it (the source page does not call it AI); dynamic RLS sentence aligned to Microsoft Learn (dynamic RLS is the most common approach; USERPRINCIPALNAME is the function it uses)
- End-card disclaimer: MRI non-affiliation line made explicit
- Code windows labelled "Illustrative, confirm for your release" in the scene plan v3.1
