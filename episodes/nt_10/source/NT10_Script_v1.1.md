---
clearance: public
title: MRI Evolution Configuration long-video script v1.1
review: narration accuracy against Article v1.0. Product facts (FSI acquisition August 2021, rename to MRI Evolution June 2022, "configured not customised", mobile apps not replicating desktop) from MRI Software and G-Cloud public pages. Screen and menu names deliberately generic. All scenarios synthetic.
version: v1.1
supersedes: NT10_MRI_Evolution_Configuration_Script_v1.0.md | 1unPTg-esdTZCYkWH75YTvZe0ezuAvgEW
date: 2026-12-21
changes_p2: "series banner and end-card pointers: episode numbers removed | Go-Live capitalised where used as a noun"
---

# MRI Evolution Configuration: Building a Clean, Supportable System Without Writing Code

**Series:** MRI Evolution and MRI Concept
**Source:** Article v1.0, "MRI Evolution Configuration" (sections 2 to 7, 9, 14 to 17)
**Target length:** 13 min 30 s (hard cap 15 min). Narration about 1,370 words at 100 to 105 words a minute, with pauses for on-screen tables.
**Voice:** Antonia, calm British female, no background noise. Same voice over slides when no presenter is on screen.
**Theme:** SCAITECHS facilities green on dark navy. Chapter bar at the bottom of every frame.
**Presenter:** Ada (AI-generated presenter, labelled as AI on screen). Challenger avatar asks the questions marked CHALLENGER.
**Presenter slots** are marked [ADA ON SCREEN]. They are rendered with free placeholders until the HeyGen clips are approved (gate G2).

## Pronunciation and text rules for this script

| Write / show | Say | Note |
|---|---|---|
| SCAITECHS | "Sky Tecks" (final S) | Never the first words of the narration. |
| MRI Evolution | "M R I Evolution" | Always in full; never "Evo" in narration. |
| MRI Software | "M R I Software" | |
| CAFM | "caff-em" | Spell out once: computer-aided facilities management. |
| FSI | "F S I" | |
| SLA | "service level" | Avoid the acronym in narration. |
| KPI | "performance indicator" | Avoid the acronym in narration. |
| PPM | "planned maintenance" | Avoid the acronym in narration. |
| Power BI | "Power B I" | |

## Chapter plan

| # | Chapter (chapter bar label) | Start | Length |
|---|---|---|---|
| 0 | Title and series banner | 0:00 | 0:12 |
| 1 | Configured, not customised | 0:12 | 1:10 |
| 2 | Nine layers, bottom up | 1:22 | 1:30 |
| 3 | Design before screens | 2:52 | 1:40 |
| 4 | Locations and reference data | 4:32 | 1:45 |
| 5 | Service levels: the weekend test | 6:17 | 1:50 |
| 6 | Roles, terminology and mandatory fields | 8:07 | 1:35 |
| 7 | Testing and change control | 9:42 | 1:30 |
| 8 | A five-year clean-up | 11:12 | 1:10 |
| 9 | Checklist, close and end card | 12:22 | 1:08 |
| | **Total** | | **13:30** |

---

## 0. Title and series banner (0:00 to 0:12)

**ON SCREEN:** House-style title slide. Series banner: "MRI Evolution and MRI Concept". Title: "MRI Evolution Configuration". Board in the London room shows the SCAITECHS logo and the topic title.

**NARRATION:** M R I Evolution configuration. How to build a clean, supportable system without writing a single line of code.

---

## 1. Configured, not customised (0:12 to 1:22)

**[ADA ON SCREEN]** Ada standing by her desk, tablet in hand; camera eases from mid-shot to close-up; AI presenter label in the corner.

**ADA:** I'm Ada, an AI-generated presenter. M R I Evolution makes a clear promise: it's configured, not customised. No programming needed. That's great news for facilities teams, and it's also how systems quietly drift into a mess nobody can explain.

**ON SCREEN:** Timeline: "Concept Evolution (FSI)" → "MRI Software acquires FSI, August 2021" → "Renamed MRI Evolution, June 2022".

**NARRATION:** A little history first. The product began as Concept Evolution, from F S I, a UK facilities software company. M R I Software acquired F S I in August twenty twenty-one and renamed the product M R I Evolution the following June. You'll still hear people call it Concept.

**ON SCREEN:** Three symptom cards: "Priority with no service level", "Two labels, one meaning", "Different form on mobile".

**NARRATION:** Administrators can rename fields, set field rules, change layouts, add workflows, reports and dashboard measures. Every change is small. Together, over five years and five administrators, they add up.

**CHALLENGER:** So is the answer to lock configuration down?

**ADA:** No. The answer is to configure deliberately. Let's see what that looks like.

---

## 2. Nine layers, bottom up (1:22 to 2:52)

**ON SCREEN:** Stacked layer diagram builds from the bottom: Organisation and structure; Reference data; Commercial rules; People and access; Assets and maintenance; Screens and terminology; Workflow and automation; Reporting and dashboards; Interfaces and mobile.

**NARRATION:** Think of configuration as nine layers. At the bottom, your organisation and location structure. Then reference data: priorities, statuses, problem codes. Then commercial rules and service levels. Then people and roles, assets and planned maintenance, screens and terminology, workflow, reporting, and finally interfaces and the mobile app.

**ON SCREEN:** Arrow up the stack labelled "Configure". Arrow down the stack labelled "Test".

**NARRATION:** Each layer depends on the ones below. So the rule is simple: configure from the bottom up, test from the top down. Change a lower layer late, and everything above it needs retesting.

**ON SCREEN:** Layers one and two glow amber: "Cheap before Go-Live, expensive after". Layers six to eight glow red: "Most change after Go-Live".

**NARRATION:** Two things follow. The bottom layers are cheap to get right before Go-Live and painful to fix afterwards, because every job and every report points at them. And the upper layers are where most change happens after Go-Live, so they need the tightest control, even though each change looks tiny.

---

## 3. Design before screens (2:52 to 4:32)

**ON SCREEN:** Workbook mock-up: tabs named for each layer, plus "Decisions" and "Change log".

**NARRATION:** The most common mistake is to open the admin screens on day one and start typing. The second is to copy an old configuration without reading it. Before any screen, write a configuration design. Usually a workbook: one tab per layer, a decisions log and a change log.

**ON SCREEN:** Four questions appear: "What and why?", "Who agreed, when?", "How will we prove it?", "Who can change it later?"

**NARRATION:** For every value, answer four questions. What do we need, and why? Who agreed it? How will we prove it works? And who can change it after Go-Live? If a priority has no service level, or a problem code never appears in a report, ask why it exists.

**ON SCREEN:** Side-by-side table of problem code designs: flat long list, flat short list, two-level, two-level plus cause at completion.

**NARRATION:** Problem codes are a good example. A flat list of a hundred and eighty codes is slow to use and reports badly. A list of three trades is fast but tells you nothing. A two-level design, trade then symptom, with the engineer recording the cause at completion, is usually the best balance.

**CHALLENGER:** Does every release support a two-level list?

**NARRATION:** Confirm that for your release. The design principle holds either way, even if you model it with two fields.

---

## 4. Locations and reference data (4:32 to 6:17)

**ON SCREEN:** Side-by-side location trees. Left: "Design A", with "Ground Floor" sitting at building level. Right: "Design B": Site, Building, Floor, Room or zone, plus external zones "EXT-CARPARK" and "EXT-ROOF".

**NARRATION:** Every job hangs from a location, so the hierarchy has to be consistent. On the left, a synthetic estate where one branch puts a floor where a building should be. The "jobs by building" report now lists "Ground Floor" as a building. On the right, the same estate with every level meaning the same thing everywhere, and car parks and roofs given their own zones. Nothing clever. Just consistent.

**ON SCREEN:** Status lifecycle: Logged, Assigned, On site, On hold, Completed, Closed, Cancelled. Clock icons on each: running, paused or stopped.

**NARRATION:** Statuses deserve special care, because that's where service level clocks start, pause and stop. Decide which statuses pause the clock, which ones the mobile app can set, and whether completed and closed mean different things. Usually they do.

**ON SCREEN:** Scenario card: "A synthetic team: one status, two meanings. Quotes and locked rooms both pause the clock."

**NARRATION:** In one synthetic example, a status called "awaiting client approval" was added for quotes, then reused for jobs waiting for access to a locked room. The contract allowed a pause for quotes, not for access. Nobody noticed until a client audit. One list, two purposes, one awkward meeting.

**CHALLENGER:** So what should they have done instead?

**NARRATION:** Keep one "on hold" status if you like, but add a reason code underneath it, and record in the decisions log which reasons pause the clock. Then add a "used by interface" flag to every list, because once a finance system maps your codes, a harmless rename becomes an interface failure.

---

## 5. Service levels: the weekend test (6:17 to 8:07)

**[ADA ON SCREEN]** Ada seated at the meeting table; board with logo and topic title in focus behind her.

**ADA:** Service levels are where configuration meets money. So let's try a quick test.

**ON SCREEN:** Card: "Urgent job, logged Friday 16:30. Target: complete in five working days. Working hours 08:00 to 18:00. Monday is a bank holiday."

**NARRATION:** An urgent job is logged at half past four on a Friday. The target is five working days. Working hours are eight to six, and Monday is a bank holiday. When is it due?

**ON SCREEN:** Table builds row by row: five calendar days, Wednesday 16:30; five working days ignoring the holiday, next Friday 16:30; five working days honouring the holiday, next Monday 16:30; fifty working hours, next Monday 16:30.

**NARRATION:** Four reasonable answers. Two of them land on the same time purely by coincidence. The contract must say which one applies, the configuration must implement it, and a test must prove it.

**ON SCREEN:** Service level design table: contract, priority, target, measured from, measured to, calendar, pauses on, reported as.

**NARRATION:** Write one row per priority and target. Measured from what, measured to what, on which calendar, paused by which statuses. Get it signed at mobilisation. When the client disputes a monthly figure, that table is your evidence, and it tells your tester exactly what to test.

**CHALLENGER:** We already have a contract running. Can't we copy its setup for the new one?

**ADA:** Copy structures, never assumptions. In one synthetic retail contract, attendance was measured from when the store reported the fault, and trading hours set the calendar. A copy would have missed both.

---

## 6. Roles, terminology and mandatory fields (8:07 to 9:42)

**ON SCREEN:** Side-by-side. Left: "140 users, hand-picked permissions; new starter copied from Sam". Right: "8 roles; new starter gets Helpdesk operator".

**NARRATION:** Grant access to roles, not to people. Eight documented roles beat a hundred and forty hand-built users every time, especially when an auditor asks who can approve invoices. Keep a role matrix, separate duties where money is involved, and test restrictions by logging in with a test account, never by reading the settings.

**ON SCREEN:** Terminology map: original label, new label, screens affected, date, approved by.

**NARRATION:** Renaming fields and menus is easy, which is exactly why it needs a terminology map. Use the contract's language, consistently. Never reuse a field for a new meaning without moving the old data. And check that the new label reaches the mobile app and the reports.

**ON SCREEN:** Mandatory field table with a "Reason recorded" column; the "Caller phone number" row turns grey; the "Asset: conditional" row highlights.

**NARRATION:** Every mandatory field slows every user, every time. Make a field mandatory only when a report, a contract clause or a downstream process needs it, and write the reason down. Otherwise you'll get full stops and "not applicable" in every record. Where a field matters only sometimes, such as an asset on breakdown jobs, prefer a conditional rule, if your release supports one natively.

---

## 7. Testing and change control (9:42 to 11:12)

**ON SCREEN:** Six test types as tiles: data-driven, boundary, role, mobile, report, interface.

**NARRATION:** Clicking around the screens catches typos, not logic. A proper test set covers each layer with data, then the boundaries: weekends, bank holidays, out-of-hours logging, re-opened jobs. Log in as every role and try something that role must not be able to do. Complete a job end-to-end on the mobile app for each job type. Compare reports with hand-calculated answers.

**ON SCREEN:** Reconciliation report mock-up: jobs by status by month, with a "before" and "after" column.

**NARRATION:** Then build one reconciliation report: jobs by status and month. Run it before and after every change. If totals move and you didn't expect them to, stop.

**ON SCREEN:** Change control strip: Request, Impact, Approve, Build in test, Test, Release, Verify.

**NARRATION:** Change control can be one row in a spreadsheet. Request, impact, approval, test, release, verify. Ask which environments you have, and whether configuration moves between them or is re-keyed by hand. That depends on your setup, so confirm it early.

**CHALLENGER:** Isn't that too much process for renaming a label?

**NARRATION:** For a label, it's a single row. The point isn't paperwork. It's that in six months someone can answer "why is this field mandatory?" without guessing.

---

## 8. A five-year clean-up (11:12 to 12:22)

**ON SCREEN:** Scenario card: "A synthetic healthcare property team: 23 statuses, 9 used. Three fields called 'Reference'. A monthly report nobody trusts."

**NARRATION:** A synthetic healthcare property team inherits a system shaped by five administrators over five years. Twenty-three statuses, nine actually used. Three fields all called some version of "reference". And a monthly report nobody trusts.

**ON SCREEN:** Five steps animate: Inventory, Design, Migrate, Retire, Reconcile.

**NARRATION:** The clean-up follows the same layers. Inventory every list and count how often each value was used last year. Agree a target design with the head of estates. Move open jobs off retired values. Retire in small batches, re-running the reconciliation report after each one. Rebuild the monthly report last, on the clean lists. For the first time, it matches the finance figures.

**CHALLENGER:** How long does something like that take?

**ADA:** Weeks, not days, and that's fine. Small batches mean every step can be checked and, if needed, undone. Clean-up is simply configuration in reverse.

---

## 9. Checklist, close and end card (12:22 to 13:30)

**ON SCREEN:** Summary slide with three takeaways: "Design before screens", "Bottom up, test top down", "Every value has a reason".

**NARRATION:** Design before screens. Configure bottom up and test top down. Give every value a reason. The full article, with the checklist, design tables and test case format, is on the Sky Tecks website. Next in the series: workflow automation and optimisation in M R I Evolution.

**ON SCREEN:** End card: "Flavio Negri, Director and Chief Architect, SCAITECHS LTD", info@scaitechs.com, pointers to the Workflow Automation and Optimisation in MRI Evolution video and the Mobilisation Toolkit video on the channel and website. Disclaimer: "Indicative information only. Examples are synthetic. Validate with vendor documentation and your own testing. SCAITECHS LTD is not affiliated with MRI Software and accepts no responsibility for errors or for decisions based on this content." AI presenter notice: "Ada is an AI-generated presenter. The voice is synthetic."

**NARRATION:** Thanks for watching. The presenter and voice in this video are AI-generated. Examples are synthetic; always validate with the vendor's documentation and your own testing.

---

## Short (2 to 3 minutes) cut plan

Chapter 1 (Ada's opening line and the three symptom cards), chapter 2 (layer diagram, "configure bottom up, test top down"), chapter 5 (the Friday bank holiday test and the four answers), and the three takeaways from chapter 9. Presenter only in the opening line.

## Reel (40 to 60 seconds) cut plan

Ada on screen throughout: "Configured, not customised. That's the promise, and it's how systems drift." Then the Friday 16:30 bank holiday card with "Four reasonable answers. Which one is in your contract?" Close on "Every value needs a reason." End card with the article link.
