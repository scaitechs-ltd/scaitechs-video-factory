# Maximo 7.6 to Maximo Application Suite 9.2: What Moves, What Stays, and Who Signs: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1558. Estimated runtime at 150 wpm: 10:23 plus a 20 s end card.

## Part 1 (145 words, about 1.0 min)

### Hook

**NARRATION:** Somebody is tidying up a list of trades. Electrician, yes. Plumber, yes. Sign painter?

Nobody has painted a sign for years. The last sign painter is retired, and he's probably painting fishing boats. So the trade is marked as inactive, and it stays behind. One line less. Very neat.

Then the open work orders are loaded into the new system. And a whole group of them bounces.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. The sign painter and his boats are invented.

But the lesson is real. Those work orders still pointed to his trade, and the trade wasn't there. In a selective migration, that's the most common reason why a load fails.

So today, we decide what moves to Maximo Application Suite 9.2, what stays behind, and who puts their name under it.

## Part 2 (311 words, about 2.1 min)

### The whole house, or only what you love

**MARK:** There are two ways to leave Maximo 7.6.

The first way is the normal one, the upgrade. You copy the database, Maximo Manage upgrades the copy, and everything comes with it. Every order, every note, every piece of history, still linked together. It's less work for the data. But the old rubbish comes too, and on a large database, the upgrade window is long. The article calls this path A.

The second way is to build a clean, new database, and to carry over only what you choose. That's path B. You load it with MxLoader, with the integration framework, or through the programming interface. It suits a merger, or a new structure of organisations and sites, or a system with a lot of technical debt.

**CHALLENGER:** A clean start. That sounds much better.

**MARK:** It does sound lovely. Then you meet the work. You have to map everything, load it in the right order, and look after the keys. And the history is only partial, so the rest needs a home somewhere else. Its main risks are broken history, records with new keys, and users who don't accept the new system.

Path B can be right. But choose it because you need it, and not because it sounds tidy.

### The path that most people take

**MARK:** Most programmes take path A, with one important step before it. They archive the old data, they prove that the archive is complete, and only then do they remove it from the source. Then they upgrade.

The upgrade runs faster, it needs less storage, and there's less to compare at the end. And the history isn't lost. It's in the archive.

The path also decides how you prove the result. With path A, you mostly compare counts and checksums, table by table. With path B, you need a full account of every record, from the source to the target, with every exclusion explained.

## Part 3 (254 words, about 1.7 min)

### Write it in English first

**MARK:** Even on path A, you have choices to make. Closed work orders. Paid invoices. Assets that were scrapped long ago. Users who left. Which ones move?

Every one of those choices is a rule. So write every rule in the same way.

First, in words that a business person would use. For example, work orders that were closed or cancelled more than seven years ago stay out. That's only an example. Your number of years belongs to your organisation.

Then write the technical version. Then, which other records depend on it. Where the data goes instead. Who approved it, and when. And the evidence, which means the counts before and after.

Please don't start with the query and explain it later. If you do that, the only person who understands the rule is the one who wrote it. And he's on holiday in August.

### Don't trust the word on the screen

**MARK:** Here's a small trap with a big effect. Never use the visible status in a rule.

**CHALLENGER:** Why not? It's the word that everybody knows.

**MARK:** Everybody on that site, yes. But organisations invent their own words. One site has "completed". Another has "completed, waiting for paperwork". A third has something that only Brenda understands. And Brenda is invented, but you know her.

Behind each of those words, Maximo keeps an internal value. Use that one. Then your rule works in every organisation, and in every environment. And if the same word exists at several levels, for the site and for the whole system, take the most specific one for each record.

## Part 4 (197 words, about 1.3 min)

### Nobody travels alone

**MARK:** Now, let's take one closed work order, and leave it behind. Simple?

Look at who's holding its hand. It has tasks. It may have child work orders. It has planned labour and planned materials. It has the hours that people really worked, and the parts that they really used. It has a history of statuses, failure reports, photos, and long descriptions.

If you leave the parent and move the children, you create orphans. Records that point to something that isn't there any more.

So a rule for a parent is always a rule for the whole family. Purchase orders have families, too, with lines, receipts and earlier revisions. So do assets, locations and maintenance plans.

### The other direction

**CHALLENGER:** And the sign painter? He wasn't a child of anything.

**MARK:** Exactly. He's the other direction. He's something that others point to.

So the rule for reference data is generous. If any record that you're moving still refers to it, it moves too. Active or not. The trade, the item, the person, the supplier, the currency, the account in the ledger.

It costs you one line in a table. Leaving it out costs you a group of work orders, and usually an evening.

## Part 5 (199 words, about 1.3 min)

### One book for everything

**MARK:** All these rules need one home. The article calls it the scope ledger.

It's one register, with a row for each object and each rule. How many records are in the source? How many are in scope? How many did we leave out, because of which rule? And where did those go?

Let's use invented numbers. There are ninety thousand work orders. Fifty thousand are in scope. Forty thousand stay out, because of two rules, and they go to the archive. Fifty plus forty is ninety. Good.

At the end of the migration, somebody has to explain those numbers. If you kept the book from the beginning, you read them out. If you didn't, you guess, and you do it in front of people.

### The tiny change on Thursday

**MARK:** Save a new version of that book for every rehearsal. And if somebody changes a rule, it goes back to the owner for approval.

**CHALLENGER:** Even for a tiny change?

**MARK:** Especially for a tiny change. Nobody checks the tiny ones.

Rules that change late are the largest single source of differences in the final week. So freeze them before the last rehearsal. After that, the answer to "could we just" is very friendly, and it's no.

## Part 6 (296 words, about 2.0 min)

### Clean before you carry

**MARK:** Before the first rehearsal, look at the data itself. And look at a copy of production, never at a development copy. Development data is like the photo on a dating site. Production is the person who actually turns up.

There are six checks, and I'll put them into three groups.

First, is the structure healthy? Maximo has its own tool for that, called Integrity Checker. Run it in report mode. Then fix every error, or accept it formally. And look for the orphans that already exist, because some of them have been there for years.

Second, are the values clean? The same asset number on two sites, with two different meanings. Statuses that don't belong to anything. A space at the end of a key, or a mix of capitals and small letters. Those can behave differently on another database.

And third, what's stuck? Approvals that are waiting for a person who left. Messages in a queue that nobody opened. Start pages that belong to people you can't even remember.

### Names, not departments

**MARK:** Usually, at least four organisations are involved. You. IBM, or whoever hosts the system. An integrator. And the people who own the systems around it, like finance and HR.

With four organisations, everybody politely thinks that somebody else is looking after the invoices.

So give every object in the ledger one owner. A person, with a name. Give every integration one, too. Each of them signs for their own part. Nobody signs for the whole programme at once, because nobody can really know all of it.

And two more habits. Don't start a big clean-up of the reference data in the middle of the upgrade. And never delete anything because "it's in the backup". Archive it, prove that the archive is complete, and only then delete.

## Part 7 (156 words, about 1.0 min)

### One rule this week

**MARK:** Here's one small thing for this week. Write one rule. Only one.

Take closed work orders. Write one sentence that a business person could read aloud without stopping. Then add three lines. What depends on these records? Where do they go instead? And who can approve this?

Then take it to that person, and ask. You'll learn more from their face than from any query.

### Close

**MARK:** The article is on the SCAITECHS website, with the fields of a good rule, the families of records, and the ledger.

And our sign painter? He's back on the list of trades, still inactive, and he moved to the new system with everybody else. The work orders loaded. He doesn't know about it. He's busy with a boat.

**NARRATION:** Thanks for watching. The sign painter and the numbers were invented. Agree your own rules and retention periods with your data owners, and confirm the upgrade path with IBM for your exact version.
