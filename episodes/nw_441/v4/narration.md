# Copy an ORACLE Schema With Data Pump, and Prove That the Copy Is Right: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; Oracle and SQL read as words ("Oracle", "sequel"). SYSDBA = "sis D B A". Read at about 150 words a minute.

Spoken words: 1447. Estimated runtime at 150 wpm: 9:39 plus a 20 s end card.

## Part 1 (87 words, about 0.6 min)

### Hook

**NARRATION:** It's the morning after a refresh. A supplier receives twenty-six orders for parts. They look perfectly normal.

They came from the test system.

**MEI:** I'm Mei, an AI-generated presenter. That case is invented, but the copy did exactly what it was built to do. It believed that it was production.

You'll learn how to copy an Oracle schema with Data Pump, how to give all the tables one moment in time, how to cut the wires before anyone signs in, and how to prove that nothing got lost.

## Part 2 (242 words, about 1.6 min)

### Two commands, and the rest

**MEI:** A schema is the set of tables, indexes, views and code that belong to one Oracle account. Data Pump copies it with two commands. One exports, and one imports.

The commands are short. The trouble lives around them.

Begin with permission. A copy of production is production data. It holds the same names, phone numbers and notes. So ask who may see it, mask what the test doesn't need, and agree the date on which the copy and the dump file will be deleted.

### Where does the file go?

**MEI:** Data Pump works on the database server, and not on your laptop. The export writes its file to a folder on that server. Inside the database, a directory object gives the folder a name. The folder must exist already, and the owner of the Oracle software must be able to write in it. If your first try says "invalid file operation", that's often the simple cause.

To export somebody else's schema, the user needs a powerful role. It can read almost everything. So give it to a named administrator, and never to the application. Oracle also advises against running the tool as SYSDBA, unless its support team asks you to.

Before the real run, ask for an estimate of the size. That writes no data file. And leave the password out of the command. The tool will ask for it. A password in a command can stay in the command history, and show in the list of processes.

## Part 3 (294 words, about 2.0 min)

### One moment for all tables

**MEI:** Here's a surprise. By default, Data Pump makes each exported object consistent by itself. It doesn't promise that all the tables show the same moment. Even the parts of one large table can differ.

So on a busy system, the job table may be from one minute past eight, and the line table from nine minutes past. Now your copy has lines without a job. Somebody will report a bug that doesn't exist, and somebody else will spend a day looking for it.

Oracle numbers its changes. That's called the system change number. Note it before you start, and give it to the export. Then count the rows on the source at exactly that number, too. Now you can compare the counts, one by one. The account that counts needs the right to read those tables, and the flashback privilege on them.

There's a price. Oracle must rebuild older versions of the rows. On a busy evening, a long export can stop with the error "snapshot too old". So choose a quiet hour, and take your counts soon after you note the number.

Put the settings in a small file, and keep it with the ticket. Then the next person can repeat what you did. Ask for times and object counts in the log as well, so that you can plan the next run.

### Check your licence first

**MEI:** Some options look like free speed. In Oracle Database nineteen c, a parallel export, compressed table data and encrypted dump files all need Enterprise Edition. The last two also need extra paid options. Don't add any of them until somebody has checked your contract.

And if the target is an older version than the source, tell the export, with the version parameter. The import can't read a newer format later.

## Part 4 (276 words, about 1.8 min)

### Look before you load

**MEI:** The import can write all its commands to a text file, and change nothing in the database. Do that first, always. It's the cheapest safety check you'll ever run.

To load into another account's schema, the user needs a powerful role here as well.

Then search that text file. Look for storage areas that don't exist on the target, for database links, for scheduled jobs, for rights given to accounts that don't exist, and for web or mail addresses inside the code.

The import can put everything under a new schema name. But it doesn't change a name that a developer wrote inside a procedure or a view. If the code says "app dot job", it still says so after the import. So search for the old name.

You can also ask the import to leave out database links and jobs. Our article shows the line, and it's honest about one part. The Oracle nineteen c manuals that we read don't describe one of those group names, and it can leave out other objects too.

**CHALLENGER:** The line is in the article, so can't I trust it?

**MEI:** Please don't. Test it. Run the preview again with that line, and search the new file. If a link or a job is still there, don't import yet. A job can start as soon as it exists.

And what about tables that are already on the target? You can skip them, add rows, empty them or replace them. For a clean test copy, an empty schema is better than any of those. But before you drop anything, check three times that you're connected to the target, and never to production.

## Part 5 (236 words, about 1.6 min)

### Cut the wires

**MEI:** Now, back to those twenty-six orders. The import had brought twenty-six waiting messages, and the live address of the supplier.

A fresh copy has the same addresses, the same jobs, and the same queue of messages. So before anyone signs in, check five things. The scheduled jobs. The database links. The mail settings. The addresses and keys of the interfaces. And the messages that are still waiting.

You can query the first two in Oracle's own dictionary. The other three live in the tables of the application. Ask its support team for the list, turn it into a script, and run it after every copy. Don't rely on memory.

In our invented case, a script now empties the queue, and sets test addresses, before the application starts. And check that real users can't sign in with their old rights by accident.

### Read to the last line

**MEI:** The final line of the log says if the job completed, and with how many errors. "Completed with fourteen errors" isn't a failure by itself. It isn't a success either. Give each error a word: expected, corrected, or open. Some are quite usual. An account named in a grant doesn't exist, or an object is there already.

Then look for objects that don't compile, and compare them with the source. Something that was already broken in production isn't a fault of the copy. And gather fresh statistics, because our export left the old ones out.

## Part 6 (210 words, about 1.4 min)

### Prove it with counts

**MEI:** Put the counts from both sides in one small table, and let SQL compare them. In our invented example, the source has six hundred and forty thousand two hundred and ten job lines. The target has six hundred and forty thousand one hundred and ninety-eight.

**CHALLENGER:** Twelve rows? Surely somebody was just working at the time.

**MEI:** No. Both counts use the same moment, so twelve missing rows are a real fault. That's what your system change number bought you.

The comparison also finds a table that never arrived, and one that shouldn't be there.

Equal counts don't prove equal content, though. For the most important tables, add a total and a last date. Then check the sequences, which give out the next free number. Compare each one with the highest key in its table, and create one test record.

### What it isn't

**MEI:** A dump file is a copy at one moment. It is not your backup. If you need this afternoon at two thirty-five, only real backups can do that, together with the archived log files.

It isn't a full move of an application, either. Other schemas, and attachments stored outside the database, are not in there. Public synonyms don't belong to the schema either, so you may have to create them by hand.

## Part 7 (102 words, about 0.7 min)

### Tomorrow morning

**MEI:** Tomorrow morning, look at the last test copy that somebody made. Ask three questions. Can it still send a message to a real person? Did anyone read the log? And when will the dump file be deleted?

If nobody knows, start with the first question. Today, preferably.

### Close

**MEI:** The commands, the parameter files and the full checklist are in the article on the SCAITECHS website.

**NARRATION:** Thanks for watching. The orders, tables and counts were invented. The Data Pump commands and dictionary queries were not run on a live Oracle database, so try them on a small test schema, on your own release, first.
