# Maximo Data on Databricks: Connectors and Lakehouse Patterns: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks" (written as spoken below); DB2 = "D B two"; JDBC = "J D B C"; Oracle and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1426. Estimated runtime at 150 wpm: 9:30 plus a 20 s end card.

## Part 1 (90 words, about 0.6 min)

### Hook

**NARRATION:** You open eight connections to copy a big Maximo table faster. Seven of them can sit there with nothing to do, while the eighth reads every single row.

You'll see no error. Just a slow job, and one wrong number in the settings.

**MEI:** I'm Mei, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

You'll learn which routes lead from your Maximo database into Databricks, how to load without hurting the live system, and how to keep one clean version of every record.

## Part 2 (299 words, about 2.0 min)

### The engine decides

**MEI:** Databricks is a data platform built on Apache Spark. It keeps tables as open files in cloud storage, and controls who reads them through a catalogue called Unity Catalog.

Maximo Manage keeps its data in DB2, Oracle or SQL SERVER. And that's your first fork in the road, because the three don't get the same connectors.

What follows is what Databricks listed in December 2026. Check the page again on the day you decide.

The first route is Lakeflow Connect, the managed one. For SQL SERVER it can follow the changes in the database. For Oracle, that kind of connector is in beta.

It also has a simpler kind, which reads Oracle or SQL SERVER on a schedule and follows one column that only grows.

DB2 is on neither list.

The second route is query federation. Databricks sends your question to the source, live. It's handy for a first look at Oracle or SQL SERVER. Again, not DB2.

The third is Spark with JDBC, the standard way for a program to talk to a database. It works with all three, if you bring the driver. For DB2, look here first.

And the fourth is files. If you already have a tool that copies data, let it write files, and let Databricks load each new file once.

**CHALLENGER:** Federation sounds perfect. No copy, always fresh. Why not put the dashboard on it?

**MEI:** Because the Maximo database still does the reading. Every page view becomes a query on the system your technicians are using.

Never point a live dashboard at production that way. Use a replica, or copy the data.

One surprise about replicas, though. The connectors that follow changes need the primary database. Databricks says they don't work on a read replica. So have that talk with your database team early.

## Part 3 (200 words, about 1.3 min)

### Eight connections, one worker

**MEI:** Let's go back to those eight connections.

One connection reads a large table slowly. So Spark can open several, and give each one a range of a number column. You supply the column, the lowest value, the highest value, and how many ranges.

Here's an invented example. A status history table has eight million rows. The IDs run from seventy million to eighty million, because the system is old and the counter has been busy.

Somebody types zero as the lower limit. It looks harmless. Zero usually does.

Spark now cuts zero to eighty million into eight equal ranges. The first seven end before the data starts. All eight million rows fall into the last one.

Change the lower limit to seventy million, with the IDs spread evenly, and each connection reads about one million rows. Same table, same eight connections.

Here's the part that catches people. Those two limits don't filter anything. They only decide where the ranges are cut. So ask the table for its real lowest and highest ID first, and use those.

And eight isn't a target. Agree the number with the database team. On a live system, four at night may be the right answer.

## Part 4 (354 words, about 2.4 min)

### Every version, then one truth

**MEI:** The data has arrived. Now you need to make sense of it.

Databricks describes three layers. Bronze is raw. Silver is cleaned. Gold is ready for reports.

For a work order, bronze holds every version that ever arrived, never changed. Silver holds one row, the latest. Gold holds the facts your readers use.

The step from bronze to silver needs the most care, because the same work order arrives again and again.

You do it with a merge. A merge updates the rows that exist, and inserts the rows that don't. Three details make it safe.

First, remove duplicates before you merge. If two versions of one record try to update the same row, the merge fails.

Second, compare the row stamp. That's a value Maximo changes each time a row is written. Update only when the arriving version is newer. Then an old file, loaded again by accident, changes nothing.

Third, match on the unique ID. A work order number can repeat at different sites, so the number alone will marry two strangers.

**CHALLENGER:** A row stamp is just a number. What can go wrong there?

**MEI:** It may not be a number. The type differs between database engines. If it's stored as text, nine hundred and ninety-nine sorts after one thousand, and a load that follows it can skip rows.

So check the type in your own database, and convert it to a number in the extract.

### Seven rows are enough

**MEI:** You can test all this on seven rows. The script with the article does exactly that, with invented data.

Work order one thousand and one at the North site arrives three times. At the South site, the same number arrives once. Another job arrives twice, as an exact copy. And one more arrives once.

Seven versions go in. Four rows come out. Three are active, with seven and a quarter hours of labour. One is marked as deleted.

Run the merge a second time, and nothing changes. That's the test to insist on.

We ran that logic on a small free database called Duck D B. It's untested on Databricks itself, so use a development schema first.

## Part 5 (177 words, about 1.2 min)

### The rows that vanish

**MEI:** One of those four rows was marked as deleted. How did we know?

A load that follows the row stamp never sees a deletion. The row is gone, so it has no stamp to follow. It simply stops calling.

So once a week, load the changes first. Then extract only the keys from Maximo, and compare. Whatever is missing, mark as deleted. Don't remove it.

And build in a brake. Suppose the key extract fails halfway. It returns a short list, and a trusting script marks half your history as deleted.

Set a limit. For example, stop if the list is one per cent shorter than last week.

### History that expires

**MEI:** There's a second way to lose the past. Databricks tables can show you earlier versions, and it's tempting to call that an archive.

It isn't one. A command called vacuum removes old files. In December 2026, the default was to keep them for seven days. On managed tables in Unity Catalog, it can even run by itself.

If you need a version, keep it as a row in bronze.

## Part 6 (156 words, about 1.0 min)

### Two more mistakes

**MEI:** Two more mistakes, and then your to-do list.

The first is security. In Maximo, security groups limit what each person sees. The copy has no such limit until you build one.

Unity Catalog can filter rows by site, with a small function on the table. Test it with a real user from each group, not with an administrator. Administrators see everything, so their tests always look wonderful.

And leave names, phone numbers and labour rates out, unless a report truly needs them.

The second mistake is freshness nobody asked for. In another invented case, a trial copied ten tables every five minutes. Each run took three minutes. So the compute was busy for thirty-six minutes of every hour, day and night.

The reports were read once, at eight in the morning.

One nightly run of twenty-five minutes replaced two hundred and eighty-eight runs. Compute time fell from eight hundred and sixty-four minutes a day to twenty-five.

## Part 7 (150 words, about 1.0 min)

### Tomorrow morning

**MEI:** So, tomorrow morning, four small things.

Write down your database engine and its version, and find it on the Databricks connector page.

Ask for a read-only account, on a replica if you're using JDBC, and keep the password in a secret store.

Look up the data type of the row stamp.

And ask your report readers what time they actually look. That answer may be worth more than any tuning.

Then load one table. Compare the counts and the hours with Maximo, every time it runs.

### Close

**MEI:** The engine chooses the route. The real lowest and highest IDs keep every connection busy. And a merge you can safely run twice lets you sleep at night.

The script, the queries and the checklist are with the article on the Sky Tecks website.

**NARRATION:** Thanks for watching. The figures in the examples were invented, and connector lists change, so check yours before you build.
