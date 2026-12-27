# MongoDB for Maximo Teams: Backup, Certificates, Upgrades and Alerts: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Asks the questions: Mei. Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; MongoDB = "MON-go D B"; IBM = "I B M"; DB2 = "D B two"; SQL SERVER = "sequel server"; OpenShift = "open shift"; S3 = "S three"; Artifactory = "arti-FAC-tory"; AI = "A I"; ORACLE is read as a word. Read at about 150 words a minute.

Spoken words: 1484. Estimated runtime at 150 wpm: 9:54 plus a 20 s end card.

## Part 1 (91 words, about 0.6 min)

### Hook

**NARRATION:** The backup was green for a year. In the first restore test, the database came back in twelve minutes. The suite didn't start for five hours.

A green job proves that a file was written. It doesn't prove that you can come back.

**ADA:** I'm Ada, an AI-generated presenter.

This is general information, and the sources are in the article. The examples are invented.

You didn't choose to run MongoDB. Maximo Application Suite brought it to you. So here are the few habits that protect it, when it runs inside your cluster.

## Part 2 (139 words, about 0.9 min)

### Three members

**ADA:** MongoDB normally runs as a replica set. That means several copies of the same data. One member takes the writes, and the others follow.

If that member goes silent, the rest elect a new one. But more than half of the voting members must be reachable. Until then, nothing can be written.

With three members, you can lose one. With two, you can't lose any. And three members on one node are lost together. So check where they really run.

Never stop two of the three at once. Before you empty a node for maintenance, check that all three are healthy.

**CHALLENGER:** If we have three copies, isn't that already a backup?

**ADA:** No, and this mistake costs data. If somebody deletes something by accident, all members delete it within moments. Only a separate copy from an earlier time helps you.

## Part 3 (264 words, about 1.8 min)

### What the backup leaves out

**ADA:** So let's make that copy. A MongoDB copy alone doesn't bring the suite back.

From version nine point two, users are in the Manage database. The core settings and the licence data are in MongoDB. The two must fit together.

Now the warning I'd put on the wall. A standard run of IBM's backup tool doesn't save your users. It takes MongoDB by default, but you must ask for the Manage database and the Manage files. And it can copy only DB2 in the cluster. ORACLE, SQL SERVER and an outside DB2 need their own backup.

Think of five layers. MongoDB. The Manage database. The attachments. The suite resources, with the secrets and the encryption keys. And a list of the versions. Give all five one date and one label.

### Where the copy is

**ADA:** Next, look at where the files are. Without the upload option, IBM's tool keeps them in the same cluster. They can be lost with it. The restore guide names only S3 or Artifactory as places to restore from. So switch on the upload, and then check that the files are there.

They contain credentials. Encrypt them, and limit who can read them.

If your MongoDB is outside the cluster, IBM's tool doesn't cover it. Copy it just before the suite backup, or at once after it. Don't change users, licences or settings in between.

And if you use MongoDB's own dump tool while the suite is running, use the option that also keeps the changes made during the dump. Then the restore needs its own option too, or those changes are not applied. With volume snapshots, the data files and the journal must be on the same volume.

## Part 4 (223 words, about 1.5 min)

### Prove the restore

**ADA:** Now test it, four times a year. Pick a backup by date, without warning. Restore all five layers. Sign in as two kinds of user. Check a licence, a work order and an attachment. Then write down the minutes and the problems.

**CHALLENGER:** Can we do that quickly in the production cluster, at night?

**ADA:** Never. For a restore, IBM lists the same suite version and the same instance ID as required. A test like that could reach production. Use a separate cluster.

Before you start the restored suite, block its outgoing traffic. It holds real addresses of mail servers and partners. Protect the copy like production. And ask IBM how the licence may be used during a test.

One more limit. A backup made before version nineteen of IBM's tool can't be restored with a newer one. So check your old copies now.

### When a restore destroys data

**ADA:** A real restore in production needs even more care, because a restore can destroy data too. Everything saved after the copy was made is lost.

So copy the present state first, even if it's damaged. Then ask who else uses this MongoDB. A full restore can touch every suite and every licence service in it.

And don't restore the Manage database only to make the dates match. That would remove the work orders entered since. Ask IBM which layers you need.

## Part 5 (143 words, about 1.0 min)

### Two dates

**ADA:** Certificates are quieter, until they aren't. MongoDB shows a certificate, and the suite checks the authority that signed it. So you have two end dates: one for the server certificate, and one for the authority.

The second is easy to forget. After it passes, sign-in can fail.

Put both dates in your renewal register. Give yourself six weeks of warning for the authority. Read IBM's page, rehearse in test, and only then renew in production. If an operator manages your MongoDB, don't use MongoDB's own command to change the certificates.

Can the suite trust the old and the new authority at the same time? We couldn't confirm that. Ask IBM, and plan a short stop until you know.

After the renewal, test with a new sign-in. Open connections keep the old certificate, so an old session can look fine and tell you nothing.

## Part 6 (261 words, about 1.7 min)

### One step at a time

**ADA:** Upgrades have one rule. Move one major version at a time, and only to a version on IBM's list.

Each step has two moments. First, the program changes. Later, you allow the new data format, with a setting called the feature compatibility version. Raise it only when you're sure that the new version stays.

Check that setting before you start, too. Before the step from seven to eight, MongoDB's manual asks for seven point zero on every member.

**CHALLENGER:** So before that second moment, we can simply go back to the old program?

**ADA:** Not with the Community Edition. MongoDB's manual for version eight says that it doesn't support that return. And with the Enterprise Edition, you need help from MongoDB's support. Your way back is the backup. So copy the data, and prove the restore, before the first moment, not the second.

If IBM's automation installed your MongoDB, its update command can change the database version too. It asks you to approve a major version, and it recommends a backup. But it can also run without its review question. So an unattended job needs a backup step before it.

We found nothing in IBM's guide about when its tool changes the compatibility setting. Ask IBM before you change it by hand.

And which version? In December twenty twenty-six, IBM's catalog is certified with seven point zero and eight point zero. Several independent sources say that seven point zero ends in August twenty twenty-seven. Check both on the official pages. And don't do this step on the same night as a suite upgrade.

## Part 7 (221 words, about 1.5 min)

### The disk

**ADA:** Now the alert that matters most. Without enough space for its journal, MongoDB will crash. OpenShift has a built-in alert for full volumes, but it doesn't watch the namespace of your MongoDB. So you need your own rule.

And don't look only at the percentage. Take an invented disk of twenty gigabytes, with fifteen per cent free. That's three gigabytes. If it grows by a tenth of a gigabyte a day, you have a month. If it grows by one gigabyte a day, you have three days.

**CHALLENGER:** Three days? Then I'd delete some old log files straight away.

**ADA:** Please don't. Never delete files or volume claims to free space. The files on the data volume belong together. The journal looks like old logs, but MongoDB needs it after a crash. And deleting documents doesn't solve it either, because MongoDB normally keeps the space for itself.

Find what's growing, and extend the volume, if your storage class allows it.

Add four more alerts: a missing member, slow reads and writes, a certificate close to its end, and a backup that's too old. Make each one fire once in test, and see who gets the message.

AI can explain a log line, or draft the runbook. Don't let it run commands on production. And don't repair data by hand. Open an IBM case.

## Part 8 (142 words, about 0.9 min)

### Tomorrow morning

**ADA:** Remember our green backup? The copy was good. But the test system had a newer suite version, and nobody had saved the encryption keys with the same date. With five layers under one label, the second test took ninety-five minutes.

Tomorrow morning, ask three questions. Does our backup include the Manage database? Is it stored outside the cluster? And when did we last restore it? If any answer is missing, begin there, and take an extra copy before every change.

The article on the SCAITECHS website has the health check, the alert limits and a four-week checklist.

### Close

**ADA:** Three members keep you running. Only a tested backup brings you back.

**NARRATION:** Thanks for watching. The examples and figures were invented. This isn't a full procedure, so read the official IBM and MongoDB pages for your version, and prove your restore before you change anything.
