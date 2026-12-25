# Why Is This Power BI Page Slow? Measure Before You Repair: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DAX = "dax". Read at about 150 words a minute.

Spoken words: 1461. Estimated runtime at 150 wpm: 9:44 plus a 20 s end card.

## Part 1 (97 words, about 0.6 min)

### Hook

**NARRATION:** Click. One second. Two. The page is still white. After nine seconds, the last number appears. And by then, everybody in the room has a theory. It's the network. It's the database. It's too much data.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, and the sources are in the article.

Theories are cheap. The repairs that follow them aren't. People rebuild something large, and the page is still slow.

So you'll learn how to run a fair test on a slow Power BI page, how to read the result, and which repair to try first.

## Part 2 (257 words, about 1.7 min)

### Four clocks for each visual

**MARK:** Power BI has a tool that shows where the time goes. It's called Performance Analyzer. You'll find it in Power BI Desktop, on the Optimize ribbon, and in the Power BI service while you edit a report.

It lists every visual on the page, and splits its time into parts.

The first is the DAX query. DAX is the formula language of Power BI, and this is the time the model needs to calculate the answer.

The second is Direct query. That's the source database answering, and it appears only when the data stays in the source.

The third is Visual display. The visual is drawing itself.

And the fourth is called Other. The visual is preparing its query, or it's standing in a queue, like everybody else.

The times are in milliseconds, so a thousand means one second.

### A fair test

**MARK:** Now, don't just press the button and believe it. Power BI keeps recent answers in memory, so the second visit to a page is often faster. If you measure, change something, and measure again, you may be admiring the memory.

Start every test in the same way. Take a copy of the report, and add an empty page. Save on that page, and close the file. Open it again, on the empty page. Start recording. Then go to the slow page.

Write down the times, and repeat the whole thing three times. One reading proves nothing.

Use the filters that your users really set. A page can be quick for one site, and slow for all of them.

## Part 3 (286 words, about 1.9 min)

### What the test can't tell you

**MARK:** Two limits before you trust the numbers.

Your computer isn't the Power BI service. The real page may have more data, more readers at once, security rules and a gateway. If it's quick on your desk and slow in the service, repeat the reading in the service.

And don't add up the times of all the visuals. Microsoft explains that they include waiting in a queue, because most of the drawing work shares one line. Compare the visuals with each other. For the whole page, use a stopwatch, from the click to the last visual.

### Read the pattern

**MARK:** Here's our slow page. It's invented, for a maintenance team. It has a matrix, a detail table, a map and twelve cards. The stopwatch says about nine seconds.

The matrix shows jobs by site and month. Its DAX query takes six point two seconds. Drawing it takes only three tenths of a second.

The detail table is the other way round. Its query takes less than a second, but it needs two point four seconds to draw. The map has the same problem, with one point eight.

And each of the twelve cards shows three whole seconds under Other.

**CHALLENGER:** Three seconds each, twelve times. Shouldn't we begin with the cards?

**MARK:** That's the trap. The cards are waiting, not working. Each query takes forty milliseconds. You could rewrite those twelve measures for a week, and win nothing but a bad mood.

Three patterns, three repairs. A long query sends you to the measure, and then to the model. A long display time asks for fewer rows, or fewer points on the map. And a long wait asks for fewer visuals on the page.

Start with the matrix. Its query is the longest.

## Part 4 (225 words, about 1.5 min)

### The page is the cheapest repair

**MARK:** Well, almost. Before you open any formula, look at the page. These changes take minutes, and they touch no calculation.

Remove the visuals that nobody uses. Every visual that shows data sends its own query. Twelve cards can often become one card visual with several values.

Move the long table to a drillthrough page, where it opens for one site or one asset. Limit its rows as well. Microsoft suggests a Top N filter on large tables, so the table doesn't load every row for a reader who needs a few dozen.

If you use a custom visual, put it alone on an empty page, and read its display time.

And switch off the interactions you don't need. By default, a click on one visual can make the others ask again.

### Then the measure

**MARK:** Now open the matrix in Performance Analyzer. You can copy its query, or run it in DAX query view. Remove one measure at a time, until the time drops. Now you know which one to repair.

Three habits cause much of the trouble.

One is the same calculation, written twice. Store it once, in a variable. In Microsoft's own example, that brought the query down to about half the time. Yours can be different.

Another is a filter on a whole table. A condition on one column is normally faster in an import model.

## Part 5 (291 words, about 1.9 min)

### A zero where nothing happened

**MARK:** The third habit is my favourite, because it looks so tidy. Somebody dislikes empty cells, so the measure always returns a number. Zero, if there's nothing.

Now Power BI has to show every combination, even the empty ones. Take two hundred sites, five hundred asset types and twelve months. That's one point two million possible cells, and most of them should be blank.

It isn't only slow. It can also be misleading. Suppose the measure is the share of late jobs. A site did no work in March, and the cell says zero per cent. Lovely. Nothing was late. But nothing was on time either.

The right answer is a blank where there was no work, and zero where jobs were done and none was late. The article has a version that makes that difference. We didn't run it in Power BI, so test it first.

And remember, a quicker measure must still be right. Put the old one and the new one side by side in a table. Compare them for a year of data, and explain every difference.

### The model comes last

**MARK:** If many visuals have long queries, then the model itself needs work.

An import model stores each column by its different values. A column with few of them stays small.

We made half a million random job times, over three years. One column, with date and time to the second, held nearly four hundred and ninety-nine thousand different values.

Split in two, the date column held one thousand and ninety-six. The time, to the minute, held one thousand four hundred and forty. The same jobs, with far fewer different values to store. So split the column while you load the data. And keep the time only if a report uses it.

## Part 6 (177 words, about 1.2 min)

### More weight to lose

**MARK:** Remove the columns that nobody uses, too. Long descriptions and technical keys cost memory in every copy of the model.

If you have your own date table, switch off the option called Auto date/time. It can create hidden date tables behind your back. But first check the visuals that use those hidden tables, because they'll break.

**CHALLENGER:** And if the data stays in the source, with DirectQuery?

**MARK:** Then the slow part is often the database, and no change to the page can repair that. Ask for an index, a prepared view or a reporting store.

### Know when to stop

**MARK:** Without a target, tuning never ends. Agree one with the users. For example, the first page opens in four seconds, with the usual filters. That's only an example, not a standard.

Change one thing at a time, and write it in a small log. If you change three, you won't know which one helped. Or which one did the damage. And take three readings after the change as well, with the same filters as before. Then time the page in the service too.

## Part 7 (128 words, about 0.9 min)

### Tomorrow morning

**MARK:** Tomorrow morning, pick the page that people complain about most.

Make a copy, add the empty page, and take three readings. Then write one line. Which visual is slowest? And is it calculating, drawing or waiting?

Don't repair anything yet. Just take that line to the next meeting, and enjoy the silence when the theories run out.

### Close

**MARK:** Measure, then repair the page, then the measure, then the model. And when you reach the agreed time, stop.

The article on the SCAITECHS website has the test steps, the formulas, and a checklist to use before you call it repaired.

**NARRATION:** Thanks for watching. The page and its times were invented, and the half million job times were random test data. Try every change on a copy of your own report.
