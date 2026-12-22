# AWS Glue and Amazon S3 for Maximo Data: Loads That Do Not Lose Rows: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks" (written as spoken below); DB2 = "D B two"; S3 = "S three"; ETL = "E T L"; Oracle and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1510. Estimated runtime at 150 wpm: 10:04 plus a 20 s end card.

## Part 1 (83 words, about 0.6 min)

### Hook

**NARRATION:** A work order is created on Monday and completed on Friday. Your nightly job copies it on Monday, and then never looks at it again.

Every run is green. And in your reports, that job is never finished.

**ADA:** I'm Ada, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

You'll learn how to copy Maximo tables to Amazon S3 without losing late changes, how to lay out the storage, and how to keep the bill sensible.

## Part 2 (214 words, about 1.4 min)

### Three services

**ADA:** Three Amazon services do most of the work.

S3 stores files. Glue runs the jobs that move data, on servers you never have to manage, and it keeps a catalogue of your tables. Athena lets you ask questions of those files in SQL.

Glue moves, S3 keeps, Athena reads.

There are other ways to get data out of Maximo, so let's place them.

A Glue job reads your tables on a schedule. It works with DB2, Oracle and SQL SERVER. It doesn't see deleted rows.

The Database Migration Service reads the database log. It catches changes within minutes, deletions included. In return, it needs access to that log, and for DB2 it needs very strong rights. Show those to your security team before you promise anyone a date.

And then there's zero-ETL, which means Amazon runs the copy and you build no pipeline.

**CHALLENGER:** No pipeline to build? Then why are we still talking?

**ADA:** Because of where it lands. For databases you run yourself, and this was the position in December 2026, Amazon says it can only write to its Redshift warehouse. You won't get files in your own S3 bucket. And DB2 isn't on the list of sources.

So for this film, we take the nightly Glue job. It's a simple way to start.

## Part 3 (270 words, about 1.8 min)

### The bookmark trap

**ADA:** Glue has a feature called a job bookmark. It remembers what was processed, so the next run carries on from there. For files, it works well.

For a database table, it follows a key column. By default that's the primary key, if its values have no gaps. If they do have gaps, you name the key yourself.

Now think about what a primary key does. It grows when a row is created. It doesn't grow when a row is changed.

That's our Monday work order. It was new on Monday, so it was copied. On Friday it changed, but its key was the same old key. The bookmark had already gone past.

Amazon's page doesn't warn you about this. It follows from the way the bookmark compares keys.

The repair is to follow a different column. Maximo keeps a row stamp, a value that changes on every write. So a changed row gets a fresh, higher stamp.

Then keep your own watermark. That's simply the highest stamp you've read so far, saved in a small file. Anyone can open it and see how far the load has come.

### Thirty-eight jobs

**ADA:** How big is the damage from a bookmark on the key? Here's an invented example.

The reports show nine thousand, nine hundred and sixty-two completed work orders for a month. Maximo shows ten thousand.

Thirty-eight are missing. All of them were copied before they were completed.

It's such a small difference. Small enough for everybody to blame somebody else's filter. The team loaded the table again in full, moved to the row stamp, and now compares the counts by status every morning.

## Part 4 (340 words, about 2.3 min)

### The row that arrives late

**ADA:** So, follow the row stamp and we're safe? Almost. There's one more hole, and it's only seconds wide.

A database hands out the stamp when a row is written. But other people can't see that row until the transaction is committed, which means finished and made official.

Watch the clock.

Just before two in the morning, a long transaction writes a row with stamp five thousand and ten. It isn't finished yet, so nobody can see it.

Eight seconds later, a short transaction writes stamp five thousand and twenty, and commits at once.

At two o'clock, your job runs. The highest stamp it can see is five thousand and twenty. It reads up to there, and writes that down.

Twenty seconds later, the long transaction commits. Row five thousand and ten appears, behind your back.

Tomorrow you start after five thousand and twenty. That row is lost, and no error will ever mention it.

The cure is a margin. Go back a little, and read some rows again. With a margin of five hundred, you start after four thousand, five hundred and twenty, and you find it.

**CHALLENGER:** But then we load some rows twice.

**ADA:** Yes, and it does no harm. The next layer keeps only the latest version of each record.

How big should the margin be? Larger than the number of stamps your system hands out during its longest transaction. A big import can use a lot of them, so ask your database team.

And if your Oracle database runs on a cluster of servers, ask them one more thing. Do the stamps still follow the clock? They may not, when each server takes its own block of numbers.

### One safe run

**ADA:** That gives you one safe run, in five steps.

Read the last watermark. Fix the highest stamp in the source. Read everything in between, with the margin. Write it, and compare the count. And move the watermark last, only when all of that went well.

If the job fails halfway, the watermark hasn't moved. The next run simply tries again.

## Part 5 (154 words, about 1.0 min)

### Folders for the next person

**ADA:** Now, where does it all go?

Use three areas. Raw, for what arrived. Curated, for one clean version of each record. Published, for reports. Report users read the published area, and nothing else.

In raw, give each run its own folder. When a run fails, you delete one folder and touch nothing good.

For curated, use an open table format. Glue supports one called Apache Iceberg. It allows updates and deletions on top of files, which plain data files don't.

And one warning, because it can't be undone. S3 has a feature called Object Lock. In compliance mode, nobody can delete those files until the date you set. Not even the root account, the most powerful one you have.

For some archives, that's exactly right. For files with personal data that may have to be removed, it's a trap with your name on it. Agree the period with your records and legal teams first.

## Part 6 (283 words, about 1.9 min)

### The meter

**ADA:** Now for the bill. Glue charges for capacity over time. The unit is one data processing unit for one hour.

Prices differ by region, so here's an invented example at a round rate of fifty cents.

Twelve tables, loaded every night. Each job uses four units for six minutes. Over thirty nights, that's one hundred and forty-four unit-hours. Seventy-two dollars a month.

Then a colleague asks a very reasonable question. Could we have it every hour?

Let's say each run now takes only three minutes. Half as long. But there are twenty-four of them a day. The month comes to eight hundred and sixty-four dollars.

Twelve times the price. So ask, kindly, who'll be looking at the data at three in the morning.

Hourly loads have a second cost. They leave lots of small files behind, and small files make Athena slow. One table can go from four files a day to ninety-six. Join them together once a day.

### Four mistakes

**ADA:** Before you build, four mistakes to avoid.

Trusting the type of the row stamp. If it's stored as text, nine hundred and ninety-nine sorts after one thousand. The article has a query for each database that shows you the type. If you have to convert it, test the speed as well.

Forgetting deleted rows. A deleted row has no stamp, so compare all the keys once a week.

Expecting a DB2 driver in the box. In its list for Glue five point one, as it stood in December 2026, Amazon names drivers for Oracle and SQL SERVER, but none for DB2. You add that file yourself, and check its licence first.

And typing the password into a job setting. It belongs in Secrets Manager.

## Part 7 (166 words, about 1.1 min)

### Tomorrow morning

**ADA:** Tomorrow morning, do one comparison. Take last month. Count the completed work orders in Maximo, and count them in your copy.

If the numbers match, enjoy your coffee. If the copy is a little low, open the job and look at which column it follows.

If you haven't built anything yet, start with one table. Check the type of its row stamp, and ask how long your longest transaction runs.

The article has a Glue script to adapt. We checked its syntax and tested the logic that chooses which rows to read. We haven't run the job in an Amazon account, so give it a test environment first.

### Close

**ADA:** Follow the change, not the birth, of a record. Always step back a little before you read. And move the watermark last.

The script, the queries and the bucket layout are with the article on the Sky Tecks website.

**NARRATION:** Thanks for watching. The figures and the hourly rate were invented, so check the prices for your own region.
