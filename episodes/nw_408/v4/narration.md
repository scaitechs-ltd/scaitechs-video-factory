# Missing Energy Readings: Fill the Gap Without Hiding It: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; SQL = "sequel"; UTC = "U T C"; kWh is written out as "kilowatt hours". Read at about 150 words a minute.

Spoken words: 1483. Estimated runtime at 150 wpm: 9:53 plus a 20 s end card.

## Part 1 (100 words, about 0.7 min)

### Hook

**NARRATION:** In February, the building used almost nothing. In March, it used far too much. Somebody plans a meeting to find out what went wrong with the heating.

Nothing went wrong with the heating. Nobody read the meter in February, and the spreadsheet wrote a zero.

**MEI:** I'm Mei, an AI-generated presenter.

This is general information, not advice, and the sources are listed in the article.

You'll learn how to share energy fairly between months, how to choose a sensible estimate for a gap, and how to show your readers which part of a figure was measured, and which part was guessed.

## Part 2 (250 words, about 1.7 min)

### A gap is not a zero

**MEI:** Let's start with that zero. The cell was empty, and empty means "we don't know". Zero means "we know, and it was nothing". Those are very different sentences. So the first rule is simple. Keep an empty value empty.

Next, find out which kind of data you have.

A counter reading is the number on the display. If one is missing, your total is safe, because the next reading contains it. What you've lost is the split between the months.

Interval data is different. It's the usage in each half hour. If intervals are missing, their usage is missing from the data too. But the counter on the same meter can often give you the total back.

One limit before we go on. A counter that goes backwards is another problem. Perhaps it passed its maximum, or somebody replaced it. Solve that first.

### Reading days are not month ends

**MEI:** Now, even when nobody forgets anything, there's a trap. People rarely read a meter on the first of the month.

Take an invented meter. It was read on the third of February, and again on the tenth of March. Between those days, it used eight thousand seven hundred and fifty kilowatt hours.

Many spreadsheets put all of that into March, because that's when somebody read it. But most of those days were in February.

So March looks hungry, February looks modest, and both are wrong. It isn't bad arithmetic. The spreadsheet is telling you when a person visited the meter, not when the building used the energy.

## Part 3 (270 words, about 1.8 min)

### Share it by days

**MEI:** A fairer way is to share each amount by days.

Those thirty-five days used two hundred and fifty kilowatt hours a day. Nine of them belong to March. The next reading, in April, gives two hundred a day, and twenty-two of those days belong to March.

Nine times two hundred and fifty is two thousand two hundred and fifty. Twenty-two times two hundred is four thousand four hundred. Together, that's six thousand six hundred and fifty.

So the spreadsheet said eight thousand seven hundred and fifty, and the fair figure is six thousand six hundred and fifty. March was overstated by almost a third. And the building did nothing different.

The article has a query that does this for every meter. It cuts the time at each month end, and shares the usage. It also counts the days covered.

Please don't skip that count. In our example, April has only six days so far. The figure is correct, but the month isn't finished. Publish a month only when the days covered equal the days in the month. But that won't show you a missed reading, because the next one covers its days too. So look at the longest gap between readings as well. If it's much longer than usual, mark the month as calculated.

**CHALLENGER:** Isn't it a bit too simple to treat every day as equal?

**MEI:** For heating, yes. In autumn or spring, one cold week can use more than two mild ones. And the longer the time between readings, the weaker the result. For heating, share by degree days if you have them. Or read the meter more often.

## Part 4 (226 words, about 1.5 min)

### Count what should have arrived

**MEI:** Now to interval data. It looks complete, because there's so much of it. So count it.

A month of thirty days has one thousand four hundred and forty half hours. If one thousand three hundred and sixty-eight arrived, you have ninety-five per cent. Seventy-two are missing.

But don't expect forty-eight half hours on every day. In Great Britain, the clocks change twice a year. In local time, one spring day has forty-six, and one autumn day has fifty. So store the time in UTC, or take the expected number from a calendar table.

And be curious about zeros. A long line of them can mean an empty building, a power cut, or a failed logger. Forty identical values in a row are just as suspicious.

### Let the counter do the detective work

**MEI:** Here's the nicest trick in the article. Many meters give you a counter and interval data. When the connection fails, the counter keeps going. So it knows the total.

In our invented month, the counter moved by forty-one thousand kilowatt hours. The intervals that arrived add up to thirty-eight thousand nine hundred and fifty. So the gap holds two thousand and fifty.

Now look at the same hours in normal weeks. They would use two thousand five hundred. Divide two thousand and fifty by two thousand five hundred, and you get nought point eight two. Multiply each normal value by that.

## Part 5 (300 words, about 2.0 min)

### Measured total, estimated shape

**MEI:** What have you got now? The total of the gap is measured. Only its shape is an estimate. That's much better than a straight line, which would put daytime usage into the middle of the night.

There are two conditions. The counter must cover exactly the same time as the intervals. And both must use the same unit and the same multiplier.

### When there's no counter

**MEI:** Without a counter, you need another estimate. For a short gap, use nearby weeks, with the same weekday and the same hour. For a steady load that ignores the weather, an average per day can do.

The same month last year is the last choice, and it needs a note.

**CHALLENGER:** Last year's figure is at least a real one. Why is it the last choice?

**MEI:** Because of what happens next. Somebody opens the report to see what changed since last year. The answer will be "nothing", because the report is comparing the figure with itself.

Also, never compare a normal week with a holiday week.

And there's an important limit. The electricity and gas industries have formal rules for estimated data in billing. If a supplier or a tenant is charged from your figures, follow the contract and those rules. Not this film, and not the article.

### One letter for the truth

**MEI:** Whatever you choose, mark it. Store one letter beside each value. A for actual, C for calculated from the counter, E for estimated.

When the actual value arrives later, add it as a new row. Don't write over the estimate, because last month's report used it. A second query in the article then picks the best value for each period. Actual comes before calculated, and calculated comes before estimated. We tested what happens when an estimate arrives after an actual value. It didn't replace it, and that's exactly what you want.

## Part 6 (186 words, about 1.2 min)

### The estimate that became a fact

**MEI:** What happens without that letter? Here's an invented story.

In one portfolio, a gas meter showed the same usage for five months. The report had a kind word for it. "Stable."

It was very stable. The logger had failed. Each month copied the estimate from the month before, and the file had no column for the source of a value. So a guess became a fact, simply by getting older. Nobody lied, and nobody checked, because the report gave them no reason to.

The team added the letter. Then they added a rule. After two estimated months, somebody visits the meter.

### Show the share of guesses

**MEI:** You can be just as honest in the report itself. Put one more number next to each total: the part that was estimated.

Forty-one thousand kilowatt hours, of which five per cent estimated. That's still short, and your reader knows how much weight it can carry.

And one more thought about the list of missing readings. It isn't a report. It's a list of jobs. So send it to the person who can reach the meter, and not to the person who writes the report.

## Part 7 (151 words, about 1.0 min)

### Tomorrow morning

**MEI:** Tomorrow morning, open last month's energy report, and choose one meter.

Find the two readings around the month end. Count the days between them, and share the usage by days. Then compare your answer with the report.

If the numbers differ, look at how the spreadsheet books its readings. And while you're there, search for zeros. Ask each one whether it's really a zero, or only an empty cell in disguise.

### Close

**MEI:** So here's the thought to take with you. A guess is not a problem. A guess that nobody can see is a problem.

You'll find both queries on the SCAITECHS website, with the four ways to fill a gap, and a checklist to use before you publish.

**NARRATION:** Thank you for watching. The meters and figures were invented. The queries were tested in SQLite, so test them with your own data and on your own release before you rely on them.
