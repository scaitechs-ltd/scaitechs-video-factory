# Model Maximo Work Orders With dbt: A Practical Starting Point: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1617. Estimated runtime at 150 wpm: 10:47 plus a 20 s end card.

## Part 1 (138 words, about 0.9 min)

### Hook

**NARRATION:** On Friday evening, the dashboard says that there are four hundred open work orders.

On Monday morning, it says eight hundred.

Nothing broke during the weekend. No storm, no flood. The technicians are looking at each other. The manager is looking at the technicians. And somewhere in the building, a data analyst has stopped drinking her coffee, because she remembers what she changed on Friday.

**MEI:** I'm Mei, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. The office and its numbers are invented.

But the mistake is a very ordinary one. It's one missing filter, in one join, on one Maximo table. We'll find it together. And on the way, we'll build work order reports with a tool called dbt, in a way that catches this kind of thing before Monday.

## Part 2 (191 words, about 1.3 min)

### Four rooms

**MEI:** So, what's dbt? It's a tool that builds tables in a data warehouse, from files of SQL. Each file is called a model. And it does two more things that people often skip. It tests the tables, and it documents them.

Think of a workshop with four rooms, and each room has one job.

In the first room are the raw Maximo tables, just as they arrived. Those are the sources.

In the second room, you clean them. Clear names, correct types, safe keys. That's staging.

In the third room, you work things out, such as how long a job was waiting. That's the intermediate layer.

And in the last room are the finished tables that people report from. They're called marts. For work orders, there are usually three. The work orders themselves, their periods in each status, and their costs.

**CHALLENGER:** Four rooms for one report? I could write that in one query.

**MEI:** You could. And for a week, it would be beautiful. Then somebody asks why a number is wrong, and you have one very long query and nowhere to look. With four rooms, you know which door to open.

## Part 3 (232 words, about 1.5 min)

### Say what comes in

**MEI:** Start with the first room. Before you write any model, declare which raw tables you use.

For work orders, the first set is small. The work orders and their status history. The job plans and the preventive maintenance. The assets and the locations. The labour and material transactions, for the costs. And one more table, with a name that nobody finds exciting. The synonym domain. Remember it. It's going to be important.

Then add a freshness check, which looks at when the data was last loaded.

And here's a small trap. The usual dbt build command doesn't include that check. You have to run it as its own step in the scheduled job. If you do, a failed extract shows as a red job. If you don't, it shows as a quiet gap in Monday's dashboard, and somebody with a tie finds it for you.

### Clean, and nothing else

**MEI:** In the second room, keep it simple. One model for each source. Rename the columns in one style. Set the types.

**CHALLENGER:** Can I throw out the old work orders here, while I'm at it?

**MEI:** Not here. In this room, you don't filter anything out. If a row goes missing, you want to know which door it left by.

Keep the original Maximo name of each column in a comment. One day, somebody will read an IBM technical note and look for that field. Be kind to them.

## Part 4 (274 words, about 1.8 min)

### The words on the screen

**MEI:** Now, two habits of Maximo that you need to know.

The first is about the status. An organisation can add its own words. A work order can be "awaiting parts", or "waiting for the client", or anything else that somebody once agreed in a meeting. But underneath, Maximo has its own internal values, and each of those words is a synonym for one of them.

So you want both. The word that people see, and the internal value. To get the second one, you join the synonym domain table. And this is the one join that belongs in staging.

Then report on the internal value, unless the business really asks for the other one.

### Friday at five

**MEI:** And here's what our analyst did on Friday.

She made that join. It was the right idea. But that table doesn't only hold the statuses of work orders. It holds the synonyms of many domains, all together. So the same word can appear more than once, for different things.

You have to tell the join which domain you want. The article gives you the exact name. Without that filter, one work order can find two partners, and then it appears twice.

Four hundred jobs. Eight hundred rows. Nobody worked badly, and nobody broke a pipe. The jobs simply met their own twins.

### The key that isn't unique

**MEI:** The second habit is about keys. In Maximo, many numbers are unique only inside one site, or one organisation. Two sites can each have a work order with the same number, and both are right.

So build one new key, from the site and the number together. It's called a surrogate key. And after staging, use it everywhere.

## Part 5 (286 words, about 1.9 min)

### How long did it wait?

**MEI:** Now the third room, where it gets interesting.

When people ask about service levels, they're nearly always asking about time. How fast did we start? How long until it was finished? How long did it wait? And how many jobs were finished, and then opened again?

Those look like four questions. They're really one. How long was each work order in each status?

So you build one model from the status history. For each work order, you put the changes in order, and you calculate when each status began and when it ended. That single model answers all four questions.

As the history grows, you can make it incremental, so every run handles only the new rows. That works well here, because in normal use, Maximo only adds rows to the status history.

**CHALLENGER:** In normal use. I heard that.

**MEI:** Good ears. Sometimes, somebody repairs old data directly. An incremental model can miss that, because it's looking at the new rows and not at the old ones. So plan a full rebuild from time to time.

### What does one row mean?

**MEI:** And in the last room, there's one word that saves you more trouble than any other. Grain. It means: what is one row?

In the first table, one row is one work order. In the second, it's one work order in one status period. In the third, it's one transaction, for labour or for material.

Now imagine that you join the first one to the third one, and you add up the planned hours. A job with five transactions has its planned hours counted five times. It looks like a very ambitious plan.

So write the grain at the top of each file, in one sentence. It costs you ten seconds.

## Part 6 (337 words, about 2.2 min)

### Tests that earn their keep

**MEI:** Now, how would we have caught Friday's mistake on Friday?

With tests. Not a hundred of them. Five useful ones.

First, every new key must be unique, and never empty. That alone would have stopped our eight hundred.

Second, every work order must point to an asset that exists. If it doesn't, you want to know.

Third, compare the site's own status words with a list that you accept. Then a new word can't walk in without saying hello.

Fourth, the internal status must never be empty. If it's empty, a word had no match.

And fifth, count the work orders for each site, before and after. If the two counts differ, you've lost some, or you've doubled some.

**CHALLENGER:** Can't I just test the internal status? It's a shorter list.

**MEI:** It's shorter because it doesn't change. A new synonym always points to an internal value that already exists. So that test stays green, while somebody quietly invents a new status on a Tuesday afternoon. Test the site's own words too.

And don't make every test a wall. Let the softer ones warn, and send the warning to the person who owns the data. If the tests block every build for a tiny thing, somebody will switch them off. Then you've got no tests, and a very fast build.

### Things that change without telling you

**MEI:** One more thing. Some data changes in place. The attributes of an asset, the tree of locations, how often a maintenance job repeats. Maximo writes the new value over the old one, and the old one is lost, unless audit is switched on.

dbt has something called a snapshot, which keeps each version. Then you can show the asset hierarchy as it was at the end of last quarter.

Don't snapshot everything. Each one costs storage and time. Take only the tables where the past really matters.

And look at the models again after every Maximo upgrade, or a big change of configuration. If nobody uses a model, remove it. Small, regular reviews are cheaper than one large rewrite.

## Part 7 (159 words, about 1.1 min)

### This week

**MEI:** Here's one small thing to do this week.

Take the work order report that people look at most. Count the work orders for one site in that report. Then count them in Maximo, with the same rules.

If the numbers are the same, write down how you did it. You've just designed your first test. If they aren't, look for a join, and ask it which domain it's reading.

### Close

**MEI:** The article is on the SCAITECHS website, with the list of tables, the four layers and the five tests.

And our analyst? She added one line to the join, and she added the test for unique keys. The dashboard went back to four hundred. The technicians went back to work. And her second coffee was still warm.

**NARRATION:** Thanks for watching. The office and its numbers were invented. Check the current dbt and IBM documentation for your versions, and test every model on your own data before anybody relies on it.
