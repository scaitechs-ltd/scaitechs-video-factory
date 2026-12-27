# Maximo and MRI Evolution Into Databricks: Choose the Way In: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; API = "A P I"; IBM = "I B M"; VPN = "V P N"; CSV = "C S V"; XML = "X M L"; SFTP = "S F T P"; JDBC = "J D B C". Read at about 150 words a minute.

Spoken words: 1619. Estimated runtime at 150 wpm: 10:47 plus a 20 s end card.

## Part 1 (112 words, about 0.7 min)

### Hook

**NARRATION:** A team plans one database connector for two systems. After six weeks, the first system loads. The second one is hosted by its supplier, and the contract has no database route.

**MEI:** I'm Mei, an AI-generated presenter.

That team is invented. Its design started from the tool, and nobody had asked the second supplier.

You'll learn how to compare five ways from Maximo and MRI Evolution into Databricks, which ones a hosted system leaves open, where rows disappear in silence, and what to ask both suppliers before you build.

We read the Microsoft pages on the twenty-sixth of December 2026. Some other pages were stored copies, and we ran none of these connectors.

## Part 2 (114 words, about 0.8 min)

### Access decides

**MEI:** Databricks is a data platform. It keeps tables as open files, and controls access in a catalogue. So how do you get your data in? Ask first what you're allowed to reach. Then choose the simplest way that's fresh enough.

If you run the database yourself, start with a query-based connector, on a schedule. Use change capture only for the few tables that need it.

If the supplier hosts the system, ask about a read-only database route. If there's none, agree on files each day, and use the API for small, fresh lists.

**CHALLENGER:** Shouldn't both systems come in the same way?

**MEI:** They don't have to. They only need to arrive in the same shape.

## Part 3 (199 words, about 1.3 min)

### The API and files

**MEI:** Let's compare the ways. The first is the API. It's the supplier's official door, it respects the rules of the application, and it needs no database rights. But it's slow for years of history. And every call uses the application that people work in.

What you ask for matters too. Take one page of one hundred Maximo records. With fields of the record itself, that's one database query. With two fields from related records, it can be up to two hundred and one. That's based on an example in the Maximo API guide, and we didn't measure it. So read each object alone, and join later in Databricks.

The second way is files. They work with any system, the supplier keeps control, and the load on the source comes at one known time. But the data is a day old, and a changed column breaks the load.

Databricks can pick up new files from cloud storage, or from an SFTP server. It knows a processed file by its path. So never overwrite the same file each night. Give each file a new name, with its date. The article has a short example that loads such files, with invented names.

## Part 4 (255 words, about 1.7 min)

### Connectors and change capture

**MEI:** The third way is a query-based connector. It reads the tables with queries, on a schedule. These connectors became generally available on the twenty-ninth of May 2026. They read ORACLE and SQL SERVER, among others, but DB2 isn't on the list. So a Maximo system on DB2 needs files, the API, or a JDBC connection.

There's no change capture to set up. But they read the real tables, they see only the latest state of a row, and they need one column whose value always grows.

The fourth way is change capture. It reads the change records of the database. So deleted rows arrive too, and the delay is short. But it needs rights on the primary database, and daily care.

For SQL SERVER, Databricks recommends a lighter method, called change tracking, for tables with a primary key. But after a failover to another server, every table must be loaded again in full. The standard form also needs a gateway that runs all the time, and you pay for it.

For ORACLE, the connector is now generally available, but in some workspaces an administrator must switch it on. It doesn't support the clustered form, called ORACLE RAC. It doesn't support a physical standby or Autonomous Database either.

And the fifth way, a replica, isn't a complete way in. It's a copy of the database, from which one of the other ways reads. The change connectors don't work with a read replica. For query-based connectors, the limits page doesn't promise support, so test it on your replica first.

## Part 5 (221 words, about 1.5 min)

### What hosting leaves open

**MEI:** So what does a hosted system leave open?

Start with Maximo as a service. A security page from IBM describes an optional VPN, which can give direct read-only access to the database. But the page has no date.

And in IBM's ideas portal, a request of April 2025 says something different. It says that new database users get read and write rights by default, and a read-only user needs a support case. The author asked for a read-only choice, and IBM declined that in March 2026.

So the door may exist, but check which door it is. Ask in writing for a read-only account. Then test that it can't write.

For MRI Evolution, the public documents say little. MRI describes it as a hosted service on SQL SERVER. The UK government marketplace entry lists an API, and says that there's no test environment for it. Tables on the screen export to CSV or Excel.

**CHALLENGER:** And can a customer read that database directly?

**MEI:** The public documents don't say, either way. Treat it as "to confirm" with MRI. And don't build on table names that you find in a forum.

One warning for both systems. Technical access isn't permission. A login that works doesn't mean that the contract allows a daily copy. Get the permission in writing, with the name of the route.

## Part 6 (222 words, about 1.5 min)

### Where rows disappear

**MEI:** The worst load is the one that ends green, with rows missing. The documentation names several cases.

With a query-based connector, rows aren't loaded if that growing column is empty. Deleted rows stay in the copy. And duplicate or empty keys can lose rows.

With the managed database connectors, a text or a file of more than about ten megabytes arrives empty.

And if you load files, a file that's replaced under the same name may be ignored. The article has the full table, with what to do in each case.

It also has a query for Maximo work orders, for DB2, ORACLE and SQL SERVER. It only reads, but it reads the whole table, so run it at a quiet hour. On SQL SERVER, people who are saving work orders may have to wait for it. We didn't run it, so try it outside production first.

It counts all rows, the different keys, and the rows without a change date. The first two numbers must be equal. The third must be zero. If not, choose another column.

Also ask who sets that date. A script that changes rows directly in the database may not move it.

And on every way in, ask for a full list of keys once a week. It costs little, and it finds deleted and missing rows.

## Part 7 (227 words, about 1.5 min)

### Protect the people at work

**MEI:** People work in these systems while you read from them. So agree a time window with each owner. Night isn't always quiet, because maintenance plans often create jobs then.

Ask for an index on the growing column. Without it, each run reads the whole table. On a hosted system, only the supplier can add one.

And start with five tables, not fifty. Add a table when a named report needs it. And leave out personal data that no report needs.

### What it costs

**MEI:** Databricks charges the managed connectors by the compute that they use. Since the eighteenth of March 2026, there's a free tier on Azure Databricks. It covers one hundred Databricks Units a day, for each workspace. That's the billing unit. The managed connectors for ORACLE and SQL SERVER are included.

**CHALLENGER:** So files are the cheap way, and connectors cost more?

**MEI:** Not automatically. The free tier doesn't include Auto Loader, the tool that picks up files from cloud storage. The announcement doesn't name query-based connectors or the gateway either, so ask before you count on it. And you still pay Microsoft for the infrastructure.

AI can help you draft a mapping, or compare two file layouts. But it can't tell you what your contract allows, and it invents table names that sound right. So check each name against the supplier's own description, and let a person approve each mapping.

## Part 8 (184 words, about 1.2 min)

### Six questions for both suppliers

**MEI:** Now, send both suppliers the same questions.

Which read-only routes does our contract allow, and at what price? Does a daily copy in another platform need a licence or an amendment? Will support still help, if a problem appears while our load runs?

How will you tell us about changed tables, fields or API versions? Are deleted records visible, and how? And what happens to the route, and to the data, when the contract ends?

That last question is urgent for a hosted system. The marketplace entry for MRI Evolution says that MRI gives you a copy of the data on exit. It also says that the backups are deleted one month after the servers are switched off.

Don't build before you have the answers in writing. Then test one table for two weeks, and choose the way for each table.

And our invented team? The first system keeps its connector. The second sends five files each night, with a control total. Both land in the same layer, with the same three extra columns: the source, the file or run, and the load time.

## Part 9 (85 words, about 0.6 min)

### What to do tomorrow

**MEI:** What can you do tomorrow? List your reports, and the tables that they need. Then send the six questions to both suppliers.

### Close

**MEI:** So before you choose a connector, find out which door you may open.

The article on the SCAITECHS website has the comparison of the five ways, the table of missing rows, the query, the six questions, and a checklist for the first pipeline.

**NARRATION:** Thanks for watching. The team and its files were invented. This is general information. Test every step outside production first.
