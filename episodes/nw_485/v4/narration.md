# Slow Since the Change? Compare Before and After With Query Store: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; SQL = "sequel"; SQL SERVER = "sequel server". Read at about 150 words a minute.

Spoken words: 1454. Estimated runtime at 150 wpm: 9:42 plus a 20 s end card.

## Part 1 (96 words, about 0.6 min)

### Hook

**NARRATION:** "It's been slow since the weekend." The release was on Saturday. So the project team wants to take the release back.

The release didn't do it.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. The queries, the figures and that unlucky release are invented.

You'll learn how to compare the week before a change with the week after it, using a recorder that's built into SQL SERVER. You'll see which slow query really costs people time, and what to do about it on the same day.

## Part 2 (258 words, about 1.7 min)

### Is the recorder running?

**MARK:** The recorder is called Query Store. It lives inside the database. It keeps the text of the queries, how long they took in each hour, and the plans. A plan is the route that the database chose to find the rows.

It has existed since SQL SERVER 2016. From SQL SERVER 2022, it's on by default for new databases. Note the word "new". A database that you restore or upgrade from an older version keeps its old setting. So an application that has moved house a few times may well have it off.

Even when it's on, check its state. It can stop writing by itself, usually because its space is full. It gives no alarm. It just stops, like a security camera with a full disk. So look before every change, not after the first complaint.

By default it keeps thirty days. If your busiest day is the end of the month, that may hold only one of them. Your administrator can keep more days, and allow more space.

### It can't look back

**MARK:** Here's the painful part. Query Store knows nothing about the time before you switched it on.

If the change is already done, you can still see which queries are heavy today. You can't prove what they took last week.

So prepare it before the change. Check the state, the space and the days. Let it see at least one normal week. And write down the exact time of the change, with the time zone. Agree it with your administrator too, because it stores data in the application's database.

## Part 3 (315 words, about 2.1 min)

### The average of the averages

**MARK:** Query Store doesn't keep each run. It keeps one line for each plan and each hour, with the number of runs and their average time.

That's a small invitation to make a mistake. Take an invented query. In a quiet hour, it runs ten times, at nine hundred milliseconds. In a busy hour, it runs nine hundred and ninety times, at a hundred.

The simple average of those two hours is five hundred milliseconds. That describes nobody's day.

Now count the runs. Ten times nine hundred is nine thousand. Nine hundred and ninety times a hundred is ninety-nine thousand. Together, a hundred and eight thousand milliseconds, over a thousand runs. The correct average is a hundred and eight.

So multiply, add up, and divide by all the runs. The query in the article does this for you, and it leaves out runs that were cancelled or ended with an error.

### Look at the minutes

**MARK:** Now compare the two weeks. Which slower query matters most?

In our example, one query went from twelve hundred milliseconds to four thousand seven hundred. Almost five seconds. That's the one people will shout about.

Another went from forty milliseconds to two hundred and sixty. You'd hardly notice it, once. But it runs ninety thousand times in the week. Two hundred and twenty extra milliseconds, ninety thousand times, is three hundred and thirty minutes. Five and a half hours.

The dramatic one runs seven hundred and twenty times. That's forty-two extra minutes.

So sort the list by extra minutes, not by the slowest run.

A query that became ten times slower, but runs twice a day, isn't your first problem. The small one that everybody uses all day is.

The list starts with two limits. A query needs at least fifty runs in each week, and it must be one and a half times slower. Those are our starting values. Change them for your system.

## Part 4 (167 words, about 1.1 min)

### What the list doesn't show

**CHALLENGER:** So if the list is empty, the change is innocent?

**MARK:** Not yet. The list has blind spots.

If the change was an upgrade of the application, its queries may have new text. Query Store then sees a new query with no past. So list the heaviest queries of the week after the change, as well.

Some programs write a value inside the text, so each run looks like a different query. You can group those together.

Rare queries may be missing. From SQL SERVER 2019, by default, it ignores queries that run seldom and cost little. A small monthly report may not be there.

And it sees only the database. The network, the application server and the browser aren't in these numbers. If no query is slower, look there.

There's also a screen for a first look. In Management Studio, under Query Store, open "Regressed Queries". It's quicker. The query in the article gives you fixed dates, and a list that you can attach to a ticket.

## Part 5 (266 words, about 1.8 min)

### Four patterns

**MARK:** Take the queries at the top of the list, and look for a pattern. There are usually four.

One. A new plan, and slower. The database chose another route. Compare the plans, and consider the old one for now.

Two. The same plan, but it reads more. There's more data, or the filter got wider. Look at the indexes and at the filter.

Three. The same work, but more time. The query is waiting. Look for locks, or slow disks.

Four. The same time for each run, but many more runs. The program asks more often. Look at what changed in the program. This one hides from our list, because the average isn't slower. So compare the number of runs before and after.

### First aid

**MARK:** For the first pattern, there's a quick help. Query Store can ask the database to use the old plan again. That's called forcing a plan. It needs no change in the application, so it can help people on the same day.

Treat it like a bandage. Choose the most recent good plan, because older ones may no longer fit the data. Check the result the next day. Write down who forced it, and why. And set a date to remove it.

Why check? Because it can fail in silence. Suppose somebody drops an index that the plan needs. SQL SERVER makes a normal plan and carries on. Nobody gets an error, and the old problem may be back.

The cause is often old statistics, a missing index, or a query that asks for too much. Correct that, and then take the bandage off.

## Part 6 (232 words, about 1.5 min)

### Back to that Saturday

**MARK:** So, who slowed down the job list in our story? The comparison showed the same query, and the same number of runs. But there was a new plan, since Sunday.

In the night to Sunday, a large import had changed the data. The release hadn't touched that screen.

The administrator forced the last good plan on Monday, and updated the statistics. Two days later, the forced plan was removed. The release stayed. I'm told that nobody apologised to it.

Without the comparison, the team might have taken back a good release, and kept the slow plan. That's why the exact time of the change matters so much. Saturday and Sunday are only one day apart, but they point at two different causes.

### Upgrades, with a safety net

**MARK:** The same recorder helps when you move to a newer version of SQL SERVER. Microsoft describes the order.

Move the database, but keep its old compatibility level. Record a normal week. Only then raise the level. If a query becomes slower after that last step, you have its old plan.

**CHALLENGER:** And if the old server is older than 2016?

**MARK:** Then it has no Query Store. Your first baseline is the week after the move. And before you plan any dates, ask the vendor of the application which versions and levels they support. In the article's example plan, the whole move takes four weeks. Use at least one full business cycle.

## Part 7 (120 words, about 0.8 min)

### Tomorrow morning

**MARK:** Tomorrow morning, ask your administrator to run one short check in your application's database. Is the recorder on, is it writing, and how much space is left?

If it's off, agree a day to start it. Then you'll have a normal week in the box before anybody touches anything.

You'll need the right to read it, and forcing a plan needs a stronger one.

### Close

**MARK:** A feeling starts the conversation. A comparison ends it.

The queries and the checklist are with the article on the SCAITECHS website. Their logic was tested on SQLite, and not on a live SQL SERVER.

**NARRATION:** Thanks for watching. The figures and the story were invented. Try the comparison on your own release before you need it.
