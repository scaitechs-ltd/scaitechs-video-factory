# Is the KPI Really Worse? Control Limits for Maintenance Reports in Power BI: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; KPI = "K P I"; DAX = "dax". Read at about 150 words a minute.

Spoken words: 1471. Estimated runtime at 150 wpm: 9:48 plus a 20 s end card.

## Part 1 (91 words, about 0.6 min)

### Hook

**NARRATION:** The on-time figure falls from ninety-two per cent to eighty-nine. The meeting wants a reason. So a manager spends a morning, finds two engineers on holiday, and writes that in the report.

Next month it's ninety-two again, and nobody remembers the holiday.

**MEI:** I'm Mei, an AI-generated presenter.

Did the holiday cause it? Often there's no reason to find at all, because the figure always moves that much.

You'll learn how to build a simple control chart in Power BI. It shows you which months deserve a question, and which deserve silence.

## Part 2 (233 words, about 1.6 min)

### Two kinds of movement

**MEI:** Every KPI moves. Weather, parts, access and luck change every month. That normal movement is called common variation. Explaining each step of it costs time, and teaches nothing.

Some movements are different. Something in the work has changed, and it's worth finding. We call that a signal.

A control chart separates the two. The type we use is the individuals chart. It fits a KPI with one value each month, and it has four lines: the monthly value, the average, an upper limit and a lower limit.

### Where the limits come from

**MEI:** The limits come from your own data, not from the contract. Let's build them, with an invented contract.

Take twelve stable months. That's your baseline. Here, the average is ninety-one point eight per cent.

Now look at each month and the one before it. How far apart are they, up or down? That's the moving range. Twelve months give eleven of these steps, and here the average step is two points.

Multiply that by a fixed number, two point six six. The result is about five point three points. Add it to the average, and subtract it from the average.

So this process normally lives between eighty-six and a half and ninety-seven point two per cent. The number two point six six puts the limits at about three standard deviations. Real KPIs follow that only roughly, so don't treat the line as a law of nature.

## Part 3 (245 words, about 1.6 min)

### A target is not a limit

**CHALLENGER:** Our contract says ninety-five per cent. Isn't that the lower limit?

**MEI:** No, and this is the most important difference in the film. The target says what you promised. The limits say what the process normally delivers.

A process can be perfectly stable, and still miss its target every month. Then no single month is to blame. Asking "What went wrong in May?" won't help you. The way of working must change.

So show both on the page, with different names and different lines.

### Three moments in twelve months

**MEI:** Now the next twelve months of our invented contract.

In month thirteen, the figure falls four points, from ninety-three to eighty-nine. In many meetings, that's a crisis, and somebody loses a morning. But it's inside the limits. The right answer is, "This is normal movement."

In month fifteen, it falls to eighty-six. That's just below the lower limit of eighty-six and a half. This is a signal. Look for a cause now, while people still remember the month.

Then something quieter happens. From month sixteen to month twenty-three, every value is above the average. None of them leaves the limits. But eight in a row on the same side is a second kind of signal.

Eight is the rule we use here. Other guides may use another number, so choose one, and write it down.

Something has improved. A normal report misses this completely. Nobody applauds, and nobody writes down what caused it. So find out what it was, and keep it.

## Part 4 (290 words, about 1.9 min)

### Into Power BI

**MEI:** Now let's put it into Power BI. You need a small table, with one row for each month. It holds a month number without gaps, the date, the value, and a mark for the baseline months.

Then add one calculated column for the moving range. The first month has no month before it, so its range stays empty, and the average ignores it.

Four measures follow: the baseline average, the average moving range, and the two limits. The upper limit stops at a hundred per cent, and the lower one at zero, because a line outside that range makes no sense. Each measure looks at the baseline, whatever month the chart is showing. That's why the lines are flat.

A last measure gives a word for each month. "Normal", "outside the limits", or "eight on one side". Show that word in the tooltip, and in a small table below the chart. Colour alone isn't enough, because some readers can't tell red from green.

### Details that bite

**MEI:** One detail about empty months. DAX compares a blank as if it were zero. So without a test for blanks, a month with no value would count as a month below the average.

And one table must hold one series. If you have several sites or KPIs, add their keys to the table. Then the calculation has to stay inside each one.

We have to be open about something. We couldn't run the DAX for the article. We repeated the same steps in Python, on the invented months. One month was outside the limits, and two months had eight on one side. That was month fifteen, and months twenty-three and twenty-four. Load the same values into a test model, and your measures should give the same answer.

## Part 5 (256 words, about 1.7 min)

### Choose the baseline with care

**MEI:** The chart is only as good as its baseline. And twelve months give only rough limits, so be careful with a value that's close to the line.

Use a period without a known shock. A mobilisation, or a change of system, doesn't belong in it.

Then freeze it. This is the mistake that's easy to make. If the limits recalculate every month, they slowly follow a decline. The service gets worse, the limits go down with it, and the chart never says a word.

And reset it on purpose. After a real improvement, set a new baseline. Write the date on the chart, and keep the old limits visible for the older months. Our measures know only one baseline, so store the old limits before you move it. Otherwise, the old months change too.

### A different meeting

**MEI:** Think about what this does to the monthly meeting. Before, every fall needed an excuse, and every rise was praised and forgotten. Red and green came only from the target.

Now most months need no story at all. That feels strange at first, like a meeting that ends early. You can still improve the whole process, of course. But you stop asking one month for an excuse.

But a signal gets proper time. It has an owner, and a written finding. And a run of eight good months becomes a lesson.

Be careful with the first question, though. These rules are practical aids, not proof. Even a stable process gives a false signal from time to time. So ask, and don't accuse.

## Part 6 (203 words, about 1.4 min)

### Where the method stops

**MEI:** Now the limits of the method itself.

Small numbers. If a site has eight jobs a month, one late job moves the figure by more than twelve points. The limits become so wide that they never react. Group small sites, or use a quarter in place of a month.

Percentages near a hundred. A KPI that sits at ninety-nine has no room to move up. Count the failures, and list them instead.

Changing volumes. This chart treats a month with forty jobs like a month with four hundred. If your volumes change a lot, ask a statistician about a chart that adjusts for that.

### Never for this

**CHALLENGER:** And if a missed statutory inspection is inside the limits, is it normal too?

**MEI:** No. Never use limits to excuse a missed statutory inspection. One missed item is one item too many, even when the figure looks normal. List each one by name, and let a competent person decide what to do.

And one more place to look. A signal can come from the data itself. If a figure suddenly falls by half, check the load and the filters before you look for a cause in the work. Maybe the engineers did nothing different, and a file didn't arrive.

## Part 7 (153 words, about 1.0 min)

### A first chart

**MEI:** Tomorrow, take one KPI, and only one. Write its last twelve values in a column. Calculate the average, and the average step from month to month. Multiply the step by two point six six.

You don't need Power BI for that. A sheet of paper will do.

Then add the result to the average, and subtract it from the average. Now you have two rough limits.

Find the last month that needed an explanation. Was it outside the limits? If it wasn't, somebody spent a morning on a story.

### Close

**MEI:** Ask about the signals. Be quiet about the rest. The people who write your reports will thank you.

The measures, the twenty-four values and a checklist are in the article on the SCAITECHS website.

**NARRATION:** Thank you for watching. The contract and its figures were invented, and the limits are our own calculation. Test the measures on your own release, in a test model first.
