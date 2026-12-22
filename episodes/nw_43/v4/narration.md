# Industry Solutions in Maximo Application Suite 9: What Changes and How to Assess Yours: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1411. Estimated runtime at 150 wpm: 9:24 plus a 20 s end card.

## Part 1 (99 words, about 0.7 min)

### Hook

**NARRATION:** Many upgrade plans have a comfortable line near the top. "Remove the old industry solution first."

In May twenty twenty-five, IBM answered a customer's idea about removing add-ons. It said it has no plans to provide an uninstall function in the suite.

So that line may need another look.

**MEI:** I'm Mei, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

You'll see what changes for industry solutions in version nine, how to find out whether anybody really uses yours, and how to give each one a score before you fix a date.

## Part 2 (327 words, about 2.2 min)

### Why one add-on can hold everything

**MEI:** An industry solution adds tables, screens and rules for one sector. Oil and gas, for example, or nuclear power. An add-on does something many sectors need, such as maps or calibration.

In Maximo seven point six, they live in the same database as the core product. And the database update treats them all together.

So you can't upgrade Maximo now and the solution later. The slowest answer sets the date for everybody.

### Five changes

**MEI:** In version nine of Maximo Application Suite, five things change.

First, deployment. There's no separate installer any more. You name the components you want in the configuration of Maximo Manage, and activation builds them in and updates the database.

Second, Java. Manage nine point two runs on Java 25. IBM asks customers to upgrade every solution and add-on as part of that move. If you wrote your own classes on top of a solution, you rebuild those too.

Third, the licence. People who use industry solutions normally need a Premium user. In IBM's licensing document for nine point one, each authorised Premium user reserves five AppPoints, the units the suite is licensed in.

Fourth, the rhythm. A solution now moves with the suite, so it's updated often.

And fifth, the names. Products get renamed, moved and withdrawn. The name on your old contract may not exist any more.

**CHALLENGER:** So where do I check whether mine still exists?

**MEI:** IBM keeps a public page with the list of solutions. And a readme for Manage nine point two, last changed in June twenty twenty-six, names ten products with a nine point two line. Aviation, Nuclear Power, Oil and Gas and Transportation are among them.

If yours isn't there, that's a question for IBM. It isn't proof that it's gone.

Be careful with the starting point, too. IBM's guide gives source levels for Maximo itself. For the solutions, we found no public table with the oldest version you can start from. So ask, and get the answer in writing.

## Part 3 (155 words, about 1.0 min)

### Is anybody in there?

**MEI:** Now the interesting part. Many systems hold a solution that somebody installed ten years ago, and nobody opens.

Three queries help you find out. They're in the article, and they only read.

The first asks which products left a version mark in the database. The second counts how many people can open each add-on application. The third lists the add-on tables.

But look at the word "can". Access isn't use. You might have the key to thirty rooms and only ever walk into two.

So go one step further. For each table, count the rows, and find the date of the newest one. An empty table, or one with nothing new for three years, starts a very useful conversation.

Before you call it unused, though, search your scripts, reports and interfaces for its names. An add-on can also add columns to core tables, and one of your scripts may be reading them quietly every night.

## Part 4 (227 words, about 1.5 min)

### Six questions

**MEI:** Now give each solution a score. Six questions, from zero to three.

How many people depend on it? What did we build on top? How much history does it hold? Who sends or reads its data? Which reports come from it? And what is still open with IBM?

Zero means none, or confirmed. Three means heavy. And three also means "we don't know". An open question gets the full three, because the unknown is the risk.

### Three solutions

**MEI:** Here's an invented example, with three solutions.

Solution A has many users, custom code, lots of data and a few interfaces. It scores thirteen out of eighteen. That's high. It gets its own workstream.

Solution B is used a little, with no custom code and no interfaces. It scores four. It fits inside the main tests.

Solution C has no real users. It scores two. That's a candidate for sleeping quietly in a corner.

Together they have nineteen points, and thirteen belong to A. So about two thirds of the attention should go there as well. One named lead for A, and no separate weekly meeting for B. I hope B's team can cope with the disappointment.

**CHALLENGER:** Is thirteen an official limit?

**MEI:** No. The scoring is our own planning aid, not an IBM rule. The value is in the conversation, and in the threes that turn out to mean "nobody asked".

## Part 5 (240 words, about 1.6 min)

### Three routes

**MEI:** After the score, each solution takes one of three routes.

Keep it. People use it, and IBM supports it on your target. The data and the habits stay, and it needs its own test cycle.

Replace it. The core product, or another component, now does the job. Then you'll have fewer parts to update, but the data has to be mapped, and you check it function by function.

Or leave it dormant. It's installed, nobody uses it, so you take the access away and test only that it does no harm.

Dormant doesn't mean forgotten. It still needs a version that's supported on your target, because it's still in the database.

**CHALLENGER:** Why not just leave it out of the component list?

**MEI:** Because core records can still point to its Java classes. Take the name off the list, and something quite ordinary can stop working.

On seven point six, experienced administrators say that solutions generally can't be uninstalled. Some have done it by hand, by reading the install scripts and reversing them. They describe it as slow work, and we found no public IBM procedure for it.

So if a solution has no version for your target, ask IBM for a written route before you promise anybody a date.

And the same caution applies in the other direction. Activating a solution adds tables and columns. Treat that as a one-way step, and try it on a copy that you can delete.

## Part 6 (171 words, about 1.1 min)

### What the score can save

**MEI:** Let's look at one more solution, also invented, because this happens so easily.

A team planned eight weeks to upgrade a solution that four hundred people could open. Four hundred! It had to be important.

Then somebody looked at the tables. The newest record was four years old. The access came from one general security group.

So the team removed the access, kept the solution at a supported version, and cut its tests to one week. The other seven went to a solution that people really needed.

### Mistakes

**MEI:** Now, three ways to spoil it.

The first is counting access and calling it use. You've just seen what that costs.

The second is accepting an answer from a sales meeting. Write down the source and the date, or count it as unknown. That's a three.

The third is letting your environments drift apart. Development, test and production must ask for the same components. Otherwise your test proves something about a system you don't have. Keep the component list in version control, like code.

## Part 7 (192 words, about 1.3 min)

### Tomorrow morning

**MEI:** Tomorrow morning, start with IBM's list of solutions, and write down which ones you have.

Then run the three queries on a copy, and find the newest record in each solution's tables. You'll probably have at least one surprise before lunch.

Next, write to IBM. The article has ten questions. If you only send three, send these.

Which version is supported on our target release? From which seven point six version can it start? And can it run together with our other solutions? For that last one, IBM also names a Manage Application Compatibility Report, which checks a combination.

Then score each solution, and let the scores decide who gets the time.

### Close

**MEI:** The assessment workbook is free, in the article on the SCAITECHS website. It adds up the scores, and it has a place for every answer from IBM, with its source and its date.

You can't always take an old solution out of the house. But you can find out which rooms people live in, before you pay to redecorate all of them.

**NARRATION:** Thanks for watching. The examples were invented, and versions change, so check IBM's pages for your own release.
