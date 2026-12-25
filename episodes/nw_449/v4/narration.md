# Why a Small PostgreSQL Table Grows: Dead Rows, Vacuum and Statistics: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; SQL = "sequel"; PostgreSQL = "Postgres Q L"; MB = "megabytes"; AI = "A I". Read at about 150 words a minute.

Spoken words: 1442. Estimated runtime at 150 wpm: 9:37 plus a 20 s end card.

## Part 1 (94 words, about 0.6 min)

### Hook

**NARRATION:** Two hundred thousand rows. Thirty megabytes. We update every row five times, and count again.

Still two hundred thousand rows. But now it's a hundred and eighty megabytes. Six times the space, and not one new row.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, and the sources are in the article. We measured everything on PostgreSQL sixteen, in December 2026, with invented rows.

You'll learn why a table grows when your data doesn't, what vacuum can and can't do, and what to change in a nightly load so your reports stay quick.

## Part 2 (226 words, about 1.5 min)

### An update is a new row

**MARK:** To be fair, we'd switched off the automatic cleaning for that table. But the reason it grew is a design choice in PostgreSQL, and it's a good one.

When you change a row, PostgreSQL doesn't overwrite it. It writes a new version, and marks the old one as expired. A delete leaves the old version in place, too.

Why? Because a report that started before the change can still see the old version. So readers and writers don't wait for each other. Lovely.

The bill comes later. When no transaction needs the old version any more, it's a dead row. It does nothing, and it still takes up space. A bit like that exercise bike in the bedroom.

Something has to clean it up. That something is called vacuum.

### Often, not hard

**MARK:** Now the part that surprises people. A normal vacuum makes the space free for new rows in the same table. It seldom gives space back to the disk.

So we ran it on our big table. All the dead rows were gone. And the table? Still a hundred and eighty megabytes. But the next full update used the free space, and the table didn't grow.

Then we tried again, with a vacuum after each update. That time, the table stopped at sixty megabytes. Twice the first size, not six times.

So that's the lesson. Often, not hard.

## Part 3 (236 words, about 1.6 min)

### The big hammer

**CHALLENGER:** There's a full version of vacuum that shrinks the table. Why not run that every night?

**MARK:** Because it locks everybody out. VACUUM FULL writes a complete new copy of the table. It needs free disk space for that copy. And while it works, nobody can read or write the table.

It did bring our table back to thirty megabytes. So it has its place. Use it once, in an agreed window, after a real accident, such as a large delete. If you need it every week, the cause is somewhere else.

### The quiet helper

**MARK:** The daily work belongs to autovacuum. It's a background process that looks for tables with too many dead rows. It's on by default. Never switch it off for the whole server.

But what's "too many"? By default, it's fifty rows, plus twenty per cent of the table.

For a table of a thousand rows, that's two hundred and fifty. Fine. For our table, it's about forty thousand. For ten million rows, it's two million dead rows before anybody picks up a broom.

You can lower that limit for one table, without touching the others. Take two per cent in place of twenty. For our table, fifty plus four thousand makes four thousand and fifty. The cleaning starts about ten times earlier.

From version eighteen, there's also a setting that puts an upper limit on the number, for very large tables. We didn't test that one.

## Part 4 (248 words, about 1.7 min)

### Change the load first

**MARK:** Before you tune the server, look at your load. The cheapest dead row is the one you never create.

The most common waste is this. The nightly load updates every row, whether it changed or not. In our test, only a thousand of the two hundred thousand rows had a new value. The simple update wrote all two hundred thousand. Then we added one condition: only where the value is different. It wrote one thousand.

Same result for the reader. A hundred and ninety-nine thousand fewer dead rows. That's one extra line.

The second habit is about staging tables, the ones you fill and empty every night. If you delete all the rows, the table keeps its size. In our test, a table with a hundred and fifty thousand rows stayed exactly as big after the delete.

There's another command, truncate. After that, the table used nothing. But truncate locks out readers until the transaction ends. So use it for staging tables, or in a short transaction.

And in general, keep transactions short. You'll see why in a minute.

### After the load, tell the planner

**MARK:** PostgreSQL chooses how to run a query from statistics. How many rows are there, and which values are common? After a load, those statistics are old, until autovacuum comes by.

We loaded fifty thousand rows with a new date, and asked at once how many it expected. The answer was one. One row.

Then we refreshed the statistics. Now it expected about forty-nine and a half thousand. Much better.

## Part 5 (335 words, about 2.2 min)

### One last step

**MARK:** For our simple query, the plan was the same either way. But in a query with several joins, a guess like that can turn seconds into minutes.

So make it the last step of each load: vacuum the table, and refresh its statistics. One command does both jobs. Run it after the commit, because vacuum can't run inside a transaction.

And check that the login is allowed to do it. Normally, that's the owner of the table. Version seventeen added a privilege that you can grant instead, though we didn't test it. Without the right, you get a warning, and nothing is cleaned.

Two kinds of table need you as well. Autovacuum can't see temporary tables, so refresh the statistics yourself after you fill a large one. And in version sixteen, it doesn't refresh the parent of a partitioned table. So add that to your load.

### The window left open

**MARK:** Now, why short transactions? Here's an invented story.

Every Monday, the reporting tables were much larger, and vacuum seemed to do nothing. It ran. It reported no error. The tables stayed fat.

The cause was an analyst, who started a transaction on Friday and left the window open for the weekend. Vacuum may only remove a version that no open transaction can still see. So since Friday, it couldn't remove a single new dead row.

We tested that, too. One forgotten session, and vacuum told us that two hundred thousand rows were dead, but not yet removable.

**CHALLENGER:** So one person at lunch can stop the cleaning for everyone?

**MARK:** For the whole database, yes. The article has a query that shows who's holding a transaction open, with the oldest first. Look for the state "idle in transaction".

A setting can end such sessions after a time. By default, it never does. Test it first, because the program that owns the session gets an error.

Open transactions are the usual cause, but not the only one. If you find none, ask the person who runs the server about unused replication slots.

## Part 6 (188 words, about 1.3 min)

### One list a week

**MARK:** You don't need a big monitoring project. You need one list a week: the tables with the most dead rows, and when each was last cleaned.

Read it like this. Many dead rows and an old vacuum date? The limit is too high for that table. Many dead rows and a recent vacuum? Something is holding old rows. Few dead rows, but a very large table? That's an old accident, so plan one VACUUM FULL, if the space matters.

The counts are estimates, so look at the trend, not at one value.

Vacuum has a second job, too. It protects the database from running out of transaction numbers. For a small reporting database, that's seldom a problem. The article shows the number to watch. If it goes far above two hundred million and stays there, ask for help early.

An AI assistant can explain what vacuum reports, line by line, and that saves time. Be careful with its tuning advice. It may come from an old version, or from a server much larger than yours. And if it tells you to switch autovacuum off, say no, thank you.

## Part 7 (115 words, about 0.8 min)

### Tomorrow morning

**MARK:** Tomorrow morning, open your nightly load and find one update. Ask a simple question. Does it write rows that didn't change?

If it does, add the condition in a test database, and compare the number of rows it reports. Then run the weekly list, save it, and look again in seven days.

### Close

**MARK:** Your table isn't eating too much. It just never throws anything away until somebody comes to clean.

The queries, the measurements and the checklist are with the article on the SCAITECHS website.

**NARRATION:** Thanks for watching. The rows and the Monday story were invented, and your sizes will differ. Change one setting on one table, on your own release, and measure for a week.
