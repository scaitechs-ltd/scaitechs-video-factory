# Measure Your DB2 Code Before You Move It: A Read-Only Inventory: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; PL = "P L"; HADR = "H A D R"; RDS = "R D S"; AIX = "A I X"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 546. Estimated runtime at 150 wpm: 3:38 plus a 20 s end card.

## Part 1 (201 words, about 1.3 min)

### Hook

**NARRATION:** Two flats have exactly the same floor space. One is almost empty. The other has a piano, a big fish tank, and forty boxes that nobody has opened for years. Would you pay the same price to move them? Of course not! But people still estimate a database move from its size.

**ADA:** I'm Ada, an AI-generated presenter. The flats are an invented example, and so are the numbers in this film. SCAITECHS is independent, and isn't affiliated with IBM or Amazon.

Here's the message. Before you move a DB2 database, count the code, and not only the gigabytes.

### Read this first

**ADA:** With the article, you can download a SQL file and a workbook, free of charge. The file only reads. It creates nothing, and it changes nothing.

But there's something you must know. We have not run this file on a DB2 server. We checked the statements on PostgreSQL, with a small stand-in catalogue. That doesn't prove the DB2 column names, or the DB2 syntax. So run the file on a test copy first, on the same DB2 release as production.

It's written for DB2 on Linux, UNIX and Windows, version 11.1 and later. It doesn't run on the mainframe, or on IBM i.

## Part 2 (159 words, about 1.1 min)

### What is there

**ADA:** Your inventory answers three questions.

First, what is there? Look at procedures, functions and triggers. Look closely at external routines. For those, the database knows only a name, and the real program lives somewhere else. Find the source early.

If a section of the file fails, write a question mark. Never write zero. An error is not a zero.

### What still runs

**ADA:** Second, what still runs? DB2 can list the routines that it saw running. But be careful, because that list has traps.

Routine data isn't collected by default. A DBA has to decide to turn the collection on, because it's a change. The counters also start again after a restart. And DB2 doesn't monitor some small functions as routines.

So picture an invented team. They drop eighty procedures that weren't in the list. In January, the year-end closing stops. The better way is to collect across a month end and a year end, ask the owner, and rename before you remove.

## Part 3 (186 words, about 1.2 min)

### What it means

**ADA:** Third, what does it mean in hours? Type your counts into the workbook, and compare staying on DB2 with changing to another engine.

In our invented example, forty large routines cost more than three hundred small and medium ones. So read the largest routines first.

And remember that the hours are only a guess until you measure them. Convert ten real routines in a pilot, and then type in the hours that you measured.

### Limits

**ADA:** This estimate leaves out the data, the applications, the reports, the performance work and the final switch. Say so on page one of your proposal.

Scripts and scheduled jobs outside the database aren't in the count either. And keep the output internal, because it shows names of users, servers and applications.

The files are free, but the time isn't. You'll need a DBA, and the people who know the code.

### Close

**ADA:** The SQL file, the workbook and the steps are in the article on the SCAITECHS website.

Don't weigh the boxes. Open them.

**NARRATION:** This is general information, not advice. Test the file on a copy, and check the results with your own DBA.
