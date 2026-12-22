# Power BI on Maximo Data: Choosing the Right Source and Refresh Pattern: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; Oracle and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1432. Estimated runtime at 150 wpm: 9:33 plus a 20 s end card.

## Part 1 (83 words, about 0.6 min)

### Hook

**NARRATION:** An old work order was closed in Maximo yesterday. Your Power BI report refreshed perfectly overnight. And it may show that job as open for ever.

No error, no warning. The refresh did exactly what it was told.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

By the end you'll know where Power BI should read Maximo data, how often it can refresh, and how to catch the rows a refresh never sees.

## Part 2 (350 words, about 2.3 min)

### Source first

**MARK:** Most teams open with one question. Every hour, or in real time?

It's the wrong first question. Choose the source, because the source decides what refresh is possible, who carries the load, and which data goes missing.

You have four places to read from.

The production database is always current. But every query competes with somebody trying to save a work order. Keep it for small, rare queries.

A replica is a read-only copy that follows production. Production stays quiet, though you still face the same complicated tables. For most teams it's the first step.

A reporting store is a separate database, shaped for reports. It keeps history and serves many reports. In return, somebody has to run the load.

And the REST API is the door Maximo opens for other software. You need no database access, and Maximo's own security applies. For years of history, it's slow.

### Who holds the keys

**MARK:** Often your hosting has already narrowed that list.

If you run the database yourself, all four are open.

If a provider runs it, ask for a replica or a scheduled extract, and get the answer in writing. Direct access is a contract question before it's a technical one.

If IBM hosts Maximo for you, its security page describes an optional VPN, a private tunnel, typically used for direct read-only access. That page carries no date, so confirm what your subscription includes, and what it costs.

Check the licence too. IBM's published licensing information says that technical means of reaching Maximo data outside its own screens need a Maximo entitlement. What that means for people who only read reports depends on your agreement. Ask IBM.

### A replica has small print

**CHALLENGER:** If we have a replica, aren't we finished?

**MARK:** Nearly. Read the small print first.

On a DB2 standby, a report can see a change that is later cancelled. For a trend, that's fine. For a financial return, it isn't.

Oracle's Active Data Guard is an extra-cost option on your own servers. And in SQL SERVER Standard Edition, the basic availability groups give you no read access at all.

A copy you can't read is a very tidy backup.

## Part 3 (122 words, about 0.8 min)

### Hold the data, or ask each time

**MARK:** Next, how should Power BI hold the data?

Import keeps a copy inside the model. It's as fresh as the last refresh, and the source only works at refresh time. For most management reports on Maximo, that's the safe default.

DirectQuery keeps no copy. Every click sends a question to the source. Use it for one small operational page, against a replica or a store, and never against production.

It has a ceiling as well. In December 2026, the default was one million rows from the source for each query. A detailed list over several years can hit that.

The third mode, Direct Lake, reads tables in OneLake, the storage of Microsoft Fabric. It suits teams who already pay for Fabric capacity.

## Part 4 (305 words, about 2.0 min)

### Do the sum

**MARK:** Now a sum that takes five minutes and saves a bad month.

Microsoft limits scheduled refreshes. In December 2026, its documentation gave these figures. On shared capacity, the ordinary Power BI Pro arrangement, you get eight refreshes a day, and each must finish in less than two hours. On Premium or Fabric capacity, it's forty-eight a day, and five hours.

Let's test that on an invented estate, with invented figures. Five years of history. The gateway, the small program that carries data to the Power BI service, reads five thousand rows a second. The tables load one after the other.

Status history has eighteen million rows. That's sixty minutes.

Labour, nine million. Thirty minutes.

Work orders, six million. Twenty minutes.

Materials, four and a half million. Fifteen.

Add them up. A hundred and twenty-five minutes, against a limit of a hundred and twenty. Five minutes too long, every single night.

### Reload less

**MARK:** The usual answer is incremental refresh. Power BI reloads only the recent periods and leaves the old ones alone.

Take a window of three months out of sixty, with the rows spread evenly. Instead of thirty-seven and a half million rows, you read under two million. About six minutes.

**CHALLENGER:** So from a hundred and twenty-five minutes to six. Problem solved?

**MARK:** Not on the first night. Incremental refresh begins with one load of the whole history. In our example that still takes a hundred and twenty-five minutes, so on shared capacity it fails.

You have three ways round it. Shorten the history. Speed up the source with a prepared store. Or use a capacity with the longer limit.

One technical check. The date filter must reach the database, so that the database does the filtering. That's called query folding. Without it, the gateway may still read the whole table, and your clever window may save nothing.

## Part 5 (237 words, about 1.6 min)

### The job that stays open for ever

**MARK:** Which brings us back to yesterday's work order.

The refresh window follows a date, usually the date the job was reported. Our job was reported fourteen months ago and closed yesterday. It changed yesterday, but it lives in a period that nobody reloads.

So Maximo says closed, and the report says open.

Back to the invented estate. Last month, two thousand four hundred work orders changed. Two thousand one hundred and sixty were reported inside the three-month window. The other two hundred and forty were older.

One in ten. And the backlog page was wrong for all two hundred and forty.

Power BI has an option called detect data changes, and it sounds like the cure. It isn't. It looks inside the refresh window and skips the periods where nothing changed. It never looks at older ones.

The repair is a reporting store that updates each row by its key, its unique number. Then Power BI reads all the open work in full, and only the closed history by period.

### Three quieter gaps

**MARK:** Three smaller gaps work the same way.

A record is deleted in Maximo. No refresh of changes will tell you, so compare the list of keys once a week.

Somebody corrects data directly in the database, and the change date doesn't move. Use Maximo's row stamp, or a regular full reload.

And somebody edits the very date that decides the period. Choose a date that stays fixed.

## Part 6 (161 words, about 1.1 min)

### Refresh after the check, not by the clock

**MARK:** Two habits make people trust the result.

First, don't refresh by the clock. The clock doesn't know that the load is late. It starts anyway, and puts a fresh time on old data.

Load the changes. Compare the counts with Maximo. Refresh Power BI only when they agree. And if a step fails, tell a person.

Second, print the newest change date found in the data, not the time of the refresh. One tells readers how old the facts are. The other tells them that a computer was awake.

### Security stays behind

**MARK:** And one thing never travels with the data: who may see what.

A database account sees every site. The API sees whatever its one user sees, and then every reader shares that view. Either way, you rebuild the site limits in Power BI, with row-level security.

Test it with a real Viewer account. Workspace admins, members and contributors aren't filtered, so if you test as yourself, it may all look wonderfully open.

## Part 7 (174 words, about 1.2 min)

### Tomorrow morning

**MARK:** So, tomorrow morning, three jobs.

Time a full refresh. Measure it, don't guess, and put it next to your limit.

Then run one query that changes nothing: of the work orders that changed last month, how many are older than your window? The article has it for DB2, with a script file that adds Oracle and SQL SERVER.

**CHALLENGER:** And if that number is tiny?

**MARK:** Then you know it's tiny, and you can write it on the report. The dangerous number is the one nobody has counted.

Third, write down who agreed your source, licence included.

If you're starting small, a replica, Import and a full nightly reload may be all you need, as long as it fits easily in the limit. Move to a store when several reports share the data.

### Close

**MARK:** Source first, refresh second, and always ask which rows you didn't see.

The article on the SCAITECHS website has the four patterns, the queries and every source.

**NARRATION:** Thanks for watching. Check the limits with Microsoft, and the licence with IBM, before you build.
