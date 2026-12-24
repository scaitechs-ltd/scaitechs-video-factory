# Work Order Status in Maximo: Fewer Statuses, Clear Meaning, Honest Reports: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; Oracle and SQL SERVER read as words ("Oracle", "sequel server"); SQL = "sequel"; PM = "P M"; IBM = "I B M". Read at about 150 words a minute.

Spoken words: 1376. Estimated runtime at 150 wpm: 9:10 plus a 20 s end card.

## Part 1 (92 words, about 0.6 min)

### Hook

**NARRATION:** This morning's report says four hundred jobs are in progress. The team has thirty technicians. So each of them is working on thirteen jobs, at the same time.

Either you've hired octopuses, or your report is hiding something.

**MEI:** I'm Mei, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

You'll learn how to give each work order status one meaning, how to retire the ones that only add noise, and how to see where the days really go. All without breaking the logic behind Maximo.

## Part 2 (310 words, about 2.1 min)

### Who acts next?

**MEI:** A status has one job. It tells everybody who acts next.

When one status covers three situations, three people each think that somebody else has the next move. When twenty statuses cover the same situation, nobody knows which one to pick.

So good design isn't "more", and it isn't "fewer". It's one meaning for each status. In practice, that usually leaves you with fewer.

### Two names for everything

**MEI:** Every status in Maximo has two sides.

The internal value drives the product. You can't invent new ones. The synonym is the word your people see, and you can add those.

So a new synonym gives you a new word, not a new behaviour. Say you add "field complete", as a synonym of "in progress". It's a new label, but Maximo still treats the job as in progress.

That makes one decision more important than all the others. Which internal value does the new word belong to?

This applies to Maximo seven point six point one, and to Manage in Maximo Application Suite nine. The effects I'll describe come from IBM's documentation for seven point six, so test them in your version.

Approved is more than a stamp. It reserves the parts, and it fixes the rates.

In progress means that physical work is happening. From there, you can no longer cancel.

Complete means the physical work is finished. From there, a job can only move on to closed. IBM Support's list of allowed changes shows no way back to waiting for approval.

Closed is final. The record becomes history, and unused reservations are released.

**CHALLENGER:** So shouldn't we close jobs as quickly as possible?

**MEI:** Careful. A closed work order can be edited only through a special history function, and only in part. An IBM Support post advises you to use intermediate synonyms, and to set the final status only when the record is no longer needed.

## Part 3 (138 words, about 0.9 min)

### Three questions

**MEI:** Now take your own list. For each status, ask three questions.

Does a different person act next?

Does a report or a clock change?

Has anybody used it in the last three months?

If the answer is no, no and no, retire it.

Many extra statuses are really reasons in disguise. Waiting for access. Waiting for the customer. Waiting for a permit. If the same person acts next in all three, that's one status, and the reason goes in a field with a short list. Your report can still group by reason, and the flow stays simple.

The opposite happens too. "In progress" often hides the moment when the work is finished, but the record isn't. That moment deserves its own word, because a different person acts. Somebody has to check the hours, the codes and the notes.

## Part 4 (276 words, about 1.8 min)

### Inside the four hundred

**MEI:** Back to our four hundred jobs. The team and all the figures are invented.

This team has twenty-three statuses. They spend one week checking what's behind that number.

A hundred and fifty jobs are really being worked on.

A hundred and thirty are waiting for parts.

And a hundred and twenty are finished on site, but nobody has checked the record.

So only thirty-seven and a half per cent needed a technician.

Why did it happen? There was a status for parts. It was the fourteenth line in a long list. So people left the job in progress, and went home. The finished jobs had no status of their own at all.

The team made three changes. It cut the list from twenty-three to nine. It added "field complete", a synonym of in progress, for "finished on site, record not checked". And it wrote one sentence for each status. Who acts next, and what must be true before you leave it.

### Twenty days, one day of work

**MEI:** Then they measured time. The average job took twenty days, from the request to completion.

Four days, waiting for approval. Three days, waiting for a date. Eight days, waiting for parts.

Then one day of work.

Then four days, waiting for somebody to check the record.

The old report counted the last three together. Thirteen days in progress. It looked like slow technicians.

The new one shows one day of work, eight days for parts, and four days for paper.

More technicians wouldn't have helped. Parts ordered before scheduling, and a check every day, can.

That's what a good status does. It moves the conversation from "who is slow?" to "what are we waiting for?"

## Part 5 (177 words, about 1.2 min)

### When reports lie

**MEI:** Sometimes the screen says one status, and the history says another. How is that possible?

Maximo changes a status through its own logic. It checks the change, updates the dates, and writes a line in the history table. If a script, an integration or a database update writes the status field directly, none of that happens.

It's like climbing in through the window. You're in the house, but nobody saw you arrive.

So use the proper door. The change status function on the screen, the same function from a script, or the change status action in a workflow.

Two standard settings can surprise you as well.

One can complete the work order when all its assignments are complete. The article gives the name we know for that setting, but it's to confirm in your system.

The other is about families. A change on a parent can reach its children. IBM Support describes a case where closing the parent also changed child records that had a custom "skipped" status. If you use your own synonyms, test exactly that.

## Part 6 (212 words, about 1.4 min)

### Change it safely

**CHALLENGER:** Fine. I'll delete the fourteen statuses we don't need.

**MEI:** Please don't. Never delete a synonym that records still use. Old work orders and their history keep the word. Without its line in the domain, which is Maximo's list of allowed values, your reports can no longer translate it. Hide it from new changes instead, and test the result first.

And do it in order.

Count the use of each status. Write one sentence for each one you keep.

Then do the hidden work, the step that takes the most time. Find who names the old words. Saved queries, workflows, reports, mobile screens and integrations may all contain them. Wherever you can, change them to test the internal value. Then the next change costs less.

After that, move the open jobs to a status that stays, stop offering the old ones, and watch the counts for a month.

One more thing. Every list needs an owner.

In an invented case, "on hold" was a synonym of approved at one site, and of in progress at another. The same word, with two meanings. The two backlogs could not be compared.

Now one person owns the list for all the sites. A new status needs a sentence, an owner, and a report that uses it.

## Part 7 (171 words, about 1.1 min)

### Tomorrow morning

**MEI:** Tomorrow morning, run the first query from the article. It works on DB2, Oracle and SQL Server, and it only reads. It lists every status, its internal value, and how many work orders use it now.

Print the list. Next to each line, write who acts next. If you can't write a name or a role, you've found your first candidate.

Then book one meeting, and agree on a few things. One owner. One sentence for each status. Reasons go in a field. "Finished on site" is different from "checked". And one rule for closing a job for good.

### Close

**MEI:** If you keep one thing, keep this. A status isn't a description of the job. It's a message to the next person. If nobody would act on it, nobody needs it.

The article on the SCAITECHS website has both queries, IBM's list of allowed changes, and a free workbook to test your own statuses.

**NARRATION:** Thanks for watching. The teams and figures were invented. Test every status change on your own release first.
