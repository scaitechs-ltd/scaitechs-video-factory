# The Job That Never Started: One Morning Check for All Your Loads: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; SSIS = "S S I S"; SQL SERVER = "sequel server"; SQL = "sequel". Read at about 150 words a minute.

Spoken words: 1475. Estimated runtime at 150 wpm: 9:50 plus a 20 s end card.

## Part 1 (97 words, about 0.6 min)

### Hook

**NARRATION:** Last night, one load failed, and it sent an email. Good.

Another load never started. It sent nothing. A third one read no rows at all, and reported success. In the morning, the inbox showed one problem, and there were three.

**ADA:** I'm Ada, an AI-generated presenter.

This is general information, not advice. The article lists its sources.

You'll learn how to keep one simple run log for Pentaho, SSIS and Azure Data Factory together. And you'll see how one question each morning finds the missing, stuck, empty and slow loads, before your users find them for you.

## Part 2 (267 words, about 1.8 min)

### Silence is not success

**ADA:** Most teams watch their loads with failure emails. That works for one kind of problem. The tool reports an error, and the email goes out.

But think about the others. If the server was off, nothing ran, so nothing could complain. If a load is still waiting for a lock, it hasn't failed yet. If it found no rows, it did its work perfectly, on nothing. And if it took twice as long as usual, it still ended with success.

To find those, you need two things. A list of what should happen, and a record of what did happen. Then you compare them. It sounds almost too simple. But an email can only be sent by something that's running, and a list doesn't have that weakness.

### Two small tables

**ADA:** So keep two small tables. The first lists every load that must run each night. It has the owner's name, and the lowest number of rows that would be normal.

The second is the run log. It gets one row for each run, whatever tool did the work.

Every load follows the same four steps. It inserts a row with the status "running", and commits it at once. It does the work. It counts what it read, what it wrote and what it rejected. And it updates the row, with "OK" or "failed".

Why commit so early? Because if the load crashes, nobody comes back to update that row. It stays "running", all night. In the morning, that open row is a very useful witness. It tells you which load began, when it began, and that it never came back.

## Part 3 (230 words, about 1.5 min)

### The tools already count

**ADA:** You don't have to count everything yourself. Each tool already knows the numbers. You only have to collect them before they disappear.

And they do disappear. Azure Data Factory keeps its run data for forty-five days. The SSIS catalog keeps it for three hundred and sixty-five days by default. In Pentaho, it depends on your settings, and the log tables exist only if you set them up.

In Data Factory, the output of a copy activity gives you the rows read, the rows copied and the rows skipped. But if whole files are copied without reading their content, those row counts don't apply.

In SSIS, the catalog tells you how each run ended, with a number for each status. Four means failed, and seven means succeeded. Count the rows inside the package, with a Row Count step.

In Pentaho, also check the exit code of the kitchen command. By the usual convention, zero means that the job ended well. Compare that with the list for your version, and test one job that fails on purpose.

Store the tool's own run number as well. Then one line in your log takes you straight to the details.

Be careful with one thing. Keep personal data and passwords out of this log, because many people can usually read it. Store counts, and a short reason. Never store the content of a rejected row.

## Part 4 (273 words, about 1.8 min)

### Six loads, one question

**ADA:** Now comes the morning question. You ask it after the last load should have finished, and you start from the list of expected loads. That order is important. A load that never started has no row in the log. But it's on the list, so it still gets a line.

Here's our test, with six invented loads.

The meters load, from the energy team, did not start. The people load is still running. The stock load read too few rows. The jobs load is good. And the rooms load is good too, although it failed first and worked the second time.

And then there's the assets load. It's my favourite, because it looked perfect. Nine hundred rows were read. Eight hundred and eighty were written. Five were rejected.

Eight hundred and eighty plus five is eight hundred and eighty-five. Fifteen rows are missing from the story.

The tool would have marked assets and stock as successful. No email. No red light. Only the comparison between the list, the log and the counts shows that something is wrong.

By the way, the query takes the last run of the night. That's why rooms counts as good. If you want to see such repairs too, count the runs for each load.

**CHALLENGER:** Does every load have to add up like that?

**ADA:** No. The rule fits a load that writes one row for each row it reads. If a load joins, splits or sums rows, it needs its own rule. Leave out only this one test for it, and compare a total instead. But keep the load on the list, or nobody sees when it doesn't start.

## Part 5 (268 words, about 1.8 min)

### The load that is getting slower

**ADA:** Some problems are only small at first. A load rarely becomes slow in one night. So a second query compares last night with the average of the four weeks before.

In our test, the jobs load normally took about forty-one minutes. Last night, it took ninety-five. It ended with success, of course.

The query reports a run only when two things are true. It took fifty per cent longer than usual, and at least ten minutes longer.

Why both? Because a load that goes from one minute to two has doubled. Technically, that's dramatic. Nobody should lose sleep over it.

Those two numbers are our starting values. Change them after a month, when you know your own loads and their habits.

In Azure Data Factory, you can also set an expected duration for a pipeline. Then an alert can reach you while the pipeline is still running. You have to switch that on for each pipeline.

### One message, with a name in it

**ADA:** Now, how do you tell people? Look at your own inbox for a moment. Forty emails each night teach people one skill. They learn to ignore emails.

So send one message each morning. Put the problems first, and give each one an owner.

If work this morning depends on a load, and it failed or didn't start, call somebody now. If there were too few rows, or the counts were wrong, or the run was slow, the owner looks before ten.

And once a week, look at the check itself. Which alerts ring too often? Which loads does nobody read? That's how the check stays short enough for people to believe it.

## Part 6 (170 words, about 1.1 min)

### Who watches the watcher?

**CHALLENGER:** If everything is fine, why send a message at all?

**ADA:** Because silence is what we started with. If the check itself breaks, it also sends nothing. And a quiet morning looks exactly like a good one.

So send it on good days too. "All fourteen loads are good." If no message arrives, the check has a problem. That's the simplest way to watch the watcher.

And let the check run on a different server or service from the loads. Then one failure can't silence both.

### Tell your users first

**ADA:** Your users can profit from the same log. Put the time of the last good load on each report. If a reader sees "data up to the eleventh of November", an old figure explains itself. Nobody has to call you.

But know the limit. A good run log proves that the load ran. It doesn't prove that the data is right. For that, you compare totals with the source, and that's a separate job. Please don't let a row of green lines persuade you otherwise.

## Part 7 (170 words, about 1.1 min)

### Tomorrow morning

**ADA:** Tomorrow morning, write down every load that must run at night. Beside each one, write an owner, and a minimum number of rows.

You may find a load without an owner. That's the first result, and you haven't written any code yet. And if nobody can tell you a normal number of rows, ask the people who use the data.

Then make one load write "running" before it does anything else. Ask the morning question by hand for a week. And one day, disable one load on purpose, one that can safely wait, and see who notices.

### Close

**ADA:** Don't only ask, "Did anything fail?" Ask, "Did everything arrive?" The second question is the one that finds the quiet problems.

Both tables, the morning query and the query for slow loads are in the article on the SCAITECHS website.

**NARRATION:** Thanks for watching. The loads and figures were invented, and the two checks were tested in SQLite. Try them in a test system, and on your own release, before you depend on them.
