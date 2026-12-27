# Moving Pipelines From SSIS and Old ETL Tools to the Cloud: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; SSIS = "S S I S"; ETL = "E T L"; ELT = "E L T"; MSDB = "M S D B"; XML = "X M L"; AWS = "A W S"; IBM = "I B M". Read at about 150 words a minute.

Spoken words: 1568. Estimated runtime at 150 wpm: 10:27 plus a 20 s end card.

## Part 1 (118 words, about 0.8 min)

### Hook

**NARRATION:** A year after the move to the cloud, the old server is still running. The team moved sixty packages in four months. But the server still runs for three of them, and nobody switched it off.

**MEI:** I'm Mei, an AI-generated presenter.

That team is invented. Its plan had a date for each start, but none for each stop.

You'll learn how to count what really runs, how to sort every package into four piles, where the packages you keep can run, and how to limit the months in which you pay for two systems.

We read the Microsoft pages on the twenty-sixth of December 2026. Some other pages were stored copies, and we ran none of these tools.

## Part 2 (129 words, about 0.9 min)

### Why now?

**MEI:** Start with a list, not with a new tool.

**CHALLENGER:** But isn't SSIS finished anyway?

**MEI:** No. SQL SERVER Integration Services is part of SQL SERVER 2025. But three events can force a date.

First, the server goes out of support. SQL SERVER 2016 left support in July 2026. Paid security updates can run until July 2029.

Second, a part disappears. In SQL SERVER 2025, SSIS no longer contains the Microsoft Connector for ORACLE, the change capture parts by Attunity, or the Hadoop tasks. The thirty-two-bit mode is deprecated, so don't build on it.

Third, the databases move. Then a package that stays behind works across the network.

Do you use another tool, such as Informatica PowerCenter or DataStage? Ask the vendor in writing for the support date of your version.

## Part 3 (191 words, about 1.3 min)

### Count what really runs

**MEI:** Now, the list. Packages can live in four places: the SSIS catalog, the MSDB database, the package store, and plain folders. Look in all four, and in the scheduler.

The article has a query for the first of them, the catalog. It only reads. For each package, it shows the runs still in the history, the last start, the failures and the longest run. We didn't run it, so test it outside production first.

And be careful with the result. "Never ran" can be wrong in three ways.

A package that's started by another package has no row of its own. The catalog deletes old history after a number of days that you can set. The default is three hundred and sixty-five. And you see only the rows that your account may read. Check all three before you retire anything.

Then ask the finance and contract teams which loads run only at year end.

Add four things by hand. The owner. The report or system that uses the result. The source and target. And the special parts, such as scripts, bought components, drivers or file shares. Those often decide the effort.

## Part 4 (293 words, about 2.0 min)

### Four piles

**MEI:** With that list, you can sort. There are four piles: retire, convert, rewrite and keep. Ask these questions in order, and stop at the first yes. Only the second question is different.

Is the package unused, after a real check? Then first disable it, and don't delete it yet. Retire it after a quiet period, and keep it in version control for a year.

Does it use a bought component? Ask that vendor first. Then go on, even though the answer was yes.

Does it only copy tables or files? Convert it, or use a standard copy job.

Is it full of scripts or rules, and often changed? Rewrite it.

And if none of these is true, keep it, and look again in a year.

Look for groups, too. Forty packages that copy forty tables are one pattern. Build one pipeline, with a control table.

### Three homes for the packages you keep

**MEI:** A package that you don't want to change has three possible homes.

Your own server is the first. Nothing changes, but its costs and patches stay with you.

The second is the Azure-SSIS runtime, in Azure Data Factory. Those are virtual machines, and Microsoft patches the runtime. Your package needs little change. But you must stop the runtime yourself, or you pay all night. The SSIS catalog also needs a paid database in Azure.

The third is an activity in Microsoft Fabric that runs the package. There's no server to size. But on the date we read the page, it was a preview. So don't plan production on it. It also has hard limits: no on-premises data, no private networks, and no custom components.

One Microsoft page about upgrading says that Fabric needs no SSIS runtime. It doesn't give those limits. Only the page of the activity does.

## Part 5 (135 words, about 0.9 min)

### The bridge

**MEI:** For a time, your pipelines run in the cloud, but some data stays in your own network. So you need a bridge.

For Azure Data Factory, that's a self-hosted runtime, on a machine in your network. For Fabric, it's a data gateway. Patch and monitor that machine like any production server.

The Azure-SSIS runtime can cross in two ways. It joins a virtual network that reaches your site, or it uses a self-hosted runtime as its proxy.

Before you choose the proxy, know this. For data flows, it copies through Azure Blob Storage. So a second copy of the data can exist there. Tell your data protection contact.

And the proxy has limits. It works only for data flows, and for two kinds of task: Execute SQL and Execute Process. The article has more details.

## Part 6 (230 words, about 1.5 min)

### Converters draft, people finish

**CHALLENGER:** Can't a converter do all of this for me?

**MEI:** It saves typing. It doesn't save testing.

There are several. Lakebridge, from Databricks Labs, turns SSIS and DataStage into notebooks. It has no formal support, and its SSIS output is marked experimental. SnowConvert AI, from Snowflake, reads SSIS and PowerCenter. AWS and IBM have tools too, and the article compares them in a table.

Expect gaps in three places.

Script code is the first. Lakebridge keeps only the outline of a script, and you write the logic again in Python.

Events are the second. With SnowConvert AI, some converted error handlers may never start.

And schedules are the third. After an upgrade from Data Factory to Fabric, triggers stay off until you turn them on.

One more thing about names. The old Lakebridge address now shows Genie Migrate, generally available since the twelfth of November 2026. Its documentation lists Informatica PowerCenter, in beta, but not SSIS or DataStage. So ask Databricks which one it will support.

### What AI can do

**MEI:** Old packages are XML text, so AI can read them. But first, remove server names, accounts, passwords, connection strings and sample data. And use only a service that your company allows.

Then it can draft a description, a mapping table, first SQL and test cases. It can't know why a rule exists, and it may explain a wrong filter with confidence. So a named person approves every rule.

## Part 7 (156 words, about 1.0 min)

### Paying twice

**MEI:** During the move, both sides run, and you pay for both. Plan for old servers and licences, new compute, double storage, network traffic, and people who watch two systems.

The way you schedule matters too. Here's a calculation for the SSIS activity in Fabric. We made it from Microsoft's published rate, for a runtime with four virtual cores. We didn't measure it, and pipeline and storage charges aren't in it.

Take twenty-four runs of five minutes each. After the last package, the runtime stays up for another thirty minutes.

Run one package each hour, and the runtime is up for fourteen hours a day. That's about seventy-six capacity unit hours. Run them one after another, and it's up for two and a half hours. That's thirteen and a half.

It's the same work, with a very different bill. With the Azure-SSIS runtime too, group the packages. Start the runtime before them, and stop it after them.

## Part 8 (188 words, about 1.3 min)

### Move in waves

**MEI:** Now you can move, one wave at a time. Choose one report, and all the packages behind it. Then one owner can say, "This is right."

First, make each package safe to repeat. Cloud connections drop, and a retry must not create duplicates.

Build the new version, and let it write to its own tables. Run old and new side by side, with at least one month end. Freeze the old side, because any change now has to be made twice.

Then comes the critical step. Compare row counts, sums, and a sample of full rows. Check dates, decimals, empty text and sort order. That's where two engines often differ. When the results agree, the owner signs. Only then do you switch the readers to the new data.

**CHALLENGER:** And if the new load is wrong after the switch?

**MEI:** Then you switch the readers back. That works as long as the old job still runs. So keep it running until its agreed stop date, and name an owner for that. And move the alerts too, with a log of every run. Without that log, a pipeline fails in silence.

## Part 9 (128 words, about 0.9 min)

### What to do tomorrow

**MEI:** What can you do tomorrow? Start the list. Look in the catalog, the MSDB database, the package store, the folders and the scheduler. Mark the yearly jobs, and find an owner for each.

Then take one report, and put the packages behind it into the four piles. Give every old job a stop date.

### Close

**MEI:** In our invented story, two of the last three packages are retired. The third moves to a small server.

The article on the SCAITECHS website has the query, the sorting table, the comparison of the three homes, the table of converters, and a checklist for the first wave.

**NARRATION:** Thanks for watching. The team in the story and the runs in the calculation were invented. This is general information. Test every step outside production first.
