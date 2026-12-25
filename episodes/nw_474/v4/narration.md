# Delete Millions of Old Rows Without Stopping the Day's Work: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; SQL = "sequel"; DB2 = "D B two". Read at about 150 words a minute.

Spoken words: 1450. Estimated runtime at 150 wpm: 9:40 plus a 20 s end card.

## Part 1 (97 words, about 0.6 min)

### Hook

**NARRATION:** A log table holds two point four million readings. About one point eight million of them are old, and they can go. You write one line, and you press Enter.

On a quiet test server, it takes about three seconds. On a busy system, those old rows can stop other people's work.

**MEI:** I'm Mei, an AI-generated presenter.

We measured several ways to delete the same rows. You'll learn which one keeps the waiting short, how to build a clean-up that you can stop and start again, and which two surprises to expect. All the data is invented.

## Part 2 (229 words, about 1.5 min)

### First, the rule

**MEI:** Let's begin before the first delete. Our rule says: keep everything from the first of June 2026, and delete the rest.

That date isn't a technical choice. The owner of the data decides it. And somebody checks that no contract, no law and no open dispute needs the old rows. Write the rule down, with a name and a date. In two years, you'll be glad that somebody signed it.

A delete is final after the commit. So before the first run, make a backup, and prove that you can restore it.

And if the table belongs to a product that you bought, use the clean-up function of the vendor.

### One statement, four risks

**MEI:** So why is one large delete a problem, if it only takes seconds? Because of what happens around it.

First, locks. Everybody who wants to change one of those rows waits until the end.

Second, the log. The database must keep the changes for one huge transaction.

Third, failure. If an error comes after an hour, the whole hour is undone.

And fourth, copies. If you have a replica, it can fall behind while it repeats the work.

SQL SERVER adds one more. When a statement holds about five thousand locks on one table, the database may replace them with a single lock on the whole table. Then even people who only work with new rows have to wait.

## Part 3 (270 words, about 1.8 min)

### Small steps

**MEI:** The usual answer is a loop. Delete a few thousand rows, commit, and repeat. Between two steps, other people can work. And if the loop stops, the finished steps stay finished.

It sounds simple. Our first version was simple, too. It made a list of the ten thousand oldest rows, deleted them, and started again.

It needed about two minutes. That's some forty times as long as the single delete.

What happened? We looked at the plan, which shows how the database finds its rows. To remove ten thousand rows, the database read all two point four million. And it did that in every one of a hundred and seventy-nine steps.

### Let the date lead the way

**MEI:** The second version finds the date where the step must end. Then it deletes by that date. There's an index on the date, and it leads straight to the rows. Nothing else has to be read again and again.

Now let's compare the three. Look at the longest single transaction, because that decides how long others may wait.

One large delete: about three seconds. The steps with a list: almost two seconds. The steps by date: fifty-seven milliseconds.

**CHALLENGER:** So small steps make the whole job faster?

**MEI:** No, and please don't promise that. In total, the steps by date took four point six seconds. The single delete took three point one. Small steps have another value. No single step is long.

These are middle values from three runs, on a small server that was also doing other work. The times vary a lot. But for the longest transaction, the order of the three methods was the same in every run.

## Part 4 (239 words, about 1.6 min)

### Stop, and start again

**MEI:** Now we can build the real thing. The article has a complete procedure for PostgreSQL. You tell it three things: the date, the size of a step, and the largest number of steps.

After each step, it writes one line in a small table, and commits. So you always know how far it got, even if somebody stops it in the middle of the night.

We asked for fifty steps. It removed five hundred thousand rows, and stopped. Later, we called it again with a higher limit. It found the other one million, two hundred and eighty-three thousand, two hundred and ninety-five, and then it ended by itself.

About six hundred and seventeen thousand rows were left. Exactly the ones that the rule wanted to keep.

Two details are important. All the rows with the same time go in the same step. So a step can be a little larger than the limit. And each step remembers where the last one ended. Without that, the later steps became slower in our test.

One more point: call the procedure outside an open transaction. Otherwise, the commit inside it fails.

### One evening

**MEI:** So a good evening looks like this. Count the rows to delete, and the rows to keep. Run a few steps, and watch whether anybody waits. Then run more in a quiet hour, with a limit. Count again, and compare. And at the end, let the database tidy the free space.

## Part 5 (316 words, about 2.1 min)

### The first surprise

**MEI:** I promised you two surprises. The first one comes from another table.

Imagine a table of inspections, and a table of answers. Each answer points to its inspection. This is called a foreign key. Now you delete some old inspections. For every single one, the database has to check whether any answers still point to it.

We deleted one thousand inspections. None of them had answers. But the answer table held three hundred thousand rows, and the column that points back had no index.

It took more than twenty-four seconds. For a thousand rows.

Then we did it with an index on that column. Thirteen milliseconds. The same rows and the same rule, but one short look instead of a long search.

PostgreSQL doesn't create that index by itself, and neither does SQL SERVER. In other databases, check it. So before you start, list the foreign keys that point to your table.

And an inspection that does have answers can't be deleted at all. The error message names the table that still needs it. Delete those answers first, by the same rule.

### The second surprise

**MEI:** The second surprise comes at the end. You've deleted almost three quarters of the table. You look at the disk, proud of your work. And the file is exactly as large as before.

Ours was a hundred and thirty-eight megabytes, before and after.

**CHALLENGER:** So was the whole clean-up for nothing?

**MEI:** Not at all. In PostgreSQL, the space inside the file is marked as free, and it's used again. We added five hundred thousand new rows, and the file didn't grow.

If you must give the space back to the disk, there's a command that writes the whole table again. But it locks the table completely while it works, and it needs room for the copy. So plan it like a release. For a table that keeps growing, free space inside the file is useful.

## Part 6 (163 words, about 1.1 min)

### Plan the next one away

**MEI:** If you do this every year, there's a better idea. Divide the table by date. This is called partitioning. Each period is stored as its own part, and an old part is removed as a whole.

In our test, the same rows were in two such parts. Removing both took three hundredths of a second, and the files disappeared from the disk as well.

It isn't free. It's more design work. Queries should filter by date. And a new part must exist before its first row arrives.

### Other databases

**MEI:** SQL SERVER, ORACLE and DB2 each have their own way to write one small step. You'll find a line for each in the article. We didn't run those three, so check them against the documentation of your version.

The idea stays the same. Commit after each step, and stop when a step removes nothing. Try several sizes on a copy. And in SQL SERVER, stay below the level where one table lock replaces many small ones.

## Part 7 (136 words, about 0.9 min)

### Count before you delete

**MEI:** Tomorrow, don't delete anything. Choose your largest log table, and find out three things. Who owns the rule about old rows? How many rows would go, and how many would stay? And is there an index on the date column?

Then ask when the backup was last restored as a test. If nobody remembers, that's your first job, and the clean-up can wait.

### Close

**MEI:** The best clean-up is one that nobody notices. Small steps, clear numbers, and a way to stop.

The procedure, the measurements and the checklist are in the article on the SCAITECHS website.

**NARRATION:** Thanks for watching. The data was invented, and the times come from one small test server, so they show proportions, not promises. The foreign key and partition times come from one run each. Test every step on your own release first.
