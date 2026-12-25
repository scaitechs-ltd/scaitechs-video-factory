# The System Is Frozen: Find the Session That Blocks the Others: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; SQL = "sequel"; SQL SERVER = "sequel server". Read at about 150 words a minute.

Spoken words: 1452. Estimated runtime at 150 wpm: 9:41 plus a 20 s end card.

## Part 1 (89 words, about 0.6 min)

### Hook

**NARRATION:** Twenty people say that the application hangs. The server is almost idle.

Somebody is holding a door shut, and it may be a person who isn't even at their desk.

**MEI:** I'm Mei, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. The sessions and the numbers are invented.

You'll learn how to find the one session at the start of the line, what to do in the next five minutes, and how to stop the same call from coming back next week.

## Part 2 (188 words, about 1.3 min)

### Frozen, but not busy

**MEI:** A database protects data with locks. While one session changes a record, another session that needs the same record waits. This is called blocking. It's normal, and it usually lasts a few milliseconds.

It becomes a problem when the first session doesn't finish. Others wait for it. Then more sessions wait for those. To the users, the whole system is frozen. To the server, almost nothing is happening.

So before you do anything, ask which problem you have.

If the server is busy, and everybody is a little slower, the system is slow. Look for the heaviest queries.

If the server is quiet, and some people hang completely, think of blocking. Look for the first session.

And there's a third case, the deadlock. Two sessions wait for each other, so neither can finish. SQL SERVER notices that by itself. It cancels one of them, with error twelve oh five, and the other continues. For that one, correct the order of the work in the code.

Blocking has no such end. It can last until somebody acts. So for the next few minutes, we'll be the ones who act.

## Part 3 (259 words, about 1.7 min)

### Follow the line

**MEI:** SQL SERVER will tell you who waits for whom. But there's a trap. It shows only the next session in the line, not the first one.

Imagine four sessions. Ninety-five waits for ninety. Ninety waits for eighty-one. Eighty-one waits for seventy-two. And seventy-two has some unfinished work open, and is doing nothing at all.

If you end session ninety-five, the line stays. If you end ninety, it still stays. You've only annoyed two people. When seventy-two finishes, everything starts to move.

The article has a query that follows every line back to its start. It only reads, so you can run it during the problem.

In our example it finds two lines. At the start of the first is session seventy-two, with five sessions waiting behind it. The longest has waited four hundred and twelve seconds, almost seven minutes. The second line has one session, and it has waited eight seconds. The session at its start is running, so it may simply be busy.

You know which one to look at.

### Asleep, with the key in its pocket

**MEI:** The status of session seventy-two is "sleeping". It runs nothing. But it still has an open transaction, and so it keeps its locks.

A second small query shows the last statement that it sent. Be careful with it. It's the last command, and not always the one that took the lock.

One more thing, and please do it before you need it. To see other people's sessions, you need a special right from your administrator. Without it, you may see only your own session, and everything looks fine.

## Part 4 (238 words, about 1.6 min)

### Decide by the state

**MEI:** You've found the first session. Save the result before you touch anything. When the line is gone, the evidence is gone too.

Now look at what the session is doing.

If it's sleeping with an open transaction, it won't finish by itself. Call the user, or the owner of the program. If nobody can close it, end it.

If it's running, perhaps a long report or an update, it will finish in the end. Ask how much is left. End it only if the wait is worse.

And if it's rolling back, it's undoing its own work. Wait. Don't end it again, and don't restart the server.

A database administrator can end a session, with a command called KILL. SQL SERVER then undoes the unfinished work, so that user loses what wasn't saved. If the session changed data for an hour, the undo can also take an hour, or more.

Check the session number again, just before. When a session closes, its number can go to a new connection. You don't want to end an innocent one.

**CHALLENGER:** Twenty people are waiting. Isn't a restart faster?

**MEI:** Rarely. When the server comes back, it still has to undo the unfinished work, and the database may stay closed until then. There's an option since SQL SERVER 2019, called Accelerated Database Recovery, that makes this much shorter. Check now whether your database uses it, not at half past four on a Friday.

## Part 5 (288 words, about 1.9 min)

### Four usual causes

**MEI:** If you end the session and close the ticket, the same call comes back. So correct the cause. There are four usual ones.

The first is an error with no rollback. When a program stops waiting for a query, SQL SERVER cancels the query, but it leaves the transaction open. The program must roll it back.

For your own procedures, there's a setting that makes SQL SERVER roll back by itself after most run-time errors. Test it first, because the statements after the error no longer run.

The second is a forgotten query window. Somebody changed a record by hand, and didn't commit. A read-only login helps, and so does the habit of committing at once.

The third is one huge update in the middle of the day. Split it into small parts, or run it at night.

The fourth is a long report on the live tables. Move it, or let readers use row versions. We'll come to that in a moment.

And look for a missing index, too. An update that can't find its rows quickly must read many others on the way. It takes longer, and it may lock more than it needs. So look at the plan of the first statement before you blame its author.

### Fridays at half past four

**MEI:** Here's an invented story. On most Fridays, the help desk couldn't save jobs for ten minutes. A restart of the application helped, so nobody looked further.

Then somebody collected reports. Each time, the first session was the same. It was a query tool on one desk. Its owner corrected a few records before the weekend, and forgot to commit.

Now that person has a small approved script that commits by itself, and a read-only login for everything else.

## Part 6 (253 words, about 1.7 min)

### Let readers pass

**MEI:** By default, on SQL SERVER, a reader waits for a writer. A database option changes this. The reader gets the last saved version of the row, and doesn't wait. Two writers of the same row still wait for each other.

It can remove much of the blocking between reports and daily work. But it changes the whole database, so treat it as a project.

Ask the vendor of the application whether they support it. Test any code that reads a value and then decides, such as "is there enough stock?" It may now read an older version. Plan space for the old versions. And plan a short stop for the change. During the change, no other connection may be active in the database.

**CHALLENGER:** Can't we just add the NOLOCK hint to our reports?

**MEI:** Please don't add it everywhere. The query then ignores other people's locks. It can return values that are never saved, count a row twice, or miss one. A total that's wrong without any error is worse than a report that waits.

### While you sleep

**MEI:** Blocking often ends before anybody looks. SQL SERVER can report each task that waits longer than a time you choose, for example twenty seconds. Microsoft's own rule is five seconds or more.

This is off by default. And the option alone stores nothing. Your administrator also needs something to collect the reports.

Then set an alert for when a line lasts too long. And once a month, look at the first sessions together, and give each cause an owner.

## Part 7 (137 words, about 0.9 min)

### Tomorrow morning

**MEI:** Tomorrow morning, when nothing is wrong, run the query once on a test system. See if you have the right to look at other sessions. If you see only yourself, ask your administrator.

Then put a short list near the phone. Save the result. Find the first session. Call its owner. Check the number again. Write down the statement, the program and the time. And give the cause to somebody who can correct it.

### Close

**MEI:** So when everybody is waiting, don't look for the person who shouts. Look for the one who's silent.

The query is with the article on the SCAITECHS website. Its logic was tested on SQLite, not on a live SQL SERVER.

**NARRATION:** Thanks for watching. The sessions, times and the Friday story were invented. Try the queries on your own release before you need them.
