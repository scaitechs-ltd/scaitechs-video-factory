# One Join, Double the Cost: Why SQL Totals Grow and How to Stop It: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; SQL = "sequel"; DB2 = "D B two". Read at about 150 words a minute.

Spoken words: 1449. Estimated runtime at 150 wpm: 9:40 plus a 20 s end card.

## Part 1 (87 words, about 0.6 min)

### Hook

**NARRATION:** A cost report runs without an error. The total says one thousand. But the cost lines behind it add up to five hundred and eighty-five.

Nobody typed a wrong number. The report added some of the lines more than once.

**MEI:** I'm Mei, an AI-generated presenter.

We'll look at five small work orders, all invented, and follow the mistake step by step. You'll learn why the total grows, why the quick repairs fail, and how two short checks can prove your next report before anybody else reads it.

## Part 2 (296 words, about 2.0 min)

### Three simple tables

**MEI:** Our database has three tables. The first has one row for each job. The second holds the labour costs. The third holds the material costs. One job can have many lines in each of the last two.

Somebody asks for the cost of each job. So we join the three tables on the job number, and add up the costs. It looks right. It even runs.

Now look at one job. It really has two labour lines, worth two hundred together. And it has three material lines, worth one hundred. So the true cost is three hundred.

The report says eight hundred. That's five hundred more, on a single job, and nothing on the page looks strange.

### Each with each

**MEI:** What happened? Nothing connects one labour line to one material line. They only share the job number. So the database pairs each with each.

Two labour lines, times three material lines, makes six rows. Each labour line now appears three times, so labour becomes six hundred. Each material line appears twice, so material becomes two hundred. Six hundred plus two hundred is eight hundred.

This is often called a fan-out. It gives no error, because the query is valid.

And it hides well. If a job has one labour line and one material line, the answer is right. So a quick test passes, and the report goes out. The error only appears on jobs with several lines, and your test didn't have one.

There's a second fault, too. The report shows only two jobs, and we have five. A plain join keeps only the jobs that have both kinds of line. One of our jobs has only labour. One has only material. And one has no cost yet. All three have disappeared, and there's no message about that either.

## Part 3 (224 words, about 1.5 min)

### Three quick repairs

**MEI:** When people see this, they usually try one of three quick repairs. Let's test them.

The first is a left join. It keeps the jobs that were missing, so that looks better. But the labour for our big job is still six hundred. And for two of the jobs that came back, the total is empty. A number plus nothing isn't the number. In SQL, the result is nothing.

The second repair is to add up only the distinct costs. Our big job becomes right.

**CHALLENGER:** Well, if it's right, isn't the problem solved?

**MEI:** It's right by luck. That word removes equal amounts, not repeated rows. Another job has two real labour lines, of seventy-five each. Two people, or two visits, with the same cost. The correct sum is a hundred and fifty. The repair gives seventy-five.

So it takes away real money, and it does it silently.

And look at how dangerous that is. If you test only the big job, you'll believe that the repair works.

The third repair is to divide by the number of rows. You can make it work for one report. Then somebody adds a third cost table, and it's wrong again.

What do the three have in common? They all try to clean up after the rows were repeated. It's easier if the rows never repeat at all.

## Part 4 (269 words, about 1.8 min)

### Add up first, then join

**MEI:** So here's the real repair. Before the join, bring each cost table down to one row for each job.

Add up the labour for each job. Add up the material for each job. Then join those two short lists to the work orders. Now one row meets one row, and nothing can be repeated. It's a few more lines to write, and it still works when somebody adds a third cost table.

Use a left join for this, so that jobs without costs stay in the list.

The result has all five jobs. Our big one costs three hundred. The others cost sixty, fifty, zero, and a hundred and seventy-five. Add them up, and you get five hundred and eighty-five. That's exactly what the cost lines say.

### Is zero the right word?

**MEI:** There's a small choice in this query. It turns "no lines" into zero, because that's easy to add up.

But talk to the person who reads the report. One of our jobs is still open, and nobody has recorded a cost. "Zero" sounds like a cheap job. "No cost recorded yet" may be more honest.

### What does one row mean?

**MEI:** You can avoid most of this trouble with one question before each join. What does one row of this table stand for? One job? One labour line? One delivery? This is called the grain of the table.

Say it aloud, for both sides. "One row is one job. One row is one material line." If you can hear that they're different, you can already see the danger. Then ask one more thing: is the job number unique in the table that I'm adding? Don't guess. Check it.

## Part 5 (243 words, about 1.6 min)

### The first check: repeats

**MEI:** Now the two checks that I promised.

The first one takes seconds. Before you join a table, ask it which job numbers appear more than once. In our material table, two jobs do. One has three lines, and one has two.

One row in that answer is enough. It tells you that a direct join can repeat your work orders. So add up first.

If the answer is empty, be careful as well. It describes today's data only. Tomorrow, somebody may add a second line. If the column must always be unique, a rule in the database, called a unique constraint, is what keeps it true.

### The second check: control figures

**MEI:** The second check proves the total. Add up each cost table alone, with no join at all. In our case, labour is four hundred and ten, and material is a hundred and seventy-five. Those are your control figures.

If the report covers all jobs, its columns must show the same two numbers. If the report has filters, use the same filters in the control query.

**CHALLENGER:** Isn't it enough to compare the grand total?

**MEI:** No. Compare each column. Two errors can hide each other, when one is too high and the other is too low.

This check finds something else as well. Sometimes a cost line has a job number that doesn't exist. A report that starts from the jobs will never show it. But here, it appears as a difference, and you can go and find it.

## Part 6 (177 words, about 1.2 min)

### Sometimes you don't need a join

**MEI:** There's one more situation, and it's very common. Somebody asks, "How many jobs used material?"

That's a yes or no question for each job. But many people answer it with a join, and count the rows. In our data, that gives six. Six joined rows, not six jobs. We only have five jobs.

The right answer is three. SQL has a word for this question. It's EXISTS. It asks whether there's at least one line, and it doesn't repeat anything.

You could also remove the repeated rows at the end, and get three. But then the database first builds them, and the next reader can't see why. EXISTS says what you mean.

### The left join that changes its mind

**MEI:** And one last trap. You use a left join, so that every job stays in the list. Then you add a condition on the material, for example, more than twenty. If you put it in the wrong place, at the end of the query, the jobs without material disappear again.

Put that condition inside the join itself. In our test, all five jobs then stayed.

## Part 7 (153 words, about 1.0 min)

### Test one report

**MEI:** Tomorrow, choose one cost report that people trust. Find the tables behind it, and add up each cost table alone, with the same filters. Then compare each column.

If they agree, write the control figures beside the report. If they don't, look for a job with several lines on both sides. That's usually where the money has grown.

And put a job like that into your test data. A test with one line on each side will always smile at you.

### Close

**MEI:** A valid query can still give a wrong answer. So know what one row means, and add up before you join.

All the queries, and the five small jobs, are in the article on the SCAITECHS website.

**NARRATION:** Thanks for watching. The jobs and the costs were invented. We ran the queries on PostgreSQL, SQLite and DuckDB, and not on DB2, ORACLE or SQL SERVER, so test them on your own release first.
