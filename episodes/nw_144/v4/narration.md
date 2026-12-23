# Moving Maximo Data With Azure Data Factory and Microsoft Fabric: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1638. Estimated runtime at 150 wpm: 10:55 plus a 20 s end card.

## Part 1 (161 words, about 1.1 min)

### Hook

**NARRATION:** A father is reading a bedtime story. He's tired, so he does something clever. He moves the bookmark to the end of the chapter first, and then he starts to read.

On page three, he falls asleep.

The next evening, he opens the book at the bookmark. And a small voice says, "But what happened to the dragon?"

**MEI:** I'm Mei, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. The father, the child and the dragon are invented. So are the small examples that I'll use on the way.

But that bookmark is real. A pipeline that copies only the changes out of Maximo needs one. And if you move it at the wrong moment, you lose pages, and nobody tells you.

So today we'll move data from Maximo Application Suite 9.2, with Azure Data Factory and Microsoft Fabric. We'll choose the target, open a safe door, and put the bookmark where it belongs.

## Part 2 (353 words, about 2.4 min)

### Where is the lorry going?

**MEI:** Azure Data Factory moves data. That's its job. It doesn't decide where the data should live. It's a very good removal lorry, but it can't choose your new house.

So agree the target before you build anything. There are three common ones.

The first is an Azure SQL database. Relational tables, ready for reports. It's a classic reporting store.

The second is a data lake in Azure Data Lake Storage. There, you keep files in open formats, such as Parquet or Delta.

And the third is Microsoft Fabric, with a lakehouse or a warehouse. A lakehouse is a data lake that also works with tables. The pipelines, the data and the models that your reports use sit together, in one workspace, with one security model.

**CHALLENGER:** So Fabric is always the answer?

**MEI:** No. It depends on what you want at the end. If the goal is Power BI, across several systems, Fabric gives you fewer parts to connect. That's a good reason. "It's new" isn't a reason.

### A private door

**MEI:** Now, how do you reach the data?

Maximo Manage keeps it in a relational database. Typically DB2, ORACLE or SQL SERVER, or a managed equivalent. And the right door depends on where that database runs.

If it's on a private network, you need a helper inside the network. In Data Factory, it's called a self-hosted integration runtime. In Fabric, it's an on-premises data gateway. Both run on a small virtual machine that can see the database.

And that small machine has a way of being forgotten. Please patch it, and please monitor it. From the first day, it's part of production.

If it's a managed database in Azure, use managed private endpoints where the service supports them. Then the traffic never crosses the public internet.

And there's a third door, the Maximo REST API. It's an option for small volumes. For big reporting loads, read from the database. Or better, from a replica, which is a synchronised copy.

One rule for every door. Never reuse the account that Maximo Manage itself uses. Ask for a separate one. Read only, and only for the tables that you need.

## Part 3 (292 words, about 1.9 min)

### The bookmark

**MEI:** Now, back to the bookmark.

You don't want to copy every work order, every night. You want only what changed since last time. That's called an incremental load. And to do it, you must remember where you stopped.

That memory is called the watermark. For example, the latest change date that you loaded.

You keep it in a small control table. One row for each source table. The name of the table, the column that you follow, the last value that you loaded, and whether the run went well.

Then every run has five steps. Read the bookmark. Ask the source how far it goes now. Copy the rows in between, and put them in a landing place first, not in the final table. Merge them into the target.

And only then, when the merge has succeeded, move the bookmark.

**CHALLENGER:** Does the order really matter? It's one small update.

**MEI:** It matters on the night when something breaks.

Imagine that the network drops during the copy. If the bookmark moved first, tomorrow's run starts after the missing rows. They're gone, and every light is green. If the bookmark moves last, tomorrow's run simply starts from the same place, and does the work again. Nobody has to wake up. No rows are lost.

It's the same five steps. Only the order is different.

### What the bookmark can't see

**MEI:** But be honest about its limits. There are two.

First, a watermark doesn't see deleted rows. If a record disappears from Maximo, nothing changed after your bookmark. There's just a gap, and gaps are quiet.

Second, it needs a column that changes with every update. And not every table has one.

So for both cases, plan something else. A regular full reload, or a comparison of the keys on both sides.

## Part 4 (239 words, about 1.6 min)

### One pipeline, many tables

**MEI:** Here's a small gift to your future self.

Don't build one pipeline for each table. Build one that reads the control table, and repeats the same work for every row in it. In Data Factory, that's a loop called ForEach.

So when somebody asks for one more table, you add a row. You don't build a pipeline, and you don't copy an old one and forget to change the name in the middle.

### Three shelves

**MEI:** Once the data arrives, don't polish it straight away. Land it raw, and then refine it.

Think of a kitchen. The bottom shelf has the vegetables exactly as they came, with the mud still on them. The middle shelf has them washed and cut. And the top shelf has the plates that go to the table.

In data, the bottom is the raw copy, exactly as extracted. People call it bronze. The middle is silver, where the types and the keys are in order. And the top is gold, shaped for Power BI.

You can forget the names of the metals. Remember two rules.

Nobody reports from the raw layer. And you can repeat every later step from the raw files. If somebody finds a mistake in your cleaning, you wash the vegetables again. You don't go back to the farm.

And keep the raw layer in an open format, such as Parquet or Delta. Then you can still read it, whatever tools you choose later.

## Part 5 (331 words, about 2.2 min)

### Four surprises from Maximo

**MEI:** So far, this could be any system. Now let's talk about Maximo, because it has four surprises for new teams.

One. The long descriptions. They don't sit next to the work order. They have their own table, and it's large. Each text is found by its owner table, its owner column and the record ID. So decide early whether the reports need them.

Two. The attributes. You might expect one row for a pump, with a column for the power and a column for the weight. Instead, there's one row for each attribute. So turn the rows into columns in the middle layer. Don't leave it to the person who builds the report.

Three. The time zones. The server can live in one, and the users in another. So check how the dates are stored before you compare Maximo with anything else.

**CHALLENGER:** And the attachments? People will want the photos.

**MEI:** That's number four. Attachments are files, not rows. Leave them out of the reporting pipeline, unless there's a clear requirement. "It would be nice" isn't a clear requirement.

### What's different in Fabric

**MEI:** And if you've chosen Fabric, there are a few things to know.

Pipelines and Dataflows Gen2 cover most of the loading. Notebooks are there for the heavier work.

Then there's something called Direct Lake. A model in this mode can read the Delta tables without a scheduled import. So new data appears in the report sooner after the load.

There's also mirroring, which keeps a copy of a database in Fabric. Where it's available, it can replace an incremental pipeline that you built by hand. But check the current documentation for your own database platform first.

**CHALLENGER:** Then we could reload ten years of history on a Tuesday morning.

**MEI:** You could. And everybody would remember you.

Everything in a Fabric workspace shares one capacity. One large reload of old data can slow every report in the business. So run the heavy loads outside working hours, and watch the capacity metrics in the first month.

## Part 6 (120 words, about 0.8 min)

### Three small habits

**MEI:** A pipeline isn't finished when it runs. It's finished when somebody looks after it. Three habits are enough.

First, when a load fails, tell the team that can fix it. Not a mailbox that nobody opens. And put the name of the table and the error in the message.

Second, compare the number of rows every day, between Maximo Manage and the reporting layer. It's a very simple check, and it finds quiet problems.

Third, every quarter, open the control table and ask who uses each line. If nobody reports on a table, remove it. Every unused table costs computing time and attention. And the article says that this steady cleaning is where most of the long-term saving comes from.

## Part 7 (142 words, about 0.9 min)

### This week

**MEI:** So here's one small thing to do this week.

Open one of your pipelines, just one, and find the moment when the bookmark moves. Is it before the merge, or after it?

If it's before, you've found your next job. If it's after, make yourself a cup of tea. And if nobody can tell you, then that's your answer too.

### Close

**MEI:** The article is on the SCAITECHS website, with the five steps, the three layers and the four surprises.

And our father? He went back to page three. He read every page, to the end of the chapter. Then he moved the bookmark. The dragon, by the way, was fine.

**NARRATION:** Thanks for watching. The story was invented, but the services change often. Check the current Microsoft and IBM documentation for your versions, and test on your own data before you rely on it.
