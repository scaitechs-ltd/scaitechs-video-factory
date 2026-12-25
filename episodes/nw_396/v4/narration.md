# A Data Dictionary That Stays True: Let the Database Write Half of It: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; Oracle and SQL SERVER read as words ("Oracle", "sequel server"); SQL = "sequel"; IBM = "I B M". Read at about 150 words a minute.

Spoken words: 1470. Estimated runtime at 150 wpm: 9:48 plus a 20 s end card.

## Part 1 (102 words, about 0.7 min)
### Hook

**NARRATION:** Nine hundred rows. Somebody typed every one of them by hand, during a project that ended long ago. It's called the data dictionary, and nobody trusts it.

The person wasn't careless. The database changed, and the spreadsheet didn't.

**MEI:** I'm Mei, an AI-generated presenter.

This is general information, and the sources are in the article.

A data dictionary tells people what each field means, who owns it, and where its values come from. You'll learn how to let the database write half of it, how to write the other half well, and how one query can show you every month what has changed.

## Part 2 (243 words, about 1.6 min)
### Two halves that age differently

**MEI:** That old spreadsheet mixed two kinds of information.

The first kind is technical. Table names, column names, types, lengths, and whether a field may be empty. The database already knows all of that. So take it with a query, and never type it again.

The second kind is human. What does this field mean here? Who fills it in, and when? Who owns the meaning? What are the known traps? Only people can answer that.

So separate the two. A query refreshes the first half, and people look after the second.

### Start smaller than you want to

**MEI:** A maintenance system can have thousands of columns, and many are never used in your organisation. Describing all of them is a noble goal. It usually stops the work in week two.

Choose a first scope that one person can finish. Take the columns in your monthly reports, and the ones that travel to another system. Add the columns that people see on the main screens for jobs, assets and sites. Then add every custom or spare field that holds data.

For everything else, keep only the technical half.

**CHALLENGER:** Won't it look unfinished, with all those empty descriptions?

**MEI:** It will look honest. An empty meaning says, "We don't know yet." A guessed meaning is dangerous, because a reader can't tell a good guess from real knowledge.

If you worked out the meaning from the values, say so. Write, "Assumed from the data, not confirmed." Leave that note there until somebody confirms it.

## Part 3 (250 words, about 1.7 min)
### Let the database list itself

**MEI:** Every common database keeps a list of its own tables and columns. It's called the catalogue. Reading it is quick, and it changes nothing.

Make your dictionary a table, not a spreadsheet. Put it in a separate reporting or documentation database, not inside the maintenance system. One insert statement then adds every column that the dictionary doesn't know yet. It's in the article, ready to copy.

That version was tested in DuckDB and in PostgreSQL sixteen, on invented tables. It was not run on SQL SERVER, Oracle or DB2. Each of those has its own names for the catalogue, and the article lists them.

Before you write a single description, look for old ones. Someone may have explained the columns years ago, inside the database itself, as comments. Import what you find, and mark it as "from the database, not confirmed".

And remember that your account sees only what its rights allow. If a table is missing from the list, ask the database administrator, before you decide that it doesn't exist.

### Look at the values before you ask

**MEI:** Now, a column name can mislead you. "User text three" says nothing at all. "Completion date" sounds clear, but it may only be the date when someone pressed a button.

So before you interview anybody, count the values.

Here's an invented list of two hundred jobs. In user text three, a hundred and seventy jobs say Y. Ten say N. Nineteen are empty. And one says, "see email".

So it's a yes or no question, stored as free text.

## Part 4 (249 words, about 1.7 min)
### A better question

**MEI:** Now you can ask the team something exact. "This field says Y on a hundred and seventy of two hundred jobs. What are you confirming when you type Y?"

That works much better than, "What does this field mean?"

The same query shows the first and last job for each value, so you can see whether the field is still in use. Those are the dates of the jobs, though, not of the typing.

One caution. Free text can hold personal data. Don't copy names, phone numbers or door codes into the dictionary as examples. Invent an example with the same shape.

### Write for a stranger

**MEI:** Who will read this? Imagine a colleague who joins next year, and wasn't in the room.

"Date completed: the date of completion" doesn't help that person. "The time when the engineer pressed Finish on the phone" does.

Five short answers cover most fields. What is it, in one sentence that doesn't repeat the name? Who or what fills it in, and when? What does empty mean: not known, not needed, or not yet? Which values are allowed? For that one, point to the list, and don't copy it.

And what surprises people? Here's an example. "Before March 2024, this field held the old contract number." That last answer is often the most valuable line in the whole dictionary.

Keep business words, such as "overdue", in a separate glossary with their own owners. Then link the two. The definition of overdue should name the fields that decide it.

## Part 5 (264 words, about 1.8 min)
### One query, every difference

**MEI:** And now the reason we made the dictionary a table. You can compare it with the database.

One query looks for four things. Columns that are new and not described. Columns that have gone. Columns whose type has changed. And columns that still have no meaning.

In our test, we built the dictionary first. Then we added one column, removed one, and changed the type of a third. The query found all three. It also found two descriptions that were still empty. Five lines, and each one is a small job for somebody.

It ran in DuckDB and in PostgreSQL sixteen, with the schema name changed, and both gave the same five lines. The other databases need their own version, and we didn't run those. Try yours on a test system first.

**CHALLENGER:** So once this runs every month, the dictionary is always right?

**MEI:** No. The technical half is. The query compares the name of the type, but not its length. If a change from twenty to fifty characters matters to you, add the length to both sides.

And it can't see a change of meaning. When a team starts to use an old field for something new, the database looks exactly the same. Only a person can tell you.

So the monthly routine has one step that needs a human. Run the comparison. Insert the new columns. Then ask the owner about the changes. Mark what's gone, and publish the list as read-only.

When the owner confirms a changed type, update it in the dictionary too. Otherwise the same line comes back next month.

## Part 6 (215 words, about 1.4 min)
### Never delete the past

**MEI:** What about a column that has disappeared? Don't delete its row. Old reports and archives still contain that field, and one day somebody will ask about it. Fill in the date when it was removed, and leave the explanation in place.

If the column ever comes back, clear that date by hand, because the query doesn't report that case.

And run the query with the same account each month. If the account loses a right, columns seem to have gone when they haven't.

### One master, and a reason to open it

**MEI:** Where should the text live? A table in your own reporting database is good for checks, but it needs a simple form for editing. A shared list suits business owners, but its monthly export can fail, and nobody notices.

Choose one master. Every other copy says where the master is.

Please don't write comments into the vendor's own tables without asking the vendor. It looks harmless. But you'd be changing objects that you don't own, and an upgrade may remove your work.

Then put the dictionary where people already are. Attach it to every request for a new field: no description, no new field. Give it to a new report author on the first day. And if your system is IBM Maximo, its own metadata tables already describe much of the structure.

## Part 7 (147 words, about 1.0 min)
### Your first step

**MEI:** So here's tomorrow's job. Pick one monthly report, just one, and list the columns behind it.

Take their names and types with a query. Look at the values. Then sit down with a person who uses that report, and write the meaning together. Mark every guess as a guess.

Save the comparison query, and choose the date when it will run.

### Close

**MEI:** The database will always know its own columns better than you do. You will always know better why anybody fills them in. Give each half to the right author, and the dictionary has a chance of staying true.

You'll find the queries, the catalogue names and a checklist in the article on the SCAITECHS website.

**NARRATION:** The tables, jobs and counts in this film were invented. Test each query on your own database and your own release before you rely on it. Thank you for your time.
