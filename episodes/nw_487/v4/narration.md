# Two People, One Record: Lost Updates, Blocking and Deadlocks Made Clear: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; SQL = "sequel"; SQL SERVER = "sequel server"; ORACLE is read as a word. Read at about 150 words a minute.

Spoken words: 1452. Estimated runtime at 150 wpm: 9:41 plus a 20 s end card.

## Part 1 (90 words, about 0.6 min)

### Hook

**NARRATION:** A store has ten seals. Anna issues four, and Ben issues three, in the same second. The system says that seven are left. The shelf holds three.

Both screens said "saved". Nobody saw an error.

**ADA:** I'm Ada, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. Anna, Ben and their store are invented.

You'll learn how that update got lost, and three ways to prevent it. Then we'll look at two kinds of waiting. One is normal, and the other is a circle.

## Part 2 (289 words, about 1.9 min)

### Four small steps

**ADA:** Each screen works in the same way. It reads the stock, takes the issue away, and saves the result.

Follow the order. Anna's screen reads ten. Ben's screen reads ten as well. Anna saves ten minus four, which is six. Then Ben saves ten minus three, which is seven. His seven overwrites her six.

Four seals have left the store, and the system knows nothing about them. This is called a lost update.

**CHALLENGER:** Surely a transaction prevents that. Isn't that what transactions are for?

**ADA:** Not on its own. We replayed these steps in PostgreSQL, with proper transactions and the default setting. The four seals were still lost.

The database did what each program asked. The mistake came earlier. Ben's program calculated with an old number.

And think about when somebody will find out. Not that day. Perhaps at the next count, when a shelf with three seals meets a screen that says seven. By then, nobody remembers the second when it happened.

### Repair one: send the change

**ADA:** So don't send the result. Send the change. Instead of "set the stock to seven", say "take three away, if there are at least three."

Now Ben's update waits until Anna's is finished, and then it uses the new value. In our test, the stock was three, and that's right.

The condition at the end protects the shelf. When somebody asked for five more, the database changed no rows, and the stock stayed at three.

But listen to that carefully. For the database, an update that changes nothing is not an error. The program must read the number of rows changed, and tell the user.

This is the best repair for stock, counters and meter totals. It's short, and no lock is held while a person thinks.

## Part 3 (290 words, about 1.9 min)

### Repair two: a version number

**ADA:** Some changes aren't sums. Two planners open the same job. One changes the text, and the other changes the date. There's nothing to add or subtract.

Here, give the row a version number. The screen reads it together with the data. When it saves, it asks for the same number, and raises it by one.

Anna read version one, and she saves first. One row is changed, and the row is now version two. Then Ben saves, also with version one. That version is gone, so no row is changed.

The program tells Ben that somebody was faster. It shows the new values, and lets him decide. Perhaps his change still makes sense. Perhaps it doesn't. That's for a person to say, and not for the last click.

This is called optimistic locking. Nobody waits, and nothing is overwritten in silence. It works for web pages and phones too, where a form can stay open for an hour.

### Repair three: lock the row

**ADA:** Sometimes a program must read a row, check several rules, and then write. If that takes milliseconds, it can lock the row at the moment of reading. A second program that asks in the same way waits, and then reads the new value. SQL SERVER does this in its own way, with a hint on the table, so the words in the statement are different there. The idea is the same.

There's one strict rule. Never hold a lock while a person is thinking. If the user goes to lunch with the form open, everybody else waits. For work that includes a person, use the version check.

So choose by the kind of change. One statement for sums. A version for forms. And a lock for a short program with several rules.

## Part 4 (236 words, about 1.6 min)

### When waiting is normal

**ADA:** Now let's talk about waiting. One transaction has changed a row, and hasn't finished. The next one wants to change the same row, so it waits. This is blocking. It's normal, and it protects your data.

It becomes a problem when the first transaction stays open.

In our test, Ben's update stood still until Anna's transaction was finished, about two seconds later. During that wait, we asked the database who was blocking whom. It named the session that blocked him.

Then we looked at that session. Its state was "idle in transaction". In plain words, it had made a change, and then it did nothing.

That's the first state to look for. The cause is often a program that forgot to commit, or a person who left a query tool open.

You can also set a limit on waiting. In our test, after two seconds, the second session got a clear message, and could try again later. For a user, that's better than a frozen screen.

So when somebody says that the system is frozen, there may be one quiet session behind it. Find out what it's doing before you change anything.

What about people who only read? In PostgreSQL, a plain read returned the last saved value at once, while the row was locked. ORACLE works like this too. In SQL SERVER, it depends on a database setting. Check it before you blame a query.

## Part 5 (207 words, about 1.4 min)

### A circle of waiting

**ADA:** Here's the other kind. Anna changes the seal, and then she wants the belt. Ben changes the belt, and then he wants the seal.

Each one holds what the other needs. Anna waits for Ben, and Ben waits for Anna. More patience won't help. This is a deadlock.

PostgreSQL noticed the circle after one second. That's its default check time. It cancelled Anna's transaction, and Ben's went through. SQL SERVER and ORACLE report the same event, each with its own error number.

**CHALLENGER:** So the database broke, and Anna lost her work?

**ADA:** The database isn't broken. It solved the problem in the only way it can, by sending one of the two away. What happens to Anna's work now depends on the program.

### A boring rule that works

**ADA:** The best prevention is boring. Every program changes the rows in the same order. For example, sorted by part number.

We repeated the test. This time, both sessions took the belt first and the seal second. One of them waited for a moment, and both finished.

There was no new technology. There was only an agreement about the order. Write that agreement down, because it only helps if every program follows it. One program with its own order is enough to close the circle again.

## Part 6 (197 words, about 1.3 min)

### Try again, from the beginning

**ADA:** With that rule, deadlocks become rare, but not impossible. So a program should expect them, and try again.

What should it repeat? The complete transaction, including the reading. If it repeats only the last statement, it works with old values. Then we're back at the lost seals.

The article has a short example in Python. It sorts the parts, takes each one if there's enough stock, and tries up to three times. Between the tries, it waits for a moment.

If one part is missing, the error also takes back the parts that were already issued. So an order is issued completely, or not at all.

### Not in somebody else's house

**ADA:** One limit is important. If the software is a product that you bought, its own rules for saving come first. Don't write to its tables from outside. These repairs are for programs that you write yourself, and for questions to your supplier.

And databases differ. Locking changes more from one to the next than most of SQL does. It even changes between settings of the same database. All our steps ran on PostgreSQL. The notes on ORACLE and SQL SERVER were not run. So replay the seals on your own system.

## Part 7 (143 words, about 1.0 min)

### Tomorrow morning

**ADA:** Tomorrow morning, take one small program that your team wrote, one that saves a number. Open a test system, and two windows.

Read the same record in both. Save a change in the first, and then save another one in the second. Now look at the result. Did the second window warn you, or did it win in silence?

Then ask the author one question. What does the program do when the database says that no rows were changed?

### Close

**ADA:** Two people will always touch the same record one day. Decide now what happens then, while it's only an example with ten seals.

The statements, the Python example and a checklist are in the article on the SCAITECHS website.

**NARRATION:** Thank you for watching. The people and the store were invented. Test the behaviour on your own database, your own settings and your own release.
