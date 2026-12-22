# Switching Off Maximo 7.6: The Decommission Runbook: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; SQL SERVER = "sequel server"; NIST = "nist" (its number is written in words); HR = "H R". Read at about 150 words a minute.

Spoken words: 1394. Estimated runtime at 150 wpm: 9:18 plus a 20 s end card.

## Part 1 (86 words, about 0.6 min)

### Hook

**NARRATION:** The most dangerous user of your old Maximo never logs in.

It's a spreadsheet. It reads the database directly, it's on nobody's list, and you'll meet its owner about a day after you delete the server.

**MEI:** I'm Mei, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

You'll get the order of work for switching off Maximo seven point six. Who still uses it, what a month of delay costs, and how to rehearse the end before it's final.

## Part 2 (200 words, about 1.3 min)

### Why nobody ends it

**MEI:** The new system is live, and everybody is tired. The old Maximo still runs, "only for a while". Nobody owns it, so nobody ends it.

A runbook fixes that. It's a dated list of steps with a name next to each. It names one owner, sets a date, and puts the steps you can't undo at the very end.

The example plan in the article takes about seven months, from the decision to the last contract. Your notice periods may need more.

### The dates from IBM

**MEI:** There's also a clock. These dates come from IBM's support pages, as they stand in December 2026.

Base support for Maximo seven point six point one ended on the thirtieth of September 2025. IBM then offered one paid year of Extended Support, and that year has passed. Paid Sustained Support can run until the thirtieth of September 2030 at the latest.

If you traded up to a Maximo Application Suite licence, you can have dual support for the old version. IBM ends that on the thirtieth of April 2027. And it says that use of the old product must stop once the migration is complete.

If that's you, plan against that date, and confirm your terms with IBM.

## Part 3 (159 words, about 1.1 min)

### Just in case

**MEI:** Now the sentence that keeps old systems alive. "Let's keep it six more months, just in case."

What does that cost? Here's an invented team, with invented figures.

Every month, it pays four thousand for Maximo support. Three thousand for hosting and backup. Fifteen hundred for the database licence. Fifteen hundred for people. And five hundred for the archive, which it already has.

Together, that's ten thousand five hundred a month.

After the switch-off, eight hundred remain. Five hundred for the archive, and three hundred for people who answer questions.

So each month of waiting costs nine thousand seven hundred. Six months cost fifty-eight thousand two hundred.

And why were they waiting? One report still used the old system. Moving it takes a few days.

With that number in front of them, our invented managers agree a date in the same meeting. "Just in case" sounds free. It has a price, and you can calculate it on one line.

## Part 4 (217 words, about 1.4 min)

### Who still needs it?

**MEI:** So who still needs it? Start with the logins, if login tracking was switched on.

Then look for the users who never log in. Ask the database which programs are connected. The article has a read-only query for DB2, Oracle and SQL SERVER.

Run it several times during a week, and again at the end of the month. Some programs only wake up when finance does.

You're looking for five kinds of hidden use.

Automatic emails. Reports and spreadsheets that read the database. Interfaces with finance, HR and suppliers. Links in other systems. And habits: one person who looks something up, once a month.

For every line, choose one of three words. Replace, re-point, or drop. And the person who received the result signs the choice. Not the project team. The person who'll miss it.

### Contracts before dates

**MEI:** Then read the contracts, before you choose the date.

Support and hosting contracts often renew by themselves, and the notice date can be months before the end. Miss it, and you may pay for another year of a system you've just switched off.

And don't cancel first and archive later. Get two answers from IBM in writing before the contract ends. May you still use the database that came with Maximo? And do you need an entitlement to read the old data?

## Part 5 (332 words, about 2.2 min)

### Freeze, copy, prove

**MEI:** Next comes the freeze. That's the moment after which nobody changes a record.

First, record the settings, so you know what was running.

Then stop things in order. Interfaces first. Then the scheduled jobs and the automatic alerts. Then the users' right to change anything.

Check the queues before you do it. A message that waits in an outbound queue is work that somebody believes is done. Send it, or write it down and send it by hand.

And if a dispute or a claim is open, the legal team decides what must stay, before the first deletion.

Now take the final counts, and the final backup. Database and attachment folders, both. Load the last changes into the archive, and compare.

And restore that backup on another server, and run a query on it. A backup that nobody has restored is only a rumour.

### The dark period

**MEI:** Now my favourite part. It's easy to skip, and it finds what no list shows.

For two weeks, stop the application, and close the database to every account except the administrator's. Keep the servers ready. Then wait, and listen.

**CHALLENGER:** Why close the database too? Surely stopping the application is enough.

**MEI:** Because of our friend the spreadsheet. If you stop only the application, it still works perfectly, and you learn nothing about it.

Close the database, and on the third working day somebody in finance calls, because a cost report is empty. Wonderful. That's exactly the call you wanted. You point the spreadsheet to the archive, and it's solved. After the servers have been deleted, the same call would need a restore.

Choose the two weeks with care. They should include a month end. And if something runs only once a year, such as a stock count or a budget, ask about it by name.

**CHALLENGER:** And if somebody really does need Maximo back?

**MEI:** Start it again, but keep it read-only. If anybody changes a record, your final counts aren't final any more. Solve the need, then repeat the silence.

## Part 6 (241 words, about 1.6 min)

### Ten gates, and the right order

**MEI:** Then you hold one meeting, with one page. Ten gates, each with a name and a proof.

They ask things like: do the archive totals agree with the frozen database? Was the backup really restored? Is every attachment archived, or on a signed list of missing files? Are the legal holds recorded? Did the dark period end with no unanswered call?

One "no" means no go.

After that, close the doors in the right order. First, what you can undo. Block the sign-in. Disable the service accounts. Stop the servers. Keep the final backup.

Later, what's hard or impossible to undo. Send the licence notice, unless your contract needs it earlier. Delete the accounts. Delete the servers and the disks.

Let time pass between the two groups. That pause costs a little. It's the cheapest insurance in the project.

### The mistakes

**MEI:** What do people forget? The things around Maximo.

Test and training copies, which often hold real production data. Keys, certificates and firewall rules, at your partners too. And copies on laptops.

For the disks, ask for a record of the deletion. There's a United States guideline, NIST special publication eight hundred, eighty-eight. Its second revision is from September 2025, and it describes ways to clean media. UK organisations can use it as a reference, not as a law.

And the final backup needs an end date too. A forgotten backup with names and phone numbers is a data protection problem in waiting.

## Part 7 (159 words, about 1.1 min)

### Tomorrow morning

**MEI:** Tomorrow morning, do three things.

Write one name on a page: the owner of the switch-off.

Find the renewal date and the notice date of your Maximo support contract.

And add up what one month costs you. The workbook with the article does the sum. Change the switch-off date in it, and all twenty-two planned dates move with it.

At the very end, there's one more page. A certificate, with the date, the owner, where the archive is, when the last backup gets deleted, and who answers questions. In five years, it's the first thing somebody will look for.

### Close

**MEI:** If you keep one thing, keep this. Switch it off quietly before you switch it off for good. Two weeks of silence will tell you more than any list.

The article on the SCAITECHS website has the runbook workbook, the queries and every source.

**NARRATION:** Thanks for watching. Check the dates with IBM, and your notice periods in your own contracts.
