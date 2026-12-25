# A Reporting Account in DB2 That Really Only Reads: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; SQL = "sequel"; SQL0551N = "sequel oh five five one N"; DBA = "D B A"; IBM = "I B M"; UNIX = "you nix"; DENY and PUBLIC read as words. Read at about 150 words a minute.

Spoken words: 1489. Estimated runtime at 150 wpm: 9:56 plus a 20 s end card.

## Part 1 (100 words, about 0.7 min)
### Hook

**NARRATION:** An analyst pastes a statement into the wrong window. Three hundred jobs change to closed.

The window was using the reporting account. Everybody knew that the reporting account was read-only.

**ADA:** I'm Ada, an AI-generated presenter.

That company is invented. But "it's a read-only account" is easy to say, and hard to prove.

You'll learn how rights reach an account in DB2, how to build a reporting account with a role and views, and how to test that it can't do more. This is about DB2 for Linux, UNIX and Windows. It's general information, and the sources are in the article.

## Part 2 (258 words, about 1.7 min)
### There's no switch

**ADA:** DB2 has no box called "read only". An account can do exactly what somebody has granted, directly or by another path. It's read-only when every path gives it only the right to read.

Two facts surprise people who come from other databases.

First, DB2 doesn't store the user. The name and the password live outside, usually in the operating system or a directory service. DB2 checks them there, and then looks up what that name may do.

Second, DB2 has no "deny". You can take a grant away, but you can't forbid something. If a second path still gives the right, the user still has it.

### Four paths

**ADA:** So what are the paths? There are four, and they add up.

Rights can be granted to the user by name. They can come through a role, or a role inside another role. They can come through a group, and the members of a group are managed outside DB2. And they can come through PUBLIC, which means everybody who can connect.

PUBLIC is the one that people forget. When a database is created in the normal way, DB2 gives PUBLIC several rights. Among them are the right to connect, and to create tables and schemas. So a new account, with no grants at all, can already do something.

**CHALLENGER:** Then let's take everything away from PUBLIC this afternoon.

**ADA:** Please don't hurry. An application, a backup tool or a monitoring agent may depend on those rights, and nobody may know it. List who needs them. Grant those rights by name. Test. Only then revoke.

## Part 3 (275 words, about 1.8 min)
### A role and a view

**ADA:** Now let's build the account well.

Start with a role. A role is a named set of rights inside DB2. Grant everything to the role, and then grant the role to the account. When the reporting tool gets a new account, you change one line.

Next, make a separate schema that holds only views for reports. The report reads the views, and never touches the tables. The account has no rights on the tables at all.

One person may not be able to do all of this. Creating a role is a task for the security administrator, who doesn't automatically have the right to read the tables. Then another account creates the schema and the views.

### Three details that save trouble

**ADA:** Three details save trouble later.

Name the columns in each view. If you simply take everything, you copy whatever the table has on that day, including the column with phone numbers.

When you change a view, replace it. Don't drop it and create it again, because then the grants are gone, and the report fails on Monday. Only the owner of the view may replace it.

And think about that owner. The owner of the view needs the right to read the tables, and the reader doesn't. If the owner loses that right, the view stops working. So don't use one person's own account as the owner.

### One view, or the whole schema?

**ADA:** You can grant the right to read on each view. That works on older versions too, and opens only what you list. But new views are forgotten until somebody complains.

Current levels of DB2 eleven point five can also grant it on a whole schema, for the views of today and tomorrow.

## Part 4 (279 words, about 1.9 min)
### Convenient, with limits

**ADA:** That's convenient for a schema with nothing but report views. It also opens anything that lands there by mistake. On the application's own schema, it would open every table, and that isn't a reporting account any more.

Version eleven point one came out without this grant, and an early level of eleven point five may not have it either. So try it on a test system.

And avoid two larger gifts. One is called data access, and it lets an account read and change all the data in the database. The other is the database administrator's authority, which normally includes the first. Both are often given "for one day", to make an error message disappear.

### Follow every path

**ADA:** Now, how do you check an account that already exists? A list of direct grants isn't enough.

The article has a query that starts with the account and with PUBLIC. It follows roles inside roles. Then it lists every right on tables and views that isn't plain reading in the report schema. An empty result is what you want.

Our invented result had three surprises. The account could read a table of people directly. PUBLIC could add rows to a status log. And an old role could update jobs.

That last one is the dangerous one. Somebody had granted the old role to the reporting role, so the report could change jobs. You'd never see that in the list of direct grants.

Groups need one more step. DB2 can tell you which groups it sees for an account, and you add those to the query. Rights on the database, on whole schemas and on single columns are stored elsewhere, so check them as well.

## Part 5 (288 words, about 1.9 min)
### The side door

**ADA:** There's one more way to change data, without any right on the table.

Think of a stored procedure that closes jobs. Its fixed SQL runs with the rights of its owner, not of the person who starts it. So an account that may only start that procedure can close jobs.

A second query lists the procedures and functions that your account may start. For each one, ask a simple question. What does it change?

Rights on packages and on modules are stored in their own places too. The article names them.

### Try to break it

**ADA:** A list of grants is a good sign. A failed update is proof.

So sign in with the real account, from the real reporting machine. First, count the rows in a report view. That must work. Then try to read an application table directly. That must fail. Try to update a job. That must fail too.

**CHALLENGER:** You want me to run an update against the live job table?

**ADA:** Do your first tests outside production. And look at how the test is written. It has a condition that's never true, so it can't match any row. DB2 checks the right to update before it looks for rows. You get a true answer, and nothing changes, even if the right is there by mistake.

The usual refusal is message SQL0551N. It means that the account doesn't have the right for this operation, on this object.

Finally, try to create a table. In the report schema, that must fail. In a schema with the account's own name, it often succeeds, because PUBLIC may create tables and new schemas in a normal database. If it does, drop the table and the new schema, and discuss those two rights with your DBA.

## Part 6 (155 words, about 1.0 min)
### What happened to the three hundred jobs

**ADA:** Back to our analyst. Two years earlier, a project had given the reporting role a second role, "for a test". The test ended, and the role stayed.

There was a yearly check. It looked only at direct grants, so it found nothing.

The extra role is gone now. The path query and the sign-in test run every quarter, and the output is saved. Do it after each upgrade too.

### Read-only isn't harmless

**ADA:** Even a perfect read-only account can slow the system down. A report without a filter reads millions of rows. A forgotten open window can hold locks. So agree on the hours, the limits and a contact name with the owner of the report. For heavy reporting, use a copy of the data instead of production.

And give each tool its own account. When three tools share one, nobody can say which one ran the query. And you can't change the password without breaking the other two.

## Part 7 (134 words, about 0.9 min)
### Tomorrow's test

**ADA:** Tomorrow, choose one account that everybody calls read-only. Ask who can prove it.

Then run the path query for that account. If a line appears, find out who granted it, and why. Let the people responsible for security decide what to remove.

If a supplier owns the application, check its rules for extra schemas and views before you build anything.

### Close

**ADA:** Read-only is not a name. It's a result, and you can test it.

The scripts and the checklist are with the article on the SCAITECHS website. We tested the two path queries on DuckDB, not on a DB2 server, and checked the names in IBM's manuals for version eleven point five.

**NARRATION:** The company, the accounts and the results were invented. Test the scripts outside production, on your own release, before anybody relies on them.
