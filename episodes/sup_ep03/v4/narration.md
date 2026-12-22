# Worked Example: A Month-End KPI Failure in MRI Evolution and Microsoft Power BI - narration

Presenter: Ada (AI-generated presenter). Challenger lines use the placeholder voice 'Challenger' (no voice chosen).
Words: 1824. Estimated runtime at 150 wpm incl. 20 s end card: 12:35.
Written forms are shown (captions); the SSML step speaks them (DB2 as 'D B two', SCAITECHS as 'Sky Tecks', CAFM as 'CAF-M').


## Part 1  (395 words, about 2.6 min)

### 0. Hook
**Ada:** Forty-one per cent. Last month it was ninety-four. The board meets at ten tomorrow morning.
**Ada:** And every screen in the system is working.

### 0B. Roadmap
**Ada:** I'm Ada, an AI-generated presenter. This is a synthetic worked example, start to finish: the first call, the cause, the arithmetic that proves it, and the changes that stop it happening again.
**Ada:** We'll protect the deadline, follow level one, find the missing target, prove it with read-only queries, check the arithmetic, release a reconciled figure, and fix the root cause. There are two causes, and the second is one most teams would miss.

### 1. Protect the deadline
**Ada:** Our synthetic setting is the in-house property team of a retail group with a hundred and eighty stores. Repairs and planned checks run in MRI Evolution.
**Ada:** Month-end is when the system is judged by people who never log in.
**Ada:** Here, every night, an extract feeds a Microsoft Power BI model, and on working day two a property performance pack goes to the operations board, for its meeting on day three. Its headline measure: tasks completed within target. Reports like this are fragile by design. They join tasks, stores, categories and targets, some of those lookups live outside the platform, and they run against a fixed date.
**Ada:** The usual range is ninety-two to ninety-six. This morning, the head of property operations opens the pack and sees forty-one.
**Challenger:** The board sees it tomorrow. Surely that's a P1?
**Ada:** It's a P2. The platform works and stores are being looked after normally. But a key deliverable is failing on its due date, with no acceptable workaround. That's the textbook P2, and the reason goes on the ticket.
**Ada:** A good P2 response splits into two tracks in the first hour. On the deadline track, the head of property sends the board secretary a three-sentence holding message. On the diagnosis track, support finds the cause with no pressure to publish a guess.
**Ada:** One figure is being validated against the source system. The pack will follow this afternoon. Nothing is needed from the board. It names no cause, because none is known yet.
**Ada:** And both tracks agree one decision point, at one o'clock.
**Ada:** At one, the service owner chooses: release a reconciled pack, or release it with that measure clearly marked as under review. What the decision point prevents is the worst outcome: a rushed number at eleven that has to be corrected again at four.


## Part 2  (329 words, about 2.2 min)

### 2. Level one in thirty-five minutes
**Ada:** Level one made four useful moves in thirty-five minutes.
**Ada:** First, rule out the obvious. Refresh history showed a successful scheduled refresh at fourteen minutes past two.
**Ada:** So this wasn't a refresh failure.
**Ada:** Second, collect evidence into a log: a screenshot of the measure with its filters visible, the refresh entry, and last month's issued pack at ninety-four point six per cent.
**Ada:** Third, ask what changed. The answer came straight back.
**Ada:** On the first of the month, the team had moved its escape-route checks off paper and into MRI Evolution, as a new task category. Three checks a week, in every store.
**Ada:** Notice what level one didn't do: it didn't try to fix anything. Fourth, route it, with that new category in the very first line of the ticket. The next person reads the first line and decides where to look. Put the clue there. The evidence log travels with the ticket, and later becomes the appendix of the root cause note.

### 3. The missing target
**Ada:** Level two checked the platform first. The new category was set up correctly, tasks were raised and completed, and most were finished well inside their time.
**Ada:** So level three opened the semantic model. Each task's target comes from a lookup table of categories and target hours, kept by hand by the reporting team, outside the platform. The new category wasn't in it.
**Ada:** So its tasks had no target, and the measure compared hours taken with a blank.
**Ada:** A blank target behaved like zero, so every one of those tasks counted as late.
**Ada:** The robust pattern keeps a missing target blank, leaves that task out of the percentage, and counts it separately, where everyone can see it. Test your own measures with a category that has no target, because blank handling depends on the expression and the data types.
**Ada:** And notice: the refresh succeeded.
**Ada:** A refresh is like a delivery arriving on time. It proves the data turned up. It doesn't prove the logic still fits what turned up.


## Part 3  (332 words, about 2.2 min)

### 4. Read-only proof
**Ada:** Level three proved the cause with three read-only queries on the nightly reporting copy, never the live system, so diagnosis could never make anything worse. The first rebuilt the headline with separate counts: completed, within target, no target, and awaiting approval. The second listed categories with no matching target. One row: the new category, two thousand three hundred tasks.
**Ada:** Note the range: from the first, up to but not including the next first.
**Ada:** That half-open range means a task completed at eleven fifty-nine on the last evening is never lost, whatever the time format. The article shows it for SQL SERVER, ORACLE and DB2.
**Ada:** The third found something else. A hundred and forty-six completions in the old categories, all finished on the last day of the month, were approved by area supervisors between eight and ten on the due date. The extract ran at two. The model only scores approved tasks as within target.

### 5. Why 94 became 41
**Ada:** Now the arithmetic, because a cause should explain the whole gap, not just its direction. The month had four thousand three hundred and fifty completed tasks. The old categories had two thousand and fifty, and nineteen hundred and thirty were within target. That's ninety-four per cent, which is normal.
**Ada:** Add two thousand three hundred tasks scored as failures, and the same nineteen hundred and thirty out of four thousand three hundred and fifty is about forty-four per cent.
**Ada:** Take away the hundred and forty-six that weren't yet approved, and seventeen hundred and eighty-four out of four thousand three hundred and fifty is forty-one per cent. Exactly the figure on the dashboard.
**Ada:** And the new checks themselves were fine: two thousand one hundred and sixty-five of the two thousand three hundred were within target, also about ninety-four per cent.
**Challenger:** Once you've found the cause, why bother with the arithmetic?
**Ada:** Because if the numbers hadn't closed, there'd be a second problem still hiding, and the corrected pack would be wrong again. Here, two causes explain every point of the gap.


## Part 4  (196 words, about 1.3 min)

### 6. Reconcile, then release
**Ada:** Before touching anything, the head of property confirmed the target for escape-route checks in writing. That gave level three the authority to change a lookup behind a board measure.
**Ada:** The lookup was updated, the extract was run again to pick up the late approvals, the model was refreshed, and the measure read ninety-four point one per cent: four thousand and ninety-five out of four thousand three hundred and fifty.
**Ada:** But it still wasn't released.
**Ada:** First came three checks. A: a direct count from the reporting store. B: the Power BI measure after the refresh. C: the old categories compared with their usual behaviour. A and B matched exactly, C showed nothing else had moved, and the no-target count was zero. Why three? A and B prove the model matches the source. C proves the fix didn't move anything it shouldn't have.
**Ada:** The pack went out at three, with a correction note of five plain sentences. The figure was corrected. A new task category hadn't been added to the report's target table. It now has the agreed target. All figures are reconciled with the source system. And a check has been added so it can't recur unnoticed. The note names no person and blames no system.


## Part 5  (233 words, about 1.6 min)

### 7. Root cause and the health panel
**Ada:** The fix closed the ticket. The root cause actions stop the next one. Five whys led to two causes: the change checklist had no reporting step, and nothing on the report showed tasks without a target.
**Ada:** So: add "update reporting lookups" to the change checklist for new categories, sites and cost centres. Derive targets from the platform's own configuration where your release lets you. Close supervisor approvals by the end of working day one, and run the final refresh after that. And send refresh alerts to a group mailbox. Power BI notifies the model owner by default and lets you add recipients; an owner mailbox nobody reads defeats it.
**Ada:** Above all, add a small data health panel to page one of the pack. Tasks with no target. Tasks on unknown stores. Completions awaiting approval. Negative durations. Last refresh time. Rows against last month. Green means the headline is probably right. Red means nobody sends the pack until someone has looked.
**Ada:** Where a hand-kept lookup can't be removed yet, put it on a register: which report uses it, where the true values live, which event must trigger an update, who owns it, and when it was last checked.
**Challenger:** Would that panel actually have caught this one?
**Ada:** By the fifteenth it would have read eleven hundred and forty tasks with no target, and rising. Two weeks before the deadline, instead of the morning of it.


## Part 6  (339 words, about 2.3 min)

### 8. Three months later
**Ada:** Three months later: no corrections issued, the pack out on working day two every month, and the hand-kept lookups down from four to two.
**Ada:** The panel went red once, at the rehearsal on the twenty-fifth, for a newly opened store. It was fixed before month-end and never reached the board.
**Ada:** Month-end now runs to a short runbook. A rehearsal on the twenty-fifth. Categories and stores compared with every lookup. Approvals closed by the end of working day one. The final refresh and checks early on day two, and release the same day. And a ten-minute review after the board has met.
**Ada:** And for any wrong number, ask the same eight questions in the same order. Did it refresh? Is the row count plausible? Do totals match a direct count from source? Is every reference value matched? Did reference data change? Did the report change? Are dates and time zones consistent? And is it wrong for everyone? Here, question four found it. Without an order, people start at question six and read every measure in the model.
**Ada:** The same pattern appears wherever a hand-kept list sits between the platform and a report: a store missing from a region list buried in a stored procedure, or response times that double when the clocks change because two date columns use different time zones.

### 9. Close
**Ada:** So: a successful refresh can still be wrong. Every hand-kept lookup needs an owner and a trigger in the change process. Put a health panel on page one. Close the month before the final refresh.
**Ada:** And reconcile before you release a corrected figure.
**Ada:** One thing to try this week: list every hand-kept lookup behind your board reports, and give each one an owner. The article has the queries for SQL SERVER, ORACLE and DB2, the month-end runbook and the lookup register.
**Ada:** Next: five wrong records that turned out to be six hundred and twelve.
**Ada:** Thanks for watching. Ada and her voice are AI-generated, and every example is synthetic. SCAITECHS is independent and not affiliated with MRI Software or Microsoft.

