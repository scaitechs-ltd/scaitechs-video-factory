# DB2 Slow After a Big Load? Statistics First, Reorg Second: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; SQL = "sequel"; RUNSTATS = "run stats"; REORG = "ree org"; REORGCHK = "ree org check"; DBA = "D B A"; IBM = "I B M"; UNIX = "you nix". Read at about 150 words a minute.

Spoken words: 1447. Estimated runtime at 150 wpm: 9:39 plus a 20 s end card.

## Part 1 (97 words, about 0.6 min)
### Hook

**NARRATION:** A team loads one and a half million job lines. The next day, the list screen is slow. So they reorganise the table. Three nights in a row.

And nothing improves.

**MARK:** I'm Mark, an AI-generated presenter.

The team is invented, and I feel for them anyway. They did a lot of careful work on the wrong problem. By the end of this film, you'll know how to check whether DB2 is working with old numbers, how to refresh them, and when a table really needs a reorganisation. It's general information, and the sources are in the article.

## Part 2 (244 words, about 1.6 min)
### Numbers from yesterday

**MARK:** Before DB2 runs a query, it chooses a route. Which index, which join, which table first. It doesn't count the rows at that moment. It reads statistics: a set of numbers, saved the last time somebody collected them.

After a big load, those numbers can be wrong. A table that had four thousand rows now has four million. The plan still fits four thousand. Nothing is broken, and no error appears. The query is only slow.

It's like planning a dinner with last year's guest list.

### Two jobs, two problems

**MARK:** Two maintenance jobs get mixed up here.

The first is RUNSTATS. It refreshes the numbers. It reads rows, moves nothing, and usually runs while people work. After a load, it's your first step.

The second is REORG. It rebuilds the storage, and puts rows back in order. It needs space, log and a plan. Do it only when a check asks for it.

Everything here is about DB2 for Linux, UNIX and Windows. DB2 on the mainframe, and on IBM i, have other commands.

### How old are they?

**MARK:** DB2's own catalog tells you how many rows it believes a table has, and when the statistics were last collected. If the row count is minus one, nobody has ever collected any.

DB2 also counts the rows that changed since the last RUNSTATS. Put the two together, and you get a short list. The query is in the article, and it only reads. Tables with no statistics come first, because they need you most.

## Part 3 (286 words, about 1.9 min)
### Reading the list

**MARK:** Here's an invented result. The table of job lines has no statistics at all. The job table has four hundred thousand rows, and two hundred and sixty thousand of them changed. That's sixty-five per cent, so it's stale. The status log changed by two per cent. That one is fine.

**CHALLENGER:** So below ten per cent, I can forget about it?

**MARK:** No. Ten per cent is our starting point, not an IBM rule, and a small change can matter. Suppose a load brings only one per cent of new rows, but all of them carry this month's date. A query for this month may be planned as if it finds nothing.

There are other gaps too. After a table is emptied with a truncate, the counter shows minus one until somebody runs RUNSTATS. The query gives those tables their own verdict. A table can also be missing from the list, for example when nobody has used it since a restart. And the counter may leave out rows that came in with the load utility.

So after a planned load, run RUNSTATS, whatever the verdict says. IBM recommends it after every use of the load utility that didn't collect statistics itself.

### One good command

**MARK:** The article has the full command. Three choices in it are worth understanding.

It records the most common values, so DB2 knows that one status covers most rows, and another covers only a few. It covers every index, from a sample, which keeps the extra work down. And it lets people change rows while it runs.

It still reads a lot of data. So run it after the load, and before the users arrive. For a very large table, ask your DBA about reading only a part.

## Part 4 (212 words, about 1.4 min)
### Old plans can survive

**MARK:** You've refreshed the numbers, and one screen is still slow. What now?

New numbers don't change every old plan. Some SQL is fixed, for example inside a stored procedure. It keeps its plan in a package until somebody rebinds that package. Other statements can come from a cache for a time. So measure again, with a fresh run.

After every big load, then, the order is this. Load the data. Compare the row counts, to check that everything arrived. Run RUNSTATS on every loaded table. That's the step people forget. Rebind the packages. Then time three queries that you know well, and write the times in the load log.

### Doesn't DB2 do this by itself?

**MARK:** It can. DB2 has automatic statistics, controlled by four settings. They depend on each other, like switches in one line. If a higher one is off, the lower ones do nothing. So check all four.

It's a good safety net. But it doesn't know your timetable. Say your load ends at five forty, and the first user arrives at six. The automatic job can't promise to finish in those twenty minutes. So make RUNSTATS the last step of the load itself.

Automatic reorganisation is a separate switch. Leave that decision to your DBA, because a reorganisation at the wrong hour can disturb users.

## Part 5 (261 words, about 1.7 min)
### When the table is really untidy

**MARK:** So when is REORG the right answer?

Rows move over time. An update makes a row longer, and it no longer fits on its page. DB2 puts it somewhere else, and leaves a pointer. That's an overflow record, and each one can cost an extra read. Deleted rows leave empty space behind as well.

A check called REORGCHK compares each table and index with a set of formulas, and puts a star on the ones to look at.

Be careful with its default. If you don't ask for the current statistics, it collects new ones first. On a large schema, at ten in the morning, that isn't the quiet check you expected.

And a star is a question, not an order. IBM itself says to look first at whether the problem touches your work. Stars about row order are often normal. Rows can follow the order of only one index, so a table with five indexes will usually collect a few. And for very small tables, the check never recommends a reorganisation of the table.

One formula is easy to do by hand. Overflow records should be below five per cent of the rows. In our example, the table of parts has fifty thousand rows, and nine thousand overflow records. That's eighteen per cent. Its statistics are fresh. So this table needs REORG, not RUNSTATS.

The job table has twelve hundred overflow records in four hundred thousand rows. That's nought point three per cent. A REORG there would solve nothing. But its statistics are old, so repeat the check after RUNSTATS.

## Part 6 (189 words, about 1.3 min)
### Two ways to reorganise

**MARK:** If a table does need it, choose the way with your DBA.

The classic way builds a new copy of the table. It needs room for that copy. People can read at most, and for the last part they're blocked. The indexes are rebuilt at the end.

The other way works in place. It moves rows in small steps, while people read and write. It needs log space and more time, and you handle the indexes separately.

**CHALLENGER:** In place, then, and nobody notices anything?

**MARK:** Nearly. At the end, DB2 blocks changes while it gives back the empty pages. There's an option that avoids this, but then the table keeps its size.

And there's a small trap. The in-place command returns at once, and the work goes on in the background. "Command completed" doesn't mean "table finished". Follow its progress, and run RUNSTATS only when it's done. IBM also advises you to reorganise the indexes afterwards, as a separate step.

For our table of parts, there's a lighter way. When only the overflow formula has a star, IBM suggests an option that repairs those records, and leaves the rest alone.

## Part 7 (158 words, about 1.1 min)
### The fourth night

**MARK:** Remember our team, and their three nights? The new table had no statistics. A tidy table with no numbers still gets a poor plan. One RUNSTATS and a rebind brought the screen back. Now both are the last step of their load.

So tomorrow, find your last big load. Check whether the statistics of those tables are newer than the load. If they aren't, you know what to discuss with your DBA. And if a supplier owns the application, read its maintenance advice first.

### Close

**MARK:** Refresh the numbers first. Move the furniture second, and only if somebody is falling over it.

The article on the SCAITECHS website has every command. We tested the logic of the query on DuckDB, and ran nothing on a DB2 server. The commands and limits come from IBM's manuals for version eleven point five.

**NARRATION:** The team, tables and figures were invented. Try everything on your own test system, and on your own release, first.
