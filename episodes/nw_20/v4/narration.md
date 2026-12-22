# DB2 11 to DB2 12 for Maximo: The Licence Step That Can Stop You: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two". Read at about 150 words a minute.

Spoken words: 1373. Estimated runtime at 150 wpm: 9:09 plus a 20 s end card.

## Part 1 (93 words, about 0.6 min)

### Hook

**NARRATION:** Two teams forget the same licence file. The first gets an error, and is annoyed. The second gets no error, and is delighted.

The second team is the one with the problem. Its database has thirty days to live, and nobody has mentioned it.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not licensing advice, and the sources are in the article.

You'll find out when Maximo asks for a DB2 twelve licence, what to request from IBM, and how to check every database you own before one of them checks you.

## Part 2 (156 words, about 1.0 min)

### The question arrives by accident

**MARK:** Many teams don't decide to move to DB2 twelve. They meet it.

They plan a normal monthly update of Maximo Application Suite. The tool asks for a DB2 twelve licence file. Everybody looks at everybody else.

The reason is a change in IBM's defaults. IBM publishes updates as dated catalogs, sets of software tested together. With the catalog of the twenty-seventh of May 2026, the default database was DB2 eleven point five. With the catalog of the twenty-fifth of June, the day suite nine point two arrived, it became twelve point one.

So if you go from the May catalog to any later one, you cross that line.

This is about DB2 inside your OpenShift cluster, the platform that runs the suite, where IBM's operator looks after it. An operator is a program that installs and manages another program. If your DB2 is on its own servers, you choose the date. You still need the licence.

## Part 3 (226 words, about 1.5 min)

### The safe failure and the quiet one

**MARK:** Now those two teams.

The first is upgrading from eleven to twelve, without the file. It fails at once, before anything changes. DB2 eleven keeps running. IBM does this on purpose, so that a licensed database doesn't quietly turn into a trial. It's annoying, in the way a seat belt is annoying.

The second team is installing a new DB2 twelve, without the file. The installation doesn't ask. It works. Everything works. And a thirty-day trial has started.

IBM's documentation says that when the trial expires, the database becomes unavailable.

**CHALLENGER:** Surely there's a warning in the installation log?

**MARK:** Don't count on one. Take an invented example.

A team builds a new cluster on the first of September, for its upgrade rehearsal. On the first of October, in the week of user testing, the database is unavailable. They search the installation log for the error. There isn't one, because nothing went wrong. The trial did what trials do.

They applied the licence file, and added one line to the build checklist. No environment is handed over until its licence type is written in the register.

So think of every place where you install DB2 new. A rehearsal. A training system. A copy for a supplier. And above all, the disaster recovery cluster. A recovery that works for thirty days isn't a recovery. It's a very stressful holiday.

## Part 4 (231 words, about 1.5 min)

### What to ask for

**MARK:** The next obstacle is the name. IBM uses several for the same thing. A DB2 Warehouse licence. An activation key. An entitlement file.

What you want is a small text file. Its name ends in dot L I C. Open it, and the first line says "License Certificate". Further down are the product, the version and the type. In IBM's sample, the version is twelve and the type is permanent.

Three things look similar, and don't help. The entitlement key only lets you download IBM's software. The AppPoints file belongs to the suite's own licence service. And your DB2 eleven licence is for DB2 eleven.

**CHALLENGER:** But isn't DB2 included when we buy the suite?

**MARK:** Look at IBM's public pricing page, and then at your own contract, because that's where your conditions are. And even if the right is included, a right isn't a file. You can have one without the other, and the tool only accepts the file.

So send IBM one request, in writing, with four questions.

Does our contract include DB2 twelve, and which edition?

What are the limits, in cores and in memory?

What's the part number, and where do we download the file?

And may we use it for test, rehearsal and recovery systems?

Send it early. The technical step takes minutes. Finding the right person at IBM, and in your own purchasing team, can take weeks.

## Part 5 (285 words, about 1.9 min)

### A door that opens one way

**MARK:** While you wait, plan the move. Three facts shape it.

It's irreversible. IBM says so, and the tool asks you to confirm it separately.

It takes everybody. IBM's automation upgrades all the DB2 instances in one namespace together. A namespace is a named area of the cluster. If Manage shares it with another application, they both move on the same night, whether the other team has heard about it or not.

And your old backups stay on the old side. With IBM's automation, a version eleven backup doesn't restore into version twelve. It's useful only if you can still build a version eleven database to receive it.

So this is the order. Get the file and check its first lines. List the instances in that namespace. Take a full backup, and copy it outside the cluster. Upgrade the test cluster. Test Manage and the interfaces. Then upgrade production. And last, check the licence, and take a new backup.

People forget that last one. The upgrade is done, everyone goes home, and the new database has no backup of its own.

### Thirty-two days

**MARK:** Here's how that looks in time, for another invented team. It's on suite nine point one, with the May catalog, and it wants to be current by the end of March 2027.

Fifteen working days to get the file. Two to prepare and back up the test cluster. One to upgrade it. Ten to test. Three for approval. One for production. That makes thirty-two.

The technical work on the two clusters is four days. The wait for the file is fifteen, almost half of the plan. If you start with the backup instead of the request, you add three weeks at the worst possible moment.

## Part 6 (201 words, about 1.3 min)

### Three more mistakes

**MARK:** Some mistakes are smaller, and just as irritating.

If you run IBM's tool in a container, a sealed box with its own folders, it can't see the files on your computer. You have to connect the folder that holds the licence. Otherwise you'll be looking straight at the file while the tool insists that it doesn't exist.

If you automate the upgrade, use the option that doesn't wait for answers. A missing file then stops it immediately, at the start. That's much better than at two in the morning.

And if you find a DB2 twelve that's already running as a trial, don't improvise. Ask IBM for the supported way to add the file inside the cluster, so that it survives a restart.

**CHALLENGER:** Couldn't we just stay on DB2 eleven and avoid all this?

**MARK:** For a while. It postpones the question. It doesn't remove it.

Public trackers give the thirtieth of April 2027 as the end of base support for DB2 eleven point five. As this film is made, in December 2026, we couldn't confirm that date with IBM, so check IBM's own page before you plan around it.

And every suite update that you skip makes the next one larger.

## Part 7 (181 words, about 1.2 min)

### Tomorrow morning

**MARK:** Tomorrow morning, run one command on every DB2 you own. It only reads, and it's in the article. It shows two things that matter: the licence type, and the expiry date.

If you see a trial with a date, that's today's job. Not this month's. Today's.

Then write the results in a register, with an owner for each line. Include training. Include the supplier's copy. Include the recovery cluster, especially if somebody says, "Oh, that one's fine."

And send the four questions to IBM before lunch. It's the longest task in the plan, and it doesn't need a maintenance window.

### Close

**MARK:** An upgrade that refuses to start has done you a favour. A new database that starts without a question deserves one from you. Where's your licence?

The check script, which lists the DB2 databases in a cluster with their licence type and expiry date, is with the article on the SCAITECHS website.

**NARRATION:** Thanks for watching. The examples were invented and the sources were checked in December 2026. Your own contract decides your licence rights, so confirm them with IBM in writing.
