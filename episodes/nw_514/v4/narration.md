# SQL SERVER to Azure or Fabric: Which Target for Which Database?: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; CLR = "C L R"; XML = "X M L"; DACPAC = "dack pack"; UTF = "U T F"; AI = "A I". Read at about 150 words a minute.

Spoken words: 1618. Estimated runtime at 150 wpm: 10:47 plus a 20 s end card.

## Part 1 (111 words, about 0.7 min)

### Hook

**NARRATION:** A team wants to move eight databases into Microsoft Fabric, because the reports are there already. In the pilot, the ordering program can't even sign in.

**MEI:** I'm Mei, an AI-generated presenter.

That team is invented. Its mistake was to choose one target for everything.

Microsoft offers five homes for a SQL SERVER database, and two of them sit inside Fabric. The names sound alike, but the limits don't. You'll learn which home fits which database, which features close a door, and when a database should stay where it is.

We read the limits on the twenty-sixth of December 2026. They change often, so read them again on the day you decide.

## Part 2 (226 words, about 1.5 min)

### Five homes, and one reason to stay

**MEI:** Sort your databases by the work they do, not by their size.

Start with an old application that has jobs, links and several databases. It fits Azure SQL Managed Instance. If its code needs the operating system, it needs a virtual machine.

One application with one database? That's Azure SQL Database.

A small or new application, whose data goes straight into Fabric reports, can use SQL database in Fabric.

A reporting warehouse, loaded in batches, fits Fabric Data Warehouse.

And a database that nobody plans to change can stay. If the reports need its data, copy the data to Fabric. But staying has its own limit: the end of support.

### Two products that are easy to mix up

**MEI:** Look again at the two that live in Fabric. Both speak T-SQL, but they do different jobs.

SQL database in Fabric is for applications. It writes single rows, enforces keys and runs triggers. It also copies its tables into OneLake, the shared storage of Fabric, where reports can read them.

Fabric Data Warehouse is for analysis. It reads large tables. You can declare keys there, but it doesn't enforce them. So it can hold the same order number twice, and you won't get an error.

So here's a warning. Don't move an application database into the Warehouse. Triggers aren't supported there. And Microsoft says that some unsupported commands can seem to work, and still cause problems.

## Part 3 (323 words, about 2.2 min)

### Features that close a door

**MEI:** Now look for the features that close a door. A virtual machine on Windows runs the full product, so this is about the three other homes for applications.

Take scheduled jobs. Managed Instance keeps SQL SERVER Agent, with some differences. Azure SQL Database doesn't have it, so you use elastic jobs. In Fabric, you use pipelines.

Queries across databases work in Managed Instance. In Azure SQL Database they don't, and its elastic query is still in preview. In SQL database in Fabric, you can only read across databases, through a separate endpoint.

Then there's CLR code, which is program code inside the database. Managed Instance runs it, but without access to files. Azure SQL Database doesn't. For SQL database in Fabric, that's still to confirm, so plan for no.

Size matters too. SQL database in Fabric stops at four terabytes. Managed Instance goes up to sixteen for the whole instance, or thirty-two in the tier called Next-gen General Purpose. And Azure SQL Database goes up to a hundred and twenty-eight.

**CHALLENGER:** Can't we just rewrite the code that doesn't fit?

**MEI:** Your own code, perhaps. A supplier's program is different, and the first question there is how it signs in.

SQL database in Fabric accepts only Microsoft Entra ID. So a program that uses a SQL user name can't use it, until the supplier changes the program. And a program that signs in with a Windows account can't use Azure SQL Database either. Managed Instance accepts both, but the Windows account needs some set-up with Entra ID first.

Ask that before any technical test.

### How long must backups live?

**MEI:** Compare recovery as well. SQL database in Fabric keeps automatic backups for seven days by default, and for thirty-five days at most. Microsoft's table says that long-term retention isn't available there. Azure SQL Database and Managed Instance can keep backups for up to ten years.

If an auditor may ask for the state of last year, that point can decide alone.

## Part 4 (219 words, about 1.5 min)

### When a warehouse moves

**MEI:** What about an old reporting database? The idea of Fabric Data Warehouse usually fits. The column types often don't.

Money becomes decimal. Datetime becomes datetime two, with at most six digits after the second. Text in nvarchar becomes varchar, in UTF-8. And XML has no equivalent, so it needs a redesign.

Three other points can cost more time than the types.

The first is length. In UTF-8, a text column with a length of fifty holds fifty bytes, and one letter can need several of them. So names with accents may not fit. Test them with real data.

The second is recursive queries, which aren't supported. A query that walks a tree of locations needs another method.

The third is keys. The Warehouse doesn't enforce them, so your load must look for duplicates itself, on every run.

The good news is that merge commands, identity columns and stored procedures are supported. That means a large part of a tidy load can survive.

### Count your blockers

**MEI:** The article has a query that counts some of the Fabric blockers, such as column types and triggers, in one database. It only reads the system catalog. We didn't run it, so test it on a copy first.

And be careful with a low number. A login with few rights sees fewer objects, and gets no error.

## Part 5 (266 words, about 1.8 min)

### Leave the application, copy the data

**MEI:** Often, the real wish isn't "Move the database." It's "We want its data in Fabric." Then the application can stay where it is.

This is called mirroring. Fabric copies the tables of a SQL SERVER database into OneLake, and keeps them up to date. Reports read the copy, and not the live server.

**CHALLENGER:** So why don't we mirror everything, and move nothing?

**MEI:** Because the old server and the old licence remain. If your version is out of support, a mirror doesn't solve that. And mirroring has limits of its own.

For versions 2016 to 2022, each table needs a primary key, and somebody with full administrator rights must switch on change data capture. Agree that with the owner of the server, and with the supplier. If the structure of a table changes, its copy stops, until you switch capture off and on again for that table.

Version 2025 works differently. It needs a connection to Azure Arc, and there, change data capture must be off. On an Azure virtual machine, or on Linux, it isn't supported yet.

And the copy may not be complete. Some column types, such as XML, aren't copied. And values larger than one megabyte are cut.

### Two warnings before you start

**MEI:** Two warnings, before anybody switches it on.

First, security doesn't travel with the data. Row-level security, column rights and masking stay behind. Set the rights again in Fabric, before anybody opens the copy.

Second, if you pause the Fabric capacity, the copy stops. After the restart, somebody must resume it by hand. Meanwhile, the transaction log of the live database can grow. So watch its size.

## Part 6 (156 words, about 1.0 min)

### Five questions, in this order

**MEI:** Now you can decide. Ask five questions, in this order.

Does anybody use the database? Does it run an application, or does it feed reports? That second question splits your list.

Then, who can change the code? Which feature closes a door? And how long must backups live?

Write one line for each database, with the target, the blocker, the owner and the date. But databases that query each other get one line together. They move as a group, or not at all.

### Back to the eight databases

**MEI:** So what did our invented team do?

Their ordering program used a SQL login, and the supplier couldn't change that this year. So its database went to Azure SQL Database, and it's mirrored into Fabric.

Two other databases called each other, and wrote in both directions. Those two went to one Managed Instance.

The old reporting database was rebuilt in the Warehouse. And the last four? Nobody used them, so they were archived.

## Part 7 (207 words, about 1.4 min)

### Tools, and where they stop

**MEI:** Some tools can check your list. SQL SERVER Management Studio 22 is free, and it compares three targets: Azure SQL Database, Managed Instance and a virtual machine. Fabric isn't one of them.

For many servers, there's Azure Catalyst. That's the new name of Azure Migrate, since November 2026. Its Azure SQL assessment has the same three targets.

For Fabric, there are two migration assistants, one for each product. The one for SQL database reads a DACPAC, a file with the structure of your database, and lists the objects that won't fit. Both need a Fabric capacity, paid or trial. A trial is free for sixty days, but it holds only three SQL databases.

Use that assistant as a second opinion. Take the DACPAC from a test copy of your database, validate it, and read the list.

### What about AI?

**MEI:** AI is useful for sorting. Give it the counts, not the data. It can group databases, and explain a blocker in plain words.

But it can't know that a program is used only at the year end. And it can describe a limit that ended last month, or one that never existed. So check each answer on the Microsoft page, note the date, and let a named person approve each target.

## Part 8 (110 words, about 0.7 min)

### What to do tomorrow

**MEI:** What can you do tomorrow? Take your list of databases, and ask the first two questions for each one. Does anybody use it? Application, or reports?

Then find out how each application signs in, and mark the databases that call each other. You can do that before any technical test.

### Close

**MEI:** The article on the SCAITECHS website has the full table of features, the query, the limits of mirroring, the pros and cons of each target, and a checklist.

**NARRATION:** Thanks for watching. The team and its eight databases were invented. This is general information. Limits change, so check them on the day you decide, and test every step outside production first.
