# DB2 Backup and Restore for Maximo Application Suite: What the Tools Really Recover: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two". Read at about 150 words a minute.

Spoken words: 1416. Estimated runtime at 150 wpm: 9:26 plus a 20 s end card.

## Part 1 (105 words, about 0.7 min)

### Hook

**NARRATION:** You can use IBM's own automation to create a DB2 database, use the same automation to back it up, keep every default, and end up with no backup at all.

It isn't a bug. Two default settings disagree with each other. The script notices, prints a clear message, and stops. If nobody reads that message, it can stop politely every night for months.

**MEI:** I'm Mei, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

You'll learn what IBM's tools really recover, how much work you could still lose, and how to prove a restore before you need one.

## Part 2 (236 words, about 1.6 min)

### Two questions, not one

**MEI:** "Do we have a backup?" is the easy question. Almost everybody says yes.

Two better ones. If we restore it, how much work disappears? And how long before people can work again?

We're talking about the DB2 database behind Maximo Manage, when it runs inside your OpenShift cluster, the platform that hosts the suite. If your DB2 lives outside the cluster, IBM's suite tools don't back it up. Your database team does.

### Three tools

**MEI:** Inside the cluster you have three ways to do it.

The first is IBM's suite backup command. One run covers the suite core, Manage and DB2, for suite nine point one and nine point two. It takes full copies only. It's a good habit before every change.

The second is IBM's DB2 role. A role is a ready-made piece of automation, and this one handles only the database. It suits a nightly job.

The third is DB2's own commands. They can recover the database to a minute that you choose. The price is that you write the scripts, and you look after them.

Most teams need two of these: the suite command before each update, and a nightly database routine that also keeps the logs.

One warning about versions. Backups made with a release of the command line tool before nineteen point zero can't be restored with nineteen point zero or later. So on the day you update the tool, take a new backup.

## Part 3 (203 words, about 1.4 min)

### Why the default says no

**MEI:** Now back to those two defaults. To see why they disagree, you need to know one thing about DB2. It writes every change into a log before it touches the data.

What happens to the old logs decides what you can recover.

With circular logging, DB2 reuses the same files. Think of a small notebook where you rub out page one when you reach the end. Only an offline backup works, so Manage stops while it runs.

With archive logging, the finished pages are kept. You can back up online, while people work.

IBM's role creates a database with circular logging. Then it asks for an online backup. That's the argument, and you lose it.

The suite command has a different habit. Its menu offers offline first, and offline stops the database. Read that line before you press Enter in production.

**CHALLENGER:** So I just switch on archive logging this afternoon?

**MEI:** Please don't. It changes the database, and DB2 then wants a full offline backup before anyone can connect again. Plan it as a change, with a window. And set it through the DB2 resource in OpenShift, so that the operator, the software that manages the database for you, doesn't quietly put it back.

## Part 4 (254 words, about 1.7 min)

### Fifteen hours or ten minutes

**MEI:** Suppose all of that is in place. You have online backups, and you keep the logs. Here's an invented example.

The nightly backup starts at one in the morning. At half past four in the afternoon, a storage fault destroys the data. The last log was copied somewhere safe at twenty past four.

How much work is lost? You'd hope for ten minutes.

With IBM's role as delivered, the answer is about fifteen and a half hours.

**CHALLENGER:** But the logs were saved. Why doesn't the restore use them?

**MEI:** Because the restore script rolls forward to the end of the backup, and stops there. It replays only the logs that travelled inside the backup. The later ones sit on the shelf, in perfect condition, unused.

So our invented team keeps the role for making the backup. For a real disaster it has its own procedure, with native DB2 commands and a chosen time. It loses ten minutes.

Those commands overwrite the database. Practise them in a test cluster first, stop Manage before you begin, and ask IBM Support to review the procedure.

IBM's scripts also do quiet work that's easy to forget, such as pausing the health checks. Skip that, and OpenShift may restart the database in the middle of your restore.

And look at the clock. DB2 reads your chosen time as UTC, universal time, unless you say local. Local means the clock on the DB2 server, not the one on your wrist. In a British summer, that mistake puts you an hour late.

## Part 5 (276 words, about 1.8 min)

### What must match

**MEI:** A restore can also fail because something doesn't match. Check these first.

The DB2 version. IBM's role refuses a different one.

The keystore, the small file that holds the encryption key. Without it, the backup can't be read. The role puts it right next to the backup, which is helpful, and also means that anyone who can open that folder can read your data. Protect it like a password vault.

The logging setting. An online backup needs a roll-forward, and the script skips that step if the database you restore into has circular logging. Give both sides the same setting first.

And the kind of DB2 resource. There's an older kind, called D B two U cluster, which is deprecated, and a newer one, D B two U instance. In December 2026, IBM's restore guide says the newer kind isn't supported for now. The code seems to accept both, but code isn't a support statement. If you use the newer kind, test it, and get the supported route from IBM in writing.

### Where the backup goes

**MEI:** Then there's space. The role writes the backup, and packs a second copy on the same volume.

Take an invented database that needs thirty gibibytes when it's compressed. Thirty for the backup, thirty for the packed copy, so sixty for one night. The role's default volume is fifty.

There's a surprise in the morning, too. The role copies the packed file to the machine that ran the job, and deletes the backup from the DB2 volume. If that machine was temporary, so was your backup.

Writing straight to S three object storage avoids that, and puts the copy outside the cluster, where it belongs.

## Part 6 (175 words, about 1.2 min)

### Prove it

**MEI:** A green job isn't proof. A restore is. Do one every quarter, in an isolated cluster, with a stopwatch.

Here's another invented test, against a target of four hours. Fetching the backup and creating the database takes fifty minutes. The restore takes seventy-five. Rolling forward, twenty. Starting Manage, twenty-five. Testing and counting, twenty. That's a hundred and ninety minutes, with fifty to spare. The restore is the longest step, so that's the one to improve first.

**CHALLENGER:** What's the worst thing that can happen in a test?

**MEI:** That it works too well. A restored copy is a second production system. It knows the real mail addresses, the real interfaces and the real schedules. Block its outbound traffic before Manage starts, or it may send your purchase orders again.

Then compare something you can count. Work orders, assets, purchase orders, attachment records. Take the numbers in production at the moment of the backup, and again in the copy.

Matching attachment records don't prove that the files are there. Those are kept somewhere else. Open five of them.

## Part 7 (167 words, about 1.1 min)

### Tomorrow morning

**MEI:** Tomorrow morning, do three things.

Ask whether your logging is circular or archive. It's one read-only command, and it's in the article.

Ask the database for the age of its last good backup. Not the scheduler, the database. Then set an alert below the limit you agreed. If the business accepts twenty-four hours, an alert at twenty-six is only a history lesson.

And book the first restore test, with a name and a date.

### Close

**MEI:** Remember what the database can't do for you. MongoDB, the licence service and the secrets need the same care.

But start here. When somebody asks whether you have a backup, you'll be able to say how old it is, how long it takes, and when you last proved it.

The runbook, the test log and the commands are with the article on the SCAITECHS website.

**NARRATION:** Thanks for watching. The examples were invented and IBM's tools were checked in December 2026. Read the documentation for your release, and test every command outside production first.
