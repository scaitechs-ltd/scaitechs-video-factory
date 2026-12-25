# Count Only the Opening Hours: Working Time in SQL: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; SQL = "sequel"; SQL SERVER = "sequel server"; DB2 = "D B two"; ORACLE is read as a word. Read at about 150 words a minute.

Spoken words: 1463. Estimated runtime at 150 wpm: 9:45 plus a 20 s end card.

## Part 1 (105 words, about 0.7 min)

### Hook

**NARRATION:** A call comes in on Friday, at half past three. The job is finished on Tuesday, at a quarter past ten.

Was that almost four days? Or was it three hours and forty-five minutes?

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. The team, its hours and its jobs are invented.

Both answers are true, by the way. Only one of them belongs in the service report. You'll learn how one small table gives you the working time and the due time, and why the weekend is the best place to look for a bug.

## Part 2 (290 words, about 1.9 min)

### The formula that nobody dares to touch

**MARK:** Many teams start with a formula. Count the days. Remove two for each weekend. Multiply by nine hours.

It's fine, until the first bank holiday. Then somebody adds a condition. Then there's an early closing, and another condition. Then a site with other hours. Soon it's a formula with a history, and nobody dares to touch it.

So turn the problem round. Don't calculate when you were closed. Store when you were open. One row for each open period.

A weekend isn't a rule any more. It's simply a day with no row. A bank holiday is a row that you leave out. And another site gets its own calendar code.

The query doesn't need to know why you were closed. It only measures how much of a job lies inside the open periods. All the exceptions have moved out of the formula, and into a table that anybody can read.

### You don't type it by hand

**MARK:** Nobody has to type hundreds of rows. Write the normal week once. List the closed days. Then let the database build the periods. The article has the statement for PostgreSQL.

A lunch break is just two rows on the same day. An early closing is a row with an earlier end. A night team that works from ten in the evening until six needs a row that ends on the next date.

One warning about holidays. They aren't the same everywhere. In 2026, the summer bank holiday in England, Wales and Northern Ireland is the thirty-first of August. In Scotland, it's at the start of the month.

So take the dates for your nation from the government website, and check them every year. And confirm which of them your contract treats as closed. That isn't always the same list.

## Part 3 (212 words, about 1.4 min)

### Measure what lies inside

**MARK:** Now the measuring. Take one job and one open period. The part they share begins at the later of the two starts. It ends at the earlier of the two ends. Do that for every period that the job touches, and add up the parts. That's the working time.

Our job from Friday gets ninety minutes on that day, from half past three until closing at five. Saturday, nothing. Sunday, nothing. Monday is the bank holiday, so nothing. On Tuesday, from eight to a quarter past ten, a hundred and thirty-five.

Ninety plus a hundred and thirty-five is two hundred and twenty-five minutes. Three hours and forty-five minutes. The clock on the wall says ninety hours and forty-five.

Another job runs over a lunch break, from half past eleven to half past one. Two hours on the clock, and one hour of working time.

And a job from nine to eleven on a normal morning gives two hours, and two hours. That one is boring, and it should be. It tells you that the simple case still works.

### The job at the weekend

**MARK:** And one job is reported on Saturday morning and finished on Sunday. The team was closed, so it finds no open period at all. The working time is zero.

At least, it should be.

## Part 4 (259 words, about 1.7 min)

### The quiet bug

**MARK:** The query has a small safety line for this case. If there's no open period, count zero. It looks unnecessary. An empty value would become zero anyway, wouldn't it?

So one day, somebody tidies up and takes it out.

In PostgreSQL, there's no error. But the functions that pick the later start and the earlier end ignore an empty value. So the query takes the end of the job, minus the start of the job. And our weekend job gets fifteen hundred and sixty minutes of working time. Twenty-six hours, for a team that was at home. And it's hard to spot, because every other job in the report is still correct.

SQL SERVER ignores the empty value too. ORACLE doesn't. For DB2, check the manual, or run a small test. Or just keep the safety line. It's safe in every product.

In our invented case, a monthly report showed poor results for jobs on Saturdays, although they were done quickly. The cause was one missing line.

**CHALLENGER:** But they did work on that Saturday. Is zero really fair?

**MARK:** Good question, and it isn't one for the database. Zero is also a decision. The job used no opening hours. How the report shows that is something to agree with the owners of the service.

The same goes for the rules themselves. When does the clock start, when does it stop, and which hours count? That belongs to the contract or the service agreement. Not to the person who writes the SQL, however tempting it is at five on a Friday.

## Part 5 (229 words, about 1.5 min)

### When is it due?

**MARK:** The opposite question is just as common. A job has a target of eight working hours. When is it due?

Put the open periods in order, and keep a running total. Find the period where the total reaches the target.

Eight hours are four hundred and eighty minutes. Friday uses ninety of them. So Tuesday must give the other three hundred and ninety. That's six and a half hours after eight o'clock. The job is due on Tuesday, at half past two.

Now a small decision that hides in here. A second job comes in on Friday at nine in the morning. Eight hours later, it's exactly five o'clock, and the team closes.

Is it due on Friday at closing time, or at the first minute of the next open day? Our query says Friday at five. If your agreement says something else, change the comparison, and test it again.

That's one small sign in a query, and it moves a due time over a whole weekend. In our example, over a bank holiday as well. So get the answer from the owner of the agreement, and write it next to the query.

One tip for a big table. With years of calendar, every old job meets every later period. So add a last date that's safely later than your longest target. Thirty days after the report, for example.

## Part 6 (197 words, about 1.3 min)

### Check the calendar too

**MARK:** People test the query, and trust the calendar. Do it the other way round for once. If a row is missing in the calendar, the working time comes out too short, and nothing fails.

The article has two checks, and both should come back empty. The first finds open periods that overlap, because that time would count twice. The second finds jobs outside the dates that the calendar covers.

Neither of them sees a day that's missing in the middle. For that, count the open periods of each month, and compare the number with your week pattern and your closed days.

And for due times, list the jobs that got no due time at all. Their target lies beyond the end of the calendar.

**CHALLENGER:** Our opening hours change in October. Do we rebuild the whole table?

**MARK:** Please don't. The old jobs must still be measured with the old hours. Every period has its own dates, so add new rows, and leave the past alone.

One more limit. The sums use local clock time. If you're open during the night when the clocks change, that night has an hour more, or an hour less, than the sum says.

## Part 7 (171 words, about 1.1 min)

### Tomorrow morning

**MARK:** Tomorrow morning, find four real jobs. One at a weekend, one over lunch, one over a bank holiday, and one from a perfectly boring morning.

Work out the time for each one by hand. Then see what your report says. If the boring one is right and the weekend one isn't, you know where to look.

And set a yearly reminder to add next year's dates. January is a bad time to discover that the calendar ended in December.

### Close

**MARK:** So store when you're open, and let the closed days take care of themselves.

The article on the SCAITECHS website has the tables and the queries, tested on PostgreSQL and DuckDB. They weren't run on SQL SERVER, ORACLE or DB2, nor on the database of any maintenance product. It lists the parts that change there. The way you subtract two times is one of them, and so is the type of the date columns.

**NARRATION:** Thanks for watching. The jobs and hours were invented. Test with your own calendar, on your own release.
