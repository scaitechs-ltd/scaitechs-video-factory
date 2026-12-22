# Database Update Failures in Maximo Manage, and the Drift Checks That Help Prevent Them: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1479. Estimated runtime at 150 wpm: 9:52 plus a 20 s end card.

## Part 1 (87 words, about 0.6 min)

### Hook

**NARRATION:** Maximo has two descriptions of your database. One says what should be there. The other says what is.

They can disagree for years, and no user will ever notice. The upgrade notices. Often at night.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

You'll learn what to do in the first hour after a database update stops, how to choose between repairing and restoring, and how twelve read-only checks can find the problem weeks earlier, in daylight.

## Part 2 (215 words, about 1.4 min)

### Two descriptions

**MARK:** Maximo keeps its own dictionary. It says which tables and columns should exist, and how long each column is.

The database engine keeps another list, called the catalogue. That one says what really exists.

When the two disagree, we call it metadata drift. Metadata just means data about your data.

How does it happen? Very politely. Somebody adds a column with direct SQL, to help out. Somebody drops an index during a slow afternoon. Somebody makes a column shorter. Somebody prepares a change in Maximo, and never applies it.

Each one is small. But the database update trusts the dictionary, and then changes the real tables. It can trip over any one of those good intentions.

### Where the update runs

**MARK:** In Maximo Application Suite, nobody starts this update by hand. You activate Maximo Manage on a database, and the operator starts it for you. An operator is the software that looks after the application inside the cluster.

The update runs a long list of scripts, one version step after another. It isn't one big transaction. So if it stops in the middle, you have a database that's half old and half new.

And one more thing. After a failure, the operator schedules another try. So the update can start again, and replace the evidence, while you're still reading it.

## Part 3 (316 words, about 2.1 min)

### The first hour

**MARK:** That's why the first job isn't to fix anything. It's to save the logs.

The article has the commands. They only read. Save the state of the workspace, the events, and the log of the update pod, the container that did the work. If it restarted, the log you need is the previous one, and there's an option for that.

Next, note the last script that worked. Then read the first error. Not the last one. The last error is often just the noise of everything falling over behind the first.

Then look for the cause in the database. And only then decide.

### Five families

**MARK:** The error code is your best clue, and many codes belong to one of five families.

A value is too long for its column. An object already exists. An object is missing. A key is duplicated. Or there's a lock, or no space.

Each family has its own first question. If something already exists, who created it outside Maximo? If a value is too long, which column is shorter than it should be?

The last family is different. A lock or a full log says nothing about your data. Look for whatever is still connected: a report, a monitoring tool, a second Manage pod.

The article has the exact codes for DB2, ORACLE and SQL SERVER.

**CHALLENGER:** Does drift really stop an update, or is that just theory?

**MARK:** IBM has published a case, on DB2. In release nine point two, and in some nine point one releases, the update can fail while it stores a default security text.

The text has six hundred and twenty-nine characters. The Maximo dictionary says the column holds four thousand. The real column holds five hundred and twelve.

That's drift, with a support note of its own. The note number is in the article. The repair changes the structure of the database, so take a backup, and rehearse it.

## Part 4 (191 words, about 1.3 min)

### Repair or restore

**MARK:** So the update has stopped. Do you repair and continue, or restore and start again?

Continue only when you can explain the cause. The log was full. A lock was in the way. Or IBM has a written fix for this exact step.

Restore when you don't understand the first error. Restore when somebody has already tried several fixes. And in the production run, if you're in doubt, restore.

In a rehearsal, you can be braver. Repair, continue, learn as much as you can. Then restore, and prove the repair from the start.

But never edit the version number in the database to skip a step. That doesn't solve the problem. It hides it, with your name on it.

**CHALLENGER:** Can't the Integrity Checker just repair everything?

**MARK:** The Integrity Checker is IBM's own tool for this, and you should run it first. But IBM's advice on its repair mode isn't consistent. The migration guide says to repair reported errors with it. A support note says not to, unless Maximo support directs you.

So start in report mode. Ask support about the result. Then take a backup, and repair on a copy first.

## Part 5 (309 words, about 2.1 min)

### Twelve checks

**MARK:** Our twelve checks add something the Integrity Checker isn't made for: a list you can compare, between two databases, or between two dates.

They come in four groups. The version, and changes still waiting. The dictionary against the real database. Code and state, such as triggers, which are small programs that the database runs by itself. And two lists for comparison.

Every one of them only reads. Run them on a copy, before the update and again after it.

A row in the result is a question, not a verdict. Some exceptions belong to the product. So run the same checks on a clean installation of the same version, subtract what you find there, and explain what's left.

### Sixty-one rows

**MARK:** Here's an invented example.

A team's first rehearsal stops after five hours. A value is too long for its column. Nobody enjoys that.

Before the second rehearsal, they run the checks on the copy. Sixty-one rows come back.

Thirty-eight are extra columns, from an interface that was switched off years ago. Twelve are missing indexes, dropped during a performance problem and never created again. Eight are text columns that are too short. And three are pending changes, from a test that everybody forgot.

Now, which group would you worry about? Thirty-eight looks frightening. But only the eight short columns stopped the update.

Somebody had once run a script by hand, and it made them shorter than Maximo expected. Then the product filled one of them with a longer value, and that was the end of the night.

The size of a group says very little. The cause says everything.

The team asked IBM Support how to correct the lengths, and did it on seven point six, on a copy first. They ran the check for short columns again. No rows. And the second rehearsal went through that step without a stop.

## Part 6 (200 words, about 1.3 min)

### Mistakes

**MARK:** Three mistakes, then.

The first is repairing drift with your own direct SQL. That's how it started. Correct it on seven point six, before the upgrade, as a normal release. The usual tool is Database Configuration, where Maximo changes its own tables.

A column that's too short is a special case. The dictionary already shows the right length, so that tool may find nothing to change. Use the method that IBM Support or your specialist confirms.

The second is blaming every trigger. On some engines, Maximo creates a few of its own. A clean installation tells you which ones are yours. IBM asks you to disable those before the upgrade, and apply them again afterwards.

The third is sending a log to everybody at once. It can hold host names and user names. Read it before you share it.

**CHALLENGER:** And once the upgrade is done, can I forget all this?

**MARK:** I'm afraid not. The suite updates often, and each update can change the database. So run the checks each month, and before every update. Keep the results, and compare them.

Then, when something does fail, you won't be looking at ten years of history. You'll be looking at one month.

## Part 7 (161 words, about 1.1 min)

### Tomorrow morning

**MARK:** Tomorrow morning, download the file for your engine, and ask your database administrator to run it on a copy.

Count the rows, and sort them by cause, not by number. Look at the short columns first.

Then find out who has the right to change tables. Take it away from every account that doesn't need it. That's the cheapest prevention there is.

And write one name on the plan for upgrade night: the person who decides between repair and restore. At three in the morning, you don't want to hold an election.

### Close

**MARK:** The three SQL files are free, in the article on the SCAITECHS website, with the commands that save your evidence and the table of error codes.

Two descriptions of one database. Get them to agree while it's still daylight.

**NARRATION:** Thanks for watching. The example was invented, so run the checks on a copy of your own database, and search IBM Support for the exact step before you repair anything.
