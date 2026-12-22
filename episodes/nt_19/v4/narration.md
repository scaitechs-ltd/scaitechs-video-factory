# BIRT, Cognos or the Operational Dashboard: Which Maximo Report Belongs Where: narration

Presenter: Mei (AI-generated presenter). Challenger: placeholder `[CHALLENGER]` voice. Read at about 150 words a minute.
Pronunciation: CAFM = "CAF-M"; SCAITECHS = "Sky Tecks"; DB2 = "D B two"; SQL SERVER = "sequel server"; PPM = "P P M"; BIRT = "birt".
Speakable numbers only; the same words appear in scenecues.md. Parts follow the old SSML split (about 2 minutes each).

## Part 1 (0:00.0 start, about 285 words, 114 s)

### 0. Hook

**MEI:** Three. According to an IBM Community explanation of the licence, that's how many people can build Cognos content under the entitlement in Maximo Application Suite, however big your organisation is. So before you move three hundred reports anywhere, let's decide which tool each one actually belongs in. There are three candidates, not two.

### 0B. What you'll get

**MEI:** I'm Mei, an AI-generated presenter for data and reporting. Seven stops. Three tools and the job each was built for. BIRT, and the one mistake that slows everyone down. The Operational Dashboard, the option most reporting plans forget. Cognos, with its real costs. One requirement built three ways. What changes when a report leaves the system. And a decision tree you can run on your own report list.

### 1. Three tools, three jobs

**MEI:** Every Maximo reporting meeting has the same cast. Someone wants a proper dashboard. Someone else says Maximo already ships hundreds of reports. And someone remembers that the company bought Cognos years ago, and nobody's sure who uses it. The three tools live in different places. BIRT runs inside Manage, against the live database, in the user's own context. The Operational Dashboard is the landing page in Maximo Application Suite: KPI cards, work queues and quick actions. And Cognos Analytics sits beside the suite, on Cloud Pak for Data or a stand-alone server, reading a published model. The question isn't which tool is better. It's which job you're doing.

**[CHALLENGER]:** Isn't BIRT being phased out anyway?

**MEI:** That's community language, not an IBM notice. We found no formal end-of-life date. BIRT is still in Maximo Application Suite nine. Scheduling, output locations and libraries change in the move, though, so every report still needs a test, and the upgrade is when you find out which ones nobody runs.

## Part 2 (1:54.0 start, about 350 words, 140 s)

### 2. BIRT inside Manage

**MEI:** BIRT is the operational engine. It prints the work pack a planner needs at seven in the morning, the pick list the storeman takes to the shelves, and the permit an engineer signs before starting. Its trick is context. A planner filters the work order list down to twenty-three jobs and presses print. Maximo hands that filter to the report as a parameter, the report folds it into its own query, and the pack contains those twenty-three jobs and nothing else, seen through the planner's own site access. Nobody had to design that security. It came with the context. And here's the catch. The report runs while the user waits, on the production database, inside the same application server everyone else is using. So one badly built report is everyone's problem. The classic design fault is fetching the child records one parent at a time. Print fifty work orders with their tasks, and the database answers fifty-one questions. Print five thousand at month end, and it answers five thousand and one, while the helpdesk wonders why saving a job takes a minute. Fetch all the tasks for the whole list in one go and join them in the layout, and it's two questions, whatever the list size. That's where BIRT earns its place: documents someone holds in their hand. The planner's pack, the permit, the storeman's pick list with bin locations and barcodes, the purchase order, the asset label. Exact layout, printed from the record or the list in front of you, and no second platform to license, patch or host. BIRT also protects itself, if you let it. Maximo caps how many reports can run at once through a system property, with a small default, five in many releases, so check yours. Large reports can be pushed to the background queue or a schedule, instead of running while the user waits. When users complain, don't just raise the cap. Find the three slowest reports in the usage log first. Fixing those usually does more than doubling the limit, which only lets more slow reports fight over the same database.

## Part 3 (4:14.0 start, about 192 words, 77 s)

### 3. The Operational Dashboard

**MEI:** Now the option most reporting plans forget. IBM describes the Operational Dashboard as a modernised landing page, similar to the Start Center. It's built from cards: KPI charts, values and comparisons, tables, work queues, favourites, quick actions and external content. Out of the box it shows four KPIs: overdue emergency work, overdue preventive maintenance, PM performance, and the health of assets with PM work. And KPIs refresh through the KPI cron task, on a schedule you control. Why does that matter for reporting? Because a surprising share of old reports are really counts and trends. How many work orders are overdue by site? How many PMs closed on time this month? In a synthetic estate of three hundred and ten registered reports, sixty-four were exactly that. None of them needed rebuilding in another tool. They became KPI cards, with a target and a trend arrow, on the page people already open first thing. One detail to test. A work queue tied to a person group doesn't appear by default, even for its members. A member has to add it from the card gallery, and people outside the group can't see it. So plan it, or a supervisor will think there's no work waiting.

## Part 4 (5:30.8 start, about 244 words, 98 s)

### 4. Cognos beside the suite

**MEI:** Cognos Analytics is the enterprise platform beside Maximo. It reads a published model, through packages built from report object structures, or through newer data modules. From Maximo Manage nine, IBM documents that you can use your own licence of Cognos Analytics twelve. It shines at governed definitions, scheduling and bursting, dashboards with drill-down, joining Maximo with finance or telemetry data, and running against a replica, away from production. Now the costs, as practitioners describe them in a November twenty twenty-five IBM Community thread. Authoring needs an administrative base user licence, and only three are included, whatever your size. Cognos in the suite needs Cloud Pak for Data, with significant hardware. It isn't embedded in Manage, so there's no direct print, and launching a report in context is awkward. And as of nine point one, Manage delivered no Cognos reports at all. Confirm every one of these against your own entitlement, in writing, before you plan around them. If they hold for you, three authors and a new platform is a big commitment for a team whose real need may be twenty monthly charts.

**[CHALLENGER]:** Can't business users just build their own reports in Cognos?

**MEI:** On a governed model, yes. Point people at raw tables instead, and you get quick dashboards that disagree with each other in creative ways. The modelling work is real: weeks, not days, and someone has to own the model and update it whenever Maximo is upgraded or a field changes meaning.

## Part 5 (7:08.4 start, about 241 words, 96 s)

### 5. One requirement, three builds

**MEI:** Here's a synthetic request from a maintenance manager: for each site and month, how many PMs fell due, and how many were finished on time, finished late, or are still open? Built in BIRT, that's a grouped query that counts each bucket, with site and date range as parameters, and it prints a tidy monthly page per site. On the Operational Dashboard, the delivered PM performance KPI already covers the headline, refreshed by the cron task. In Cognos, you model it once, with flags for on time, late and open, then build a dashboard and a scheduled report burst by contractor. The effort is front-loaded, and every new view after that is cheap, which is the opposite of BIRT, where the first report is cheap and the tenth variant is expensive. One trap in the BIRT version. The year and month functions differ by database. What works on D B two and sequel server needs extract on Oracle. BIRT SQL is database-specific unless you plan for it, which matters if your upgrade also changes the database. So which build gives the right answer? Whichever matches the definition you signed, and most teams haven't signed one. Does due mean the target finish or the scheduled finish? Do cancelled PMs count? Does a job finished a day late count as late, or is there a grace period? When two tools show different numbers, the tools are rarely the cause. The missing definition is.

## Part 6 (8:44.8 start, about 132 words, 53 s)

### 6. What travels in a burst

**MEI:** Before the decision tree, one thing every reporting plan underestimates: security changes shape when a report leaves Maximo. A BIRT report run from a list inherits the user's site restrictions in the standard pattern, although a report can still select a field the screen hides. Dashboard cards are shown by security group. Cognos needs its own data security, designed and tested. And a scheduled burst is the furthest any data travels. Treat every burst as a data distribution decision. Names, phone numbers and addresses travel further in an email attachment than they ever did on screen. Keep a short register of every scheduled burst: who receives it, what it contains, whether it holds personal data, and who owns it. Your data protection officer should be able to read it in five minutes.

## Part 7 (9:37.6 start, about 282 words, 113 s)

### 7. The decision tree

**MEI:** An upgrade to Maximo Application Suite is the cheapest moment to sort your reports, because every one of them has to be tested anyway. And there's no converter from BIRT designs to Cognos, so anything that moves is a rebuild. A rebuild is expensive, so the first question for every report isn't where it goes. It's whether anyone still needs it at all. Run each report through four questions. Is it a document tied to a record or a list? BIRT, or a paginated tool. Is it a single number or a short trend a supervisor checks every day? An Operational Dashboard card. Is it analysis across months, sites or other systems? A BI platform, Cognos or Power BI, on a replica or a warehouse. Is it a document burst to many recipients on a schedule? Cognos bursting, or paginated reports with subscriptions. In our synthetic estate, a hundred and eighty of the three hundred and ten were retired, because nobody had run them in a year. Forty stayed in BIRT and were tuned. Sixty-four became dashboard cards. Twenty-one moved to the BI platform, and five became scheduled bursts. Every survivor got a named owner, and the test effort for the upgrade fell by more than half. Retire first, then migrate. The evidence for retiring comes from Maximo itself. Report usage is logged, so a simple count of runs per report over the last twelve months, with the last run date, tells you which ones nobody needs. Send the zero-run list to the business owners with a deadline, and say plainly that silence means retire, and anything unclaimed by then is archived, not deleted, so it can come back if someone shouts.

## Part 8 (11:30.4 start, about 108 words, 43 s)

### 8. Close

**MEI:** The sorting rule, in four lines. BIRT for the record, and never a query per row. Counts and trends become Operational Dashboard cards, not rebuilt reports. Cognos for governed analysis and bursting, after you've checked authors and hardware. And definitions before tools. The article on the Sky Tecks website has the decision tree, the SQL for D B two, Oracle and sequel server, and a sorting sheet for your own report list. Next, the platform decision: Cognos or Power BI, with twenty twenty-five prices and a five-year view.

**MEI:** Thanks for watching. The presenter and voice are AI-generated. Check every licence point with IBM before you plan around it.


**Total:** 1834 spoken words, about 12:13.6 of speech, 12:38.4 with chapter wipes and the 20 s end card (cap 15:00).
