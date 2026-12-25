# DB2 Migration Tools: Which One to Use, and a Six-Week Pilot to Prove It: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; PL = "P L"; HADR = "H A D R"; RDS = "R D S"; AIX = "A I X"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 563. Estimated runtime at 150 wpm: 3:45 plus a 20 s end card.

## Part 1 (173 words, about 1.2 min)

### Hook

**NARRATION:** A bakery moves its orders to a new system over the weekend. Every old order is there. The count is perfect! On Monday morning, the first customer orders a birthday cake, and the system says no. That order number already exists.

**ADA:** I'm Ada, an AI-generated presenter. The bakery is an invented example. SCAITECHS is independent, and isn't affiliated with IBM, Amazon, Microsoft or the other suppliers in this film.

What happened? The old orders kept their numbers, but the counter for new orders still stood at one. A row count can't show you that.

So here's the message. Choose the tool from three facts, and then prove your choice with a small, hard pilot.

### Three facts

**ADA:** This is about DB2 for Linux, UNIX and Windows. We didn't run the DB2 commands from the article on a DB2 server, so test each one on a copy first.

Fact one: which platform do you leave, and which one do you join? Fact two: does the engine stay the same? Fact three: how long can the system stop?

## Part 2 (185 words, about 1.2 min)

### Match the tool

**ADA:** From Linux to Linux, with a free weekend, start with backup and restore. The tables, the SQL code and the rights travel together. But some things stay behind, such as system users, and the libraries of external routines.

If you have only minutes, look at HADR. That's DB2's own way to keep a standby copy in step. As a rule, both sides need the same release and the same operating system, so it's a way to move to your own DB2 server.

From AIX or Windows to Linux, the backup usually doesn't fit. So you move the definitions first, and then the data.

And a converter is only for a new engine. It gives you a first draft and a list of errors. It doesn't prove that the result is the same.

### After the load

**ADA:** When the data is in, the work isn't finished. Check the constraints. Reset the counters above the highest key. Refresh the statistics, or good queries can become slow.

Then insert one test row in every table that has its own counter, and roll it back. That test would have saved the birthday cake.

## Part 3 (205 words, about 1.4 min)

### The pilot

**ADA:** Now, prove it. An example pilot takes six weeks, with one small schema and one hard routine. An easy pilot teaches you nothing.

Write the exit rules before you start. The data agrees. The code gives the same result on both sides, for good input and for bad input. The slowest batch stays inside its limit. And the way back works, because you've tried it.

Freeze the code of the pilot, too. If it changes on one side, you're comparing two different programs.

### Dates and costs

**ADA:** Keep an eye on the calendar. IBM ends base support for DB2 11.5 on the thirtieth of April, 2027. Extended support runs until 2031, on terms to ask IBM for. So fix your target version now.

The DB2 tools come with DB2, and several converters are free. The server, the storage and the people are not. Ask IBM or your reseller which licence you need, also for a test, and for the weeks when both systems run.

### Close

**ADA:** The tool table and the pilot plan are in the article on the SCAITECHS website.

Matching counts are a good start. A successful Monday is the real test.

**NARRATION:** This is general information, not advice. Check the rules and the licence terms for your own version.
