# ETL or ELT for a One-Time Migration: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; ETL = "E T L"; ELT = "E L T"; SSIS = "S S I S"; GDPR = "G D P R". Read at about 150 words a minute.

Spoken words: 1508. Estimated runtime at 150 wpm: 10:03 plus a 20 s end card.

## Part 1 (93 words, about 0.6 min)

### Hook

**NARRATION:** The load tool reports success, but two hundred and twelve assets are missing. The team loaded ten thousand. The target holds nine thousand, seven hundred and eighty-eight. And nobody noticed.

**MEI:** I'm Mei, an AI-generated presenter.

That team is invented, and we'll come back to its missing assets.

A migration runs for real only once. But before that, you must be able to repeat it many times. You'll learn where to transform the data, how to make each rehearsal comparable, and how to give every rejected record a reason, an owner and an end.

## Part 2 (179 words, about 1.2 min)

### Transform in the middle

**MEI:** So, ETL or ELT? For a move into a business application, use neither pure form.

Copy the source data, unchanged, into a staging database. That's a separate working area between the source and the target. Transform and check the data there, with SQL. Then load only the finished rows, through the way in that the supplier of the target supports.

You keep the raw data for proof and for reruns. And the live application never sees an unfinished row.

Microsoft describes nearly the same design for large moves into Dataverse, its business data platform. But the idea doesn't depend on the product.

### Why it isn't a small daily load

**MEI:** Why not simply treat it like a daily load? Because the rules of a daily load are fairly stable. In a migration, they change after each rehearsal. The owners correct mapping tables, and they add exceptions.

If the raw rows are in staging, you just run the rules again. You don't need a new extract, and you don't disturb the source system.

And a bad row can't wait until tomorrow. Somebody must decide about it before go-live.

## Part 3 (144 words, about 1.0 min)

### Three places

**MEI:** There are three places where the work can run.

The first is the ETL tool. That fits small moves with simple rules. It also fits fields that mustn't be stored in staging. But a rerun may need a new extract, and rules can hide inside the tool.

The second is staging. That fits moves with many rules and several rehearsals. The price is one more copy of the data to protect.

The third is the target. That fits when the target is itself a warehouse or a lakehouse. Then a separate schema can be your staging area.

**CHALLENGER:** Why not write straight into the tables of the new application? It would save time.

**MEI:** Please don't, if it's a packaged application. You may skip its checks, its numbering and its history. And you may lose support. Ask the supplier, in writing, which way in is allowed.

## Part 4 (206 words, about 1.4 min)

### Make every rehearsal comparable

**MEI:** Next, the rehearsals. A rehearsal teaches you something only if you know what changed since the last one. Four rules help.

First, freeze the extract. Store its counts and sums at that moment, together with the date.

Second, number the extract and the run. Then run four can use extract two again, with new rules, and nobody mixes them up.

Third, version the rules. That means the scripts, and the mapping tables too. An owner can change a result there without touching any code.

Fourth, start from the same point. Restore the test target to the same clean state each time.

The real move needs one more rule. Users must stop changing the source before the final extract. If that pause is too long, plan a second, smaller load for the late changes. And rehearse that as well.

### How many rehearsals?

**MEI:** Microsoft's guide for moves to its business software, Dynamics 365 Business Central, asks for at least two dry runs. The first finds technical problems and measures the time. The second confirms the repairs with key users.

Treat two as the minimum. If the last run still brought a surprise, plan one more. The article shows an example plan with three rehearsals in ten weeks, for a small move.

## Part 5 (206 words, about 1.4 min)

### One fate for every record

**MEI:** Now for the most important idea. At the end of a run, each source row has exactly one of three fates.

Loaded means that it's in the target, and you found it there. Excluded means that a rule, agreed with the owner, leaves it out. And rejected means that it should move, but it failed a check.

Take the rows you read, and subtract those three. The result must be zero.

**CHALLENGER:** The load tool already says "success". Isn't that enough?

**MEI:** No. Set "loaded" only after a look into the target, not from the message of the tool.

The article has two queries for SQL SERVER. They only read, the tables in them are invented, and we didn't run either of them.

The first can show several reasons at once. It checks for an empty asset number, a date that can't be read, and a cost that isn't a number. So the owner sees these problems together, not one in each rehearsal.

It also tests for empty fields first. Without that, "missing" and "wrong" would look the same.

The second query compares the count at the extract with the fates. It shows rows with no fate, and rows with more than one. Both numbers must be zero.

## Part 6 (233 words, about 1.6 min)

### Close the rejects

**MEI:** A list of rejects without owners only grows. So sort it by reason, not by row. One wrong mapping can explain hundreds of rows.

Give each reason one owner. The owner decides: correct the source, change the rule, or exclude the rows. Then run again from the raw rows. If the source was corrected, take a fresh extract first, with a new number.

What you shouldn't do is edit rows by hand in staging.

And watch the default values. When a value has no match, a blank or a placeholder lets the load go on. That can be sensible. But count those rows separately. Otherwise the report says "loaded", and the owner finds the empty field in the first week.

### Know your tool

**MEI:** Tools treat bad rows very differently. This is what the article says on the twenty-sixth of December 2026, so check your own version. SSIS stops by default, but it can send bad rows to a separate output. It can also ignore the error, and then the failed value becomes empty. Avoid that in a migration.

The copy step in Azure Data Factory can skip bad rows, if you switch that on. It doesn't cover every possible error. Logging is a second setting, so turn on both. Without the log, you get only the number of skipped rows, not the rows themselves.

The article has a table that includes ORACLE and Fabric Warehouse too.

## Part 7 (179 words, about 1.2 min)

### The missing assets

**MEI:** And that brings us back to the two hundred and twelve assets. The copy step had skipped the rows with a bad date, and nobody had switched on the log. "Success" meant only that the step had ended.

So the team loads all columns as text into staging, and lists the reasons there. The next run shows two hundred and twelve rejects, with one cause. The owner corrects a single date rule.

That's why raw columns should be text. Then a bad date is a finding, not a crash.

### What it costs

**MEI:** This method isn't free. You have one more database with real data. It needs a server, backups and a licence that fits its use. There's more design in the first weeks, and the team must know SQL.

The load into the target can still be slow, too. Staging doesn't speed up the supplier's way in. So time each step in the full-size rehearsal, and work on the slowest one first. The total must fit the cutover window. And before the real move, write down the way back, and test it.

## Part 8 (148 words, about 1.0 min)

### AI prepares, people decide

**MEI:** AI is useful here. It can draft a first mapping from two lists of columns, or group hundreds of error messages.

But it may also invent a match between two codes that only look alike. So mark each suggestion as "proposed", until its owner has approved it. And don't paste real records into an open tool.

### Plan the end

**MEI:** Staging holds a copy of real data, and rejected rows can contain personal data. In the UK, Article Five of the UK GDPR says that such data shouldn't be kept in identifiable form for longer than its purpose needs. There are exceptions, such as archiving in the public interest.

So before you delete anything, talk to your data protection lead, and agree what happens at the end. What is deleted, what is archived as evidence, when, and by whom? Do that on the first day of the project, not on the last.

## Part 9 (120 words, about 0.8 min)

### What to do tomorrow

**MEI:** What can you do tomorrow? Ask the supplier of the target, in writing, which way in is allowed. Then take one object, such as your assets. Use masked data where you can. Load it as text into staging, on a test system, and give every row a fate. Then count the rows without a fate. That number must be zero.

### Close

**MEI:** So don't trust the word "success". Trust the count.

The article on the SCAITECHS website has both queries, the example plan, the table of tools, and a checklist to finish before the real move.

**NARRATION:** Thanks for watching. The team, its assets and the example plan were invented. This is general information, not legal advice. Test every step outside production first.
