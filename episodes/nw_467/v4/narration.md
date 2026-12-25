# Average Response Time Hides Your Worst Jobs: Use the Median and the 90th Percentile: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; BI = "B I"; DAX = "dacks"; P ninety is read as written. Read at about 150 words a minute.

Spoken words: 1450. Estimated runtime at 150 wpm: 9:40 plus a 20 s end card.

## Part 1 (105 words, about 0.7 min)

### Hook

**NARRATION:** Two maintenance teams, twenty jobs each, and one identical result. An average response of sixty minutes.

In the North team, nobody waited longer than seventy. In the South team, one caller waited four hours and twenty-eight minutes.

Same average. I know which team I'd rather ring.

**MARK:** I'm Mark, an AI-generated presenter.

Both teams are invented, but the problem isn't. If you manage them, you need two different conversations, and the average offers you one.

So in the next few minutes, you'll meet three figures that show the difference. You'll see how to build them in Power BI, and which mistakes make a good figure meaningless.

## Part 2 (262 words, about 1.7 min)

### What the average hides

**MARK:** Let's look inside those two teams.

In the North, every caller waited between forty-eight and seventy minutes. Steady. Slightly dull. Exactly what you want from a maintenance team.

In the South, seventeen callers waited forty-two minutes or less. That's lovely. The other three waited more than three hours. They'd choose a different word, and probably not one for a management report.

An average adds up all the waiting and divides it by the number of jobs. So a few very long waits pull it up, and it ends in a place where nobody was. In the South, not one caller waited about sixty minutes.

### Three better questions

**MARK:** So ask three questions instead of one.

First, what does a typical caller experience? That's the median. Sort the jobs by waiting time, and take the middle. Half of the callers waited no longer than this. North, sixty minutes. South, about thirty-two.

Second, how long are the bad waits? That's the ninetieth percentile, often called P ninety. About nine jobs in ten were attended within this time. North, sixty-six minutes. South, two hundred and seven.

There's your difference. It was there all the time.

Third, did we keep the promise? That's the share within target. If the target is ninety minutes, North met it on twenty jobs out of twenty. South met it on seventeen. A hundred per cent, against eighty-five.

You need all three, because each one hides something. The median hides every long wait. The ninetieth percentile hides the very worst jobs. And the share within target doesn't tell you how late the late jobs were.

## Part 3 (279 words, about 1.9 min)

### Build it in Power BI

**MARK:** Now the building part, and it's short. You need one table, with one row for each reactive job. One column holds the minutes from the call to the arrival. It stays blank while nobody has arrived.

DAX, the formula language of Power BI, has a function for the median, and it has functions for percentiles. The four measures are in the article, ready to adapt.

Work out one thing before the data reaches Power BI. For each job, was it attended within the target for its own priority? Yes or no. An open job never gets a yes.

And if your contract counts working hours, or stops the clock, your minutes must follow the same rules. Otherwise you'll have a beautiful chart about a different contract.

### Two functions, two answers

**MARK:** There are two percentile functions, called inclusive and exclusive. On a small set of jobs, they can give different answers. Both are correct. That's annoying, but it's true, and it's better to know before somebody else's spreadsheet disagrees with yours.

So choose one, write it down in your list of measures, and use it everywhere. The article uses the inclusive one.

Here's what it does in the South. With twenty jobs, the ninetieth percentile falls between the eighteenth and the nineteenth. Those callers waited two hundred and five, and two hundred and twenty minutes. The function goes one tenth of the way between them, to two hundred and six and a half.

One honest note. We couldn't run DAX for this article. We calculated the forty jobs in Python, with two independent methods, and both agreed. So load the same forty values into a test model, and compare them before you publish anything.

## Part 4 (215 words, about 1.4 min)

### The average of two percentiles

**MARK:** Now for the mistakes. Four of them, and each one looks perfectly reasonable.

The first is averaging percentiles. North has sixty-six, South has two hundred and seven. Somebody with a spreadsheet adds them, divides by two, and writes a hundred and thirty-six.

But take all forty jobs together and calculate it properly, and you get sixty-eight.

**CHALLENGER:** Sixty-eight? So the three terrible waits have simply gone?

**MARK:** From that figure, yes. They're three jobs out of forty, so they sit above the ninety per cent line. Sixty-eight is the correct total, and it looks wonderfully healthy.

A Power BI measure goes back to the rows, so it gives you the correct total. But the correct total can still hide a poor team. So always show the percentile for each team, as well as the total.

### Too few, and too mixed

**MARK:** The second mistake is too few jobs. Take five waits: twenty, thirty, forty, fifty and four hundred minutes. The ninetieth percentile is two hundred and sixty. That isn't a pattern. It's one very bad Tuesday.

Our measure stays blank below twenty jobs. That limit is our choice, not a rule. Agree your own.

The third mistake is mixing priorities. Emergency jobs and routine jobs have different promises. One percentile across both describes neither of them. So give each priority its own row.

## Part 5 (294 words, about 2.0 min)

### The callers who are still waiting

**MARK:** The fourth mistake is the hardest to see, because it's about what isn't there.

A caller reports a fault. The clock starts. Nobody arrives. So the response time is blank. The median ignores a blank, and so does the percentile. The report looks good, and the caller disagrees.

Think about what that means. The longest waits of the month can be exactly the ones that are missing.

Suppose the South also has two jobs that have waited for five hours. The ninetieth percentile stays at two hundred and seven. It doesn't move until an engineer arrives. In other words, that figure only gets worse when you finally do the work.

**CHALLENGER:** So how do we show a wait that hasn't ended yet?

**MARK:** Count it, and put it beside the percentile. How many open jobs are already past their target? In the South, two. One small number, sitting next to the two hundred and seven, and the picture is honest again.

There are three details to get right.

Make the count show a zero when there's nothing. An empty box makes people wonder whether the report is broken.

Print the time of the last refresh on the page. The count is only as fresh as the data.

And remove cancelled jobs first, if they stay in your table. Otherwise they'll wait forever. Very patient, cancelled jobs.

### One small table

**MARK:** For a monthly review, a small table is often the best visual. One row for each team and priority. Show the jobs, the median, the P ninety, the share within target, and how many are still waiting past it.

Then add one sentence underneath. "About nine jobs in ten were attended within this time." Many readers don't know the word percentile, and few of them will ask in a meeting.

## Part 6 (147 words, about 1.0 min)

### From the figure to the jobs

**MARK:** Sooner or later, somebody will ask why the figure is high. Don't answer with another figure.

Add a page with the ten longest waits. Show the site, the priority and the reason. In our example, that page would show whether the three long waits share one site, or one evening shift. The percentile finds the problem. The list explains it.

### The team that improved overnight

**MARK:** One more warning, and it's about people. If you change from the average to the median, the South falls from sixty minutes to thirty-two. Overnight. Nobody drove any faster.

Somebody will congratulate them. And somebody else will notice.

So announce the change. Restate the earlier months in the new way. And keep the old figure beside the new one for a quarter.

And if your contract names the average, report the average. These other figures help you to manage the work. They don't replace a contract term.

## Part 7 (148 words, about 1.0 min)

### Your next step

**MARK:** Here's a job for tomorrow. Take last month's reactive jobs, one team and one priority. Sort them by waiting time, and look at three things: the middle one, the point where nine in ten were done, and the longest.

Then count the open jobs that are past their target, and put that number beside the others.

If the four of them tell the same story as your average, good. If they don't, you've just found next month's agenda.

### Close

**MARK:** The average tells you about the waiting. It doesn't tell you who did it.

You'll find the measures, all forty test values and a checklist in the article on the SCAITECHS website.

**NARRATION:** Thanks for watching. The teams and the jobs were invented, and the way the functions behave comes from Microsoft's documentation, read in December 2026. Check the measures with a few rows on your own release before you publish.
