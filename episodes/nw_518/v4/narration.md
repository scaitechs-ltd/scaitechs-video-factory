# What MongoDB Does in Maximo Application Suite 9.2, and What Changed: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Asks the questions: Mei. Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; MongoDB = "MON-go D B"; IBM = "I B M"; DB2 = "D B two"; SQL SERVER = "sequel server"; DocumentDB = "document D B"; IoT = "I O T"; CA = "C A"; AI = "A I"; ORACLE is read as a word. Read at about 150 words a minute.

Spoken words: 1426. Estimated runtime at 150 wpm: 9:30 plus a 20 s end card.

## Part 1 (81 words, about 0.5 min)

### Hook

**NARRATION:** Users left MongoDB. Device data left MongoDB. So a team decides to switch it off. And in the test system, nobody new can sign in.

Two true sentences, and one wrong conclusion.

**ADA:** I'm Ada, an AI-generated presenter.

This is general information, and the sources are in the article. The examples are invented.

Today we'll see what MongoDB still does in Maximo Application Suite nine point two, what moved out, what stops when it fails, and what to protect before you upgrade.

## Part 2 (204 words, about 1.4 min)

### The second database

**ADA:** You run Maximo on DB2, ORACLE or SQL SERVER. Then the suite asks for a second database, and perhaps nobody in your team knows it.

MongoDB is a document database. It has no fixed tables. It stores each record as a small document with named fields. That suits settings, because they often have a different shape for each application.

Your assets and work orders were never in it. They live in the Manage database.

So what does MongoDB hold in version nine point two? Two things matter most. The configuration of the suite core, and the data of the licence service.

**CHALLENGER:** That sounds small. Can't we put it in DB2 and forget MongoDB?

**ADA:** No. You can choose where MongoDB runs, but you can't replace it with DB2, ORACLE or SQL SERVER.

You have three real choices. Run it inside your cluster, and do the backup and the alerts yourself. Run it outside, with a specialist team or a provider. Then you have a network route and certificates to manage, and IBM's backup tool doesn't cover it. Or take the suite as a service, where IBM runs the databases. Only that last choice removes the work, and it's a much bigger decision than one database.

## Part 3 (173 words, about 1.2 min)

### What moved out

**ADA:** Now, what changed in nine point two? Three things moved out.

First, the users. Before, they were in MongoDB and in Manage. Now, users and groups are in the Manage database.

Second, the check at sign-in. An authentication service does it now.

Third, device data. Part of the old IoT Platform's data was in MongoDB. Now it's in the Monitor database.

**CHALLENGER:** So after the upgrade, there's no personal data left in MongoDB?

**ADA:** Don't count on that. IBM's release notes describe a step that renames old collections and makes a backup. So the old user data is set aside. It isn't deleted at once.

Include it in your data protection review, and ask IBM when it may go. Don't delete it yourself. And don't treat that copy as your backup. It doesn't replace your own.

### Old advice

**ADA:** There's another trap. Pages written for older versions are still online. "Users are in MongoDB" was true for nine point one. It's false for nine point two. So look at the version before you follow any page about users.

## Part 4 (285 words, about 1.9 min)

### Who still needs it

**ADA:** Which applications still need it? "No longer uses" is always about one application, so ask about each one.

The core needs it, and so does the licence service. Monitor no longer does. Manage keeps its records in its own database, but people reach Manage through the core. So Manage depends on MongoDB too, one step away.

For Optimizer, the notes mention a new MongoDB driver, so expect a link. For Predict, Visual Inspection and Facilities, the notes don't mention it. That's not confirmed either way. Silence is no proof.

### What stops

**ADA:** And when MongoDB stops? IBM's performance wiki calls it a crucial dependency. The sign-in service and the licensing parts use it all the time, because each sign-in also checks out a licence.

So a fault in the small database can look like a sign-in fault. The user sees an error. The service desk calls the identity team. And the identity team finds nothing.

IBM's wiki gives another sign. When MongoDB is too small, a common sign is that core pods stop answering their health checks, and restart.

The cause may be a full disk, too little memory, or a certificate. Two healthy systems can refuse to talk, only because one doesn't trust the other's certificate.

My advice is simple. When sign-in fails, check MongoDB in the first ten minutes.

**CHALLENGER:** What about the people who are already signed in? Can they go on working?

**ADA:** We found no IBM page that answers this, so it's not confirmed. You can test it. Use a test environment that shares its MongoDB with no other suite, and get the agreement of its owners. Back up first. Then stop MongoDB, and write down what still works after five, thirty and sixty minutes.

## Part 5 (153 words, about 1.0 min)

### Look, don't touch

**ADA:** Before you plan anything, look at what you have. The article has three commands that only read. We didn't run them for the article, so try them in a test system first.

They show whether a MongoDB is registered with the suite, and whether its pods and disks are in your cluster. If it's registered, but you can't see it, it's probably outside, or in another namespace. Find its owner before the next change window.

Then stop there. Don't edit suite collections by hand, even if a blog shows a quick command. The suite expects its own structure, and IBM may not support a changed one.

Be careful with IBM's uninstall tool too. It has an option that removes MongoDB, and IBM warns about parts that are shared with other suites. And IBM's tool puts the data of the core and of the licence service in one MongoDB. So one stop affects both.

## Part 6 (272 words, about 1.8 min)

### Before the upgrade

**ADA:** Now the upgrade from nine point one. The most important point is your way back.

The upgrade changes where users live. So the old MongoDB alone doesn't take you back to nine point one. You need both databases.

Before the upgrade, copy MongoDB, the Manage database, the suite resources and the secrets. Give them all one label. Keep the copies outside the cluster. Then prove that you can restore them.

And here's a warning that can save your data. IBM's backup tool takes MongoDB by default, but you must ask for the Manage database. Even then, it can copy only DB2 in the cluster. If yours is ORACLE, SQL SERVER, or a DB2 somewhere else, this tool doesn't copy it. Arrange that backup yourself.

If you use Monitor, count the devices and the readings before and after. Keep the old MongoDB copy until its owner has signed the result.

### Versions and scripts

**ADA:** Next, the versions. IBM's catalog of the seventeenth of December twenty twenty-six is certified with MongoDB seven point zero and eight point zero, and with Amazon DocumentDB, engine five point zero point zero. A list like that ages quickly. Check IBM's official page for your own release before you decide.

Then look for scripts. Reports, audit checks and scripts for new employees sometimes read users directly from MongoDB. In nine point two, they have no live source.

**CHALLENGER:** But if there's less data inside, we can at least make it smaller, can't we?

**ADA:** Smaller disks, perhaps, at the next rebuild, and after you've measured. But don't remove members. MongoDB's manual names three as the smallest number that gives the benefits of a replica set.

## Part 7 (152 words, about 1.0 min)

### The saving that closed the door

**ADA:** Let's go back to our invented team. They finished the upgrade. Someone read that users had left MongoDB, and that Monitor didn't need it any more. So they planned to switch it off.

Luckily, they tried it in test first. New sign-ins failed, because the core and the licence service still needed their data.

They started MongoDB again. But that worked only because nobody had deleted its disks. If the disks had gone, a restart wouldn't have helped.

Now its two remaining uses are written in the system register, and it has an owner with a name.

Could AI have helped? It can compare two release notes, or explain an error in plain words. It can't decide that a collection may be deleted, and it can't prove that a restore works. Always ask for the page and the version behind an answer. And remove names and secrets before you paste a log.

## Part 8 (106 words, about 0.7 min)

### Tomorrow morning

**ADA:** Tomorrow morning, write one line about your MongoDB. Which version runs, where it runs, who owns it, and when somebody last tested a restore.

If you can't fill in that last part, start there. Don't change or remove anything until you can.

The article on the SCAITECHS website has the read-only commands, the list of applications and the checklist.

### Close

**ADA:** MongoDB has a smaller role now. But it still holds the key to the door.

**NARRATION:** Thanks for watching. The team in the example was invented. Versions and support change, so check IBM's official page for your exact release, and back up both databases before you change anything.
