# Load a Daily File Into PostgreSQL Without Losing a Row: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; SQL = "sequel"; PostgreSQL = "Postgres Q L"; psql = "P S Q L"; CSV = "C S V"; ETL = "E T L". Read at about 150 words a minute.

Spoken words: 1452. Estimated runtime at 150 wpm: 9:41 plus a 20 s end card.

## Part 1 (84 words, about 0.6 min)

### Hook

**NARRATION:** A file with seven rows arrives. One number has a comma where the database wants a point. How many rows are loaded?

None. Not six. None at all.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, and the sources are in the article. We ran the script on PostgreSQL sixteen, in December 2026, with invented files.

You'll learn how to load a daily file so that good rows go in, bad rows are kept with a reason, and the counts must add up.

## Part 2 (264 words, about 1.8 min)

### Strict, and not very helpful

**MARK:** PostgreSQL has a command called COPY. It loads a file into a table. It's fast, and it's strict. If one value doesn't fit its column, nothing is loaded.

That's honest. But it isn't practical. Our small file has four different problems. A decimal comma. An empty site. A closing date of the thirty-first of November, which doesn't exist. And one job number that appears twice.

COPY shows you only the first. You repair it, start again, and meet the next one. It's like a car mechanic who phones you four times.

### Let everything in, then check

**MARK:** So put a waiting room in front. It's called a staging table, and all its columns are text. A strange value can't stop the load, because text accepts everything.

Then the checks run, in SQL. Every row gets its reasons, or no reason at all.

Good rows go to the final table, the one your reports read. Bad rows go to a reject table, with the reason beside them. And a load log keeps the counts.

That's four tables, and each has one clear job. Now you see all the problems in one go, and the good rows don't have to wait for the bad ones.

Each row also gets a number as it comes in. When somebody asks about a rejected row, you can find it in the file again.

All of this happens in one transaction. That's a group of steps that succeeds or fails as one. If any step fails, the final table keeps the data of yesterday. Old data is a nuisance. Half of today's data is a trap.

## Part 3 (267 words, about 1.8 min)

### Small decisions that matter

**MARK:** The script is in the article, so I won't read it to you. But a few small decisions inside are worth your time.

The header is checked. If the sender swaps two columns, the load stops. There's a simpler option that skips the first line without reading it. Then hours could quietly land in the wrong place, and nobody would hear a thing.

The same file can't load twice. The script takes a fingerprint of the content, and the log accepts each fingerprint only once.

A date must have one shape, and it must exist. PostgreSQL can tell you if it's able to read a value. But alone, that test is too friendly. It accepts the word "now" as a date. With common date settings, it also accepts oh two, eleven, 2026. For some readers, that's the second of November. For others, it's the eleventh of February.

So the script checks the pattern first, and then asks if the day is real.

**CHALLENGER:** One job appears twice, with different hours. Why not just keep the last one?

**MARK:** Because the script can't know that the last one is right. It rejects both, and a person looks. If your file has a time of change, you can agree a rule and keep the latest. But agree it. Don't let the order of the rows decide.

Job numbers have a rule of their own: no zero in front. Otherwise two numbers could look different as text, and turn into the same job later.

And one more. A row that hasn't changed isn't written again. So PostgreSQL doesn't make a new copy of it for nothing.

## Part 4 (259 words, about 1.7 min)

### The sum that must work

**MARK:** Now the part I like best, because it's so simple.

Count the rows in the file first, without the header, and outside the database. That number must equal rejected, plus new, plus changed, plus the same.

Our first file had seven rows. Five were rejected, and two were new. Five plus two is seven.

The next day, a second file brought four rows. Two were new, one had changed, and one was the same. Two, plus one, plus one, is four.

If that sum is ever wrong, the load stops, and nothing is written. You don't need a clever tool for that. You need an addition, and one number that doesn't come from the database. If the database counts both sides, the sum can look right even when a row never arrived.

### Five of seven isn't a success

**MARK:** Of course, two rows out of seven isn't something to celebrate. We built that file to fail. But real files have bad days too.

So agree a limit with the person who owns the data. For example, if more than two per cent of the rows are rejected, the load stops, and a person looks. The right number depends on what the report is for.

This has a price. When the load is cancelled, the notes about the bad rows disappear as well. They were part of the same transaction. So write the failure somewhere outside, such as the log of your scheduler. And in a test, take the limit out, so you can read all the reasons.

And think about an empty file. A file with only a header passes every check. It has no bad rows! If your file should never be empty, stop when the count is zero.

## Part 5 (250 words, about 1.7 min)

### The green light that lied

**MARK:** Here's the trap I'd worry about most.

The script runs with the command line tool of PostgreSQL. By default, that tool continues after an error. There's a switch that tells it to stop, and you must never leave it out.

We tested without it, using a broken file. The database did the right thing and rolled everything back. But the tool still finished with the code that means success.

Your scheduler would show a green light. For a load that never happened.

### The job that never closed

**MARK:** And a careful load still needs a reader. Here's an invented example.

A dashboard showed one job as open for a whole week. It was closed on the first day. Its row was rejected every night, because of that decimal comma. The final table kept the old version. And nobody read the reject table.

Now the daily report shows the number of rejected rows, right beside the date of the last load. And each reason has an owner. A reject table without a reader is just a polite way to lose data.

### Missing doesn't mean deleted

**CHALLENGER:** If a job isn't in today's file, should the load delete it?

**MARK:** This script never deletes. The job may really be gone. Or the export was cut short. Or the file holds only the changes.

If you get a complete list every day, ask the sender to confirm that in writing. Then mark the missing rows as "not in the last file", and keep them. You can reverse a mark. A delete is harder to repair.

## Part 6 (199 words, about 1.3 min)

### Newer options, and house rules

**MARK:** Do you always need all this? No. For a file you trust, the plain COPY command is one line, and that's fine.

Newer versions can skip bad rows inside COPY itself. Version seventeen added that, and version eighteen added a limit. We didn't test them here. They're helpful for a quick look at a file. But they don't store the bad row with a reason, and they don't know your own rules, like the empty site. For a daily load, the staging table does more.

Then a few house rules. Rejected rows can hold personal data. So decide how long you keep them, and who may read them.

Give each load its own folder, so two loads don't fight over the same file name.

If the load runs under its own login, that login should own the staging table. In our test, a login with fewer rights couldn't reset the row numbers, and it got an error.

And after a large load, refresh the statistics, so that queries choose a good plan.

An AI assistant can draft the checks. Give it invented rows, not real ones. A person decides what counts as a fault, and which limit is acceptable.

## Part 7 (129 words, about 0.9 min)

### Tomorrow morning

**MARK:** Tomorrow morning, take the file that fails most often. You know the one. Load it into a table with text columns only, in a test database.

Write one check for each fault you already know. Then count the rows in the file itself, add the counts from the database, and see if the sum works. When it does, run the same file a second time, on purpose. The second run should be refused.

### Close

**MARK:** A good load isn't one that never complains. It's one that tells you exactly what it did with every row.

The full script and the checklist are with the article on the SCAITECHS website.

**NARRATION:** Thanks for watching. The files and the example were invented. The script needs version sixteen or later, so test it on your own release, with your own faults, before you trust it.
