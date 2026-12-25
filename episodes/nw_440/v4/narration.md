# Everyone Is Waiting for One Person: Find the First Blocker in ORACLE: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; Oracle and SQL read as words ("Oracle", "sequel"). Read at about 150 words a minute.

Spoken words: 1464. Estimated runtime at 150 wpm: 9:46 plus a 20 s end card.

## Part 1 (93 words, about 0.6 min)

### Hook

**NARRATION:** Five people can't save a job. Everyone else is working normally. The processor is quiet, and the server looks as if it's on holiday.

So it isn't slow. It's waiting for somebody. And that somebody may be at lunch.

**MARK:** I'm Mark, an AI-generated presenter.

You'll learn how to find the first person in the queue, how to decide safely whether to end their session, and how to stop it happening again next week. We checked the main facts against the Oracle Database nineteen c documentation, so read the pages for your own version.

## Part 2 (238 words, about 1.6 min)

### Slow or blocked?

**MARK:** When a session changes a row, Oracle locks that row. The lock stays until the session ends its transaction. It either commits, which keeps the change, or it rolls back, which undoes it.

If a second session wants to change the same row, it waits. By default, it waits with no time limit. No error, no message. Just a screen that won't move.

Slow feels different. Many users often notice it, the processor or the disks are busy, and the statement finishes in the end. Blocked is felt by the people who change the same rows. It ends only when the holder lets go.

And reading is different again. In Oracle, a normal query doesn't wait for a writer, and a writer doesn't wait for a reader. So if a plain report hangs, look first for a slow plan, and not for a lock.

### The queue has a front

**MARK:** Here's an invented queue. Session one four oh waits for one two five. One two five waits for one one two. And one one two waits for session one oh one.

It's tempting to end the nearest one. Say you end one two five. Its user loses work. One one two is still waiting. At best, one person can go on.

The one to look at is one oh one. It's idle, and it holds the lock. A fifth session waits for it directly as well. So one idle session is stopping four others.

## Part 3 (275 words, about 1.8 min)

### Let Oracle find the front

**MARK:** You don't have to follow the chain by hand. Oracle works out the end of it for you, in a column called final blocking session.

There's a second column beside it, with a status. Trust the answer only when that status says "valid". The article has the query. It shows who's waiting, for whom, and for how long.

It also shows the wait event, which is Oracle's name for the kind of wait. One kind means that two sessions want the same row, the same new unique key, or rows under the same bitmap index entry. Another means a lock on a whole table, and most often that comes from a foreign key without an index. We'll get to that.

If you run a cluster, one session can wait for a session on another server. So use the cluster view, and read the server numbers too. A session number alone isn't unique there.

### What's the blocker doing?

**MARK:** Now you've got the first blocker. Look at its status, because it tells you which story you're in.

"Active" means it's working right now. It's probably a long update or an import. Ask its owner how long it needs.

"Killed" means somebody has already ended it, and Oracle is undoing its work. Wait, and watch the number of undo records go down.

And "inactive", with an open transaction, is the classic one. Someone opened a record, changed it, and went for a sandwich. Inactive doesn't mean harmless. It only means that no statement is running at this moment.

The query also shows the last statement that the session ran. Be careful with it. It isn't always the one that took the lock.

## Part 4 (293 words, about 2.0 min)

### Before you end anything

**MARK:** Ending a session rolls back its open transaction. The person loses unsaved work. An import may stop in the middle of a file. So follow the same order, every time, especially when somebody is standing behind you.

Save the results of both queries. Find the person or the program that owns the session. Ask them to save, cancel or close. Pick up the phone before you pick up the command.

Then check how much work would be undone. The undo records show you. Twenty records are nothing. Twenty million mean a long rollback, and the locks stay until it's finished.

**CHALLENGER:** So killing it can be slower than waiting?

**MARK:** Yes. Undoing can take as long as doing. Sometimes it's quicker to let the job finish.

Then end it, or decide to wait, and write down who decided.

If the decision is to end it, that's a job for an administrator, with two choices. The first lets the current transaction finish, and then ends the session. That's kinder. But it's no help with an abandoned screen, because that transaction will never finish by itself. The second ends the session now, and rolls the work back. If there's no open transaction, the first one ends the session at once, just like the second. On a cluster, read the article's note about server numbers before you run either.

Check the session number and the serial number, twice. Oracle uses session numbers again. The serial number makes sure that you end the right one.

And never kill a session only because it says inactive. Web applications keep a pool of connections, and most of them are inactive most of the time. Never end Oracle's background processes, either. If you're not sure what a session is, stop, and ask.

## Part 5 (269 words, about 1.8 min)

### Where long locks come from

**MARK:** Ending a session solves today. For next week, look at four usual causes.

A screen that locks a record while the user thinks. Make the program lock and save in one short step, and check for changes made by others.

A big job in office hours, with one commit at the end. Move it to the night, or split it into parts that can restart. Split with care, though. A commit after every row is slow, and it leaves half a file behind when it fails. One site, or one day, is a sensible part. Record which parts are done.

A program that fails, and doesn't roll back. Always roll back in the error handling.

And your own programs shouldn't wait for ever. They can ask Oracle to wait five seconds for a lock, and then return an error. "Another user is editing this record" is much better than a frozen screen.

### The missing index

**MARK:** The fourth cause is that foreign key. A job line belongs to a job. Suppose the job number in the line table has no index. Now somebody deletes a job, changes its key, or merges rows into the job table. For that statement, Oracle needs a lock on the whole table of lines. People who are adding lines to completely different jobs can be blocked too.

The article has a query that lists foreign keys without a supporting index. The key columns must come first in that index, and their order among themselves doesn't matter. The query doesn't look at the type of index, and a bitmap index doesn't give the same protection. So check that yourself.

## Part 6 (158 words, about 1.1 min)

### Not every key needs one

**CHALLENGER:** So we create an index for every line in that list?

**MARK:** Not automatically. Oracle advises one almost always. The exception is a parent whose key never changes, and whose rows are never deleted. Start with the tables that really appeared in a table lock. And if it's a packaged application, ask the vendor before you add anything.

### A deadlock is something else

**MARK:** In a deadlock, two sessions each hold what the other one needs. Waiting would never end. Oracle notices that by itself, and stops one of the statements with an error. It undoes only that statement, not the whole transaction. So the program should then normally roll back, and try again.

It usually comes from two programs that change the same tables in a different order. Agree one order for everybody. For example, the job first, and the lines second. Your administrator can find the details in a trace file on the server. The two statements in it show you the order.

## Part 7 (138 words, about 0.9 min)

### Tomorrow morning

**MARK:** Tomorrow morning, before anything freezes, try the first query on a test system. Find out who has the right to run it, and who may decide to end a session. It's a much nicer conversation on a quiet day.

And from now on, keep one line for each event. When it started, how long it lasted, which program held the lock, and what ended it. The program, please, and not a person to blame. After a month, you'll see the same import, the same screen, or the same hour. Repair that one first.

### Close

**MARK:** All the queries are in the article on the SCAITECHS website.

**NARRATION:** Thanks for watching. The sessions and events were invented. Only the index query was tested, on small copies in another database, so try every statement on your own release, on a test system first.
