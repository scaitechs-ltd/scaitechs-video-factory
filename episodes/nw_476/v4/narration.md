# How Long Did the Job Take? Durations in SQL Without Surprises: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; SQL = "sequel"; UK = "U K"; UTC = "U T C"; DB2 = "D B two". Read at about 150 words a minute.

Spoken words: 1457. Estimated runtime at 150 wpm: 9:43 plus a 20 s end card.

## Part 1 (82 words, about 0.5 min)

### Hook

**NARRATION:** A job starts at nine fifty-nine. It ends at ten oh one. Two minutes of work. The report says one hour.

The next job starts at nine and ends at nine fifty-nine. Fifty-nine minutes. The report says zero.

**MARK:** I'm Mark, an AI-generated presenter.

End time minus start time looks like the easiest sum in the building. It isn't. You'll learn five habits that keep every duration correct. All the jobs are invented, and you can build the same small test table yourself.

## Part 2 (289 words, about 1.9 min)

### Habit one: a small unit

**MARK:** So who's wrong in that story? Nobody. The function did exactly what it was built for.

In SQL SERVER, the date difference function, in hours, doesn't measure time. It counts how often the clock passes a full hour. The first job passed ten o'clock, so that's one. The second one passed nothing, so that's zero.

Days work the same way. Take one minute before midnight, and midnight itself. For a function that counts borders, that's a whole day.

So habit one: measure in a small unit, and divide at the end. If people type the times, use minutes. If a device or an interface writes them, use seconds. Turn the result into hours only at the very end.

### Every database has its own way

**MARK:** The article has the same sum for four databases. There are three details to know about.

In SQL SERVER, a difference in seconds fails after about sixty-eight years. You may think that no job takes that long. But an empty date that was stored as the year nineteen hundred gets there easily. There's a version of the function with a much larger range.

In ORACLE, two dates give you a number of days. Two timestamps give you something else, called an interval. So you may have to convert them first.

And in DB2, there's a function that works with fixed lengths for months and years. So for a long duration, its answer is an estimate. Don't use it where the exact value matters. The article has a longer sum that counts real days.

We ran our examples on PostgreSQL and on DuckDB. The lines for the other three weren't run, so test them on your own release. And never on the live database of a vendor's product, unless you have permission.

## Part 3 (298 words, about 2.0 min)

### Habit two: awkward data

**MARK:** Habit two is my favourite. Test with difficult data, on purpose.

Eight small jobs are enough. Two of them you've already met. One is a normal afternoon job, and one runs over midnight.

The other four are the troublemakers. One is still open, so it has no end. One ends an hour before it starts. One starts and ends in the same minute. And one takes thirty days and twenty minutes.

Real data has all of these, by the way. It just doesn't introduce them so politely. If your formula handles those eight, you can start to trust it.

### Habit three: a label for every row

**MARK:** Now, what do you do with the troublemakers? Habit three: label them. Don't delete them.

An open job has no duration, so the database returns nothing. The average then skips that row, and tells nobody. A negative duration is worse, because it quietly lowers the total.

So each row gets a result. "Okay", "open", "end before start", "zero", or "very long". Our limit for "very long" is seven days. That's only an example, so choose one that fits your kind of work.

**CHALLENGER:** Thirty days is obviously a mistake. Why not just remove it?

**MARK:** Because it may be a real repair that waited for a part. Or it may be a wrong month, typed on a phone. The query can't know. A person has to look.

But do keep it out of the average until then. Watch what it does. The average of all seven durations is six thousand, two hundred and forty-two minutes. That's more than four days. The average of the four good rows is a hundred and thirty-four minutes. A little over two hours.

Same table, same day. So always print two numbers beside your average: how many rows you used, and how many you left out.

## Part 4 (199 words, about 1.3 min)

### Habit four: round once

**MARK:** Habit four: add first, and round last.

Ten visits, twenty-five minutes each. That's two hundred and fifty minutes, a little more than four hours.

But if you round each visit to whole hours first, each one becomes zero. And ten times zero is still zero. Ten visits, and according to the report, nobody was ever there.

Watch the division, too. In PostgreSQL, SQL SERVER and DB2, a whole number divided by a whole number drops the rest. Twenty-five divided by sixty is zero. Divide by sixty point zero, and you keep your minutes. It's a very small dot, and it's worth a lot of money.

### The total that starts again at midnight

**MARK:** There's one more trap, and it's in the report itself.

Your total is one thousand, five hundred and ninety minutes. That's twenty-six hours and thirty minutes. But the report shows it as a time of day. And a time of day starts again at midnight. So the page says two thirty.

Somebody has just lost a whole day, and it's printed very neatly.

So split the number yourself, into whole hours and minutes. The four good jobs in our table add up to five hundred and thirty-six minutes. That's eight hours and fifty-six minutes.

## Part 5 (271 words, about 1.8 min)

### Habit five: cut at midnight

**MARK:** One of our jobs starts at a quarter past ten in the evening, and ends at a quarter to four in the morning. Three hundred and thirty minutes.

Which day do they belong to?

If you report by start date, all of them go to the first day. For a cost total, that may be fine. For the hours worked on each day, it's wrong.

So habit five: cut the job at midnight. You need a small table with one row for each day. For each day, the part begins at the later start, and it ends at the earlier end.

Our night job then has a hundred and five minutes on the first day, and two hundred and twenty-five on the second. Add them up, and you're back at three hundred and thirty.

Make that check every time. If the parts add up to less than the whole, a day is missing from your day table.

### The average that improved by itself

**MARK:** Here's an invented story. The average repair time falls by a third in one month. Everybody's pleased, and the team is congratulated.

Then somebody looks at the rows. There's a new mobile form, and it saves the same time as the start and as the end. Hundreds of jobs with zero minutes have walked into the average.

Nobody worked faster. The form did.

**CHALLENGER:** And how would they have caught it on the first day?

**MARK:** With habit three. The report now shows the average of the good rows. Next to it, it shows how many rows have each label. When the number of zeros jumps, you see it that morning, and not after the speech.

## Part 6 (195 words, about 1.3 min)

### What these sums don't know

**MARK:** Now, two limits. They're important, because all five habits can be perfect, and the answer can still be the wrong one.

First, these sums measure clock time, day and night. If a job waits from Friday evening until Monday morning, every hour counts. Working time needs a calendar with your opening hours. And the rules about pauses and targets have to be agreed by people, before anybody writes a query.

Second, the sums assume that every day has twenty-four hours. In the UK, that's wrong on two nights of the year, when the clocks change. So check the jobs that run over those nights by hand. Or store your times in UTC, which never changes.

### What each label asks for

**MARK:** And the labels aren't only there for decoration. Each one asks somebody to do something.

"Open": count it, and show its age in another place. "End before start": ask the person who recorded it. "Zero": check whether both times were saved together. And "very long": look for a wait, or for a typing error.

If nobody has that job, you've built a very tidy list of problems. So put a name beside each label, before the first report goes out.

## Part 7 (123 words, about 0.8 min)

### Check one report

**MARK:** Tomorrow, find one report that measures in hours or in days. Look at the formula, and ask what it really counts. Does it measure time, or does it count borders?

Then give it the job from nine fifty-nine to ten oh one. If it says two minutes, relax. If it says one hour, you've got some news for somebody.

### Close

**MARK:** Small unit, awkward data, a label for every row, round at the end, and cut at midnight. Five habits, and a report that you can defend.

The queries and the eight jobs are in the article on the SCAITECHS website.

**NARRATION:** Thanks for watching. The jobs and the story were invented. Run the eight jobs on your own release before you trust a new formula.
