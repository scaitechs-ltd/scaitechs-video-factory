# Walk the Location Tree: One SQL Query for Any Number of Levels: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; SQL = "sequel"; DB2 = "D B two". Read at about 150 words a minute.

Spoken words: 1455. Estimated runtime at 150 wpm: 9:42 plus a 20 s end card.

## Part 1 (97 words, about 0.6 min)

### Hook

**NARRATION:** Building one has one open job. That's what the list says. But floor one has another job, and the plant room on that floor has two more. So how many open jobs does the building really have?

Four. And a simple list will never tell you.

**ADA:** I'm Ada, an AI-generated presenter.

You'll learn how one query can walk through a location tree of any depth, and add up the jobs at every level. You'll also learn how to find the lost branches and the rings that make a total wrong. The site and its jobs are invented.

## Part 2 (232 words, about 1.5 min)

### A tree in two columns

**ADA:** Many maintenance systems store locations in a very simple way. Each row knows its parent, and nothing else. The plant room knows floor one. Floor one knows building one. Building one knows the site.

That works for two levels, or for twenty. The difficulty comes when you want to read it.

One join to the parent climbs one level. So people write four joins for four levels. Then somebody adds a fifth level, and the report loses rooms. There's no error, and nobody sees it.

### A start, a step, and the end

**ADA:** The better way is a recursive query. That's a query that uses its own result. It sounds difficult, but it has only two parts.

The first part is the start. Find the locations without a parent. Here, that's the site.

The second part is the step. Find the children of the rows that you found last. First the two buildings. Then their floors. Then the rooms. The same step runs again and again, and it ends when it finds nothing new.

As it walks, the query can write down the path. Site, building one, floor one, plant room. Sort the list by that path, and it looks like the folders on your computer.

Now count the rows. Our table has eight locations. The result has seven.

One is missing. It's the store. We'll look for it in a few minutes, so please keep that number in mind.

## Part 3 (281 words, about 1.9 min)

### Add up at every level

**ADA:** Back to the real question. How many open jobs does each location have, with everything below it?

There's a small change that makes this possible. We don't start only at the top. We start from every location, and we remember where each walk began.

Building one walks down to its floors and to the plant room. Floor one walks down to the plant room. The plant room has nowhere to go, so it only finds itself. Every location gets its own little walk.

Then we count the open jobs along each walk. The article shows two numbers for each location: its own jobs, and the jobs with everything below.

For building one, it's one job of its own, one on floor one, two in the plant room, and none on floor two. One, plus one, plus two, plus zero. Four.

For the whole site, it's six.

### Don't add up the last column

**CHALLENGER:** So I can add up all those totals, and get the number for the whole company?

**ADA:** No, and this is a very common mistake. Each job is counted once for every level above it. A job in the plant room counts for the plant room, for floor one, for building one, and for the site. So the sum of that column has no meaning.

To check your result, add only the rows at the top. The site has six open jobs. The lost store has one. That makes seven, and seven is the number of open jobs in the table.

That's a good check, because it's so simple. You can count the open jobs without any tree at all. If your top rows don't agree with a plain count, something in the tree is broken.

## Part 4 (243 words, about 1.6 min)

### The lost store

**ADA:** So why was the store missing from the first walk?

Its row says that its parent is building nine. There is no building nine. So no walk from the top can ever reach the store, and its open job disappears with it.

This isn't a problem of SQL. It's an error in the data, and the query only brought it to light.

You can find such rows with one short query. It lists every location whose parent doesn't exist. In our table, that's one row, the store, and beside it the code of the building that doesn't exist. Now a person can decide where the store really belongs.

There's also a rule that stops this error at the door. It's called a foreign key, from the parent to the location. Run the query first, though. The database will normally refuse the new rule while wrong rows are still there.

### The ring

**ADA:** Now for a worse mistake, and a foreign key doesn't stop this one.

Somebody moves building one. In the list of parents, they choose the plant room, by accident. But the plant room is inside building one.

So building one is now above the plant room, and also below it. It's like a staircase that brings you back to the floor where you started.

Every parent exists, so every simple check is happy. But the tree has a ring in it.

We ran both queries again, and they failed in two very different ways.

## Part 5 (250 words, about 1.7 min)

### Silent, or endless

**ADA:** The first query walks down from the top. It returned three locations. Before, it was seven. The ring isn't connected to the site any more, so building one, both floors and the plant room are simply gone. No error message.

The second query starts from every location, so it also starts inside the ring. It went round and round, and the result kept growing. Our time limit stopped it after three seconds.

**CHALLENGER:** Which of those two is worse?

**ADA:** The silent one, I think. When a query never ends, somebody calls you. When a building disappears from a report, the report just looks a little better than yesterday.

### Remember where you've been

**ADA:** The cure is to carry the path with you. Before each step, ask: have I been here already? If the next location is in the path, stop, and report it.

In the article, there's a query that climbs from each location to its parents, and reports every walk that meets itself. It found four walks.

Three of them start inside the ring. They come back to the place where they began. The fourth starts on floor two. Floor two isn't in the ring, it only hangs on it. So read the whole path first. Otherwise, you may repair a row that was never wrong.

One small detail matters here. Put a separator around each name in the path. Without it, floor one would also be found inside floor ten. And if your codes can contain that separator, choose another one, and test it.

## Part 6 (217 words, about 1.4 min)

### Your database

**ADA:** The idea is the same in most databases, but the words are a little different.

PostgreSQL can do the ring check for you, with a special clause. It worked in our test, on version sixteen. ORACLE has a clause like that as well.

SQL SERVER stops with an error after a hundred steps, unless you change that limit. And in DB2, the form of the query can differ. So check the documentation of your version.

We ran the queries on PostgreSQL, SQLite and DuckDB, with equal results. We ran the endless walk only on PostgreSQL. And what I've said about ORACLE, SQL SERVER and DB2 comes from their documentation. We didn't run those.

Before you try a recursive query on data that you don't know, set a time limit. Ten seconds is a good example. It's a small line, and it can save you a very uncomfortable phone call.

### Every night, not once

**ADA:** Then make the two checks a habit: the missing parents, and the rings. Run them every night. One edit is enough to create a ring.

If your system lets you, block a move that puts a location below its own children.

And if many reports need the tree, walk it once. Store the result in a table after the checks have passed, and let the reports read that.

## Part 7 (135 words, about 0.9 min)

### Look for one lost room

**ADA:** Tomorrow, start with the easy check. On a copy of your data, list every location whose parent doesn't exist. It's a short query, and it doesn't walk anywhere, so it can't run for ever.

Then look at the open jobs on those locations. Each one is a job that a report from the top would miss.

If the list is empty, that's good news. Then check for rings, with a time limit.

### Close

**ADA:** A tree is only as good as its parents. Check them first, and then let the query walk.

The queries, the small test site and the checklist are in the article on the SCAITECHS website.

**NARRATION:** Thanks for watching. The locations and the jobs were invented. Test the queries on your own release, with a time limit, before you build a report on them.
