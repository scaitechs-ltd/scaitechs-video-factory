# One Report, 801 Queries: Find and Remove the Query That Runs for Every Row: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; BIRT = "birt"; SQL = "sequel"; DB2 = "D B two"; Oracle and SQL SERVER read as words ("Oracle", "sequel server"); IBM = "I B M"; RDL = "R D L"; XML = "X M L". Read at about 150 words a minute.

Spoken words: 1449. Estimated runtime at 150 wpm: 9:40 plus a 20 s end card.

## Part 1 (96 words, about 0.6 min)

### Hook

**NARRATION:** A weekly work order pack has four hundred jobs. To print it, the report sends eight hundred and one queries to the database.

Each query is fast. The report is so slow that people start it and go for coffee.

**MEI:** I'm Mei, an AI-generated presenter.

The team is invented, and the sources are in the article.

You'll learn how to spot this fault in BIRT and in SQL Server Reporting Services. You'll see how to prove it, how to replace all those queries with one, and how to avoid a repair that's fast, tidy and wrong.

## Part 2 (262 words, about 1.7 min)

### Where eight hundred and one comes from

**MEI:** The pack looks simple. Each job shows its title, then its labour lines, then its materials. The developer tested it with ten jobs, and everybody was happy.

But look inside. The first query reads the jobs. The other two sit inside the job row. They ask for the labour and the materials of that one job, and then of the next one, and the next.

So there's one query for the list. There are four hundred for labour, and four hundred for materials. Together, that's eight hundred and one.

### The cost of asking

**MEI:** Imagine you need four hundred things from a shop. You can take one long list. Or you can walk there four hundred times, for one thing each time. The shop isn't slow. You are walking.

For a database, that walk is the round trip. Send, wait, receive, and start again.

Say one round trip takes twelve milliseconds. Eight hundred and one of them take almost ten seconds, before the report draws anything. Over a slow link, at a hundred milliseconds, the waiting alone is eighty seconds.

**CHALLENGER:** Can't the database team just add an index?

**MEI:** They can, and it may change nothing. No single query is slow, so there's nothing for the index to repair.

In another invented team, a pack took four minutes. They added an index, and the time stayed the same. The report was sending thousands of fast queries, one after another, over a slow link between two buildings. One combined query replaced them. After that, the time went to the drawing of the pages, and they removed the index again.

## Part 3 (274 words, about 1.8 min)

### How to recognise it

**MEI:** So what does it look like in the design?

In BIRT, look for a table or a list inside the detail row of another table. Its data set has a parameter, and that parameter takes a value from the outer row, such as the work order number. Expect the inner query to run again for each outer row.

We didn't test this in BIRT, and settings such as a data cache may change it. So confirm it with a count, which I'll explain in a moment.

Some reports use scripts. There, the same thing can hide inside a loop.

In Reporting Services, and in Power BI paginated reports, look for a subreport in a detail row. Microsoft's documentation says that such a subreport is processed once for each row.

A nested data region is different. It uses the same data set as its parent, so it doesn't send more queries. So don't count every inner table as a fault. Look at which data set it uses.

### Prove it

**MEI:** Now, don't guess. Run the report twice, once for ten jobs and once for a hundred. If the time grows almost in step with the jobs, something may run for each row.

But drawing the pages also takes longer. So don't stop there. Ask your database team to count the statements during one run. You need two numbers. How many statements arrived? And how many had the same text, with a different key?

Reporting Services also has a log that splits each run into data retrieval, processing and rendering. It gives the total time for each phase. So use it to choose which reports need a closer look.

## Part 4 (189 words, about 1.3 min)

### Three ways out

**MEI:** You have three possible repairs.

The first is to combine everything in SQL. One query brings the jobs and all their lines, sorted by job, and the report groups them. For most printed packs, this is the best choice.

The second is to match the data in the report. BIRT can join two data sets, and Reporting Services has lookup functions. It's useful when the data comes from two databases. But both tools read the full sets first, and then match them in the report engine. That's fine for a list of names, and heavy for a million lines.

The third is a link to the detail. Few people read four hundred jobs on a screen. So show the list, and open the detail when somebody clicks. It works well on a screen. On paper, clicking is less effective.

Whichever you choose, the aim is the same. The number of queries should stay small when the number of jobs grows. With three queries matched in the report, you send three. With one combined query, you send one. Ten jobs or four hundred, it makes no difference to that count.

## Part 5 (330 words, about 2.2 min)

### Fast, tidy and wrong

**MEI:** Now the dangerous part. The first idea is usually to join everything at once: jobs, labour and materials.

Take one job with two labour lines and three material lines. Join both, and you get six rows. Every labour hour is counted three times, and every material twice.

We tried it on four hundred invented jobs. The true totals were six hundred hours, and six thousand of material cost.

The single join gave one thousand and forty-eight and a half hours, and a cost of eight thousand. It was one query, it was fast, and the report looked completely normal.

### Stack, don't multiply

**MEI:** The better design puts the lines under each other. First comes a row for the job itself, then its labour lines, then its materials. In SQL, the command that stacks them is called UNION ALL.

Hours and cost sit in separate columns, so each line is added once. In our test, the totals were six hundred and six thousand again. The same truth, with one query.

**CHALLENGER:** Why do we need a separate row for the job? It has no hours and no cost.

**MEI:** Because some jobs have no lines at all. In our test, a hundred and thirty-three of the four hundred jobs had no labour. A plain inner join would have lost them.

So the job row keeps them in the pack, and the report hides that row.

If you need only the totals for each job, it's simpler still. Sum the labour in one subquery and the materials in another. Then join both results to the jobs with a left join. Each side has at most one row for each job, so nothing multiplies.

We ran these designs on one small database, SQLite. We didn't run them on DB2, Oracle or SQL SERVER, and some of them may need small changes.

One more thing, for IBM Maximo. If your work orders are unique only inside a site, join and group on both the site and the work order number.

## Part 6 (131 words, about 0.9 min)

### Does it tell the same truth?

**MEI:** A faster report that shows another number isn't an improvement. So compare before you replace.

Run the old and the new report on the same data, with the same parameters. Compare the number of jobs, and the lines for each job. Then compare the totals, because a wrong join multiplies them. And look for one job without any lines. It must still be there.

Three other things change too. The inner table had its own sort order, so put that order in the query and in the group. A long job can now split across two pages, so repeat its header on the next page. And move the filters into the query. In a paginated report, a filter in the report reads all the rows first, and then throws them away.

## Part 7 (167 words, about 1.1 min)

### Look for the next one

**MEI:** Tomorrow, take the slowest pack you have. Run it for ten jobs, then for a hundred, and write down both times. If the second time is much longer, ask for that count.

Then look for its relatives. A BIRT design and an RDL file are both XML text, so a simple search can show which designs have a table inside a table, or a subreport. Start with the reports that run most often, and those that run at month end.

And add one rule to your report review. Every report is tested with a realistic number of rows, not with ten.

### Close

**MEI:** The next time someone goes for coffee while a report runs, ask them how many jobs it has. You may already know how many queries.

The stacked query and the review questions are in the article on the SCAITECHS website.

**NARRATION:** Thank you for watching. The teams, jobs and times were invented. Test the behaviour and the totals in your own version before you replace a report.
