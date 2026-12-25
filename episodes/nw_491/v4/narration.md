# Report Subscriptions That Arrive, and That Somebody Reads: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; SQL SERVER reads as words ("sequel server"); SQL = "sequel"; BI = "B I". Read at about 150 words a minute.

Spoken words: 1448. Estimated runtime at 150 wpm: 9:39 plus a 20 s end card.

## Part 1 (97 words, about 0.6 min)
### Hook

**NARRATION:** Every Monday, a contractor pack went out by email. Then one day a contractor phoned and asked, very politely, where the last three were.

Three weeks. No error message, no complaint, no pack. Somebody had renamed a parameter in the report. The subscription still used the old name, so the server marked it inactive, and told no reader.

**MARK:** I'm Mark, an AI-generated presenter.

You'll learn how to decide who really needs a report by email, how subscriptions die without a sound, and how one short check every morning can find the report that never left the server.

## Part 2 (267 words, about 1.8 min)
### What will you do with it?

**MARK:** A subscription is an order to the report server. Run this report, at this time, with these choices, and send it there.

This film is about SQL Server Reporting Services and Power BI Report Server, in their normal mode. The Power BI service has its own subscriptions, with other rules.

Before anything technical, ask each reader one question. What will you do with it when it arrives?

Some people say, "I chase the red lines before the ten o'clock meeting." They've earned a subscription. Others say, "It's good to have." They've earned a link.

And there's a middle group. They need the report only when something is wrong, like an overdue inspection. For them, send it only when there's something to do.

### Two types

**MARK:** There are two types of subscription.

A standard one has fixed settings. One format, one set of choices, one list of addresses. A reader with the right role can create one.

A data-driven one asks a query for its settings each time it runs. Each row that comes back is one delivery. So one subscription can send every building manager their own building, in the format they prefer.

There's a licence limit here. For production, Microsoft's feature table lists the data-driven type for Enterprise edition only. We found no separate statement for Power BI Report Server with a Standard licence of SQL Server 2025. So plan without it, until your licensing contact confirms it in writing.

Both types need stored credentials in the data source, or none, because nobody is signed in when the report runs. And every parameter needs a value or a default.

## Part 3 (231 words, about 1.5 min)
### An empty report teaches people to delete

**MARK:** Imagine a daily report that's empty four days out of five. By the second week, people delete it unread. On the fifth day too.

With the data-driven type, the query can leave out anyone who has nothing to do today. Keep the recipients in a small table: the address, the building, the format, whether they're active, and an end date. The query returns a row only if that building has an overdue job.

We tried the logic with five invented recipients. Two received a report. One had nothing overdue. One was inactive. And one had an end date in the past.

**CHALLENGER:** But if no email comes, how do I know that everything's fine?

**MARK:** You don't, and that's the price. Silence now has two meanings. Nothing is overdue, or the subscription failed. So tell your readers on which days they may hear nothing, and run the morning check that we'll come to. For a safety report, don't use silence at all. Send it every time, even when it says "none".

Two more habits. The report and the query must use the same definition of overdue, so put that rule in one database view, and use it in both places.

And protect the recipient table like a door key. Whoever can change it can send a building's report to any address. Limit who may write to it, and review the addresses every quarter.

## Part 4 (293 words, about 2.0 min)
### An owner who stays

**MARK:** Every subscription has an owner. It's the person who created it.

Now take a standard subscription to a report that filters on the signed-in user. It runs as its owner, and it shows what the owner may see. So if an administrator kindly creates it for a colleague, that colleague may receive the administrator's data. Kindness, with an attachment.

And if the owner leaves the company, the subscription can fail when their account is closed.

You can change the owner on the subscription's page, or with a script. The report then runs with the access of the new owner, so test what it shows. Put this step on the leavers' list, next to the laptop and the door pass.

### Four quiet endings

**MARK:** So how do subscriptions die? Four ways, all of them quiet.

The report changes, like our renamed parameter. The password changes, and the stored credentials stop working. The clock stops, because SQL Server Agent was off. Or the mail is refused, and the report server never knows.

Three details explain many mysteries.

First, the inactive status appears late. It changes only when the server next tries to run. A monthly report that breaks on day two looks healthy until the end of the month.

Second, if the agent is off for a week, that week's reports are lost. Nobody makes them up later. But if the report server service is off instead, the requests wait in a queue. When it starts again, be ready for a wave of old reports.

Third, "mail sent" only means that the mail server accepted it. It doesn't prove that the message reached a mailbox.

So after every change to a report, run one of its subscriptions by hand. After every password change, run one for each data source.

## Part 5 (257 words, about 1.7 min)
### The check every morning

**MARK:** Here's the heart of it. The server knows what ran. Only you know what should have run.

So write that down. A small table, with one line for each report that's due today. The latest time it may run, and the lowest number of runs you expect. Then compare that table with the execution log, a view in the report server database that holds one row for each run.

The query is in the article. With four invented reports, it gave four different answers.

The overdue jobs report ran twice. Okay. Nothing to do.

The contractor pack ran once, and failed. Read the status, and the server log.

The stock list ran once, without an error, and returned no rows. Check whether the data load ran.

And the meter report didn't run at all. Check the schedule and the agent.

My favourite is "no rows". The report server did its job perfectly. It delivered a beautiful, punctual, empty page, because the data behind it was missing. That's often the most valuable line of the four.

**CHALLENGER:** Can't the report server simply email me the result of that check?

**MARK:** Think about the morning when the report server is down. The check that should tell you so is down with it. Send the result from a different tool, such as a database job on another server.

And know the limits. The log keeps sixty days by default. It shows that a report was produced, not that the mail arrived. For that, add one test address that your team really reads.

## Part 6 (163 words, about 1.1 min)
### Twice a year, clean up

**MARK:** Subscriptions are like magazines. Easy to start, and nobody remembers why they still come.

So in January and July, export the list with the owners. The article has a small PowerShell script for that. It only reads, and it needs Windows PowerShell five point one, because one command is missing from version seven. You'll see only the subscriptions that your own account may see.

Then ask every reader, keep or stop?

If nobody defends a subscription, disable it. Don't delete it yet. A disabled one keeps its settings, and it can come back in a minute. Wait one month, then delete it, and update your list of expected runs.

One honest word about our tests. We tested the logic of the two queries in SQLite, with invented rows and fixed dates. We didn't run them on SQL Server, and we didn't run the script on a report server. So try both on a test system first, with an account that can only read.

## Part 7 (140 words, about 0.9 min)
### Tomorrow morning

**MARK:** Tomorrow morning, choose the one report that would hurt most if it stopped.

Find out who owns its subscription. Look at when it last ran. Then ask a reader what they do with it when it arrives.

If the owner left in spring, you've found your first job. If the reader says "nothing", you've found your second.

Then write that report on the first line of your list of expected runs. One line is already better than waiting for a polite phone call.

### Close

**MARK:** A report that fails loudly gets repaired by lunchtime. It's the quiet ones that need a list.

You'll find the queries, the script, and the checklist with the article on the SCAITECHS website.

**NARRATION:** Thanks for watching. The team, the recipients and the reports were invented. Test the checks on your own release before you trust the silence.
