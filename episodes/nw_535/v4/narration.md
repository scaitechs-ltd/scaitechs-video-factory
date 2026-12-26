# How to Change a Live Pipeline Safely: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; SSIS = "S S I S"; DBT = "D B T"; BI = "B I"; AI = "A I". Read at about 150 words a minute.

Spoken words: 1556. Estimated runtime at 150 wpm: 10:22 plus a 20 s end card.

## Part 1 (105 words, about 0.7 min)

### Hook

**NARRATION:** Somebody adds a supplier name to a cost load. The load ends with success. And the total cost goes up by eight per cent.

**MEI:** I'm Mei, an AI-generated presenter.

That story is invented, but the trap is real. A broken load sends an alert. A changed rule sends a wrong number, on time, and with a green light.

A pipeline is a job that copies and shapes data. You'll learn how to change one without breaking the reports. How to run old and new side by side, how to compare them, how to reload history, and how to go back when the numbers look wrong.

## Part 2 (162 words, about 1.1 min)

### Beside, not in place

**MEI:** The main idea is simple. Don't change an important live pipeline in place. Build the new version beside the old one. Give both the same data, and compare the results. Then switch the reports, with one small step. And keep the old version, until the new one has survived a month end.

**CHALLENGER:** Isn't that too much work for one small change?

**MEI:** For some changes, yes. A new schedule time needs a test, and then a release. With a new column, you add it first, and use it later.

But if you rename or remove a column, reports can fail. If you change a rule, the figures move without an error. And if you change the key, rows can double, or disappear. Those changes need old and new side by side. So does a new tool, and then over a month end.

It costs extra storage, and some weeks of double running. That's still cheaper than explaining a wrong figure to a board.

## Part 3 (153 words, about 1.0 min)

### Keep every version

**MEI:** Start with Git. It stores each version of your files, with the author and the reason. So it answers the first question in every incident: what changed yesterday?

Each tool has a surprise here. In Azure Data Factory, the main branch isn't automatically what runs. Somebody must publish it. In Fabric, Git holds the definitions, not the data. And SQL SERVER Integration Services, or SSIS, keeps earlier versions of a project in its catalog, up to a limit. That's a useful safety net, but it doesn't replace Git.

Three habits help everywhere. Change one thing at a time. Let a second person read it. And write the reason, not only the action.

### Before you release

**MEI:** One warning for Azure Data Factory. Stop the triggers before you release, because an update of an active trigger can fail. But first, write down which triggers were already off. Otherwise, somebody may start a job that was stopped on purpose.

## Part 4 (215 words, about 1.4 min)

### Add first, remove last

**MEI:** Now the change itself. Say you want to rename a column. In one night, that's a risky step. In three phases, it's much safer.

First, add the new column beside the old one. Then move the reports to it, one by one. Then check that nobody uses the old column. Only after that, remove it.

It also helps if reports read a view, and not the table. A view is a stable name. You can change what's behind it.

### When the source adds a column

**MEI:** And what if the source sends a new column that nobody announced? That depends on your tool.

With the default mapping in Azure Data Factory, the copy fails if the target table lacks that column. A Delta table refuses the write, in a normal append. And DBT, in an incremental model, ignores the column by default.

Databricks has a quieter trap. By default, a merge command that takes all columns with a star ignores the new one, and gives no error.

And in DBT, even the other options don't fill the new column for old rows. You need an update for that, or a full rebuild.

So name your columns in the query that reads the source. If you simply ask for all of them, the owner of the source system decides when your load breaks.

## Part 5 (172 words, about 1.1 min)

### One input, two versions

**MEI:** Before you run anything twice, check one thing. The load must be safe to repeat. Two runs must give the same result as one. So replace a clear portion, such as one day, or update rows by a unique key. Never just append.

If the old load can't do that, repair it first, as a separate change.

Then run old and new side by side. Both must read the same input. If the new load reads the live source an hour later, you compare two different moments. So read from one saved copy of the raw data.

And keep the two apart, in three ways.

Give each version its own bookmark. That's the record of the last row or time that it read. If they share one, each can miss rows that the other has taken.

In the new version, switch off every step that sends an email, calls another system or moves a file.

And protect the raw copy and the second table with the same access rules as the original.

## Part 6 (205 words, about 1.4 min)

### Compare in three levels

**MEI:** Now compare, in three levels. Row counts first. Then sums, for each month or group. And then the rows themselves.

The article has a query for that last level. It shows the rows that are only in the old table, and the rows that are only in the new one. It only reads, but we didn't run it, so test it first. And it has a blind spot. It doesn't see a row that was loaded twice in one version. So always compare the row counts as well.

Then sort each difference into one of three groups. Expected, because the rule changed. An error in the new version. Or an error in the old version.

**CHALLENGER:** An error in the old one? But everybody trusts those figures.

**MEI:** That group is common. So tell the owner of the report before the switch, not after it. And don't switch until the owner of the figures has said yes, in writing.

### How long should both run?

**MEI:** How long should both run? Long enough to see every special day. A weekend, a month end, a late file and one failed run. For a daily load, that often means four to six weeks. That's our rule of thumb. A small load without month-end logic needs less.

## Part 7 (131 words, about 0.9 min)

### Reload history in small portions

**MEI:** Sometimes the past must be loaded again, with the new rules. This is called a backfill.

Before you start one, hear this warning. A backfill can change figures that were already published. So agree first which periods are closed. Keep a copy of the closed figures, or write the correction as a separate, visible line.

Then decide how far back you need to go, and check that the source still holds those periods. Load one old month, compare it, and estimate the total from it. Load the rest in portions, outside busy hours.

And check the start date twice. In Azure Data Factory, a tumbling window trigger with a start date in the past creates the past runs by itself. With a wrong date, it can start hundreds of paid runs.

## Part 8 (256 words, about 1.7 min)

### Two ways back

**MEI:** Before you switch, prepare the way back. You need two. One restores the pipeline, and the other restores the data that it already wrote.

If you go back in Git, you get the old definition. You must release it again, and the data stays wrong. The SSIS catalog can bring back an older project, but its parameters return to their default values.

A quick way back for the figures is the view. You point it to the old table again. The article has the statement for this kind of switch. It changes an object, and we didn't run it, so test it first. But that works only while the old load still runs every day. So don't stop it on the day of the switch. And reports that keep their own copy of the data need a refresh.

What about restoring an older version of a Delta table? Be careful. In Fabric, the cleanup command removes unused files older than seven days, unless you change that. Once it has run, older versions may be gone. So never count on a restore alone.

### The eight per cent

**MEI:** So, what happened to our invented team? To get the supplier name, the team had joined a second table. Some suppliers had two rows in it. So the join repeated their cost lines, and nobody had compared the sums.

The team pointed the view back to the old table, within minutes. Then it added a check that stops the load when a supplier appears twice. And it ran both versions over a month end.

## Part 9 (157 words, about 1.0 min)

### What to do tomorrow

**MEI:** What can you do tomorrow? Take the next change on your list, and write down every report that reads the table you'll change. Then try the way back in a test, before you need it.

AI can prepare a lot. Give it the old and the new definition, without passwords or real data. It can list the differences, and suggest test cases. But it can't tell you whether a difference of three hundred pounds is correct. A person approves every rule and every switch.

And give the old version an end date and an owner. A temporary second load without an owner can run for years.

### Close

**MEI:** The article on the SCAITECHS website has the routes for each kind of change, the two pieces of SQL, the ways back with their traps, and a checklist for the switch.

**NARRATION:** Thanks for watching. The team and its figures were invented. This is general information. Test every step outside production first.
