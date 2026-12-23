# A Star Schema for CAFM Reporting: The Model Behind Dashboards People Trust: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1570. Estimated runtime at 150 wpm: 10:28 plus a 20 s end card.

## Part 1 (146 words, about 1.0 min)

### Hook

**NARRATION:** Two people walk into the monthly meeting. Each one has a sheet of paper.

The first sheet says that ninety-four per cent of the jobs were completed on time. The second one says eighty-nine.

It's the same month. The same buildings. The same hundred jobs.

The meeting was planned for one hour, to talk about the service. After fifty minutes, they're still talking about the paper.

**MEI:** I'm Mei, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. The meeting and its numbers are invented. I'll mention MRI Evolution today, so you should know that MRI Software isn't affiliated with SCAITECHS.

By the end, you'll know where those five jobs went. And you'll know how to build one model, between your maintenance system and your reports, so that "completed on time" means the same thing on every sheet of paper.

## Part 2 (293 words, about 2.0 min)

### Nobody made a mistake

**MEI:** When two reports disagree, people look at the chart. Perhaps the colour's wrong. Perhaps somebody clicked something.

It's almost never the chart. The usual cause sits underneath. Each report reads the tables of the live system directly, with its own filters, and with its own private idea of the word "completed".

Is a job completed when the technician leaves? When somebody closes it in the office? Do we count the cancelled ones? Every person who builds a report answers those questions alone, on a Tuesday, and tells nobody.

So the idea is simple. The reports stop reading the live tables. They all read one shared model. The rules are applied once, before the data gets there. And every number can be traced back to its record.

This works for any CAFM or asset management system. IBM Maximo and MRI Evolution are two examples.

### What happened, and how we describe it

**MEI:** The shape of that model has a pretty name. A star schema.

In the middle, there's a table with what happened. One job, one row. That's called a fact table.

Around it, like the points of a star, are the tables that describe it. Where was it? Which asset? What was the status, and the priority? On which date? Under which contract? Those are the dimensions.

**CHALLENGER:** The live system already has all of that. Why copy it into another shape?

**MEI:** Because the live system was designed for entering work. It has many tables, many joins, and its history is spread all over the place. It's a very good kitchen. But you don't seat your guests between the oven and the sink.

Power BI is designed for the star, and Microsoft's own guidance recommends it. The data compresses well, and the formulas stay short, because the filters flow in one direction.

## Part 3 (225 words, about 1.5 min)

### One sentence for each table

**MEI:** Now the first real decision, and it isn't technical. What does one row mean?

That's called the grain. You write it down, for each fact table, in one sentence.

In the task table, one row is one job, with the dates when it was reported, when it was due, and when it was completed. That table tells you whether you were on time.

In the second table, one row is one change of status. It tells you how long jobs wait.

In the third, one row is one planned visit. It tells you whether the maintenance that was due was also done.

And in the fourth, one row is one line of cost, linked to its job.

If you can't finish the sentence, stop there. A table where one row means "well, it depends" will hurt you later.

And give the backlog a table of its own. Every day, take a photograph of the open jobs, and keep it. It's much easier than asking every report to calculate what was open last March.

### One language

**MEI:** The second decision is about words.

In Maximo, a finished job has one status. In MRI Evolution, it has another. The people in the building don't care. They want to know whether it's finished.

So you make a mapping. Each word from each system gets one reporting value. Two systems, one language.

## Part 4 (273 words, about 1.8 min)

### The things that go missing

**MEI:** Here are three small rules that save a lot of trouble.

First, the keys. Give each record a new key, made by the warehouse, so records from two systems can live in one table. But keep the name of the old system and the old key beside it. Then anybody can take a strange number, and follow it back to the original job.

Second, the history. Imagine that a building moves to another contract in January. What should last year's jobs say? They should still belong to the old contract. So for that kind of change, you add a new row, with dates that say when it was valid. But if somebody only corrects a spelling mistake, write over it. Nobody needs a history of spelling.

And third, my favourite. The unknown.

Some jobs have no asset. Some have a status that nobody has mapped yet. What happens to them?

**CHALLENGER:** We leave them out, until somebody fixes the data.

**MEI:** And then the total is too small, and nobody knows why. The job disappears without a sound.

So give them a place. It's called "unknown", and it stays in the totals, where everybody can see it. It's a little embarrassing. That's the point. Things that everybody can see get fixed.

### Three dates, one calendar

**MEI:** And the dates. A job has at least three. Reported, due and completed. They all connect to one date table, but only one of those connections is active. The others wait until a measure asks for them.

That one table also knows the financial year, the reporting periods of the contract, the first day of the week that you agreed, and the public holidays.

## Part 5 (310 words, about 2.1 min)

### Where the five jobs went

**MEI:** So now we can go back to our two sheets of paper. A hundred jobs. Ninety-four, or eighty-nine.

Five jobs had been waiting for somebody to open a locked door. In the contract of our invented example, that waiting time stops the clock.

The first report took the pause away. The second one didn't know about the pause. For the second one, those five jobs were late.

Neither person was careless. They had two different clocks, and nobody had told them.

### Decide it once

**MEI:** So decide it once. The rules live in one place, between the source and the star. That place is called staging. Which statuses count as completed? Which kinds of work belong to the contract?

And for each job, you do four steps. Start the clock at the agreed moment. Take out the agreed pauses, and the hours when nobody works. Compare the result with the target. And write a flag on the row. On time, or not on time.

After that, the measure in Power BI is almost boring. It counts the flags. And if somebody doesn't believe it, you open one row, and you look.

**CHALLENGER:** I can do the pauses in a formula in Power BI. It's quicker.

**MEI:** For that report, yes. And then somebody does it again in the next report, slightly differently. That's how we got two sheets of paper.

Build the rules in SQL, in a reporting database. SQL can be reviewed, it can keep its versions, and other tools can use it too. Then Power BI only reads tables that are ready.

And one more thing, which isn't software at all. Write down each measure in plain words. When does the clock start? What stops it? What's excluded? Then ask the contract team to sign it. The article calls this a measure catalogue. A signature today is much cheaper than a debate every month.

## Part 6 (171 words, about 1.1 min)

### Who sees what

**MEI:** Now you have one model, and many readers. Each customer, and each area team, should see only its own part.

Power BI can do that with row-level security. You filter by contract, and everybody uses the same model.

But please remember this one. It works for people who have the Viewer role, or who use an app. The admins, the members and the contributors of a workspace see every row. So test it with real accounts for each audience, and don't make somebody a member because it was easier.

And for speed, load the large tables in steps. The recent periods, not the whole history, every time.

### Before the applause

**MEI:** And before anything goes live, compare. Count the jobs by month, by status and by building. Do it in the model, and do it directly in the source system.

**CHALLENGER:** And if we're only three jobs apart?

**MEI:** Then go and find the three jobs. Publish only when the numbers agree, at that level. Not "nearly". A dashboard has one first day, and people remember it.

## Part 7 (152 words, about 1.0 min)

### This week

**MEI:** Here's one small thing to do this week.

Ask three people, separately, what "completed on time" means. When does the clock start? What stops it? Write down the three answers, word for word.

If they're the same, congratulations. Put it on one page, and get it signed. If they aren't, don't open Power BI yet. You've just found the real work.

### Close

**MEI:** The article is on the SCAITECHS website, with the star, the four fact tables, the two example measures and the checklist.

And our meeting? The next month, there was one sheet of paper. It had one number, and a page behind it that said what the number meant. They talked about the locked door for ten minutes, and then they gave somebody a key.

**NARRATION:** Thanks for watching. The meeting and its numbers were invented, and your own contract decides what counts. Check the vendors' documentation for the versions that you use.
