# Stop Rebuilding Every Index Every Night: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; SQL = "sequel"; SQL SERVER = "sequel server". Read at about 150 words a minute.

Spoken words: 1460. Estimated runtime at 150 wpm: 9:44 plus a 20 s end card.

## Part 1 (93 words, about 0.6 min)

### Hook

**NARRATION:** It's Monday, eight in the morning. The first users find a slow system. A night job that started at one o'clock is still running.

What is it doing? The same thing that it does every night. Nobody remembers why.

**ADA:** I'm Ada, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. The example data is invented.

Many SQL SERVER databases rebuild all their indexes every night. You'll learn why something much smaller often brings the benefit, what to measure, and how to test a lighter routine safely.

## Part 2 (214 words, about 1.4 min)

### Three jobs that people mix up

**ADA:** An index helps the database find rows, like the index of a book. Statistics are something else. They're a summary of the values in a column. How many rows are there, and how are the values spread?

SQL SERVER reads this summary to choose its route to the data. When the summary is old, the route can be bad, even if every index is in perfect order.

Now, three tasks sound alike. A rebuild creates the index again. It's heavy, and it also refreshes the statistics of that index, from all the rows.

To reorganise is lighter. It tidies the lowest level of the index, and it doesn't refresh the statistics.

And an update of statistics only renews the summary, usually from a sample. The index isn't touched.

So the lightest of the three renews the summary, and often gets the least thanks.

That explains an old misunderstanding. A team rebuilds an index, the report becomes fast, and everybody thanks the rebuild. But the rebuild also refreshed the statistics.

Microsoft's own guidance says that you can often get the same gain by updating statistics alone, at a much lower cost. That often takes minutes. Rebuilds can take hours.

So don't ask, "How do we rebuild faster?" Ask whether you need the rebuild at all.

## Part 3 (294 words, about 2.0 min)

### When is a summary old?

**ADA:** SQL SERVER counts the changes in each table. When enough rows have changed, it marks the statistics as old, and renews them before the next query that needs them. There's an option for this, and it should be on.

But what does "enough" mean? That depends on the compatibility level of the database.

Take a table with two million rows. Under the old rule, it needs four hundred thousand, five hundred changes. Under the newer rule, about forty-five thousand.

A database that was moved from an old server may still have the old level. Then a big table can live with an old summary for months.

**CHALLENGER:** Then we raise the level tonight, and the problem is solved?

**ADA:** Not only for this reason. The level also changes how SQL SERVER plans queries. So it needs a test, and the agreement of the application's vendor. For older levels, Microsoft documents a setting that brings the smaller limit. Ask your administrator about it.

### Age says little

**ADA:** The article has a query that compares the changes in each table with the limit.

In our example, a table with four million rows has had a hundred and twenty thousand changes. That's a hundred and ninety per cent of its limit. It needs attention. Either no query has asked for that summary since then, or the automatic update is off, or it still uses the old rule. Each of those is worth a question.

Another table has statistics from August. That looks terrible. But it has four hundred rows, and six of them changed. There's no problem at all.

So age alone says little. And if only questions about the last days are slow, remember that yesterday's rows may be missing from the summary. Update the statistics of that one table more often.

## Part 4 (237 words, about 1.6 min)

### Order and empty space

**ADA:** Then look at the indexes. Two numbers describe them.

Fragmentation says how far the order of the pages differs from the order of the values. It matters mainly when a query reads a large part of an index from the disk.

Page density says how full the pages are. If they're half empty, the database reads twice as many pages for the same rows, and keeps them in memory too.

Many night jobs look only at the first number. The second often matters more, because empty space costs memory all day.

Take two invented indexes. The first is two thousand megabytes, and its pages are only about half full. Nine hundred and sixty megabytes of that are empty. It deserves work.

The second is eighty per cent fragmented. That sounds alarming, until you see its size. Five megabytes. It doesn't matter. A job that looks at the percentage alone treats both the same.

**CHALLENGER:** But every script says it. Reorganise above five per cent, rebuild above thirty.

**ADA:** You'll still find that rule everywhere. Microsoft now advises against decisions based on fixed limits alone. Measure the effect on your own work.

And measure with care. The article's query for this reads part of the index, so take one table at a time, in a quiet hour. Check the spelling of the table name as well. If SQL SERVER doesn't find it, the function reads every table in the database.

## Part 5 (260 words, about 1.7 min)

### Two weeks, not an argument

**ADA:** You don't need to win a debate about this. You can test it.

Before you start, tell the vendor of the application, and the people who support it. Then record two things. How long does the night job take, and how do your important queries perform?

Now pause the full rebuild. Switch the old job off, but don't delete it, so that you can return to it in a minute. Update the statistics each night instead.

Compare the important queries after one week, and again after two. Bring back only the index work that made a difference. And write down the new routine, with the name of its owner. For the query times, SQL SERVER has a built-in recorder called Query Store. There's a separate article about it.

SQL SERVER has a built-in procedure for the statistics, and it's a simple start. It skips tables where nothing has changed. But it isn't perfect. One changed row is enough for an update, so a big database may need a script with limits. And new statistics make SQL SERVER plan queries again. Don't run it every hour without a reason.

### What happened on Monday

**ADA:** Let's go back to that invented Monday. The largest table had doubled in two years, so the job had grown with it. Nobody owned it. It had come with the first installation, and its duration was in a log that nobody read.

The team changed the routine. Now it updates statistics each night, in twelve minutes, and rebuilds one index each month. The three slowest reports took the same time as before.

## Part 6 (220 words, about 1.5 min)

### If you still rebuild

**ADA:** Some indexes will still need work. A few habits avoid the expensive mistakes.

Reorganise first, unless there's a reason to rebuild. People can continue to work, and you can stop it without losing what's done. On a very fragmented index, though, it can write more to the log than a rebuild.

Don't pay twice. A rebuild refreshes the statistics of that index from all the rows. If your next step updates them from a small sample, you replace a complete summary with a rougher one. There are exceptions, for example with partitioned indexes.

Check the space. A rebuild needs room for a second copy of the index, and it writes to the log. If you have a standby server, or log backups with a tight limit, look at both on the first night.

Know what users will notice. A normal rebuild holds locks on the table while it runs. An online rebuild lets people work, but not every edition offers it.

And don't shrink the files afterwards. That can fragment the indexes that you've just put in order. The next day, the file grows again.

### What must stay

**ADA:** Two other tasks are about safety, not speed. The backups, and the integrity check. They must not disappear when you make the job shorter. The time that you save is a good place for them.

## Part 7 (142 words, about 0.9 min)

### Tomorrow morning

**ADA:** Tomorrow morning, find out three things about your night job. When does it start, when does it end, and who owns it?

Then check whether the automatic update of statistics is on, and which compatibility level the database has. You don't have to change anything yet. But the next time somebody says "the database is slow in the morning", you'll have facts.

### Close

**ADA:** A good routine is one that somebody can explain. Not one that somebody inherited.

The queries and the checklist are with the article on the SCAITECHS website. Their logic was tested on SQLite, not on a live SQL SERVER. If you use a cloud service, read its own advice on index work first.

**NARRATION:** Thank you for watching. The tables, sizes and times in the examples were invented. Test each step on your own release before you change the night job.
