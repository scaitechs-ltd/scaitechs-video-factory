# MRI Evolution Configuration: Stop the Drift Before It Starts: narration

Presenter: Ada (AI-generated presenter). Challenger: placeholder `[CHALLENGER]` voice. Read at about 150 words a minute.
Pronunciation: CAFM = "CAF-M"; SCAITECHS = "Sky Tecks"; DB2 = "D B two"; SQL SERVER = "sequel server"; PPM = "P P M"; BIRT = "birt".
Speakable numbers only; the same words appear in scenecues.md. Parts follow the old SSML split (about 2 minutes each).

## Part 1 (0:00.0 start, about 323 words, 129 s)

### 0. Hook

**ADA:** Twenty-three job statuses. Nine were used last year. Nobody could say why the other fourteen existed, or which reports still counted them. That's configuration drift, and today we'll design an MRI Evolution set-up that can't quietly turn into it.

### 0B. What you'll get

**ADA:** I'm Ada, an AI-generated presenter. We're independent of MRI Software, and this is general practice, not vendor guidance. Seven stops. Why a no-code product drifts. The nine layers and the order to build them. The location layer every job hangs from. A design workbook that answers every "why". A service level test you can do on paper. The fields that slow every user. And how to clean up a system that has already drifted, including a ten-minute monthly check that caught a response target quietly moved from four hours to eight.

### 1. Why a no-code system drifts

**ADA:** MRI Evolution promises configuration, not customisation. Administrators can rename fields, set field rules, change layouts, and add workflows, reports and dashboard measures, without writing code. That's a real strength. Every change is small. But small changes add up. Five administrators over five years, each solving that week's problem. A status added for one contract. A field renamed for one client. A rule copied because it was faster than reading the old one. None of them is wrong. Together, they're a system nobody can explain. The symptoms are always the same: two fields that seem to mean the same thing, a report that counts a status nobody uses, a rule that fires on jobs it was never meant for, and an administrator who's afraid to delete anything. The answer isn't to lock configuration down. Teams that do that end up with spreadsheets beside the system. The answer is to configure deliberately: every value has a reason, an owner and a test. That sounds like bureaucracy. In practice it's a workbook and an hour a week, and it's the difference between a system you can hand over and one you have to explain in person.

## Part 2 (2:09.2 start, about 264 words, 106 s)

### 2. Nine layers, built bottom up

**ADA:** Think of the configuration as nine layers, each depending on the ones below. At the bottom, the organisation and location structure. Then reference data: priorities, statuses, problem codes. Then commercial rules and service levels. Then people and roles. Then assets and planned maintenance. Then screens and terminology. Then workflow. Then reporting. And on top, interfaces and the mobile app. The rule is simple. Configure from the bottom up, and test from the top down. Change a bottom layer late and everything above it needs retesting, because every job, every report and every interface points at it. The bottom three layers are cheap before Go-Live and expensive afterwards. The top layers are where most change happens later, so they need the tightest control, even though each change looks tiny.

### 3. Locations: the layer every job hangs from

**ADA:** Let's start at the bottom, because every job, every asset and every planned visit hangs from a location. The rule is boring and it matters: every level means the same thing everywhere. Site, then building, then floor, then space. In a synthetic estate, one branch put a floor where a building should be, and the "jobs by building" report proudly listed Ground Floor as a building. Car parks, roofs and external areas need their own zones too, or they end up hanging from whichever building was typed first. Nothing clever. Just consistent. Four checks before Go-Live. Every level means one thing. External areas have zones. No two children of the same parent share a name. And codes stay stable while names are allowed to change, because reports and interfaces join on codes, and people read names.

## Part 3 (3:54.8 start, about 193 words, 77 s)

### 4. The design workbook

**ADA:** The most common mistake is to open the admin screens on day one and start typing. The second is to copy an old configuration without reading it. Before any screen, write a configuration design. Usually a workbook: one tab per layer, a decisions log and a change log. For every value, answer four questions. What do we need, and why? Who agreed it? How will we prove it works? And who may change it after Go-Live? If a value has no reason, it doesn't go in. And if nobody will own its changes after Go-Live, it doesn't go in either. Problem codes show why this matters. A flat list of a hundred and eighty codes is slow to use and reports badly. Three trades is fast but tells you nothing. Two levels, trade then symptom, with the engineer recording the cause at completion, is usually the best balance. If your release can't hold two levels in one list, model it with two fields. The design holds either way. One column worth adding to every list: used by interface. Once a finance system maps your codes, a harmless rename becomes a failed interface overnight.

## Part 4 (5:12.0 start, about 302 words, 121 s)

### 5. The weekend test

**ADA:** Service levels are where configuration meets money. So here's a test you can do on paper. An urgent job is logged at quarter to six on a Friday evening. The target is four working hours. Working hours are eight to six. Monday is a bank holiday. When is it due? Three set-ups, three answers. With a round-the-clock calendar, it's due at quarter to ten on Friday night. With working hours but no bank holidays, quarter to twelve on Monday. With working hours and the bank holiday, quarter to twelve on Tuesday.

**[CHALLENGER]:** So which one is right?

**ADA:** The one the contract says. Write one row per priority and target. Measured from what: logging, or acknowledgement? Measured to what: attendance, or fix? On which calendar? Paused by which statuses and reasons? Get that table signed at mobilisation. When a client disputes a monthly figure, it's your evidence, and it tells your tester exactly what to test. Then prove it in the system: log a test job at quarter to six on a Friday before a bank holiday, and check the due time it shows. If it says Friday night or Monday, the calendar is wrong, whatever the configuration screen appears to say. Do it once for every priority and every calendar, and keep the screenshots with the signed table.

**[CHALLENGER]:** We already run another contract. Can't we copy its set-up?

**ADA:** Copy the structure, never the assumptions. A retail contract may measure attendance from when the store reported the fault, on trading hours, not office hours. A copy would miss both, and nobody would notice until the first disputed month. So copy the workbook layout, the test set and the role matrix from your other contract, then fill every row again from the new contract's schedules, line by line, with the new client in the room.

## Part 5 (7:12.8 start, about 305 words, 122 s)

### 6. Statuses, roles and the fields people hate

**ADA:** Statuses need special care, because that's where the clock starts, pauses and stops. A common drift: a status called awaiting client approval is added for quotes, then reused for jobs waiting for access to a locked room. The contract allows a pause for quotes, not for access. Nobody notices until a client audit. The fix is a single on-hold status with a reason code underneath, and a line in the decisions log saying which reasons pause the clock. Then access. Grant it to roles, not to people. Eight documented roles beat a hundred and forty hand-built users, especially when an auditor asks who can approve invoices. Separate duties where money is involved. And test restrictions by logging in with a test account for each role, never by reading the settings. Settings tell you what someone intended. A test login tells you what actually happens. Keep one test account per role for the life of the contract, review the role matrix every quarter, and remove leavers on the day they leave, not at the next audit. Now the fields people hate. Every mandatory field slows every user, every time. If a field adds forty seconds to a job, and you log thirty thousand jobs a year, that's about three hundred and thirty hours of typing, and much of it will be full stops and "not applicable". Make a field mandatory only when a report, a contract clause or a downstream process needs it, write the reason down, and prefer a conditional rule where your release supports one. Last, terminology. Renaming labels is easy, which is exactly why it needs a map. Use the contract's language, consistently, on screens, on the mobile app and in reports. And never reuse a field for a new meaning without moving the old data first, or last year's figures quietly change.

## Part 6 (9:14.8 start, about 388 words, 155 s)

### 7. Change control and clean-up in reverse

**ADA:** Change control doesn't have to be heavy. One row in a spreadsheet: request, impact, approval, test, release, verify.

**[CHALLENGER]:** Isn't that too much process for renaming a label?

**ADA:** For a label, it's one row. And one report protects every change: jobs by status and month. Run it before and after each release. If a total moves and you didn't expect it to, stop. Then keep a small test set that covers the boundaries: a job logged at the weekend, one on a bank holiday, one out of hours, a reopened job, and one job of each type completed end to end on the mobile app. Log in as every role and try something that role must not be able to do. Ask early which environments you have, and whether configuration moves between them or is re-keyed by hand, because that decides how much testing you need. And if you've inherited the twenty-three statuses from the opening, clean up in the same layers, in reverse. Count how often each value was used last year. Agree a target design with the head of estates. Move open jobs off the values you'll retire. Retire in small batches, re-running the reconciliation report after each one. Rebuild the monthly report last, on the clean lists. Retire values by making them inactive, or by whatever retirement your release supports, not by deleting them, so old jobs still show what they were, and history reports still add up. In a synthetic healthcare property team, that took weeks, not days, and that was fine, because small batches meant every step could be checked and, if needed, undone. Twenty-three statuses became nine. Three fields that were all called some version of "reference" became one. And for the first time, the monthly report matched the finance figures. One habit keeps it that way. Once a month, export each controlled list, statuses, priorities, problem codes, service level targets and roles, to a dated file, and compare it with last month's. Any difference without a matching row in the change log is drift caught in the act. In the synthetic team, the first comparison found six unlogged changes. One was a priority whose target had moved from four hours to eight, and it had quietly flattered the response figures for two months. Ten minutes a month, and the workbook stays true.

## Part 7 (11:50.0 start, about 96 words, 38 s)

### 8. Close

**ADA:** Pin these four to the front of the workbook. Configure bottom up, test top down. Every value gets a reason, an owner and a test. Service levels are a signed table, not a setting. And one reconciliation report guards every change. The article on the Sky Tecks website has the workbook layout, the service level table and a test set you can copy. Next, we build on this foundation: the rules, escalations and notifications that run on top of it.

**ADA:** Thanks for watching. The presenter and voice are AI-generated. Always check behaviour on your own release.


**Total:** 1871 spoken words, about 12:28.4 of speech, 12:53.2 with chapter wipes and the 20 s end card (cap 15:00).
