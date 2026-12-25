# The Screen Was Fast Last Week: Read the ORACLE Plan Before You Add an Index: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; Oracle and SQL read as words ("Oracle", "sequel"). Read at about 150 words a minute.

Spoken words: 1444. Estimated runtime at 150 wpm: 9:38 plus a 20 s end card.

## Part 1 (75 words, about 0.5 min)

### Hook

**NARRATION:** Oracle expected twelve rows. It got forty-eight thousand.

The query was the same as last week. The screen was fast last week. And somebody has already asked for a new index.

**ADA:** I'm Ada, an AI-generated presenter. Please don't create that index yet.

You'll learn how to read the plan that really ran, how to find the line where the estimate went wrong, and how to decide between fresh statistics, a better query, and an index.

## Part 2 (233 words, about 1.6 min)

### A slow query is often a wrong guess

**ADA:** Oracle doesn't run your SQL word by word. First, a component called the optimizer chooses a route. Which table comes first? Which index is used? How are the rows joined? That route is the execution plan.

It chooses by estimating how many rows each step will return. If the guess is far too low, a good route becomes a very bad one. The text of the query hasn't changed. Only the guess is wrong.

So don't ask which index is missing. Ask where the estimate stopped matching reality.

### Find the statement

**ADA:** Users report a screen. You need the SQL behind it. Oracle keeps recent statements in memory, and each one has an identifier. The article has a query that lists the heavy ones. You may have to ask your database administrator to run it, because it needs extra rights.

Look at the time, but look at the blocks too. That's how much data each run reads from memory. The time depends on how busy the server is. The block count depends mainly on the plan and the data. So it's often the more useful number.

One warning about licences. Some history and monitoring views need an extra licence. In Oracle Database nineteen c, they belong to the Diagnostics Pack and the Tuning Pack. A view that opens without an error is not proof that you may use it. Ask before you run a query on it.

## Part 3 (183 words, about 1.2 min)

### A prediction or a record?

**ADA:** There are two ways to see a plan, and they answer different questions.

"Explain plan" is a prediction. It doesn't run the query. It shows estimated rows only, and it can differ from the plan that really runs.

"Display cursor" is a record. It reads the real plan from memory. It can show the estimated rows and the actual rows together. That's the one you want when you're looking for a cause.

To get the actual rows, you run the statement once, with a hint that asks Oracle to count them. Then you ask for the plan, in the same session. In SQL Plus, switch the server output off before you start, so that your query stays the last statement.

Three cautions. Fetch all the rows first. If your tool stops after fifty, you get the counts for fifty. Remember that this runs the query for real, and that the counting itself can make it clearly slower. For a very heavy statement, use a test copy with realistic data. And never do this with an update or a delete that you don't want.

## Part 4 (197 words, about 1.3 min)

### Multiply, then compare

**ADA:** Now the invented plan. It reads the open jobs, and then it finds the site for each job.

On the step that uses the status index, Oracle expected twelve rows. It got forty-eight thousand. That's four thousand times the estimate. The next step, which reads the job table, shows the same two numbers.

On the step that reads the site, it expected one row. It got forty-eight thousand there, too.

**CHALLENGER:** So the site step is even worse, isn't it?

**ADA:** It looks worse, but it's exactly right. The estimate is for one start of the step. The actual figure is the total for all the starts. That step started forty-eight thousand times, and it found one site each time. So multiply the starts by the estimate, and then compare.

The mistake was born earlier, at the status index. Oracle expected twelve open jobs, so it chose to look up each site, one by one. For twelve rows, that's a good plan. For forty-eight thousand, it's a poor one.

So look for the deepest line with a large difference. The lines above it only inherit the error. Two or three times is normal. A hundred times deserves your attention.

## Part 5 (346 words, about 2.3 min)

### Why was the guess wrong?

**ADA:** There are four usual reasons.

The statistics may be old. Those are the numbers that the optimizer uses, such as how many rows a table has, and how the values are spread. If many rows have changed since, gather them again.

The values may be uneven. When one status holds most of the rows, check whether the column has a histogram. That's a picture of how the values are spread.

Two conditions may always go together, like a town and its region. Ask your administrator about extended statistics.

Or a function may hide the column. If your query cuts the time off every date, a normal index on that date can't be used for the search. Write a range instead. From the start of the day, up to the start of the next day. You'll get the same rows, and the index can be used. We tested that idea on another database, not on Oracle, with ten thousand invented jobs. Both forms returned the same twenty-nine rows. The first read the whole table, and the second searched the index. Your own Oracle plan will show if the same happens for you.

And if you can't change the query, Oracle can also index the expression itself.

### The gap between two nights

**ADA:** Oracle normally refreshes statistics in maintenance windows. From Monday to Friday, by default, they open at ten in the evening, for four hours. At the weekend, they open at six in the morning, for twenty hours. And by default, a table counts as stale when more than ten per cent of its rows have changed. An administrator can change that limit, so read the value on your own database.

That leaves two gaps. A big load at ten in the morning often works with old statistics until the night. And a small but important change may stay below the limit for weeks. Think of a new status that suddenly holds thousands of rows.

The article has a query that lists the tables with old, missing or locked statistics. In releases before twelve point two, that list can be a little behind.

## Part 6 (287 words, about 1.9 min)

### Refresh, with a way back

**ADA:** You can gather statistics for one table with a short call. Keep the default settings, unless you've measured a reason to change them. The call also commits your open transaction. So in an import job, place it after the job's own commit.

New statistics can change the plan of every query on that table, not only yours. By default, Oracle keeps the old ones for thirty-one days, so you can put them back. Check the real number on your database before you rely on it. The next automatic collection may replace the numbers you restored, so use the time to find the cause.

If the application comes from a vendor, read their rules first, and make the change in test. And if the statistics are locked, somebody did that on purpose. Find out why before you change it.

**CHALLENGER:** I refreshed them, and nothing changed. So was it the wrong idea?

**ADA:** Maybe not. A statement in memory may keep its old plan for some time. Oracle does that on purpose, so that all the plans don't change in the same minute. Don't decide after thirty seconds.

In our invented case, a morning import had set forty-eight thousand jobs to "open". The statistics still said twelve. The team now gathers statistics at the end of the import. They didn't need a new index.

An index is still the right answer sometimes. That's when the estimates are good, and the plan reads a large table to return a few rows. But an index has a price. Every insert, every delete and every change to its columns must also maintain it. And if heavy reports are the real cause, moving them off the production database may help more than any tuning.

## Part 7 (123 words, about 0.8 min)

### Tomorrow morning

**ADA:** Tomorrow morning, take one slow query, on a test system. Get the plan that ran, with the actual rows. Multiply the starts by the estimate, line by line, and mark the deepest line that's far out.

Then change one thing only, and measure again. Keep both plans with the ticket, with the blocks read before and after. The next person will be grateful.

### Close

**ADA:** Before you ask for an index, ask Oracle what it expected.

The queries and the example plan are in the article on the SCAITECHS website.

**NARRATION:** Thanks for watching. The tables, jobs and figures were invented. The dictionary queries and statistics calls weren't run on a live Oracle database, so test them on your own release, on a test system, first.
