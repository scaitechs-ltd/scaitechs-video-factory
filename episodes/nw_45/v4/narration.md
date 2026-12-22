# Cutover to Maximo Application Suite: Bulk Load, Deltas and Timing: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; AIX = "A I X"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1394. Estimated runtime at 150 wpm: 9:18 plus a 20 s end card.

## Part 1 (97 words, about 0.6 min)

### Hook

**NARRATION:** Here's a cutover plan. With a sensible margin, it finishes at twenty-eight minutes past three on Sunday morning.

That's a good number. But the one that can save the weekend comes twelve minutes later.

**ADA:** I'm Ada, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

A cutover is the night, or the weekend, when you close the old system and open the new one. You'll learn how to calculate how long Maximo is closed, how to move slow work out of that window, and what happens at twenty to four.

## Part 2 (220 words, about 1.5 min)

### Do you need a load at all?

**ADA:** Many plans begin with a long list of tables to load. For most upgrades, that's the wrong start.

If you keep the same database engine, on a compatible platform, you don't load rows. You take a backup of the seven point six database, restore it on the target, and activate Maximo Manage on it. Activation updates the database. Everything moves together, like taking the whole filing cabinet instead of copying the papers.

There's one catch, for DB2. A backup can only be restored inside its own family of platforms. From AIX or Windows to DB2 on Linux x eighty-six, you need an export and a load. Find that out in week one, not in week thirty.

So when do you load rows? When the engine changes, which is a separate project, because IBM doesn't support it inside the upgrade. When a backup can't cross to the new platform. When you move some history early. Or when you build a new system with selected data.

**CHALLENGER:** If I do load rows, can't I just run more loads side by side?

**ADA:** Up to a point. The total can never be shorter than your longest single table. If one table takes two hundred minutes, and the others already fit beside it, another stream changes nothing. Split that table, or move part of it early.

## Part 3 (215 words, about 1.4 min)

### Three kinds of delta

**ADA:** Now, a useful word. A delta is everything that changed after your first copy. It lets you do the slow part days before, and bring only the changes on the night.

There are three kinds.

The safest uses the database logs, the engine's own diary of every change. You restore the backup early, leave the copy waiting, and replay the last pages of the diary on the night. It catches everything, deletions too. But you need the same engine, and a compatible version.

The second kind selects the rows that changed, by date. It's flexible, and it has a blind spot. A deleted row has no change date. It's simply gone, and nobody tells the new system.

The third moves closed history early, and open records on the night. That can be most of the volume. It rests on one sentence: "Nobody changes closed work orders."

That's a belief. Test it. The article has a query that counts old, closed work orders changed in the last ninety days. You want to see zero.

**CHALLENGER:** Could we activate early, and send the changes afterwards?

**ADA:** No. Activation gives the tables a new structure, so the old logs no longer fit. If you activate early, treat it as a rehearsal, and take a new copy for the real run.

## Part 4 (155 words, about 1.0 min)

### The longest path

**ADA:** Now let's build the clock. This example is invented, but the method is real.

The business closes Maximo on Friday at six in the evening. It wants it back on Monday at six in the morning. That's sixty hours.

The plan has fifteen tasks. Freeze the system. Empty the queues. Back up, copy, restore. Activate, which is the big one, at eight hours. Then check, test, decide, reconnect and open.

Every duration was measured in the third rehearsal. Not estimated. Measured.

But you don't add up everything. Reconciliation takes two hours, and the smoke tests, which are quick checks that the main functions work, take three. They run at the same time, so only the three hours count.

What you want is the longest path: the chain of tasks where each one waits for the one before. Here it's twenty-five hours and forty-five minutes. Maximo would open on Saturday evening, at a quarter to eight.

## Part 5 (207 words, about 1.4 min)

### The margin

**ADA:** Lovely. Except that rehearsals happen on good days. So add a margin. This team takes thirty per cent.

Now the plan is thirty-three and a half hours, and it ends on Sunday at twenty-eight minutes past three in the morning. That leaves twenty-six and a half hours free.

It looks like plenty. What is it for?

### Twenty to four

**ADA:** It's for a second attempt. Suppose activation fails, and you have to go back to the restore and start again.

From there to the end, with the same margin, the plan needs twenty-six hours and twenty minutes. Count back from Monday at six. The restore has to start again by twenty to four on Sunday morning.

After that, there's no second attempt. You can still finish. You just can't fail again.

And there's a third time. Going back to seven point six takes ninety minutes, also measured. So the last moment to say "no, we go back" is half past four on Monday morning.

So write three times on the wall. When you expect to finish. The last start of a second attempt. And the last moment to say no.

Then nobody has to work them out at four in the morning, on cold coffee, with a director on the phone.

## Part 6 (138 words, about 0.9 min)

### Make it shorter

**ADA:** Can the outage be shorter? Yes, but only on the longest path. In this plan, copying the attachments runs in parallel for four hours. Make it twice as fast, and you save nothing at all.

The backup, the copy and the restore are on the path. Together they take six hours. Do them some days early, and on the night you replay only the last logs and take your control totals. Seventy-five minutes.

The outage drops from almost twenty-six hours to twenty-one. The machines aren't any faster. The work simply moved to a day when nobody was waiting.

Activation is still the largest block, and the least certain. In one post on IBM's community site, somebody's upgrade took two to three days, and the thread ends without a proven cause. So don't borrow a number. Measure your own.

## Part 7 (208 words, about 1.4 min)

### Mistakes

**ADA:** Three traps on the way.

The first is forgetting the deletions. In another invented case, two hundred and twelve cancelled labour lines came back from the dead in the new system. They'd been deleted after the first copy, and the delta never knew. The team now compares the full list of keys for each large table. It takes eleven minutes.

The second is a fast load without a backup. DB2, ORACLE and SQL SERVER each have a fast path that writes less to the log. It's quick, and it weakens your recovery until the next backup. So take that backup before you open to users.

The third is loading with direct SQL into a live system. It skips the business rules of Maximo. For normal loads, use the integration tools.

### The night itself

**ADA:** On the night, keep a live log. Write the real start and end of each task, at once.

Agree when somebody makes a call. For example, when a task is twenty per cent late. One person decides, and another one writes.

And say the three times aloud at every handover. It feels a little theatrical. It works.

**CHALLENGER:** What do we tell the users?

**ADA:** Three messages, no more. We're closed. We're late, or we're on time. And we're open.

## Part 8 (154 words, about 1.0 min)

### Tomorrow morning

**ADA:** Tomorrow morning, ask your database administrator two questions. Can our backup be restored on the new platform? And can we replay logs there?

Those two answers decide the shape of your weekend.

Then take the task list and add two columns: the minutes, and what each task waits for. Mark every number that nobody has measured. That's your list for the next rehearsal.

And find out how long it takes to reopen the old system. It's easy to forget that one, and it sets the last moment you can say no.

### Close

**ADA:** The cutover plan is free, in the article on the SCAITECHS website. Change one duration, and every time moves, including the three for the wall.

A good plan tells you when you'll finish. A better one tells you when to stop.

**NARRATION:** Thanks for watching. The times were invented, so measure your own in a rehearsal, and check the database methods with your administrator.
