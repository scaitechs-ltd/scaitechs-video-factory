# MTBF and MTTR in Power BI: Reliability Figures That Survive a Question: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; MTBF = "M T B F"; MTTR = "M T T R"; DAX = "dax"; Power BI = "Power B I"; IBM = "I B M". Read at about 150 words a minute.

Spoken words: 1455. Estimated runtime at 150 wpm: 9:42 plus a 20 s end card.

## Part 1 (80 words, about 0.5 min)

### Hook

**NARRATION:** Two pumps. One failed six times this year, and the other failed four times. On the report, the one with four looks better.

But the days between its failures were ninety-two, then fifty-six, then thirty-one.

**MEI:** I'm Mei, an AI-generated presenter.

Averages are polite. They rarely mention that something is getting worse.

You'll learn what to agree before you calculate anything, how to be fair to a machine that never failed, and how to spot the one that needs attention first.

## Part 2 (265 words, about 1.8 min)

### Two averages and a share

**MEI:** MTBF is the mean time between failures. How long does an asset run, on average, before it fails? You take the running hours, and divide by the number of failures.

MTTR is the mean time to repair. How long does it stay down, on average? You take the hours down, and divide by the number of failures.

Availability is the share of time in which the asset could work. Running hours, divided by required hours.

The sums are easy. The arguments start with the words inside them.

### What counts?

**MEI:** So, what is a failure? In our article, it means that the asset couldn't do its job.

A work order isn't a failure. It can record a loose label, a second visit for the same fault, or a call with no fault found. If you count work orders, the team that reports carefully looks unreliable. So use a failure flag, and let a supervisor confirm it when the job closes.

Planned work doesn't count as a failure either. Leave false alarms and duplicates out of the sum, but never out of the record. A false alarm on a safety system still needs an answer.

When does "down" begin? An engineer may work for two hours on a pump that stood still for three days, while a part travelled. Labour time tells you about effort. Down time tells you about the service. Some teams say MTTR for one, and some for the other. So write the meaning beside the figure. We count from the stop to the return to service, but only the hours when the asset was needed.

## Part 3 (263 words, about 1.8 min)

### Hours that belong to the asset

**MEI:** Then, the required hours. A pump that must run day and night has eight thousand seven hundred and sixty in a year. A lift in an office, open twelve hours a day, five days a week, has far fewer. Give both the full year, and the lift looks better than it is.

### One row a month

**MEI:** Power BI needs a simple table underneath. One row for each asset and each month, with the required hours, the hours down, and the confirmed failures.

Three rules keep it honest. Every asset in service has a row for every month, also when nothing failed. If a stop runs past the end of a month, divide its hours, but count its failure only once, in the first month. And when an asset arrives or retires, that month holds only its hours in service.

Because one stop can be divided between two months, read MTTR over several months, and not month by month.

The article has the measures in DAX. We couldn't run DAX for this article. We applied the same formulas in Python, and the results matched a second calculation. So test the measures in your own model.

There's one trap in there that I enjoy, in a dark sort of way. You can write availability as one, minus the share of time down. It looks elegant. But for a machine without data, that share is blank. And one minus blank is one. So your report shows a hundred per cent availability, for a machine that nobody ever measured.

The article's version divides running hours by required hours, and avoids that.

## Part 4 (305 words, about 2.0 min)

### Four pumps, one year

**MEI:** Now meet four invented pumps. Each must run all year.

Pump one failed twice, with sixteen hours down. That's a mean of four thousand three hundred and seventy-two hours between failures, and eight hours down each time.

Pump two failed six times, with twenty-four hours down. One thousand four hundred and fifty-six hours between failures, and four hours down each time. So it stops three times as often as pump one, and it comes back in half the time.

Pump three failed four times. Two thousand one hundred and eighty-five hours, and five hours down each time. Pump four didn't fail at all.

Look only at availability, and you'd see none of this. Every pump is above ninety-nine point seven per cent. On a card without decimals, all four say a hundred. A lovely, useless wall of hundreds.

**CHALLENGER:** For the whole fleet, do I just average the pumps?

**MEI:** No, because that average ignores pump four, the best of them all. Go back to the hours. All four pumps ran for thirty-four thousand nine hundred and eighty hours, with twelve failures. That gives two thousand nine hundred and fifteen. The average of the other three would say two thousand six hundred and seventy-one, which makes your fleet look worse than it is.

### The pump that never failed

**MEI:** And what do we print for pump four? Its figure isn't zero, and it isn't infinite. We know only that it survived this period. So print that. "No failure in eight thousand seven hundred and sixty hours." Use that sentence in a table for people, and keep the number for sorting and charts. And if there's no data at all, say "No data".

Be just as careful with a pump that failed once. A mean that rests on one event is a story, not a statistic. Show the number of failures beside every MTBF.

## Part 5 (243 words, about 1.6 min)

### An average has no sense of time

**MEI:** Back to our two pumps from the beginning. They're pump two and pump three.

Pump two fails every fifty to seventy days. It's annoying, but it's steady. That points to a repeating cause, for example a part that wears out. Look for the common part, and review the maintenance interval.

Pump three fails less often. But each gap is shorter than the last. It needs attention first, although its yearly figure looks better. Inspect it now, and ask what changed after each repair.

**CHALLENGER:** Three gaps? Is that enough to call it a trend?

**MEI:** No, three gaps don't prove a trend. They're a good reason to have the pump inspected, by trained people, and under the safety rules of the site.

To show this in your report, add a second table, with one row for each failure, and the days since the one before. Draw a dot for each failure, in date order. A shrinking gap is visible in seconds.

### From a stop to a decision

**MEI:** So the whole route is short. Somebody records the stop, with its start and its return. A supervisor confirms that it was a failure. The monthly table adds up the hours and the failures. Then the review looks at the count, the averages and the gaps together.

If you only rank by average, you'll visit pump two first. And pump three will be waiting for you.

And if two reports give different failure counts, don't blame the formula yet. The data usually disagrees first.

## Part 6 (181 words, about 1.2 min)

### Keep the figures out of trouble

**MEI:** A few habits will save you some difficult meetings. Compare pumps with pumps of the same type and duty. An average across pumps, doors and lamps means nothing.

Use a long enough window. For building equipment, a rolling twelve months is a sensible start. And measure for a year before you set a target.

Watch the incentive too. If somebody's bonus depends on MTTR, a pump will be marked as running before it is. Compare a sample of return times with the control system.

And an average isn't a promise. Pump three's figure is about ninety-one days. It failed after thirty-one.

Most important, these figures do not decide safety. For lifts, gas, electrical, pressure or fire equipment, the check dates come from the law, from a written scheme, or from a competent person. That depends on the equipment and the country. Great Britain, for example, has fixed intervals for lifting equipment, unless a competent person has drawn up an examination scheme. A good MTBF is never a reason to skip or delay a statutory check, or to keep unsafe equipment running.

## Part 7 (118 words, about 0.8 min)

### Tomorrow morning

**MEI:** Tomorrow morning, choose one asset that fails too often. Write down the dates of its failures, in order. Then count the days between them. Write the number of failures at the top, because a single event proves very little.

You don't need Power BI for that. A piece of paper will do. If the gaps are getting shorter, you've found your next conversation.

### Close

**MEI:** The measures, the monthly table and a checklist are waiting on the SCAITECHS website. So is the text that treats pump four fairly.

**NARRATION:** Thanks for watching. The pumps and their figures were invented, and definitions of these averages vary, so write yours down. Test every measure on your own release before the page goes live.
