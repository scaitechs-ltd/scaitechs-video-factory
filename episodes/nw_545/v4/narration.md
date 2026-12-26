# DataStage Tips and Tricks: Faster, Simpler, Easier to Restart Jobs: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Asks the questions: Ada. Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DataStage = "data stage"; SQL = "sequel"; SQL SERVER = "sequel server"; DB2 = "D B two"; SQLite = "sequel light"; IBM = "I B M"; AI = "A I"; ORACLE is read as a word. Read at about 150 words a minute.

Spoken words: 1451. Estimated runtime at 150 wpm: 9:40 plus a 20 s end card.

## Part 1 (128 words, about 0.9 min)

### Hook

**NARRATION:** On Friday, a developer makes a DataStage job faster. It ran for twenty minutes, and now it needs only twelve.

On Monday, thirty thousand of forty thousand work orders have no asset name. And no error appeared anywhere.

**MEI:** I'm Mei, an AI-generated presenter.

That story is invented, like the other examples in this film. This is general information, and the sources are in the article.

You'll learn which part of a slow job to measure first, how to divide the data without losing matches, and where to put a safe restart point.

One honest note. We read parts of IBM's documentation, not all of it. The test results are our own, made in Python and SQLite, not in DataStage. So check IBM's official pages for your own release.

## Part 2 (224 words, about 1.5 min)

### Measure three parts

**MEI:** A job is as slow as its slowest part. If the source database sends its rows slowly, more parallel work in the middle doesn't help.

So before you change anything, find the slow part. First, run the full job and note the time. Then make two test copies.

In the first copy, replace the target with a stage that throws the rows away. Now you see the job without the writing. In the second copy, read from a saved file. Now you see it without the source.

Please do this in a test project, with a test target. The full job writes real rows. Repeat it on the live target, and it can load the same rows twice.

### An hour of reading

**MEI:** Here's an invented job of ninety minutes. Reading takes sixty, sorting takes twenty, and loading takes ten.

Make the sort twice as fast, and you save ten minutes. Read only the rows you need, and reading drops to twenty. Now the job takes fifty minutes instead of ninety.

In real life the parts overlap, so you can't simply add their times. But the comparison still shows you where to look.

So name the columns you need, and filter in the source query. If the source is busy, ask its owner first. A heavy query can slow down other people.

Then change one thing, and measure again.

## Part 3 (269 words, about 1.8 min)

### Rows that never meet

**MEI:** Back to our Friday job. What went wrong?

A parallel job divides its rows into parts, called partitions, and works on them at the same time. A match happens inside one partition. If the work order is in part one, and its asset is in part three, they never meet. And the job can still end without an error.

We tried this in a small Python program. We used a hundred thousand invented jobs, two thousand assets and four partitions. Every job had an asset, so the right answer was a hundred thousand matches.

First we dealt the rows out in turn, like playing cards. We found fewer than twenty-five thousand. Three matches in four were gone.

Then we divided both sides by the asset key. All hundred thousand came back.

**CHALLENGER:** But if rows disappear like that, wouldn't somebody notice?

**MEI:** Not always. In our story, the outer join kept every work order, and only left the name empty. The row count was perfect.

So add a check that stops the job when too many rows have no match. In the story, the limit was one per cent.

### Choose a key that spreads

**MEI:** The key must be correct, and it should also spread the rows.

We divided the same jobs by status, where about eighty per cent are closed. One partition received almost eighty thousand rows, and another received none.

So if only one partition is busy, look at the key before you ask for more processors.

And give the key the same type, length and spelling on both sides. A seven, and a seven with two zeros in front, may never find each other.

## Part 4 (219 words, about 1.5 min)

### Sort once

**MEI:** Sorting is expensive, because the engine may have to write to disk. So try to sort once. Choose a key that serves the join, the total and the duplicate check together. And remove the fields you don't need before the sort, not after it.

### Lookup or join?

**MEI:** Now, how do you match two sets of records?

A lookup keeps the reference data in memory. It's a good choice when that data is small. A join works on sorted data, and it suits two large sets. A merge takes one master and several updates. For the lookup and the join, we rely on independent sources that agree, so confirm it in IBM's own page.

**CHALLENGER:** How many rows is "large"? Give me a number.

**MEI:** There isn't one. It depends on the width of the rows, the free memory, the number of partitions, and the other jobs at that hour. Test with the real size, at the real time.

But whichever you choose, look for double keys in the reference data first. In our small test, one key was there twice. Three jobs became four, and six hours of work became nine. Don't count on an error message. The total is just wrong.

The article has a short query that finds those keys. We ran it on SQLite, not on DB2, ORACLE or SQL SERVER.

## Part 5 (239 words, about 1.6 min)

### Every refused row

**MEI:** Some rows can't be used. A code is unknown, or a date is empty. Where do they go?

A reject link is an exit for those rows. Without one, a row may be dropped, or the whole job may stop. It depends on the stage and its settings.

Give each refused row a run number, a step name and a reason. Then count at the end. The rows you read must equal the rows you wrote, plus the rows you refused. If the job also filters, groups or multiplies rows, count those steps separately.

And send the number to a person. A reject file that nobody opens is only a tidy way to lose data.

### Restart points

**MEI:** Now imagine that the load fails at four in the morning. If your job extracts, changes and loads in one piece, it has one restart point. The beginning.

So cut it where the work is expensive. Save the raw rows after the extract. Save the clean rows before the load. If the load fails, only the load runs again.

Beside each saved result, write the run number and the row count. Use it only when its job ended well, and the count is right. A saved file from another run is not a shortcut. It's a new problem.

The load itself must be safe to repeat. And delete old results after an agreed time. They use disk space, and they may hold personal data.

## Part 6 (228 words, about 1.5 min)

### The code that means two things

**MEI:** Here's a small trap for anyone who starts jobs from a script. The script waits, and gets a return code.

By default, zero is success and one means warnings. But there's a setting that brings back the codes of the older version. With that setting, one means success. So the same number can be good news or a warning. Find out which one you have.

And if the waiting time runs out, or the connection breaks, the job may still be running. Look at the run before you start it again. If you don't, two runs may write to the same target.

### Is it worth it?

**CHALLENGER:** This sounds like a lot of work. Can't we just add more partitions, or let AI tune the job?

**MEI:** More partitions can use more processors. They also need more memory, and they don't help a slow source.

AI can explain a log message, or suggest test rows. But it can also invent a setting that doesn't exist. So remove server names, passwords and personal data before you paste a log. Then check each suggestion in IBM's documentation, and test it on one job. Never change an engine setting for the whole project first.

And will it save money? Perhaps, where you pay for use. Where you pay for fixed capacity, a shorter job saves nothing. Prices depend on your edition, so ask for a written offer.

## Part 7 (144 words, about 1.0 min)

### Tomorrow morning

**MEI:** Tomorrow morning, choose one job. Take the slowest one, or the one that everybody is afraid to restart.

Make the two test copies, and find out where the time goes. Then look at each match in that job. Are both sides divided by the same key? And does the reference data have double keys?

Change one thing. Compare the rows and one total with the old version, and only then compare the time. Keep the old version, so that it can come back.

The article on the SCAITECHS website has the tables, the query and a checklist for the release.

### Close

**MEI:** A faster wrong answer is not an improvement. Compare the result first, then the time.

**NARRATION:** Thanks for watching. The examples were invented, and the tests weren't run in DataStage. Check IBM's documentation for your release, and try every change in a test project first.
