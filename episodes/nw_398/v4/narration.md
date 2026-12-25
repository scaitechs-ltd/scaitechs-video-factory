# SQL0911N in DB2: Find Who Holds the Lock, Then Fix the Cause: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; SQL = "sequel"; SQL0911N = "sequel oh nine one one N"; DBA = "D B A"; IBM = "I B M"; UNIX = "you nix". Read at about 150 words a minute.

Spoken words: 1461. Estimated runtime at 150 wpm: 9:44 plus a 20 s end card.

## Part 1 (111 words, about 0.7 min)
### Hook

**NARRATION:** Most afternoons, at about twenty past two, the planning screens freeze. The web application writes an error in its log, so the web team is asked to fix it.

But the web application isn't the cause. It's the victim, and the real cause has written nothing in any log.

**MARK:** I'm Mark, an AI-generated presenter.

That story is invented, but the mistake in it is a real one. Today is about locks in DB2, for Linux, UNIX and Windows. You'll learn what the error code really tells you, how to find the one session behind the queue, and which corrections last. This is general information, and the sources are in the article.

## Part 2 (243 words, about 1.6 min)
### Waiting is normal

**MARK:** DB2 uses locks so that two people can't change the same row at the same time. The second one waits until the first one saves, which is called a commit, or gives up, which is called a rollback. Most waits last milliseconds, and nobody sees them.

Trouble starts when somebody holds a lock for minutes. It's seldom the database's fault. Usually a program changes some rows, and then does something slow before it commits.

### Two codes, two stories

**MARK:** When it goes wrong, you may see the message SQL0911N. It means that DB2 rolled back the current unit of work. The important part is the reason code behind it.

Reason code two is a deadlock. Two sessions wait for each other, and neither can move. DB2 chooses a victim and ends its work. Look for programs that make their changes in a different order.

Reason code sixty-eight is a timeout. One session waited longer than the limit. Look for a long transaction somewhere else.

And notice who gets the error in a timeout. It's the one who was waiting. The program that holds the lock finishes happily, and logs nothing. Rather like the driver who blocks the junction, and never hears the horns.

One warning about both codes. Everything since the last commit is gone, not only the last statement. If a program catches the error and carries on with the next row, it has lost the rows before it. It must repeat the whole unit of work.

## Part 3 (254 words, about 1.7 min)
### The head of the queue

**MARK:** Queues grow in chains. Here's an invented one.

Session one hundred and one is an import. It holds a lock, and it waits for nobody. Session two hundred and two is a web user, waiting for the import. And that web user holds locks too, so sessions three hundred and three and three hundred and four are waiting behind.

**CHALLENGER:** Then session two hundred and two blocks the most people. Shouldn't we stop that one?

**MARK:** That's exactly the trap. Stop two hundred and two, and the next user waits for the import again. Deal with one hundred and one, and the queue clears.

So don't ask who blocks the most sessions. Ask who blocks somebody, and waits for nobody.

DB2 has a monitoring view with one row for each wait at this moment. The query in the article reads it, and keeps only the holders that aren't waiting themselves. It only reads, and it shows the program, the user and the longest wait. In our example, the import has kept somebody waiting for six hundred and ten seconds. That's just over ten minutes.

What if the result is empty? Then count the rows in the view itself. If there are none, nobody is waiting right now, and the slowness has another cause. If there are rows but no head, sessions are waiting in a circle. That's a deadlock, and DB2 should end it soon by itself.

And if a row has an empty holder, DB2 can't name the program. Give that one to your DBA.

## Part 4 (224 words, about 1.5 min)
### What is the holder doing?

**MARK:** Now you have a session number. Ask DB2 when its transaction began, and what state it's in.

There are two common answers. In the first, DB2 is waiting for the client. The database has nothing to do, and the locks stay in place. Perhaps a person left an SQL tool open, with automatic commit switched off, and went to lunch. Or a program is calling a slow web service in the middle of its transaction.

In the second, a statement is still running. Then ask why it's slow.

### Five minutes, in order

**MARK:** When the phone is ringing, the order matters.

First, save the result of the lock query. Ten minutes later the evidence is gone, and tomorrow's meeting will have only opinions.

Then find the head of the queue, read its state and its start time, and call its owner. Only after that, decide: wait, or stop it. And write down the time, the program and the cause.

An administrator with the right authority can force a session to end. The command returns at once, and doesn't wait for the session to finish. Then the open work is rolled back. If the program had changed two million rows, that rollback can take a long time, and the locks stay until it's done. Sometimes waiting is faster.

So stopping is a decision with a consequence. It isn't a reflex.

## Part 5 (258 words, about 1.7 min)
### Settings worth reading together

**MARK:** Now four settings. You don't need their full names here. They're in the article.

The first is the lock timeout. The default is minus one, and that means no limit. A frozen screen stays frozen until the holder commits, or until DB2 finds a deadlock. A real value turns a silent freeze into a clear error.

For systems with many short transactions, IBM suggests thirty seconds as a first value to test. A long batch and a screen may need different limits, and one connection can set its own. The command in the article shows the value that your database really uses today.

The second lets an ordinary reader see the last saved version of a row, without waiting for the writer. It's on by default in new databases. But an upgrade from version nine point five or earlier switches it off, and it stays off until somebody changes it. It works at the default isolation level, not at the stricter ones. And it never helps two writers.

The other two control the memory for locks, and how much of it one session may use. If a session takes too many row locks, DB2 swaps them for one lock on the whole table. That's called lock escalation. So an import that touched "only its own rows" now blocks everybody. Counters show whether this happens. They grow from the moment the database is activated, so read them twice and compare.

If your software supplier gives values for these settings, use the supplier's values, and ask before you change them.

## Part 6 (213 words, about 1.4 min)
### Fix the program

**MARK:** Settings change how long people wait. The lasting fix is usually in the program.

Remember the freeze at twenty past two? The saved query named the import. It changed eighty thousand jobs in one transaction. Then it waited up to ten minutes for a file server, before it committed.

Now it fetches the file first, and it commits every thousand rows. The web application didn't change at all.

So commit in blocks, and measure the size. The program must know where to restart, because the finished blocks stay in the database. Agree on one order: if every program changes the job first and the asset second, that cause of deadlocks disappears. Good indexes help too, because a change that finds its rows directly locks fewer others. And when you repeat a failed unit, do it two or three times, with a short, slightly random pause. Then stop and report.

**CHALLENGER:** For reports, why not simply read without waiting for the locks?

**MARK:** You can, but it has a price. The report may show a value that's rolled back a second later. That's fine for a rough count on a wall screen. It's not fine for an invoice, or for any figure that somebody signs. Check the second setting first, because it often removes the need.

## Part 7 (158 words, about 1.1 min)
### Before the next freeze

**MARK:** By default, ordinary users have no right to these monitoring views. So here's tomorrow's task. Ask your DBA for access, and do it before the next incident, not during it.

Save the lock query. Test it. Make sure that two people have the authority to run it. And check that your error logs include the reason code.

For problems at night, a DBA can create an event monitor for locking. It records timeouts and deadlocks while you sleep.

### Close

**MARK:** Whoever shouts loudest in the log is often innocent. Look for the quiet one at the front of the queue.

The queries are in the article on the SCAITECHS website. We tested the main one on DuckDB, with invented rows, and not on a DB2 server. The names come from IBM's manuals for version eleven point five.

**NARRATION:** The company, sessions and times were invented. Try every statement on a test system, and on your own release, before you need it.
