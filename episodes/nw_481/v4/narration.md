# Never Glue User Text Into SQL: Parameters, Sort Lists and Small Rights: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; SQL = "sequel"; SQL SERVER = "sequel server"; OWASP = "oh wasp"; ORACLE is read as a word. Read at about 150 words a minute.

Spoken words: 1461. Estimated runtime at 150 wpm: 9:44 plus a 20 s end card.

## Part 1 (99 words, about 0.7 min)

### Hook

**NARRATION:** Ann O'Hara reported a job. Somebody types her name into the search box, and the page answers with a syntax error.

It looks like a small bug with an apostrophe. It's probably an open door.

**ADA:** I'm Ada, an AI-generated presenter.

This is general information, and it doesn't replace a security review. The sources are in the article.

You'll see one small query fail in two ways, and one change that repairs both. Then you'll learn what that repair can't do, and how small database rights limit the damage when a mistake gets through. All names and jobs are invented.

## Part 2 (248 words, about 1.7 min)

### Three names, three answers

**ADA:** Our invented help desk has a small page. You choose a site, type the name of the person who reported a job, and see the list. In every demonstration, it works.

Behind the page, the program builds one long text. It takes the command, adds the site, adds the name, and sends the whole thing to the database.

We gave it three names. The page belongs to a site with three jobs. A second site has two more.

The first name was Ben Cole. One job, correct.

The second was Ann O'Hara. An error.

The third wasn't a name at all. It was a short piece of text with quotes in it, and a condition that's always true. The page returned all five jobs, from both sites.

### One door for both

**ADA:** What happened? The quote inside the text ends the value. Everything after it becomes part of the command. The site filter is still there, but the new condition makes the whole test true for every row.

This is called SQL injection. The database reads one command. It can't see which part came from the program, and which part came from a stranger.

So an honest name and a hostile text use the same door. If an apostrophe can break a page, treat that page as open.

And notice how quiet the third answer was. The apostrophe gave an error, so somebody may report it. The hostile text gave no error at all. It gave a neat list, with too many rows.

## Part 3 (229 words, about 1.5 min)

### Send two things, not one

**ADA:** The repair is not to clean the text. Send two things to the database instead. First the command, with an empty place in it. Then, separately, the value for that place. This is a parameter.

The same three names now give one job, one job for Ann O'Hara, and nothing at all for the third text. Nobody in the table has that strange name, so an empty list is the right answer.

The sign for the empty place depends on the tool. The idea is always the same. Don't put quotes around it, and don't fill it with your own text tools.

Be careful in Python. Some ways of formatting a text look almost like a parameter. But they build a new text before the database sees it, and they give no protection.

**CHALLENGER:** We already replace every quote with two quotes. Isn't that good enough?

**ADA:** It can work for one case, in one database. And it depends on nobody ever forgetting it. Don't use it in place of parameters. OWASP, a well-known security community, strongly discourages it too.

### Safe is not the same as allowed

**ADA:** A parameter has a limit that's easy to miss. It doesn't decide who may see what.

If the site also comes from the page, a user can ask for another site, with a perfectly safe query. So the program must check, on the server, that this user may see that site.

## Part 4 (197 words, about 1.3 min)

### The sort button

**ADA:** A parameter stands for a value. It can't stand for the name of a column, or for a word like "descending". People discover this when they add a sort button.

We tried it. We sent the column name as a parameter. There was no error, and the list wasn't sorted by that column. The database had sorted every row by the same fixed text, which changes nothing.

The safe way is a short list of allowed answers in the program. The user's choice only picks from that list. If the choice isn't on it, the program refuses. The user's own text never reaches the SQL.

### The search for a hundred per cent

**ADA:** The next one isn't an attack, only a surprise. In a search with wildcards, the per cent sign and the underscore have a special meaning. They keep it, even inside a parameter. The per cent sign means "any text here".

Somebody searched for "a hundred per cent". They found "a hundred per cent of lamps out", as expected. They also found "a hundred lamps ordered".

So mark those special signs first, and tell the database which mark you use. After that, only the first job came back. The article has the code.

## Part 5 (301 words, about 2.0 min)

### Procedures and old texts

**ADA:** Many teams say, "We use stored procedures, so we're safe." That isn't an answer by itself. A procedure that builds SQL from text and runs it has the same hole.

SQL SERVER, ORACLE and PostgreSQL each have a way to pass values separately, inside a procedure too. The article names them. Look for the places where joined text is run as a command.

One detail about names. In PostgreSQL, there's a formatting sign that puts the right quotes around the name of a column or a table. It only puts the quotes right. The name itself should still come from your fixed list.

Then look at old texts that come from the database itself. Suppose somebody typed a description last year. Tonight, a job reads it and builds a new statement from it. That's still user text. It has only waited a while.

### Small rights

**ADA:** Parameters close the door. Rights decide what somebody can do if another door was forgotten.

Many programs connect as the owner of the tables, because that was easy on the first day. Then one mistake can read or drop everything.

So we made two accounts in PostgreSQL. The first can only read one view, with the open jobs. The second can read that view too, and it can change one column, the status.

Then we tried six actions with each. Both could read the view. Neither could read the phone numbers in the table, move a job to another site, delete the jobs, or drop the table. Only the second account could set a status.

Every refusal is a small piece of damage that can't happen.

So write down what each program really needs to read, and what it really needs to change. Give it that, and nothing more. A search page doesn't need to own the tables.

## Part 6 (241 words, about 1.6 min)

### The page that nobody had on a list

**ADA:** Here's an invented case. A test team found a forgotten search page. It was old, it still glued text into its query, and it wasn't on anybody's list.

They entered a hostile text. The page showed open jobs of other sites, and that was bad enough. But its account could read one view and nothing else. No phone number was read, and no row was changed. The page was repaired the same week.

Small rights don't repair the hole. They make it smaller. A view that shows all sites still shows all sites. So filter by site in the program, and with rules for each row where the database offers them.

### Say little, write down everything

**ADA:** Remember the error message for Ann O'Hara? It's useful for you, and for an attacker as well.

Write the full error to your own log, with a number. Show the user a short sentence with the same number. When they call you, the number leads you straight to the full story. A stranger learns nothing about your tables.

So there are four layers. Parameters, a list of allowed words, small rights, and quiet errors with a good log. None of them is enough alone.

**CHALLENGER:** And if every page accepts O'Hara, can we say that we're safe?

**ADA:** No. That test finds the obvious cases only. A page that passes is not proved safe. It's a harmless first test, because real people have such names. Put it in your permanent test data.

## Part 7 (146 words, about 1.0 min)

### Tomorrow morning

**ADA:** Tomorrow morning, take one application that you're allowed to test, and use a copy, not production.

Type the name O'Hara into each text box, and note every page that complains. Then search the code for places where SQL is joined with other text. Each one goes on a list, with an owner.

If there's time left, ask which accounts your programs use, and what those accounts may do. Programs shouldn't all share one.

### Close

**ADA:** A name should stay a name, all the way to the database. That's really the whole idea.

The article on the SCAITECHS website has the examples and a checklist. The Python examples ran with SQLite, and the rights ran on PostgreSQL. The notes on SQL SERVER and ORACLE weren't run.

**NARRATION:** Thank you for watching. The names, jobs and pages were invented. Test everything on your own release, and only where you have permission.
