# Choose the Chart That Answers the Question: Five Maintenance Charts That Mislead: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; Power BI = "Power B I". Read at about 150 words a minute.

Spoken words: 1458. Estimated runtime at 150 wpm: 9:43 plus a 20 s end card.

## Part 1 (91 words, about 0.6 min)

### Hook

**NARRATION:** Two teams finish their jobs on time. One reaches ninety-two per cent, the other ninety-five. On the chart, the second bar is two and a half times as long as the first.

Somebody is about to have a difficult meeting. And every number on that chart is correct.

**MEI:** I'm Mei, an AI-generated presenter.

Today we'll look at common maintenance charts that mislead honest people. You'll see the small sum behind each problem. And you'll learn to choose a chart from the question, so the right numbers stop starting the wrong arguments.

## Part 2 (280 words, about 1.9 min)

### Write the question first

**MEI:** Most tools ask you to pick a chart, and then drag your data into it. That's a bit like choosing the frame before you've taken the photo.

Do it the other way round. Write the question as a full sentence, and the chart is nearly chosen.

Which site has the most late jobs? That's bars, sorted from high to low. Is the backlog growing? That's a line over time. Do the sites follow the same pattern? Small line charts, side by side. What share of the jobs is planned work? One figure in a sentence, or two bars.

And which jobs must I look at today? That's a table, and not a chart at all. If the reader needs job numbers, a chart only adds a step.

And what if you can't write the question? Then leave the chart out. "Jobs by trade by month by site" isn't a question. It's a list of columns.

### Why bars start at zero

**MEI:** Now, back to our two teams, who are invented. Ninety-two per cent, and ninety-five. The real difference is three points. So the second bar should be about three per cent longer. You'd hardly see it, because the two teams are nearly the same.

But suppose the axis starts at ninety. The visible part of the first bar is two. The visible part of the second is five. Five divided by two is two and a half.

A bar speaks through its length. If you cut the axis, the length says something false.

**CHALLENGER:** But what if those three points really matter?

**MEI:** Then say so in the title. "Team A is three points behind." That's honest, and it's clear. Just don't let the axis exaggerate for you.

## Part 3 (283 words, about 1.9 min)

### Lines follow another rule

**MEI:** A line is different. It speaks through its slope and its position. So a line chart may start above zero, when small changes matter.

There are two conditions. Write the range clearly on the axis, and use the same range every month. If the tool picks a new range each time, a quiet month can look like a storm.

In Power BI, open the axis settings, and look at the minimum and maximum under Range. For a bar chart, check that nobody has typed a minimum.

### Two axes, one invented story

**MEI:** The next chart looks clever. Columns on the left axis, a line on the right axis. Jobs and cost, together at last.

The trouble is that you choose both scales. So you also choose where the line crosses the columns. That crossing means nothing, but people in the room will explain it to each other, with confidence.

Take two invented months. Jobs rise from four hundred to four hundred and forty. Cost rises from twenty thousand pounds to thirty thousand. With one pair of scales, the two seem to move together. With another pair, cost seems to explode. Same data.

You have three honest ways out. Draw two charts, one above the other, with the same months. Or use an index, where the first month is one hundred. Jobs become one hundred and ten, and cost becomes one hundred and fifty, on one shared axis.

Or show the figure you really wanted, which is the cost for each job. Fifty pounds in the first month, and about sixty-eight in the second.

That third way is usually the best. People who draw jobs and cost together normally want to know one thing. Did each job become more expensive?

## Part 4 (193 words, about 1.3 min)

### The cliff at the end of the line

**MEI:** Here's a very common false alarm. The line runs along nicely, and then, at the last point, it falls off a cliff. Somebody asks what happened.

What happened is that the month isn't over.

An invented example. Last month had four hundred and twenty jobs, in twenty-one working days. This month shows two hundred and fifty-two. That's a fall of forty per cent. But only twelve working days have passed.

So count per working day. Last month, it was twenty jobs a day. This month, it's twenty-one. The work is slightly up.

Choose one rule, and use it everywhere. Leave out the current month. Or show it in a different style, with the words "twelve of twenty-one days" beside it. Or compare the figure for each working day.

### The month that isn't there

**MEI:** A missing month brings the opposite problem. Nothing looks wrong at all.

Microsoft's documentation for Power BI line charts describes a continuous date axis. It joins the points with a line, even when values are missing between them. So a month with no data can look like a smooth, normal month.

If data is missing, say so on the chart. The line won't tell anyone.

## Part 5 (253 words, about 1.7 min)

### Which site is worst?

**MEI:** That question has two answers. Look at three invented sites.

North has thirty late jobs, out of six hundred. That's five per cent. East has eighteen, out of three hundred. Six per cent. South has twelve late jobs, but only eighty jobs in all. That's fifteen per cent.

Rank them by the number of late jobs, and North is worst, then East, then South. Rank them by the share, and South is worst, then East, then North. The order is exactly reversed.

**CHALLENGER:** So which of the two charts is the wrong one?

**MEI:** Neither. They answer different questions. If you're asking where to send help, look at the number of late jobs. If you're asking where the process fails, look at the share.

Choose the one that fits, and print the other figure as a label. "South, fifteen per cent, twelve of eighty." That stops the argument before it starts.

And be careful with small numbers. One more late job at South, and its share rises by more than one point, from fifteen per cent to just over sixteen. At North, the share hardly moves.

### Sort the bars, drop the pie

**MEI:** Alphabetical order helps people who are looking for one name. For "which is highest", sort by value. But where there's a natural order, keep it. Months, priorities and age bands must stay in sequence.

Now, pies. A pie asks the reader to compare angles. With two parts, that works. With nine trades, nobody can say if plumbing is larger than electrical. A sorted bar chart shows it at once.

## Part 6 (190 words, about 1.3 min)

### Stacks, and small charts

**MEI:** Stacked columns have a similar limit. The bottom part stands on a flat line, so it's easy to compare. The parts above it start at a different height in every column. If the trend of each part matters, give each part its own small chart.

But check the scale of those small charts. In Power BI, small line charts share one vertical scale by default. So a site with forty jobs is almost flat, beside a site with a thousand.

You can switch off the shared Y axis, and switch on Scale to fit. Then every shape becomes visible, but the heights can't be compared any more. Neither choice is wrong. Write on the page which one you made.

### Say the answer

**MEI:** "Late jobs by site" tells the reader what the chart is. "South has the highest share of late jobs" tells them what it says. If they disagree, good. You've started a useful discussion.

A fixed title is safe in a report that you write each month. On a live page, the data changes, and the title doesn't. So there, use a question. "Which site has the highest share of late jobs?"

## Part 7 (168 words, about 1.1 min)

### Tomorrow morning

**MEI:** Tomorrow morning, take one chart from your monthly report. Only one.

Show it to a colleague for ten seconds. Then cover it, and ask what it said. Don't help, and don't explain.

If the answer is wrong, change the chart, and not the colleague.

Then go through the quick checks. Is there one written question? Do the bars start at zero? Is every period complete? Is the count beside the rate?

### Close

**MEI:** A misleading chart doesn't need a dishonest person. It only needs a default setting, and a busy afternoon.

And if the figure itself looks wrong, the cause may be the load, and not the chart. There's a worked example of that linked from the article.

The article on the SCAITECHS website has the figures, a table of questions with the chart that answers each, and a checklist to keep beside your report.

**NARRATION:** Thanks for watching. The sites, teams and figures were invented, and Microsoft's pages were checked in December 2026. Test these settings on your own release.
