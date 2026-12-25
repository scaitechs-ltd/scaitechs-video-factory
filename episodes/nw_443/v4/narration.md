# Full, or Only Looks Full? ORACLE Tablespaces, Undo and Temporary Space: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; ORACLE read as a word ("Oracle"); ORA = "Ora"; SQL = "sequel"; GB = "gigabytes". Read at about 150 words a minute.

Spoken words: 1464. Estimated runtime at 150 wpm: 9:46 plus a 20 s end card.

## Part 1 (98 words, about 0.7 min)

### Hook

**NARRATION:** Two storage areas in the same database. One is a hundred per cent full. The other is seventy-four per cent full. Which one do you worry about?

The second one. The first may be perfectly healthy. The second has about four months to live.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, checked against the ORACLE Database nineteen c documentation in December 2026. The sources are in the article.

You'll learn what the three kinds of ORACLE space are for, which number to trust in each, and how to see a problem weeks before your users do.

## Part 2 (256 words, about 1.7 min)

### Three kinds of space

**MARK:** "The database is full" isn't one problem. ORACLE keeps its data in tablespaces. A tablespace is a named storage area, made of one or more files.

Three kinds matter to you. Data tablespaces hold tables and indexes. The question there is, when will it reach its limit?

Undo holds the earlier version of changed rows. The question is, does it keep enough history?

And temporary space holds the big sorts and joins that don't fit in memory. There you ask, which statement is using it?

So take one alert: ninety-five per cent used. For data, that's a warning. For the other two, it may mean nothing at all.

### Two percentages, one meeting

**MARK:** Now, a data file can be allowed to grow by itself, up to a maximum. So you get two percentages. One compares the used space with the files as they are today. The other compares it with the size they may reach.

Here's an invented example. The application data uses forty-six gigabytes. Its files are fifty, so it's ninety-two per cent full. But the files may grow to sixty-two. Against that limit, it's about seventy-four per cent.

Both numbers are true. Before a meeting about space, agree which one you all mean. Otherwise you'll have a very lively hour about nothing.

And there's a third limit, outside the database. Files may be allowed to grow to sixty-two gigabytes, on a disk with only ten left. So ask the infrastructure team for the free space too, and add up the limits of all the files that share that disk.

## Part 3 (249 words, about 1.7 min)

### The thirty-two gigabyte surprise

**MARK:** One detail catches many teams. In a normal tablespace, one file holds about four million blocks. With the common block size of eight kilobytes, that's just under thirty-two gigabytes.

So a file that's set to grow without a limit still stops there. The usual answer is to add another file. There's another type, called bigfile, with one file that can grow much larger. Check which type you have first.

### Watch the speed

**MARK:** Back to our two storage areas. The archive is full, at forty gigabytes of forty. But nobody writes to it any more. It isn't growing. Leave it in peace.

The application data was thirty-four gigabytes on the first of September, and forty-six on the first of December. That's twelve gigabytes in ninety-one days. Sixteen are left. At that speed, it reaches the limit in about a hundred and twenty-one days.

Then there's the index space. It's fuller, at eighty-four per cent. But it grew by less than half a gigabyte in the same time. It has more than eleven hundred days.

So the fuller one has more time. You can only see that if you keep the numbers. Save them once a week, with the date.

**CHALLENGER:** Can you really trust a forecast made from two numbers?

**MARK:** As a first guess, yes. As a promise, no. It's a straight line, and life isn't. A yearly import or a new interface changes the speed. So look at the forecast every month, and add the big loads you already know about by hand.

## Part 4 (240 words, about 1.6 min)

### The error tells you where to look

**MARK:** Users don't report a tablespace. They report a number. And the number tells you which space is involved.

ORA one six five three means a table can't grow. Ask whether the file hit its limit, or the disk is full.

ORA one five three six means the account used up its own quota. That's often a new account, where somebody forgot to set one.

ORA one six five two means a large operation ran out of space. It's usually the temporary kind, but building a big table or index can raise it for data too. So read the whole message, because it names the tablespace.

### Undo that looks full

**MARK:** Now undo, the one that causes false alarms.

When somebody changes a row, ORACLE writes the earlier version to undo. It needs that to roll a change back. It also needs it to show other users the data as it was when their query started.

After the commit, the old version stays for a while. Then it's written over. So a healthy undo tablespace is nearly always full of old versions that may be reused. On a simple percentage chart, health looks exactly like a crisis.

So don't ask how full it is. Ask for the state of the space. Expired space is free for reuse. Unexpired space is history that ORACLE would like to keep a little longer. Active space belongs to open changes, and can't be reused. The query is in the article.

## Part 5 (344 words, about 2.3 min)

### Snapshot too old

**MARK:** There's one undo error that report users know well. ORA one five five five, "snapshot too old".

Picture an invented report that starts at nine o'clock and runs for an hour. It has to show the data of nine o'clock. At twenty past nine, somebody changes a row. The old version goes to undo. At a quarter to ten, it's written over.

At ten, the report reaches that row, and the version it needs is gone. So ORACLE stops the report. That's annoying, but it's a good thing. It won't show you mixed data.

You have three answers, and the order matters.

First, make the report shorter. An hour is often a sign of a bad plan. Second, move it to a time with few changes, or to a copy for reporting. Third, give undo more room.

**CHALLENGER:** Why not just raise the retention setting and be done?

**MARK:** Because alone, it may change nothing. The setting only counts while there's enough space. With a fixed-size undo tablespace, even your exact release update matters.

And there's a stricter option, a guarantee. Then ORACLE never writes over history that's too young, even if people's changes fail because the space runs out. So look at the size, and at how much history was really kept.

Check your own code as well. A program that reads a table in a loop, and commits after every row, can cause this error to itself.

### The query that eats temporary space

**MARK:** Temporary space has its own trap. One report without a filter can take all of it, and then other people get the error.

The space goes back to a shared pool when the statement or the session ends. But the files don't shrink by themselves. They stay as large as on the worst day.

So look while the problem is happening. The article has a query that shows who's using the space now. Before you add files, read that statement. Often a join condition is missing, or somebody asked for ten years when they wanted ten days. More space would only help the wrong query run longer.

## Part 6 (133 words, about 0.9 min)

### Deleting isn't shrinking

**MARK:** Here's a classic. A team deletes half of a large table, and looks at the percentage. It hasn't moved.

The empty blocks still belong to that table. New rows in the same table can use them. Other tables can't.

If the table will fill up again, do nothing. It costs nothing and risks nothing. If it'll stay smaller, an administrator can shrink it in place, or move it and write it again.

Shrinking causes load while it runs. Moving needs space for the copy, and the indexes must be updated or rebuilt. Both are work for a quiet period, after a test. For a packaged application, read the vendor's rules first.

And dropped tables may still be there, in a recycle bin, taking up space. Ask the administrator to remove what nobody needs.

## Part 7 (144 words, about 1.0 min)

### Tomorrow morning

**MARK:** Tomorrow morning, start your own history. Save the used space and the limit for each tablespace, with today's date. Do it again next week, and you have your first speed.

After that, it's about fifteen minutes a month. List everything with less than ninety days left. Ninety is only a suggestion, so use the time your organisation needs to buy storage. Then write down who'll act, and by when.

### Close

**MARK:** So the next time a screen turns red, ask two things. Which kind of space is it, and how fast is it moving?

The queries and the monthly checklist are with the article on the SCAITECHS website.

**NARRATION:** Thanks for watching. The figures were invented. Only the first query and the forecast were tried, on small copies in SQLite. So test every query on your own release, on a test system, before you rely on it.
