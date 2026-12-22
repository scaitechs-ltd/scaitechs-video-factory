# Ways to Keep Old Maximo Data Accessible: An Open Comparison: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; SQL SERVER = "sequel server"; IT = "I T"; DuckDB is written "Duck D B" in the text; listen to Parquet (par-kay). Read at about 150 words a minute.

Spoken words: 1439. Estimated runtime at 150 wpm: 9:36 plus a 20 s end card.

## Part 1 (93 words, about 0.6 min)

### Hook

**NARRATION:** An archive has the strangest job in your whole IT estate. Nothing new arrives. Most days, nobody asks it anything. Then an auditor needs five years of history by Friday.

So the best tool is rarely the fastest one. It's the one that costs little while it waits.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

You'll get five homes for old Maximo data, what each one costs when nobody uses it, and one early decision that lets you change your mind later.

## Part 2 (230 words, about 1.5 min)

### Four questions first

**MARK:** Before any product name, ask four questions.

How often do people ask? Every day, or a few times a year?

Who asks? People who write SQL, or people who need a report with a button on it?

How big is it? A few gigabytes, or many terabytes?

And what do you already run? A cloud data platform, or only a database?

Write the answers down. They'll often remove an option or two before a salesperson has opened a laptop.

### Keep the files apart from the engine

**MARK:** Now the decision that matters most. Keep the data and the tool that reads it apart.

There's an open file format called Apache Parquet. It stores a table by column, with the names and the data types inside the file, and it compresses well.

Many engines can read it. Duck D B, Microsoft Fabric, BigQuery, Spark and Python, for a start.

If your master copy is a set of Parquet files, the engine is a choice you can change. If your master copy lives inside one product, you depend on that product for as long as you must keep the data.

Think of it as three layers. Files at the bottom, with a list of checksums. A checksum is a code calculated from the content, so any change shows.

In the middle, views that turn Maximo codes into words. And on top, the engine. That's the part you can throw away.

## Part 3 (447 words, about 3.0 min)

### Five homes

**MARK:** Here are the five.

First, a copy of the database. It's the quickest route, because old queries and reports work without a change. But you keep the server, the patches, the backups and possibly the licence.

Second, a serverless cloud database. Azure SQL Database, for example, can pause itself when nobody is connected, and then it bills only the storage.

The first connection wakes it up, so that attempt can be slow, or can fail. Like most of us on a Monday. Microsoft advises programs to try again.

And if your old database is DB2 or Oracle, you must convert it first. That's a small migration of its own.

Third, Duck D B on Parquet files. Duck D B is a free, open-source database engine. It needs no server, and it queries the files directly with SQL. While it waits, you pay for file storage and nothing else.

It suits a small archive with a few skilled users. When people open the files directly, access control is simply the permission on the folder.

**CHALLENGER:** Free, no server, almost no cost. So why would anybody choose something else?

**MARK:** Because most people don't write SQL. If many people need reports, you need a reporting tool in front, or a different option.

And there's personal data. Version two of Duck D B, from October 2026, has a server mode where people connect with a token. The article found no description of access by role in its announcement. So check that before you use it for names and phone numbers.

### Two platforms

**MARK:** Fourth, Microsoft Fabric. It's a natural choice if you already pay for it, because Power BI can report on the same tables.

But storage and computing power are billed separately. Pause the capacity to save money, and its content can become unavailable, while the storage is still billed.

Microsoft describes one way round it: a shortcut from a workspace on another capacity that's still active. An archive alone rarely justifies a capacity. It can share one.

Fifth, BigQuery, from Google. No server to manage. With on-demand pricing, you pay for the data that a query reads, and in December 2026 the first tebibyte each month is free. A tebibyte is a little more than a terabyte.

A table that nobody changes for ninety days in a row moves to a storage price of about half, without any action. Asking questions doesn't restart the clock. Changing the data does.

An archive never changes, so it fits well. The trap is the lazy query that reads every column of a huge table. Split the tables by year, ask only for the columns you need, and set a limit on what one query may read.

## Part 4 (213 words, about 1.4 min)

### Four questions a month

**MARK:** Let's put money on it. This team is invented, and so are its figures.

It keeps a database copy of its old Maximo for nine hundred a month. Six hundred for the server, three hundred for patching and backups.

It gets four questions a month.

So each question costs two hundred and twenty-five, before anybody has started to look for the answer. The server spends almost its whole life waiting.

The team exports everything to Parquet. Storage and checks now cost sixty a month. That's fifteen for each question.

The saving is eight hundred and forty a month. The export itself costs five thousand and forty, so it pays for itself in six months.

Your numbers will be different. The method is the point: divide the monthly cost by the number of questions, and show somebody the answer.

### Which one first?

**MARK:** Three situations cover a lot of teams.

Few questions and a small team? Start with Duck D B on Parquet.

A data platform already in use? Put the files there, in Fabric or BigQuery, and build the retention rules yourself.

Many users, old reports and a date that's very near? Take the database copy first, then export to Parquet. But give that copy an end date, in writing. Temporary servers have a remarkable life expectancy.

## Part 5 (265 words, about 1.8 min)

### The mistakes

**MARK:** First mistake: exporting the data without its meaning.

A status in Maximo is a code. The table that explains it is called a domain. Without that table, a status called "signed" is only a word that somebody once added. So export the domains and the data dictionary with the data.

Second mistake: joining that table without care. A domain can have different values for each site, so one status can match two rows, and your work order appears twice.

Nobody notices, until the history has more work orders than Maximo ever did. The fix is to take the most specific row, and to compare the row count of the view with the table, every time.

Third mistake: keeping the Duck D B file as your master copy. Newer versions read older files, but a file in the new two point zero storage format can't be opened by an earlier version. Keep Parquet as the master.

**CHALLENGER:** How much smaller do the files really get?

**MARK:** In the article's own test, in December 2026, one million work orders took ninety-eight megabytes as plain text, eighteen as a Duck D B file, and eight as compressed Parquet.

But that data was invented, and invented descriptions repeat a lot. Real people are far more creative with their spelling. So test one of your own tables before you estimate anything.

And one question for IBM. Its published terms say that a technical mechanism that reads or changes data outside the product's own screens needs a Maximo entitlement. Whether that applies to an archive after retirement depends on your agreement. So ask.

## Part 6 (191 words, about 1.3 min)

### Tomorrow morning

**MARK:** So what can you do tomorrow morning?

Run the small script that comes with the article. It needs Python and the free Duck D B package. It builds a complete little archive on your laptop, with invented data. It doesn't connect to any Maximo system, and it writes only in a new folder.

Watch the last step. It compares the row counts and the cost totals. That's the proof you'll want on the real day, before anybody deletes the source.

Then answer the four questions for your own data. How often, who, how big, and what do you already run?

And put one date in the calendar, every year. Open the archive, check the checksums, and answer a real question with it. An archive that nobody has opened isn't an archive. It's a hope with a storage bill.

### Close

**MARK:** If you keep one thing, keep this. Choose the file format for the next ten years, and the engine for now.

The article on the SCAITECHS website has the comparison, the script and every source.

**NARRATION:** Thanks for watching. Prices change, so take them from the vendor's own page on the day you decide.
