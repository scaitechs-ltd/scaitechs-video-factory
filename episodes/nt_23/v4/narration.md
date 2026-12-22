# From Start Centers to Power BI: What the Backlog Was Last Tuesday: narration

Presenter: Mei (AI-generated presenter). Challenger: placeholder `[CHALLENGER]` voice. Read at about 150 words a minute.
Pronunciation: CAFM = "CAF-M"; SCAITECHS = "Sky Tecks"; DB2 = "D B two"; SQL SERVER = "sequel server"; PPM = "P P M"; BIRT = "birt".
Speakable numbers only; the same words appear in scenecues.md. Parts follow the old SSML split (about 2 minutes each).

## Part 1 (0:00.0 start, about 314 words, 126 s)

### 0. Hook

**MEI:** Your Start Center says four hundred and twelve open work orders. Now tell me what it said last Tuesday. It can't. It only knows right now. Today, how to move Maximo Start Centers into Maximo Application Suite and Power BI, keeping what people act on every morning, and finally giving them history.

### 0B. What you'll get

**MEI:** I'm Mei, an AI-generated presenter for data and reporting. Seven stops. What a Start Center actually does for people. A three-way sort for every portlet. The new landing page in Maximo Application Suite nine. Adding history in Power BI. The real-time trap that brings the old load problem back. What to do when the same number shows two values. And how to roll it out without a revolt.

### 1. What a Start Center really is

**MEI:** Every Maximo estate has a Start Center story. It began with a sensible template per role. Ten years later there are forty variants, some built for people who left long ago, and a few portlets nobody dares remove, because nobody remembers who asked for them or why. Look at what's on one. Workflow assignments. Result sets, which are saved queries showing live lists. KPI tiles. Favourite applications. A bulletin board. It's three different jobs on one page: things to act on, things to watch, and things people wish they could analyse. The trouble is that a Start Center does the first job well, the second job adequately, and the third job not at all, because it has no memory. And it has a cost. Every result set portlet runs its query when the page loads, against the live database, whether or not anyone reads it that morning. In a synthetic estate, six hundred people logging in around nine on a Monday fired thousands of portlet queries in a few minutes. Saving a work order slowed down exactly when the week's planning started. Nobody connected the two, because each portlet looked harmless on its own.

## Part 2 (2:05.6 start, about 247 words, 99 s)

### 2. Act, watch or analyse

**MEI:** So before moving anything, sort every portlet into one of three lanes. Act: lists people work from, like my assignments, or emergency work not yet accepted. Those stay inside Maximo, because the user clicks straight into the record and does the work there. Moving an action list into a separate reporting tool just adds a click and a delay. Watch: single numbers with a target, like overdue PMs, checked every morning. Those become dashboard cards. Analyse: anything where the question is how has this changed, or how does this site compare. That's Power BI, because answering it needs history and comparison, and that's what Power BI does well. Here's what that sort looked like in practice. In a synthetic estate with forty Start Center templates and three hundred and eighty portlets, a hundred and forty-seven were duplicates of each other, and a hundred and twenty-five more showed things nobody looked at. Sixty-one stayed as action lists, thirty-eight became dashboard cards, and the analysis questions collapsed into nine Power BI pages.

**[CHALLENGER]:** Can't we just keep the Start Centers as they are?

**MEI:** Some of them won't survive the move. Practitioners moving to Maximo Application Suite report that Start Center tricks and classic toolbar customisations may need redesign. So you'll touch them anyway. It's cheaper to sort them once than to rebuild forty variants faithfully, and the sort is the moment to ask each team what they actually look at. The answer is usually three or four things, not fifteen.

## Part 3 (3:44.4 start, about 226 words, 90 s)

### 3. The landing page in Maximo Application Suite 9

**MEI:** In Maximo Application Suite, IBM's Operational Dashboard is described as a modernised landing page, similar to the Start Center. It's where the act and watch lanes go. It's built from cards rather than portlets, and each card can be shown or hidden by security group, so one page can serve several roles without forty copies. Here's one tile in three lives. On the Start Center, it's a number. On the dashboard, it's a KPI card with a target and a trend since the last refresh. In Power BI, it becomes a line, with every day's value behind it. For the act lane, work queues replace most result-set portlets, with search, filters and download built in, and there's a card for workflow assignments due soon. For the watch lane, KPI cards show the value, the target and the trend. Schedule their refresh with the KPI cron task, so a morning number isn't last week's. And check visibility: a work queue tied to a person group doesn't appear by default, even for its members. A member has to add it from the card gallery, and people outside the group can't see it. One small trap. A KPI that's never refreshed looks exactly like a KPI that's fine. Set the schedule, and teach people to glance at the last refreshed time. A KPI that refreshes every morning at six, before anyone logs in, also costs nothing at nine o'clock, which is exactly the load problem we started with.

## Part 4 (5:14.8 start, about 365 words, 146 s)

### 4. History in Power BI

**MEI:** Now the analyse lane, and last Tuesday's backlog. Maximo stores the current state. To see history, you have to keep it. The simplest way is a nightly snapshot. Every night, read the numbers from the replica and write one row per KPI, per site, to a separate reporting database, with the date and the value. Keep it small: a few dozen KPIs, a few dozen sites, one row each per night, which is a few thousand rows a day. After ninety days you have a trend. After a year, you have seasonality, and you can finally answer whether this winter's backlog is worse than last winter's. If your Maximo status history is complete, you can even rebuild the past few months from it, so the trend doesn't have to start on the day you go live. But copy the definition, not just the number. Maximo's KPI definitions hold the query behind each KPI, along with its target. Export them, document them in plain words, and build the Power BI measure from the same logic, not from someone's memory of what the tile meant. Then the dashboard card and the Power BI page are two displays of one definition, not two definitions that happen to share a name. And here's what it buys you. Last Tuesday, four hundred and thirty-eight. The dip in week six, when a new contractor started. The target line, and how long the backlog has sat above it. None of that was visible on the Start Center. And the same snapshot table answers the questions managers actually ask in reviews: are we getting better, is this site different, and did the change we made in March work? Two details make the snapshot trustworthy. First, make it safe to rerun. Delete today's rows for each KPI before inserting them, so a job restarted after a failure doesn't count the day twice. Second, store the definition version with every row. When a definition changes in June, the trend shows a marked break with a note, not a mysterious step that someone spends a week explaining. And alert on silence. If last night's rows are missing, the job failed, and the page should say so before anyone reads a flat line as good news.

## Part 5 (7:40.8 start, about 164 words, 66 s)

### 5. The real-time trap

**MEI:** Somebody, usually in the first demo, will ask for the Power BI pages to be real time. It sounds reasonable, and it's worth understanding why it usually isn't.

**[CHALLENGER]:** Why not point Power BI straight at production with DirectQuery? Then it's always live.

**MEI:** Because that's the Start Center problem, rebuilt. DirectQuery sends a query to the source for every visual, on every click. Point it at the production Maximo database, and you've moved the Monday morning spike into Power BI, with more users and fancier visuals. Import from a replica or a warehouse instead, nightly for trends, hourly if a page really needs it. Ask what decision the page supports, and how quickly that decision is made. A weekly review doesn't need data that's five minutes old. It needs data that's right, and the same for everyone in the room. And the things that genuinely must be live already have a home: the act lane, inside Maximo. Live work belongs where the work is done.

## Part 6 (8:46.4 start, about 180 words, 72 s)

### 6. Two numbers, one truth

**MEI:** The day you go live, someone will hold up a dashboard card saying four hundred and twelve and a Power BI page saying three hundred and ninety-one. Don't argue about which one is right. Check four things, in this order. The status list: does one include work awaiting approval? The refresh time: one is from this morning, one from last night. Security and site filters: is one person seeing fewer sites? And child work orders: does one count tasks as separate jobs? In our synthetic case, the twenty-one difference was work awaiting approval, counted on the card and excluded in Power BI. Neither was wrong. They answered two different questions under one name, which is the most common reason two good reports disagree. Fix it at the definition, sign it, and let both displays read the same rule. Then print the as of time on every Power BI page, so nobody compares this morning with last night again. Keep a short list of these signed definitions where everyone can read it, and point to it whenever a number is challenged.

## Part 7 (9:58.4 start, about 236 words, 94 s)

### 7. Rolling it out, role by role

**MEI:** The technology is the easy part. The hard part is that people have looked at the same Start Center every morning for years, and they know exactly where their numbers are. So roll out one role at a time. Start with a role that has a strong opinion and a manageable size, such as maintenance supervisors, because if they're happy, everyone else hears about it. Build their new landing page and their Power BI pages. Run both side by side for two weeks, and ask a simple question every few days: what did you look for and couldn't find? Fix those gaps, switch that role, and move on. Leave the old Start Center template in place, hidden, for a month after each switch, so anyone who panics can still find yesterday's view while they get used to the new one. That one question finds almost every gap. In our synthetic rollout, the supervisors' list had eleven items after the first week. Nine were things they had on the old Start Center and couldn't find, usually because a card was on a second tab. Two were genuinely new needs, and both turned into Power BI pages. After two weeks, nobody asked to go back. By the end, forty templates had become seven role pages, the Monday morning database spike had dropped by about seventy percent, and the maintenance manager could answer last Tuesday's question in two clicks.

## Part 8 (11:32.8 start, about 110 words, 44 s)

### 8. Close

**MEI:** Four moves, in this order. Sort every portlet: act, watch or analyse. Act and watch move to work queues and dashboard cards. Analysis moves to Power BI, with a nightly snapshot so history exists. And never DirectQuery production. That's the Start Center problem with a new face. The article on the Sky Tecks website has the portlet sorting sheet, the snapshot query and the reconciliation steps. Next, a worked example: a month-end KPI in Power BI that fell from ninety-four to forty-one per cent, and how support traced it.

**MEI:** Thanks for watching. The presenter and voice are AI-generated. Keep the history, and you'll never have to guess last Tuesday again.


**Total:** 1842 spoken words, about 12:16.8 of speech, 12:41.6 with chapter wipes and the 20 s end card (cap 15:00).
