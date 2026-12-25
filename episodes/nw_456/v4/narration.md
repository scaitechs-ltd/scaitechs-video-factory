# When the Power BI Refresh Fails: A Routine for the First Hour: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; API = "A P I"; DAX = "dax". Read at about 150 words a minute.

Spoken words: 1451. Estimated runtime at 150 wpm: 9:40 plus a 20 s end card.

## Part 1 (90 words, about 0.6 min)

### Hook

**NARRATION:** On Thursday, a planner opens the backlog page. The report looks normal. No error, no warning, no red light. And every number on it is from Monday.

**MEI:** I'm Mei, an AI-generated presenter.

This is general information, and the sources are in the article.

When a Power BI refresh fails, the report doesn't look broken. It just stops getting younger. If only we could say the same.

You'll learn who hears about the failure and who doesn't, when the schedule switches itself off, and what to do in the first hour.

## Part 2 (233 words, about 1.6 min)

### Old numbers, good manners

**MEI:** We're talking about import models. They hold a copy of the data, and reload it on a schedule. When that reload fails, the report keeps the data from the last good refresh.

So your first job isn't to repair anything. It's to make sure that somebody knows.

### When Power BI gives up

**MEI:** Power BI tries more than once during a failed refresh. But it won't keep a broken schedule alive for ever. Microsoft's pages, read in December 2026, describe three cases.

After four failures in a row, the schedule is switched off. You can't change that number.

If the error needs a person, such as an expired password, the schedule can be switched off at once.

And if nobody opens a report or dashboard on that model for two months, the schedule is paused.

**CHALLENGER:** Four failures? Surely that gives us plenty of time.

**MEI:** It depends on your schedule. With one refresh a night, there are seventy-two hours between the first failure and the fourth. Fail first on Friday, and the schedule is gone on Monday morning.

With eight refreshes a day, every three hours, it's nine hours. That's one working day, with a long lunch.

Remember the two-month pause as well. It catches seasonal reports, like a yearly budget or a winter readiness page. Put a date in the calendar one week before you need it. Open the report, refresh it, and check that the schedule is on.

## Part 3 (286 words, about 1.9 min)

### Who gets the email?

**MEI:** By default, the failure email goes to the owner of the semantic model. That's Microsoft's present name for a dataset. Often, the owner is simply the person who published it first. And that person may be on a beach.

In the refresh settings, you can add other contacts. Add a shared support address that people read every morning.

Then look for the gaps. A refresh that somebody starts by hand sends no failure email. The same is true when a flow or a script starts it.

Contacts must have an account in your own Microsoft tenant, so an outside supplier won't get the message. And a mail filter can move it out of sight.

So test it. Take a copy of a small report in a test workspace. Give it a wrong password on purpose, and let its schedule run. Note who receives the message, and how long it takes.

### The first hour

**MEI:** Now it's happened. Work in the same order every time.

First, tell the readers the date of the data. They may be making a decision with it right now.

Second, open the refresh history and copy the error text.

Third, ask the most useful question of the hour. Did one model fail, or many?

If every model on the same gateway failed, don't open the reports one by one. Look at the gateway, the network or the database. If only one failed, look at its query, its password or its size.

Fourth, ask what changed since the last success. Fifth, repair the cause, and refresh by hand.

And sixth, if the schedule was switched off, switch it on again. That's the step people forget. The report is green today, everybody goes home, and tomorrow nothing runs.

## Part 4 (301 words, about 2.0 min)

### Clues in the error

**MEI:** Some failures tell you where to look. The article has the full table, so here are three.

An error about credentials usually means an expired or changed password. Enter it again.

If the message says that the gateway can't be reached, the gateway is offline, or too old.

One attempt that fails after about two hours has probably met the time limit. On Premium or Fabric capacity, it's about five hours. Load less, or load only recent periods.

And an error that names a column means that the source changed. That one deserves a conversation. Somebody renamed a column, and didn't know that a report reads it. Give the database team a list of the views that your reports use.

If the owner has left, a colleague with rights in the workspace can take over the model. The new owner must then enter the credentials again. Do this before a person's last day, because Microsoft says that refresh stops when the owner's account is disabled.

### Green isn't always fresh

**CHALLENGER:** So if the refresh is green, the numbers are new?

**MEI:** No, and this is my favourite trap. The nightly load into the reporting database may have failed first. Then Power BI copies yesterday's rows, perfectly, without any error.

You need two dates. The refresh time says when Power BI last copied. The data date says how new the newest record is. Only the second one shows both failures. It can look old after a quiet weekend, but that's a fair question to answer.

So print the data date on every page. Put it in a card that no slicer changes. Otherwise, a reader who picks an old month sees an old data date.

The article has a small measure for this. We didn't run it in Power BI, so test it in your own model first.

## Part 5 (251 words, about 1.7 min)

### Four models before breakfast

**MEI:** Failure emails tell you about failures. They don't tell you that a schedule is still off, or that a model never had one. For that, you need a short check every morning.

Power BI can return the refresh history through its programming interface. Our script reads the saved answers, and compares the last success with an age limit that you choose. For a nightly refresh, twenty-six hours works well. It leaves two hours for a slow night.

Here are four invented models, at seven o'clock on the sixteenth of November.

Daily jobs succeeded an hour and a half ago. Green.

Contractor costs has one failure, but the last success is within its limit of fifty hours. Amber.

Energy last succeeded seventy-three and a half hours ago, with three scheduled failures. Red, and one failure away from losing its schedule.

Now Stock. Also seventy-three and a half hours. Also red. And how many failures? None.

In our example, a colleague had switched the schedule off by hand, and forgotten it. No attempt, so no failure, so no email. Only the age limit found it.

### What the check can't see

**MEI:** The check has limits. We tested it in Python with invented histories, not against a live Power BI tenant.

The answer from Power BI doesn't include warnings. So a refresh that completed with a warning still counts as a success. Refreshes started through the XMLA endpoint appear in the history only when they succeed.

And keep the access token out of the script, and out of the files.

## Part 6 (151 words, about 1.0 min)

### How fast is fast enough?

**MEI:** Does every failure need a phone call at seven in the morning? No. Please protect your colleagues, and their coffee.

Agree the limit with the people who use the report. These are suggestions.

A page that drives today's work is repaired before the shift starts. A contract report in the last days of the month is repaired the same day. A weekly management page can wait up to two days. And a yearly report is repaired before its season.

Write each limit in the list that the morning check uses. Then the script and the people agree about what "late" means.

Look at the pattern in those four. The more urgent the work, the younger the data must be. So the report itself doesn't choose the limit. Its readers do.

And decide who reads that check during holidays. A warning that waits politely for two weeks isn't much of a warning.

## Part 7 (139 words, about 0.9 min)

### Tomorrow morning

**MEI:** Tomorrow morning, choose the one report that your team would miss first.

Open its refresh settings, and answer three questions. Is the schedule on? Who gets the failure email? Does that person still work here?

If one answer is no, or "I don't know", you've found your first job.

Then open the report itself, on the page that people use most, and look for the data date. If you can't find it, your readers can't either.

### Close

**MEI:** Here's the sentence to keep. A report that can't tell its age will let you believe it's young.

The article on the SCAITECHS website has the script, the table of errors, and a checklist for the next failure.

**NARRATION:** Thanks for watching. The models and their histories were invented. Try the script and the measure in a test workspace before you rely on them.
