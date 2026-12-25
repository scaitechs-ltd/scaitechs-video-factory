# Read a DB2 Access Plan: Five Things to Look at Before You Ask for an Index: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; SQL = "sequel"; DBA = "D B A"; IBM = "I B M"; UNIX = "you nix". Read at about 150 words a minute.

Spoken words: 1477. Estimated runtime at 150 wpm: 9:51 plus a 20 s end card.

## Part 1 (110 words, about 0.7 min)
### Hook

**NARRATION:** A monthly report runs for forty minutes. The team adds two indexes to make it faster. The report still runs for forty minutes, and now the nightly load is slower too.

**MEI:** I'm Mei, an AI-generated presenter.

The team is invented. The problem is very common. Somebody says "add an index" before anybody has looked at what the database is really doing.

You'll learn how to get an access plan without running the query, how to read it, and which five things to look at first. It's about DB2 for Linux, UNIX and Windows, and you don't need to be a DBA. This is general information, with sources in the article.

## Part 2 (250 words, about 1.7 min)
### A route, chosen by estimate

**MEI:** In SQL, you say what you want. DB2 decides how to get it. The part that decides is called the optimizer. It compares many routes, gives each one a cost, and keeps the cheapest. That route is the access plan.

But the optimizer never sees the answer before it starts. It works with estimates of how many rows each step will return. When an estimate is far from the truth, a sensible choice becomes a slow one.

So reading a plan is mostly one question. Where does the estimate leave reality?

### Get the plan, not the wait

**MEI:** DB2 can prepare your query and store the plan without running it. So it's safe, even for a report that takes an hour. The command is called explain plan, and a second tool writes the result to a text file. Many SQL tools can draw it as a picture.

You need two things first. A DBA creates the explain tables, once for each database. And your account needs the right to insert into them, plus the rights that the query itself needs.

**CHALLENGER:** Can I test it with a similar, shorter query?

**MEI:** Please don't. Explain the exact statement that is slow, because a similar one can have a different plan.

And there's a hidden difference. Applications often send a question mark in place of a value, so DB2 plans without knowing that value. If you type the real site code instead, you may get another plan. Explain both versions, and compare them. Then keep the file next to the ticket.

## Part 3 (271 words, about 1.8 min)
### Read from the bottom

**MEI:** A plan looks like a tree. The data starts at the bottom, and it moves up to a step called return. That's you, waiting at the top.

Each step shows its estimated rows. It also shows a cost, in a unit called the timeron. That sounds like a time, but it isn't seconds. Use it to compare two plans for the same query. Don't use it to promise somebody a duration.

You'll soon know the common steps. An index scan reads an index. A fetch gets the rows from the table. A table scan reads the whole table.

That last one has a bad name, and it doesn't always deserve it. If the table is small, or if the report needs most of the rows, reading everything once is the fastest route.

A nested loop join takes each row from the left side, and repeats the right side for it. A hash join builds a lookup table in memory from one side. And a sort puts rows in order.

### The first look: estimated against real

**MEI:** Now the five looks. The first one explains the most, so start there.

Take the lowest step that has a condition, and count the real rows yourself.

Our invented table has two hundred thousand jobs. The report wants the jobs of one site that are on hold. That site has two thousand jobs, which is one per cent. And two thousand jobs in the table are on hold, again one per cent.

If those two facts had nothing to do with each other, you'd expect one per cent of one per cent. That's twenty rows. Without more information, it's a fair estimate.

## Part 4 (271 words, about 1.8 min)
### Ninety-five times too low

**MEI:** The real count is one thousand nine hundred.

One site had put nearly all of its jobs on hold. So the two conditions belong together, and DB2 didn't know it. The estimate was ninety-five times too low.

Not every difference matters. Two or three times too high or too low is common, and often harmless. Look for ten times and more.

For a hard case, DB2 can also record the real rows of each step while the query runs. The article links to IBM's page about that.

### The second look: joins that repeat

**MEI:** Remember the nested loop, which repeats its right side for each row on the left. With twenty rows, that's excellent. With one thousand nine hundred, it's a different story. With a hundred and ninety thousand, it can take all morning.

So check the number on the left first. It tells you whether that join was a good idea.

### The third look: how conditions are used

**MEI:** Further down in the file, you'll see how each of your conditions is used. The best use is a start key or a stop key. DB2 jumps straight to the right part of the index.

The next word is sargable. It means that DB2 checks the condition while it reads. That removes rows early, but it doesn't make the scan shorter. And a residual condition is checked even later, at a higher price.

A function around a column often prevents the best use. Suppose you ask for the year of the report date. The function hides the column from an ordinary index. Ask for dates from the first of January up to, but not including, the next first of January, and the index can be used.

## Part 5 (260 words, about 1.7 min)
### The fourth and fifth looks

**MEI:** We checked that pair in SQLite, with two hundred thousand invented rows. Both versions returned exactly the same rows. The first read the whole table, and the second used the index. DB2 chooses for itself, and may still prefer the table scan. But the second form gives it the choice.

The fourth look is for sorts. A few thousand rows is nothing. Millions of wide rows may not fit in memory, and then the sort goes to disk. Often the cure is to select fewer columns, or to remove a sort order that nobody needs.

The fifth look is at the end of the file, where DB2 can write notes. One of them says that a table has no statistics. If you see it, stop reading. Refresh the statistics first, because the rest of the plan is built on guesses.

### Correct the cause

**MEI:** So what do you do with a wrong estimate?

If the statistics are old, refresh them, rebind the packages, and explain again. If a function hides a column, rewrite the condition. Only then think about an index.

If two columns belong together, DB2 can collect statistics on the pair. That helps when they're related across the whole table. In our example only one site is unusual, so the improvement may be small. Measure it, and keep only what works.

**CHALLENGER:** DB2 has a tool that proposes indexes. Why not just accept its answer?

**MEI:** Because it's a proposal. An index costs space, and every insert must maintain it. And if a supplier owns the application, ask whether an extra index is allowed.

## Part 6 (181 words, about 1.2 min)
### Back to the forty minutes

**MEI:** Let's return to our invented team and their two new indexes.

Their plan estimated twenty rows at the first step, and got one thousand nine hundred. The mistake grew at every join above it. The new indexes didn't correct that estimate, so they didn't help.

So the team removed both. They stored the first step in a temporary table with its own statistics, and joined from there. And they kept both plan files with the ticket, the one from before and the one from after.

### Which query deserves an hour?

**MEI:** Don't start with the query that people complain about. Start with the one that takes the most time in total. DB2 remembers recent statements in its package cache, and the article has a query that lists the top ten.

Compare the rows read with the rows returned. A statement that reads five million rows to return twelve deserves a plan. A total is the exception, because it always reads many rows to return one.

Be careful with that list. The text of a statement can contain real values, such as names. Treat the output as confidential.

## Part 7 (134 words, about 0.9 min)
### One statement tomorrow

**MEI:** For tomorrow, choose one slow statement. Get its plan. Find the lowest step with a condition, and count the real rows. Then divide the bigger number by the smaller one.

If the answer is two or three, look elsewhere. If it's ten or more, you've probably found the place where the plan leaves reality.

### Close

**MEI:** An index is a good answer to some questions. Just make sure that somebody has asked the question first.

The commands, the words of a plan and the checklist are in the article on the SCAITECHS website. We ran nothing on a DB2 server. The commands were checked in IBM's documents for version eleven point five.

**NARRATION:** The team, the plan and the counts were invented. Your version may show more detail, so test each step on your own release first.
