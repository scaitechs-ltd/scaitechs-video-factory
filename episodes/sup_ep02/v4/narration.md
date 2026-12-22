# Hypercare After a CAFM or EAM Go-Live: Design It Before You Need It - narration

Presenter: Ada (AI-generated presenter). Challenger lines use the placeholder voice 'Challenger' (no voice chosen).
Words: 1833. Estimated runtime at 150 wpm incl. 20 s end card: 12:38.
Written forms are shown (captions); the SSML step speaks them (DB2 as 'D B two', SCAITECHS as 'Sky Tecks', CAFM as 'CAF-M').


## Part 1  (307 words, about 2.0 min)

### 0. Hook
**Ada:** Week seven after Go-Live. The budget's gone. The build team's gone. Three P2s are still open.
**Ada:** And someone asks: "Are we out of hypercare?" Nobody can answer.

### 0B. Roadmap
**Ada:** I'm Ada, an AI-generated presenter. Nobody can answer because nobody wrote down what "out" means. Today, how to design hypercare before Go-Live, so that question has an answer.
**Ada:** What hypercare is for. Exit criteria you can actually score. Baselines. The morning check, with one tolerance. Who decides what. People and vendors. And five questions to ask before you sign. By the end, that week-seven meeting will take five minutes.

### 1. What hypercare is for
**Ada:** Testing proves a system can work. The first weeks of live running prove whether it does, under real load, real calendars and real people.
**Ada:** Data meets real workloads. Interfaces meet volumes they never saw in testing. Scheduled jobs meet real shifts. Users find paths nobody scripted. And reports meet a full month of live data for the first time.
**Ada:** Hypercare is the planned period of extra support that covers that window. It isn't an extension of the project, and it isn't where the enhancements cut from scope finally get built. Every hour spent on one of those is an hour not spent on stability.
**Ada:** How long? Typically several weeks, and long enough to include one full month-end.
**Ada:** Keep three things apart. Hypercare is extra support with the build team on hand. Warranty is the vendor or partner fixing defects they own, often on a different clock. And steady state is your normal service, with normal service levels. Write the boundaries down, with an owner for each.
**Ada:** And give hypercare its own entry criteria. Exit criteria signed. Baselines captured. The morning check rehearsed at least once in the final test cycle. The rota and contact list published. And the known issues from testing written down, so nobody rediscovers them as new tickets.


## Part 2  (337 words, about 2.2 min)

### 2. Exit criteria you can score
**Ada:** Microsoft's implementation guide gives good example exit criteria. No critical issues. Key processes running efficiently. Service levels met. And a support team that can resolve most issues without extra help.
**Ada:** They're the right ideas. But "running efficiently" can't be scored on a Thursday afternoon. Each criterion needs a number, a period, and a place the evidence comes from.
**Ada:** So write them like this. No open P1 or P2 for ten consecutive working days. Every interface at or under half a per cent errors, every working day, for ten working days. The first month-end issued on time and reconciled three ways: platform, reports and finance. And level one resolving at least sixty-five per cent of tickets for two weeks, with runbooks and the knowledge base accepted by the team taking over.
**Ada:** Then the service owner signs them before Go-Live. That signature turns the exit meeting into a check of evidence, not a negotiation.
**Ada:** Here's how scoring works in practice. The interface criterion needs ten working days in a row with every interface at or under half a per cent.
**Ada:** In this synthetic log, day six hit zero point six per cent on the finance interface. That's red, so the count restarts. On day fourteen, the count stands at eight. The criterion isn't met yet, and everyone can see exactly when it could be: two more clean days, so day sixteen at the earliest. The steering group can plan the exit meeting for that week.
**Ada:** One red day resets the count. No arguments.
**Ada:** And decide the rules for a mixed result now. All met: exit. Partly met: either exit with named conditions, owners and dates, or extend by one week with a new end condition. What you mustn't do is exit and quietly ignore the "partly" lines.
**Challenger:** Wouldn't a fixed end date be simpler?
**Ada:** Plan a date, by all means, and resource to it. But exit on evidence. Panorama Consulting lists hypercare that drags on as a real risk: costs rise and nobody is clearly accountable. Criteria fix both.


## Part 3  (459 words, about 3.1 min)

### 3. Baselines
**Ada:** Without baselines, nobody can prove whether the data has drifted.
**Ada:** At cutover, capture counts and totals for every object that matters: sites, locations, assets, active schedules, open work, people, stock and open order values.
**Ada:** After that, any movement nobody can explain becomes a ticket.
**Ada:** For example: eighteen thousand nine hundred and fifty assets at cutover, eighteen thousand eight hundred and ninety on day four. Sixty fewer. Forty-eight are disposals logged by users. Twelve nobody can explain. Those twelve are a ticket, today, while the trail is fresh.
**Ada:** One practical tip: run the baseline queries on day one as well as at cutover, so the queries themselves are proven before you rely on them.

### 4. The morning check, with one tolerance
**Ada:** Design the morning check now: what runs before users arrive, who runs it, and what turns each line red. Interface errors. Scheduled jobs, including maintenance generation. Overnight loads. Counts against the baseline. Report refreshes. New tickets against the forecast.
**Ada:** Pick one interface tolerance and use it everywhere: in the check, in the exit criteria, in the reports. Here it's half a per cent. Errors divided by messages, per interface, per day. Twelve errors in four thousand messages is zero point three per cent: amber, inside tolerance.
**Ada:** Green is under a tenth of a per cent. Amber up to half a per cent. Red above that, or any error at all on a sequential queue, because one failed message there holds up everything behind it.
**Ada:** Name where each person looks. In Maximo and Maximo Application Suite, that's the integration framework's message reprocessing application. In MRI Evolution, it's the import and export logs your release provides. Same check, different screen.
**Challenger:** So if it's amber, it can wait?
**Ada:** Not always. A synthetic logistics company saw zero point four per cent errors on its parts interface on day three. Amber. But every error came from one depot, where new bin codes didn't match. So add one rule: amber with a pattern is a ticket.
**Ada:** Reports need the same attention. Microsoft Power BI pauses scheduled refresh on a model nobody has visited for two months, and switches it off after repeated failures, telling only the owner. So, at cutover, move ownership to a monitored service account.
**Ada:** The check feeds a fifteen-minute stand-up focused on decisions, not status. Then a daily note, at the same time every day: what was checked, what turned red, what's fixed, what's open, and when the next update is.
**Ada:** And watch trends, not single days. Open P1 and P2 tickets. The share of "how do I" questions. Level one resolution. The reopen rate. And the interface error rate against that same half per cent line. If open issues aren't falling by the end of week two, something structural is wrong, and it goes to the steering group.


## Part 4  (276 words, about 1.8 min)

### 5. Decision rights
**Ada:** Eight o'clock on day two, a data fix is ready. Who approves it? If you're deciding that on day two, you're already late.
**Ada:** Write down who recommends and who decides. Pausing an interface. A small data fix. A large one. Accepting a known issue. Extending hypercare.
**Ada:** And define what a known issue is: impact, workaround, owner and review date. Without an owner and a date, it isn't a known issue. It's a forgotten one.
**Ada:** A standing rule for small fixes saves days. Under an agreed number of records, say fifty, with a tested script and a backup, the hypercare lead approves and reports it at stand-up. Above it, the service owner decides.
**Ada:** Both still need a reconciliation.
**Ada:** In regulated settings, go further. At a synthetic laboratory, calibration due dates came out a week late after Go-Live. The correction needed quality assurance approval and before-and-after evidence, exactly like a validated change. Plan that route before Go-Live, not when the first problem appears.
**Ada:** The same goes for change. Agree an emergency lane in your change process now.
**Ada:** It's faster, not looser: evidence, a test on a copy, approval by the named decider, a backup, and a log entry with a reconciliation. Hypercare is when people are tempted to skip steps, so that lane has to be quick enough that nobody wants to.
**Ada:** And put the first month-end into the plan as an event, with its own decisions. A rehearsal date on month-to-date data. Who reconciles platform, reports and finance. Who stays on hand through the close. And a small data health panel on each key report, counting records with no target or unknown category. It should read zero.


## Part 5  (227 words, about 1.5 min)

### 6. People and vendors
**Ada:** The people who built the configuration and migrated the data must stay, at least for the first fortnight, when data questions arrive fastest. And the steady-state support lead joins on day one, not on the day of handover.
**Ada:** Keep the team small, with clear roles: a hypercare lead, functional, technical and data leads, a reporting lead who ramps up towards month-end, and that steady-state lead. Give every role a named deputy, because nobody can be on call for six weeks straight.
**Ada:** Book them in writing, or, as Microsoft's guide warns, they drift to the next phase.
**Ada:** Then read your vendor's small print.
**Ada:** MRI's published service definition for Evolution offers early life support for a defined period, so get the length in writing. End-user training is excluded unless added by change control, and the standard approach is train-the-trainer. Plan for that, or week one fills with "how do I" questions.
**Ada:** The cheapest answer is a super user on every site or shift, trained before Go-Live, with a direct line to the hypercare team. They answer most "how do I" questions where they happen, and pass the rest on as clean tickets.
**Ada:** And if you're leaving Maximo seven point six point one, remember IBM's base support ended in September twenty twenty-five. Plan hypercare, the old system going read-only, and the end of the old support contract as one timeline.


## Part 6  (227 words, about 1.5 min)

### 7. Five questions before you sign
**Ada:** The pitfalls are predictable, and Panorama's checklist names most of them. Unclear ownership. Every ticket marked critical. Lots of tickets and meetings mistaken for control. Slow data fixes. And hypercare that drags on.
**Ada:** Each one has a fix you can decide now. An owner per business process. Priorities tied to impact. Trends, not ticket counts. A standing rule for small data fixes. And scored exit criteria.
**Ada:** So, before you sign the plan, ask five questions. Which month-end does it cover? Who decides the exit? Who approves a data fix at eight on day two? Which checks run every morning? And on which day does the support team start taking live tickets?
**Ada:** If any answer is "we'll work it out later", the plan isn't ready.

### 8. Close
**Ada:** So: exit criteria with numbers, signed before Go-Live. One tolerance, used everywhere. And decision rights written down before anyone needs them.
**Ada:** Back in week seven, that meeting takes five minutes: four lamps, four answers.
**Ada:** The article has the health-check sheet, the decision-rights table and the exit scorecard.
**Ada:** If you only do one thing this week, write the four criteria with numbers, and get them signed.
**Ada:** Next: a month-end KPI that fell from ninety-four to forty-one per cent.
**Ada:** Thanks for watching. Ada and her voice are AI-generated, and every example is synthetic. SCAITECHS is independent and not affiliated with MRI Software, IBM or Microsoft.

