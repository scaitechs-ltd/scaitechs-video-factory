# The Night With 25 Hours: Clock Changes and Job Durations in SQL: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; SQL = "sequel"; UK = "U K"; UTC = "U T C"; GMT = "G M T"; DB2 = "D B two". Read at about 150 words a minute.

Spoken words: 1461. Estimated runtime at 150 wpm: 9:44 plus a 20 s end card.

## Part 1 (96 words, about 0.6 min)

### Hook

**NARRATION:** A repair starts at ten to two in the morning. It ends at ten past one, on the same morning. And both times are correct.

Your report says it took minus forty minutes. That's quick, even for a very good engineer.

**MARK:** I'm Mark, an AI-generated presenter.

Twice a year, local time jumps, and reports show jobs that are too long, too short, or negative. You'll learn how to find those rows, which ones you can repair, and how to store times so that it stops. The jobs are invented, and we'll use the UK time zone.

## Part 2 (284 words, about 1.9 min)

### Two nights a year

**MARK:** In the UK, clocks go forward by an hour on the last Sunday in March. They go back by an hour on the last Sunday in October. The next changes are on the twenty-eighth of March and the thirty-first of October, 2027. Other countries use other dates, or don't change at all.

In March, one o'clock becomes two o'clock. The day has twenty-three hours, and the hour from one to two doesn't exist.

In October, two o'clock becomes one o'clock. The day has twenty-five hours, and the hour from one to two happens twice.

If you work by day, you may never notice. You'll get an extra hour in bed, or lose one. But night shifts, alarms, plant running hours, interfaces and overnight targets all feel it.

### The same shift, three lengths

**MARK:** Take one shift, from ten in the evening until six in the morning. The clock says eight hours, every time.

On an ordinary night, that's true. On the October night, the team was there for nine hours. On the March night, seven.

If your table stores local times, and nothing about the zone, a simple subtraction always gives eight. So in October, somebody worked an hour that your report doesn't believe in. In March, the report invents one, and nobody rings to complain about that.

The repair is to tell the database what the value means. This is a UK clock time. Then it can look up the offset for that date, and give you nine, seven and eight.

One detail matters. Turn each moment into world time first, and subtract afterwards. In one of our trials, subtracting directly gave the wrong length for the long October day, because the session was set to another time zone.

## Part 3 (272 words, about 1.8 min)

### The rows that nobody can repair

**MARK:** That fixes the shifts, because they start and end at clear times. Now for the difficult ones, inside the hour that happens twice.

Our repair from ten to two until ten past one is one of them. There's only one sensible reading. It started in summer time and ended in winter time. So it took twenty minutes.

The next job runs from twenty past one until ten to two. That looks innocent. It took thirty minutes. Or it took ninety, if the clocks changed in between. Nothing in the row can tell you which.

**CHALLENGER:** Surely the database would give me a warning?

**MARK:** You'd think so. It doesn't complain. It chooses one meaning, and carries on.

In our test, PostgreSQL took winter time. Other products can choose the other meaning, which is summer time. For SQL SERVER, we couldn't confirm which one it takes. So don't assume that two respectable products give the same answer. Test yours before you rely on it.

The March night has the opposite problem. One job starts at half past one, a time that didn't exist in the UK that night. Somebody typed it by hand, or a device had the wrong setting. PostgreSQL returned half an hour, without a word.

### Evidence, not a formula

**MARK:** So please don't correct these rows with a formula. Look for other evidence first. A server log. The order of the job numbers. A message with a time in UTC. Or the person who did the work.

If there's nothing, mark the duration as unknown, and leave the row out of the average. "We don't know" is a perfectly good answer. It's just not a popular one.

## Part 4 (190 words, about 1.3 min)

### Make a short list

**MARK:** How do you find them? You need one small table, with the risky hour of each clock change. Fill it once, for the years in your data.

Then ask which jobs start or end inside one of those hours. The query is in the article. In our test, it returned three jobs out of six: the two October puzzles and the impossible March start.

The long shifts aren't on that list. Their start and end are clear, so the time zone repairs them. A query handles the many, and a person looks at the few.

### Days that aren't twenty-four hours

**MARK:** Daily figures have the same weakness. Take a machine that never stopped on the twenty-fifth of October 2026. It ran for twenty-five hours. Divide that by twenty-four, and its availability is a hundred and four per cent.

That's a remarkable machine. Do buy another one.

Or calculate the real length of each day. Twenty-four, twenty-five or twenty-three hours. Put that number in your date table, as a column, and every report can use it.

Watch the meters, too. A counter that's read at midnight shows more use on the long day, although nothing has changed.

## Part 5 (304 words, about 2.0 min)

### What does tomorrow mean?

**MARK:** Here's one for your targets. "Within twenty-four hours", and "by the same time tomorrow". Normally, they're the same. On a change night, they aren't.

A call comes in at noon on the twenty-fourth of October 2026. Twenty-four hours later, the clock shows eleven in the morning. The same time tomorrow is twelve.

That's an hour of difference, and it could decide whether you met the target. So ask the owners of the target which one they mean. Write it down, before the night when it matters.

### Store the moment and the place

**MARK:** Now for the lasting solution. Record what happened, without any doubt.

Store the time in UTC. That's a world time that never changes its clocks. Next to it, store the name of the time zone of the site. Then calculate the local time when you show it on a screen or a report.

Try it on our first repair. In UTC, it starts at ten to one and ends at ten past one. Twenty minutes, and nobody has to guess. The technician still sees the same local times as before.

Store the name of the zone, not only the offset. "Plus one hour" is true for one moment. The name also works next season, and it still works for a future visit if a country changes its rules.

**CHALLENGER:** So everything goes into UTC, and we're finished?

**MARK:** Nearly. There's one exception: the future appointment. If you plan a visit for nine o'clock next summer, you mean nine o'clock on the wall of that building. So keep the local time and the zone name, and calculate UTC from those.

And if it's a vendor's product that you can't change, don't change how it stores its times. Find out from the documentation, or from the vendor, whether it saves UTC or local time. Then convert the values in your reporting copy.

## Part 6 (164 words, about 1.1 min)

### A name that misleads

**MARK:** Each database has its own words for this. PostgreSQL and ORACLE use the name Europe, London. SQL SERVER calls it GMT Standard Time.

That name has caused some confusion, and I can see why. In spite of the word "standard", it follows UK summer time.

In DB2, the functions for time zones depend on the platform and the version. So check the manual of your release.

And the rules themselves live in the software, not in your query. When a country changes its rules, the operating system or the database needs an update. Ask who installs it. If everybody looks at somebody else, you've found a gap, and it's much nicer to find it now.

### What we tested

**MARK:** We ran all the queries on PostgreSQL and on DuckDB, with invented jobs, and with three different time zones set for the session. Both gave the results you've heard. We didn't run the lines for SQL SERVER and ORACLE, and nothing ran on the database of a maintenance product.

## Part 7 (151 words, about 1.0 min)

### Before the next change

**MARK:** Tomorrow, look at the tasks that your systems run at night. Is anything scheduled between one and two in the morning, local time?

A task like that may not run in March, and it may run twice in October. It depends on the scheduler, so read its manual, or choose another hour.

Then list the jobs in the risky hours of the last changes. It'll probably be a short list. And put a note in your calendar, to look at the night's records on the first working day after the next change.

### Close

**MARK:** The clock on the wall is for people. For a duration, you need the moment itself.

The queries, the six difficult jobs and a checklist are in the article on the SCAITECHS website.

**NARRATION:** Thanks for watching. The jobs were invented, and the clock changes are real. Test it on your own release, with one job in each risky hour.
