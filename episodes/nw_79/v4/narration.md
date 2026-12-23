# ORACLE DDL to DB2 for Maximo: Sort First, Convert Less: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; DDL = "D D L"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1555. Estimated runtime at 150 wpm: 10:22 plus a 20 s end card.

## Part 1 (98 words, about 0.7 min)

### Hook

**NARRATION:** An invented team is about to convert a folder full of ORACLE scripts to DB2. Months of work, says the plan. Before they start, somebody pulls out a hundred scripts and asks a simple question about each one. Where did this come from?

Ninety-five of the hundred should never be converted at all.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

You'll see how to shrink that folder, how to convert the part that's left, and why a script that runs without an error has proved almost nothing.

## Part 2 (206 words, about 1.4 min)

### Who owns this script?

**MARK:** The scripts in that folder are called DDL. That's the part of SQL that creates things: tables, indexes, views and so on.

When Maximo moves from ORACLE to DB2, it's tempting to export all of it and go shopping for a converter. But Maximo keeps its own description of its tables, and it can create them on DB2 by itself.

So a table that you translate yourself can look perfect, and still differ from what Maximo expects. You've worked hard to build a problem.

That gives us three piles.

The first is product. Tables, indexes and sequences that belong to Maximo, its industry solutions and its add-ons. Maximo creates those. Leave the scripts alone.

The second is configured. Somebody made these in Database Configuration. They move as Maximo configuration, so you don't convert those either.

The third pile is unknown to Maximo. Triggers, views, code and tables that somebody made directly in ORACLE. That pile is yours. Nobody else will do it for you.

**CHALLENGER:** Doesn't IBM's upgrade change the database engine for us?

**MARK:** No. A change of engine isn't part of IBM's upgrade. It's a separate project, before it or after it. And moving the data is separate work again. Today is only about the scripts.

## Part 3 (242 words, about 1.6 min)

### One query, with four warnings

**MARK:** The article has a query that puts each table in a pile. It compares the ORACLE catalogue with the tables in which Maximo describes itself. It only reads. We ran it on a small ORACLE test database with invented tables, not on a real Maximo system, so try it on a copy first.

It sorts tables only. For indexes, views, triggers and code, the article has a second file.

The query does the sorting. You do the thinking, and there are four places to think.

One. A product table can hold custom columns. Those move as configuration too.

Two. The product label isn't proof. A table that somebody added with a script may not carry the custom mark, so it sits among the product tables and looks innocent.

Three, the opposite. Not every unknown table is custom. Maximo may not list some technical tables, or old backup copies.

For both of those, compare with a clean installation at the same level. It's the one system that nobody has changed.

And four. Count the scripts, and count the objects in the database, type by type. A script that's missing gives no error. It just isn't there, and you find out later.

### Back to the hundred

**MARK:** So, our invented sample. Eighty-eight product scripts. Seven configured. Five unknown to Maximo.

And of those five, the team retired two and converted three.

Three, out of a hundred. Then they sorted the rest of the folder, in a much better mood.

## Part 4 (283 words, about 1.9 min)

### Four fates for an unknown object

**MARK:** What do you do with an object in that third pile? Try the choices in this order.

Retire it. That's no work, now or later. The risk is a report that runs once a year and stops in December. So check the use, and keep the source.

Replace it with a Maximo function. That survives upgrades. But a Maximo function doesn't run for a program that writes directly to the table. Move that program to an interface.

Convert it. The users see the same behaviour, and you maintain it for ever.

Or move it out, to a reporting copy. Production stays clean, and the data is a little older. Agree how old it's allowed to be.

### The types that bite

**MARK:** For the tables that you do convert, the article has a list of rules. Four of them catch people.

Text length. DB2 counts bytes by default, not characters, and in the usual encoding most accented letters need two. A name that fitted in ORACLE may not fit any more.

Dates. An ORACLE date also holds the time. A DB2 date doesn't. Translate the word "date" as "date", and every time of day is gone. You need a timestamp.

Large numbers. ORACLE goes to thirty-eight digits, and DB2 stops at thirty-one.

And numbers with no size at all. ORACLE allows that. Before you choose a DB2 type, look at the data, and find the longest value and the most decimals.

**CHALLENGER:** Can't I just delete the storage settings from the old script and see if it runs?

**MARK:** You should remove them. They belong only to ORACLE. But if you see a rule marked "disable", stop and ask. Somebody switched it off, and the old data may be breaking it.

## Part 5 (246 words, about 1.6 min)

### Too easy to be true

**MARK:** Some objects convert so easily that nobody looks at them again.

Take a unique index. It stops two rows from having the same value. In ORACLE, many rows can have no value at all, and the index doesn't mind. In DB2, normally only one can.

So your script runs. The table is empty, and everything is green. Then the data arrives, and the second empty row is refused.

DB2 has an option that ignores empty keys. The article shows it. But there's one more trap behind it. ORACLE stores an empty text as no value. DB2 keeps it as a real value, an empty text. Two of those, and the index complains again. So load them as "no value".

The others are quicker to explain. A sequence, which hands out the next number, can restart too low. Set it after the last load. A view can treat empty text and dates in another way, so compare rows and totals. And a trigger written for ORACLE rarely runs unchanged. Rewrite it, and test each event.

**CHALLENGER:** DB2 has an ORACLE compatibility setting. Why not switch it on and save ourselves the trouble?

**MARK:** Because it changes how the database treats numbers, text and dates, and part of it is fixed when the database is created. IBM has published a fault in which one Maximo screen failed with this setting on. So ask IBM first whether your Maximo database may use it. It's not a switch for a Friday afternoon.

## Part 6 (278 words, about 1.9 min)

### Choosing a tool

**MARK:** Now you can choose a tool, for a much smaller pile.

IBM DB2 Bridge is the current one from IBM. Its converter works with fixed rules on a script that you paste in. It can leave out what has no match in DB2, so read every statement that it marks for review.

IBM's older Database Conversion Workbench costs nothing and works on files. The latest release that we found is from 2020, so ask about support before you plan with it.

Your own script runs offline, and you have to test it. By hand gives full control, until people get tired. Keep that for the difficult few.

And an AI assistant is fast. It drafts, and it explains old code that nobody remembers. But your private code may leave the project, so use only a tool that's approved. And never let the tool that wrote the code be the only one that checks it.

Ask about the rules for tools early, and get the approval in writing.

### Prove it

**MARK:** Whichever you choose, a tool can only prove that DB2 accepts a statement. It can't prove that the result means the same.

So, five steps. Count what goes in and what comes out. Create everything on an empty DB2 database. Compare the columns, the lengths and the keys. Load a real sample. And have the owner sign.

The load finds the most errors, if the sample is nasty enough.

**CHALLENGER:** We normally test with the first thousand rows.

**MARK:** They're usually polite, and they prove very little. Choose the awkward ones. The longest texts. Names with accents. Empty fields. The largest numbers. Dates with a time.

If those get through, you've learned something.

## Part 7 (202 words, about 1.3 min)

### Warning signs

**MARK:** Listen to how progress is reported. "All the statements ran" is not the same sentence as "the results match".

Watch for new objects that appear after the sorting, and never get a pile. And notice if nobody has written down what the old code does. You can't test a rule that nobody can describe.

Any one of these is a reason to stop and sort again. It costs days now, and weeks later.

### Tomorrow morning

**MARK:** Tomorrow morning, don't look for a converter. Run the sorting query on a copy, and write down three numbers. Product. Configured. Unknown.

Then take the unknown list to the people who might use those objects, and ask who still does.

Only after that does it make sense to choose a tool, or to promise anybody a date.

### Close

**MARK:** The sorting query, the table of type rules and the examples are in the article on the SCAITECHS website.

Out of a hundred scripts, our invented team converted three. The best line of code in a migration is often the one you didn't have to translate.

**NARRATION:** Thanks for watching. The team and its numbers were invented. Test on an empty DB2 database of your own release, and keep the ORACLE source unchanged.
