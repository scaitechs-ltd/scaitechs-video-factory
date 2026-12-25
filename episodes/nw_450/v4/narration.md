# Monthly Budget, Daily Jobs: Put Both in One Power BI Model: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; Power BI = "Power B I"; DAX = "dax"; VAT = "V A T"; SQL = "sequel"; SQLite = "S Q Lite". Read at about 150 words a minute.

Spoken words: 1460. Estimated runtime at 150 wpm: 9:44 plus a 20 s end card.

## Part 1 (93 words, about 0.6 min)

### Hook

**NARRATION:** A report shows pumps, boilers and fans. Beside each one stands a budget of eleven thousand pounds.

That's thirty-three thousand in three rows. The real mechanical budget is eleven. For all of them, together.

**MEI:** I'm Mei, an AI-generated presenter.

This is general information, and the sources are in the article.

You'll learn how to put a monthly budget and daily jobs into one Power BI model. You'll see which cells must stay empty, and how to give a fair answer in the middle of a month, when somebody asks, "Are we on track?"

## Part 2 (298 words, about 2.0 min)

### Two tables, two languages

**MEI:** A job has a day, a site and an asset. A budget line usually has a month, a site and a trade. The level of detail in a table is called its grain. The budget has a coarser grain than the jobs.

Power BI will connect the two without complaint. The totals for the month are right, so the report passes its first test. The trouble starts when a reader opens the month, or picks one type of asset.

Our example is invented. It's January 2026, with two sites and two trades. The budget is eighteen thousand pounds. The jobs cost seventeen thousand one hundred. So the month ends nine hundred below budget.

You can also look at each site and trade. Electrical work in the north went four hundred over. The other three lines stayed below. That's fair as well, because the budget was set at exactly that level.

But that's where it stops. Anything finer than that, and the numbers need more thought.

### Meet at the lists

**MEI:** So how do you connect them? Not directly to each other. Connect both to the same lists: date, site and trade. A filter on a list then reaches both tables.

For the date, store the first day of the month in the budget table. Then the normal relationship to your date table works. Microsoft gives the same advice.

For the trade, we prefer a small table, with one row for each trade. Power BI would also offer you a many-to-many relationship, and Microsoft's guidance accepts that for this case.

Our reason is a practical one. With many-to-many, a budget line with an unknown trade can disappear from a visual. With a small trade table, it appears under a blank name. Ugly, yes. But somebody sees it, asks a question, and can repair it.

## Part 3 (202 words, about 1.3 min)

### The budget that repeats itself

**MEI:** Back to the pumps. Why does each asset type show the whole eleven thousand?

Because the budget knows nothing about pumps. Each type leads to "mechanical", and mechanical has eleven thousand pounds.

**CHALLENGER:** Then your small trade table solves it?

**MEI:** No, and I wish it did. With that table, the filter on asset type doesn't reach the budget at all. So each row shows the full eighteen thousand. A different number, and just as wrong.

Days have a similar problem. The whole budget sits on the first of January, because that's the date in the table. Draw a line by day, and you get a huge mountain on New Year's morning, and then nothing for the rest of the month.

### An empty cell is honest

**MEI:** So decide what the reader may ask.

A whole month and a trade? Show the budget. That's its own level. A quarter or a year? Show the sum, because months add up.

One asset type, or one priority? Leave it blank. Nobody ever sat in a meeting and set a budget for pumps. A blank cell is honest. A repeated budget isn't.

And the month to date? You can show something, but it needs a rule, and a label. We'll come to that.

## Part 4 (257 words, about 1.7 min)

### Teach the measure to refuse

**MEI:** How does the report know when to stay silent? You put the refusal into the measure.

Think of a polite colleague who says, "I don't have that figure," and doesn't invent one. That's what we want.

A DAX function can tell you if a column is filtered directly. So the budget measure checks every column below the budget level, such as asset type and priority. If one of them is filtered, it returns nothing.

It also checks the dates. It counts the days in view, and compares them with all the days of those same months. If a reader chooses the first to the thirty-first of January, the budget appears. If they choose the first to the sixteenth, it's blank. For a whole quarter, it appears again, because those months are complete.

The variance follows the budget. No budget, no variance. Otherwise you'd subtract nothing from the cost, and report the whole cost as an overspend.

For that test, your date table must hold complete months. Otherwise you compare two incomplete sets, and they agree with each other beautifully.

Then hide the budget table itself, so report authors can only use the measure. Microsoft recommends the same idea: hide the column that could be added up.

There's one weakness, and you should write it down. Next year, somebody adds "manufacturer" to the asset types. The measure doesn't know that column. It'll happily show the wrong budget again.

So add a line to your change checklist. Every new column below the budget level goes into the budget measure.

## Part 5 (358 words, about 2.4 min)

### The question on the sixteenth

**MEI:** Now it's the sixteenth of January. A manager asks if spending is on track.

You can't compare half a month of jobs with the whole eighteen thousand. That's too kind. Everybody looks thrifty in the first half of a month. You need a rule to spread the budget, and the budget holder must agree to it.

By working days, eleven of twenty-one have passed. We count Monday to Friday, without the first of January. That gives nine thousand four hundred and twenty-nine pounds.

By calendar days, it's sixteen of thirty-one. That gives nine thousand two hundred and ninety.

In this month, the two are close. Around long holidays, they differ more. So look at December before you choose, and not only at a quiet month.

**CHALLENGER:** So which rule is the right one?

**MEI:** The one that the budget holder agreed to. And sometimes, neither. If your planned work has fixed visits, the visit plan is a better guide than any calendar.

### Spread it once

**MEI:** Whatever you choose, spread the budget once, in the load. Don't do it again in every report, or you'll get small differences that nobody can explain.

Keep the monthly table as the official one. The daily rows go into a second table, hidden, with a measure of their own. That measure still refuses asset types. But it may answer for part of a month. And it must stop at the report date, or on the sixteenth it still shows the whole eighteen thousand.

And give it an honest name. "Budget to Date, Spread by Working Days." It's long. But nobody will take it for an approved figure.

One more trap. If a month is missing from your calendar table, its budget disappears, without a message. The article has a check that compares the spread with the official budget, line by line. In our test, it found a February line that had no calendar days.

A month like that doesn't shout. It's simply missing, and the year looks a little smaller. So run that check after every load.

Our January gave eighty-four daily rows, and they added up to exactly eighteen thousand. That's the sum you want to see.

## Part 6 (117 words, about 0.8 min)

### Four questions for finance

**MEI:** Before the first chart, sit down with finance and settle four things.

What's a cost? Is it ordered, received or invoiced? Which date puts a job into a month? Do both sides include VAT, or neither? If one side has tax and the other doesn't, part of your variance is only tax.

And which version of the budget counts?

That last one deserves special care. Budgets are revised. The new lines are often added below the old ones. Then the measure adds both, and the budget doubles in silence. Suddenly, everybody is wonderfully below budget.

So keep a version column, and load one active version. Then test that each month, site and trade has exactly one row.

## Part 7 (135 words, about 0.9 min)

### Tomorrow morning

**MEI:** Tomorrow morning, open your budget report and be a difficult reader. Put asset types into the table. Then choose half a month.

Do the sum in your head as well. Do the rows add up to more than the budget you know?

If the same budget appears in every row, or the full month stands beside half a month of jobs, you've found your first repair.

### Close

**MEI:** A good report knows what it knows. And it has the courage to leave the other cells empty.

The measures, the queries and the checklist are with the article on the SCAITECHS website.

**NARRATION:** Thanks for watching. The sites and figures were invented. We ran the queries in SQLite, but not the DAX in Power BI. So test the measures on one month that you know, in your own model.
