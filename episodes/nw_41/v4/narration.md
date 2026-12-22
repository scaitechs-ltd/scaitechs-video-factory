# Load Sequence in Maximo: Calculate the Order Instead of Guessing It: narration

Presenter: Ada (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1448. Estimated runtime at 150 wpm: 9:39 plus a 20 s end card.

## Part 1 (102 words, about 0.7 min)

### Hook

**NARRATION:** To activate an organisation in Maximo, you need a clearing account. But the account belongs to the organisation.

So one of the first things you load can't be finished until the next one exists. And the next one can't exist without the first. Good morning, and welcome to data loading.

**ADA:** I'm Ada, an AI-generated presenter.

This is general information, not advice, and the sources are in the article.

You'll learn how to calculate a load order instead of guessing it, how to open loops like that one, and how to find the single object that decides whether your weekend is long enough.

## Part 2 (297 words, about 2.0 min)

### The order is a result

**ADA:** Everybody knows the basic rule. Parents before children. A location comes before the asset that stands in it.

With eight or ten objects, you can hold that in your head. An object here means one kind of record: assets, companies, job plans.

Our invented example has thirty-seven. Give that list to two experts, and you'll get two different orders. Both will contain a mistake.

So don't write the order. Write the dependencies. For each object, one short line: what has to exist before this can load? Then let a formula work out the rest.

### One rule, two lines

**ADA:** The formula sorts objects into waves. A wave is a group that can load at the same time.

The rule has two lines. If an object has no parent on the list, it's in wave one. Otherwise, it goes one wave after its latest parent.

Try it with assets. In our list, an asset needs companies and failure codes, both in wave five. It needs classifications, in wave seven. And it needs locations and items, in wave eight.

The latest is eight. So assets load in wave nine. Nobody had to have an opinion.

Do that for all thirty-seven, and you get fifteen waves, in four broad groups. Foundations first: currencies, accounts, sites, people. Then things: locations, items, assets. Then plans: job plans and preventive maintenance. And at the end, open work, with its attachments.

**CHALLENGER:** Can I just copy your fifteen waves?

**ADA:** Copy the method. Our dependencies follow common Maximo practice, but your system can add more. A mandatory custom field, a condition, or a script that looks up another record. So test the order in a copy of your target.

And remember that configuration goes before all of it. New fields and scripts have to be there before the first row arrives.

## Part 3 (231 words, about 1.5 min)

### Opening the loops

**ADA:** Back to our organisation and its account. When two records wait for each other, no order can help. You load one of them twice. First without the link, then with it.

IBM's support page does exactly that. Save the organisation, still inactive. Create its accounts. Go back and fill in the clearing account. Then tick Active.

Once you've seen that trick, you'll use it everywhere.

People have supervisors, who are also people. So load everybody with the supervisor left empty, then come back and fill it in.

Preventive maintenance records, which create work orders on a schedule, can have a parent record too. Same answer. Two passes.

### Order inside one object

**ADA:** Assets give you a choice. A pump can belong to a pumping station, and both are assets. You can sort them by level. The ones with no parent are level one. Their children are level two, and so on down.

The article has a query that works out the level, for DB2, ORACLE and SQL SERVER. It changes nothing, and it works on a staging table, which is where your data waits before the load.

It has a useful side effect. Count the rows that come back. If there are fewer than you put in, the missing assets either name a parent that doesn't exist, or they're going round in a circle. An asset can be its own grandfather, if the spreadsheet says so.

## Part 4 (318 words, about 2.1 min)

### The object that decides your weekend

**ADA:** Now for time. Add two columns to the list: how many rows, and how many rows an hour you measured in a rehearsal.

Our invented system has almost three hundred and nineteen thousand rows. After each of the fifteen waves, we allow fifteen minutes for checks.

Load everything in one long queue, and it takes about thirty-nine hours. Load the objects of each wave side by side, and it takes just under thirty-one. That's about eight hours saved.

But the window is twenty-eight hours. We're still almost three hours over.

**CHALLENGER:** So we speed everything up?

**ADA:** That's the expensive way. Look at where the time sits.

Wave nine takes eight and a half hours, nearly a third of all the loading. Eight of the fifteen waves take less than two and a half hours between them. You could make those twice as fast, and barely notice.

Inside wave nine, there are two objects. Inventory finishes after about three and a half hours. Then everything waits for the assets. Eighty-five thousand of them, at ten thousand an hour.

So the team works on that one object. They split the assets by site, into three streams of similar size. If the server keeps its speed for each stream, the assets finish in under three hours.

Now inventory is the slow one, and the wave ends when it ends. The plan drops by about five hours, to just under twenty-six. It fits.

One decision, about one object, in one wave.

### The small print

**ADA:** I did say "if". Three streams are rarely three times as fast. The database has limits, and so do the application servers. Measure two streams in a rehearsal before you promise three. And keep a parent asset and its children in the same stream.

There's another way to win time. Load early. Accounts, items and locations change slowly. You can load them days before, and bring only the changes on the night.

## Part 5 (187 words, about 1.2 min)

### Close a gate after every wave

**ADA:** An error in wave eight becomes thousands of errors in wave nine. One missing location is a small problem. Every asset that stands in it is a longer evening.

So each wave ends with a gate. Four checks, a few minutes.

Count. The rows you sent equal the rows loaded, plus the rows rejected.

Rejects. Each one has a reason and an owner.

Orphans. Those are records that point at something that isn't there, such as an asset whose location doesn't exist. The article has queries for that.

And side effects. No emails went out. No messages left for other systems. No work orders appeared by themselves.

If a gate fails, stop. Correct the cause, and load the rejected rows again before you go on. And write down a restart point after each gate, so a failure in wave twelve doesn't send you back to wave one.

**CHALLENGER:** Doesn't Maximo check those references by itself?

**ADA:** Its interfaces check many of them. The queries catch records that arrived by another route. And you can run them on the staging tables, before the load, when a mistake is still cheap.

## Part 6 (140 words, about 0.9 min)

### Three mistakes

**ADA:** Three mistakes to avoid.

The first is trusting a green light. If you load in bulk through the REST API, IBM's guide says that each record is saved alone, and the call answers two hundred, the web's code for "fine", even when some records failed. Read the status of every entry.

The second is leaving the machinery on. Escalations, scheduled tasks, workflows and publish channels all react to new records. A maintenance plan that's active too early can start creating work orders while you're still loading. Agree with the system owner what to pause. And write down how to start it again, because at the end of that night, nobody will remember.

The third is writing the gate after the load. By then you're tired, and whatever happened starts to look acceptable. Decide what "good" means while you're still fresh.

## Part 7 (173 words, about 1.2 min)

### Tomorrow morning

**ADA:** Here's tomorrow morning. List the objects in your scope, and only those.

Next to each one, write its parents. Do it with a colleague who knows the process, because they'll remember the odd ones.

Put the list in the workbook and read the waves. If you see the word "Loop", you've found a problem today that you'd otherwise have met at two in the morning. Split it into two passes.

Then plan a first rehearsal, and measure one thing above all: rows per hour, for each object. After that, find the longest wave, and the longest object inside it. That's where your effort goes.

### Close

**ADA:** The workbook is free, and it's in the article on the SCAITECHS website, next to a small Python script that does the same calculation. It has our thirty-seven objects, and room for sixty.

Experts can still disagree about the order. Now they can disagree about one line at a time.

**NARRATION:** Thanks for watching. The volumes and times were invented, so measure your own, and test the order outside production.
