# A Small Reporting Store for MRI Evolution Exports: Refuse the Broken File: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; MRI read as letters; PostgreSQL = "Postgres Q L"; CSV read as letters. Read at about 150 words a minute.

Spoken words: 603. Estimated runtime at 150 wpm: 4:01 plus a 20 s end card.

## Part 1 (163 words, about 1.1 min)

### Hook

**NARRATION:** This morning's file should have twenty-one tasks. Only thirteen arrived. Your dashboard doesn't complain. It draws a neat chart, and eight tasks have quietly disappeared.

**ADA:** I'm Ada, an AI-generated presenter. The files and tasks in this film are invented. SCAITECHS is independent, and isn't affiliated with MRI Software or with the makers of the tools I name.

Here's the message. Don't point a dashboard straight at a daily export. Put a small database in between, and let it refuse a broken file.

We call it a reporting store. It keeps each file as it arrived, checks it, and shows only a file that passed.

### Permission first

**ADA:** But first, settle the right to copy. PostgreSQL has no licence fee, but that says nothing about your data. Your MRI contract decides whether you may copy it, who may read it, and by which route. Ask in writing, and don't build on real data before the answer. If the data belongs to a client, ask the client too.

## Part 2 (226 words, about 1.5 min)

### Four steps

**ADA:** Then, four steps.

Number one. Agree the file, like a contract. What does one row mean? How are dates written? When is the file complete? And how many rows did the sender count? MRI's public listing says that grids export to CSV or Excel. It doesn't say whether an export can run on a schedule, so ask. And prefer CSV, because Excel can change dates and remove zeros when somebody opens and saves the file.

Number two. Keep the rows exactly as delivered, as plain text. A wrong date then becomes a line in a report, not a load that stops at two in the morning.

Number three. Check the file before anyone sees it. Does the row count match? Is a task reference empty, or repeated? Can every date be read? If one check fails, the file is rejected, and readers still see the last good file, with its own date and time.

Number four. Give the dashboard its own account, which can only read the finished views.

### What the test showed

**ADA:** The article has the SQL for this. We ran it on PostgreSQL sixteen, with four small invented files. Two were published. The short file was refused, and so was one with a repeated task and an impossible date.

To be clear, we didn't run it on data from MRI Evolution. So test it on a copy first.

## Part 3 (214 words, about 1.4 min)

### Compare with the screen

**ADA:** Now, a file can pass every check and still be the wrong file. A wrong filter gives you a perfect list of the wrong tasks.

So read a number on the screen of MRI Evolution, at almost the same time as the export, and compare. In our invented test, one site had six open tasks on the screen, and five in the store. The reason? A new status that nobody had added to the map. Show those unmapped tasks on the page. Don't hide them.

### Owners and limits

**ADA:** Every part needs an owner. Who asks if the file came? Who asks if it passed? Who decides what "open" means? And who may read it?

Accept the limits too. This is yesterday's data. It's not for a live helpdesk, never for an emergency, and never for a safety decision. And while there's no licence fee for the database, there is work: a server, updates, backups, and time when a file fails.

### Close

**ADA:** Before your first real reader arrives, send a short file on purpose, and check that it's refused.

A good store isn't the one that always shows something new. It's the one that says no to a bad file.

**NARRATION:** This is general information, not advice. Check your own agreement, and your own figures, before you share a report.
