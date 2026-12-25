# Overlapping Stops: Calculate Asset Availability Without Counting an Hour Twice: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; SQL = "sequel"; SQL SERVER = "sequel server"; UTC = "U T C". Read at about 150 words a minute.

Spoken words: 1462. Estimated runtime at 150 wpm: 9:45 plus a 20 s end card.

## Part 1 (98 words, about 0.7 min)

### Hook

**NARRATION:** One pump, one day in November. Four stops are recorded, and together they last eighteen hours. But the pump stood still for only thirteen.

Nobody typed a wrong time. Somebody just added them up.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

Today we'll take that day apart. You'll learn why overlapping stops spoil an availability figure, how four small steps in SQL repair it, and which popular shortcut gives you a wrong answer with a straight face. The site, the machines and the times are all invented.

## Part 2 (279 words, about 1.9 min)

### The wrong machine gets the blame

**MARK:** Our site wants the availability of two assets for November 2026. That's thirty days, so seven hundred and twenty hours.

The quick report takes each stop, subtracts the start from the end, and adds up the results. The pump gets twenty-seven hours of downtime. The fan gets nine.

So the pump is available for ninety-six and a quarter per cent of the month, and the fan for ninety-eight and three quarters. Clear enough. Spend the money on the pump.

Now the correct figures. The pump was down for eighteen hours. The fan was down for forty-one.

That makes ninety-seven and a half per cent for the pump, and about ninety-four point three for the fan. The order has turned round, and the money was about to go to the wrong machine.

### Three faults in one sum

**MARK:** How can one simple sum be wrong in both directions? Because three faults hide in it.

The first is overlap. Between nine and ten in the morning, the pump had two reasons to stand still. A bearing fault, and a power isolation. But it only stood still once.

The second is the edge of the month. The pump's last stop runs into December. The fan's first stop began in October. Only the November part belongs in this report.

The third is the open stop. The fan has a drive fault with no end yet. The sum leaves it out, and it doesn't warn you. A calculation with an empty value gives an empty value, and the sum skips it.

So the longest stop on the site counted as nothing. Thirty-six hours of November, and not one of them in the report. That's one way to improve a figure.

## Part 3 (262 words, about 1.7 min)

### Cut, look back, number, join

**MARK:** The repair has four small steps. People often call this kind of problem "gaps and islands". Each island is one real stop. The full query is in the article, so here's only the idea.

Step one, cut. If a stop began before the month, let it begin at the first minute of the month. If it ended after the month, or hasn't ended, let it end with the month.

Step two, look back. Sort the stops of each asset by start time. For each one, find the latest end of all the earlier stops.

Step three, number. Did all the earlier stops end before this one began? Then this is a new stop, and it gets a new number. If not, it keeps the number of the stop before.

Step four, join. Group by that number, and take the first start and the last end.

### What comes out

**MARK:** For our pump, the third of November becomes one stop. It runs from eight in the morning to nine in the evening. Four events, thirteen hours.

Then there are three hours for a seal leak on the twelfth, and two hours at the end of the month. Thirteen, plus three, plus two. Eighteen hours, in three stops.

One detail deserves a decision. The inspection began at the very minute when the control panel was ready. Is that one stop, or two?

Our query says one. If you decide the other way, the hours stay the same, but the pump has four stops instead of three. So agree that rule before you publish a mean time between failures.

## Part 4 (230 words, about 1.5 min)

### The shortcut that forgets

**MARK:** Now, the shortcut. If you search for examples of this, you'll find many that use a function called LAG. It returns a value from the row before. So they compare each stop with the end of the previous stop, and nothing else.

**CHALLENGER:** Isn't that enough? If the stops are sorted, the row before is the closest one.

**MARK:** It's the closest start. It isn't always the latest end. Look at our pump.

The bearing fault runs from eight in the morning until six in the evening. The power isolation sits inside it, and ends at ten. Then the control panel fails, at two in the afternoon.

The row before is the power isolation. It ended at ten. So the shortcut thinks that the pump was running at two, and it starts a new stop.

But the bearing was still in pieces until six.

With the shortcut, the pump gets twenty-two hours and four stops. The right answer is eighteen hours and three stops.

The repair is to look at the latest end of all earlier rows, however many short events lie in between.

Here's the nasty part. If your test data has only two overlapping stops, both versions give the same answer. You test, you smile, you publish. So always test with three. A long stop, a short one inside it, and then another that starts before the long one ends.

## Part 5 (224 words, about 1.5 min)

### The best machine is missing

**MARK:** So we have real stops. Now turn them into availability.

Start from the list of assets, not from the list of stops. Our site also has a lift. It had no stop in November, so it has no row in the downtime table. Start from the stops, and your best machine isn't in the report at all.

Start from the assets, and the lift appears, with no stops, no hours, and a hundred per cent. It has earned that.

Nobody ever complains about the lift, of course. That's exactly why nobody would notice that it's missing.

### Your database does time differently

**MARK:** The difference between two times is the part that changes most from one database to another. The article has the expression for four of them.

SQL SERVER needs some care. Its function counts the boundaries that it crosses. Ask it for whole hours, and a stop from one minute to ten until one minute past ten counts as one hour. Two minutes, dressed up as sixty. So ask for minutes or seconds, and divide.

There, the column type also has another name, because the word "timestamp" means something else.

What was tested? The stop list and the availability figures were the same on PostgreSQL, SQLite and DuckDB. The line for SQL SERVER comes from its documentation. It wasn't run. So try that one yourself before you trust it.

## Part 6 (234 words, about 1.6 min)

### The number is exact, the meaning isn't

**MARK:** The query is exact. What it means is a decision, and that belongs to the people who use the figure. So settle a few questions, in writing.

Is the period all hours, or only opening hours? Does planned maintenance count as downtime? Is reduced output a stop? Until when do you count a stop that's still open? And are the times stored in local time, or in UTC?

**CHALLENGER:** Planned work doesn't count for us. Can't we just take those hours off at the end?

**MARK:** Not safely. Suppose a planned stop and an unplanned one overlap. Take the planned hours off at the end, and you also remove hours when the machine was broken anyway. Remove the planned work before the overlap step, not after.

Two more traps with time. If you run the report in the middle of the month, use the current time as the end of the period. That goes for the open stops, and for the total hours too.

And in the weeks when the clocks change, one day has twenty-three hours or twenty-five. Local times need care there.

Finally, check the raw data first. An end before its start will change the result, and so will the same event entered twice. Count those rows, and show the count next to the report. Then send them to the person who can correct them. Please don't repair them quietly in the query.

## Part 7 (135 words, about 0.9 min)

### Tomorrow morning

**MARK:** Tomorrow morning, choose one asset that everybody complains about, and one month.

Print its stops, and draw them on a line of paper. Yes, with a pencil. Mark every overlap, every stop that crosses the edge of the month, and every stop without an end.

Count the hours when it really stood still, and compare that with your report. If the two agree, lovely. If they don't, you know which of the three faults to look for.

### Close

**MARK:** An hour of downtime is an hour, however many reasons it had. Count it once.

The article on the SCAITECHS website has the tables, the full query, and the expressions for each database.

**NARRATION:** Thanks for watching. The assets and times were invented. Test the query on your own database and your own release before you use the figure.
