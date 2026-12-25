# PostgreSQL, SQLite or DuckDB: Choose a Side Database by How It Is Used: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; SQL = "sequel"; PostgreSQL = "Postgres Q L"; SQLite = "S Q Lite"; DuckDB = "Duck D B"; CSV = "C S V"; ORACLE read as a word ("Oracle"); DB2 = "D B two". Read at about 150 words a minute.

Spoken words: 1469. Estimated runtime at 150 wpm: 9:48 plus a 20 s end card.

## Part 1 (95 words, about 0.6 min)

### Hook

**NARRATION:** Three free databases. In each one, a program is busy writing. Then a second program knocks on the door, and only wants to read.

The first one lets it in. The second one lets it in. The third one says no.

**ADA:** I'm Ada, an AI-generated presenter.

This is general information, with the sources in the article. We ran the tests in December 2026, on one Linux computer, with invented data.

You'll learn how PostgreSQL, SQLite and DuckDB really differ, which four questions choose between them, and which signs tell you that it's time to move.

## Part 2 (250 words, about 1.7 min)

### It starts small

**ADA:** Many teams keep some data beside their main system. A list of corrections. A history of extracts. It often starts as a spreadsheet. Then somebody asks for a real database, without a licence fee.

Three names come up most, and all three speak SQL. The debate is usually about speed. That's rarely the right question.

The better one is this. Who writes to it, from where, and who will look after it?

### Two files and a server

**ADA:** SQLite and DuckDB normally run inside your program. The database is a file. There's nothing to start.

PostgreSQL is a server. It's a program that runs all day, and other computers connect to it.

They also store data in different ways. SQLite and PostgreSQL keep a row together. That suits a question like, "Show me one job." DuckDB keeps each column together. That suits a question like, "Add up the hours of all jobs, by site."

### Four questions

**ADA:** So ask four questions, in this order.

Do several people write at once? Must some people see less than others? If either answer is yes, choose PostgreSQL. As plain files, the other two have no user accounts. Whoever can open the file can normally read all of it.

Is the work mostly adding up many rows, by one person, from large files? Choose DuckDB. If it's one program that needs a small store, choose SQLite.

And who does the backup and the updates? If the honest answer is nobody, don't install a server. Use a file, or pay for a managed service.

## Part 3 (253 words, about 1.7 min)

### When two programs write

**ADA:** Now back to that door. In our test, one program had the database open for writing. A second one tried to join.

With PostgreSQL, the second program could read, and it could also write another row.

With SQLite, it could read. But when it tried to write, the answer was, "Database is locked." SQLite can wait a moment and try again. So short writes from a few programs are often fine. Long ones aren't. And in its default mode, a reader may also have to wait, for the moment when a write is completed.

With DuckDB, even the reader was refused. It locks the file for the whole time that a program has it open for writing.

**CHALLENGER:** Then who would ever use DuckDB?

**ADA:** Many people, and happily. If every program opens the file as read-only, they can share it. So you write at night, close the file, and let everybody read during the day.

DuckDB two can also work as a server. We didn't test that. It removes this limit, but it's one more server that somebody must secure and look after.

### Not on the shared drive

**ADA:** One warning is worth repeating to your colleagues. Don't put a file database on a shared network folder for several users.

The SQLite project advises against it in most cases. File locks on network drives aren't always reliable, and the file can be damaged. DuckDB asks for extra caution too.

Keep the file on the computer that runs the program. If people on several computers must write, you need a server.

## Part 4 (275 words, about 1.8 min)

### How strict is it?

**ADA:** A database is only useful if you can trust what's in it. So we tried something silly. We took a column for numbers, and stored the words "about two".

PostgreSQL refused. DuckDB refused.

SQLite stored it. By default, the type of a column there is a wish, not a rule. It also accepted the thirty-first of November, a day that has never happened.

You can ask SQLite to be stricter. You add one word, strict, when you create the table. We tried again, and the text was refused. Dates need an extra check, because strict tables have no date type. The article shows both.

### The size on disk

**ADA:** We also loaded the same two million invented rows into all three. DuckDB needed twenty-six megabytes. SQLite needed seventy-one. PostgreSQL needed a hundred and fifty, because it keeps extra data for many users at once.

Don't quote those numbers in a meeting. Our rows repeat a lot, and that helps DuckDB. Yours will differ. And at this size, disk space decides nothing. All three handle a few million rows on a normal laptop.

You may miss a speed chart here. We don't publish times, because our test computer was busy with other work.

### Ask a file a question

**ADA:** DuckDB has one lovely ability. It can query a CSV file without loading it first. Give it a folder of monthly files, and it reads them as one table.

It guesses the type of each column. For a first look, that's excellent. For a regular process, it's risky. In our test, one file held a single "n slash a" among the hours. The whole column became text, and the sum failed. For repeated work, state the types yourself.

## Part 5 (302 words, about 2.0 min)

### The backup nobody made

**ADA:** A side database has no backup until you make one. And each of the three wants a different method.

Here's an invented story. A team copied its SQLite file to a backup folder every hour. Very disciplined. Then the laptop broke, and the last copy was damaged. It had been made while the program was writing. Half of the file was old, and half was new.

SQLite has a command that writes a clean copy, even while the database is in use. That's the one to use.

For DuckDB, close every program first, and then copy the file.

For PostgreSQL, there's a tool that saves one database. But the logins and roles belong to the whole server, so they need a second command. People forget that one, until the day they restore. And the file with the roles contains password hashes, so protect it like a password.

Then restore the backup, into an empty test database, and count the rows. We did that with our two million rows, and both the count and the sum were the same.

### The work a server brings

**CHALLENGER:** PostgreSQL is free, and it let both programs in. Why not always take it?

**ADA:** Because free is the price of the licence, not the price of the work. Somebody must install security updates, control the logins, watch the disk, and answer when it stops.

Each main version gets corrections for five years. Version fourteen reached its end on the twelfth of November 2026. So a server that was installed and forgotten becomes a risk by itself. Write the end date of your version in the calendar on the first day.

And if your main system already runs on SQL SERVER, ORACLE or DB2, ask one more question. Can your database team give you a small, separate database there? Then somebody already does the backup.

## Part 6 (159 words, about 1.1 min)

### Time to move

**ADA:** How do you notice that you've outgrown a file? People wait for each other. Somebody sends the database by email, and now there are two versions. A manager asks who changed a value, and nobody can say. One of those is enough to plan a move.

Plain tables and simple SQL make the move easy. Special functions of one product make it slow. So keep the statements that create your tables in version control, and the move is mostly a load.

### Who is the master?

**ADA:** The largest risk isn't technical. A list of corrections grows. People start to trust it more than the main system. And then two systems disagree.

So write three sentences on the first page of its documentation. Which data does it hold? Which system is the master of that data? And when will the side copy be deleted?

AI can write the tables in minutes. But a named person must own the data, the backup and the end date.

## Part 7 (135 words, about 0.9 min)

### Tomorrow morning

**ADA:** Tomorrow morning, take one hour and one side database that you already have. It may be a spreadsheet in disguise.

List who writes to it, who reads it, and from where. Note who must not see everything. Then make a backup, and restore it into an empty test database. If you're still choosing, try your real file in two of the three.

### Close

**ADA:** Don't ask which database is the fastest. Ask who'll be writing to it on a busy Monday, and who'll look after it in three years.

The tests, the commands and the checklist are with the article on the SCAITECHS website.

**NARRATION:** Thanks for watching. The data and the backup story were invented. Behaviour can change with a new version, above all for DuckDB, so repeat the tests on your own release before you decide.
