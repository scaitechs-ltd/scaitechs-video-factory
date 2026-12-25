# Can You Restore It? Prove Your SQL SERVER Backups: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; SQL = "sequel"; SQL SERVER = "sequel server"; DB2 = "D B two". Read at about 150 words a minute.

Spoken words: 1453. Estimated runtime at 150 wpm: 9:41 plus a 20 s end card.

## Part 1 (107 words, about 0.7 min)

### Hook

**NARRATION:** The plan says that a backup of the log runs every fifteen minutes. One night there's a short interruption, and the wait is ninety-five.

No report shows it. Every light is green.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. The databases and figures are invented.

A green backup job tells you that a file was written. It doesn't tell you that you can bring your application back, or how long that takes. So you'll learn two questions to ask the business, two checks that find the gaps today, and a restore test that you can repeat.

## Part 2 (301 words, about 2.0 min)

### Two questions first

**MARK:** Perhaps you own an application, and somebody else runs the database server. You still need two answers, because on a bad day people will ask you, not the server.

How much work can we lose? If the server fails at three in the afternoon, do we return to five minutes before, or to last night? That's the recovery point.

And how long can we be without the system? That's the recovery time. It starts when the system stops, and it ends when people can work again. Not when the database opens. When people can work. So the search for the right file counts, and so does the phone call to find the person with the password.

Write both numbers down with the business. Then check whether the backups can meet them. Many teams do it the other way round, and find out during a failure. It's a memorable way to learn.

And remember that the two numbers are different promises. You can lose almost no work, and still be closed for a whole day.

### The setting that decides

**MARK:** Every SQL SERVER database has a recovery model. It decides which backups you can take, and how close to the failure you can return.

With the simple model, there are no log backups. You go back to the end of a backup, and later changes are lost. That's fine for data that you can load or type again.

With the full model, you can take log backups as often as you like, and return to a chosen moment that they cover. That suits data people enter all day.

There's a third model, for large loads, called bulk-logged. A log backup that contains such changes can't be restored to a moment inside it. So after the load, go back to the full model, and take a log backup.

## Part 3 (249 words, about 1.7 min)

### The full model protects nothing alone

**MARK:** Now a trap. Somebody sets the full model, feels responsible, and goes home. But nobody backs up the log.

That's the worst of both. The log file keeps growing, and it can fill the disk. And if that log is lost, there's no way back to a moment after the last full or differential backup.

### Two checks for today

**MARK:** SQL SERVER keeps a history of every successful backup. The article has two queries that read it.

The first shows the last regular backup of each type, for every database. In our invented example, two of four databases need a question. "Documents" uses the full model, but there's no log backup on record. "Reports" has no backup at all.

That second one may be a decision, because reports can be rebuilt. But somebody must be able to say so. Is there a name behind that empty line? "We decided" and "we forgot" look the same in a table.

The second query measures the longest wait between two log backups, over fourteen days. That's how we found our ninety-five minutes. It's the work that you could really have lost.

Know the limits, though. That query compares backups with each other. If the job stopped yesterday, it can still look good. So read the date of the last log backup as well.

If your databases run on several servers in an availability group, look at every server. The backups may be taken on another one. And cloud services and some backup products keep their own records.

## Part 4 (203 words, about 1.4 min)

### What does "tested" mean?

**CHALLENGER:** Our backups are verified every night. Isn't that a test?

**MARK:** It's a good daily check. It isn't a restore test. Ask what each check really proves.

"The job succeeded" proves that a file was written. Not more.

A backup with a checksum notices damaged pages. But an uncompressed backup doesn't do that unless you ask for it, or unless a server option is on.

Verifying reads the whole backup, and tells you that it's complete and readable. Microsoft says plainly that it doesn't check the structure of the data inside.

Only a full restore, an integrity check, and a person who opens the records prove that people can work.

### The backup that broke the order

**MARK:** Here's an invented story. On Wednesday, a developer took a full backup to refresh a test system, and then deleted the file. Very tidy.

On Friday, the team tried to restore Thursday's differential backup, and couldn't. A differential belongs to the last full backup before it. That was now the developer's file. The deleted one.

There's an option called copy only. It leaves the regular sequence alone. Use it for every extra backup.

Notice who found the problem. Not the backup job, because every job had succeeded. Somebody found it by trying to restore.

## Part 5 (239 words, about 1.6 min)

### From a file to a person

**MARK:** So let's run the real test. Use a separate server, with the same version of SQL SERVER or a newer one. A backup never restores to an older version.

If the database is encrypted, you also need its certificate and its private key. Without them, the backup is useless. So this test also proves that somebody still has them.

First, fetch the files from the place where they're really stored. Restore the full backup, and keep the database closed. Add the last differential. Then add the log backups in order, and stop at the moment you chose. Only then open the database.

Open it too early, and you can't add another backup. You start again from the full one.

Ask the restore to check the checksums, too. Then the command fails if the backup doesn't hold any. In a test, that's useful. It tells you that a setting is missing, on a day when nobody is shouting.

Next, run the integrity check. And finally, let a user open ten records that they know. That last step is the real proof.

### Keep the copy quiet

**MARK:** Now a warning. The restored copy holds real names and addresses, and real scheduled messages.

Don't connect an application server to it until outgoing email and interfaces point to a test address. Otherwise your test may write to your customers.

Give the copy the same access rules as the live system. And delete it when the test is finished.

## Part 6 (222 words, about 1.5 min)

### Where the time goes

**MARK:** During the test, write down the start and the end of each step. In our invented test, the total was a hundred and thirty-five minutes.

Now guess how much of that was restoring. Forty minutes for the full backup, five for the differential, ten for the logs. That's fifty-five.

The other eighty went elsewhere. Thirty-five to find and copy the files. Twenty for the integrity check. Twenty-five for logins, jobs, and the user's check.

**CHALLENGER:** Why logins? Aren't they in the backup?

**MARK:** Not in this one. Logins, scheduled jobs and linked servers live outside your database, so a new server doesn't have them.

The files that people attach to records may also live somewhere else, with their own backup. Test that the documents and the database come from about the same time.

### One page

**MARK:** Then write one page. What did you agree, and what did you measure? Put the two side by side, with the date of the test, so nobody has to trust anybody's memory. Who did it, and who could do it when that person is on holiday? Where's the certificate? What went wrong, and who corrects it by when?

If the measured time is longer than the agreed time, the business has a clear choice. Spend more, or accept a longer wait. Both are fine. Not knowing is the only bad answer.

## Part 7 (132 words, about 0.9 min)

### Tomorrow morning

**MARK:** Tomorrow morning, ask one question. When did we last restore this database, and who opened a record afterwards?

If nobody can tell you a date, choose one. Then repeat the test at a fixed interval, and after every change of server, version or backup tool. For a system that people use all day, once a quarter is a reasonable start.

### Close

**MARK:** The article on the SCAITECHS website has both queries and the restore steps. The logic of the queries was tested on SQLite. Nothing was run on a live SQL SERVER, and the restore commands follow Microsoft's documentation. So try it all on a test server first. You'll also need rights from your database administrator.

**NARRATION:** Thanks for watching. The databases, times and stories were invented. Prove your own backups, on your own release.
