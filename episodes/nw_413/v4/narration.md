# When the Night Load Runs Twice, or Not at All: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; SSIS = "S S I S"; SQL SERVER = "sequel server"; UTC = "U T C"; GMT = "G M T"; cron rhymes with "on"; flock as the English word. Read at about 150 words a minute.

Spoken words: 1490. Estimated runtime at 150 wpm: 9:56 plus a 20 s end card.

## Part 1 (111 words, about 0.7 min)

### Hook

**NARRATION:** A load runs every hour, and it needs forty minutes. One slow night, it needs eighty. So the next copy starts while the first is still working. Both read the same new rows. Both insert them.

There's no bug in the job. It did perfect work, twice.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are linked from the article.

Most teams test the job with care, and few test the schedule around it. So you'll learn how to stop a second copy, how to chain jobs without guessing, how to repeat a night that was missed, and what to do when the clocks change.

## Part 2 (266 words, about 1.8 min)

### Four quiet faults

**MARK:** Four things can go wrong with a schedule. The runs can overlap, as you've just heard. A job can start too early, before its input is complete. A start can be missed, because the server was off. And twice a year, the hour itself changes.

None of those needs a mistake in the job. So testing the job won't find them. You can read the code all afternoon, and it'll look innocent, because it is.

### Who stops the second copy?

**MARK:** Let's start with overlaps. Your scheduler may protect you, or it may not.

Cron, the classic scheduler on Linux, simply starts a second copy. The cure is a small tool called flock. It holds a lock file for as long as the load runs, and the second copy gives up at once. You can even give that case its own exit code, so your alert knows the difference between "already running" and "failed". But the lock works on one machine only.

SQL Server Agent runs only one instance of a job at a time. Good. But it has the opposite weakness. A start can be skipped, and the job history may show nothing.

And in Azure Data Factory, a schedule trigger has no limit by default. So set the concurrency of the pipeline to one. Extra runs then wait politely in a queue. That queue holds at most a hundred runs, and one run that hangs will hold back all the others. So a hanging run needs an alert.

There's also a tumbling window trigger in Data Factory. There, you set the limit on the trigger itself. Set it to one.

## Part 3 (267 words, about 1.8 min)

### Put the lock where every route passes

**CHALLENGER:** We use SQL Server Agent. So an overlap can't happen to us?

**MARK:** The Agent job can't overlap with itself. But somebody can still start the same package by hand, from another tool.

So put one lock where every route passes, in the target database. Make a small table with the job name and the business date. The first step of the job claims the night, by adding one row. The primary key allows only one row for each job and each night. That suits a load that runs once a night. It won't stop the next night's run if this one is still working. And it would refuse an hourly load after its first run. For those, use flock, the scheduler's own limit, or the named lock I'll come to.

We ran that in SQLite. The first claim worked. The second claim for the same night failed with an error.

Commit the claim at once, before the load begins. If you wait until the end, the second copy sees an empty table and thinks it's alone.

There's one catch. A run that crashes leaves its claim behind. So decide who may remove it, and only after checking that no copy still works. Don't let the job delete old claims by itself.

SQL SERVER also offers a named lock that can disappear when the session ends. So a crash leaves nothing behind. But it only helps if your tool keeps the same connection open for the whole load. And check its return value. A negative number means you didn't get the lock, and no error tells you so.

## Part 4 (239 words, about 1.6 min)

### Join jobs by result, not by clock

**MARK:** Next, look at a typical night plan. Extract at one. Load at two. Report at three.

It looks tidy. But each gap is a guess. On a slow night, the extract isn't finished at two. The load reads half a file, and ends without an error. The report then presents half a night, in very nice colours.

So join jobs by result. The load starts when the extract reports success. If the extract fails, the chain stops, and somebody gets an alert. And a slow night only means a later finish.

In cron, put the steps in one script, and stop at the first failure. In SQL Server Agent, use the steps of one job, and set what happens on success and on failure. In Data Factory, let one parent pipeline call the others.

Then check that the caller really waits. This surprises people. In Data Factory, a schedule trigger counts as successful as soon as the pipeline has started. Not finished. Started. And when you start a package from the SSIS catalog, there's an option that decides whether the caller waits for the end.

What if the input comes from another team? Ask them to send a small "ready" file last, with the row count inside. Your job waits for that file, up to a time limit. After that, it sends an alert. Now a late file is a message to a person, and not half a report.

## Part 5 (232 words, about 1.5 min)

### Give each run a date

**MARK:** Now for the night that was missed. The server was off, and Tuesday isn't there.

If your job calculates "yesterday" from the clock, you have a problem. On Friday, it can't repeat Tuesday. It only knows Thursday.

So pass the business date as a parameter. On a normal night, the schedule fills it in. After a missed night, a person does.

Then the repair is calm work. Find the missing date in the run log. Check that the source still holds the data for that date, because some sources overwrite it. If it's gone, no parameter in the world will bring it back. Run the job with that date, and compare the counts with a normal night. Then run the later nights in order, oldest first.

**CHALLENGER:** Won't the scheduler catch up by itself?

**MARK:** It depends on which one you have. Plain cron doesn't look back. If the machine was off, that start is gone. A schedule trigger in Data Factory starts runs only from now on.

The tumbling window trigger is different. It keeps a list of its time windows, and it creates the missing ones, from oldest to newest.

It's helpful, and it's very obedient. Give it a start date one year back, and it creates one run for every missed window. So set its concurrency first. And agree the hours with whoever runs the source system, before they call you.

## Part 6 (184 words, about 1.2 min)

### Two strange nights a year

**MARK:** Then there are the two nights when the clock changes.

In the United Kingdom, on the twenty-eighth of March 2027, the local times from one o'clock to one fifty-nine don't exist. On the thirty-first of October, they come twice. So a job at half past one sits in the worst place. In central Europe, the hour from two o'clock has the same problem.

What does your scheduler do? The cron of Debian and Ubuntu runs a skipped fixed-time job soon after the change, and doesn't repeat it in autumn. Other versions can differ. In Data Factory, daily schedules with a time zone adjust, but hourly ones keep a regular interval. For SQL Server Agent, test it on your version, or stay out of that hour.

And that's the best habit anyway. If you can choose, start nothing between half past midnight and half past three, local time. If you use UTC, write "UTC" in the name of the schedule, because in summer the job runs one hour later on a British clock. And look at the run log on the Monday after each change.

## Part 7 (191 words, about 1.3 min)

### Tomorrow morning

**MARK:** Tomorrow morning, look backwards first. You may already have overlaps, and not know it.

If your runs are logged with a start and an end, the article has a query for this. It lists every run that began before an earlier run of the same job had ended. If a crashed run never got an end time, close that row first, or it'll appear again and again.

If the query finds something, check those nights for double rows.

Then start one job twice in a test system, on purpose. The second copy should stop. If it doesn't, you've learned that on a quiet morning, and not from a doubled report.

And write one name beside each schedule. A schedule without an owner is the one that nobody misses.

### Close

**MARK:** A good job deserves a good schedule. Otherwise, it only makes the same mistake very reliably.

You'll find the lock, the claim table, the overlap query and a checklist with the article on the SCAITECHS website.

**NARRATION:** Thanks for watching. The example load was invented, and the queries were tested in SQLite. Schedulers differ between versions, so test every rule on your own release.
