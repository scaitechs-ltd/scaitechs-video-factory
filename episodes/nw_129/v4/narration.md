# Free Tools for a Maximo Migration: Measure, Sort, Check: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1598. Estimated runtime at 150 wpm: 10:39 plus a 20 s end card.

## Part 1 (150 words, about 1.0 min)

### Hook

**NARRATION:** Every Monday, a manager prints a list of the open work that's older than sixty days.

This Monday, there's a job on it that's forty-five days old.

He counts on his fingers. He counts again. The report ran without an error. The query hasn't changed for years. The only thing that changed is the database underneath.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. The manager and his list are invented. The arithmetic behind it is real, and we'll get to it.

Before a Maximo migration, three questions need an answer. How big is the old system? Which scripts are really our work? And which queries will quietly give a different answer? There are three small free tools for that. I'll tell you what each one does. And I'll tell you what it doesn't do, because that part matters more.

## Part 2 (169 words, about 1.1 min)

### A plan without a ruler

**MARK:** Many plans are written before anybody has measured anything. So the size is a guess. Every script looks like work. And nobody knows which reports will change their minds.

The three tools take one question each. One measures. One sorts. One checks. You can use one without the others.

They work offline, and nothing is uploaded. The measuring queries run in your own database client. The other two only read text files. They never connect to a database. They do need Python, so check that your organisation allows it.

**CHALLENGER:** Free tools, with no support contract. Why would we trust them?

**MARK:** You shouldn't, until your own database administrator has read them. That's one of the advantages. You can read every line. But the rules are limited, there's no contract behind them, and they come without a warranty.

You can also do the work by hand, buy a vendor's tool, or bring in specialists. Or mix them. SCAITECHS is independent, by the way, and isn't connected with IBM, ORACLE or Microsoft.

## Part 3 (313 words, about 2.1 min)

### Measure first

**MARK:** The first tool is a set of read-only queries and a workbook. It works for ORACLE, DB2 and SQL SERVER. It never creates, changes or deletes anything.

Your administrator reads the file. Then they run it with a read-only account, on a recent copy, or in a quiet hour. You copy the results into the workbook, and it tells you how big you are, how fast you're growing, and how many people are there in the busiest hour.

Let me show you why that's useful. These figures are invented.

The database is five hundred gigabytes. The attachments are nine hundred. So today, that's one thousand, four hundred.

Now look at five years from now. The database grows by about a hundred and twenty a year. That's six hundred more, so one thousand, one hundred. The attachments grow by a hundred and fifty a year. That's seven hundred and fifty more, so one thousand, six hundred and fifty. Together, two thousand, seven hundred and fifty.

Add a quarter as spare room, and you're at about three thousand, four hundred and forty.

So the number to discuss is more than twice the size of today. If you'd planned with today's size, you'd have run out of room.

### What it can't tell you

**MARK:** It can't tell you how many licences to buy. And it has some honest limits.

It sees only the rows that still exist. If somebody deleted old records, the growth looks smaller. The busiest hour is an estimate, from the log of sign-ins. If that log isn't there, there's no answer. And an empty result is never proof of zero.

There's one more warning, for ORACLE users. Some performance views can need a paid pack. The file leaves them out, on purpose. If you think of adding one, ask the person who owns your licences first. A query that works isn't proof that you're allowed to use it.

## Part 4 (274 words, about 1.8 min)

### Sort before you convert

**MARK:** The second tool is for people who are moving from ORACLE to DB2.

Somebody exports the scripts that create the tables, the indexes and the views. And everybody says, "We have to convert all of that."

But you don't. Maximo can create most of its own objects on DB2. So the first job isn't converting. It's sorting. Which scripts belong to Maximo? Which come from its own configuration? And which ones does Maximo know nothing about?

The tool puts everything into one of those groups. And it converts an unknown object only when every part of it has a clear rule.

### Nothing gets lost

**MARK:** Here's what I like about it. It counts.

In the invented example, thirty-nine entries go in. Fourteen come out as a draft for DB2. And twenty-five go on a list, each with a reason. Fourteen and twenty-five make thirty-nine. If the numbers don't agree, the tool writes no files at all.

**CHALLENGER:** Twenty-five out of thirty-nine? It failed on most of them.

**MARK:** It looks like that, doesn't it? But open the list. Four of them belong to Maximo or its configuration, so nobody should convert them. Five aren't scripts for an object at all. And sixteen are unknown, and need a person to decide.

So the list isn't the failure. The list is the work. The dangerous tool is the one that skips something, and doesn't mention it.

It doesn't convert triggers, packages or data. It depends on marks inside Maximo, and a mark isn't proof. So compare the result with a clean installation at the same level. And your administrator reads every converted line, and tries it on an empty test database first.

## Part 5 (312 words, about 2.1 min)

### Back to Monday's list

**MARK:** And now, our manager with his forty-five days.

The third tool reads your ORACLE queries, and marks the ones that behave differently on DB2. Some of them stop with an error. Those are the friendly ones. The others run, and give you a different answer.

Here's the one that caught him. The report subtracts one date from another. On ORACLE, the result is a number of days. Forty-five days is forty-five.

DB2 does it in another way. It gives you years, months and days, packed together into one number. So forty-five days can come back as one month and fifteen days. Written together, that's a one, and then a fifteen. A hundred and fifteen.

And the report asks, "Is it more than sixty?" Well, a hundred and fifteen is more than sixty. So the job goes on the list. There's no error message. Just a manager, counting on his fingers. And if the dates also hold a time, the number gets much larger.

The repair is simple. Don't subtract the dates. Ask whether the date is earlier than today, minus sixty days. Then compare the two lists, row by row, on a copy.

### A question for a person

**MARK:** The tool can rewrite the safe cases. In the example, with the file of column types, eight queries go in. Five are converted, and three are listed for a person.

**CHALLENGER:** Why can't it do all eight?

**MARK:** Imagine that a query looks for an empty description. What did the author mean? Text with nothing in it? Or no text at all? No tool can know that. Somebody has to ask.

It doesn't run your queries, and it doesn't compare the results. It can't look inside a view, and it doesn't convert program code. It also expects a normal DB2, without the ORACLE compatibility setting. So your administrator still runs each query on both databases, with the same data, and compares.

## Part 6 (233 words, about 1.6 min)

### What was tested, and what wasn't

**CHALLENGER:** Were these tools tested?

**MARK:** Yes, and I want to be exact about it. Automated tests ran on the twenty-third of December, 2026, on temporary databases, with invented tables only.

The measuring queries ran on ORACLE, DB2 and SQL SERVER, and all the checks passed. The article has the versions. For the second tool, the sample scripts ran on ORACLE, and the converted ones on DB2. The two were compared, and that passed too. And for the third tool, seventy-seven cases were compared on both databases, and all of them behaved as expected.

Now the other half. Nothing was tested on a real Maximo database. The tools weren't tested on Windows. And the workbook was recalculated with LibreOffice, but never opened in Microsoft Excel.

So start on a copy. And if a result surprises you, stop.

### Before you trust a number

**MARK:** Get permission for the files, in writing. Keep the results confidential. Write the date, the system and the version of the tool beside each result. And measure again after the end of a month, because a quiet week hides the busy hour.

And listen for certain sentences. "It gave no error, so it's finished." Or, "We've converted fourteen." Ask about the other twenty-five.

An AI assistant, if yours is approved, can explain a difficult trigger, or draft a query. Don't give it real scripts or data without permission. And a person decides whether two results are the same.

## Part 7 (147 words, about 1.0 min)

### If you do only one thing

**MARK:** You don't need all three tools this week. If you do only one thing, measure.

Ask for approval of the first file. Give it to your administrator, with a coffee. Run it on a copy. The figures will help you, even if your database never moves.

And then look at the size in your plan, and ask who measured it.

### Close

**MARK:** The article is on the SCAITECHS website, with the three downloads, the examples and all the limits.

And our manager? His list has the right jobs on it again. The forty-five-day job has gone back to being young.

He still counts on his fingers. I think that he's right.

**NARRATION:** Thanks for watching. The figures and the people were invented. The tools are free and come without a warranty. Read the licence terms of your own databases, and let your database administrator check everything on a copy first.
