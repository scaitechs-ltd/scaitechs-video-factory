# Migration Tests by Source and Target: What to Check, and Which Tool Fits: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 587. Estimated runtime at 150 wpm: 3:55 plus a 20 s end card.

## Part 1 (178 words, about 1.2 min)

### Hook

**NARRATION:** You buy a new smoke alarm, and you fix it to the ceiling. It's silent all week. So is the house safe, or is the alarm broken? There's one way to know. Press the test button.

**ADA:** I'm Ada, an AI-generated presenter. The examples and the data are invented. SCAITECHS is independent, and isn't affiliated with the vendors named here.

A tool that compares two databases is like that alarm. So here's the message. Before you trust a comparison tool, damage some data on purpose, and see if the tool finds it.

### Know your surprises

**ADA:** Start with one question. Does the database engine change?

If it stays the same, the values usually arrive as they were. Test the versions, the rights, the settings and the sort order.

If it changes, each value is converted, and each routine is rewritten. ORACLE stores an empty text as NULL, which means no value. PostgreSQL keeps the two apart. Or move from SQL SERVER to Azure SQL Database, and the server clock always shows UTC. So test your night jobs, and every filter that says today.

## Part 2 (225 words, about 1.5 min)

### The fingerprint

**ADA:** One check works in every combination, if you write it with care. It's called a fingerprint. Turn each row into one text, with fixed rules. Calculate a hash from that text. Then add up the hashes, and compare the number on both sides. An equal number is very strong evidence, but it isn't a mathematical proof.

The article has this query for PostgreSQL and for MySQL. We ran both on ten thousand invented rows. For a correct copy, the two fingerprints were equal. Then we damaged sixty-eight rows. The row count and the money still agreed. The fingerprint didn't.

The query only reads, but it reads the whole table. So run it on a large table outside working hours, or on a restored copy.

### A fair trial

**ADA:** Then we gave the same rows to a tool, Reladiff, version 0.6.0. It found all sixty-eight damaged rows, and no others. Well done!

It needed one setting. Our first run stopped with an error while it sorted the results, because a note was text on one side, and NULL on the other. With the option for unsorted results, the run was complete.

That was one version, one pair of databases and one small data set. So it's no verdict on the tool. It shows why a trial is worth an hour. You learn the settings before your project depends on them.

## Part 3 (184 words, about 1.2 min)

### Four steps

**ADA:** Here's your own test button, in four steps.

One. Copy a small table to the target. Two. Damage ten rows in that copy. Move an hour, cut a text, remove a row, set a value to NULL. Three. Run the tool. Four. Did it report all ten, and nothing else? If it found nine, you know its limit in time.

### Choose with care

**ADA:** Check that the tool fits your databases, and that it's still alive. Data-diff, for example, hasn't been developed since May 2024. Reladiff is a fork of it, but its package has no part for SQL SERVER or DB2. We checked this on the twenty-fourth of December 2026.

Read the conditions too. No licence fee for a tool doesn't mean no cost, and your database licences still apply. Some tools also write to the source, so ask your database administrator first.

### Close

**ADA:** The article on the SCAITECHS website compares the tools, and says what we couldn't confirm.

Press the test button first. Then trust the silence.

**NARRATION:** This is general information, not advice. Try every query and every tool on a copy of your own data first.
