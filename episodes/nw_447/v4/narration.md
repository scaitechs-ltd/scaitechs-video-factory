# Who May Read What: Roles in a PostgreSQL Reporting Database: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; SQL = "sequel"; PostgreSQL = "Postgres Q L"; AI = "A I". Read at about 150 words a minute.

Spoken words: 1442. Estimated runtime at 150 wpm: 9:37 plus a 20 s end card.

## Part 1 (91 words, about 0.6 min)

### Hook

**NARRATION:** One login. It's in the nightly load, in the dashboard, and on two laptops. One morning, a table is empty.

Who did it? Nobody can say. All the traces lead to the same name.

**MEI:** I'm Mei, an AI-generated presenter.

This is general information, and the sources are in the article. We tested the script on PostgreSQL sixteen in December 2026, with invented names and data.

You'll learn a design with three roles, the trap that breaks a report after a change, and a ten-minute test that proves who can do what.

## Part 2 (244 words, about 1.6 min)

### Why one login hurts

**MEI:** PostgreSQL is a free, open source database. Many teams use it for a reporting copy, beside their main system. On the first day, one shared login is so easy.

Later, you can't change its password, because five things use it. And the login owns every table. So each of those five things can also delete them. The dashboard only wants to draw a chart, and it's holding a hammer.

### A role isn't a person

**MEI:** In PostgreSQL, users and groups are the same kind of object. It's called a role. If a role has the login attribute, it can connect. Without it, it works as a group.

Use that difference. Give the rights to groups, and never to a person. Then make each login a member of one group.

We use three groups. The owner role creates and changes the tables. It's only for changes, not for daily work.

The load role writes rows, and it can empty a table. But it can't create one or drop one.

The read role only reads.

We also use two schemas. A schema is a named folder for tables. One is for raw data, called staging. The other is for the tables that reports may use, and we call it mart. The read role sees mart. It can't see staging at all.

Then Anna, who's invented, gets her own login. So does the nightly load. So does the dashboard. If one password has to change, you change one, and the others don't notice.

## Part 3 (302 words, about 2.0 min)

### The door that's open by default

**MEI:** The whole design is one script, and it's in the article. It's about thirty lines. One part matters more than it looks.

By default, every role on the server can connect to a new database, and create temporary tables there. Every role. So the script closes that door first, and then opens it only for the three groups.

In our test, a role from outside the groups tried to connect. It was refused.

The script sets no passwords. The command line tool has its own command for that, and it sends the password in encrypted form. So the plain text doesn't end up in a script or a log.

And roles are one layer only. Which computers may connect, and how they prove who they are, is set somewhere else. Agree that, and encrypted connections, with the person who runs the server.

### The report that failed on Monday

**MEI:** Now the trap. PostgreSQL can give rights in advance, for tables that don't exist yet. These are called default privileges, and people misread them.

They have two limits. They work for new tables only. And they work only for tables created by the exact role that you named.

Here's an invented story. On Friday, Anna adds a new table. It works perfectly, for Anna. On Monday, the dashboard can't read it.

Why? Anna is a member of the owner role. But she isn't the owner role. She created the table under her own name, so the default rights didn't apply. And there was no message on Friday. Nothing at all.

So her test on Friday proved only one thing: Anna can read Anna's table.

The cure is one line at the start of the deployment script. It switches to the owner role first. And a weekly query looks for tables that the readers can't see. It should return no rows.

## Part 4 (263 words, about 1.8 min)

### Seat belts and locks

**MEI:** A reader can't damage the data. But one bad query can keep the server busy for an hour.

So give the dashboard login two settings of its own. One stops any query after sixty seconds. Choose a limit that your longest good report can meet. The other makes each transaction read-only from the start.

**CHALLENGER:** If the login is set to read-only, do we still need all those rights?

**MEI:** Yes, you do. Those settings are seat belts, not locks. The same login can change them in its own session. In our test, it switched read-only off with one command.

And then it tried to write. It still failed, because the role had no right to write. The rights are the lock.

### What a view can leak

**MEI:** There's another door, and it looks very innocent. A view is a saved query that behaves like a table.

By default, a view reads the tables below it with the rights of the view's owner. Not with the rights of the person who's reading.

That's useful. A view can show five safe columns of a table that the reader can't open. But it's also a risk. In our test, the dashboard couldn't read a staging table directly. Then we made a view in mart, and it showed all of it.

Since version fifteen, you can create a view so that the reader's rights count instead. In our test, that view was refused.

So review every view in the reporting schema as if it were a table. Which columns does it show, and to whom? If nobody can answer, that's your answer for today.

## Part 5 (279 words, about 1.9 min)

### Try what must not work

**MEI:** Most people test that a report opens. Please test the opposite, too. Log in as each service, and try what it must not do. It takes about ten minutes.

As the dashboard, try to write a row. Try to read staging. Try to create a table, and to drop one. All four must be refused.

As the nightly load, writing must work. Creating and dropping must not.

And as an outsider, you shouldn't even get in.

A refusal is a good result here. It's the only test where you want to see red.

One line surprises people. The nightly load tried to refresh the statistics that queries need. It got a warning, and nothing happened. In version sixteen, that right belongs to the owner. Version seventeen added a privilege that you can grant to the load role. We haven't tested that one.

### Check your version

**MEI:** Versions matter in one more place. Up to version fourteen, every user could create tables in the schema called public. From version fifteen, new databases don't allow it.

**CHALLENGER:** So if we've upgraded, we're safe?

**MEI:** Not necessarily. A database that was upgraded can still have the old rule. So look at it. If nobody needs it, take the right away. The article shows the line. And check the version before you copy any script, including ours.

There are also ready-made roles. One of them reads every table in every schema, now and in the future. That can suit a backup check, or an auditor. It's too much for a dashboard, because it opens staging as well.

And never use a superuser for a report or a load. A superuser skips the permission checks. All your careful work, skipped.

## Part 6 (128 words, about 0.9 min)

### When somebody leaves

**MEI:** One day, Anna leaves. You remove her login. If she still owns something, PostgreSQL refuses, and it names the object. That's helpful, because now you know what to clean up. And if all the tables belong to the owner role, that refusal never appears.

If you must lock somebody out at once, take away the login right first, and clean up later. But know the limit. It stops new connections. It doesn't end a session that's already open.

### A word about AI

**MEI:** An AI assistant writes these statements quickly. But it doesn't know who should see what. And it mixes the rules of different versions.

So the owner of the data decides. Give the assistant only invented table names, and never a password. Then let your ten-minute test have the last word.

## Part 7 (135 words, about 0.9 min)

### Tomorrow morning

**MEI:** Tomorrow morning, count what uses each login today. Just make the list. You may find one name in five places.

Don't repair everything at once. Create the roles, grant them rights on the tables you already have, and move one use at a time to its own login. Watch for refused requests. When nothing uses the old login any more, close it.

### Close

**MEI:** Good access rights are a little boring. Every service can do its job, and nothing else. That's exactly the kind of boring you want.

The script, the checks and the test table are with the article on the SCAITECHS website.

**NARRATION:** Thanks for watching. The names and the Monday story were invented. Run the script in a test database first, and try the forbidden actions on your own version before you rely on it.
