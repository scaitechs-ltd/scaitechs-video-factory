# Test Your SQL With Nine Rows: Small Data, Known Answers, No Surprises: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; SQL = "sequel"; SQL SERVER = "sequel server". Read at about 150 words a minute.

Spoken words: 1451. Estimated runtime at 150 wpm: 9:40 plus a 20 s end card.

## Part 1 (91 words, about 0.6 min)

### Hook

**NARRATION:** The report says ninety-four point two per cent. Is that right?

It looks right. Then again, ninety-three point seven would look right as well.

**MEI:** I'm Mei, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. All the jobs in it are invented.

You'll see how nine small rows found three mistakes in a query that reads perfectly well. You'll learn how to choose those rows, how to let the database compare the answers, and how to find out whether your test is any good.

## Part 2 (212 words, about 1.4 min)

### Turn it round

**MEI:** Most reports are tested like this. Somebody writes a query, runs it on real data, looks at the numbers, and nods. The trouble is that nobody knows the right answer. A million rows can't tell you that you're wrong. And the rare case, the one that breaks your query, hides somewhere in the middle of them.

So turn it round. Take a few rows, few enough to work out by hand. Choose them because they're difficult. Then you know the right answer before the query runs.

### One sentence for each case

**MEI:** Our invented report gives each job one of four results. On time means finished at or before the due time. Late means finished after it, or not finished when the due time has passed. Not due means not finished, and there's still time. And no date means that the job has no due time.

Cancelled jobs don't count. A job without a status does count, because somebody must look at it.

Two words need care. "Passed" means before the moment of the report. And "at or before" means that a job finished in the exact minute is on time.

If you can't write a sentence like that, ask the owner of the report now. It's a much nicer conversation than the one after the first complaint.

## Part 3 (236 words, about 1.6 min)

### Nine rows, nine reasons

**MEI:** Now we choose the rows. Every row has one reason to exist.

Two are normal. One job finished early, and one finished late.

Then we go to the edges. Job three finished in the exact due minute. Job four has been open and overdue for weeks. Job five is overdue by only half an hour. Job six has no due time. Job seven is cancelled. Job eight is due at the exact moment of the report. And job nine has no status.

Next to them, we write the expected answers. There are only eight. Job seven isn't on that list, and that's a test too. It proves that the query leaves it out.

Look at job eight again, because it's a mean one. Due at midnight, and the report is for midnight. Has the time passed? By our sentence, no. "Passed" means before that moment. So the answer is "not due". You can only write that down because the rule was clear first.

### A clock you can set

**MEI:** There's one more thing to prepare. If a query uses today's date, it gives another answer tomorrow. Then no fixed answer can be right.

So pass the moment of the report in as a value. Our report runs for midnight at the start of the first of December.

Now you could also run the report for an earlier moment. Be careful with that, because the finish times in the table are still today's.

## Part 4 (241 words, about 1.6 min)

### Three mistakes

**MEI:** The comparison is simple. Ask for every expected row that the query didn't return. Then ask for every row it returned that you didn't expect. If both lists are empty, the test has passed.

Ours weren't empty.

Job three should be on time, and the query said late. It asked for "before the due time", and not for "at or before". One small sign.

Job six should say no date, and the query said not due. There was no due time to compare with. So no condition was true, and the job fell into the last answer, the one for everything else.

And job nine wasn't there at all.

**CHALLENGER:** One missing job in a report. Is that really so bad?

**MEI:** It's the most dangerous of the three, because nothing in the report shows it. The query asked for jobs whose status is not "cancelled". In SQL, a comparison with an empty value is neither true nor false. And the filter keeps only what's true.

So "not cancelled" quietly removed every job without a status. Those are the jobs that somebody should look at.

The article has the corrected version. It checks for a missing date first, and it says plainly that an empty status belongs in the report.

Run the comparison again, and both lists are empty. The first version read well, and a person looking at a big result would probably have accepted it. Three rows out of nine didn't.

## Part 5 (296 words, about 2.0 min)

### The blind spot

**MEI:** The comparison has a blind spot of its own. It compares lists without repeats. We changed the query so that it returned every row twice, and the test still said that all was well.

PostgreSQL has a version that counts repeats, and it found the eight extra rows. SQL SERVER and SQLite don't have it. There, compare the number of rows too. Eight expected, eight returned. A join that repeats rows would show at once.

### Test the test

**MEI:** Now, how do you know that your test works? A test that can never fail is worse than no test, because people trust it.

So break the query on purpose. Change one small thing, and run the test. It must fail, and it must name the job. Then put the change back.

We did that five times. Four times, the test noticed. It named job three, then job eight, then job nine, then job six.

The fifth time, we removed a whole line. That was the line that calls a job late when it finished after its due time. And the test stayed green.

So either the line does nothing, or a row is missing. We looked. When a job finishes late, its due time is normally in the past as well. The next line calls it late anyway.

The line matters in only one case. You run the report for an earlier moment, and the job was due, and finished, after that moment. By our written rule, it's late. So we added job ten. The correct query still passed. Without the line, the test now failed.

That's why the green result was the useful one. A test that goes red tells you about the query. A test that stays green, when you've just broken something, tells you about the test.

## Part 6 (238 words, about 1.6 min)

### A question for the owner

**MEI:** Job ten did something else, too. It was due at ten in the morning on the first of December, and it finished at twelve. But the report is for midnight. Should a report for midnight know about something that happened twelve hours later?

That isn't a question for the person who writes the SQL. It's a question for the owner of the report.

And that's my favourite part of this method. A business owner can't read your query. But they can check nine rows and say, "No, that one is late." So show them the nine rows before you show them the report. If they disagree with an answer, you've found the mistake on the cheapest day possible.

### Keep it, and know its limits

**CHALLENGER:** Do we have to buy a tool for this?

**MEI:** Not to start. When you have ten or twenty tests, a framework helps to run them all and to report the result. There's one called pgTAP for PostgreSQL, and one called tSQLt for SQL SERVER.

Use an empty test database, never production. Keep the rows, the answers and the query together in version control. Run the test at every change, before the review. And for each fault in real life, add the row that shows it.

Small data has limits, though. It doesn't test speed. For that, use a large copy. And it doesn't find dirt in real data. For that, you need data quality rules that run on every load.

## Part 7 (137 words, about 0.9 min)

### Tomorrow morning

**MEI:** Tomorrow morning, take one report that people trust, and write its rule in plain sentences. No SQL yet.

Then make four difficult rows. One exactly on the limit, one with no date, one with no status, and one that shouldn't appear at all. Write the right answer next to each of them, and only then run the query, on a test database.

You may get four correct answers. You may also get a short, very useful surprise.

### Close

**MEI:** Write the answer first, and then ask the question. In school, that was called cheating. Here, it's called testing.

The article on the SCAITECHS website has all the statements, tested on PostgreSQL. The notes on SQL SERVER weren't run.

**NARRATION:** Thanks for watching. The jobs and the report were invented. Try the test on your own database and your own release.
