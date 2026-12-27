# ETL and ELT Inside Databricks: Patterns That Stay Maintainable: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; ETL = "E T L"; ELT = "E L T"; CDC = "C D C"; DBT = "D B T". Read at about 150 words a minute.

Spoken words: 1633. Estimated runtime at 150 wpm: 10:53 plus a 20 s end card.

## Part 1 (114 words, about 0.8 min)

### Hook

**NARRATION:** Somebody corrects one formula, and wants to be sure. So they press "full refresh" for the whole pipeline. Three years of meter readings become thirty days.

**MEI:** I'm Mei, an AI-generated presenter.

That team is invented, but the button is real. And it shows a wider problem. Most Databricks pipelines are easy to build, and hard to change two years later.

You'll learn how to choose one pattern for each kind of source, where to put quality rules, how to test before you publish, and how to avoid the refresh that deletes history.

This film describes Azure Databricks. We read its documentation on the twenty-sixth of December 2026. So check the page for your cloud.

## Part 2 (246 words, about 1.6 min)

### Five rules

**MEI:** How do you build loads that somebody else can still change in two years? Follow five rules.

One. Load the raw data first, and keep it. Transform it afterwards, inside Databricks.

Two. Choose the pattern by how the source changes, not by habit.

Three. Where you can, declare the tables, and let the engine handle order and restarts.

Four. Write quality rules beside the table, with a decision for bad rows.

Five. Deploy from Git, with the same code for test and production.

**CHALLENGER:** Load first, transform later. So is ETL finished?

**MEI:** Not quite. Loading first is ELT, and in Databricks that's the usual form. But one case still speaks for ETL: data that must not arrive at all, such as names or medical notes. Remove or mask it before the load.

### Who does the housekeeping?

**MEI:** Every load needs the right order, a memory of what was already read, and a restart after a failure. You can write that yourself, or let a tool do it.

Databricks recommends Lakeflow pipelines for most new loads. You describe each table with a query, and the engine finds the order. Older texts call this product Delta Live Tables.

DBT suits a team that already has a DBT project. Notebooks are for unusual logic. Stored procedures are for SQL that you bring from a database.

All four can live in one workspace. But choose one default, and write down when an exception is allowed. Four styles in one team mean that nobody can replace anybody.

## Part 3 (146 words, about 1.0 min)

### One kind of table for each layer

**MEI:** Now give each layer one job. Bronze keeps the raw values. Silver cleans them, with types, quality rules and one row for each key. Gold serves the reports, with totals and joins.

You'll meet two kinds of table here. A streaming table reads each input row once. The name sounds like real time, but it also works for a nightly run. A materialized view stores the result of a query, and brings it up to date at each refresh.

The difference matters when a source row changes. A streaming table doesn't go back to rows that it has already written. A materialized view shows every change after the next refresh.

So use the first for data that only grows, and the second for totals and joins.

And put the raw load in its own pipeline. Then a failure on one side doesn't hold up the other.

## Part 4 (205 words, about 1.4 min)

### Ask one question about the source

**MEI:** Most trouble begins when a load assumes that the source only grows. So ask the owner of the source one question. Can an old row change or disappear?

If there are only new rows, append them. Watch out for the same row sent twice.

If changes come with a key, use the feature called AUTO CDC. It applies inserts, updates and deletes by key. You also name a column that gives the order. Then late or repeated changes lead to the same final row.

If you get a full copy every night, there's a version of AUTO CDC for snapshots. But first, a warning. Half a copy looks like deletes. A file that was cut in the middle says that thousands of records were deleted. So compare the number of rows with yesterday, before you apply the copy.

If only the last days are corrected, you can replace that period. But first, block the full refresh of that table, because it keeps only the period in the rule. With a rule of seven days, everything older is deleted.

And if any row can change, use a materialized view. The risk is the cost of a full rebuild.

The article has all five in one picture.

## Part 5 (256 words, about 1.7 min)

### Rules that people can see

**MEI:** In a pipeline, a quality rule is called an expectation. It has a name, a condition, and one of three reactions to a bad row.

Warn is the default. The row is counted, but it's still written to the table. Drop leaves the row out and counts it. Fail stops the update of that table, and somebody must act.

**CHALLENGER:** So if a rule fails, the whole pipeline stops?

**MEI:** No, and that surprises people. In a triggered run, the other flows continue. In continuous mode, the tables that depend on it stop too. If a check must stop everything after it, put the check in its own pipeline, and let a job wait for it.

Dropped rows vanish, unless you keep a copy. So send them to a quarantine table, with a reason and an owner.

And some tables can't have these rules. That's true for AUTO CDC from snapshots, and for tables that replace a period. Check those with a separate query.

### The example in the article

**MEI:** The article has an invented example with meter readings. We didn't run it. It creates three tables, so use a development schema.

The first table reads the files, keeps every value as text, and adds the file name. The second drops rows without a meter number, and warns when a reading is negative or can't be read. The third takes the last reading of each day. It assumes that a meter only counts upwards.

Because the raw values stay as text, a bad date or a dropped row is still in the first table.

## Part 6 (252 words, about 1.7 min)

### The button that deletes history

**MEI:** Now, back to that button. A normal refresh reads what's new. A full refresh empties the table, and loads it again from the source. That's safe only while the source still has everything.

In our invented story, the landing folder was cleaned after thirty days. So the full refresh emptied the raw table, and could load only the last thirty days again. The lost readings must come from a backup, or from the source.

**CHALLENGER:** Then why not forbid the full refresh everywhere?

**MEI:** Because sometimes you need it. When you correct a formula in a streaming table, a normal refresh uses it for new rows only. The old rows keep the old result, until a full refresh of that table.

So before anyone presses the button, protect the raw tables. There's a table property for this, and the article shows it. Please set it yourself, because the default allows the reset.

Then select only the clean and the report tables for the full refresh. They're built again from the raw one.

### When a new column arrives

**MEI:** Sources change their shape too. The file reader of Databricks is called Auto Loader. By default, if you didn't give it a fixed schema, the stream stops when it finds a new column. It records the column, and continues after a restart. If a job starts the pipeline, the retry happens automatically.

So a new column can enter your raw table with nobody informed. Values that don't fit go to a separate column for rescued data. Add a rule that warns when it isn't empty, and read that number each week.

## Part 7 (288 words, about 1.9 min)

### The way to production

**MEI:** How does a change reach production? In six steps.

Change the code on a branch in Git. Test the logic with small, invented data. Do a dry run, which checks the pipeline without publishing data. It was in public preview on the twenty-sixth of December 2026.

Then comes the critical step. Deploy to a test target, and compare rows and sums. A green light isn't enough. After that, a second person approves, and the same code goes to production.

One warning about tests. The test framework for pipelines was in beta on that same date. It isolates only tables that are called by name. Code that reads or writes by path can reach real data during a test.

You can deploy with a bundle, which describes jobs and pipelines as files. In development mode, a bundle pauses all schedules. So a test pipeline that never starts may be correct.

### Cost, and the way out

**MEI:** Some features depend on what you pay for. On a classic pipeline, expectations need the Advanced edition, and AUTO CDC needs at least Pro. A materialized view can refresh in part only on serverless.

Continuous mode keeps compute always on, and it's rarely needed. Ask who reads the data at three in the morning.

Can you leave later? Partly. Basic streaming tables and materialized views can move to other systems that run Apache Spark Declarative Pipelines. Expectations belong to Databricks. AUTO CDC may also exist in newer versions of Apache Spark, so check that. So keep a plain list of your keys, order columns and rules outside the code.

AI can help with first drafts and test data. But it can't know whether a negative reading is an error, or a replaced meter. A person who knows the data approves every rule. And nobody runs generated code first in production.

## Part 8 (126 words, about 0.8 min)

### What to do tomorrow

**MEI:** What can you do tomorrow? List your raw tables. For each one, ask two questions. Does the source still have everything? And does the table allow a full refresh?

Then take one source, find its owner, and ask whether an old row can change or disappear. Write the answer down, with the key and the pattern.

### Close

**MEI:** So before you press "full refresh", ask what the source still remembers.

The article on the SCAITECHS website has the pattern for each kind of source, the example code, the table of limits and costs, and a checklist that asks whether a new colleague could take over.

**NARRATION:** Thanks for watching. The teams, tables and figures in the examples were invented. This is general information. Test every step outside production first.
