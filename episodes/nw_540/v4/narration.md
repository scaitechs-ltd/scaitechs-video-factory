# Unity Catalog in Plain English: Who May See What in Databricks: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; AWS = "A W S"; SQL = "sequel". Read at about 150 words a minute.

Spoken words: 1466. Estimated runtime at 150 wpm: 9:46 plus a 20 s end card.

## Part 1 (105 words, about 0.7 min)

### Hook

**NARRATION:** One site manager opens a table, and sees the data of every site. The row filter is on. It's working. And he still sees everything.

**MEI:** I'm Mei, an AI-generated presenter.

That manager is invented, and the problem appeared in a test. We'll come back to him, because the reason is simple, and easy to miss.

You'll learn how Unity Catalog decides who may see what in Databricks, how to give access to a team, and where a filter helps.

The facts come from the Azure Databricks documentation, read on the twenty-sixth of December 2026. On AWS or Google Cloud, check the page for your cloud.

## Part 2 (149 words, about 1.0 min)

### Three doors and a key

**MEI:** Unity Catalog knows every table, checks every query, and keeps a record.

Think of a building. The catalog is the building. The schema is a floor. And the table is a room.

To read a table, a person needs to enter the building, reach the floor, and hold the key to the room. In Databricks, those are three privileges, called use catalog, use schema, and select. One key alone opens nothing.

The full name of a table has the same three parts: catalog, schema, table. Above them is the metastore, the top container. There's one for each region, and all workspaces in a region share it.

A new user has no access to data by default. Somebody has to grant it.

And Unity Catalog may already be there. It's switched on automatically in Azure Databricks workspaces created after the ninth of November 2023. Older workspaces may need an upgrade.

## Part 3 (250 words, about 1.7 min)

### Grants flow down

**MEI:** Before you grant anything, you need to know one thing. Grants flow down.

A privilege on a schema covers every table in it. It also covers every table that somebody adds later. If somebody creates a table with salaries in your maintenance schema, every planner who can read that schema can read the salaries at once.

So put sensitive data in its own schema, and decide its grants before the first load.

Now choose the level. A grant on the catalog covers everything, so keep it for catalogs that all may read. A grant on the schema covers one subject. That's the normal choice for a team. A grant on a single table is for exceptions, with an end date.

The article has an example with three grants for one group of planners. Those statements change access, and we didn't run them. So try them in a test catalog.

### Three privileges that need care

**MEI:** Three privileges need extra care.

The first is called browse. It shows that an object exists, with its name and description, but not its rows. Databricks recommends it for all users, so people can find data and ask for it. But read your table names and comments first. They can reveal something too.

The second is called manage. It lets a person change grants, change the owner, and delete the object. It doesn't include reading the data. But the person can grant that to themselves.

The third is called all privileges. It's broad, although it doesn't include manage. Give it rarely.

## Part 4 (145 words, about 1.0 min)

### Groups, not people

**MEI:** So who gets the grant? A group, not a person.

Databricks advises you to keep groups in your identity provider, such as Microsoft Entra ID, and to bring them in at account level. A new colleague joins the group in the directory, and the grants are already there. When that person leaves the group, access ends too.

A personal grant is different. Somebody must remember it.

**CHALLENGER:** What about the jobs that run at night? Can they use a colleague's account?

**MEI:** No. Run them with a service principal. That's an account for software. Databricks also recommends that only service principals have direct access to modify production tables.

And look at the owner. Every object has one, and the first owner is whoever created it. If that person leaves, nobody is ready to decide. So make a group the owner of each production catalog, schema and table.

## Part 5 (284 words, about 1.9 min)

### Hide only where you must

**MEI:** Sometimes two groups need the same table, but not the same rows or columns. A row filter hides rows. A column mask changes a value, such as an email address, before the reader sees it.

Two warnings before you use them.

First, filters also apply to the account that loads the data. If the function doesn't let that account see every row, a load can work on part of the table, without an error. So name that account in the function, and test it.

Second, a filter doesn't give access. It only takes away from what a grant allows.

There are three ways to do it. A table filter or mask is easy to understand, and it's fine for a few stable tables. But you set it on every table, and the table owner can remove it.

A tag policy looks for a label, such as "personal", and applies one rule wherever the label appears. Table owners can't remove it.

**CHALLENGER:** So with a tag policy, new tables are protected automatically?

**MEI:** Only if somebody labels them. A column that nobody labelled is shown in full. Databricks suggests a strict default label for new tables, until somebody has reviewed them.

The third way is a dynamic view. It can join several tables, and it often runs faster. But it's harder to audit.

### Check the limits

**MEI:** Check the limits before you choose. For example, tag policies need serverless compute, or Databricks Runtime sixteen point four or later. Older clusters can't open the protected tables. The article lists the other limits.

And if you ever remove a filter, the order matters. Drop the filter from the table first, and its function afterwards. In the other order, nobody can open the table.

## Part 6 (152 words, about 1.0 min)

### Ask the records

**MEI:** Unity Catalog also remembers. So you can ask it three questions.

Who may read this table? The information schema answers that, for the current state only. The article has a query that only reads. We didn't run it. But be careful with the answer. The view shows only what you may see. So run it as the owner, or use the command that shows the grants.

Who did something? That's in the audit table, which is in public preview. By default, the records are kept for three hundred and ninety-five days, free of charge, and only account admins can read them.

And where does this number come from? That's lineage. It draws the path from source to report, down to the column where possible. But it has gaps. A renamed table loses its history, and some kinds of code leave no trace. Treat it as a very good map, not as proof.

## Part 7 (142 words, about 0.9 min)

### Four groups, one page

**MEI:** Back to our invented team. It moves maintenance data to Databricks. First, it planned a grant for each person. Sixty people and twenty-five tables make up to fifteen hundred grants.

Then it wrote one page instead, with four groups. Planners read the maintenance schema. Site managers read it too, but only the rows of their own site. Finance reads the costs. And a service principal can read and write both.

That's five pairs of group and schema to maintain. Each pair also needs its privileges to use the catalog and the schema.

**CHALLENGER:** So why did that one manager see every site?

**MEI:** He was also in the group of planners. And the filter function let planners see every row. It did exactly what it said.

Now the team tests with real combinations of groups, not with one clean test account for each group.

## Part 8 (124 words, about 0.8 min)

### What it can't do

**MEI:** These rules protect only the access that goes through Unity Catalog. If somebody can open the storage account directly, no grant will stop them. So close that door first.

Look at the money too. We found no separate price for grants, groups and lineage. That's to confirm for your contract. But filters on a dedicated cluster are billed as serverless use, and scans that look for sensitive columns can cost money too.

AI can draft grants from your page, or explain a filter function. It can't decide who should see personal data. And it can miss a sensitive column with a harmless name, such as "notes". Give it the names of columns, not the rows. A data owner approves the tags and the grants.

## Part 9 (115 words, about 0.8 min)

### What to do tomorrow

**MEI:** What can you do tomorrow? Write your own page. Which group, which schema, what it may do, and one extra rule if you need it.

Then find one person who's in two of those groups, and test what that person really sees.

### Close

**MEI:** So don't start with the filter. Start with the building, the floor and the key.

The article on the SCAITECHS website has the example grants, the mask, the limits, and a checklist to use before the first report goes live.

**NARRATION:** Thanks for watching. The team, the manager and the figures were invented. This is general information, so check the page for your own cloud, and test every grant and filter outside production first.
