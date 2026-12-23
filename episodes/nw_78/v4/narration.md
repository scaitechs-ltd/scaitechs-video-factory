# 24 Traps in a Maximo Migration, and How to Avoid Them: narration

Presenter: Mark (AI-generated presenter, labelled on screen). Challenger lines: placeholder voice "Challenger". Pronunciation: SCAITECHS = "Sky Tecks"; DB2 = "D B two"; ORACLE and SQL SERVER read as words ("Oracle", "sequel server"). Read at about 150 words a minute.

Spoken words: 1556. Estimated runtime at 150 wpm: 10:22 plus a 20 s end card.

## Part 1 (119 words, about 0.8 min)

### Hook

**NARRATION:** It's Sunday afternoon. The copy should have finished hours ago, and it's still running. Somebody asks the question that nobody wanted to ask. Who decides if we stop?

Everybody looks at somebody else.

It feels like the moment when the project went wrong. It isn't. That was months ago, on an ordinary day, in a decision that looked perfectly normal.

**MARK:** I'm Mark, an AI-generated presenter.

This is general information, not advice, and the sources are in the article. All the examples and their numbers are invented.

There are twenty-four of these decisions in the article. I call them traps. We'll walk through the ones that do the most damage, and you'll leave with one question to ask this week.

## Part 2 (262 words, about 1.7 min)

### Most of them show early

**MARK:** A trap is a decision that looks normal when you take it. The cost comes later, and often in another team.

Now the good news. Ten of the twenty-four can be seen in the first phase, before anything is built. Eight more appear in a rehearsal. Only two wait until the end. By then, they're expensive.

### Three thousand names

**MARK:** So start by measuring. How big is the database? How fast does it grow? How large are the attachments? They can be larger than the database itself, and the plan often has one line that says "files".

If two people give you two different sizes, you've met the first trap.

The second one is about people. Imagine a system with three thousand user accounts. In the last ninety days, one thousand, nine hundred of them signed in. On a normal day, at the busiest moment, three hundred and forty people are in at the same time. At month end, it's four hundred and twenty.

Three thousand names, or four hundred and twenty people. Those are very different contracts.

**CHALLENGER:** So we license for four hundred and twenty, and we're done?

**MARK:** Not quite. IBM separates two kinds of user. Some always have their licence points reserved. Others use points only while they're signed in. So you need two numbers. Who must always get in, and how many are in at the busiest hour. Your own contract decides the rest.

And don't copy the old server into the cloud, processor for processor. Size it from the work that it has to do, and add what the new platform needs.

## Part 3 (256 words, about 1.7 min)

### One hour, times twenty

**MARK:** Here's my favourite, because the arithmetic is so convincing.

A team tests the move with five per cent of the data. It takes one hour. Five per cent is one twentieth, so everything will take twenty hours. The weekend has a window of thirty. Everybody is calm.

Then they rehearse with a full copy. Thirty-one hours.

Indexes, logs and long texts don't always grow in a straight line. And even thirty would have been too long, because comparing the data takes hours, and so does going back.

A rehearsal tells you this on a quiet Tuesday. Without one, you find out on Sunday.

### The same name, another meaning

**MARK:** The next group is about meaning.

If you bring in data from another system, you map its columns to Maximo's. And it's tempting to match them by name. Priority goes to priority. What could be simpler?

But in the old system, priority one is the most urgent. In the new one, that's priority five. The load runs perfectly, and your emergencies go to the bottom of the list.

It's the same with a date in local time and a date in world time. Or a cost with tax, and a cost without it. So every column in the mapping needs a definition, and not only a name.

And while you're there, don't carry ten years of old mistakes into the new system because "we'll clean it later". Clean at the source. As for the history, decide what moves, what's archived and what goes. But before anybody deletes, check the duty to keep it.

## Part 4 (181 words, about 1.2 min)

### Ten thousand out of ten thousand

**MARK:** Then comes the test report. Ten thousand work orders in the old system. Ten thousand in the new one. Wonderful.

Now climb a few more steps.

The total cost. One thousand, two hundred and fifty is missing.

The dates. Forty of them don't agree.

The long texts. Fifteen have been cut.

And the Monday list of open orders has twelve too many.

Five checks, and four of them failed. The only one that passed was the one that everybody does.

So there are four levels of proof. Rows, to show that nothing's missing. Totals. Details, such as dates, long texts and empty fields. And business results, like the list that a planner opens on Monday. That's the level where people start to trust you.

### When empty isn't empty

**MARK:** Empty fields deserve a sentence of their own. ORACLE treats an empty text as no value at all. SQL SERVER keeps it as a real value, and DB2 normally does too.

So if you change the database, a search for "is empty" can find different rows. Nothing is broken. It's just that two databases disagree about nothing.

## Part 5 (235 words, about 1.6 min)

### One change at a time

**MARK:** That brings us to a popular idea. We're changing the version. Let's change the database on the same weekend.

**CHALLENGER:** It's one outage instead of two. The business would thank us.

**MARK:** It would, until the first error. Is it the new version, the new database or the data? You have three suspects, and it's Sunday.

Change one thing and prove it. Then change the other, and prove that. If something's wrong, there's one place to look.

It may still make sense to upgrade first, when the end of support is close. Or to keep the database that you have. No route is right for everybody. But the two moves are separate steps, and the upgrade itself keeps the same type of database. So before you plan them for one weekend, ask IBM in writing.

### Code that nobody uses

**MARK:** If you do change the database, there's code to convert. Three questions for each script and report.

Was it used in the last thirteen months? Thirteen, because that includes one year end. If it wasn't, retire it, keep the source, and tell the owner.

If it was, can standard Maximo do it? Then replace it.

And if not, who'll maintain it? If there's a name, convert it. If there's silence, don't convert it yet.

Then compare the results. "It ran" isn't a result. And remember that SQL hides. It's in saved queries, conditions, escalations and interfaces, and not only in the reports.

## Part 6 (177 words, about 1.2 min)

### Three in the morning

**MARK:** The new Maximo also lives in a new kind of house. There's OpenShift underneath, with sign-in, licences, updates and alerts around it. If your plan only says "upgrade", those are missing.

So who owns the platform at three in the morning? If two teams both say "the other team", you've found a trap, and you've found it in daylight.

### The backup that was green

**MARK:** Now a short story, also invented. For a year, every backup finished without an error. Green, every night. Then the team tried a restore. After two hours, it stopped.

The database was in the backup. The key to open it was only on the old server.

They now restore to an empty environment four times a year. They write down the time, and they keep the keys in two places.

**CHALLENGER:** Our backups are green as well.

**MARK:** Good. When did you last restore one? If nobody can say how long it takes, that's this week's job.

And test the interfaces early, with real messages. A list of interfaces that comes from memory is usually missing the one that matters.

## Part 7 (326 words, about 2.2 min)

### The plan that couldn't say no

**MARK:** The last group is about the plan.

Somebody announces a date. Twenty weeks. Then the work is measured. Access, measuring, the platform, a full rehearsal, corrections, a second rehearsal, a load test and the cutover. One after the other, that's twenty-seven weeks.

No status meeting can remove the other seven. You can do some work in parallel, reduce the scope, or move the date. What you can't do safely is drop the second rehearsal.

And accept green only with evidence. A green line with no result behind it is only a colour.

### Who can say stop?

**MARK:** Which brings us back to Sunday afternoon.

A good stop rule has a number, a time and a name. For example: if the comparison isn't complete by two o'clock on Sunday, the service owner decides to go back.

You write it on a quiet day, when nobody's tired and nobody's proud. And you rehearse the way back, too. After go-live, from the first new work order, going back means losing that work, or entering it again.

### Tomorrow morning

**MARK:** So, one thing for tomorrow morning. Ask for three numbers. The size of the database. How much it grows in a year. And the size of the attachments.

If nobody can answer by Friday, that's your first trap. And you've found it while it's still cheap.

Then take the workbook from the article into a one-hour meeting, and score all twenty-four. From zero, which means "we don't know", to three, "we have proof". A low score early is good news. You still have time.

### Close

**MARK:** All twenty-four traps, with the early sign and the first step for each one, are in the article on the SCAITECHS website. The workbook and the diagrams are there too.

You won't avoid every trap. But nobody should have to discover, on a Sunday, that the person who can say stop was never chosen.

**NARRATION:** Thanks for watching. The projects and their numbers were invented. Check IBM's documentation, and your own contract, before you decide.
