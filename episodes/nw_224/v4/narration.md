# Cron Tasks in Maximo: Know What Runs, When It Failed and What Nobody Needs: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; UK = "U K". Read at about 150 words a minute.

Spoken words: 1411. Estimated runtime at 150 wpm: 9:24 plus a 20 s end card.

## Part 1 (103 words, about 0.7 min)
### Hook

**NARRATION:** Every minute, day and night, a job woke up and worked for twenty seconds. Eight hours of work a day.

It was preparing data for a system that had been switched off the year before.

**MEI:** I'm Mei, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

That story is invented, but every Maximo has a list where a job like that can hide. They're called cron tasks. Today you'll learn why the word "active" tells you so little, how to give each job one honest verdict, and how to switch one off without holding your breath.

## Part 2 (177 words, about 1.2 min)
### Active is a wish

**MEI:** A cron task is a job that Maximo starts by itself, on a schedule. It creates planned work orders. It checks escalations. It moves messages to other systems. It runs the reports that arrive before you do.

Each task has one or more instances. An instance is one copy of the job, with its own schedule, its own settings and its own user.

In Cron Task Setup there's a small box called Active. Many of us read it as "working". It means something much smaller. Once, somebody asked Maximo to run this.

It doesn't say that it ran last night. It doesn't say that it finished well. And it certainly doesn't say that anyone still wants the result.

An active task can let you down in four ways. It can be late. It can fail, with an error. It can be empty: it ran, and changed nothing. Or it can be unwanted: it did everything perfectly, for nobody.

So we'll ask three questions. Did it run on time? Did it end well? And does somebody need it?

## Part 3 (241 words, about 1.6 min)
### Look for the evidence

**MEI:** Where's the proof? In Maximo seven point six point one, and in Manage, four tables hold most of the answer. One defines the job. One holds the instance, with its schedule and user. One remembers the last run. And one keeps a history of the runs.

We didn't find a public IBM page that lists every column of those tables. The names in our article come from common use. So the first query there asks your own database which columns it has. If a column isn't there, change the other queries before you run them.

And one firm rule. Read those tables. Never write to them. Changes belong in Cron Task Setup. If you're ever tempted to delete rows from the table of last runs, read IBM's support page for your release and ask IBM Support first.

Now, reading the results takes a little care.

An empty history doesn't always mean that nothing ran. Perhaps nobody asked that instance to keep a history. Depending on your release, some rows may be starts and stops, not real runs. That's one to confirm on yours. And look at the clocks. If the server and the database live in different time zones, a punctual task can look late.

Then look at the user behind each task. Does it run as a person? Did that person leave in the spring? Then it's a risk, even if it works today. Give it a named service user.

## Part 4 (209 words, about 1.4 min)
### One verdict each

**MEI:** Now put everything in one list, and add two things that no table can tell you. What does this job do, in plain words? And who needs it?

Then give each task one verdict. Ask in this order, and stop at the first yes.

Is it switched off? Then it's off.

Has it been silent for more than twice its interval? Then it's late. An hourly job is late after two hours. A daily one, after two days.

Has it had errors in the last seven days? It's failing.

Does nobody say that they need it? Then it has no owner. You can't find that in a table. You have to go and ask people. I'm sorry.

And if none of those is true, it's healthy.

**CHALLENGER:** Two days of silence, before anybody notices? For our planned work orders?

**MEI:** No, you're right. Twice the interval is our own starting rule, not a value from IBM. For a critical daily job, choose something shorter, such as twenty-six hours. And put a daily alert on the few tasks that would hurt most.

There's a free Excel register with the article that does this sorting. You type in the interval, the last end, the errors and the owner. It gives you the verdict.

## Part 5 (200 words, about 1.3 min)
### Forty-one green ticks

**MEI:** Let's try it on an invented team. They have sixty-two instances. Twenty-one are off, and forty-one are active. Forty-one identical little ticks.

After the review, twenty-five are healthy. Four are late. Three are failing: two had an expired password, and one pointed at the wrong folder. And nine have no owner. Six of those served a system that was retired last year.

So sixteen need a decision. That's thirty-nine per cent of the ticks.

One of the late ones is worth a closer look. It creates planned work orders for the southern sites. It had been silent for four nights. But the task for the north was fine. So every morning, new work orders appeared, and everyone was happy. Nobody asks why the south is quiet. They're probably just well organised.

What had happened? Somebody moved a server. Maximo has a setting that tells a server which tasks it must not run. After the move, both servers had the same task on that list. Each one was politely leaving it to the other.

The team corrected the setting, ran the task once in a quiet hour, and then checked the new orders for duplicates. Please don't skip that last step.

## Part 6 (167 words, about 1.1 min)
### Repair, don't guess

**MEI:** If a task is late, ask first: is any server allowed to run it? In Manage, IBM recommends a separate group of servers for these jobs, called a cron bundle. Check that at least one running bundle may run each task. Then ask if an earlier run is still busy.

If a task is failing, read the first error. Not the latest one. A job that fails every five minutes writes the same complaint two hundred and eighty-eight times a day. The first one, from the hour when it started, usually sits right beside the change that caused it. Then check the user, the settings and the password.

When you change a schedule, use the reload action in the application. Its label can differ between releases. And then wait, and see the next run really happen.

One exception. Escalations also run as cron tasks. If you want to stop one, do it in the Escalations application, so the two stay in step. Confirm that on your release.

## Part 7 (151 words, about 1.0 min)
### Switching one off

**MEI:** Back to our busy little job. Twenty seconds, every minute, is eight hours a day. Run it every five minutes, and that falls to ninety-six minutes a day. Run it every hour, and it's eight.

So before you argue about servers, ask how fresh the result has to be. You may only need to change the schedule.

And if nobody needs the result, retire the job. Gently.

**CHALLENGER:** Why gently? If nobody needs it, delete it.

**MEI:** Because "nobody" sometimes means "nobody I asked". Some jobs matter once a month. Some, once a year.

So switch it off, but don't delete it. Write down the date, your name and the reason. Wait for one full business cycle, with a month-end in it. If nobody misses it, remove it in the next release.

It isn't only about tidiness. An unwanted job uses the database, fills the log, and hides the errors that are real.

## Part 8 (163 words, about 1.1 min)
### Tomorrow morning

**MEI:** Tomorrow morning, open the list and look at the last time each active task finished. Oldest first. The article has a read-only query for exactly that. Use a read-only account, and try it outside production first.

Take the three that have been silent the longest. For each one, find out what it does, and who would miss it.

Then make it a habit. Once a quarter, and after every upgrade or server move, because that's when tasks quietly get lost. Keep the register. If you're still on seven point six, it becomes your test list for the day you move.

You don't need to watch forty-one ticks. You need one person's name next to each of them.

### Close

**MEI:** The four queries, the register and the links to IBM's pages are with the article on the SCAITECHS website.

**NARRATION:** Thanks for watching. The team and its figures were invented, and the sources were checked in December 2026. Confirm the names and settings on your own release.
