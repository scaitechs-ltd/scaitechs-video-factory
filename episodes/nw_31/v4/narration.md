# IBM DataStage on Cloud Pak for Data With Maximo Application Suite 9.2: Reusable Loads That Restart: narration

Presenter: Mei (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks" (written as spoken below); DB2 = "D B two"; Oracle and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1571. Estimated runtime at 150 wpm: 10:28 plus a 20 s end card.

## Part 1 (86 words, about 0.6 min)

### Hook

**NARRATION:** A data load stops halfway. Somebody presses restart, and it finishes green. And now part of your labour history can be in Maximo twice.

The restart button did its job. Nobody had told it what was already done.

**MEI:** I'm Mei, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

You'll learn how to build a DataStage load that you configure instead of copy, how to make it continue safely after a failure, and when DataStage is the wrong tool.

## Part 2 (277 words, about 1.8 min)

### Who does what

**MEI:** Three names, so let's sort them out.

IBM DataStage takes data from one system, changes it, and loads it into another. IBM Cloud Pak for Data is the platform it runs on, on top of Red Hat OpenShift. Since version five point one, the platform layer is called IBM Software Hub.

And Maximo Manage, inside Maximo Application Suite nine point two, is where the data comes from, or where it goes.

These are separate products. Manage doesn't need Cloud Pak for Data to run.

**CHALLENGER:** But doesn't the suite licence already include Cloud Pak for Data?

**MEI:** It includes an entitlement with restricted use. IBM's page about it doesn't mention DataStage. So read the licence documents before you count on it.

When is it a good fit? When you already have the licence and the skills, when several sources feed you large volumes, and when the loads carry on after go-live. Think of a factory.

For a few files, loaded once, it's a poor fit. You wouldn't build a factory to bake one cake.

### Versions

**MEI:** A word on versions. These are the public facts on the twenty-second of December 2026. Software Hub five point four lists OpenShift four point one six, and then four point one eight to four point two one. The Maximo catalog of the seventeenth of December lists four point one eight to four point two two.

So four point one eight to four point two one is on both lists.

But whether DataStage is supported beside suite nine point two, on one cluster, is something to confirm with IBM. The compatibility report for your exact versions decides. A separate cluster avoids the question, at a cost.

## Part 3 (139 words, about 0.9 min)

### Never through the back door

**MEI:** Now a rule that protects you from a very long weekend.

DataStage can write to any table its account can reach. For the live Maximo tables, that's a danger. A direct insert skips the business rules, the generated IDs, the status history, and every check that Manage makes when somebody presses save.

So go through the front door.

First, load the source into staging. That's a separate database where you clean the data, and where refused records wait with a reason.

Then hand it over to Manage. You can use interface tables, which suit large batches. You can use files, which are simple and easy to keep as evidence. Or you can use the REST API, which gives an answer for each record and suits smaller volumes.

Whichever you choose, Manage applies its rules and saves the record itself.

## Part 4 (201 words, about 1.3 min)

### One flow, many tables

**MEI:** DataStage has its own vocabulary, but a few words will carry you.

A flow moves and changes data. A parameter set is a named group of settings, for example one for test and one for production. A pipeline runs the flows in order, with conditions and loops.

The common mistake is to build one flow by hand for each table. Forty tables, forty flows. Then somebody asks for one small change, and gets forty.

DataStage can pass columns through a flow without naming each one. IBM calls it runtime column propagation. It means that a simple copy, from source to staging, can be a single flow, with the table name as a setting.

The checks that every load needs go into a subflow, a piece that several flows share. Passwords stay in the platform's connections or in a vault, never in the settings.

**CHALLENGER:** Then why not one flow for absolutely everything?

**MEI:** Because of the person who's awake at two in the morning. The step that turns an old asset into a Maximo asset holds real business logic. Keep one clear flow for each business object there. A flow that does everything through settings is clever at noon, and unreadable at night.

## Part 5 (254 words, about 1.7 min)

### Give the load a memory

**MEI:** Let's make it restart.

DataStage knows whether a flow ended well. It doesn't know what you wanted to load, or whether the numbers balance. So give it a memory: four small tables of your own.

The run table says when it started and how it ended. The step table holds the state and the counts for each object. The watermark table says how far you've read. And the reject table holds every refused record, with the rule and the reason.

Put them in a schema of their own, never in Maximo's.

At the start, the pipeline asks one question. Which steps are still open? At the end of each step, it asks another. Do the rows that came in equal the rows loaded, plus the rows rejected?

### A bad night, invented

**MEI:** Here's an invented night, with invented figures. Five steps. Locations, assets, job plans, maintenance plans and work orders. A hundred and sixty minutes in total.

Locations go well. Twelve thousand came in, eleven thousand nine hundred and ninety were loaded, and ten were rejected. It balances.

Assets go well too. Forty thousand came in, sixty were rejected, and the rest were loaded.

Then job plans fail, after one thousand eight hundred of three thousand.

Start again from zero, and you wait a hundred and sixty minutes. Restart at job plans, and it's a hundred and twenty.

If the failure had come in the last step, work orders, a restart would take eighty minutes instead of a hundred and sixty. The later it breaks, the more you save.

## Part 6 (289 words, about 1.9 min)

### The rows already in

**MEI:** But what about the one thousand eight hundred job plans that are already loaded? That's the question that breaks most restarts.

Four rules answer it.

A step is done, or it's not done. There's no "mostly".

You can run a step twice, and the result is the same. That's the hard one.

The state is written last, after the counts balance.

And the same run number continues, so the evidence stays together.

How do you make a step safe to run twice? It depends where you are.

In staging, delete the rows of this run and this object, and load them again. Easy.

Towards Manage, never delete. Send the record again with an action that adds or updates, matched on its business key. The second copy becomes an update, not a duplicate.

Transactions are different. Labour hours, material use. There, a second copy is a second cost.

In another invented case, a load of twenty thousand labour records stops at twelve thousand. Somebody restarts from zero, and each record is added as new. Maximo now holds thirty-two thousand. On paper, your technicians have had a heroic year.

The repair is one extra field. Each record carries its key from the old system. The flow skips the keys that already exist. The restart sends eight thousand, and the total is twenty thousand.

### IBM's own restart

**MEI:** IBM's pipelines can resume from the point of failure too, with something called node caching. Use it for speed, and know its limits.

IBM says the cache is updated about every five minutes, and that some upgrades clear it. It also says not to change parameter sets while a pipeline is using it. So keep your own step table as the proof. It has the counts as well.

## Part 7 (124 words, about 0.8 min)

### Three quiet mistakes

**MEI:** Three quieter mistakes.

Trusting the return code. A job can end without an error, and still leave rows behind. Run the balance query after every job, and let the scheduler stop if it finds a gap.

Letting two runs overlap. Only one should be active at a time.

And comparing data in the wrong order. DataStage has a stage called Change Capture, which compares two sets and marks what was inserted, deleted or edited. It's lovely for checking what Maximo changed after a load. But both sets must be sorted and divided in the same way, by the same key. Check that rule in the documentation of your release. If not, it reports differences that don't exist, and you'll spend the afternoon chasing ghosts.

## Part 8 (201 words, about 1.3 min)

### Tomorrow morning

**MEI:** Tomorrow morning, take one load you already have. Ask its owner a simple question. If this stops halfway tonight, what do we press?

If the answer starts with "well, it depends", you've found your next piece of work.

Then, in a test system, stop a step by hand, halfway through. Restart it, and count.

And ask somebody else to run the whole load alone, from the written instructions. If they can, you have a process. If they can't, you have a hero, and heroes go on holiday.

The article has a script for the four control tables. The names in it are ours, not IBM's. We ran its queries on a small database called S Q Lite, and they're untested on DB2, so try them in a test schema first.

### Close

**MEI:** Go through the front door. Build one flow where the work is the same, and separate flows where the business differs. And before you press start, know what happens when you press restart.

The script, the restart rules and the version table are with the article on the Sky Tecks website.

**NARRATION:** Thanks for watching. The examples were invented and the versions carry a date, so check both against your own system.
