# Maximo 7.6 to Maximo Application Suite 9.2: Rehearse the Upgrade, Then Move: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1528. Estimated runtime at 150 wpm: 10:11 plus a 20 s end card.

## Part 1 (133 words, about 0.9 min)

### Hook

**NARRATION:** It's ten to three, and the upgrade stops. In the middle. A red line on a black screen.

Everybody looks at it. Somebody says, "Interesting." Somebody writes it down. Then they put the kettle on.

Nobody's shouting, and nobody's phoning the director. Because it isn't ten to three on Sunday morning. It's ten to three on a Tuesday afternoon. And this is only a rehearsal.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. The team and its kettle are invented.

But that's the whole idea of this film. An upgrade from Maximo 7.6 to Maximo Application Suite 9.2 shouldn't be one brave weekend. It should be the last performance of something that you've already done several times. So let's plan it like that.

## Part 2 (220 words, about 1.5 min)

### A phase ends when it's true

**MARK:** The article has seven phases. You find out what exists. You make the source ready. You prove a first, small upgrade. You rework the custom code. You rehearse. You move production. And then you stay close for a while, until everything is calm.

But the phases aren't the clever part. The clever part is how each one ends.

It doesn't end when the date in the plan arrives. It ends when it passes a test. The inventory is finished when the owners have signed it. The custom code is finished when its tests pass. The last rehearsal is finished when there isn't one single difference that nobody can explain.

**CHALLENGER:** And if the date arrives, and the test hasn't passed?

**MARK:** Then you've learned the truth, and you've learned it early. You can move a date. You can't move a fact.

### Something small, and soon

**MARK:** My favourite is the third phase. It's called a minimum viable upgrade. You take a copy of the database, and you upgrade it in a test suite. It doesn't have to be pretty. You only want to know two things. Can people log in, and can they do the basic work? And how long did each step take?

It's the smallest thing that proves that the road goes all the way through. Do it before you spend months on the scenery.

## Part 3 (208 words, about 1.4 min)

### Give the tool nothing to say

**MARK:** Now, the database. Maximo has a tool that looks for problems in its own structure. It's called Integrity Checker. And most of the preparation has one aim, to give it nothing to report.

So you run it in report mode, on a copy of production. You fix things. You run it again. And you go on, until it's bored.

You also apply the configuration changes that are still pending, or you throw them away. And you switch off the custom triggers in the database, and write down each one, so that you can decide later whether it comes back or retires. That was our red line on Tuesday, by the way. One trigger, that nobody had mentioned.

Then check where you start. An IBM guide names Maximo 7.6.0.10, or 7.6.1.2 and later. But that guide was written for version 8 of the suite. So for 9.2, confirm your level with IBM's requirements matrix. Check the version of your database, and every add-on, too.

And before you change anything, measure. How many rows in each table? Which fifty queries are the slowest? How long do the scheduled jobs take? One day, somebody will say that the new system is slower. It would be nice to know whether it's true.

## Part 4 (240 words, about 1.6 min)

### Ask the system, not the binder

**MARK:** The largest unknown in every upgrade is the custom code. And the documents are usually incomplete. So build your list from the database and from the code itself.

You're looking for Java classes, for scripts, and for things that somebody built directly in the database. For integrations, for reports, for changed screens, and for workflows. The article says where each of them hides.

And everything on that list gets the new conditions. Maximo Manage 9.2 runs on Java 25. So all custom code has to be reviewed, rebuilt and tested again. The reports have a new engine as well, BIRT 4.21. So you test every report again, too. Yes, that one as well.

### Four questions for each one

**CHALLENGER:** How long will all that take?

**MARK:** Ask four questions about each item, and you'll have an honest estimate.

How complicated is it? What stops if it fails? How hard is it to prove that it works? And could ordinary configuration do the same job today?

That last question is the one that saves money. A lot of old code was written because Maximo couldn't do something at the time. Maybe now it can.

And there's one kind that needs special care. Java, with no document and no owner. Treat it as high risk. Study it, look at the logs, and only then give a number. To decode something like that and rebuild it often costs more than writing it new, from a specification that everybody agrees on.

## Part 5 (207 words, about 1.4 min)

### Three rehearsals

**MARK:** Now we rehearse. At least three times, all the way through, on a copy of production. And each time, you compare the results. A rehearsal without checking is just a very long installation.

The first one is ugly. You're looking for whatever blocks you, and you measure the time. You compare the number of rows, and you read the errors.

In the second one, you've fixed all that. Now the business people join in. You compare the full account of the data, the money, and some examples on the screen.

The third one is the dress rehearsal. The same steps, the same order, the same clock as the real night. And at the end, no unexplained differences, and the signatures of the people who own the data. That's what you'll use to decide whether you go.

### Never tidy up the evidence

**MARK:** Give everything a version. The scripts, the counts, the results of each run. And never overwrite the old ones.

**CHALLENGER:** Why keep the numbers of a run that failed?

**MARK:** Because when you put the runs side by side, you see what moved. If the second run had fifty excluded orders, and the third has five hundred, somebody has probably changed a rule. Wouldn't you like to know that before the big night?

## Part 6 (374 words, about 2.5 min)

### The night itself

**MARK:** So here's the night. If you've rehearsed, it has a rhythm.

First, everything stands still. No more changes, and the business knows it. You stop the messages that come in, you let the queues run empty, and you stop the scheduled jobs. You write down what was in the queues, and when each job last ran.

Then you take the final backup, and a snapshot. That means the counts, the totals and the fingerprints of the data, at that moment. It's the photo that you'll compare with later.

Then you restore the backup to its new home, and you run the upgrade. You compare it with the photo, and you do some short tests of the main functions.

And then, you decide. Go, or no go. Together with the people who own the data.

### The door that closes

**MARK:** Watch the order here, because it matters more than anything else tonight. You decide before you let the messages flow again.

Until that moment, going back is possible. Maximo 7.6 is still there, untouched. But once finance and the suppliers have exchanged data with the new system, going back is much harder.

So if one difference has no explanation, you don't open. Even if it's small. Even if it's five in the morning, and everybody would really like to go home.

If it's a go, you switch the integrations on, one after the other, in an order that you've agreed. You send the messages that were waiting. And you open the doors. Maximo 7.6 stays there, but nobody can write in it, until the archive has been checked.

**CHALLENGER:** We're changing the database engine as well. Can we do it on the same night?

**MARK:** No. A move from ORACLE to DB2, for example, is a separate project. Before, or after. If something looks strange at five in the morning, you want one suspect, not two.

### Stay close

**MARK:** After go-live, look at it every day. The memory. The parts of the platform that restart by themselves. How long the jobs and the reports take. The errors in the integrations. And what the users say.

In the first week, sit down with the key users, and do the ordinary tasks together. And write down what you learned. There will be another upgrade. There always is.

## Part 7 (146 words, about 1.0 min)

### Book the rehearsal

**MARK:** One small thing for this week. Run Integrity Checker in report mode, on a copy of production. Count the errors, and write the number on a piece of paper.

Then run it again next month. If the number goes down, you're preparing an upgrade. If it doesn't, you're only talking about one.

### Close

**MARK:** The article is on the SCAITECHS website, with the phases, the checklist and the order of the night.

And our invented team? On the real night, at ten to three, the upgrade went straight past the place where it had stopped. Somebody said, "This is a bit boring." It was the nicest thing that anybody had said for months. And somebody put the kettle on.

**NARRATION:** Thanks for watching. The team and its night were invented. Confirm the supported levels with IBM, and rehearse on a copy of production before you touch the real one.
