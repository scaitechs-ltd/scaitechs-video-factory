# One Slow List, One Good Index: Read the Plan Before You Add Anything: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; SQL = "sequel"; DB2 = "D B two". Read at about 150 words a minute.

Spoken words: 1460. Estimated runtime at 150 wpm: 9:44 plus a 20 s end card.

## Part 1 (89 words, about 0.6 min)

### Hook

**NARRATION:** One list, one million work orders, and fifty rows on the screen. To find those fifty rows, the database read the whole table, and threw away nine hundred and ninety-eight thousand, seven hundred and thirty-three others.

**ADA:** I'm Ada, an AI-generated presenter.

When a list is slow, everybody has a different index to suggest. So we measured four of them, on invented data. You'll see why the order of the columns decides the result, how to read a plan in about a minute, and what each extra index costs you.

## Part 2 (231 words, about 1.5 min)

### One query

**ADA:** Let's start with the list itself. A planner opens it all day. It shows the fifty oldest open jobs of one site. There are forty sites, and about five per cent of the jobs are open.

It's tempting to add an index straight away. Please don't. Start with the plan. The plan shows how the database finds the rows.

In PostgreSQL, you put one command in front of the query, called explain analyse. DB2, ORACLE and SQL SERVER have their own tools for the same purpose.

But be careful. This command really runs the statement. For a select, that's fine. For an update or a delete, use it inside a transaction that you roll back. And never try it first on production.

### Three lines to read

**ADA:** A plan can look frightening. You need only three lines to begin.

Look for the words "sequential scan". They mean that the database read the whole table.

Look for "rows removed by filter". That's wasted work. In our list, it was almost a million rows.

And look for the buffers. They count the pages that the database touched. A page is a small block of the table, eight kilobytes here. Our query touched eighteen thousand, one hundred and eighty-two of them.

I like pages better than milliseconds. The time changes with the load on the server, and with what's already in memory. The number of pages is much steadier.

## Part 3 (333 words, about 2.2 min)

### Four indexes

**ADA:** Now the experiment. We built one index at a time, and ran the same query twice each time. The numbers come from the second run.

With no index, eighteen thousand pages.

First, an index on the due date. The list is sorted by date, so that sounds sensible. It touched more than thirty-two thousand pages. That's more than with no index at all.

Why? The index gives the right order. So the database starts at the oldest job, and checks each one. Is it open? Is it our site? It had to discard over thirty-two thousand rows before it had its fifty.

On the clock, it still looked better: forty-six milliseconds, and not a hundred and fifty-six. That's why I check the pages as well.

Second, an index on the site. That finds the site's twenty-five thousand jobs quickly. But they lie all over the table, so the database still visited every page. Eighteen thousand again, and eighty milliseconds.

Third, an index on three columns: due date, then site, then status. Much better. Two hundred and twelve pages.

And the fourth has the same three columns in another order. Site, then status, then due date. Fifty-three pages.

In time, the list went from a hundred and fifty-six milliseconds to a small part of one millisecond.

### Why the order matters

**ADA:** Think of a phone book. It's sorted by the last name first, and then by the first name. If you know the last name, you're there in seconds. If you only know the first name, you have a long evening.

An index works in the same way. So put the columns with an equals sign first. That's the site and the status. Then put the column for the range and the sorting. That's the due date.

Now all the open jobs of one site lie side by side, already in date order. The database goes to the first one, reads fifty, and stops. It doesn't even need to sort them, so that step has gone from the plan.

## Part 4 (237 words, about 1.6 min)

### When the first column is missing

**ADA:** That index helps other questions, too. A search on the site alone, or on the site and the status.

It helps much less when the site is missing. We counted the open jobs of one day for all sites. The database read almost five thousand pages of the index, to find fifty-six rows.

This can change with the version, because the makers improve how an index is read. We tested PostgreSQL sixteen. So look at the plan on yours.

### Don't hide the column

**ADA:** Here's a mistake that makes a good index almost useless. An index stores the value of the column. If your query changes the value first, the sorted order may not help.

For example, somebody turns the site code into capital letters inside the query, just to be safe. That one small function cost almost five thousand pages.

Dates have the same trap. You want November, so you turn each date into text, and compare the text. But the text isn't in the index. Only the date is. In our test, the database read all one thousand, two hundred and seventy-six open jobs of the site, and kept thirty.

Write a start date and an end date, and leave the column alone. With that change, the same count touched four pages of the index, and not ten.

And if you must search on a calculated value, some databases can index that calculation. Clean data is still the better answer.

## Part 5 (257 words, about 1.7 min)

### Only the open jobs

**ADA:** Remember that only five per cent of the jobs are open. The list never asks for closed ones. So why should the index hold them?

A partial index holds only the rows that match a condition. Ours has the site and the due date, for open jobs only. It read fifty-two pages for our list, almost the same as before. But its size was one and a half megabytes, and not thirty-nine.

SQL SERVER has the same idea, under the name filtered index. There's one condition. The query must contain the same rule, or the database can't use it.

### What it costs

**CHALLENGER:** If indexes are this good, why not add all of them and stop worrying?

**ADA:** Because every index is a second copy of some columns, and the database must keep each copy correct.

We loaded two hundred thousand rows into an empty table. Without an index, it took less than a third of a second. With four indexes, it took between three and four seconds.

Each new row can need five writes: one for the table, and one for each index. The database does that work each time somebody saves a job.

So an index has to earn its place. Before you add one, look for an existing index that starts with the same columns. One can often replace the other, and then you have one copy to keep correct, not two.

And before you remove one, check a full business cycle. An index that looks unused in March may serve the report at the end of the year.

## Part 6 (177 words, about 1.2 min)

### Test with real sizes

**ADA:** A few cautions before you try this at work.

Use realistic data. On a table with five hundred rows, reading everything is fast, and the database is right to do it. You'd learn nothing about your index.

Compare what the plan expects with what it finds. If it expects ten rows and finds a hundred thousand, update the statistics first. Every database here has a command for that, and it's a much smaller step than a new index.

**CHALLENGER:** And if the table belongs to a product that we bought?

**ADA:** Then ask the vendor before you add an index. An upgrade may remove it, and support may ask about it.

Our own test has limits, too. It ran on one small server, with the whole table in memory. Nothing ran on DB2, ORACLE or SQL SERVER. Your times will be different, and other databases choose their plans in their own way. So repeat the measurement on yours.

And for heavy reports, an index isn't always the answer. Sometimes it's better to take the report off the production database.

## Part 7 (136 words, about 0.9 min)

### One complaint, one plan

**ADA:** Tomorrow, take one complaint about a slow list. Get the exact query, and the exact values that are slow. On a test copy, look at the plan, and write down two numbers: the rows removed, and the pages.

Those two numbers will tell you more than five opinions. If you do add an index, measure again with the same values, twice. Then write down which query it's for. In two years, somebody will thank you.

### Close

**ADA:** Equal columns first, then the date, and only as many indexes as you can explain.

The queries, the plan and all the measurements are in the article on the SCAITECHS website.

**NARRATION:** Thanks for watching. The work orders and sites were invented, and the times come from one test server. Test each index on your own release before it goes to production.
